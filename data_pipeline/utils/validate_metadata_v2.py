#!/usr/bin/env python3
"""Independent, read-only validation of metadata v2 against frozen v1 evidence.

Does not import the metadata builder or regenerate its expected documents.
APPROVED means technical snapshot identity only, never current legal validity.
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import argparse
import hashlib
import json

from data_pipeline.schemas.legal_metadata_v2 import (
    ARTICLES, BASELINE, BASELINE_SHA256, CATALOG, OUTPUT_DIRECTORY, POLICY_VERSION,
    PROVENANCE_FIELDS, REVIEW_SCOPE, SCHEMA_VERSION, SUPPLEMENTS, TEMPORAL_FIELDS,
    document_errors, envelope_errors, fingerprint,
)
from llm_finetuning_serving.tools.verify_v1_baseline import (
    checked_path, safe_relative, sha256_file, strict_json, verify_baseline,
)


def read_json(root, relative):
    path = checked_path(root, safe_relative(relative))
    before = sha256_file(path)[0]
    result = strict_json(path.read_text(encoding="utf-8"))
    if sha256_file(path)[0] != before:
        raise ValueError("input_changed_during_read:" + relative)
    return result


def baseline_preflight(root, outputs=()):
    path = checked_path(root, BASELINE)
    if sha256_file(path)[0] != BASELINE_SHA256:
        raise ValueError("untrusted_baseline_manifest")
    manifest = read_json(root, BASELINE)
    result = verify_baseline(root, manifest, outputs=outputs)
    if result["exit_code"]:
        raise ValueError("baseline_failed:" + json.dumps(result["violations"], ensure_ascii=False))
    return manifest, result


def read_sources(root):
    """Read existing local evidence, never fetch sources or execute old pipelines."""
    root = Path(root).resolve()
    references, loaded = {}, {}
    for relative in (CATALOG, ARTICLES, SUPPLEMENTS):
        path = checked_path(root, relative)
        digest, size = sha256_file(path)
        text = path.read_text(encoding="utf-8")
        if sha256_file(path)[0] != digest:
            raise ValueError("input_changed_during_read:" + relative)
        references[relative] = {"path": relative, "sha256": digest, "size_bytes": size}
        loaded[relative] = ([strict_json(line) for line in text.splitlines() if line.strip()]
                            if relative.endswith(".jsonl") else strict_json(text))
    catalog = loaded[CATALOG]
    if not isinstance(catalog, list) or len({m['id'] for m in catalog}) != len(catalog):
        raise ValueError("invalid_v1_catalog_identity")
    if len({m['document_number'] for m in catalog}) != len(catalog):
        raise ValueError("duplicate_v1_document_number")
    records = loaded[ARTICLES] + loaded[SUPPLEMENTS]
    if len({r['record_id'] for r in records}) != len(records):
        raise ValueError("duplicate_v1_source_record_id")
    if {r['law_id'] for r in records} - {m['document_number'] for m in catalog}:
        raise ValueError("orphan_source_record")
    cache = {}
    def file_ref(relative):
        safe_relative(relative)
        if relative not in cache:
            digest, size = sha256_file(checked_path(root, relative))
            cache[relative] = {"path": relative, "sha256": digest, "size_bytes": size}
        return cache[relative]
    evidence, problems = {}, {}
    for m in catalog:
        issues = []
        try:
            raw = file_ref(m['file_raw_path'])
            if raw['sha256'] != m['raw_sha256']:
                issues.append('raw_hash_mismatch')
            for artifact in m['source_artifacts']:
                if file_ref(artifact['file'])['sha256'] != artifact['sha256']:
                    issues.append('artifact_hash_mismatch:' + artifact['file'])
            extraction = read_json(root, m['source_extraction_manifest'])
            matches = [e for e in extraction if e['law_id'] == m['document_number']]
            if (len(matches) != 1 or matches[0]['canonical_sha256'] != m['raw_sha256']
                    or matches[0]['source_files'] != m['source_artifacts']):
                issues.append('extraction_lineage_mismatch')
            detail_path = ('data_pipeline/data/audit/remediation_20261026/official/'
                           + m['id'] + '/detail.json')
            # checked_path catches even a dangling link; absence is REVIEW evidence.
            candidate = checked_path(root, detail_path)
            detail = read_json(root, detail_path) if candidate.exists() else None
            evidence[m['id']] = {
                'raw': raw, 'extraction': file_ref(m['source_extraction_manifest']),
                'detail': detail, 'detail_reference': file_ref(detail_path) if detail is not None else None,
            }
            for record in (r for r in records if r['law_id'] == m['document_number']):
                digest = hashlib.sha256(record['full_content'].encode('utf-8')).hexdigest()
                if record.get('source_content_sha256') != digest:
                    issues.append('source_content_hash_mismatch:' + record['record_id'])
        except (OSError, ValueError, KeyError, TypeError) as exc:
            issues.append('unresolvable_provenance:' + str(exc))
        problems[m['id']] = sorted(set(issues))
    return {'catalog': catalog, 'articles': loaded[ARTICLES], 'supplements': loaded[SUPPLEMENTS],
            'references': references, 'evidence': evidence, 'evidence_errors': problems}


def validate_overlay(envelope, mapping, root, context=None, queue=None):
    """Check IDs, inheritance, claims and actual source evidence independently."""
    context = read_sources(root) if context is None else context
    errors = envelope_errors(envelope)
    catalog = {m['id']: m for m in context['catalog']}
    documents = envelope.get('documents', []) if isinstance(envelope, dict) else []
    if not isinstance(documents, list):
        documents = []
    if not isinstance(envelope, dict) or envelope.get('normalization_policy_version') != POLICY_VERSION:
        errors.append('unsupported_normalization_policy')
    expected_inputs = [context['references'][p] for p in (CATALOG, ARTICLES, SUPPLEMENTS)]
    if not isinstance(envelope, dict) or envelope.get('v1_inputs') != expected_inputs:
        errors.append('input_fingerprint_mismatch')
    if len(documents) != len(catalog):
        errors.append('document_count_mismatch')
    if {d.get('catalog_id') for d in documents if isinstance(d, dict) and isinstance(d.get('catalog_id'), str)} != set(catalog):
        errors.append('catalog_coverage_mismatch')
    records = context['articles'] + context['supplements']
    results = []
    for document in documents:
        if not isinstance(document, dict):
            continue
        cid = document.get('catalog_id')
        m = catalog.get(cid) if isinstance(cid, str) else None
        issue = document_errors(document)
        if m is None:
            results.append({'catalog_id': cid, 'errors': ['unknown_catalog_id'], 'disposition': 'FAIL'})
            continue
        if document.get('document_number') != m['document_number']:
            issue.append('document_number_changed')
        if document.get('legacy_metadata') != m:
            issue.append('legacy_metadata_loss_or_change')
        for field in TEMPORAL_FIELDS + PROVENANCE_FIELDS + ('document_type', 'issuing_authority'):
            if document.get(field) != m.get(field):
                issue.append('unapproved_inheritance_change:' + field)
        if document.get('official_title') != m.get('official_title'):
            issue.append('official_title_not_preserved_from_evidence_catalog')
        if document.get('display_title') != document.get('official_title'):
            issue.append('display_title_not_identity_only')
        if document.get('collection_domain') != m['domain']:
            issue.append('collection_domain_migration_forbidden')
        scope = document.get('project_scope', {})
        if not isinstance(scope, dict):
            scope = {}
        # Use the literal v1 annotation, not a guessed legal chapter range.
        label = m['title'].rsplit('(', 1)[1][:-1].strip() if m['title'].endswith(')') and '(' in m['title'] else None
        if (scope.get('legacy_scope_label') != label or scope.get('legacy_collection_domain') != m['domain']
                or scope.get('basis') != 'v1_catalog_label_not_legal_coverage'):
            issue.append('project_scope_not_traceable')
        if label and label.casefold() in str(document.get('official_title', '')).casefold():
            issue.append('project_label_contaminates_official_title')
        article_rows = [r for r in context['articles'] if r['law_id'] == m['document_number']]
        supplement_rows = [r for r in context['supplements'] if r['law_id'] == m['document_number']]
        owned = article_rows + supplement_rows
        ids = sorted(r['record_id'] for r in owned)
        identities = sorted([[r['record_id'], r['law_id'], r.get('document_component_id'),
                              r['article_number'], r['is_annex'],
                              hashlib.sha256(r['full_content'].encode('utf-8')).hexdigest()] for r in owned])
        actual_scope = document.get('corpus_scope', {})
        expected_scope = {
            'basis': 'observed_v1_parsed_records_not_filename',
            'article_record_count': len(article_rows),
            'main_body_article_numbers': sorted(r['article_number'] for r in article_rows if not r['is_annex']),
            'attached_article_count': sum(r['is_annex'] for r in article_rows),
            'supplement_record_count': len(supplement_rows),
            'source_record_ids': ids, 'source_identity_sha256': fingerprint(identities),
            'observed_parts': sorted({r['part'] for r in owned if r.get('part')}),
            'observed_chapters': sorted({r['chapter'] for r in owned if r.get('chapter')}),
        }
        if actual_scope != expected_scope:
            issue.append('observed_corpus_scope_or_source_identity_mismatch')
        provenance = context['evidence'].get(cid, {})
        detail = provenance.get('detail')
        evidence_errors = context['evidence_errors'][cid]
        issue.extend(evidence_errors)
        corroborated = bool(detail is not None and all([
            detail.get('docNum') == m['document_number'], detail.get('title') == m['official_title'],
            detail.get('agencyName') == m['issuing_authority'],
            detail.get('docType', {}).get('name') == m['document_type'],
        ]))
        if detail is not None and not corroborated:
            issue.append('archived_portal_identity_conflict')
        expected_status = 'BLOCKED' if evidence_errors or (detail is not None and not corroborated) else 'APPROVED' if corroborated else 'NEEDS_REVIEW'
        if document.get('review_status') != expected_status:
            issue.append('unsupported_review_status')
        expected_confidence = 'HIGH_SNAPSHOT_IDENTITY' if expected_status == 'APPROVED' else 'LIMITED_IDENTITY_EVIDENCE'
        confidence = document.get('confidence', {})
        if (not isinstance(confidence, dict) or confidence.get('level') != expected_confidence
                or confidence.get('scope') != REVIEW_SCOPE):
            issue.append('unsupported_confidence_claim')
        metadata_source = document.get('metadata_source', {})
        if not isinstance(metadata_source, dict):
            metadata_source = {}
        if (metadata_source.get('catalog') != context['references'][CATALOG]
                or metadata_source.get('catalog_record_sha256') != fingerprint(m)
                or metadata_source.get('identity_evidence') != provenance.get('detail_reference')
                or metadata_source.get('raw_evidence') != provenance.get('raw')
                or metadata_source.get('extraction_evidence') != provenance.get('extraction')
                or metadata_source.get('current_law_independently_verified') is not False):
            issue.append('metadata_provenance_mismatch')
        if expected_status != 'APPROVED' and not document.get('review_notes'):
            issue.append('review_reason_missing')
        results.append({'catalog_id': cid, 'document_number': m['document_number'],
                        'declared_review_status': document.get('review_status'),
                        'expected_review_status': expected_status, 'errors': sorted(set(issue)),
                        'disposition': 'FAIL' if issue or expected_status == 'BLOCKED' else
                        'PASS' if expected_status == 'APPROVED' else 'REVIEW'})
    # Mapping is independently bound to every legacy row, identity and observed IDs.
    if not isinstance(mapping, dict) or mapping.get('metadata_schema_version') != SCHEMA_VERSION or mapping.get('source_catalog') != context['references'][CATALOG]:
        errors.append('invalid_mapping_header')
    mappings = mapping.get('mappings', []) if isinstance(mapping, dict) else []
    if not isinstance(mappings, list):
        mappings = []
    expected_pairs = set(catalog)
    if (len(mappings) != len(catalog) or {r.get('catalog_id_v1') for r in mappings if isinstance(r, dict) and isinstance(r.get('catalog_id_v1'), str)} != expected_pairs):
        errors.append('mapping_incomplete_or_duplicate')
    by_id = {d['catalog_id']: d for d in documents if isinstance(d, dict) and isinstance(d.get('catalog_id'), str)}
    for row in mappings:
        if (not isinstance(row, dict) or not isinstance(row.get('catalog_id_v1'), str)
                or row.get('catalog_id_v1') not in catalog):
            errors.append('unknown_mapping_identity')
            continue
        m = catalog[row['catalog_id_v1']]
        d = by_id.get(m['id'], {})
        wanted = {'catalog_id_v1': m['id'], 'catalog_id_v2': m['id'],
                  'document_number_v1': m['document_number'], 'document_number_v2': m['document_number'],
                  'title_v1': m['title'], 'official_title_v2': d.get('official_title'),
                  'display_title_v2': d.get('display_title'), 'legacy_record_sha256': fingerprint(m),
                  'source_record_ids': sorted(r['record_id'] for r in records if r['law_id'] == m['document_number']),
                  'review_status': d.get('review_status'), 'identity_changed': False,
                  'changed_fields': ['display_title', 'project_scope', 'corpus_scope', 'metadata_schema_version']}
        if row != wanted:
            errors.append('mapping_identity_or_content_mismatch:' + m['id'])
    if queue is not None:
        expected_queue = [{'catalog_id': d.get('catalog_id'), 'document_number': d.get('document_number'),
                           'review_status': d.get('review_status'), 'reasons': d.get('review_notes'),
                           'eligible_for_approved_consumers': False}
                          for d in documents if isinstance(d, dict) and d.get('review_status') != 'APPROVED']
        if (not isinstance(queue, dict) or queue.get('metadata_schema_version') != SCHEMA_VERSION
                or queue.get('approval_scope') != REVIEW_SCOPE or queue.get('documents') != expected_queue):
            errors.append('review_queue_mismatch_or_false_eligibility')
        if (not isinstance(queue, dict) or not isinstance(queue.get('cross_cutting_limitations'), list)
                or 'current_legal_validity_not_independently_verified_for_all_15_documents'
                not in queue['cross_cutting_limitations']):
            errors.append('review_queue_legal_validity_limit_missing')
    all_errors = sorted(set(errors + [str(r['catalog_id']) + ':' + e for r in results for e in r['errors']]))
    approved = sum(r['disposition'] == 'PASS' for r in results)
    pending = sum(r['disposition'] == 'REVIEW' for r in results)
    blocked = sum(r['disposition'] == 'FAIL' for r in results)
    return {'metadata_schema_version': SCHEMA_VERSION, 'validation_version': POLICY_VERSION,
            'schema_valid': not envelope_errors(envelope), 'success': not all_errors and blocked == 0,
            'documents_reviewed': len(results), 'documents_approved': approved,
            'documents_needing_review': pending, 'documents_blocked_or_invalid': blocked,
            'all_documents_approved': approved == len(catalog), 'approval_scope': REVIEW_SCOPE,
            'current_law_independently_verified': False, 'errors': all_errors, 'documents': results,
            'source_record_ids_modified': 0, 'normative_content_rewritten': False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=ROOT)
    parser.add_argument('--metadata', default=OUTPUT_DIRECTORY + '/law_metadata_v2.json')
    parser.add_argument('--mapping', default=OUTPUT_DIRECTORY + '/metadata_mapping_v1_v2.json')
    parser.add_argument('--queue', default=OUTPUT_DIRECTORY + '/metadata_review_queue.json')
    parser.add_argument('--require-approved', action='store_true')
    args = parser.parse_args(argv)
    try:
        root = args.repo_root.resolve(strict=True)
        baseline_preflight(root)
        for relative in (args.metadata, args.mapping, args.queue):
            safe_relative(relative)
            if not relative.startswith(OUTPUT_DIRECTORY + '/'):
                raise ValueError('input_not_in_metadata_v2_namespace')
        report = validate_overlay(read_json(root, args.metadata), read_json(root, args.mapping), root,
                                  queue=read_json(root, args.queue))
        baseline_preflight(root)
        print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))
        return 0 if report['success'] and (not args.require_approved or report['all_documents_approved']) else 1
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'success': False, 'errors': [str(exc)]}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
