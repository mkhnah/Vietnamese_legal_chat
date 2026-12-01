"""Read-only ND81 rank/bundle/header/parent analysis; never edits prepared contexts."""
from .common import *
from data_pipeline.experimental.task633.pipeline import QwenTokenizer,evidence_text,budget,config
from data_pipeline.experimental.task631.context import assemble,compact
from data_pipeline.experimental.task631.metrics import full,length

def diagnose():
    prior();q=next(q for q in lines(FREEZE/'approved_development.jsonl') if q['question_id']=='DEV631-92ef92886e6d4647ce5c3288')
    requests=[r for r in lines(OLD_DATA/'requests.jsonl') if r['question_id']==q['question_id']]
    contract=load_contract();tok=QwenTokenizer();cfg=config();out={}
    for r in requests:
        if not r['retrieval_reuse']:continue
        trace=read(ROOT/r['retrieval_reuse']['trace']);strategy='fixed' if r['group'] in ('G1','G2') else 'structure'
        chunks={c['chunk_id']:c for c in lines(ROOT/f'data_pipeline/data/v2/experiments/task631b/chunks/{strategy}/chunks.jsonl')}
        selected=[];target=[]
        for rank,item in enumerate(trace['retrieved'],1):
            c=chunks[item['chunk_id']];event=r['context']['events'][rank-1]
            if event['chunk_id']!=c['chunk_id']:raise ContractError('rank/event mapping drift')
            if event['status']=='INCLUDED':selected.append({'rank':rank,'chunk_id':c['chunk_id']})
            if any(s['source_id']==q['canonical_evidence'][0]['source_id'] for s in c['spans']):
                rawtext,_=evidence_text(c['spans'],contract);restored=assemble([c],contract,tok,10**9,True)
                text,_=evidence_text(restored['spans'],contract)
                bodies=[contract['sources'][s['source_id']]['text'][s['start']:s['end']] for s in compact(restored['spans'])]
                # Exact observed difference includes header/separator token-boundary effects.
                target.append({'retrieved_rank':rank,'chunk_id':c['chunk_id'],'raw_spans':c['spans'],'bundle_spans':restored['spans'],
                   'raw_contains_required_evidence':bool(full(q['canonical_evidence'],c['spans'])),
                   'restored_contains_required_evidence':bool(full(q['canonical_evidence'],restored['spans'])),
                   'raw_rendered_qwen_tokens':tok.count(rawtext),'restored_bundle_qwen_tokens':tok.count(text),
                   'parent_restoration_delta_qwen_tokens':tok.count(text)-tok.count(rawtext),
                   'parent_restoration_extra_canonical_characters':length(restored['spans'])-length(c['spans']),
                   'synthetic_headers_and_boundary_delta_tokens':tok.count(text)-tok.count('\n\n'.join(bodies)),
                   'restoration_events':restored['events'],'frozen_assembly_event':event,
                   'bundle_alone_budget':budget(q['question'],text,tok,cfg)})
        out[r['group']]={'request_digest':r['request_digest'],'context_digest':digest(r['context']),
          'required_evidence':q['canonical_evidence'],'raw_retrieved_source_candidates':target,
          'included_retrieval_rank_order':selected,'final_rendered_canonical_order':r['context']['spans'],
          'context_budget':r['context']['budget'],'complete_annotated_evidence':bool(full(q['canonical_evidence'],r['context']['spans'])),
          'overflow':r['context']['overflow']}
    return {'question_id':q['question_id'],'question':q['question'],'groups':out,'contexts_modified':False,
       'ordering':'greedy inclusion in frozen retrieved order; rendering compact sorts source ID/hash and canonical offsets',
       'ablation_only_proposal':'new version, distinguish whitespace-only gaps from legal parent expansion; compare minimal dependency-closed bundle vs frozen whole-bundle restoration and alternate budgets; review semantics first; do not alter primary144 inputs',
       'semantic_correctness':'NOT_INFERRED_FROM_INTERVAL_COVERAGE','generation_errors':'UNKNOWN_NO_OUTPUTS'}

if __name__=='__main__':publish(DOCS/'nd81_context_diagnosis.json',diagnose())
