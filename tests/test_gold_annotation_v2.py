"""Negative data tests use copies; signer tests use temporary simulated identities only."""
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from data_pipeline.schemas import gold_annotation_v2 as contract
from data_pipeline.utils import build_gold_candidates_v2 as builder
from data_pipeline.utils import validate_gold_annotations_v2 as validator
from data_pipeline.utils import gold_review_workflow_v2 as workflow
from data_pipeline.utils import gold_benchmark_v2 as benchmark
from data_pipeline.utils import review_legal_claims_v2 as claims_engine


class CandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        context=contract.load_context()
        # Reduce only comparison inventories in memory; source/evidence bindings stay real.
        context['train']=context['train'][:8];context['val']=context['val'][:5];context['old_benchmark']=context['old_benchmark'][:6]
        cls.context=context;cls.original=builder.build_bundle(context)

    def setUp(self):self.bundle=deepcopy(self.original)
    def assessment(self):return validator.assess_bundle(self.context,self.bundle)
    def check(self):return validator.validate_bundle(self.context,self.bundle)
    def prop(self,kind):return next(p for p in self.bundle['proposition_candidates.jsonl'] if p['proposition_type']==kind)
    def resign(self):self.bundle['annotation_manifest.json']['artifact_sha256']=contract.digest_artifacts({k:v for k,v in self.bundle.items() if k!='annotation_manifest.json'})

    def test_valid_independent_packet(self):self.assertTrue(self.check()['success'])
    def test_schema_required_fields(self):
        a=self.bundle['annotation_candidates.jsonl'][0]
        for key in contract.ANNOTATION_SCHEMA['required']:
            changed=deepcopy(a);del changed[key]
            self.assertTrue(contract.schema_errors(changed,contract.ANNOTATION_SCHEMA),key)
    def test_schema_rejects_boolean_as_offset(self):
        p=self.prop('CONDITION');p['source_span']['start']=True
        self.assertTrue(contract.schema_errors(p,contract.PROPOSITION_SCHEMA))
    def test_schema_rejects_unknown_fields(self):
        a=self.bundle['annotation_candidates.jsonl'][0];a['fake_expert_approval']=True
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_no_ai_proposal_promoted(self):
        self.assertTrue(all(a['review_status'] not in contract.APPROVED for a in self.bundle['annotation_candidates.jsonl']))
        self.assertTrue(all(p['review_status']=='AI_PROPOSED' for p in self.bundle['proposition_candidates.jsonl']))
    def test_source_check_is_not_human_approval(self):
        a=self.bundle['annotation_candidates.jsonl'][0]
        checked=workflow.source_check_proposal(a,[])
        self.assertEqual(checked['review_status'],'SOURCE_CHECKED');self.assertFalse(self.assessment()['quality_gate']['gold_data_ready'])
    def test_audit601_fine_grained_goals(self):
        a=next(a for a in self.bundle['annotation_candidates.jsonl'] if a['question_id']=='AUDIT6-01')
        self.assertEqual(len(a['required_propositions']),11)
        quotes=[p['text'] for p in self.bundle['proposition_candidates.jsonl'] if p['annotation_id']==a['annotation_id']]
        self.assertIn('học tập suốt đời',quotes);self.assertIn('góp phần xây dựng xã hội học tập.',quotes)
    def test_audit610_condition_exception_repayment_dependencies(self):
        a=next(a for a in self.bundle['annotation_candidates.jsonl'] if a['question_id']=='AUDIT6-10')
        owned=[p for p in self.bundle['proposition_candidates.jsonl'] if p['annotation_id']==a['annotation_id']]
        self.assertEqual(len(owned),12);self.assertTrue(any('hoàn trả' in p['text'] for p in owned))
        self.assertTrue(any(p['proposition_type']=='EXCEPTION' for p in owned));self.assertTrue(a['dependency_relations'])
    def test_audit615_all_three_clauses_required(self):
        a=next(a for a in self.bundle['annotation_candidates.jsonl'] if a['question_id']=='AUDIT6-15')
        self.assertEqual(len(a['required_evidence_ids']),3);self.assertEqual(len(a['required_propositions']),9)
    def test_missing_proposition_detected(self):
        self.bundle['proposition_candidates.jsonl'].pop();self.assertFalse(self.assessment()['integrity_pass'])
    def test_changed_condition_detected(self):
        self.prop('CONDITION')['text']+=' altered';self.assertFalse(self.assessment()['integrity_pass'])
    def test_changed_exception_detected(self):
        self.prop('EXCEPTION')['exception']['text']='invented';self.assertFalse(self.assessment()['integrity_pass'])
    def test_wrong_amount_detected(self):
        self.prop('AMOUNT')['text']='999 đồng';self.assertFalse(self.assessment()['integrity_pass'])
    def test_wrong_deadline_detected(self):
        self.prop('DEADLINE')['text']='từ 01 ngày trở lên';self.assertFalse(self.assessment()['integrity_pass'])
    def test_changed_subject_detected(self):
        p=next(p for p in self.bundle['proposition_candidates.jsonl'] if p['subject'])
        p['subject']['text']='Một chủ thể khác';self.assertFalse(self.assessment()['integrity_pass'])
    def test_correct_citation_does_not_approve_wrong_conclusion(self):
        c=next(c for c in self.bundle['conclusion_review_candidates.jsonl'] if 'WRONG-CONCLUSION' in c['case_id'])
        self.assertEqual(c['classification'],'UNKNOWN');c['classification']='PASS';c['semantic_coverage']=1
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_unapproved_paraphrase_stays_unknown(self):
        c=next(c for c in self.bundle['conclusion_review_candidates.jsonl'] if 'PARAPHRASE' in c['case_id'])
        self.assertEqual(c['classification'],'UNKNOWN');self.assertIsNone(c['semantic_coverage'])
    def test_fake_reviewer_name_not_approval(self):
        a=self.bundle['annotation_candidates.jsonl'][0];a['review_status']='HUMAN_REVIEWED'
        a['reviewer_provenance']['reviewer_name']='pretend expert';self.assertFalse(self.assessment()['integrity_pass'])
    def test_expert_status_without_receipt_rejected(self):
        self.bundle['annotation_candidates.jsonl'][0]['review_status']='EXPERT_APPROVED'
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_annotation_conflict_requires_adjudication(self):
        a=deepcopy(self.bundle['annotation_candidates.jsonl'][0]);a['annotation_id']+='-alternate';a['required_propositions']=[]
        conflicts=workflow.disagreements([self.bundle['annotation_candidates.jsonl'][0],a])
        self.assertEqual(conflicts[0]['status'],'NEEDS_REVIEW')
    def test_source_fingerprint_mismatch(self):
        a=self.bundle['annotation_candidates.jsonl'][0];a['source_fingerprints'][a['source_record_ids'][0]]='0'*64
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_span_mismatch(self):
        self.prop('CONDITION')['source_span']['end']-=1;self.assertFalse(self.assessment()['integrity_pass'])
    def test_missing_parent_evidence(self):
        self.prop('CONDITION')['evidence_id']='MISSING';self.assertFalse(self.assessment()['integrity_pass'])
    def test_proposition_provenance_is_checked(self):
        self.prop('CONDITION')['provenance']['evidence_source_location']['line']+=1;self.assertFalse(self.assessment()['integrity_pass'])
    def test_no_supported_claim_without_approved_scope(self):
        self.bundle['claim_review_candidates.jsonl'][0]['classification']='SUPPORTED';self.assertFalse(self.assessment()['integrity_pass'])
    def test_no_contradicted_claim_without_approved_scope(self):
        self.bundle['claim_review_candidates.jsonl'][0]['classification']='CONTRADICTED';self.assertFalse(self.assessment()['integrity_pass'])
    def test_fake_receipt_cannot_hide_in_unknown_claim(self):
        c=self.bundle['claim_review_candidates.jsonl'][0]
        c['provenance']['approval_receipts']=[{'reviewer_id':'FAKE','decision':'SUPPORTED'}]
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_no_ai_candidates_in_training_export(self):
        with self.assertRaisesRegex(ValueError,'TRAINING_EXPORT_BLOCKED'):validator.require_training_export(self.context,self.bundle)
    def test_fake_ready_booleans_cannot_bypass_export_gate(self):
        self.bundle['quality_gate_report.json']['gold_data_ready']=True;self.bundle['quality_gate_report.json']['training_export_allowed']=True;self.resign()
        with self.assertRaisesRegex(ValueError,'TRAINING_EXPORT_BLOCKED'):validator.require_training_export(self.context,self.bundle)
    def test_unknown_denominator_blocks_release(self):
        gate=self.assessment()['quality_gate'];self.assertIn('GOLD_DENOMINATOR_UNVERIFIED',gate['training_export_blockers'])
    def test_false_human_denominator_is_rejected(self):
        self.bundle['annotation_candidates.jsonl'][0]['scope_definition']['required_set_verified_by_human']=True
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_multiple_sources_can_be_bound_without_auto_approval(self):
        a=self.bundle['annotation_candidates.jsonl'][0];u=next(u for u in self.context['units'].values() if u['source_record_id'] not in a['source_record_ids'])
        a['source_record_ids'].append(u['source_record_id']);a['source_fingerprints'][u['source_record_id']]=u['source_content_sha256'];a['optional_evidence_ids'].append(u['evidence_id'])
        self.assertTrue(self.assessment()['integrity_pass']);self.assertFalse(self.assessment()['quality_gate']['gold_data_ready'])
    def test_practical_multi_clause_question_remains_pending(self):
        a=next(a for a in self.bundle['annotation_candidates.jsonl'] if a['question_id']=='SCOPE-PRACTICAL')
        self.assertIn('MULTI_CLAUSE',a['question_types']);self.assertIn('PRACTICAL_APPLICATION',a['question_types']);self.assertFalse(a['scope_definition']['denominator_complete'])
    def test_audit_all_source_forbidden(self):
        self.bundle['annotation_candidates.jsonl'][0]['projection_mode']='audit-all';self.assertFalse(self.assessment()['integrity_pass'])
    def test_qd2699_cannot_be_training_gold(self):
        a=self.bundle['annotation_candidates.jsonl'][0]
        r=next(r for r in self.context['records'] if 'QD_2699' in r['record_id']);a['source_record_ids'].append(r['record_id']);a['source_fingerprints'][r['record_id']]=r['source_content_sha256']
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_current_law_certification_forbidden(self):
        self.bundle['annotation_candidates.jsonl'][0]['current_law_certified']=True;self.assertFalse(self.assessment()['integrity_pass'])
    def test_duplicate_proposition_id(self):
        self.bundle['proposition_candidates.jsonl'].append(deepcopy(self.prop('CONDITION')));self.assertFalse(self.assessment()['integrity_pass'])
    def test_claim_answer_hash_mismatch(self):
        self.bundle['claim_review_candidates.jsonl'][0]['answer_sha256']='0'*64;self.assertFalse(self.assessment()['integrity_pass'])
    def test_missing_claim_cannot_hide_bad_text(self):
        self.bundle['claim_review_candidates.jsonl'].pop();self.assertFalse(self.assessment()['integrity_pass'])
    def test_leakage_source_record_even_different_question(self):
        c=deepcopy(self.bundle['benchmark_candidates.jsonl'][0]);c['question_text']='Hoàn toàn khác nội dung';c['source_record_ids']=[self.context['train'][0]['metadata']['source_record_id']]
        inv,missing=benchmark.comparison_inventory(self.context);r=benchmark.check_leakage([c],inv,missing)
        self.assertTrue(any(f['source_record_overlap'] for f in r['findings']));self.assertFalse(r['leakage_clear'])
    def test_exact_duplicate_question_detected(self):
        c=deepcopy(self.bundle['benchmark_candidates.jsonl'][0]);c['question_text']=self.context['train'][0]['instruction']
        inv,missing=benchmark.comparison_inventory(self.context);r=benchmark.check_leakage([c],inv,missing)
        self.assertTrue(any(f['exact_question_duplicate'] for f in r['findings']))
    def test_near_duplicate_question_detected(self):
        text=' '.join('word'+str(i) for i in range(40));candidate={'benchmark_id':'fixture','question_text':text+' extra','source_record_ids':['new']}
        inv=[{'split':'train','id':'fixture-train','question':text,'source_record_ids':['other']}]
        r=benchmark.check_leakage([candidate],inv);self.assertIsNotNone(r['findings'][0]['near_duplicate_jaccard'])
    def test_regression_fixture_not_independent_benchmark(self):
        c=deepcopy(self.bundle['benchmark_candidates.jsonl'][0]);q=self.context['gold']['questions'][0];c['question_text']=q['question'];c['source_record_ids']=[q['references'][0]['source_record_id']]
        inv,missing=benchmark.comparison_inventory(self.context)
        r=benchmark.check_leakage([c],inv,missing);self.assertTrue(any(f['against_split']=='task628_regression' for f in r['findings']))
    def test_missing_comparison_source_inventory_blocks_independence(self):
        ctx=dict(self.context);ctx['train']=deepcopy(ctx['train']);ctx['train'][0]['metadata'].pop('source_record_id')
        _,missing=benchmark.comparison_inventory(ctx);self.assertTrue(missing)
    def test_unknown_comparison_source_id_blocks_independence(self):
        ctx=dict(self.context);ctx['train']=deepcopy(ctx['train']);ctx['train'][0]['metadata']['source_record_id']='UNKNOWN_SOURCE'
        _,missing=benchmark.comparison_inventory(ctx);self.assertTrue(missing)
    def test_legacy_unanswerable_question_needs_no_fake_source(self):
        ctx=dict(self.context);ctx['old_benchmark']=[{'id':'negative-fixture','question':'Không có nguồn trong snapshot?','ground_truth_articles':[],'answerable':False}]
        _,missing=benchmark.comparison_inventory(ctx);self.assertFalse(missing)
    def test_independent_leakage_validator_detects_forged_clear(self):
        c=self.bundle['benchmark_candidates.jsonl'][0];c['source_record_ids']=[self.context['train'][0]['metadata']['source_record_id']]
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_benchmark_draft_never_approved_automatically(self):
        self.assertTrue(all(b['review_status']=='DRAFT' and b['answer'] is None for b in self.bundle['benchmark_candidates.jsonl']))
        self.assertFalse(self.bundle['quality_gate_report.json']['benchmark_ready'])
    def test_benchmark_stratum_tamper_detected(self):
        self.bundle['benchmark_candidates.jsonl'][0]['structural_stratum']['clause_count']+=1
        self.assertFalse(self.assessment()['integrity_pass'])
    def test_production_packet_contains_no_simulated_signatures_or_people(self):
        self.assertEqual(self.bundle['reviewer_registry.json']['reviewers'],[])
        self.assertTrue(all(not a['reviewer_provenance']['approval_receipts'] for a in self.bundle['annotation_candidates.jsonl']))
    def test_independent_validator_does_not_call_builder_or_claim_engine(self):
        with patch.object(builder,'make_candidates',side_effect=AssertionError),patch.object(builder,'build_bundle',side_effect=AssertionError),patch.object(claims_engine,'review_claim',side_effect=AssertionError),patch.object(benchmark,'check_leakage',side_effect=AssertionError),patch.object(benchmark,'draft_benchmark',side_effect=AssertionError):
            self.assertTrue(self.check()['success'])
    def test_tamper_after_manifest_detected(self):
        self.prop('CONDITION')['text']+='tamper';self.assertFalse(self.check()['success'])
    def test_tamper_with_resigned_manifest_still_detected(self):
        self.prop('CONDITION')['text']+='tamper';self.resign();self.assertFalse(self.check()['success'])
    def test_reproducible_payloads(self):
        self.assertEqual(contract.digest_artifacts(builder.build_bundle(self.context)),contract.digest_artifacts(self.bundle))


class WorkflowAuthenticationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name).resolve()
        cls.people=[]
        for actor,roles in [('FIXTURE_REVIEWER_NOT_A_PERSON',['REVIEWER']),('FIXTURE_EXPERT_NOT_A_PERSON',['REVIEWER','EXPERT','ADJUDICATOR'])]:
            private=cls.root/(actor+'.private.pem');public=cls.root/(actor+'.public.pem')
            subprocess.run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',str(private)],check=True,capture_output=True)
            subprocess.run(['openssl','pkey','-in',str(private),'-pubout','-out',str(public)],check=True,capture_output=True)
            proof=cls.root/(actor+'.identity.txt');proof.write_text('SIMULATED TEST IDENTITY ONLY; no actual human/expert enrollment')
            cls.people.append({'reviewer_id':actor,'roles':roles,'active':True,'identity_verification_status':'VERIFIED_OUT_OF_BAND',
                               'public_key':contract.file_reference(cls.root,public.name),'identity_evidence':contract.file_reference(cls.root,proof.name),
                               'expertise_evidence':contract.file_reference(cls.root,proof.name),'source_record_ids':['source-fixture'],'question_types':['ARTICLE_FULL']})
        registry=cls.root/'registry.json';registry.write_bytes(contract.artifact_bytes('registry.json',{'reviewers':cls.people}))
        cls.authority=workflow.ReviewAuthority.from_pinned_registry(cls.root,'registry.json',contract.file_reference(cls.root,'registry.json')['sha256'])
        cls.sequence=0
    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()
    def annotation(self):
        return {'annotation_id':'annotation-fixture','question_id':'question-fixture','question_hash':contract.content_sha('fixture question'),
                'question_types':['ARTICLE_FULL'],'source_record_ids':['source-fixture'],'annotation_version':'fixture-v1',
                'source_fingerprints':{'source-fixture':'simulated-fixture-hash'},'required_evidence_ids':['evidence-fixture'],
                'dependency_relations':[],'conclusion_requirements':[],
                'required_propositions':['proposition-fixture'],'proposition_fingerprints':{},'review_status':'SOURCE_CHECKED',
                'scope_definition':{'denominator_complete':True,'required_set_verified_by_human':True,'unresolved_dependencies':[]},
                'reviewer_provenance':{'origin':'AI_PROPOSAL','approval_receipts':[]}}
    def sign(self,subject,kind,decision,scope,actor=0,previous=None,sequence=1,extra=None):
        type(self).sequence+=1;number=type(self).sequence;person=self.people[actor]
        target=subject.get('claim_id',subject.get('conclusion_id',subject.get('proposition_id',subject.get('annotation_id'))))
        event={'reviewer_id':person['reviewer_id'],'kind':kind,'target_digest':contract.approval_digest(subject),'target_id':target,
               'decision':decision,'scope':scope,'timestamp':'2026-11-23T12:00:00+07:00','explicit_human_action':True,
               'rationale':'SIMULATED fixture action, not a real human review','previous_event_sha256':previous,'sequence':sequence,**(extra or {})}
        path=self.root/('event-'+str(number)+'.json');path.write_bytes(contract.artifact_bytes(path.name,event));sig=self.root/('signature-'+str(number)+'.bin')
        subprocess.run(['openssl','dgst','-sha256','-sign',str(self.root/(person['reviewer_id']+'.private.pem')),'-out',str(sig),str(path)],check=True,capture_output=True)
        return {'reviewer_id':person['reviewer_id'],'decision':decision,'event':contract.file_reference(self.root,path.name),'signature':contract.file_reference(self.root,sig.name)}
    def approved(self):
        a=self.annotation();scope=workflow.scope_of(a);receipt=self.sign(a,'ANNOTATION','HUMAN_REVIEWED',scope)
        a['reviewer_provenance']['approval_receipts']=[receipt];a['review_status']='HUMAN_REVIEWED';return a
    def test_pinned_simulated_human_receipt_works(self):
        a=self.approved();self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'HUMAN_REVIEWED')
    def test_no_default_authority(self):
        a=self.approved();self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True),'NEEDS_REVIEW')
    def test_unpinned_registry_rejected(self):
        with self.assertRaises(ValueError):workflow.ReviewAuthority.from_pinned_registry(self.root,'registry.json','0'*64)
    def test_role_substring_cannot_grant_authority(self):
        people=deepcopy(self.people);people[0]['roles']='NOT_A_REVIEWER'
        path=self.root/'malformed-roles.json';path.write_bytes(contract.artifact_bytes(path.name,{'reviewers':people}))
        with self.assertRaisesRegex(ValueError,'malformed_reviewer'):
            workflow.ReviewAuthority.from_pinned_registry(self.root,path.name,contract.file_reference(self.root,path.name)['sha256'])
    def test_fake_reviewer_id_rejected(self):
        a=self.approved();a['reviewer_provenance']['approval_receipts'][0]['reviewer_id']='FAKE'
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_changed_payload_invalidates_approval(self):
        a=self.approved();a['required_propositions'].append('unreviewed')
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_source_error_cannot_be_approved(self):
        a=self.approved();self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),False,self.authority),'NEEDS_REVIEW')
    def test_changed_signed_event_fails_cryptographic_verification(self):
        a=self.approved();receipt=a['reviewer_provenance']['approval_receipts'][0]
        p=self.root/receipt['event']['path'];event=json.loads(p.read_text());event['rationale']='tampered after signing';p.write_bytes(contract.artifact_bytes(p.name,event))
        receipt['event']=contract.file_reference(self.root,p.name)
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_wrong_scope_signed_event_not_accepted(self):
        a=self.annotation();scope=workflow.scope_of(a);scope['question_id']='another-question'
        a['reviewer_provenance']['approval_receipts']=[self.sign(a,'ANNOTATION','HUMAN_REVIEWED',scope)]
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_expert_role_cannot_be_invented_by_reviewer(self):
        a=self.approved();first=a['reviewer_provenance']['approval_receipts'][0]
        a['reviewer_provenance']['approval_receipts'].append(self.sign(a,'ANNOTATION','EXPERT_APPROVED',workflow.scope_of(a),actor=0,previous=first['event']['sha256'],sequence=2))
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_expert_requires_prior_human(self):
        a=self.annotation();a['reviewer_provenance']['approval_receipts']=[self.sign(a,'ANNOTATION','EXPERT_APPROVED',workflow.scope_of(a),actor=1)]
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_expert_requires_distinct_authorized_reviewer_and_chain(self):
        a=self.approved();first=a['reviewer_provenance']['approval_receipts'][0]
        a['reviewer_provenance']['approval_receipts'].append(self.sign(a,'ANNOTATION','EXPERT_APPROVED',workflow.scope_of(a),actor=1,previous=first['event']['sha256'],sequence=2))
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'EXPERT_APPROVED')
    def test_broken_approval_history_rejected(self):
        a=self.approved();a['reviewer_provenance']['approval_receipts'][0]=self.sign(a,'ANNOTATION','HUMAN_REVIEWED',workflow.scope_of(a),sequence=2)
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'NEEDS_REVIEW')
    def test_signed_rejection_works(self):
        a=self.annotation();a['reviewer_provenance']['approval_receipts']=[self.sign(a,'ANNOTATION','REJECTED',workflow.scope_of(a))]
        self.assertEqual(workflow.authenticated_state(a,'ANNOTATION',workflow.scope_of(a),True,self.authority),'REJECTED')
    def test_claim_supported_requires_scope_and_specific_signed_decision(self):
        a=self.approved();claim={'claim_id':'claim-fixture','evidence_ids':['evidence-fixture'],'proposition_ids':['proposition-fixture'],
             'case_id':'case-fixture','answer_sha256':contract.content_sha('fixture'),'provenance':{'approval_receipts':[]}}
        receipt=self.sign(claim,'CLAIM','SUPPORTED',workflow.scope_of(a),extra={'annotation_digest':contract.approval_digest(a)})
        claim['provenance']['approval_receipts']=[receipt]
        self.assertEqual(claims_engine.review_claim(claim,a,True,self.authority)['classification'],'SUPPORTED')
        self.assertEqual(claims_engine.review_claim(claim,a,True)['classification'],'UNKNOWN')
    def test_claim_contradicted_requires_specific_signed_decision(self):
        a=self.approved();claim={'claim_id':'claim-fixture','evidence_ids':['evidence-fixture'],'proposition_ids':['proposition-fixture'],'provenance':{'approval_receipts':[]}}
        claim['provenance']['approval_receipts']=[self.sign(claim,'CLAIM','CONTRADICTED',workflow.scope_of(a),extra={'annotation_digest':contract.approval_digest(a)})]
        self.assertEqual(claims_engine.review_claim(claim,a,True,self.authority)['classification'],'CONTRADICTED')
    def test_signed_supported_without_evidence_is_unknown(self):
        a=self.approved();claim={'claim_id':'claim-fixture','evidence_ids':[],'proposition_ids':[],'provenance':{'approval_receipts':[]}}
        claim['provenance']['approval_receipts']=[self.sign(claim,'CLAIM','SUPPORTED',workflow.scope_of(a),extra={'annotation_digest':contract.approval_digest(a)})]
        self.assertEqual(claims_engine.review_claim(claim,a,True,self.authority)['classification'],'UNKNOWN')
    def test_conflicting_signed_claim_reviews_need_adjudication(self):
        a=self.approved();claim={'claim_id':'claim-fixture','evidence_ids':['evidence-fixture'],'proposition_ids':['proposition-fixture'],'provenance':{'approval_receipts':[]}}
        claim['provenance']['approval_receipts']=[self.sign(claim,'CLAIM',decision,workflow.scope_of(a),actor=actor,extra={'annotation_digest':contract.approval_digest(a)}) for actor,decision in [(0,'SUPPORTED'),(1,'CONTRADICTED')]]
        self.assertEqual(claims_engine.review_claim(claim,a,True,self.authority)['classification'],'UNKNOWN')
    def test_unknown_proposition_blocks_freeze(self):
        a=self.approved()
        with self.assertRaises(ValueError):workflow.frozen_annotation_version(a,[],self.authority,True,[a])
    def test_unapproved_denominator_blocks_freeze(self):
        a=self.annotation();a['scope_definition']['denominator_complete']=False;a['reviewer_provenance']['approval_receipts']=[self.sign(a,'ANNOTATION','HUMAN_REVIEWED',workflow.scope_of(a))]
        with self.assertRaisesRegex(ValueError,'DENOMINATOR'):workflow.frozen_annotation_version(a,[],self.authority,True,[a])
    def test_frozen_version_only_after_exact_annotation_and_prop_receipts(self):
        a=self.annotation();p={'proposition_id':'proposition-fixture','annotation_id':a['annotation_id'],'text':'fixture literal','provenance':{'approval_receipts':[]}}
        a['proposition_fingerprints']={p['proposition_id']:contract.approval_digest(p)}
        a['reviewer_provenance']['approval_receipts']=[self.sign(a,'ANNOTATION','HUMAN_REVIEWED',workflow.scope_of(a))]
        p['provenance']['approval_receipts']=[self.sign(p,'PROPOSITION','HUMAN_REVIEWED',workflow.scope_of(a))]
        frozen=workflow.frozen_annotation_version(a,[p],self.authority,True,[a])
        self.assertEqual(frozen['scope'],'ONE_ANNOTATION_ONLY_NOT_A_GOLD_DATA_OR_TRAINING_RELEASE')

    def reviewed_case(self):
        a=self.annotation();p={'proposition_id':'proposition-fixture','annotation_id':a['annotation_id'],'text':'fixture literal','provenance':{'approval_receipts':[]}}
        claim={'claim_id':'claim-fixture','case_id':'case-fixture','answer_sha256':contract.content_sha('fixture'),
               'evidence_ids':['evidence-fixture'],'proposition_ids':['proposition-fixture'],'provenance':{'approval_receipts':[]}}
        a['proposition_fingerprints']={p['proposition_id']:contract.approval_digest(p)}
        a['answer_claims']=[claim['claim_id']];a['claim_fingerprints']={claim['claim_id']:contract.approval_digest(claim)}
        a['reviewer_provenance']['approval_receipts']=[self.sign(a,'ANNOTATION','HUMAN_REVIEWED',workflow.scope_of(a))]
        p['provenance']['approval_receipts']=[self.sign(p,'PROPOSITION','HUMAN_REVIEWED',workflow.scope_of(a))]
        claim['provenance']['approval_receipts']=[self.sign(claim,'CLAIM','SUPPORTED',workflow.scope_of(a),extra={'annotation_digest':contract.approval_digest(a)})]
        c={'conclusion_id':'conclusion-fixture','annotation_id':a['annotation_id'],'case_id':claim['case_id'],
           'answer_sha256':claim['answer_sha256'],'claim_ids':[claim['claim_id']],'approval_receipts':[]}
        return a,p,claim,c
    def conclusion_receipt(self,c,a,facets=None):
        return self.sign(c,'CONCLUSION','APPROVED',workflow.scope_of(a),extra={'annotation_digest':contract.approval_digest(a),
          'claim_inventory_complete':True,'required_propositions_covered':a['required_propositions'],
          'facets':facets or {f:'SATISFIED' for f in claims_engine.CONCLUSION_FACETS}})
    def test_complete_signed_conclusion_contract(self):
        a,p,claim,c=self.reviewed_case();c['approval_receipts']=[self.conclusion_receipt(c,a)]
        result=claims_engine.review_conclusion(c,a,[claim],[p],True,self.authority)
        self.assertEqual(result['classification'],'PASS');self.assertFalse(result['training_eligible'])
    def test_conclusion_with_wrong_subject_facet_cannot_pass(self):
        a,p,claim,c=self.reviewed_case();facets={f:'SATISFIED' for f in claims_engine.CONCLUSION_FACETS};facets['subjects_preserved']='VIOLATED'
        c['approval_receipts']=[self.conclusion_receipt(c,a,facets)]
        self.assertNotEqual(claims_engine.review_conclusion(c,a,[claim],[p],True,self.authority)['classification'],'PASS')
    def test_conclusion_missing_claim_inventory_cannot_pass(self):
        a,p,claim,c=self.reviewed_case();c['approval_receipts']=[self.conclusion_receipt(c,a)]
        self.assertNotEqual(claims_engine.review_conclusion(c,a,[],[p],True,self.authority)['classification'],'PASS')
    def test_conclusion_needs_proposition_human_review(self):
        a,p,claim,c=self.reviewed_case();c['approval_receipts']=[self.conclusion_receipt(c,a)];p['provenance']['approval_receipts']=[]
        self.assertEqual(claims_engine.review_conclusion(c,a,[claim],[p],True,self.authority)['classification'],'UNKNOWN')


class FreshWriterTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name).resolve()
        self.v1=self.root/'data_pipeline/data/law_metadata.json';self.v1.parent.mkdir(parents=True);self.v1.write_bytes(b'v1 fixture')
        self.patch=patch.object(contract,'baseline_preflight',return_value=({'artifacts':[{'path':'data_pipeline/data/law_metadata.json'}]},{}));self.patch.start();self.addCleanup(self.patch.stop)
        self.path=contract.paths()['annotation_manifest.json']
    def test_fresh_no_overwrite(self):
        contract.fresh_write(self.root,self.path,b'first')
        with self.assertRaises(ValueError):contract.fresh_write(self.root,self.path,b'overwrite')
        self.assertEqual((self.root/self.path).read_bytes(),b'first')
    def test_v1_output_forbidden(self):
        with self.assertRaises(ValueError):contract.fresh_write(self.root,'data_pipeline/data/law_metadata.json',b'overwrite')
        self.assertEqual(self.v1.read_bytes(),b'v1 fixture')
    def test_old_v2_namespace_forbidden(self):
        with self.assertRaises(ValueError):contract.fresh_write(self.root,'data_pipeline/data/v2/evidence/task628/new.json',b'bad')
    def test_symlink_parent_forbidden(self):
        p=self.root/contract.BASE;p.parent.mkdir(parents=True);p.symlink_to(self.v1.parent,target_is_directory=True)
        with self.assertRaises((OSError,ValueError)):contract.fresh_write(self.root,self.path,b'bad')
    def test_hardlink_to_v1_forbidden(self):
        p=self.root/self.path;p.parent.mkdir(parents=True);os.link(self.v1,p)
        with self.assertRaises(ValueError):contract.fresh_write(self.root,self.path,b'bad')
        self.assertEqual(self.v1.read_bytes(),b'v1 fixture')
    def test_traversal_forbidden(self):
        with self.assertRaises(ValueError):contract.fresh_write(self.root,contract.BASE+'/../escape.json',b'bad')


if __name__=='__main__':unittest.main()
