"""Selection provenance/integrity tests on actual A/B records; mutations stay in memory."""
import unittest,copy,json,csv,io,tempfile
from pathlib import Path
from unittest.mock import patch
import finalize_pilot as f
class SelectionTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.out,cls.quality=f.build();cls.orig,cls.rv,cls.reviews,cls.sources=f.inputs()
  def jl(name):return [json.loads(x) for x in cls.out[f.D+name+'.jsonl'].decode().splitlines()]
  cls.dec=jl('researcher_selection_decisions');cls.selected=jl('selected_pilot_candidates');cls.excluded=jl('excluded_pilot_candidates');cls.queue=jl('conditional_review_queue');cls.proposal=cls.queue[0]['new_revision_proposal']
 def check(self,dec=None,selected=None,excluded=None,queue=None,proposal=None):
  return f.validate(dec if dec is not None else self.dec,selected if selected is not None else self.selected,excluded if excluded is not None else self.excluded,queue if queue is not None else self.queue,proposal if proposal is not None else self.proposal,self.orig,self.rv,self.sources)
 def test_actual_30_decisions_and_28_selections(self):
  self.assertTrue(self.check());self.assertEqual(len(self.selected),28)
 def test_exact_user_groups_and_stable_identity_mapping(self):
  for label,numbers in f.GROUPS.items():self.assertEqual({d['sample_number'] for d in self.dec if d['selection_decision']==label},numbers)
  for d in self.dec:self.assertEqual(d['original_candidate_id'],self.orig[d['sample_number']-1]['candidate_id'])
 def test_missing_decision_rejected(self):
  with self.assertRaises(AssertionError):self.check(dec=self.dec[:-1])
 def test_duplicate_decision_rejected(self):
  with self.assertRaises(AssertionError):self.check(dec=self.dec[:-1]+[self.dec[0]])
 def test_wrong_number_mapping_rejected(self):
  x=copy.deepcopy(self.dec);x[0]['sample_number']=2
  with self.assertRaises(AssertionError):self.check(dec=x)
 def test_payload_hash_not_candidate_identity_hash(self):
  for d,o in zip(self.dec,self.orig):self.assertEqual(d['original_payload_sha256'],f.digest(o));self.assertNotEqual(d['original_payload_sha256'],d['original_identity_digest'])
 def test_wrong_payload_digest_rejected(self):
  x=copy.deepcopy(self.dec);x[0]['original_payload_sha256']='0'*64
  with self.assertRaises(AssertionError):self.check(dec=x)
 def test_both_original_revision_rejected(self):
  with self.assertRaises(AssertionError):self.check(selected=self.selected+[self.selected[0]])
 def test_wrong_selected_version_rejected(self):
  x=copy.deepcopy(self.selected);x[0]['selected_version']='REVISION_TASK629B'
  with self.assertRaises(AssertionError):self.check(selected=x)
 def test_original_revision_records_unchanged(self):
  for s in self.selected:self.assertEqual(f.digest(s['candidate_payload']),s['selected_payload_sha256'])
 def test_sample12_stays_conditional_b_revision(self):
  d=self.dec[11];s=next(s for s in self.selected if s['sample_number']==12)
  self.assertEqual(d['selection_decision'],'CONDITIONAL_SELECTION');self.assertEqual(s['selected_candidate_id'],self.rv[d['original_candidate_id']]['revision_id']);self.assertNotEqual(s['selected_candidate_id'],self.proposal['revision_id']);self.assertEqual(self.queue[0]['review_status'],'HUMAN_CONFIRMATION_REQUIRED')
 def test_cannot_silently_select_new_proposal(self):
  x=copy.deepcopy(self.queue);x[0]['new_revision_automatically_selected']=True
  with self.assertRaises(AssertionError):self.check(queue=x)
 def test_sample12_gap_scope_and_no_pii(self):
  gaps={g['gap'] for g in self.proposal['clarification_gap_evidence']}
  self.assertEqual(gaps,{'learner_group','institution_type','geography_event','authority_announcement','damage_extent','provincial_submission','provincial_decision','application_period'})
  ans=self.proposal['proposed_answer'];self.assertIn('hay nhóm khác',ans);self.assertIn('Không cần tên',ans);self.assertIn('Chưa đủ dữ kiện',ans)
  self.assertNotIn('mọi cơ sở phải là công lập',ans)
 def test_sample12_span_corruption_with_fresh_digest_rejected(self):
  p=copy.deepcopy(self.proposal);p['clarification_gap_evidence'][0]['source_span']['start']+=1;p['identity_payload']['clarification_gap_evidence']=p['clarification_gap_evidence'];p['revision_digest']=f.digest(p['identity_payload']);p['revision_id']='SFTV2-REV-'+p['revision_digest'];q=copy.deepcopy(self.queue);q[0]['new_revision_proposal']=p
  with self.assertRaises(AssertionError):self.check(queue=q,proposal=p)
 def test_fabricated_content_approval_rejected(self):
  x=copy.deepcopy(self.dec);x[0]['human_content_review_status']='HUMAN_REVIEWED'
  with self.assertRaises(AssertionError):self.check(dec=x)
 def test_fabricated_receipt_rejected(self):
  x=copy.deepcopy(self.selected);x[0]['approval_receipts']=['fake']
  with self.assertRaises(AssertionError):self.check(selected=x)
 def test_no_fake_review_time_identity_or_export(self):
  for x in self.dec+self.selected+self.excluded+self.queue+[self.proposal]:
   self.assertIsNone(x['human_content_review_timestamp']);self.assertIsNone(x['authenticated_reviewer_identity']);self.assertFalse(x['release_eligible']);self.assertFalse(x['training_export_eligible']);self.assertEqual(x['reviewer_signatures'],[])
 def test_exclusions_only_06_10_not_legal_error(self):
  self.assertEqual({x['sample_number'] for x in self.excluded},{6,10})
  for x in self.excluded:self.assertFalse(x['exclusion_reason_is_legal_error']);self.assertIsNotNone(x['original_payload'])
 def test_lineage_sources_dependencies_split_preserved(self):
  by={o['candidate_id']:o for o in self.orig}
  for s in self.selected:
   for k in ['source_record_ids','direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id','proposed_split_group']:self.assertEqual(s[k],by[s['original_candidate_id']][k])
   self.assertEqual(s['dependency_source_ids'],[])
 def test_new_source_rejected(self):
  x=copy.deepcopy(self.selected);x[0]['source_record_ids']=['NEW_SOURCE']
  with self.assertRaises(AssertionError):self.check(selected=x)
 def test_exact_near_methods_find_in_memory_actual_qa_mutations(self):
  x=copy.deepcopy(self.selected[:2]);x[1]['question']=x[0]['question'];x[1]['answer']=x[0]['answer'];a=f.duplicate_audit(x);self.assertEqual(a['normalized_exact_qa_pairs'],1)
  x[1]['question']+=' Vui lòng trả lời.';a=f.duplicate_audit(x);self.assertEqual(a['near_question_candidate_pairs'],1);self.assertEqual(a['automatic_exclusions'],0)
 def test_actual_distributions_not_forced_all_enums(self):
  dist=self.quality['question_type_distribution']['selected_including_conditional'];self.assertEqual(sum(dist.values()),28);self.assertEqual(dist['EXCEPTIONS'],0);self.assertEqual(dist['PRACTICAL_APPLICATION'],0)
  self.assertEqual(sum(self.quality['domain_distribution'].values()),28)
 def test_csv_retains_recorded_selection_not_content_approval(self):
  rr=list(csv.DictReader(io.StringIO(self.out[f.DOC+'finalized_selection_checklist.csv'].decode())));self.assertEqual(len(rr),30)
  for r in rr:self.assertTrue(r['selection_decision']);self.assertEqual(r['human_content_review_timestamp'],'');self.assertEqual(r['reviewer_identity'],'');self.assertEqual(r['researcher_followup_decision'],'')
 def test_focused_packet_contains_full_three_versions_and_source(self):
  text=self.out[f.DOC+'sample_12_focused_review.md'].decode();o=self.orig[11];r=self.rv[o['candidate_id']]
  for value in [self.sources[o['source_record_ids'][0]]['full_content'],o['question'],o['proposed_answer'],r['proposed_question'],r['proposed_answer'],self.proposal['proposed_answer']]:self.assertIn(value,text)
 def test_no_training_filenames_or_approval_states_changed(self):
  self.assertTrue(all(p.startswith(f.D) or p.startswith(f.DOC) for p in self.out));self.assertFalse(any(Path(p).name in {'train.jsonl','validation.jsonl','sft_train.jsonl','sft_val.jsonl'} for p in self.out))
 def test_fresh_writer_blocks_old_namespace_and_traversal(self):
  for p in [f.A+'pilot_sft_candidates.jsonl',f.D+'../task629a/pilot_sft_candidates.jsonl']:
   with self.assertRaises(AssertionError):f.safe_write(p,b'')
 def test_fresh_writer_blocks_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/f.D).mkdir(parents=True);p=root/(f.D+'x.json');p.write_bytes(b'original')
   with patch.object(f,'ROOT',root):
    with self.assertRaises(FileExistsError):f.safe_write(f.D+'x.json',b'overwrite')
   self.assertEqual(p.read_bytes(),b'original')
 def test_deterministic_outputs(self):
  out,_=f.build();self.assertEqual(out,self.out)
 def test_all_preexisting_files_unchanged(self):
  snap=f.read(f.DOC+'pre_task_snapshot.json')['snapshot']
  for p,h in snap.items():self.assertEqual(f.sha(p),h,p)
if __name__=='__main__':unittest.main()
