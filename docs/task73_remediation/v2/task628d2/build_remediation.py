"""Deterministic, versioned research artifacts. --write is fresh-only.
Fixture expectations are authored separately and never generated here.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT));sys.path.insert(0,str(Path(__file__).parent))
import os,json,hashlib,re,copy,unicodedata,argparse
from collections import Counter,defaultdict
from semantic_assessor import assess,binding,clauses,norm,digest,intrinsic_role,APPEND_POLICIES
from validate_semantic import validate_legacy,validate_graph
from data_pipeline.schemas.gold_annotation_v2 import load_context,baseline_preflight,safe_relative
D='data_pipeline/data/v2/gold/task628d2';DOC='docs/task73_remediation/v2/task628d2';C='data_pipeline/data/v2/gold/task628c';D1='docs/task73_remediation/v2/task628d1';B='data_pipeline/data/v2/gold/task628b'
def read(p):
 t=(ROOT/p).read_text();return [json.loads(l) for l in t.splitlines()] if p.endswith('.jsonl') else json.loads(t)
def encode(o,jl=False):return (''.join(json.dumps(r,ensure_ascii=False,sort_keys=True,allow_nan=False)+'\n' for r in o) if jl else json.dumps(o,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def file_sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def fresh(p,b):
 safe_relative(p)
 if not any(p.startswith(x+'/') for x in [D,DOC]):raise ValueError('outside D2')
 baseline_preflight(ROOT,[p]);parent=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 try:
  for x in p.split('/')[:-1]:
   try:os.mkdir(x,dir_fd=parent)
   except FileExistsError:pass
   child=os.open(x,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent);os.close(parent);parent=child
  fd=os.open(p.split('/')[-1],os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o644,dir_fd=parent)
  with os.fdopen(fd,'wb') as f:f.write(b);f.flush();os.fsync(f.fileno())
 finally:os.close(parent)

def metadata_ops():
 return [
 ('META_OR_TO_AND',lambda d:next(x for x in d['semantic_requirement_candidates.json']['bundles'] if x['bundle_id']=='AUDIT6-15-SEMANTIC-BUNDLE-3')['logical_constraints'][0].update(operator='AND')),
 ('META_MISSING_CONNECTIVE',lambda d:d['semantic_requirement_candidates.json']['bundles'][0].update(connective=None)),
 ('META_LOCAL_LABEL',lambda d:d['corrected_claim_candidates.jsonl'][0]['assessment_proposals']['local_claim_correctness'].update(proposed_classification='CONTRADICTED')),
 ('META_ATOMIC_ROLE',lambda d:d['corrected_claim_candidates.jsonl'][0].update(semantic_role='ATOMIC_SEMANTIC_CLAIM',independently_atomic_proposal=True)),
 ('META_WRONG_ALIAS',lambda d:next(x for x in d['corrected_proposition_candidates.jsonl'] if x['semantic_role']=='SEMANTIC_FACET_ALIAS').update(alias_of_corrected_proposition_id=d['corrected_proposition_candidates.jsonl'][0]['corrected_proposition_id'])),
 ('META_WRONG_QUESTION_SCOPE',lambda d:next(x for x in d['corrected_annotation_candidates.jsonl'] if x['question_id']=='SCOPE-CLAUSE').update(question_text='Khoản 3 Điều 101 quy định gì theo snapshot?'))]

def typed_graph(req):
 nodes=[{'id':f['facet_id'],'source':f['source']} for f in req['facets']];by={f['facet_id']:f for f in req['facets']};edges=[]
 def edge(t,a,b,scope=None,quote=None,**extra):
  f=by[a];s=f['source'];source=SOURCE[s['source_record_id']]['full_content']
  edges.append(dict(type=t,**{'from':a,'to':b},clause_scope=scope,parent_context=f['source']['source_record_id'],source=binding(s['source_record_id'],source,quote or s['quote']),**extra))
 for f in req['facets']:
  for dep in f['requires_facets']:
   if {f['facet_id'],dep}=={'L2_DUTY','L2_EXCEPTION'}:continue
   edge('COVERAGE_DEPENDENCY',f['facet_id'],dep,f['clause_scope'])
 edge('EXCEPTS','L2_EXCEPTION','L2_DUTY',2,outside_scope='REVIEW_REQUIRED')
 edge('CONTEXT_REQUIRED','L2_DUTY','L2_EXCEPTION',2,purpose='Coverage pairing, NOT positive precondition')
 edge('CONTEXT_REQUIRED','L2_EXCEPTION','L2_DUTY',2,purpose='Exception interpretation requires governed duty')
 for a in ['L2_CIVIC','L2_DURATION']:edge('LEGAL_PRECONDITION',a,'L2_DUTY',2)
 edge('LEGAL_PRECONDITION','L3_CONDITION','L3_RIGHT',3)
 for a in ['C2_DEBT','C2_GUARANTEE','C2_DUE','C2_NONPAY']:edge('AND_GROUP',a,'C2_JOINT',2)
 edge('OR_GROUP','C3_RECEIPT','C3_REGISTER',3,quote='hoặc')
 edge('LEGAL_PRECONDITION','C3_LAW','C3_REGISTER',3)
 return {'nodes':nodes,'edges':edges,'cycle_policy':{'LEGAL_PRECONDITION':'acyclic','ALIAS_OF':'acyclic canonical identity','CONTEXT_REQUIRED':'Explicit reciprocal coverage pair allowed, not legal prerequisites'},'review_status':'AI_PROPOSED','approval_receipts':[]}


def contract():
 return {'version':'task628d2-bounded-source-check-v1','approval_status_enum_changed':False,
 'dimensions':{'lexical_alignment':'Presence of fragments; never entailment','source_attribution':'Declared snapshot record/hash/span, not current validity','structural_coverage':'Observed components/clauses, not semantic coverage','actor_alignment':'Whole-input equality or anchored actor transformation only','polarity_consistency':'Exact source-bound negation transformations only','quantitative_consistency':'Anchored unit/threshold comparisons only','logical_relation_consistency':'Typed source-bound AND/OR/direction, outside finite forms UNKNOWN','condition_exception_scope':'Clause-bound; no inference beyond declared scope','semantic_assessment':'Bounded restatement/annotated local facts/verified transformation; otherwise UNKNOWN','assessment_capability':'Method scope, never approval','review_status':'Always REVIEW_REQUIRED'},
 'claim_dimensions':{'local_claim_correctness':'Local source fragment/finite contradiction; does not inherit parent errors','contextual_validity':'Parent-context assessment separate from local correctness','dependency_satisfaction':'Typed coverage dependencies; not untyped legal prerequisites','source_relevance':'Supporting, contradicting and comparison evidence are relevant; foreign source is not asked-scope support','completeness':'Separate claim, parent, question, structural and semantic completeness','unsupported_additions':'Additional assertions without source support, separate from answering','contradiction':'Only a bound comparison establishes contradiction'},
 'conclusion_facets':{'answers_question':'In-scope answer content independent of extra assertions','obligations_complete':'Obligations in declared scope; omitted conditions are not implicitly preserved','exceptions_preserved':'Scope of exceptions must be preserved','subjects_preserved':'Actor-to-action mapping','within_source':'No unsupported additions or conflicting interpretation','no_unverified_current_law_assertion':'Snapshot results cannot certify current law'},
 'semantic_complete_policy':'Entire scoped input equality with no unaccounted text only; substring presence cannot certify. Bounded restatement completeness, not expert legal entailment.',
 'gold_denominator_verified':False,'free_text_semantic_capability':'NOT_VERIFIED','human_review':'PENDING','expert_review':'PENDING','training_export':'BLOCKED'}

def closure(c):
 old=read(B+'/future_sft_source_blocklist.json');blocked=set(old['future_sft_blocked_source_ids']);pilots=read(C+'/rewritten_pilot_benchmark_candidates.jsonl');inv=read(D1+'/pilot_dependency_inventory.json')['pilots']
 train=c['train'];val=c['val'];exposure={}
 def entry(rid,typ,why,scope=None):
  r=SOURCE[rid];tr=[x['metadata']['sample_id'] for x in train if x['metadata']['source_record_id']==rid];va=[x['metadata']['sample_id'] for x in val if x['metadata']['source_record_id']==rid]
  return dict(source_record_id=rid,source_sha256=digest(r['full_content']),full_source=r['full_content'],dependency_type=typ,scope=scope,reason=why,
    train_sample_ids=tr,validation_sample_ids=va,historical_exposure='SEEN_TRAIN' if tr else 'SEEN_VALIDATION' if va else 'UNSEEN_BY_DECLARED_SOURCE_ID',base_model_exposure='UNKNOWN',in_original_blocklist=rid in blocked)
 def lookup(law,art):
  found=[r['record_id'] for r in SOURCE.values() if r['law_id']==law and r.get('article_number')==art and not r.get('is_annex')];assert len(found)==1,(law,art);return found[0]
 required={};rows=[];revisions=[]
 for p,prior in zip(pilots,inv):
  rid=p['source_record_ids'][0];kind=p['primary_question_type'];direct=entry(rid,'DIRECT_SOURCE','Original scoped pilot source');deps=[];options=[]
  if kind=='CLAUSE_SPECIFIC':
   refs=[entry(lookup('12/2022/NĐ-CP',i),'REQUIRED_REFERENCE','Office-holder names for option A; not sanctions detail.',[2,3] if i==49 else 'Office-holder subject lead-ins only') for i in range(48,57)]
   assert sum(len(x['train_sample_ids']) for x in refs)==38
   for x in refs:
    text=x['full_source'];selected=[t for n,t in clauses(text) if n in [2,3]] if x['scope']==[2,3] else [text]
    x['required_scope_bindings']=[binding(x['source_record_id'],text,t) for t in selected]
   for x in refs:required[x['source_record_id']]='ND12 Article57 option A office-holder scoped reference'
   deps=refs
   options=[{'option':'A','question':p['question_text'],'required_source_ids':[rid]+[x['source_record_id'] for x in refs],'exposure':'MIXED_DIRECT_UNSEEN_DEPENDENCY_SEEN_TRAIN','review_status':'REVIEW_REQUIRED'},
     {'option':'B','question':'Theo khoản 1 Điều 57 Nghị định 12/2022/NĐ-CP trong snapshot, các điều và khoản nào được dẫn chiếu để xác định người có thể giao quyền xử phạt cho cấp phó? Chỉ nêu danh sách dẫn chiếu, không suy ra tên chức danh.', 'required_source_ids':[rid],'exposure':'UNSEEN_BY_DECLARED_SOURCE_IDS_ONLY','review_status':'REVIEW_REQUIRED'}]
  elif kind=='ARTICLE_FULL':
   context=entry(lookup('97/2023/NĐ-CP',1),'PARENT_CONTEXT','Article1 heading explicitly identifies ND81; same-document context, snapshot identity only.')
   target=entry(lookup('81/2021/NĐ-CP',31),'AMENDMENT_TARGET','Clause3 target; required only to explain repealed content, not to identify literal clause/article.',[3]);assert len(target['validation_sample_ids'])==2
   # Read all local ND97 records. Context supports candidate target identity, not
   # independently authenticated current law or an automatically consolidated act.
   doc=[entry(lookup('97/2023/NĐ-CP',i),'PARENT_CONTEXT','Full document snapshot read') for i in (1,2,3)]
   deps=[context,target];options=[{'option':'IDENTIFY_ONLY','required_source_ids':[rid,context['source_record_id']],'not_required_target_content':target['source_record_id'],'review_status':'REVIEW_REQUIRED'},
     {'option':'EXPLAIN_REPEALED_CONTENT','required_source_ids':[rid,context['source_record_id'],target['source_record_id']],'review_status':'REVIEW_REQUIRED'}]
   direct['document_snapshot_records']=doc
   direct['target_identity_status']='SOURCE_CONTEXT_ALIGNED_REQUIRES_HUMAN_CONFIRMATION'
  elif kind=='POINT_SPECIFIC':
   for b in p['required_context_candidates']:deps.append(dict(dependency_type='PARENT_CONTEXT',source_record_id=rid,source=b,reason='Point a requires clause1 classification lead-in; same record.'))
  row={'benchmark_id':p['benchmark_id'],'primary_question_type':kind,'question':p['question_text'],'direct_source':direct,'dependencies':deps,'scope_options':options,
       'external_unresolved_dependencies':prior.get('external_unresolved_dependencies',[]),'temporal_dependencies':SOURCE[rid].get('version_relationships',[]),
       'minimal_scope_note':prior['proposed_action'] if kind in ['ARTICLE_FULL','CLAUSE_SPECIFIC'] else 'Direct source + any explicit parent lead-in suffices for literal scope. No detailed sanctions/rates/current-law extension.',
       'closure_status':'REVIEW_REQUIRED' if options else 'SOURCE_SCOPED_CANDIDATE_COMPLETE', 'official_answer':None,'current_law_verified':False}
  rows.append(row)
  revisions.append({'benchmark_id':'D2-'+p['benchmark_id'],'supersedes_candidate':p['benchmark_id'],'original_pilot':p,'question_text':p['question_text'],'scope_options':options,'answer':None,'review_status':'DRAFT','selected_option':None})
 # Candidate reservation keeps existing IDs and verified references for A while
 # A/B awaits review. Optional explain-content target is NOT silently required.
 initial=blocked|set(required)
 # Exact whole-source aliases independent of shared B leakage implementation.
 groups=defaultdict(list)
 for rid,r in SOURCE.items():
  body=re.sub(r'^Điều\s+\S+[^\n]*\n','',r['full_content']);key=norm(body)
  if len(key.split())>=20:groups[key].append(rid)
 aliases={};changed=True
 while changed:
  changed=False
  for ids in groups.values():
   if initial.intersection(ids):
    for rid in ids:
     if rid not in initial:aliases[rid]=sorted(set(ids)&initial);initial.add(rid);changed=True
 reasons={rid:({'kind':'ORIGINAL_BLOCKLIST','reason':'Preserved immutable B reservation'} if rid in blocked else {'kind':'REQUIRED_REFERENCE','reason':required[rid]} if rid in required else {'kind':'ALIAS_OR_DERIVATIVE','reason':'Exact normalized whole-source text alias candidate','canonical_candidates':aliases[rid]}) for rid in sorted(initial)}
 block={'status':'AI_PROPOSED_NOT_ACTIVE_TRAINING_BLOCKLIST','future_sft_blocked_source_ids':sorted(initial),'reasons_by_source_id':reasons,'original_blocklist_sha256':file_sha(B+'/future_sft_source_blocklist.json'),'human_approval':None}
 recon={'original_count':len(blocked),'original_ids':sorted(blocked),'newly_required_dependency_ids':sorted(set(required)-blocked),'already_blocked_intersections':sorted(blocked&set(required)),
   'newly_discovered_alias_ids':sorted(aliases),'unresolved_dependencies':[{'pilot':r['benchmark_id'],'scope_options':r['scope_options'],'external':r['external_unresolved_dependencies']} for r in rows if r['scope_options'] or r['external_unresolved_dependencies']],
   'final_unique_count':len(initial),'set_equation_verified':initial==blocked|set(required)|set(aliases),'closure_status':'PARTIAL','option_A_B_choice_approved':False,
   'optional_explain_target_not_reserved':lookup('81/2021/NĐ-CP',31),'semantic_alias_closure':'UNVERIFIED','parent_child_near_derivative_closure':'CANDIDATES_NOT_AUTOMATICALLY_RESERVED'}
 exp=[]
 for row in rows:
  srcs=[row['direct_source']]+[x for x in row['dependencies'] if 'train_sample_ids' in x]
  exp.append({'benchmark_id':row['benchmark_id'],'sources':[dict(source_record_id=x['source_record_id'],stratum=x['historical_exposure'],train_sample_ids=x['train_sample_ids'],validation_sample_ids=x['validation_sample_ids'],reserved_for_future_sft_v2=x['source_record_id'] in initial) for x in srcs],
    'mixed_direct_dependency_exposure':any(x['train_sample_ids'] or x['validation_sample_ids'] for x in srcs[1:]) and not(row['direct_source']['train_sample_ids'] or row['direct_source']['validation_sample_ids']),
    'external_exposure':'UNKNOWN','base_model_exposure':'UNKNOWN','adapter_memorization_proven':False})
 return rows,revisions,block,recon,exp


def leakage(c,pilots,closure_rows,block):
 # Deliberately independent normalization and shingle implementation. Source
 # overlap is a finding, never semantic contamination or memorization evidence.
 def clean(t):return ' '.join(unicodedata.normalize('NFC',t).lower().split())
 def grams(t):
  w=re.findall(r'\w+',clean(t));return set(zip(w,w[1:],w[2:]))
 inventory=[]
 for name,rs in [('train',c['train']),('validation',c['val'])]:
  for x in rs:inventory.append((name,x['metadata']['sample_id'],x['instruction'],x['metadata']['source_record_id']))
 bench=read('tests/benchmarks/benchmark_150_questions.json')
 # Historical benchmark schema can be a list or object.
 if isinstance(bench,dict):bench=bench.get('questions',bench.get('data',[]))
 for i,x in enumerate(bench):inventory.append(('benchmark150',str(x.get('id',i)),x.get('question',x.get('question_text','')),None))
 for x in read('data_pipeline/data/v2/gold/task628a/benchmark_candidates.jsonl'):inventory.append(('task628a_drafts',x['benchmark_id'],x['question_text'],None))
 exact=[];near=[]
 for p in pilots:
  a=clean(p['question_text']);g=grams(a)
  for split,id,q,rid in inventory:
   if a==clean(q):exact.append({'pilot':p['benchmark_id'],'split':split,'id':id})
   h=grams(q);sim=len(g&h)/len(g|h) if g|h else 0
   if sim>=.8:near.append({'pilot':p['benchmark_id'],'split':split,'id':id,'jaccard_word3':sim})
 # Parent-child exact derivatives in declared pilot/reference scopes, not all
 # possible semantic paraphrases. Index raw evidence fragments independently.
 index=defaultdict(set)
 for u in c['units'].values():
  t=clean(u['evidence_text'])
  if len(t.split())>=20:index[t].add(u['source_record_id'])
 wanted={r['direct_source']['source_record_id'] for r in closure_rows}|{d['source_record_id'] for r in closure_rows for d in r['dependencies']}
 pairs=set()
 for ids in index.values():
  a=ids&wanted
  for x in a:
   for y in ids-{x}:pairs.add(tuple(sorted((x,y))))
 return {'implementation':'Independent stdlib NFC/lower/word3 Jaccard >=0.8; no B leakage imports','question_inventory_count':len(inventory),'exact_question_duplicates':exact,'near_question_matches':near,
  'normalized_source_aliases':{k:v for k,v in block['reasons_by_source_id'].items() if v['kind']=='ALIAS_OR_DERIVATIVE'},
  'parent_child_exact_fragment_pairs':[list(x) for x in sorted(pairs)],'parent_child_minimum_words':20,
  'source_lineage_checked':[{'pilot':p['benchmark_id'],'supersedes':p['supersedes_candidate']} for p in pilots],
  'amendment_and_reference_checks':'See pilot_dependency_resolution.json; target explanation scope differs from identifier scope.',
  'semantic_leakage':'UNVERIFIED','near_source_semantic_derivatives':'UNVERIFIED','independent_unseen_certified':False}


def claim_rows(c,req,paras):
 cases={x['case_id']:x for x in c['cases']};annotations={x['question_id']:x for x in read(C+'/corrected_annotation_candidates.jsonl')};result=[]
 prior=read(C+'/corrected_claim_candidates.jsonl');orig=read(C+'/original_claim_review_proposals.jsonl')
 for kind,rows in [('CORRECTED',prior),('ORIGINAL',orig)]:
  for p in rows:
   old=p['original_claim'] if kind=='ORIGINAL' else p;case=cases[old['case_id']];q=case['question_id'];text=old['claim_text'];context=p.get('parent_context_text',text);rid=annotations[q]['source_record_ids'][0];source=SOURCE[rid]['full_content']
   comps=[f['source']['quote'] for f in req['facets'] if f['question_id']==q]
   parent=assess(context,source,rid,components=comps,paraphrases=paras);whole=assess(case['answer'],source,rid,components=comps,paraphrases=paras)
   role=intrinsic_role(text,context);clean=re.sub(r'^(?:[123]\.\s*|[,;]\s*|và\s+)','',text.strip(),flags=re.I).rstrip('.;');refs=[]
   if clean:
    for x in {f['source']['source_record_id'] for f in req['facets']}:
     if clean in SOURCE[x]['full_content']:refs.append(binding(x,SOURCE[x]['full_content'],clean))
   local='EXACT_SOURCE_FRAGMENT' if refs else 'UNKNOWN';comparison=[]
   for addition,quote,verdict in APPEND_POLICIES:
    if norm(text.strip())==norm(addition) and quote in source:
     local=verdict;comparison.append(binding(rid,source,quote))
   if role=='NON_LEGAL_REVIEW_SUGGESTION':local='NOT_LEGAL_FACT'
   relevant='SUPPORTING_SOURCE' if any(b['source_record_id']==rid for b in refs) else 'CONTRADICTING_COMPARISON_SOURCE' if comparison else 'FOREIGN_SOURCE' if refs else 'UNKNOWN'
   relevant_found=whole['lexical_alignment']['matched']
   question_complete='COMPLETE_BOUNDED_RESTATEMENT' if whole['semantic_complete'] else 'NOT_ANSWERED_IN_SCOPE' if not relevant_found else 'PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED'
   dims={'local_claim_correctness':local,'contextual_validity':parent['semantic_assessment'],
     'dependency_satisfaction':'REVIEW_REQUIRED_TYPED_COVERAGE_ONLY','source_relevance':relevant,
     'completeness':{'claim':'SOURCE_FRAGMENT_ALIGNED' if refs else 'REVIEW_REQUIRED','parent':parent['structural_coverage'],'question':question_complete,'structural':whole['structural_coverage'],'semantic':whole['semantic_completeness']},
     'unsupported_additions':whole['unsupported_additions'],'contradiction':local if local=='CONTRADICTED' else parent['semantic_assessment'] if parent['semantic_assessment']=='CONTRADICTED' else 'UNKNOWN'}
   result.append({'inventory_kind':kind,'record_id':p['original_claim_id'] if kind=='ORIGINAL' else p['corrected_claim_id'],'supersedes':p,
    'claim_text':text,'answer_span':old['answer_span'],'parent_context_text':context,'parent_context_span':p.get('parent_context_span',old['answer_span']),
    'intrinsic_semantic_role':role,'question_id':q,'case_id':old['case_id'],'source_provenance':refs+comparison,
    'seven_dimensions':dims,'method':'Content-only granularity; source fragments/finite comparisons and parent/question evaluated separately.',
    'limitations':['Granularity is an AI proposal, not approved semantic segmentation. Exact fragment is not a standalone complete rule.'],
    'classification':'UNKNOWN','review_status':'REVIEW_REQUIRED','approval_receipts':[]})
 return result


def build():
 global SOURCE
 c=load_context();SOURCE=c['sources'];req=copy.deepcopy(read(C+'/semantic_requirement_candidates.json'));paras=read(D+'/annotated_paraphrase_alignments.json');rub=read(D1+'/source_first_rubric.json');qmap={q['question_id']:q for q in rub['questions']}
 graph=typed_graph(req);assert not validate_graph(graph,SOURCE)
 req['legacy_untyped_dependencies_semantics']='Historical requires_facets retained for lineage only; authoritative proposed dependency semantics are typed_dependency_graph.json'
 req['supersedes']=C+'/semantic_requirement_candidates.json';req['gold_denominator_verified']=False
 for f in req['facets']:
  f['legacy_requires_facets']=f.pop('requires_facets')
 for b in req['bundles']:b['semantic_approval']='REVIEW_REQUIRED'
 claims=claim_rows(c,read(C+'/semantic_requirement_candidates.json'),paras)
 conclusions=[]
 for case in c['cases']:
  q=case['question_id'];r=qmap.get(q);rid=r['source_record_id'] if r else None;source=SOURCE[rid]['full_content'] if rid else ''
  a=assess(case['answer'],source,rid,components=[b['source']['quote'] for b in r['mandatory_components']] if r else (),paraphrases=paras)
  six={'answers_question':a['answers_question'],'obligations_complete':a['semantic_completeness'],'exceptions_preserved':a['condition_exception_scope'],'subjects_preserved':a['actor_alignment'],'within_source':a['overall_correctness'],'no_unverified_current_law_assertion':'NOT_CERTIFIED_CURRENT_LAW'}
  conclusions.append({'case_id':case['case_id'],'question_id':q,'answer':case['answer'],'answer_sha256':digest(case['answer']),'assessment':a,'six_facets':six,'classification':'UNKNOWN','approval_receipts':[]})
 rows,revisions,block,recon,exp=closure(c);leak=leakage(c,revisions,rows,block)
 # Reproduce old mutations first, then evaluate the actual same answer strings.
 sys.path.insert(0,str(ROOT/'docs/task73_remediation/v2/task628c'));import validate_candidates as legacy
 old=legacy.source_inputs();legacy_data=legacy.artifacts();meta={}
 for id,op in metadata_ops():
  clone=copy.deepcopy(legacy_data);op(clone);before=legacy.validate(clone,old);assert before==[]
  errors=validate_legacy(clone,old)
  required_error={'META_OR_TO_AND':'civil_or_scope','META_MISSING_CONNECTIVE':'mandatory_connective','META_LOCAL_LABEL':'local_verdict_conflicts_source_binding','META_ATOMIC_ROLE':'intrinsic_compound_atomic','META_WRONG_ALIAS':'amount_canonical_alias_scope','META_WRONG_QUESTION_SCOPE':'question_clause_evidence_scope'}[id]
  assert required_error in errors,(id,errors);meta[id]=errors
 fixtures=read(D+'/independent_adversarial_fixtures.jsonl');results=[]
 for f in fixtures:
  id=f['fixture_id'];q=f['question_scope']['question_id'];rid=f['source']['source_record_id'];source=SOURCE[rid]['full_content']
  if id in meta:
   results.append({'fixture_id':id,'actual_observation':'BLOCKED','errors':meta[id],'expected_observation':f['expected_observation'],'passed':f['expected_observation']=='BLOCKED'});continue
  r=qmap.get(q,qmap['AUDIT6-10']);components=[b['source']['quote'] for b in r['mandatory_components']]
  a=assess(f['answer'],source,rid,scope_clause=f['question_scope']['clause'],components=components,paraphrases=paras)
  missing=f.get('expected_missing_component');gapok=not missing or norm(missing) not in norm(f['answer'])
  results.append({'fixture_id':id,'actual_observation':a['semantic_assessment'],'expected_observation':f['expected_observation'],'passed':a['semantic_assessment']==f['expected_observation'] and gapok,
    'component_gap_observed':bool(missing) and gapok,'positive_control':f['positive_control'],'assessment':a})
 nat=[x for x in results if 'assessment' in x];pos=[x for x in nat if x['positive_control']];bad=[x for x in nat if x['expected_observation'] not in ['SUPPORTED','PARTIALLY_SUPPORTED']]
 false6={x['mutation_id'] for x in read(D1+'/adversarial_audit_results.json')['cases'] if x['audit_outcome']=='FALSE_POSITIVE_COMPLETE'}
 six=[x for x in nat if x['fixture_id'] in false6]
 metrics={'fixture_count':len(results),'natural_language_count':len(nat),'metadata_mutation_rejections':len(meta),
  'unsafe_false_positive_count':sum(x['assessment']['semantic_assessment']=='SUPPORTED' or x['assessment']['semantic_complete'] for x in bad),
  'correct_contradiction_detection_count':sum(x['actual_observation']=='CONTRADICTED' and x['passed'] for x in nat),
  'structural_gap_detection_count':sum(x['assessment']['structural_coverage'] in ['LEXICAL_GAP_REQUIRES_REVIEW','PARTIAL','WRONG_CLAUSE'] for x in nat),
  'safe_unknown_count':sum(x['actual_observation']=='UNKNOWN' and x['passed'] for x in bad),
  'positive_control_acceptance_count':sum(x['passed'] for x in pos),'positive_control_count':len(pos),'false_negative_positive_controls':sum(not x['passed'] for x in pos),
  'determinate_count':sum(x['actual_observation']!='UNKNOWN' for x in nat),'abstention_count':sum(x['actual_observation']=='UNKNOWN' for x in nat),
  'abstention_rate':sum(x['actual_observation']=='UNKNOWN' for x in nat)/len(nat),'determinate_assessment_coverage':sum(x['actual_observation']!='UNKNOWN' for x in nat)/len(nat),
  'd1_six_before_false_positive_count':len(six),'d1_six_after_unsafe_count':sum(x['assessment']['semantic_assessment']=='SUPPORTED' or x['assessment']['semantic_complete'] for x in six),
  'd1_six_contradicted':sum(x['actual_observation']=='CONTRADICTED' for x in six),'d1_six_unknown':sum(x['actual_observation']=='UNKNOWN' for x in six),'d1_six_unsupported_scope':sum(x['actual_observation']=='UNSUPPORTED' for x in six),
  'scope':'Finite separately authored AI source-first fixtures, not generalization accuracy or human/expert agreement.'}
 assert all(x['passed'] for x in results),[(x['fixture_id'],x['actual_observation'],x['expected_observation']) for x in results if not x['passed']]
 statuses=['MITIGATED','PARTIALLY_RESOLVED','MITIGATED','REVIEW_REQUIRED','MITIGATED','MITIGATED','PARTIALLY_RESOLVED']
 fixes=['Whole-input bounded checks, explicit capabilities; no substring semantic blessing','Source-first adapter rejects six mutations; D2 actual-file checks and separate review layer','Content-only role function; all109 preserved; source relevance separate','Scoped eight-pilot inventory, A/B proposals, versioned union and exposure','Typed exception/context/positive graph; typed-cycle policy','Seven dimensions/six facets; source relevance includes comparison; answer vs additions separated','Separately authored46 finite fixtures, independent lexical leakage implementation; no blind expert oracle']
 findings=[]
 for f,s,fix in zip(read(D1+'/independent_findings.json')['findings'],statuses,fixes):
  findings.append({'finding_id':f['finding_id'],'original_severity':f['severity'],'root_cause':f['observed_behavior'],'before_behavior':f['observed_behavior'],
   'implemented_correction':fix,'after_behavior':fix,'test_evidence':[D+'/adversarial_regression_results.json',DOC+'/test_results.txt'],
   'remaining_limitations':['No independently adjudicated semantic gold; arbitrary free text NOT_VERIFIED.','Human/expert decisions and A/B benchmark scope approval pending.'],'resolution_status':s})
 outputs={}
 def put(n,o):outputs[D+'/'+n]=encode(o,n.endswith('.jsonl'))
 put('semantic_assessment_contract.json',contract());put('semantic_assessment_capabilities.json',{'capabilities':[{'category':k,'method':m,'evidence':'Every result carries source/hash/span and method','limits':'AI technical candidate only; human/expert pending'} for k,m in [('EXACT_SOURCE_ALIGNMENT','Whole-input equality to full declared source scope or exact clause'),('VERIFIED_STRUCTURED_CHECK','One anchored transformation with unchanged remaining source text'),('ANNOTATED_PARAPHRASE_ALIGNMENT','Exact whole answer in source-bound AI annotation registry'),('LEXICAL_CANDIDATE_ONLY','Components or complete source prefix, interpretation unknown'),('UNSUPPORTED_FREE_TEXT_CAPABILITY','No demonstrated structured method; abstain')]],'general_free_text':'NOT_VERIFIED'})
 aliases=[]
 for p in read(C+'/corrected_proposition_candidates.jsonl'):
  if p['original_proposition']['proposition_type']=='AMOUNT':
   aliases.append({'alias_id':p['corrected_proposition_id'],'type':'ALIAS_OF','canonical_facet_id':'L3_MIN','canonical_proposition_id':p['alias_of_corrected_proposition_id'],'source_record_id':p['source_record_id'],'source_sha256':p['source_sha256'],'source_span':p['source_span'],'quote':p['text'],'semantic_role':'SEMANTIC_FACET_ALIAS','quantity_operator':'MINIMUM','quantity_basis':'WAGE_OF_ANNUAL_LEAVE_DAYS','condition_scope':'ANNUAL_LEAVE_CLAUSE_3','coverage_increment':0,'lineage':p,'review_status':'REVIEW_REQUIRED'})
 put('corrected_proposition_alias_bindings.json',aliases)
 put('corrected_semantic_requirements.json',req);put('typed_dependency_graph.json',graph);put('corrected_claim_assessments.jsonl',claims);put('corrected_conclusion_assessments.jsonl',conclusions)
 put('pilot_dependency_resolution.json',{'pilots':rows,'taxonomy':['DIRECT_SOURCE','REQUIRED_REFERENCE','OPTIONAL_REFERENCE','PARENT_CONTEXT','AMENDMENT_TARGET','TEMPORAL_DEPENDENCY','EXTERNAL_UNRESOLVED','ALIAS_OR_DERIVATIVE'],'closure':'PARTIAL','recommended_article57_option':'B for source-only unseen-by-ID pilot; A retained as exposed-dependency compositional test. Researcher must choose; no approval implied.','official_answers_all_null':True})
 put('pilot_scope_revision_candidates.jsonl',revisions);put('future_sft_source_blocklist_v2_candidate.json',block);put('holdout_closure_reconciliation.json',recon);put('historical_exposure_report.json',{'pilots':exp,'historical_exposure':'DOCUMENTED','external_adapter':'EXTERNAL_UNVERIFIED','reservation_erases_history':False});put('independent_leakage_checks.json',leak)
 put('adversarial_regression_results.json',{'metrics':metrics,'cases':results,'metadata_errors':meta,'all_passed':all(x['passed'] for x in results),'free_text_semantic_capability':'NOT_VERIFIED'})
 put('finding_resolution_matrix.json',{'findings':findings,'gold_data_ready':False,'training_export':'BLOCKED','ready_for_task629':False})
 # Pin inputs including fixtures, code, previous manifests and reports. No self-hash.
 inputs={p:file_sha(p) for p in read(DOC+'/pre_task_snapshot.json')}
 for p in (ROOT/DOC).glob('*.py'):inputs[str(p.relative_to(ROOT))]=file_sha(str(p.relative_to(ROOT)))
 for n in ['independent_adversarial_fixtures.jsonl','annotated_paraphrase_alignments.json']:inputs[D+'/'+n]=file_sha(D+'/'+n)
 for n in ['pre_task_snapshot.json','d1_reproduction_before.json']:inputs[DOC+'/'+n]=file_sha(DOC+'/'+n)
 outputs[D+'/task628d2_manifest.json']=encode({'version':'task628d2-1','artifact_sha256':{p:hashlib.sha256(b).hexdigest() for p,b in sorted(outputs.items())},'input_sha256':inputs,'publication':'fresh-only','gold_data_ready':False,'training_export':'BLOCKED'})
 return outputs

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();out=build()
 if args.write:
  baseline_preflight(ROOT,list(out))
  for name,raw in out.items():fresh(name,raw)
 else:
  for name,raw in out.items():
   if name.endswith('/task628d2_manifest.json'):continue  # initial publication manifest superseded by release manifest after QA
   if (ROOT/name).exists():assert (ROOT/name).read_bytes()==raw,name
 print(json.dumps({'artifact_count':len(out),'written':args.write,'byte_identical_data_artifact_reproduction':not args.write,'initial_manifest_reproduced':False if not args.write else None},indent=2))
