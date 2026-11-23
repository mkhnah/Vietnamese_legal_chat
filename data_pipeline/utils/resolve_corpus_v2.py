#!/usr/bin/env python3
"""Opt-in stable-ID resolver. No name-based joins and no output writes."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import argparse
from copy import deepcopy
import json
import re

from data_pipeline.schemas.corpus_projection_v2 import (
    content_sha, fingerprint, load_inputs, source_fields,
)


class ResolutionError(ValueError):
    pass


def resolve_records(context):
    documents, numbers, ownership = {}, {}, {}
    for document in context['metadata']['documents']:
        cid, number = document['catalog_id'], document['document_number']
        if cid in documents or number in numbers:
            raise ResolutionError('metadata_not_unique')
        documents[cid], numbers[number] = document, document
        for rid in document['corpus_scope']['source_record_ids']:
            if rid in ownership:
                raise ResolutionError('source_mapping_not_unique:' + rid)
            ownership[rid] = cid
    mapped = set()
    for link in context['metadata_mapping']['mappings']:
        cid = link['catalog_id_v1']
        if (cid in mapped or cid not in documents or link['catalog_id_v2'] != cid
                or link['document_number_v1'] != documents[cid]['document_number']
                or link['document_number_v2'] != documents[cid]['document_number']
                or link['source_record_ids'] != documents[cid]['corpus_scope']['source_record_ids']):
            raise ResolutionError('conflicting_metadata_mapping')
        mapped.add(cid)
    if mapped != set(documents):
        raise ResolutionError('incomplete_metadata_mapping')
    index = {}
    for cid, entry in context['trees'].items():
        tree = entry['tree']
        if cid not in documents or tree['node_id'] != 'DOC::' + cid or tree['node_type'] != 'DOCUMENT':
            raise ResolutionError('document_hierarchy_identity')
        def visit(node, ancestors):
            nid = node['node_id']
            if nid in index:
                raise ResolutionError('duplicate_ast_node_id:' + nid)
            if node.get('parent_id') != (ancestors[-1]['node_id'] if ancestors else None):
                raise ResolutionError('parent_hierarchy_mismatch:' + nid)
            index[nid] = (cid, node, ancestors, entry['reference'])
            for child in node.get('children', []):
                visit(child, ancestors + [node])
        visit(tree, [])
    result, seen = [], set()
    for record in context['records']:
        rid = record['record_id']
        if rid in seen:
            raise ResolutionError('duplicate_source_id:' + rid)
        seen.add(rid)
        document = numbers.get(record['law_id'])
        if document is None:
            raise ResolutionError('metadata_missing:' + rid)
        cid = document['catalog_id']
        if ownership.get(rid) != cid or not record['document_component_id'].startswith(cid + '::'):
            raise ResolutionError('source_identity_mapping_conflict:' + rid)
        if content_sha(record['full_content']) != record['source_content_sha256']:
            raise ResolutionError('content_fingerprint_mismatch:' + rid)
        locations = context['locations'].get(rid, [])
        if len(locations) != 1:
            raise ResolutionError('source_location_not_unique:' + rid)
        if any(k not in record for k in ('part', 'chapter', 'section', 'clauses', 'context_path', 'is_annex', 'annex_title')):
            raise ResolutionError('parent_hierarchy_fields_missing:' + rid)
        if record['record_type'] == 'article':
            if rid not in index or index[rid][0] != cid:
                raise ResolutionError('article_parent_hierarchy_missing:' + rid)
            _, node, ancestors, tree_ref = index[rid]
            if (node['node_type'] != 'ARTICLE' or str(record['article_number']) != node['number']
                    or node.get('metadata', {}).get('source_content') != record['full_content']
                    or node['context_path'] != record['context_path']
                    or node['metadata']['content_source_span'] != record['source_span']):
                raise ResolutionError('article_hierarchy_or_content_mismatch:' + rid)
            for key, kind in (('part', 'PART'), ('chapter', 'CHAPTER'), ('section', 'SECTION')):
                matches = [n['full_title'] for n in ancestors if n['node_type'] == kind]
                if record[key] != (matches[-1] if matches else None):
                    raise ResolutionError('parent_hierarchy_mismatch:' + rid)
            ast_clauses = [n for n in node['children'] if n['node_type'] == 'CLAUSE']
            if [str(c['clause_number']) for c in record['clauses']] != [n['number'] for n in ast_clauses]:
                raise ResolutionError('clause_hierarchy_mismatch:' + rid)
            for clause in record['clauses']:
                if not re.search(r'(?m)^' + re.escape(str(clause['clause_number'])) + r'\.\s*' + re.escape(clause['content']), record['full_content']):
                    raise ResolutionError('clause_content_mismatch:' + rid)
                for point in clause['points']:
                    if not re.search(r'(?m)^' + re.escape(point['point_number']) + r'\)\s*' + re.escape(point['content']), clause['content']):
                        raise ResolutionError('point_content_mismatch:' + rid)
            hierarchy = {'binding': 'EXACT_AST_ARTICLE_ID', 'source_fields': source_fields(record),
                         'tree_reference': deepcopy(tree_ref),
                         'ancestor_nodes': [{k: deepcopy(v) for k, v in n.items() if k != 'children'} for n in ancestors],
                         'source_node': deepcopy(node)}
        elif record['record_type'] == 'annex':
            root = context['trees'][cid]['tree']
            if (not record['is_annex'] or not record.get('annex_title')
                    or record['context_path'][-1] != record['annex_title']
                    or rid != cid + '::SUPPLEMENT::' + str(record['source_span']['start_line'])
                    or record['part'] is not None or record['chapter'] is not None or record['section'] is not None):
                raise ResolutionError('supplement_parent_hierarchy_mismatch:' + rid)
            hierarchy = {'binding': 'DOCUMENT_AND_LITERAL_SOURCE_SPAN', 'source_fields': source_fields(record),
                         'tree_reference': deepcopy(context['trees'][cid]['reference']),
                         'document_node': {k: deepcopy(v) for k, v in root.items() if k != 'children'},
                         'supplement_anchor': {'document_node_id': root['node_id'], 'source_span': deepcopy(record['source_span']),
                                               'source_file': record['cleaned_source_file'], 'annex_title': record['annex_title']}}
        else:
            raise ResolutionError('unsupported_source_record_type:' + rid)
        result.append({'record': record, 'metadata': document, 'source_location': deepcopy(locations[0]),
                       'hierarchy': hierarchy, 'source_record_fingerprint': fingerprint(record)})
    if seen != set(ownership):
        raise ResolutionError('missing_or_unexpected_source_records')
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=ROOT)
    args = parser.parse_args(argv)
    try:
        context = load_inputs(args.repo_root)
        resolved = resolve_records(context)
        print(json.dumps({'success': True, 'source_records': len(context['records']), 'resolved': len(resolved),
                          'approved': sum(r['metadata']['review_status'] == 'APPROVED' for r in resolved),
                          'needs_review': sum(r['metadata']['review_status'] == 'NEEDS_REVIEW' for r in resolved)}))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'success': False, 'error': str(exc)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
