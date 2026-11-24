"""Safe claim and conclusion review; AI suggestions cannot grant semantic PASS."""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from data_pipeline.schemas.gold_annotation_v2 import APPROVED,VERDICTS,approval_digest,fingerprint
from data_pipeline.utils.gold_review_workflow_v2 import ReviewAuthority,authenticated_state,scope_of


def review_claim(claim,annotation,source_valid,authority=None):
    authority=authority or ReviewAuthority();scope=scope_of(annotation)
    approved=authenticated_state(annotation,'ANNOTATION',scope,source_valid,authority) in APPROVED
    verdict='UNKNOWN';reason='No authenticated human approval for scope and this claim.'
    if approved:
        decisions=[]
        for receipt in claim['provenance']['approval_receipts']:
            decision=receipt.get('decision')
            if decision not in VERDICTS:continue
            if decision in ('SUPPORTED','CONTRADICTED') and (not claim['evidence_ids'] or not claim['proposition_ids']):continue
            event=authority.verify(receipt,'CLAIM',approval_digest(claim),decision,scope)
            if (event and event.get('annotation_digest')==approval_digest(annotation)
                    and event.get('target_id')==claim['claim_id']):decisions.append(decision)
        if len(set(decisions))==1 and decisions:verdict=decisions[0];reason='Authenticated claim decision bound to exact answer, source and approved scope.'
        elif decisions:reason='Reviewer disagreement; adjudication required.'
    return {'claim_id':claim['claim_id'],'classification':verdict,'reason':reason,'review_status':'HUMAN_REVIEWED' if verdict!='UNKNOWN' else 'NEEDS_REVIEW'}


CONCLUSION_FACETS=('answers_question','obligations_complete','exceptions_preserved','subjects_preserved',
                   'within_source','no_unverified_current_law_assertion')


def review_conclusion(candidate,annotation,claims,propositions,source_valid,authority=None):
    authority=authority or ReviewAuthority();scope=scope_of(annotation)
    state=authenticated_state(annotation,'ANNOTATION',scope,source_valid,authority)
    props={p['proposition_id']:p for p in propositions}
    claim_decisions=[review_claim(claim,annotation,source_valid,authority) for claim in claims]
    eligible=(state in APPROVED and annotation['scope_definition']['denominator_complete']
              and annotation['scope_definition']['required_set_verified_by_human']
              and not annotation['scope_definition']['unresolved_dependencies'] and bool(annotation['required_propositions']))
    for pid in annotation['required_propositions']:
        p=props.get(pid)
        if not p or authenticated_state(p,'PROPOSITION',scope,source_valid,authority) not in APPROVED:eligible=False
    decision='UNKNOWN';facets={key:'UNKNOWN' for key in CONCLUSION_FACETS}
    if eligible:
        reviews=[]
        for receipt in candidate['approval_receipts']:
            event=authority.verify(receipt,'CONCLUSION',approval_digest(candidate),'APPROVED',scope)
            if (event and event.get('target_id')==candidate['conclusion_id']
                    and event.get('annotation_digest')==approval_digest(annotation)):
                reviews.append(event)
        if len(reviews)==1:
            event=reviews[0]
            facets=event.get('facets',{})
            complete=(event.get('claim_inventory_complete') is True and event.get('required_propositions_covered')==annotation['required_propositions']
                      and set(facets)==set(CONCLUSION_FACETS) and all(v=='SATISFIED' for v in facets.values())
                      and set(candidate['claim_ids'])=={c['claim_id'] for c in claims}
                      and bool(claim_decisions) and all(c['classification']=='SUPPORTED' for c in claim_decisions))
            if complete:decision='PASS'
            else:decision='NEEDS_REVIEW'
    return {'classification':decision,'facets':facets,'semantic_coverage':1.0 if decision=='PASS' else None,
            'review_status':'HUMAN_REVIEWED' if decision=='PASS' else 'NEEDS_REVIEW','training_eligible':False}
