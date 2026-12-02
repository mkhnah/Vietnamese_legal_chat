"""Apply the user's explicit follow-up as a separate provenance event; raw receipt unchanged."""
import copy
from collections import Counter
from .common import *
from .import_receipt import derive
EVENT=DATA/'confirmation/user_confirmation.json'

def confirm(value,data,original,event):
    required={'version','source','question_item_id','question_text','exact_user_answer','receipt_sha256','dataset_digest','group_id','rubric','confirmed_scores','human_timestamp','observed_at_utc','authenticated_approval','training_export_eligible'}
    ids={'C-9b57b66976f94d2ce86f','C-d30311ca69cf4554130b'}
    if not isinstance(event,dict) or set(event)!=required or event['version']!='task634-user-confirmation-1' or event['source']!='ACTUAL_USER_CHAT_REPLY' or event['receipt_sha256']!=RECEIPT_PIN or event['dataset_digest']!=data['dataset_digest'] or (event['group_id'],event['rubric'])!=('ADJ634-2','temporal_accuracy') or event['exact_user_answer']!='2 cho cả hai context' or set(event['confirmed_scores'])!=ids or any(type(x) is not int or x!=2 for x in event['confirmed_scores'].values()) or event['human_timestamp'] is not None or event['authenticated_approval'] is not False or event['training_export_eligible'] is not False:raise ContractError('actual confirmation binding/answer/authority mismatch')
    effective,cells,changes,submitted_summary=derive(value,data,original)
    flags=submitted_summary['pending_conflicts']
    if len(flags)!=1 or (flags[0]['group_id'],flags[0]['rubric'])!=(event['group_id'],event['rubric']):raise ContractError('confirmation does not resolve the actual pending cell')
    for cid,score in event['confirmed_scores'].items():effective['records'][cid]['scores']['temporal_accuracy']=score
    for cell in cells:
        if (cell['group_id'],cell['rubric'])==(event['group_id'],event['rubric']):
            cell.update(status='APPLIED_ACTUAL_USER_CHAT_CONFIRMATION',effective_scores=event['confirmed_scores'],confirmation_digest=digest(event))
    for change in changes:
        if (change['group_id'],change['rubric'])==(event['group_id'],event['rubric']):change.update(applied=True,effective_score=event['confirmed_scores'][change['context_id']],changed=change['original_score']!=event['confirmed_scores'][change['context_id']],source='ACTUAL_USER_CHAT_CONFIRMATION')
        else:change.update(effective_score=change['submitted_score'],source='SUBMITTED_JSON_RECEIPT')
    distributions={}
    for rubric in next(iter(effective['records'].values()))['scores']:
        c=Counter(str(r['scores'][rubric]) for r in effective['records'].values())
        distributions[rubric]={'score_0':c['0'],'score_1':c['1'],'score_2':c['2'],'NA':c['NA'],'applicable_denominator':sum(c[str(n)] for n in (0,1,2)),'pending_excluded':0,'total_context_reviews':24}
    summary={'version':'task634-confirmed-adjudication-1','receipt_sha256':RECEIPT_PIN,'parent_review_sha256':REVIEW_PIN,'confirmation_digest':digest(event),'submitted_rubric_cells':8,'applied_rubric_cells':8,'pending_rubric_cells':0,'changed_context_score_values_applied':sum(x['changed'] for x in changes),'confirmed_temporal_scores':event['confirmed_scores'],'original_decisions_preserved':dict(Counter(r['decision'] for r in effective['records'].values())),'rubric_distributions':distributions,'scope':'7 JSON-adjudicated cells plus1 actual chat-confirmed cell;8 total. Raw review and raw submitted scores1/1 remain preserved.','comparative_claims':'Previously flagged8 rubric discrepancies resolved in the derived pilot view. Single-reviewer purposive4-question pilot still does not establish comparative scientific superiority.','authenticated_approval':False,'training_export_eligible':False}
    return effective,cells,changes,summary

def run():
    value=read(DATA/'raw/task634_adjudication_receipt.json');data=read(PARENT_DATA/'adjudication_dataset.json');original=read(HRDATA/'raw/task633b_blind_generation_review.json');event=read(EVENT)
    effective,cells,changes,summary=confirm(value,data,original,event)
    publish(DATA/'confirmed/derived_review_view.json',{'version':'task634-confirmed-derived-view-1','source_receipt_sha256':RECEIPT_PIN,'confirmation_digest':digest(event),'parent_review_sha256':REVIEW_PIN,'records':effective['records'],'excluded_pending_cells':[],'authenticated_approval':False,'training_export_eligible':False})
    publish(DATA/'confirmed/cell_bindings.json',{'cells':cells,'confirmation_digest':digest(event),'receipt_sha256':RECEIPT_PIN})
    write(DATA/'confirmed/score_change_ledger.jsonl',b''.join(canonical(x)+b'\n' for x in changes));publish(DOCS/'confirmed_adjudication_summary.json',summary);return summary
if __name__=='__main__':print(canonical(run()).decode())
