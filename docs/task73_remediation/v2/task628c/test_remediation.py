"""Real snapshot negative mutations; proposals never authenticate human approval."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import copy
import json
import unittest
import remediate_candidates as b
import validate_candidates as v


class RemediationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        outputs=b.build()
        cls.data={p.split('/')[-1]:[json.loads(l) for l in raw.decode().splitlines()] if p.endswith('jsonl') else json.loads(raw)
                  for p,raw in outputs.items() if p.startswith(b.BASE+'/') and not p.endswith('task628c_manifest.json')}
        cls.old=v.source_inputs();cls.req=cls.data['semantic_requirement_candidates.json']['facets']
        cls.source_answers={q:cls.old['sources'][next(a['source_record_ids'][0] for a in cls.old['annotations'] if a['question_id']==q)]['full_content']
                            for q in ['AUDIT6-01','AUDIT6-10','AUDIT6-15']}

    def mutate(self,name,action):
        data=dict(self.data);data[name]=copy.deepcopy(data[name]);action(data[name]);return v.validate(data,self.old)

    def test_independent_real_artifact_validation(self):self.assertEqual(v.validate(self.data,self.old),[])
    def test_full_sources_are_only_candidates(self):
        for q,a in self.source_answers.items():
            r=b.assess(a,q,self.req);self.assertTrue(r['source_complete_candidate']);self.assertFalse(r['gold_denominator_verified'])
    def test_missing_education_relation(self):
        a=self.source_answers['AUDIT6-01'].replace('nhằm phát huy','đồng thời phát huy')
        self.assertFalse(b.assess(a,'AUDIT6-01',self.req)['source_complete_candidate'])
    def test_labor_duration_label(self):
        p=next(x for x in self.data['corrected_proposition_candidates.jsonl'] if x['original_proposition']['proposition_type']=='DEADLINE')
        self.assertEqual(p['proposition_type'],'CONDITION')
    def test_amount_not_counted_twice(self):
        p=next(x for x in self.data['corrected_proposition_candidates.jsonl'] if x['original_proposition']['proposition_type']=='AMOUNT')
        self.assertEqual(p['semantic_role'],'SEMANTIC_FACET_ALIAS');self.assertTrue(p['alias_of_corrected_proposition_id'])
    def test_wrong_limit_repayment_local_vs_context(self):
        r=next(x for x in self.data['corrected_claim_candidates.jsonl'] if 'hoàn trả' in x['claim_text'] and '02 tháng' in x['parent_context_text'])
        self.assertEqual(r['assessment_proposals']['local_claim_correctness']['proposed_classification'],'SUPPORTED')
        self.assertEqual(r['assessment_proposals']['contextual_validity']['proposed_classification'],'CONTRADICTED')
        self.assertEqual(r['assessment_proposals']['dependency_satisfaction']['proposed_classification'],'PARTIALLY_SUPPORTED')
    def test_wrong_limit_child_has_own_contradiction(self):
        r=next(x for x in self.data['corrected_claim_candidates.jsonl'] if '02 tháng' in x['claim_text'])
        self.assertEqual(r['assessment_proposals']['local_claim_correctness']['proposed_classification'],'CONTRADICTED')
    def test_paraphrase_local_support_not_full_scope(self):
        r=next(x for x in self.data['corrected_claim_candidates.jsonl'] if 'Việc ứng lương' in x['claim_text'])
        self.assertEqual(r['assessment_proposals']['local_claim_correctness']['proposed_classification'],'SUPPORTED')
        self.assertEqual(r['assessment_proposals']['completeness']['proposed_classification'],'PARTIALLY_SUPPORTED')
        self.assertEqual({x['facet_id'] for x in r['semantic_components']},{'L1_AGREEMENT','L1_INTEREST'})
    def test_clause1_wrong_actor_from_answer_content(self):
        answer=self.source_answers['AUDIT6-10'].replace('1. Người lao động được','1. Người sử dụng lao động được')
        r=b.assess(answer,'AUDIT6-10',self.req)
        self.assertTrue(any(x['source_facet_id']=='L1_ACTOR' for x in r['comparison_observations']))
    def test_wrong_duration_alias_preserves_id(self):
        r=next(x for x in self.data['conclusion_assessment_proposals.jsonl'] if 'từ 01 ngày' in x['answer'])
        self.assertEqual(r['semantic_alias'],'WRONG_DURATION_THRESHOLD');self.assertTrue(r['case_id_preserved'])
        self.assertEqual(r['case_id'],r['original_conclusion']['case_id'])
    def test_unsupported_not_automatically_contradicted(self):
        answer=self.source_answers['AUDIT6-10']+'\nmọi người tự động được nhận thêm một khoản thưởng bất kỳ'
        r=b.assess(answer,'AUDIT6-10',self.req)
        self.assertEqual(r['proposed_classification'],'UNSUPPORTED')
    def test_contradictory_conclusion_not_blessed_by_full_quote(self):
        answer=self.source_answers['AUDIT6-10']+'\nngười lao động nhập ngũ luôn được tạm ứng theo Điều 101'
        r=b.assess(answer,'AUDIT6-10',self.req)
        self.assertTrue(r['source_complete_candidate']);self.assertEqual(r['proposed_classification'],'CONTRADICTED')
    def test_foreign_source_relevance(self):
        r=b.assess(self.source_answers['AUDIT6-15'],'AUDIT6-10',self.req)
        self.assertEqual(r['proposed_classification'],'UNSUPPORTED')
    def test_empty_scope_no_denominator(self):
        for q in ['SCOPE-CONDITIONS','SCOPE-EXCEPTIONS','SCOPE-RIGHTS','SCOPE-PRACTICAL','SCOPE-UNRESOLVED']:
            r=b.assess('',q,self.req);self.assertEqual(r['proposed_classification'],'UNKNOWN');self.assertFalse(r['source_complete_candidate'])
    def test_clause1_scope_does_not_require_whole_article(self):
        r=next(x for x in self.data['corrected_annotation_candidates.jsonl'] if x['question_id']=='SCOPE-CLAUSE')
        self.assertEqual(len(r['required_evidence_candidates']),1)
        self.assertTrue(self.old['units'][r['required_evidence_candidates'][0]]['clause_id'].endswith('CLAUSE-1'))
    def test_point_scope_parent_and_identity(self):
        r=next(x for x in self.data['corrected_annotation_candidates.jsonl'] if x['question_id']=='SCOPE-POINT')
        self.assertIn('khoản 4 Điều 2',r['question_text']);self.assertTrue(r['parent_lead_in']['quote'])
    def test_compound_not_independent_atomic(self):
        r=next(x for x in self.data['corrected_claim_candidates.jsonl'] if len(x['semantic_components'])>3)
        self.assertEqual(r['semantic_role'],'COMPOUND_CLAIM');self.assertFalse(r['independently_atomic_proposal'])
    def test_heading_not_substantive(self):
        headings=[r for r in self.data['original_claim_review_proposals.jsonl'] if r['semantic_role']=='HEADING_CITATION_IDENTITY']
        self.assertTrue(headings);self.assertTrue(all(not r['corrected_claim_ids'] for r in headings))
    def test_exception_not_detached(self):
        r=next(x for x in self.data['corrected_claim_candidates.jsonl'] if x['claim_text'].startswith('Người lao động nhập ngũ'))
        self.assertEqual(r['semantic_role'],'CONTEXT_DEPENDENT_CLAIM')
        self.assertFalse(r['independently_atomic_proposal'])
    def test_pilot_answers_stay_null(self):self.assertTrue(all(r['answer'] is None for r in self.data['rewritten_pilot_benchmark_candidates.jsonl']))
    def test_pilot_no_source_added(self):self.assertEqual(self.data['pilot_dependency_leakage_report.json']['additional_source_ids'],[])
    def test_pilot_independence_pending(self):self.assertFalse(self.data['pilot_dependency_leakage_report.json']['independent_unseen_certified'])
    def test_old_destinations_blocked(self):
        with self.assertRaises(ValueError):b.write_fresh(b.B+'/atomic_claim_candidates.jsonl',b'bad')
    def test_drop_education_facet(self):
        self.assertIn('education_11_facets',self.mutate('semantic_requirement_candidates.json',lambda x:x['facets'].pop(0)))
    def test_mutate_source_span(self):
        self.assertIn('source_span',self.mutate('semantic_requirement_candidates.json',lambda x:x['facets'][0]['source']['source_span'].update(start=9999)))
    def test_fake_denominator(self):self.assertIn('unapproved_gold_denominator',self.mutate('semantic_requirement_candidates.json',lambda x:x.update(gold_denominator_verified=True)))
    def test_fake_gold_verdict(self):self.assertIn('fake_claim_gold',self.mutate('corrected_claim_candidates.jsonl',lambda x:x[0].update(classification='SUPPORTED')))
    def test_bad_claim_span(self):self.assertIn('answer_span_or_sha',self.mutate('corrected_claim_candidates.jsonl',lambda x:x[0]['answer_span'].update(end=1)))
    def test_compound_atomic_mutation(self):
        def change(x):next(r for r in x if r['semantic_role']=='COMPOUND_CLAIM')['independently_atomic_proposal']=True
        self.assertIn('compound_claim_atomic',self.mutate('corrected_claim_candidates.jsonl',change))
    def test_pilot_current_law_mutation(self):self.assertIn('pilot_answer_or_current_law',self.mutate('rewritten_pilot_benchmark_candidates.jsonl',lambda x:x[0].update(current_law_certification=True)))
    def test_pilot_answer_mutation(self):self.assertIn('pilot_answer_or_current_law',self.mutate('rewritten_pilot_benchmark_candidates.jsonl',lambda x:x[0].update(answer='not approved')))
    def test_gate_mutation(self):self.assertIn('training_gate_open',self.mutate('semantic_remediation_report.json',lambda x:x.update(training_export_allowed=True)))
    def test_exception_scope_mutation(self):
        def change(x):next(r for r in x['bundles'] if r['bundle_id']=='AUDIT6-10-SEMANTIC-BUNDLE-2')['logical_constraints']=[]
        self.assertIn('exception_scope',self.mutate('semantic_requirement_candidates.json',change))
    def test_joint_liability_conditions_mutation(self):
        def change(x):next(r for r in x['bundles'] if r['bundle_id']=='AUDIT6-15-SEMANTIC-BUNDLE-2')['logical_constraints'][0]['facets'].pop()
        self.assertIn('civil_conditional_liability',self.mutate('semantic_requirement_candidates.json',change))
    def test_unseen_certification_mutation(self):self.assertIn('false_independent_unseen',self.mutate('pilot_dependency_leakage_report.json',lambda x:x.update(independent_unseen_certified=True)))
    def test_empty_answer_blessing_mutation(self):
        def change(x):next(r for r in x if not r['answer'])['source_complete_candidate']=True
        self.assertIn('empty_answer_blessed',self.mutate('conclusion_assessment_proposals.jsonl',change))


def facet_mutation(q,key):
    def test(self):
        r=next(r for r in self.req if r['facet_id']==key);answer=self.source_answers[q]
        mutated=answer.replace(r['source']['quote'],'',1)
        assessment=b.assess(mutated,q,self.req)
        self.assertIn(key,assessment['unmatched_facet_ids']);self.assertFalse(assessment['source_complete_candidate'])
    return test


for q,keys in [('AUDIT6-01',['E'+str(i) for i in range(1,12)]),
    ('AUDIT6-10',['L1_ACTOR','L1_RIGHT','L1_AGREEMENT','L1_INTEREST','L2_ACTOR','L2_DUTY','L2_DAYS','L2_CIVIC','L2_DURATION','L2_CAP','L2_RETURN','L2_EXCEPTION','L3_CONDITION','L3_RIGHT','L3_MIN']),
    ('AUDIT6-15',['C1_CONDITION','C1_PAPERS','C1_PROCEDURE','C1_PAY','C2_DEBT','C2_GUARANTEE','C2_JOINT','C2_DUE','C2_NONPAY','C3_RECEIPT','C3_OR','C3_REGISTER','C3_LAW'])]:
    for key in keys:setattr(RemediationTests,'test_remove_semantic_facet_'+key,facet_mutation(q,key))


if __name__=='__main__':unittest.main()
