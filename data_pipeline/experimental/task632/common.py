"""Immutable Task632 publications; reuse frozen corpus and review validation."""
from pathlib import Path
from data_pipeline.experimental.task631.core import (
    ROOT, ContractError, canonical, digest, read, lines, load_contract, validate_span, text_hash,
)
from data_pipeline.experimental.task631b.runtime import sha
from data_pipeline.experimental.task631b.review_import import strict_load, import_value, CANDIDATES

DATA = ROOT / 'data_pipeline/data/v2/experiments/task632'
DOCS = ROOT / 'docs/task73_remediation/v2/task632'


def write_bytes(path, raw):
    path = Path(path)
    if '..' in path.parts or not path.is_absolute() or not any(path.is_relative_to(r) for r in (DATA, DOCS)):
        raise ContractError('outside Task632 output namespace')
    if any(p.is_symlink() for p in [path, *path.parents]):
        raise ContractError('symlink publication')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != raw:
            raise ContractError('immutable publication differs: ' + str(path))
    else:
        with path.open('xb') as f:
            f.write(raw)
    return sha(path)


def publish(path, value, jsonl=False):
    return write_bytes(path, b''.join(canonical(x)+b'\n' for x in value) if jsonl else canonical(value)+b'\n')


def validate_revision(q, contract):
    import re
    if not re.fullmatch(r'DEV632-REV-[a-f0-9]{24}', q.get('question_id', '')):
        raise ContractError('invalid revision ID')
    if q['payload_digest'] != digest({k:v for k,v in q.items() if k != 'payload_digest'}):
        raise ContractError('revision digest mismatch')
    if q['revision_id'] != q['question_id'] or q['review_status'] != 'PENDING_HUMAN_REVIEW' or q['reviewer_provenance'] is not None:
        raise ContractError('revision approval inherited')
    if q['is_gold'] is not False or q['training_export_eligible'] is not False or q['evidence_status'] != 'UNKNOWN':
        raise ContractError('revision status escalation')
    if q['snapshot_version'] != contract['corpus_hash']:
        raise ContractError('revision corpus mismatch')
    originals = {x['question_id']:x for x in lines(CANDIDATES)}
    parent = originals.get(q['parent_question_id'])
    if not parent or parent['payload_digest'] != q['parent_payload_digest']:
        raise ContractError('invalid parent binding')
    if q['question'] != parent['question'] or q['answerability'] != parent['answerability']:
        raise ContractError('unplanned query/answerability change')
    sources = {s['source_id']:s for s in q['sources']}
    if len(sources) != len(q['sources']) or set(sources) != {s['source_id'] for s in q['canonical_evidence']}:
        raise ContractError('source bundle inventory')
    for sid,s in sources.items():
        actual = contract['sources'].get(sid)
        if not actual or s['source_hash'] != actual['source_hash'] or s['text'] != actual['text']:
            raise ContractError('source bundle changed')
    for s in q['canonical_evidence']:
        validate_span(s, contract['sources'])
    units = [contract['evidence'].get(u) for u in q['evidence_unit_ids']]
    if any(u is None for u in units) or [u['span'] for u in units] != q['canonical_evidence']:
        raise ContractError('canonical unit mapping mismatch')
    if not q['required_legal_facets']:
        raise ContractError('empty facets')
    for f in q['required_legal_facets']:
        if not f['facet'].strip() or not f['evidence_spans'] or f['status'] != 'AI_PROPOSED_NEEDS_REVIEW':
            raise ContractError('facet contract')
        for s in f['evidence_spans']:
            validate_span(s, contract['sources'])
            if s not in q['canonical_evidence']:
                raise ContractError('facet outside proposed evidence')
    return True
