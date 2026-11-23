"""Extract exact AST-bound units and retain every unnumbered source character."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from copy import deepcopy
import re
from data_pipeline.schemas.legal_evidence_v2 import (
    VERSION, PROJECTION_NAMES, content_sha, evidence_id, checked_path,
)

KEYWORDS = {'CONDITION': ('nếu', 'điều kiện'), 'EXCEPTION': ('trừ trường hợp', 'ngoại trừ'),
            'LIMITATION': ('không quá', 'tối đa'), 'RIGHT': ('được',), 'OBLIGATION': ('phải',),
            'PROHIBITION': ('không được',), 'DEADLINE': ('ngày', 'tháng'), 'AMOUNT': ('tiền',),
            'PROCEDURE': ('thủ tục',), 'GENERAL_RULE': ()}


def extract_record(record, mode, source_lines=None):
    text, rid = record['full_content'], record['source_record_id']
    if (content_sha(text) != record['content_fingerprint']
            or text != record['source_record_snapshot']['full_content']
            or record['projection_mode'] != mode):
        raise ValueError('source_fingerprint_or_mode_mismatch:' + rid)
    if mode == 'approved-only' and (record['review_status'] != 'APPROVED'
                                       or not record['eligible_for_approved_consumers']):
        raise ValueError('unapproved_source:' + rid)
    if mode == 'audit-all' and record['eligible_for_approved_consumers']:
        raise ValueError('audit_all_promotion:' + rid)
    units, issues = [], []
    def emit(kind, start, end, node, parent, role='CONTENT'):
        cid = node['node_id'] if node and node['node_type'] == 'CLAUSE' else None
        pid = node['node_id'] if node and node['node_type'] == 'POINT' else None
        if pid:
            cid = next((u['ast_node_id'] for u in reversed(units) if u['evidence_id'] == parent), None)
        if kind == 'UNNUMBERED' and parent:
            ancestor = next(u for u in reversed(units) if u['evidence_id'] == parent)
            cid, pid = ancestor['clause_id'], ancestor['point_id']
        key = node['node_id'] if node else None
        confidence = 'VERIFIED' if record['review_status'] == 'APPROVED' else 'NEEDS_REVIEW'
        unit = {
            'evidence_id': evidence_id(rid, kind, start, end, key, record['content_fingerprint']),
            'source_record_id': rid, 'catalog_id': record['catalog_id'], 'document_number': record['document_number'],
            'article_number': record['article_number'], 'clause_id': cid, 'point_id': pid,
            'unavailable_fields': [k for k, v in (('clause_id', cid), ('point_id', pid)) if v is None],
            'hierarchy_path': deepcopy(node['context_path'] if node else (
                ancestor['hierarchy_path'] if kind == 'UNNUMBERED' and parent else record['hierarchy']['source_fields']['context_path'])),
            'ast_node_id': key, 'parent_evidence_id': parent,
            'source_content_sha256': record['content_fingerprint'], 'evidence_text': text[start:end],
            'evidence_span': {'start': start, 'end': end, 'unit': 'unicode_codepoint', 'end_exclusive': True},
            'evidence_type': kind, 'content_role': role, 'review_status': record['review_status'],
            'projection_mode': mode, 'eligible_for_approved_consumers': mode == 'approved-only' and confidence == 'VERIFIED',
            'provenance': {'source': deepcopy(record['source_provenance']), 'source_location': deepcopy(record['source_location']),
                           'source_record_fingerprint': record['source_record_fingerprint'],
                           'tree_reference': deepcopy(record['hierarchy']['tree_reference'])},
            'confidence_status': confidence, 'verification_scope': 'SOURCE_ID_SPAN_HIERARCHY_ONLY',
            'semantic_status': 'UNVERIFIED', 'current_law_eligible': False,
            'evidence_tags': [{'tag': tag, 'status': 'CANDIDATE', 'basis': 'keyword_only_not_ground_truth'}
                              for tag, words in KEYWORDS.items() if any(w in text[start:end].lower() for w in words)],
            'schema_version': VERSION,
        }
        units.append(unit)
        return unit
    hierarchy = record['hierarchy']
    if record['source_record_snapshot']['record_type'] == 'annex':
        if hierarchy['binding'] != 'DOCUMENT_AND_LITERAL_SOURCE_SPAN':
            raise ValueError('supplement_is_not_article')
        emit('SUPPLEMENT', 0, len(text), None, None)
        return units, issues
    node = hierarchy['source_node']
    if node['node_id'] != rid or node['node_type'] != 'ARTICLE':
        raise ValueError('article_parent_missing')
    root = emit('ARTICLE', 0, len(text), node, None)
    # Source line coordinates provide an independent anchor; substring search alone is insufficient.
    base_line = record['source_provenance']['source_span']['start_line']
    if source_lines is None:
        line_starts = {base_line + i: pos for i, pos in enumerate([0] + [m.end() for m in re.finditer('\n', text)])}
    else:
        end_line = record['source_provenance']['source_span']['end_line']
        physical = [(i + 1, line.strip()) for i, line in enumerate(source_lines) if base_line <= i + 1 <= end_line and line.strip()]
        if '\n'.join(line for _, line in physical) != text:
            raise ValueError('physical_source_lineage_mismatch')
        line_starts, position = {}, 0
        for number, line in physical:
            line_starts[number] = position
            position += len(line) + 1
    def descend(ast, owner):
        if not ast['children'] and owner['evidence_type'] != 'ARTICLE':
            return
        candidates = []
        for child in ast['children']:
            if child['parent_id'] != ast['node_id']:
                raise ValueError('missing_AST_parent')
            if child['node_type'] not in ('CLAUSE', 'POINT'):
                issues.append({'source_record_id': rid, 'reason': 'unsupported_AST_child_boundary', 'ast_node_id': child['node_id']})
                continue
            content = child.get('metadata', {}).get('source_content')
            source_line = child['source_span']['start_line']
            label = str(child['number']) + ('.' if child['node_type'] == 'CLAUSE' else ')')
            if not content or source_line not in line_starts:
                issues.append({'source_record_id': rid, 'reason': 'unavailable_AST_literal_boundary', 'ast_node_id': child['node_id']})
                continue
            start = line_starts[source_line]
            marker = re.match(re.escape(label) + r'\s*', text[start:])
            content_start = start + marker.end() if marker else start
            end = content_start + len(content)
            bounds = owner['evidence_span']
            if (not marker or not text.startswith(content, content_start) or start < bounds['start'] or end > bounds['end']):
                issues.append({'source_record_id': rid, 'reason': 'AST_line_literal_or_parent_boundary_mismatch', 'ast_node_id': child['node_id']})
                continue
            if candidates and start < candidates[-1][1]:
                issues.append({'source_record_id': rid, 'reason': 'overlapping_AST_boundaries', 'ast_node_id': child['node_id']})
                continue
            candidates.append((start, end, child))
        cursor = owner['evidence_span']['start']
        for start, end, child in candidates:
            if cursor < start:
                role = 'HEADER' if (owner['evidence_type'] == 'ARTICLE' and cursor == 0
                                    and text[cursor:start].strip() == text.split('\n', 1)[0]) else 'UNNUMBERED_CONTENT'
                if not text[cursor:start].strip(): role = 'WHITESPACE'
                emit('UNNUMBERED', cursor, start, None, owner['evidence_id'], role)
            unit = emit(child['node_type'], start, end, child, owner['evidence_id'])
            descend(child, unit)
            cursor = end
        if cursor < owner['evidence_span']['end']:
            end = owner['evidence_span']['end']
            # An unnumbered article has no AST children: retain its complete literal content as one unit.
            role = 'UNNUMBERED_CONTENT' if text[cursor:end].strip() else 'WHITESPACE'
            emit('UNNUMBERED', cursor, end, None, owner['evidence_id'], role)
    descend(node, root)
    # Every byte survives at least in ARTICLE; unresolved child structure is explicitly reviewed.
    if issues:
        for unit in units:
            unit['confidence_status'] = 'NEEDS_REVIEW'
            unit['eligible_for_approved_consumers'] = False
    return units, issues


def extract_all(context, mode):
    units, queue, mapping = [], [], []
    cleaned = {}
    for record in context['projections'][mode][PROJECTION_NAMES[mode]]:
        p = record['source_provenance']['cleaned_source_file']
        if p not in cleaned:
            cleaned[p] = checked_path(context['root'], p).read_text(encoding='utf-8').splitlines()
        extracted, issues = extract_record(record, mode, cleaned[p])
        units.extend(extracted); queue.extend(issues)
        mapping.append({'source_record_id': record['source_record_id'], 'source_content_sha256': record['content_fingerprint'],
                        'evidence_ids': [u['evidence_id'] for u in extracted], 'extraction_status': 'NEEDS_REVIEW' if issues else 'VERIFIED'})
        if record['review_status'] != 'APPROVED':
            queue.append({'source_record_id': record['source_record_id'], 'reason': 'source_NEEDS_REVIEW_not_approved'})
    return units, queue, mapping
