#!/usr/bin/env python3
"""Read-only independent projection validator; never imports resolver/projector."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json

from data_pipeline.schemas.corpus_projection_v2 import (
    DISPLAY_FIELDS, MODES, PROJECTION_NAMES, SIDECARS, SOURCE_VERSION, VERSION, artifact_bytes,
    content_sha, expected_key, file_reference, fingerprint, load_inputs, mode_paths, provenance_fields, source_fields,
)
from data_pipeline.utils.validate_metadata_v2 import baseline_preflight, read_json
from llm_finetuning_serving.tools.verify_v1_baseline import checked_path, strict_json


def validate_bundle(context, bundle, mode, require_report=True, raw_hashes=None):
    if mode not in MODES:
        return {'success': False, 'errors': ['invalid_mode']}
    errors = []
    def fail(code, rid=None):
        errors.append(code + (':' + str(rid) if rid is not None else ''))
    projection_name = PROJECTION_NAMES[mode]
    names = {projection_name, *SIDECARS, 'projection_manifest.json'}
    if require_report:
        names.add('validation_report.json')
    if not isinstance(bundle, dict) or set(bundle) != names:
        return {'success': False, 'errors': ['artifact_set_mismatch']}
    manifest = bundle['projection_manifest.json']
    if not isinstance(manifest, dict):
        return {'success': False, 'errors': ['invalid_manifest']}
    if (manifest.get('mode') != mode or manifest.get('version') != VERSION
            or manifest.get('source_schema_version') != SOURCE_VERSION
            or manifest.get('source_schema_version_basis') != 'source_JSONL_has_no_declared_schema_version'
            or manifest.get('current_law_independently_verified') is not False):
        fail('manifest_policy_mismatch')
    if manifest.get('input_references') != context['input_references']:
        fail('input_fingerprint_mismatch')
    policy = 'APPROVED_SNAPSHOT_IDENTITY_ONLY' if mode == 'approved-only' else 'AUDIT_ONLY_NOT_FOR_TRAINING'
    if manifest.get('usage_policy') != policy:
        fail('manifest_usage_policy_mismatch')
    hashes = manifest.get('artifact_sha256', {})
    if not isinstance(hashes, dict) or set(hashes) != names - {'projection_manifest.json'}:
        fail('artifact_hash_manifest_incomplete')
        hashes = {} if not isinstance(hashes, dict) else hashes
    for name in names - {'projection_manifest.json'}:
        actual = hashlib.sha256(artifact_bytes(name, bundle[name])).hexdigest()
        if hashes.get(name) != actual or (raw_hashes is not None and raw_hashes.get(name) != hashes.get(name)):
            fail('artifact_hash_mismatch', name)
    docs = context['metadata']['documents']
    by_number = {d['document_number']: d for d in docs}
    if len(by_number) != len(docs) or len({d['catalog_id'] for d in docs}) != len(docs):
        fail('metadata_not_unique')
    records = context['records']
    sources = {r['record_id']: r for r in records}
    if len(sources) != len(records):
        fail('duplicate_source_id')
    for source in records:
        d = by_number.get(source['law_id'])
        if d is None:
            fail('source_metadata_missing', source['record_id'])
        elif (source['record_id'] not in d['corpus_scope']['source_record_ids']
              or not source['document_component_id'].startswith(d['catalog_id'] + '::')):
            fail('source_document_identity_mismatch', source['record_id'])
    # Independently walk the frozen AST, not a resolver's hierarchy cache.
    ast = {}
    for cid, entry in context['trees'].items():
        if entry['tree'].get('node_id') != 'DOC::' + cid:
            fail('ast_document_identity_mismatch', cid)
        def visit(node, ancestors):
            nid = node['node_id']
            if nid in ast:
                fail('duplicate_ast_id', nid)
            if node.get('parent_id') != (ancestors[-1]['node_id'] if ancestors else None):
                fail('ast_parent_mismatch', nid)
            ast[nid] = (cid, node, ancestors, entry['reference'])
            for child in node.get('children', []):
                visit(child, ancestors + [node])
        visit(entry['tree'], [])
    expected_ids = [r['record_id'] for r in records if r['law_id'] in by_number and
                    (mode == 'audit-all' or by_number[r['law_id']]['review_status'] == 'APPROVED')]
    projection = bundle[projection_name]
    if not isinstance(projection, list):
        return {'success': False, 'errors': ['projection_not_list']}
    actual_ids = [r.get('source_record_id') for r in projection if isinstance(r, dict)]
    valid_ids = [rid for rid in actual_ids if isinstance(rid, str)]
    if len(valid_ids) != len(projection):
        fail('invalid_projection_record')
    for rid, count in Counter(valid_ids).items():
        if count > 1:
            fail('duplicate_projection_id', rid)
    for rid in sorted(set(expected_ids) - set(valid_ids)):
        fail('missing_projection_record', rid)
    for rid in sorted(set(valid_ids) - set(expected_ids)):
        fail('unexpected_projection_record', rid)
    if actual_ids != expected_ids:
        fail('source_order_or_policy_mismatch')
    allowed_fields = {'source_record_id', *DISPLAY_FIELDS, 'article_number', 'hierarchy', 'full_content',
                      'content_fingerprint', 'source_provenance', 'source_record_snapshot', 'source_record_fingerprint',
                      'source_location', 'metadata_schema_version', 'source_schema_version', 'projection_schema_version',
                      'projection_mode', 'eligible_for_approved_consumers'}
    for candidate in projection:
        if not isinstance(candidate, dict) or not isinstance(candidate.get('source_record_id'), str):
            continue
        rid = candidate['source_record_id']
        source = sources.get(rid)
        if source is None or source['law_id'] not in by_number:
            continue
        doc = by_number[source['law_id']]
        if set(candidate) != allowed_fields:
            fail('projection_schema_mismatch', rid)
        if fingerprint({k: candidate.get(k) for k in DISPLAY_FIELDS}) != fingerprint({k: doc[k] for k in DISPLAY_FIELDS}):
            fail('metadata_or_approval_mismatch', rid)
        if (candidate.get('full_content') != source['full_content']
                or candidate.get('content_fingerprint') != content_sha(source['full_content'])
                or source['source_content_sha256'] != content_sha(source['full_content'])):
            fail('content_fingerprint_mismatch', rid)
        if (candidate.get('source_record_fingerprint') != fingerprint(source)
                or fingerprint(candidate.get('source_record_snapshot')) != fingerprint(source)):
            fail('source_snapshot_or_identity_mismatch', rid)
        if fingerprint(candidate.get('source_provenance')) != fingerprint(provenance_fields(source)):
            fail('source_provenance_mismatch', rid)
        locations = context['locations'].get(rid, [])
        if len(locations) != 1 or candidate.get('source_location') != locations[0]:
            fail('source_location_mismatch', rid)
        if (candidate.get('article_number') != source['article_number']
                or candidate.get('metadata_schema_version') != doc['metadata_schema_version']
                or candidate.get('source_schema_version') != SOURCE_VERSION
                or candidate.get('projection_schema_version') != VERSION or candidate.get('projection_mode') != mode
                or candidate.get('eligible_for_approved_consumers') is not (mode == 'approved-only' and doc['review_status'] == 'APPROVED')):
            fail('projection_policy_or_schema_mismatch', rid)
        if source['record_type'] == 'article':
            entry = ast.get(rid)
            if entry is None or entry[0] != doc['catalog_id']:
                fail('source_ast_missing', rid)
                continue
            _, node, ancestors, reference = entry
            wanted = {'binding': 'EXACT_AST_ARTICLE_ID', 'source_fields': source_fields(source),
                      'tree_reference': reference,
                      'ancestor_nodes': [{k: v for k, v in n.items() if k != 'children'} for n in ancestors],
                      'source_node': node}
            if (node.get('metadata', {}).get('source_content') != source['full_content']
                    or node.get('number') != str(source['article_number']) or node.get('context_path') != source['context_path']
                    or node.get('metadata', {}).get('content_source_span') != source['source_span']):
                fail('source_ast_content_mismatch', rid)
            for field, kind in (('part', 'PART'), ('chapter', 'CHAPTER'), ('section', 'SECTION')):
                values = [n['full_title'] for n in ancestors if n['node_type'] == kind]
                if source.get(field) != (values[-1] if values else None):
                    fail('source_parent_hierarchy_mismatch', rid)
            clause_numbers = [n['number'] for n in node['children'] if n['node_type'] == 'CLAUSE']
            if clause_numbers != [str(c['clause_number']) for c in source['clauses']]:
                fail('source_clause_hierarchy_mismatch', rid)
        else:
            tree = context['trees'][doc['catalog_id']]['tree']
            wanted = {'binding': 'DOCUMENT_AND_LITERAL_SOURCE_SPAN', 'source_fields': source_fields(source),
                      'tree_reference': context['trees'][doc['catalog_id']]['reference'],
                      'document_node': {k: v for k, v in tree.items() if k != 'children'},
                      'supplement_anchor': {'document_node_id': tree['node_id'], 'source_span': source['source_span'],
                                            'source_file': source['cleaned_source_file'], 'annex_title': source['annex_title']}}
            if rid != doc['catalog_id'] + '::SUPPLEMENT::' + str(source['source_span']['start_line']):
                fail('source_supplement_parent_mismatch', rid)
        if fingerprint(candidate.get('hierarchy')) != fingerprint(wanted):
            fail('hierarchy_mismatch', rid)
    mapping, excluded, reviews = [], [], []
    for source in records:
        doc = by_number.get(source['law_id'])
        if doc is None:
            continue
        rid = source['record_id']
        include = mode == 'audit-all' or doc['review_status'] == 'APPROVED'
        location = context['locations'].get(rid, [])
        row = {'source_record_id': rid, 'catalog_id': doc['catalog_id'], 'law_id': source['law_id'],
               'document_number': doc['document_number'], 'source_location': location[0] if len(location) == 1 else None,
               'source_record_fingerprint': fingerprint(source), 'content_fingerprint': content_sha(source['full_content']),
               'review_status': doc['review_status'], 'projection_included': include}
        mapping.append(row)
        if not include:
            excluded.append({**row, 'reason': 'metadata_status_' + doc['review_status']})
        if doc['review_status'] != 'APPROVED':
            reviews.append({'source_record_id': rid, 'catalog_id': doc['catalog_id'], 'review_status': doc['review_status'],
                            'included_in_projection': include, 'eligible_for_approved_consumers': False, 'reasons': doc['review_notes']})
    if bundle['source_mapping.json'] != {'mode': mode, 'version': VERSION, 'records': mapping}:
        fail('source_mapping_mismatch')
    if bundle['excluded_records.json'] != {'mode': mode, 'records': excluded}:
        fail('exclusion_report_mismatch')
    if bundle['review_queue.json'] != {'mode': mode, 'records': reviews, 'current_law_independently_verified': False}:
        fail('review_queue_mismatch')
    expected = {d['law_id']: d['expected_articles'] for d in context['expected']}
    coverage = bundle['coverage_reconciliation.json']
    expected_summary = {'source_records': len(records), 'resolved_records': len(records),
                        'projected_records': len(expected_ids), 'excluded_review_records': len(records) - len(expected_ids),
                        'source_supplements': sum(r['record_type'] == 'annex' for r in records),
                        'projected_supplements': sum(r['record_type'] == 'annex' and r['record_id'] in set(expected_ids) for r in records),
                        'missing_metadata': 0, 'duplicate_source_ids': 0, 'hierarchy_mismatches': 0,
                        'content_fingerprint_mismatches': 0, 'orphan_records': 0,
                        'snapshot_projection_coverage': len(expected_ids) / len(records), 'policy_coverage': 1.0}
    if not isinstance(coverage, dict) or coverage.get('mode') != mode or coverage.get('version') != VERSION or coverage.get('summary') != expected_summary:
        fail('coverage_summary_mismatch')
    coverage_docs = coverage.get('documents', []) if isinstance(coverage, dict) else []
    if not isinstance(coverage_docs, list) or len(coverage_docs) != len(docs):
        fail('coverage_document_count_mismatch')
        coverage_docs = []
    for index, doc in enumerate(docs):
        owned = [r for r in records if r['law_id'] == doc['document_number']]
        included = [r for r in owned if r['record_id'] in set(expected_ids)]
        articles = [r for r in owned if r['record_type'] == 'article']
        keys = {expected_key(r) for r in articles}
        wanted_keys = {expected_key(r, True) for r in expected[doc['document_number']]}
        if keys != wanted_keys:
            fail('expected_articles_source_coverage_gap', doc['catalog_id'])
        projected_keys = {expected_key(r) for r in included if r['record_type'] == 'article'}
        policy_count = len(owned) if mode == 'audit-all' or doc['review_status'] == 'APPROVED' else 0
        wanted = {'catalog_id': doc['catalog_id'], 'document_number': doc['document_number'], 'review_status': doc['review_status'],
                  'source_records': len(owned), 'resolved_records': len(owned), 'projected_records': len(included),
                  'excluded_review_records': len(owned) - len(included), 'source_supplements': sum(r['record_type'] == 'annex' for r in owned),
                  'projected_supplements': sum(r['record_type'] == 'annex' for r in included), 'missing_metadata': 0,
                  'duplicate_source_ids': 0, 'hierarchy_mismatches': 0, 'content_fingerprint_mismatches': 0, 'orphan_records': 0,
                  'snapshot_resolution_coverage': 1.0, 'snapshot_projection_coverage': len(included) / len(owned),
                  'policy_expected_records': policy_count, 'policy_coverage': len(included) / policy_count if policy_count else None,
                  'expected_articles': {'expected_count': len(wanted_keys), 'source_article_count': len(articles),
                                        'source_matched': len(keys & wanted_keys), 'projected_matched': len(projected_keys & wanted_keys),
                                        'source_missing_keys': [list(k) for k in sorted(wanted_keys - keys)],
                                        'source_unexpected_keys': [list(k) for k in sorted(keys - wanted_keys)],
                                        'source_coverage': len(keys & wanted_keys) / len(wanted_keys) if wanted_keys else None},
                  'legal_reality_coverage': 'NOT_INDEPENDENTLY_VERIFIED'}
        if index >= len(coverage_docs) or coverage_docs[index] != wanted:
            fail('coverage_document_mismatch', doc['catalog_id'])
    if (manifest.get('source_records') != len(records) or manifest.get('resolved_records') != len(records)
            or manifest.get('projected_records') != len(expected_ids) or manifest.get('excluded_records') != len(excluded)
            or manifest.get('record_sequence_sha256') != fingerprint(expected_ids)):
        fail('manifest_counts_or_order_mismatch')
    report = {'success': not errors, 'mode': mode, 'validation_version': VERSION,
              'source_records': len(records), 'projection_records': len(projection), 'expected_policy_records': len(expected_ids),
              'excluded_review_records': len(excluded), 'review_records': len(reviews),
              'source_content_integrity_verified': not errors, 'source_id_integrity_verified': not errors,
              'current_law_independently_verified': False, 'errors': sorted(set(errors))}
    if require_report and bundle['validation_report.json'] != report:
        report = deepcopy(report)
        report['errors'] = sorted(set(report['errors'] + ['published_validation_report_mismatch']))
        report['success'] = report['source_content_integrity_verified'] = report['source_id_integrity_verified'] = False
    return report


def read_bundle(root, mode):
    paths = mode_paths(mode)
    directory = checked_path(root, str(Path(next(iter(paths.values()))).parent))
    if {p.name for p in directory.iterdir()} != set(paths):
        raise ValueError('unexpected_files_in_mode_namespace')
    bundle, hashes = {}, {}
    for name, path in paths.items():
        hashes[name] = file_reference(root, path)['sha256']
        if name.endswith('.jsonl'):
            text = checked_path(root, path).read_text(encoding='utf-8')
            bundle[name] = [strict_json(line) for line in text.splitlines() if line.strip()]
        else:
            bundle[name] = read_json(root, path)
        if hashes[name] != file_reference(root, path)['sha256']:
            raise ValueError('artifact_changed_during_read:' + path)
    return bundle, hashes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=ROOT)
    parser.add_argument('--mode', choices=[*MODES, 'both'], default='both')
    args = parser.parse_args(argv)
    try:
        root = args.repo_root.resolve(strict=True)
        context = load_inputs(root)
        modes = list(MODES) if args.mode == 'both' else [args.mode]
        reports = {}
        for mode in modes:
            bundle, hashes = read_bundle(root, mode)
            reports[mode] = validate_bundle(context, bundle, mode, raw_hashes=hashes)
        baseline_preflight(root)
        print(json.dumps({'success': all(r['success'] for r in reports.values()), 'modes': reports}, ensure_ascii=False, sort_keys=True, indent=2))
        return 0 if all(r['success'] for r in reports.values()) else 1
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'success': False, 'error': str(exc)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
