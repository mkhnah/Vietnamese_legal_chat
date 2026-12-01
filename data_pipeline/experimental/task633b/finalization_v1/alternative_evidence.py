"""Supplemental annotation-gap investigation; primary annotations/scores remain immutable."""
from .common import *
from data_pipeline.experimental.task631.metrics import full

def run():
    requests=lines(OLD_DATA/'requests.jsonl');contract=load_contract();records=[]
    for r in requests:
        if r['question_id']!='DEV631-92ef92886e6d4647ce5c3288' or r['group'] not in ('G3','G4'):continue
        sid='DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-2::ART-19';source=contract['sources'][sid];text=source['text']
        start=text.index('Giấy xác nhận khuyết tật');end=text.index(';',start)+1;span={'source_id':sid,'source_hash':source['source_hash'],'start':start,'end':end};quote=text[start:end]
        if not full([span],r['context']['spans']) or quote not in r['context']['text']:raise ContractError('alternative quote not actually supplied')
        labels=[ref['label'] for ref in r['context']['references'] if full([span],[ref['span']])]
        records.append({'request_id':r['request_id'],'canonical_primary_coverage':0.0,'alternative_support_candidate':{'source_span':span,'quote':quote,'covering_input_citation_labels':labels,
            'exact_quote_in_model_context':True,'status':'AI_PROPOSED_ALTERNATIVE_SUPPORT_NEEDS_HUMAN_REVIEW',
            'interpretation':'Article19 ties disability certification to Article15 clause2, so lack of the Article15 annotated span does not establish absence of all supporting evidence.'},
            'semantic_grounding_verdict':'UNKNOWN_PENDING_HUMAN_REVIEW','primary_scores_or_annotation_changed':False,
            'triage_caveat':'RETRIEVAL_CONTEXT_INSUFFICIENCY and UNSUPPORTED_CLAIM_CANDIDATE in the primary automatic ledger are annotation-based screens, not established semantic errors.'})
    result={'version':'task633b-alternative-support-investigation-1','primary_analysis_sha256':sha(DATA/'analysis_summary.json'),'records':records,
       'conclusion':'Do not use canonical interval coverage alone as semantic completeness or treat these2 outputs as demonstrated hallucinations. Review actual Article19 support and cited labels; preserve original primary annotations.'}
    publish(DATA/'alternative_evidence_audit.json',result);return result
if __name__=='__main__':print(canonical(run()).decode())
