"""Task 6.27: all destructive cases use copies or temporary directories."""
import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from data_pipeline.schemas import corpus_projection_v2 as contract
from data_pipeline.utils import resolve_corpus_v2 as resolver
from data_pipeline.utils import project_corpus_v2 as projector
from data_pipeline.utils import validate_corpus_projection_v2 as validator
from llm_finetuning_serving.tools import verify_v1_baseline as guard


class ProjectionFixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        actual = contract.load_inputs()
        # Small, explicit in-memory fixtures derived from source, not published data.
        selected = [r for r in actual['records'] if
                    (r['law_id'] == '91/2015/QH13' and r['article_number'] == 328) or
                    (r['law_id'] == '27/2023/QH15' and r['article_number'] == 2) or
                    (r['law_id'] == '145/2020/NĐ-CP' and r['record_type'] == 'annex' and r['article_number'] == 'PL-I') or
                    (r['law_id'] == '2699/QĐ-BCT' and (r['article_number'] == 1 or r['record_type'] == 'annex'))]
        cls.context = dict(actual)
        cls.context['records'] = copy.deepcopy(selected)
        nums = {r['law_id'] for r in selected}
        cls.context['metadata'] = copy.deepcopy(actual['metadata'])
        cls.context['metadata']['documents'] = [d for d in cls.context['metadata']['documents'] if d['document_number'] in nums]
        for d in cls.context['metadata']['documents']:
            d['corpus_scope']['source_record_ids'] = sorted(r['record_id'] for r in selected if r['law_id'] == d['document_number'])
        cls.context['metadata_mapping'] = copy.deepcopy(actual['metadata_mapping'])
        cls.context['metadata_mapping']['mappings'] = [r for r in cls.context['metadata_mapping']['mappings'] if r['document_number_v1'] in nums]
        for link in cls.context['metadata_mapping']['mappings']:
            link['source_record_ids'] = sorted(r['record_id'] for r in selected if r['law_id'] == link['document_number_v1'])
        ids = {r['record_id'] for r in selected}
        cls.context['locations'] = {rid: actual['locations'][rid] for rid in ids}
        cls.context['trees'] = {d['catalog_id']: actual['trees'][d['catalog_id']] for d in cls.context['metadata']['documents']}
        cls.context['expected'] = []
        for d in actual['expected']:
            if d['law_id'] not in nums:
                continue
            keys = {contract.expected_key(r) for r in selected if r['law_id'] == d['law_id'] and r['record_type'] == 'article'}
            cls.context['expected'].append({**d, 'expected_articles': [r for r in d['expected_articles'] if contract.expected_key(r, True) in keys]})
        cls.resolved = resolver.resolve_records(cls.context)
        cls.bundles = {mode: projector.build_bundle(cls.context, cls.resolved, mode) for mode in contract.MODES}

    def setUp(self):
        self.bundle = copy.deepcopy(self.bundles['approved-only'])

    def check(self, bundle=None, mode='approved-only'):
        return validator.validate_bundle(self.context, bundle or self.bundle, mode, require_report=False)

    def resign(self, bundle):
        # Simulate an attacker updating checksums as well as projection content.
        bundle['projection_manifest.json']['artifact_sha256'] = {
            n: hashlib.sha256(contract.artifact_bytes(n, v)).hexdigest()
            for n, v in bundle.items() if n != 'projection_manifest.json'}

    def first(self):
        return self.bundle[contract.PROJECTION_NAMES['approved-only']][0]

    def test_valid_source_record_resolves(self):
        self.assertEqual(len(self.resolved), len(self.context['records']))
        self.assertTrue(self.check()['success'])

    def test_missing_metadata_rejected(self):
        context = copy.deepcopy(self.context)
        context['metadata']['documents'].pop()
        with self.assertRaises(resolver.ResolutionError):
            resolver.resolve_records(context)

    def test_nonunique_metadata_rejected(self):
        context = copy.deepcopy(self.context)
        context['metadata']['documents'].append(context['metadata']['documents'][0])
        with self.assertRaisesRegex(resolver.ResolutionError, 'metadata_not_unique'):
            resolver.resolve_records(context)

    def test_duplicate_source_id_rejected(self):
        context = dict(self.context)
        context['records'] = self.context['records'] + [self.context['records'][0]]
        with self.assertRaisesRegex(resolver.ResolutionError, 'duplicate_source_id'):
            resolver.resolve_records(context)

    def test_wrong_document_number_rejected(self):
        context = copy.deepcopy(self.context)
        context['records'][0]['law_id'] = 'MISSING'
        with self.assertRaisesRegex(resolver.ResolutionError, 'metadata_missing'):
            resolver.resolve_records(context)

    def test_mapping_conflict_rejected(self):
        context = copy.deepcopy(self.context)
        context['metadata_mapping']['mappings'][0]['catalog_id_v2'] = 'WRONG'
        with self.assertRaisesRegex(resolver.ResolutionError, 'conflicting_metadata_mapping'):
            resolver.resolve_records(context)

    def test_missing_source_record_rejected(self):
        context = dict(self.context)
        context['records'] = self.context['records'][:-1]
        with self.assertRaisesRegex(resolver.ResolutionError, 'missing_or_unexpected_source_records'):
            resolver.resolve_records(context)

    def test_unexpected_source_record_rejected(self):
        context = copy.deepcopy(self.context)
        context['records'][0]['record_id'] += '::unexpected'
        with self.assertRaises(resolver.ResolutionError):
            resolver.resolve_records(context)

    def test_wrong_parent_hierarchy_rejected(self):
        context = copy.deepcopy(self.context)
        cid = context['metadata']['documents'][0]['catalog_id']
        tree = context['trees'][cid]['tree']
        tree['children'][0]['parent_id'] = 'MISSING_PARENT'
        with self.assertRaisesRegex(resolver.ResolutionError, 'parent_hierarchy_mismatch'):
            resolver.resolve_records(context)

    def test_missing_parent_fields_not_replaced_by_empty_values(self):
        context = copy.deepcopy(self.context)
        del context['records'][0]['context_path']
        with self.assertRaisesRegex(resolver.ResolutionError, 'parent_hierarchy_fields_missing'):
            resolver.resolve_records(context)

    def test_content_fingerprint_mismatch_rejected(self):
        context = copy.deepcopy(self.context)
        context['records'][0]['full_content'] += ' fixture tamper'
        with self.assertRaisesRegex(resolver.ResolutionError, 'content_fingerprint_mismatch'):
            resolver.resolve_records(context)

    def test_supplement_mapping_uses_literal_span_not_fake_article(self):
        supplement = next(r for r in self.resolved if r['record']['record_type'] == 'annex')
        hierarchy = supplement['hierarchy']
        self.assertEqual(hierarchy['binding'], 'DOCUMENT_AND_LITERAL_SOURCE_SPAN')
        self.assertNotIn('source_node', hierarchy)
        self.assertEqual(hierarchy['supplement_anchor']['source_span'], supplement['record']['source_span'])

    def test_subsection_preserved_from_ast(self):
        item = next(r for r in self.resolved if r['record']['law_id'] == '91/2015/QH13')
        self.assertIn('SUBSECTION', [n['node_type'] for n in item['hierarchy']['ancestor_nodes']])

    def test_approved_records_included(self):
        rows = self.bundle[contract.PROJECTION_NAMES['approved-only']]
        self.assertTrue(all(r['review_status'] == 'APPROVED' for r in rows))
        self.assertTrue(all(r['eligible_for_approved_consumers'] for r in rows))

    def test_pending_excluded_and_reported(self):
        self.assertTrue(all(r['document_number'] != '2699/QĐ-BCT' for r in self.bundle[contract.PROJECTION_NAMES['approved-only']]))
        exclusions = self.bundle['excluded_records.json']['records']
        self.assertEqual(len(exclusions), 2)
        self.assertTrue(all(r['reason'] == 'metadata_status_NEEDS_REVIEW' for r in exclusions))

    def test_audit_all_keeps_review_status_and_is_not_released(self):
        bundle = self.bundles['audit-all']
        rows = bundle[contract.PROJECTION_NAMES['audit-all']]
        self.assertEqual(len(rows), len(self.context['records']))
        self.assertTrue(all(r['review_status'] == 'NEEDS_REVIEW' for r in rows if r['document_number'] == '2699/QĐ-BCT'))
        self.assertTrue(all(r['eligible_for_approved_consumers'] is False for r in rows))
        self.assertTrue(self.check(bundle, 'audit-all')['success'])

    def test_approval_cannot_be_promoted_in_projection(self):
        bundle = copy.deepcopy(self.bundles['audit-all'])
        row = next(r for r in bundle[contract.PROJECTION_NAMES['audit-all']] if r['review_status'] == 'NEEDS_REVIEW')
        row['review_status'] = 'APPROVED'
        self.resign(bundle)
        self.assertFalse(self.check(bundle, 'audit-all')['success'])

    def test_modes_have_distinct_namespaces_and_manifests(self):
        a, b = contract.mode_paths('approved-only'), contract.mode_paths('audit-all')
        self.assertFalse(set(a.values()) & set(b.values()))
        self.assertNotEqual(self.bundles['approved-only']['projection_manifest.json'], self.bundles['audit-all']['projection_manifest.json'])

    def test_content_preserved_by_codepoint_and_utf8(self):
        source = {r['record_id']: r for r in self.context['records']}
        for row in self.bundle[contract.PROJECTION_NAMES['approved-only']]:
            self.assertEqual(row['full_content'].encode('utf-8'), source[row['source_record_id']]['full_content'].encode('utf-8'))
            self.assertEqual(row['source_record_snapshot'], source[row['source_record_id']])

    def test_identity_not_based_on_law_name(self):
        context = copy.deepcopy(self.context)
        for r in context['records']:
            r['law_name'] = 'fixture display label unrelated to identity'
        self.assertEqual(len(resolver.resolve_records(context)), len(context['records']))

    def test_tampered_content_detected_after_rehashing_manifest(self):
        self.first()['full_content'] += '\n'
        self.first()['content_fingerprint'] = contract.content_sha(self.first()['full_content'])
        self.resign(self.bundle)
        report = self.check()
        self.assertFalse(report['success'])
        self.assertTrue(any(e.startswith('content_fingerprint_mismatch') for e in report['errors']))

    def test_tampered_source_id_detected(self):
        self.first()['source_record_id'] += '::unexpected'
        self.resign(self.bundle)
        self.assertFalse(self.check()['success'])

    def test_tampered_hierarchy_detected(self):
        self.first()['hierarchy']['ancestor_nodes'].pop()
        self.resign(self.bundle)
        self.assertTrue(any(e.startswith('hierarchy_mismatch') for e in self.check()['errors']))

    def test_tampered_clause_snapshot_detected(self):
        self.first()['source_record_snapshot']['clauses'] = []
        self.resign(self.bundle)
        self.assertFalse(self.check()['success'])

    def test_tampered_provenance_detected(self):
        self.first()['source_provenance']['source_url'] = 'https://example.invalid/fixture'
        self.resign(self.bundle)
        self.assertFalse(self.check()['success'])

    def test_missing_projected_record_detected(self):
        self.bundle[contract.PROJECTION_NAMES['approved-only']].pop()
        self.resign(self.bundle)
        self.assertFalse(self.check()['success'])

    def test_duplicate_projected_record_detected(self):
        self.bundle[contract.PROJECTION_NAMES['approved-only']].append(self.first())
        self.resign(self.bundle)
        self.assertTrue(any(e.startswith('duplicate_projection_id') for e in self.check()['errors']))

    def test_mapping_and_exclusion_tampering_detected(self):
        self.bundle['source_mapping.json']['records'].pop()
        self.bundle['excluded_records.json']['records'] = []
        self.resign(self.bundle)
        self.assertFalse(self.check()['success'])

    def test_coverage_tampering_detected(self):
        self.bundle['coverage_reconciliation.json']['summary']['projected_records'] += 1
        self.resign(self.bundle)
        self.assertIn('coverage_summary_mismatch', self.check()['errors'])

    def test_expected_articles_gap_is_reported(self):
        context = copy.deepcopy(self.context)
        context['expected'][0]['expected_articles'].append({'article_number': 9999, 'is_annex': False, 'scope': 'body'})
        result = validator.validate_bundle(context, self.bundle, 'approved-only', require_report=False)
        self.assertFalse(result['success'])

    def test_mode_mix_detected(self):
        self.bundle['projection_manifest.json']['mode'] = 'audit-all'
        self.assertIn('manifest_policy_mismatch', self.check()['errors'])

    def test_input_fingerprint_tampering_detected(self):
        self.bundle['projection_manifest.json']['input_references'][0]['sha256'] = '0' * 64
        self.assertIn('input_fingerprint_mismatch', self.check()['errors'])

    def test_reproducible_outputs(self):
        second = projector.build_bundle(self.context, resolver.resolve_records(self.context), 'approved-only')
        for name in self.bundle:
            self.assertEqual(contract.artifact_bytes(name, self.bundle[name]), contract.artifact_bytes(name, second[name]))

    def test_validator_independent_of_resolver_and_projector(self):
        with patch.object(resolver, 'resolve_records', side_effect=AssertionError('must not call resolver')), \
             patch.object(projector, 'build_bundle', side_effect=AssertionError('must not regenerate projection')):
            self.assertTrue(self.check()['success'])

    def test_disk_tampering_detected_in_temp_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            bundle = projector.finalize_bundle(self.context, self.resolved, 'approved-only')
            for name, relative in contract.mode_paths('approved-only').items():
                contract.exclusive_write(root, relative, contract.artifact_bytes(name, bundle[name]))
            p = root / contract.mode_paths('approved-only')[contract.PROJECTION_NAMES['approved-only']]
            rows = [json.loads(line) for line in p.read_text().splitlines()]
            rows[0]['full_content'] += ' fixture tamper'
            p.write_bytes(contract.artifact_bytes(p.name, rows))
            loaded, hashes = validator.read_bundle(root, 'approved-only')
            self.assertFalse(validator.validate_bundle(self.context, loaded, 'approved-only', raw_hashes=hashes)['success'])


class FreshWriter(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.v1 = self.root / 'data_pipeline/data/law_metadata.json'
        self.v1.parent.mkdir(parents=True)
        self.v1.write_bytes(b'fixture v1')
        self.path = contract.mode_paths('approved-only')['source_mapping.json']

    def test_fresh_only_no_overwrite(self):
        contract.exclusive_write(self.root, self.path, b'fixture output')
        with self.assertRaises(FileExistsError):
            contract.exclusive_write(self.root, self.path, b'overwrite')
        self.assertEqual((self.root / self.path).read_bytes(), b'fixture output')

    def test_v1_output_forbidden(self):
        with self.assertRaises(ValueError):
            contract.exclusive_write(self.root, self.v1.relative_to(self.root).as_posix(), b'overwrite')
        self.assertEqual(self.v1.read_bytes(), b'fixture v1')

    def test_traversal_forbidden(self):
        with self.assertRaises(ValueError):
            contract.exclusive_write(self.root, contract.ARTIFACT_ROOT + '/../outside.json', b'fixture')

    def test_symlink_directory_forbidden(self):
        parent = self.root / contract.ARTIFACT_ROOT
        parent.parent.mkdir(parents=True)
        parent.symlink_to(self.v1.parent, target_is_directory=True)
        with self.assertRaises(OSError):
            contract.exclusive_write(self.root, self.path, b'fixture')

    def test_hardlink_output_forbidden(self):
        target = self.root / self.path
        target.parent.mkdir(parents=True)
        os.link(self.v1, target)
        with self.assertRaises(FileExistsError):
            contract.exclusive_write(self.root, self.path, b'overwrite')
        with self.assertRaises(guard.BaselineError):
            guard.check_v2_output(self.root, self.path, [{'path': self.v1.relative_to(self.root).as_posix()}])
        self.assertEqual(self.v1.read_bytes(), b'fixture v1')


if __name__ == '__main__':
    unittest.main()
