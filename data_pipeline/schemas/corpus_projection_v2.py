"""Task 6.27 contracts, immutable input IO and fresh-only artifact writer."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True

from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path

from data_pipeline.schemas.legal_metadata_v2 import (
    ARTICLES, BASELINE, CATALOG, OUTPUT_DIRECTORY as METADATA_DIR, OUTPUT_NAMES as METADATA_NAMES,
    SUPPLEMENTS, canonical_bytes, fingerprint,
)
from data_pipeline.utils.validate_metadata_v2 import baseline_preflight, read_json, read_sources, validate_overlay
from llm_finetuning_serving.tools.verify_v1_baseline import checked_path, safe_relative, sha256_file, strict_json

ROOT = Path(__file__).resolve().parents[2]
ARTIFACT_ROOT = 'data_pipeline/data/v2/corpus/task627'
DOCS_ROOT = 'docs/task73_remediation/v2/task627'
EXPECTED = 'data_pipeline/data/validation/expected_articles.json'
VERSION = 'task627-corpus-projection-1'
SOURCE_VERSION = 'legacy-parsed-legal-jsonl-unversioned'
MODES = {'approved-only': 'approved_only', 'audit-all': 'audit_all'}
PROJECTION_NAMES = {'approved-only': 'approved_corpus_projection.jsonl',
                    'audit-all': 'audit_all_corpus_projection.jsonl'}
SIDECARS = ('source_mapping.json', 'coverage_reconciliation.json', 'excluded_records.json', 'review_queue.json')
STRUCTURAL_FIELDS = ('record_type', 'article_title', 'part', 'chapter', 'section', 'is_annex',
                     'annex_title', 'context_path', 'clauses', 'unit_number', 'content_kind', 'template_id')
DISPLAY_FIELDS = ('catalog_id', 'document_number', 'official_title', 'display_title',
                  'collection_domain', 'legal_topics', 'review_status', 'current_law_eligible')


def content_sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def mode_paths(mode):
    if mode not in MODES:
        raise ValueError('invalid_mode')
    directory = ARTIFACT_ROOT + '/' + MODES[mode]
    names = (PROJECTION_NAMES[mode], *SIDECARS, 'projection_manifest.json', 'validation_report.json')
    return {name: directory + '/' + name for name in names}


def artifact_bytes(name, value):
    if name.endswith('.jsonl'):
        return b''.join((json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + '\n').encode('utf-8') for row in value)
    return canonical_bytes(value)


def file_reference(root, relative):
    digest, size = sha256_file(checked_path(root, safe_relative(relative)))
    return {'path': relative, 'sha256': digest, 'size_bytes': size}


def load_inputs(root=ROOT):
    """Only IO/preflight shared with validator. No resolution/projection logic here."""
    root = Path(root).resolve(strict=True)
    manifest, baseline = baseline_preflight(root)
    source = read_sources(root)
    metadata_files = {name: read_json(root, METADATA_DIR + '/' + name) for name in METADATA_NAMES}
    metadata = metadata_files['law_metadata_v2.json']
    links = metadata_files['metadata_mapping_v1_v2.json']
    queue = metadata_files['metadata_review_queue.json']
    validation = validate_overlay(metadata, links, root, source, queue)
    if not validation['success'] or validation != metadata_files['metadata_validation_report.json']:
        raise ValueError('metadata_v2_validation_failed')
    records, locations = [], {}
    # Original file and line order is part of the projection contract.
    for relative in (ARTICLES, SUPPLEMENTS):
        path = checked_path(root, relative)
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip():
                raise ValueError('blank_source_line:' + relative)
            record = strict_json(line)
            records.append(record)
            locations.setdefault(record['record_id'], []).append({'path': relative, 'line': number})
    trees = {}
    references = {p: file_reference(root, p) for p in (CATALOG, ARTICLES, SUPPLEMENTS, BASELINE, EXPECTED)}
    for name in METADATA_NAMES:
        p = METADATA_DIR + '/' + name
        references[p] = file_reference(root, p)
    for document in metadata['documents']:
        legacy = document['legacy_metadata']
        p = ('data_pipeline/data/02_cleaned/parsed_trees/' + legacy['domain'] + '/'
             + Path(legacy['file_raw_path']).stem + '.json')
        trees[document['catalog_id']] = {'reference': file_reference(root, p), 'tree': read_json(root, p)}
        references[p] = trees[document['catalog_id']]['reference']
    from data_pipeline.utils.validate_official_corpus import validate_source_records
    errors = validate_source_records(records)
    if errors:
        raise ValueError('source_lineage_failed:' + json.dumps(errors, ensure_ascii=False))
    for p in {r['cleaned_source_file'] for r in records}:
        references[p] = file_reference(root, p)
    expected = read_json(root, EXPECTED)
    # Ensure IO did not observe a mixture of input snapshots.
    for p, reference in references.items():
        if file_reference(root, p) != reference:
            raise ValueError('input_changed_during_load:' + p)
    return {'root': root, 'baseline_manifest': manifest, 'baseline_result': baseline,
            'metadata': metadata, 'metadata_mapping': links, 'metadata_queue': queue,
            'records': records, 'locations': locations, 'trees': trees, 'expected': expected,
            'input_references': [references[p] for p in sorted(references)]}


def source_fields(record):
    return {key: deepcopy(record[key]) for key in STRUCTURAL_FIELDS if key in record}


def provenance_fields(record):
    excluded = set(STRUCTURAL_FIELDS) | {'record_id', 'law_id', 'law_name', 'domain', 'article_number', 'full_content'}
    return {key: deepcopy(value) for key, value in record.items() if key not in excluded}


def expected_key(record, expectation=False):
    if expectation:
        scope = record.get('scope', 'annex' if record.get('is_annex') else 'body')
    else:
        scope = 'body' if not record['is_annex'] else record.get('template_id', 'annex')
    return (scope, str(record['article_number']))


def exclusive_write(root, relative, payload):
    safe_relative(relative)
    if not relative.startswith(ARTIFACT_ROOT + '/'):
        raise ValueError('output_outside_task627_namespace')
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open(root, flags)
    try:
        parts = relative.split('/')
        for part in parts[:-1]:
            try:
                os.mkdir(part, 0o755, dir_fd=directory)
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
