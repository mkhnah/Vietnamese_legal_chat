import unittest,copy,json,csv,io,re,subprocess
from pathlib import Path
import build_pilot_closure as b
class ClosureTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.out,cls.status=b.build();cls.orig,cls.rv,cls.sources,cls.old,_,_=b.inputs()
  cls.rev=json.loads(cls.out[b.D+'sample12_compact_revision.json'])
  def jl(name):return [json.loads(l) for l in cls.out[b.D+name+'.jsonl'].decode().splitlines()]
  cls.selected=jl('final_selected_pilot_candidates');cls.dec=jl('researcher_selection_decisions');cls.queue=jl('human_review_pending_queue')
 def validate(self,sel=None,dec=None,queue=None,rev=None):return b.validate(sel if sel is not None else self.selected,dec if dec is not None else self.dec,queue if queue is not None else self.queue,rev if rev is not None else self.rev,self.orig,self.rv,self.sources,self.old)
 def test_freeze_28_versions_17_original_11_revision(self):self.assertTrue(self.validate());self.assertEqual(self.status['selected_originals'],17);self.assertEqual(self.status['selected_revisions'],11)
 def test_exact_compact_wording_and_four_groups(self):
  req=Path(b.REQUEST).read_text();self.assertEqual(self.rev['proposed_answer'],re.search(r'Câu trả lời được lựa chọn:\s*“(.*?)”',req,re.S).group(1));self.assertEqual(len(self.rev['clarification_group_evidence']),4)
 def test_all_other_27_payloads_unchanged(self):
  old={s['original_candidate_id']:s for s in self.old}
  for s in self.selected:
   if s['sample_number']!=12:self.assertEqual(s['candidate_payload'],old[s['original_candidate_id']]['candidate_payload'])
 def test_no_original_revision_both_selected(self):
  with self.assertRaises(AssertionError):self.validate(sel=self.selected+[self.selected[0]])
 def test_content_review_cannot_be_fabricated(self):
  q=copy.deepcopy(self.queue);q[0]['researcher_content_review']['decision']='ACCEPT_AS_SCOPED'
  with self.assertRaises(AssertionError):self.validate(queue=q)
 def test_export_flag_injection_rejected(self):
  s=copy.deepcopy(self.selected);s[0]['training_export_eligible']=True
  with self.assertRaises(AssertionError):self.validate(sel=s)
 def test_wording_mutation_with_fresh_digest_rejected(self):
  r=copy.deepcopy(self.rev);r['proposed_answer']+=' Mọi cơ sở phải công lập.';r['identity_payload']['proposed_answer']=r['proposed_answer'];r['revision_digest']=b.digest(r['identity_payload']);r['revision_id']='SFTV2-REV-'+r['revision_digest']
  with self.assertRaises(AssertionError):self.validate(rev=r)
 def test_bound_span_corruption_rejected(self):
  r=copy.deepcopy(self.rev);r['clarification_group_evidence'][0]['source_span']['start']+=1
  with self.assertRaises(AssertionError):self.validate(rev=r)
 def test_lineage_focused_and_B_parent_present(self):
  self.assertEqual(self.rev['parent_revision_id'],self.rv[self.orig[11]['candidate_id']]['revision_id']);self.assertTrue(self.rev['focused_proposal_id']);self.assertEqual(self.rev['original_payload_sha256'],b.digest(self.orig[11]))
 def test_human_csv_fields_and_checklist_blank(self):
  rows=list(csv.DictReader(io.StringIO(self.out[b.DOC+'pilot_human_review_checklist.csv'].decode())));self.assertEqual(len(rows),28)
  for r in rows:self.assertTrue(all(r[k]=='' for k in b.CHECKS+b.REVIEW_FIELDS))
 def test_packet_and_html_include_all_selected_exact_qa_sources(self):
  packet=self.out[b.DOC+'pilot_human_review_packet.md'].decode();html=self.out[b.DOC+'pilot_review_workspace.html'].decode();data=json.loads(re.search(r'<script id="dataset" type="application/json">(.*?)</script>',html,re.S).group(1));self.assertEqual(len(data['items']),28)
  for s in self.selected:self.assertIn(s['question'],packet);self.assertIn(s['answer'],packet);self.assertIn(s['selected_candidate_id'],html)
  for src in self.sources.values():self.assertIn(src['full_content'],packet)
 def test_no_stage2_training_or_external_assets(self):
  self.assertEqual(self.status['new_expansion_candidates_generated'],0);self.assertEqual(self.status['stage_II_execution'],'BLOCKED_PENDING_PILOT_REVIEW');self.assertFalse(any('/batch1/' in p or Path(p).name in ['train.jsonl','validation.jsonl'] for p in self.out))
  html=self.out[b.DOC+'pilot_review_workspace.html'].decode();self.assertNotRegex(html,r'<script[^>]+src=');self.assertNotIn('fetch(',html);self.assertNotIn('XMLHttpRequest',html)
 def test_old_namespace_writer_refused(self):
  with self.assertRaises(AssertionError):b.safe_write(b.F+'selected_pilot_candidates.jsonl',b'')
  with self.assertRaises(AssertionError):b.safe_write(b.D+'../../task629a/pilot_sft_candidates.jsonl',b'')
 def test_reproduction_and_preexisting_integrity(self):
  out,_=b.build();self.assertEqual(out,self.out)
  for p,h in b.read(b.DOC+'pre_task_snapshot.json')['snapshot'].items():self.assertEqual(b.sha(p),h,p)
if __name__=='__main__':unittest.main()
