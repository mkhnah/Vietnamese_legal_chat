"""Task 6.28 contracts and IO; VERIFIED integrity never means legal semantics."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import os
from pathlib import Path

from data_pipeline.schemas.corpus_projection_v2 import (
    ROOT, MODES, PROJECTION_NAMES, artifact_bytes, content_sha, file_reference, fingerprint,
    load_inputs, mode_paths as projection_paths,
)
from data_pipeline.utils.validate_corpus_projection_v2 import read_bundle, validate_bundle
from data_pipeline.utils.validate_metadata_v2 import baseline_preflight, read_json
from llm_finetuning_serving.tools.verify_v1_baseline import check_v2_output, safe_relative, checked_path, strict_json

VERSION = 'task628-evidence-1'
BASE = 'data_pipeline/data/v2/evidence/task628'
DOCS = 'docs/task73_remediation/v2/task628'
GOLD = BASE + '/snapshot_gold_annotations.json'
CASES = BASE + '/regression_cases.jsonl'
NAMES = ('evidence_units.jsonl', 'source_mapping.json', 'question_evidence_mapping.jsonl',
         'coverage_results.jsonl', 'evidence_review_queue.json', 'evidence_manifest.json',
         'evidence_validation_report.json')
SCOPES = {'ARTICLE_FULL', 'CLAUSE_SPECIFIC', 'POINT_SPECIFIC', 'MULTI_CLAUSE', 'CONDITIONS',
          'EXCEPTIONS', 'RIGHTS_AND_OBLIGATIONS', 'PRACTICAL_APPLICATION'}
TAGS = {'CONDITION', 'EXCEPTION', 'LIMITATION', 'RIGHT', 'OBLIGATION', 'PROHIBITION',
        'DEADLINE', 'AMOUNT', 'PROCEDURE', 'GENERAL_RULE'}
PINNED_PROJECTION_MANIFESTS = {
    'approved-only': '530953af1dd52f5ca1ed5256a8273fcd088ff5295835d869673bdedcbe8c2509',
    'audit-all': 'dbde93c4c63f440b4b48f78bc4d79c201b8a9783158ac14dc090177b89e19c3c',
}


def paths(mode):
    return {n: BASE + '/' + MODES[mode] + '/' + n for n in NAMES}


def evidence_id(rid, kind, start, end, node_id, source_sha):
    return 'EV2-' + fingerprint([VERSION, rid, kind, start, end, node_id, source_sha])


def review_is_documented(value):
    return (isinstance(value, dict) and value.get('method') == 'MANUAL_SNAPSHOT_REVIEW'
            and bool(value.get('reviewer')) and bool(value.get('rationale'))
            and value.get('independent_legal_expert_review') is False)


def read_jsonl(root, relative):
    lines = checked_path(root, relative).read_text(encoding='utf-8').splitlines()
    if any(not line.strip() for line in lines):
        raise ValueError('blank_JSONL_line:' + relative)
    return [strict_json(line) for line in lines]


def load_context(root=ROOT):
    """Read/validate both projection modes and pin their already accepted manifests."""
    root = Path(root).resolve(strict=True)
    context = load_inputs(root)
    context['projections'] = {}
    refs = {r['path']: r for r in context['input_references']}
    for mode in MODES:
        p = projection_paths(mode)['projection_manifest.json']
        if file_reference(root, p)['sha256'] != PINNED_PROJECTION_MANIFESTS[mode]:
            raise ValueError('untrusted_projection_manifest:' + mode)
        bundle, hashes = read_bundle(root, mode)
        report = validate_bundle(context, bundle, mode, raw_hashes=hashes)
        if not report['success']:
            raise ValueError('projection_validation_failed:' + str(report['errors']))
        context['projections'][mode] = bundle
        for p in projection_paths(mode).values():
            refs[p] = file_reference(root, p)
    context['input_references'] = [refs[p] for p in sorted(refs)]
    return context


def load_annotations(context):
    context['gold'] = read_json(context['root'], GOLD)
    context['cases'] = read_jsonl(context['root'], CASES)
    context['input_references'] += [file_reference(context['root'], p) for p in (GOLD, CASES)]
    context['input_references'].sort(key=lambda r: r['path'])
    return context


def fresh_write(root, relative, body):
    """Exclusive descriptor-based publication, only Task 6.28 artifacts/reports."""
    root = Path(root).resolve(strict=True)
    safe_relative(relative)
    if not any(relative.startswith(p + '/') for p in (BASE, DOCS)):
        raise ValueError('outside_task628_namespace')
    manifest, _ = baseline_preflight(root, [relative])
    check_v2_output(root, relative, manifest['artifacts'])
    parent = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        parts = relative.split('/')
        for part in parts[:-1]:
            try:
                os.mkdir(part, dir_fd=parent)
            except FileExistsError:
                pass
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
            os.close(parent)
            parent = child
        fd = os.open(parts[-1], os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644, dir_fd=parent)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(parent)


def digest_artifacts(bundle):
    return {name: hashlib.sha256(artifact_bytes(name, value)).hexdigest() for name, value in bundle.items()}
