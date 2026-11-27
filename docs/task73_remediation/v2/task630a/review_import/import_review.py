"""Import supplied researcher content decisions. Not an authentication or release mechanism."""
import sys,json,hashlib,re,copy,os
from pathlib import Path
from datetime import datetime
from collections import Counter
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[5]
P='data_pipeline/data/v2/sft/task630a/pilot_closure/';PD='docs/task73_remediation/v2/task630a/pilot_closure/'
D='data_pipeline/data/v2/sft/task630a/review_import/';DOC='docs/task73_remediation/v2/task630a/review_import/'
SOURCE=Path('/Users/minhkhanhnguyen/Downloads/pilot28_content_review.json')
RAW_PIN='2b74415f1ae80c8ffffe91a0b7cb2d43185c3835815a6a4e2a9c0a57a16d0d88'
PARENT_PIN='8d13703136b83f7c8fe596360424b4598dc87252fb52fae867604a8a551b5a53'
LABELS=['ACCEPT_AS_SCOPED','NEEDS_CORRECTION','DEFER','EXCLUDE','NEEDS_EXPERT_REVIEW']
FIELDS=['actual_reviewer_identity','actual_review_timestamp','review_scope','decision','rationale','remaining_limitations']
def encode(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def lines(p):return [json.loads(l) for l in (ROOT/p).read_text().splitlines()]
def frozen():
 assert sha(P+'pilot_closure_manifest.json')==PARENT_PIN
 for k in ['input_sha256','artifact_sha256','implementation_sha256']:
  for p,h in read(P+'pilot_closure_manifest.json')[k].items():assert sha(p)==h,p
 for p,h in read(PD+'verification.json')['new_file_sha256'].items():assert sha(p)==h,p
 html=(ROOT/(PD+'pilot_review_workspace.html')).read_text()
 dataset=json.loads(re.search(r'<script id="dataset" type="application/json">(.*?)</script>',html,re.S).group(1))
 selected=lines(P+'final_selected_pilot_candidates.jsonl');assert len(selected)==28
 return selected,dataset

def validate_submission(sub,selected,data):
 errors=[];by={r['selected_candidate_id']:r for r in selected};seen=set()
 for k,v in [('schema_version',data['schema_version']),('inventory_digest',data['inventory_digest']),('snapshot_scope','SNAPSHOT_ONLY')]:
  if sub.get(k)!=v:errors.append({'field':k,'error':'INVENTORY_OR_SCHEMA_MISMATCH'})
 for k in ['authenticated_approval_verified','release_eligible','training_export_eligible']:
  if sub.get(k) is not False:errors.append({'field':k,'error':'UNSUPPORTED_APPROVAL_OR_RELEASE_FLAG'})
 records=sub.get('records',[])
 if not isinstance(records,list):return [{'field':'records','error':'NOT_ARRAY'}]
 if len(records)!=len(selected):errors.append({'field':'records','error':'RECORD_COUNT_MISMATCH'})
 for r in records:
  cid=r.get('selected_candidate_id');n=r.get('sample_number');s=by.get(cid)
  if cid in seen:errors.append({'candidate_id':cid,'error':'DUPLICATE_ID'})
  seen.add(cid)
  if not s:errors.append({'candidate_id':cid,'error':'UNKNOWN_ID'});continue
  if n!=s['sample_number']:errors.append({'candidate_id':cid,'error':'SAMPLE_NUMBER_MAPPING'})
  if r.get('reviewed_payload_sha256')!=s['selected_payload_sha256'] or digest(s['candidate_payload'])!=s['selected_payload_sha256']:errors.append({'candidate_id':cid,'error':'STALE_PAYLOAD'})
  for f in FIELDS:
   if not isinstance(r.get(f),str) or not r[f].strip():errors.append({'candidate_id':cid,'field':f,'error':'MISSING_CONTENT_REVIEW_FIELD'})
  try:
   t=datetime.fromisoformat(r.get('actual_review_timestamp','').replace('Z','+00:00'))
   if t.tzinfo is None:raise ValueError('timezone required')
  except (ValueError,TypeError):errors.append({'candidate_id':cid,'field':'actual_review_timestamp','error':'INVALID_TIMEZONE_TIMESTAMP'})
  if r.get('decision') not in LABELS or r.get('saved') is not True or r.get('review_record_status')!='DECLARED_CONTENT_REVIEW_UNAUTHENTICATED':errors.append({'candidate_id':cid,'error':'INCOMPLETE_DECISION'})
  checks=r.get('content_checklist',{})
  if set(checks)!=set(data['checks']) or any(v not in ['OK','ISSUE','NOT_APPLICABLE'] for v in checks.values()):errors.append({'candidate_id':cid,'error':'INCOMPLETE_CHECKLIST'})
  if r.get('decision')=='ACCEPT_AS_SCOPED' and 'ISSUE' in checks.values():errors.append({'candidate_id':cid,'error':'ACCEPT_WITH_UNRESOLVED_ISSUE'})
 for cid in sorted(set(by)-seen):errors.append({'candidate_id':cid,'error':'MISSING_RECORD'})
 return errors

def build():
 selected,data=frozen();raw=SOURCE.read_bytes();assert hashlib.sha256(raw).hexdigest()==RAW_PIN,'submitted file changed'
 sub=json.loads(raw);errors=validate_submission(sub,selected,data)
 if errors:raise ValueError(json.dumps(errors,ensure_ascii=False))
 counts=Counter(r['decision'] for r in sub['records']);by={r['selected_candidate_id']:r for r in selected};accepted=[];recorded=[];expert=[]
 for review in sub['records']:
  s=by[review['selected_candidate_id']]
  record={'selected_candidate_id':s['selected_candidate_id'],'sample_number':s['sample_number'],'reviewed_payload_sha256':s['selected_payload_sha256'],'researcher_content_review':review,'review_provenance':{'source_path':str(SOURCE),'source_sha256':RAW_PIN,'imported_without_rewriting':True,'assertion_of_direct_review':'CURRENT_USER_MESSAGE','identity_authentication':'NOT_PERFORMED'},'content_review_status':'RECORDED_FROM_RESEARCHER_UNAUTHENTICATED','authenticated_approval_status':'NOT_PROVIDED','release_eligible':False,'training_export_eligible':False,'reviewer_signatures':[],'authenticated_receipts':[]}
  recorded.append(record)
  if review['decision']=='ACCEPT_AS_SCOPED':accepted.append({'frozen_selected_candidate':s,'review_record':record,'accepted_for':'SNAPSHOT_ONLY_RESEARCH_CANDIDATE_SCOPE_NOT_RELEASE','release_eligible':False,'training_export_eligible':False})
  elif review['decision']=='NEEDS_EXPERT_REVIEW':expert.append({'frozen_selected_candidate':s,'review_record':record,'accepted':False,'expert_status':'PENDING','status':'QUARANTINED_FROM_ACCEPTED_PILOT','new_revision_approved':False})
 counts={k:counts[k] for k in LABELS};counts['PENDING']=0
 completion=counts['NEEDS_CORRECTION']==0 and not errors
 report={'import_status':'PASS','original_submission_sha256':RAW_PIN,'source_file_unchanged':True,'inventory_digest':data['inventory_digest'],'reviewed':len(recorded),'expected':len(selected),'decision_counts':counts,'accepted_count':len(accepted),'expert_queue_count':len(expert),'validation_errors':errors,'completion_contract':'SATISFIED_FOR_ACCEPTED_SCOPE; all28 decisions recorded, expert disposition excluded from27accepted. No unresolved correction or pending decision. Expert case remains pending outside accepted scope.','stage_I':'COMPLETE_FOR_27_ACCEPTED_RESEARCH_CANDIDATES','stage_II_checkpoint_satisfied':completion,'stage_II_authorization':'CURRENT_USER_MESSAGE explicit conditional authorization; workspace stage2_execution_authorized=false is not a grant or revocation of that separate user instruction.','actual_review_is_not_authenticated_approval':True,'authenticated_approval':'NOT_PROVIDED','expert_review':'PENDING_FOR_SAMPLE19','independent_benchmark_review':'PENDING','gold_data_ready':False,'training_export':'BLOCKED','no_decision_modified':True,'researcher_identity_values':sorted({r['actual_reviewer_identity'] for r in sub['records']})}
 jl=lambda rs:''.join(json.dumps(r,ensure_ascii=False,sort_keys=True)+'\n' for r in rs).encode()
 out={D+'researcher_review_submission.json':raw,D+'imported_review_records.jsonl':jl(recorded),D+'accepted_pilot_candidates.jsonl':jl(accepted),D+'expert_review_queue.jsonl':jl(expert),D+'review_import_report.json':encode(report)}
 out[DOC+'review_import_report.md']=('''# Import researcher content review — actual results

28/28 records match frozen IDs, payload digests and inventory digest; identity/timezone/scope/rationale/limitations/checklist present. Submission preserved byte-for-byte; SHA256 `'''+RAW_PIN+'''`.

27 ACCEPT_AS_SCOPED,1 NEEDS_EXPERT_REVIEW (sample19),0 NEEDS_CORRECTION/DEFER/EXCLUDE/PENDING. Expert record19 retains exact decision/rationale/limitations and is quarantined outside accepted27. No revision autoapproved. The rationale mentions an accepted narrower clarification scope, but the explicit NEEDS_EXPERT_REVIEW label controls selection; it is not changed to ACCEPT.

All28 actual decisions processed, no unresolved corrections or missing decisions. Accepted scope frozen at27; sample19 remains pending expert outside that scope, not a missing review decision. This satisfies the checkpoint for controlled candidate-only expansion under the current user's explicit authorization; it does not resolve expert review or open release/training. Workspace envelope `stage2_execution_authorized=false` never grants execution; separate latest user instruction supplies conditional authorization now met.

Researcher content review is recorded as supplied; typed identity and timestamps do not authenticate identity/signature. No HUMAN_REVIEWED gold-state assignment, authenticated receipt, expert approval or training release created. Expert and independent benchmark status remain pending; current-law validity/semantic leakage unverified. Frozen source candidate payloads and all original/revision lineage retained. No original review text normalized or completed by AI.
''').encode()
 out[DOC+'START_HERE.md']=('''# Review import — accepted27, expert queue1

[Import report](review_import_report.md). Original JSON preserved in data namespace; imported decisions link frozen selected IDs/digests. Sample19 stays NEEDS_EXPERT_REVIEW and is not accepted. All other27 accepted solely for snapshot research candidate scope, not Gold/training release.

Current user has authorized continuing StageII after this checkpoint; no new confirmation needed. See batch1 review packet when produced. Gate stays BLOCKED.

Read-only reproduce: `python3 -B docs/task73_remediation/v2/task630a/review_import/import_review.py --reproduce`
''').encode()
 return out,report

def safe_write(path,data):
 allowed=[D,DOC,'data_pipeline/data/v2/sft/task630a/batch1/','docs/task73_remediation/v2/task630a/batch1/']
 p=ROOT/path;assert any(path.startswith(x) and p.resolve().is_relative_to((ROOT/x).resolve()) for x in allowed)
 for parent in p.parents:
  if parent==ROOT:break
  assert not parent.is_symlink()
 fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o644)
 with os.fdopen(fd,'wb') as h:h.write(data)
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--reproduce',action='store_true');a=p.parse_args();out,r=build()
 if a.write:
  for f,h in read(DOC+'pre_task_snapshot.json')['snapshot'].items():assert sha(f)==h,f
  assert all(not (ROOT/f).exists() for f in out)
  for f,v in out.items():safe_write(f,v)
 if a.reproduce:
  for f,v in out.items():assert (ROOT/f).read_bytes()==v,f
 print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
