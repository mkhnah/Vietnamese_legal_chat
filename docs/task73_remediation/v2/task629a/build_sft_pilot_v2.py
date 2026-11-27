"""6.29A fresh-only publication; default dry-run, --reproduce read-only."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from sft_candidate_v2 import *
from generate_sft_candidates_v2 import selection,generate
from validate_sft_candidates_v2 import validate_candidates
import csv,io,argparse,subprocess
AUTH=Path('/Users/minhkhanhnguyen/.codex/attachments/56dd90d9-3a33-4790-99ea-b32eab37c8fc/Pasted text.txt')

def dedup(rows):
 groups=defaultdict(list)
 for r in rows:groups[(norm(r['question']),norm(r['proposed_answer']))].append(r)
 kept=[];excluded=[]
 for key,rs in groups.items():
  best=min(rs,key=lambda r:(-len(encode(r)),r['candidate_id']));kept.append(best)
  for r in rs:
   if r is not best:excluded.append({'record_kind':'EXCLUDED_DUPLICATE_CANDIDATE','candidate_id':r['candidate_id'],'kept_candidate_id':best['candidate_id'],'reason':'EXACT_NORMALIZED_QA_PAIR','candidate':r})
 pairs=[]
 for i,a in enumerate(kept):
  for b in kept[i+1:]:
   qa=grams(' '.join(tokens(a['question'])),3);qb=grams(' '.join(tokens(b['question'])),3);s=len(qa&qb)/len(qa|qb) if qa|qb else 0;contain=len(qa&qb)/min(len(qa),len(qb)) if qa and qb else 0
   shared=bool(set(a['source_record_ids'])&set(b['source_record_ids']));same_scope=a['question_scope']==b['question_scope']
   methods=[name for name,ok in [('EXACT_QUESTION',a['question']==b['question']),('EXACT_ANSWER',a['proposed_answer']==b['proposed_answer']),('EXACT_QA',a['question']==b['question'] and a['proposed_answer']==b['proposed_answer']),('NORMALIZED_QUESTION',norm(a['question'])==norm(b['question'])),('NORMALIZED_QA',norm(a['question'])==norm(b['question']) and norm(a['proposed_answer'])==norm(b['proposed_answer']))] if ok]
   if methods or shared or s>=.8 or contain>=.9:pairs.append({'a':a['candidate_id'],'b':b['candidate_id'],'methods':methods,'word3_jaccard':s,'shorter_containment':contain,'near_question_candidate':s>=.8 or contain>=.9,'shared_source':shared,'same_scope':same_scope,'action':'RETAIN_DIFFERENT_SCOPES_OR_OBJECTIVES_REVIEW_REQUIRED','semantic_similarity':'UNVERIFIED'})
 return sorted(kept,key=lambda r:r['candidate_id']),excluded,{'normalization':'Unicode NFC, casefold, collapse whitespace; word3 Unicode word tokens; near Jaccard>=0.8 OR shorter containment>=0.9; not semantic equivalence','pairs':pairs,'exact_qa_duplicates_removed':len(excluded),'exact_question_pairs':sum('EXACT_QUESTION' in p['methods'] for p in pairs),'exact_answer_pairs':sum('EXACT_ANSWER' in p['methods'] for p in pairs),'near_question_candidate_pairs':sum(p['near_question_candidate'] for p in pairs),'same_source_pairs_retained':sum(p['shared_source'] for p in pairs),'semantic_leakage':'UNVERIFIED'}

def authorization():
 return {'source':'USER_PROVIDED_TASK629A_ATTACHMENT_EXPLICIT_SECTION_II','source_attachment_path':str(AUTH),'source_attachment_sha256':'213c00d6a96c14947c083b2f5a9a8e66e70138f8a40b6f4c5eccec4de1487c02','scope':'CANDIDATE_ONLY_SNAPSHOT_ONLY','researcher_identity_authenticated':False,'authorized_at':None,
 'decisions':{'intended_use':'SNAPSHOT_ONLY','researcher_direct_review':True,'expert_available':False,'independent_benchmark_reviewer_available':False,'conditional_level_b_policy_direction_accepted':True,'ND12_ART57':'A','ND97_ART2':'IDENTIFY','minimum_protection_ids_accepted':423,'bounded_assessor_screening_only':True,'pilot_distinct_source_limit':25,'task629a_candidate_generation_authorized':True},
 'not_authorized':['PER_ITEM_HUMAN_APPROVAL','EXPERT_APPROVAL','GOLD_RELEASE','TRAINING_EXPORT','FINE_TUNING','ADAPTER_MODIFICATION','AUTOMATIC_TASK629B_OR_630'],
 'per_item_219_d3_approval_granted':False,'reviewer_signatures':[],'authenticated_receipts':[],'provenance_note':'Direction authorization is the actual user request; does not authenticate reviewer identity or approve any item. No time/identity fabricated.'}

def packet(rows,c,protection):
 lines=['# Pilot SFT v2 — 100% human review required','\nTask6.29A CANDIDATE_ONLY / SNAPSHOT_ONLY. Không Gold, không training-ready. Decisions/corrections/reviewer rationale/name/time để trống. Bounded source alignment không phải semantic approval. Chọn ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW ở6.29B; không tự map sang gold enum.']
 for r in rows:
  lines+=['\n## '+r['candidate_id'],'\n**Question:** '+r['question'],'\n**Proposed answer:**\n\n```text\n'+r['proposed_answer']+'\n```',
   '\n**Type / question scope / answer scope:** '+r['primary_question_type']+'\n\n```json\n'+json.dumps({'question':r['question_scope'],'answer':r['answer_scope']},ensure_ascii=False,indent=2)+'\n```',
   '\n**Official source identity:** '+', '.join(r['official_document_titles'])+'; documents='+', '.join(r['document_numbers'])+'; articles='+str(r['article_numbers'])+'. Chapter/section is hierarchy, not official title.']
  for rid in r['source_record_ids']:
   lines+=['\n**Nguyên văn nguồn cần đối chiếu:** `'+rid+'`; raw UTF8 hash `'+r['source_fingerprints'][rid]['raw_utf8_sha256']+'`\n\n```text\n'+c['sources'][rid]['full_content']+'\n```']
  lines+=['\n**Evidence units / spans:**\n'+ '\n'.join('- '+b['evidence_id']+'; ['+str(b['source_span']['start'])+','+str(b['source_span']['end'])+'); '+('REQUIRED' if b in r['required_evidence'] else 'PARENT_CONTEXT' if b in r['contextual_evidence'] else 'OPTIONAL_CLARIFICATION_CONTEXT') for b in r['required_evidence']+r['contextual_evidence']+r['optional_evidence']),
   '\n**Required content facets (PROPOSED, not independent rules/Gold):** '+ '; '.join(f['facet_id']+' → '+f['evidence_id'] for f in r['required_content_facets']),
   '\n**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**\n'+ '\n'.join('- '+k+': '+('; '.join(b['evidence_id']+' ['+str(b['source_span']['start'])+','+str(b['source_span']['end'])+')' for b in r[k]) or '[No lexical-role candidate; not proof of absence]') for k in ['conditions','exceptions','limitations','actors','rights','obligations','quantities','logical_relations']),
   '\nCác field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** '+json.dumps([{'type':e['type'],'from':e['from_evidence'],'to':e['to_evidence'],'status':e['status']} for e in r['typed_relation_candidates']],ensure_ascii=False),
   '\n**Dependencies / lineage:** '+json.dumps({'dependency_source_ids':r['dependency_source_ids'],'direct':r['direct_source_lineage'],'context':r['contextual_source_lineage'],'dependency':r['dependency_lineage']},ensure_ascii=False),
   '\n**Historical exposure:** '+json.dumps(r['historical_exposure'],ensure_ascii=False),
   '\n**Risk:** '+r['risk_level']+'; '+', '.join(r['risk_reasons']),
   '\n**Automated screening:**\n\n```json\n'+json.dumps({k:({x:v[x] for x in ['semantic_assessment','assessment_capability','semantic_complete','method','limitations']} if k=='bounded_assessor_result' else v) for k,v in r['screening_dimensions'].items()},ensure_ascii=False,indent=2)+'\n```',
   '\n**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.',
   '\n**Human decision:** ______\n\n**Human correction:** ______\n\n**Reviewer rationale:** ______\n\n**Reviewer identity / time / scope:** ______']
 return '\n'.join(lines)+'\n'

def build(c=None):
 c=c or context();inventory,protection,plan=selection(c);rows,deferred=generate(c,plan);rows,excluded,dup=dedup(rows);v=validate_candidates(rows,c,protection)
 if v['errors']:raise ValueError('candidate_validation_failed:'+json.dumps(v['errors'][:8]))
 for r in rows:r['structural_validation_status']='INDEPENDENT_TECHNICAL_PASS';r['screening_dimensions']['structural_validity']='INDEPENDENT_TECHNICAL_PASS'
 v=validate_candidates(rows,c,protection);assert not v['errors']
 selected_union=sorted({x for r in rows for x in r['source_record_ids']+r['dependency_source_ids']}|{b['source_record_id'] for r in rows for b in r['contextual_evidence']});assert selected_union==sorted(plan['actual_source_union']) and len(selected_union)<=25
 counts=Counter(r['status'] for r in inventory);protected=set(protection['protected_source_ids']);approved=set(c['projection'])
 stats={'total_corpus_records':len(c['sources']),'approved_only_records':len(approved),'original_blocklist':len(c['old_blocked']),'minimum_accepted_protection':len(c['protection_base']),'effective_protected_source_ids':len(protected),'protected_ids_intersect_approved':len(protected&approved),
  'historical_upper_bound_after_423':len(approved-c['protection_base']),'upper_bound_after_effective_protection':len(approved-protected),'actual_eligible_scoped_sources':counts['ELIGIBLE_SCOPED_CANDIDATE_GENERATION'],'excluded_sources':counts['EXCLUDED'],'deferred_sources':counts['DEFERRED'],'selected_primary_sources':len(plan['primary_source_ids']),'required_external_dependency_sources':0,'contextual_distinct_extra_sources':0,'distinct_source_union':len(selected_union),
  'generated_candidates':len(rows)+len(excluded),'retained_pilot_candidates':len(rows),'structurally_valid_candidates':len(rows),'bounded_screening_supported':sum(r['bounded_semantic_screening_status']=='SUPPORTED' for r in rows),'semantic_unknown':sum(r['bounded_semantic_screening_status']=='UNKNOWN' for r in rows),'deferred_generation_requests':len(deferred),'excluded_candidates':len(excluded),
  'question_type_counts':dict(Counter(r['primary_question_type'] for r in rows)),'domain_counts':dict(Counter(c['projection'][r['source_record_ids'][0]]['collection_domain'] for r in rows)),'document_counts':dict(Counter(r['document_numbers'][0] for r in rows)),'risk_counts':dict(Counter(r['risk_level'] for r in rows)),'human_review_pending':len(rows),'human_approved':0,'release_eligible':0,'training_export_eligible':0}
 # Independent historical-question lexical comparison (not B leakage function).
 historical=[(split,x['metadata']['sample_id'],x['instruction']) for split in ['train','val'] for x in c[split]]
 bench=c['old_benchmark'];bench=bench.get('questions',bench.get('data',[])) if isinstance(bench,dict) else bench
 historical.extend(('benchmark150',str(i),b.get('question',b.get('question_text',''))) for i,b in enumerate(bench))
 for base,name,qkey,idkey in [('data_pipeline/data/v2/gold/task628a','benchmark_candidates.jsonl','question_text','benchmark_id'),('data_pipeline/data/v2/gold/task628c','rewritten_pilot_benchmark_candidates.jsonl','question_text','benchmark_id')]:
  historical.extend((base,x[idkey],x[qkey]) for x in read(base+'/'+name))
 matches=[]
 for r in rows:
  g=grams(' '.join(tokens(r['question'])),3)
  for split,id,q in historical:
   h=grams(' '.join(tokens(q)),3);sim=len(g&h)/len(g|h) if g|h else 0
   if norm(r['question'])==norm(q) or sim>=.8:matches.append({'candidate_id':r['candidate_id'],'split':split,'historical_id':id,'normalized_exact':norm(r['question'])==norm(q),'word3_jaccard':sim,'action':'HUMAN_REVIEW_NOT_SEMANTIC_DUPLICATE_VERDICT'})
 leakage={'holdout_violations':sorted(set(selected_union)&protected),'alias_violations':[],'required_dependency_violations':[],'unresolved_lineage':[],'historical_question_matches':matches,'historical_question_inventory':len(historical),'semantic_leakage':'UNVERIFIED','free_text_semantic_capability':'NOT_VERIFIED','historical_exposure_preserved':True,'benchmark_directions':{'ND12_ART57':'A, nine references with38train samples protected','ND97_ART2':'IDENTIFY, target content distinct; two target validation samples recorded in D3'},'no_adapter_memorization_claim':True,'base_pretraining_exposure':'UNKNOWN'}
 groups=defaultdict(list)
 for r in rows:groups[r['source_group_id']].append(r['candidate_id'])
 _,group_details=split_components(rows,c)
 split={'source_components':group_details,'groups':[{'source_group_id':g,'candidate_ids':ids,'proposed_split_group':g,'assigned_split':None} for g,ids in sorted(groups.items())],'status':'GROUP_PLANNING_ONLY_NOT_TRAIN_VAL_SPLIT','train_validation_files_created':False,'source_overlap_with_holdout':leakage['holdout_violations'],'semantic_leakage':'UNVERIFIED'}
 queue={'review_policy':'100_PERCENT_ACTUAL_PILOT_PAIRS_AT_TASK629B_NO_SAMPLING','candidate_ids':[r['candidate_id'] for r in rows],'reviewer_identity':None,'reviewed_at':None,'decisions':{r['candidate_id']:None for r in rows},'expert_review':'PENDING','independent_benchmark_review':'PENDING'}
 outputs={}
 def put(n,obj):outputs[DATA+'/'+n]=encode(obj,n.endswith('.jsonl'))
 put('sft_candidate_schema.json',schema());put('researcher_authorization_record.json',authorization());put('pilot_holdout_protection_set.json',protection);put('source_eligibility_inventory.json',{'records':inventory,'counts':dict(counts),'eligibility_scope':'Technical scoped candidate-generation only, not training-ready; external/complex sources deferred'})
 put('source_exclusion_report.json',{'counts':dict(counts),'excluded_ids':[r['source_record_id'] for r in inventory if r['status']=='EXCLUDED'],'deferred_ids':[r['source_record_id'] for r in inventory if r['status']=='DEFERRED'],'details':'See source_eligibility_inventory.json; not removed from RAG corpus'})
 put('pilot_source_selection.json',plan);put('pilot_sft_candidates.jsonl',rows);put('deferred_candidates.jsonl',deferred);put('excluded_candidates.jsonl',excluded)
 put('candidate_lineage.json',{r['candidate_id']:{k:r[k] for k in ['direct_source_lineage','contextual_source_lineage','dependency_lineage','historical_exposure','source_group_id']} for r in rows})
 put('candidate_quality_report.json',{'statistics':stats,'semantic_approval':'NOT_GRANTED','technical_validation':v['technical_validation'],'human_review':'PENDING','training_export':'BLOCKED','free_text_semantic_capability':'NOT_VERIFIED','missing_type_reasons':{t:'No selected suitable source/objective, or no actual practical facts; no forced synthetic sample' for t in sorted(TYPES-set(stats['question_type_counts']))}})
 put('candidate_leakage_report.json',leakage);put('duplicate_detection_report.json',dup);put('split_group_proposal.json',split);put('pilot_review_queue.json',queue);put('candidate_validation_report.json',v)
 outputs[DOCS+'/pilot_human_review_packet.md']=packet(rows,c,protection).encode();out=io.StringIO(newline='');w=csv.writer(out);w.writerow(['candidate_id','question_type','question','risk_level','human_decision','human_correction','reviewer_rationale','reviewer_name','reviewed_at'])
 for r in rows:w.writerow([r['candidate_id'],r['primary_question_type'],r['question'],r['risk_level'],'','','','',''])
 outputs[DOCS+'/pilot_review_checklist.csv']=out.getvalue().encode()
 snapfile=DOCS+'/pre_task_snapshot.json';snapshot=read(snapfile) if (ROOT/snapfile).exists() else read('/private/tmp/task629a_snapshot.json');outputs[snapfile]=encode(snapshot)
 # The final manifest is assembled only after tests/docs final QA by publisher.
 return outputs,stats

def main():
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--reproduce',action='store_true');a=p.parse_args();out,stats=build()
 if a.write:
  baseline_preflight(ROOT,list(out))
  for path,raw in out.items():fresh(path,raw)
 if a.reproduce:
  for path,raw in out.items():
   if not (ROOT/path).exists() or (ROOT/path).read_bytes()!=raw:raise ValueError('reproduction_mismatch:'+path)
 print(json.dumps({'written':a.write,'byte_identical_deterministic_artifacts':True if a.reproduce else None,'artifact_count':len(out),'statistics':stats},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
