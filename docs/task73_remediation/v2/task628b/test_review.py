"""Read-only real-artifact checks and in-memory adversarial mutations."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import copy
import unittest
from unittest.mock import patch
import prepare_review as builder
import validate_packet as validator


class ReviewPacketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b=validator.BASE;root=validator.ROOT
        cls.data=[validator.readj(b/'gold_content_audit.json'),validator.readl(b/'proposition_review_candidates.jsonl'),
            validator.readl(b/'atomic_claim_candidates.jsonl'),validator.readj(b/'holdout_source_reservation.json'),
            validator.readl(b/'pilot_benchmark_candidates.jsonl'),validator.readj(b/'legacy_benchmark_leakage_audit.json'),
            {r['case_id']:r for r in validator.readl(root/'data_pipeline/data/v2/evidence/task628/regression_cases.jsonl')},
            {r['record_id']:r for n in ['parsed_legal_articles','parsed_legal_supplements'] for r in validator.readl(root/f'data_pipeline/data/02_cleaned/{n}.jsonl')},
            {r['evidence_id']:r for r in validator.readl(root/'data_pipeline/data/v2/evidence/task628/approved_only/evidence_units.jsonl')},
            validator.readl(validator.OLD/'proposition_candidates.jsonl')]

    def changed(self,index,mutate):
        data=list(self.data);data[index]=copy.deepcopy(data[index]);mutate(data[index])
        return validator.validate(*data)

    def test_real_packet(self):self.assertEqual(validator.validate(*self.data),[])
    def test_bad_answer_span(self):self.assertIn('answer_span',self.changed(2,lambda x:x[0]['answer_span'].update(start=999999)))
    def test_bad_answer_hash(self):self.assertIn('answer_sha',self.changed(2,lambda x:x[0].update(answer_sha256='0'*64)))
    def test_fake_verdict(self):self.assertIn('gold_verdict_not_allowed',self.changed(2,lambda x:x[0].update(classification='SUPPORTED')))
    def test_fake_approval(self):self.assertIn('atomic_fake_approval',self.changed(2,lambda x:x[0].update(human_decision='ACCEPT')))
    def test_missing_prop_ref(self):self.assertIn('proposition_links',self.changed(2,lambda x:x[0].update(proposed_proposition_references=['missing'])))
    def test_missing_evidence_ref(self):self.assertIn('evidence_links',self.changed(2,lambda x:x[0].update(source_evidence_references=['missing'])))
    def test_atomic_gap(self):self.assertTrue(self.changed(2,lambda x:x.pop(0)))
    def test_wrong_prop_source(self):self.assertIn('source_span',self.changed(1,lambda x:x[0]['original'].update(text='altered')))
    def test_exposed_holdout(self):
        rid=self.data[3]['inventories']['train'][0]
        self.assertIn('reservation_exposure',self.changed(3,lambda x:x['reserved_source_ids'].append(rid)))
    def test_unreserved_pilot(self):self.assertIn('pilot_unreserved_source',self.changed(4,lambda x:x[0].update(source_record_ids=['missing'])))
    def test_current_law_not_certified(self):self.assertIn('current_law_claim',self.changed(4,lambda x:x[0].update(current_law_certification=True)))
    def test_no_draft_answer(self):self.assertIn('pilot_not_draft',self.changed(4,lambda x:x[0].update(answer='unapproved')))
    def test_wrong_legacy_question_count(self):self.assertIn('legacy_question_reconciliation',self.changed(5,lambda x:x.update(affected_benchmark_questions=0)))
    def test_wrong_legacy_sample_count(self):self.assertIn('legacy_sample_reconciliation_train',self.changed(5,lambda x:x.update(related_train_samples=0)))
    def test_conclusion_facets_blank(self):self.assertIn('conclusion_checklist',self.changed(0,lambda x:x['conclusion_audit'][0]['checklist'][0].update(human_decision='ACCEPT')))
    def test_heading_excluded(self):self.assertEqual(builder.split_claim('Điều 101. Tạm ứng tiền lương'),('Heading',[]))
    def test_not_line_equals_claim(self):
        kind,spans=builder.split_claim('Bên bán chuyển giấy tờ, bên mua phải trả tiền.')
        self.assertEqual(kind,'Compound claim');self.assertEqual(len(spans),2)
    def test_condition_not_detached(self):
        kind,spans=builder.split_claim('Nếu đủ điều kiện thì bên bán liên đới chịu trách nhiệm, nếu đến hạn không trả.')
        self.assertEqual(len(spans),1)
    def test_timing_alternative_not_detached(self):
        self.assertEqual(len(builder.split_claim('Thời điểm nhận giấy tờ hoặc đăng ký, nếu pháp luật có quy định.')[1]),1)
    def test_exactly_eight_scopes(self):self.assertEqual({r['primary_question_type'] for r in self.data[4]},set(builder.TARGETS))
    def test_no_old_writer_destination(self):
        with self.assertRaises(ValueError):builder.fresh_write('llm_finetuning_serving/data_processing/sft_train.jsonl',b'x')
    def test_fresh_only_existing_refused(self):
        with self.assertRaises((ValueError,FileExistsError)):builder.fresh_write(builder.BASE+'/gold_content_audit.json',b'x')
    def test_checklist_no_decisions(self):
        text=(validator.ROOT/builder.DOCS/'research_review_checklist.md').read_text()
        for line in text.splitlines():
            if line.startswith('| ') and not line.startswith('| Loại'):self.assertTrue(line.endswith('| | | |'))


if __name__=='__main__':unittest.main()
