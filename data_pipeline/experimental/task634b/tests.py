"""Actual dataset/token audits and fail-closed migration regression cases."""
import unittest,copy,ast,inspect,base64,hashlib,json,tempfile
from pathlib import Path
from unittest.mock import patch
from .common import *
from . import benchmark,migration,consumer_v1,release,guard,sft

class BenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.c=load_contract();cls.qs=lines(DATA/'benchmark_candidates.jsonl');cls.m=read(DATA/'benchmark_candidate_manifest.json')
    def test_all180_actual_questions_bind_exact_sources(self):
        self.assertEqual(len(self.qs),180)
        for q in self.qs:self.assertTrue(benchmark.validate(q,self.c));self.assertGreater(len(q['question']),30);self.assertGreater(len(q['reference_answer']),100)
    def test_three_domains_and_negative_roles(self):
        from collections import Counter
        self.assertEqual(Counter(q['domain'] for q in self.qs),{'labor':60,'education':60,'housing':60})
        for q in self.qs:
            if q['answerability']!='ANSWERABLE':self.assertIn('NOT_PROOF',q['evidence_role'])
    def test_no_transferred_human_or_gold_authority(self):
        self.assertTrue(all(q['reviewer_provenance'] is None and q['review_status']=='AI_DRAFT' and not q['is_gold'] for q in self.qs))
    def test_active180_replacements_and_quarantine(self):
        qs=lines(DATA/'active_benchmark_candidates_v3.jsonl');held=read(DATA/'quarantine_decisions.json')['excluded_ids'];self.assertEqual(len(qs),180);self.assertFalse(set(held)&{q['question_id'] for q in qs})
        for q in qs:self.assertTrue(benchmark.validate(q,self.c))
    def test_actual_semantic_cache_not_lexical_substitute(self):
        import numpy as np
        m=read(DATA/'semantic_input_manifest.json');v=np.concatenate([np.load(DATA/'semantic_cache'/f'batch_{a:06d}.npy',allow_pickle=False) for a in range(0,len(m['text_hashes']),64)])
        self.assertEqual(v.shape,(5800,1024));self.assertTrue(np.isfinite(v).all());self.assertTrue(np.allclose(np.linalg.norm(v,axis=1),1,atol=1e-4));self.assertEqual(hashlib.sha256(v.tobytes()).hexdigest(),read(DOCS/'BENCHMARK_LEAKAGE_AUDIT.json')['semantic_actual_runtime']['embedding_sha256'])
    def test_digest_tamper(self):
        q=copy.deepcopy(self.qs[0]);q['question']+='x'
        with self.assertRaises(ContractError):benchmark.validate(q,self.c)
    def test_rehashed_quote_tamper(self):
        q=copy.deepcopy(self.qs[0]);q['evidence'][0]['quote']+='x';q['payload_digest']=digest({k:v for k,v in q.items() if k!='payload_digest'})
        with self.assertRaises(ContractError):benchmark.validate(q,self.c)
    def test_false_multisource_rejected(self):
        q=copy.deepcopy(next(q for q in self.qs if len(q['source_ids'])==1));q['question_type']='MULTI_SOURCE';q['payload_digest']=digest({k:v for k,v in q.items() if k!='payload_digest'})
        with self.assertRaises(ContractError):benchmark.validate(q,self.c)
    def test_actual_multisource_not_empty_tag(self):
        ms=[q for q in self.qs if q['question_type']=='MULTI_SOURCE'];self.assertEqual(len(ms),8);self.assertTrue(all(len(q['source_ids'])>=2 for q in ms))
    def test_all180_source_cards_accounted(self):
        d=read(DATA/'source_card_disposition.json');self.assertTrue(d['all180_cards_read']);self.assertEqual(len(d['cards']),180);self.assertTrue(all(x['full_source_read'] for x in d['cards']))
    def test_protection_does_not_remove_rag_evidence(self):
        p=read(DATA/'benchmark_protection_manifest.json');self.assertFalse(p['retrieval_corpus_removal']);self.assertFalse(p['allows_new_sft_candidates']);self.assertTrue(set(p['direct_source_ids'])<=set(p['sft_exclusion_ids']))
    def test_missing_clause_does_not_fallback_whole_article(self):
        s=benchmark.source(self.c,'BLDS_91_2015_QH13',559)
        with self.assertRaises(ContractError):benchmark.select(self.c,s,[3])
    def test_new_sft_generator_refuses_current_unfrozen_policy(self):
        p=read(DATA/'benchmark_protection_manifest.json')
        with self.assertRaises(ContractError):sft.candidate_from_permitted_source({},p,digest(p),self.c)
    def test_new_sft_generator_requires_nonvacuous_source_quote(self):
        sid=next(iter(self.c['sources']));p={'closure_status':'HUMAN_REVIEWED_AND_FROZEN','independent_source_authorization':True,'allowed_source_ids':[sid],'protected_source_ids':[],'forbidden_normalized_questions':[],'forbidden_answer_digests':[]}
        with self.assertRaisesRegex(ContractError,'quote binding'):sft.candidate_from_permitted_source({'source_record_ids':[sid]},p,digest(p),self.c)
    def test_direct_exposure_not_confused_with_possible_dependency(self):
        r=read(DOCS/'BENCHMARK_LEAKAGE_AUDIT_ACTIVE.json');self.assertEqual(r['known_direct_train'],154);self.assertEqual(r['conservative_direct_or_possible_dependency_train'],165);self.assertEqual(r['known_direct_dev_target'],0);self.assertEqual(len(r['source_unseen_challenge_proposals']),4)

class SerializationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=lines(DATA/'research_serialization_previews.jsonl');cls.f=lines(DATA/'research_token_masks.jsonl');cls.audit=read(DOCS/'serialization_validation.json')
    def test_actual70_real_token_masks(self):
        self.assertEqual(len(self.f),70);self.assertEqual(self.audit['template_mask_eos_pass'],70)
        for f in self.f:
            self.assertEqual(len(f['input_ids']),len(f['labels']));self.assertLessEqual(len(f['input_ids']),2048);self.assertTrue(all(l==-100 or l==i for l,i in zip(f['labels'],f['input_ids'])))
    def test_assistant_only_and_eos_included(self):
        from data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer
        tok=tokenizer(PACKAGE)
        for f in self.f:
            a,b=f['audit']['assistant_spans'][0];self.assertTrue(all(x==-100 for x in f['labels'][:a]+f['labels'][b:]));self.assertEqual(f['labels'][b-1],tok.eos_token_id)
    def test_schema_enum_labels_and_zero_authority(self):
        for r in self.rows:
            a=json.loads(r['messages'][-1]['content']);self.assertEqual(set(a),{'answer','citations','answerability_response','missing_information'});self.assertIn(a['answerability_response'],['ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE']);self.assertFalse(r['metadata']['training_approved']);self.assertFalse(r['metadata']['approval_transfer'])
    def test_padding_never_supervised(self):
        from llm_finetuning_serving.finetune.data_preprocessing import AssistantCollator
        fs=[self.f[0],self.f[-1]];b=AssistantCollator(151645).lists(fs)
        for f,l in zip(fs,b['labels']):self.assertTrue(all(x==-100 for x in l[len(f['labels']):]))
    def test_no_benchmark_or_generated_output_serialized_as_new_sample(self):
        self.assertEqual(self.audit['new_sft_candidates'],0);self.assertEqual(len({r['metadata']['original_selected_payload_id'] for r in self.rows}),70)
    def test_conflicts_not_technical_eligible(self):
        a=lines(DOCS/'SFT_V2_CANDIDATE_AUDIT.jsonl');self.assertEqual(sum(bool(r['benchmark_reservation_overlap']) for r in a),10);self.assertTrue(all(not r['technical_eligible_without_authority'] for r in a if r['benchmark_reservation_overlap']))
    def test_no_unreviewed_abstention_claim(self):self.assertNotIn('ABSTENTION',self.audit['objective_coverage']);self.assertEqual(self.audit['objective_coverage']['CONDITIONAL_CLARIFICATION'],5)

class MigrationTests(unittest.TestCase):
    def fixture(self):
        import subprocess
        temp=tempfile.TemporaryDirectory(prefix='task634b-test-key-');self.addCleanup(temp.cleanup);d=Path(temp.name)
        subprocess.run(['openssl','genpkey','-algorithm','ED25519','-out',str(d/'private.pem')],check=True,capture_output=True)
        der=subprocess.run(['openssl','pkey','-in',str(d/'private.pem'),'-pubout','-outform','DER'],check=True,capture_output=True).stdout
        self.assertEqual(der[:12],bytes.fromhex('302a300506032b6570032100'));pub=der[12:]
        class Signer:
            def sign(self,body):
                (d/'body.json').write_bytes(body)
                return subprocess.run(['openssl','pkeyutl','-sign','-inkey',str(d/'private.pem'),'-rawin','-in',str(d/'body.json')],check=True,capture_output=True).stdout
        key=Signer();plan={'version':'IN_MEMORY_TEST_ONLY'};seal='a'*64
        b={'scope':migration.SCOPE,'plan_digest':digest(plan),'extension_seal_digest':seal,'reviewer':'IN_MEMORY_SYNTHETIC_FIXTURE','review_timestamp':'2026-12-01T10:00:00+07:00','grants_training_authority':False}
        receipt={'body':b,'signature_base64':base64.b64encode(key.sign(canonical(b))).decode()}
        return key,pub,plan,seal,receipt
    def test_valid_fixture_signature_only_read_only_scope(self):
        _,p,m,s,r=self.fixture();out=migration.verify_authorization(m,r,p,hashlib.sha256(p).hexdigest(),s);self.assertTrue(out['authorized_read_only_consumer']);self.assertFalse(out['training_authority_granted'])
    def test_unsigned_migration_fails(self):
        _,p,m,s,r=self.fixture()
        with self.assertRaises(ContractError):migration.verify_authorization(m,None,p,hashlib.sha256(p).hexdigest(),s)
    def test_wrong_key_pin_fails(self):
        _,p,m,s,r=self.fixture()
        with self.assertRaises(ContractError):migration.verify_authorization(m,r,p,'b'*64,s)
    def test_tampered_plan_fails(self):
        _,p,m,s,r=self.fixture();m['changed']=True
        with self.assertRaises(ContractError):migration.verify_authorization(m,r,p,hashlib.sha256(p).hexdigest(),s)
    def test_tampered_signature_fails(self):
        _,p,m,s,r=self.fixture();r['signature_base64']='AA=='
        with self.assertRaises(ContractError):migration.verify_authorization(m,r,p,hashlib.sha256(p).hexdigest(),s)
    def test_training_authority_escalation_fails(self):
        key,p,m,s,r=self.fixture();r['body']['grants_training_authority']=True;r['signature_base64']=base64.b64encode(key.sign(canonical(r['body']))).decode()
        with self.assertRaises(ContractError):migration.verify_authorization(m,r,p,hashlib.sha256(p).hexdigest(),s)
    def test_wrong_extension_seal_fails(self):
        _,p,m,s,r=self.fixture()
        with self.assertRaises(ContractError):migration.verify_authorization(m,r,p,hashlib.sha256(p).hexdigest(),'b'*64)
    def test_no_actual_migration_approval_blocks_before_model(self):
        with self.assertRaisesRegex(ContractError,'MIGRATION_BLOCKED'):consumer_v1.load_context(ROOT,None)
        with self.assertRaisesRegex(ContractError,'MIGRATION_BLOCKED'):release.approved_data('/tmp/no-release','a'*64,None)
    def test_exact16_and_consumer_hash_plan(self):
        p=read(migration.PLAN);self.assertEqual(len(p['alignment_exact_paths']),16)
        for n,h in {**p['alignment_exact_paths'],**p['versioned_consumer_files']}.items():self.assertEqual(sha(safe(ROOT,n)),h)
    def test_consumer_retains_original_body_validations(self):
        from data_pipeline.schemas import corpus_projection_v2 as p,legal_evidence_v2 as e,gold_annotation_v2 as g
        pairs=[(p.load_inputs,consumer_v1.load_inputs),(e.load_context,consumer_v1.load_evidence_context),(g.load_context,consumer_v1.load_context)]
        for old,new in pairs:
            s=inspect.getsource(old).replace('def load_inputs(root=ROOT):','def load_inputs(root=ROOT,approval=None):').replace('def load_context(root=ROOT):','def load_evidence_context(root=ROOT,approval=None):' if old is e.load_context else 'def load_context(root=ROOT,approval=None):').replace('baseline_preflight(root)','approved_preflight(root,approval)').replace('load_inputs(root)','load_inputs(root,approval)').replace('load_evidence_context(root)','load_evidence_context(root,approval)')
            if old is e.load_context:s=s.replace('read_bundle(root, mode)','read_projection_bundle(root, mode)').replace('validate_bundle(context, bundle, mode, raw_hashes=hashes)','validate_projection_bundle(context, bundle, mode, raw_hashes=hashes)')
            self.assertEqual(ast.dump(ast.parse(s)),ast.dump(ast.parse(inspect.getsource(new))))
    def test_injected_fixture_preflight_still_cannot_approve_gold(self):
        # Unit integration fixture only. No actual migration approval is issued.
        # No historical function/guard is patched; only the new consumer boundary.
        from data_pipeline.utils.validate_gold_annotations_v2 import read_bundle,require_training_export
        baseline=read(ROOT/'docs/task73_remediation/v1_baseline/baseline_manifest.json')
        with patch.object(consumer_v1,'approved_preflight',return_value=(baseline,{'status':'SYNTHETIC_UNIT_FIXTURE_ONLY'})):
            c=consumer_v1.load_context(ROOT,{'fixture_only':True})
        self.assertEqual(len(c['units']),16009)
        b,_=read_bundle()
        with self.assertRaisesRegex(ValueError,'TRAINING_EXPORT_BLOCKED'):require_training_export(c,b)
    def test_unknown_path_fails_exact_guard(self):
        old={'old.txt':'a'*64};new={'data_pipeline/experimental/task634b/x.py':'b'*64};m={'version':'task634b-extension-1','parent_digest':PARENT_PIN,'training_export_eligible':False,'authenticated_approval':False,'historical_files':old,'extension_files':new}
        def rd(p):return {'files':old} if str(p).endswith('pre_task_snapshot.json') else m
        with patch.object(guard,'read',side_effect=rd),patch.object(guard,'prior',return_value={}),patch.object(guard,'safe',side_effect=lambda r,p:p),patch.object(guard,'sha',side_effect=lambda p:({**old,**new})[p]),patch.object(guard,'inventory',return_value=set(old)|set(new)|guard.CONTROLS|{'UNKNOWN.txt'}):
            with self.assertRaisesRegex(ContractError,'unknown/missing'):guard.verify(digest(m))
    def test_registered_path_tamper_fails(self):
        old={'old.txt':'a'*64};m={'version':'task634b-extension-1','parent_digest':PARENT_PIN,'training_export_eligible':False,'authenticated_approval':False,'historical_files':old,'extension_files':{}}
        with patch.object(guard,'read',side_effect=lambda p:{'files':old} if str(p).endswith('pre_task_snapshot.json') else m),patch.object(guard,'prior',return_value={}),patch.object(guard,'safe',return_value=Path('/tmp/test')),patch.object(guard,'sha',return_value='b'*64):
            with self.assertRaisesRegex(ContractError,'bytes changed'):guard.verify(digest(m))

class ReadinessTests(unittest.TestCase):
    def test_notebook13_stages_unexecuted_and_compiles(self):
        n=read(DOCS/'QLORA_V2_T4_v2.ipynb');cs=[c for c in n['cells'] if c['cell_type']=='code'];self.assertEqual(len(cs),13)
        for c in cs:self.assertIsNone(c['execution_count']);self.assertEqual(c['outputs'],[]);compile(''.join(c['source']),'notebook','exec')
        text=''.join(''.join(c['source']) for c in cs);self.assertIn('with_pip=False',text);self.assertIn('migration_approval=a',text);self.assertIn('EXECUTE_SMOKE=False',text)
    def test_token_budget_overrun_fails(self):
        from .training_v1 import TokenMeter
        t=TokenMeter(10);self.assertEqual(t.add(9),9)
        with self.assertRaises(ContractError):t.add(2)
    def test_exact_qwen_unchanged(self):
        self.assertEqual(MODEL,'unsloth/Qwen2.5-3B-Instruct-bnb-4bit');self.assertEqual(REVISION,'2672b588848527e456d320c11926c794539f47d5');self.assertEqual(WEIGHTS,'f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad')

if __name__=='__main__':unittest.main()
