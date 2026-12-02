"""Two topical near-development drafts quarantined; distinct replacements audited."""
import copy,re,io,hashlib,time,collections
from .common import *
from .benchmark import source,select,dependencies,validate
from .leakage import inputs
from data_pipeline.experimental.task634.audit import normalized,similarity
QUARANTINE=['BENCH634B-f05def0b695c46480c193b0d','BENCH634B-7ff94bb2300ba51eeedf1795']
NEW=[('BLDS_91_2015_QH13',517,[1,2,3,4,5,6],'MULTI_CLAUSE','Em thuê người dọn căn phòng và giao chìa khóa, thông tin riêng. Họ có được tự giao việc cho người khác và công khai thông tin đó không?','Bên cung ứng phải làm đúng thỏa thuận, không giao người khác làm thay nếu chưa có sự đồng ý; bảo quản và giao lại tài liệu, phương tiện. Phải giữ bí mật thông tin khi có thỏa thuận hoặc luật quy định, và chịu trách nhiệm về thiệt hại theo các điều kiện được trích.'),
 ('LUAT_27_2023_QH15',128,[1,2,3],'CONDITIONS','Em hỏi chủ nhà về bảo hiểm cháy nổ của nơi đang thuê. Quy định mua bảo hiểm là khuyến khích với mọi nhà hay có nhóm nhà buộc phải mua?','Nhà nước khuyến khích chủ sở hữu mua bảo hiểm nhà ở. Riêng nhà thuộc danh mục cơ sở có nguy hiểm cháy, nổ thì chủ sở hữu phải mua bảo hiểm cháy, nổ bắt buộc. Cần xác định nhà có thuộc danh mục; hình thức, mức đóng, thời hạn theo quy định được dẫn chiếu, không tự kết luận mức tiền từ Điều128.')]

def drafts():
    c=load_contract();old=lines(DATA/'benchmark_candidates.jsonl');ex={r['source_id']:r for r in lines(ROOT/'data_pipeline/data/v2/experiments/task634/source_legacy_exposure.jsonl')};base=next(q for q in old if q['domain']=='housing');new=[]
    for f,a,cl,kind,question,answer in NEW:
        q=copy.deepcopy(base);s=source(c,f,a);ev=[{'id':u['id'],'span':u['span'],'quote':s['text'][u['span']['start']:u['span']['end']],'kind':u['type']} for u in select(c,s,cl)];ids=[s['source_id']];eids=[e['id'] for e in ev]
        q.update(question_id='BENCH634B-'+digest(['housing',question,ids])[:24],question=question,question_type=kind,answer_summary=answer,reference_answer=answer+'\n\nĐối chiếu nguyên văn snapshot:\n'+'\n\n'.join(f'[{i+1}] {s["source_id"]}\n{e["quote"]}' for i,e in enumerate(ev)),canonical_evidence_ids=eids,evidence=ev,source_ids=ids,source_snapshots=[{k:s[k] for k in ['source_id','source_hash','document_id','title','text']}],source_card_ids_considered=[],answerability='ANSWERABLE',evidence_role='SUPPORT')
        q['required_answer_facets']=[{'facet':answer,'evidence_ids':eids,'status':'AI_PROPOSED_REVIEW_REQUIRED'}]
        for field,pat in [('conditions','nếu|khi |trường hợp|phải '),('exceptions','trừ |thỏa thuận|thoả thuận')]:q[field]={'status':'AI_PROPOSED_EXACT_EXCERPTS_REVIEW_REQUIRED','evidence_ids':[e['id'] for e in ev if re.search(pat,e['quote'],re.I)]}
        q['applicable_actors']={'status':'AI_PROPOSED_REVIEW_REQUIRED','proposal':'Bên cung ứng và bên sử dụng dịch vụ' if a==517 else 'Chủ sở hữu nhà ở, doanh nghiệp bảo hiểm; người thuê không tự thay thế chủ thể nghĩa vụ','evidence_ids':eids}
        q['numerical_temporal_requirements']={'status':'NO_SPECIFIC_AMOUNT_OR_DURATION_GIVEN; cross-law details unresolved','literals':[],'evidence_ids':eids}
        deps=dependencies(c,s);di={i for d in deps for i in d['same_document_candidate_source_ids']};q['dependency_closure']={'status':'UNKNOWN_REQUIRES_LEGAL_REVIEW','literal_links':[{'from_source_id':s['source_id'],**d} for d in deps],'same_document_candidate_ids':sorted(di),'cross_document_aliases_amendments':'UNKNOWN','parent_source_ids':ids}
        ee=copy.deepcopy(base['source_exposure']);allids=set(ids)|di
        p=read(FINAL/'protected_exposure_inventory.json');sf70={sid for r in lines(ROOT/'docs/task73_remediation/v2/task634/SFT_V2_CANDIDATE_AUDIT.jsonl') for sid in r['declared_sources']+r['declared_dependencies']}
        for field,ss in [('known_training_source_exposure',{i for i,r in ex.items() if r['legacy_training_source_exposed']}),('known_validation_source_exposure',{i for i,r in ex.items() if r['legacy_validation_source_exposed']}),('development_model_input_exposure',set(p['development_model_input_source_ids'])),('development_target_exposure',set(p['development_target_source_ids'])),('holdout437_overlap',set(p['existing_holdout_source_ids'])),('sft70_source_exposure',sf70)]:ee[field]=sorted(allids&ss)
        ee['training_family_exposure']=sorted({c['sources'][i]['document_id'] for i in allids}&{r['document_family'] for r in ex.values() if r['legacy_training_source_exposed']});ee['provisional_stratum']='KNOWN_TRAIN_SOURCE' if ee['known_training_source_exposure'] else ('KNOWN_DEV_INPUT_SOURCE' if ee['development_model_input_exposure'] else 'NO_KNOWN_TRAIN_OR_DEV_SOURCE_MATCH_SCOPED_ONLY');ee['provisional_source_unseen_challenge']=not bool(ee['known_training_source_exposure'] or ee['development_model_input_exposure'] or ee['training_family_exposure']);q['source_exposure']=ee
        q.pop('payload_digest');q['payload_digest']=digest(q);validate(q,c);new.append(q)
    write(DATA/'replacement_candidates.jsonl',b''.join(canonical(q)+b'\n' for q in new));return new

def run(device='mps'):
    import numpy as np
    from data_pipeline.experimental.task631b.runtime import ModelPool,CACHE
    new=drafts();old=lines(DATA/'benchmark_candidates.jsonl');history,_=inputs();unique=sorted({r[k] for r in history for k in ['question','answer'] if r[k].strip()}|{q[k] for q in old for k in ['question','answer_summary']})
    m=read(DATA/'semantic_input_manifest.json')
    if [hashlib.sha256(x.encode()).hexdigest() for x in unique]!=m['text_hashes']:raise ContractError('original semantic text cache binding')
    vv=np.concatenate([np.load(DATA/'semantic_cache'/f'batch_{a:06d}.npy',allow_pickle=False) for a in range(0,len(unique),64)]);vectors={s:v for s,v in zip(unique,vv)}
    extra=sorted({q[k] for q in new for k in ['question','answer_summary']}-set(unique));start=time.perf_counter();before=sha(CACHE/'pytorch_model.bin');v=ModelPool(device,2).encode(extra)
    if sha(CACHE/'pytorch_model.bin')!=before:raise ContractError('BGE weights changed')
    vectors.update(zip(extra,v));buf=io.BytesIO();np.save(buf,v,allow_pickle=False);write(DATA/'replacement_semantic_vectors.npy',buf.getvalue());newrows=[];active=[q for q in old if q['question_id'] not in QUARANTINE]+new
    for q in new:
        r={'question_id':q['question_id'],'payload_digest':q['payload_digest'],'exact_question_matches':[],'normalized_question_matches':[],'lexical_question_flags':[],'semantic_question_flags':[],'semantic_answer_flags':[],'exact_reference_matches':[],'normalized_reference_matches':[],'lexical_reference_flags':[],'peer_semantic_flags':[],'nearest_history_by_kind':{}}
        for h in history:
            for field,qfield,threshold,key in [('question','question',.9,'semantic_question_flags'),('answer','answer_summary',.92,'semantic_answer_flags')]:
                if not h[field]:continue
                score=float(vectors[q[qfield]]@vectors[h[field]])
                if score>=threshold:r[key].append({'kind':h['kind'],'id':h['id'],'cosine':score})
                if q[qfield]==h[field]:r['exact_question_matches' if field=='question' else 'exact_reference_matches'].append({'kind':h['kind'],'id':h['id']})
                if normalized(q[qfield])==normalized(h[field]):r['normalized_question_matches' if field=='question' else 'normalized_reference_matches'].append({'kind':h['kind'],'id':h['id']})
                lex=similarity(q[qfield],h[field])
                if lex>=.7:r['lexical_question_flags' if field=='question' else 'lexical_reference_flags'].append({'kind':h['kind'],'id':h['id'],'jaccard':lex})
                if field=='question' and (h['kind'] not in r['nearest_history_by_kind'] or score>r['nearest_history_by_kind'][h['kind']]['cosine']):r['nearest_history_by_kind'][h['kind']]={'id':h['id'],'question':h[field],'cosine':score}
        for p in active:
            if p['question_id']==q['question_id']:continue
            score=float(vectors[q['question']]@vectors[p['question']])
            if score>=.92:r['peer_semantic_flags'].append({'id':p['question_id'],'cosine':score})
        r['risk']='HIGH' if any(r[k] for k in ['normalized_question_matches','lexical_question_flags','semantic_question_flags','peer_semantic_flags']) else 'REVIEW';r['question_independence']='NOT_ESTABLISHED; actual semantic triage plus human review required';newrows.append(r)
    rows=[r for r in lines(DATA/'benchmark_leakage_rows.jsonl') if r['question_id'] not in QUARANTINE]+newrows
    for r in rows:
        q=next(q for q in active if q['question_id']==r['question_id'])
        if q['source_exposure']['holdout437_overlap'] or q['source_exposure']['development_model_input_exposure']:r['risk']='HIGH';r['additional_risk']='SOURCE/DEPENDENCY_EXPOSURE_REVIEW; not automatically question leakage'
    write(DATA/'active_benchmark_candidates.jsonl',b''.join(canonical(q)+b'\n' for q in active));write(DOCS/'benchmark_candidates.jsonl',(DATA/'active_benchmark_candidates.jsonl').read_bytes());write(DATA/'active_leakage_rows.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    publish(DATA/'quarantine_decisions.json',{'status':'AI_PREPUBLICATION_TOPIC_SCREEN_NOT_HUMAN_REVIEW','excluded_ids':QUARANTINE,'reason':'Close reformulations of development indefinite-rental notice and self-repair topics, despite cosine below predeclared threshold. Keep history; do not ask reviewer to reapprove these.','replacements':[q['question_id'] for q in new],'old_dataset_sha256':sha(DATA/'benchmark_candidates.jsonl'),'active_dataset_sha256':sha(DATA/'active_benchmark_candidates.jsonl')})
    manifest={**read(DATA/'benchmark_candidate_manifest.json'),'version':'task634b-active-candidate-manifest-2','total_drafts_constructed':182,'quarantined_before_review':2,'active_candidates':180,'count':180,'dataset_sha256':sha(DATA/'active_benchmark_candidates.jsonl'),'ordered_payloads_digest':digest([q['payload_digest'] for q in active]),'direct_sources':len({sid for q in active for sid in q['source_ids']}),'by_type':dict(collections.Counter(q['question_type'] for q in active)),'source_card_directly_used':len({i for q in active for i in q['source_card_ids_considered']}),'scope':'Structural180; human relevance, semantic sufficiency and complete independence/closure pending for all180.'}
    publish(DOCS/'benchmark_candidate_manifest.json',manifest)
    p=read(DATA/'benchmark_protection_manifest.json');p.update(version='task634b-active-conservative-reservation-2',candidate_dataset_sha256=manifest['dataset_sha256']);add={sid for q in new for sid in q['source_ids']+q['dependency_closure']['same_document_candidate_ids']};p['sft_exclusion_ids']=sorted(set(p['sft_exclusion_ids'])|add);p['direct_source_ids']=sorted(set(p['direct_source_ids'])|{sid for q in new for sid in q['source_ids']});publish(DATA/'active_benchmark_protection_manifest.json',p)
    sf=lines(DATA/'research_serialization_previews.jsonl');conf=[r['metadata']['original_selected_payload_id'] for r in sf if set(r['metadata']['source_record_ids'])&add];publish(DOCS/'replacement_audit.json',{'additional_sft70_conflicts':conf,'extra_texts_encoded':len(extra),'device':device,'seconds':time.perf_counter()-start,'weights_sha256_before_after':before,'vectors_sha256':sha(DATA/'replacement_semantic_vectors.npy'),'new_rows':newrows,'quarantine_count':2,'active_count':180,'original_audit_sha256':sha(DOCS/'BENCHMARK_LEAKAGE_AUDIT.json')})
    return {'active':180,'quarantined':2,'new_drafts':2,'risk_counts':dict(collections.Counter(r['risk'] for r in rows)),'additional_sft70_conflicts':len(conf)}
if __name__=='__main__':print(canonical(run()).decode())
