"""Source-derived regression fixtures; destructive tests touch temporary copies only."""
from copy import deepcopy
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from data_pipeline.schemas import legal_evidence_v2 as contract
from data_pipeline.utils import extract_legal_evidence_v2 as extractor
from data_pipeline.utils import map_question_evidence_v2 as mapper
from data_pipeline.utils import evaluate_legal_coverage_v2 as evaluator
from data_pipeline.utils import build_legal_evidence_v2 as builder
from data_pipeline.utils import validate_legal_evidence_v2 as validator
from data_pipeline.utils import build_task628_regression_fixtures as fixture_builder


class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        full=contract.load_annotations(contract.load_context())
        selected={a['source_record_id'] for a in full['gold']['annotations']}
        selected.update(ref['source_record_id'] for q in full['gold']['questions'] for ref in q['references'])
        for mode in contract.MODES:
            rows=full['projections'][mode][contract.PROJECTION_NAMES[mode]]
            selected.add(next(r['source_record_id'] for r in rows if r['source_record_snapshot']['record_type']=='annex'))
        selected.add('DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-1')
        selected.add('DOC::LUAT_43_2019_QH14::CHAP-I::ART-6')
        selected.add('DOC::ND_145_2020_ND_CP::ANNEX-III::ART-1')
        selected.add(next(r['source_record_id'] for r in full['projections']['audit-all'][contract.PROJECTION_NAMES['audit-all']] if r['review_status']=='NEEDS_REVIEW'))
        cls.context=dict(full)
        cls.context['projections']=deepcopy(full['projections'])
        for mode in contract.MODES:
            name=contract.PROJECTION_NAMES[mode]
            cls.context['projections'][mode][name]=[r for r in cls.context['projections'][mode][name] if r['source_record_id'] in selected]
        cls.bundles={mode:builder.build_bundle(cls.context,mode) for mode in contract.MODES}

    def setUp(self):
        self.bundle=deepcopy(self.bundles['approved-only'])

    def resign(self,bundle=None):
        bundle=self.bundle if bundle is None else bundle
        bundle['evidence_manifest.json']['artifact_sha256']=contract.digest_artifacts({k:v for k,v in bundle.items() if k!='evidence_manifest.json'})

    def check(self,bundle=None,context=None,mode='approved-only'):
        return validator.validate_evidence(context or self.context,self.bundle if bundle is None else bundle,mode)

    def result(self,suffix):
        return next(r for r in self.bundle['coverage_results.jsonl'] if r['case_id'].endswith(suffix))

    def unit(self,kind):
        return next(u for u in self.bundle['evidence_units.jsonl'] if u['evidence_type']==kind)

    def test_valid_artifacts(self):self.assertTrue(self.check()['success'])

    def test_all_source_content_retained(self):
        roots=[u for u in self.bundle['evidence_units.jsonl'] if u['parent_evidence_id'] is None]
        source=self.context['projections']['approved-only'][contract.PROJECTION_NAMES['approved-only']]
        self.assertEqual({u['source_record_id']:u['evidence_text'] for u in roots},{r['source_record_id']:r['full_content'] for r in source})

    def test_every_unit_span_is_literal(self):
        source={r['source_record_id']:r for r in self.context['projections']['approved-only'][contract.PROJECTION_NAMES['approved-only']]}
        for u in self.bundle['evidence_units.jsonl']:
            s=u['evidence_span'];self.assertEqual(u['evidence_text'],source[u['source_record_id']]['full_content'][s['start']:s['end']])

    def test_missing_clause_detected(self):
        r=self.result('CLAUSE3-ONLY');self.assertEqual(len(r['missing_evidence']),2);self.assertEqual(r['reviewed_evidence_coverage'],1/3)

    def test_missing_point_detected(self):
        self.bundle['evidence_units.jsonl'].remove(self.unit('POINT'));self.resign();self.assertFalse(self.check()['success'])

    def test_answer_missing_required_point(self):
        point=self.unit('POINT');q=deepcopy(self.bundle['question_evidence_mapping.jsonl'][0])
        q['required_evidence']=[point['evidence_id']];q['required_set_status']='VERIFIED'
        case={'case_id':'point-answer-fixture','answer':'','question_id':q['question_id']}
        review={'question_id':q['question_id'],'answer_sha256':contract.content_sha(''),
                'annotation_fingerprint':q['annotation_fingerprint'],'covered_evidence':[],
                'missing_evidence':[point['evidence_id']],'unresolved_evidence':[],
                'provenance':self.context['gold']['annotations'][0]['review']}
        case['answer_review']=review
        result=evaluator.evaluate_coverage(case,q,self.bundle['evidence_units.jsonl'],[review])
        self.assertEqual(result['dimensions']['point']['coverage'],0)
        self.assertEqual(result['missing_evidence'],[point['evidence_id']])

    def test_missing_exception_detected(self):
        r=self.result('MISSING-EXCEPTION');self.assertTrue(r['missing_evidence']);self.assertEqual(r['dimensions']['exception']['coverage'],0)

    def test_missing_condition_detected(self):
        self.assertTrue(self.result('MISSING-CONDITION')['missing_evidence'])

    def test_wrong_amount_limit_detected(self):self.assertTrue(self.result('WRONG-LIMIT')['conflicting_claims'])

    def test_wrong_deadline_detected(self):self.assertTrue(self.result('WRONG-DEADLINE')['conflicting_claims'])

    def test_wrong_subject_detected(self):self.assertTrue(self.result('WRONG-SUBJECT')['conflicting_claims'])

    def test_correct_quotes_wrong_conclusion(self):
        r=self.result('WRONG-CONCLUSION');self.assertEqual(r['literal_coverage'],1);self.assertIsNone(r['coverage']);self.assertEqual(r['review_status'],'FAIL')

    def test_foreign_source_not_accepted(self):
        r=self.result('FOREIGN-SOURCE');self.assertEqual(r['literal_coverage'],0);self.assertTrue(r['unsupported_claims'])

    def test_span_tampering_after_resign_detected(self):
        self.unit('CLAUSE')['evidence_span']['end']-=1;self.resign();self.assertFalse(self.check()['success'])

    def test_source_fingerprint_mismatch_detected(self):
        self.unit('CLAUSE')['source_content_sha256']='0'*64;self.resign();self.assertFalse(self.check()['success'])

    def test_extractor_checks_fingerprint_before_extracting(self):
        r=deepcopy(self.context['projections']['approved-only'][contract.PROJECTION_NAMES['approved-only']][0])
        r['full_content']+=' edited'
        with self.assertRaisesRegex(ValueError,'fingerprint'):extractor.extract_record(r,'approved-only')

    def test_duplicate_evidence_id_detected(self):
        self.bundle['evidence_units.jsonl'].append(deepcopy(self.unit('POINT')));self.resign();self.assertFalse(self.check()['success'])

    def test_missing_parent_detected(self):
        self.unit('POINT')['parent_evidence_id']='missing';self.resign();self.assertFalse(self.check()['success'])

    def test_multi_scope_question_has_multiple_required_units(self):
        q=next(m for m in self.bundle['question_evidence_mapping.jsonl'] if m['question_id']=='AUDIT6-10')
        self.assertIn('MULTI_CLAUSE',q['question_types']);self.assertIn('EXCEPTIONS',q['question_types']);self.assertEqual(len(q['required_evidence']),3)

    def test_insufficient_question_is_unresolved(self):
        q=next(m for m in self.bundle['question_evidence_mapping.jsonl'] if m['question_id']=='SCOPE-UNRESOLVED')
        self.assertEqual(q['mapping_status'],'UNRESOLVED');self.assertEqual(q['required_set_status'],'UNKNOWN')

    def test_review_source_not_in_approved_only(self):
        self.assertTrue(all(u['review_status']=='APPROVED' for u in self.bundle['evidence_units.jsonl']))
        record=next(r for r in self.context['projections']['audit-all'][contract.PROJECTION_NAMES['audit-all']] if r['review_status']=='NEEDS_REVIEW')
        with self.assertRaises(ValueError):extractor.extract_record(record,'approved-only')

    def test_audit_all_cannot_promote_to_training(self):
        b=deepcopy(self.bundles['audit-all']);self.assertTrue(self.check(b,mode='audit-all')['success'])
        self.assertTrue(all(not u['eligible_for_approved_consumers'] for u in b['evidence_units.jsonl']))
        b['evidence_units.jsonl'][0]['eligible_for_approved_consumers']=True;self.resign(b);self.assertFalse(self.check(b,mode='audit-all')['success'])

    def test_evaluator_refuses_forged_approved_mapping_for_audit_all(self):
        q=deepcopy(self.bundle['question_evidence_mapping.jsonl'][0]);case=self.context['cases'][0]
        with self.assertRaisesRegex(ValueError,'unapproved_required_evidence'):
            evaluator.evaluate_coverage(case,q,self.bundles['audit-all']['evidence_units.jsonl'])

    def test_supplement_cannot_be_an_article(self):
        self.unit('SUPPLEMENT')['evidence_type']='ARTICLE';self.resign();self.assertFalse(self.check()['success'])

    def test_unsupported_claim_detected(self):self.assertTrue(self.result('UNSUPPORTED-CLAIM')['unsupported_claims'])

    def test_paraphrase_requires_semantic_review(self):
        r=self.result('PARAPHRASE-UNREVIEWED');self.assertEqual(r['semantic_status'],'UNKNOWN');self.assertIsNone(r['coverage'])

    def test_full_quotes_missing_reviewed_conclusion_not_100_semantic(self):
        r=next(r for r in self.bundle['coverage_results.jsonl'] if r['case_id']=='AUDIT6-10-FULL-SOURCE')
        self.assertEqual(r['literal_coverage'],1);self.assertEqual(r['reviewed_evidence_coverage'],1);self.assertIsNone(r['coverage'])

    def test_unverified_required_set_has_no_denominator(self):
        r=self.result('SCOPE-CLAUSE-NO-GOLD');self.assertIsNone(r['literal_coverage']);self.assertIsNone(r['coverage'])

    def test_tampered_projection_after_manifest_detected(self):
        from data_pipeline.utils.validate_corpus_projection_v2 import validate_bundle
        full=contract.load_inputs();b=deepcopy(self.context['projections']['approved-only'])
        b[contract.PROJECTION_NAMES['approved-only']][0]['full_content']+=' adversarial'
        self.assertFalse(validate_bundle(full,b,'approved-only')['success'])

    def test_span_literal_alone_does_not_verify_structure(self):
        r=deepcopy(self.context['projections']['approved-only'][contract.PROJECTION_NAMES['approved-only']][0])
        r['hierarchy']['source_node']['children'][0]['parent_id']='wrong'
        with self.assertRaises(ValueError):extractor.extract_record(r,'approved-only')

    def test_physical_blank_lines_mapped_without_modifying_source(self):
        units=[u for u in self.bundle['evidence_units.jsonl'] if u['source_record_id']=='DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-1']
        self.assertEqual(len([u for u in units if u['evidence_type']=='CLAUSE']),3)
        self.assertTrue(all(u['confidence_status']=='VERIFIED' for u in units))

    def test_original_label_spacing_preserved(self):
        u=next(u for u in self.bundle['evidence_units.jsonl'] if u['ast_node_id']=='DOC::LUAT_43_2019_QH14::CHAP-I::ART-6::CLAUSE-3')
        self.assertTrue(u['evidence_text'].startswith('3.Thủ'))

    def test_form_template_not_treated_as_numbered_new_law(self):
        units=[u for u in self.bundle['evidence_units.jsonl'] if u['source_record_id']=='DOC::ND_145_2020_ND_CP::ANNEX-III::ART-1']
        self.assertTrue(any(u['evidence_type']=='UNNUMBERED' and 'Trích tiền' in u['evidence_text'] for u in units))
        self.assertTrue(all(not u['current_law_eligible'] for u in units))

    def test_uncertain_AST_boundary_goes_to_review_without_content_loss(self):
        record=deepcopy(next(r for r in self.context['projections']['approved-only'][contract.PROJECTION_NAMES['approved-only']] if r['source_record_id'].endswith('::ART-450')))
        record['hierarchy']['source_node']['children'][0]['metadata']['source_content']='not the source'
        units,queue=extractor.extract_record(record,'approved-only')
        self.assertTrue(queue);self.assertEqual(units[0]['evidence_text'],record['full_content'])
        self.assertTrue(all(u['confidence_status']=='NEEDS_REVIEW' for u in units))

    def test_unnumbered_source_article_kept(self):
        u=next(u for u in self.bundle['evidence_units.jsonl'] if u['source_record_id'].endswith('::ART-41') and u['evidence_type']=='UNNUMBERED')
        self.assertIn('học tập suốt đời',u['evidence_text']);self.assertIsNone(u['clause_id'])

    def test_candidate_tags_not_verified_by_keywords(self):
        self.assertTrue(any(t['status']=='CANDIDATE' for u in self.bundle['evidence_units.jsonl'] for t in u['evidence_tags']))
        self.unit('POINT')['evidence_tags'].append({'tag':'CONDITION','status':'VERIFIED'})
        self.resign();self.assertFalse(self.check()['success'])

    def test_cannot_hide_gold_full_article_clause(self):
        c=deepcopy(self.context);a=next(a for a in c['gold']['annotations'] if a['question_id']=='AUDIT6-15');a['required_references'].pop()
        with self.assertRaisesRegex(ValueError,'gold_full_article_clause_gap'):builder.build_bundle(c,'approved-only')

    def test_coverage_tamper_100_detected_after_resign(self):
        self.result('SCOPE-CLAUSE-NO-GOLD')['coverage']=1;self.resign();self.assertFalse(self.check()['success'])

    def test_mapping_promotion_detected(self):
        self.bundle['question_evidence_mapping.jsonl'][-1]['mapping_status']='VERIFIED';self.resign();self.assertFalse(self.check()['success'])

    def test_provenance_tamper_detected(self):
        self.unit('CLAUSE')['provenance']['source_location']['line']+=1;self.resign();self.assertFalse(self.check()['success'])

    def test_review_queue_cannot_hide_uncertainty(self):
        self.bundle['evidence_review_queue.json']['records']=[];self.resign();self.assertFalse(self.check()['success'])

    def test_manifest_cross_mode_mix_detected(self):
        self.bundle['evidence_manifest.json']['mode']='audit-all';self.resign();self.assertFalse(self.check()['success'])

    def test_raw_disk_tampering_detected_in_temporary_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp).resolve()
            for name,rel in contract.paths('approved-only').items():
                target=root/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(contract.artifact_bytes(name,self.bundle[name]))
            target=root/contract.paths('approved-only')['evidence_units.jsonl']
            target.write_bytes(target.read_bytes()+b'\n')
            with self.assertRaises(ValueError):validator.read_evidence_bundle(root,'approved-only')

    def test_validator_does_not_call_engine_modules(self):
        with patch.object(extractor,'extract_all',side_effect=AssertionError),patch.object(mapper,'map_question',side_effect=AssertionError),patch.object(evaluator,'evaluate_coverage',side_effect=AssertionError),patch.object(builder,'build_bundle',side_effect=AssertionError):
            self.assertTrue(self.check()['success'])

    def test_reproducible_bundle_bytes(self):
        other=builder.build_bundle(self.context,'approved-only')
        self.assertEqual(contract.digest_artifacts(other),contract.digest_artifacts(self.bundle))

    def test_unknown_answer_review_not_trusted(self):
        q=self.bundle['question_evidence_mapping.jsonl'][0];case=deepcopy(self.context['cases'][0])
        r=evaluator.evaluate_coverage(case,q,self.bundle['evidence_units.jsonl'],[])
        self.assertIsNone(r['reviewed_evidence_coverage']);self.assertIsNone(r['coverage'])

    def test_review_is_bound_to_exact_answer(self):
        q=self.bundle['question_evidence_mapping.jsonl'][0];case=deepcopy(self.context['cases'][0]);case['answer']+=' changed'
        r=evaluator.evaluate_coverage(case,q,self.bundle['evidence_units.jsonl'],[case['answer_review']])
        self.assertIsNone(r['reviewed_evidence_coverage'])

    def test_duplicate_units_not_accepted_by_evaluator(self):
        u=self.bundle['evidence_units.jsonl'];q=self.bundle['question_evidence_mapping.jsonl'][0]
        with self.assertRaises(ValueError):evaluator.evaluate_coverage(self.context['cases'][0],q,u+[u[0]])

    def test_semantic_coverage_only_with_registered_complete_review(self):
        q=self.bundle['question_evidence_mapping.jsonl'][0];case=deepcopy(self.context['cases'][0])
        case['answer_review']['claim_inventory_complete']=True;case['answer_review']['conclusion_checked']=True
        # In-memory review fixture exercises the trust contract, not a real expert assertion.
        r=evaluator.evaluate_coverage(case,q,self.bundle['evidence_units.jsonl'],[case['answer_review']])
        self.assertEqual(r['coverage'],1);self.assertFalse(r['training_eligible'])

    def test_modes_have_separate_paths_and_manifests(self):
        self.assertTrue(set(contract.paths('approved-only').values()).isdisjoint(contract.paths('audit-all').values()))
        self.assertNotEqual(self.bundles['approved-only']['evidence_manifest.json'],self.bundles['audit-all']['evidence_manifest.json'])

    def test_fixture_regeneration_is_exact(self):
        c=contract.load_context();gold,cases=fixture_builder.fixtures(c)
        self.assertEqual(contract.fingerprint(gold),contract.fingerprint(self.context['gold']))
        self.assertEqual(contract.fingerprint(cases),contract.fingerprint(self.context['cases']))


class FreshWriterTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name).resolve()
        self.v1=self.root/'data_pipeline/data/law_metadata.json';self.v1.parent.mkdir(parents=True);self.v1.write_bytes(b'v1 fixture')
        fake_manifest={'artifacts':[{'path':'data_pipeline/data/law_metadata.json'}]}
        self.patcher=patch.object(contract,'baseline_preflight',return_value=(fake_manifest,{}));self.patcher.start();self.addCleanup(self.patcher.stop)
        self.path=contract.paths('approved-only')['source_mapping.json']

    def test_fresh_only_no_overwrite(self):
        contract.fresh_write(self.root,self.path,b'first')
        with self.assertRaises(ValueError):contract.fresh_write(self.root,self.path,b'overwrite')
        self.assertEqual((self.root/self.path).read_bytes(),b'first')

    def test_v1_not_writable(self):
        with self.assertRaises(ValueError):contract.fresh_write(self.root,'data_pipeline/data/law_metadata.json',b'overwrite')
        self.assertEqual(self.v1.read_bytes(),b'v1 fixture')

    def test_parent_symlink_blocked(self):
        p=self.root/contract.BASE;p.parent.mkdir(parents=True);p.symlink_to(self.v1.parent,target_is_directory=True)
        with self.assertRaises((ValueError,OSError)):contract.fresh_write(self.root,self.path,b'test')

    def test_hardlink_to_v1_blocked(self):
        p=self.root/self.path;p.parent.mkdir(parents=True);os.link(self.v1,p)
        with self.assertRaises(ValueError):contract.fresh_write(self.root,self.path,b'test')
        self.assertEqual(self.v1.read_bytes(),b'v1 fixture')

    def test_path_traversal_blocked(self):
        with self.assertRaises(ValueError):contract.fresh_write(self.root,contract.BASE+'/../outside.json',b'test')

    def test_wrong_namespace_blocked(self):
        with self.assertRaises(ValueError):contract.fresh_write(self.root,'data_pipeline/data/v2/corpus/task627/new.json',b'test')


if __name__=='__main__':unittest.main()
