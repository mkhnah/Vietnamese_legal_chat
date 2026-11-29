"""Prepared development freeze, callable only after actual revision review AND integrity PASS.

No scored experiments are implemented or triggered by this module. No approval inherited.
"""
import argparse
import copy
import datetime
import re
from collections import Counter
from .common import *
from .guard import require_integrity
from data_pipeline.experimental.task631b.review_import import CHECKS, FIELDS, DECISIONS


def validate_review(value, revisions):
    keys={'version','dataset_digest','authenticated_approval','is_gold','training_export_eligible','records'}
    if not isinstance(value,dict) or set(value)!=keys or value['version']!='task632-revision-review-1' or value['dataset_digest']!=digest(revisions):
        raise ContractError('revision review envelope/digest')
    if any(value[k] is not False for k in ('authenticated_approval','is_gold','training_export_eligible')):
        raise ContractError('review approval escalation')
    if not isinstance(value['records'],list) or len(value['records'])!=len(revisions):
        raise ContractError('revision review inventory')
    lookup={q['question_id']:q for q in revisions};seen=set()
    for r in value['records']:
        if not isinstance(r,dict) or set(r)!=set(FIELDS)|{'question_id','payload_digest','checks','saved'}:
            raise ContractError('revision record schema')
        q=lookup.get(r['question_id'])
        if not q or r['question_id'] in seen or r['payload_digest']!=q['payload_digest']:
            raise ContractError('revision ID/digest/duplicate')
        seen.add(r['question_id'])
        if type(r['saved']) is not bool or any(r[k] is not None and not isinstance(r[k],str) for k in FIELDS):
            raise ContractError('human field type')
        if not isinstance(r['checks'],dict) or set(r['checks'])!=set(CHECKS) or any(x not in (None,'OK','ISSUE','NOT_APPLICABLE') for x in r['checks'].values()):
            raise ContractError('checklist schema')
        if not r['saved']:continue
        if any(not isinstance(r[k],str) or not r[k].strip() for k in FIELDS if k!='correction_proposal'):
            raise ContractError('missing actual review provenance')
        if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-](?:0\d|1[0-4]):[0-5]\d)',r['review_timestamp']):
            raise ContractError('timezone required')
        try:datetime.datetime.fromisoformat(r['review_timestamp'].replace('Z','+00:00'))
        except ValueError as e:raise ContractError('invalid review timestamp') from e
        if r['decision'] not in DECISIONS or any(x is None for x in r['checks'].values()):
            raise ContractError('incomplete decision/checks')
        if r['decision']=='ACCEPT_AS_DEVELOPMENT' and 'ISSUE' in r['checks'].values():
            raise ContractError('accept unresolved issue')
        if r['decision']=='NEEDS_CORRECTION' and not (r['correction_proposal'] or '').strip():
            raise ContractError('missing correction text')
    if not any(r['saved'] for r in value['records']):
        raise ContractError('no actual revision review decisions; drafts only')
    return copy.deepcopy(value['records'])


def eligibility(q,r):
    # Clarification and abstention rationales do not establish an answer-evidence denominator.
    eligible=(q['answerability']=='ANSWERABLE' and all(r['checks'][k]=='OK' for k in
              ('Đúng nguồn và phạm vi snapshot','Đúng chủ thể và điều kiện','Giữ ngoại lệ và phần dẫn nhập','Evidence/facets đủ cho câu hỏi','Answerability phù hợp')))
    return {'retrieval_metrics':eligible,'canonical_evidence_metrics':eligible,'facet_coverage':eligible,
            'scope':'reviewed development snapshot support only' if eligible else 'UNKNOWN_OR_NOT_APPLICABLE',
            'reason':None if eligible else 'clarification/abstention rationale or insufficient positive annotation checklist',
            'independent_test':False,'training_export_eligible':False}


def assemble_inventory(originals, original_report, revisions, revision_records):
    lookup={q['question_id']:q for q in originals+revisions}
    records=original_report['records']+revision_records
    accepted=[];quarantine=[]
    for r in records:
        q=lookup[r['question_id']]
        item={'question_id':q['question_id'],'payload_digest':q['payload_digest'],
              'review_record_digest':digest(r),'reviewer_provenance':copy.deepcopy(r),
              'metric_eligibility':eligibility(q,r),'source_evidence_bindings':q['canonical_evidence'],
              'required_legal_facets':q['required_legal_facets'], 'answerability':q['answerability'],
              'question_type':q['question_type'],'source_families':q.get('source_families',[q['source_family']]),
              'remaining_limitations':[q['limitations'],r['limitations']]}
        if r['saved'] and r['decision']=='ACCEPT_AS_DEVELOPMENT':accepted.append(item)
        else:quarantine.append({'question_id':q['question_id'],'payload_digest':q['payload_digest'],'status':r['decision'] if r['saved'] else 'PENDING_HUMAN_REVIEW'})
    if not accepted:raise ContractError('no accepted development inventory')
    return {'version':'task632-reviewed-development-1','accepted':accepted,'quarantine':quarantine,
            'accepted_count':len(accepted),'answerability_distribution':dict(Counter(x['answerability'] for x in accepted)),
            'question_type_distribution':dict(Counter(x['question_type'] for x in accepted)),
            'source_family_groups':{f:[x['question_id'] for x in accepted if f in x['source_families']] for f in sorted({f for x in accepted for f in x['source_families']})},
            'reviewer_authentication':'NOT_AUTHENTICATED_SELF_DECLARED','independent_test_gold':False,
            'training_export_eligible':False,'evidence_status_policy':'eligibility comes from positive actual checklist for exact payload; no global KNOWN mutation',
            'remaining_limitations':['Small development sample; document-family dependence.','No current-law or independent expert certification.']}


def freeze(review_path, expected):
    revisions=lines(DATA/'revisions/candidates.jsonl');c=load_contract()
    for q in revisions:validate_revision(q,c)
    review=strict_load(review_path);records=validate_review(review,revisions)
    # Integrity is never waived because reviews are present; any historical drift blocks here.
    integrity=require_integrity(expected)
    imported=read(DOCS/'review_import_report.json');original_report=read(ROOT/imported['validated_review'])
    result=assemble_inventory(lines(CANDIDATES),original_report,revisions,records)
    result['revision_review_sha256']=sha(review_path);result['original_review_sha256']=imported['original_sha256']
    result['integrity_preflight']=integrity;result['dataset_version']=digest(result)
    target=DATA/'freeze'/result['dataset_version']
    write_bytes(target/'revision_review_original.json',Path(review_path).read_bytes())
    publish(target/'revision_review_validated.json',review)
    lookup={q['question_id']:q for q in lines(CANDIDATES)+revisions}
    publish(target/'approved_development.jsonl',[lookup[x['question_id']] for x in result['accepted']],jsonl=True)
    publish(target/'manifest.json',result)
    return target

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('review_json',type=Path);p.add_argument('--expected-sha256',required=True)
    a=p.parse_args();print(freeze(a.review_json,a.expected_sha256))
