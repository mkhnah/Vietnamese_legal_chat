"""Synthetic contract fixtures only, never saved as inference artifacts."""
from .portable.core import digest

def good_report():
    return {'is_loaded_in_4bit':True,'linear4bit_modules':1,'compute_dtype_distribution':{'torch.float16':1},
       'packed_storage_dtype_distribution':{'torch.uint8':1},'prequantized_flag_distribution':{'True':1},'quant_state_type_distribution':{'nf4':1},'quant_state_nested_distribution':{'True':1},
       'quant_state_original_dtype_distribution':{'torch.bfloat16':1},'parameter_device_distribution':{'cuda:0':2},
       'buffer_device_distribution':{'cuda:0':1},'buffer_dtype_distribution':{'torch.float32':1},
       'floating_parameter_dtype_distribution':{'torch.float16':1},'quant_state_tensor_device_distribution':{'cuda:0':5},
       'adapter_checks':{'peft_config_present':False,'hf_peft_config_loaded':False,'peft_module_names':[],'lora_parameter_names':[]},
       'failed_conditions':[],'valid':True}

def activation():
    return {'observations':{k:[{'dtype':'torch.float16','device':'cuda:0','calls':2}] for k in ('linear4bit_input','linear4bit_output','model_logits')},'failed_conditions':[],'valid':True}

def validation(spec):
    return {'before':good_report(),'after':good_report(),'activation':activation(),
       'source_config_sha256_after':spec['files']['config.json']['sha256'],
       'source_artifact_digest_after_first_inference':digest(spec)}
