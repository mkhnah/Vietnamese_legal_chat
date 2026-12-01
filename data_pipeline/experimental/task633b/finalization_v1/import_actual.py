"""Compatible v2 import to a fresh namespace; exactly one pilot UI is built later."""
import re
from .common import *
from data_pipeline.experimental.task633b.recovery_v2.portable.core import archive_read,decode
from data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer,verify_tokens
from data_pipeline.experimental.task633b.recovery_v2.portable.results import validate_results
from data_pipeline.experimental.task633b.import_results import pilot_data

def startup_validate(blobs):
    if set(blobs)!=set(decode(blobs['preservation_manifest.json'])['files'])|{'preservation_manifest.json','checksums.sha256'}:raise ContractError('startup inventory mismatch')
    bindings={}
    for line in blobs['checksums.sha256'].decode().splitlines():
        match=re.fullmatch(r'([a-f0-9]{64})  (.+)',line)
        if not match or match[2] in bindings:raise ContractError('startup checksum schema/duplicate')
        bindings[match[2]]=match[1]
    if set(bindings)!=set(blobs)-{'checksums.sha256'}:raise ContractError('startup checksums inventory')
    import hashlib
    for name,h in bindings.items():
        if hashlib.sha256(blobs[name]).hexdigest()!=h:raise ContractError('startup checksum mismatch: '+name)
    manifest=decode(blobs['preservation_manifest.json']);records=[]
    for name,h in manifest['files'].items():
        if bindings[name]!=h:raise ContractError('startup manifest binding')
        if not name.startswith('original_state/startup_failures/') or not name.endswith('.json'):raise ContractError('unexpected startup record')
        r=decode(blobs[name])
        if r['package_manifest_digest']!='ba10c6844e8db39c6fbd7adfc585828b205c409290c839a2011b73d0bd08fa2f' or r['generation_called'] is not False or Path(name).stem!=digest(r):raise ContractError('startup failure provenance')
        records.append(r)
    if len(records)!=manifest['startup_failure_files']:raise ContractError('startup count mismatch')
    return {'manifest':manifest,'records':records,'raw_file_count':len(blobs),'scope':'producer records preserved exactly; past notebook stdout/stderr absent from this ZIP'}

def verified_inputs(result_path,startup_path):
    root=BASE_DATA/'package_v2'
    if sha(BASE_DATA/'task633b_colab_v2.zip')!=ARCHIVE_PIN:raise ContractError('execution ZIP drift')
    blobs=archive_read(result_path,RESULT_PIN);startup=archive_read(startup_path,STARTUP_PIN)
    tok=tokenizer(root);checked=validate_results(blobs,root,PACKAGE_PIN,tok=tok,require_complete=True)
    requests=lines(root/'requests.jsonl');verify_tokens(requests,tok,read(root/'generation_config.json'))
    contract=load_contract();lookup={r['request_id']:r for r in requests}
    from data_pipeline.experimental.task633.pipeline import parse_response
    for t in checked['outputs']:
        if t['status']=='INFERENCE_FAILED':continue
        r=lookup[t['request_id']]
        try:parsed=parse_response(t['inference']['raw_text'],r['context']['references'],contract,r['group']=='G0')
        except ContractError:
            if t['status']!='GENERATED_PARSE_FAILURE':raise ContractError('local canonical parser mismatch')
        else:
            if parsed!=t['parsed_answer']:raise ContractError('canonical citation parse mismatch')
        for s in r['context']['spans']:
            source=contract['sources'][s['source_id']]
            if s['source_hash']!=source['source_hash'] or not 0<=s['start']<s['end']<=len(source['text']):raise ContractError('context source mapping')
    return checked,requests,blobs,startup,startup_validate(startup),contract

def run(result_path,startup_path):
    preservation=prior();checked,requests,blobs,startup,old,contract=verified_inputs(result_path,startup_path)
    write(DATA/'raw/task633b_results_v1.zip',Path(result_path).read_bytes())
    write(DATA/'raw/task633b_v1_startup_logs_0b5211fabc30.zip',Path(startup_path).read_bytes())
    for n,raw in blobs.items():write(DATA/'raw/results'/n,raw)
    for n,raw in startup.items():write(DATA/'raw/startup'/n,raw)
    data,private,traces,n=pilot_data(checked['outputs'],requests,contract)
    if n!=24:raise ContractError('frozen pilot output count')
    # Extend the requested review rubric, without editing the old frozen pilot selection/rubric.
    data['rubric']=data['rubric']+['overall_quality']
    for g in data['groups']:
        for v in g['context_variants']:
            v['human_review']['scores']['overall_quality']=None
            # No technical verdict/arm labels are shown to a blind semantic reviewer.
            v['proposed_findings']={'status':'NOT_SHOWN_BEFORE_HUMAN_REVIEW'}
    data['version']='task633b-finalization-blind-1'
    data['selection_policy']='Prespecified4 questions x6 arms=24 actual outputs;17 exact-answer groups with24 context-specific reviews. No reference rereview. Overall quality appended to unchanged12 original rubric items.'
    del data['dataset_digest'];data['dataset_digest']=digest(data)
    publish(DATA/'review/private_run_mapping.json',private);publish(DATA/'review/blind_dataset.json',data);publish(DATA/'review/derived_pilot_traces.json',traces)
    report={'status':'PASS_ARTIFACT_IMPORT_V2','result_archive_sha256':RESULT_PIN,'startup_archive_sha256':STARTUP_PIN,'execution_archive_sha256':ARCHIVE_PIN,
       'package_manifest_digest':PACKAGE_PIN,'researcher_supplied_parent_seal':PARENT_PIN,'execution_version':checked['manifest']['version'],
       'filename_version_not_inferred':True,'request_coverage':checked['coverage'],'recomputed_resource_metrics':checked['resources'],
       'session_count':len(checked['sessions']),'all_144_token_id_decodes':'PASS','all_actual_Qwen_prompt_context_budgets':'PASS',
       'canonical_source_span_and_parser_bindings':'PASS','model_runtime_validation':checked['manifest']['runtime_contract']['load_validation'],
       'before_after_and_activation_checks':{'requests':144,'valid_before':sum(t['inference']['runtime_validation']['before']['valid'] for t in checked['outputs']),
        'valid_after':sum(t['inference']['runtime_validation']['after']['valid'] for t in checked['outputs']),
        'valid_activation':sum(t['inference']['runtime_validation']['activation']['valid'] for t in checked['outputs'])},
       'startup_history':old,'preservation':preservation,'review':{'selected_outputs':24,'answer_groups':len(data['groups']),'context_decisions':sum(len(g['context_variants']) for g in data['groups']),'human_reviews':0,'dataset_digest':data['dataset_digest']},
       'provenance_limit':checked['provenance_limit'],'researcher_identity_authentication':'NOT_INFERRED_FROM_HASHES','independent_hardware_attestation':'NOT_PROVIDED',
       'training_export_eligible':False,'semantic_legal_correctness':'UNKNOWN_HUMAN_REVIEW_PENDING'}
    publish(DOCS/'IMPORT_VERIFICATION.json',report)
    return report

if __name__=='__main__':
    print(canonical(run(Path.home()/'Downloads/task633b_results_v1.zip',Path.home()/'Downloads/task633b_v1_startup_logs_0b5211fabc30.zip')).decode())
