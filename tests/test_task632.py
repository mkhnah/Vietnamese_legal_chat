"""Tampering and review-boundary regressions. Synthetic approvals never published."""
import copy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from data_pipeline.experimental.task632.common import *
from data_pipeline.experimental.task632 import guard
from data_pipeline.experimental.task632.prepare import make_revisions
from data_pipeline.experimental.task632.freeze import validate_review, assemble_inventory, eligibility, freeze
from data_pipeline.experimental.task631b.review_import import CHECKS,FIELDS


class RevisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c=load_contract();cls.qs=lines(CANDIDATES)
        cls.report=read(ROOT/read(DOCS/'review_import_report.json')['validated_review'])
        cls.revisions=lines(DATA/'revisions/candidates.jsonl')

    def test_reproducible_revisions(self):
        self.assertEqual(make_revisions(self.qs,self.report,self.c),self.revisions)

    def test_all_new_exact_payloads_pending(self):
        for q in self.revisions:
            self.assertTrue(validate_revision(q,self.c))
            self.assertNotEqual(q['payload_digest'],q['parent_payload_digest'])

    def test_expanded_dependency_has_exact_canonical_support(self):
        q=self.revisions[3]
        self.assertEqual(len(q['sources']),2)
        text=validate_span(q['canonical_evidence'][1],self.c['sources'])
        self.assertIn('dưới 01 tháng',text)
        self.assertIn('Không áp dụng thử việc',text)

    def test_payload_tampering(self):
        q=copy.deepcopy(self.revisions[0]);q['reference_answer_proposal']+=' tampered'
        with self.assertRaises(ContractError):validate_revision(q,self.c)

    def test_parent_tampering_even_with_recomputed_payload(self):
        q=copy.deepcopy(self.revisions[0]);q['parent_payload_digest']='0'*64
        q['payload_digest']=digest({k:v for k,v in q.items() if k!='payload_digest'})
        with self.assertRaises(ContractError):validate_revision(q,self.c)

    def test_original_copy_is_byte_identical_and_original_decisions_preserved(self):
        m=read(DOCS/'review_import_report.json')
        self.assertEqual(sha(ROOT/m['raw_copy']),m['original_sha256'])
        value=strict_load(ROOT/m['raw_copy']);self.assertEqual(import_value(value)['records'],self.report['records'])
        self.assertEqual(self.report['counts'],{'ACCEPT_AS_DEVELOPMENT':19,'NEEDS_CORRECTION':5})

    def test_19_originals_stay_exact(self):
        m=read(DOCS/'review_import_report.json');lookup={q['question_id']:q for q in self.qs}
        self.assertEqual(len(m['accepted_original_bindings']),19)
        for b in m['accepted_original_bindings']:self.assertEqual(b['payload_digest'],lookup[b['question_id']]['payload_digest'])

    def fixture(self):
        records=[]
        for q in self.revisions:
            records.append({'question_id':q['question_id'],'payload_digest':q['payload_digest'],
                **{k:None for k in FIELDS},'checks':dict.fromkeys(CHECKS),'saved':False})
        return {'version':'task632-revision-review-1','dataset_digest':digest(self.revisions),
                'authenticated_approval':False,'is_gold':False,'training_export_eligible':False,'records':records}

    def synthetic_saved(self):
        v=self.fixture();r=v['records'][0]
        r.update({k:'SYNTHETIC TEST ONLY' for k in FIELDS})
        r.update(decision='ACCEPT_AS_DEVELOPMENT',review_timestamp='2026-11-29T12:00:00+07:00',checks=dict.fromkeys(CHECKS,'OK'),saved=True)
        return v

    def test_blank_revision_reviews_cannot_freeze(self):
        with self.assertRaises(ContractError):validate_review(self.fixture(),self.revisions)

    def test_actual_review_schema_and_old_payload_rejection(self):
        v=self.synthetic_saved();self.assertEqual(len(validate_review(v,self.revisions)),5)
        v['records'][0]['payload_digest']=self.revisions[0]['parent_payload_digest']
        with self.assertRaises(ContractError):validate_review(v,self.revisions)

    def test_gold_escalation_rejected(self):
        v=self.synthetic_saved();v['authenticated_approval']=True
        with self.assertRaises(ContractError):validate_review(v,self.revisions)

    def test_invalid_time_and_unresolved_issue_rejected(self):
        for stamp in ('2026-02-30T00:00:00Z','2026-11-29T00:00:00'):
            v=self.synthetic_saved();v['records'][0]['review_timestamp']=stamp
            with self.assertRaises(ContractError):validate_review(v,self.revisions)
        v=self.synthetic_saved();v['records'][0]['checks'][CHECKS[1]]='ISSUE'
        with self.assertRaises(ContractError):validate_review(v,self.revisions)

    def test_duplicate_and_inventory_rejected(self):
        v=self.synthetic_saved();v['records'][1]=v['records'][0]
        with self.assertRaises(ContractError):validate_review(v,self.revisions)
        v=self.synthetic_saved();v['records'].pop()
        with self.assertRaises(ContractError):validate_review(v,self.revisions)

    def test_eligibility_excludes_clarification_and_abstention(self):
        r=self.synthetic_saved()['records'][0]
        for q in self.revisions[3:]:self.assertFalse(eligibility(q,r)['retrieval_metrics'])
        self.assertFalse(eligibility(self.qs[-1],r)['retrieval_metrics'])
        self.assertTrue(eligibility(self.revisions[0],r)['retrieval_metrics'])
        r['checks'][CHECKS[4]]='NOT_APPLICABLE'
        self.assertFalse(eligibility(self.revisions[0],r)['retrieval_metrics'])

    def test_inventory_never_forces_24_accepts(self):
        records=validate_review(self.synthetic_saved(),self.revisions)
        result=assemble_inventory(self.qs,self.report,self.revisions,records)
        self.assertEqual(result['accepted_count'],20)
        self.assertEqual(len(result['quarantine']),9)  # five old superseded + four pending revisions
        self.assertFalse(result['independent_test_gold'])

    def test_integrity_failure_stops_freeze_before_output(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'SYNTHETIC.json';p.write_bytes(canonical(self.synthetic_saved()))
            with patch('data_pipeline.experimental.task632.freeze.require_integrity',side_effect=ContractError('blocked')):
                with self.assertRaisesRegex(ContractError,'blocked'):freeze(p,'0'*64)
            self.assertFalse((DATA/'freeze').exists())


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        def put(p,b):
            x=self.root/p;x.parent.mkdir(parents=True,exist_ok=True);x.write_bytes(b);return sha(x)
        artifact='historical.txt';h=put(artifact,b'frozen')
        base={'artifacts':[{'path':artifact,'sha256':h,'size_bytes':6}]}
        bh=put(guard.BASELINE,canonical(base));gh=put(guard.GUARD,b'frozen guard')
        self.prior={'historical_files':{artifact:h,guard.BASELINE:bh,guard.GUARD:gh},'new_files':{},'legacy_exact_extensions':{},'baseline_manifest_sha256':bh,'legacy_guard_sha256':gh}
        ph=put(guard.PRIOR,canonical(self.prior));self.pin=digest(self.prior)
        hist={**self.prior['historical_files'],guard.PRIOR:ph}
        np='docs/task73_remediation/v2/task632/new.json';nh=put(np,b'new')
        self.m={'version':'task632-extension-1','historical_files':hist,'new_files':{np:nh},'prior_manifest_canonical_digest':self.pin}
        self.legacy={'status':'VERIFIED','exit_code':0,'violations':[]}

    def check(self,m=None):
        m=m or self.m
        with patch.object(guard,'frozen_check',return_value=self.legacy):return guard.verify(self.root,m,digest(m),self.pin)

    def test_clean_fixture_pass(self):self.assertEqual(self.check()['extended_status'],'PASS')

    def test_old_file_change_cannot_be_rebaselined(self):
        (self.root/'historical.txt').write_bytes(b'changed')
        self.m['historical_files']['historical.txt']=sha(self.root/'historical.txt')
        r=self.check();self.assertEqual(r['extended_status'],'FAIL')
        self.assertIn('prior_seal_hash_mismatch',[e['code'] for e in r['hash_mismatches']])

    def test_new_artifact_change(self):
        (self.root/'docs/task73_remediation/v2/task632/new.json').write_bytes(b'tamper')
        self.assertEqual(self.check()['extended_status'],'FAIL')

    def test_unregistered_file_inside_authorized_namespace(self):
        (self.root/'docs/task73_remediation/v2/task632/surprise').write_text('new')
        self.assertEqual(self.check()['extended_status'],'FAIL')

    def test_manifest_tampering_with_original_pin_rejected(self):
        m=copy.deepcopy(self.m);m['new_files']={}
        with self.assertRaises(ContractError):guard.verify(self.root,m,digest(self.m),self.pin)

    def test_registration_removal_rejected(self):
        del self.m['historical_files']['historical.txt']
        with self.assertRaises(ContractError):self.check()

    def test_traversal_and_symlink_rejected(self):
        self.m['new_files']['../escape']='0'*64
        with self.assertRaises(ContractError):self.check()
        self.m['new_files'].pop('../escape')
        target=self.root/'docs/task73_remediation/v2/task632/new.json';target.unlink();target.symlink_to(self.root/'historical.txt')
        with self.assertRaises(ContractError):self.check()

    def test_unknown_legacy_violation_still_blocks(self):
        self.legacy={'status':'VIOLATIONS','exit_code':1,'violations':[{'path':'unknown','code':'hash_mismatch'}]}
        self.assertEqual(self.check()['extended_status'],'FAIL')

class ControlPathTests(unittest.TestCase):
    def test_manifest_control_symlink_rejected_before_load(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);target=root/'external.json';target.write_text('{}')
            manifest=root/guard.MANIFEST;manifest.parent.mkdir(parents=True);manifest.symlink_to(target)
            with patch.object(guard,'ROOT',root):
                with self.assertRaisesRegex(ContractError,'symlink'):guard.require_integrity(digest({}))

if __name__=='__main__':unittest.main()
