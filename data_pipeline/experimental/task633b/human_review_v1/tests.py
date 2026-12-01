"""Actual review bindings plus isolated malformed-input tests; no fake approvals saved."""
import copy,unittest
from .common import *
from .import_review import validate_review,valid_time,bind,summarize
from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode,IntegrityError

class ReviewImport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.value=read(DATA/'raw/task633b_blind_generation_review.json');cls.data=read(OLD_DATA/'review/blind_dataset.json');cls.mapping=read(OLD_DATA/'review/private_run_mapping.json');cls.outputs=lines(OLD_DATA/'raw/results/generation_outputs.jsonl');cls.requests=lines(BASE_DATA.parent/'task633/requests.jsonl');cls.ids=read(BASE_DATA/'package_v2/pilot_selection.json')['request_ids'];cls.summary=read(DATA/'review_summary.json');cls.rows=lines(DATA/'bound_human_reviews.jsonl')
    def bad(self,mutate):
        v=copy.deepcopy(self.value);mutate(v)
        with self.assertRaises(ContractError):validate_review(v,self.data)
    def test_actual24_saved_digest_bound_reviews(self):self.assertIs(validate_review(self.value,self.data),self.value);self.assertEqual(len(self.rows),24)
    def test_raw_review_byte_hash_unchanged(self):self.assertEqual(sha(DATA/'raw/task633b_blind_generation_review.json'),REVIEW_PIN);self.assertEqual(read(DOCS/'IMPORT_VERIFICATION.json')['bytes'],34463)
    def test_missing_context_rejected(self):self.bad(lambda x:x['records'].pop(next(iter(x['records']))))
    def test_extra_context_rejected(self):self.bad(lambda x:x['records'].update({'C-unknown':next(iter(x['records'].values()))}))
    def test_wrong_dataset_digest_rejected(self):self.bad(lambda x:x.update(dataset_digest='0'*64))
    def test_authentication_upgrade_rejected(self):self.bad(lambda x:x.update(authenticated_approval=True))
    def test_training_export_upgrade_rejected(self):self.bad(lambda x:x.update(training_export_eligible=True))
    def test_unsaved_review_rejected(self):self.bad(lambda x:next(iter(x['records'].values())).update(saved=False))
    def test_bool_score_is_not_int_score(self):self.bad(lambda x:next(iter(x['records'].values()))['scores'].update(overall_quality=True))
    def test_missing_rubric_rejected(self):self.bad(lambda x:next(iter(x['records'].values()))['scores'].pop('overall_quality'))
    def test_invalid_calendar_and_no_timezone_rejected(self):
        self.assertFalse(valid_time('2026-02-30T03:00:00Z'));self.assertFalse(valid_time('2026-12-01T03:00:00'));self.assertTrue(valid_time('2026-12-01T03:00:00+07:00'))
    def test_accept_with_zero_rejected(self):self.bad(lambda x:next(iter(x['records'].values())).update(decision='ACCEPT'))
    def test_duplicate_json_keys_rejected_before_review_validation(self):
        with self.assertRaises(IntegrityError):decode('{"records":{},"records":{}}')
    def test_mapping_exact24_prespecified_request_ids(self):
        rows=bind(self.value,self.data,self.mapping,self.outputs,self.requests,self.ids);self.assertEqual({r['request_id'] for r in rows},set(self.ids));self.assertEqual(len({r['question_id'] for r in rows}),4)
    def test_original_output_mutation_rejected(self):
        outputs=copy.deepcopy(self.outputs);outputs[0]['inference']['raw_text']+='tampered'
        # Select an actual reviewed output, not any of the120 unreviewed ones.
        selected=next(t for t in outputs if t['request_id'] in self.ids);selected['inference']['raw_text']+='tampered'
        with self.assertRaises(ContractError):bind(self.value,self.data,self.mapping,outputs,self.requests,self.ids)
    def test_private_mapping_group_mutation_rejected(self):
        mapping=copy.deepcopy(self.mapping);next(iter(mapping.values()))[0]['group']='G9'
        with self.assertRaises(ContractError):bind(self.value,self.data,mapping,self.outputs,self.requests,self.ids)
    def test_context_mapping_mutation_rejected(self):
        data=copy.deepcopy(self.data);data['groups'][0]['context_variants'][0]['input_evidence']+='tampered'
        with self.assertRaises(ContractError):bind(self.value,data,self.mapping,self.outputs,self.requests,self.ids)
    def test_decision_summary4_accept20_correction(self):self.assertEqual(self.summary['decisions'],{'ACCEPT':4,'NEEDS_CORRECTION':20});self.assertEqual(self.summary['semantic_review_coverage_of_all144'],{'reviewed':24,'unreviewed':120})
    def test_NA_is_excluded_not_zero_imputed(self):
        score=self.summary['rubric_distributions']['citation_correctness'];self.assertEqual(score,{'score_0':11,'score_1':5,'score_2':4,'NA':4,'applicable_denominator':20,'total_reviews':24})
    def test_2_identical_content_discrepancies_preserved(self):
        groups=self.summary['identical_content_rating_discrepancies'];self.assertEqual(len(groups),2)
        rental=next(g for g in groups if any('G2-DEV631-5bdd' in x for x in g['request_ids']));self.assertEqual(rental['differing_scores']['overall_quality'],[0,1]);self.assertFalse(rental['decisions_differ'])
    def test_all_human_fields_verbatim_no_trim_or_instruction_execution(self):
        for row in self.rows:self.assertEqual(row['raw_human_record'],self.value['records'][row['blind_context_id']])
        self.assertEqual(len(self.summary['reviewer_strings_raw']),2);self.assertEqual(len(self.summary['trimmed_name_forms_diagnostic_only']),1)
        self.assertTrue(any('Copy để dán' in r['rationale'] for r in self.value['records'].values()))
    def test_no_training_or_identity_promotion(self):self.assertFalse(self.summary['training_export_eligible']);self.assertEqual(self.value['authenticated_approval'],False)

if __name__=='__main__':unittest.main()
