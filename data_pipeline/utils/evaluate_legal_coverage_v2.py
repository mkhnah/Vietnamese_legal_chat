"""Coverage with unknown denominators and semantics kept explicitly unknown."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from data_pipeline.schemas.legal_evidence_v2 import TAGS, content_sha, fingerprint, review_is_documented


def evaluate_coverage(case, mapping, units, trusted_reviews=()):
    index = {u['evidence_id']: u for u in units}
    if len(index) != len(units):
        raise ValueError('duplicate_evidence_id')
    required = mapping['required_evidence']
    if any(eid not in index for eid in required):
        raise ValueError('required_evidence_not_found')
    answer = case['answer']
    literal = [eid for eid in required if index[eid]['evidence_text'] in answer]
    covered, missing, unresolved = [], [], list(required)
    known = mapping['required_set_status'] == 'VERIFIED' and bool(required)
    if known and any(index[eid]['confidence_status'] != 'VERIFIED'
                     or not index[eid]['eligible_for_approved_consumers']
                     or index[eid]['projection_mode'] != 'approved-only' for eid in required):
        raise ValueError('unapproved_required_evidence')
    review = case.get('answer_review')
    trusted = isinstance(review, dict) and fingerprint(review) in {fingerprint(r) for r in trusted_reviews}
    reviewed = (known and trusted and review_is_documented(review.get('provenance'))
                and review.get('answer_sha256') == content_sha(answer)
                and review.get('question_id') == mapping['question_id']
                and review.get('annotation_fingerprint') == mapping['annotation_fingerprint']) if review else False
    if reviewed:
        covered, missing = review.get('covered_evidence', []), review.get('missing_evidence', [])
        unresolved = review.get('unresolved_evidence', [])
        sets = [set(covered), set(missing), set(unresolved)]
        if (set.union(*sets) != set(required) or any(sets[i] & sets[j] for i in range(3) for j in range(i))
                or any(len(x) != len(set(x)) for x in (covered, missing, unresolved))):
            raise ValueError('invalid_review_evidence_partition')
    evidence_ratio = len(covered) / len(required) if reviewed and not unresolved else None
    claims = review.get('claims', []) if reviewed else []
    for claim in claims:
        if claim.get('verdict') not in ('SUPPORTED', 'UNSUPPORTED', 'CONFLICTING'):
            raise ValueError('invalid_claim_verdict')
        if not claim.get('reason') or any(eid not in index for eid in claim.get('evidence_ids', [])):
            raise ValueError('invalid_claim_references')
    claim_review_complete = bool(reviewed and review.get('claim_inventory_complete') and review.get('conclusion_checked'))
    bad = [c for c in claims if c['verdict'] != 'SUPPORTED']
    # Even 100% quoted requirements do not establish that other claims or the conclusion are correct.
    semantic = evidence_ratio if claim_review_complete and not bad else None
    reasons = list(mapping['reasons'])
    if not reviewed: reasons.append('no_trusted_answer_bound_semantic_review')
    if not claim_review_complete: reasons.append('claims_or_conclusion_not_fully_reviewed')
    if missing: reasons.append('verified_required_evidence_missing')
    if bad: reasons.append('unsupported_or_conflicting_claims')
    dimensions = {}
    for name, kind in (('article', 'ARTICLE'), ('clause', 'CLAUSE'), ('point', 'POINT'), ('supplement', 'SUPPLEMENT')):
        selected = [eid for eid in required if index[eid]['evidence_type'] == kind]
        dimensions[name] = {'required': selected, 'coverage': sum(eid in covered for eid in selected) / len(selected)
                            if reviewed and selected and not set(selected) & set(unresolved) else None}
    for tag in sorted(TAGS):
        selected = [eid for eid in required if any(t['tag'] == tag and t['status'] == 'VERIFIED' for t in index[eid]['evidence_tags'])]
        dimensions[tag.lower()] = {'required': selected, 'coverage': sum(eid in covered for eid in selected) / len(selected)
                                  if reviewed and selected and not set(selected) & set(unresolved) else None,
                                  'scope': 'whole_annotated_evidence_units_not_individual_propositions'}
    return {'case_id': case['case_id'], 'question_id': mapping['question_id'], 'question_types': mapping['question_types'],
            'answer_sha256': content_sha(answer), 'required_evidence': required,
            'supported_evidence': covered, 'missing_evidence': missing, 'unresolved_evidence': unresolved,
            'literal_matches': literal, 'not_quoted_required_evidence': [eid for eid in required if eid not in literal],
            'literal_coverage': len(literal) / len(required) if known else None,
            'reviewed_evidence_coverage': evidence_ratio, 'coverage': semantic,
            'semantic_status': 'VERIFIED_FOR_REVIEWED_CASE' if semantic is not None else 'UNKNOWN',
            'dimensions': dimensions, 'source_attribution': 'REVIEWED' if claim_review_complete else 'UNKNOWN',
            'unsupported_claims': [c for c in bad if c['verdict'] == 'UNSUPPORTED'],
            'conflicting_claims': [c for c in bad if c['verdict'] == 'CONFLICTING'],
            'claim_assessment_status': 'REVIEWED' if claim_review_complete else 'UNKNOWN',
            'source_references': mapping['source_references'], 'reasons': reasons,
            'review_status': 'PASS' if semantic == 1 else ('FAIL' if missing or bad else 'NEEDS_REVIEW'),
            'training_eligible': False}
