"""CPU source/config regression and synthetic diagnostic contracts; no CUDA inference claim."""
import unittest,copy,importlib.metadata,warnings,tempfile,json,zipfile,types,contextlib,io
from pathlib import Path
from unittest.mock import patch,MagicMock
import torch
from .common import DATA,CODE,DOCS,ROOT
from .portable.core import sha,read,digest,IntegrityError,canonical
from .portable.diagnostics import memory_config,inspect_model,assert_model,validate_activation,validate_model_report,ModelValidationError
from .fixtures import good_report,activation

class Tensor:
    def __init__(self,dtype=torch.float16,device='cuda:0'):
        self.dtype=dtype;self.device=torch.device(device)
    def is_floating_point(self):return self.dtype in (torch.float16,torch.bfloat16,torch.float32)
class Linear:
    def __init__(self):
        self.compute_dtype=torch.float16
        nested=types.SimpleNamespace(absmax=Tensor(torch.float32),code=Tensor(torch.float32),offset=None)
        state=types.SimpleNamespace(quant_type='nf4',nested=True,state2=nested,dtype=torch.bfloat16,
             absmax=Tensor(torch.uint8),code=Tensor(torch.float32),offset=Tensor(torch.float32))
        self.weight=Tensor(torch.uint8);self.weight.quant_type='nf4';self.weight.bnb_quantized=True;self.weight.quant_state=state
class Model:
    is_loaded_in_4bit=True
    def __init__(self):self.linear=Linear();self.fp=Tensor();self.buffer=Tensor(torch.float32);self.extra=[]
    def named_modules(self):return [('',self),('linear',self.linear)]+self.extra
    def named_parameters(self):return [('linear.weight',self.linear.weight),('norm.weight',self.fp)]
    def named_buffers(self):return [('rotary.inv_freq',self.buffer)]
class LoaderRegression(unittest.TestCase):
    def setUp(self):
        self.path=DATA/'package_v1/model_metadata';self.before=sha(self.path/'config.json')
        real=importlib.metadata.version
        self.patch=patch('importlib.metadata.version',side_effect=lambda n:'0.48.2' if n=='bitsandbytes' else real(n));self.patch.start();self.addCleanup(self.patch.stop)
    def test_actual_transformers4573_pretrained_bf16_overrides_separate_fp16(self):
        from transformers import AutoConfig,BitsAndBytesConfig
        from transformers.quantizers.auto import AutoHfQuantizer
        self.assertEqual(importlib.metadata.version('transformers'),'4.57.3')
        config=AutoConfig.from_pretrained(str(self.path),local_files_only=True)
        separate=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_compute_dtype=torch.float16,bnb_4bit_quant_type='nf4',bnb_4bit_use_double_quant=True)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always');effective=AutoHfQuantizer.merge_quantization_configs(config.quantization_config,separate)
        self.assertEqual(effective.bnb_4bit_compute_dtype,torch.bfloat16)
        self.assertTrue(any('will be used' in str(w.message) for w in caught))
    def test_actual_transformers_merge_corrected_config_fp16(self):
        from transformers.quantizers.auto import AutoHfQuantizer
        config,audit=memory_config(self.path)
        effective=AutoHfQuantizer.merge_quantization_configs(config.quantization_config,None)
        self.assertEqual(effective.bnb_4bit_compute_dtype,torch.float16)
        self.assertEqual(effective.bnb_4bit_quant_type,'nf4');self.assertTrue(effective.bnb_4bit_use_double_quant)
    def test_only_compute_dtype_changes_original_config_bytes_and_dtype_preserved(self):
        config,audit=memory_config(self.path);original=read(self.path/'config.json')
        self.assertEqual(sha(self.path/'config.json'),self.before)
        self.assertEqual(config.dtype,torch.bfloat16)
        self.assertEqual(config.quantization_config,{**original['quantization_config'],'bnb_4bit_compute_dtype':'float16'})
        self.assertEqual(audit['changed_quantization_fields'],['bnb_4bit_compute_dtype'])
    def test_engine_passes_correct_config_dtype_and_no_competing_quantization_kwarg(self):
        from .portable import inference as module
        from transformers import AutoModelForCausalLM
        fake=MagicMock();fake.generation_config.to_dict.return_value={'fixture':True}
        spec={'fixture':'read-only model identity'};tok=types.SimpleNamespace(eos_token_id=1,pad_token_id=2)
        with contextlib.ExitStack() as stack:
            stack.enter_context(patch.object(module,'tokenizer',return_value=tok));stack.enter_context(patch.object(module,'verify_tokens'))
            stack.enter_context(patch.object(module,'environment',return_value={'compatibility_errors':[]}))
            stack.enter_context(patch.object(module,'verify_model',return_value=spec));stack.enter_context(patch.object(module,'inspect_model',return_value=good_report()))
            for name in ('reset_peak_memory_stats','synchronize','max_memory_allocated','max_memory_reserved'):stack.enter_context(patch.object(torch.cuda,name,return_value=0))
            loader=stack.enter_context(patch.object(AutoModelForCausalLM,'from_pretrained',return_value=fake))
            module.Engine(DATA/'package_v1',self.path,[],{'seed':42,'version':'fixture'})
        kwargs=loader.call_args.kwargs
        self.assertEqual(kwargs['dtype'],torch.float16);self.assertNotIn('torch_dtype',kwargs);self.assertNotIn('quantization_config',kwargs)
        self.assertEqual(kwargs['config'].quantization_config['bnb_4bit_compute_dtype'],'float16')
        self.assertEqual(kwargs['device_map'],{'':'cuda:0'});self.assertTrue(kwargs['local_files_only'])
        self.assertEqual(sha(self.path/'config.json'),self.before)

class Diagnostics(unittest.TestCase):
    def setUp(self):self.model=Model()
    def inspect(self):
        with patch('torch.is_tensor',side_effect=lambda x:isinstance(x,Tensor)):return inspect_model(self.model,Linear)
    def conditions(self):return {x['condition'] for x in self.inspect()['failed_conditions']}
    def test_valid_nf4_fp16_cuda_contract_retains_bf16_quant_metadata(self):
        result=self.inspect();self.assertTrue(result['valid']);self.assertEqual(result['quant_state_original_dtype_distribution'],{'torch.bfloat16':1});validate_model_report(result)
    def test_loaded4bit_flag_independently_reported(self):
        self.model.is_loaded_in_4bit=False;self.assertEqual(self.conditions(),{'IS_LOADED_IN_4BIT'})
    def test_no_linear4bit_count_reported(self):
        self.model.extra=[];self.model.named_modules=lambda:[('',self.model)]
        self.assertIn('LINEAR4BIT_COUNT_POSITIVE',self.conditions())
    def test_actual_bf16_compute_distribution_reported(self):
        self.model.linear.compute_dtype=torch.bfloat16;r=self.inspect()
        self.assertEqual(r['compute_dtype_distribution'],{'torch.bfloat16':1});self.assertEqual(self.conditions(),{'ALL_LINEAR4BIT_COMPUTE_FP16'})
    def test_quant_state_nf4_independently_reported(self):
        self.model.linear.weight.quant_state.quant_type='fp4';self.assertEqual(self.conditions(),{'NF4_DOUBLE_QUANT_STATE'})
    def test_double_quant_required(self):
        self.model.linear.weight.quant_state.state2=None;self.assertIn('NF4_DOUBLE_QUANT_STATE',self.conditions())
    def test_missing_quant_state_gives_diagnostic_not_attribute_error(self):
        self.model.linear.weight.quant_state=types.SimpleNamespace();self.assertIn('NF4_DOUBLE_QUANT_STATE',self.conditions())
    def test_original_packed_storage_required(self):
        self.model.linear.weight.bnb_quantized=False;self.assertEqual(self.conditions(),{'PREQUANTIZED_UINT8_STORAGE'})
    def test_adapter_flag_independently_reported(self):
        self.model._hf_peft_config_loaded=True;self.assertEqual(self.conditions(),{'NO_PEFT_OR_ADAPTER'})
    def test_all_parameters_on_cuda0_required(self):
        self.model.fp.device=torch.device('cpu');self.assertEqual(self.conditions(),{'ALL_PARAMETERS_CUDA0'})
    def test_buffers_on_cuda0_required_fp32_rotary_allowed(self):
        self.model.buffer.device=torch.device('cpu');self.assertEqual(self.conditions(),{'ALL_BUFFERS_CUDA0'})
    def test_quant_state_tensors_on_cuda0_required(self):
        self.model.linear.weight.quant_state.absmax.device=torch.device('cpu');self.assertEqual(self.conditions(),{'QUANT_STATE_TENSORS_CUDA0'})
    def test_floating_parameters_fp16_required(self):
        self.model.fp.dtype=torch.bfloat16;self.assertEqual(self.conditions(),{'FLOATING_PARAMETERS_FP16'})
    def test_multiple_failures_all_preserved(self):
        self.model.is_loaded_in_4bit=False;self.model.linear.compute_dtype=torch.bfloat16;self.model.peft_config={'a':1};self.model.fp.device=torch.device('cpu')
        r=self.inspect();self.assertEqual(len(r['failed_conditions']),4)
        with self.assertRaises(ModelValidationError) as ctx:assert_model(r)
        for failure in r['failed_conditions']:self.assertIn(failure['condition'],str(ctx.exception))
    def test_activation_checks_every_observed_forward_not_only_last(self):
        x=activation()['observations'];x['model_logits'].insert(0,{'dtype':'torch.bfloat16','device':'cuda:0','calls':1})
        self.assertFalse(validate_activation(x)['valid'])
    def test_missing_activation_rejected(self):self.assertFalse(validate_activation({})['valid'])
    def test_good_activation_and_report(self):self.assertEqual(validate_activation(activation()['observations']),activation());validate_model_report(good_report())
    def test_importer_does_not_trust_success_flag_alone(self):
        r=good_report();r['compute_dtype_distribution']={'torch.bfloat16':1}
        with self.assertRaises(IntegrityError):validate_model_report(r)

class RecoveryContracts(unittest.TestCase):
    def test_v1_log_export_preserves_bytes_and_never_alters_source(self):
        from .portable.preserve_v1 import preserve
        with tempfile.TemporaryDirectory() as d:
            state=Path(d)/'v1';p=state/'startup_failures/failed.json';p.parent.mkdir(parents=True);p.write_bytes(b'{"actual":"failed"}\n')
            before=sha(p);dest=Path(d)/'logs.zip';receipt=preserve(state,dest)
            self.assertEqual(sha(p),before);self.assertEqual(receipt['startup_failure_files'],1)
            with zipfile.ZipFile(dest) as z:self.assertEqual(z.read('original_state/startup_failures/failed.json'),p.read_bytes())
            with self.assertRaises(IntegrityError):preserve(state,dest)
    def test_missing_v1_logs_reported_not_fabricated(self):
        from .portable.preserve_v1 import preserve
        with tempfile.TemporaryDirectory() as d:
            r=preserve(Path(d)/'absent',Path(d)/'logs.zip');self.assertFalse(r['source_exists']);self.assertEqual(r['preserved_files'],0)
    def test_original_v1_zip_manifest_and_inputs_unchanged(self):
        self.assertEqual(sha(DATA/'task633b_colab_v1.zip'),'68620aab75bc95975bab73d09a1508071dfbb7e37cdbf94e02bb84ddeb227feb')
        self.assertEqual(digest(read(DATA/'package_v1/manifest.json')),'ba10c6844e8db39c6fbd7adfc585828b205c409290c839a2011b73d0bd08fa2f')
    def test_notebook_compiles_no_install_required_in_recovery(self):
        from .build_package import notebook
        for c in notebook()['cells']:
            if c['cell_type']=='code':compile(''.join(c['source']),c['id'],'exec')
        self.assertIn('Do not rerun Cell1–4',''.join(notebook()['cells'][0]['source']))

if __name__=='__main__':unittest.main()
