"""Record supplied researcher selection decisions. No approval, export or training.
Default dry run; --write fresh destinations only; --reproduce read-only.
Digests: canonical JSON UTF-8, ensure_ascii=False, sort_keys=True, compact separators.
Payload hashes cover entire referenced A/B record; candidate identity digests remain separate.
"""
import sys,json,hashlib,csv,io,re,os,unicodedata
from pathlib import Path
from collections import Counter
from itertools import combinations
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
A='data_pipeline/data/v2/sft/task629a/';B='data_pipeline/data/v2/sft/task629b/'
AD='docs/task73_remediation/v2/task629a/';BD='docs/task73_remediation/v2/task629b/'
D='data_pipeline/data/v2/sft/task629b_finalization/';DOC='docs/task73_remediation/v2/task629b_finalization/'
ATTACHMENT='/Users/minhkhanhnguyen/.codex/attachments/b8b60830-2000-46e2-ba53-f78047325805/Pasted text.txt'
GROUPS={'KEEP_ORIGINAL':{1,3,5,7,8,9,13,14,17,18,20,21,22,23,25,26,30},'SELECT_REVISION':{2,4,11,15,16,19,24,27,28,29},'CONDITIONAL_SELECTION':{12},'EXCLUDE_FROM_PILOT':{6,10}}
TYPES=['ARTICLE_FULL','CLAUSE_SPECIFIC','POINT_SPECIFIC','MULTI_CLAUSE','CONDITIONS','EXCEPTIONS','RIGHTS_AND_OBLIGATIONS','CLARIFICATION','PRACTICAL_APPLICATION']
PINS={A+'task629a_manifest.json':'d710de054d23c04c083be571dd7140cbf1e66492c1fa01185f2a262c02e4c801',B+'task629b_manifest.json':'bc7a0eed92b94d3eb788d87808bb08e2c348db4221908d00c392c743de63a0b6'}
def read(p):return json.loads((ROOT/p).read_text())
def lines(p):return [json.loads(l) for l in (ROOT/p).read_text().splitlines()]
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def encode(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def norm(s):return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
def shingles(s):
 t=re.findall(r'\w+',norm(s));return {tuple(t[i:i+3]) for i in range(max(0,len(t)-2))}
def human_state():return {'human_content_review_status':'NOT_VERIFIED_BY_THIS_REQUEST','human_content_review_timestamp':None,'authenticated_approval_status':'NOT_PROVIDED','authenticated_reviewer_identity':None,'reviewer_signatures':[],'approval_receipts':[],'expert_review_status':'PENDING','independent_benchmark_review_status':'PENDING','release_eligible':False,'training_export_eligible':False}
def inputs():
 for p,pin in PINS.items():
  assert sha(p)==pin,p
  for key in ['input_sha256','artifact_sha256','implementation_sha256']:
   for f,h in read(p)[key].items():assert sha(f)==h,f
 for f,h in read(BD+'verification.json')['new_file_sha256'].items():assert sha(f)==h,f
 orig=lines(A+'pilot_sft_candidates.jsonl');reviews=lines(B+'pilot_ai_review_results.jsonl');rev=lines(B+'pilot_revision_proposals.jsonl')
 assert len(orig)==len(reviews)==30 and len(rev)==12
 for i,(o,r) in enumerate(zip(orig,reviews),1):assert o['candidate_id']==r['candidate_id'] and r['item_number']==i and o['question']==r['original_question'] and o['proposed_answer']==r['original_answer']
 rv={r['original_candidate_id']:r for r in rev};assert len(rv)==12
 src={}
 for o in orig:
  l=o['direct_source_lineage'][0]['source_location'];s=json.loads((ROOT/l['path']).read_text().splitlines()[l['line']-1]);rid=o['source_record_ids'][0]
  assert s['record_id']==rid and hashlib.sha256(s['full_content'].encode()).hexdigest()==o['direct_source_lineage'][0]['raw_utf8_sha256'];src[rid]=s
 return orig,rv,reviews,src

def sample12_proposal(o,parent,src):
 text=src['full_content']
 gaps=[
 ('learner_group','Bạn đang hỏi cho trẻ em học mẫu giáo, học sinh phổ thông, học viên cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông hay nhóm khác?','đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông'),
 ('institution_type','Cơ sở đang học thuộc loại hình nào, nếu bạn biết?','trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông'),
 ('geography_event','Khu vực nào bị ảnh hưởng, sự kiện là thiên tai, dịch bệnh hay bất khả kháng nào?','thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.'),
 ('authority_announcement','Đã có công bố của cơ quan có thẩm quyền về sự kiện đó chưa; nếu có, nội dung hoặc văn bản công bố là gì?','các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố;'),
 ('damage_extent','Bạn có thông tin về mức độ và phạm vi thiệt hại liên quan không?','tùy theo mức độ và phạm vi thiệt hại'),
 ('provincial_submission','Đã có thông tin UBND cấp tỉnh trình HĐND cấp tỉnh xem xét việc không thu học phí chưa?','Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí'),
 ('provincial_decision','HĐND cấp tỉnh đã có quyết định liên quan chưa; nếu có, quyết định áp dụng cho nhóm người học và khu vực nào?','Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định'),
 ('application_period','Bạn hỏi cho khoảng thời gian nào và quyết định, nếu có, nêu thời hạn áp dụng ra sao?','trong thời hạn nhất định')]
 ev=(o['optional_evidence']+o['required_evidence']+o['contextual_evidence']);eid=next(b['evidence_id'] for b in ev if b['quote']==text)
 mapped=[]
 for key,prompt,quote in gaps:
  start=text.index(quote);mapped.append({'gap':key,'clarification_prompt':prompt,'source_record_id':src['record_id'],'evidence_id':eid,'source_sha256':hashlib.sha256(text.encode()).hexdigest(),'source_span':{'start':start,'end':start+len(quote),'unit':'unicode_codepoint','end_exclusive':True},'quote':quote,'interpretation_status':'AI_PROPOSED_SOURCE_CONTEXT_NOT_LEGAL_DETERMINATION'})
 answer='Để đối chiếu phạm vi Điều 17 trong snapshot, bạn vui lòng làm rõ:\n'+'\n'.join('- '+x[1] for x in gaps)+'\nBạn chỉ cần cung cấp thông tin hoặc văn bản đang có; chưa biết mục nào thì có thể nói chưa rõ. Không cần tên, mã học sinh, địa chỉ cá nhân hoặc giấy tờ định danh. Chưa đủ dữ kiện để kết luận bạn thuộc hay không thuộc diện không thu học phí; đây chưa phải kết luận pháp luật hiện hành.'
 payload={'original_candidate_id':o['candidate_id'],'parent_revision_id':parent['revision_id'],'parent_revision_identity_sha256':parent['revision_digest'],'proposed_question':parent['proposed_question'],'proposed_answer':answer,'proposed_question_type':'CLARIFICATION','source_record_ids':o['source_record_ids'],'dependency_source_ids':[],'clarification_gap_evidence':mapped,'answer_strategy':'AI_PROPOSED_CLARIFICATION_NO_LEGAL_DETERMINATION'}
 return {**payload,'revision_id':'SFTV2-REV-'+digest(payload),'revision_digest':digest(payload),'identity_payload':payload,'original_payload_sha256':digest(o),'parent_revision_payload_sha256':digest(parent),'lineage':{k:o[k] for k in ['direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id','proposed_split_group']},'scope_note':'Loại hình cơ sở được hỏi để làm rõ, không đặt công lập là điều kiện chung cho mọi nhóm. Không suy bổ nghĩa vượt snapshot; đề xuất này vẫn cần human confirmation.','reason':'Bổ sung mức độ/phạm vi thiệt hại và bước UBND trình HĐND; hỏi mở loại hình/nhóm khác, không áp điều kiện công lập cho mẫu giáo hoặc GDTX; tách thời gian hỏi với thời hạn trong quyết định.','review_status':'HUMAN_CONFIRMATION_REQUIRED','selected':False,'semantic_status':'UNKNOWN_AI_PROPOSAL_NOT_GOLD',**human_state()}

def evidence_check(binding,sources,allowed_evidence):
 rid=binding['source_record_id'];assert rid in sources
 text=sources[rid]['full_content'];sp=binding['source_span'];assert 0<=sp['start']<sp['end']<=len(text)
 assert text[sp['start']:sp['end']]==binding['quote']
 assert hashlib.sha256(text.encode()).hexdigest()==binding['source_sha256']
 assert binding['evidence_id'] in allowed_evidence

def no_approval(r):
 for key,value in human_state().items():assert r[key]==value,(key,r.get(key))

def validate(decisions,selected,excluded,queue,proposal,orig,rv,sources):
 by={o['candidate_id']:o for o in orig};dec={d['original_candidate_id']:d for d in decisions}
 assert len(decisions)==len(dec)==30 and set(dec)==set(by)
 assert set.union(*GROUPS.values())==set(range(1,31)) and sum(map(len,GROUPS.values()))==30
 assert Counter(d['selection_decision'] for d in decisions)=={k:len(v) for k,v in GROUPS.items()}
 assert len(selected)==28 and len(excluded)==2 and len(queue)==1
 assert len({s['original_candidate_id'] for s in selected})==28
 assert len({s['selected_candidate_id'] for s in selected})==28
 assert {s['original_candidate_id'] for s in selected}.isdisjoint({s['original_candidate_id'] for s in excluded})
 for i,o in enumerate(orig,1):
  d=dec[o['candidate_id']];assert d['sample_number']==i and d['original_payload_sha256']==digest(o)
  no_approval(d)
  assert d['original_question']==o['question'] and d['original_answer']==o['proposed_answer'] and d['original_question_type']==o['primary_question_type']
  assert d['source_record_ids']==o['source_record_ids']
  if o['candidate_id'] in rv:
   v=rv[o['candidate_id']];assert d['available_revision_id']==v['revision_id'] and d['available_revision_payload_sha256']==digest(v)
   assert d['revised_question']==v['proposed_question'] and d['revised_answer']==v['proposed_answer'] and d['revised_question_type']==v['proposed_question_type']
  assert i in GROUPS[d['selection_decision']]
  assert d['human_content_review_status']=='NOT_VERIFIED_BY_THIS_REQUEST' and d['human_content_review_timestamp'] is None
  assert d['authenticated_reviewer_identity'] is None and d['authenticated_approval_status']=='NOT_PROVIDED'
  assert d['reviewer_signatures']==d['approval_receipts']==[] and not d['release_eligible'] and not d['training_export_eligible']
  if d['selection_decision']=='EXCLUDE_FROM_PILOT':
   assert d['selected_candidate_id'] is None and d['selected_payload_sha256'] is None
   x=next(x for x in excluded if x['original_candidate_id']==o['candidate_id']);assert x['original_payload']==o and x['available_revision_payload']==rv.get(o['candidate_id']) and not x['exclusion_reason_is_legal_error']
  else:
   s=next(s for s in selected if s['original_candidate_id']==o['candidate_id']);use=d['selection_decision']!='KEEP_ORIGINAL';payload=rv[o['candidate_id']] if use else o
   no_approval(s)
   assert s['selected_version']==d['selected_version']==('REVISION_TASK629B' if use else 'ORIGINAL_TASK629A')
   assert s['selection_condition_status']==d['selection_condition_status'] and s['review_conditions']==d['review_conditions']
   assert s['candidate_payload']==payload and s['selected_payload_sha256']==digest(payload)==d['selected_payload_sha256']
   assert s['selected_candidate_id']==d['selected_candidate_id']==(payload['revision_id'] if use else o['candidate_id'])
   assert s['question']==(payload['proposed_question'] if use else payload['question']) and s['answer']==payload['proposed_answer']
   assert s['question_type']==(payload['proposed_question_type'] if use else payload['primary_question_type'])
   assert not s['release_eligible'] and not s['training_export_eligible'] and s['human_content_review_timestamp'] is None
   for k in ['source_record_ids','direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id','proposed_split_group']:assert s[k]==o[k]
   assert s['dependency_source_ids']==o['dependency_source_ids']==[]
   ev=o['required_evidence']+o['optional_evidence']+o['contextual_evidence'];allowed={b['evidence_id'] for b in ev}
   if use:
    assert payload['revision_digest']==digest(payload['identity_payload']) and payload['revision_id']=='SFTV2-REV-'+payload['revision_digest']
    for k,v in payload['identity_payload'].items():assert payload[k]==v
    for c in payload['claim_evidence']:
     assert c['claim_text'] in s['answer']
     for b in c['evidence']:evidence_check(b,sources,allowed)
    for b in payload['clarification_context_evidence']:evidence_check(b,sources,allowed)
   else:
    for b in ev:evidence_check(b,sources,allowed)
  if i==12:assert d['selection_decision']=='CONDITIONAL_SELECTION' and d['review_conditions'] and d['selection_condition_status']=='HUMAN_CONFIRMATION_REQUIRED'
 p=read(A+'pilot_holdout_protection_set.json')
 assert set(p['original_414_ids'])<=set(p['minimum_accepted_423_ids'])<=set(p['protected_source_ids'])
 assert [len(p[k]) for k in ['original_414_ids','minimum_accepted_423_ids','protected_source_ids']]==[414,423,437]
 assert not set(sources)&set(p['protected_source_ids'])
 assert len(sources)==11 and set(rid for s in selected for rid in s['source_record_ids'])<=set(sources)
 assert queue[0]['original_candidate_id']==orig[11]['candidate_id'] and queue[0]['review_status']=='HUMAN_CONFIRMATION_REQUIRED'
 no_approval(queue[0]);no_approval(proposal)
 assert queue[0]['new_revision_proposal']==proposal and not queue[0]['new_revision_automatically_selected']
 assert queue[0]['selected_conditional_candidate_id']==rv[orig[11]['candidate_id']]['revision_id']
 assert proposal['revision_digest']==digest(proposal['identity_payload']) and proposal['revision_id']=='SFTV2-REV-'+proposal['revision_digest']
 assert proposal['parent_revision_id']==rv[orig[11]['candidate_id']]['revision_id'] and not proposal['selected']
 assert proposal['original_candidate_id']==orig[11]['candidate_id'] and proposal['source_record_ids']==orig[11]['source_record_ids'] and proposal['dependency_source_ids']==[]
 for k,v in proposal['identity_payload'].items():assert proposal[k]==v
 for b in proposal['clarification_gap_evidence']:evidence_check(b,sources,set(orig[11]['evidence_unit_ids']))
 return True

def duplicate_audit(selected):
 pairs=[]
 for a,b in combinations(selected,2):
  aq,bq=norm(a['question']),norm(b['question']);aa,ba=norm(a['answer']),norm(b['answer'])
  x,y=shingles(a['question']),shingles(b['question']);shared=len(x&y);jac=shared/len(x|y) if x|y else 0;cont=shared/min(len(x),len(y)) if x and y else 0
  near=jac>=.8 or cont>=.9
  if aq==bq or aa==ba or near:
   pairs.append({'a':a['selected_candidate_id'],'b':b['selected_candidate_id'],'a_original_id':a['original_candidate_id'],'b_original_id':b['original_candidate_id'],'normalized_exact_qa':aq==bq and aa==ba,'normalized_exact_question':aq==bq,'normalized_exact_answer':aa==ba,'raw_exact_answer':a['answer']==b['answer'],'near_question_candidate':near,'word3_jaccard':jac,'shorter_containment':cont,'finding':'REVIEW_REQUIRED_NO_AUTOMATIC_EXCLUSION','note':'Same answer/source does not prove duplicate objective. These are lexical candidates, not semantic findings.'})
 return {'normalization':'NFC/casefold/collapse whitespace; citation retained','near_method':'word3 Unicode shingles; Jaccard>=0.8 OR shorter containment>=0.9; no embeddings or semantic equivalence claim','candidate_count':len(selected),'possible_unordered_pairs':len(selected)*(len(selected)-1)//2,'distinct_raw_answers':len({s['answer'] for s in selected}),'raw_answer_repeated_occurrences_beyond_first':len(selected)-len({s['answer'] for s in selected}),'normalized_exact_qa_pairs':sum(p['normalized_exact_qa'] for p in pairs),'normalized_exact_question_pairs':sum(p['normalized_exact_question'] for p in pairs),'normalized_exact_answer_pairs':sum(p['normalized_exact_answer'] for p in pairs),'near_question_candidate_pairs':sum(p['near_question_candidate'] for p in pairs),'pairs':pairs,'automatic_exclusions':0,'semantic_leakage':'UNVERIFIED'}

def build():
 orig,rv,reviews,sources=inputs();byrev={r['candidate_id']:r for r in reviews};decisions=[];selected=[];excluded=[]
 attachment_sha=hashlib.sha256(Path(ATTACHMENT).read_bytes()).hexdigest()
 proposal=sample12_proposal(orig[11],rv[orig[11]['candidate_id']],sources[orig[11]['source_record_ids'][0]])
 conditions=['Xác nhận phạm vi nhóm người học và loại hình; không áp công lập cho mọi nhóm.','Xác nhận dữ kiện vùng/sự kiện/công bố, mức độ/phạm vi thiệt hại, UBND trình và HĐND quyết định, thời hạn.','Đọc và quyết định chấp nhận/sửa/không chọn proposal bổ sung; chưa tự thay B revision.']
 for i,o in enumerate(orig,1):
  cid=o['candidate_id'];rev=rv.get(cid);label=next(k for k,nums in GROUPS.items() if i in nums);use=label in {'SELECT_REVISION','CONDITIONAL_SELECTION'};payload=rev if use else o
  if use:assert rev is not None
  excluded_flag=label=='EXCLUDE_FROM_PILOT';sid=None if excluded_flag else (rev['revision_id'] if use else cid)
  selected_version=None if excluded_flag else 'REVISION_TASK629B' if use else 'ORIGINAL_TASK629A'
  rationale='Giữ phiên bản gốc theo lựa chọn người nghiên cứu.' if label=='KEEP_ORIGINAL' else 'Chọn revision6.29B theo lựa chọn người nghiên cứu.' if label=='SELECT_REVISION' else 'Ưu tiên revision6.29B có điều kiện; mẫu12 chưa hoàn tất kiểm duyệt.' if label=='CONDITIONAL_SELECTION' else 'Giảm trùng lặp nội dung hoặc mục tiêu huấn luyện theo quyết định người nghiên cứu; không kết luận nội dung pháp lý sai.'
  d={'sample_number':i,'original_candidate_id':cid,'original_payload_sha256':digest(o),'original_identity_digest':cid.removeprefix('SFTV2-'),'original_payload_digest_contract':'SHA256 entire immutable original JSON object, canonical JSON; different from candidate identity digest','original_question':o['question'],'original_answer':o['proposed_answer'],'original_question_type':o['primary_question_type'],'available_revision_id':rev['revision_id'] if rev else None,'available_revision_payload_sha256':digest(rev) if rev else None,'available_revision_identity_digest':rev['revision_digest'] if rev else None,'revised_question':rev['proposed_question'] if rev else None,'revised_answer':rev['proposed_answer'] if rev else None,'revised_question_type':rev['proposed_question_type'] if rev else None,'selected_candidate_id':sid,'selected_version':selected_version,'selected_payload_sha256':None if excluded_flag else digest(payload),'selection_decision':label,'decision_provenance':{'origin':'RESEARCHER_SUPPLIED_CURRENT_REQUEST','recorded_by':'AI_ASSISTANT','request_attachment_path':ATTACHMENT,'request_attachment_sha256':attachment_sha,'selection_identity_not_authenticated':True,'artifact_recorded_at':None,'timestamp_note':'Deterministic content omits wall clock; no human content-review timestamp supplied.'},'decision_rationale':rationale,'source_record_ids':o['source_record_ids'],'original_evidence_ids':o['evidence_unit_ids'],'revision_evidence_ids':sorted({b['evidence_id'] for c in rev['claim_evidence'] for b in c['evidence']}|{b['evidence_id'] for b in rev['clarification_context_evidence']}) if rev else [],'direct_source_lineage':o['direct_source_lineage'],'contextual_source_lineage':o['contextual_source_lineage'],'dependency_lineage':o['dependency_lineage'],'historical_exposure':o['historical_exposure'],'source_group_id':o['source_group_id'],'proposed_split_group':o['proposed_split_group'],'review_conditions':conditions if i==12 else [],'selection_condition_status':'HUMAN_CONFIRMATION_REQUIRED' if i==12 else 'NOT_SELECTED' if excluded_flag else 'NO_OUTSTANDING_SELECTION_CONDITION','selection_is_content_approval':False,**human_state()}
  decisions.append(d)
  if excluded_flag:
   excluded.append({**d,'original_payload':o,'available_revision_payload':rev,'exclusion_reason_is_legal_error':False});continue
  risk=byrev[cid]['risk_classification_proposal']
  item={'original_candidate_id':cid,'sample_number':i,'selected_candidate_id':sid,'selected_version':selected_version,'selected_payload_sha256':digest(payload),'candidate_payload':payload,'question':payload['proposed_question'] if use else payload['question'],'answer':payload['proposed_answer'],'question_type':payload['proposed_question_type'] if use else payload['primary_question_type'],'selection_decision':label,'selection_condition_status':d['selection_condition_status'],'review_conditions':d['review_conditions'],'source_record_ids':o['source_record_ids'],'dependency_source_ids':o['dependency_source_ids'],'risk_classification_proposal':risk,'domain':sources[o['source_record_ids'][0]]['domain'] if 'domain' in sources[o['source_record_ids'][0]] else None,'document_numbers':o['document_numbers'],'official_document_titles':o['official_document_titles'],'article_numbers':o['article_numbers'],'artifact_kind':'SELECTED_RESEARCH_CANDIDATE_NOT_TRAINING_SAMPLE',**human_state()}
  assert item['domain']==sources[o['source_record_ids'][0]]['domain']
  for k in ['direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id','proposed_split_group']:item[k]=o[k]
  selected.append(item)
 queue=[{'original_candidate_id':orig[11]['candidate_id'],'selected_conditional_candidate_id':rv[orig[11]['candidate_id']]['revision_id'],'selection_decision':'CONDITIONAL_SELECTION','review_status':'HUMAN_CONFIRMATION_REQUIRED','review_conditions':conditions,'new_revision_proposal':proposal,'new_revision_automatically_selected':False,**human_state()}]
 validate(decisions,selected,excluded,queue,proposal,orig,rv,sources)
 dup=duplicate_audit(selected)
 old_dist={t:sum(o['primary_question_type']==t for o in orig) for t in TYPES};new_dist={t:sum(s['question_type']==t for s in selected) for t in TYPES}
 unconditional=[s for s in selected if s['selection_decision']!='CONDITIONAL_SELECTION']
 statistics={'original_inventory':len(orig),'keep_original':sum(d['selection_decision']=='KEEP_ORIGINAL' for d in decisions),'select_revision_unconditional':sum(d['selection_decision']=='SELECT_REVISION' for d in decisions),'conditional_selection':len(queue),'excluded':len(excluded),'total_selected_including_conditional':len(selected),'selected_without_outstanding_selection_condition':len(unconditional),'selected_original_versions':sum(s['selected_version']=='ORIGINAL_TASK629A' for s in selected),'selected_revision_versions_including_conditional':sum(s['selected_version']=='REVISION_TASK629B' for s in selected),'human_content_approved_verified':0,'authenticated_approvals':0,'new_revision_proposals_not_selected':1,'distinct_selected_sources':len({rid for s in selected for rid in s['source_record_ids']})}
 quality={'statistics':statistics,'scope':'SNAPSHOT_ONLY_CANDIDATE_ONLY','selected_is_not_training_ready':True,'question_type_distribution':{'original':old_dist,'selected_including_conditional':new_dist,'selected_without_selection_condition':{t:sum(s['question_type']==t for s in unconditional) for t in TYPES}},'original_domain_distribution':dict(Counter(sources[o['source_record_ids'][0]]['domain'] for o in orig)),'domain_distribution':dict(Counter(s['domain'] for s in selected)),'original_document_distribution':dict(Counter(n for o in orig for n in o['document_numbers'])),'document_distribution':dict(Counter(n for s in selected for n in s['document_numbers'])),'original_A_risk_distribution':dict(Counter(o['risk_level'] for o in orig)),'proposed_risk_distribution':dict(Counter(s['risk_classification_proposal']['proposed_risk'] for s in selected)),'deduplication':dup,'protection':{'original':414,'accepted':423,'effective':437,'unchanged':True,'violations':0,'new_sources':0,'new_dependencies':0,'scope':'declared pilot lexical/source guard only; semantic leakage UNVERIFIED'},'split_group_integrity':{'preserved':True,'assigned_splits':0,'groups':dict(Counter(s['source_group_id'] for s in selected))},'source_span_evidence_checks':'PASS_EXACT_SLICES_HASHES_AND_PINNED_EVIDENCE_IDS','scope_logic_review':'Previously reviewed A/B pair-specific dimensions retained; selected payload hashes unchanged. Sample12 source-first focused gap review adds unselected proposal. Traceability is not a semantic entailment proof.','semantic_free_text_capability':'NOT_VERIFIED','human_content_review':'NOT_VERIFIED_BY_THIS_REQUEST','authenticated_approval':'NOT_PROVIDED','expert_review':'PENDING','independent_benchmark_review':'PENDING','release_eligible':False,'training_export':'BLOCKED','new_findings':'Sample12 gap additions require human confirmation; duplicate candidates remain REVIEW_REQUIRED, no exclusions beyond06/10.'}
 def jl(xs):return ''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in xs).encode()
 out={D+'researcher_selection_decisions.jsonl':jl(decisions),D+'selected_pilot_candidates.jsonl':jl(selected),D+'excluded_pilot_candidates.jsonl':jl(excluded),D+'conditional_review_queue.jsonl':jl(queue),D+'pilot_selection_quality_report.json':encode(quality)}
 # Source-first focused review: all source and Q/A versions printed without abridgement.
 o=orig[11];parent=rv[o['candidate_id']];source=sources[o['source_record_ids'][0]]
 focused=['# Mẫu12 — Focused review, chờ xác nhận','Trạng thái: CONDITIONAL_SELECTION / HUMAN_CONFIRMATION_REQUIRED. Phiên bản đang chọn có điều kiện vẫn là B revision; đề xuất mới chưa tự được chọn.',f"Original ID: {o['candidate_id']}",f"B revision ID: {parent['revision_id']}",f"New proposal ID: {proposal['revision_id']}",'## Nguồn snapshot nguyên văn','```text',source['full_content'],'```','## Original Task6.29A — nguyên văn','**Question**',o['question'],'**Answer**',o['proposed_answer'],'## Revision Task6.29B — nguyên văn','**Question**',parent['proposed_question'],'**Answer**',parent['proposed_answer'],'## Đề xuất mới — chưa chọn, chưa phê duyệt','**Question**',proposal['proposed_question'],'**Answer**',proposal['proposed_answer'],'## Vì sao cần bổ sung',proposal['reason'],'## Phạm vi được bảo toàn','- Trẻ em học mẫu giáo; học sinh phổ thông công lập; học viên cơ sở GDTX theo chương trình GDPT. Không tự kéo từ “công lập” thành điều kiện chung cho mẫu giáo hoặc GDTX. Hỏi loại hình để đối chiếu, không xác lập điều kiện pháp lý mới.\n- Vùng thiên tai/dịch bệnh/bất khả kháng, công bố cơ quan có thẩm quyền, mức độ/phạm vi thiệt hại. Giữ nguyên văn cách viết snapshot; không tự phân xử bổ nghĩa của cụm công bố ngoài nguồn.\n- UBND cấp tỉnh trình HĐND cấp tỉnh xem xét/quyết định; không tự động được không thu học phí chỉ vì có sự kiện.\n- Thời hạn nhất định theo quyết định; không bịa số ngày/tháng.\n- Clarification không đòi tên/mã học sinh/địa chỉ cá nhân, không đưa kết luận cá nhân hoặc luật hiện hành.','## Source spans cho từng khoảng trống cần hỏi','```json',json.dumps(proposal['clarification_gap_evidence'],ensure_ascii=False,indent=2),'```','## Cần người nghiên cứu xác nhận','1. Chọn đề xuất mới, giữ B revision hay sửa wording thêm? Chưa tự thay phiên bản đang chọn có điều kiện.\n2. Xác nhận câu hỏi về nhóm người học/loại hình không mở rộng đối tượng và không áp “công lập” cho mọi nhóm; đủ mức độ/phạm vi thiệt hại, bước UBND trình và quyết định/thời hạn HĐND.\n3. Ghi nhận phạm vi source/claim content review thực tế nếu đã làm; không suy xác nhận lựa chọn là authenticated approval.','Human confirmation: PENDING. Human content review timestamp: null. Authenticated approval: NOT_PROVIDED.']
 out[DOC+'sample_12_focused_review.md']=('\n\n'.join(focused)+'\n').encode()
 buf=io.StringIO(newline='');cols=['sample_number','original_candidate_id','selected_candidate_id','selected_version','selection_decision','selection_condition_status','decision_rationale','human_content_review_status','authenticated_approval_status','human_content_review_timestamp','reviewer_identity','researcher_followup_decision','researcher_followup_rationale'];w=csv.DictWriter(buf,fieldnames=cols,lineterminator='\n');w.writeheader()
 for d in decisions:w.writerow({k:d.get(k,'') for k in cols})
 out[DOC+'finalized_selection_checklist.csv']=buf.getvalue().encode()
 record=['# Quyết định lựa chọn người nghiên cứu','Nguồn: yêu cầu hiện tại, attachment SHA256 '+attachment_sha+'. AI chỉ ghi nhận lựa chọn. Không có danh tính xác thực, thời điểm content review, chữ ký hoặc receipt được cung cấp. Không biến selection labels thành gold schema states.','| Số đối chiếu | Original stable ID | Lựa chọn | Selected ID |','| --- | --- | --- | --- |']
 for d in decisions:record.append(f"| {d['sample_number']:02d} | {d['original_candidate_id']} | {d['selection_decision']} | {d['selected_candidate_id'] or '—'} |")
 record+=['','Cả30 quyết định có digest toàn original/revision record, source IDs, evidence IDs, Q/A/type và lineage trong JSONL. Candidate identity digest giữ riêng; không nhầm digest toàn payload với identity contractA/B.','17 original +10 revision không còn điều kiện lựa chọn; mẫu12 chọn B revision có điều kiện;06/10 loại để giảm redundancy, không phải tuyên bố pháp lý sai. New sample12 proposal không tự được chọn.','HUMAN CONTENT REVIEW: NOT_VERIFIED_BY_THIS_REQUEST. AUTHENTICATED APPROVAL: NOT_PROVIDED. Expert/independent benchmark PENDING. Không tạo identity/signature/receipt/timestamp kiểm duyệt. Artifact content bỏ wall-clock để tái lập; không dùng thời gian chạy script giả làm thời gian người duyệt.','Researcher đã chấp nhận conditional LevelB, snapshot-only/candidate-only; policy/registry/gate hiện tại giữ nguyên. Selection27 không đồng nghĩa27 human-approved, semantic propositions verified hoặc training-ready.']
 end=record.index('');record=record[:2]+['\n'.join(record[2:end])]+record[end:]
 out[DOC+'researcher_decision_record.md']=('\n\n'.join(record)+'\n').encode()
 selection=f'''# Pilot selection — kết quả

Đã ghi đủ30 quyết định theo stable original ID từ yêu cầu người nghiên cứu; số thứ tự chỉ dùng đối chiếu packet. Không loại thêm ngoài06/10. Bảo toàn A/B, mọi original/revision kể cả hai mẫu loại.

```json
{json.dumps(statistics,ensure_ascii=False,indent=2)}
```

Selected set chứa payload nguồn nguyên vẹn, digest toàn record, Q/A/type đã resolve, lineage/historical exposure/source-component split và risk proposals. Không có original+revision cùng chọn. Mẫu12 vẫn dùng B revision có điều kiện; proposal mới trong conditional queue chỉ để người nghiên cứu quyết định.

## Distribution trước / sau

| Type | Original30 | Selected28 | Không còn điều kiện chọn27 |
| --- | --- | --- | --- |
'''
 for t in TYPES:selection+=f"| {t} | {old_dist[t]} | {new_dist[t]} | {sum(s['question_type']==t for s in unconditional)} |\n"
 selection+='\nOriginal domains: '+json.dumps(quality['original_domain_distribution'],ensure_ascii=False)+'. Original documents: '+json.dumps(quality['original_document_distribution'],ensure_ascii=False)+'. Original A risks: '+json.dumps(quality['original_A_risk_distribution'])+'.\nSelected domains: '+json.dumps(quality['domain_distribution'],ensure_ascii=False)+'. Documents: '+json.dumps(quality['document_distribution'],ensure_ascii=False)+'. Proposed risks: '+json.dumps(quality['proposed_risk_distribution'])+'.\n'
 selection+=f'''\n## Kiểm tra chất lượng và redundancy

{dup['normalized_exact_qa_pairs']} normalized exact QA pairs; {dup['normalized_exact_question_pairs']} exact-question pairs; {dup['normalized_exact_answer_pairs']} exact-answer pairs, {dup['near_question_candidate_pairs']} near-question candidates / {dup['possible_unordered_pairs']} unordered pairs. Raw distinct answers: {dup['distinct_raw_answers']}. Near dùng word3 Jaccard>=0.8 hoặc shorter containment>=0.9, NFC/casefold/whitespace collapse, giữ citation. Danh sách cặp và score trong quality JSON, REVIEW_REQUIRED; không tự suy semantic duplicate hoặc xóa thêm. Bỏ06/10 là quyết định lựa chọn, không phán nội dung sai. Các câu BLDS346/ND74 ngắn cần giữ điều kiện có thể dùng chung answer hợp lý; người nghiên cứu quyết định usefulness.

Đã đối chiếu digest/spans/hash/evidence IDs, nguồn/citation, payload Q/A/type và lineage theo artifact A/B được pin. Scoped review16chiều6.29B giữ tại frozen JSONL; actor/polarity/quantities/units/AND-OR/conditions/parent context giữ vì selected payload không sửa nội dung. Paraphrase source spans chỉ traceability, không chứng minh entailment tự do; không tự nâng semantic SUPPORTED. Mẫu12 source-first kiểm riêng khoảng trống nhóm/loại hình/vùng/sự kiện/công bố/thiệt hại/UBND/HĐND/thời hạn.

Nguồn dùng không mở rộng, protection414⊆423⊆437 nguyên vẹn, dependency IDs rỗng trong declared scope. Giữ historical train/validation exposure, không assigned splits. Semantic leakage UNVERIFIED; external Adapter/current-law validity chưa kiểm. Nếu cần nội dung ngoài source scope thì REVIEW_REQUIRED/DEFER theo quyết định thật, không bù nguồn/số lượng.

27 mẫu không có điều kiện lựa chọn chưa phải27 approved items. Human content review NOT_VERIFIED_BY_THIS_REQUEST; authenticated approval NOT_PROVIDED; expert/benchmark PENDING; Gold NO; export BLOCKED. Không training serialization/training files/index/Adapter changes. Xem verification/test log cho actual executions và hash integrity.
'''
 out[DOC+'pilot_selection_report.md']=selection.encode()
 lessons='''# Pilot lessons learned — kế hoạch, chưa triển khai

## Question generation

Giữ ARTICLE_FULL khi người dùng thật sự cần toàn Điều; chuyên biệt hóa chủ thể, quyền/nghĩa vụ, điều kiện, mốc thời hạn hoặc phạm vi khoản/điểm khi mục tiêu hẹp. Không để câu hỏi generic quyền/nghĩa vụ phủ lên mọi nguồn chứa “được/phải”. Giáo dục57 là chủ thể thành lập/chức năng; ND145/76 là định nghĩa; BLDS564 là trường hợp cho phép, substring “trừ” trong “trường hợp” không phải legal exception. BLDS346 có quyền chiếm giữ gắn điều kiện, không tạo mọi nghĩa vụ khác.

## Natural-language diversity

Dùng cách hỏi tự nhiên như “ai phải gửi”, “gửi khi nào/cho ai”, “trường hợp nào”, “cần làm rõ gì”; đa dạng theo intent và nhu cầu đánh giá, không paraphrase chỉ để tăng số lượng. Không bắt buộc user question chứa “snapshot”. Đề xuất bảo toàn phạm vi trong metadata pin source/version, evidence context và system instruction nêu chỉ đối chiếu corpus snapshot, chưa xác minh hiệu lực hiện hành. Cách serialization cụ thể phải được duyệt và kiểm riêng; task này chưa thay training serialization hoặc system prompt đang dùng.

## Answer quality

Trả lời đúng câu hỏi, giữ actor/điều kiện/ngoại lệ thực có, parent context, AND/OR, đơn vị và mốc thời hạn. Không trích toàn Điều tự động khi chỉ cần một phần; nguồn ngắn hoặc các trường hợp đều cần thì giữ đầy đủ có thể đúng. Không cắt mất điều kiện để tạo khác biệt chuỗi. Mỗi factual paraphrase cần claim-to-span traceability và người thật đối chiếu; source match không tự chứng minh relevance/completeness/usefulness. Clarification hỏi dữ kiện riêng theo nguồn, không yêu cầu PII hoặc tự kết luận quyền lợi.

## Diversity từ dữ liệu thực tế

Xem bảng original30/selected28/unconditional27 trong selection report. EXCEPTIONS không còn sau sửa sai type; PRACTICAL_APPLICATION chưa có cả trước lẫn sau. Không ép quota hai loại này từ nguồn không phù hợp hoặc tình huống bịa. ARTICLE_FULL, CLAUSE_SPECIFIC, POINT_SPECIFIC, MULTI_CLAUSE, CONDITIONS, RIGHTS_AND_OBLIGATIONS, CLARIFICATION được đếm riêng; không suy mọi enum đều còn mẫu. Pilot11nguồn/6văn bản và ít multi-clause không đại diện toàn corpus; không suy tỷ lệ tối ưu để scale từ pilot nhỏ. Tỷ lệ kế hoạch phải dựa inventory nguồn đủ scope + gaps benchmark độc lập + error rate thật sau human review, chưa ấn định quota tùy tiện.

## Review strategy

Mở rộng bằng batches nhỏ, mỗi batch freeze manifest, source-component lineage và review packet. Full review mọi high-risk candidate; low-risk sampling chỉ sau policy riêng được người nghiên cứu chấp nhận, với strata/domain/source/type và sai số mục tiêu. Chưa áp sampling ngay cho pilot. Không gán HUMAN_REVIEWED cho từng item chưa được duyệt hoặc dùng selection thay authenticated review. Gặp lỗi critical (sai actor/phạm vi/ngoại lệ/logic hoặc nguồn) thì quarantine generator family/source group liên quan, xác định phần ảnh hưởng trước batch tiếp; không tự tạo endless remediation khi chỉ cần reviewer quyết định. Tách candidate review phục vụ training khỏi independent benchmark reference/gold review; không dùng benchmark để bù training hoặc gọi AI-only rubric là Gold.
'''
 out[DOC+'pilot_lessons_learned.md']=lessons.encode()
 proposal_doc='''# Task6.30 — expansion proposal, chưa được phép thực thi

PROPOSAL READY; EXECUTION AUTHORIZED NO. Chỉ kế hoạch, chưa full generation, training export hoặc fine-tuning.

1. Người nghiên cứu quyết định mẫu12: giữ B revision/sửa/chọn proposal mới; ghi rõ phạm vi content review đã làm cho các items. Ghi nhận selection không phải đã ký claim-level approval.
2. Xác định review/release provenance theo workflow hiện tại: reviewer thật, scope, decision/rationale/time và authenticated evidence phù hợp intended use. Không bắt buộc mọi item đơn giản phải expert-approved máy móc; vấn đề pháp lý tranh luận cần chuyên gia hoặc defer/exclude theo scope. Conditional LevelB không tự mở gate.
3. Trước một batch generation mới, được giao Task6.30 riêng với giới hạn nguồn/items/review budget; freeze source identity/snapshot, bảo toàn414/423/437 theo phạm vi đã xác lập, xử lý required dependencies/aliases trước đưa vào batch. Giữ v1 exposure strata và source-component split, không tuyên bố semantic closure toàn corpus đã hoàn tất.
4. Phân tích inventory nguồn có căn cứ cho từng type và independent benchmark needs để chọn batch tiếp. Chọn kích thước theo nguồn đủ scope và năng lực full review, chưa ấn định tỷ lệ. Không bắt buộc EXCEPTIONS/PRACTICAL_APPLICATION khi chưa có source/facts phù hợp; không tạo nguồn mới bù06/10.
5. Áp dụng bài học intent/type, natural Vietnamese Q, targeted answers và claim evidence; thay serialization/system scope chỉ sau quyết định riêng và kiểm tra. Mỗi batch deterministic/fresh namespace, lineage/dedup/split checks, quarantine family/source khi critical error; báo số actual human-reviewed vs pending.
6. Bố trí independent benchmark reviewer trước giai đoạn đánh giá, freeze references/rubric/holdout độc lập. Thiếu expert/benchmark hiện tại phải báo đúng; không dùng pilot selection làm benchmark Gold hoặc chứng minh Adapter tốt hơn.
7. Release/export/training là bước phê duyệt riêng với gate hiện tại, không nằm trong bản đề xuất này. Chưa tạo train/val files, không Drive/Colab, không sửa Adapter hoặc RAG index.

Readiness: kế hoạch có thể trình duyệt; không đồng nghĩa đã sẵn sàng full generation hoặc training. Không đề xuất vòng remediation kỹ thuật mới vì hiện không có integrity blocker; việc còn thiếu là quyết định mẫu12 và bằng chứng review theo intended use.
'''
 out[DOC+'task630_expansion_proposal.md']=proposal_doc.encode()
 out[DOC+'START_HERE.md']=('''# 6.29B finalization — đã ghi lựa chọn, còn mẫu12 cần xác nhận

17 original +10 B revisions không còn điều kiện lựa chọn;1 B revision chọn có điều kiện;2excluded (06/10). Selected28 không phải training-ready hoặc human-approved.

- [Decision record](researcher_decision_record.md) / [checklist](finalized_selection_checklist.csv).
- [Mẫu12: nguyên văn nguồn, original, B revision và đề xuất mới](sample_12_focused_review.md). Đề xuất mới chưa tự chọn; mẫu12 HUMAN_CONFIRMATION_REQUIRED.
- [Selection report](pilot_selection_report.md), [lessons](pilot_lessons_learned.md), [đề xuất6.30](task630_expansion_proposal.md).
- [Verification](verification.json), [actual tests](test_results.txt).

Data: `data_pipeline/data/v2/sft/task629b_finalization/`. Selected payload là candidate-only, bảo toàn original/revision IDs/digests và lineage; không input trainer.

Human content approval NOT_VERIFIED_BY_THIS_REQUEST; authenticated approval NOT_PROVIDED. Expert/independent benchmark PENDING; gate BLOCKED. Chưa Task6.30 execution, Drive/Colab hoặc fine-tuning.

Read-only reproduction: `python3 -B docs/task73_remediation/v2/task629b_finalization/finalize_pilot.py --reproduce`
Tests: `python3 -B -m unittest discover -s docs/task73_remediation/v2/task629b_finalization -p test_finalize_pilot.py -v`
''').encode()
 return out,quality

def safe_write(path,data):
 assert path.startswith(D) or path.startswith(DOC)
 p=ROOT/path;assert not p.is_symlink() and any(p.resolve().is_relative_to((ROOT/x).resolve()) for x in [D,DOC])
 for parent in p.parents:
  if parent==ROOT:break
  assert not parent.is_symlink()
 fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY,0o644)
 with os.fdopen(fd,'wb') as h:h.write(data)
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--reproduce',action='store_true');args=p.parse_args()
 out,quality=build()
 if args.write:
  for f,h in read(DOC+'pre_task_snapshot.json')['snapshot'].items():assert sha(f)==h,f
  assert all(not (ROOT/f).exists() for f in out),'fresh destinations only'
  for f,b in out.items():safe_write(f,b)
 if args.reproduce:
  for f,b in out.items():assert (ROOT/f).read_bytes()==b,f
 print(json.dumps({'status':'PASS','deterministic_content_artifacts':len(out),'statistics':quality['statistics'],'question_types':quality['question_type_distribution'],'domains':quality['domain_distribution'],'documents':quality['document_distribution'],'risk':quality['proposed_risk_distribution'],'dedup':{k:v for k,v in quality['deduplication'].items() if k!='pairs'}},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
