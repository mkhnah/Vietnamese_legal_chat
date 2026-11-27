import unittest,json,copy,re
from pathlib import Path
import import_review as i
class ImportTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.raw=i.SOURCE.read_bytes();cls.sub=json.loads(cls.raw);html=(i.ROOT/(i.PD+'pilot_review_workspace.html')).read_text();cls.data=json.loads(re.search(r'<script id="dataset" type="application/json">(.*?)</script>',html,re.S).group(1))
 def errors(self,x):return i.validate_submission(x,i.lines(i.P+'final_selected_pilot_candidates.jsonl'),self.data)
 def test_actual_submission_complete_and_digest_bound(self):self.assertEqual(self.errors(self.sub),[])
 def test_missing_record_rejected(self):
  s=copy.deepcopy(self.sub);s['records'].pop();self.assertTrue(self.errors(s))
 def test_duplicate_record_rejected(self):
  s=copy.deepcopy(self.sub);s['records'][-1]=s['records'][0];self.assertTrue(self.errors(s))
 def test_stale_payload_rejected(self):
  s=copy.deepcopy(self.sub);s['records'][0]['reviewed_payload_sha256']='stale';self.assertTrue(self.errors(s))
 def test_missing_identity_scope_timezone_rejected(self):
  for k,v in [('actual_reviewer_identity',''),('review_scope',''),('actual_review_timestamp','2026-11-25T12:00:00')]:
   s=copy.deepcopy(self.sub);s['records'][0][k]=v;self.assertTrue(self.errors(s))
 def test_incomplete_checklist_and_unsaved_rejected(self):
  s=copy.deepcopy(self.sub);s['records'][0]['content_checklist'].popitem();s['records'][0]['saved']=False;self.assertTrue(self.errors(s))
 def test_accept_with_issue_rejected(self):
  s=copy.deepcopy(self.sub);s['records'][0]['content_checklist'][self.data['checks'][0]]='ISSUE';self.assertTrue(self.errors(s))
 def test_original_preserved_expert_excluded_no_approval(self):
  out,r=i.build();self.assertEqual(out[i.D+'researcher_review_submission.json'],self.raw);self.assertEqual(r['accepted_count'],27);self.assertEqual(r['decision_counts']['NEEDS_EXPERT_REVIEW'],1);self.assertTrue(r['stage_II_checkpoint_satisfied']);q=[json.loads(x) for x in out[i.D+'expert_review_queue.jsonl'].decode().splitlines()];self.assertEqual(q[0]['review_record']['sample_number'],19);self.assertFalse(q[0]['accepted']);self.assertEqual(r['authenticated_approval'],'NOT_PROVIDED')
if __name__=='__main__':unittest.main()
