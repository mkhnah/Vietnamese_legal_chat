"""Independent candidate validator; never calls generator/build for validation.

Technical extractive scope fidelity is not semantic approval. All rows remain
human-review required even when this validator reports no technical errors.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sft_candidate_v2 import *

def expected_contexts(c,us):
 """Compute parent prefixes directly from frozen evidence hierarchy."""
 if any(u['evidence_type']=='ARTICLE' for u in us):return []
 out=[]
 for rid in sorted({u['source_record_id'] for u in us}):
  article=next(u for u in c['by_source'][rid] if u['evidence_type']=='ARTICLE');children=[x for x in c['by_source'][rid] if x['parent_evidence_id']==article['evidence_id'] and x['evidence_type'] in {'POINT','CLAUSE'}]
  text=c['sources'][rid]['full_content'];end=min([x['evidence_span']['start'] for x in children] or [len(text)]);quote=text[:end].rstrip()
  if quote:out.append((article['evidence_id'],0,len(quote),quote))
 for u in us:
  if u['evidence_type']!='POINT':continue
  parent=c['units'][u['parent_evidence_id']]
  if parent['evidence_type']=='ARTICLE':continue
  siblings=[x for x in c['by_source'][u['source_record_id']] if x['parent_evidence_id']==parent['evidence_id'] and x['evidence_type']=='POINT'];start=parent['evidence_span']['start'];end=min(x['evidence_span']['start'] for x in siblings)
  quote=c['sources'][u['source_record_id']]['full_content'][start:end].rstrip()
  if quote:out.append((parent['evidence_id'],start,start+len(quote),quote))
 return list(dict.fromkeys(out))

def validate_candidates(rows,c,protection,paraphrase_registry=None):
 protected=set(protection['protected_source_ids']);errors=[];seen=set();all_sources=set()
 try:group_mapping,_=split_components(rows,c)
 except (KeyError,TypeError):group_mapping={}
 registry=paraphrase_registry or c.get('paraphrase_registry',{})
 def need(ok,code,id):
  if not ok:errors.append({'candidate_id':id,'code':code})
 need((c['protection_base']|c.get('regression_protected_ids',set()))<=protected,'MISSING_MINIMUM_PROTECTION','DATASET')
 cache=c.setdefault('_protection_index_cache',{});cache_key=digest(sorted(protected));alias_guard=cache.setdefault(cache_key,None)
 if alias_guard is None:alias_guard=cache[cache_key]=ProtectionIndex(c,protected)
 for row in rows:
  id=row.get('candidate_id','MISSING') if isinstance(row,dict) else 'MALFORMED'
  se=schema_errors(row,schema())
  if se:errors.extend({'candidate_id':id,'code':'SCHEMA','detail':e} for e in se);continue
  need(id not in seen,'DUPLICATE_CANDIDATE_ID',id);seen.add(id);need(id==candidate_id(row),'DETERMINISTIC_ID_MISMATCH',id)
  need(row['generator_version']==VERSION and row['generation_config_digest']==digest(CONFIG),'CONFIG_OR_VERSION',id)
  ids=set(row['source_record_ids'])|set(row['dependency_source_ids'])|{b.get('source_record_id') for b in row['contextual_evidence']};all_sources.update(ids)
  if not ids or not all(isinstance(r,str) and r in c['projection'] for r in ids):need(False,'SOURCE_NOT_APPROVED_OR_MISSING',id);continue
  need(not ids&protected,'HOLDOUT_SOURCE_OR_DEPENDENCY',id)
  for rid in sorted(ids):need(not alias_guard.matches(c,rid),'HOLDOUT_ALIAS_OR_DERIVATIVE',id)
  need(set(b.get('source_record_id') for b in row['direct_source_lineage'])==set(row['source_record_ids']),'MISSING_DIRECT_LINEAGE',id)
  need(set(b.get('source_record_id') for b in row['dependency_lineage'])==set(row['dependency_source_ids']),'MISSING_DEPENDENCY_LINEAGE',id)
  # v1 and raw evidence hashes are different domains. Only raw/projection SHA
  # values are valid in this candidate source binding contract.
  projections=[c['projection'][rid] for rid in row['source_record_ids']]
  for key,wanted in [('official_document_titles',[p['official_title'] for p in projections]),('document_numbers',[p['document_number'] for p in projections]),('article_numbers',[p['article_number'] for p in projections])]:need(row[key]==wanted,'FALSE_'+key.upper(),id)
  need(set(row['source_fingerprints'])==ids,'MISSING_SOURCE_FINGERPRINT',id)
  for rid in ids:
   p=c['projection'][rid];need(row['source_fingerprints'].get(rid)=={'raw_utf8_sha256':p['content_fingerprint'],'projection_record_sha256':p['source_record_fingerprint']},'SOURCE_FINGERPRINT',id)
  for b in row['direct_source_lineage']:
   p=c['projection'].get(b.get('source_record_id'),{});need(b.get('raw_utf8_sha256')==p.get('content_fingerprint') and b.get('projection_record_sha256')==p.get('source_record_fingerprint') and b.get('source_location')==p.get('source_location'),'LINEAGE_BINDING',id)
  required=row['required_evidence'];contexts=row['contextual_evidence'];optional=row['optional_evidence'];bindings=required+contexts+optional
  valid=[]
  for b in bindings:
   try:
    u=c['units'][b['evidence_id']];s=c['sources'][b['source_record_id']]['full_content'];sp=b['source_span']
    ok=u['source_record_id']==b['source_record_id'] and b['source_sha256']==rawsha(s) and type(sp['start']) is int and type(sp['end']) is int and 0<=sp['start']<sp['end']<=len(s) and s[sp['start']:sp['end']]==b['quote'] and sp['unit']=='unicode_codepoint' and sp['end_exclusive'] is True
    need(ok,'EVIDENCE_SPAN_OR_HASH',id);need(b['hierarchy_path']==u['hierarchy_path'] and b['clause_id']==u['clause_id'] and b['point_id']==u['point_id'],'EVIDENCE_HIERARCHY',id)
    if b in required+optional:need(b['source_span']==u['evidence_span'] and b['quote']==u['evidence_text'],'PARTIAL_UNIT_REPLACEMENT',id)
    if b in required:valid.append(u)
   except (KeyError,TypeError):need(False,'MISSING_EVIDENCE_REFERENCE',id)
  kind=row['primary_question_type'];scope=row['question_scope'];answer_scope=row['answer_scope']
  need(scope==answer_scope,'ANSWER_SCOPE_MISMATCH',id)
  need(scope.get('kind')==kind and set(scope.get('source_record_ids',[]))==set(row['source_record_ids']),'QUESTION_SCOPE_IDENTITY',id)
  need(row['dependency_source_ids']==scope.get('required_dependency_source_ids',[]),'MISSING_REQUIRED_DEPENDENCY',id)
  need(row['contextual_source_lineage']==[{'source_record_id':b['source_record_id'],'evidence_id':b['evidence_id'],'source_span':b['source_span']} for b in contexts],'MISSING_CONTEXT_LINEAGE',id)
  expected_units=[c['units'][uid] for uid in row['evidence_unit_ids'] if uid in c['units']]
  need(len(expected_units)==len(row['evidence_unit_ids']) and bool(expected_units),'UNIT_ID_RESOLUTION',id)
  need(row['source_spans']==[u['evidence_span'] for u in expected_units] and row['hierarchy_paths']==[u['hierarchy_path'] for u in expected_units],'SOURCE_SPANS_OR_HIERARCHY',id)
  need(row['clause_identifiers']==[u['clause_id'] for u in expected_units if u['clause_id']] and row['point_identifiers']==[u['point_id'] for u in expected_units if u['point_id']],'CLAUSE_OR_POINT_IDENTITY',id)
  need(scope.get('clause_ids')==row['clause_identifiers'] and scope.get('point_ids')==row['point_identifiers'],'SCOPE_CLAUSE_POINT',id)
  if kind!='CLARIFICATION':
   scoped_text='\n'.join(b['quote'].split('\n',1)[-1] if b['quote'].startswith('Điều ') and '\n' in b['quote'] else '' if b['quote'].startswith('Điều ') else b['quote'] for b in contexts+required)
   need(not EXTERNAL.search(scoped_text),'DEPENDENCY_SCOPE_UNRESOLVED',id)
   need([b['evidence_id'] for b in required]==row['evidence_unit_ids']==scope.get('evidence_ids'),'REQUIRED_EVIDENCE_COVERAGE',id)
   need(bool(required) and not row['clarification_required'],'EMPTY_FACTUAL_EVIDENCE',id)
   kinds=[u['evidence_type'] for u in valid]
   if kind in {'ARTICLE_FULL','CONDITIONS','EXCEPTIONS','RIGHTS_AND_OBLIGATIONS'}:need(kinds==['ARTICLE'],'WHOLE_ARTICLE_SCOPE',id)
   if kind=='CLAUSE_SPECIFIC':need(kinds==['CLAUSE'],'CLAUSE_SCOPE',id)
   if kind=='POINT_SPECIFIC':need(kinds==['POINT'],'POINT_SCOPE',id)
   if kind=='MULTI_CLAUSE':need(len(valid)>=2 and all(k=='CLAUSE' for k in kinds) and len({u['source_record_id'] for u in valid})==1,'MULTI_CLAUSE_SCOPE',id)
   need({(b['evidence_id'],b['source_span']['start'],b['source_span']['end'],b['quote']) for b in contexts}==set(expected_contexts(c,valid)),'PARENT_LEAD_IN_REQUIRED',id)
   if valid:
    # A source-bound extractive answer is checked as the whole input. This is
    # not keyword-based semantic entailment of arbitrary free-text additions.
    loc=citation(projections[0],valid);expected='\n\n'.join(b['quote'] for b in contexts+required)+'\n\nNguồn (snapshot): '+loc+'.'
    if row['answer_strategy']=='FAITHFUL_SOURCE_EXTRACTION':need(row['proposed_answer']==expected,'ANSWER_NOT_FAITHFUL_SCOPED_EXTRACTION',id)
    elif row['answer_strategy']=='SOURCE_BOUND_ANNOTATED_PARAPHRASE':
     need(loc in row['proposed_answer'],'MISSING_ANSWER_CITATION',id)
     key=digest([row['proposed_answer'],row['source_fingerprints'],scope]);annotation=registry.get(key)
     need(bool(annotation) and annotation.get('approved_gold') is False and annotation.get('status')=='AI_SOURCE_CHECKED_REQUIRES_REVIEW' and bool(annotation.get('source_quotes')) and all(q in c['sources'][row['source_record_ids'][0]]['full_content'] for q in annotation.get('source_quotes',[])),'PARAPHRASE_NOT_SOURCE_ANNOTATED',id)
    else:need(False,'UNSUPPORTED_ANSWER_STRATEGY',id)
    need(loc in row['question'],'QUESTION_CITATION_SCOPE',id)
  else:
   need(not required and bool(optional) and row['clarification_required'] and scope.get('information_gaps') and scope.get('legal_determination') is False,'CLARIFICATION_MISSING_FACTS_CONTRACT',id)
   expected='Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.'
   need(row['proposed_answer']==expected,'CLARIFICATION_HAS_UNREVIEWED_LEGAL_CONCLUSION',id)
  # Semantic annotation fields are source-bound proposals, never enum-approved
  # conclusions. Validate their bindings independently of label membership.
  for name in ['required_content_facets','conditions','exceptions','limitations','actors','rights','obligations','quantities','logical_relations']:
   for f in row[name]:
    sp=f.get('source_span',{});text=c['sources'].get(f.get('source_record_id'),{}).get('full_content','')
    need(type(sp.get('start')) is int and type(sp.get('end')) is int and text[sp['start']:sp['end']]==f.get('quote') and f.get('source_sha256')==rawsha(text),'SEMANTIC_PROPOSAL_BINDING',id)
  need({f['evidence_id'] for f in row['required_content_facets']}=={b['evidence_id'] for b in required},'REQUIRED_FACET_COVERAGE',id)
  need(row['review_status']=='AI_PROPOSED_REVIEW_REQUIRED' and row['review_required'] and not row['release_eligible'] and not row['training_export_eligible'] and not row['current_law_certified'],'UNAUTHORIZED_RELEASE_OR_REVIEW',id)
  rp=row['reviewer_provenance'];need(rp=={'human_decision':None,'human_correction':None,'reviewer_name':None,'reviewed_at':None,'reviewer_rationale':None,'approval_receipts':[]},'FAKE_HUMAN_APPROVAL',id)
  if kind!='CLARIFICATION' and valid:
   bounded=c['bounded_assessor'].assess('\n\n'.join(b['quote'] for b in contexts+required),c['sources'][row['source_record_ids'][0]]['full_content'],row['source_record_ids'][0])
   need(row['bounded_semantic_screening_status']==bounded['semantic_assessment'],'BOUNDED_SCREENING_PAYLOAD',id)
  need(row['structural_validation_status'] in {'PENDING_INDEPENDENT_VALIDATION','INDEPENDENT_TECHNICAL_PASS'},'FALSE_TECHNICAL_STATUS',id)
  expected_rel=[{'type':'CONTEXT_REQUIRED','from_evidence':b['evidence_id'],'to_evidence':valid[0]['evidence_id'],'source':b,'status':'PROPOSED'} for b in contexts] if valid else []
  need(row['typed_relation_candidates']==expected_rel,'CONTEXT_RELATION_BINDING',id)
  needs_high=kind in {'POINT_SPECIFIC','MULTI_CLAUSE','CONDITIONS','EXCEPTIONS','PRACTICAL_APPLICATION'} or any(features(c,r)['conditions'] or features(c,r)['exceptions'] or features(c,r)['numeric'] for r in ids) or (kind=='ARTICLE_FULL' and any(features(c,r)['clauses']>1 for r in ids)) or bool(row['dependency_source_ids'])
  need(row['risk_level']=='HIGH' if needs_high else row['risk_level'] in {'HIGH','LOW'},'UNDERSTATED_RISK',id)
  need(row['source_group_id']==group_mapping.get(row['source_record_ids'][0],source_group(ids)) and row['proposed_split_group']==row['source_group_id'],'SOURCE_GROUP_SPLIT',id)
  need(row['screening_dimensions'].get('human_review_status')=='PENDING' and row['screening_dimensions'].get('question_level_completeness')=='HUMAN_REVIEW_REQUIRED','SEMANTIC_APPROVAL_OVERCLAIM',id)
 need(len(all_sources)<=25,'PILOT_SOURCE_UNION_LIMIT','DATASET')
 return {'technical_validation':'PASS' if not errors else 'FAIL','schema_validation':'FAIL' if any(e['code']=='SCHEMA' for e in errors) else 'PASS','errors':errors,'candidate_count':len(rows),'distinct_source_union':sorted(all_sources),'distinct_source_count':len(all_sources),'semantic_approval':'NOT_GRANTED','human_review':'PENDING','training_export':'BLOCKED'}

def verify_manifest(path):
 try:
  m=read(path);need=['input_sha256','artifact_sha256','implementation_sha256','config','git_head']
  if any(k not in m for k in need):return ['MALFORMED_MANIFEST']
  errors=[]
  for key in ['input_sha256','artifact_sha256','implementation_sha256']:
   for p,h in m[key].items():
    if file_sha(p)!=h:errors.append('HASH_MISMATCH:'+p)
  return errors
 except (OSError,ValueError,KeyError,TypeError):return ['MISSING_OR_CORRUPTED_MANIFEST']

def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--manifest',default=DATA+'/task629a_manifest.json');a=p.parse_args();errors=verify_manifest(a.manifest)
 if errors:print(json.dumps({'technical_validation':'FAIL','errors':errors}));return 1
 c=context();protection=read(DATA+'/pilot_holdout_protection_set.json');rows=read(DATA+'/pilot_sft_candidates.jsonl');report=validate_candidates(rows,c,protection)
 print(json.dumps(report,ensure_ascii=False,indent=2));return int(bool(report['errors']))
if __name__=='__main__':raise SystemExit(main())
