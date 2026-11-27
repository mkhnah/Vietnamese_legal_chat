"""Read frozen Batch1, package AI proposals and offline review. No release/generator writes.
All content judgements are authored AI assessments, not automated semantic certification.
"""
import sys,json,hashlib,copy,re,os,csv,io,difflib
from pathlib import Path
from collections import Counter,defaultdict
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
D='docs/task73_remediation/v2/task630b/'
A='data_pipeline/data/v2/sft/task630a/batch1/'
AD='docs/task73_remediation/v2/task630a/batch1/'
sys.path.insert(0,str(ROOT/AD));import generate_batch as g
read=g.base.read;encode=g.base.encode;digest=g.base.digest;sha=g.base.file_sha
PIN='64c7cd8eaab5899894499d4426b97780fb5c58b0f8ebc1bec4c64f92c1d521f6'
CHECKS=['Đúng nguồn','Đúng phạm vi','Đúng chủ thể','Đủ điều kiện','Đủ ngoại lệ','Đúng số liệu và thời hạn','Đúng logic pháp lý','Không thêm nội dung ngoài nguồn','Câu hỏi tự nhiên','Câu trả lời phù hợp và đủ ý']
DIMENSIONS=['question_naturalness','question_intent_clarity','question_answer_relevance','source_attribution_accuracy','article_clause_point_scope','legal_actor_preservation','rights_obligations_preservation','conditions_exceptions_preservation','quantities_units_deadlines','and_or_relationships','parent_context_preservation','required_dependency_completeness','unsupported_additions','answer_completeness','answer_redundancy','practical_usefulness','training_diversity_contribution']
STRATEGIES=['VERBATIM_EXTRACTIVE','FAITHFUL_PARAPHRASE','STRUCTURED_EXPLANATION','MULTI_CLAUSE_SYNTHESIS','CONDITIONAL_EXPLANATION','CLARIFICATION']
LIMIT='AI-assisted snapshot assessment only; semantic verification UNKNOWN until human review. Not current/consolidated law, expert approval, authenticated approval, Gold or training release.'
def safe_write(path,data):
 p=ROOT/path
 if not path.startswith(D) or not p.resolve().is_relative_to((ROOT/D).resolve()):raise ValueError('OUTSIDE_TASK_NAMESPACE')
 for parent in p.parents:
  if parent==ROOT:break
  if parent.is_symlink():raise ValueError('SYMLINK_PARENT')
 fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o644)
 with os.fdopen(fd,'wb') as f:f.write(data)
def load():
 assert sha(A+'batch1_manifest.json')==PIN,'FROZEN_MANIFEST_CHANGED'
 m=read(A+'batch1_manifest.json')
 for key in ['input_sha256','artifact_sha256','implementation_sha256']:
  for p,h in m[key].items():assert sha(p)==h,p
 for p,h in read(AD+'verification.json')['new_file_sha256'].items():assert sha(p)==h,p
 rows=read(A+'batch1_sft_candidates.jsonl');specs=read(D+'ai_review_specs.json');c=g.base.context()
 assert len(rows)==len(specs)==43 and len({r['candidate_id'] for r in rows})==43
 for r,s in zip(rows,specs):
  assert r['candidate_id']==s['original_candidate_id']
  assert r['candidate_id']==g.base.candidate_id(r)
  for rid,fp in r['source_fingerprints'].items():
   assert c['projection'][rid]['content_fingerprint']==fp['raw_utf8_sha256']
  for b in r['required_evidence']+r['contextual_evidence']+r['optional_evidence']:
   src=c['projection'][b['source_record_id']]['full_content'];sp=b['source_span']
   assert src[sp['start']:sp['end']]==b['quote'] and g.base.rawsha(src)==b['source_sha256']
 return rows,specs,c

def revision(r,s):
 proposal=s['revision'];p=copy.deepcopy(r)
 p.update(schema_version='sft-review-revision-1',generator_version='task630b-ai-refinement-proposal-1',candidate_version='task630b-ai-refinement-proposal-1',question=proposal['question'],proposed_answer=proposal['answer_body']+'\n\nNguồn (snapshot): '+r['proposed_answer'].split('\n\nNguồn (snapshot): ',1)[1],answer_strategy=proposal['answer_strategy'],parent_candidate_id=r['candidate_id'],parent_payload_sha256=digest(r),generation_strategy='AI_AUTHORED_SOURCE_BOUND_REVISION_PROPOSAL',generation_method='AI-authored refinement recorded by deterministic packager; not Generator V3 output',generation_provenance={'task':'6.30B','kind':'AI_ASSISTED_REVIEW','ai_spec_digest':digest(s),'parent_id':r['candidate_id'],'human_approved':False},bounded_semantic_screening_status='UNKNOWN',semantic_capability_limitations=LIMIT,structural_validation_status='LINEAGE_EVIDENCE_HASH_CHECKED_NOT_SEMANTIC_VERIFIED',review_status='PENDING',review_required=True)
 p['screening_dimensions']=dict(p['screening_dimensions'],local_claim_correctness='UNKNOWN',human_review_status='PENDING')
 p['generator_family']='AI_SOURCE_BOUND_REVIEW_REFINEMENT'
 p['generation_config_digest']=digest({'version':p['candidate_version'],'spec_digest':digest(s)})
 p['review_reasons']=['FULL_HUMAN_REVIEW_REQUIRED','AI_PARAPHRASE_NOT_SEMANTICALLY_VERIFIED']
 p['duplicate_group_id']='DUP-'+digest([g.base.norm(p['question']),g.base.norm(p['proposed_answer'])])
 # Versioned revision identity avoids changing original ID contracts.
 rid='SFTV2-REV630B-'+digest({'parent_candidate_id':r['candidate_id'],'parent_payload_sha256':digest(r),'question':p['question'],'answer':p['proposed_answer'],'source_fingerprints':p['source_fingerprints'],'version':p['candidate_version'],'spec_digest':digest(s)})
 p['candidate_id']=rid
 before='Question:\n'+r['question']+'\n\nAnswer:\n'+r['proposed_answer']+'\n';after='Question:\n'+p['question']+'\n\nAnswer:\n'+p['proposed_answer']+'\n'
 return {'revision_id':rid,'parent_candidate_id':r['candidate_id'],'parent_payload_sha256':digest(r),'revision_payload_sha256':digest(p),'revision_payload':p,'before_after_diff':''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='original',tofile='AI-proposed-revision')),'rationale':s['content_assessment'],'source_evidence':r['required_evidence']+r['contextual_evidence']+r['optional_evidence'],'legal_content_to_preserve':s['must_preserve'],'claim_review_status':'AI_PROPOSED_MAPPING_NOT_ADJUDICATED','semantic_verification':'UNKNOWN','review_status':'PENDING','human_approval':None,'authenticated_approval':None,'release_eligible':False,'training_export_eligible':False,'remaining_limitations':s['remaining_limitations']+' '+LIMIT}

def assessment(r,s):
 refs=r['required_evidence']+r['contextual_evidence']+r['optional_evidence'];clar=r['primary_question_type']=='CLARIFICATION'
 observations={
 'question_naturalness':s['content_assessment'] if s['revision'] else 'Câu hỏi có mục tiêu xác định: '+s['objective']+'. Giữ câu gốc vì lợi ích sửa chưa rõ.',
 'question_intent_clarity':'Mục tiêu: '+s['objective']+'. Phạm vi đã nêu trong câu hỏi và metadata; không suy rộng ngoài source snapshot.',
 'question_answer_relevance':s['content_assessment'],
 'source_attribution_accuracy':'Tên văn bản chính thức, số hiệu, Điều/khoản/điểm đối chiếu citation với projection V2 và evidence spans; không xác minh hiệu lực hiện hành.',
 'article_clause_point_scope':json.dumps(r['question_scope'],ensure_ascii=False),
 'legal_actor_preservation':s['must_preserve'],
 'rights_obligations_preservation':s['must_preserve'],
 'conditions_exceptions_preservation':s['must_preserve']+' Chỉ kiểm tra điều kiện/ngoại lệ trong phạm vi mục tiêu; không tự suy ra không có ngoại lệ ngoài nguồn.',
 'quantities_units_deadlines':('Giữ nguyên: '+json.dumps(r['risk_classification_proposal']['legal_numeric_in_selected_evidence'],ensure_ascii=False)) if not clar else 'Hỏi dữ kiện đang có, không tự xác định ngày hết hạn hoặc tuổi/đơn vị chưa được cung cấp.',
 'and_or_relationships':s['must_preserve']+' Đánh giá chủ thể và các nhánh liên kết theo ngữ cảnh, không dựa riêng token AND/OR.',
 'parent_context_preservation':'Giữ phần dẫn Điều/khoản trong contextual_evidence; điểm a/b Điều 24 thuộc khoản 2. Dấu chấm phẩy cuối điểm a không là mất nội dung.',
 'required_dependency_completeness':'Không có required dependency được sử dụng trong scoped lookup này; nguồn khác/amendment không được dùng suy kết luận. Chưa chứng minh closure toàn corpus.',
 'unsupported_additions':('Không có kết luận pháp lý tình huống; yêu cầu không cung cấp định danh là hướng dẫn hội thoại, không gán thành quy định luật.' if clar else 'Đọc mục tiêu và từng mệnh đề theo nội dung bắt buộc bên trên, chưa thấy khẳng định pháp lý ngoài phạm vi trích dẫn trong original.'),
 'answer_completeness':s['must_preserve']+' '+s['remaining_limitations'],
 'answer_redundancy':s['content_assessment'],
 'practical_usefulness':('Làm rõ thông tin; chưa giải quyết tình huống thực tế và không cần định danh cá nhân.' if clar else 'Hữu ích cho tra cứu quy tắc: '+s['objective']+'. Chưa chứng minh năng lực áp dụng nhiều nguồn/tình huống.'),
 'training_diversity_contribution':'Mục tiêu '+s['objective']+'; type '+r['primary_question_type']+'. '+('Clarification bổ sung hành vi hỏi lại.' if clar else 'Original extractive; không tính cùng nguồn là duplicate. Chưa có practical reasoning benchmark.')}
 result={}
 for dim in DIMENSIONS:
  st='AI_NO_ISSUE_FOUND_WITHIN_STATED_SCOPE'
  if dim in ['question_naturalness','answer_redundancy'] and s['revision']:st='AI_PRESENTATION_IMPROVEMENT_PROPOSED'
  if dim=='training_diversity_contribution':st='AI_LIMITED_DIVERSITY'
  if dim=='practical_usefulness':st='AI_CLARIFICATION_ONLY' if clar else 'AI_LOOKUP_ONLY_NOT_PRACTICAL_REASONING'
  result[dim]={'assessment':st,'observation':observations[dim],'evidence_ids':[b['evidence_id'] for b in refs],'verification':'AI_ASSESSMENT_NOT_HUMAN_APPROVED'}
 return {'original_candidate_id':r['candidate_id'],'original_payload_sha256':digest(r),'display_number':s['display_number'],'source_record_ids':r['source_record_ids'],'ai_assessment':s['content_assessment'],'criteria':result,'evidence_supporting_assessment':refs,'legal_content_to_preserve':s['must_preserve'],'detected_issues':[{'severity':'P2','category':'PRESENTATION_OR_TARGETING','description':s['content_assessment']}] if s['revision'] else [],'severity':'P2' if s['revision'] else 'NONE_DETECTED_IN_SCOPE','recommended_action':s['recommended_action'],'source_fidelity':'AI_NO_CHANGE_FOUND_IN_ORIGINAL_EXTRACTION','semantic_completeness':'AI_SCOPED_NO_OMISSION_FOUND_NOT_INDEPENDENTLY_VERIFIED','answer_presentation_quality':'IMPROVEMENT_PROPOSED' if s['revision'] else 'KEEP_ORIGINAL_PROPOSED','practical_reasoning_capability':'NOT_DEMONSTRATED','remaining_limitations':[s['remaining_limitations'],LIMIT],'human_review':'PENDING','authenticated_approval':'NOT_PROVIDED','release_eligible':False,'training_export_eligible':False}

def validate_revision(v,original,spec,c):
 assert v['parent_candidate_id']==original['candidate_id'] and v['parent_payload_sha256']==digest(original),'BAD_PARENT'
 assert v==revision(original,spec),'REVISION_CONTRACT_MISMATCH'
 p=v['revision_payload'];assert v['revision_payload_sha256']==digest(p),'PAYLOAD_DIGEST_MISMATCH'
 for field in ['source_record_ids','dependency_source_ids','source_fingerprints','source_group_id','historical_exposure','source_temporal_scope','required_evidence','contextual_evidence','optional_evidence','question_scope','answer_scope']:
  assert p[field]==original[field],field
 assert not any(p[k] for k in ['release_eligible','training_export_eligible','current_law_certified'])
 assert all(p['reviewer_provenance'][k] is None for k in ['human_decision','reviewer_name','reviewed_at','reviewer_rationale','human_correction']) and not p['reviewer_provenance']['approval_receipts']
 assert p['review_status']=='PENDING' and v['human_approval'] is None and v['semantic_verification']=='UNKNOWN'
 assert set(p['source_record_ids']).isdisjoint(read('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')['protected_source_ids'])
 return True

def distribution(rows,revs,ai,c):
 counter=lambda field:dict(Counter(r[field] for r in rows))
 def lengths(key):
  vals=[len(g.base.tokens(r[key])) for r in rows];chars=[len(r[key]) for r in rows]
  return {'unit':'Unicode word tokens, not model tokens','min':min(vals),'max':max(vals),'mean':round(sum(vals)/len(vals),2),'character_min':min(chars),'character_max':max(chars),'per_candidate':{r['candidate_id']:{'words':len(g.base.tokens(r[key])),'characters':len(r[key])} for r in rows}}
 groups=defaultdict(list);sources=defaultdict(list)
 for r in rows:groups[r['source_group_id']].append(r['candidate_id']);sources[r['source_record_ids'][0]].append(r['candidate_id'])
 overlaps=[]
 for i,r in enumerate(rows):
  for q in rows[i+1:]:
   if set(r['source_record_ids'])&set(q['source_record_ids']):
    overlaps.append({'left':r['candidate_id'],'right':q['candidate_id'],'left_type':r['primary_question_type'],'right_type':q['primary_question_type'],'assessment':'AI_RELATED_SCOPE_DISTINCT_OBJECTIVE_KEEP_FOR_REVIEW','action':'NO_AUTOMATIC_REMOVAL','reason':'Compare full/narrow scope or distinct clauses or rule/clarification; see per-item objective assessments.'})
 hist=g.historical_questions(c,g.base.read(g.imported.P+'final_selected_pilot_candidates.jsonl'))
 dedup=g.dedup(rows,hist)
 revision_comparison=g.dedup([v['revision_payload'] for v in revs],[{'id':r['candidate_id'],'question':r['question'],'answer':r['proposed_answer'],'category':'frozen_original_batch1'} for r in rows]+hist)
 rvby={v['parent_candidate_id']:v for v in revs};strategies=Counter(rvby[r['candidate_id']]['revision_payload']['answer_strategy'] if r['candidate_id'] in rvby else 'CLARIFICATION' if r['primary_question_type']=='CLARIFICATION' else 'VERBATIM_EXTRACTIVE' for r in rows)
 body=lambda r:r['proposed_answer'].split('\n\nNguồn (snapshot):',1)[0]
 return {'scope':'SNAPSHOT_ONLY_CANDIDATE_ONLY_AI_ASSISTED_REVIEW','original_candidates':len(rows),'distinct_source_records':len(sources),'domains':counter('domain'),'documents':dict(Counter(r['document_numbers'][0] for r in rows)),'source_records':dict(sources),'recommendations':dict(Counter(a['recommended_action'] for a in ai)),'question_types':counter('primary_question_type'),'original_answer_strategy':{'VERBATIM_EXTRACTIVE':40,'CLARIFICATION':3,'FAITHFUL_PARAPHRASE':0,'STRUCTURED_EXPLANATION':0,'MULTI_CLAUSE_SYNTHESIS':0,'CONDITIONAL_EXPLANATION':0},'strategy_method':'Primary realization strategy. Concatenating multiple verbatim clauses remains VERBATIM_EXTRACTIVE, not synthesis. Only citation suffix excluded from full-source body comparison; headings included. Strategy labels concern realization of the scoped content, not full-article body equality. All40 substantive answers were individually compared with scoped source units.','extractive_original_count':40,'extractive_percent_of_all':round(40/43*100,2),'extractive_percent_of_nonclarification':100,'normalized_full_source_bodies_including_headings':sum(g.base.norm(body(r))==g.base.norm(c['projection'][r['source_record_ids'][0]]['full_content']) for r in rows),'counterfactual_all_revision_selected_strategy':dict(strategies),'counterfactual_only_not_human_selection':True,'risk_level':counter('risk_level'),'question_length':lengths('question'),'answer_length':lengths('proposed_answer'),'historical_exposure':{'train_exposed_candidates':sum(bool(r['historical_exposure']['train_sample_ids']) for r in rows),'validation_exposed_candidates':sum(bool(r['historical_exposure']['validation_sample_ids']) for r in rows),'per_candidate':{r['candidate_id']:r['historical_exposure'] for r in rows},'semantic_and_base_pretraining':'UNKNOWN; not proof of unseen content'},'source_component_groups':dict(groups),'actual_split_assignments':None,'same_source_related_objectives':overlaps,'original_dedup_recomputed':dedup,'revision_dedup_candidates':revision_comparison,'revision_dedup_interpretation':'Parent/revision lexical matches are expected alternative versions. No deletion or selection. Nonparent matches need content review, not sole similarity evidence.','practical_application':{'count':0,'clarification':3,'coverage':'PARTIAL_INFORMATION_GAPS_ONLY','hypothetical_feasibility':'Conditional single-source scenarios feasible after explicit fact assumptions and scope restriction: LAB26 agreed wage/base; BLDS279 specified goods/quality agreement; LAB155 renewal history. No scenario candidates generated in TaskB; no claim of current-law application.','defer_when':'Missing date/facts, contested qualification, validity or external dependency needed.'},'new_sources_added':0}

def export_schema(inv):
 nullable={'type':['string','null']}
 props={k:nullable for k in ['actual_reviewer_identity','actual_review_timestamp','review_scope','rationale','remaining_limitations']}
 props.update(original_candidate_id={'enum':[i['original_candidate_id'] for i in inv['items']]},payload_selection={'enum':[None,'KEEP_ORIGINAL','SELECT_REVISION']},selected_payload_id=nullable,selected_payload_digest={'type':['string','null'],'pattern':'^[0-9a-f]{64}$'},decision={'enum':[None,'ACCEPT_AS_SCOPED','NEEDS_CORRECTION','DEFER','EXCLUDE','NEEDS_EXPERT_REVIEW']},saved={'type':'boolean'},review_record_status={'enum':['DRAFT_NOT_COUNTED','DECLARED_CONTENT_REVIEW_UNAUTHENTICATED']},content_checklist={'type':'object','required':CHECKS,'additionalProperties':False,'properties':{c:{'enum':[None,'OK','ISSUE','NOT_APPLICABLE']} for c in CHECKS}})
 record={'type':'object','required':list(props),'additionalProperties':False,'properties':props}
 top={'schema_version':{'const':inv['schema_version']},'batch_inventory_digest':{'const':inv['batch_inventory_digest']},'snapshot_scope':{'const':'SNAPSHOT_ONLY'},'submission_kind':{'const':'UNAUTHENTICATED_RESEARCHER_CONTENT_REVIEW_SUBMISSION'},'authenticated_approval_verified':{'const':False},'release_eligible':{'const':False},'training_export_eligible':{'const':False},'records':{'type':'array','minItems':43,'maxItems':43,'items':record}}
 return {'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Batch1 researcher content review backup; not approval','description':'Structural schema only. Runtime validateImport additionally checks unique43IDs, selected payload binding, complete saved decisions, date/timezone, checklist and no ACCEPT with ISSUE. Drafts are intentionally resumable. Manifest pins inventory payloads.','type':'object','required':list(top),'additionalProperties':False,'properties':top}

def build():
 rows,specs,c=load();ai=[assessment(r,s) for r,s in zip(rows,specs)];revs=[revision(r,s) for r,s in zip(rows,specs) if s['revision']]
 for v in revs:
  n=next(i for i,r in enumerate(rows) if r['candidate_id']==v['parent_candidate_id']);validate_revision(v,rows[n],specs[n],c)
 dist=distribution(rows,revs,ai,c);by={v['parent_candidate_id']:v for v in revs};items=[]
 for r,s,a in zip(rows,specs,ai):
  rid=r['source_record_ids'][0];v=by.get(r['candidate_id']);refs=r['required_evidence']+r['contextual_evidence']+r['optional_evidence']
  items.append({'display_number':s['display_number'],'original_candidate_id':r['candidate_id'],'original_payload_sha256':digest(r),'original_payload':r,'revision':v,'domain':r['domain'],'question_type':r['primary_question_type'],'risk':r['risk_level'],'ai_recommendation':a['recommended_action'],'ai_assessment':a,'source_text':c['projection'][rid]['full_content'],'source_record_id':rid,'source_sha256':c['projection'][rid]['content_fingerprint'],'source_temporal_scope':r['source_temporal_scope'],'evidence_spans':[{'start':b['source_span']['start'],'end':b['source_span']['end'],'evidence_id':b['evidence_id'],'role':'context' if b in r['contextual_evidence'] else 'optional_reference' if b in r['optional_evidence'] else 'required_evidence'} for b in refs],'citation':r['proposed_answer'].split('Nguồn (snapshot): ',1)[1]})
 binding=[{'original_candidate_id':i['original_candidate_id'],'original_payload_sha256':i['original_payload_sha256'],'revision_id':i['revision']['revision_id'] if i['revision'] else None,'revision_payload_sha256':i['revision']['revision_payload_sha256'] if i['revision'] else None} for i in items]
 inv={'schema_version':'task630b-review-submission-1','inventory_version':'task630b-review-inventory-1','batch_inventory_digest':digest(binding),'inventory_digest_method':'SHA256 canonical JSON (UTF8 sorted keys, compact separators) of ordered payload binding list; entire inventory is additionally pinned in authoritative manifest','payload_bindings':binding,'checks':CHECKS,'items':items,'scope':['SNAPSHOT_ONLY','CANDIDATE_ONLY','AI_ASSISTED_REVIEW','HUMAN_REVIEW_REQUIRED'],'authenticated_approval_verified':False,'release_eligible':False,'training_export_eligible':False}
 jl=lambda xs:''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in xs).encode()
 out={D+'batch1_ai_review_results.jsonl':jl(ai),D+'batch1_revision_candidates.jsonl':jl(revs),D+'batch1_distribution_report.json':encode(dist),D+'batch1_review_inventory.json':encode(inv)}
 template=(ROOT/(D+'workspace_template.html')).read_text();script=(ROOT/(D+'workspace_script.js')).read_text()
 data=json.dumps(inv,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
 out[D+'batch1_review_export_schema.json']=encode(export_schema(inv))
 out[D+'batch1_review_workspace.html']=template.replace('__DATA_JSON__',data).replace('__SCRIPT_JS__',script).encode()
 compare='# Batch1 — original/revision comparison\n\n22 AI proposals; no automatic replacement. All originals frozen. All proposed revisions PENDING; paraphrase semantic verification UNKNOWN. Display numbers follow JSONL order and differ from grouped Markdown packet order; stable IDs are authoritative.\n'
 for v in revs:
  original=next(r for r in rows if r['candidate_id']==v['parent_candidate_id']);proposed=v['revision_payload']
  before='Question:\n'+original['question']+'\n\nAnswer:\n'+original['proposed_answer']+'\n'
  after='Question:\n'+proposed['question']+'\n\nAnswer:\n'+proposed['proposed_answer']+'\n'
  display_diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='original',tofile='AI-proposed-revision',n=0))
  compare+='\n## '+v['parent_candidate_id']+'\n\nRevision: `'+v['revision_id']+'`\n\n'+v['rationale']+'\n\nMust preserve: '+v['legal_content_to_preserve']+'\n\n```diff\n'+display_diff+'```\n\nRemaining: '+v['remaining_limitations']+'\n'
 out[D+'batch1_revision_comparison.md']=compare.encode()
 audit='''# Batch1 — AI-assisted quality audit

43/43 actual Q/A pairs read alongside all24 full source snapshots, scoped quotes and parent context. This is AI review, not researcher/expert content approval. 21 KEEP_ORIGINAL,22 PROPOSE_REVISION,0 DEFER/EXCLUDE_CANDIDATE/NEEDS_EXPERT_REVIEW proposals. Human review remains PENDING43. No confirmed substantive legal error found within the narrowly stated original snapshot objectives; this is not a validated accuracy result or expert/current-law conclusion.

Source fidelity: source ID, source fingerprint, Unicode spans, quote and citation checked technically. Semantic completeness: each objective and actor/conditions/exceptions/quantities/logic considered in authored per-item notes; lexical identity was not the sole basis. Presentation:22 P2 targeting/clarity improvements. Practical reasoning: not demonstrated;40 lookup/extraction and3clarifications. No forced paraphrase of already clear short lists or dense obligations. All22 revisions are AI proposals with semantic verification UNKNOWN.

40/43 (93.02%) answers are VERBATIM_EXTRACTIVE,40/40 nonclarifications;3/43(6.98%) CLARIFICATION. A multi-clause quotation remains extractive;5 MULTI_CLAUSE question types do not imply5 syntheses.14 bodies match full sources after NFC/casefold/whitespace normalization including headings; this differs from40 scoped extractions. Counterfactual revision strategies in JSON are not actual human selections.

Concrete issues: LAB13 clause1 answer includes an initial definition despite a renamed-agreement question; propose only the relevant conditional test, preserving paid work, wage AND management/direction/supervision. LAB194 repeats the same limitation origin three times; group the three periods while retaining discovery origin and collective RIGHTS scope. BLDS311 must keep (cancel AND compensation) OR (maintain AND accept third-party rights). BLDS279 must retain the average-quality fallback only for generic goods without quality agreement. BLDS328 must keep all3 outcomes and the differently-agreed exception without claiming refund double in all cases. BLDS336 future guarantee excludes obligations arising AFTER death/termination; it does not cancel existing obligations. These are preservation targets, not allegations that original quotes were wrong.

ED24 point a ends in a semicolon because it is one complete original point, not a truncated answer; parent clause2 is retained. EDU90 dense obligations kept verbatim to avoid dropping care, school activities or prohibition on harming teachers. Related whole-article/narrow-clause objectives retained, not deleted because of shared law.

Original risk HIGH43 is a coarse inherited review priority: V3 explicitly retains original HIGH even when no specific risk cue remains. It must not be reported as43 equally complex or numeric rules. Separate risk axes in risk report; all43 require review.9 source records/15candidates carry declared amendment/effective-date relationships. Their text is pinned ORIGINAL_ONLY_NOT_CONSOLIDATED, not verified current law; amendment documents were not used as evidence.

See batch1_ai_review_results.jsonl for all17 dimensions per item, source evidence, must-preserve content, remaining limitations and stable original IDs; comparison for22 full diffs; distribution JSON for all counts, lengths, exposures, groups and recomputed lexical candidates. No source expansion, automatic choice, expert finding or training serialization.

## Per-item decisions proposed by AI

| JSONL number | Original stable ID | AI action | Scope and finding |
|---|---|---|---|
'''
 for s in specs:audit+='|'+str(s['display_number'])+'|'+s['original_candidate_id']+'|'+s['recommended_action']+'|'+s['objective']+': '+s['content_assessment'].replace('|','/')+'|\n'
 out[D+'batch1_quality_audit.md']=audit.encode()
 out[D+'batch1_risk_analysis.md']=risk_report(rows,revs).encode()
 out[D+'generator_improvement_recommendations.md']=GENERATOR.encode()
 out[D+'task630c_expansion_readiness_plan.md']=PLAN.encode()
 out[D+'START_HERE.md']=START.encode()
 return out,inv,dist

def risk_report(rows,revs):
 rv={v['parent_candidate_id'] for v in revs};reasons=Counter(x for r in rows for x in r['risk_reasons'])
 text='# Batch1 — risk axes, without changing frozen labels\n\nOriginal HIGH43/43 retained. Review requirement is43/43 for every candidate, regardless of complexity; it is not a calibrated legal risk probability. All22 transformed proposals add semantic-transformation risk and remain HIGH/full review. No label downgrade.\n\nInherited V3 code: proposed HIGH if specific cues OR previous HIGH; fallback RETAIN_HIGH_FOR_FULL_REVIEW_SCOPE_NOT_NUMERIC_CLAIM. Numeric false positives corrected in6.30A do not make legal numbers disappear. Structural article/clause/document numbers are not amounts, percentages, ages or legal limitation periods. V3 digit regex does not enumerate spelled-out quantities: LAB155 “một lần” needs explicit content review alongside two “02 năm” spans. The per-item must-preserve note and proposed answer retain the one-renewal cap; numeric occurrence counts below are digit-form counts, not full semantic quantity coverage.\n\nOriginal reasons counts (may overlap):\n\n'+json.dumps(dict(reasons),ensure_ascii=False,indent=2)+'\n\n| ID | Legal complexity (AI proposal) | Numeric/temporal | Transformation | Dependencies | Review |\n|---|---|---|---|---|---|\n'
 for r in rows:
  kind=r['primary_question_type'];complexity='BRANCHED_OR_MULTI_UNIT' if kind in ['MULTI_CLAUSE','CONDITIONS','EXCEPTIONS'] else 'INFORMATION_GAPS' if kind=='CLARIFICATION' else 'BOUNDED_LOOKUP'
  num=r['risk_classification_proposal']['legal_numeric_in_selected_evidence'];temporal='DECLARED_VERSION_RELATION_ORIGINAL_ONLY' if r['source_temporal_scope']['declared_version_relationships'] else 'CURRENT_LAW_UNVERIFIED'
  text+='|'+r['candidate_id']+'|'+complexity+'|'+str(len(num))+' digit-form legal numeric occurrences; '+temporal+'|'+('AI_PARAPHRASE_REVIEW_PENDING' if r['candidate_id'] in rv else 'NONE_NEW_ORIGINAL_ONLY')+'|0 used external required dependencies; global closure unverified|FULL_HUMAN_REVIEW_PENDING|\n'
 return text
GENERATOR='''# Generator recommendations — no V3 implementation change

The frozen43 were built by source-objective registry V3, not general intent understanding. Do not edit frozen generator/specs: config SHA participates in all original IDs. Keep code/version lineage and use a separately approved namespace/version for future generation.

Use question intent before selecting evidence: narrow tests such as LAB13 renamed agreement need relevant paragraph with preserved parent; full-article requests require all scoped clauses. A nonextractive renderer should carry a claim/evidence and must-preserve obligation plan, including actors, if/unless clauses, AND/OR branches, numbers/units and time origins. Keep quote-list lookup as a legitimate strategy; use grouping only where it improves comprehension. For LAB194 share a common origin after listing all mechanisms; never delete the collective-rights qualifier.

Separate question type from answer strategy. MULTI_CLAUSE quotations are not synthesis. CONDITIONS/EXCEPTIONS depend on semantic role, not word alone. Keep negative regression564 for conditional “không áp dụng” versus genuine exception. No numerical balancing quotas without benchmark need/source coverage/human capacity. Numeric risk should inspect selected content, not headings or amounts elsewhere in the article. Distinguish complexity, numeric/temporal, transformation, dependency and required review.

Question naturalness: remove repeated “quy định như thế nào tại khoản...” when a direct self-contained question is sufficient. Citation remains exact in answer and metadata; dropping all scope is not diversity. Clarification is appropriate for missing facts, not a replacement for easy general lookup. Keep personal identifiers unnecessary. Practical scenarios need explicit hypothetical facts, bounded sources, all dispositive conditions and distinct evaluation; they are not generated here.

No production serialization or system instruction changed.22 revisions are proposals, not a new deployed generator or semantically verified paraphrase model. Determine renderer quality from actual human feedback/independent benchmark, not number of passing integrity tests.
'''
PLAN='''# Task6.30C — readiness proposal only

EXECUTION AUTHORIZED NO. Ready for Task6.30C NO. No expansion performed.

1. Human reads43 originals,22 alternative revisions and sources in workspace. Explicit payload selection differs from content decision. Resolve NEEDS_CORRECTION with a new revision and review; DEFER/EXCLUDE/expert pending do not enter accepted inventory. Preserve pilot19 expert status and accepted27.
2. Import real review JSON after verifying inventory/payload SHA and43 decisions, scope/rationale/checklist/timezone/actual reviewer. Do not substitute AI notes for human provenance. Keep authenticated approval and training-release gate separate.
3. Use the observed feedback and independent benchmark needs to allocate next source budget: labor15, education14, housing14 is superficially balanced but document91/2015 supplies13 of14housing,27/2023only1. Types9clause/8article/7condition/6rights/5multi/3exception/3clarification/2point/0practical; strategies40verbatim/3clarification. Increase useful strategy variety and intent coverage only where source/facts support it; no arbitrary quotas or forcing difficult sources.
4. Same-source objective overlaps and full/narrow scope are legitimate, but test for templated intent redundancy and historical source exposure. Source-component grouping remains essential; no splitting alternative versions across train/val. Preserve414/423/437 and derivatives/required contextual dependencies; no new sources in B. Exposure in old train/val is not base-pretraining evidence or memorization proof.
5. Before any expansion, freeze source inventory, amendment/current-law intent scope, independent benchmark references/rubric/holdout and actual review budget.9original-only sources with amendment metadata must not be silently consolidated. If current law is required, resolve authoritative external evidence in a separately authorized task.
6. Prioritize bounded hypothetical cases (wage threshold, agreed quality/default delivery, permit renewal history) only after facts and all relevant conditions can be enumerated from admitted sources; defer external qualification or missing dependency. These are feasibility examples, not new QA candidates or approval.
7. Release/export/Colab/training remain separately gated. No training-ready data created. Authenticated approval NOT_PROVIDED; expert/benchmark review remains pending. No claim of Adapter improvement without independent evaluation.
'''
START='''# Batch1 — review43 original payloads and22 AI revisions

[Mở workspace offline](batch1_review_workspace.html) • [Audit43mẫu](batch1_quality_audit.md) • [22diffs](batch1_revision_comparison.md) • [Distribution](batch1_distribution_report.json) • [Risk](batch1_risk_analysis.md).

Read the source at left and original at right; highlighted spans are evidence/context, not a semantic approval. Open AI assessment and proposed revision/diff. Choose KEEP_ORIGINAL or SELECT_REVISION, then review the selected payload with all10checks. Selection alone does not approve it. No choice, decision, identity, timestamp or checklist is prefilled. Explicitly save; use previous/next, pending and filters. Alt+Left/Right navigates; Alt+P jumps pending. Download JSON regularly; CSV is for inspection, JSON is the resume/import format. LocalStorage is scoped by inventory digest; if unavailable, keep JSON backups.

43slots always remain43 even with22 alternative versions; originals never overwritten. Display numbers follow JSONL order, not grouped Markdown order: Batch1number19 is EDU22, not prior pilot19. Stable original/selected IDs and payload hashes are authoritative.

21KEEP_ORIGINAL and22PROPOSE_REVISION are AI recommendations only. All43 human decisions PENDING. Typed reviewer identity is a declaration, not authenticated approval. No Gold/training release or Task6.30C execution. Pilotaccepted27 unchanged; pilot19 still NEEDS_EXPERT_REVIEW.

Scope is pinned ORIGINAL SNAPSHOT only, not current/consolidated law. Amendment metadata and historical exposure are shown. No API/backend/network. This file and exports contain legal source/QAs; source annotations do not establish general semantic correctness. Paraphrase proposals have UNKNOWN semantic verification until actual review.
'''
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--reproduce',action='store_true');a=p.parse_args();out,inv,dist=build()
 if a.write:
  for path,h in read(D+'pre_task_snapshot.json')['snapshot'].items():assert sha(path)==h,path
  assert all(not (ROOT/path).exists() for path in out),'EXISTING_OUTPUT'
  for path,b in out.items():safe_write(path,b)
 if a.reproduce:
  for path,b in out.items():assert (ROOT/path).read_bytes()==b,path
 print(json.dumps({'originals':43,'revisions':len([i for i in inv['items'] if i['revision']]),'inventory_digest':inv['batch_inventory_digest'],'outputs':len(out),'recommendations':dist['recommendations']},indent=2))
