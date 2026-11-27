"""Deterministic evidence-first generation; research candidates only."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sft_candidate_v2 import *

def selection(c):
 protected=set(c['protection_base'])|c['regression_protected_ids'];links=[{'source_record_id':r,'kind':'HISTORICAL_REGRESSION_SOURCE_TEST_ONLY'} for r in sorted(c['regression_protected_ids']-c['protection_base'])]
 groups=defaultdict(set)
 for rid in sorted(c['projection']):
  for u in c['by_source'][rid]:
   if u['evidence_type'] in {'ARTICLE','CLAUSE','POINT'}:
    k=alias_key(u['evidence_text'])
    if k and (u['evidence_type']=='ARTICLE' or len(k.split())>=CONFIG['alias_min_words']):groups[k].add(rid)
 # Fixed-point exact parent/child derivative guard across entire approved pool.
 changed=True
 while changed:
  changed=False
  for key,ids in groups.items():
   overlap=ids&protected
   if overlap:
    for rid in sorted(ids-protected):
     links.append({'source_record_id':rid,'protected_source_record_id':sorted(overlap)[0],'kind':'EXACT_UNIT_DERIVATIVE','normalized_text_sha256':rawsha(key)});protected.add(rid);changed=True
 triage={};feats={}
 for rid,p in c['projection'].items():
  f=features(c,rid);feats[rid]=f;reason=[]
  if p['hierarchy']['source_fields'].get('is_annex'):reason.append('ANNEX_SCOPE_DEFERRED_FOR_INITIAL_EXTRACTIVE_PILOT')
  if f['cross_reference_complexity']:reason.append('REQUIRED_REFERENCE_OR_TEMPORAL_SCOPE_UNRESOLVED')
  if f['words']>900:reason.append('LONG_ARTICLE_REQUIRES_SEPARATE_SCOPE_REVIEW_NOT_TRUNCATED')
  arts=[u for u in c['by_source'][rid] if u['evidence_type']=='ARTICLE']
  if len(arts)!=1 or arts[0]['evidence_text']!=p['full_content']:reason.append('ARTICLE_UNIT_NOT_FULL_SOURCE')
  triage[rid]=reason
 # Near matching is only a conservative lexical screen, but every otherwise
 # eligible source is screened; pending checks cannot silently count as PASS.
 changed=True
 while changed:
  changed=False;index=ProtectionIndex(c,protected)
  for rid in sorted(c['projection']):
   if rid in protected or triage[rid]:continue
   hits=index.matches(c,rid)
   if hits:protected.add(rid);links.extend(hits);changed=True
 inventory=[]
 for rid in sorted(c['sources']):
  if rid not in c['projection']:status='EXCLUDED';reason=['NOT_APPROVED_ONLY_METADATA_IDENTITY']
  elif rid in protected:status='EXCLUDED';reason=['PILOT_PROTECTION_SET_DIRECT_ALIAS_OR_DERIVATIVE']
  elif triage[rid]:status='DEFERRED';reason=triage[rid]
  else:status='ELIGIBLE_SCOPED_CANDIDATE_GENERATION';reason=['APPROVED_IDENTITY_NO_UNRESOLVED_REQUIRED_REFERENCE_LEXICAL_ALIAS_SCREEN_CLEAR']
  inventory.append({'source_record_id':rid,'status':status,'reasons':reason,'features':feats.get(rid),'semantic_approval':False})
 eligible=[r['source_record_id'] for r in inventory if r['status']=='ELIGIBLE_SCOPED_CANDIDATE_GENERATION'];selected=[];doc_counts=Counter();seen=set()
 # Gain score selects structural coverage, not yield. Two records/document is a
 # ceiling, not a domain quota. Hash tie breaker is seed-bound and stable.
 while len(selected)<CONFIG['max_distinct_sources']:
  options=[rid for rid in eligible if rid not in selected and doc_counts[feats[rid]['document']]<CONFIG['max_per_document']]
  if not options:break
  def tags(rid):
   f=feats[rid];return {'doc:'+f['document'],'domain:'+f['domain'],'length:'+('short' if f['words']<100 else 'medium' if f['words']<350 else 'long'),'depth:'+str(f['hierarchy_depth'])}|{k for k in ['conditions','exceptions','rights','numeric'] if f[k]}|({'points'} if f['points'] else set())|({'multi_clause'} if f['clauses']>=3 else set())
  rid=min(options,key=lambda r:(-sum(4 if t.startswith('domain:') else 3 if t.startswith('doc:') else {'exceptions':7,'conditions':5,'points':5,'multi_clause':5,'numeric':4,'rights':4}.get(t,1) for t in tags(r)-seen),digest([CONFIG['seed'],r])))
  selected.append(rid);seen.update(tags(rid));doc_counts[feats[rid]['document']]+=1
 protection={'protected_source_ids':sorted(protected),'minimum_accepted_423_ids':sorted(c['protection_base']),'original_414_ids':sorted(c['old_blocked']),'additional_alias_derivative_links':links,'closure':'SCOPED_LEXICAL_CONSERVATIVE_NOT_GLOBAL_SEMANTIC_CLOSURE','active_for':'TASK629A_CANDIDATE_GENERATION_ONLY','semantic_alias_closure':'UNVERIFIED','config':CONFIG}
 plan={'primary_source_ids':selected,'dependency_source_ids':[],'contextual_source_ids':[],'actual_source_union':sorted(selected),'distinct_source_count':len(selected),'limit':25,'selection_method':'Deterministic feature gain + document ceiling + seed-bound digest tie-breaker','rationales':{r:{'features':feats[r],'reason':'Coverage/stratum gain; eligible before selection; not chosen by candidate yield'} for r in selected},'domain_distribution':dict(Counter(feats[r]['domain'] for r in selected)),'document_distribution':dict(doc_counts),'seed':CONFIG['seed'],'unselected_eligible_source_ids':sorted(set(eligible)-set(selected))}
 return inventory,protection,plan

def source_binding(u):
 return {'source_record_id':u['source_record_id'],'source_sha256':u['source_content_sha256'],'evidence_id':u['evidence_id'],'source_span':u['evidence_span'],'quote':u['evidence_text'],'hierarchy_path':u['hierarchy_path'],'clause_id':u['clause_id'],'point_id':u['point_id'],'status':'PROPOSED_SOURCE_BOUND_NOT_GOLD'}
PATTERNS={'conditions':r'\bnếu\b|\bkhi\b|trường hợp|điều kiện','exceptions':r'\btrừ\b|ngoại lệ|không áp dụng','limitations':r'ít nhất|tối đa|không quá|tối thiểu|từ\s+\d',
 'actors':r'người lao động|người sử dụng lao động|bên bán|bên mua|bên có nghĩa vụ|bên có quyền|học sinh|sinh viên|cơ sở giáo dục|chủ sở hữu|bên thuê',
 'rights':r'có quyền|\bđược\b','obligations':r'\bphải\b|nghĩa vụ|trách nhiệm','quantities':r'\d','logical_relations':r'\bvà\b|\bhoặc\b|\bnếu\b|\btrừ\b'}
QUESTION_TEMPLATES={
 'ARTICLE_FULL':['Hãy trình bày đầy đủ nội dung của {loc} theo snapshot, gồm cả các đoạn không đánh số.','Nội dung trọn vẹn được ghi tại {loc} là gì? Giữ cả điều kiện và giới hạn trong nguồn.'],
 'CLAUSE_SPECIFIC':['Riêng {loc} quy định những nội dung nào? Chỉ trả lời đúng phạm vi khoản và phần dẫn cần thiết.','Tôi muốn đọc nội dung của {loc}, cùng ngữ cảnh bắt buộc của khoản này.'],
 'POINT_SPECIFIC':['{loc} nêu nội dung gì khi đọc cùng phần dẫn của khoản chứa điểm đó?','Hãy trích {loc} và giữ nguyên phần dẫn làm rõ chủ thể, điều kiện của điểm.'],
 'MULTI_CLAUSE':['Hãy trình bày chung các khoản được chỉ rõ tại {loc}, giữ nguyên điều kiện và phạm vi của từng khoản.'],
 'CONDITIONS':['Ở {loc}, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.'],
 'EXCEPTIONS':['Đọc {loc}, cần giữ cả quy tắc và trường hợp loại trừ nào? Trích nguyên văn quy định có ngoại lệ.'],
 'RIGHTS_AND_OBLIGATIONS':['Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại {loc} được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.'],
 'CLARIFICATION':['Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về {loc}. Có thể kết luận áp dụng cho tôi ngay không?']}
CLARIFICATION_ANSWER='Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.'

def make_candidate(c,rid,kind,unit_ids,config_digest=None):
 p=c['projection'][rid];us=[c['units'][id] for id in unit_ids];contexts=unit_context(c,rid,us) if kind!='CLARIFICATION' else []
 binds=[source_binding(u) for u in us] if kind!='CLARIFICATION' else [];loc=citation(p,us)
 templates=QUESTION_TEMPLATES[kind];template_index=int(digest([rid,kind])[:8],16)%len(templates);question=templates[template_index].format(loc=loc)
 answer=CLARIFICATION_ANSWER if kind=='CLARIFICATION' else '\n\n'.join(b['quote'] for b in contexts+binds)+'\n\nNguồn (snapshot): '+loc+'.'
 scope={'kind':kind,'source_record_ids':[rid],'evidence_ids':unit_ids if kind!='CLARIFICATION' else [],'clause_ids':[u['clause_id'] for u in us if u['clause_id']],'point_ids':[u['point_id'] for u in us if u['point_id']], 'information_gaps':['subject','case_facts'] if kind=='CLARIFICATION' else [],'required_dependency_source_ids':[],'legal_determination':kind!='CLARIFICATION'}
 f=features(c,rid);risks=[]
 for flag in ['conditions','exceptions','numeric']:
  if f[flag]:risks.append(flag.upper())
 if kind in {'MULTI_CLAUSE','POINT_SPECIFIC','CONDITIONS','EXCEPTIONS','PRACTICAL_APPLICATION'}:risks.append('COMPLEX_SCOPE_OR_CONTEXT')
 if kind=='ARTICLE_FULL' and f['clauses']>1:risks.append('MULTI_CLAUSE_COVERAGE')
 source=p['full_content'];content='\n\n'.join(b['quote'] for b in contexts+binds)
 # Bounded assessor consumes answer body, never the legal citation wrapper.
 # Full article equality is alignment only; candidate completeness remains review.
 a=c['bounded_assessor'].assess(content,source,rid)
 quality={'structural_validity':'PENDING_INDEPENDENT_VALIDATION','source_identity_correctness':'APPROVED_PROJECTION_BOUND','evidence_relevance':'DECLARED_SCOPE_EXACT_UNITS','local_claim_correctness':a['semantic_assessment'],'parent_contextual_validity':'SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED','dependency_satisfaction':'NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE','question_level_completeness':'HUMAN_REVIEW_REQUIRED','contradiction':'NOT_VERIFIED_FREE_TEXT','unsupported_additions':'NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT','human_review_status':'PENDING','bounded_assessor_result':a}
 fields={k:[dict(b,semantic_field=k,interpretation_status='PROPOSED_LEXICAL_ROLE_NOT_APPROVED') for b in binds+contexts if re.search(pat,b['quote'],re.I)] for k,pat in PATTERNS.items()}
 group=source_group([rid]);row={'candidate_id':'PENDING','schema_version':SCHEMA_VERSION,'generator_version':VERSION,'generator_family':'deterministic_scope_aware_extraction','generation_strategy':'EVIDENCE_FIRST_EXACT_SOURCE' if kind!='CLARIFICATION' else 'EXPLICIT_MISSING_FACTS_NO_LEGAL_DETERMINATION',
 'generation_config_digest':config_digest or digest(CONFIG),'generation_provenance':{'origin':'AI_DETERMINISTIC_RESEARCH_PROPOSAL','authorization':'researcher_authorization_record.json','template_index':template_index,'model_or_api_used':False},
 'question':question,'proposed_answer':answer,'primary_question_type':kind,'secondary_question_types':[], 'question_scope':scope,'answer_scope':dict(scope),'answer_strategy':'FAITHFUL_SOURCE_EXTRACTION' if kind!='CLARIFICATION' else 'CLARIFICATION_RESPONSE','clarification_required':kind=='CLARIFICATION',
 'source_record_ids':[rid],'official_document_titles':[p['official_title']],'document_numbers':[p['document_number']],'article_numbers':[p['article_number']], 'clause_identifiers':scope['clause_ids'],'point_identifiers':scope['point_ids'],'hierarchy_paths':[u['hierarchy_path'] for u in us],
 'source_fingerprints':{rid:{'raw_utf8_sha256':p['content_fingerprint'],'projection_record_sha256':p['source_record_fingerprint']}},'evidence_unit_ids':[u['evidence_id'] for u in us], 'source_spans':[u['evidence_span'] for u in us],
 'required_evidence':binds,'optional_evidence':[source_binding(u) for u in us] if kind=='CLARIFICATION' else [],'contextual_evidence':contexts,'dependency_source_ids':[],
 'required_content_facets':[dict(b,facet_id='FACET-'+digest([b['evidence_id'],b['source_span']]),semantic_approval='PROPOSED_NOT_GOLD',coverage_role='WHOLE_SCOPED_UNIT_NOT_ATOMIC_LAW') for b in binds],
 'typed_relation_candidates':[{'type':'CONTEXT_REQUIRED','from_evidence':b['evidence_id'],'to_evidence':us[0]['evidence_id'],'source':b,'status':'PROPOSED'} for b in contexts],**fields,
 'structural_validation_status':'PENDING_INDEPENDENT_VALIDATION','source_binding_status':'RESOLVED_APPROVED_PROJECTION','scope_alignment_status':'EXACT_SOURCE_SCOPE_PROPOSED','bounded_semantic_screening_status':a['semantic_assessment'],'screening_dimensions':quality,
 'risk_level':'HIGH' if risks else 'LOW','risk_reasons':risks or ['BOUNDED_DIRECT_RESTATEMENT_OR_NONLEGAL_CLARIFICATION'],'review_required':True,'review_status':'AI_PROPOSED_REVIEW_REQUIRED','review_reasons':['100_PERCENT_PILOT_QA_REVIEW_REQUIRED_IN_TASK629B','SEMANTIC_COMPLETENESS_NOT_HUMAN_VERIFIED'],
 'reviewer_provenance':{'human_decision':None,'human_correction':None,'reviewer_name':None,'reviewed_at':None,'reviewer_rationale':None,'approval_receipts':[]},'release_eligible':False,'training_export_eligible':False,'current_law_certified':False,
 'direct_source_lineage':[{'source_record_id':rid,'projection_record_sha256':p['source_record_fingerprint'],'raw_utf8_sha256':p['content_fingerprint'],'source_location':p['source_location']}],
 'contextual_source_lineage':[{'source_record_id':b['source_record_id'],'evidence_id':b['evidence_id'],'source_span':b['source_span']} for b in contexts],'dependency_lineage':[],
 'alias_resolution_status':'SCOPED_LEXICAL_PROTECTION_CLEAR_SEMANTIC_ALIAS_UNVERIFIED','holdout_check_status':'CLEAR_FOR_DECLARED_PILOT_PROTECTION_ONLY','historical_exposure':dict(c['exposure'][rid],base_model_pretraining_exposure='UNKNOWN',semantic_exposure='UNKNOWN',memorization_proven=False),
 'duplicate_group_id':'DUP-'+digest([norm(question),norm(answer)]),'source_group_id':group,'proposed_split_group':group}
 row['candidate_id']=candidate_id(row);return row

def unit_context(c,rid,us):
 # Reuse span-bound evidence IO, never infer missing source text. Whole clauses
 # include their points and unnumbered tails as extracted in Task628.
 if any(u['evidence_type']=='ARTICLE' for u in us):return []
 result=[];source=c['projection'][rid]['full_content'];article=next(u for u in c['by_source'][rid] if u['evidence_type']=='ARTICLE');children=[u for u in c['by_source'][rid] if u['parent_evidence_id']==article['evidence_id'] and u['evidence_type'] in {'CLAUSE','POINT'}]
 first=min((u['evidence_span']['start'] for u in children),default=len(source));prefix=source[:first].rstrip()
 if prefix:
  result.append({'source_record_id':rid,'source_sha256':rawsha(source),'evidence_id':article['evidence_id'],'source_span':{'start':0,'end':len(prefix),'unit':'unicode_codepoint','end_exclusive':True},'quote':prefix,'hierarchy_path':article['hierarchy_path'],'clause_id':None,'point_id':None,'status':'PROPOSED_REQUIRED_PARENT_CONTEXT'})
 for u in us:
  if u['evidence_type']!='POINT':continue
  parent=c['units'][u['parent_evidence_id']]
  if parent['evidence_type']=='ARTICLE':continue
  points=[v for v in c['by_source'][rid] if v['parent_evidence_id']==parent['evidence_id'] and v['evidence_type']=='POINT'];end=min(v['evidence_span']['start'] for v in points);start=parent['evidence_span']['start'];quote=source[start:end].rstrip()
  if not quote:raise ValueError('missing_point_parent_lead')
  result.append({'source_record_id':rid,'source_sha256':rawsha(source),'evidence_id':parent['evidence_id'],'source_span':{'start':start,'end':start+len(quote),'unit':'unicode_codepoint','end_exclusive':True},'quote':quote,'hierarchy_path':parent['hierarchy_path'],'clause_id':parent['clause_id'],'point_id':None,'status':'PROPOSED_REQUIRED_PARENT_CONTEXT'})
 return list({(b['evidence_id'],b['source_span']['start'],b['source_span']['end']):b for b in result}.values())

def generate(c,plan):
 rows=[];deferred=[];family_seen=set();clarification_domains=set()
 for rid in plan['primary_source_ids']:
  us=sorted(c['by_source'][rid],key=lambda u:(u['evidence_span']['start'],u['evidence_id']));article=next(u for u in us if u['evidence_type']=='ARTICLE');clauses=[u for u in us if u['evidence_type']=='CLAUSE'];points=[u for u in us if u['evidence_type']=='POINT'];f=features(c,rid)
  jobs=[('ARTICLE_FULL',[article['evidence_id']])]
  if points:jobs.append(('POINT_SPECIFIC',[points[0]['evidence_id']]))
  elif clauses:jobs.append(('CLAUSE_SPECIFIC',[clauses[0]['evidence_id']]))
  options=[]
  if len(clauses)>=3:options.append(('MULTI_CLAUSE',[u['evidence_id'] for u in clauses[:2]]))
  for flag,kind in [('exceptions','EXCEPTIONS'),('conditions','CONDITIONS'),('rights','RIGHTS_AND_OBLIGATIONS')]:
   if f[flag]:options.append((kind,[article['evidence_id']]))
  if f['domain'] not in clarification_domains:options.append(('CLARIFICATION',[article['evidence_id']]))
  for kind,ids in sorted(options,key=lambda x:(x[0] in family_seen,{'EXCEPTIONS':0,'MULTI_CLAUSE':1,'CONDITIONS':2,'RIGHTS_AND_OBLIGATIONS':3,'CLARIFICATION':4}.get(x[0],9))):
   if len(jobs)>=CONFIG['max_candidates_per_source']:break
   jobs.append((kind,ids));family_seen.add(kind)
   if kind=='CLARIFICATION':clarification_domains.add(f['domain'])
  for kind,ids in jobs:rows.append(make_candidate(c,rid,kind,ids));family_seen.add(kind)
 deferred.append({'request_id':'DEFER-'+digest(['PRACTICAL_APPLICATION',plan['actual_source_union']]),'record_kind':'GENERATION_REQUEST_NOT_CANDIDATE','primary_question_type':'PRACTICAL_APPLICATION','status':'DEFER','reason':'NO_ACTUAL_CASE_FACTS_OR_REVIEWED_APPLICATION_DEPENDENCIES; do not invent a case or conclusion','proposed_answer':None})
 mapping,_=split_components(rows,c)
 for r in rows:r['source_group_id']=r['proposed_split_group']=mapping[r['source_record_ids'][0]]
 return rows,deferred
