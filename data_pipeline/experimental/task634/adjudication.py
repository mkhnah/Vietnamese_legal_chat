"""Two exact-content groups, eight differences. No transferred or machine-authored ratings."""
import argparse,datetime,json
from .common import *
from data_pipeline.experimental.task633b.human_review_v1.import_review import valid_time
PAIRS=[(['C-7361afdbfbcd5cfdd615','C-343d8c3e2a1e2a73c155'],['contradictions','numerical_accuracy']),(['C-9b57b66976f94d2ce86f','C-d30311ca69cf4554130b'],['contradictions','evidence_faithfulness','legal_correctness','overall_quality','temporal_accuracy','unsupported_claims'])]
DEFINITIONS={'contradictions':'Mâu thuẫn nội bộ hoặc với evidence đã đối chiếu; 2=không phát hiện,1=một phần,0=có vấn đề nghiêm trọng.', 'numerical_accuracy':'Chủ thể, ngưỡng, đơn vị và giá trị số đúng phạm vi; NA nếu không áp dụng, không quy NA thành 0.', 'evidence_faithfulness':'Mọi khẳng định pháp lý bám đúng evidence được model nhìn thấy; label hợp lệ không chứng minh support.', 'legal_correctness':'Đúng quy tắc snapshot, chủ thể, điều kiện và ngoại lệ; không chứng nhận hiệu lực hiện hành.', 'overall_quality':'Đánh giá tổng thể riêng cho output/context; 0=không đạt,1=một phần,2=đạt.', 'temporal_accuracy':'Thời điểm, thời hạn và điều kiện thời gian chính xác; NA nếu không áp dụng.', 'unsupported_claims':'Khẳng định ngoài evidence; 2=không phát hiện,1=một phần,0=có vấn đề nghiêm trọng.'}
def build():
    rawpath=HRDATA/'raw/task633b_blind_generation_review.json'
    if sha(rawpath)!=REVIEW_PIN:raise ContractError('parent raw review mismatch')
    raw=read(rawpath);bound={r['blind_context_id']:r for r in lines(HRDATA/'bound_human_reviews.jsonl')};blind=read(FINAL/'review/blind_dataset.json');mapping=read(FINAL/'review/private_run_mapping.json');out=[]
    for n,(ids,fields) in enumerate(PAIRS,1):
        rows=[];keys={bound[i]['exact_model_content_key'] for i in ids}
        if len(keys)!=1:raise ContractError('not exact same model content')
        for cid in ids:
            g=next(g for g in blind['groups'] if any(v['blind_context_id']==cid for v in g['context_variants']));v=next(v for v in g['context_variants'] if v['blind_context_id']==cid)
            rows.append({'context_id':cid,'binding':bound[cid],'mapping':mapping[cid],'question':g['question'],'answer':g['generated_text'],'input_evidence':v['input_evidence'],'evidence_references':v['evidence_references'],'reference':g['reference_answer'],'canonical_sources':[{k:s[k] for k in ('source_id','source_hash','text')} for s in g['canonical_sources']],'original_review':raw['records'][cid]})
        for k in fields:
            if raw['records'][ids[0]]['scores'][k]==raw['records'][ids[1]]['scores'][k]:raise ContractError('discrepancy no longer present')
        out.append({'group_id':'ADJ634-'+str(n),'exact_model_content_key':next(iter(keys)),'rubrics':fields,'records':rows,'context_binding_digest':digest(rows)})
    data={'version':'task634-adjudication-1','parent_review_sha256':REVIEW_PIN,'parent_blind_dataset_digest':blind['dataset_digest'],'groups':out,'definitions':DEFINITIONS}
    data['dataset_digest']=digest(data);publish(DATA/'adjudication_dataset.json',data);return data

def blank(data):
    return {'version':data['version'],'dataset_digest':data['dataset_digest'],'parent_review_sha256':data['parent_review_sha256'],'authenticated_approval':False,'training_export_eligible':False,'records':{g['group_id']:{'context_binding_digest':g['context_binding_digest'],'reviewer':None,'timestamp':None,'cells':{k:{'action':None,'scores':{r['context_id']:None for r in g['records']},'rationale':None} for k in g['rubrics']},'saved':False} for g in data['groups']}}
def validate(value,data,complete=True):
    if digest({k:v for k,v in data.items() if k!='dataset_digest'})!=data['dataset_digest'] or any(digest(g['records'])!=g['context_binding_digest'] for g in data['groups']):raise ContractError('adjudication dataset/context tampered')
    template=blank(data)
    if not isinstance(value,dict) or set(value)!=set(template) or any(value[k]!=template[k] for k in template if k!='records'):raise ContractError('adjudication envelope/digest/authority')
    if set(value['records'])!=set(template['records']):raise ContractError('adjudication exact group inventory')
    for g in data['groups']:
        r=value['records'][g['group_id']];t=template['records'][g['group_id']]
        if set(r)!=set(t) or r['context_binding_digest']!=t['context_binding_digest'] or type(r['saved']) is not bool or set(r['cells'])!=set(t['cells']):raise ContractError('adjudication binding/fields')
        if complete and not r['saved']:raise ContractError('adjudication unsaved')
        for f in ('reviewer','timestamp'):
            if r[f] is not None and not isinstance(r[f],str):raise ContractError('human field type')
        if r['saved'] and (not r['reviewer'] or not r['reviewer'].strip() or not valid_time(r['timestamp'])):raise ContractError('actual reviewer/time required')
        for k,cell in r['cells'].items():
            if not isinstance(cell,dict) or set(cell)!=set(t['cells'][k]) or set(cell['scores'])!=set(t['cells'][k]['scores']):raise ContractError('exact rubric/context inventory')
            vals=list(cell['scores'].values())
            if any(v is not None and not(type(v) is int and v in (0,1,2) or type(v) is str and v=='NA') for v in vals):raise ContractError('score type')
            if cell['action'] not in (None,'KEEP_DISTINCT','REVISE') or cell['rationale'] is not None and not isinstance(cell['rationale'],str):raise ContractError('action/rationale type')
            if r['saved']:
                if cell['action'] is None or None in vals or not cell['rationale'] or not cell['rationale'].strip():raise ContractError('cell action/scores/rationale required')
                if cell['action']=='KEEP_DISTINCT' and any(cell['scores'][x['context_id']]!=x['original_review']['scores'][k] for x in g['records']):raise ContractError('keep must preserve original scores')
    return value

def import_receipt(path,target):
    data=read(DATA/'adjudication_dataset.json');raw=Path(path).read_bytes()
    from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode
    value=validate(decode(raw.decode()),data)
    target=Path(target)
    if target.exists():raise ContractError('receipt import requires fresh output directory')
    write(target/'raw.json',raw);publish(target/'receipt.json',{'version':'task634-adjudication-import-1','source_sha256':sha(target/'raw.json'),'parent_review_sha256':REVIEW_PIN,'dataset_digest':data['dataset_digest'],'context_bindings':{g['group_id']:g['context_binding_digest'] for g in data['groups']},'authenticated_approval':False,'training_export_eligible':False,'validation':'PASS_EXACT_RECEIPT_NOT_IDENTITY_AUTHENTICATION'})
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('receipt',type=Path);p.add_argument('--output',type=Path);p.add_argument('--validate-only',action='store_true');a=p.parse_args()
    if a.validate_only:
        from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode
        validate(decode(a.receipt.read_text()),read(DATA/'adjudication_dataset.json'));print(canonical({'status':'PASS_RECEIPT_CONSISTENCY_ONLY','sha256':sha(a.receipt),'authenticated_approval':False,'training_export_eligible':False}).decode())
    elif a.output:import_receipt(a.receipt,a.output)
    else:p.error('--validate-only or fresh --output required')
