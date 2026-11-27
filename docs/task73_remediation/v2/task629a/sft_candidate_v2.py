"""6.29A candidate-only contracts and low-level source IO; no training writer."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];sys.path.insert(0,str(ROOT))
import hashlib,json,re,os,unicodedata,importlib.util
from collections import defaultdict,Counter
from data_pipeline.schemas.gold_annotation_v2 import load_context,baseline_preflight,safe_relative,schema_errors
DATA='data_pipeline/data/v2/sft/task629a';DOCS='docs/task73_remediation/v2/task629a'
VERSION='task629a-extractive-candidate-1';SCHEMA_VERSION='sft-research-candidate-2.0'
CONFIG={'version':VERSION,'schema_version':SCHEMA_VERSION,'max_distinct_sources':25,'max_per_document':2,'max_candidates_per_source':3,'seed':'629A-source-strata-1','near_jaccard':0.8,'near_containment':0.9,'near_min_shared_shingles':10,'alias_min_words':20,'scope':'CANDIDATE_ONLY_SNAPSHOT_ONLY'}
TYPES={'ARTICLE_FULL','CLAUSE_SPECIFIC','POINT_SPECIFIC','MULTI_CLAUSE','CONDITIONS','EXCEPTIONS','RIGHTS_AND_OBLIGATIONS','PRACTICAL_APPLICATION','CLARIFICATION'}
def read(p):
 t=(ROOT/p).read_text();return [json.loads(l) for l in t.splitlines()] if str(p).endswith('.jsonl') else json.loads(t)
def encode(obj,jsonl=False):
 return (''.join(json.dumps(r,ensure_ascii=False,sort_keys=True,allow_nan=False)+'\n' for r in obj) if jsonl else json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def digest(obj):return hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def rawsha(text):return hashlib.sha256(text.encode()).hexdigest()
def file_sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def norm(text):return ' '.join(unicodedata.normalize('NFC',text).casefold().split())
def tokens(text):return re.findall(r'\w+',norm(text))
def alias_key(text):
 text=re.sub(r'^Điều[^\n]*\n','',text)
 return ' '.join(tokens(re.sub(r'(?m)^\s*(?:\d+\.|[a-zđ]\))\s+','',text)))
def grams(text,n=5):
 w=text.split();return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
def schema():
 strings=['candidate_id','schema_version','generator_version','generator_family','generation_strategy','generation_config_digest','question','proposed_answer','primary_question_type','answer_strategy','structural_validation_status','source_binding_status','scope_alignment_status','bounded_semantic_screening_status','risk_level','review_status','alias_resolution_status','holdout_check_status','duplicate_group_id','source_group_id','proposed_split_group']
 arrays=['secondary_question_types','source_record_ids','official_document_titles','document_numbers','article_numbers','clause_identifiers','point_identifiers','hierarchy_paths','evidence_unit_ids','source_spans','required_evidence','optional_evidence','contextual_evidence','dependency_source_ids','required_content_facets','typed_relation_candidates','conditions','exceptions','limitations','actors','rights','obligations','quantities','logical_relations','risk_reasons','review_reasons','direct_source_lineage','contextual_source_lineage','dependency_lineage']
 objects=['generation_provenance','question_scope','answer_scope','source_fingerprints','reviewer_provenance','historical_exposure','screening_dimensions']
 props={k:{'type':'string','minLength':1} for k in strings};props.update({k:{'type':'array','items':{}} for k in arrays});props.update({k:{'type':'object'} for k in objects})
 props.update({k:{'type':'boolean'} for k in ['clarification_required','review_required','release_eligible','training_export_eligible','current_law_certified']})
 span_schema={'type':'object','properties':{'start':{'type':'integer','minimum':0},'end':{'type':'integer','minimum':1},'unit':{'const':'unicode_codepoint'},'end_exclusive':{'const':True}},'required':['start','end','unit','end_exclusive']}
 binding_schema={'type':'object','properties':{'source_record_id':{'type':'string','minLength':1},'source_sha256':{'type':'string','minLength':1},'evidence_id':{'type':'string','minLength':1},'source_span':span_schema,'quote':{'type':'string','minLength':1},'hierarchy_path':{'type':'array'},'clause_id':{'type':['string','null']},'point_id':{'type':['string','null']}},'required':['source_record_id','source_sha256','evidence_id','source_span','quote','hierarchy_path','clause_id','point_id']}
 for k in ['required_evidence','optional_evidence','contextual_evidence','required_content_facets','conditions','exceptions','limitations','actors','rights','obligations','quantities','logical_relations']:props[k]={'type':'array','items':binding_schema}
 for k in ['source_record_ids','official_document_titles','document_numbers','evidence_unit_ids','dependency_source_ids','secondary_question_types','clause_identifiers','point_identifiers']:props[k]={'type':'array','items':{'type':'string','minLength':1}}
 props['source_spans']={'type':'array','items':span_schema}
 props['primary_question_type']={'enum':sorted(TYPES)};props['schema_version']={'const':SCHEMA_VERSION}
 for k in ['release_eligible','training_export_eligible','current_law_certified']:props[k]={'const':False}
 props['review_required']={'const':True};props['review_status']={'const':'AI_PROPOSED_REVIEW_REQUIRED'}
 return {'$schema':'https://json-schema.org/draft/2020-12/schema','title':'SFT research candidates; NOT approved training data','type':'object','properties':props,'required':sorted(props),'additionalProperties':False}
IDENTITY_FIELDS=['schema_version','generator_version','generator_family','generation_strategy','generation_config_digest','question','proposed_answer','primary_question_type','secondary_question_types','question_scope','answer_scope','answer_strategy','clarification_required','source_record_ids','official_document_titles','document_numbers','article_numbers','clause_identifiers','point_identifiers','hierarchy_paths','source_fingerprints','evidence_unit_ids','required_evidence','contextual_evidence','dependency_source_ids']
def candidate_id(row):return 'SFTV2-'+digest({k:row[k] for k in IDENTITY_FIELDS})
def source_group(ids):return 'SOURCEGROUP-'+digest(sorted(set(ids)))
def citation(p,units):
 parts=[p['official_title'],'Điều '+str(p['article_number'])]
 if p['hierarchy']['source_fields'].get('is_annex'):parts.append(p['hierarchy']['source_fields']['annex_title'])
 cs=list(dict.fromkeys(u['clause_id'].split('CLAUSE-')[-1] for u in units if u['clause_id']))
 ps=list(dict.fromkeys(u['point_id'].split('POINT-')[-1] for u in units if u['point_id']))
 if cs:parts.append('khoản '+', '.join(cs))
 if ps:parts.append('điểm '+', '.join(ps))
 return ', '.join(parts)
def context():
 # D3 is integrity-pinned, not a per-item approval. The superseded initial D2
 # manifest is kept as an input file only; final D2 release controls active hashes.
 pin_d3='0d008cc4a538de41df5ec6042d1a76ced74e4355b66fc3f10b443507723175d0'
 if file_sha('docs/task73_remediation/v2/task628d3/verification.json')!=pin_d3:raise ValueError('UNTRUSTED_D3_VERIFICATION')
 for path in ['docs/task73_remediation/v2/task628d3/verification.json','data_pipeline/data/v2/gold/task628d2/task628d2_release_manifest.json']:
  manifest=read(path)
  for key in ['output_sha256','artifact_sha256','input_sha256','preexisting_file_sha256']:
   for p,h in manifest.get(key,{}).items():
    if file_sha(p)!=h:raise ValueError('AUTHORITATIVE_INPUT_INTEGRITY:'+p)
 c=load_context();c['projection']={p['source_record_id']:p for p in c['projections']['approved-only']['approved_corpus_projection.jsonl']};c['by_source']=defaultdict(list)
 for u in c['units'].values():c['by_source'][u['source_record_id']].append(u)
 c['protection_base']=set(read('data_pipeline/data/v2/gold/task628d2/future_sft_source_blocklist_v2_candidate.json')['future_sft_blocked_source_ids'])
 old=set(read('data_pipeline/data/v2/gold/task628b/future_sft_source_blocklist.json')['future_sft_blocked_source_ids']);assert old<=c['protection_base'] and len(old)==414
 c['old_blocked']=old
 c['regression_protected_ids']={rid for a in read('data_pipeline/data/v2/gold/task628a/annotation_candidates.jsonl') for rid in a['source_record_ids']}
 c['exposure']={r:{'train_sample_ids':[],'validation_sample_ids':[]} for r in c['sources']}
 for name,key in [('train','train_sample_ids'),('val','validation_sample_ids')]:
  for row in c[name]:c['exposure'][row['metadata']['source_record_id']][key].append(row['metadata']['sample_id'])
 path=ROOT/'docs/task73_remediation/v2/task628d2/semantic_assessor.py';spec=importlib.util.spec_from_file_location('bounded_assessor_task628d2',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);c['bounded_assessor']=m
 c['paraphrase_registry']={}  # Production generation has no approved/generic paraphrase backend.
 return c
# Cross-reference triage deliberately broad; safe sources may be deferred, never
# interpreted using missing law. This is a scope rule, not a current-law audit.
EXTERNAL=re.compile(r'(?i)điều\s+\d+|khoản\s+\d+|điểm\s+[a-zđ]|nghị định|thông tư|theo quy định|pháp luật|luật|văn bản|chính phủ|bộ trưởng|sửa đổi|bổ sung|bãi bỏ|hiệu lực')
def features(c,rid):
 p=c['projection'][rid];body=p['full_content'].split('\n',1)[-1];us=c['by_source'][rid]
 return {'document':p['document_number'],'domain':p['collection_domain'],'words':len(tokens(body)),'hierarchy_depth':len(p['hierarchy'].get('source_node',{}).get('context_path',p['hierarchy']['source_fields'].get('context_path',[]))),
  'clauses':sum(u['evidence_type']=='CLAUSE' for u in us),'points':sum(u['evidence_type']=='POINT' for u in us),
  'conditions':bool(re.search(r'(?i)\bnếu\b|\bkhi\b|trường hợp|điều kiện',body)), 'exceptions':bool(re.search(r'(?i)\btrừ\b|ngoại lệ|không áp dụng',body)),
  'rights':bool(re.search(r'(?i)có quyền|được|nghĩa vụ|phải|trách nhiệm',body)),'numeric':bool(re.search(r'\d',body)),'cross_reference_complexity':len(EXTERNAL.findall(body))}
class ProtectionIndex:
 """Deterministic lexical alias guard. No semantic-independence claim."""
 def __init__(self,c,protected):
  self.rows=[];self.postings=defaultdict(set);self.exact_whole=defaultdict(list);seen=set()
  for rid in sorted(protected):
   for u in c['by_source'].get(rid,[]):
    if u['evidence_type'] not in {'ARTICLE','CLAUSE','POINT'}:continue
    k=alias_key(u['evidence_text'])
    if u['evidence_type']=='ARTICLE' and k:self.exact_whole[k].append((rid,u['evidence_id']))
    if len(k.split())<CONFIG['alias_min_words'] or (rid,k) in seen:continue
    seen.add((rid,k));g=grams(k);i=len(self.rows);self.rows.append((rid,u['evidence_id'],k,g))
    for v in g:self.postings[v].add(i)
 def matches(self,c,rid):
  hits=[]
  for u in c['by_source'].get(rid,[]):
   if u['evidence_type'] not in {'ARTICLE','CLAUSE','POINT'}:continue
   key=alias_key(u['evidence_text'])
   if u['evidence_type']=='ARTICLE':
    for other,eid in self.exact_whole.get(key,[]):
     if other!=rid:hits.append({'source_record_id':rid,'evidence_id':u['evidence_id'],'protected_source_record_id':other,'protected_evidence_id':eid,'jaccard_word5':1.0,'shorter_containment':1.0,'kind':'EXACT_WHOLE_SOURCE_ALIAS'})
   if len(key.split())<CONFIG['alias_min_words']:continue
   g=grams(key);counts=Counter(i for t in g for i in self.postings.get(t,()))
   for i,count in sorted(counts.items()):
    if count<CONFIG['near_min_shared_shingles']:continue
    other,eid,k,h=self.rows[i];jac=count/len(g|h);contain=count/min(len(g),len(h))
    if other!=rid and (key==k or jac>=CONFIG['near_jaccard'] or contain>=CONFIG['near_containment']):
     hits.append({'source_record_id':rid,'evidence_id':u['evidence_id'],'protected_source_record_id':other,'protected_evidence_id':eid,'jaccard_word5':jac,'shorter_containment':contain,'kind':'EXACT_DERIVATIVE' if key==k else 'NEAR_DERIVATIVE_CANDIDATE'})
  return hits

def fresh(path,data):
 safe_relative(path)
 if not any(path.startswith(p+'/') for p in [DATA,DOCS]):raise ValueError('outside_task629a')
 baseline_preflight(ROOT,[path]);fd=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 try:
  for part in path.split('/')[:-1]:
   try:os.mkdir(part,dir_fd=fd)
   except FileExistsError:pass
   child=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd);os.close(fd);fd=child
  out=os.open(path.split('/')[-1],os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW,0o644,dir_fd=fd)
  with os.fdopen(out,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
 finally:os.close(fd)

def split_components(rows,c):
 """Planning-only connected components; never assigns train/validation.

    Join shared direct/context/dependency IDs and conservative selected-source
    lexical derivatives. Grouping similarity is not semantic equivalence.
    """
 ids=sorted({rid for r in rows for rid in r['source_record_ids']+r['dependency_source_ids']}|{b['source_record_id'] for r in rows for b in r['contextual_evidence']});parent={r:r for r in ids};links=[]
 def find(a):
  while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
  return a
 def join(a,b,why):
  a0,b0=find(a),find(b)
  if a0!=b0:parent[max(a0,b0)]=min(a0,b0);links.append({'a':a,'b':b,'reason':why})
 for row in rows:
  used=sorted(set(row['source_record_ids']+row['dependency_source_ids']+[b['source_record_id'] for b in row['contextual_evidence']]))
  for b in used[1:]:join(used[0],b,'SHARED_REQUIRED_CONTEXT_OR_DEPENDENCY_COMPONENT')
 alias={}
 for rid in ids:
  keys=[alias_key(u['evidence_text']) for u in c['by_source'].get(rid,[]) if u['evidence_type'] in {'ARTICLE','CLAUSE','POINT'}]
  alias[rid]=[(k,grams(k)) for k in keys if len(k.split())>=CONFIG['alias_min_words']]
 for i,a in enumerate(ids):
  for b in ids[i+1:]:
   for ka,g in alias[a]:
    found=False
    for kb,h in alias[b]:
     shared=len(g&h)
     if shared>=CONFIG['near_min_shared_shingles'] and (ka==kb or shared/len(g|h)>=CONFIG['near_jaccard'] or shared/min(len(g),len(h))>=CONFIG['near_containment']):join(a,b,'LEXICAL_ALIAS_OR_DERIVATIVE_PLANNING_CANDIDATE');found=True;break
    if found:break
 groups=defaultdict(list)
 for rid in ids:groups[find(rid)].append(rid)
 mapping={rid:source_group(members) for members in groups.values() for rid in members}
 return mapping,{'components':{source_group(v):v for v in groups.values()},'links':links,'assigned_splits':None,'semantic_alias_equivalence':'UNVERIFIED'}
