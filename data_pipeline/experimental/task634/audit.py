"""Read all70 exact selected payloads and historical exposure; no training export."""
import re,unicodedata,subprocess,sys,collections,itertools
from .common import *
from llm_finetuning_serving.finetune.data_preprocessing import parse_sample
from data_pipeline.experimental.task631.guard import BASELINE,frozen_check

def normalized(t):return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',t).casefold()))
def shingles(t):
    a=normalized(t).split();return {' '.join(a[i:i+5]) for i in range(max(1,len(a)-4))}
def similarity(a,b):
    aa=shingles(a);bb=shingles(b);return len(aa&bb)/len(aa|bb) if aa|bb else 0

def payloads():
    inv=read(ROOT/'docs/task73_remediation/v2/task630b_finalization/accepted_inventory.json')
    if digest(inv['bindings'])!=inv['binding_digest']:raise ContractError('70 binding digest')
    rows=[];art={p:lines(ROOT/p) for p in {b['payload_artifact'] for b in inv['bindings']}}
    for b in inv['bindings']:
        match=[r for r in art[b['payload_artifact']] if r['review_record'].get('selected_payload_id',r['review_record'].get('selected_candidate_id'))==b['selected_payload_id']]
        if len(match)!=1:raise ContractError('ambiguous selected candidate')
        r=match[0];p=r.get('selected_payload',r.get('frozen_selected_candidate',{}).get('candidate_payload'))
        if digest(p)!=b['selected_payload_sha256']:raise ContractError('70 payload SHA')
        rows.append((b,p))
    return inv,rows

def question(p):
    return p.get('question',p.get('proposed_question',''))

def evidence_ids(p):
    result=set(p.get('evidence_unit_ids',[]))
    def walk(x):
        if isinstance(x,dict):
            if isinstance(x.get('evidence_id'),str):result.add(x['evidence_id'])
            for v in x.values():walk(v)
        elif isinstance(x,list):
            for v in x:walk(v)
    walk(p);return sorted(result)

def quote_bindings(p,c):
    checks=[]
    def walk(x):
        if isinstance(x,dict):
            if {'quote','source_record_id','source_span','source_sha256'}<=set(x):
                sid=x['source_record_id'];sp=x['source_span'];src=c['sources'].get(sid);quote=x['quote']
                checks.append({'source_id':sid,'span':sp,'source_hash_match':bool(src and src['source_hash']==x['source_sha256']),'exact_quote_match':bool(src and 0<=sp['start']<sp['end']<=len(src['text']) and src['text'][sp['start']:sp['end']]==quote)})
            for v in x.values():walk(v)
        elif isinstance(x,list):
            for v in x:walk(v)
    walk(p);return checks

def historical_texts():
    records=[];catalog=[]
    base=ROOT/'llm_finetuning_serving/data_processing'
    for name in ['sft_dataset.jsonl','sft_dataset_clean.jsonl','sft_train.jsonl','sft_val.jsonl']:
        path=base/name
        if not path.exists():continue
        data=lines(path);catalog.append({'path':str(path.relative_to(ROOT)),'sha256':sha(path),'count':len(data)})
        for i,row in enumerate(data):
            try:s=parse_sample(row);records.append({'kind':'SFT_V1','id':name+':'+str(i+1),'question':s.question,'answer':s.answer})
            except ValueError:records.append({'kind':'SFT_V1_UNPARSED','id':name+':'+str(i+1),'question':'','answer':canonical(row).decode()})
    qpath=ROOT/'data_pipeline/data/v2/experiments/task632/freeze/e858f5685f54fa3e4af52b2f2064dce0550c760199694ce1b7f748a6c749475a/approved_development.jsonl'
    for q in lines(qpath):records.append({'kind':'DEVELOPMENT','id':q['question_id'],'question':q['question'],'answer':q.get('reference_answer_proposal',q.get('reference_answer',''))})
    requests=lines(ROOT/'data_pipeline/data/v2/experiments/task633/requests.jsonl')
    # Read actual imported outputs, not only a technical summary.
    candidates=list((FINAL/'raw').rglob('generation_outputs.jsonl'))
    if not candidates:candidates=[p for p in (FINAL/'raw').rglob('*.jsonl') if 'output' in p.name or 'result' in p.name]
    for path in candidates:
        rr=lines(path)
        if len(rr)==144 and 'inference' in rr[0]:
            for r in rr:records.append({'kind':'ACTUAL_GENERATION','id':r['request_id'],'question':'','answer':r['inference']['raw_text']})
            catalog.append({'path':str(path.relative_to(ROOT)),'sha256':sha(path),'count':len(rr)})
    bench=ROOT/'tests/benchmarks/benchmark_150_questions.json';obj=read(bench)
    def descend(x):
        if isinstance(x,dict):
            if isinstance(x.get('question'),str):records.append({'kind':'HISTORICAL_BENCHMARK','id':str(x.get('id',x.get('question_id',len(records)))),'question':x['question'],'answer':str(x.get('answer',x.get('expected_answer','')))})
            else:
                for v in x.values():descend(v)
        elif isinstance(x,list):
            for v in x:descend(v)
    descend(obj);catalog.append({'path':str(bench.relative_to(ROOT)),'sha256':sha(bench),'question_records':sum(r['kind']=='HISTORICAL_BENCHMARK' for r in records)})
    catalog.append({'path':str(qpath.relative_to(ROOT)),'sha256':sha(qpath),'count':24})
    return records,catalog,requests

def run():
    c=load_contract();inv,selected=payloads();history,catalog,requests=historical_texts();ex=read(FINAL/'protected_exposure_inventory.json')
    target=set(ex['development_target_source_ids']);exposed=set(ex['development_model_input_source_ids']);hold=set(ex['existing_holdout_source_ids']);holdobj=read(ROOT/'data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')
    if not set(holdobj['original_414_ids'])<=set(holdobj['minimum_accepted_423_ids'])<=hold or list(map(len,[holdobj['original_414_ids'],holdobj['minimum_accepted_423_ids'],hold]))!=[414,423,437]:raise ContractError('holdout closure drift')
    histindex=collections.defaultdict(list)
    for r in history:
        if r['question']:histindex[normalized(r['question'])].append(r)
    # Inverted shingle index computes every possible lexical hit, with no top-N cutoff.
    inverted=collections.defaultdict(set);hs=[]
    for i,r in enumerate(history):
        ss=shingles(r['question']);hs.append(ss)
        for s in ss:inverted[s].add(i)
    rows=[]
    for b,p in selected:
        ids=set(p['source_record_ids']);deps=set(p.get('dependency_source_ids',[]));known=ids|deps
        source_checks=[]
        for sid in sorted(known):source_checks.append({'source_id':sid,'admitted':sid in c['sources'],'canonical_source_sha256':c['sources'][sid]['source_hash'] if sid in c['sources'] else None})
        evidence=[]
        for eid in evidence_ids(p):
            u=c['evidence'].get(eid);evidence.append({'id':eid,'exists':u is not None,'source_declared':bool(u and u['span']['source_id'] in known),'canonical_span':u['span'] if u else None})
        exact=histindex.get(normalized(question(p)),[]);hits=set();ss=shingles(question(p))
        for s in ss:hits|=inverted.get(s,set())
        near=[]
        for j in hits:
            score=len(ss&hs[j])/len(ss|hs[j]) if ss|hs[j] else 0
            if score>=.7:near.append({'kind':history[j]['kind'],'id':history[j]['id'],'jaccard_5word':score})
        peer=[{'id':bb['selected_payload_id'],'question_exact':normalized(question(pp))==normalized(question(p)),'jaccard_5word':similarity(question(p),question(pp))} for bb,pp in selected if bb['selected_payload_id']!=b['selected_payload_id'] and similarity(question(p),question(pp))>=.7]
        # No chat serialization or inference labels are fabricated for these research payloads.
        row={'selected_payload_id':b['selected_payload_id'],'cohort':b['cohort'],'selected_payload_sha256':b['selected_payload_sha256'],'payload_hash_verified':True,'original_candidate_id':b['original_candidate_id'],
          'source_checks':source_checks,'evidence_unit_checks':evidence,'question_nonempty':bool(question(p).strip()),'answer_nonempty':bool(p['proposed_answer'].strip()),
          'declared_sources':sorted(ids),'declared_dependencies':sorted(deps),'source_provenance':'PINNED_ADMITTED_SNAPSHOT' if all(x['admitted'] for x in source_checks) else 'UNRESOLVED',
          'historical_exposure_preserved':p.get('historical_exposure','NOT_ANNOTATED_IN_SCHEMA'),'legal_content':{'status':'SOURCE_BOUND_AI_AUDIT_NOT_SEMANTIC_APPROVAL','actors':p.get('actors','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'conditions':p.get('conditions','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'exceptions':p.get('exceptions','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'quantities':p.get('quantities','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'logical_relations':p.get('logical_relations','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'required_facets':p.get('required_content_facets','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'previous_screen':p.get('bounded_semantic_screening_status'),'current_law_verified':False},
          'evidence_grounding':'CANONICAL_UNITS_BOUND_SEMANTIC_SUFFICIENCY_REVIEW_REQUIRED' if evidence and all(x['exists'] and x['source_declared'] for x in evidence) else 'BINDING_ISSUE',
          'quote_bindings':quote_bindings(p,c), 'citation_correctness':'SOURCE_UNIT_REFERENCES_AUDITED_NO_APPROVED_CHAT_LABEL_SERIALIZATION','schema_compliance':'RESEARCH_PAYLOAD_HASH_BOUND_NOT_TRAINING_JSON_SCHEMA',
          'answerability':{'strategy':p['answer_strategy'],'clarification_required':p.get('clarification_required','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'review':'NO_NEW_SEMANTIC_AUTHORITY'},
          'exact_question_matches':[{'kind':r['kind'],'id':r['id']} for r in exact], 'near_question_matches':near,'candidate_peer_matches':peer,
          'known_dev_target_overlap':sorted(known&target),'known_context_exposure_overlap':sorted(known&exposed),'known_holdout_overlap':sorted(known&hold),
          'question_leakage':'FLAGGED_FOR_REVIEW' if exact or near else 'NO_KNOWN_LEXICAL_MATCH_NOT_SEMANTIC_CLEARANCE','answer_leakage':'UNRESOLVED_SOURCE_QUOTE_OVERLAP_IS_NOT_QUESTION_LEAKAGE',
          'alias_dependency_semantic_closure':'UNKNOWN','review_status_preserved':p.get('review_status','NOT_ANNOTATED_IN_THIS_PAYLOAD_SCHEMA'),'approval_authority':b['authenticated_approval'],'accepted_for':b['accepted_for'],
          'training_export_eligible':False,'train_ready':False,'release_blockers':['APPROVED_CHAT_PAYLOAD_AUTHORITY','BENCHMARK_CLOSURE','SEMANTIC_NEARDUP_REVIEW','STRICT_TRAINING_GATE','REAL_TOKEN_MASK_AUDIT']}
        if b['training_export_eligible'] is not False or p['training_export_eligible'] is not False:raise ContractError('unexpected authority')
        rows.append(row)
    write(DOCS/'SFT_V2_CANDIDATE_AUDIT.jsonl',b''.join(canonical(r)+b'\n' for r in rows))
    all_sft_sources={x for _,p in selected for x in p['source_record_ids']+p.get('dependency_source_ids',[])}
    priorfamilies={c['sources'][sid]['document_id'] for sid in exposed};frame=[]
    # Explicit conservative reservation: known holdout/dev contexts stay protected and all accepted70 sources are excluded from the new authoring queue.
    for sid,s in sorted(c['sources'].items()):
        frame.append({'source_id':sid,'source_hash':s['source_hash'],'domain':s['domain'],'document_family':s['document_id'],'known_holdout':sid in hold,'dev_target':sid in target,'dev_model_input_exposed':sid in exposed,'sft70_source_exposed':sid in all_sft_sources,'dev_family_exposed':s['document_id'] in priorfamilies,'dependency_literals':s['dependencies'],'closure':'UNKNOWN','student_life_relevance':'REQUIRES_HUMAN_SCREEN','reservation_eligible':not bool({sid}&(hold|exposed|all_sft_sources)) and len(s['text'])>=80})
    write(DATA/'source_sampling_frame.jsonl',b''.join(canonical(r)+b'\n' for r in frame))
    types=['DIRECT_FACTUAL','RIGHTS_OBLIGATIONS','CONDITIONS','EXCEPTIONS','MULTI_CLAUSE','MULTI_SOURCE','PRACTICAL','NUMERIC_TEMPORAL','CLARIFICATION','UNANSWERABLE']
    slots=[];reserved=[]
    for domain in ['labor','education','housing']:
        pool=[r for r in frame if r['domain']==domain and r['reservation_eligible']];counts=collections.Counter();pool.sort(key=lambda r:digest(['task634-seed42',r['source_id']]))
        # Balance families where possible, without reclassifying an ineligible source or pretending legal relevance.
        for i in range(60):
            options=sorted(pool,key=lambda r:(counts[r['document_family']],digest(['task634-seed42',r['source_id']])))
            chosen=options[0] if options else None
            if chosen:pool.remove(chosen);counts[chosen['document_family']]+=1;reserved.append(chosen['source_id'])
            slots.append({'slot_id':f'BENCH634-{domain}-{i+1:03d}','domain':domain,'planned_question_type':types[i%10],'planned_subset':'REPRESENTATIVE' if i<40 else 'CHALLENGE','source_reservation':chosen,'question':None,'reference_answer':None,'status':'AUTHORING_SLOT_NOT_BENCHMARK_CANDIDATE','multi_source_additional_component':'MUST_BE_RESERVED_AND_REVIEWED_BEFORE_AUTHORING' if types[i%10]=='MULTI_SOURCE' else None})
    publish(DATA/'benchmark_authoring_queue.json',{'version':'task634-authoring-frame-1','slots':slots,'target':180,'candidate_count':0,'seed':42,'question_independence':'NOT_ESTABLISHED'})
    protection={'version':'task634-protection-reservation-1','scope':'CONSERVATIVE_SOURCE_RESERVATION_NOT_GOLD_OR_COMPLETE_CLOSURE','benchmark_reserved_source_ids':sorted(set(reserved)),'existing_holdout_ids':sorted(hold),'development_exposed_ids':sorted(exposed|target),'sft_exclusion_ids':sorted(hold|exposed|target|set(reserved)), 'slot_bindings_sha256':sha(DATA/'benchmark_authoring_queue.json'),'source_frame_sha256':sha(DATA/'source_sampling_frame.jsonl'),'corpus_hash':c['corpus_hash'],'aliases_dependencies_semantic_descendants':'UNRESOLVED_REVIEW_REQUIRED','prohibits_new_sft_candidates':True,'allows_training':False,'retrieval_corpus_removal':False,'question_reference_freeze':'NOT_CREATED_NO_QUESTIONS'}
    publish(DATA/'benchmark_protection_manifest.json',protection)
    result={'version':'task634-leakage-audit-1','holdout_counts':[414,423,437],'holdout_nested':True,'sft70_payload_hashes':70,'sft70_direct_dependency_dev_target_overlap':sum(bool(r['known_dev_target_overlap']) for r in rows),'sft70_context_source_exposure_overlap':sum(bool(r['known_context_exposure_overlap']) for r in rows),'sft70_known_holdout_overlap':sum(bool(r['known_holdout_overlap']) for r in rows),'sft70_exact_question_flagged':sum(bool(r['exact_question_matches']) for r in rows),'sft70_near_question_flagged':sum(bool(r['near_question_matches']) for r in rows),'historical_catalog':catalog,'historical_text_counts':dict(collections.Counter(r['kind'] for r in history)), 'generation_requests':len(requests),'actual_outputs_scanned':sum(r['kind']=='ACTUAL_GENERATION' for r in history),'dev_target_sources':len(target),'model_input_exposed_sources':len(exposed),'all_document_families':len({r['document_family'] for r in frame}),'exposed_document_families':len(priorfamilies),'unexposed_document_families':sorted({r['document_family'] for r in frame}-priorfamilies),'reservation_eligible_by_domain':dict(collections.Counter(r['domain'] for r in frame if r['reservation_eligible'])),'reserved_by_domain':dict(collections.Counter(r['domain'] for r in frame if r['source_id'] in reserved)),'reserved_families':dict(collections.Counter(c['sources'][s]['document_id'] for s in reserved)),'unfilled_slots':sum(s['source_reservation'] is None for s in slots),'benchmark_candidate_count':0,'benchmark_question_semantic_independence':'NOT_ESTABLISHED_NO_QUESTIONS','semantic_near_duplicates':'UNKNOWN_HUMAN_OR_VALIDATED_SEMANTIC_REVIEW_REQUIRED','source_alias_resolution':'UNKNOWN_FULL_ALIAS_CLOSURE_NOT_CERTIFIED','source_quote_answer_overlap':'NOT_AUTOMATIC_QUESTION_LEAKAGE','training_export_eligible':False,'new_sft_candidates':0}
    publish(DATA/'leakage_base.json',result)
    legacy=frozen_check(ROOT)
    cmd=[sys.executable,'-B','-m','data_pipeline.utils.validate_gold_annotations_v2','--require-gold-ready'];p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    write(DOCS/'logs/strict_training_gate.log',(p.stdout+p.stderr).encode())
    from data_pipeline.schemas.gold_annotation_v2 import load_context
    from data_pipeline.experimental.task633.finetuning import approved_data
    def probe(fn):
        try:fn();return {'status':'UNEXPECTED_OPEN'}
        except Exception as e:return {'status':'BLOCKED','exception_type':type(e).__name__,'error':str(e)}
    gates={'strict_legacy':legacy,'training_gate_cli':{'command':cmd,'exit_code':p.returncode},'semantic_loader':probe(load_context),'task633_approved_data_entrypoint':probe(lambda:approved_data(DOCS/'NO_RELEASE.json','0'*64,None)), 'historical_training_entrypoint':{'path':'llm_finetuning_serving/finetune/train_llama.py','status':'LEGACY_V1_DIFFERENT_POLICY_NOT_A_V2_APPROVAL_ENTRYPOINT','executed':False,'reason':'does not route through Task633 semantic Gold loader; never substitute for blocked v2 gate'},'external_groups':read(ROOT/BASELINE)['external_artifacts'],'new_training_gate':'BLOCKED_NO_APPROVED_RELEASE_NO_MIGRATION_AUTHORITY_NO_CUDA_BACKWARD','actual_training_executed':False}
    if p.returncode==0 or gates['semantic_loader']['status']!='BLOCKED':raise ContractError('unexpected gate transition')
    publish(DOCS/'training_blockers.json',gates)
    # Audit catalog proves actual reads and hashes, not semantic certification of every historical artifact.
    relevant=[]
    for folder in [ROOT/'docs/task73_remediation/v2/task633b/finalization_v1',PARENT,FINAL,HRDATA]:
        for path in sorted(folder.rglob('*')):
            if path.is_file():
                raw=path.read_bytes();relevant.append({'path':str(path.relative_to(ROOT)),'sha256':sha(path),'bytes':len(raw),'read_scope':'FULL_BYTES; relevant reports/structured fields parsed by implementation'})
    publish(DOCS/'input_read_catalog.json',{'files':relevant,'count':len(relevant),'not_a_semantic_endorsement':True})
    return {k:v for k,v in result.items() if k not in ['historical_catalog','reserved_families']}
if __name__=='__main__':print(canonical(run()).decode())
