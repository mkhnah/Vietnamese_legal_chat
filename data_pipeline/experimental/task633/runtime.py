"""Exact historical model, local-files-only runtime. Missing weights/backend fail closed."""
import importlib.metadata,platform,time,resource
from .common import *

def dependencies():
    out={}
    for p in ('torch','transformers','bitsandbytes','accelerate','peft','trl','mlx','mlx-lm','llama-cpp-python'):
        try:out[p]=importlib.metadata.version(p)
        except importlib.metadata.PackageNotFoundError:out[p]=None
    return out

def model_snapshot():
    return Path.home()/'.cache/huggingface/hub'/('models--'+MODEL.replace('/','--'))/'snapshots'/REVISION

def probe(path=None):
    start=time.perf_counter();path=Path(path or model_snapshot());versions=dependencies();blockers=[]
    if not path.is_dir():blockers.append('EXACT_MODEL_SNAPSHOT_MISSING')
    weightfiles=list(path.glob('*.safetensors'))+list(path.glob('pytorch_model*.bin')) if path.is_dir() else []
    if not weightfiles:blockers.append('MODEL_WEIGHTS_MISSING')
    if any(path.glob('adapter*')) if path.is_dir() else False:blockers.append('PROJECT_ADAPTER_NOT_ALLOWED_FOR_BASELINE')
    for package in ('bitsandbytes','accelerate'):
        if versions[package] is None:blockers.append('MISSING_PACKAGE_'+package)
    import torch
    cuda=torch.cuda.is_available()
    if not cuda:blockers.append('CONFIGURED_BNB_CUDA_BACKEND_UNAVAILABLE')
    model_limit=None;quant=None
    if (path/'config.json').is_file():
        cfg=strict_load(path/'config.json');model_limit=cfg.get('max_position_embeddings');quant=cfg.get('quantization_config')
        if cfg.get('model_type')!='qwen2' or not quant or quant.get('quant_method')!='bitsandbytes' or not quant.get('load_in_4bit'):
            blockers.append('MODEL_CONFIG_OR_QUANTIZATION_MISMATCH')
    return {'status':'BLOCKED' if blockers else 'ARTIFACTS_PRESENT_NOT_YET_INFERENCE_VERIFIED','model':MODEL,'revision':REVISION,
            'path':str(path),'weight_files':[{'name':p.name,'bytes':p.stat().st_size} for p in weightfiles],
            'blockers':blockers,'versions':versions,'device_requested':'cuda','cuda_available':cuda,
            'mps_available_in_this_process':bool(torch.backends.mps.is_available()),'platform':platform.platform(),'machine':platform.machine(),
            'quantization_observed':quant,'context_limit_observed':model_limit,'project_adapter':None,
            'peak_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'elapsed_seconds':time.perf_counter()-start,
            'weights_downloaded':False,'model_loaded':False,'generation_called':False}

class LocalBaseModel:
    def __init__(self,path,artifact_manifest,expected_manifest_digest):
        self.path=Path(path);manifest=strict_load(artifact_manifest)
        if digest(manifest)!=expected_manifest_digest or manifest['model']!=MODEL or manifest['revision']!=REVISION or manifest.get('project_adapter') is not None:
            raise ContractError('untrusted or wrong model artifact manifest')
        for name,h in manifest['files'].items():
            p=self.path/name
            if Path(name).is_absolute() or '..' in Path(name).parts or p.is_symlink() or sha(p)!=h:raise ContractError('model artifact binding mismatch')
        for name in ('config.json','generation_config.json'):
            if sha(self.path/name)!=sha(DATA/'model_metadata'/name):raise ContractError('local model metadata differs from pinned historical revision')
        self.readiness=probe(path)
        if self.readiness['blockers']:raise ContractError('runtime blocked: '+str(self.readiness['blockers']))
        # The explicit local manifest must cover every model file; no remote fallback or adapter injection.
        if {str(p.relative_to(self.path)) for p in self.path.rglob('*') if p.is_file()}!=set(manifest['files']):raise ContractError('unregistered model file')
        from transformers import AutoModelForCausalLM,BitsAndBytesConfig
        import torch
        quant=dict(strict_load(self.path/'config.json')['quantization_config'])
        quant['bnb_4bit_compute_dtype']='float16'  # T4 does not provide the BF16 path from upstream metadata.
        self.model=AutoModelForCausalLM.from_pretrained(str(self.path),local_files_only=True,trust_remote_code=False,
                device_map={'':'cuda:0'},torch_dtype=torch.float16,quantization_config=BitsAndBytesConfig.from_dict(quant))
        self.model.eval()
        if not getattr(self.model,'is_loaded_in_4bit',False):raise ContractError('expected actual four-bit model')
        if getattr(self.model,'peft_config',None):raise ContractError('project adapter present in baseline')
        modules=[m for m in self.model.modules() if type(m).__name__=='Linear4bit']
        if not modules or any(m.compute_dtype!=torch.float16 for m in modules):raise ContractError('actual four-bit compute dtype differs from T4 FP16 recipe')
        self.readiness['actual_linear4bit_module_count']=len(modules)
        # Resolve inherited sampling defaults once, before all comparisons; record full effective config.
        self.model.generation_config.do_sample=False
        self.model.generation_config.num_beams=1
        self.model.generation_config.temperature=None
        self.model.generation_config.top_k=None
        self.model.generation_config.top_p=None
        self.model.generation_config.repetition_penalty=1.0
        self.readiness['effective_generation_config']=self.model.generation_config.to_dict()
        self.readiness['effective_quantization_compute_dtype']='float16'

    def generate(self,messages,tokenizer,cfg):
        import torch
        ids=tokenizer.tokenizer.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,return_tensors='pt').to('cuda:0')
        limit=getattr(self.model.config,'max_position_embeddings',None)
        if not isinstance(limit,int) or ids.shape[1]+cfg['max_new_tokens']>min(cfg['max_total_tokens'],limit):raise ContractError('actual model context limit exceeded')
        torch.manual_seed(cfg['seed']);torch.cuda.reset_peak_memory_stats();start=time.perf_counter()
        with torch.inference_mode():
            result=self.model.generate(ids,attention_mask=torch.ones_like(ids),do_sample=False,num_beams=1,max_new_tokens=cfg['max_new_tokens'],pad_token_id=tokenizer.tokenizer.pad_token_id,eos_token_id=tokenizer.tokenizer.eos_token_id)
        answer=result[0,ids.shape[1]:].tolist()
        return {'raw_text':tokenizer.tokenizer.decode(answer,skip_special_tokens=True),'generated_token_ids':answer,
                'input_tokens':ids.shape[1],'generated_tokens':len(answer),'seconds':time.perf_counter()-start,
                'cuda_peak_allocated_bytes':torch.cuda.max_memory_allocated(),'cuda_peak_reserved_bytes':torch.cuda.max_memory_reserved()}

if __name__=='__main__':
    result=probe();publish(DOCS/'model_runtime_readiness.json',result);print(canonical(result).decode())
