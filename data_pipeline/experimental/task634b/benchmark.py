"""Actual snapshot-bound drafts, conservative reservation, no human authority."""
import re,collections
from .common import *
from .authoring import PLANS,EXTRA

def source(c,family,article):
    found=[s for s in c['sources'].values() if s['document_id']==family and str(s['article_number'])==str(article) and ('ANNEX' in s['source_id'] if family.startswith('TT_') else True)]
    if len(found)!=1:raise ContractError(f'ambiguous/missing article {family} {article}')
    return found[0]

def select(c,s,clauses):
    units=c['by_source'][s['source_id']]
    if not clauses:return [next(u for u in units if u['type']=='ARTICLE')]
    result=[]
    for n in clauses:
        found=[u for u in units if u['type']=='CLAUSE' and str(u.get('clause_id','')).endswith('CLAUSE-'+str(n))]
        if len(found)!=1:raise ContractError(f'missing exact clause {s["source_id"]} {n}')
        result.extend(found)
    return result

def dependencies(c,s):
    out=[]
    for d in s['dependencies']:
        nums=re.findall(r'Điều\s+(\d+)',d['literal'])
        matches=[x for x in c['sources'].values() if x['document_id']==s['document_id'] and str(x['article_number']) in nums and ('ANNEX' in x['source_id'])==('ANNEX' in s['source_id'])]
        out.append({**d,'same_document_candidate_source_ids':sorted(x['source_id'] for x in matches),'resolution':'LEXICAL_CANDIDATE_NOT_SEMANTIC_CLOSURE' if len(matches)==1 else 'UNKNOWN'})
    return out

def validate(q,c):
    p={k:v for k,v in q.items() if k!='payload_digest'}
    if digest(p)!=q['payload_digest']:raise ContractError('draft payload digest')
    if q['review_status']!='AI_DRAFT' or q['is_gold'] or q['training_export_eligible'] or q['reviewer_provenance'] is not None:raise ContractError('draft authority')
    for f in ['question','reference_answer','required_answer_facets','canonical_evidence_ids','conditions','exceptions','applicable_actors','numerical_temporal_requirements','dependency_closure','source_exposure']:
        if not q.get(f):raise ContractError('missing '+f)
    for b in q['evidence']:
        u=c['evidence'].get(b['id']);s=c['sources'].get(b['span']['source_id'])
        if not u or not s or b['span']!=u['span'] or b['quote']!=s['text'][b['span']['start']:b['span']['end']]:raise ContractError('evidence bytes/bounds/hash')
    if q['question_type']=='MULTI_SOURCE' and len(q['source_ids'])<2:raise ContractError('false multisource')
    if q['canonical_evidence_ids']!=[b['id'] for b in q['evidence']]:raise ContractError('evidence inventory')
    return True

def build():
    prior();c=load_contract()
    exposure={r['source_id']:r for r in lines(ROOT/'data_pipeline/data/v2/experiments/task634/source_legacy_exposure.jsonl')}
    protected=read(FINAL/'protected_exposure_inventory.json');hold=set(protected['existing_holdout_source_ids']);dev=set(protected['development_model_input_source_ids']);target=set(protected['development_target_source_ids'])
    known_train_families={r['document_family'] for r in exposure.values() if r['legacy_training_source_exposed']}
    cards=read(ROOT/'data_pipeline/data/v2/experiments/task634/benchmark_authoring_queue.json')['slots']
    all_sft={sid for r in lines(ROOT/'docs/task73_remediation/v2/task634/SFT_V2_CANDIDATE_AUDIT.jsonl') for sid in r['declared_sources']+r['declared_dependencies']}
    result=[]
    for p in PLANS:
        bindings=[(source(c,p['family'],p['article']),p['clauses'])]
        if p['question_type']=='MULTI_SOURCE':bindings += [(source(c,f,a),cl) for f,a,cl in EXTRA.get((p['domain'],p['family'],p['article']),[])]
        ev=[];sources={};deps=[]
        for s,cl in bindings:
            sources[s['source_id']]=s
            for u in select(c,s,cl):ev.append({'id':u['id'],'span':u['span'],'quote':s['text'][u['span']['start']:u['span']['end']],'kind':u['type']})
            deps += [{'from_source_id':s['source_id'],**d} for d in dependencies(c,s)]
        ids=sorted(sources);known_deps={x for d in deps for x in d['same_document_candidate_source_ids']};allids=set(ids)|known_deps
        ex={'known_training_source_exposure':sorted(allids&{sid for sid,r in exposure.items() if r['legacy_training_source_exposed']}),
            'known_validation_source_exposure':sorted(allids&{sid for sid,r in exposure.items() if r['legacy_validation_source_exposed']}),
            'development_model_input_exposure':sorted(allids&dev),'development_target_exposure':sorted(allids&target),
            'sft70_source_exposure':sorted(allids&all_sft),'holdout437_overlap':sorted(allids&hold),
            'training_family_exposure':sorted({c['sources'][sid]['document_id'] for sid in allids}&known_train_families),
            'question_reference_exposure':'PENDING_ACTUAL_SEMANTIC_AUDIT','external_pretraining_exposure':'UNKNOWN',
            'scope':'local SFTv1 raw/clean/train/val, dev inputs, SFT70, known holdouts; unresolved aliases/dependencies remain UNKNOWN'}
        ex['provisional_stratum']='KNOWN_TRAIN_SOURCE' if ex['known_training_source_exposure'] else ('KNOWN_DEV_INPUT_SOURCE' if ex['development_model_input_exposure'] else 'NO_KNOWN_TRAIN_OR_DEV_SOURCE_MATCH_SCOPED_ONLY')
        ex['provisional_source_unseen_challenge']=not bool(ex['known_training_source_exposure'] or ex['development_model_input_exposure'] or ex['training_family_exposure'])
        text='\n'.join(b['quote'] for b in ev)
        def excerpts(pattern):return [b['id'] for b in ev if re.search(pattern,b['quote'],re.I)]
        q={'version':'task634b-ai-draft-1','question_id':'BENCH634B-'+digest([p['domain'],p['question'],ids])[:24],
           'domain':p['domain'],'question_type':p['question_type'],'question':p['question'],
           'reference_answer':p['answer_summary']+'\n\nĐối chiếu nguyên văn snapshot:\n'+'\n\n'.join(f'[{i+1}] {b["span"]["source_id"]}\n{b["quote"]}' for i,b in enumerate(ev)),
           'answer_summary':p['answer_summary'],'answerability':p['question_type'] if p['question_type'] in ['CLARIFICATION','UNANSWERABLE'] else 'ANSWERABLE',
           'canonical_evidence_ids':[b['id'] for b in ev],'evidence':ev,'source_ids':ids,
           'evidence_role':'SUPPORT' if p['question_type'] not in ['CLARIFICATION','UNANSWERABLE'] else 'CLARIFICATION_OR_ABSTENTION_RATIONALE_NOT_PROOF_OF_PRIVATE_FACT',
           'required_answer_facets':[{'facet':p['answer_summary'],'evidence_ids':[b['id'] for b in ev],'status':'AI_PROPOSED_REVIEW_REQUIRED'},
              {'facet':'Giữ đúng chủ thể, phần dẫn nhập, điều kiện, ngoại lệ và các số liệu trong trích dẫn; chỉ kết luận trong snapshot.','evidence_ids':[b['id'] for b in ev],'status':'AI_PROPOSED_REVIEW_REQUIRED'}],
           'conditions':{'status':'AI_PROPOSED_EXACT_EXCERPTS_REVIEW_REQUIRED','evidence_ids':excerpts('nếu|khi |trường hợp|điều kiện|phải ')},
           'exceptions':{'status':'AI_PROPOSED_EXACT_EXCERPTS_REVIEW_REQUIRED','evidence_ids':excerpts('trừ |ngoại lệ|không áp dụng|thỏa thuận khác|thoả thuận khác')},
           'applicable_actors':{'status':'AI_PROPOSED_REVIEW_REQUIRED','proposal':{'labor':'người lao động, người sử dụng lao động; các chủ thể cụ thể trong câu hỏi và nguồn','education':'sinh viên, cơ sở đào tạo, người có thẩm quyền theo nguồn','housing':'các bên giao dịch, chủ sở hữu, người thuê hoặc người sử dụng theo nguồn'}[p['domain']],'evidence_ids':[b['id'] for b in ev]},
           'numerical_temporal_requirements':{'status':'LITERAL_SCREEN_NOT_COMPLETE_SEMANTIC_ANNOTATION','literals':sorted(set(re.findall(r'\d+(?:[.,/]\d+)*(?:\s*(?:ngày|tháng|năm|giờ|%|đồng|tín chỉ))?',text))), 'evidence_ids':excerpts(r'\d|thời hạn|một|hai|ba')},
           'alternative_supporting_evidence':{'status':'UNKNOWN_REVIEW_REQUIRED','proposed_ids':[],'reason':'No alternate legal sufficiency inferred from nested or overlapping spans.'},
           'dependency_closure':{'status':'UNKNOWN_REQUIRES_LEGAL_REVIEW','literal_links':deps,'same_document_candidate_ids':sorted(known_deps),'cross_document_aliases_amendments':'UNKNOWN','parent_source_ids':ids},
           'source_exposure':ex,'source_snapshots':[{k:s[k] for k in ['source_id','source_hash','document_id','title','text']} for s in sources.values()],
           'source_card_ids_considered':[x['slot_id'] for x in cards if x['source_reservation'] and x['source_reservation']['source_id'] in ids],
           'provenance':{'author':'AI_ASSISTANT','method':'authored natural question and summary; exact admitted clause bindings; no retrieval scores used','corpus_hash':c['corpus_hash'],'parent_adjudication_pin':PARENT_PIN,'current_law_verified':False},
           'review_status':'AI_DRAFT','reviewer_provenance':None,'is_gold':False,'training_export_eligible':False,'expert_review_required':True}
        q['payload_digest']=digest(q);validate(q,c);result.append(q)
    if len(result)!=180 or len({q['question_id'] for q in result})!=180:raise ContractError('draft inventory')
    write(DATA/'benchmark_candidates.jsonl',b''.join(canonical(q)+b'\n' for q in result))
    direct={sid for q in result for sid in q['source_ids']};dep_ids={sid for q in result for sid in q['dependency_closure']['same_document_candidate_ids']}
    disposition=[{'slot_id':x['slot_id'],'source_id':x['source_reservation']['source_id'] if x['source_reservation'] else None,'full_source_read':bool(x['source_reservation']),
                  'disposition':'USED_IN_ACTUAL_QUESTION' if x['source_reservation'] and x['source_reservation']['source_id'] in direct else 'REPLACED_WITH_TOPIC_SPECIFIC_ADMITTED_SOURCE',
                  'reason':'Authored evidence-bound student-life questions; no mandatory one-card-one-question allocation. The original broad frame is preserved.'} for x in cards]
    publish(DATA/'source_card_disposition.json',{'all180_cards_read':len(cards)==180,'cards':disposition})
    old=read(ROOT/'data_pipeline/data/v2/experiments/task634/benchmark_protection_manifest.json')
    # Fixed point of literal same-document candidates; semantic completeness remains UNKNOWN.
    closure=set(direct|dep_ids);front=set(closure)
    while front:
        extra={sid for src in front for d in dependencies(c,c['sources'][src]) for sid in d['same_document_candidate_source_ids']}-closure
        closure|=extra;front=extra
    exclusion=set(old['sft_exclusion_ids'])|closure
    publish(DATA/'benchmark_protection_manifest.json',{'version':'task634b-conservative-reservation-1','candidate_dataset_sha256':sha(DATA/'benchmark_candidates.jsonl'),
      'parent_protection_sha256':sha(ROOT/'data_pipeline/data/v2/experiments/task634/benchmark_protection_manifest.json'),'direct_source_ids':sorted(direct),'literal_dependency_reservation_ids':sorted(closure-direct),
      'sft_exclusion_ids':sorted(exclusion),'semantic_closure':'UNKNOWN_REVIEW_AND_FREEZE_REQUIRED','allows_new_sft_candidates':False,'allows_training':False,'retrieval_corpus_removal':False})
    manifest={'version':'task634b-candidate-manifest-1','count':len(result),'dataset_sha256':sha(DATA/'benchmark_candidates.jsonl'),'ordered_payloads_digest':digest([q['payload_digest'] for q in result]),
      'by_domain':dict(collections.Counter(q['domain'] for q in result)),'by_type':dict(collections.Counter(q['question_type'] for q in result)),'by_answerability':dict(collections.Counter(q['answerability'] for q in result)),
      'direct_sources':len(direct),'literal_reserved_sources':len(closure),'technical_structural_validation_pass':len(result),'expert_review_required':len(result),'human_reviewed':0,'gold':0,'training_approved':0,
      'independence':'NOT_ESTABLISHED_AI_DRAFT; semantic and legal relevance review pending','corpus_hash':c['corpus_hash'],'cards_read':len(cards),'source_card_directly_used':sum(x['disposition']=='USED_IN_ACTUAL_QUESTION' for x in disposition)}
    publish(DATA/'benchmark_candidate_manifest.json',manifest);return manifest

if __name__=='__main__':print(canonical(build()).decode())
