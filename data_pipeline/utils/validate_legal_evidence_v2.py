#!/usr/bin/env python3
"""Independent source/AST/span/policy/annotation/coverage verifier, read only."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path: sys.path.insert(0, str(ROOT))
import argparse
from collections import Counter, defaultdict
import json

from data_pipeline.schemas.legal_evidence_v2 import (
    VERSION, NAMES, MODES, PROJECTION_NAMES, TAGS, paths, load_context, load_annotations,
    read_json, read_jsonl, content_sha, fingerprint, evidence_id, digest_artifacts,
    review_is_documented, file_reference, checked_path, baseline_preflight,
)


def source_layout(record, source_lines=None):
    """Independent traversal using original line coordinates, not extractor output."""
    text, rid = record['full_content'], record['source_record_id']
    sha = record['content_fingerprint']
    layout, boundaries = [], []
    def add(kind, a, b, node, parent, role='CONTENT'):
        nid = node['node_id'] if node else None
        eid = evidence_id(rid, kind, a, b, nid, sha)
        layout.append((eid, kind, a, b, nid, parent, role, node))
        return eid
    if record['source_record_snapshot']['record_type'] == 'annex':
        add('SUPPLEMENT', 0, len(text), None, None)
        return layout, boundaries
    root = record['hierarchy']['source_node']
    root_id = add('ARTICLE', 0, len(text), root, None)
    base = record['source_provenance']['source_span']['start_line']
    starts, offset = {}, 0
    if source_lines is None:
        source_lines = [''] * (base - 1) + text.split('\n')
    end_line = record['source_provenance']['source_span']['end_line']
    selected = [(i + 1, value.strip()) for i, value in enumerate(source_lines) if base <= i + 1 <= end_line and value.strip()]
    if '\n'.join(value for _, value in selected) != text: raise ValueError('source_literal_lineage_mismatch')
    for line, value in selected:
        starts[line] = offset; offset += len(value) + 1
    def walk(parent, a, b, parent_id):
        if not parent['children'] and parent['node_type'] != 'ARTICLE': return
        spans = []
        for child in parent['children']:
            reason = None
            if child['parent_id'] != parent['node_id']: raise ValueError('source_parent_mismatch')
            if child['node_type'] not in ('CLAUSE', 'POINT'):
                reason = 'unsupported_AST_child_boundary'
            else:
                literal = child.get('metadata', {}).get('source_content')
                line = child['source_span']['start_line']
                if not literal or line not in starts:
                    reason = 'unavailable_AST_literal_boundary'
                else:
                    label = str(child['number']) + ('.' if child['node_type'] == 'CLAUSE' else ')')
                    left = starts[line]
                    content_start = left + len(label)
                    while content_start < len(text) and text[content_start].isspace(): content_start += 1
                    right = content_start + len(literal)
                    if not (a <= left <= right <= b and text[left:left+len(label)] == label and text[content_start:right] == literal):
                        reason = 'AST_line_literal_or_parent_boundary_mismatch'
                    elif spans and left < spans[-1][1]:
                        reason = 'overlapping_AST_boundaries'
            if reason:
                boundaries.append({'source_record_id': rid, 'reason': reason, 'ast_node_id': child['node_id']})
            else: spans.append((left, right, child))
        cursor = a
        for left, right, child in spans:
            if cursor < left:
                role = 'HEADER' if (parent['node_type'] == 'ARTICLE' and cursor == 0
                                    and text[cursor:left].strip() == text.split('\n',1)[0]) else 'UNNUMBERED_CONTENT'
                if not text[cursor:left].strip(): role = 'WHITESPACE'
                add('UNNUMBERED', cursor, left, None, parent_id, role)
            eid = add(child['node_type'], left, right, child, parent_id)
            walk(child, left, right, eid); cursor = right
        if cursor < b:
            add('UNNUMBERED', cursor, b, None, parent_id,
                'UNNUMBERED_CONTENT' if text[cursor:b].strip() else 'WHITESPACE')
    walk(root, 0, len(text), root_id)
    return layout, boundaries


def check_coverage(result, case, mapping, index, trusted):
    """Recompute quantitative decisions from registered reviews, not engine labels."""
    required = mapping['required_evidence']; answer = case['answer']
    literal = [eid for eid in required if index[eid]['evidence_text'] in answer]
    known = mapping['required_set_status'] == 'VERIFIED' and bool(required)
    review = case.get('answer_review')
    bound = bool(known and review and fingerprint(review) in trusted and review_is_documented(review.get('provenance'))
                 and review.get('answer_sha256') == content_sha(answer) and review.get('question_id') == mapping['question_id']
                 and review.get('annotation_fingerprint') == mapping['annotation_fingerprint'])
    covered = review.get('covered_evidence', []) if bound else []
    missing = review.get('missing_evidence', []) if bound else []
    unresolved = review.get('unresolved_evidence', []) if bound else required
    if bound:
        all_ids = covered + missing + unresolved
        if len(all_ids) != len(set(all_ids)) or set(all_ids) != set(required): return False
    ratio = len(covered) / len(required) if bound and not unresolved else None
    claims = review.get('claims', []) if bound else []
    bad = [c for c in claims if c.get('verdict') != 'SUPPORTED']
    complete = bool(bound and review.get('claim_inventory_complete') and review.get('conclusion_checked'))
    semantic = ratio if complete and not bad else None
    expected = {'case_id': case['case_id'], 'question_id': mapping['question_id'], 'question_types': mapping['question_types'],
                'answer_sha256': content_sha(answer), 'required_evidence': required, 'supported_evidence': covered,
                'missing_evidence': missing, 'unresolved_evidence': unresolved, 'literal_matches': literal,
                'not_quoted_required_evidence': [eid for eid in required if eid not in literal],
                'literal_coverage': len(literal) / len(required) if known else None,
                'reviewed_evidence_coverage': ratio, 'coverage': semantic,
                'semantic_status': 'VERIFIED_FOR_REVIEWED_CASE' if semantic is not None else 'UNKNOWN',
                'source_attribution': 'REVIEWED' if complete else 'UNKNOWN',
                'unsupported_claims': [c for c in bad if c['verdict'] == 'UNSUPPORTED'],
                'conflicting_claims': [c for c in bad if c['verdict'] == 'CONFLICTING'],
                'claim_assessment_status': 'REVIEWED' if complete else 'UNKNOWN',
                'source_references': mapping['source_references'],
                'review_status': 'PASS' if semantic == 1 else ('FAIL' if missing or bad else 'NEEDS_REVIEW'),
                'training_eligible': False}
    for k, value in expected.items():
        if fingerprint(result.get(k)) != fingerprint(value): return False
    if not isinstance(result.get('reasons'), list): return False
    if not bound and 'no_trusted_answer_bound_semantic_review' not in result['reasons']: return False
    if not complete and 'claims_or_conclusion_not_fully_reviewed' not in result['reasons']: return False
    dimensions = result.get('dimensions', {})
    if set(dimensions) != {'article','clause','point','supplement'} | {t.lower() for t in TAGS}: return False
    for name, value in dimensions.items():
        if name in {'article','clause','point','supplement'}:
            selected = [eid for eid in required if index[eid]['evidence_type'].lower() == name]
        else:
            selected = [eid for eid in required if any(t['tag'].lower() == name and t['status'] == 'VERIFIED' for t in index[eid]['evidence_tags'])]
        expected_ratio = sum(eid in covered for eid in selected) / len(selected) if bound and selected and not set(selected) & set(unresolved) else None
        if value.get('required') != selected or value.get('coverage') != expected_ratio: return False
    return True


def validate_evidence(context, bundle, mode, require_report=True, raw_hashes=None):
    errors = []
    def fail(code): errors.append(code)
    required_names = set(NAMES) - (set() if require_report else {'evidence_validation_report.json'})
    if set(bundle) != required_names: return {'success':False,'errors':['artifact_set_mismatch']}
    manifest = bundle['evidence_manifest.json']
    policy = 'APPROVED_SNAPSHOT_IDENTITY_ONLY' if mode == 'approved-only' else 'AUDIT_ONLY_NOT_FOR_TRAINING'
    if (manifest.get('mode') != mode or manifest.get('version') != VERSION or manifest.get('usage_policy') != policy
            or manifest.get('input_references') != context['input_references'] or manifest.get('training_ready') is not False):
        fail('manifest_policy_or_inputs')
    expected_hashes = digest_artifacts({k:v for k,v in bundle.items() if k!='evidence_manifest.json'})
    if manifest.get('artifact_sha256') != expected_hashes: fail('artifact_hash_mismatch')
    if raw_hashes is not None and any(raw_hashes.get(k)!=v for k,v in expected_hashes.items()): fail('raw_artifact_hash_mismatch')
    units = bundle['evidence_units.jsonl']; by_id = {u['evidence_id']:u for u in units}
    if len(by_id) != len(units): fail('duplicate_evidence_id')
    groups = defaultdict(list)
    for u in units: groups[u['source_record_id']].append(u)
    records = context['projections'][mode][PROJECTION_NAMES[mode]]
    if set(groups) != {r['source_record_id'] for r in records}: fail('source_set_mismatch')
    all_ids, issues, source_map, cleaned = [], [], [], {}
    for r in records:
        rid = r['source_record_id']
        p = r['source_provenance']['cleaned_source_file']
        if p not in cleaned: cleaned[p] = checked_path(context['root'],p).read_text(encoding='utf-8').splitlines()
        layout, boundaries = source_layout(r, cleaned[p])
        issues.extend(boundaries)
        if r['review_status'] != 'APPROVED': issues.append({'source_record_id':rid,'reason':'source_NEEDS_REVIEW_not_approved'})
        ids = [row[0] for row in layout]; all_ids.extend(ids)
        if [u['evidence_id'] for u in groups[rid]] != ids: fail('source_evidence_completeness:'+rid)
        source_map.append({'source_record_id':rid,'source_content_sha256':r['content_fingerprint'],'evidence_ids':ids,
                           'extraction_status':'NEEDS_REVIEW' if boundaries else 'VERIFIED'})
        confidence = 'NEEDS_REVIEW' if boundaries or r['review_status']!='APPROVED' else 'VERIFIED'
        for eid,kind,a,b,nid,parent,role,node in layout:
            u=by_id.get(eid)
            if u is None: continue
            cid = nid if kind=='CLAUSE' else (by_id.get(parent,{}).get('clause_id') if parent else None)
            if kind=='POINT': cid=by_id.get(parent,{}).get('ast_node_id')
            pid = nid if kind=='POINT' else (by_id.get(parent,{}).get('point_id') if kind=='UNNUMBERED' else None)
            wanted = {'source_record_id':rid,'catalog_id':r['catalog_id'],'document_number':r['document_number'],
                      'article_number':r['article_number'],'evidence_text':r['full_content'][a:b],
                      'source_content_sha256':content_sha(r['full_content']), 'ast_node_id':nid,
                      'evidence_span':{'start':a,'end':b,'unit':'unicode_codepoint','end_exclusive':True},
                      'evidence_type':kind,'parent_evidence_id':parent,'content_role':role,'clause_id':cid,'point_id':pid,
                      'unavailable_fields':[k for k,v in [('clause_id',cid),('point_id',pid)] if v is None],
                      'review_status':r['review_status'],'projection_mode':mode,'confidence_status':confidence,
                      'eligible_for_approved_consumers':mode=='approved-only' and confidence=='VERIFIED',
                      'verification_scope':'SOURCE_ID_SPAN_HIERARCHY_ONLY','semantic_status':'UNVERIFIED',
                      'current_law_eligible':False,'schema_version':VERSION}
            for k,v in wanted.items():
                if fingerprint(u.get(k))!=fingerprint(v): fail('unit_'+k+':'+eid)
            if set(u)!=set(wanted)|{'evidence_id','hierarchy_path','provenance','evidence_tags'}:fail('unit_schema:'+eid)
            hierarchy = node['context_path'] if node else (by_id.get(parent,{}).get('hierarchy_path') if parent else r['hierarchy']['source_fields']['context_path'])
            if u['hierarchy_path']!=hierarchy: fail('hierarchy_path:'+eid)
            provenance={'source':r['source_provenance'],'source_location':r['source_location'],
                        'source_record_fingerprint':r['source_record_fingerprint'],'tree_reference':r['hierarchy']['tree_reference']}
            if fingerprint(u['provenance'])!=fingerprint(provenance): fail('provenance:'+eid)
    if [u['evidence_id'] for u in units]!=all_ids: fail('evidence_sequence')
    if bundle['source_mapping.json']!={'mode':mode,'records':source_map}: fail('source_mapping')
    gold=context['gold']; annotations=gold['annotations']; questions=gold['questions']
    if len({a['question_id'] for a in annotations})!=len(annotations): fail('duplicate_gold_annotation')
    expected_tags=defaultdict(list)
    for a in annotations:
        if not review_is_documented(a.get('review')): fail('undocumented_gold')
        for tagged in a.get('tags',[]):
            ref=tagged['reference']
            selected=[u for u in units if all(u.get(k)==ref.get(k) for k in ('source_record_id','evidence_type','ast_node_id'))]
            if len(selected)!=1 or selected[0]['source_content_sha256']!=a['source_content_sha256']: fail('tag_binding');continue
            expected_tags[selected[0]['evidence_id']]+=[{'tag':t,'status':'VERIFIED','annotation_id':a['annotation_id'],'review':a['review']} for t in tagged['tags']]
    for u in units:
        verified=[t for t in u['evidence_tags'] if t['status']=='VERIFIED']
        if verified!=expected_tags[u['evidence_id']]: fail('verified_tags:'+u['evidence_id'])
        if any(t.get('tag') not in TAGS or t.get('status') not in ('VERIFIED','CANDIDATE') for t in u['evidence_tags']): fail('tag_contract')
    mappings=bundle['question_evidence_mapping.jsonl']
    if [m['question_id'] for m in mappings]!=[q['question_id'] for q in questions]: fail('question_set')
    for q,m in zip(questions,mappings):
        a=next((a for a in annotations if a['question_id']==q['question_id']),None)
        selected=[];valid=bool(a and review_is_documented(a.get('review')) and a.get('required_set_complete') is True
                               and a.get('question_sha256')==content_sha(q['question']) and a.get('question_types')==q['question_types'])
        if a:
            for ref in a['required_references']:
                matches=[u for u in units if all(u.get(k)==ref.get(k) for k in ('source_record_id','evidence_type','ast_node_id'))]
                if len(matches)!=1 or matches[0]['source_content_sha256']!=a['source_content_sha256'] or not matches[0]['eligible_for_approved_consumers']: valid=False
                else:selected.append(matches[0]['evidence_id'])
            if 'ARTICLE_FULL' in q['question_types']:
                rid=a['required_references'][0]['source_record_id']
                source=next(r for r in records if r['source_record_id']==rid)
                children=source['hierarchy']['source_node']['children']
                # Gold completeness is checked against all direct source clauses, not a selected quote.
                direct=[n['node_id'] for n in children if n['node_type']=='CLAUSE']
                annotated=[ref['ast_node_id'] for ref in a['required_references']]
                if direct and direct!=annotated: fail('gold_full_article_clause_gap')
                if not direct and annotated!=[rid]: fail('gold_unnumbered_article_gap')
                root_unit=next(u for u in units if u['source_record_id']==rid and u['evidence_type']=='ARTICLE')
                extra=[u for u in units if u['parent_evidence_id']==root_unit['evidence_id'] and u['content_role']=='UNNUMBERED_CONTENT']
                if direct and any(u['evidence_id'] not in selected for u in extra):fail('gold_full_article_unnumbered_gap')
        selected=list(dict.fromkeys(selected)) if valid else []
        candidates=[]
        for ref in q['references']:
            candidates += [u['evidence_id'] for u in units if all(u.get(k)==ref.get(k) for k in ('source_record_id','evidence_type','ast_node_id'))]
        candidates=list(dict.fromkeys(candidates))
        expected_status=('VERIFIED' if valid and selected else 'NEEDS_REVIEW') if a else ('CANDIDATE' if candidates else 'UNRESOLVED')
        if (m['required_evidence']!=selected or m['required_set_status']!=('VERIFIED' if valid and selected else 'UNKNOWN')
                or m['annotation_fingerprint']!=(fingerprint(a) if a else None) or m['question']!=q['question']
                or m['question_types']!=q['question_types'] or m['source_references']!=q['references']
                or m['candidate_evidence']!=candidates or m['mapping_status']!=expected_status
                or m['annotation_id']!=(a['annotation_id'] if a else None)): fail('question_annotation_mapping')
        if m['required_set_status']!='VERIFIED': issues.append({'question_id':m['question_id'],'reason':'required_evidence_denominator_unknown'})
    cases=context['cases']; results=bundle['coverage_results.jsonl']; maps={m['question_id']:m for m in mappings}
    if [r['case_id'] for r in results]!=[c['case_id'] for c in cases]: fail('case_set')
    trusted={fingerprint(c['answer_review']) for c in cases if c.get('answer_review')}
    for case,result in zip(cases,results):
        if not check_coverage(result,case,maps[case['question_id']],by_id,trusted): fail('coverage_decision:'+case['case_id'])
        if result['review_status']!='PASS': issues.append({'case_id':case['case_id'],'reason':'answer_requires_review_or_has_verified_omission'})
    queue={'mode':mode,'records':issues,'semantic_coverage':'PARTIAL','current_law_independently_verified':False}
    if bundle['evidence_review_queue.json']!=queue: fail('review_queue')
    if manifest.get('source_records')!=len(records) or manifest.get('evidence_units')!=len(units): fail('manifest_counts')
    report={'success':not errors,'mode':mode,'version':VERSION,'source_records':len(records),'evidence_units':len(units),
            'extraction_boundary_review_items':sum('ast_node_id' in i for i in issues),
            'evidence_integrity_verified':not errors,'semantic_coverage':'PARTIAL',
            'approved_only_policy':'PASS' if not errors else 'FAIL','training_ready':False,'errors':sorted(set(errors))}
    if require_report and bundle['evidence_validation_report.json']!=report:
        report['success']=report['evidence_integrity_verified']=False;report['errors'].append('validation_report_mismatch')
    return report


def read_evidence_bundle(root,mode):
    pp=paths(mode); directory=checked_path(root,str(Path(next(iter(pp.values()))).parent))
    if {p.name for p in directory.iterdir()}!=set(NAMES): raise ValueError('unexpected_mode_files')
    bundle,hashes={},{}
    for name,p in pp.items():
        ref=file_reference(root,p);hashes[name]=ref['sha256']
        bundle[name]=read_jsonl(root,p) if name.endswith('.jsonl') else read_json(root,p)
        if file_reference(root,p)!=ref: raise ValueError('artifact_changed_during_read')
    return bundle,hashes


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=[*MODES,'both'],default='both');args=p.parse_args(argv)
    try:
        c=load_annotations(load_context());reports={}
        for mode in MODES if args.mode=='both' else [args.mode]:
            b,h=read_evidence_bundle(ROOT,mode);reports[mode]=validate_evidence(c,b,mode,raw_hashes=h)
        for ref in c['input_references']:
            if file_reference(ROOT,ref['path'])!=ref:raise ValueError('input_changed_during_validation')
        baseline_preflight(ROOT)
        success=all(r['success'] for r in reports.values());print(json.dumps({'success':success,'modes':reports},ensure_ascii=False,indent=2));return 0 if success else 1
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(json.dumps({'success':False,'error':str(e)},ensure_ascii=False));return 1


if __name__=='__main__':raise SystemExit(main())
