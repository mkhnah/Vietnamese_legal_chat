"""Actual-source controls; expected failures declared separately from builder.

Historical legal fixtures never enter pilot generation. No model/service mocks,
no source mutations on disk, no signed approvals or training exports.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import unittest,copy,tempfile
from sft_candidate_v2 import *
from generate_sft_candidates_v2 import selection,generate,make_candidate
from validate_sft_candidates_v2 import validate_candidates,verify_manifest
from build_sft_pilot_v2 import dedup,build

class GeneratorTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.c=context();cls.inv,cls.prot,cls.plan=selection(cls.c);cls.rows,cls.deferred=generate(cls.c,cls.plan)
  cls.article=next(r for r in cls.rows if r['primary_question_type']=='ARTICLE_FULL');cls.point=next(r for r in cls.rows if r['primary_question_type']=='POINT_SPECIFIC');cls.clause=next(r for r in cls.rows if r['primary_question_type']=='CLAUSE_SPECIFIC')
 def codes(self,rows,c=None,prot=None):return {e['code'] for e in validate_candidates(rows,c or self.c,prot or self.prot)['errors']}
 def mutate(self,base,op):
  r=copy.deepcopy(base);op(r);r['candidate_id']=candidate_id(r);return r
 def test_actual_generated_candidates_positive(self):self.assertEqual(self.codes(self.rows),set())
 def test_full_article_positive_control(self):self.assertEqual(self.codes([self.article]),set())
 def test_clause_positive_control(self):self.assertEqual(self.codes([self.clause]),set())
 def test_point_parent_positive_control(self):self.assertTrue(self.point['contextual_evidence']);self.assertEqual(self.codes([self.point]),set())
 def test_multi_clause_positive_control(self):
  r=next(x for x in self.rows if x['primary_question_type']=='MULTI_CLAUSE');self.assertGreaterEqual(len(r['required_evidence']),2);self.assertEqual(self.codes([r]),set())
 def test_clarification_positive_control(self):
  r=next(x for x in self.rows if x['primary_question_type']=='CLARIFICATION');self.assertFalse(r['required_evidence']);self.assertTrue(r['optional_evidence']);self.assertEqual(self.codes([r]),set())
 def test_bounded_paraphrase_positive_control_review_only(self):
  # Hand-authored source-bound two-fact annotation; test-only, not an approved
  # generic paraphrase backend or part of production pilot.
  rid='DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101';c=dict(self.c);c['protection_base']=set();c['regression_protected_ids']=set();u=next(u for u in c['by_source'][rid] if u['evidence_type']=='CLAUSE' and u['clause_id'].endswith('CLAUSE-1'))
  r=make_candidate(c,rid,'CLAUSE_SPECIFIC',[u['evidence_id']]);r['answer_strategy']='SOURCE_BOUND_ANNOTATED_PARAPHRASE';r['proposed_answer']='Việc ứng lương do hai bên thỏa thuận và không tính lãi\n\nNguồn (snapshot): '+citation(c['projection'][rid],[u])+'.';r['candidate_id']=candidate_id(r)
  annotation={'status':'AI_SOURCE_CHECKED_REQUIRES_REVIEW','approved_gold':False,'source_quotes':['theo điều kiện do hai bên thỏa thuận','không bị tính lãi']}
  key=digest([r['proposed_answer'],r['source_fingerprints'],r['question_scope']]);rep=validate_candidates([r],c,{'protected_source_ids':[]},{key:annotation})
  self.assertFalse(rep['errors']);self.assertFalse(r['training_export_eligible']);self.assertEqual(r['screening_dimensions']['question_level_completeness'],'HUMAN_REVIEW_REQUIRED')
 def test_historical_41_101_450_unchanged_source_controls(self):
  c=dict(self.c);c['protection_base']=set();c['regression_protected_ids']=set()
  rids=['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41','DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101','DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450']
  for rid in rids:
   u=next(u for u in c['by_source'][rid] if u['evidence_type']=='ARTICLE');r=make_candidate(c,rid,'ARTICLE_FULL',[u['evidence_id']]);codes=self.codes([r],c,{'protected_source_ids':[]});self.assertTrue(not codes or codes=={'DEPENDENCY_SCOPE_UNRESOLVED'});self.assertEqual(c['bounded_assessor'].assess(c['sources'][rid]['full_content'],c['sources'][rid]['full_content'],rid)['semantic_assessment'],'SUPPORTED')
 def test_historical_sources_never_selected(self):self.assertFalse(set(self.plan['actual_source_union'])&self.c['regression_protected_ids'])
 def test_source_groups_join_shared_dependencies(self):
  ids=self.plan['primary_source_ids'][:3];rows=[{'source_record_ids':[ids[0]],'dependency_source_ids':[ids[2]],'contextual_evidence':[]},{'source_record_ids':[ids[1]],'dependency_source_ids':[ids[2]],'contextual_evidence':[]}]
  mapping,details=split_components(rows,self.c);self.assertEqual(mapping[ids[0]],mapping[ids[1]]);self.assertEqual(mapping[ids[0]],mapping[ids[2]])
 def test_source_limit_includes_all_lineage_sources(self):self.assertLessEqual(len(self.plan['actual_source_union']),25)
 def test_inventory_counts_reconcile(self):self.assertEqual(len(self.inv),len(self.c['sources']));self.assertEqual(len({r['source_record_id'] for r in self.inv}),len(self.inv))
 def test_minimum423_original414_preserved(self):self.assertTrue(self.c['protection_base']<=set(self.prot['protected_source_ids']));self.assertTrue(self.c['old_blocked']<=set(self.prot['protected_source_ids']))
 def test_selection_reproducible(self):self.assertEqual(selection(self.c),(self.inv,self.prot,self.plan))
 def test_generation_reproducible_bytes(self):self.assertEqual(encode(generate(self.c,self.plan)[0],True),encode(self.rows,True))
 def test_full_builder_reproducible_bytes(self):
  a,sa=build(self.c);b,sb=build(self.c);self.assertEqual(a,b);self.assertEqual(sa,sb)
 def test_read_only_build_does_not_change_preexisting(self):
  snap=read('/private/tmp/task629a_snapshot.json') if not (ROOT/DOCS/'pre_task_snapshot.json').exists() else read(DOCS+'/pre_task_snapshot.json')
  for p,h in snap.items():self.assertEqual(file_sha(p),h,p)
 def test_exact_duplicate_pair_removed(self):
  rows,excluded,report=dedup([copy.deepcopy(self.article),copy.deepcopy(self.article)]);self.assertEqual(len(rows),1);self.assertEqual(len(excluded),1)
 def test_same_source_different_scope_kept(self):
  a=self.point;b=next(r for r in self.rows if r['primary_question_type']=='ARTICLE_FULL' and r['source_record_ids']==a['source_record_ids']);rows,excluded,report=dedup([a,b]);self.assertEqual(len(rows),2);self.assertFalse(excluded)
 def test_near_duplicate_logged_not_auto_deleted(self):
  r=copy.deepcopy(self.article);r['question']+=' Xin giữ đủ nguồn.';r['candidate_id']=candidate_id(r);rows,excluded,rep=dedup([self.article,r]);self.assertEqual(len(rows),2);self.assertFalse(excluded);self.assertTrue(any(p['near_question_candidate'] for p in rep['pairs']))
 def test_fresh_writer_refuses_existing_artifact(self):
  with self.assertRaisesRegex(ValueError,'output_already_exists'):fresh(DOCS+'/sft_candidate_v2.py',b'not-written')
 def test_fresh_writer_refuses_old_namespace(self):
  with self.assertRaisesRegex(ValueError,'outside_task629a'):fresh('llm_finetuning_serving/data_processing/sft_train.jsonl',b'not-written')
 def test_missing_manifest_rejected(self):self.assertEqual(verify_manifest('/private/tmp/no_task629a_manifest_here.json'),['MISSING_OR_CORRUPTED_MANIFEST'])
 def test_corrupted_manifest_rejected(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'manifest.json';p.write_text('not json');self.assertEqual(verify_manifest(str(p)),['MISSING_OR_CORRUPTED_MANIFEST'])
 def test_manifest_hash_tampering_rejected(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'manifest.json';p.write_text(json.dumps({'input_sha256':{DOCS+'/sft_candidate_v2.py':'0'*64},'artifact_sha256':{},'implementation_sha256':{},'config':CONFIG,'git_head':'test-only'}));self.assertTrue(any('HASH_MISMATCH' in x for x in verify_manifest(str(p))))
 def test_pilot_over25_all_sources_counted(self):
  r=copy.deepcopy(self.article);ids=sorted(set(self.c['projection'])-set(self.prot['protected_source_ids']))[:26];r['source_record_ids']=ids;r['candidate_id']=candidate_id(r);self.assertIn('PILOT_SOURCE_UNION_LIMIT',self.codes([r]))
 def test_id_collision_rejected(self):
  r=copy.deepcopy(self.point);r['candidate_id']=self.article['candidate_id'];self.assertIn('DUPLICATE_CANDIDATE_ID',self.codes([self.article,r]))
 def test_nonexistent_source_rejected(self):
  r=self.mutate(self.article,lambda x:x.update(source_record_ids=['NO_SOURCE']));self.assertIn('SOURCE_NOT_APPROVED_OR_MISSING',self.codes([r]))
 def test_holdout_source_injection_rejected(self):
  r=self.mutate(self.article,lambda x:x['source_record_ids'].append(sorted(self.c['protection_base'])[0]));self.assertIn('HOLDOUT_SOURCE_OR_DEPENDENCY',self.codes([r]))
 def test_holdout_alias_injection_rejected(self):
  extra=set(self.prot['protected_source_ids'])-self.c['protection_base'];self.assertTrue(extra)
  r=self.mutate(self.article,lambda x:x['source_record_ids'].append(sorted(extra)[0]));self.assertIn('HOLDOUT_SOURCE_OR_DEPENDENCY',self.codes([r]))
 def test_alias_guard_recomputes_derivative_not_only_saved_set(self):
  minimal=self.c['protection_base']|self.c['regression_protected_ids'];guard=ProtectionIndex(self.c,minimal)
  extras=sorted(set(self.prot['protected_source_ids'])-minimal);rid=next(r for r in extras if guard.matches(self.c,r))
  unit=next(u for u in self.c['by_source'][rid] if u['evidence_type']=='ARTICLE');row=make_candidate(self.c,rid,'ARTICLE_FULL',[unit['evidence_id']])
  self.assertIn('HOLDOUT_ALIAS_OR_DERIVATIVE',self.codes([row],prot={'protected_source_ids':sorted(minimal)}))
 def test_multisource_blocked_dependency_rejected(self):
  r=self.mutate(self.article,lambda x:x['dependency_source_ids'].append(sorted(self.c['protection_base'])[0]));self.assertIn('HOLDOUT_SOURCE_OR_DEPENDENCY',self.codes([r]))
 def test_missing_required_dependency_rejected(self):
  r=self.mutate(self.article,lambda x:x['question_scope'].update(required_dependency_source_ids=[sorted(self.c['protection_base'])[0]]));self.assertIn('MISSING_REQUIRED_DEPENDENCY',self.codes([r]))
 def test_missing_parent_context_lineage_rejected(self):
  r=self.mutate(self.point,lambda x:x.update(contextual_source_lineage=[]));self.assertIn('MISSING_CONTEXT_LINEAGE',self.codes([r]))
 def test_false_technical_or_semantic_status_rejected(self):
  r=self.mutate(self.article,lambda x:x.update(structural_validation_status='SEMANTIC_GOLD_APPROVED'));self.assertIn('FALSE_TECHNICAL_STATUS',self.codes([r]))
 def test_practical_application_deferred_without_facts(self):self.assertTrue(any(x['primary_question_type']=='PRACTICAL_APPLICATION' and x['status']=='DEFER' for x in self.deferred))
 def test_missing_practical_facts_clarifies_not_concludes(self):
  r=next(r for r in self.rows if r['clarification_required']);self.assertFalse(r['question_scope']['legal_determination']);self.assertIn('Chưa đủ dữ kiện',r['proposed_answer'])
 def test_semantic_negatives_historical_actual_answers(self):
  c=dict(self.c);c['protection_base']=set();c['regression_protected_ids']=set();fs=read('data_pipeline/data/v2/gold/task628d2/independent_adversarial_fixtures.jsonl')
  names={'EDU_NEGATION','LAB_NO_RETURN','CIV_AND_OR','LAB_INVERT_MIN','LAB_MOVE_EXCEPTION','CIV_SUBJECT','LAB_2MONTH','LAB_WRONG_UNIT','EDU_ADDED_FALSE','EDU_MISSING_SPECIALISM','LAB_NO_EXCEPTION'}
  for f in fs:
   if f['fixture_id'] not in names:continue
   rid=f['source']['source_record_id'];u=next(u for u in c['by_source'][rid] if u['evidence_type']=='ARTICLE');r=make_candidate(c,rid,'ARTICLE_FULL',[u['evidence_id']]);r['proposed_answer']=f['answer']+'\n\nNguồn (snapshot): '+citation(c['projection'][rid],[u])+'.';r['candidate_id']=candidate_id(r)
   self.assertIn('ANSWER_NOT_FAITHFUL_SCOPED_EXTRACTION',self.codes([r],c,{'protected_source_ids':[]}));self.assertFalse(r['training_export_eligible'])

# Explicit mutation expectations; ID recalculated so a semantic/metadata check,
# not merely a stale ID hash, must detect each wrong payload.
MUTATIONS=[
 ('wrong_official_title','article',lambda r:r.update(official_document_titles=['Tên chương giả']),'FALSE_OFFICIAL_DOCUMENT_TITLES'),
 ('wrong_article','article',lambda r:r.update(article_numbers=[999]),'FALSE_ARTICLE_NUMBERS'),
 ('wrong_clause','clause',lambda r:r.update(clause_identifiers=['CLAUSE-999']),'CLAUSE_OR_POINT_IDENTITY'),
 ('wrong_point','point',lambda r:r.update(point_identifiers=['POINT-z']),'CLAUSE_OR_POINT_IDENTITY'),
 ('fingerprint','article',lambda r:r['source_fingerprints'][r['source_record_ids'][0]].update(raw_utf8_sha256='0'*64),'SOURCE_FINGERPRINT'),
 ('span','article',lambda r:r['required_evidence'][0]['source_span'].update(end=1),'EVIDENCE_SPAN_OR_HASH'),
 ('missing_parent','point',lambda r:r.update(contextual_evidence=[]),'PARENT_LEAD_IN_REQUIRED'),
 ('missing_lineage','article',lambda r:r.update(direct_source_lineage=[]),'MISSING_DIRECT_LINEAGE'),
 ('false_current_law','article',lambda r:r.update(current_law_certified=True),'SCHEMA'),
 ('fake_human_status','article',lambda r:r.update(review_status='HUMAN_REVIEWED'),'SCHEMA'),
 ('fake_expert_status','article',lambda r:r.update(review_status='EXPERT_APPROVED'),'SCHEMA'),
 ('fake_receipt','article',lambda r:r['reviewer_provenance'].update(approval_receipts=[{'fake':True}]),'FAKE_HUMAN_APPROVAL'),
 ('training_export','article',lambda r:r.update(training_export_eligible=True),'SCHEMA'),
 ('false_release','article',lambda r:r.update(release_eligible=True),'SCHEMA'),
 ('foreign_answer','article',lambda r:r.update(proposed_answer='Bên mua phải trả tiền cho bên bán.'),'ANSWER_NOT_FAITHFUL_SCOPED_EXTRACTION'),
 ('unsupported_conclusion','article',lambda r:r.update(proposed_answer=r['proposed_answer']+' Mọi trường hợp đều tự động được thưởng.'),'ANSWER_NOT_FAITHFUL_SCOPED_EXTRACTION'),
 ('missing_condition','article',lambda r:r.update(proposed_answer=r['proposed_answer'].replace('trường hợp','',1)),'ANSWER_NOT_FAITHFUL_SCOPED_EXTRACTION'),
 ('wrong_hierarchy','article',lambda r:r.update(hierarchy_paths=[['CHƯƠNG GIẢ']]),'SOURCE_SPANS_OR_HIERARCHY'),
 ('missing_facet','article',lambda r:r.update(required_content_facets=[]),'REQUIRED_FACET_COVERAGE'),
 ('wrong_answer_scope','article',lambda r:r['answer_scope'].update(kind='SCOPE_FAKE'),'ANSWER_SCOPE_MISMATCH'),
 ('missing_schema_field','article',lambda r:r.pop('optional_evidence'),'SCHEMA')]
def mutation_test(name,base,op,code):
 def test(self):
  r=self.mutate(getattr(self,base),op);self.assertIn(code,self.codes([r]),name)
 return test
for args in MUTATIONS:setattr(GeneratorTests,'test_negative_'+args[0],mutation_test(*args))
if __name__=='__main__':unittest.main()
