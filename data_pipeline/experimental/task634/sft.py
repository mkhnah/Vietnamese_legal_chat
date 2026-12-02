"""Error-objective draft assembler. Current protection explicitly blocks generation."""
from .common import *
from .benchmark import source_eligibility
from .audit import normalized,similarity
OBJECTIVES={'STRUCTURED_OUTPUT','GROUNDING','CITATION_SELECTION','CLARIFICATION','ABSTENTION','PRACTICAL_REASONING'}
def assemble(plan,contract,protection,protection_pin,history):
    if digest(protection)!=protection_pin:raise ContractError('protection expected digest mismatch')
    source_eligibility(plan['source_ids'],plan['reviewed_closure'],protection)
    if plan['primary_objective'] not in OBJECTIVES:raise ContractError('unknown training objective')
    if any(normalized(plan['question'])==normalized(r['question']) or similarity(plan['question'],r['question'])>=.7 for r in history if r['question']):raise ContractError('development/historical lexical overlap; semantic review separately required')
    if plan.get('semantic_independence_status')!='REVIEWED_CLEAR' or not plan.get('semantic_review_receipt_sha256'):raise ContractError('no semantic independence review')
    refs=[];context=[]
    for i,eid in enumerate(plan['evidence_ids'],1):
        unit=contract['evidence'].get(eid)
        if not unit or unit['span']['source_id'] not in plan['source_ids']:raise ContractError('source evidence mapping')
        sp=unit['span'];src=contract['sources'][sp['source_id']];label='S'+str(i)
        refs.append({'label':label,**sp});context.append(f'[{label}] {src["document_number"]} · {sp["source_id"]}\n'+src['text'][sp['start']:sp['end']])
    if not refs:raise ContractError('explicit support/clarification/abstention rationale evidence required')
    answer=plan['proposed_structured_answer']
    from data_pipeline.experimental.task633b.recovery_v2.portable.core import parse_response
    checked=parse_response(canonical(answer).decode(),refs)
    if not checked['technical_citation_valid']:raise ContractError('draft citation label not in context')
    messages=[{'role':'system','content':plan['proposed_system_prompt']},{'role':'user','content':'CÂU HỎI\n'+plan['question']+'\nNGUỒN SNAPSHOT\n'+'\n\n'.join(context)},{'role':'assistant','content':canonical(answer).decode()}]
    return {'version':'task634-sft-draft-1','messages':messages,'metadata':{'sample_id':'SFT634-DRAFT-'+digest(messages)[:24],'primary_objective':plan['primary_objective'],'source_record_ids':plan['source_ids'],'dependency_component_ids':plan['reviewed_closure']['component_ids'],'protection_digest':protection_pin,'semantic_review_receipt_sha256':plan['semantic_review_receipt_sha256'],'is_gold':False,'review_status':'AI_DRAFT_REQUIRES_PAYLOAD_REVIEW','training_export_eligible':False,'reviewer_provenance':None}}
