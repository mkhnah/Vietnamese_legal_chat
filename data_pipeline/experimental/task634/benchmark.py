"""Fail-closed draft contracts/generation eligibility, never grant Gold or authorize SFT."""
from .common import *
from .audit import normalized,similarity
TYPES={'DIRECT_FACTUAL','RIGHTS_OBLIGATIONS','CONDITIONS','EXCEPTIONS','MULTI_CLAUSE','MULTI_SOURCE','PRACTICAL','NUMERIC_TEMPORAL','CLARIFICATION','UNANSWERABLE'}
FIELDS={'question_id','domain','question_type','answerability','question','reference_answer','canonical_evidence_ids','required_facets','actors','conditions','exceptions','numerical_temporal_constraints','dependencies','snapshot_identity','review_status','provenance','leakage_status','source_ids','is_gold','training_export_eligible'}
def validate_candidate(r,c):
    if not isinstance(r,dict) or set(r)!=FIELDS:raise ContractError('benchmark exact schema')
    if r['domain'] not in {'labor','education','housing'} or r['question_type'] not in TYPES or r['answerability'] not in {'ANSWERABLE','CLARIFICATION','UNANSWERABLE'}:raise ContractError('benchmark enum')
    if r['review_status']!='AI_DRAFT' or r['is_gold'] is not False or r['training_export_eligible'] is not False:raise ContractError('draft cannot self-promote authority')
    for k in ['question_id','question','reference_answer','snapshot_identity']:
        if not isinstance(r[k],str) or not r[k].strip():raise ContractError('empty benchmark '+k)
    for k in ['canonical_evidence_ids','required_facets','actors','conditions','exceptions','numerical_temporal_constraints','dependencies','source_ids']:
        if not isinstance(r[k],list):raise ContractError('list field '+k)
    if not isinstance(r['provenance'],dict) or not isinstance(r['leakage_status'],dict):raise ContractError('review metadata')
    if not r['source_ids'] or len(set(r['source_ids']))!=len(r['source_ids']) or any(s not in c['sources'] for s in r['source_ids']):raise ContractError('source admission')
    if c['sources'][r['source_ids'][0]]['domain']!=r['domain']:raise ContractError('primary source/domain mismatch')
    if r['snapshot_identity']!=digest(c['input_hashes']):raise ContractError('snapshot identity')
    if not r['canonical_evidence_ids'] or len(set(r['canonical_evidence_ids']))!=len(r['canonical_evidence_ids']):raise ContractError('evidence or rationale IDs required, including unanswerable')
    for e in r['canonical_evidence_ids']:
        if e not in c['evidence'] or c['evidence'][e]['span']['source_id'] not in r['source_ids']:raise ContractError('evidence mapping')
    if r['question_type']=='MULTI_SOURCE' and len(r['source_ids'])<2:raise ContractError('multi-source requires actual two-source evidence')
    if r['answerability']=='ANSWERABLE' and not r['required_facets']:raise ContractError('answer facets required')
    if r['provenance'].get('human_reviewer') is not None or r['provenance'].get('independent_reviewed') is not False:raise ContractError('generator may not invent human provenance')
    return r

def source_eligibility(ids,closure,protection):
    # Closure must be externally reviewed and pinned before use; this primitive only verifies supplied structure.
    if protection.get('prohibits_new_sft_candidates') is not False or protection.get('question_reference_freeze')!='REVIEWED_AND_PINNED':raise ContractError('benchmark protection not ready for SFT expansion')
    if closure.get('status')!='REVIEWED_COMPLETE' or not closure.get('receipt_sha256') or not closure.get('reviewer_authority_reference'):raise ContractError('no reviewed closure authority')
    components=set(closure['source_ids'])
    if not set(ids)<=components or components&set(protection['sft_exclusion_ids']):raise ContractError('missing closure or protected source')
    return {'status':'STRUCTURAL_ELIGIBILITY_ONLY','training_export_eligible':False}

def draft_from_reviewed_plan(plan,c,protection):
    """Candidate assembler, no model/download side effects; plans contain explicit author-written Q/A/facets."""
    if protection.get('version')!='task634-protection-reservation-1' or protection.get('corpus_hash')!=c['corpus_hash']:raise ContractError('benchmark source reservation/contract mismatch')
    if not plan['source_ids'] or not set(plan['source_ids'])<=set(protection['benchmark_reserved_source_ids']):raise ContractError('benchmark sources must be reserved before authoring')
    # Benchmark drafting precedes its human freeze; only SFT expansion requires the completed benchmark freeze.
    row={k:plan[k] for k in FIELDS if k not in {'question_id','review_status','is_gold','training_export_eligible','snapshot_identity','provenance'}}
    row.update(question_id='DRAFT634-'+digest(row)[:24],review_status='AI_DRAFT',is_gold=False,training_export_eligible=False,snapshot_identity=digest(c['input_hashes']),provenance={'generator':'task634-reviewed-plan-assembler-1','human_reviewer':None,'independent_reviewed':False})
    return validate_candidate(row,c)
