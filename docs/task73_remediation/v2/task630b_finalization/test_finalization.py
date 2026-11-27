"""Artifact/contract regression checks. No fabricated review fixtures exported."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[4]
D = Path(__file__).resolve().parent
I = ROOT / 'docs/task73_remediation/v2/task630b_review_import'
B = ROOT / 'docs/task73_remediation/v2/task630b'


def read(p):
    return json.loads(p.read_text())


def lines(p):
    return [json.loads(l) for l in p.read_text().splitlines()]


def digest(o):
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


class FinalizationTests(unittest.TestCase):
    def workflow_errors(self, record):
        # Reuse frozen completion logic against the newly bound revision in memory.
        script = """
const fs=require('fs'),ui=require(process.argv[1]+'/workspace_script.js');
const inv=JSON.parse(fs.readFileSync(process.argv[1]+'/batch1_review_inventory.json'));
const p=JSON.parse(fs.readFileSync(process.argv[2]));
const r=JSON.parse(fs.readFileSync(0,'utf8'));
console.log(JSON.stringify(ui.issues(r,{...inv.items[36],revision:p},inv.checks)));
"""
        result = subprocess.run(['node', '-e', script, str(B),
                                 str(I / 'sample37_correction_proposal.json')],
                                input=json.dumps(record), text=True,
                                capture_output=True, check=True)
        return json.loads(result.stdout)

    def test_exact_correction_completion_uses_existing_contract(self):
        r = read(D / 'researcher_correction_decision.json')
        self.assertEqual(self.workflow_errors(r['researcher_review_record']), [])
        p = read(I / 'sample37_correction_proposal.json')
        self.assertEqual(digest(p['revision_payload']), r['selected_payload_sha256'])
        self.assertEqual(p['revision_id'], r['selected_payload_id'])

    def test_missing_new_identity_timestamp_or_checklist_cannot_close(self):
        r = read(D / 'researcher_correction_decision.json')['researcher_review_record']
        for field in ['actual_reviewer_identity', 'actual_review_timestamp', 'content_checklist']:
            bad = copy.deepcopy(r)
            bad[field] = {} if field == 'content_checklist' else None
            self.assertTrue(self.workflow_errors(bad), field)

    def test_stale_digest_and_unresolved_issue_cannot_close(self):
        r = read(D / 'researcher_correction_decision.json')['researcher_review_record']
        bad = copy.deepcopy(r)
        bad['selected_payload_digest'] = '0' * 64
        self.assertTrue(self.workflow_errors(bad))
        bad = copy.deepcopy(r)
        bad['content_checklist']['Đúng phạm vi'] = 'ISSUE'
        self.assertTrue(self.workflow_errors(bad))

    def test_old_history_and_other_42_records_unchanged(self):
        old = lines(I / 'recorded_review_records.jsonl')
        history = lines(D / 'batch1_review_history.jsonl')
        self.assertEqual(history[:43], old)
        self.assertEqual(len(history), 44)
        self.assertEqual(history[36]['researcher_review_record']['decision'], 'NEEDS_CORRECTION')
        self.assertEqual(history[-1]['researcher_review_record']['decision'], 'ACCEPT_AS_SCOPED')
        self.assertNotEqual(history[36]['selected_payload_sha256'], history[-1]['selected_payload_sha256'])
        self.assertIn('NHÁP DO AI', history[0]['researcher_review_record']['rationale'])

    def test_frozen_inventory_has_one_payload_per_root_and_real_digests(self):
        inv = read(D / 'accepted_inventory.json')
        self.assertEqual(digest(inv['bindings']), inv['binding_digest'])
        self.assertEqual(len(inv['bindings']), 70)
        self.assertEqual(len({r['original_candidate_id'] for r in inv['bindings']}), 70)
        accepted = lines(D / 'batch1_accepted_research_candidates.jsonl')
        self.assertEqual(len(accepted), 43)
        for r in accepted:
            self.assertEqual(digest(r['selected_payload']), r['review_record']['selected_payload_sha256'])
        old = {r['review_record']['original_candidate_id']: r for r in lines(I / 'accepted_research_candidates.jsonl')}
        for r in accepted:
            key = r['review_record']['original_candidate_id']
            if key in old:
                self.assertEqual(r, old[key])

    def test_no_authentication_gold_or_release_synthesized(self):
        inv = read(D / 'accepted_inventory.json')
        for r in inv['bindings']:
            self.assertEqual(r['authenticated_approval'], 'NOT_PROVIDED')
            self.assertFalse(r['training_export_eligible'])
        p = read(I / 'sample37_correction_proposal.json')['revision_payload']
        final = lines(D / 'batch1_accepted_research_candidates.jsonl')[36]
        self.assertEqual(final['selected_payload'], p)
        self.assertEqual(p['review_status'], 'PENDING')  # Historical immutable metadata.
        self.assertFalse(final['release_eligible'])

    def test_actual_distribution_not_original_or_hypothetical(self):
        q = read(D / 'quality_analysis.json')['final_accepted']
        self.assertEqual(q['combined']['count'], 70)
        self.assertEqual(q['batch1']['count'], 43)
        self.assertEqual(q['combined']['answer_families']['VERBATIM_EXTRACTIVE'], 41)
        self.assertEqual(q['combined']['answer_families']['FAITHFUL_PARAPHRASE'], 9)
        self.assertEqual(q['batch1']['revision_count'], 22)

    def test_holdout_group_and_baseline_preexisting_files_unchanged(self):
        q = read(D / 'quality_analysis.json')['validation']
        self.assertEqual(q['holdout_violations'], [])
        self.assertEqual(q['group_conflicts'], [])
        for path, sha in read(D / 'pre_finalization_snapshot.json')['snapshot'].items():
            self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), sha, path)


if __name__ == '__main__':
    unittest.main()
