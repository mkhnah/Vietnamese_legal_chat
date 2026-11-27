"""Controlled source-objective registry generator v3. Candidate only, no model/API.
Reuses frozen corpus/evidence/protection IO; does not alter A's extractive validator.
"""
import sys,json,hashlib,re,copy,csv,io
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(ROOT/'docs/task73_remediation/v2/task629a'))
sys.path.insert(0,str(ROOT/'docs/task73_remediation/v2/task630a/review_import'))
import sft_candidate_v2 as base
import generate_sft_candidates_v2 as old
import import_review as imported
D='data_pipeline/data/v2/sft/task630a/batch1/';DOC='docs/task73_remediation/v2/task630a/batch1/'
SCHEMA_VERSION='sft-research-candidate-3.0-objective'
IMPORT_MANIFEST_PIN='04f73de8f240878f42649e941c0bc9bc0667cb9a476cdff06b20e094a5702d64'
VERSION='task630a-source-objective-extractive-3';CONFIG={'version':VERSION,'schema_version':SCHEMA_VERSION,'max_sources':50,'max_candidates':100,'scope':'SNAPSHOT_ONLY_CANDIDATE_ONLY','near_jaccard':.8,'near_containment':.9,'min_shared_word3':10,'review_policy':'FULL_REVIEW_ALL_NEW_CANDIDATES','specs_sha256':None}
TARGETS={'ARTICLE_FULL':15,'CLAUSE_SPECIFIC':15,'POINT_SPECIFIC':10,'MULTI_CLAUSE':10,'CONDITIONS':15,'EXCEPTIONS':10,'RIGHTS_AND_OBLIGATIONS':15,'CLARIFICATION':5,'PRACTICAL_APPLICATION':5}
read=base.read;encode=base.encode;digest=base.digest;sha=base.file_sha

def true_exception_cue(text):return bool(re.search(r'\btrừ\s+(?:trường hợp|khi)\b|\bngoại lệ\b',text,re.I))
def pick_units(c,spec):
 us=c['by_source'][spec['source_record_id']];scope=spec['scope'];kind=spec['kind']
 if kind=='POINT_SPECIFIC':
  out=[u for u in us if u['evidence_type']=='POINT' and u['clause_id'].split('CLAUSE-')[-1]==scope[0] and u['point_id'].split('POINT-')[-1]==scope[1]]
 elif scope:out=[u for u in us if u['evidence_type']=='CLAUSE' and u['clause_id'].split('CLAUSE-')[-1] in scope]
 else:out=[u for u in us if u['evidence_type']=='ARTICLE']
 assert len(out)==(1 if kind=='POINT_SPECIFIC' or not scope else len(scope)),'MISSING_SCOPED_EVIDENCE'
 return sorted(out,key=lambda u:u['evidence_span']['start'])
def risk(c,row,previous):
 rid=row['source_record_ids'][0];text=c['projection'][rid]['full_content'];selected=row['required_evidence']+row['contextual_evidence']+row['optional_evidence'];tokens=[]
 for m in re.finditer(r'\d+(?:[.,]\d+)*%?',text):
  line=text.rfind('\n',0,m.start())+1;struct=line==0 or not text[line:m.start()].strip()
  kind='ARTICLE_NUMBER' if line==0 else 'CLAUSE_OR_LIST_INDEX' if struct else 'LEGAL_NUMBER'
  covered=any(b['source_span']['start']<=m.start() and b['source_span']['end']>=m.end() for b in selected)
  tokens.append({'token':m.group(),'start':m.start(),'end':m.end(),'kind':kind,'in_selected_evidence':covered,'context':text[max(0,m.start()-25):min(len(text),m.end()+25)]})
 legal=[t for t in tokens if t['kind']=='LEGAL_NUMBER' and t['in_selected_evidence']]
 content='\n'.join(b['quote'] for b in selected);reasons=[]
 if c['sources'][rid].get('version_relationships'):reasons.append('AMENDMENT_METADATA_PRESENT_ORIGINAL_TEXT_ONLY_REVIEW')
 if legal:reasons.append('SOURCE_BOUND_LEGAL_NUMBER_NOT_STRUCTURAL_INDEX')
 if re.search(r'\bnếu\b|\bkhi\b|trường hợp|điều kiện',content,re.I):reasons.append('CONDITIONAL_CONTEXT_REVIEW')
 if true_exception_cue(content):reasons.append('EXPLICIT_EXCEPTION_CONTEXT_REVIEW')
 if re.search(r'\b(?:ngày|tháng|năm|tuổi|thời hạn|thời hiệu|tỷ lệ|phần trăm)\b',content,re.I):reasons.append('TIME_AGE_OR_QUANTITY_CONTEXT_REVIEW')
 if row['primary_question_type'] in {'MULTI_CLAUSE','POINT_SPECIFIC','CLARIFICATION'}:reasons.append('SCOPE_CONTEXT_OR_INFORMATION_GAPS')
 proposed='HIGH' if reasons or previous['level']=='HIGH' else 'LOW'
 if previous['level']=='HIGH' and not reasons:reasons.append('RETAIN_HIGH_FOR_FULL_REVIEW_SCOPE_NOT_NUMERIC_CLAIM')
 return {'original_risk':previous['level'],'original_reasons':previous['reasons'],'proposed_risk':proposed,'proposed_reasons':reasons or ['BOUNDED_DIRECT_LOOKUP_REQUIRES_HUMAN_REVIEW'],'numeric_tokens':tokens,'legal_numeric_in_selected_evidence':legal,'numeric_reason_removed':'NUMERIC' in previous['reasons'] and not legal,'numeric_false_positive_basis':('SOURCE_QUANTITY_OUTSIDE_SELECTED_SCOPE' if any(t['kind']=='LEGAL_NUMBER' for t in tokens) else 'STRUCTURAL_INDICES_ONLY') if 'NUMERIC' in previous['reasons'] and not legal else None,'structural_numeric_false_positive_removed':'NUMERIC' in previous['reasons'] and not legal and not any(t['kind']=='LEGAL_NUMBER' for t in tokens),'rationale':'Source indices/document numbers are not quantities; selected evidence scope checked. No HIGH downgrade or reduction in human review.','human_review':'PENDING'}

def initialize():
 assert sha(imported.D+'review_import_manifest.json')==IMPORT_MANIFEST_PIN,'IMPORT_MANIFEST_INTEGRITY'
 imp=read(imported.D+'review_import_manifest.json');assert imp['statistics']['stage_II_checkpoint_satisfied'] and imp['statistics']['accepted_count']==27
 for k in ['input_sha256','artifact_sha256']:
  for p,h in imp[k].items():assert sha(p)==h,p
 c=base.context();inv,protection,_=old.selection(c);old_protect=read('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')
 assert set(old_protect['protected_source_ids'])<=set(protection['protected_source_ids'])
 pilot=read(imported.P+'final_selected_pilot_candidates.jsonl');pilot_ids={rid for r in pilot for rid in r['source_record_ids']}
 return c,inv,protection,pilot,pilot_ids

def render_row(c,spec):
 us=pick_units(c,spec);row=old.make_candidate(c,spec['source_record_id'],spec['kind'],[u['evidence_id'] for u in us]);previous={'level':row['risk_level'],'reasons':row['risk_reasons']}
 citation=base.citation(c['projection'][spec['source_record_id']],us)
 content='\n\n'.join(b['quote'] for b in row['contextual_evidence']+row['required_evidence'])
 body=spec['clarification_answer'] if spec['kind']=='CLARIFICATION' else content
 row.update({'schema_version':SCHEMA_VERSION,'generator_version':VERSION,'generator_family':'source_objective_registry_with_scoped_extraction','generation_strategy':'AI_SOURCE_CURATED_OBJECTIVE_EXACT_UNITS' if spec['kind']!='CLARIFICATION' else 'SOURCE_SPECIFIC_INFORMATION_GAPS_NO_LEGAL_DETERMINATION','generation_config_digest':digest(dict(CONFIG,specs_sha256=sha(DOC+'source_objective_specs.json'))),'question':spec['question'],'proposed_answer':body+'\n\nNguồn (snapshot): '+citation+'.','question_objective':spec['question_objective'],'objective_spec_digest':digest(spec),'generation_method':'Deterministic executor of AI-authored source-bound objective specifications; no LLM outputs simulated','candidate_version':VERSION,'research_scope':'SNAPSHOT_ONLY','domain':c['projection'][spec['source_record_id']]['collection_domain'],'snapshot_context_policy':'Scope belongs to metadata/evidence context; user question need not contain snapshot. No production serialization changed.','type_adjudication':{'status':'AI_PROPOSAL_NOT_HUMAN_APPROVED','basis':spec['type_proposal_basis'],'automatic_keyword_classification':False},'review_reasons':['FULL_REVIEW_EVERY_ACTUAL_BATCH1_QA','PARAPHRASE_ENTAILMENT_NOT_VERIFIED'],'generation_provenance':{'origin':'AI_SOURCE_OBJECTIVE_PROPOSAL','model_or_api_used':False,'spec_digest':digest(spec),'authorization_record':imported.D+'review_import_manifest.json','authorization_record_sha256':sha(imported.D+'review_import_manifest.json')},'screening_dimensions':dict(row['screening_dimensions'],human_review_status='PENDING'),'structural_validation_status':'SCOPED_TECHNICAL_CONTRACT_CHECKED_NOT_SEMANTIC_APPROVAL'})
 # Extractive content and generic free-text clarification are different contracts.
 if spec['kind']=='CLARIFICATION':row['bounded_semantic_screening_status']='UNKNOWN';row['screening_dimensions']['local_claim_correctness']='UNKNOWN';row['answer_strategy']='SOURCE_SPECIFIC_CLARIFICATION_NO_LEGAL_DETERMINATION'
 row['source_temporal_scope']={'mode':'PINNED_ORIGINAL_TEXT_ONLY_NOT_CONSOLIDATED','original_version_kind':c['sources'][spec['source_record_id']].get('version_kind'),'declared_temporal_scope':c['sources'][spec['source_record_id']].get('temporal_scope'),'declared_version_relationships':c['sources'][spec['source_record_id']].get('version_relationships',[]),'amendment_content_used':False,'current_law_verified':False}
 row['semantic_capability_limitations']='Bounded whole-source alignment only. Traceability/faithful extraction do not establish question relevance, completeness, practical legal correctness or free-text entailment; human review PENDING.'
 row['risk_classification_proposal']=risk(c,row,previous);row['risk_level']=row['risk_classification_proposal']['proposed_risk'];row['risk_reasons']=row['risk_classification_proposal']['proposed_reasons']
 row['quantities']=[b for b in row['quantities'] if any(b['source_span']['start']<=t['start'] and b['source_span']['end']>=t['end'] for t in row['risk_classification_proposal']['legal_numeric_in_selected_evidence'])]
 row['exceptions']=[b for b in row['exceptions'] if true_exception_cue(b['quote'])]
 row['duplicate_group_id']='DUP-'+digest([base.norm(row['question']),base.norm(row['proposed_answer'])]);row['candidate_id']=base.candidate_id(row)
 return row

def validate_candidates(rows,c,specs,protected,pilot_ids):
 if len(rows)>50*2:raise ValueError('CANDIDATE_QUOTA_EXCEEDED')
 union={rid for r in rows for rid in r['source_record_ids']+r['dependency_source_ids']}|{b['source_record_id'] for r in rows for b in r['contextual_evidence']}
 if len(union)>50:raise ValueError('SOURCE_UNION_QUOTA_EXCEEDED')
 if len({r['candidate_id'] for r in rows})!=len(rows):raise ValueError('CANDIDATE_ID_COLLISION')
 sm={digest(s):s for s in specs}
 for row in rows:
  assert row['schema_version']==SCHEMA_VERSION and row['generator_version']==VERSION,'NEW_CONTRACT_VERSION_MISMATCH'
  if set(row['source_record_ids']+row['dependency_source_ids'])&protected:raise ValueError('PROTECTED_SOURCE_INJECTION')
  assert not set(row['source_record_ids'])&pilot_ids,'PILOT_REGENERATION_NOT_NEW_SOURCE'
  spec=sm[row['objective_spec_digest']];rid=spec['source_record_id'];assert row['source_record_ids']==[rid] and row['dependency_source_ids']==[], 'DEPENDENCY_OR_SOURCE_SCOPE_MISMATCH'
  assert c['projection'][rid]['content_fingerprint']==spec['expected_source_sha256']
  assert row['question_scope']['required_dependency_source_ids']==row['dependency_source_ids'] and row['answer_scope']['required_dependency_source_ids']==row['dependency_source_ids'],'MISSING_REQUIRED_DEPENDENCY'
  assert row['candidate_id']==base.candidate_id(row),'IDENTITY_DIGEST_MISMATCH'
  us=pick_units(c,spec);expected_required=[] if spec['kind']=='CLARIFICATION' else [old.source_binding(u) for u in us];expected_context=old.unit_context(c,rid,us)
  assert row['required_evidence']==expected_required and row['contextual_evidence']==expected_context,'MISSING_OR_CHANGED_SCOPED_PARENT_EVIDENCE'
  assert row['optional_evidence']==([old.source_binding(u) for u in us] if spec['kind']=='CLARIFICATION' else [])
  assert row['source_temporal_scope']['mode']=='PINNED_ORIGINAL_TEXT_ONLY_NOT_CONSOLIDATED' and not row['source_temporal_scope']['amendment_content_used'] and not row['source_temporal_scope']['current_law_verified']
  assert not re.search(r'hiện hành|đang có hiệu lực|sau sửa đổi|bản hợp nhất',row['question'],re.I),'UNRESOLVED_CURRENT_LAW_INTENT'
  assert row['question']==spec['question'] and row['primary_question_type']==spec['kind'],'QUESTION_TYPE_OR_OBJECTIVE_MISMATCH'
  text='\n\n'.join(b['quote'] for b in row['contextual_evidence']+row['required_evidence'])
  answer=(spec['clarification_answer'] if spec['kind']=='CLARIFICATION' else text)+'\n\nNguồn (snapshot): '+base.citation(c['projection'][rid],us)+'.'
  assert row['proposed_answer']==answer,'ANSWER_SOURCE_EXTRACTION_CONTRACT_VIOLATION_NOT_GENERAL_SEMANTIC_DIAGNOSIS'
  if spec['kind']=='EXCEPTIONS':assert true_exception_cue(text),'NO_CONTEXT_SUPPORTED_EXCEPTION_CUE'
  for b in row['required_evidence']+row['optional_evidence']+row['contextual_evidence']:
   src=c['projection'][b['source_record_id']]['full_content'];sp=b['source_span'];assert src[sp['start']:sp['end']]==b['quote'] and base.rawsha(src)==b['source_sha256']
   assert b['evidence_id'] in c['units'] and c['units'][b['evidence_id']]['source_record_id']==rid
  assert row['release_eligible'] is False and row['training_export_eligible'] is False and row['current_law_certified'] is False,'FORBIDDEN_RELEASE_FLAG'
  assert row['review_status']=='AI_PROPOSED_REVIEW_REQUIRED' and row['review_required']
  assert all(row['reviewer_provenance'][k] is None for k in ['human_decision','human_correction','reviewer_name','reviewed_at','reviewer_rationale']) and not row['reviewer_provenance']['approval_receipts'],'FABRICATED_HUMAN_APPROVAL'
  assert row['risk_classification_proposal']['original_risk']!='HIGH' or row['risk_level']=='HIGH'
 mapping,_=base.split_components(rows+[{'source_record_ids':[rid],'dependency_source_ids':[],'contextual_evidence':[]} for rid in sorted(pilot_ids)],c)
 for row in rows:assert row['source_group_id']==row['proposed_split_group']==mapping[row['source_record_ids'][0]],'SOURCE_COMPONENT_GROUP_MISMATCH'
 return True

def historical_questions(c,pilot):
 out=[]
 def add(cat,key,q,a=''):
  if isinstance(q,str) and q.strip():out.append({'category':cat,'id':str(key),'question':q,'answer':a if isinstance(a,str) else ''})
 for split in ['train','val']:
  for r in c[split]:add('legacy_'+split,r['metadata']['sample_id'],r['instruction'],r.get('output',''))
 bench=c['old_benchmark'];bench=bench.get('questions',bench.get('data',[])) if isinstance(bench,dict) else bench
 for i,r in enumerate(bench):add('benchmark150',i,r.get('question',r.get('question_text','')),r.get('answer',''))
 for p in [base.ROOT/'data_pipeline/data/v2/gold',base.ROOT/'docs/task73_remediation/v2/task628a']:
  for file in sorted(p.rglob('*')):
   if file.suffix not in {'.json','.jsonl'} or '__pycache__' in file.parts:continue
   objects=base.read(str(file.relative_to(ROOT)))
   def walk(v,where=''):
    if isinstance(v,dict):
     for k in ['question','question_text','instruction']:
      if isinstance(v.get(k),str):add('gold_or_regression_inventory',str(file.relative_to(ROOT))+':'+where+':'+k,v[k],v.get('answer',v.get('proposed_answer','')))
     for k,x in v.items():
      if isinstance(x,(dict,list)):walk(x,where+'/'+str(k))
    elif isinstance(v,list):
     for i,x in enumerate(v):walk(x,where+'/'+str(i))
   walk(objects)
 # Actual test regression case registry from frozen evidence context.
 def casewalk(v,where='cases'):
  if isinstance(v,dict):
   for k in ['question','question_text']:
    if isinstance(v.get(k),str):add('regression_fixture',where,v[k],v.get('answer',''))
   for k,x in v.items():
    if isinstance(x,(dict,list)):casewalk(x,where+'/'+str(k))
  elif isinstance(v,list):
   for i,x in enumerate(v):casewalk(x,where+'/'+str(i))
 casewalk(c['cases'])
 annotations=read('data_pipeline/data/v2/gold/task628a/annotation_candidates.jsonl');qmap={a['question_id']:a['question_text'] for a in annotations}
 for case in read('data_pipeline/data/v2/evidence/task628/regression_cases.jsonl'):add('regression_fixture',case['case_id'],qmap.get(case['question_id'],''),case.get('answer',''))
 for r in pilot:add('selected_pilot28',r['selected_candidate_id'],r['question'],r['answer'])
 for r in read('data_pipeline/data/v2/sft/task629a/pilot_sft_candidates.jsonl'):add('original_pilot_including_excluded',r['candidate_id'],r['question'],r['proposed_answer'])
 for r in read('data_pipeline/data/v2/sft/task629b/pilot_revision_proposals.jsonl'):add('pilot_revisions_including_excluded',r['revision_id'],r['proposed_question'],r['proposed_answer'])
 for path in ['data_pipeline/data/v2/sft/task629b_finalization/conditional_review_queue.jsonl','data_pipeline/data/v2/sft/task630a/pilot_closure/sample12_compact_revision.json']:
  obj=read(path);obj=obj[0]['new_revision_proposal'] if isinstance(obj,list) else obj;add('focused_and_compact_proposals',obj['revision_id'],obj['proposed_question'],obj['proposed_answer'])
 return out

def dedup(rows,history):
 def sh(s):return base.grams(' '.join(base.tokens(s)),3)
 hist=[(h,sh(h['question']),base.norm(h['question']),base.norm(h['answer'])) for h in history];pairs=[]
 for i,row in enumerate(rows):
  q=base.norm(row['question']);a=base.norm(row['proposed_answer']);g=sh(row['question'])
  compared=[({'category':'within_batch','id':r['candidate_id'],'question':r['question'],'answer':r['proposed_answer']},sh(r['question']),base.norm(r['question']),base.norm(r['proposed_answer'])) for r in rows[i+1:]]+hist
  for h,x,q2,a2 in compared:
   count=len(g&x);jac=count/len(g|x) if g|x else 0;cont=count/min(len(g),len(x)) if g and x else 0
   body1=base.norm(row['proposed_answer'].split('\n\nNguồn (snapshot):',1)[0]);body2=base.norm(h['answer'].split('\n\nNguồn (snapshot):',1)[0]);samebody=bool(body2) and body1==body2
   near=count>=10 and (jac>=.8 or cont>=.9);eq=q==q2;ea=bool(a2) and a==a2
   if near or eq or ea or samebody:pairs.append({'candidate_id':row['candidate_id'],'other_id':h['id'],'category':h['category'],'exact_question':eq,'exact_qa':eq and ea,'exact_answer':ea,'exact_answer_body_without_snapshot_suffix':samebody,'near_question':near,'word3_jaccard':jac,'shorter_containment':cont,'action':'REVIEW_REQUIRED_NOT_SEMANTIC_DUPLICATE_VERDICT'})
 return {'history_counts':dict(Counter(h['category'] for h in history)),'pairs':pairs,'within_batch_exact_qa':sum(p['exact_qa'] and p['category']=='within_batch' for p in pairs),'exact_question_pairs':sum(p['exact_question'] for p in pairs),'exact_answer_pairs':sum(p['exact_answer'] for p in pairs),'exact_answer_body_pairs':sum(p['exact_answer_body_without_snapshot_suffix'] for p in pairs),'near_question_pairs':sum(p['near_question'] for p in pairs),'normalization':'NFC casefold whitespace; word3 Unicode tokens; nearJaccard>=.8 or shorter containment>=.9 with>=10shared shingles; all exact comparisons independently checked','semantic_similarity':'UNVERIFIED','embedding_similarity':'NOT_USED_NO_MODEL_DOWNLOAD','automatic_deletions':0,'same_source_different_intent':'RETAIN_WITH_REVIEW; not considered duplicates solely by source'}

def build():
 c,inventory,protection,pilot,pilot_ids=initialize();specs=read(DOC+'source_objective_specs.json');protected=set(protection['protected_source_ids']);eligible={r['source_record_id'] for r in inventory if r['status']=='ELIGIBLE_SCOPED_CANDIDATE_GENERATION'}
 index=base.ProtectionIndex(c,protected|pilot_ids);additional=[];deferred=[];jobs=[];blocked={}
 for rid in sorted({s['source_record_id'] for s in specs}):
  reasons=[]
  if rid not in eligible:reasons.append('SOURCE_NOT_ELIGIBLE_IN_RECOMPUTED_SCOPED_POOL')
  if rid in pilot_ids:reasons.append('PILOT_SOURCE_NOT_NEW')
  hits=index.matches(c,rid);additional.extend(hits)
  if hits:reasons.append('ADDITIONAL_PROTECTED_OR_PILOT_ALIAS_DERIVATIVE')
  # Metadata amendment relations are not silently consolidated. Original-text-only
  # lookup does not use the amendment as evidence; current/consolidated intents defer.
  if c['sources'][rid].get('version_relationships') and any(re.search(r'hiện hành|đang có hiệu lực|sau sửa đổi|bản hợp nhất',j['question'],re.I) for j in specs if j['source_record_id']==rid):reasons.append('CURRENT_OR_CONSOLIDATED_INTENT_AMENDMENT_UNRESOLVED')
  if reasons:blocked[rid]=reasons
 for spec in specs:
  rid=spec['source_record_id']
  if rid in blocked:deferred.append({'request_kind':'GENERATION_REQUEST_NOT_CANDIDATE','spec_digest':digest(spec),'source_record_ids':[rid],'status':'DEFER','reasons':blocked[rid]});continue
  jobs.append(spec)
 rows=[render_row(c,s) for s in jobs]
 mapping,groups=base.split_components(rows+[{'source_record_ids':r['source_record_ids'],'dependency_source_ids':r['dependency_source_ids'],'contextual_evidence':[]} for r in pilot],c)
 for row in rows:row['source_group_id']=row['proposed_split_group']=mapping[row['source_record_ids'][0]]
 validate_candidates(rows,c,jobs,protected,pilot_ids)
 history=historical_questions(c,pilot);dups=dedup(rows,history)
 # Quarantine only identical QA duplicates; identical answers or same sources alone never remove.
 seen={};retained=[];removed=[]
 for r in rows:
  key=(base.norm(r['question']),base.norm(r['proposed_answer']))
  if key in seen:removed.append({'candidate_id':r['candidate_id'],'kept':seen[key],'reason':'EXACT_QA_DUPLICATE_SAME_COMPLETE_METADATA'})
  else:retained.append(r);seen[key]=r['candidate_id']
 dups['removed_exact_qa']=removed;dups['automatic_deletions']=len(removed);rows=retained
 validate_candidates(rows,c,jobs,protected,pilot_ids)
 types=Counter(r['primary_question_type'] for r in rows);riskcounts=Counter(r['risk_level'] for r in rows);actualsource=sorted({rid for r in rows for rid in r['source_record_ids']+r['dependency_source_ids']}|{b['source_record_id'] for r in rows for b in r['contextual_evidence']})
 for kind in ['PRACTICAL_APPLICATION','EVIDENCE_GROUNDED_FREE_PARAPHRASE']:
  deferred.append({'request_kind':'GENERATION_REQUEST_NOT_CANDIDATE','question_type':kind,'status':'DEFER','reason':'No reviewed practical case facts/inference dependency contract or general paraphrase entailment capability; do not simulate LLM generation or force quota.','proposed_answer':None})
 screening=Counter(r['bounded_semantic_screening_status'] for r in rows)
 stats={'generated_candidates':len(jobs),'retained_candidates':len(rows),'distinct_new_source_union':len(actualsource),'required_dependency_sources':0,'contextual_extra_distinct_sources':0,'pilot_accepted':27,'pilot_reviewed':28,'pilot_needs_expert':1,'human_review_pending_new_batch':len(rows),'human_approved_new_batch':0,'holdout_violations':0,'unresolved_lineage':0,'question_types':dict(types),'domains':dict(Counter(r['domain'] for r in rows)),'documents':dict(Counter(n for r in rows for n in r['document_numbers'])),'risk':dict(riskcounts),'bounded_screening':dict(screening),'deferred_requests':len(deferred),'normalized_full_source_quote_bodies':sum(base.norm(r['proposed_answer'].split('\n\nNguồn (snapshot):',1)[0])==base.norm(c['projection'][r['source_record_ids'][0]]['full_content']) for r in rows),'full_quote_count_method':'raw count exact body string; normalized count NFC/casefold/whitespace collapsed, both include heading and exclude only citation suffix; not a usefulness or completeness score','full_article_quote_bodies':sum(r['proposed_answer'].split('\n\nNguồn (snapshot):',1)[0]==c['projection'][r['source_record_ids'][0]]['full_content'] for r in rows)}
 dist={'soft_targets':TARGETS,'actual':{k:types[k] for k in TARGETS},'shortage':{k:max(0,v-types[k]) for k,v in TARGETS.items()},'excess_over_soft_target':{k:max(0,types[k]-v) for k,v in TARGETS.items()},'quota_not_forced':True,'shortage_rationale':'First controlled batch43 curated objectives/24sources; other sources lack source-reviewed objective specs in this version, not necessarily source errors. Practical facts/general paraphrase not established. No expansion into deferred902 or unsupported type to fill100.'}
 eligibility={'total_sources':len(c['sources']),'approved_projection':len(c['projection']),'recomputed_counts':dict(Counter(r['status'] for r in inventory)),'historical_reference_counts':{'total':1545,'approved':1540,'eligible':201,'excluded':442,'deferred':902},'records':inventory,'not_human_approved':True,'pilot_sources_excluded_from_new_primary':sorted(pilot_ids),'generation_primary_pool_after_pilot_exclusion':len(eligible-pilot_ids),'unused_eligible_objectives_not_implemented':sorted(eligible-pilot_ids-set(actualsource))}
 plan={'source_record_ids':actualsource,'dependency_source_ids':[],'contextual_extra_source_ids':[],'actual_distinct_source_union':len(actualsource),'max_distinct_new_sources':50,'max_candidates':100,'method':'AI source-first authored objective registry, then deterministic eligible/protected/alias/source-hash checks. No automatic source relabeling or LLM backend.','reasons':{rid:'Fits registered scoped objective and reviewed technical source boundaries, adds topics beyond pilot, full human content review still pending.' for rid in actualsource},'new_means':'not pilot source, not a claim unseen in legacy train/val or base pretraining','blocked_specs':blocked}
 quality={'statistics':stats,'technical_validation':'PASS_SCOPED_EXTRACTION_CONTRACT','human_review':'PENDING_ALL_NEW_PAIRS','gold_data_ready':False,'training_export':'BLOCKED','semantic_capability':'BOUNDED_ONLY; source spans/contract invariance not relevance/entailment proof','quality_dimensions':{'source_grounding':'Pinned approved identity, citations, literal span/hash and locally resolved parent context; explicit required crossreferences deferred; amendment metadata retained with original-text-only scope, current/consolidated intents deferred','question_quality':'Source-specific objectives manually authored by AI after full source reading, type proposed by context/scope, natural wording, no mandatory snapshot suffix, no automatic semantic classifier','answer_quality':'Scoped exact units preserve actual text, actors/polarity/AND-OR/conditions/exceptions/quantities; clarity/relevance/completeness reviewed by human next','research_integrity':'437guard plus pilot alias screening; legacy exposure preserved, semantic leakage/current-law validity/base exposure UNVERIFIED'},'all_new_human_fields_blank':True}
 holdout={'original_414_sha256':sha('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json'),'original_count':414,'accepted_count':423,'effective_count':len(protected),'frozen_effective_437_preserved':True,'new_additional_alias_findings':additional,'amendment_metadata_checked':{rid:{'declared_relationships':c['sources'][rid].get('version_relationships',[]),'mode':'ORIGINAL_TEXT_ONLY; related documents not used as evidence; current/consolidated use DEFERRED','target_validity_independently_verified':False} for rid in actualsource if c['sources'][rid].get('version_relationships')},'affected_sources_deferred':blocked,'direct_context_dependency_source_check':'PASS','exact_near_alias_derivative_index':'reused A conservative guard recomputed across approved source pool; no global semantic closure claim','semantic_closure':'UNVERIFIED','pilot_sources_not_regenerated':True,'historical_exposure_counts':{'with_train_exposure':sum(bool(r['historical_exposure']['train_sample_ids']) for r in rows),'with_validation_exposure':sum(bool(r['historical_exposure']['validation_sample_ids']) for r in rows),'base_pretraining':'UNKNOWN'}}
 queue=[{'candidate_id':r['candidate_id'],'reviewed_payload_sha256':digest(r),'question_type':r['primary_question_type'],'risk':r['risk_level'],'human_review':'PENDING','actual_reviewer_identity':None,'actual_review_timestamp':None,'review_scope':None,'decision':None,'rationale':None,'remaining_limitations':None,'authenticated_approval':'NOT_PROVIDED','release_eligible':False,'training_export_eligible':False} for r in rows]
 out={}
 def put(name,value,jsonl=False):out[D+name]=encode(value,jsonl)
 for name,value in [('source_eligibility_report.json',eligibility),('batch_source_selection.json',plan),('candidate_quality_report.json',quality),('question_type_distribution.json',dist),('risk_distribution.json',{'counts':dict(riskcounts),'items':[{'candidate_id':r['candidate_id'],**r['risk_classification_proposal']} for r in rows]}),('deduplication_report.json',dups),('holdout_protection_report.json',holdout),('source_component_groups.json',groups),('split_group_proposal.json',{'assigned_splits':None,'components':groups['components'],'pilot_and_batch_grouping':True,'semantic_leakage':'UNVERIFIED'})]:put(name,value)
 put('batch1_sft_candidates.jsonl',rows,True);put('generation_deferred_requests.jsonl',deferred,True);put('human_review_queue.jsonl',queue,True)
 packet=['# Batch1 — review toàn bộ actual QA pairs','CANDIDATE_ONLY / SNAPSHOT_ONLY. Human content review PENDING cho mọi mẫu mới; không phải training input. Xem nguồn nguyên văn đầu nhóm, rồi từng Q/A đã chọn. Checklist: source scope, relevance/completeness, actor, conditions/exceptions, quantities/deadlines/units, AND-OR, unsupported additions, required dependencies. Không cần accept tất cả.']
 for rid in actualsource:
  p=c['projection'][rid];packet+=['## '+rid,'```text',p['full_content'],'```']
  for r in rows:
   if r['source_record_ids']!=[rid]:continue
   packet+=[f"### {r['candidate_id']} — {r['primary_question_type']}",'Payload SHA256: `'+digest(r)+'`','**Câu hỏi**',r['question'],'**Câu trả lời**',r['proposed_answer'],'**Scope/risk/limitations**',f"{r['question_scope']}; {r['risk_level']}; source span alignment không là semantic Gold. Historical exposure xemJSONL.",'**Người nghiên cứu điền sau khi đọc nguồn**','Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)\n\nReviewer: ______\n\nTimestamp có timezone: ______\n\nReview scope: ______\n\nRationale: ______\n\nRemaining limitations: ______']
 out[DOC+'batch1_human_review_packet.md']=('\n\n'.join(packet)+'\n').encode()
 buf=io.StringIO(newline='');cols=['candidate_id','reviewed_payload_sha256','question_type','risk','actual_reviewer_identity','actual_review_timestamp','review_scope','decision','rationale','remaining_limitations'];w=csv.DictWriter(buf,fieldnames=cols,lineterminator='\n');w.writeheader()
 for r in queue:w.writerow({k:r.get(k) for k in cols})
 out[DOC+'batch1_review_checklist.csv']=buf.getvalue().encode()
 improve='''# Generator improvement — version3, bounded source-objective executor

Implementation6.29A preserved. New version executes AI-authored per-source objectives after reading actual raw sources, not generic synonym expansion or a general semantic model. Every objective binds source SHA/type/unit scope, targets concrete actor/threshold/condition/duty or asks source-specific missing facts. Scaling requires adding source-reviewed objective specs; automatic free-form generation remains deferred, not simulated. No model/API/dependency download.

New row contract is sft-research-candidate-3.0-objective (extended provenance fields); frozen A schema2.0/validator are not modified or claimed compatible. The new executor checks its own limited technical contract; no generic semantic schema or annotation workflow is rebuilt.

Questions use natural Vietnamese specific objectives; snapshot scope lives in metadata/evidence context. No production training serialization change. Extractive answers use scoped clause/point+parent or necessary whole short provision. No legal paraphrase inference engine enabled; only non-determinative clarification uses custom prose and remains UNKNOWN/full human review.

Correction to prior AI root-cause prose: actual A `features()` uses word boundaries for “trừ”; BLDS564 false EXCEPTIONS is triggered by “không áp dụng” in “nếu không áp dụng ủy quyền lại...” (a condition premise), not the substring “trừ” inside “trường hợp”. Prior frozen reports are not edited. New type proposals use source-specific objectives and contextual exception guard, not a single cue. True examples in batch: “trừ trường hợp có thoả thuận khác” in BLDS279/311 and ownership exception in295. Source23/24 education are scope/point objectives, not falsely rights from lexical “được”.

Risk: separates header/list indices and document citations from actual legal numbers in selected evidence; preserves original risk and proposals/rationale. No HIGH downgrade or sampling; full review all candidates. Scoped extraction/payload/evidence contracts reject altered actor/polarity/logic/quantity or missing parent, but those tests are contract violations, not claimed free-text semantic diagnoses.

Learning from actual review: all28 decisions recorded,27accepted, clarification19 needs expert because checking a full sending duty may require number of copies and location of main office. No new candidate from pilot sources; new clarifications ask objective-specific gaps and avoid claiming a full legal determination. Sample19 decision unchanged, not folded into accepted. Expert/independent benchmark still pending, authenticated approval absent, training gate unchanged.
'''
 out[DOC+'generator_improvement_report.md']=improve.encode()
 out[DOC+'batch1_generation_report.md']=('# Batch1 generation — actual results\n\n```json\n'+json.dumps(stats,ensure_ascii=False,indent=2)+'\n```\n\n'+dist['shortage_rationale']+'\n\nEvery new pair PENDING full human content review. Source24/proposed43 is an intentional controlled objective registry size, not a claim every other eligible source is unusable. Amendment metadata retained for affected education/housing sources; objectives only ask pinned original provisions, no amended/consolidated/current-law determination or use of amendment documents as evidence. Such current-law intents would DEFER. No approved training set, no train/val assignment, no model improvement claim. Source metadata identity is pinned, current-law validity not verified. Full source inventory recomputed, no902deferred sources opened.\n').encode()
 original=read('data_pipeline/data/v2/sft/task629a/pilot_sft_candidates.jsonl')
 comparison={'original_pilot30':{'types':dict(Counter(r['primary_question_type'] for r in original)),'fixed_whole_article_prompt_count':sum('Hãy trình bày đầy đủ' in r['question'] or 'Nội dung trọn vẹn' in r['question'] for r in original)},'selected_pilot28':{'types':dict(Counter(r['question_type'] for r in pilot)),'human_reviewed':28,'accepted':27,'needs_expert':1},'new_batch':stats,'comparison_limitations':'Counts/contract properties only, not naturalness accuracy, boundedSUPPORTED accuracy or model improvement.'}
 out[DOC+'pilot_vs_batch1_comparison.md']=('# Pilot versus batch1\n\n```json\n'+json.dumps(comparison,ensure_ascii=False,indent=2)+'\n```\n\n43new questions do not require snapshot text in every question; exact scope in metadata/evidence. Technical alignment neither proves relevance nor replaces actual human review. Same-source different intent retained. Shortage per type in distributionJSON; practical generation deferred rather than fabricated.\n').encode()
 out[DOC+'review_budget_estimation.md']=('''# Review budget — proposal, not observed review time

Full human review of every actual pair. Group by source to read each raw provision once, then each scoped Q/A and evidence. No low-risk sampling authorized. Planning estimate (unmeasured):3–6minutes/pair plus2–5minutes/source reading; recalibrate after first few actual decisions. Do not turn this estimate into claimed review duration or per-item approval. High-risk condition/exception/multi-clause/point/time/quantity and all clarification proposals need explicit scope check. Critical error: quarantine affected source/objective family before expanding, correct in new revision and re-review. Separate training candidate review from independent benchmark gold review.

Return CSV or a digest-bound decision JSON after actual review. Identity/time/scope/rationale/limitations must be real; typed identity is not authenticated approval. NEEDS_CORRECTION must be resolved and reviewed again. Do not accept uncertain legal interpretations just to finish quota.
''').encode()
 out[DOC+'START_HERE.md']=('''# Batch1 — candidate review only

New version source-objective specs are AI proposals, not human review. [Actual generation report](batch1_generation_report.md), [generator improvement](generator_improvement_report.md), [comparison](pilot_vs_batch1_comparison.md).

Review every new Q/A in [packet](batch1_human_review_packet.md) and record actual decisions in [CSV](batch1_review_checklist.csv). Human fields blank; source text grouped once per record, all QA present. [Review budget](review_budget_estimation.md). Source/evidence/digest/holdout/history metadata live in data namespace. Training export BLOCKED; no actual train/val split or Gold release. Task6.30B is next human review only, not executed by AI.

Read-only reproduce: `python3 -B docs/task73_remediation/v2/task630a/batch1/generate_batch.py --reproduce`
Tests/logs/manifest verification in `test_results.txt` and `verification.json` after final QA.
''').encode()
 return out,stats,c,rows,jobs,protected,pilot_ids

def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--reproduce',action='store_true');a=p.parse_args();out,s,*_=build()
 if a.write:
  for f,h in read(imported.DOC+'pre_task_snapshot.json')['snapshot'].items():assert sha(f)==h,f
  assert all(not (ROOT/f).exists() for f in out)
  for f,v in out.items():imported.safe_write(f,v)
 if a.reproduce:
  for f,v in out.items():assert (ROOT/f).read_bytes()==v,f
 print(json.dumps(s,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
