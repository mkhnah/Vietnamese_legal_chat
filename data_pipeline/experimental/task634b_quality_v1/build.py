"""Compile authored per-item semantic judgments and registered unapproved proposals."""
import collections,copy,re
from .common import *
from .proposals import ANSWERS, REPAIR, QUESTIONS
GENERIC='Giữ đúng chủ thể, phần dẫn nhập, điều kiện, ngoại lệ và các số liệu trong trích dẫn; chỉ kết luận trong snapshot.'
# Topic pairs need cluster reporting; not all are duplicates. Human judgment remains required.
CLUSTERS=[[6,7],[8,9],[14,15],[18,19],[27,28,29],[32,33,34,35,36],[37,38],[39,40],[43,44],[55,56],[63,64],[66,67,68,69,70,71],[75,76,87,93],[77,78,79,80,81],[82,83],[84,85],[88,101,113],[104,105,106,107,108,109],[111,112],[117,118,120,121],[122,123],[125,126],[130,131,132],[134,136,137,139],[143,144,145,148],[146,172],[151,152,153,154,155,156],[157,158],[159,160,161,162,163,164,171],[168,169,170],[173,174,175,176,177,178],[51,52,53,94,114,141,142,172]]
def selected_evidence(q,c,selectors):
    sid=q['source_ids'][0]
    units=[u for u in c['evidence'].values() if u['span']['source_id']==sid]
    if selectors==['*']:units=[u for u in units if u['type']=='ARTICLE']
    else: units=[u for u in units if u['type']=='CLAUSE' and str(u['clause_id']).rsplit('CLAUSE-',1)[-1] in set(map(str,selectors))]
    if not units or (selectors!=['*'] and len(units)!=len(selectors)):raise ContractError(('missing exact units',sid,selectors,[(u['type'],u['clause_id']) for u in units]))
    return [dict(id=u['id'],kind=u['type'],span=u['span'],quote=c['sources'][sid]['text'][u['span']['start']:u['span']['end']]) for u in sorted(units,key=lambda u:u['span']['start'])]
def build():
    qs=lines(OLD/'active_benchmark_candidates_v3.jsonl'); c=load_contract()
    notes={}
    for l in (CODE/'semantic_notes.tsv').read_text().splitlines():
        i,r,n=l.split('|',2);notes[int(i)]=(r,n)
    assert set(notes)==set(range(1,181))
    risks={r['question_id']:r for r in lines(OLD/'active_leakage_rows_v3.jsonl')}
    audits=[];proposals={}; alternatives=[]
    for n,q in enumerate(qs,1):
        # All reference text equals reviewed summary plus reviewed exact excerpts; checked, not assumed.
        expected=q['answer_summary']+'\n\nĐối chiếu nguyên văn snapshot:\n'+'\n\n'.join(f'[{j}] '+e['span']['source_id']+'\n'+e['quote'] for j,e in enumerate(q['evidence'],1))
        assert q['reference_answer']==expected and q['required_answer_facets'][0]['facet']==q['answer_summary'] and all(f['facet']==GENERIC for f in q['required_answer_facets'][1:])
        rank,note=notes[n];cluster=[f'TOPIC-{j+1:02}' for j,x in enumerate(CLUSTERS) if n in x]
        cue=re.findall(r'(?:Điều\s*\d+|khoản\s*\d+|Nghị định\s*\d+/\d+|corpus|snapshot)',q['question'],re.I)
        if n in ANSWERS or n in REPAIR or n in QUESTIONS:
            p=copy.deepcopy(q);p.pop('payload_digest')
            p['question']=QUESTIONS.get(n,q['question']);p['answer_summary']=ANSWERS.get(n,q['answer_summary'])
            if n in REPAIR:p['evidence']=selected_evidence(q,c,REPAIR[n])
            if n==39:
                target=next(s for s in c['sources'].values() if s['document_id']=='BLLD_45_2019_QH14' and str(s['article_number'])=='130')
                p['source_ids']=sorted(set(p['source_ids']+[target['source_id']]))
                p['source_snapshots'].append({k:target[k] for k in ['source_id','source_hash','document_id','text','title']})
                extra=selected_evidence({'source_ids':[target['source_id']]},c,[1])
                p['evidence']+=extra
                p['source_exposure']={'status':'PROPOSED_ADDED_SOURCE_REQUIRES_EXPOSURE_REAUDIT','original_exposure':q['source_exposure'],'new_source_ids':[target['source_id']],'semantic_closure':'UNKNOWN'}
            p['canonical_evidence_ids']=[e['id'] for e in p['evidence']]
            p['reference_answer']=p['answer_summary']+'\n\nNguồn snapshot (đối chiếu phần trích bên dưới): '+ '; '.join(p['source_ids'])
            # Sentence-level facets remain AI proposals. No generic universal checklist as a gold facet.
            fs=[s.strip() for s in re.split(r'(?<=[.!?])\s+',p['answer_summary']) if s.strip()]
            p['required_answer_facets']=[{'facet':s,'evidence_ids':p['canonical_evidence_ids'],'status':'AI_PROPOSED_REVIEW_REQUIRED'} for s in fs]
            for k in ['conditions','exceptions','applicable_actors','numerical_temporal_requirements']:
                p[k]['evidence_ids']=p['canonical_evidence_ids'];p[k]['status']='AI_PROPOSED_REVIEW_REQUIRED'
            p['dependency_closure']['status']='UNKNOWN_AFTER_AI_PROPOSAL; added units are not full legal closure'
            p['provenance']['quality_parent_payload_digest']=q['payload_digest'];p['version']='task634b-quality-proposal-1'
            p['payload_digest']=digest(p)
            proposal={'proposal_id':'PROP634BQ-'+p['payload_digest'][:24],'parent_payload_digest':q['payload_digest'],'payload':p,'reason':note,'human_reviewed':False,'semantic_nearduplicate_audit':'NOT_RERUN_FOR_REVISED_TEXT; original v3 audit does not transfer','changed_fields':[k for k in p if p[k]!=q.get(k)]}
            proposals[q['question_id']]=proposal
        audit={'ordinal':n,'question_id':q['question_id'],'payload_digest':q['payload_digest'],'reviewer_type':'AI_ASSISTANT_NOT_INDEPENDENT_HUMAN','risk':rank,'finding':note,
          'read_scope':['question','complete reference_answer (summary + exact quotes)','all required_answer_facets','all selected canonical evidence'],
          'input_semantic_bundle_digest':digest({k:q[k] for k in ['question','reference_answer','required_answer_facets','evidence']}),
          'facet_quality':'First facet repeats summary; any second facet is a generic checklist, not an atomic legal scoring rubric. Proposed revisions split answer sentences; human semantic sufficiency still required.',
          'citation_hint_screen':cue,'naturalness_status':'NEEDS_HUMAN_CONFIRMATION' if cue or n in [29,31,35,45,71,123,127,160,175] or q['answerability']!='ANSWERABLE' else 'NO_SALIENT_STYLE_ISSUE_FOUND_BY_AI',
          'exposure':q['source_exposure'],'leakage_parent_result':risks[q['question_id']],
          'semantic_overlap_clusters':cluster,'near_duplicate_status':'TOPICAL_CLUSTER_REVIEW_NOT_PROOF_OF_DUPLICATION' if cluster else 'NO_ADDITIONAL_TOPIC_PAIR_IDENTIFIED; independence UNKNOWN',
          'alternative_support':'TARGETED_PARENT_REPAIR_PROPOSED' if n in REPAIR else 'NO_NEW_ALTERNATIVE_CERTIFIED; entire corpus legal sufficiency not exhaustively adjudicated',
          'full_dependency_closure':'UNKNOWN','current_law_verified':False,'human_approved':False,
          'human_confirmation_points':[note,'Xác nhận từng ý trả lời được evidence hỗ trợ, đúng chủ thể/điều kiện/ngoại lệ và số liệu.','Phân biệt source exposure đã biết với trùng câu hỏi; xác nhận phạm vi closure hoặc ghi UNKNOWN.'],
          'proposal_id':proposals.get(q['question_id'],{}).get('proposal_id')}
        audits.append(audit)
        if n in REPAIR:alternatives.append({'question_id':q['question_id'],'old_evidence_ids':q['canonical_evidence_ids'],'proposed_evidence':proposals[q['question_id']]['payload']['evidence'],'status':'AI_PROPOSED_TARGETED_REPAIR_NOT_APPROVAL'})
    jsonl(DATA/'semantic_audit.jsonl',audits);jsonl(DATA/'proposed_revisions.jsonl',list(proposals.values()));jsonl(DATA/'alternative_evidence.jsonl',alternatives)
    dataset=read(OLD/'benchmark_review_dataset_v3.json')
    dataset['audit']={r['question_id']:r for r in audits};dataset['proposals']=proposals
    dataset['audit_digest']=digest(audits);dataset['proposals_digest']=digest(proposals)
    # v3 candidate dataset digest unchanged. Separate audit/proposal versions pin UI additions.
    dataset['workspace_version']='task634b-quality-review-1'
    write(DATA/'review_dataset.json',dataset)
    summary={'candidate_count':len(qs),'risk_distribution':dict(collections.Counter(r['risk'] for r in audits)),'proposals':len(proposals),'evidence_repairs':len(alternatives),'human_reviewed':0,'current_law_verified':False,'full_closure_unknown':180,'original_composition':{'domains':dict(collections.Counter(q['domain'] for q in qs)),'answerability':dict(collections.Counter(q['answerability'] for q in qs)),'multi_source':sum(len(q['source_ids'])>1 for q in qs)},'citation_or_meta_cued':sum(bool(r['citation_hint_screen']) for r in audits),'topic_clusters':[{'cluster_id':f'TOPIC-{j+1:02}','ordinals':x,'question_ids':[qs[i-1]['question_id'] for i in x],'split_policy':'group for review; avoid treating related prompts as independent trials'} for j,x in enumerate(CLUSTERS)],'dataset_digest':dataset['dataset_digest'],'audit_digest':dataset['audit_digest'],'proposals_digest':dataset['proposals_digest'],'scope':'AI reading of180 selected semantic bundles; full parents inspected for targeted repairs. No independent second reviewer, no exhaustive semantic proof or automatic human decisions.'}
    write(DOCS/'audit_summary.json',summary)
    return summary
if __name__=='__main__':print(canonical(build()).decode())
