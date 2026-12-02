import copy,unittest
from .common import *
from .import_receipt import derive,conflicts
from data_pipeline.experimental.task634.adjudication import validate
from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode,IntegrityError
class ActualAdjudication(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=read(PARENT_DATA/'adjudication_dataset.json');cls.value=read(DATA/'raw/task634_adjudication_receipt.json');cls.original=read(HRDATA/'raw/task633b_blind_generation_review.json');cls.view,cls.cells,cls.changes,cls.summary=derive(cls.value,cls.data,cls.original)
    def test_actual_receipt_exact_sha_byte_preserved(self):self.assertEqual(sha(DATA/'raw/task634_adjudication_receipt.json'),RECEIPT_PIN)
    def test_exact_saved_two_groups_eight_cells(self):validate(self.value,self.data);self.assertEqual(len(self.cells),8);self.assertTrue(all(r['saved'] for r in self.value['records'].values()))
    def test_one_explicit_temporal_conflict_detected(self):
        flags=conflicts(self.value);self.assertEqual(len(flags),1);self.assertEqual((flags[0]['group_id'],flags[0]['rubric']),('ADJ634-2','temporal_accuracy'));self.assertEqual(flags[0]['explicit_rationale_score'],2);self.assertEqual(set(flags[0]['submitted_scores'].values()),{1})
    def test_seven_settled_cells_applied(self):self.assertEqual(self.summary['applied_rubric_cells'],7);self.assertEqual(self.summary['pending_rubric_cells'],1);self.assertEqual(sum(r['changed'] for r in self.changes),7)
    def test_pending_temporal_not_silently_chosen(self):
        for cid in ['C-9b57b66976f94d2ce86f','C-d30311ca69cf4554130b']:self.assertEqual(self.view['records'][cid]['scores']['temporal_accuracy'],self.original['records'][cid]['scores']['temporal_accuracy'])
        s=self.summary['rubric_distributions']['temporal_accuracy'];self.assertEqual(s['pending_excluded'],2);self.assertEqual(s['applicable_denominator'],3)
    def test_24_decisions_unchanged_4_accept_20_corrections(self):self.assertEqual(self.summary['original_decisions_preserved'],{'ACCEPT':4,'NEEDS_CORRECTION':20})
    def test_overall_distribution_9_11_4_is_rating_update_not_model_change(self):
        s=self.summary['rubric_distributions']['overall_quality'];self.assertEqual([s['score_0'],s['score_1'],s['score_2']],[9,11,4])
    def test_all_other_human_fields_verbatim(self):
        for cid,r in self.view['records'].items():
            for key in ['reviewer','timestamp','decision','rationale','saved']:self.assertEqual(r[key],self.original['records'][cid][key])
    def test_never_mutate_parent_or_raw_structures(self):
        value=copy.deepcopy(self.value);original=copy.deepcopy(self.original);derive(value,self.data,original);self.assertEqual(value,self.value);self.assertEqual(original,self.original)
    def test_new_receipt_rationales_not_truncated_or_rewritten(self):
        self.assertTrue(self.value['records']['ADJ634-2']['cells']['evidence_faithfulness']['rationale'].endswith('S1–'))
        self.assertIn('Chọn 2',self.value['records']['ADJ634-2']['cells']['temporal_accuracy']['rationale'])
    def test_wrong_parent_digest_rejected(self):
        v=copy.deepcopy(self.value);v['parent_review_sha256']='0'*64
        with self.assertRaises(ContractError):derive(v,self.data,self.original)
    def test_missing_rubric_rejected(self):
        v=copy.deepcopy(self.value);v['records']['ADJ634-2']['cells'].pop('temporal_accuracy')
        with self.assertRaises(ContractError):derive(v,self.data,self.original)
    def test_boolean_ordinal_rejected(self):
        v=copy.deepcopy(self.value);v['records']['ADJ634-2']['cells']['contradictions']['scores']['C-9b57b66976f94d2ce86f']=True
        with self.assertRaises(ContractError):derive(v,self.data,self.original)
    def test_duplicate_json_key_rejected(self):
        with self.assertRaises(IntegrityError):decode('{"records":{},"records":{}}')
    def test_no_training_authority_upgrade(self):self.assertFalse(self.summary['authenticated_approval']);self.assertFalse(self.summary['training_export_eligible'])
    def test_published_derivation_reproducible(self):self.assertEqual(self.summary,read(DOCS/'adjudication_summary.json'))
if __name__=='__main__':unittest.main()

class ConfirmedAdjudication(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from .confirmation import confirm
        cls.value=read(DATA/'raw/task634_adjudication_receipt.json');cls.data=read(PARENT_DATA/'adjudication_dataset.json');cls.original=read(HRDATA/'raw/task633b_blind_generation_review.json');cls.event=read(DATA/'confirmation/user_confirmation.json');cls.confirm=staticmethod(confirm);cls.view,cls.cells,cls.ledger,cls.summary=confirm(cls.value,cls.data,cls.original,cls.event)
    def test_actual_chat_confirmation_resolves_all_eight(self):self.assertEqual(self.summary['applied_rubric_cells'],8);self.assertEqual(self.summary['pending_rubric_cells'],0)
    def test_temporal_is_two_in_both_contexts(self):
        for cid in ['C-9b57b66976f94d2ce86f','C-d30311ca69cf4554130b']:self.assertEqual(self.view['records'][cid]['scores']['temporal_accuracy'],2)
    def test_temporal_denominator_no_pending_no_zero_imputation(self):
        s=self.summary['rubric_distributions']['temporal_accuracy'];self.assertEqual((s['NA'],s['applicable_denominator'],s['score_2'],s['pending_excluded']),(19,5,5,0))
    def test_original_json_scores_one_preserved(self):
        self.assertEqual(set(self.value['records']['ADJ634-2']['cells']['temporal_accuracy']['scores'].values()),{1});self.assertEqual(sha(DATA/'raw/task634_adjudication_receipt.json'),RECEIPT_PIN)
    def test_chat_timestamp_not_fabricated_as_human_timestamp(self):self.assertIsNone(self.event['human_timestamp']);self.assertEqual(self.event['exact_user_answer'],'2 cho cả hai context');self.assertIn('observed_at_utc',self.event)
    def test_wrong_confirmation_answer_rejected(self):
        e=copy.deepcopy(self.event);e['exact_user_answer']='1 cho cả hai context'
        with self.assertRaises(ContractError):self.confirm(self.value,self.data,self.original,e)
    def test_changed_parent_receipt_rejected(self):
        e=copy.deepcopy(self.event);e['receipt_sha256']='0'*64
        with self.assertRaises(ContractError):self.confirm(self.value,self.data,self.original,e)
    def test_confirmation_boolean_score_rejected(self):
        e=copy.deepcopy(self.event);e['confirmed_scores']['C-9b57b66976f94d2ce86f']=True
        with self.assertRaises(ContractError):self.confirm(self.value,self.data,self.original,e)
    def test_full_exact_content_pair_score_vectors_now_equal(self):
        for group in self.data['groups']:
            a,b=[r['context_id'] for r in group['records']];self.assertEqual(self.view['records'][a]['scores'],self.view['records'][b]['scores'])
    def test_confirmed_summary_reproduces_published_bytes(self):self.assertEqual(self.summary,read(DOCS/'confirmed_adjudication_summary.json'))
