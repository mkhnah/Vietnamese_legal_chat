"""Independent conditions, no dequantization or modification of loaded parameters."""
import copy
from collections import Counter
from .core import *

class ModelValidationError(IntegrityError):
    def __init__(self,report,raw_inference=None):
        self.diagnostics=report;self.raw_inference=raw_inference
        super().__init__('model validation failed: '+canonical(report).decode())

def memory_config(model_path):
    from transformers import AutoConfig
    path=Path(model_path)/'config.json';before=sha(path)
    config=AutoConfig.from_pretrained(str(model_path),local_files_only=True,trust_remote_code=False)
    original=copy.deepcopy(config.quantization_config)
    original_dict=original.to_dict() if hasattr(original,'to_dict') else copy.deepcopy(original)
    if not isinstance(original_dict,dict) or original_dict.get('quant_method')!='bitsandbytes' or not original_dict.get('load_in_4bit') or original_dict.get('bnb_4bit_quant_type')!='nf4' or not original_dict.get('bnb_4bit_use_double_quant'):raise IntegrityError('prequantized NF4/double config required')
    effective=copy.deepcopy(original_dict);effective['bnb_4bit_compute_dtype']='float16'
    config.quantization_config=effective  # critical: mutate in-memory pretrained config, NOT a competing kwarg
    changed=[k for k in set(original_dict)|set(effective) if original_dict.get(k)!=effective.get(k)]
    if changed not in ([],['bnb_4bit_compute_dtype']) or sha(path)!=before:raise IntegrityError('unexpected quantization/config mutation')
    return config,{'method':'pretrained_AutoConfig_in_memory_override','original_quantization_config':original_dict,
       'effective_quantization_config':effective,'changed_quantization_fields':changed,'dtype_argument':'float16',
       'source_config_sha256_before':before,'source_config_sha256_after':sha(path),'disk_config_modified':False,
       'separate_quantization_config_argument':False,'dequantize_or_requantize':False}

def cuda0(tensor):return getattr(getattr(tensor,'device',None),'type',None)=='cuda' and getattr(tensor.device,'index',None)==0

def inspect_model(model,linear4bit_type=None):
    import torch
    if linear4bit_type is None:
        from bitsandbytes.nn import Linear4bit
        linear4bit_type=Linear4bit
    modules=[(n,m) for n,m in model.named_modules() if isinstance(m,linear4bit_type)]
    storage=Counter();prequantized=Counter();compute=Counter();quant=Counter();nested=Counter();state_dtype=Counter();qdevices=Counter();badcompute=[];badstate=[];badstorage=[];badqtensors=[]
    for name,m in modules:
        compute[str(getattr(m,'compute_dtype',None))]+=1
        if getattr(m,'compute_dtype',None)!=torch.float16:badcompute.append(name)
        weight=getattr(m,'weight',None);state=getattr(weight,'quant_state',None)
        storage[str(getattr(weight,'dtype',None))]+=1;prequantized[str(getattr(weight,'bnb_quantized',False))]+=1
        quant[str(getattr(state,'quant_type',None))]+=1;nested[str(getattr(state,'nested',False))]+=1;state_dtype[str(getattr(state,'dtype',None))]+=1
        if state is None or getattr(state,'quant_type',None)!='nf4' or not getattr(state,'nested',False) or getattr(state,'state2',None) is None or getattr(weight,'quant_type',None)!='nf4':badstate.append(name)
        if getattr(weight,'dtype',None)!=torch.uint8 or not getattr(weight,'bnb_quantized',False):badstorage.append(name)
        for label,st in [('primary',state),('nested',getattr(state,'state2',None))]:
            if st is None:continue
            for field in ('absmax','code','offset'):
                tensor=getattr(st,field,None)
                if field in ('absmax','code') and not torch.is_tensor(tensor):badqtensors.append(name+'.'+label+'.'+field+':missing')
                if torch.is_tensor(tensor):
                    qdevices[str(tensor.device)]+=1
                    if not cuda0(tensor):badqtensors.append(name+'.'+label+'.'+field)
    params=list(model.named_parameters());buffers=list(model.named_buffers());pdevices=Counter(str(p.device) for _,p in params);bdevices=Counter(str(p.device) for _,p in buffers)
    floats=Counter(str(p.dtype) for _,p in params if p.is_floating_point());btypes=Counter(str(p.dtype) for _,p in buffers)
    badparams=[n for n,p in params if not cuda0(p)];badbuffers=[n for n,p in buffers if not cuda0(p)]
    badfloat=[n for n,p in params if p.is_floating_point() and p.dtype!=torch.float16]
    adapters={'peft_config_present':bool(getattr(model,'peft_config',None)),
       'hf_peft_config_loaded':bool(getattr(model,'_hf_peft_config_loaded',False)),
       'peft_module_names':[n for n,m in model.named_modules() if type(m).__module__.startswith('peft.')],
       'lora_parameter_names':[n for n,p in params if 'lora_' in n.lower()]}
    failed=[]
    def require(ok,condition,observed):
        if not ok:failed.append({'condition':condition,'observed':observed})
    require(getattr(model,'is_loaded_in_4bit',False) is True,'IS_LOADED_IN_4BIT',getattr(model,'is_loaded_in_4bit',None))
    require(bool(modules),'LINEAR4BIT_COUNT_POSITIVE',len(modules))
    require(bool(modules) and not badcompute,'ALL_LINEAR4BIT_COMPUTE_FP16',{'distribution':dict(compute),'bad_modules':badcompute})
    require(bool(modules) and not badstate,'NF4_DOUBLE_QUANT_STATE',{'quant_type':dict(quant),'nested':dict(nested),'bad_modules':badstate})
    require(bool(modules) and not badstorage,'PREQUANTIZED_UINT8_STORAGE',badstorage)
    require(not any(adapters.values()),'NO_PEFT_OR_ADAPTER',adapters)
    require(bool(params) and not badparams,'ALL_PARAMETERS_CUDA0',badparams)
    require(not badbuffers,'ALL_BUFFERS_CUDA0',badbuffers)
    require(bool(qdevices) and not badqtensors,'QUANT_STATE_TENSORS_CUDA0',badqtensors)
    require(bool(floats) and not badfloat,'FLOATING_PARAMETERS_FP16',{'distribution':dict(floats),'bad_parameters':badfloat})
    return {'is_loaded_in_4bit':getattr(model,'is_loaded_in_4bit',False),'linear4bit_modules':len(modules),
       'compute_dtype_distribution':dict(compute),'packed_storage_dtype_distribution':dict(storage),'prequantized_flag_distribution':dict(prequantized),'quant_state_type_distribution':dict(quant),'quant_state_nested_distribution':dict(nested),
       'quant_state_original_dtype_distribution':dict(state_dtype),'parameter_device_distribution':dict(pdevices),
       'buffer_device_distribution':dict(bdevices),'buffer_dtype_distribution':dict(btypes),'floating_parameter_dtype_distribution':dict(floats),
       'quant_state_tensor_device_distribution':dict(qdevices),'adapter_checks':adapters,'failed_conditions':failed,
       'valid':not failed,'quant_state_original_dtype_policy':'observed, not cast; quantization metadata may retain BF16/FP32; FP16 applies to compute and floating model parameters'}

def assert_model(report,raw_inference=None):
    if report['failed_conditions']:raise ModelValidationError(report,raw_inference)

def validate_activation(report):
    expected={'dtype':'torch.float16','device':'cuda:0'}
    failures=[]
    for key in ('linear4bit_input','linear4bit_output','model_logits'):
        values=report.get(key,[])
        if not isinstance(values,list) or not values or any(not isinstance(x,dict) or x!={'dtype':expected['dtype'],'device':expected['device'],'calls':x.get('calls')} or not isinstance(x.get('calls'),int) or isinstance(x['calls'],bool) or x['calls']<1 for x in values):failures.append({'condition':'SMOKE_'+key.upper()+'_FP16_CUDA0','observed':values})
    return {'observations':report,'failed_conditions':failures,'valid':not failures}

def validate_model_report(report):
    """Import-time structural verification of producer diagnostics, not hardware attestation."""
    n=report.get('linear4bit_modules')
    if report.get('valid') is not True or report.get('failed_conditions')!=[] or report.get('is_loaded_in_4bit') is not True or not isinstance(n,int) or isinstance(n,bool) or n<1:raise IntegrityError('missing/failed actual model diagnostics')
    for key,expected in [('compute_dtype_distribution',{'torch.float16':n}),('quant_state_type_distribution',{'nf4':n}),('quant_state_nested_distribution',{'True':n}),('packed_storage_dtype_distribution',{'torch.uint8':n}),('prequantized_flag_distribution',{'True':n})]:
        if report.get(key)!=expected:raise IntegrityError('diagnostic distribution mismatch: '+key)
    for key in ('parameter_device_distribution','quant_state_tensor_device_distribution'):
        if set(report.get(key,{}))!={'cuda:0'} or report[key]['cuda:0']<1:raise IntegrityError('diagnostic CUDA placement: '+key)
    if set(report.get('buffer_device_distribution',{}))-{'cuda:0'} or set(report.get('floating_parameter_dtype_distribution',{}))!={'torch.float16'}:raise IntegrityError('diagnostic parameter dtype/buffer device')
    adapters=report.get('adapter_checks',{})
    if set(adapters)!={'peft_config_present','hf_peft_config_loaded','peft_module_names','lora_parameter_names'} or any(adapters.values()):raise IntegrityError('diagnostic adapter evidence')
    return report
