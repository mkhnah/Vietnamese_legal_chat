#!/usr/bin/env python3
"""Build a fresh metadata-only v2 overlay; never regenerate corpus, chunks or SFT."""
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
import os

from data_pipeline.schemas.legal_metadata_v2 import (
    ARTICLES, CATALOG, OUTPUT_DIRECTORY, OUTPUT_NAMES, POLICY_VERSION, PROVENANCE_FIELDS,
    REVIEW_SCOPE, SCHEMA_VERSION, SUPPLEMENTS, TEMPORAL_FIELDS, canonical_bytes, fingerprint,
)
from data_pipeline.utils.validate_metadata_v2 import baseline_preflight, read_sources, validate_overlay
from llm_finetuning_serving.tools.verify_v1_baseline import check_v2_output, safe_relative


def build_overlay(context):
    """Pure deterministic transformation of metadata and observed source identities."""
    records = context['articles'] + context['supplements']
    documents, mappings = [], []
    for old in sorted(context['catalog'], key=lambda row: row['id']):
        cid, number = old['id'], old['document_number']
        evidence = context['evidence'].get(cid, {})
        detail = evidence.get('detail')
        problems = list(context['evidence_errors'][cid])
        if detail is not None and any([
            detail.get('docNum') != number, detail.get('title') != old.get('official_title'),
            detail.get('agencyName') != old['issuing_authority'],
            detail.get('docType', {}).get('name') != old['document_type'],
        ]):
            problems.append('archived_portal_identity_conflict')
        status = 'BLOCKED' if problems else 'APPROVED' if detail is not None else 'NEEDS_REVIEW'
        article_rows = [r for r in context['articles'] if r['law_id'] == number]
        supplements = [r for r in context['supplements'] if r['law_id'] == number]
        owned = article_rows + supplements
        source_ids = sorted(r['record_id'] for r in owned)
        source_identity = [[r['record_id'], r['law_id'], r.get('document_component_id'),
                            r['article_number'], r['is_annex'],
                            hashlib.sha256(r['full_content'].encode('utf-8')).hexdigest()] for r in owned]
        label = old['title'].rsplit('(', 1)[1][:-1].strip() if old['title'].endswith(')') and '(' in old['title'] else None
        reasons = ['separate_document_identity_from_legacy_display_label',
                   'corpus_scope_measured_from_existing_records',
                   'temporal_and_provenance_fields_inherited_without_legal_inference']
        if label:
            reasons.append('move_project_scope_annotation_to_project_scope')
        if detail is not None:
            reasons.append('official_title_corroborated_by_archived_portal_detail')
        notes = problems or ([] if detail is not None else [
            'archived_portal_identity_detail_missing',
            'official_title_inherited_from_v1; raw/source artifacts exist but independent title corroboration remains pending',
        ])
        document = {
            'catalog_id': cid, 'document_number': number, 'document_type': old['document_type'],
            'issuing_authority': old['issuing_authority'], 'official_title': old['official_title'],
            'display_title': old['official_title'],
            'project_scope': {'legacy_collection_domain': old['domain'], 'legacy_scope_label': label,
                              'basis': 'v1_catalog_label_not_legal_coverage'},
            'corpus_scope': {
                'basis': 'observed_v1_parsed_records_not_filename',
                'article_record_count': len(article_rows),
                'main_body_article_numbers': sorted(r['article_number'] for r in article_rows if not r['is_annex']),
                'attached_article_count': sum(r['is_annex'] for r in article_rows),
                'supplement_record_count': len(supplements), 'source_record_ids': source_ids,
                'source_identity_sha256': fingerprint(sorted(source_identity)),
                'observed_parts': sorted({r['part'] for r in owned if r.get('part')}),
                'observed_chapters': sorted({r['chapter'] for r in owned if r.get('chapter')}),
            },
            'collection_domain': old['domain'], 'legal_topics': [],
            'legal_topics_status': 'UNASSIGNED_PENDING_TAXONOMY',
            **{key: deepcopy(old[key]) for key in TEMPORAL_FIELDS + PROVENANCE_FIELDS},
            'metadata_schema_version': SCHEMA_VERSION,
            'metadata_source': {
                'catalog': context['references'][CATALOG], 'catalog_record_sha256': fingerprint(old),
                'identity_evidence': evidence.get('detail_reference'), 'raw_evidence': evidence.get('raw'),
                'extraction_evidence': evidence.get('extraction'),
                'current_law_independently_verified': False,
            },
            'normalization_reason': reasons, 'review_status': status, 'review_scope': REVIEW_SCOPE,
            'confidence': {'level': 'HIGH_SNAPSHOT_IDENTITY' if status == 'APPROVED' else 'LIMITED_IDENTITY_EVIDENCE',
                           'scope': REVIEW_SCOPE},
            'review_notes': notes, 'legacy_metadata': deepcopy(old),
        }
        documents.append(document)
        mappings.append({
            'catalog_id_v1': cid, 'catalog_id_v2': cid,
            'document_number_v1': number, 'document_number_v2': number,
            'title_v1': old['title'], 'official_title_v2': document['official_title'],
            'display_title_v2': document['display_title'], 'legacy_record_sha256': fingerprint(old),
            'source_record_ids': source_ids, 'review_status': status, 'identity_changed': False,
            'changed_fields': ['display_title', 'project_scope', 'corpus_scope', 'metadata_schema_version'],
        })
    envelope = {
        'metadata_schema_version': SCHEMA_VERSION, 'normalization_policy_version': POLICY_VERSION,
        'approval_scope': REVIEW_SCOPE,
        'v1_inputs': [context['references'][p] for p in (CATALOG, ARTICLES, SUPPLEMENTS)],
        'documents': documents,
    }
    mapping = {'metadata_schema_version': SCHEMA_VERSION, 'source_catalog': context['references'][CATALOG],
               'mappings': mappings}
    queue = {
        'metadata_schema_version': SCHEMA_VERSION, 'approval_scope': REVIEW_SCOPE,
        'documents': [{'catalog_id': d['catalog_id'], 'document_number': d['document_number'],
                       'review_status': d['review_status'], 'reasons': d['review_notes'],
                       'eligible_for_approved_consumers': False}
                      for d in documents if d['review_status'] != 'APPROVED'],
        'cross_cutting_limitations': [
            'current_legal_validity_not_independently_verified_for_all_15_documents',
            'legal_topics_not_assigned; collection_domain_is_not_a_per_article_legal_topic',
            'project_scope_is_legacy_label_only; exact_article_selection_requires_later_review',
            'APPROVED_is_limited_to_snapshot_document_identity_and_observed_corpus',
            'external_Adapter_checkpoints_and_Qwen_tokenizer_remain_unverified',
        ],
    }
    return envelope, mapping, queue


def create_exclusive(root, relative, payload):
    """Create only new v2 files; directory FDs reject symlink replacement races.

    O_EXCL refuses existing files and hardlinks. No replace/unlink/repair occurs.
    Multi-file publication is not transactional; an interrupted run is explicit
    partial output and must use a new run directory rather than overwrite it.
    """
    safe_relative(relative)
    if not relative.startswith(OUTPUT_DIRECTORY + '/'):
        raise ValueError('output_not_in_metadata_v2_namespace')
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open(root, flags)
    try:
        parts = relative.split('/')
        for part in parts[:-1]:
            try:
                os.mkdir(part, mode=0o755, dir_fd=directory)
            except FileExistsError:
                pass
            child = os.open(part, flags, dir_fd=directory)
            os.close(directory)
            directory = child
        descriptor = os.open(parts[-1], os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                             0o644, dir_fd=directory)
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(directory)


def run(root=ROOT, output_directory=OUTPUT_DIRECTORY, check_only=False):
    root = Path(root).resolve(strict=True)
    safe_relative(output_directory)
    if output_directory != OUTPUT_DIRECTORY and not output_directory.startswith(OUTPUT_DIRECTORY + '/'):
        raise ValueError('output_directory_not_in_metadata_v2_namespace')
    paths = [output_directory + '/' + name for name in OUTPUT_NAMES]
    manifest, before = baseline_preflight(root, outputs=() if check_only else paths)
    context = read_sources(root)
    envelope, mapping, queue = build_overlay(context)
    report = validate_overlay(envelope, mapping, root, queue=queue)  # Independently reopen v1 evidence.
    if not report['success']:
        raise ValueError('metadata_validation_failed:' + json.dumps(report['errors'], ensure_ascii=False))
    payloads = [canonical_bytes(value) for value in (envelope, mapping, report, queue)]
    if not check_only:
        # Recheck sources/baseline and all fresh output destinations before write.
        baseline_preflight(root, outputs=paths)
        for path, payload in zip(paths, payloads):
            check_v2_output(root, path, manifest['artifacts'])
            create_exclusive(root, path, payload)
    _, after = baseline_preflight(root)
    return {'success': True, 'check_only': check_only, 'baseline_local_verified_before': before['local_integrity_verified'],
            'baseline_local_verified_after': after['local_integrity_verified'],
            'documents': len(envelope['documents']), 'approved': report['documents_approved'],
            'needs_review': report['documents_needing_review'],
            'artifact_sha256': {path: hashlib.sha256(payload).hexdigest() for path, payload in zip(paths, payloads)}}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=ROOT)
    parser.add_argument('--output-dir', default=OUTPUT_DIRECTORY)
    parser.add_argument('--check-only', action='store_true', help='Validate and report deterministic payload hashes without any writes')
    args = parser.parse_args(argv)
    try:
        print(json.dumps(run(args.repo_root, args.output_dir, args.check_only), ensure_ascii=False, sort_keys=True, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'success': False, 'error': str(exc)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
