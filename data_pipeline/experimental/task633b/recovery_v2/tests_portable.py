"""Contract/portability tests only; all invented responses stay in TemporaryDirectory/in memory."""
import unittest,tempfile,shutil,io,contextlib,copy,zipfile
from unittest.mock import patch
from .common import ROOT,OLD_DATA,DOCS,CODE,FREEZE,load_contract
from .fixtures import good_report,activation,validation
from .portable.core import *
from .portable.inference import tokenizer,verify_tokens,verify_model,EXPECTED
from .portable.runner import process,export_results,state_records,recover_checkpoints,coverage,stable_runtime
from .portable.results import validate_results

QIDS=['DEV631-92ef92886e6d4647ce5c3288','DEV631-5bddadc6e34d39872ac8e583','DEV632-REV-20d2761f1af2982321ae4b6e','DEV631-1851f6becf7c3cb2eac35247']
class FixtureEngine:
    """Not model inference. Production CLI cannot select this fixture engine."""
    def __init__(self,tok,bad=None,fail=None):self.tok=tok;self.calls=[];self.bad=bad;self.fail=fail
    def generate(self,r):
        self.calls.append(r['request_id'])
        if self.fail==r['request_id']:raise RuntimeError('SYNTHETIC failure')
        raw='SYNTHETIC not JSON' if self.bad==r['request_id'] else json.dumps({'answer':'SYNTHETIC TEST ONLY','citations':[],'answerability_response':'CLARIFY','missing_information':['fixture']})
        tokens=self.tok.encode(raw,add_special_tokens=False)+[self.tok.eos_token_id]
        return {'raw_text':raw,'generated_token_ids':tokens,'input_tokens':r['context']['budget']['prompt_tokens'],'output_tokens':len(tokens),
          'seconds':0.1,'tokens_per_second':len(tokens)/0.1,'ended_with_eos':True,'hit_max_output_tokens':False,'possibly_truncated':False,
          'gpu_peak_allocated_bytes':123,'gpu_peak_reserved_bytes':456,'runtime_validation':validation(TEST_MODEL_SPEC)}

class PortableContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)/'package';cls.root.mkdir()
        root=cls.root;bindings={}
        def cp(n,original):
            dest=root/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/original,dest);bindings[n]=original
        base='data_pipeline/data/v2/experiments/task633/'
        for n in ('requests.jsonl','generation_config.json','system_prompt.txt'):cp(n,base+n)
        cp('task633_anchor_manifest.json','docs/task73_remediation/v2/task633/extension_manifest.json')
        bindings.pop('task633_anchor_manifest.json')  # anchor controls cannot contain their own byte hash
        identity=read(ROOT/'docs/task73_remediation/v2/task633/context_budget_verification.json')['tokenizer_identity']
        for n in identity['files']:cp('tokenizer/'+n,base+'tokenizer/'+n)
        for n in ('config.json','generation_config.json'):cp('model_metadata/'+n,base+'model_metadata/'+n)
        atomic(root/'tokenizer_identity.json',identity);cls.rows=lines(root/'requests.jsonl');cls.cfg=read(root/'generation_config.json')
        atomic(root/'context_manifest.json',{r['request_id']:digest(r['context']) for r in cls.rows})
        spec={'model':MODEL,'revision':REVISION,'project_adapter':None,'files':{'model.safetensors':{'bytes':7,'sha256':hashlib.sha256(b'fixture').hexdigest()}}}
        for n in ('config.json','generation_config.json'):spec['files'][n]={'bytes':(root/'model_metadata'/n).stat().st_size,'sha256':sha(root/'model_metadata'/n)}
        atomic(root/'model_artifacts.json',spec)
        global TEST_MODEL_SPEC
        TEST_MODEL_SPEC=spec
        cls.pilot={'question_ids':QIDS,'request_ids':[r['request_id'] for r in cls.rows if r['question_id'] in QIDS]}
        atomic(root/'pilot_selection.json',cls.pilot)
        m={'version':'task633b-portable-2','task633_researcher_supplied_pin':PRIOR_PIN,'source_bindings':bindings,
          'files':{str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()}}
        atomic(root/'manifest.json',m);cls.pin=digest(m);cls.tok=tokenizer(root)
    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()
    def setUp(self):self.case=tempfile.TemporaryDirectory();self.state=Path(self.case.name)/'state'
    def tearDown(self):self.case.cleanup()
    def session(self):
        spec=read(self.root/'model_artifacts.json');tid=read(self.root/'tokenizer_identity.json')
        runtime={'environment':{'compatibility_errors':[],'cuda_available':True,'backend':'transformers-bitsandbytes-CUDA','gpu_name':'SYNTHETIC T4 fixture',
           'gpu_vram_bytes':16*1024**3,'cuda_matrix_probe':8.0,'pip_check':{'exit_code':0},'packages':EXPECTED},
           'model_artifacts':spec,'model_artifact_digest':digest(spec),'tokenizer_identity_digest':digest(tid),'prompt_version':self.cfg['version'],'decoding':self.cfg,
           'effective_generation_config':{'do_sample':False,'num_beams':1,'repetition_penalty':1.0,'temperature':None,'top_k':None,'top_p':None},
           'per_call_overrides':{'max_new_tokens':512,'do_sample':False,'num_beams':1,'eos_token_id':tid['eos_id'],'pad_token_id':tid['pad_id']},
           'attention_implementation':'eager','allow_tf32':False,'quantization_compute_dtype':'float16','linear4bit_modules':1,'model_load_seconds':0.1}
        from .portable.diagnostics import memory_config
        _,override=memory_config(self.root/'model_metadata')
        runtime.update(loader_protocol='task633b-prequantized-autoconfig-fp16-v2',load_validation=good_report(),pretrained_config_override=override)
        m={'version':'task633b-generation-execution-2','package_manifest_digest':self.pin,'task633_literal_pin':PRIOR_PIN,'requests_sha256':sha(self.root/'requests.jsonl'),
           'contexts_sha256':sha(self.root/'context_manifest.json'),'prompt_config_digest':digest(self.cfg),'runtime_contract':stable_runtime(runtime),'training_export_eligible':False}
        atomic(self.state/'execution_manifest.json',m);identity=digest(m)
        s={'started_utc':'2026-11-30T00:00:00+00:00','stage':'full','runtime':runtime,'run_identity':identity};s['session_id']=digest(s)
        atomic(self.state/'sessions'/(s['session_id']+'.json'),s);return identity,s['session_id']
    def generate_fixture(self,rows=None,bad=None,fail=None):
        identity,sid=self.session();engine=FixtureEngine(self.tok,bad,fail)
        with contextlib.redirect_stdout(io.StringIO()):found=process(rows or self.rows,self.rows,self.state,identity,sid,engine)
        return found,engine,identity,sid
    def export(self):
        path=Path(self.case.name)/'results.zip';receipt=export_results(self.root,self.pin,self.state,path)
        return archive_read(path,receipt['sha256'])
    def rehash(self,blobs):
        blobs['checksums.sha256']=''.join(hashlib.sha256(blobs[n]).hexdigest()+'  '+n+'\n' for n in sorted(blobs) if n!='checksums.sha256').encode();return blobs
    def test_frozen144_package_and_literal_anchor(self):self.assertEqual(len(verify_package(self.root,self.pin)[1]),144)
    def test_wrong_package_pin_rejected(self):
        with self.assertRaises(IntegrityError):verify_package(self.root,'0'*64)
    def test_actual_qwen_token_budgets_unchanged(self):verify_tokens(self.rows,self.tok,self.cfg)
    def test_no_reference_fields_in_input(self):
        for r in self.rows:
            self.assertNotIn('reference_answer_proposal',canonical(r['messages']).decode());self.assertNotIn('required_legal_facets',canonical(r['messages']).decode())
    def test_context_manifest_matches144(self):
        m=read(self.root/'context_manifest.json');self.assertEqual(len(m),144)
        for r in self.rows:self.assertEqual(m[r['request_id']],digest(r['context']))
    def test_full_resume_does_not_regenerate_success(self):
        found,engine,identity,sid=self.generate_fixture()
        with contextlib.redirect_stdout(io.StringIO()):process(self.rows,self.rows,self.state,identity,sid,engine)
        self.assertEqual(len(engine.calls),144);self.assertEqual(coverage(self.rows,found)['terminal_records'],144)
    def test_smoke_then_full_uses144_unique_calls(self):
        _,engine,identity,sid=self.generate_fixture(self.rows[:6])
        with contextlib.redirect_stdout(io.StringIO()):process(self.rows,self.rows,self.state,identity,sid,engine)
        self.assertEqual(len(engine.calls),144);self.assertEqual(len(set(engine.calls)),144)
    def test_parse_failure_keeps_exact_raw_and_is_not_retried(self):
        r=self.rows[0];found,engine,identity,sid=self.generate_fixture([r],bad=r['request_id'])
        with contextlib.redirect_stdout(io.StringIO()):process([r],self.rows,self.state,identity,sid,engine)
        self.assertEqual(engine.calls,[r['request_id']]);self.assertEqual(found[r['request_id']]['status'],'GENERATED_PARSE_FAILURE')
        self.assertEqual(found[r['request_id']]['inference']['raw_text'],'SYNTHETIC not JSON')
    def test_explicit_failed_retry_retains_old_attempt(self):
        r=self.rows[0];_,engine,identity,sid=self.generate_fixture([r],fail=r['request_id']);engine.fail=None
        with contextlib.redirect_stdout(io.StringIO()):
            process([r],self.rows,self.state,identity,sid,engine);self.assertEqual(len(engine.calls),1)
            process([r],self.rows,self.state,identity,sid,engine,retry_failed=True)
        found,attempts=state_records(self.state,self.rows,identity);self.assertEqual(len(attempts),2);self.assertEqual(found[r['request_id']]['attempt'],2)
    def test_checkpoint_tampering_rejected(self):
        _,_,identity,_=self.generate_fixture(self.rows[:1]);p=next((self.state/'records').glob('*.json'));d=read(p);d['inference']['raw_text']='changed';p.write_bytes(canonical(d))
        with self.assertRaises(IntegrityError):state_records(self.state,self.rows,identity)
    def test_interrupted_pointer_requires_explicit_recovery(self):
        _,engine,identity,sid=self.generate_fixture(self.rows[:1]);next((self.state/'records').glob('*.json')).unlink()
        with self.assertRaises(IntegrityError):state_records(self.state,self.rows,identity)
        self.assertEqual(recover_checkpoints(self.state,self.rows,identity)['new_inference_calls'],0)
        with contextlib.redirect_stdout(io.StringIO()):process(self.rows[:1],self.rows,self.state,identity,sid,engine)
        self.assertEqual(len(engine.calls),1)
    def test_partial_write_never_promoted(self):
        identity,_=self.session();self.state.mkdir(exist_ok=True);(self.state/'record.partial').write_text('incomplete')
        with self.assertRaises(IntegrityError):recover_checkpoints(self.state,self.rows,identity)
    def test_export_validator_roundtrip_contracts_not_gpu_test(self):
        self.generate_fixture();checked=validate_results(self.export(),self.root,self.pin,tok=self.tok)
        self.assertEqual(checked['coverage']['successful_inference'],144);self.assertIn('not independent',checked['provenance_limit'])
    def test_incomplete_primary_import_rejected(self):
        self.generate_fixture(self.rows[:6]);blobs=self.export()
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,tok=self.tok)
        self.assertEqual(validate_results(blobs,self.root,self.pin,require_complete=False)['coverage']['terminal_records'],6)
    def test_archive_checksum_rejected(self):
        p=Path(self.case.name)/'x.zip';p.write_bytes(b'fixture')
        with self.assertRaises(IntegrityError):archive_read(p,'0'*64)
    def test_archive_traversal_duplicate_and_symlink_rejected(self):
        import warnings
        for label,names in [('traversal',['../bad']),('duplicate',['a','a']),('symlink',['a'])]:
            p=Path(self.case.name)/(label+'.zip')
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                with zipfile.ZipFile(p,'w') as z:
                    for n in names:
                        info=zipfile.ZipInfo(n);info.external_attr=(0o120777 if label=='symlink' else 0o100644)<<16;z.writestr(info,b'fixture')
            with self.assertRaises(IntegrityError):archive_read(p,sha(p))
    def test_result_checksum_tampering_rejected(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();blobs['generation_outputs.jsonl']+=b' '
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_duplicate_results_rejected_even_if_rechecksummed(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();blobs['generation_outputs.jsonl']*=2;self.rehash(blobs)
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_decoding_drift_rejected_even_if_rechecksummed(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();m=decode(blobs['execution_manifest.json']);m['runtime_contract']['decoding']['max_new_tokens']=999;blobs['execution_manifest.json']=canonical(m);self.rehash(blobs)
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_failed_requests_remain_in144_denominator(self):
        self.generate_fixture(fail=self.rows[0]['request_id']);d=validate_results(self.export(),self.root,self.pin,tok=self.tok)
        self.assertEqual(d['coverage']['failed_inference'],1);self.assertEqual(d['coverage']['successful_inference'],143);self.assertEqual(d['coverage']['expected'],144)
    def test_source_parser_parity_and_unknown_citation(self):
        from data_pipeline.experimental.task633.pipeline import parse_response as oldparse
        r=next(r for r in self.rows if r['group']=='G1');raw=json.dumps({'answer':'SYNTHETIC','citations':['S999'],'answerability_response':'ANSWER','missing_information':[]})
        self.assertEqual(parse_response(raw,r['context']['references']),oldparse(raw,r['context']['references'],load_contract()))
        self.assertFalse(parse_response(raw,r['context']['references'])['technical_citation_valid'])
    def test_new_notebook9cells_compile_unexecuted(self):
        from .build_package import notebook
        nb=notebook();cells=[c for c in nb['cells'] if c['cell_type']=='code'];self.assertEqual(len(cells),9)
        for i,c in enumerate(cells):compile(''.join(c['source']),f'cell{i}','exec');self.assertIsNone(c['execution_count']);self.assertEqual(c['outputs'],[])
    def test_model_extra_adapter_or_weight_tamper_rejected(self):
        target=Path(self.case.name)/'model';target.mkdir();(target/'model.safetensors').write_bytes(b'fixture')
        for n in ('config.json','generation_config.json'):shutil.copyfile(self.root/'model_metadata'/n,target/n)
        verify_model(self.root,target);(target/'adapter_config.json').write_text('{}')
        with self.assertRaises(IntegrityError):verify_model(self.root,target)
    def test_pilot_parse_failure_workspace_data_stays_blank(self):
        from .import_results import pilot_data
        selected=[r for r in self.rows if r['question_id'] in QIDS];found,_,_,_=self.generate_fixture(selected,bad=selected[0]['request_id'])
        with patch('data_pipeline.experimental.task633b.import_results.read',return_value=self.pilot):data,private,traces,n=pilot_data(list(found.values()),self.rows,load_contract())
        self.assertEqual(n,24);self.assertEqual(sum(map(len,private.values())),24)
        self.assertNotIn('"group":',canonical(data).decode());self.assertFalse(data['authenticated_approval'])
        for g in data['groups']:
            for c in g['context_variants']:self.assertFalse(c['human_review']['saved']);self.assertIsNone(c['human_review']['reviewer'])
    def test_pilot_missing_raw_output_does_not_create_review_data(self):
        from .import_results import pilot_data
        with patch('data_pipeline.experimental.task633b.import_results.read',return_value=self.pilot):data,private,traces,n=pilot_data([],self.rows,load_contract())
        self.assertIsNone(data);self.assertEqual(n,0)
    def test_oom_stops_and_cannot_silently_resume(self):
        identity,sid=self.session();engine=FixtureEngine(self.tok)
        def oom(r):raise RuntimeError('SYNTHETIC CUDA out of memory')
        engine.generate=oom
        with contextlib.redirect_stdout(io.StringIO()):found=process(self.rows,self.rows,self.state,identity,sid,engine)
        self.assertEqual(len(found),1)
        with self.assertRaises(IntegrityError):process(self.rows,self.rows,self.state,identity,sid,engine)
    def test_gpu_runtime_claim_missing_rejected(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();m=decode(blobs['execution_manifest.json']);m['runtime_contract']['environment']['cuda_available']=False
        blobs['execution_manifest.json']=canonical(m);self.rehash(blobs)
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_resource_totals_tampering_rejected_even_rechecksummed(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();r=decode(blobs['resource_consumption.json']);r['successful_output_tokens']+=1;blobs['resource_consumption.json']=canonical(r);self.rehash(blobs)
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_model_load_timing_not_part_of_resume_contract(self):
        first={'model_load_seconds':1,'model_load_peak_allocated_bytes':10,'quantization':'fixture'}
        second={**first,'model_load_seconds':2,'model_load_peak_allocated_bytes':20}
        self.assertEqual(stable_runtime(first),stable_runtime(second))
    def test_archive_size_bound(self):
        p=Path(self.case.name)/'s.zip'
        with zipfile.ZipFile(p,'w') as z:z.writestr('fixture',b'123456789')
        with self.assertRaises(IntegrityError):archive_read(p,sha(p),max_bytes=1)
    def test_pilot_strata_are2answerable1clarification1unanswerable(self):
        from collections import Counter
        qs=lines(FREEZE/'approved_development.jsonl')
        self.assertEqual(Counter(q['answerability'] for q in qs if q['question_id'] in QIDS),{'ANSWERABLE':2,'CLARIFICATION':1,'UNANSWERABLE':1})
    def test_no_rag_citation_and_strict_json_preserved(self):
        raw=json.dumps({'answer':'fixture','citations':['S1'],'answerability_response':'ANSWER','missing_information':[]})
        self.assertFalse(parse_response(raw,[],True)['technical_citation_valid'])
        with self.assertRaises(IntegrityError):parse_response('{"answer":"a","answer":"b"}',[])
    def test_v2_import_rejects_v1_execution_manifest(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();m=decode(blobs['execution_manifest.json']);m['version']='task633b-generation-execution-1'
        blobs['execution_manifest.json']=canonical(m);self.rehash(blobs)
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_v2_import_requires_original_config_override_provenance(self):
        self.generate_fixture(self.rows[:1]);blobs=self.export();m=decode(blobs['execution_manifest.json']);m['runtime_contract']['pretrained_config_override']['effective_quantization_config']['bnb_4bit_quant_type']='fp4'
        blobs['execution_manifest.json']=canonical(m);self.rehash(blobs)
        with self.assertRaises(IntegrityError):validate_results(blobs,self.root,self.pin,require_complete=False)
    def test_record_requires_before_and_after_actual_diagnostics(self):
        from .portable.runner import validate_record
        found,_,identity,_=self.generate_fixture(self.rows[:1]);t=copy.deepcopy(next(iter(found.values())))
        for part in ('before','after','activation'):
            mutated=copy.deepcopy(t);del mutated['inference']['runtime_validation'][part];mutated['record_digest']=digest({k:v for k,v in mutated.items() if k!='record_digest'})
            with self.assertRaises(IntegrityError):validate_record(mutated,self.rows[0],identity)
    def test_post_smoke_dtype_failure_preserves_raw_and_stops(self):
        from .portable.diagnostics import ModelValidationError
        identity,sid=self.session();engine=FixtureEngine(self.tok)
        def failed(r):raise ModelValidationError({'failed_conditions':[{'condition':'POST_SMOKE_DTYPE'}]},raw_inference={'raw_text':'SYNTHETIC actual-byte preservation test only'})
        engine.generate=failed
        with contextlib.redirect_stdout(io.StringIO()):found=process(self.rows,self.rows,self.state,identity,sid,engine)
        self.assertEqual(len(found),1);t=next(iter(found.values()));self.assertEqual(t['status'],'INFERENCE_FAILED');self.assertIn('failed_inference_raw',t)
        self.assertEqual(t['error']['diagnostics']['failed_conditions'][0]['condition'],'POST_SMOKE_DTYPE')
        with self.assertRaises(IntegrityError):process(self.rows,self.rows,self.state,identity,sid,engine)
    def test_load_failure_records_every_condition_before_any_generation(self):
        from .portable.runner import run
        from .portable.diagnostics import ModelValidationError
        failure={'failed_conditions':[{'condition':'IS_LOADED_IN_4BIT'},{'condition':'ALL_LINEAR4BIT_COMPUTE_FP16'}]}
        with patch('data_pipeline.experimental.task633b.recovery_v2.portable.inference.Engine',side_effect=ModelValidationError(failure)):
            with self.assertRaises(ModelValidationError):run(self.root,self.pin,self.root,self.state,'load')
        saved=read(next((self.state/'startup_failures').glob('*.json')))
        self.assertFalse(saved['generation_called']);self.assertEqual(saved['diagnostics'],failure)

if __name__=='__main__':unittest.main()
