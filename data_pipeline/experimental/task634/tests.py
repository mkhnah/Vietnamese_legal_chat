import ast,copy,json,tempfile,unittest
from unittest.mock import patch
from pathlib import Path
from .common import *
from .adjudication import blank,validate,PAIRS
from .guard import validate_registration,CONTROLS
from .benchmark import validate_candidate,source_eligibility
from .training import TokenMeter,require_budget,validate_checkpoint
from .evaluation import ARMS,CONFIG,validate_matched_plan

class Adjudication(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.data=read(DATA/'adjudication_dataset.json')
    def complete(self):
        v=blank(self.data)
        for g in self.data['groups']:
            r=v['records'][g['group_id']];r.update(reviewer='SYNTHETIC IN-MEMORY ONLY',timestamp='2026-12-01T08:00:00+07:00',saved=True)
            for k in g['rubrics']:r['cells'][k]={'action':'KEEP_DISTINCT','scores':{x['context_id']:x['original_review']['scores'][k] for x in g['records']},'rationale':'Fixture only, not published human review'}
        return v
    def bad(self,fn):
        v=self.complete();fn(v)
        with self.assertRaises(ContractError):validate(v,self.data)
    def test_exact_two_groups_eight_cells(self):self.assertEqual(len(self.data['groups']),2);self.assertEqual(sum(len(g['rubrics']) for g in self.data['groups']),8)
    def test_dataset_and_context_digest(self):
        self.assertEqual(digest({k:v for k,v in self.data.items() if k!='dataset_digest'}),self.data['dataset_digest'])
        for g in self.data['groups']:self.assertEqual(digest(g['records']),g['context_binding_digest'])
    def test_initial_scores_actions_blank(self):
        v=blank(self.data)
        self.assertTrue(all(not r['saved'] and r['reviewer'] is None and all(c['action'] is None and all(x is None for x in c['scores'].values()) for c in r['cells'].values()) for r in v['records'].values()))
        validate(v,self.data,complete=False)
        with self.assertRaises(ContractError):validate(v,self.data)
    def test_keep_distinct_supported_without_averaging(self):self.assertEqual(validate(self.complete(),self.data)['records']['ADJ634-1']['cells']['contradictions']['scores'],{'C-7361afdbfbcd5cfdd615':1,'C-343d8c3e2a1e2a73c155':2})
    def test_revise_can_retain_or_change_as_human_decides(self):
        v=self.complete();c=v['records']['ADJ634-1']['cells']['contradictions'];c['action']='REVISE';c['scores']={k:2 for k in c['scores']};validate(v,self.data)
    def test_keep_cannot_change_score(self):self.bad(lambda v:v['records']['ADJ634-1']['cells']['contradictions']['scores'].update({'C-7361afdbfbcd5cfdd615':2}))
    def test_bool_not_ordinal(self):self.bad(lambda v:v['records']['ADJ634-1']['cells']['contradictions']['scores'].update({'C-7361afdbfbcd5cfdd615':True}))
    def test_parent_digest_tamper(self):self.bad(lambda v:v.update(parent_review_sha256='0'*64))
    def test_approval_upgrade(self):self.bad(lambda v:v.update(authenticated_approval=True))
    def test_missing_cell(self):self.bad(lambda v:v['records']['ADJ634-1']['cells'].pop('contradictions'))
    def test_other_context_id(self):self.bad(lambda v:v['records']['ADJ634-1']['cells']['contradictions']['scores'].update({'C-extra':2}))
    def test_invalid_calendar(self):self.bad(lambda v:v['records']['ADJ634-1'].update(timestamp='2026-02-30T08:00:00Z'))
    def test_rationale_required_per_cell(self):self.bad(lambda v:v['records']['ADJ634-1']['cells']['contradictions'].update(rationale=' '))
    def test_context_pair_exact_content(self):
        for g in self.data['groups']:self.assertEqual(len({r['binding']['exact_model_content_key'] for r in g['records']}),1)
    def test_raw_review_preserved(self):self.assertEqual(sha(HRDATA/'raw/task633b_blind_generation_review.json'),REVIEW_PIN)

class Registration(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.addCleanup(self.tmp.cleanup)
        for p in ['old.txt','data_pipeline/experimental/task634/new.py',*CONTROLS]:
            x=self.root/p;x.parent.mkdir(parents=True,exist_ok=True);x.write_text('fixture')
        self.m={'version':'task634-extension-1','parent_digest':PARENT_PIN,'historical_files':{'old.txt':sha(self.root/'old.txt')},'extension_files':{'data_pipeline/experimental/task634/new.py':sha(self.root/'data_pipeline/experimental/task634/new.py')},'authenticated_approval':False,'training_export_eligible':False}
    def verify(self,m=None,pin=None):
        m=m or self.m;return validate_registration(self.root,m,pin or digest(m),inventory(self.root))
    def test_exact_extension(self):self.assertFalse(self.verify()['training_export_eligible'])
    def test_unknown_path_fail(self):
        (self.root/'unknown').write_text('x')
        with self.assertRaises(ContractError):self.verify()
    def test_missing_path_fail(self):
        (self.root/'old.txt').unlink()
        with self.assertRaises(ContractError):self.verify()
    def test_historical_drift_fail(self):
        (self.root/'old.txt').write_text('changed')
        with self.assertRaises(ContractError):self.verify()
    def test_wrong_manifest_pin_fail(self):
        with self.assertRaises(ContractError):self.verify(pin='0'*64)
    def test_scope_fail_even_recomputed_digest(self):
        self.m['extension_files']['outside.txt']='0'*64
        with self.assertRaises(ContractError):self.verify()
    def test_overlap_fail(self):
        self.m['extension_files']['old.txt']=self.m['historical_files']['old.txt']
        with self.assertRaises(ContractError):self.verify()
    def test_symlink_fail(self):
        x=self.root/'data_pipeline/experimental/task634/new.py';x.unlink();x.symlink_to(self.root/'old.txt')
        with self.assertRaises(ContractError):self.verify()

class DataContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.c=load_contract();cls.pro=read(DATA/'benchmark_protection_manifest.json')
    def candidate(self):
        sid=next(iter(self.c['sources']));e=self.c['by_source'][sid][0]['id']
        return {'question_id':'SYNTHETIC-ONLY','domain':'education','question_type':'DIRECT_FACTUAL','answerability':'ANSWERABLE','question':'Fixture question only','reference_answer':'Fixture answer only','canonical_evidence_ids':[e],'required_facets':['Fixture'],'actors':[],'conditions':[],'exceptions':[],'numerical_temporal_constraints':[],'dependencies':[],'snapshot_identity':digest(self.c['input_hashes']),'review_status':'AI_DRAFT','provenance':{'human_reviewer':None,'independent_reviewed':False},'leakage_status':{'semantic':'UNKNOWN'},'source_ids':[sid],'is_gold':False,'training_export_eligible':False}
    def test_source_bound_draft_contract(self):validate_candidate(self.candidate(),self.c)
    def test_benchmark_draft_not_circularly_blocked_by_its_own_future_freeze(self):
        from .benchmark import draft_from_reviewed_plan
        r=self.candidate();sid=self.pro['benchmark_reserved_source_ids'][0];r['source_ids']=[sid];r['domain']=self.c['sources'][sid]['domain'];r['canonical_evidence_ids']=[self.c['by_source'][sid][0]['id']]
        draft=draft_from_reviewed_plan(r,self.c,self.pro);self.assertFalse(draft['is_gold']);self.assertEqual(draft['review_status'],'AI_DRAFT')
    def test_benchmark_draft_cannot_use_unreserved_source(self):
        from .benchmark import draft_from_reviewed_plan
        with self.assertRaises(ContractError):draft_from_reviewed_plan(self.candidate(),self.c,self.pro)
    def test_draft_gold_upgrade_fail(self):
        r=self.candidate();r['is_gold']=True
        with self.assertRaises(ContractError):validate_candidate(r,self.c)
    def test_wrong_evidence_fail(self):
        r=self.candidate();r['canonical_evidence_ids']=['UNKNOWN']
        with self.assertRaises(ContractError):validate_candidate(r,self.c)
    def test_multisource_needs_two_actual_sources(self):
        r=self.candidate();r['question_type']='MULTI_SOURCE'
        with self.assertRaises(ContractError):validate_candidate(r,self.c)
    def test_current_protection_prevents_expansion(self):
        with self.assertRaises(ContractError):source_eligibility([],{},self.pro)
    def test_unknown_closure_prevents_expansion(self):
        p=copy.deepcopy(self.pro);p.update(prohibits_new_sft_candidates=False,question_reference_freeze='REVIEWED_AND_PINNED')
        with self.assertRaises(ContractError):source_eligibility([],{'status':'UNKNOWN'},p)
    def test_all70_nonvacuous_units_and_quotes(self):
        rr=lines(DOCS/'SFT_V2_CANDIDATE_AUDIT.jsonl');self.assertEqual(len(rr),70)
        for r in rr:
            self.assertFalse(r['training_export_eligible']);self.assertTrue(r['evidence_unit_checks']);self.assertTrue(r['quote_bindings'])
            self.assertTrue(all(x['source_hash_match'] and x['exact_quote_match'] for x in r['quote_bindings']))
    def test_seven_exposure_not_question_leakage(self):
        rr=lines(DOCS/'SFT_V2_CANDIDATE_AUDIT.jsonl');self.assertEqual(sum(bool(r['known_context_exposure_overlap']) for r in rr),7)
        self.assertTrue(all(r['question_leakage']=='NO_KNOWN_LEXICAL_MATCH_NOT_SEMANTIC_CLEARANCE' for r in rr))
    def test_180_slots_not_fake_questions(self):
        q=read(DATA/'benchmark_authoring_queue.json');self.assertEqual(len(q['slots']),180);self.assertEqual(q['candidate_count'],0)
        self.assertTrue(all(x['question'] is None and x['reference_answer'] is None for x in q['slots']))
        self.assertEqual(len({x['source_reservation']['source_id'] for x in q['slots']}),180)
    def test_family_alias_reconciliation(self):
        x=read(DOCS/'family_alias_reconciliation.json');self.assertEqual(x['historical_identifier_count'],13);self.assertEqual(x['canonical_catalog_family_count'],9);self.assertEqual(x['unexposed_catalog_source_count'],20)
    def test_answer_peer_screen_70_bound_rows(self):
        rows=lines(DATA/'answer_exposure_audit.jsonl');self.assertEqual(len(rows),70);self.assertEqual(sum(bool(r['peer_answer_matches']) for r in rows),12);self.assertTrue(all(not r['training_export_eligible'] for r in rows))
    def test_sft_assembler_cannot_use_current_reservation(self):
        from .sft import assemble
        with self.assertRaises(ContractError):assemble({'source_ids':[],'reviewed_closure':{}},self.c,self.pro,digest(self.pro),[])
    def test_legacy_content_hash_method_reconciled(self):
        summary=read(DOCS/'source_exposure_summary.json');self.assertEqual(summary['metadata_source_hash_mismatch_rows'],0);self.assertEqual(summary['reserved180_legacy_train_exposed'],154);self.assertEqual(summary['reserved180_without_any_legacy_sft_data'],2)
        from .audit import payloads
        sid=payloads()[1][0][1]['source_record_ids'][0];text=self.c['sources'][sid]['text'];self.assertNotEqual(digest(text),self.c['sources'][sid]['source_hash'])
    def test_actual_history_inventories(self):
        a=read(DOCS/'LEAKAGE_AUDIT.json');self.assertEqual(a['actual_outputs_scanned'],144);self.assertEqual(a['historical_text_counts']['HISTORICAL_BENCHMARK'],150);self.assertEqual(a['holdout_counts'],[414,423,437])

class TrainingContracts(unittest.TestCase):
    def test_positive_budget_required(self):
        for v in [None,0,-1,True]:
            with self.assertRaises(ContractError):require_budget({'max_steps':v,'supervised_token_budget':100})
    def test_actual_token_meter_not_maxlength_product(self):
        m=TokenMeter(10);self.assertEqual(m.add(4),4);self.assertEqual(m.add(6),10)
        with self.assertRaises(ContractError):m.add(1)
        self.assertEqual(m.consumed,10)
    def test_old_gold_gate_not_bypassed(self):
        from .training import approved
        with self.assertRaisesRegex(ValueError,'baseline_failed'):approved(DOCS/'NO_RELEASE','0'*64,None)
    def test_actual_prequantized_memory_config_only_dtype(self):
        from data_pipeline.experimental.task633b.recovery_v2.portable.diagnostics import memory_config
        path=PACKAGE/'model_metadata';h=sha(path/'config.json');config,report=memory_config(path)
        self.assertEqual(report['changed_quantization_fields'],['bnb_4bit_compute_dtype']);self.assertEqual(config.quantization_config['bnb_4bit_compute_dtype'],'float16');self.assertEqual(sha(path/'config.json'),h)
    def test_real_qwen_token_mask_eos_padding(self):
        from data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer
        from llm_finetuning_serving.finetune.data_preprocessing import parse_sample,encode_sample,AssistantCollator
        tok=tokenizer(PACKAGE);f=encode_sample(parse_sample({'messages':[{'role':'system','content':'Test fixture only'},{'role':'user','content':'fixture?'},{'role':'assistant','content':'{"answer":"fixture"}'}]}),tok)
        spans=f['audit']['assistant_spans'];self.assertEqual(len(spans),1);start,stop=spans[0];self.assertEqual(f['input_ids'][stop-1],tok.eos_token_id);self.assertTrue(all(x==-100 for x in f['labels'][:start]));self.assertTrue(all(x==-100 for x in f['labels'][stop:]));self.assertEqual(tok.decode(f['input_ids'][start:stop-1]),'{"answer":"fixture"}')
        pad=AssistantCollator(tok.pad_token_id).lists([f,{'input_ids':[2],'attention_mask':[1],'labels':[2]}]);self.assertTrue(all(x==-100 for x in pad['labels'][1][1:]))
    def test_13_unexecuted_notebook_cells_compile(self):
        nb=read(DOCS/'QLORA_V2_T4.ipynb');cells=[x for x in nb['cells'] if x['cell_type']=='code'];self.assertEqual(len(cells),13)
        for c in cells:self.assertIsNone(c['execution_count']);self.assertEqual(c['outputs'],[]);ast.parse(''.join(c['source']))
        text=canonical(nb).decode();self.assertIn('with_pip=False',text);self.assertIn('EXECUTE_TRAINING=False',text);self.assertNotIn('with_pip=True',text)
    def test_resume_incomplete_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'checkpoint-1';p.mkdir();(p/'task634_checkpoint_manifest.json').write_text(json.dumps({'run_identity':{},'files':{}}))
            with self.assertRaises(ContractError):validate_checkpoint(p,{})
    def plan(self):
        rows=[]
        for a in ARMS:rows.append({'question_id':'SYNTHETIC','arm':a,'configuration':CONFIG[a.split('_',1)[1]],'messages':[{'role':'user','content':'fixture'}],'context':{'text':'' if a.endswith('NO_RAG') else 'fixture','references':[],'evidence_role':'SUPPORT'},'tokenizer_digest':'t','decoding':{'do_sample':False,'num_beams':1,'max_new_tokens':512,'seed':42},'prompt_version':'fixed','snapshot_identity':'fixed'})
        return {'version':'task634-matched-eval-1','model':MODEL,'revision':REVISION,'weights_sha256':WEIGHTS,'benchmark_status':'REVIEWED_FROZEN','benchmark_manifest_digest':'fixture','adapter_manifest_digest':'fixture','requests':rows}
    def test_eight_arm_paired_plan(self):self.assertEqual(validate_matched_plan(self.plan())['requests'],8)
    def test_adapter_prompt_confound_rejected(self):
        p=self.plan();next(r for r in p['requests'] if r['arm']=='ADAPTED_BASELINE')['messages']=[]
        with self.assertRaises(ContractError):validate_matched_plan(p)
    def test_norag_evidence_contamination_rejected(self):
        p=self.plan();next(r for r in p['requests'] if r['arm']=='BASE_NO_RAG')['context']['text']='leaked evidence'
        with self.assertRaises(ContractError):validate_matched_plan(p)
    def test_model_revision_change_rejected(self):
        p=self.plan();p['revision']='wrong'
        with self.assertRaises(ContractError):validate_matched_plan(p)
    def test_unfrozen_benchmark_rejected(self):
        p=self.plan();p['benchmark_status']='DRAFT'
        with self.assertRaises(ContractError):validate_matched_plan(p)

if __name__=='__main__':unittest.main()
