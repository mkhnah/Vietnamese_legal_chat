"""Tests use actual frozen candidates/source records; mutations never persisted."""
import copy,csv,io,json,unittest,tempfile
from pathlib import Path
from unittest.mock import patch
import build_review_packet as b

class ReviewTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.out,cls.stats=b.build();cls.original=b.rows();cls.sources=b.context()
  cls.review=[json.loads(x) for x in cls.out[b.D+'pilot_ai_review_results.jsonl'].decode().splitlines()]
  cls.revs=[json.loads(x) for x in cls.out[b.D+'pilot_revision_proposals.jsonl'].decode().splitlines()]
 def rejected(self,review=None,revs=None):
  with self.assertRaises((AssertionError,KeyError)):
   b.validate(review if review is not None else self.review,revs if revs is not None else self.revs,self.sources)
 def test_full_coverage_unique_ids(self):
  self.assertEqual({r['candidate_id'] for r in self.review},{r['candidate_id'] for r in self.original})
  self.assertTrue(b.validate(self.review,self.revs,self.sources))
 def test_missing_review_rejected(self):self.rejected(review=self.review[:-1])
 def test_duplicate_review_rejected(self):self.rejected(review=self.review[:-1]+[self.review[0]])
 def test_sixteen_dimensions_each(self):
  for r in self.review:self.assertEqual(len(r['dimensions']),16)
 def test_blank_human_and_no_export(self):
  for r in self.review+self.revs:
   self.assertTrue(all(r[k] is None for k in b.HUMAN));self.assertFalse(r['training_export_eligible'])
 def test_forged_approval_rejected(self):
  x=copy.deepcopy(self.review);x[0]['human_decision']='ACCEPT_AS_SCOPED';self.rejected(review=x)
 def test_orphan_revision_rejected(self):
  x=copy.deepcopy(self.revs);x[0]['original_candidate_id']='NOT_AN_ORIGINAL';self.rejected(revs=x)
 def test_missing_revision_rejected(self):self.rejected(revs=self.revs[:-1])
 def test_source_expansion_rejected(self):
  x=copy.deepcopy(self.revs);x[0]['source_record_ids'].append('NEW_SOURCE');self.rejected(revs=x)
 def test_dependency_expansion_rejected(self):
  x=copy.deepcopy(self.revs);x[0]['dependency_source_ids'].append('NEW_SOURCE');self.rejected(revs=x)
 def test_changed_answer_requires_new_identity(self):
  x=copy.deepcopy(self.revs);x[0]['proposed_answer']+=' extra';self.rejected(revs=x)
 def test_claim_span_integrity(self):
  x=copy.deepcopy(self.revs)
  rv=next(r for r in x if r['claim_evidence']);rv['claim_evidence'][0]['evidence'][0]['source_span']['start']+=1
  self.rejected(revs=x)
 def test_missing_claim_not_hidden_by_new_digest(self):
  x=copy.deepcopy(self.revs);rv=next(r for r in x if len(r['claim_evidence'])>1)
  rv['claim_evidence'].pop();rv['identity_payload']['claim_evidence']=rv['claim_evidence'];rv['revision_digest']=b.digest(rv['identity_payload']);rv['revision_id']='SFTV2-REV-'+rv['revision_digest'];self.rejected(revs=x)
 def test_lineage_exposure_split_preserved(self):
  for rv in self.revs:
   o=next(x for x in self.original if x['candidate_id']==rv['original_candidate_id'])
   for k in ['historical_exposure','direct_source_lineage','contextual_source_lineage','dependency_lineage','source_group_id','proposed_split_group']:self.assertEqual(rv[k],o[k])
 def test_role_errors_not_inferred_from_keywords(self):
  audit=json.loads(self.out[b.D+'question_type_audit.json']);by={r['candidate_id'][6:14]:r for r in audit['items']}
  self.assertEqual(by['289da769']['proposed_type'],'CLAUSE_SPECIFIC')
  self.assertEqual(by['28d7619d']['proposed_type'],'CONDITIONS')
  self.assertEqual(by['f9bba0f0']['proposed_type'],'ARTICLE_FULL')
  self.assertEqual(by['4d32278b']['proposed_type'],'RIGHTS_AND_OBLIGATIONS')
  self.assertEqual(by['73e8ce7a']['proposed_type'],'CONDITIONS')
 def test_clarifications_are_distinct_and_no_legal_claims(self):
  c=[r for r in self.revs if r['proposed_question_type']=='CLARIFICATION']
  self.assertEqual(len({r['proposed_answer'] for r in c}),len(c))
  for r in c:self.assertFalse(r['claim_evidence']);self.assertTrue(r['clarification_context_evidence']);self.assertIn('Chưa',r['proposed_answer'])
 def test_raw_pair_denominators_recomputed(self):
  red=json.loads(self.out[b.D+'answer_redundancy_audit.json']);answers=[r['proposed_answer'] for r in self.original]
  self.assertEqual(red['distinct_raw_answer_strings'],len(set(answers)))
  self.assertEqual(red['repeated_raw_occurrences_beyond_first'],len(answers)-len(set(answers)))
  self.assertEqual(red['shared_raw_answer_pairs'],sum(a==c for i,a in enumerate(answers) for c in answers[i+1:]))
 def test_legitimate_shared_answer_not_auto_rejected(self):
  red=json.loads(self.out[b.D+'answer_redundancy_audit.json'])
  self.assertTrue(any(p['same_raw_answer'] and p['category']=='LEGITIMATE_DIFFERENT_INTENT' for p in red['same_source_or_same_answer_pairs']))
  self.assertEqual(red['automatic_deletions'],0)
 def test_numeric_risk_separates_structural_and_quantities(self):
  risks=json.loads(self.out[b.D+'risk_classification_audit.json'])['items']
  edu=next(x for x in risks if x['candidate_id'][6:14]=='289da769');self.assertTrue(edu['numeric_reason_structural_only']);self.assertFalse(edu['genuine_quantities'])
  lab=next(x for x in risks if x['candidate_id'][6:14]=='14a01ee7');self.assertFalse(lab['numeric_reason_structural_only']);self.assertTrue(lab['genuine_quantities'])
  point=next(x for x in risks if x['candidate_id'][6:14]=='9d4074b9');self.assertTrue(point['genuine_quantities']);self.assertFalse(point['selected_answer_evidence_quantities']);self.assertIn('SOURCE_NUMERIC_OUTSIDE_SELECTED_ANSWER_EVIDENCE',point['issues'])
  for x in risks:self.assertFalse(x['original_risk']=='HIGH' and x['proposed_risk']=='LOW')
 def test_human_csv_blank(self):
  rr=list(csv.DictReader(io.StringIO(self.out[b.DOC+'human_review_checklist.csv'].decode())))
  self.assertEqual(len(rr),len(self.original))
  for r in rr:self.assertTrue(all(r[k]=='' for k in b.HUMAN))
 def test_packet_contains_all_q_a_and_raw_sources(self):
  packet=self.out[b.DOC+'human_review_packet_compact.md'].decode()
  for r in self.original:self.assertIn(r['candidate_id'],packet);self.assertIn(r['question'],packet);self.assertIn(r['proposed_answer'],packet)
  for src in self.sources.values():self.assertIn(src['full_content'],packet)
  old=(b.ROOT/'docs/task73_remediation/v2/task629a/pilot_human_review_packet.md').read_bytes()
  self.assertLess(len(packet.encode()),len(old))
 def test_no_automatic_semantic_support_for_revisions(self):
  for r in self.revs:self.assertEqual(r['semantic_status'],'UNKNOWN_NOT_AUTOMATICALLY_ASSESSED')
 def test_no_training_filenames(self):
  self.assertFalse(any(Path(p).name in {'sft_train.jsonl','sft_val.jsonl'} for p in self.out))
 def test_determinism(self):
  other,_=b.build();self.assertEqual(other,self.out)
 def test_fresh_write_refuses_original_and_traversal(self):
  with self.assertRaises(AssertionError):b.safe_write(b.A+'pilot_sft_candidates.jsonl',b'')
  with self.assertRaises(AssertionError):b.safe_write(b.D+'../task629a/pilot_sft_candidates.jsonl',b'')
 def test_fresh_write_refuses_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/b.D).mkdir(parents=True)
   dest=root/(b.D+'test.json');dest.write_bytes(b'unchanged')
   with patch.object(b,'ROOT',root):
    with self.assertRaises(FileExistsError):b.safe_write(b.D+'test.json',b'overwrite')
   self.assertEqual(dest.read_bytes(),b'unchanged')
 def test_fresh_write_refuses_symlink(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/b.D).mkdir(parents=True);p=root/(b.D+'test.json');p.symlink_to(root/'outside')
   with patch.object(b,'ROOT',root):
    with self.assertRaises(AssertionError):b.safe_write(b.D+'test.json',b'overwrite')
 def test_preexisting_snapshot_unchanged(self):
  for p,h in b.read(b.DOC+'pre_task_snapshot.json')['snapshot'].items():self.assertEqual(b.sha(p),h,p)

if __name__=='__main__':unittest.main()
