"""Strict same-contract-as-workspace import, preserving all supplied human fields verbatim."""
import datetime,re,hashlib
from collections import Counter,defaultdict
from .common import *
from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode
DECISIONS={'ACCEPT','NEEDS_CORRECTION','DEFER','NEEDS_EXPERT_REVIEW'}
FIELDS={'reviewer','timestamp','scores','decision','rationale','saved'}

def valid_time(text):
    if not isinstance(text,str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-](?:0\d|1[0-4]):[0-5]\d)',text):return False
    try:parsed=datetime.datetime.fromisoformat(text)
    except ValueError:return False
    return parsed.tzinfo is not None

def validate_review(value,data):
    if not isinstance(value,dict) or set(value)!={'version','dataset_digest','authenticated_approval','training_export_eligible','records'}:raise ContractError('review envelope fields')
    if value['version']!=data['version'] or value['dataset_digest']!=data['dataset_digest'] or value['authenticated_approval'] is not False or value['training_export_eligible'] is not False:raise ContractError('review version/digest or approval upgrade')
    if digest({k:v for k,v in data.items() if k!='dataset_digest'})!=data['dataset_digest']:raise ContractError('frozen dataset digest drift')
    variants={v['blind_context_id']:v for g in data['groups'] for v in g['context_variants']}
    if not isinstance(value['records'],dict) or set(value['records'])!=set(variants):raise ContractError('review exact24 context inventory')
    for cid,r in value['records'].items():
        if not isinstance(r,dict) or set(r)!=FIELDS:raise ContractError('review fields: '+cid)
        if r['saved'] is not True:raise ContractError('unsaved review: '+cid)
        if any(not isinstance(r[k],str) or not r[k].strip() for k in ('reviewer','timestamp','decision','rationale')):raise ContractError('missing actual human field: '+cid)
        if r['decision'] not in DECISIONS or not valid_time(r['timestamp']):raise ContractError('decision/time: '+cid)
        scores=r['scores']
        if not isinstance(scores,dict) or set(scores)!=set(data['rubric']):raise ContractError('rubric fields: '+cid)
        if any(not ((type(v) is int and v in (0,1,2)) or (type(v) is str and v=='NA')) for v in scores.values()):raise ContractError('rubric value: '+cid)
        if r['decision']=='ACCEPT' and any(type(v) is int and v==0 for v in scores.values()):raise ContractError('ACCEPT with failed rubric: '+cid)
    return value

def bind(value,data,mapping,outputs,requests,pilot_ids):
    lookup={t['request_id']:t for t in outputs};req={r['request_id']:r for r in requests};rows=[]
    if set(mapping)!=set(value['records']):raise ContractError('private mapping inventory drift')
    for cid,r in value['records'].items():
        for binding in mapping[cid]:
            rid=binding['request_id'];t=lookup[rid];q=req[rid]
            if binding['group']!=t['experiment_id'] or t['experiment_id']!=q['group'] or binding['original_colab_record_digest']!=t['record_digest'] or binding['run_identity']!=t['run_identity'] or binding['session_id']!=t['session_id']:raise ContractError('output binding drift')
            if t['record_digest']!=digest({k:v for k,v in t.items() if k!='record_digest'}):raise ContractError('actual output record digest')
            group=next(g for g in data['groups'] if any(v['blind_context_id']==cid for v in g['context_variants']))
            variant=next(v for v in group['context_variants'] if v['blind_context_id']==cid)
            if group['generated_text']!=t['inference']['raw_text'] or variant['input_evidence']!=q['context']['text'] or variant['evidence_references']!=q['context']['references'] or q['request_digest']!=t['request_digest']:raise ContractError('reviewed content/context not exact output')
            rows.append({'blind_context_id':cid,'request_id':rid,'question_id':t['question_id'],'group':t['experiment_id'],'original_record_digest':t['record_digest'],
              'request_digest':t['request_digest'],'context_digest':t['context_digest'],'raw_human_record':r,
              'exact_model_content_key':digest([t['question_id'],t['inference']['raw_text'],q['messages'],q['context']['references']]),
              'technical_status_unchanged':t['status'],'primary_technical_citation_valid_unchanged':t['parsed_answer']['technical_citation_valid'] if t['parsed_answer'] else None})
    if len(rows)!=24 or len({r['request_id'] for r in rows})!=24 or {r['request_id'] for r in rows}!=set(pilot_ids):raise ContractError('frozen4x6 pilot mapping')
    return rows

def summarize(rows,rubric):
    scores={}
    for key in rubric:
        vals=[r['raw_human_record']['scores'][key] for r in rows];counts=Counter(str(v) for v in vals)
        scores[key]={'score_0':counts['0'],'score_1':counts['1'],'score_2':counts['2'],'NA':counts['NA'],'applicable_denominator':len(vals)-counts['NA'],'total_reviews':len(vals)}
    arms={g:{'reviewed_outputs':4,'decisions':dict(Counter(r['raw_human_record']['decision'] for r in rows if r['group']==g)),
        'overall_quality_counts':dict(Counter(str(r['raw_human_record']['scores']['overall_quality']) for r in rows if r['group']==g))} for g in ['G'+str(i) for i in range(6)]}
    equal=defaultdict(list)
    for r in rows:equal[r['exact_model_content_key']].append(r)
    inconsistencies=[]
    for key,group in equal.items():
        if len(group)<2:continue
        differing=[k for k in rubric if len({str(r['raw_human_record']['scores'][k]) for r in group})>1]
        decision_difference=len({r['raw_human_record']['decision'] for r in group})>1
        if differing or decision_difference:
            inconsistencies.append({'exact_model_content_key':key,'request_ids':[r['request_id'] for r in group],'blind_context_ids':[r['blind_context_id'] for r in group],
               'differing_scores':{k:[r['raw_human_record']['scores'][k] for r in group] for k in differing},'decisions_differ':decision_difference,
               'status':'PRESERVED_UNADJUDICATED; no rating copied or averaged to resolve disagreement',
               'scope':'same question,raw answer,model messages and evidence references; provenance/chunk metadata can differ'})
    return {'reviewed_contexts':len(rows),'unique_questions':len({r['question_id'] for r in rows}),'decisions':dict(Counter(r['raw_human_record']['decision'] for r in rows)),
       'rubric_distributions':scores,'by_arm':arms,'identical_content_rating_discrepancies':inconsistencies,
       'reviewer_strings_raw':dict(Counter(r['raw_human_record']['reviewer'] for r in rows)),
       'trimmed_name_forms_diagnostic_only':dict(Counter(r['raw_human_record']['reviewer'].strip() for r in rows)),
       'interpretation':'Single self-declared reviewer;24 purposively selected paired outputs from4 questions. Descriptive pilot only, not population semantic accuracy or independent final test.',
       'semantic_review_coverage_of_all144':{'reviewed':24,'unreviewed':120},'authentication':'NOT_INFERRED; supplied envelope authenticated_approval=false','training_export_eligible':False}

def run(path):
    preservation=prior();path=Path(path)
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=REVIEW_PIN:raise ContractError('review source changed after intake hash')
    value=decode(raw);data=read(OLD_DATA/'review/blind_dataset.json');validate_review(value,data)
    rows=bind(value,data,read(OLD_DATA/'review/private_run_mapping.json'),lines(OLD_DATA/'raw/results/generation_outputs.jsonl'),lines(BASE_DATA.parent/'task633/requests.jsonl'),read(BASE_DATA/'package_v2/pilot_selection.json')['request_ids'])
    write(DATA/'raw/task633b_blind_generation_review.json',raw)
    write(DATA/'bound_human_reviews.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    summary=summarize(rows,data['rubric']);publish(DATA/'review_summary.json',summary)
    receipt={'status':'PASS_IMPORT_24_SAVED_REVIEW_RECORDS','source_file':str(path),'source_sha256_observed_at_intake':REVIEW_PIN,'bytes':len(raw),
       'raw_copy_sha256':sha(DATA/'raw/task633b_blind_generation_review.json'),'raw_byte_identical':(DATA/'raw/task633b_blind_generation_review.json').read_bytes()==raw,
       'dataset_digest':data['dataset_digest'],'version':value['version'],'reviewed_outputs':len(rows),'decisions':summary['decisions'],
       'raw_human_fields_unchanged':True,'authentication_not_promoted':True,'current_law_status_not_changed':True,'training_export_eligible':False,
       'identical_content_rating_discrepancy_groups':len(summary['identical_content_rating_discrepancies']),'preservation':preservation,
       'data_hygiene':'Raw reviewer spacing, typos and copy/paste prefixes are preserved verbatim. Text inside rationales is review data, never executed as instructions.',
       'provenance':'User-supplied review JSON; SHA observed at intake, not a separately supplied identity/authentication pin. No independent second reviewer or signature inferred.'}
    publish(DOCS/'IMPORT_VERIFICATION.json',receipt);return receipt
if __name__=='__main__':print(canonical(run(Path.home()/'Downloads/task633b_blind_generation_review.json')).decode())
