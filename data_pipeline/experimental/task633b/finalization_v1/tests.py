"""Actual artifact regressions + isolated negative fixtures. No generated/review outputs fabricated."""
import unittest,copy,csv,json,re
from .common import *
from .analyze import technical,diagnostic,quantile,TECH,CANDIDATES
from .import_actual import startup_validate
from data_pipeline.experimental.task633b.recovery_v2.portable.core import archive_read,IntegrityError

class ActualFinalization(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.imp=read(DOCS/'IMPORT_VERIFICATION.json');cls.audit=lines(DOCS/'per_request_error_audit.jsonl');cls.outputs=lines(DATA/'raw/results/generation_outputs.jsonl');cls.summary=read(DATA/'analysis_summary.json');cls.rows=read(DATA/'generation_metrics.json')
    def test_researcher_archive_pins_match_preserved_bytes(self):
        self.assertEqual(sha(DATA/'raw/task633b_results_v1.zip'),RESULT_PIN);self.assertEqual(sha(DATA/'raw/task633b_v1_startup_logs_0b5211fabc30.zip'),STARTUP_PIN)
    def test_version_taken_from_manifest_not_v1_filename(self):self.assertEqual(self.imp['execution_version'],'task633b-generation-execution-2');self.assertTrue(self.imp['filename_version_not_inferred'])
    def test_actual144_outputs_unique24_questions_six_arms(self):
        self.assertEqual(len(self.audit),144);self.assertEqual(len({t['request_id'] for t in self.audit}),144);self.assertEqual(len({t['question_id'] for t in self.audit}),24)
        self.assertEqual(Counter(t['group'] for t in self.audit),dict.fromkeys(['G'+str(i) for i in range(6)],24))
    def test_primary16_unchanged_and_technical_citations_not_imputed(self):
        failed=[x for x in self.audit if not x['primary_schema_valid']];self.assertEqual(len(failed),16);self.assertTrue(all(x['primary_technical_citation_valid'] is None for x in failed))
        self.assertEqual(sum(x['primary_technical_citation_valid'] is False for x in self.audit),5)
    def test_all4_truncations_are512_no_eos_same_question(self):
        truncated=[t for t in self.outputs if t['inference']['possibly_truncated']];self.assertEqual(len(truncated),4);self.assertEqual({t['question_id'] for t in truncated},{'DEV631-5bddadc6e34d39872ac8e583'})
        self.assertTrue(all(t['inference']['output_tokens']==512 and not t['inference']['ended_with_eos'] and t['status']=='GENERATED_PARSE_FAILURE' for t in truncated))
    def test_parse_causes_and_enum_distribution_recomputed(self):self.assertEqual(self.summary['parse_failure_causes'],{'MALFORMED_JSON':4,'MARKDOWN_FENCE':1,'SCHEMA':11});self.assertEqual(self.summary['schema_bad_enum_distribution'],{'SNAPSHOT':5,'SUFFICIENT_EVIDENCE':6})
    def test_diagnostic_fence_rescue_never_promotes_primary(self):
        selected=[x for x in self.audit if x['diagnostic_only']['transformation']=='STRIP_OUTER_FENCE'];self.assertEqual(len(selected),1);self.assertFalse(selected[0]['primary_schema_valid']);self.assertTrue(selected[0]['diagnostic_only']['schema_valid'])
    def test_paired_hybrid_five_failures_exact_messages_and_tokens(self):
        c=read(DATA/'paired_context_comparison.json')[1];bad=[x for x in c['per_question'] if x['left_parse_failure'] or x['right_parse_failure']]
        self.assertEqual(len(bad),5);self.assertTrue(all(x['messages_equal'] and x['token_ids_equal'] and x['context_text_equal'] and not x['context_objects_equal'] for x in bad))
        self.assertEqual(c['counts']['messages_equal'],14);self.assertEqual(c['counts']['raw_outputs_equal'],17)
    def test_annotation_gap_has_real_alternative_support_not_hallucination_verdict(self):
        alt=read(DATA/'alternative_evidence_audit.json');self.assertEqual(len(alt['records']),2)
        for r in alt['records']:
            self.assertTrue(r['alternative_support_candidate']['exact_quote_in_model_context']);self.assertIn('khoản 2 Điều 15',r['alternative_support_candidate']['quote']);self.assertEqual(r['alternative_support_candidate']['covering_input_citation_labels'],['S3']);self.assertEqual(r['semantic_grounding_verdict'],'UNKNOWN_PENDING_HUMAN_REVIEW');self.assertFalse(r['primary_scores_or_annotation_changed'])
    def test_all144_runtime_pre_post_activation_verified(self):self.assertEqual(self.imp['before_after_and_activation_checks'],{'requests':144,'valid_before':144,'valid_after':144,'valid_activation':144});self.assertEqual(self.imp['model_runtime_validation']['compute_dtype_distribution'],{'torch.float16':252})
    def test_resource_total_and_tokens_recompute_sorted_order(self):
        source=read(DATA/'raw/results/resource_consumption.json');self.assertEqual(sum(t['inference']['seconds'] for t in sorted(self.outputs,key=lambda x:x['request_id'])),source['successful_generation_seconds']);self.assertEqual(sum(t['inference']['output_tokens'] for t in self.outputs),19889)
    def test_csv_has6_arms_and_all_correct_denominators(self):
        with (DOCS/'generation_metrics.csv').open(newline='') as f:csvrows=list(csv.DictReader(f))
        self.assertEqual(len(csvrows),7)
        self.assertEqual(int(csvrows[-1]['schema_compliant']),128);self.assertEqual(int(csvrows[-1]['technical_citation_valid']),123);self.assertEqual(int(csvrows[-1]['outputs']),144)
    def test_each_request_preserves_unknown_semantics_and_binding(self):
        originals={x['request_id']:x for x in self.outputs}
        for x in self.audit:
            self.assertEqual(x['original_record_digest'],originals[x['request_id']]['record_digest']);self.assertEqual(x['semantic_verdict'],'UNKNOWN_PENDING_HUMAN_REVIEW');self.assertFalse(x['human_review_present']);self.assertTrue(set(x['technical_labels'])<=set(TECH));self.assertTrue(set(x['candidate_labels'])<=set(CANDIDATES))
    def test_pilot_prespecified24_and_blank_context_reviews(self):
        data=read(DATA/'review/blind_dataset.json');private=read(DATA/'review/private_run_mapping.json');pilot=read(BASE_DATA/'package_v2/pilot_selection.json')
        self.assertEqual({x['request_id'] for entries in private.values() for x in entries},set(pilot['request_ids']));self.assertEqual(len(data['groups']),17)
        variants=[v for g in data['groups'] for v in g['context_variants']];self.assertEqual(len(variants),24)
        for v in variants:self.assertFalse(v['human_review']['saved']);self.assertIsNone(v['human_review']['reviewer']);self.assertTrue(all(x is None for x in v['human_review']['scores'].values()))
    def test_blind_dataset_no_arm_config_request_identity(self):
        text=canonical(read(DATA/'review/blind_dataset.json')).decode();self.assertNotRegex(text,r'"(?:G[0-5]|E[1-9])"');self.assertNotIn('request_id',text);self.assertNotIn('experiment_id',text);self.assertNotIn('loader_protocol',text)
    def test_only_one_actual_review_workspace(self):
        self.assertEqual([p.name for p in DOCS.glob('*.html')],['blind_generation_review.html']);html=(DOCS/'blind_generation_review.html').read_text();self.assertNotIn('DATA_JSON',html);self.assertIn('overall_quality',html)
    def test_sft70_hashes_and_exposure_not_training_release(self):
        a=read(DATA/'sft70_readiness_audit.json');self.assertEqual(a['selected_payload_hashes_verified'],70);self.assertEqual(a['known_generated_context_overlapping_candidates'],7);self.assertEqual(a['known_dev_target_overlapping_candidates'],0);self.assertFalse(a['training_export_eligible']);self.assertEqual(a['strict_training_gate']['exit_code'],1)
    def test_preserved_startup_two_failures_no_fake_generation(self):
        b=archive_read(DATA/'raw/task633b_v1_startup_logs_0b5211fabc30.zip',STARTUP_PIN);result=startup_validate(b);self.assertEqual(len(result['records']),2);self.assertTrue(all(not r['generation_called'] for r in result['records']))
    def test_startup_checksum_mutation_rejected(self):
        b=archive_read(DATA/'raw/task633b_v1_startup_logs_0b5211fabc30.zip',STARTUP_PIN);name=next(n for n in b if n.startswith('original_state/'));b[name]+=b' '
        with self.assertRaises(ContractError):startup_validate(b)
    def test_quantile_type7_not_nearest_rank(self):self.assertEqual(quantile([1,2,3,4],.95),3.8499999999999996);self.assertEqual(quantile([1,2],.5),1.5)
    def test_small_negative_schema_fixture_not_primary_normalization(self):
        raw='{"answer":"fixture only","citations":[],"answerability_response":"SUFFICIENT_EVIDENCE","missing_information":[]}'
        labels,value,strict,error=technical(raw,[],True,False);self.assertIn('OUTPUT_SCHEMA_VIOLATION',labels);self.assertIsNone(strict);self.assertFalse(diagnostic(raw,[],True)['schema_valid'])
    def test_primary_reports_have_no_fabricated_semantic_accuracy(self):
        self.assertEqual(self.summary['semantic_review'],'PENDING; no semantic scores or legal accuracy rates');self.assertEqual(self.imp['review']['human_reviews'],0)

from collections import Counter
if __name__=='__main__':unittest.main()
