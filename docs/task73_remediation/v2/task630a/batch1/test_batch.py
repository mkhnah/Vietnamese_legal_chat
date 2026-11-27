import sys,unittest,copy,json
from pathlib import Path
import generate_batch as g
class BatchTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.out,cls.stats,cls.c,cls.rows,cls.specs,cls.protected,cls.pilot=g.build()
 def validate(self,rows):return g.validate_candidates(rows,self.c,self.specs,self.protected,self.pilot)
 def mutate_answer(self,old,new):
  x=copy.deepcopy(self.rows);r=next(r for r in x if old in r['proposed_answer']);r['proposed_answer']=r['proposed_answer'].replace(old,new,1);r['candidate_id']=g.base.candidate_id(r)
  with self.assertRaisesRegex(AssertionError,'EXTRACTION_CONTRACT'):self.validate(x)
 def test_actual_batch_all_scoped_contracts(self):self.assertTrue(self.validate(self.rows));self.assertTrue(all(r['schema_version']==g.SCHEMA_VERSION for r in self.rows));self.assertLessEqual(len(self.rows),100);self.assertLessEqual(self.stats['distinct_new_source_union'],50)
 def test_actor_mutation_rejected_by_extraction_contract(self):self.mutate_answer('Người lao động không phải trả','Người sử dụng lao động không phải trả')
 def test_polarity_mutation_rejected(self):self.mutate_answer('không phải trả chi phí','phải trả chi phí')
 def test_and_or_mutation_rejected(self):self.mutate_answer('một phần hoặc toàn bộ','một phần và toàn bộ')
 def test_condition_omission_rejected(self):self.mutate_answer('nếu người thứ ba không thực hiện hoặc thực hiện không đúng nghĩa vụ','')
 def test_exception_omission_rejected(self):self.mutate_answer('trừ trường hợp có thoả thuận khác','')
 def test_deadline_mutation_rejected(self):self.mutate_answer('06 tháng','09 tháng')
 def test_quantity_unit_mutation_rejected(self):self.mutate_answer('02 năm','02 tháng')
 def test_wrong_type_even_with_new_identity_rejected(self):
  x=copy.deepcopy(self.rows);x[0]['primary_question_type']='EXCEPTIONS';x[0]['candidate_id']=g.base.candidate_id(x[0])
  with self.assertRaisesRegex(AssertionError,'QUESTION_TYPE'):self.validate(x)
 def test_exception_context_not_khong_ap_dung_premise(self):
  rid=next(rid for rid in self.pilot if 'ART-564' in rid);text=self.c['projection'][rid]['full_content'];self.assertIn('không áp dụng',text);self.assertTrue(g.old.features(self.c,rid)['exceptions']);self.assertFalse(g.true_exception_cue(text));self.assertTrue(g.true_exception_cue('trừ trường hợp có thoả thuận khác'))
 def test_numeric_indices_not_quantities_no_risk_downgrade(self):
  r=next(r for r in self.rows if r['document_numbers']==['43/2019/QH14'] and r['article_numbers']==[33]);a=r['risk_classification_proposal'];self.assertFalse(a['legal_numeric_in_selected_evidence']);self.assertTrue(a['structural_numeric_false_positive_removed']);self.assertEqual(r['quantities'],[])
  scoped=next(r for r in self.rows if r['document_numbers']==['43/2019/QH14'] and r['article_numbers']==[23] and r['clause_identifiers'][0].endswith('CLAUSE-2'));self.assertEqual(scoped['risk_classification_proposal']['numeric_false_positive_basis'],'SOURCE_QUANTITY_OUTSIDE_SELECTED_SCOPE')
  real=next(r for r in self.rows if r['document_numbers']==['45/2019/QH14'] and r['article_numbers']==[26]);self.assertTrue(real['risk_classification_proposal']['legal_numeric_in_selected_evidence'])
 def test_missing_parent_context_rejected(self):
  x=copy.deepcopy(self.rows);r=next(r for r in x if r['primary_question_type']=='POINT_SPECIFIC');r['contextual_evidence']=[];r['candidate_id']=g.base.candidate_id(r)
  with self.assertRaisesRegex(AssertionError,'PARENT_EVIDENCE'):self.validate(x)
 def test_protected_source_injection_rejected(self):
  x=copy.deepcopy(self.rows);x[0]['source_record_ids']=[sorted(self.protected)[0]]
  with self.assertRaisesRegex(ValueError,'PROTECTED_SOURCE'):self.validate(x)
 def test_missing_required_dependency_rejected(self):
  x=copy.deepcopy(self.rows);x[0]['question_scope']['required_dependency_source_ids']=[self.rows[-1]['source_record_ids'][0]];x[0]['candidate_id']=g.base.candidate_id(x[0])
  with self.assertRaisesRegex(AssertionError,'MISSING_REQUIRED_DEPENDENCY'):self.validate(x)
 def test_id_collision_rejected(self):
  with self.assertRaisesRegex(ValueError,'COLLISION'):self.validate(self.rows+[self.rows[0]])
 def test_source_union_quota_includes_context_dependencies(self):
  x=copy.deepcopy(self.rows);x[0]['dependency_source_ids']=['COUNT_ONLY_'+str(i) for i in range(51)]
  with self.assertRaisesRegex(ValueError,'SOURCE_UNION_QUOTA'):self.validate(x)
 def test_candidate_quota_rejected(self):
  with self.assertRaisesRegex(ValueError,'CANDIDATE_QUOTA'):self.validate([self.rows[0]]*101)
 def test_fake_approval_rejected(self):
  x=copy.deepcopy(self.rows);x[0]['reviewer_provenance']['human_decision']='APPROVED'
  with self.assertRaisesRegex(AssertionError,'FABRICATED_HUMAN'):self.validate(x)
 def test_training_export_injection_rejected(self):
  x=copy.deepcopy(self.rows);x[0]['training_export_eligible']=True
  with self.assertRaisesRegex(AssertionError,'FORBIDDEN_RELEASE'):self.validate(x)
 def test_group_integrity(self):
  x=copy.deepcopy(self.rows);x[0]['source_group_id']='WRONG'
  with self.assertRaisesRegex(AssertionError,'GROUP_MISMATCH'):self.validate(x)
 def test_dedup_coverage_and_same_source_intents_retained(self):
  d=json.loads(self.out[g.D+'deduplication_report.json']);self.assertEqual(d['history_counts']['legacy_train'],len(self.c['train']));self.assertGreater(d['history_counts']['regression_fixture'],0);self.assertGreater(d['history_counts']['gold_or_regression_inventory'],0);self.assertGreater(len(self.rows),self.stats['distinct_new_source_union'])
  two=copy.deepcopy(self.rows[:2]);two[1]['question']=two[0]['question'];two[1]['proposed_answer']=two[0]['proposed_answer'];d=g.dedup(two,[]);self.assertEqual(d['within_batch_exact_qa'],1)
 def test_original_temporal_metadata_preserved_not_current_law(self):
  r=next(r for r in self.rows if r['domain']=='education');self.assertTrue(r['source_temporal_scope']['declared_version_relationships']);self.assertFalse(r['source_temporal_scope']['amendment_content_used']);self.assertFalse(r['current_law_certified'])
 def test_full_batch_review_packet_queue_and_no_actual_split(self):
  packet=self.out[g.DOC+'batch1_human_review_packet.md'].decode();queue=[json.loads(x) for x in self.out[g.D+'human_review_queue.jsonl'].decode().splitlines()];self.assertEqual(len(queue),len(self.rows))
  for r in self.rows:self.assertIn(r['question'],packet);self.assertIn(r['proposed_answer'],packet)
  for r in queue:self.assertIsNone(r['decision']);self.assertIsNone(r['actual_reviewer_identity']);self.assertIsNone(r['actual_review_timestamp']);self.assertFalse(r['training_export_eligible'])
  self.assertIsNone(json.loads(self.out[g.D+'split_group_proposal.json'])['assigned_splits'])
 def test_no_original_files_modified_and_review_source_unchanged(self):
  for p,h in g.read(g.imported.DOC+'pre_task_snapshot.json')['snapshot'].items():self.assertEqual(g.sha(p),h,p)
  self.assertEqual(g.imported.hashlib.sha256(g.imported.SOURCE.read_bytes()).hexdigest(),g.imported.RAW_PIN)
if __name__=='__main__':unittest.main()
