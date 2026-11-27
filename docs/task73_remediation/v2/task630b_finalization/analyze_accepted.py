"""Read-only analysis of frozen research candidates, not a generator or release validator."""
import json,hashlib,sys,unicodedata,re
from pathlib import Path
from collections import Counter
from itertools import combinations
ROOT=Path(__file__).resolve().parents[4];D=ROOT/'docs/task73_remediation/v2'
sys.path.insert(0,str(D/'task630b'));import prepare_review as p

def read(f):return json.loads((ROOT/f).read_text())
def lines(f):return [json.loads(l) for l in (ROOT/f).read_text().splitlines()]
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def norm(s):return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
c=p.g.base.context()
pilot=lines('data_pipeline/data/v2/sft/task630a/review_import/accepted_pilot_candidates.jsonl')
batch=lines('docs/task73_remediation/v2/task630b_review_import/accepted_research_candidates.jsonl')
records=lines('docs/task73_remediation/v2/task630b_review_import/recorded_review_records.jsonl')
proposal=read('docs/task73_remediation/v2/task630b_review_import/sample37_correction_proposal.json')
inv=read('docs/task73_remediation/v2/task630b/batch1_review_inventory.json')
rows=[]
for a in pilot:
 s=a['frozen_selected_candidate'];v=s['candidate_payload'];typ=s['question_type'];body=s['answer'].split('\n\nNguồn (snapshot):',1)[0]
 strategy=v['answer_strategy']
 family='CLARIFICATION' if typ=='CLARIFICATION' else 'FAITHFUL_PARAPHRASE' if strategy=='AI_PROPOSED_PARAPHRASE_WITH_CLAIM_SPANS' else 'VERBATIM_EXTRACTIVE'
 if strategy=='AI_PROPOSED_TARGETED_SOURCE_RESTATEMENT':assert any(norm(body) in norm(c['projection'][rid]['full_content']) for rid in s['source_record_ids'])
 rows.append(dict(cohort='pilot',id=s['selected_candidate_id'],root=s['original_candidate_id'],sha=s['selected_payload_sha256'],payload=v,question=s['question'],answer=s['answer'],type=typ,domain=s['domain'],risk=s['risk_classification_proposal']['proposed_risk'],strategy=strategy,family=family,sources=s['source_record_ids'],dependencies=s['dependency_source_ids'],group=s['source_group_id'],exposure=s['historical_exposure'],revision=s['selected_version']!='ORIGINAL_TASK629A'))
for a in batch:
 v=a['selected_payload'];review=a['review_record'];rows.append(dict(cohort='batch1',id=v['candidate_id'],root=review['original_candidate_id'],sha=review['selected_payload_sha256'],payload=v,question=v['question'],answer=v['proposed_answer'],type=v['primary_question_type'],domain=v['domain'],risk=v['risk_level'],strategy=v.get('answer_strategy','VERBATIM_EXTRACTIVE' if v['primary_question_type']!='CLARIFICATION' else 'CLARIFICATION'),family=v.get('answer_strategy','VERBATIM_EXTRACTIVE' if v['primary_question_type']!='CLARIFICATION' else 'CLARIFICATION'),sources=v['source_record_ids'],dependencies=v['dependency_source_ids'],group=v['source_group_id'],exposure=v['historical_exposure'],revision=v['candidate_id']!=review['original_candidate_id']))
v=proposal['revision_payload'];corr=dict(cohort='batch1',id=v['candidate_id'],root=proposal['original_candidate_id'],sha=proposal['revision_payload_sha256'],payload=v,question=v['question'],answer=v['proposed_answer'],type=v['primary_question_type'],domain=v['domain'],risk=v['risk_level'],strategy=v['answer_strategy'],family=v['answer_strategy'],sources=v['source_record_ids'],dependencies=v['dependency_source_ids'],group=v['source_group_id'],exposure=v['historical_exposure'],revision=True)
for r in rows+[corr]:
 assert digest(r['payload'])==r['sha'],r['id']
 r['family']={'FAITHFUL_SOURCE_EXTRACTION':'VERBATIM_EXTRACTIVE','SOURCE_SPECIFIC_CLARIFICATION_NO_LEGAL_DETERMINATION':'CLARIFICATION'}.get(r['family'],r['family'])
 assert digest(r['payload'])==r['sha'],r['id']
for row in rows:
 row['family']={'FAITHFUL_SOURCE_EXTRACTION':'VERBATIM_EXTRACTIVE','SOURCE_SPECIFIC_CLARIFICATION_NO_LEGAL_DETERMINATION':'CLARIFICATION'}.get(row['family'],row['family'])
protected=set(read('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')['protected_source_ids'])
assert proposal['parent_selected_payload_id']==inv['items'][36]['revision']['revision_id']
assert proposal['parent_selected_payload_sha256']==digest(inv['items'][36]['revision']['revision_payload'])
assert proposal['revision_payload']['parent_payload_sha256']==proposal['parent_selected_payload_sha256']
guard=read('data_pipeline/data/v2/sft/task629a/pilot_holdout_protection_set.json')
assert len(guard['original_414_ids'])==414 and len(guard['minimum_accepted_423_ids'])==423 and len(protected)==437
assert set(guard['original_414_ids'])<=set(guard['minimum_accepted_423_ids'])<=protected
validation={'protection_counts':{'original':414,'minimum':423,'effective':437},'payloads_checked':0,'evidence_spans_checked':0,'source_fingerprints_checked':0,'holdout_violations':[],'group_conflicts':[],'errors':[]}
source_groups={}
for r in rows+[corr]:
 assert digest(r['payload'])==r['sha'],r['id'];validation['payloads_checked']+=1
 origins=r['payload'];original=next(i['original_payload'] for i in inv['items'] if i['original_candidate_id']==r['root']) if r['cohort']=='batch1' else None
 if original:
  for key in ['source_record_ids','dependency_source_ids','source_group_id','source_fingerprints','historical_exposure','required_evidence','contextual_evidence','optional_evidence','direct_source_lineage','contextual_source_lineage','dependency_lineage','proposed_split_group','question_scope','answer_scope']:
   assert origins[key]==original[key],(r['id'],key)
 for rid in r['sources']+r['dependencies']:
  if rid in protected:validation['holdout_violations'].append(rid)
  if rid in source_groups and source_groups[rid]!=r['group']:validation['group_conflicts'].append(rid)
  source_groups[rid]=r['group']
 def bindings(obj):
  if isinstance(obj,dict):
   if all(k in obj for k in ['source_record_id','source_span','quote','source_sha256']):yield obj
   for value in obj.values():yield from bindings(value)
  elif isinstance(obj,list):
   for value in obj:yield from bindings(value)
 seen_bindings=set()
 for binding in bindings(origins):
  rid=binding['source_record_id'];sp=binding['source_span'];key=(rid,sp['start'],sp['end'],binding['quote'])
  if key in seen_bindings:continue
  seen_bindings.add(key)
  src=c['projection'][rid]['full_content']
  assert src[sp['start']:sp['end']]==binding['quote'];assert hashlib.sha256(src.encode()).hexdigest()==binding['source_sha256'];validation['evidence_spans_checked']+=1
  if 'evidence_id' in binding:assert binding['evidence_id'] in c['units'],binding['evidence_id']
  if rid in protected:validation['holdout_violations'].append(rid)
 for rid,fp in origins.get('source_fingerprints',{}).items():
  assert c['projection'][rid]['content_fingerprint']==fp['raw_utf8_sha256'];validation['source_fingerprints_checked']+=1

def stats(rs):
 count=lambda k:dict(sorted(Counter(r[k] for r in rs).items()))
 sources={rid for r in rs for rid in r['sources']};d=Counter(doc for r in rs for doc in {c['projection'][rid]['document_number'] for rid in r['sources']})
 history=p.g.dedup([{'candidate_id':r['id'],'question':r['question'],'proposed_answer':r['answer']} for r in rs],[])
 train=sum(bool(r['exposure']['train_sample_ids']) for r in rs);val=sum(bool(r['exposure']['validation_sample_ids']) for r in rs)
 return {'count':len(rs),'question_types':count('type'),'domains':count('domain'),'answer_strategy_labels':count('strategy'),'answer_families':count('family'),'risk_frozen_or_existing_proposal':count('risk'),'distinct_source_records':len(sources),'distinct_documents':len(d),'candidate_document_counts':dict(d),'source_document_counts':dict(Counter(c['projection'][rid]['document_number'] for rid in sources)),'source_components':len({r['group'] for r in rs}),'revision_count':sum(r['revision'] for r in rs),'extractive_ratio':{'numerator':sum(r['family']=='VERBATIM_EXTRACTIVE' for r in rs),'denominator':len(rs)},'strict_paraphrase_ratio':{'numerator':sum(r['family']=='FAITHFUL_PARAPHRASE' for r in rs),'denominator':len(rs)},'same_source_objective_pairs':sum(bool(set(a['sources'])&set(b['sources'])) for a,b in combinations(rs,2)),'lexical_redundancy':history,'historical_exposure':{'with_train_exposure':train,'with_validation_exposure':val,'with_both':sum(bool(r['exposure']['train_sample_ids']) and bool(r['exposure']['validation_sample_ids']) for r in rs),'with_either':sum(bool(r['exposure']['train_sample_ids'] or r['exposure']['validation_sample_ids']) for r in rs),'base_pretraining':'UNKNOWN','semantic_exposure':'UNKNOWN'},'practical_application_count':sum(r['type']=='PRACTICAL_APPLICATION' for r in rs)}
decision=read('docs/task73_remediation/v2/task630b_finalization/researcher_correction_decision.json')
assert decision['selected_payload_id']==corr['id'] and decision['selected_payload_sha256']==corr['sha']
assert decision['researcher_review_record']['decision']=='ACCEPT_AS_SCOPED'
finalrows=rows+[corr]
result={'status':'FINAL_ACCEPTED_RESEARCH_SCOPE_NOT_RELEASE','before_correction_contract':{'pilot':stats([r for r in rows if r['cohort']=='pilot']),'batch1':stats([r for r in rows if r['cohort']=='batch1']),'combined':stats(rows)},'final_accepted':{'pilot':stats([r for r in finalrows if r['cohort']=='pilot']),'batch1':stats([r for r in finalrows if r['cohort']=='batch1']),'combined':stats(finalrows)},'validation':validation,'normalization_notes':['Pilot domain/type/risk from frozen selected wrapper; revision payloads use a different schema. No metadata invented.','Four pilot AI_PROPOSED_TARGETED_SOURCE_RESTATEMENT answer bodies are literal normalized source substrings and counted extractive, not paraphrase.','Strategy families are reporting categories; source payloads unchanged. Structured/conditional/synthesis labels describe presentation, not independent semantic certification.','No embedding similarity used; exact QA and word-3 lexical candidates are not a semantic duplicate verdict.','Frozen payloads retain historical PENDING/AI metadata; current content decisions are authoritative only through the new bound external review records. No payload rewritten.']}
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description='Read-only accepted research payload analysis; never releases training data.')
 parser.add_argument('--reproduce',action='store_true');args=parser.parse_args()
 encoded=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 if args.reproduce:
  assert (Path(__file__).parent/'quality_analysis.json').read_bytes()==encoded,'QUALITY_ANALYSIS_MISMATCH'
 print(json.dumps({'actual_accepted':len(finalrows),'batch1_accepted':43,'validation':validation,'reproducibility':'PASS' if args.reproduce else 'NOT_REQUESTED'},ensure_ascii=False))
