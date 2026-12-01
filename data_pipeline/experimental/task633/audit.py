"""Read-only prior components + new preparation audit. Does not run generation/training."""
import re,time,resource,platform,subprocess,sys
from collections import Counter
from .common import *
from .guard import historical

def audit():
    start=time.perf_counter();old=historical();c=load_contract()
    from data_pipeline.experimental.task632.audit import audit_indexes
    indexes=audit_indexes()  # SQLite mode=ro, no model/Qdrant writable reopen
    inv=read(ROOT/'docs/task73_remediation/v2/task630b_finalization/accepted_inventory.json')
    if digest(inv['bindings'])!=inv['binding_digest']:raise ContractError('accepted binding digest')
    byartifact={p:lines(ROOT/p) for p in {b['payload_artifact'] for b in inv['bindings']}}
    for b in inv['bindings']:
        rows=byartifact[b['payload_artifact']]
        selected=[r for r in rows if r['review_record'].get('selected_payload_id',r['review_record'].get('selected_candidate_id'))==b['selected_payload_id']]
        matches=[r['selected_payload'] if 'selected_payload' in r else r['frozen_selected_candidate']['candidate_payload'] for r in selected]
        if len(matches)!=1 or digest(matches[0])!=b['selected_payload_sha256']:raise ContractError('accepted SFT payload changed')
    holdout=read(ROOT/'data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')
    sets=[set(holdout[k]) for k in ('original_414_ids','minimum_accepted_423_ids','protected_source_ids')]
    if list(map(len,sets))!=[414,423,437] or not sets[0]<=sets[1]<=sets[2]:raise ContractError('holdout closure')
    fm=read(FREEZE/'manifest.json');qs=lines(FREEZE/'approved_development.jsonl');metrics=read(ROOT/'data_pipeline/data/v2/experiments/task632/evaluation_v2/metrics.json')
    tracepaths=sorted((ROOT/'data_pipeline/data/v2/experiments/task632/evaluation_v2').glob('E*/*.json'))
    contexts=0
    for path in tracepaths:
        t=read(path)
        if t['trace_integrity']!=digest({k:v for k,v in t.items() if k!='trace_integrity'}):raise ContractError('scored trace digest')
        contexts+=len(t['contexts'])
    if (len(qs),len(tracepaths),contexts,len(metrics))!=(24,216,648,1728):raise ContractError('Task632 scored universe')
    for q in qs:
        if digest({k:v for k,v in q.items() if k!='payload_digest'})!=q['payload_digest']:raise ContractError('development payload')
    queries={'count':len(qs),'answerability':dict(Counter(q['answerability'] for q in qs)),
       'domains':dict(Counter(q['domain'] for q in qs)),'question_types':dict(Counter(q['question_type'] for q in qs)),
       'document_families':len(fm['source_family_groups']),
       'question_source_counts':dict(Counter(str(len({s['source_id'] for s in q['canonical_evidence']})) for q in qs)),
       'explicit_citation_hint_regex':'Điều|khoản|Thông tư|Nghị định (case-insensitive; audit proxy, not human difficulty label)',
       'questions_with_explicit_citation_hints':sum(bool(re.search(r'Điều|khoản|Thông tư|Nghị định',q['question'],re.I)) for q in qs),
       'difficulty':'NOT_INDEPENDENTLY_LABELED','semantic_cross_reference_completeness':'UNKNOWN'}
    rows=lines(DATA/'requests.jsonl');metadata=read(DATA/'model_metadata/config.json')
    result={'historical':old,'indexes':indexes,'accepted_sft_payload_hashes_verified':len(inv['bindings']),
      'binding_digest':inv['binding_digest'],'holdout_counts':list(map(len,sets)),'holdout_nested':True,
      'pilot19':'NEEDS_EXPERT_REVIEW outside70 accepted; expert PENDING; bytes covered by prior seal',
      'development':queries,'scored_traces':len(tracepaths),'context_assemblies':contexts,'metric_rows':len(metrics),
      'qwen_metadata':{'revision':REVISION,'config_sha256':sha(DATA/'model_metadata/config.json'),
         'generation_config_sha256':sha(DATA/'model_metadata/generation_config.json'),
         'max_position_embeddings':metadata['max_position_embeddings'],'quantization':metadata['quantization_config'],
         'scope':'small upstream metadata only; no weight/runtime authentication; complements earlier budget report before config recovery'},
      'prepared_requests':len(rows),'actual_generated_answers':0,'generation_human_review_count':0,
      'generation_workspace':'NOT_CREATED_NO_ACTUAL_OUTPUTS; tested builder/template only',
      'global_environment_changed':False,'weights_downloaded':False,'drive_colab_accessed':False,'training_run':False,
      'training_export':'BLOCKED','external_groups':'3 EXTERNAL_UNVERIFIED; new tokenizer copy does not authenticate missing old external bundle',
      'elapsed_seconds':time.perf_counter()-start,'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if platform.system()=='Darwin' else 1024)}
    return result

def training_gate():
    command=[sys.executable,'-B','-m','data_pipeline.utils.validate_gold_annotations_v2','--require-gold-ready']
    run=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    write_bytes(DOCS/'logs/training_gate.log',(run.stdout+run.stderr).encode())
    # Component semantic gate is inspected separately; this is read-only evidence, not CLI bypass or release.
    from data_pipeline.utils.validate_gold_annotations_v2 import load_context,read_bundle,assess_bundle
    semantic_error=None;gate=None
    try:
        bundle,_=read_bundle();gate=assess_bundle(load_context(),bundle)['quality_gate']
    except ValueError as e:
        # load_context itself enforces strict baseline. Preserve that stop; never substitute a permissive loader.
        semantic_error=str(e)
    publish(DOCS/'training_gate.json',{'cli':command,'exit_code':run.returncode,'cli_status':'BLOCKED_STRICT_BASELINE_PREFLIGHT',
          'semantic_gate':gate,'semantic_gate_rerun':'BLOCKED_AT_ITS_OWN_STRICT_PREFLIGHT' if semantic_error else 'COMPLETED',
          'semantic_preflight_error':semantic_error,'training_export_allowed':False,'no_export_attempted':True})

if __name__=='__main__':
    if (DOCS/'component_audit.json').exists():print(canonical(audit()).decode())
    else:publish(DOCS/'component_audit.json',audit())
    training_gate()
