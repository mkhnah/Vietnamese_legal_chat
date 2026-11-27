"""Read-only artifact audit; run from repository root. JSON goes to stdout. No model/index rebuild."""
import json,hashlib,pathlib,gzip,collections,statistics,sys
sys.dont_write_bytecode = True
R=pathlib.Path.cwd()
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def h(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def rows(p):return [json.loads(l) for l in open(p) if l.strip()]
report={}
b=json.load(open('docs/task73_remediation/v1_baseline/baseline_manifest.json'))
report['baseline']={'checked':len(b['artifacts']),'mismatches':[x['path'] for x in b['artifacts'] if sha(x['path'])!=x['sha256']],'external_artifacts':b['external_artifacts']}
checks={}
for p in list(pathlib.Path('data_pipeline/data/v2').rglob('*manifest.json'))+list(pathlib.Path('docs/task73_remediation').rglob('*manifest.json')):
 d=json.load(open(p))
 for key in ['artifact_sha256','input_sha256','implementation_sha256']:
  for f,v in d.get(key,{}).items():
   target=pathlib.Path(f) if pathlib.Path(f).exists() else p.parent/f
   if isinstance(v,str) and len(v)==64:
    checks[str(target)]=sha(target)==v if target.is_file() else False
 for x in d.get('input_references',[]) if isinstance(d.get('input_references'),list) else []:
  if isinstance(x,dict) and 'path' in x and 'sha256' in x:checks[x['path']]=sha(x['path'])==x['sha256']
report['manifest_bindings']={'distinct_files':len(checks),'mismatches':[p for p,v in checks.items() if not v]}
projection=rows('data_pipeline/data/v2/corpus/task627/approved_only/approved_corpus_projection.jsonl');proj={x['source_record_id']:x for x in projection}
units=rows('data_pipeline/data/v2/evidence/task628/approved_only/evidence_units.jsonl');um={x['evidence_id']:x for x in units}
report['projection']={'count':len(projection),'content_hash_mismatches':[k for k,v in proj.items() if hashlib.sha256(v['full_content'].encode()).hexdigest()!=v['content_fingerprint']]}
errors=[]
for u in units:
 p=proj[u['source_record_id']];s=u['evidence_span'];parent=um.get(u['parent_evidence_id'])
 if p['full_content'][s['start']:s['end']]!=u['evidence_text'] or p['content_fingerprint']!=u['source_content_sha256']:errors.append(u['evidence_id'])
 if u['parent_evidence_id'] and (not parent or parent['source_record_id']!=u['source_record_id'] or parent['evidence_span']['start']>s['start'] or parent['evidence_span']['end']<s['end']):errors.append(u['evidence_id'])
report['evidence']={'count':len(units),'types':dict(collections.Counter(x['evidence_type'] for x in units)),'span_hash_parent_errors':errors}
chunks=rows('data_pipeline/data/03_chunks/legal_chunks.jsonl');legacy={x['record_id']:x for x in rows('data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl')};legacy.update({x['record_id']:x for x in rows('data_pipeline/data/02_cleaned/parsed_legal_supplements.jsonl')});groups=collections.defaultdict(list)
for c in chunks:groups[c['source_record_id']].append(c)
errs=[];trimmed=0
for rid,cs in groups.items():
 text=legacy[rid]['full_content'];cursor=0
 for c in sorted(cs,key=lambda c:c['source_char_span']['start']):
  s=c['source_char_span'];body=text[s['start']:s['end']]
  rendered=c['chunk_text'].split('\n\n',1)[1]
  if rendered!=body:trimmed+=1
  if s['start']!=cursor or rendered!=body.strip():errs.append(c['chunk_id'])
  cursor=s['end']
 if cursor!=len(text):errs.append(rid)
tokens=sorted(c['token_count'] for c in chunks)
report['retrieval_chunks']={'count':len(chunks),'source_records':len(groups),'non_admitted_source_ids':sorted(set(groups)-set(proj)),'non_admitted_chunks':sum(c['source_record_id'] not in proj for c in chunks),'missing_admitted_source_ids':sorted(set(proj)-set(groups)),'span_partition_or_stripped_body_errors':errs,'rendered_boundary_whitespace_changes':trimmed,'levels':dict(collections.Counter(c['chunk_level'] for c in chunks)),'stored_token_counts_not_retokenized':{'min':min(tokens),'max':max(tokens),'mean':statistics.mean(tokens),'median':statistics.median(tokens),'p95_nearest_rank':tokens[__import__('math').ceil(.95*len(tokens))-1]},'metadata_presence':{k:sum(k in c for c in chunks) for k in ['subsection','parent_evidence_id','source_char_span','source_content_sha256','clause_ids','point_ids']}}
ix=json.load(gzip.open('backend/data/bm25_index.json.gz','rt'));p=ix['payload'];report['bm25_artifact']={'checksum_valid':h(p)==ix['sha256'],'source_sha256_matches':p['source_sha256']==sha('data_pipeline/data/03_chunks/legal_chunks.jsonl'),'documents_equal':p['documents']==chunks,'bytes':pathlib.Path('backend/data/bm25_index.json.gz').stat().st_size,'parameters':p['parameters'],'tokenizer':p['tokenizer']}
protection=json.load(open('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json'));sets=[set(protection[k]) for k in ['original_414_ids','minimum_accepted_423_ids','protected_source_ids']];report['holdout']={'counts':list(map(len,sets)),'nested':sets[0]<=sets[1]<=sets[2],'closure':'SCOPED_NOT_GLOBAL_SEMANTIC'}
inv=json.load(open('docs/task73_remediation/v2/task630b_finalization/accepted_inventory.json'));payloads={}
for path in {x['payload_artifact'] for x in inv['bindings']}:
 for row in rows(path):
  payload=row['selected_payload'] if 'selected_payload' in row else row['frozen_selected_candidate']['candidate_payload'];payloads[h(payload)]=payload
report['accepted']={'count':len(inv['bindings']),'binding_digest_valid':h(inv['bindings'])==inv['binding_digest'],'payload_hashes_found':sum(x['selected_payload_sha256'] in payloads for x in inv['bindings']),'training_export_eligible':inv['training_export_eligible'],'expert_pending_outside_inventory':inv['expert_pending_outside_inventory']}
print(json.dumps(report,ensure_ascii=False,indent=2))

failed = bool(report['baseline']['mismatches'] or report['manifest_bindings']['mismatches'] or report['projection']['content_hash_mismatches'] or report['evidence']['span_hash_parent_errors'] or report['retrieval_chunks']['span_partition_or_stripped_body_errors'] or not all(report['bm25_artifact'][k] for k in ['checksum_valid','source_sha256_matches','documents_equal']) or not report['holdout']['nested'] or report['accepted']['count'] != 70 or report['accepted']['payload_hashes_found'] != 70 or not report['accepted']['binding_digest_valid'] or report['accepted']['training_export_eligible'])
raise SystemExit(1 if failed else 0)
