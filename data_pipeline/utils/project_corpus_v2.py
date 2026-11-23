#!/usr/bin/env python3
"""Fresh-only corpus projection, isolated approved-only and audit-all bundles."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import argparse
from copy import deepcopy
import hashlib
import json

from data_pipeline.schemas.corpus_projection_v2 import (
    DISPLAY_FIELDS, MODES, PROJECTION_NAMES, SOURCE_VERSION, VERSION, artifact_bytes,
    content_sha, exclusive_write, expected_key, fingerprint, load_inputs, mode_paths, provenance_fields,
)
from data_pipeline.utils.resolve_corpus_v2 import resolve_records
from data_pipeline.utils.validate_metadata_v2 import baseline_preflight
from llm_finetuning_serving.tools.verify_v1_baseline import check_v2_output


def build_bundle(context, resolved, mode):
    if mode not in MODES:
        raise ValueError('invalid_mode')
    projection, mapping, exclusions, reviews = [], [], [], []
    for item in resolved:
        record, metadata = item['record'], item['metadata']
        rid = record['record_id']
        approved = metadata['review_status'] == 'APPROVED'
        include = mode == 'audit-all' or approved
        link = {'source_record_id': rid, 'catalog_id': metadata['catalog_id'],
                'law_id': record['law_id'], 'document_number': metadata['document_number'],
                'source_location': deepcopy(item['source_location']),
                'source_record_fingerprint': item['source_record_fingerprint'],
                'content_fingerprint': content_sha(record['full_content']),
                'review_status': metadata['review_status'], 'projection_included': include}
        mapping.append(link)
        if not include:
            exclusions.append({**deepcopy(link), 'reason': 'metadata_status_' + metadata['review_status']})
        if not approved:
            reviews.append({'source_record_id': rid, 'catalog_id': metadata['catalog_id'],
                            'review_status': metadata['review_status'], 'included_in_projection': include,
                            'eligible_for_approved_consumers': False, 'reasons': deepcopy(metadata['review_notes'])})
        if not include:
            continue
        projection.append({
            'source_record_id': rid, **{k: deepcopy(metadata[k]) for k in DISPLAY_FIELDS},
            'article_number': record['article_number'], 'hierarchy': deepcopy(item['hierarchy']),
            'full_content': record['full_content'], 'content_fingerprint': content_sha(record['full_content']),
            'source_provenance': provenance_fields(record), 'source_record_snapshot': deepcopy(record),
            'source_record_fingerprint': item['source_record_fingerprint'],
            'source_location': deepcopy(item['source_location']), 'metadata_schema_version': metadata['metadata_schema_version'],
            'source_schema_version': SOURCE_VERSION, 'projection_schema_version': VERSION,
            'projection_mode': mode, 'eligible_for_approved_consumers': mode == 'approved-only' and approved,
        })
    expected = {d['law_id']: d['expected_articles'] for d in context['expected']}
    coverage = []
    included_ids = {r['source_record_id'] for r in projection}
    for document in context['metadata']['documents']:
        number = document['document_number']
        owned = [r for r in context['records'] if r['law_id'] == number]
        articles = [r for r in owned if r['record_type'] == 'article']
        kept = [r for r in owned if r['record_id'] in included_ids]
        wanted = {expected_key(r, True) for r in expected[number]}
        source_keys = {expected_key(r) for r in articles}
        projected_keys = {expected_key(r) for r in kept if r['record_type'] == 'article'}
        eligible_count = len(owned) if mode == 'audit-all' or document['review_status'] == 'APPROVED' else 0
        coverage.append({
            'catalog_id': document['catalog_id'], 'document_number': number, 'review_status': document['review_status'],
            'source_records': len(owned), 'resolved_records': len(owned), 'projected_records': len(kept),
            'excluded_review_records': len(owned) - len(kept), 'source_supplements': sum(r['record_type'] == 'annex' for r in owned),
            'projected_supplements': sum(r['record_type'] == 'annex' for r in kept),
            'missing_metadata': 0, 'duplicate_source_ids': 0, 'hierarchy_mismatches': 0,
            'content_fingerprint_mismatches': 0, 'orphan_records': 0,
            'snapshot_resolution_coverage': 1.0, 'snapshot_projection_coverage': len(kept) / len(owned),
            'policy_expected_records': eligible_count, 'policy_coverage': len(kept) / eligible_count if eligible_count else None,
            'expected_articles': {'expected_count': len(wanted), 'source_article_count': len(articles),
                                  'source_matched': len(wanted & source_keys), 'projected_matched': len(wanted & projected_keys),
                                  'source_missing_keys': [list(k) for k in sorted(wanted - source_keys)],
                                  'source_unexpected_keys': [list(k) for k in sorted(source_keys - wanted)],
                                  'source_coverage': len(wanted & source_keys) / len(wanted) if wanted else None},
            'legal_reality_coverage': 'NOT_INDEPENDENTLY_VERIFIED',
        })
    summary = {'source_records': len(context['records']), 'resolved_records': len(resolved),
               'projected_records': len(projection), 'excluded_review_records': len(exclusions),
               'source_supplements': sum(r['record_type'] == 'annex' for r in context['records']),
               'projected_supplements': sum(r['source_record_snapshot']['record_type'] == 'annex' for r in projection),
               'missing_metadata': 0, 'duplicate_source_ids': 0, 'hierarchy_mismatches': 0,
               'content_fingerprint_mismatches': 0, 'orphan_records': 0,
               'snapshot_projection_coverage': len(projection) / len(context['records']), 'policy_coverage': 1.0}
    bundle = {
        PROJECTION_NAMES[mode]: projection,
        'source_mapping.json': {'mode': mode, 'version': VERSION, 'records': mapping},
        'coverage_reconciliation.json': {'mode': mode, 'version': VERSION, 'summary': summary, 'documents': coverage},
        'excluded_records.json': {'mode': mode, 'records': exclusions},
        'review_queue.json': {'mode': mode, 'records': reviews, 'current_law_independently_verified': False},
    }
    bundle['projection_manifest.json'] = {
        'mode': mode, 'version': VERSION, 'source_schema_version': SOURCE_VERSION,
        'source_schema_version_basis': 'source_JSONL_has_no_declared_schema_version',
        'usage_policy': 'APPROVED_SNAPSHOT_IDENTITY_ONLY' if mode == 'approved-only' else 'AUDIT_ONLY_NOT_FOR_TRAINING',
        'input_references': deepcopy(context['input_references']), 'source_records': len(context['records']),
        'resolved_records': len(resolved), 'projected_records': len(projection), 'excluded_records': len(exclusions),
        'record_sequence_sha256': fingerprint([r['source_record_id'] for r in projection]),
        'current_law_independently_verified': False,
        'artifact_sha256': {n: hashlib.sha256(artifact_bytes(n, v)).hexdigest() for n, v in bundle.items()},
    }
    return bundle


def finalize_bundle(context, resolved, mode):
    # Import only in this direction. The independent validator never imports us.
    from data_pipeline.utils.validate_corpus_projection_v2 import validate_bundle
    bundle = build_bundle(context, resolved, mode)
    report = validate_bundle(context, bundle, mode, require_report=False)
    if not report['success']:
        raise ValueError('projection_validation_failed:' + json.dumps(report['errors'], ensure_ascii=False))
    bundle['validation_report.json'] = report
    bundle['projection_manifest.json']['artifact_sha256']['validation_report.json'] = hashlib.sha256(artifact_bytes('validation_report.json', report)).hexdigest()
    checked = validate_bundle(context, bundle, mode)
    if checked != report:
        raise ValueError('final_validation_report_not_stable')
    return bundle


def run(root=ROOT, mode='both', check_only=False):
    if mode not in (*MODES, 'both'):
        raise ValueError('invalid_mode')
    modes = list(MODES) if mode == 'both' else [mode]
    root = Path(root).resolve(strict=True)
    outputs = [p for m in modes for p in mode_paths(m).values()]
    baseline_preflight(root, () if check_only else outputs)
    context = load_inputs(root)
    resolved = resolve_records(context)
    bundles = {m: finalize_bundle(context, resolved, m) for m in modes}
    hashes = {}
    # All paths, all modes, and independent validations pass before any writes.
    if not check_only:
        baseline_preflight(root, outputs)
    for m, bundle in bundles.items():
        for name, path in mode_paths(m).items():
            payload = artifact_bytes(name, bundle[name])
            hashes[path] = hashlib.sha256(payload).hexdigest()
            if not check_only:
                check_v2_output(root, path, context['baseline_manifest']['artifacts'])
                exclusive_write(root, path, payload)
    for ref in context['input_references']:
        from data_pipeline.schemas.corpus_projection_v2 import file_reference
        if file_reference(root, ref['path']) != ref:
            raise ValueError('input_changed_during_projection:' + ref['path'])
    _, baseline = baseline_preflight(root)
    return {'success': True, 'check_only': check_only, 'resolved_records': len(resolved),
            'modes': {m: bundles[m]['coverage_reconciliation.json']['summary'] for m in modes},
            'artifact_sha256': hashes, 'v1_local_integrity_verified': baseline['local_integrity_verified']}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=ROOT)
    parser.add_argument('--mode', choices=[*MODES, 'both'], default='both')
    parser.add_argument('--check-only', action='store_true')
    args = parser.parse_args(argv)
    try:
        print(json.dumps(run(args.repo_root, args.mode, args.check_only), ensure_ascii=False, sort_keys=True, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'success': False, 'error': str(exc)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
