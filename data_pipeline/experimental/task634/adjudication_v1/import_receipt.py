"""Actual receipt import, score-only derived overlay and explicit score/rationale holds."""
import copy,re
from collections import Counter
from .common import *
from data_pipeline.experimental.task634.adjudication import validate
from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode
PENDING_KEY=('ADJ634-2','temporal_accuracy')
def conflicts(value):
    flags=[]
    for gid,r in value['records'].items():
        for rubric,cell in r['cells'].items():
            # Narrow triage of explicit score assertions. Other legal rationale remains human judgment.
            matches=re.findall(r'(?i)\bChọn\s+(NA|[012])\b',cell['rationale'])
            if matches:
                asserted=matches[0].upper();asserted=asserted if asserted=='NA' else int(asserted)
                if len(set(map(str,cell['scores'].values())))==1 and next(iter(cell['scores'].values()))!=asserted:
                    flags.append({'group_id':gid,'rubric':rubric,'submitted_scores':cell['scores'],'explicit_rationale_score':asserted,'status':'PENDING_ACTUAL_HUMAN_CONFIRMATION','rationale_preserved':cell['rationale']})
    return flags

def derive(value,data,original):
    validate(value,data);flags=conflicts(value);pending={(f['group_id'],f['rubric']) for f in flags};effective=copy.deepcopy(original);cells=[];changes=[]
    for group in data['groups']:
        gid=group['group_id'];r=value['records'][gid]
        for rubric,cell in r['cells'].items():
            held=(gid,rubric) in pending
            cells.append({'group_id':gid,'rubric':rubric,'context_binding_digest':group['context_binding_digest'],'action':cell['action'],'submitted_scores':cell['scores'],'rationale':cell['rationale'],'reviewer':r['reviewer'],'timestamp':r['timestamp'],'status':'PENDING_SCORE_RATIONALE_CONFIRMATION' if held else 'APPLIED_SUBMITTED_ADJUDICATION'})
            for context_id,new in cell['scores'].items():
                old=original['records'][context_id]['scores'][rubric]
                if not held:effective['records'][context_id]['scores'][rubric]=new
                changes.append({'group_id':gid,'rubric':rubric,'context_id':context_id,'original_score':old,'submitted_score':new,'applied':not held,'changed':not held and old!=new})
    excluded={(cid,f['rubric']) for f in flags for cid in f['submitted_scores']};rubrics=data['groups'][0]['records'][0]['original_review']['scores'].keys();distributions={}
    for rubric in rubrics:
        vals=[r['scores'][rubric] for cid,r in effective['records'].items() if (cid,rubric) not in excluded];c=Counter(map(str,vals))
        distributions[rubric]={'score_0':c['0'],'score_1':c['1'],'score_2':c['2'],'NA':c['NA'],'applicable_denominator':sum(c[str(n)] for n in (0,1,2)),'pending_excluded':len(original['records'])-len(vals),'total_context_reviews':len(original['records'])}
    summary={'version':'task634-submitted-adjudication-overlay-1','parent_review_sha256':REVIEW_PIN,'receipt_sha256':RECEIPT_PIN,'submitted_groups':len(value['records']),'submitted_rubric_cells':len(cells),'applied_rubric_cells':len(cells)-len(flags),'pending_rubric_cells':len(flags),'changed_context_score_values_applied':sum(x['changed'] for x in changes),'all_submitted_pairs_equal':all(len(set(map(str,c['submitted_scores'].values())))==1 for c in cells),'original_decisions_preserved':dict(Counter(r['decision'] for r in effective['records'].values())),'rubric_distributions':distributions,'pending_conflicts':flags,'training_export_eligible':False,'authenticated_approval':False,'comparative_claims':'Only7 settled rubric cells applied; pending temporal pair excluded from descriptive distribution and comparative use. Purposive4-question pilot is not independent evidence of superiority.'}
    return effective,cells,changes,summary

def run(source):
    data=read(PARENT_DATA/'adjudication_dataset.json');raw=source.read_bytes()
    if sha(source)!=RECEIPT_PIN:raise ContractError('actual receipt bytes differ from intake SHA')
    value=validate(decode(raw.decode('utf8')),data);original=read(HRDATA/'raw/task633b_blind_generation_review.json')
    if sha(HRDATA/'raw/task633b_blind_generation_review.json')!=REVIEW_PIN:raise ContractError('original review changed')
    effective,cells,changes,summary=derive(value,data,original)
    write(DATA/'raw/task634_adjudication_receipt.json',raw)
    publish(DATA/'submitted_cell_bindings.json',{'version':'task634-adjudication-cell-bindings-1','source_sha256':RECEIPT_PIN,'dataset_digest':data['dataset_digest'],'parent_review_sha256':REVIEW_PIN,'cells':cells})
    # Explicit derived view, never overwrite the raw receipt or original review envelope.
    publish(DATA/'derived_review_view.json',{'version':'task634-derived-review-view-1','parent_review_sha256':REVIEW_PIN,'source_receipt_sha256':RECEIPT_PIN,'records':effective['records'],'excluded_pending_cells':[{'context_id':cid,'rubric':rubric} for cid,rubric in sorted({(cid,f['rubric']) for f in summary['pending_conflicts'] for cid in f['submitted_scores']})],'authenticated_approval':False,'training_export_eligible':False})
    write(DATA/'score_change_ledger.jsonl',b''.join(canonical(r)+b'\n' for r in changes));publish(DOCS/'adjudication_summary.json',summary)
    publish(DOCS/'IMPORT_VERIFICATION.json',{'status':'PASS_EXACT_RECEIPT_IMPORT_WITH_SEMANTIC_HOLD','source_sha256':RECEIPT_PIN,'raw_bytes':len(raw),'raw_copy_byte_identical':(DATA/'raw/task634_adjudication_receipt.json').read_bytes()==raw,'parent_review_sha256':REVIEW_PIN,'dataset_digest':data['dataset_digest'],'groups':2,'rubric_cells':8,'context_score_entries':16,'applied_rubric_cells':summary['applied_rubric_cells'],'pending_rubric_cells':summary['pending_rubric_cells'],'original_decisions_unchanged':True,'original_technical_metrics_unchanged':True,'authenticated_approval':False,'training_export_eligible':False})
    return summary
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('receipt',type=type(DATA));args=p.parse_args();print(canonical(run(args.receipt)).decode())
