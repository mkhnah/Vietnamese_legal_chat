"""Stage I only: freeze selected pilot and prepare human review. No generation entrypoint."""
import sys,json,hashlib,re,copy,csv,io,os
from pathlib import Path
from collections import Counter
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(ROOT/'docs/task73_remediation/v2/task629b_finalization'))
import finalize_pilot as prior
A=prior.A;B=prior.B;F=prior.D
D='data_pipeline/data/v2/sft/task630a/pilot_closure/';DOC='docs/task73_remediation/v2/task630a/pilot_closure/'
REQUEST='/Users/minhkhanhnguyen/.codex/attachments/59958e58-e33d-4f04-a720-611a5fd08760/Pasted text.txt'
FINAL_PIN='18cfa6a4c0f439f2e79ad8c265659473b85711db8f0e8aaf52fde999398b44c2'
CHECKS=['Câu hỏi đúng phạm vi nguồn','Câu trả lời đúng trọng tâm','Chủ thể pháp lý chính xác','Đủ điều kiện và ngoại lệ','Đúng thời hạn, số lượng, đơn vị','Bảo toàn AND/OR','Không có khẳng định ngoài nguồn','Đã xem nhu cầu thêm nguồn/chuyên gia']
REVIEW_FIELDS=['actual_reviewer_identity','actual_review_timestamp','review_scope','decision','rationale','remaining_limitations']
def digest(x):return prior.digest(x)
def encode(x):return prior.encode(x)
def sha(p):return prior.sha(p)
def read(p):return prior.read(p)
def lines(p):return prior.lines(p)
def blank_review():return dict.fromkeys(REVIEW_FIELDS)
def human_state():return {'human_content_review_status':'PENDING','authenticated_approval_status':'NOT_PROVIDED','authenticated_approval_verified':False,'release_eligible':False,'training_export_eligible':False,'expert_review_status':'PENDING','independent_benchmark_review_status':'PENDING','reviewer_signatures':[],'approval_receipts':[],'human_content_review_timestamp':None,'authenticated_reviewer_identity':None}
def inputs():
 assert sha(F+'pilot_selection_manifest.json')==FINAL_PIN
 for key in ['input_sha256','implementation_sha256','artifact_sha256']:
  for p,h in read(F+'pilot_selection_manifest.json')[key].items():assert sha(p)==h,p
 for p,h in read(prior.DOC+'verification.json')['new_file_sha256'].items():assert sha(p)==h,p
 orig,rv,_,sources=prior.inputs();selected=lines(F+'selected_pilot_candidates.jsonl');decisions=lines(F+'researcher_selection_decisions.jsonl');excluded=lines(F+'excluded_pilot_candidates.jsonl');queue=lines(F+'conditional_review_queue.jsonl')
 prior.validate(decisions,selected,excluded,queue,queue[0]['new_revision_proposal'],orig,rv,sources)
 return orig,rv,sources,selected,decisions,queue[0]['new_revision_proposal']
def compact_revision(o,parent,focused,source):
 request=Path(REQUEST).read_text();q=re.search(r'Giữ nguyên câu hỏi:\s*“(.*?)”',request,re.S).group(1);answer=re.search(r'Câu trả lời được lựa chọn:\s*“(.*?)”',request,re.S).group(1)
 assert q==parent['proposed_question']
 text=source['full_content'];eid=next(b['evidence_id'] for b in o['optional_evidence'] if b['quote']==text)
 groups=[('Đối tượng người học','đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông'),('Khu vực và sự kiện','Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại'),('Quyết định của địa phương','Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định'),('Thời gian áp dụng','trong thời hạn nhất định')]
 bindings=[]
 for n,(label,quote) in enumerate(groups,1):
  start=text.index(quote);qs=re.search(rf'{n}\. {re.escape(label)}:.*?(?=\n\n|$)',answer,re.S).group(0)
  b={'group_number':n,'group_label':label,'answer_group_text':qs,'source_record_id':o['source_record_ids'][0],'source_sha256':hashlib.sha256(text.encode()).hexdigest(),'evidence_id':eid,'source_span':{'start':start,'end':start+len(quote),'end_exclusive':True,'unit':'unicode_codepoint'},'quote':quote,'binding_role':'CLARIFICATION_DESIGN_CONTEXT_NOT_FACTUAL_CLAIM_APPROVAL'}
  bindings.append(b)
 # Geography is also essential to group 2; do not rely on a noncontiguous span.
 geo='thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.';gs=text.index(geo)
 bindings[1]['additional_evidence']=[{'source_record_id':o['source_record_ids'][0],'source_sha256':hashlib.sha256(text.encode()).hexdigest(),'evidence_id':eid,'source_span':{'start':gs,'end':gs+len(geo),'end_exclusive':True,'unit':'unicode_codepoint'},'quote':geo}]
 payload={'original_candidate_id':o['candidate_id'],'parent_revision_id':parent['revision_id'],'parent_revision_payload_sha256':digest(parent),'focused_proposal_id':focused['revision_id'],'focused_proposal_payload_sha256':digest(focused),'proposed_question':q,'proposed_answer':answer,'proposed_question_type':'CLARIFICATION','source_record_ids':o['source_record_ids'],'dependency_source_ids':[],'clarification_group_evidence':bindings,'answer_strategy':'RESEARCHER_SELECTED_COMPACT_CLARIFICATION_SNAPSHOT_ONLY'}
 return {**payload,'revision_id':'SFTV2-REV-'+digest(payload),'revision_digest':digest(payload),'identity_payload':payload,'identity_contract':'SHA256 canonical identity_payload; full record payload digest stored separately by selected wrapper','original_payload_sha256':digest(o),'lineage':{k:o[k] for k in ['direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id','proposed_split_group']},'selection_decision':'CONFIRMED','selection_provenance':{'origin':'CURRENT_RESEARCHER_REQUEST_EXACT_WORDING','attachment_path':REQUEST,'attachment_sha256':hashlib.sha256(request.encode()).hexdigest(),'recorded_by':'AI_ASSISTANT','human_content_review_completed':False},'semantic_status':'UNKNOWN_CLARIFICATION_CONTEXT_NOT_FREE_TEXT_ENTAILMENT','scope_notes':['Không áp công lập cho mọi nhóm; loại hình được hỏi để đối chiếu, không đặt điều kiện mới.','Câu hỏi “Bạn có thông tin...” và “chỉ cần ... hiện có” không buộc người học tự chứng minh UBND đã trình.','Không kết luận cá nhân hoặc hiệu lực pháp luật hiện hành.'],**human_state()}
def validate(selected,decisions,queue,revision,orig,rv,sources,old):
 assert len(selected)==28 and len({s['original_candidate_id'] for s in selected})==28 and len({s['selected_candidate_id'] for s in selected})==28
 assert len(decisions)==30 and {d['sample_number'] for d in decisions if d['selected_candidate_id'] is None}=={6,10}
 assert Counter(s['selected_version'] for s in selected)=={'ORIGINAL_TASK629A':17,'REVISION_TASK629B':10,'COMPACT_REVISION_TASK630A':1}
 assert len(queue)==28 and {x['selected_candidate_id'] for x in queue}=={s['selected_candidate_id'] for s in selected}
 assert revision['revision_digest']==digest(revision['identity_payload']) and revision['revision_id']=='SFTV2-REV-'+revision['revision_digest']
 for k,v in revision['identity_payload'].items():assert revision[k]==v
 for k,v in human_state().items():assert revision[k]==v
 req=Path(REQUEST).read_text();assert revision['proposed_answer']==re.search(r'Câu trả lời được lựa chọn:\s*“(.*?)”',req,re.S).group(1)
 assert revision['proposed_question']==re.search(r'Giữ nguyên câu hỏi:\s*“(.*?)”',req,re.S).group(1)
 oldby={s['original_candidate_id']:s for s in old};ob={o['candidate_id']:o for o in orig}
 for s in selected:
  o=ob[s['original_candidate_id']];previous=oldby[s['original_candidate_id']]
  assert s['selected_payload_sha256']==digest(s['candidate_payload'])
  if s['sample_number']==12:
   assert s['candidate_payload']==revision and s['selected_candidate_id']==revision['revision_id']
   assert s['question']==revision['proposed_question'] and s['answer']==revision['proposed_answer'] and s['selection_decision']=='CONFIRMED'
  else:
   for k in ['candidate_payload','selected_candidate_id','selected_payload_sha256','question','answer','question_type']:assert s[k]==previous[k],k
  for k in ['source_record_ids','dependency_source_ids','direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id','proposed_split_group']:assert s[k]==previous[k]
  assert s['review_conditions']==[] and s['selection_condition_status']=='NO_OUTSTANDING_SELECTION_CONDITION'
  for k,v in human_state().items():assert s[k]==v,(k,s.get(k))
 for r in queue:
  assert r['review_status']=='PENDING' and r['researcher_content_review']==blank_review() and r['content_checklist']==dict.fromkeys(CHECKS)
  s=next(s for s in selected if s['selected_candidate_id']==r['selected_candidate_id']);assert r['reviewed_payload_sha256']==s['selected_payload_sha256']
  for k,v in human_state().items():assert r[k]==v
 for d in decisions:
  assert d['human_content_review_timestamp'] is None and d['approval_receipts']==d['reviewer_signatures']==[] and not d['training_export_eligible']
  if d['selected_candidate_id']:
   s=next(s for s in selected if s['original_candidate_id']==d['original_candidate_id']);assert d['selected_candidate_id']==s['selected_candidate_id'] and d['selected_payload_sha256']==s['selected_payload_sha256']
 allowed=set(orig[11]['evidence_unit_ids'])
 for b in revision['clarification_group_evidence']:
  assert b['answer_group_text'] in revision['proposed_answer'];prior.evidence_check(b,sources,allowed)
  for e in b.get('additional_evidence',[]):prior.evidence_check(e,sources,allowed)
 assert len(revision['clarification_group_evidence'])==4
 p=read(A+'pilot_holdout_protection_set.json');assert [len(p[k]) for k in ['original_414_ids','minimum_accepted_423_ids','protected_source_ids']]==[414,423,437]
 assert not set(sources)&set(p['protected_source_ids']) and len(sources)==11
 return True

def build():
 orig,rv,sources,old,olddec,focused=inputs();revision=compact_revision(orig[11],rv[orig[11]['candidate_id']],focused,sources[orig[11]['source_record_ids'][0]])
 selected=copy.deepcopy(old);decisions=copy.deepcopy(olddec);queue=[]
 for s in selected:
  s.update(human_state());s['selection_condition_status']='NO_OUTSTANDING_SELECTION_CONDITION';s['review_conditions']=[]
  s['selection_lineage']={'prior_selected_id':s['selected_candidate_id'],'prior_selected_payload_sha256':s['selected_payload_sha256'],'prior_selection_manifest_sha256':FINAL_PIN}
  if s['sample_number']==12:
   s.update({'candidate_payload':revision,'selected_candidate_id':revision['revision_id'],'selected_payload_sha256':digest(revision),'selected_version':'COMPACT_REVISION_TASK630A','question':revision['proposed_question'],'answer':revision['proposed_answer'],'question_type':'CLARIFICATION','selection_decision':'CONFIRMED'})
  queue.append({'sample_number':s['sample_number'],'original_candidate_id':s['original_candidate_id'],'selected_candidate_id':s['selected_candidate_id'],'reviewed_payload_sha256':s['selected_payload_sha256'],'question_type':s['question_type'],'review_status':'PENDING','researcher_content_review':blank_review(),'content_checklist':dict.fromkeys(CHECKS),**human_state()})
 for d in decisions:
  d['prior_selection_decision']=d['selection_decision'];d['prior_decision_payload_sha256']=digest(next(x for x in olddec if x['original_candidate_id']==d['original_candidate_id']))
  if d['selected_candidate_id']:
   s=next(s for s in selected if s['original_candidate_id']==d['original_candidate_id']);d.update({k:s[k] for k in ['selected_candidate_id','selected_payload_sha256','selected_version','selection_condition_status','review_conditions','selection_decision']});d.update(human_state())
   d['selected_question']=s['question'];d['selected_answer']=s['answer'];d['selected_question_type']=s['question_type']
   d['researcher_content_review']=blank_review()
   if d['sample_number']==12:d['decision_rationale']='Người nghiên cứu xác nhận phiên bản compact bốn nhóm nguyên văn trong yêu cầu6.30A; không phải content approval.'
  d['current_request_provenance']={'attachment_path':REQUEST,'attachment_sha256':hashlib.sha256(Path(REQUEST).read_bytes()).hexdigest(),'selection_only':True,'recorded_by':'AI_ASSISTANT'}
 validate(selected,decisions,queue,revision,orig,rv,sources,old)
 dedup=prior.duplicate_audit(selected)
 status={'stage':'I_PREPARATION_ONLY','selected_pilot_candidates':len(selected),'selected_originals':17,'selected_revisions':11,'excluded_original_numbers':[6,10],'outstanding_selection_conditions':0,'sample12_selection':'CONFIRMED','actual_human_content_reviewed':0,'human_review_pending':len(queue),'content_accepted_verified':0,'authenticated_approvals':0,'authenticated_approval':'NOT_PROVIDED','expert_review':'PENDING','independent_benchmark_review':'PENDING','stage_II_execution':'BLOCKED_PENDING_PILOT_REVIEW','new_expansion_candidates_generated':0,'new_expansion_source_records':0,'generator_improvement':'PLAN_ONLY_NOT_IMPLEMENTED','training_export':'BLOCKED','training_dataset_created':False,'training_executed':False,'question_type_distribution':dict(Counter(s['question_type'] for s in selected)),'domain_distribution':dict(Counter(s['domain'] for s in selected)),'proposed_risk_distribution':dict(Counter(s['risk_classification_proposal']['proposed_risk'] for s in selected)),'deduplication':dedup,'human_content_review_is_authenticated_approval':False,'authenticated_approval_is_dataset_release':False,'semantic_leakage':'UNVERIFIED','source_union_count':len(sources),'holdout_protection':'UNCHANGED_414_423_437_DECLARED_SCOPE','source_group_count':len({s['source_group_id'] for s in selected}),'assigned_splits':0}
 def jl(xs):return ''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in xs).encode()
 out={D+'sample12_compact_revision.json':encode(revision),D+'final_selected_pilot_candidates.jsonl':jl(selected),D+'researcher_selection_decisions.jsonl':jl(decisions),D+'human_review_pending_queue.jsonl':jl(queue),D+'pilot_review_status.json':encode(status)}
 packet=['# Pilot28 — human content review','SNAPSHOT_ONLY / CANDIDATE_ONLY. Lựa chọn phiên bản đã chốt; content review0/28. Mỗi mẫu cần người thật đối chiếu Q/A với nguồn, không suy đã duyệt từ lựa chọn. Mẫu06/10 không trong tập review.','Mở workspace HTML hoặc điền CSV. Mọi decision/identity/time/scope/rationale đang để trống. ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW. Payload digest phải khớp phiên bản được xem.','Human content review, authenticated approval và dataset release là ba trạng thái khác nhau. Workspace/CSV không tạo chữ ký hoặc receipt, không tự mở StageII/gate.']
 workspace=[]
 for s in selected:
  o=next(o for o in orig if o['candidate_id']==s['original_candidate_id']);rid=s['source_record_ids'][0];cite=f"{s['official_document_titles'][0]}, Điều {s['article_numbers'][0]}"
  if s['sample_number']!=12:
   cite+=(', Khoản IDs: '+', '.join(o['clause_identifiers']) if o['clause_identifiers'] else '')+(', Điểm IDs: '+', '.join(o['point_identifiers']) if o['point_identifiers'] else '')
   if s['sample_number']==2:cite=s['official_document_titles'][0]+', Điều 57, khoản 1'
   if s['sample_number']==27:cite=s['official_document_titles'][0]+', Điều 187, khoản 2'
  if 'Nguồn (snapshot):' in s['answer']:cite=s['answer'].rsplit('Nguồn (snapshot):',1)[1].strip().rstrip('.')
  data={'sample_number':s['sample_number'],'selected_candidate_id':s['selected_candidate_id'],'reviewed_payload_sha256':s['selected_payload_sha256'],'original_candidate_id':s['original_candidate_id'],'question_type':s['question_type'],'question':s['question'],'answer':s['answer'],'citation':cite,'source_record_id':rid,'source_text':sources[rid]['full_content'],'risk':s['risk_classification_proposal']['proposed_risk']}
  workspace.append(data)
  packet.extend([f"## Mẫu {s['sample_number']:02d} — {s['question_type']}",f"ID: `{s['selected_candidate_id']}`\n\nReviewed payload SHA256: `{s['selected_payload_sha256']}`",'**Câu hỏi được chọn**',s['question'],'**Câu trả lời được chọn**',s['answer'],'**Nguồn nguyên văn — '+cite+'**','```text',sources[rid]['full_content'],'```','**Checklist nội dung**','\n'.join('- [ ] '+c+'?' for c in CHECKS),'**Quyết định người nghiên cứu**','Identity: ______\n\nTimestamp có timezone: ______\n\nReview scope: ______\n\nDecision: ______\n\nRationale: ______\n\nRemaining limitations: ______'])
 out[DOC+'pilot_human_review_packet.md']=('\n\n'.join(packet)+'\n').encode()
 cols=['sample_number','selected_candidate_id','reviewed_payload_sha256','question_type']+CHECKS+REVIEW_FIELDS;buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=cols,lineterminator='\n');w.writeheader()
 for s in workspace:w.writerow({k:s.get(k,'') for k in cols})
 out[DOC+'pilot_human_review_checklist.csv']=buf.getvalue().encode()
 dataset={'schema_version':'task630a-content-review-submission-1','snapshot_scope':'SNAPSHOT_ONLY','inventory_digest':digest([{'id':s['selected_candidate_id'],'payload_sha256':s['reviewed_payload_sha256']} for s in workspace]),'checks':CHECKS,'items':workspace}
 template=(ROOT/(DOC+'workspace_template.html')).read_text();js=(ROOT/(DOC+'workspace_script.js')).read_text();embedded=json.dumps(dataset,ensure_ascii=False).replace('<','\\u003c')
 out[DOC+'pilot_review_workspace.html']=template.replace('__DATA_JSON__',embedded).replace('__SCRIPT_JS__',js).encode()
 sample=['# Mẫu12 — compact revision đã được chọn','Selection CONFIRMED. Human content review PENDING. Authenticated approval NOT_PROVIDED. Training export false.','Original: '+revision['original_candidate_id'],'B parent: '+revision['parent_revision_id'],'Focused proposal: '+revision['focused_proposal_id'],'Compact selected ID: '+revision['revision_id'],'Compact full-record payload SHA256: '+digest(revision),'## Nguồn snapshot nguyên văn','```text',sources[revision['source_record_ids'][0]]['full_content'],'```','## Câu hỏi giữ nguyên',revision['proposed_question'],'## Câu trả lời giữ đúng nguyên văn người nghiên cứu chọn',revision['proposed_answer'],'## Bốn nhóm / source spans','```json',json.dumps(revision['clarification_group_evidence'],ensure_ascii=False,indent=2),'```','## Kiểm tra scope','\n'.join('- '+x for x in revision['scope_notes']),'Không phát hiện vấn đề thực chất buộc sửa wording trong scope clarification. Các câu hỏi xin thông tin hiện có, không đặt quy trình UBND thành điều kiện độc lập người học phải chứng minh. Snapshot chỉ ghi “công lập” tại cụm học sinh phổ thông; không tự áp cho mọi nhóm, không diễn giải bổ nghĩa vượt nguồn. Binding chứng minh traceability của prompt, không phải semantic Gold. Lựa chọn đã chốt, nội dung vẫn phải được người nghiên cứu đọc trong28mẫu.']
 out[DOC+'sample12_revision_report.md']=('\n\n'.join(sample)+'\n').encode()
 out[DOC+'pilot_closure_report.md']=('''# Stage I — inventory frozen, content review pending

Đã xác minh baseline/manifests/old artifacts và ghi lựa chọn compact12 đúng nguyên văn. 17original +10B revisions +1compact revision =28;06/10 vẫn loại do redundancy, không tạo mẫu bù. Outstanding selection conditions0, human content reviewed0/pending28. Không gọi inventory này training-ready.

Digest toàn record được tách khỏi identity digest. Compact revision liên kết original→B revision→focused proposal→compact; bốn nhóm có evidence IDs/hash/Unicode spans, thêm span địa lý riêng. Các27payload khác giữ nguyên. Giữ source lineage, historical exposure, source-component groups và risk proposals; không new source/dependency/assigned split. Protection414/423/437 không đổi trong scope đã khai báo, chưa global semantic closure.

Dedup được tính lại trên28QA; xem pilot_review_status.json để lấy actual pair scores/counts. Cặp shared-answer không tự bị xóa; lexical Jaccard không phải semantic duplicate verdict. Các original/revision cũ, kể cả06/10, không sửa.

Mandatory checkpoint: người nghiên cứu review toàn28actual selected pairs với digest/identity/timezone timestamp/scope/decision/rationale/limitations. NEEDS_CORRECTION phải xử lý và review lại payload sửa; DEFER/EXCLUDE/NEEDS_EXPERT_REVIEW không thuộc accepted subset. Không yêu cầu mọi item accept. Chốt actual accepted/deferred/excluded/pending và scope trước xem xét StageII.

Ba trạng thái độc lập: (1) actual researcher content review completed, (2) authenticated approval verified, (3) dataset release authorized. HTML/CSV chỉ thu thập (1), chưa xác thực danh tính/chữ ký và không tạo (2)/(3). Kết quả tải xuống là submission cần kiểm tra, không phải receipt.

STAGE II BLOCKED_PENDING_PILOT_REVIEW. New expansion candidates0; generator improvement plan only; không batch1 namespace, full generation, training serialization, training files, RAG/Adapter changes, Drive/Colab, dependencies hoặc training. Kiểm tra gate thật expected exit1 TRAINING_EXPORT_BLOCKED; actual logs/hashes ở verification/test_results.
''').encode()
 out[DOC+'stage2_preparation_plan.md']=('''# Stage II preparation — plan only

## Checkpoint trước triển khai

Chưa thực thi StageII. Người nghiên cứu cần trả submission28mẫu; kiểm stable IDs + viewed payload digests, actual identity/timezone timestamp/scope/decision/rationale/checklist. Identity typed trong HTML không tự được xác thực. Review phải là hành động thực tế, không AI điền thay. NEEDS_CORRECTION còn mở phải sửa ở namespace mới và review lại bản đó; DEFER/EXCLUDE/EXPERT không tính accepted. Chốt review scope và counts, không suy 28 phải accept. Training release/gold workflow vẫn riêng và gate BLOCKED.

## Cải tiến generator dự kiến sau checkpoint

Tạo version mới sau khi đọc actual review lessons, không sửa implementation6.29A đã pin. Objective cụ thể trước lexical cues: definition khác quyền/nghĩa vụ; CONDITIONS khác EXCEPTIONS; “trừ” trong “trường hợp” không xác lập ngoại lệ. Natural Vietnamese Q theo nhu cầu hỏi ai/khi nào/điều kiện/cơ quan; không thay từ đồng nghĩa để tăng quota. Không bắt userQ luôn chứa “snapshot”; đề xuất scope qua metadata/evidence/system instruction, chưa đổi training serialization. Targeted extraction giữ parent/conditions/limits/AND-OR/quantity/unit/deadline; paraphrase chỉ proposal có claim spans, ngoài bounded capability giữUNKNOWN/HUMAN_REVIEW_REQUIRED. Clarification không kết luận thiếu facts; practical application chỉ khi giả định/facts/dependencies đủ, nếu không defer, không ép mẫu.

## Source, quota và review

Sau khi được phép StageII mới đối soát inventory lịch sử1545/1540/201/442/902, không hardcode làm kết quả mới, không coi201eligible là approved. Không tự vào902deferred hoặc QD2699 identity pending. Hard limits50distinct new sources (kể required dependencies/aliases/derivatives) và100new candidates, không cộng28pilot. Không tái sinh pilot để tăng số. Ba domains theo source suitability/review budget, không ép bằng nhau.

Soft targets do người nghiên cứu cung cấp, chưa là kết quả/không quota bắt buộc: ARTICLE_FULL15, CLAUSE_SPECIFIC15, POINT_SPECIFIC10, MULTI_CLAUSE10, CONDITIONS15, EXCEPTIONS10, RIGHTS_AND_OBLIGATIONS15, CLARIFICATION5, PRACTICAL_APPLICATION5. Báo shortage/reasons nếu evidence không đủ; ưu tiên quality. Full human review cả batch; low-risk sampling chưa được duyệt. Risk cần tách structural digits khỏi legal quantities; không hạ risk để giảm review.

Giữ414/423/437, check direct/dependency/parent/alias/derivative/amendment/fingerprints và exact/near content trước generation. Additional protection ghi riêng, defer affected source, không sửa frozen protection. Dedup trong batch và với28pilot, original/revisions loại, legacy train/val, benchmark/regression/gold; phân biệt same-source different intent với redundant answer; lexical không semantic verdict. Source-component split proposal, không assign train/val. Giữ historical exposure, base pretraining UNKNOWN, semantic leakage UNVERIFIED.

## Validation và giới hạn

Chỉ thêm tests nhắm lỗi actual generation rules khi triển khai version mới: actor/polarity/AND-OR/condition/exception/deadline/quantity/unit/type/numeric/parent/dependency/protection/identity/quota/approval/export. Không xây lại semantic framework hoặc test cho đủ số. Bố trí independent benchmark reviewer trước đánh giá; không gọi boundedSUPPORTED rate làaccuracy hoặc UNKNOWN là sai. Không tuyên bố model improvement khi chưa train/evaluate. Không cài model/dependencies nặng, paid API, Docker, Drive/Colab. Ghi deferral thật nếu rules không tạo được câu tự nhiên.

Giới hạn hiện tại: kế hoạch sẵn để xem sau review, implementation/generation StageII chưa bắt đầu và không được thực hiện trong lần chạy này.
''').encode()
 out[DOC+'START_HERE.md']=('''# Pilot28 — bắt đầu human content review

Selection đã chốt, gồm compact mẫu12. Nội dung chưa được người nghiên cứu đối chiếu đầy đủ:0/28reviewed,28pending. StageII dừng tại mandatory checkpoint.

1. Mở [workspace offline](pilot_review_workspace.html) bằng Chrome/Safari; không cần server, tài khoản hoặc dependencies. Hoặc đọc [packet](pilot_human_review_packet.md) và điền [CSV](pilot_human_review_checklist.csv).
2. Chọn từng mẫu, đọc selected Q/A cạnh nguyên văn nguồn và citation, đối chiếu8mục checklist. Nhập quyết định thật, reviewer identity, timestampISO8601cótimezone, scope, rationale, limitations. Các ô ban đầu trống, không có autoaccept.
3. Bấm “Lưu quyết định” để lưu draft trong browser (nếu hỗ trợ localStorage). Bấm “Tải JSON review” thường xuyên để backup; có thể nhập lại JSON cùng inventory/digests. Browser không tự ghi repository. Thông tin nhập chỉ ở máy, không fetch/upload. Nếu đổi browser hoặc xóa storage, dùng JSON backup; file localStorage không thay thế authenticated receipt.
4. Trả fileJSON hoặc CSV đã điền để kiểm tra actual28decisions và xử lýNEEDS_CORRECTION/re-review; DEFER/EXCLUDE/EXPERT không tínhaccepted. Không cần ép accept28mẫu. Chưa có kết quả review thật nên StageII không chạy.

Identity/timestamp do bạn thực sự cung cấp; công cụ không xác thực chữ ký. Human content review hoàn thành, authenticated approval và dataset release là ba trạng thái khác nhau; không mở training gate bằng checklist. Dữ liệu nguồn là pinned snapshot, chưa xác minh hiệu lực luật hiện hành.

Xem [mẫu12](sample12_revision_report.md), [closure report](pilot_closure_report.md), [kế hoạch StageII](stage2_preparation_plan.md), [verification](verification.json), [test log](test_results.txt).

Read-only reproduce: `python3 -B docs/task73_remediation/v2/task630a/pilot_closure/build_pilot_closure.py --reproduce`
''').encode()
 return out,status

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
 ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--reproduce',action='store_true');a=ap.parse_args();out,s=build()
 if a.write:
  for p,h in read(DOC+'pre_task_snapshot.json')['snapshot'].items():assert sha(p)==h,p
  assert all(not (ROOT/p).exists() for p in out)
  for p,v in out.items():safe_write(p,v)
 if a.reproduce:
  for p,v in out.items():assert (ROOT/p).read_bytes()==v,p
 print(json.dumps({'status':'PASS_STAGE_I_ONLY','deterministic_artifacts':len(out),**{k:v for k,v in s.items() if k!='deduplication'}},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
