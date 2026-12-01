"""Import actual Colab results byte-identically, validate all144 and derive frozen blind pilot."""
import argparse
from .common import *
from .portable.core import archive_read
from .portable.inference import tokenizer
from .portable.results import validate_results

def pilot_data(outputs,requests,contract):
    from data_pipeline.experimental.task633.review import blind_dataset
    pilot=read(DOCS/'pilot_selection.json');lookup={r['request_id']:r for r in requests}
    chosen=[t for t in outputs if t['request_id'] in pilot['request_ids'] and t['status']!='INFERENCE_FAILED']
    if len(chosen)!=24:return None,None,[],len(chosen)
    traces=[];original={t['request_id']:t for t in chosen}
    for t in chosen:
        derived={'request_id':t['request_id'],'request_digest':t['request_digest'],'question_id':t['question_id'],'group':t['experiment_id'],
                 'generation_called':True,'status':t['status'],'inference':t['inference'],'parse_error':t.get('parse_error'),'response':t['parsed_answer'] or {},
                 'original_colab_record_digest':t['record_digest']}
        derived['trace_integrity']=digest(derived);traces.append(derived)
    data,private=blind_dataset(traces,requests,lines(FREEZE/'approved_development.jsonl'),contract)
    for entries in private.values():
        for entry in entries:
            t=original[entry['request_id']];entry.update(original_colab_record_digest=t['record_digest'],run_identity=t['run_identity'],session_id=t['session_id'])
    return data,private,traces,len(chosen)

def run(archive,expected_archive,expected_task633b):
    from .guard import verify,inventory,safe
    verify(expected_task633b)
    receipt=read(DOCS/'package_receipt.json');root=DATA/'package_v1';pin=receipt['package_manifest_digest']
    blobs=archive_read(archive,expected_archive);tok=tokenizer(root)
    checked=validate_results(blobs,root,pin,tok=tok,require_complete=True)
    # Re-evaluate full source/span bindings with unchanged local canonical contract, not just remote labels.
    from data_pipeline.experimental.task633.pipeline import parse_response
    requests=lines(OLD_DATA/'requests.jsonl');lookup={r['request_id']:r for r in requests};contract=load_contract()
    for t in checked['outputs']:
        if t['status']=='INFERENCE_FAILED':continue
        r=lookup[t['request_id']]
        try:parsed=parse_response(t['inference']['raw_text'],r['context']['references'],contract,r['group']=='G0')
        except ContractError:
            if t['status']!='GENERATED_PARSE_FAILURE':raise ContractError('local strict parser rejected remote success')
        else:
            if parsed!=t['parsed_answer']:raise ContractError('local canonical citation parser mismatch')
    target=DATA/'imports'/expected_archive;reportdir=DOCS/'imports'/expected_archive
    if target.exists() or reportdir.exists():raise ContractError('immutable import already exists; verify it rather than reimport')
    write(target/'original_colab_results.zip',Path(archive).read_bytes())
    for name,raw in blobs.items():write(target/'raw'/name,raw)
    data,private,traces,chosen_count=pilot_data(checked['outputs'],requests,contract)
    status='BLOCKED_PILOT_HAS_FAILED_INFERENCE'
    if data is not None:
        template=(ROOT/'data_pipeline/experimental/task633/review_template.html').read_text()
        write(reportdir/'generation_review.html',template.replace('DATA_JSON',canonical(data).decode().replace('<','\\u003c')).encode())
        publish(target/'private_run_mapping.json',private);publish(target/'derived_pilot_review_dataset.json',data);publish(target/'derived_pilot_traces.json',traces)
        status='READY_24_RAW_OUTPUTS; HUMAN_REVIEW_PENDING'
    report={'original_archive_sha256':expected_archive,'source_archive_byte_identical':sha(target/'original_colab_results.zip')==expected_archive,
       'package_manifest_digest':pin,'request_coverage':checked['coverage'],'result_integrity':'PASS_BYTES_BINDINGS_TOKEN_DECODE_LOCAL_CANONICAL_CITATIONS',
       'pilot_status':status,'pilot_actual_raw_outputs':chosen_count,'pilot_selected_denominator':24,'total_run_denominator':144,
       'generation_human_reviews':0,'semantic_legal_correctness':'UNKNOWN','sft_objectives':'DEFERRED_UNTIL_ACTUAL_HUMAN_ERROR_REVIEW',
       'training_export':'BLOCKED','provenance_limit':checked['provenance_limit']}
    publish(reportdir/'import_report.json',report)
    # Supplemental seal registers the appended import, keeping initial Task633B seal/control files unchanged.
    sealpath=reportdir/'import_seal.json';pinpath=reportdir/'import_seal.sha256'
    controls={str(p.relative_to(ROOT)) for p in (sealpath,pinpath)}
    paths=inventory(ROOT)-controls
    seal={'version':'task633b-import-1','parent_task633b_digest':expected_task633b,'result_zip_sha256':expected_archive,
          'files':{p:sha(safe(ROOT,p)) for p in sorted(paths)},'training_export_eligible':False}
    publish(sealpath,seal);write(pinpath,(digest(seal)+'\n').encode())
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive');p.add_argument('--expected-archive-sha256',required=True);p.add_argument('--expected-task633b',required=True);a=p.parse_args()
    print(canonical(run(a.archive,a.expected_archive_sha256,a.expected_task633b)).decode())
