"""Explicit references and documented snapshot annotations; no heuristic gold."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from copy import deepcopy
from data_pipeline.schemas.legal_evidence_v2 import SCOPES, TAGS, content_sha, fingerprint, review_is_documented


def select_ref(units, ref):
    return [u for u in units if u['source_record_id'] == ref.get('source_record_id')
            and u['evidence_type'] == ref.get('evidence_type') and u['ast_node_id'] == ref.get('ast_node_id')]


def annotate_tags(units, gold):
    for annotation in gold['annotations']:
        if not review_is_documented(annotation.get('review')):
            raise ValueError('undocumented_gold_review')
        for tagged in annotation.get('tags', []):
            selected = select_ref(units, tagged['reference'])
            if len(selected) != 1 or selected[0]['source_content_sha256'] != annotation['source_content_sha256']:
                raise ValueError('tag_source_binding_failed')
            if not set(tagged['tags']) <= TAGS:
                raise ValueError('unknown_evidence_tag')
            selected[0]['evidence_tags'] += [{'tag': tag, 'status': 'VERIFIED', 'annotation_id': annotation['annotation_id'],
                                             'review': deepcopy(annotation['review'])} for tag in tagged['tags']]


def map_question(question, units, gold):
    types = question.get('question_types', [])
    if not types or not set(types) <= SCOPES:
        raise ValueError('invalid_question_scope')
    candidates = []
    for ref in question.get('references', []):
        candidates.extend(u['evidence_id'] for u in select_ref(units, ref))
    candidates = list(dict.fromkeys(candidates))
    annotations = [a for a in gold['annotations'] if a['question_id'] == question['question_id']]
    required, reasons, annotation = [], [], None
    status = 'CANDIDATE' if candidates else 'UNRESOLVED'
    if len(annotations) == 1:
        annotation = annotations[0]
        valid = (annotation.get('question_sha256') == content_sha(question['question'])
                 and annotation.get('question_types') == types and annotation.get('required_set_complete') is True
                 and review_is_documented(annotation.get('review')))
        for ref in annotation['required_references']:
            selected = select_ref(units, ref)
            if (len(selected) != 1 or selected[0]['source_content_sha256'] != annotation['source_content_sha256']
                    or selected[0]['confidence_status'] != 'VERIFIED' or not selected[0]['eligible_for_approved_consumers']):
                valid = False
            else:
                required.append(selected[0]['evidence_id'])
        required = list(dict.fromkeys(required))
        if valid and required:
            status = 'VERIFIED'
        else:
            status = 'NEEDS_REVIEW'; reasons.append('annotation_binding_or_eligibility_unverified'); required = []
    elif annotations:
        status = 'NEEDS_REVIEW'; reasons.append('non_unique_annotation')
    else:
        reasons.append('no_verified_complete_required_evidence_annotation')
    if status != 'VERIFIED':
        reasons.append('required_evidence_denominator_unknown')
    return {'question_id': question['question_id'], 'question': question['question'], 'question_types': types,
            'mapping_status': status, 'required_set_status': 'VERIFIED' if status == 'VERIFIED' else 'UNKNOWN',
            'required_evidence': required, 'candidate_evidence': candidates,
            'annotation_id': annotation['annotation_id'] if annotation else None,
            'annotation_fingerprint': fingerprint(annotation) if annotation else None,
            'source_references': deepcopy(question.get('references', [])), 'reasons': reasons,
            'review_status': 'VERIFIED_SNAPSHOT_REQUIREMENTS' if status == 'VERIFIED' else 'NEEDS_REVIEW'}
