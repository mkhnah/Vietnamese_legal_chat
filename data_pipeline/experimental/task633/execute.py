"""Future actual inference entrypoint; never synthesizes answers when runtime is blocked."""
import argparse
from .common import *
from .guard import check
from .pipeline import QwenTokenizer,config,parse_response
from .runtime import LocalBaseModel

def run(model_path,model_manifest,expected_model_manifest,expected_repository_manifest,run_name):
    import re
    if not re.fullmatch('[a-z0-9_]+',run_name):raise ContractError('unsafe generation run name')
    check(expected_repository_manifest)
    cfg=read(DATA/'generation_config.json')
    if cfg!=config():raise ContractError('prompt/decoding configuration changed')
    out=DATA/'runs'/run_name
    if out.exists():raise ContractError('fresh immutable generation output required')
    tok=QwenTokenizer();contract=load_contract();requests=lines(DATA/'requests.jsonl')
    # Model load happens only after all artifact/backend checks; no BGE model is loaded here.
    model=LocalBaseModel(model_path,model_manifest,expected_model_manifest)
    identity={'config_digest':digest(cfg),'requests_sha256':sha(DATA/'requests.jsonl'),'model_artifact_manifest_digest':expected_model_manifest,
              'tokenizer_identity_digest':digest(tok.identity),'runtime':model.readiness,
              'per_call_generation_overrides':{'do_sample':False,'num_beams':1,'max_new_tokens':cfg['max_new_tokens'],
                   'seed':cfg['seed'],'pad_token_id':tok.tokenizer.pad_token_id,'eos_token_id':tok.tokenizer.eos_token_id},
              'training_export_eligible':False}
    publish(out/'run_manifest.json',identity)
    for q in requests:
        if q['request_digest']!=digest({k:v for k,v in q.items() if k!='request_digest'}):raise ContractError('request tampered')
        if tok.prompt_count(q['messages'])!=q['context']['budget']['prompt_tokens']:raise ContractError('actual chat template/token count changed')
        actual=model.generate(q['messages'],tok,cfg)
        trace={'request_id':q['request_id'],'request_digest':q['request_digest'],'question_id':q['question_id'],'group':q['group'],
               'run_identity':digest(identity),'generation_called':True,'inference':actual,'human_review_status':'PENDING','legal_correctness':'UNKNOWN','training_export_eligible':False}
        try:
            trace['response']=parse_response(actual['raw_text'],q['context']['references'],contract,no_rag=q['group']=='G0')
            trace['status']='GENERATED'
        except ContractError as e:
            trace['status']='GENERATED_PARSE_FAILURE';trace['parse_error']=str(e)
        trace['trace_integrity']=digest(trace);publish(out/(q['request_id']+'.json'),trace)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('model-path','model-manifest','expected-model-manifest','expected-repository-manifest','run-name'):p.add_argument('--'+key,required=True)
    a=p.parse_args();print(run(a.model_path,a.model_manifest,a.expected_model_manifest,a.expected_repository_manifest,a.run_name))
