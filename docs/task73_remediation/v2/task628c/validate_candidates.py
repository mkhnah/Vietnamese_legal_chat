"""Independent read-only validator of actual 6.28C spans, lineage and semantic proposals.

Does not import the builder for validation. --reproduce is a separate comparison.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT))
import argparse
import hashlib
import json
import re
from data_pipeline.schemas.gold_annotation_v2 import span_matches,content_sha

BASE='data_pipeline/data/v2/gold/task628c';A='data_pipeline/data/v2/gold/task628a';B='data_pipeline/data/v2/gold/task628b'
PIN_B='b489e39b89b77bc575e7c7e3605520ae28ae82c4bdfd0fd3f34d8675e675f894'
FACETS={'answers_question','obligations_complete','exceptions_preserved','subjects_preserved','within_source','no_unverified_current_law_assertion'}
VERDICTS={'SUPPORTED','PARTIALLY_SUPPORTED','CONTRADICTED','UNSUPPORTED','UNKNOWN'}


def read(path):
    text=(ROOT/path).read_text()
    return [json.loads(l) for l in text.splitlines()] if path.endswith('jsonl') else json.loads(text)


def source_inputs():
    return {'annotations':read(A+'/annotation_candidates.jsonl'),'propositions':read(A+'/proposition_candidates.jsonl'),
      'claims':read(A+'/claim_review_candidates.jsonl'),'atoms':read(B+'/atomic_claim_candidates.jsonl'),
      'conclusions':read(A+'/conclusion_review_candidates.jsonl'),'pilots':read(B+'/pilot_benchmark_candidates.jsonl'),
      'cases':{r['case_id']:r for r in read('data_pipeline/data/v2/evidence/task628/regression_cases.jsonl')},
      'sources':{r['record_id']:r for name in ['parsed_legal_articles','parsed_legal_supplements'] for r in read('data_pipeline/data/02_cleaned/'+name+'.jsonl')},
      'units':{r['evidence_id']:r for r in read('data_pipeline/data/v2/evidence/task628/approved_only/evidence_units.jsonl')},
      'blocklist':read(B+'/future_sft_source_blocklist.json')}


def artifacts():
    return {name:read(BASE+'/'+name) for name in ['corrected_annotation_candidates.jsonl','corrected_proposition_candidates.jsonl',
      'semantic_requirement_candidates.json','corrected_claim_candidates.jsonl','original_claim_review_proposals.jsonl',
      'conclusion_assessment_proposals.jsonl','rewritten_pilot_benchmark_candidates.jsonl','pilot_answer_proposals.jsonl',
      'pilot_dependency_leakage_report.json','candidate_lineage_mapping.json','semantic_remediation_report.json']}


def validate(data,old):
    errors=[]
    def need(value,label):
        if not value:errors.append(label)
    def binding(ref):
        rid=ref['source_record_id'];text=old['sources'][rid]['full_content'];s=ref['source_span']
        need(span_matches(text,s,ref['quote']),'source_span')
        need(ref['source_sha256']==content_sha(text),'source_sha256')
        u=old['units'][ref['evidence_id']]
        need(u['source_record_id']==rid and u['evidence_span']['start']<=s['start']<s['end']<=u['evidence_span']['end'],'source_evidence_container')
    ann=data['corrected_annotation_candidates.jsonl'];props=data['corrected_proposition_candidates.jsonl'];claims=data['corrected_claim_candidates.jsonl']
    original_reviews=data['original_claim_review_proposals.jsonl'];co=data['conclusion_assessment_proposals.jsonl'];pilot=data['rewritten_pilot_benchmark_candidates.jsonl']
    requirements=data['semantic_requirement_candidates.json'];req=requirements['facets'];bundles=requirements['bundles']
    need([len(ann),len(props),len(original_reviews),len(claims),len(co),len(pilot)]==[10,32,54,55,21,8],'inventory_counts')
    need(not requirements['gold_denominator_verified'],'unapproved_gold_denominator')
    reqids={r['facet_id'] for r in req};need(len(reqids)==len(req),'duplicate_semantic_facet')
    need({r['facet_id'] for r in req if r['question_id']=='AUDIT6-01'}=={'E'+str(i) for i in range(1,12)},'education_11_facets')
    need({'L1_ACTOR','L1_RIGHT','L1_AGREEMENT','L1_INTEREST','L2_ACTOR','L2_DUTY','L2_DAYS','L2_CIVIC','L2_DURATION','L2_CAP','L2_RETURN','L2_EXCEPTION','L3_CONDITION','L3_RIGHT','L3_MIN'}<=reqids,'labor_required_facets')
    need({'C1_CONDITION','C1_PAPERS','C1_PROCEDURE','C1_PAY','C2_DEBT','C2_GUARANTEE','C2_JOINT','C2_DUE','C2_NONPAY','C3_RECEIPT','C3_OR','C3_REGISTER','C3_LAW'}<=reqids,'civil_required_facets')
    for r in req:
        binding(r['source']);need(not r['gold_denominator_member'] and not r['independent_rule'],'facet_promoted_to_gold')
        need(set(r['requires_facets'])<=reqids,'missing_dependency_facet')
    edu=[b for b in bundles if b['question_id']=='AUDIT6-01'];need(len(edu)==4,'education_four_bundles')
    need([b['facet_ids'] for b in edu]==[['E1','E2','E3'],['E4','E5','E6','E7'],['E8','E9','E10'],['E11']],'education_bundle_facets')
    for b in bundles:
        binding(b['source']);need(b['complete_only_if_all_facets_preserved'] and b['independent_rule_count'] is None,'bundle_not_rule_count')
        need(set(b['facet_ids'])<=reqids,'bundle_missing_facet')
        if b['connective']:binding(b['connective'])
    labor2=next(b for b in bundles if b['bundle_id']=='AUDIT6-10-SEMANTIC-BUNDLE-2')
    need(any(r.get('operator')=='EXCEPTS' and r.get('from')=='L2_EXCEPTION' and r.get('to')=='L2_DUTY' and r.get('outside_clause2_scope')=='NEEDS_REVIEW' for r in labor2['logical_constraints']),'exception_scope')
    civil2=next(b for b in bundles if b['bundle_id']=='AUDIT6-15-SEMANTIC-BUNDLE-2')
    need(any(r.get('operator')=='AND' and set(r.get('facets',[]))=={'C2_DEBT','C2_GUARANTEE','C2_DUE','C2_NONPAY'} for r in civil2['logical_constraints']),'civil_conditional_liability')
    op={r['proposition_id']:r for r in old['propositions']}
    need({p['original_proposition']['proposition_id'] for p in props}==set(op),'proposition_lineage_coverage')
    ids={p['corrected_proposition_id']:p for p in props}
    for p in props:
        o=p['original_proposition'];need(o==op[o['proposition_id']],'original_prop_modified')
        need(p['text']==o['text'] and p['source_span']==o['source_span'],'prop_span_lineage')
        need(not p['independent_rule'],'prop_independent_rule')
        if o['proposition_type']=='DEADLINE':need(p['proposition_type']=='CONDITION','duration_not_deadline')
        if o['proposition_type']=='PROCEDURE':need(p['proposition_type']=='GENERAL_RULE','registration_timing_role')
        if o['proposition_type']=='AMOUNT':need(p['semantic_role']=='SEMANTIC_FACET_ALIAS' and p['alias_of_corrected_proposition_id'] in ids,'amount_double_count')
    oa={r['annotation_id']:r for r in old['annotations']}
    for a in ann:
        need(a['original_annotation']==oa[a['original_annotation']['annotation_id']],'original_annotation_modified')
        need(not a['gold_denominator_verified'] and a['answer'] is None,'annotation_fake_answer_or_denominator')
        if a['question_id']=='SCOPE-CLAUSE':
            need(len(a['required_evidence_candidates'])==1 and old['units'][a['required_evidence_candidates'][0]]['clause_id'].endswith('CLAUSE-1'),'clause_not_article_scope')
        if a['question_id']=='SCOPE-POINT':
            need('parent_lead_in' in a,'point_missing_parent')
            if a.get('parent_lead_in'):binding(a['parent_lead_in'])
            u=old['units'][a['required_evidence_candidates'][0]]
            need(u['ast_node_id'].endswith('ART-2::CLAUSE-4::POINT-a') and 'khoản 4' in a['question_text'],'point_identity')
        if a['question_id'] in {'SCOPE-CONDITIONS','SCOPE-EXCEPTIONS','SCOPE-RIGHTS','SCOPE-PRACTICAL','SCOPE-UNRESOLVED'}:
            need(not a['required_evidence_candidates'] and a['clarification_proposal'] and a['abstention_proposal'],'clarification_missing')
    oldatoms={r['atomic_claim_id']:r for r in old['atoms']};oldclaims={r['claim_id']:r for r in old['claims']}
    need({r['original_atomic_candidate']['atomic_claim_id'] for r in claims}==set(oldatoms),'atomic_lineage_coverage')
    need({r['original_claim_id'] for r in original_reviews}==set(oldclaims),'original_claim_coverage')
    for r in original_reviews:need(r['original_claim']==oldclaims[r['original_claim_id']],'original_claim_modified')
    for r in claims:
        original=r['original_atomic_candidate'];need(original==oldatoms[original['atomic_claim_id']],'old_atomic_modified')
        answer=old['cases'][r['case_id']]['answer']
        need(r['answer_sha256']==content_sha(answer) and span_matches(answer,r['answer_span'],r['claim_text']),'answer_span_or_sha')
        need(r['answer_span']==original['answer_span'] and r['parent_context_span']==original['context_answer_span'] and r['parent_context_text']==original['context_text'],'parent_lineage')
        need(r['classification']=='UNKNOWN' and r['human_decision'] is None and not r['approval_receipts'],'fake_claim_gold')
        if r['semantic_role'] in {'COMPOUND_CLAIM','SEMANTIC_FACET','CONTEXT_DEPENDENT_CLAIM'}:need(not r['independently_atomic_proposal'],'compound_claim_atomic')
        need(set(r['assessment_proposals'])=={'local_claim_correctness','contextual_validity','dependency_satisfaction','source_relevance','completeness','unsupported_additions','contradiction'},'claim_dimensions')
        for v in r['assessment_proposals'].values():need(v['proposed_classification'] in VERDICTS,'unknown_verdict_enum')
        for component in r['semantic_components']:
            need(span_matches(r['claim_text'],component['relative_span'],component['answer_quote']),'component_answer_span')
            binding(component['source']);need(not component['independent_gold_claim'],'component_fake_gold')
        # Verify separation using content and exact parent context, not fixture names.
        if 'hoàn trả' in r['claim_text'] and '02 tháng' in r['parent_context_text']:
            need(r['assessment_proposals']['local_claim_correctness']['proposed_classification']=='SUPPORTED','repayment_local_correctness')
            need(r['assessment_proposals']['contextual_validity']['proposed_classification']=='CONTRADICTED','wrong_limit_parent_context')
        if 'Việc ứng lương do hai bên thỏa thuận và không tính lãi' in r['claim_text']:
            need(r['assessment_proposals']['local_claim_correctness']['proposed_classification']=='SUPPORTED','paraphrase_local_support')
            need(r['assessment_proposals']['completeness']['proposed_classification']=='PARTIALLY_SUPPORTED','paraphrase_incomplete_scope')
        for o in r['comparison_observations']:
            need(span_matches(answer,o['answer_span'],o['answer_quote']),'comparison_answer_span')
            if o['source']:binding(o['source'])
    for r in co:
        need(set(r['six_facets'])==FACETS,'six_conclusion_facets')
        need(all(v['proposed_classification'] in VERDICTS for v in r['six_facets'].values()),'conclusion_verdict_enum')
        need(r['classification']=='UNKNOWN' and not r['training_eligible'] and r['human_decision'] is None,'fake_conclusion_gold')
        answer=old['cases'][r['case_id']]['answer'];need(r['answer']==answer and r['answer_sha256']==content_sha(answer),'conclusion_answer_lineage')
        obs=r['semantic_assessment_proposal']['comparison_observations']
        if 'tối đa không quá 02 tháng' in answer:need(any(x['source_facet_id']=='L2_CAP' and x['proposed_classification']=='CONTRADICTED' for x in obs),'wrong_limit_undetected')
        if 'từ 01 ngày trở lên' in answer:need(r['semantic_alias']=='WRONG_DURATION_THRESHOLD','duration_alias_missing')
        if not answer:need(not r['source_complete_candidate'] and all(v['proposed_classification']=='UNKNOWN' for v in r['six_facets'].values()),'empty_answer_blessed')
    oldpilots={r['benchmark_id']:r for r in old['pilots']};blocked=set(old['blocklist']['future_sft_blocked_source_ids'])
    need(len(blocked)==414,'blocklist_changed')
    for p in pilot:
        need(p['original_pilot']==oldpilots[p['original_pilot']['benchmark_id']],'pilot_original_lineage')
        need(p['source_record_ids']==p['original_pilot']['source_record_ids'] and set(p['source_record_ids'])<=blocked,'pilot_source_reservation')
        need(p['answer'] is None and p['review_status']=='DRAFT' and not p['current_law_certification'],'pilot_answer_or_current_law')
        need(p['question_text']!=p['original_pilot']['question_text'],'pilot_not_rewritten')
        for lead in p['required_context_candidates']:binding(lead)
        if p['primary_question_type']=='POINT_SPECIFIC':need(bool(p['required_context_candidates']) and 'bất động sản' not in p['question_text'].casefold(),'point_answer_leak_or_parent_missing')
    leak=data['pilot_dependency_leakage_report.json']
    need(not leak['independent_unseen_certified'] and not leak['release_allowed'],'false_independent_unseen')
    need(not leak['additional_source_ids'] and leak['blocklist_source_count']==414,'pilot_added_unreserved_source')
    need(len(leak['dependency_reviews'])==8 and all(not r['dependency_closure_complete'] for r in leak['dependency_reviews']),'unresolved_dependency_claimed_complete')
    report=data['semantic_remediation_report.json'];need(not report['gold_data_ready'] and not report['training_export_allowed'],'training_gate_open')
    for key,expected in [('annotations',10),('propositions',32),('original_claims',54),('atomic_candidates',55),('conclusions',21),('pilots',8)]:
        need(len(data['candidate_lineage_mapping.json'][key])==expected,'lineage_mapping_'+key)
    return errors


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--reproduce',action='store_true');args=parser.parse_args()
    manifest=read(BASE+'/task628c_manifest.json');errors=[]
    if hashlib.sha256((ROOT/B/'task628b_release_manifest.json').read_bytes()).hexdigest()!=PIN_B:
        errors.append('untrusted_prior_release_manifest')
    for ref in manifest['inputs']:
        if hashlib.sha256((ROOT/ref['path']).read_bytes()).hexdigest()!=ref['sha256']:errors.append('input_hash:'+ref['path'])
    for path,sha in manifest['artifact_sha256'].items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=sha:errors.append('artifact_hash:'+path)
    data=artifacts();old=source_inputs();errors+=validate(data,old)
    # Re-run existing leakage implementation independently against actual rewritten questions.
    from data_pipeline.schemas.gold_annotation_v2 import load_context
    from data_pipeline.utils.gold_benchmark_v2 import comparison_inventory,check_leakage
    c=load_context();inventory,missing=comparison_inventory(c)
    inventory += [{'split':'task628a_drafts','id':r['benchmark_id'],'question':r['question_text'],'source_record_ids':r['source_record_ids']} for r in read(A+'/benchmark_candidates.jsonl')]
    leak=check_leakage(data['rewritten_pilot_benchmark_candidates.jsonl'],inventory,missing)
    saved=data['pilot_dependency_leakage_report.json']
    if leak['findings']!=saved['findings'] or not leak['leakage_clear']:errors.append('pilot_leakage_recomputation')
    gate=read(A+'/quality_gate_report.json')
    if gate['training_export_allowed'] or gate['gold_data_ready']:errors.append('old_gate_opened')
    reproduce=None
    if args.reproduce:
        import remediate_candidates
        outputs=remediate_candidates.build();reproduce=all((ROOT/p).read_bytes()==b for p,b in outputs.items())
        if not reproduce:errors.append('reproduction_mismatch')
    print(json.dumps({'success':not errors,'errors':errors,'counts':data['semantic_remediation_report.json']['counts'],
       'artifact_hashes_checked':len(manifest['artifact_sha256']),'input_hashes_checked':len(manifest['inputs']),
       'byte_identical_reproduction':reproduce,'pilot_leakage_clear':leak['leakage_clear'],'gold_data_ready':False,'training_export_allowed':False},indent=2))
    return int(bool(errors))


if __name__=='__main__':raise SystemExit(main())
