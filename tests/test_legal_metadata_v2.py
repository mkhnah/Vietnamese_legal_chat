"""Task 6.26: metadata invariants, safe publication and read-only v1 regressions."""
import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from data_pipeline.schemas import legal_metadata_v2 as schema
from data_pipeline.utils import build_metadata_v2 as builder
from data_pipeline.utils import validate_metadata_v2 as validator
from llm_finetuning_serving.tools import verify_v1_baseline as guard

ROOT = Path(__file__).resolve().parents[1]


class MetadataContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.context = validator.read_sources(ROOT)
        cls.envelope, cls.mapping, cls.queue = builder.build_overlay(cls.context)

    def setUp(self):
        self.metadata = copy.deepcopy(self.envelope)
        self.links = copy.deepcopy(self.mapping)

    def validate(self, context=None):
        return validator.validate_overlay(self.metadata, self.links, ROOT, context or self.context)

    def first(self):
        return self.metadata['documents'][0]

    def test_valid_metadata_has_all_15_documents(self):
        report = self.validate()
        self.assertTrue(report['schema_valid'])
        self.assertTrue(report['success'], report['errors'])
        self.assertEqual(report['documents_reviewed'], 15)
        self.assertEqual(report['documents_approved'], 14)
        self.assertEqual(report['documents_needing_review'], 1)
        self.assertFalse(report['all_documents_approved'])

    def test_every_required_field_is_checked(self):
        for key in schema.REQUIRED_FIELDS:
            with self.subTest(key=key):
                self.metadata = copy.deepcopy(self.envelope)
                del self.first()[key]
                self.assertFalse(self.validate()['success'])

    def test_duplicate_catalog_id_rejected(self):
        self.metadata['documents'][1]['catalog_id'] = self.first()['catalog_id']
        self.assertFalse(self.validate()['success'])

    def test_wrong_document_number_rejected(self):
        self.first()['document_number'] = '9999/2099/QH99'
        self.assertIn('document_number_changed', self.validate()['documents'][0]['errors'])

    def test_invalid_field_types_rejected(self):
        for key, value in [('catalog_id', []), ('document_number', 42), ('project_scope', []),
                           ('source_artifacts', []), ('current_law_eligible', 'false'),
                           ('issue_date', '2026-02-30'), ('confidence', False)]:
            with self.subTest(key=key):
                self.metadata = copy.deepcopy(self.envelope)
                self.first()[key] = value
                self.assertFalse(self.validate()['success'])

    def test_official_title_cannot_include_project_scope(self):
        doc = next(d for d in self.metadata['documents'] if d['catalog_id'] == 'BLDS_91_2015_QH13')
        doc['official_title'] += ' (Chương Hợp đồng thuê tài sản & Đặt cọc)'
        self.assertFalse(self.validate()['success'])
        self.assertTrue(any('project_scope_in_title' in e for e in schema.document_errors(doc)))

    def test_display_title_cannot_reintroduce_project_label(self):
        self.first()['display_title'] = self.first()['legacy_metadata']['title']
        self.assertFalse(self.validate()['success'])

    def test_legal_program_word_is_not_a_project_annotation(self):
        self.first()['official_title'] = 'Thông tư ban hành chương trình đào tạo'
        self.assertFalse(any(e.startswith('project_scope_in_title') for e in schema.document_errors(self.first())))

    def test_missing_provenance_rejected(self):
        self.first()['metadata_source'] = {}
        self.assertFalse(self.validate()['success'])

    def test_fabricated_evidence_hash_rejected(self):
        self.first()['metadata_source']['identity_evidence']['sha256'] = '0' * 64
        self.assertFalse(self.validate()['success'])

    def test_raw_artifact_or_source_url_change_rejected(self):
        self.first()['source_artifacts'][0]['source_url'] = 'https://example.invalid/fabricated'
        self.assertFalse(self.validate()['success'])

    def test_temporal_fields_are_copied_without_new_legal_claims(self):
        for key in schema.TEMPORAL_FIELDS:
            self.assertEqual(self.first()[key], self.first()['legacy_metadata'][key])
        self.first()['current_law_eligible'] = True
        self.assertFalse(self.validate()['success'])

    def test_changing_a_valid_date_still_requires_evidence(self):
        self.first()['effective_date'] = '2026-11-23'
        self.assertFalse(self.validate()['success'])

    def test_collection_domain_is_not_a_legal_topic(self):
        doc = next(d for d in self.metadata['documents'] if d['catalog_id'] == 'BLDS_91_2015_QH13')
        self.assertEqual(doc['collection_domain'], 'housing')
        self.assertEqual(doc['legal_topics'], [])
        self.assertEqual(doc['legal_topics_status'], 'UNASSIGNED_PENDING_TAXONOMY')
        doc['legal_topics'] = ['housing']
        self.assertFalse(self.validate()['success'])

    def test_collection_domain_migration_rejected(self):
        self.first()['collection_domain'] = 'labor' if self.first()['collection_domain'] != 'labor' else 'housing'
        self.assertFalse(self.validate()['success'])

    def test_blds_scope_measured_from_689_actual_articles(self):
        doc = next(d for d in self.metadata['documents'] if d['catalog_id'] == 'BLDS_91_2015_QH13')
        self.assertEqual(doc['corpus_scope']['main_body_article_numbers'], list(range(1, 690)))
        self.assertEqual(len(doc['corpus_scope']['observed_parts']), 6)
        self.assertEqual(doc['project_scope']['legacy_scope_label'], 'Chương Hợp đồng thuê tài sản & Đặt cọc')
        self.assertEqual(doc['official_title'], 'Bộ luật Dân sự số 91/2015/QH13')

    def test_housing_scope_not_limited_to_contract_chapter(self):
        doc = next(d for d in self.metadata['documents'] if d['catalog_id'] == 'LUAT_27_2023_QH15')
        self.assertEqual(doc['corpus_scope']['main_body_article_numbers'], list(range(1, 199)))
        self.assertGreater(len(doc['corpus_scope']['observed_chapters']), 1)
        self.assertEqual(doc['project_scope']['legacy_scope_label'], 'Chương Hợp đồng thuê nhà ở')

    def test_source_record_identity_change_rejected(self):
        self.first()['corpus_scope']['source_record_ids'][0] = 'invented-source-id'
        self.assertFalse(self.validate()['success'])

    def test_missing_clause_coverage_cannot_be_hidden_by_same_label(self):
        self.first()['corpus_scope']['main_body_article_numbers'].pop()
        self.assertFalse(self.validate()['success'])

    def test_corpus_content_fingerprint_change_rejected(self):
        self.first()['corpus_scope']['source_identity_sha256'] = '0' * 64
        self.assertFalse(self.validate()['success'])

    def test_mapping_is_complete_and_preserves_identity(self):
        self.assertEqual(len(self.links['mappings']), 15)
        for row in self.links['mappings']:
            self.assertEqual(row['catalog_id_v1'], row['catalog_id_v2'])
            self.assertEqual(row['document_number_v1'], row['document_number_v2'])
            self.assertFalse(row['identity_changed'])

    def test_incomplete_mapping_rejected(self):
        self.links['mappings'].pop()
        self.assertFalse(self.validate()['success'])

    def test_changed_mapping_id_rejected(self):
        self.links['mappings'][0]['catalog_id_v2'] += '_v2'
        self.assertFalse(self.validate()['success'])

    def test_duplicate_or_malformed_mapping_rejected(self):
        for value in [self.links['mappings'][0]['catalog_id_v1'], None, []]:
            with self.subTest(value=value):
                self.links = copy.deepcopy(self.mapping)
                self.links['mappings'][1]['catalog_id_v1'] = value
                self.assertFalse(self.validate()['success'])

    def test_unknown_legacy_fields_cannot_be_lost(self):
        self.first()['legacy_metadata'].pop('description')
        self.assertFalse(self.validate()['success'])

    def test_legacy_view_is_exact_and_does_not_mutate_source(self):
        old = {d['id']: d for d in self.context['catalog']}
        for doc in self.metadata['documents']:
            restored = schema.legacy_view(doc)
            self.assertEqual(restored, old[doc['catalog_id']])
            restored['title'] = 'changed only in independent copy'
            self.assertNotEqual(restored, old[doc['catalog_id']])

    def test_review_document_is_not_returned_by_approved_consumer(self):
        selected = schema.approved_documents(self.metadata)
        self.assertEqual(len(selected), 14)
        self.assertNotIn('QD_2699_QD_BCT', {d['catalog_id'] for d in selected})
        self.assertEqual(len(self.queue['documents']), 1)
        self.assertFalse(self.queue['documents'][0]['eligible_for_approved_consumers'])

    def test_false_approval_of_pending_document_rejected(self):
        doc = next(d for d in self.metadata['documents'] if d['catalog_id'] == 'QD_2699_QD_BCT')
        doc['review_status'] = 'APPROVED'
        self.assertFalse(self.validate()['success'])

    def test_queue_cannot_promote_pending_document(self):
        queue = copy.deepcopy(self.queue)
        queue['documents'][0]['eligible_for_approved_consumers'] = True
        report = validator.validate_overlay(self.metadata, self.links, ROOT, self.context, queue)
        self.assertFalse(report['success'])

    def test_queue_cannot_hide_pending_document(self):
        queue = copy.deepcopy(self.queue)
        queue['documents'] = []
        report = validator.validate_overlay(self.metadata, self.links, ROOT, self.context, queue)
        self.assertFalse(report['success'])

    def test_unapproved_additional_legal_claim_field_rejected(self):
        self.first()['independently_verified_current_law'] = True
        self.assertFalse(self.validate()['success'])

    def test_missing_review_reason_rejected(self):
        doc = next(d for d in self.metadata['documents'] if d['catalog_id'] == 'QD_2699_QD_BCT')
        doc['review_notes'] = []
        self.assertFalse(self.validate()['success'])

    def test_provenance_failure_blocks_approval(self):
        context = dict(self.context)
        context['evidence_errors'] = copy.deepcopy(self.context['evidence_errors'])
        context['evidence_errors'][self.first()['catalog_id']] = ['fixture_missing_source_artifact']
        generated, links, queue = builder.build_overlay(context)
        report = validator.validate_overlay(generated, links, ROOT, context)
        self.assertFalse(report['success'])
        self.assertTrue(any(d['review_status'] == 'BLOCKED' for d in generated['documents']))

    def test_deterministic_output_for_identical_sources(self):
        second = builder.build_overlay(self.context)
        self.assertEqual([schema.canonical_bytes(x) for x in (self.envelope, self.mapping, self.queue)],
                         [schema.canonical_bytes(x) for x in second])
        self.assertEqual(self.validate(), self.validate())

    def test_validator_does_not_call_builder(self):
        with patch.object(builder, 'build_overlay', side_effect=AssertionError('must not regenerate expected metadata')):
            self.assertTrue(self.validate()['success'])


class SafePublication(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.v1 = self.root / schema.CATALOG
        self.v1.parent.mkdir(parents=True)
        self.v1.write_text('fixture v1')
        self.relative = schema.OUTPUT_DIRECTORY + '/fixture.json'
        self.rows = [{'path': schema.CATALOG}]

    def test_create_only_fresh_v2_artifact(self):
        guard.check_v2_output(self.root, self.relative, self.rows)
        builder.create_exclusive(self.root, self.relative, b'fixture')
        self.assertEqual((self.root / self.relative).read_bytes(), b'fixture')
        self.assertEqual(self.v1.read_text(), 'fixture v1')

    def test_writer_cannot_write_v1(self):
        with self.assertRaises(ValueError):
            builder.create_exclusive(self.root, schema.CATALOG, b'forbidden')
        self.assertEqual(self.v1.read_text(), 'fixture v1')

    def test_writer_rejects_traversal(self):
        with self.assertRaises(ValueError):
            builder.create_exclusive(self.root, schema.OUTPUT_DIRECTORY + '/../bad.json', b'forbidden')

    def test_writer_rejects_symlink_directory(self):
        alias = self.root / schema.OUTPUT_DIRECTORY
        alias.parent.mkdir()
        alias.symlink_to(self.v1.parent, target_is_directory=True)
        with self.assertRaises(OSError):
            builder.create_exclusive(self.root, self.relative, b'forbidden')

    def test_writer_rejects_existing_hardlink(self):
        target = self.root / self.relative
        target.parent.mkdir(parents=True)
        os.link(self.v1, target)
        with self.assertRaises(FileExistsError):
            builder.create_exclusive(self.root, self.relative, b'forbidden')
        self.assertEqual(self.v1.read_text(), 'fixture v1')

    def test_writer_rejects_existing_file(self):
        builder.create_exclusive(self.root, self.relative, b'original fixture')
        with self.assertRaises(FileExistsError):
            builder.create_exclusive(self.root, self.relative, b'replacement fixture')
        self.assertEqual((self.root / self.relative).read_bytes(), b'original fixture')


class ReadOnlyV1Regression(unittest.TestCase):
    def test_frozen_baseline_still_passes(self):
        _, result = validator.baseline_preflight(ROOT)
        self.assertEqual(result['files_hashed'], 673)
        self.assertTrue(result['local_integrity_verified'])
        self.assertFalse(result['external_integrity_verified'])

    def test_existing_source_lineage_and_contiguous_chunks(self):
        # Same production validators as the existing official-source regressions;
        # avoid the report-writing coverage runner and unavailable pytest runner.
        from data_pipeline.utils.validate_official_corpus import (
            DATA, read_jsonl, validate_source_records, validate_chunks, critical_checks,
        )
        articles = read_jsonl(DATA / '02_cleaned/parsed_legal_articles.jsonl')
        supplements = read_jsonl(DATA / '02_cleaned/parsed_legal_supplements.jsonl')
        chunks = read_jsonl(DATA / '03_chunks/legal_chunks.jsonl')
        self.assertEqual(validate_source_records(articles + supplements), [])
        self.assertEqual(validate_chunks(articles + supplements, chunks), [])
        self.assertTrue(all(critical_checks(articles, supplements).values()))

    def test_v1_consumer_context_header_remains_unchanged(self):
        from data_pipeline.utils.structure_aware_chunker import inject_context_header
        records = validator.read_sources(ROOT)['articles']
        record = next(r for r in records if r['law_id'] == '91/2015/QH13')
        original = copy.deepcopy(record)
        text = inject_context_header(record, record['full_content'])
        self.assertIn(record['law_name'], text)
        self.assertEqual(record, original)
        self.assertIn('Chương Hợp đồng thuê tài sản & Đặt cọc', record['law_name'])


if __name__ == '__main__':
    unittest.main()
