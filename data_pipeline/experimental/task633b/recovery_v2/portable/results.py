"""Strict result-ZIP data validation. Hashes are not remote hardware attestation."""
from .core import *
from .runner import validate_record,coverage,stable_runtime
from .inference import EXPECTED
NAMES={'generation_outputs.jsonl','execution_manifest.json','runtime_environment.json','resource_consumption.json','failure_log.json','request_coverage.json','checksums.sha256'}

def validate_results(blobs,root,pin,tok=None,require_complete=True):
    m,rows,cfg=verify_package(root,pin);root=Path(root)
    if set(blobs)!=NAMES:raise IntegrityError('exact result ZIP inventory required')
    bindings={}
    for line in blobs['checksums.sha256'].decode().splitlines():
        match=re.fullmatch(r'([a-f0-9]{64})  ([A-Za-z0-9_.]+)',line)
        if not match or match[2] in bindings:raise IntegrityError('invalid/duplicate checksum entry')
        bindings[match[2]]=match[1]
    if set(bindings)!=NAMES-{'checksums.sha256'}:raise IntegrityError('checksum file inventory')
    for n,h in bindings.items():
        if hashlib.sha256(blobs[n]).hexdigest()!=h:raise IntegrityError('result file changed: '+n)
    manifest=decode(blobs['execution_manifest.json']);rt=manifest['runtime_contract'];identity=digest(manifest)
    if manifest['version']!='task633b-generation-execution-2' or manifest['package_manifest_digest']!=pin or manifest['task633_literal_pin']!=PRIOR_PIN or manifest['requests_sha256']!=sha(root/'requests.jsonl') or manifest['contexts_sha256']!=sha(root/'context_manifest.json') or manifest['prompt_config_digest']!=digest(cfg) or manifest['training_export_eligible'] is not False:raise IntegrityError('execution/package binding')
    spec=read(root/'model_artifacts.json');tokenidentity=read(root/'tokenizer_identity.json')
    if rt['model_artifacts']!=spec or rt['model_artifact_digest']!=digest(spec) or rt['tokenizer_identity_digest']!=digest(tokenidentity) or rt['prompt_version']!=cfg['version'] or rt['decoding']!=cfg:raise IntegrityError('model/tokenizer/prompt/decoding mismatch')
    if rt['per_call_overrides']!={'max_new_tokens':512,'do_sample':False,'num_beams':1,'eos_token_id':tokenidentity['eos_id'],'pad_token_id':tokenidentity['pad_id']}:raise IntegrityError('EOS/pad/max-length mismatch')
    gc=rt['effective_generation_config']
    if gc.get('do_sample') is not False or gc.get('num_beams')!=1 or gc.get('repetition_penalty')!=1.0 or any(gc.get(k) is not None for k in ('temperature','top_k','top_p')):raise IntegrityError('effective decoding drift')
    env=rt['environment']
    if env['compatibility_errors'] or not env['cuda_available'] or env['backend']!='transformers-bitsandbytes-CUDA' or 'T4' not in env['gpu_name'] or env['gpu_vram_bytes']<12*1024**3 or env['cuda_matrix_probe']!=8.0 or env['pip_check']['exit_code']!=0:raise IntegrityError('missing/incompatible actual CUDA runtime logs')
    if any(env['packages'].get(k,'').split('+')[0]!=v for k,v in EXPECTED.items()):raise IntegrityError('environment package drift')
    if rt['quantization_compute_dtype']!='float16' or rt['attention_implementation']!='eager' or rt['allow_tf32'] is not False or not isinstance(rt['linear4bit_modules'],int) or rt['linear4bit_modules']<=0:raise IntegrityError('quantization/attention runtime mismatch')
    from .diagnostics import validate_model_report
    if rt.get('loader_protocol')!='task633b-prequantized-autoconfig-fp16-v2':raise IntegrityError('v2 loader protocol required')
    validate_model_report(rt.get('load_validation',{}))
    override=rt.get('pretrained_config_override',{});original=read(root/'model_metadata/config.json')['quantization_config']
    effective={**original,'bnb_4bit_compute_dtype':'float16'}
    if override.get('original_quantization_config')!=original or override.get('effective_quantization_config')!=effective or override.get('changed_quantization_fields')!=['bnb_4bit_compute_dtype'] or override.get('dtype_argument')!='float16' or override.get('disk_config_modified') is not False or override.get('separate_quantization_config_argument') is not False or override.get('dequantize_or_requantize') is not False or override.get('source_config_sha256_before')!=spec['files']['config.json']['sha256'] or override.get('source_config_sha256_after')!=spec['files']['config.json']['sha256']:raise IntegrityError('pretrained configuration override evidence mismatch')
    sessions=decode(blobs['runtime_environment.json'])['sessions'];sessionmap={}
    for s in sessions:
        if s['session_id'] in sessionmap or s['session_id']!=digest({k:v for k,v in s.items() if k!='session_id'}) or s['run_identity']!=identity or stable_runtime(s['runtime'])!=rt:raise IntegrityError('session/runtime identity mismatch')
        sessionmap[s['session_id']]=s
    lookup={r['request_id']:r for r in rows};outputs=[decode(line) for line in blobs['generation_outputs.jsonl'].splitlines() if line.strip()];found={}
    failures=decode(blobs['failure_log.json']);attempts=failures['all_attempts'];seen=set();latest={}
    for t in attempts:
        rid=t['request_id'];key=(rid,t['attempt'])
        if key in seen or rid not in lookup or t['session_id'] not in sessionmap:raise IntegrityError('unknown/duplicate attempt/session')
        seen.add(key);validate_record(t,lookup[rid],identity)
        if rid not in latest or latest[rid]['attempt']<t['attempt']:latest[rid]=t
        if t['status']!='INFERENCE_FAILED':
            inf=t['inference'];rv=inf['runtime_validation']
            if rv['source_config_sha256_after']!=spec['files']['config.json']['sha256'] or rv['source_artifact_digest_after_first_inference']!=digest(spec):raise IntegrityError('post-inference source artifact identity mismatch')
            tokens=inf['generated_token_ids'];eos=bool(tokens and tokens[-1]==tokenidentity['eos_id'])
            if inf['ended_with_eos']!=eos or inf['hit_max_output_tokens']!=(len(tokens)==512) or inf['possibly_truncated']!=(len(tokens)==512 and not eos):raise IntegrityError('EOS/truncation evidence mismatch')
            if tok is not None and tok.decode(tokens,skip_special_tokens=True)!=inf['raw_text']:raise IntegrityError('raw generated text/token IDs mismatch')
            if inf['tokens_per_second']!=(inf['output_tokens']/inf['seconds'] if inf['seconds'] else None):raise IntegrityError('tokens/second mismatch')
    for t in outputs:
        rid=t['request_id']
        if rid in found or rid not in lookup:raise IntegrityError('duplicate/unknown output')
        validate_record(t,lookup[rid],identity)
        if latest.get(rid)!=t:raise IntegrityError('output not bound to latest actual attempt')
        found[rid]=t
    if set(found)!=set(latest):raise IntegrityError('missing attempted outputs')
    expected_coverage=coverage(rows,found)
    if decode(blobs['request_coverage.json'])!=expected_coverage:raise IntegrityError('coverage denominator mismatch')
    if require_complete and not expected_coverage['complete_request_inventory']:raise IntegrityError('incomplete144 primary result inventory; missing outputs are not zeros')
    if failures['failed_attempts']!=[t for t in attempts if t['status']=='INFERENCE_FAILED']:raise IntegrityError('failure attempts omitted')
    if failures['parse_failures']!=[{'request_id':t['request_id'],'attempt':t['attempt'],'parse_error':t['parse_error']} for t in attempts if t['status']=='GENERATED_PARSE_FAILURE']:raise IntegrityError('parse failures omitted')
    for failure in failures['startup_failures']:
        if failure['package_manifest_digest']!=pin or failure['generation_called'] is not False:raise IntegrityError('startup failure scope mismatch')
    resources=decode(blobs['resource_consumption.json']);good=[found[rid]['inference'] for rid in sorted(found) if found[rid]['status']!='INFERENCE_FAILED']
    secs=sum(t['seconds'] for t in good);tokens=sum(t['output_tokens'] for t in good)
    expected={'successful_output_tokens':tokens,'successful_generation_seconds':secs,'aggregate_tokens_per_second':tokens/secs if secs else None,
      'gpu_peak_allocated_bytes':max((x['gpu_peak_allocated_bytes'] for x in good),default=None),'gpu_peak_reserved_bytes':max((x['gpu_peak_reserved_bytes'] for x in good),default=None),
      'truncated_outputs':sum(x['possibly_truncated'] for x in good),'max_length_hits':sum(x['hit_max_output_tokens'] for x in good),
      'parsing_failures':sum(t['status']=='GENERATED_PARSE_FAILURE' for t in found.values()),
      'technical_citation_failures':sum(t.get('parsed_answer') is not None and not t['parsed_answer']['technical_citation_valid'] for t in found.values()),
      'oom_attempts':sum(t.get('error',{}).get('oom',False) for t in attempts),
      'failed_attempt_wall_seconds':sum(t['attempt_wall_seconds'] for t in attempts if t['status']=='INFERENCE_FAILED'),
      'failed_attempt_gpu_peaks':[t.get('failure_resources') for t in attempts if t['status']=='INFERENCE_FAILED']}
    if any(resources[k]!=v for k,v in expected.items()) or resources['training_memory']!='NOT_MEASURED_NO_TRAINING':raise IntegrityError('resource accounting mismatch')
    loads=[{'session_id':s['session_id'],**{k:v for k,v in s['runtime'].items() if k.startswith('model_load_')}} for s in sessions]
    if resources['model_load_sessions']!=loads:raise IntegrityError('model load resource log mismatch')
    return {'manifest':manifest,'outputs':outputs,'coverage':expected_coverage,'resources':resources,'sessions':sessions,
            'provenance_limit':'producer-declared runtime logs bound by supplied archive checksum; not independent GPU/inference attestation or human approval'}
