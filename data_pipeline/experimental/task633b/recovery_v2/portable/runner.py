"""Immutable per-attempt checkpoints, resume and honest seven-file result export."""
import argparse,datetime,traceback,time,zipfile,hashlib
from pathlib import Path
from .core import *

def stable_runtime(runtime):
    return {k:v for k,v in runtime.items() if not k.startswith('model_load_')}

def validate_record(t,r,identity):
    if not isinstance(t.get('attempt'),int) or isinstance(t['attempt'],bool) or t['attempt']<1:raise IntegrityError('attempt number invalid')
    if not isinstance(t.get('attempt_wall_seconds'),(int,float)) or isinstance(t['attempt_wall_seconds'],bool) or not math.isfinite(t['attempt_wall_seconds']) or t['attempt_wall_seconds']<0:raise IntegrityError('attempt wall time invalid')
    if t.get('record_digest')!=digest({k:v for k,v in t.items() if k!='record_digest'}):raise IntegrityError('result record tampered')
    for key in ('request_id','question_id'):
        if t.get(key)!=r[key]:raise IntegrityError('result request/question mismatch')
    if t.get('experiment_id')!=r['group'] or t.get('request_digest')!=r['request_digest'] or t.get('context_digest')!=digest(r['context']) or t.get('run_identity')!=identity:raise IntegrityError('result request/context/run binding')
    if t.get('status') not in ('GENERATED','GENERATED_PARSE_FAILURE','INFERENCE_FAILED') or t.get('generation_called') is not True:raise IntegrityError('non-inference result')
    if t['status']=='INFERENCE_FAILED':
        if t.get('inference') is not None or not t.get('error'):raise IntegrityError('failed record schema')
    else:
        inference=t['inference']
        from .diagnostics import validate_model_report,validate_activation
        rv=inference.get('runtime_validation',{})
        validate_model_report(rv.get('before',{}));validate_model_report(rv.get('after',{}))
        activation=rv.get('activation',{})
        if activation!=validate_activation(activation.get('observations',{})) or not activation.get('valid'):raise IntegrityError('missing/failed runtime activation evidence')
        if not re.fullmatch('[a-f0-9]{64}',rv.get('source_config_sha256_after','')) or not re.fullmatch('[a-f0-9]{64}',rv.get('source_artifact_digest_after_first_inference','')):raise IntegrityError('missing post-inference artifact verification')
        if not isinstance(inference.get('raw_text'),str) or not isinstance(inference.get('generated_token_ids'),list) or not all(isinstance(x,int) and not isinstance(x,bool) and x>=0 for x in inference['generated_token_ids']):raise IntegrityError('raw output/token evidence missing')
        if inference['output_tokens']!=len(inference['generated_token_ids']) or inference['output_tokens']>512 or inference['input_tokens']!=r['context']['budget']['prompt_tokens']:raise IntegrityError('output/input token count mismatch')
        for k in ('seconds','gpu_peak_allocated_bytes','gpu_peak_reserved_bytes'):
            if isinstance(inference.get(k),bool) or not isinstance(inference.get(k),(int,float)) or not math.isfinite(inference[k]) or inference[k]<0:raise IntegrityError('invalid actual resource field')
        try:parsed=parse_response(inference['raw_text'],r['context']['references'],r['group']=='G0');error=None
        except (ValueError,TypeError,KeyError) as e:parsed=None;error=str(e)
        if (t['status']=='GENERATED')!=(parsed is not None) or t.get('parsed_answer')!=parsed or t.get('parse_error')!=error:raise IntegrityError('parsed output differs from unchanged raw response')
    return t

def state_records(state,requests,identity):
    state=Path(state);lookup={r['request_id']:r for r in requests};found={};attempts=[]
    if list(state.rglob('*.partial')):raise IntegrityError('interrupted atomic write retained; inspect and recover to a new explicit attempt before resume')
    for p in sorted((state/'records').glob('*.json')):
        t=read(p);rid=t['request_id']
        if rid not in lookup or p.name!=rid+'.json':raise IntegrityError('unknown checkpoint request/file')
        validate_record(t,lookup[rid],identity);found[rid]=t
    for p in sorted((state/'attempts').glob('*.json')):
        t=read(p)
        if t['request_id'] not in lookup:raise IntegrityError('unknown attempt')
        validate_record(t,lookup[t['request_id']],identity);attempts.append(t)
    for rid,t in found.items():
        if not any(a==t for a in attempts):raise IntegrityError('checkpoint missing immutable attempt record')
    for rid in {a['request_id'] for a in attempts}:
        latest=max((a for a in attempts if a['request_id']==rid),key=lambda a:a['attempt'])
        if found.get(rid)!=latest:raise IntegrityError('complete attempt without latest checkpoint: run explicit recover, do not generate again')
    return found,attempts

def recover_checkpoints(state,requests,identity):
    state=Path(state);lookup={r['request_id']:r for r in requests};latest={}
    if list(state.rglob('*.partial')):raise IntegrityError('partial bytes require manual forensic preservation/new state; not promoted')
    for p in sorted((state/'attempts').glob('*.json')):
        t=read(p);r=lookup[t['request_id']];validate_record(t,r,identity)
        if r['request_id'] not in latest or latest[r['request_id']]['attempt']<t['attempt']:latest[r['request_id']]=t
    for rid,t in latest.items():
        path=state/'records'/(rid+'.json')
        if path.exists():
            old=read(path);validate_record(old,lookup[rid],identity)
            if old==t:continue
            if old['status']!='INFERENCE_FAILED':raise IntegrityError('never replace successful output during recovery')
            path.unlink()
        atomic(path,t)
    return {'recovered_complete_attempt_checkpoints':len(latest),'new_inference_calls':0}

def process(rows,requests,state,identity,session_id,engine,retry_failed=False):
    """Engine injection is for contract tests only; production entrypoint always constructs CUDA Engine."""
    state=Path(state);found,attempts=state_records(state,requests,identity)
    if any(t.get('error',{}).get('oom') or t.get('error',{}).get('diagnostics') for t in found.values()) and not retry_failed:raise IntegrityError('retained OOM/runtime validation failure; inspect/export first, explicit retry or separately versioned protocol required')
    for r in rows:
        rid=r['request_id'];prior=found.get(rid)
        if prior and (prior['status']!='INFERENCE_FAILED' or not retry_failed):continue
        number=1+sum(a['request_id']==rid for a in attempts)
        t={'request_id':rid,'question_id':r['question_id'],'experiment_id':r['group'],'request_digest':r['request_digest'],
           'context_digest':digest(r['context']),'run_identity':identity,'session_id':session_id,'attempt':number,
           'generation_called':True,'training_export_eligible':False,'human_review_status':'PENDING'}
        attempt_start=time.perf_counter()
        try:
            t['inference']=engine.generate(r)
            try:t['parsed_answer']=parse_response(t['inference']['raw_text'],r['context']['references'],r['group']=='G0');t['parse_error']=None;t['status']='GENERATED'
            except (ValueError,TypeError,KeyError) as e:t['parsed_answer']=None;t['parse_error']=str(e);t['status']='GENERATED_PARSE_FAILURE'
        except Exception as e:
            t.update(status='INFERENCE_FAILED',inference=None,error={'type':type(e).__name__,'message':str(e),'oom':'out of memory' in str(e).lower() or 'OutOfMemory' in type(e).__name__})
            if hasattr(e,'diagnostics'):t['error']['diagnostics']=e.diagnostics
            if getattr(e,'raw_inference',None) is not None:t['failed_inference_raw']=e.raw_inference
            if hasattr(engine,'failure_resources'):t['failure_resources']=engine.failure_resources()
        t['attempt_wall_seconds']=time.perf_counter()-attempt_start
        t['record_digest']=digest(t);validate_record(t,r,identity)
        atomic(state/'attempts'/(rid+f'.{number:03d}.json'),t)
        checkpoint=state/'records'/(rid+'.json')
        if checkpoint.exists():
            # Only explicit retry of failure may replace the latest pointer; old attempts remain immutable.
            if not retry_failed or prior['status']!='INFERENCE_FAILED':raise IntegrityError('duplicate successful output prohibited')
            checkpoint.unlink()
        atomic(checkpoint,t);found[rid]=t;attempts.append(t)
        print(rid,t['status'],flush=True)
        if t.get('error',{}).get('oom') or t.get('error',{}).get('diagnostics'):break  # retain OOM; never silently alter model/prompt or cascade retries
    return found

def coverage(rows,found):
    ids={r['request_id'] for r in rows};groups={}
    for g in sorted({r['group'] for r in rows}):
        selected=[found[r['request_id']] for r in rows if r['group']==g and r['request_id'] in found]
        groups[g]={'expected':24,'attempted_terminal':len(selected),'successful_inference':sum(t['status']!='INFERENCE_FAILED' for t in selected),
                   'failed_inference':sum(t['status']=='INFERENCE_FAILED' for t in selected),'parsing_failures':sum(t['status']=='GENERATED_PARSE_FAILURE' for t in selected)}
    return {'expected':144,'terminal_records':len(found),'missing_request_ids':sorted(ids-set(found)),'duplicate_outputs':0,'groups':groups,
        'successful_inference':sum(t['status']!='INFERENCE_FAILED' for t in found.values()),'failed_inference':sum(t['status']=='INFERENCE_FAILED' for t in found.values()),
        'complete_request_inventory':set(found)==ids,'selection_denominator_policy':'failed/missing requests remain in144; raw parse failures remain actual outputs'}

def export_results(root,pin,state,destination):
    root=Path(root);state=Path(state);m,rows,cfg=verify_package(root,pin);manifest=read(state/'execution_manifest.json');identity=digest(manifest)
    if manifest['package_manifest_digest']!=pin:raise IntegrityError('result state belongs to another package')
    found,attempts=state_records(state,rows,identity);sessions=[read(p) for p in sorted((state/'sessions').glob('*.json'))]
    known={s['session_id'] for s in sessions}
    if any(t['session_id'] not in known for t in attempts):raise IntegrityError('result session missing')
    good=[found[rid]['inference'] for rid in sorted(found) if found[rid]['status']!='INFERENCE_FAILED'];secs=sum(x['seconds'] for x in good);tokens=sum(x['output_tokens'] for x in good)
    report={'model_load_sessions':[{'session_id':s['session_id'],**{k:v for k,v in s['runtime'].items() if k.startswith('model_load_')}} for s in sessions],
      'successful_output_tokens':tokens,'successful_generation_seconds':secs,'aggregate_tokens_per_second':tokens/secs if secs else None,
      'gpu_peak_allocated_bytes':max((x['gpu_peak_allocated_bytes'] for x in good),default=None),'gpu_peak_reserved_bytes':max((x['gpu_peak_reserved_bytes'] for x in good),default=None),
      'truncated_outputs':sum(x['possibly_truncated'] for x in good),'max_length_hits':sum(x['hit_max_output_tokens'] for x in good),
      'parsing_failures':sum(t['status']=='GENERATED_PARSE_FAILURE' for t in found.values()),
      'technical_citation_failures':sum(t.get('parsed_answer') is not None and not t['parsed_answer']['technical_citation_valid'] for t in found.values()),
      'oom_attempts':sum(t.get('error',{}).get('oom',False) for t in attempts),'training_memory':'NOT_MEASURED_NO_TRAINING',
      'failed_attempt_wall_seconds':sum(t['attempt_wall_seconds'] for t in attempts if t['status']=='INFERENCE_FAILED'),
      'failed_attempt_gpu_peaks':[t.get('failure_resources') for t in attempts if t['status']=='INFERENCE_FAILED'],
      'timing_scope':'actual non-counterbalanced inference, no latency superiority claim'}
    failures={'all_attempts':attempts,'startup_failures':[read(p) for p in sorted((state/'startup_failures').glob('*.json'))],
       'failed_attempts':[t for t in attempts if t['status']=='INFERENCE_FAILED'],
       'parse_failures':[{'request_id':t['request_id'],'attempt':t['attempt'],'parse_error':t['parse_error']} for t in attempts if t['status']=='GENERATED_PARSE_FAILURE']}
    blobs={'generation_outputs.jsonl':b''.join(canonical(found[r['request_id']])+b'\n' for r in rows if r['request_id'] in found),
      'execution_manifest.json':canonical(manifest)+b'\n','runtime_environment.json':canonical({'sessions':sessions})+b'\n',
      'resource_consumption.json':canonical(report)+b'\n','failure_log.json':canonical(failures)+b'\n','request_coverage.json':canonical(coverage(rows,found))+b'\n'}
    blobs['checksums.sha256']=''.join(hashlib.sha256(blobs[n]).hexdigest()+'  '+n+'\n' for n in sorted(blobs)).encode()
    destination=Path(destination)
    if destination.exists():raise IntegrityError('fresh export filename required; previous export stays immutable')
    destination.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(destination,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for name,raw in sorted(blobs.items()):z.writestr(name,raw)
    return {'archive':str(destination),'sha256':sha(destination),'request_coverage':coverage(rows,found),'resources':report}

def run(root,pin,model,state,stage,retry_failed=False):
    from .inference import Engine
    root=Path(root);state=Path(state);m,rows,cfg=verify_package(root,pin)
    try:engine=Engine(root,model,rows,cfg)
    except Exception as e:
        failure={'package_manifest_digest':pin,'stage':stage,'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                 'generation_called':False,'error_type':type(e).__name__,'error':str(e),'oom':'out of memory' in str(e).lower()}
        if hasattr(e,'diagnostics'):failure['diagnostics']=e.diagnostics
        atomic(state/'startup_failures'/(digest(failure)+'.json'),failure)
        raise
    manifest={'version':'task633b-generation-execution-2','package_manifest_digest':pin,'task633_literal_pin':PRIOR_PIN,
       'requests_sha256':sha(root/'requests.jsonl'),'contexts_sha256':sha(root/'context_manifest.json'),
       'prompt_config_digest':digest(cfg),'runtime_contract':stable_runtime(engine.runtime),'training_export_eligible':False}
    atomic(state/'execution_manifest.json',manifest);identity=digest(manifest)
    now=datetime.datetime.now(datetime.timezone.utc).isoformat();session={'started_utc':now,'stage':stage,'runtime':engine.runtime,'run_identity':identity}
    session['session_id']=digest(session);atomic(state/'sessions'/(session['session_id']+'.json'),session)
    if stage=='load':return {'model_loaded':True,'generation_called':False,'session_id':session['session_id'],'load_validation':engine.runtime['load_validation'],'pretrained_config_override':engine.runtime['pretrained_config_override']}
    pilot=read(root/'pilot_selection.json');selected=[r for r in rows if r['request_id'] in pilot['smoke_request_ids']] if stage=='smoke' else rows
    found=process(selected,rows,state,identity,session['session_id'],engine,retry_failed=retry_failed)
    return coverage(rows,found)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--package',required=True);p.add_argument('--expected-package',required=True)
    p.add_argument('--model',default='/content/task633b_model');p.add_argument('--state',default='/content/task633b_run_v2')
    p.add_argument('--stage',choices=['verify','environment','model','model-verify','load','smoke','full','recover','export'],required=True)
    p.add_argument('--allow-weight-download',action='store_true');p.add_argument('--retry-failed',action='store_true');p.add_argument('--output')
    a=p.parse_args();verify_package(a.package,a.expected_package)
    if a.stage=='verify':result={'package':'PASS','actual_generation':0}
    elif a.stage=='environment':
        from .inference import environment
        result=environment();print(canonical(result).decode());raise SystemExit(1 if result['compatibility_errors'] else 0)
    elif a.stage=='model':
        from .inference import prepare_model
        result=prepare_model(a.package,a.model,a.allow_weight_download)
    elif a.stage=='model-verify':
        from .inference import verify_model
        result={'verified_model_artifacts':verify_model(a.package,a.model),'downloaded':False,'modified':False}
    elif a.stage=='export':result=export_results(a.package,a.expected_package,a.state,a.output)
    elif a.stage=='recover':
        _,rows,_=verify_package(a.package,a.expected_package)
        result=recover_checkpoints(a.state,rows,digest(read(Path(a.state)/'execution_manifest.json')))
    else:result=run(a.package,a.expected_package,a.model,a.state,a.stage,a.retry_failed)
    print(canonical(result).decode())
