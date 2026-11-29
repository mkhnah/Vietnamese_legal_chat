"""Import exact Task631 workspace exports as self-declared development reviews only."""
import argparse,copy,datetime,json,re
from data_pipeline.experimental.task631.runner import validate_candidate
from .runtime import *
CHECKS=['Đúng nguồn và phạm vi snapshot','Đúng chủ thể và điều kiện','Giữ ngoại lệ và phần dẫn nhập','Đúng số liệu/thời hạn','Evidence/facets đủ cho câu hỏi','Answerability phù hợp']
FIELDS=['reviewer','review_timestamp','scope','decision','rationale','correction_proposal','limitations']
DECISIONS=['ACCEPT_AS_DEVELOPMENT','NEEDS_CORRECTION','DEFER','EXCLUDE','NEEDS_EXPERT_REVIEW']
CANDIDATES=ROOT/'data_pipeline/data/v2/experiments/task631/development/candidates.jsonl'

def strict_load(path):
    def pairs(items):
        d={}
        for k,v in items:
            if k in d:raise ContractError('duplicate JSON key')
            d[k]=v
        return d
    return json.loads(Path(path).read_text(),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ContractError('nonfinite JSON')))

def import_value(value,questions=None,contract=None):
    questions=questions if questions is not None else lines(CANDIDATES);contract=contract or load_contract()
    if len(questions)!=24 or len({q['question_id'] for q in questions})!=24:raise ContractError('candidate inventory')
    for q in questions:
        validate_candidate(q,contract)
        if not q['required_legal_facets'] or q['answerability'] not in ('ANSWERABLE','CLARIFICATION','UNANSWERABLE'):raise ContractError('facets/answerability')
        for facet in q['required_legal_facets']:
            if not facet['facet'].strip():raise ContractError('empty facet')
            from data_pipeline.experimental.task631.core import validate_span
            for span in facet['evidence_spans']:validate_span(span,contract['sources'])
    keys={'version','dataset_digest','authenticated_approval','is_gold','training_export_eligible','records'}
    if not isinstance(value,dict) or set(value)!=keys or value['version']!='task631-review-1' or value['dataset_digest']!=digest(questions) or any(value[k] is not False for k in ('authenticated_approval','is_gold','training_export_eligible')):raise ContractError('invalid review envelope')
    records=value['records'];lookup={q['question_id']:q for q in questions};seen=set();counts={};revisions=[]
    if not isinstance(records,list) or len(records)!=24:raise ContractError('review inventory')
    for r in records:
        if not isinstance(r,dict) or set(r)!=set(FIELDS)|{'question_id','payload_digest','checks','saved'}:raise ContractError('record schema')
        q=lookup.get(r['question_id'])
        if not q or r['question_id'] in seen or r['payload_digest']!=q['payload_digest']:raise ContractError('record ID/digest/duplicate')
        seen.add(r['question_id'])
        if type(r['saved']) is not bool or any(r[k] is not None and not isinstance(r[k],str) for k in FIELDS):raise ContractError('human fields types')
        if not isinstance(r['checks'],dict) or set(r['checks'])!=set(CHECKS) or any(v not in (None,'OK','ISSUE','NOT_APPLICABLE') for v in r['checks'].values()):raise ContractError('checks schema')
        status='HUMAN_REVIEW_PENDING'
        if r['saved']:
            if any(not isinstance(r[k],str) or not r[k].strip() for k in FIELDS if k!='correction_proposal'):raise ContractError('missing reviewer provenance')
            stamp=r['review_timestamp']
            if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-](?:0\d|1[0-4]):[0-5]\d)',stamp):raise ContractError('timestamp timezone required')
            try:datetime.datetime.fromisoformat(stamp.replace('Z','+00:00'))
            except ValueError as e:raise ContractError('invalid timestamp') from e
            if r['decision'] not in DECISIONS or any(v is None for v in r['checks'].values()):raise ContractError('decision/checks incomplete')
            if r['decision']=='ACCEPT_AS_DEVELOPMENT' and 'ISSUE' in r['checks'].values():raise ContractError('accept unresolved issue')
            status=r['decision']
            if status=='NEEDS_CORRECTION':
                if not (r['correction_proposal'] or '').strip():raise ContractError('missing correction proposal')
                proposal={'original_question_id':q['question_id'],'original_payload_digest':q['payload_digest'],'correction_proposal':r['correction_proposal'],'review_status':'PENDING_REVIEW_OF_NEW_PAYLOAD','is_gold':False,'training_export_eligible':False}
                proposal['revision_id']='DEV631B-REV-'+digest(proposal)[:24];proposal['proposal_digest']=digest(proposal);revisions.append(proposal)
        counts[status]=counts.get(status,0)+1
    return {'version':'task631b-review-import-1','dataset_digest':digest(questions),'records':copy.deepcopy(records),'counts':counts,'revision_proposals':revisions,'reviewer_authentication':'NOT_AUTHENTICATED_SELF_DECLARED','is_gold':False,'training_export_eligible':False,'independent_test_gold':False}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('review_json',type=Path);a=p.parse_args();value=strict_load(a.review_json);report=import_value(value);h=digest(value)
    from .preflight import check
    check()
    publish(DATA/'review_import'/h/'validated_review.json',report)
    for proposal in report['revision_proposals']:publish(DATA/'review_import'/h/(proposal['revision_id']+'.json'),proposal)
    print(json.dumps({'input_digest':h,'counts':report['counts'],'reviewer_authentication':report['reviewer_authentication'],'output':str(DATA/'review_import'/h)},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
