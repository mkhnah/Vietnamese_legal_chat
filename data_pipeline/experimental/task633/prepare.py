"""Prepare 144 real-token-budgeted generation requests, not generated answers."""
import time
from .common import *
from .guard import historical
from .pipeline import QwenTokenizer,config,assemble_generation,messages,SYSTEM
from data_pipeline.experimental.task631b.runner import validate_saved_trace,CONFIG
from data_pipeline.experimental.task631b.runtime import DATA as OLD

def prepare():
    preflight=historical();contract=load_contract();tok=QwenTokenizer();cfg=config()
    originals={q['question_id']:q for q in lines(ROOT/'data_pipeline/data/v2/experiments/task631/development/candidates.jsonl')}
    queries=lines(FREEZE/'approved_development.jsonl');fm=read(FREEZE/'manifest.json');rm=read(OLD/'runs/diagnostic_v2/run_manifest.json')
    if len(queries)!=24 or fm['accepted_count']!=24:raise ContractError('reviewed development inventory')
    publish(DATA/'generation_config.json',cfg);write_bytes(DATA/'system_prompt.txt',SYSTEM.encode())
    requests=[];started=time.perf_counter();mappings={};chunksets={};budgets=[]
    for strategy in ('fixed','structure'):
        chunksets[strategy]={r['chunk_id']:r for r in lines(OLD/'chunks'/strategy/'chunks.jsonl')}
    for g,e in cfg['modes'].items():
        for q in queries:
            parent=originals[q.get('parent_question_id',q['question_id'])]
            if parent['question']!=q['question']:raise ContractError('changed query requires new retrieval')
            reuse=None
            if e is None:
                context=assemble_generation(q['question'],[],contract,tok,cfg)
            elif e=='ORACLE':
                context=assemble_generation(q['question'],[],contract,tok,cfg,oracle_spans=q['canonical_evidence'])
            else:
                strategy='fixed' if e in ('E1','E3') else 'structure'
                path=OLD/'runs/diagnostic_v2'/e/(parent['question_id']+'.json');trace=read(path);validate_saved_trace(trace,rm,parent)
                if trace['status']!='OK' or trace['experiment']!=e:raise ContractError('historical retrieval unavailable')
                ranked=[chunksets[strategy][r['chunk_id']] for r in trace['retrieved']]
                context=assemble_generation(q['question'],ranked,contract,tok,cfg)
                reuse={'trace':str(path.relative_to(ROOT)),'sha256':sha(path),'experiment':e,'depth':CONFIG['depth'],'query_hash':text_hash(q['question'])}
            row={'request_id':g+'-'+q['question_id'],'group':g,'question_id':q['question_id'],'payload_digest':q['payload_digest'],
                 'config_digest':digest(cfg),'messages':messages(q['question'],context['text']),'context':context,'retrieval_reuse':reuse,
                 'oracle_evidence_role':None if e!='ORACLE' else ('ANSWER_SUPPORT' if q['answerability']=='ANSWERABLE' else q['answerability']+'_RATIONALE_NOT_ANSWER_SUPPORT'),
                 'status':'PREPARED_NOT_GENERATED','training_export_eligible':False}
            row['request_digest']=digest(row);requests.append(row)
            budgets.append({'request_id':row['request_id'],'group':g,**context['budget'],'skipped_bundles':sum(x['status']!='INCLUDED' for x in context['events'])})
        print(g,'prepared24',flush=True)
    publish(DATA/'requests.jsonl',requests,jsonl=True)
    publish(DATA/'token_budget_rows.json',budgets)
    report={'status':'PASS_ACTUAL_PINNED_QWEN_TOKENIZER_ONLY; MODEL_RUNTIME_BLOCKED','requests':len(requests),
            'groups':{g:24 for g in cfg['modes']},'all_within_configured_budget':all(b['within_budget'] for b in budgets),
            'maximum_context_tokens':max(b['evidence_context_tokens'] for b in budgets),'maximum_prompt_tokens':max(b['prompt_tokens'] for b in budgets),
            'maximum_total_sequence_allowance':max(b['total_sequence_allowance'] for b in budgets),'max_new_tokens':cfg['max_new_tokens'],
            'tokenizer_identity':tok.identity,'reference_answers_or_facets_in_model_input':False,'model_architectural_limit':'NOT_VERIFIED_MISSING_MODEL_CONFIG',
            'elapsed_seconds':time.perf_counter()-started,'actual_generated_answers':0,'preflight':preflight,'training_export_eligible':False}
    publish(DOCS/'context_budget_verification.json',report)
    return report

if __name__=='__main__':print(canonical(prepare()).decode())
