"""Source verification is not approval. Only externally trusted signed actions approve."""
from __future__ import annotations
import sys
sys.dont_write_bytecode=True
from copy import deepcopy
from datetime import datetime
import subprocess
from data_pipeline.schemas.gold_annotation_v2 import approval_digest, fingerprint, file_reference, checked_path, read_json


class ReviewAuthority:
    """Read-only receipt verification. No key generation, signing or identity enrollment.

    The registry SHA must be supplied out of band by the human operator. A registry
    embedded in candidate artifacts cannot grant itself reviewer authority.
    Signatures prove the enrolled key acted; legal competence remains an enrollment decision.
    """
    def __init__(self):
        self.root=None;self.reviewers={}

    @classmethod
    def from_pinned_registry(cls,root,path,trusted_sha256):
        authority=cls()
        if not trusted_sha256 or file_reference(root,path)['sha256']!=trusted_sha256:raise ValueError('untrusted_reviewer_registry')
        registry=read_json(root,path);people=registry['reviewers']
        if len({p['reviewer_id'] for p in people})!=len(people):raise ValueError('duplicate_reviewer')
        for p in people:
            if (not isinstance(p.get('reviewer_id'),str) or not p['reviewer_id']
                    or not isinstance(p.get('roles'),list) or not p['roles']
                    or not set(p['roles'])<={'REVIEWER','EXPERT','ADJUDICATOR'}
                    or not isinstance(p.get('source_record_ids'),list) or not p['source_record_ids']
                    or not isinstance(p.get('question_types'),list) or not p['question_types']):
                raise ValueError('malformed_reviewer_authority')
            if p.get('identity_verification_status')!='VERIFIED_OUT_OF_BAND' or p.get('active') is not True:raise ValueError('unverified_reviewer_identity')
            for key in ('public_key','identity_evidence'):
                if file_reference(root,p[key]['path'])!=p[key]:raise ValueError('reviewer_evidence_hash')
            if 'EXPERT' in p['roles']:
                if file_reference(root,p['expertise_evidence']['path'])!=p['expertise_evidence']:raise ValueError('expert_credentials_hash')
        authority.root=root;authority.reviewers={p['reviewer_id']:p for p in people};return authority

    def verify(self,receipt,kind,digest,decision,scope):
        try:
            actor=self.reviewers[receipt['reviewer_id']]
            if self.root is None:return None
            for key in ('event','signature'):
                if file_reference(self.root,receipt[key]['path'])!=receipt[key]:return None
            event=read_json(self.root,receipt['event']['path'])
            wanted_role='EXPERT' if decision=='EXPERT_APPROVED' else ('ADJUDICATOR' if kind=='ADJUDICATION' else 'REVIEWER')
            if wanted_role not in actor['roles']:return None
            if (event.get('reviewer_id')!=actor['reviewer_id'] or event.get('kind')!=kind
                    or event.get('target_digest')!=digest or event.get('decision')!=decision
                    or event.get('scope')!=scope or event.get('explicit_human_action') is not True):return None
            if not event.get('rationale'):return None
            timestamp=datetime.fromisoformat(event['timestamp'])
            if timestamp.tzinfo is None:return None
            if not set(scope['source_record_ids'])<=set(actor['source_record_ids']):return None
            if not set(scope['question_types'])<=set(actor['question_types']):return None
            for key in ('public_key','identity_evidence'):
                if file_reference(self.root,actor[key]['path'])!=actor[key]:return None
            if decision=='EXPERT_APPROVED' and file_reference(self.root,actor['expertise_evidence']['path'])!=actor['expertise_evidence']:return None
            args=['openssl','dgst','-sha256','-verify',str(checked_path(self.root,actor['public_key']['path'])),
                  '-signature',str(checked_path(self.root,receipt['signature']['path'])),str(checked_path(self.root,receipt['event']['path']))]
            result=subprocess.run(args,capture_output=True,timeout=10,check=False)
            for ref in [receipt['event'],receipt['signature'],actor['public_key'],actor['identity_evidence']]:
                if file_reference(self.root,ref['path'])!=ref:return None
            return event if result.returncode==0 else None
        except (KeyError,TypeError,ValueError,OSError,subprocess.SubprocessError):return None


def scope_of(annotation):
    return {'question_id':annotation['question_id'],'question_hash':annotation['question_hash'],
            'question_types':annotation['question_types'],'source_record_ids':annotation['source_record_ids'],
            'annotation_version':annotation['annotation_version']}


def authenticated_state(subject,kind,scope,source_valid,authority=None):
    authority=authority or ReviewAuthority()
    state='SOURCE_CHECKED' if source_valid else 'NEEDS_REVIEW'
    provenance=subject.get('reviewer_provenance',subject.get('provenance',{}))
    receipts=provenance.get('approval_receipts',[]);previous=None;sequence=0;reviewers=[];last_time=None
    for receipt in receipts:
        decision=receipt.get('decision')
        if decision not in ('HUMAN_REVIEWED','EXPERT_APPROVED','REJECTED'):return 'NEEDS_REVIEW'
        event=authority.verify(receipt,kind,approval_digest(subject),decision,scope)
        if (not event or event.get('previous_event_sha256')!=previous or type(event.get('sequence')) is not int or event.get('sequence')!=sequence+1
                or event.get('target_id')!=subject.get('proposition_id' if kind=='PROPOSITION' else 'annotation_id')):return 'NEEDS_REVIEW'
        when=datetime.fromisoformat(event['timestamp'])
        if last_time is not None and when<last_time:return 'NEEDS_REVIEW'
        if decision=='HUMAN_REVIEWED' and state!='SOURCE_CHECKED':return 'NEEDS_REVIEW'
        if decision=='EXPERT_APPROVED' and (state!='HUMAN_REVIEWED' or event['reviewer_id'] in reviewers):return 'NEEDS_REVIEW'
        if not source_valid:return 'NEEDS_REVIEW'
        state=decision;previous=receipt['event']['sha256'];sequence+=1;reviewers.append(event['reviewer_id']);last_time=when
    return state


def source_check_proposal(subject,errors):
    result=deepcopy(subject)
    result['review_status']='NEEDS_REVIEW' if errors else 'SOURCE_CHECKED'
    # No human/expert status is inferred from tests or source checking.
    return result


def disagreements(annotations):
    groups={};conflicts=[]
    for a in annotations:groups.setdefault(a['question_hash'],[]).append(a)
    for qhash,group in sorted(groups.items()):
        signatures={fingerprint({k:a[k] for k in ('question_types','source_fingerprints','required_evidence_ids','required_propositions','proposition_fingerprints','dependency_relations','scope_definition','conclusion_requirements')}) for a in group}
        if len(signatures)>1:
            conflicts.append({'question_hash':qhash,'annotation_ids':[a['annotation_id'] for a in group],
                              'annotation_digests':[approval_digest(a) for a in group],
                              'status':'NEEDS_REVIEW','action':'INDEPENDENT_ADJUDICATION_REQUIRED'})
    return conflicts


def frozen_annotation_version(annotation,propositions,authority,source_valid,competing_annotations):
    """Freeze one authenticated annotation's identity, never a dataset/training release."""
    if disagreements(competing_annotations):raise ValueError('ADJUDICATION_REQUIRED')
    scope=scope_of(annotation)
    if authenticated_state(annotation,'ANNOTATION',scope,source_valid,authority) not in ('HUMAN_REVIEWED','EXPERT_APPROVED'):
        raise ValueError('HUMAN_APPROVAL_REQUIRED')
    definition=annotation['scope_definition']
    if not definition['denominator_complete'] or not definition['required_set_verified_by_human'] or definition['unresolved_dependencies']:
        raise ValueError('VERIFIED_DENOMINATOR_REQUIRED')
    by_id={p['proposition_id']:p for p in propositions}
    if not annotation['required_propositions']:raise ValueError('PROPOSITIONS_REQUIRED')
    for pid in annotation['required_propositions']:
        p=by_id.get(pid)
        if (not p or annotation['proposition_fingerprints'].get(pid)!=approval_digest(p)
                or authenticated_state(p,'PROPOSITION',scope,source_valid,authority) not in ('HUMAN_REVIEWED','EXPERT_APPROVED')):
            raise ValueError('PROPOSITION_APPROVAL_REQUIRED')
    return {'annotation_id':annotation['annotation_id'],'annotation_version':annotation['annotation_version'],
            'frozen_payload_digest':approval_digest(annotation),'approval_receipt_fingerprints':[fingerprint(r) for r in annotation['reviewer_provenance']['approval_receipts']],
            'scope':'ONE_ANNOTATION_ONLY_NOT_A_GOLD_DATA_OR_TRAINING_RELEASE'}
