import unittest,copy,json,hashlib,re
from pathlib import Path
import prepare_review as p
class PreparationTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.out,cls.inv,cls.dist=p.build();cls.rows,cls.specs,cls.c=p.load()
 def test_frozen_inventory_and_full_source_union(self):
  self.assertEqual(len({r['candidate_id'] for r in self.rows}),43)
  self.assertEqual(len({x for r in self.rows for x in r['source_record_ids']+r['dependency_source_ids']}|{b['source_record_id'] for r in self.rows for b in r['contextual_evidence']}),24)
 def test_original_payloads_and_all_source_fingerprints(self):
  for item,r in zip(self.inv['items'],self.rows):
   self.assertEqual(item['original_payload'],r);self.assertEqual(item['original_payload_sha256'],p.digest(r));self.assertEqual(hashlib.sha256(item['source_text'].encode()).hexdigest(),item['source_sha256'])
 def test_ai_all_seventeen_dimensions_and_authored_objectives(self):
  self.assertEqual(len(self.inv['items']),43)
  for item in self.inv['items']:
   a=item['ai_assessment'];self.assertEqual(set(a['criteria']),set(p.DIMENSIONS));self.assertTrue(a['evidence_supporting_assessment']);self.assertTrue(a['legal_content_to_preserve']);self.assertEqual(a['human_review'],'PENDING');self.assertFalse(a['release_eligible'])
 def test_inventory_digest_includes_every_original_revision_binding(self):
  self.assertEqual(self.inv['batch_inventory_digest'],p.digest(self.inv['payload_bindings']));x=copy.deepcopy(self.inv['payload_bindings']);x[0]['original_payload_sha256']='0'*64;self.assertNotEqual(p.digest(x),self.inv['batch_inventory_digest'])
 def test_revision_lineage_and_digests(self):
  for item,spec in zip(self.inv['items'],self.specs):
   v=item['revision']
   if v:self.assertTrue(p.validate_revision(v,item['original_payload'],spec,self.c));self.assertIn('@@',v['before_after_diff']);self.assertEqual(v['review_status'],'PENDING')
 def test_wrong_parent_rejected(self):
  item=next(i for i in self.inv['items'] if i['revision']);n=item['display_number']-1;v=copy.deepcopy(item['revision']);v['parent_candidate_id']='wrong'
  with self.assertRaisesRegex(AssertionError,'BAD_PARENT'):p.validate_revision(v,self.rows[n],self.specs[n],self.c)
 def test_modified_answer_resigned_digest_not_a_valid_revision(self):
  item=next(i for i in self.inv['items'] if i['revision']);n=item['display_number']-1;v=copy.deepcopy(item['revision']);v['revision_payload']['proposed_answer']='Phải trả tiền.';v['revision_payload_sha256']=p.digest(v['revision_payload'])
  with self.assertRaisesRegex(AssertionError,'CONTRACT'):p.validate_revision(v,self.rows[n],self.specs[n],self.c)
 def test_actor_logic_exception_and_numbers_preservation_review_targets(self):
  by={i['display_number']:i['revision']['revision_payload']['proposed_answer'] for i in self.inv['items'] if i['revision']}
  self.assertIn('không cần báo trước và không phải bồi thường',by[9]);self.assertIn('06 tháng',by[14]);self.assertIn('09 tháng',by[14]);self.assertIn('01 năm',by[14]);self.assertIn('ngày phát hiện',by[14]);self.assertIn('chất lượng trung bình',by[30]);self.assertIn('Hủy hợp đồng cầm cố tài sản và yêu cầu',by[35]);self.assertIn('hoặc\n- Duy trì',by[35]);self.assertIn('trừ trường hợp có thỏa thuận khác',by[37]);self.assertIn('phát sinh sau khi',by[40])
 def test_revision_unknown_not_semantic_verified(self):
  for i in self.inv['items']:
   if i['revision']:
    v=i['revision'];self.assertEqual(v['semantic_verification'],'UNKNOWN');self.assertIsNone(v['human_approval']);self.assertIsNone(v['authenticated_approval']);self.assertEqual(v['revision_payload']['bounded_semantic_screening_status'],'UNKNOWN')
 def test_holdout_and_source_groups_preserved(self):
  protected=set(p.read('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')['protected_source_ids']);self.assertEqual(len(protected),437)
  for i in self.inv['items']:
   self.assertFalse(set(i['original_payload']['source_record_ids'])&protected)
   if i['revision']:self.assertEqual(i['revision']['revision_payload']['source_group_id'],i['original_payload']['source_group_id'])
 def test_temporal_exposure_and_legal_metadata_preserved(self):
  for i in self.inv['items']:
   if i['revision']:
    for f in ['source_temporal_scope','historical_exposure','source_fingerprints','required_evidence','contextual_evidence','dependency_source_ids']:
     self.assertEqual(i['revision']['revision_payload'][f],i['original_payload'][f])
 def test_distribution_extractive_not_type_synthesis(self):
  d=self.dist;self.assertEqual(d['extractive_original_count'],40);self.assertEqual(d['original_answer_strategy']['CLARIFICATION'],3);self.assertEqual(d['question_types']['MULTI_CLAUSE'],5);self.assertEqual(d['original_answer_strategy']['MULTI_CLAUSE_SYNTHESIS'],0);self.assertEqual(d['new_sources_added'],0);self.assertEqual(d['risk_level'],{'HIGH':43});self.assertEqual(d['recommendations'],{'KEEP_ORIGINAL':21,'PROPOSE_REVISION':22})
 def test_source_related_objectives_not_deleted(self):
  self.assertTrue(self.dist['same_source_related_objectives']);self.assertEqual(self.dist['original_dedup_recomputed']['automatic_deletions'],0);self.assertEqual(len(self.inv['items']),43)
 def test_workspace_embeds_exact_inventory_no_network_no_prefill(self):
  html=self.out[p.D+'batch1_review_workspace.html'].decode();data=json.loads(re.search(r'<script id="dataset" type="application/json">(.*?)</script>',html,re.S).group(1));self.assertEqual(data,self.inv)
  self.assertNotIn('fetch(',html);self.assertNotIn('XMLHttpRequest',html);self.assertNotIn('value="ACCEPT_AS_SCOPED" selected',html);self.assertNotIn('Nguyễn Minh Khánh',html);self.assertNotIn('autoAccept',html)
 def test_schema_has_frozen_digest_and_closed_fields(self):
  schema=json.loads(self.out[p.D+'batch1_review_export_schema.json']);self.assertEqual(schema['properties']['batch_inventory_digest']['const'],self.inv['batch_inventory_digest']);self.assertFalse(schema['additionalProperties']);self.assertFalse(schema['properties']['records']['items']['additionalProperties'])
 def test_pilot27_expert19_and_raw_submission_unchanged(self):
  accepted=p.read(p.g.imported.D+'accepted_pilot_candidates.jsonl');expert=p.read(p.g.imported.D+'expert_review_queue.jsonl');self.assertEqual(len(accepted),27);self.assertEqual(expert[0]['review_record']['sample_number'],19);self.assertEqual(expert[0]['review_record']['researcher_content_review']['decision'],'NEEDS_EXPERT_REVIEW');self.assertEqual(p.sha(p.g.imported.D+'researcher_review_submission.json'),p.g.imported.RAW_PIN)
 def test_preexisting_files_intact(self):
  for path,h in p.read(p.D+'pre_task_snapshot.json')['snapshot'].items():self.assertEqual(p.sha(path),h,path)
 def test_writer_refuses_outside_namespace_and_overwrite(self):
  with self.assertRaises(ValueError):p.safe_write('todo.md',b'forbidden')
  with self.assertRaises(FileExistsError):p.safe_write(p.D+'pre_task_snapshot.json',b'forbidden')
if __name__=='__main__':unittest.main()
