"""CUDA/T4 only; imports heavy dependencies only in explicit runtime functions."""
import importlib.metadata,platform,sys,time,subprocess,shutil,os
from pathlib import Path
from .core import *
from .diagnostics import memory_config,inspect_model,assert_model,ModelValidationError,validate_activation
EXPECTED={'torch':'2.9.1','transformers':'4.57.3','accelerate':'1.11.0','bitsandbytes':'0.48.2',
          'tokenizers':'0.22.1','huggingface-hub':'0.36.0','safetensors':'0.6.2','numpy':'2.2.6','packaging':'25.0'}

def environment(require_cuda=True):
    versions={}
    for name in EXPECTED:
        try:versions[name]=importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:versions[name]=None
    result={'python':platform.python_version(),'platform':platform.platform(),'packages':versions,'backend':'transformers-bitsandbytes-CUDA','project_adapter':None}
    try:
        import torch
        result.update(cuda_available=torch.cuda.is_available(),torch_cuda_version=torch.version.cuda,
           gpu_name=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
           gpu_vram_bytes=torch.cuda.get_device_properties(0).total_memory if torch.cuda.is_available() else None,
           compute_capability=list(torch.cuda.get_device_capability(0)) if torch.cuda.is_available() else None)
        if torch.cuda.is_available():
            result['cuda_matrix_probe']=float((torch.ones((2,2),device='cuda',dtype=torch.float16)@torch.ones((2,2),device='cuda',dtype=torch.float16)).sum().item())
    except ImportError:result['cuda_available']=False
    result['package_freeze']=subprocess.run([sys.executable,'-m','pip','freeze','--all'],text=True,capture_output=True,check=True).stdout.splitlines()
    result['pip_check']=subprocess.run([sys.executable,'-m','pip','check'],text=True,capture_output=True)
    check=result.pop('pip_check');result['pip_check']={'exit_code':check.returncode,'stdout':check.stdout,'stderr':check.stderr}
    result['compatibility_errors']=[]
    if not (3,10)<=sys.version_info[:2]<(3,14):result['compatibility_errors'].append('supported Python3.10-3.13 required')
    for name,wanted in EXPECTED.items():
        actual=versions[name]
        if actual is None or actual.split('+')[0]!=wanted:result['compatibility_errors'].append('package mismatch: '+name)
    if require_cuda and (not result.get('cuda_available') or 'T4' not in (result.get('gpu_name') or '')):result['compatibility_errors'].append('Tesla T4 CUDA required; no device/model fallback')
    if check.returncode:result['compatibility_errors'].append('pip check failed')
    return result

def tokenizer(root):
    from transformers import AutoTokenizer
    root=Path(root);expected=read(root/'tokenizer_identity.json')
    for name,spec in expected['files'].items():
        if sha(root/'tokenizer'/name)!=spec['sha256']:raise IntegrityError('tokenizer file mismatch')
    tok=AutoTokenizer.from_pretrained(str(root/'tokenizer'),local_files_only=True,trust_remote_code=False,use_fast=True)
    if not tok.is_fast or hashlib.sha256(tok.chat_template.encode()).hexdigest()!=expected['chat_template_sha256'] or tok.eos_token_id!=expected['eos_id'] or tok.pad_token_id!=expected['pad_id']:raise IntegrityError('actual tokenizer/template/EOS/pad mismatch')
    tok.padding_side='right';return tok

def verify_tokens(rows,tok,cfg):
    for r in rows:
        n=len(tok.apply_chat_template(r['messages'],tokenize=True,add_generation_prompt=True))
        ctx=len(tok(r['context']['text'],add_special_tokens=False)['input_ids'])
        if n!=r['context']['budget']['prompt_tokens'] or ctx!=r['context']['budget']['evidence_context_tokens'] or ctx>cfg['context_tokens'] or n+cfg['max_new_tokens']>cfg['max_total_tokens']:raise IntegrityError('actual token/prompt budget drift')

def prepare_model(root,target,allow_download=False):
    """Only exact file/revision, small metadata from package, optional explicitly authorized weight download."""
    root=Path(root);target=Path(target);spec=read(root/'model_artifacts.json');target.mkdir(parents=True,exist_ok=True)
    for name in ('config.json','generation_config.json'):
        source=root/'model_metadata'/name;dest=target/name
        if dest.exists() and sha(dest)!=spec['files'][name]['sha256']:raise IntegrityError('existing metadata changed')
        if not dest.exists():shutil.copyfile(source,dest)
    name='model.safetensors';dest=target/name
    if not dest.exists():
        from huggingface_hub import hf_hub_download
        # Cache is used when offline. The default never initiates a model download.
        cached=hf_hub_download(MODEL,name,revision=REVISION,local_files_only=not allow_download)
        if sha(cached)!=spec['files'][name]['sha256']:raise IntegrityError('cached/downloaded weight identity mismatch')
        shutil.copyfile(cached,dest)
    return verify_model(root,target)

def verify_model(root,target):
    root=Path(root);target=Path(target);spec=read(root/'model_artifacts.json')
    if (spec['model'],spec['revision'])!=(MODEL,REVISION) or spec['project_adapter'] is not None:raise IntegrityError('wrong model revision/adapter')
    if files(target)!=set(spec['files']):raise IntegrityError('model inventory differs; adapters/extra files forbidden')
    for name,binding in spec['files'].items():
        p=target/name
        if p.stat().st_size!=binding['bytes'] or sha(p)!=binding['sha256']:raise IntegrityError('model file identity mismatch: '+name)
    return spec

class Engine:
    def __init__(self,root,model_path,rows,cfg):
        import torch
        from transformers import AutoModelForCausalLM
        self.root=Path(root);self.cfg=cfg;self.tok=tokenizer(root);verify_tokens(rows,self.tok,cfg)
        env=environment()
        if env['compatibility_errors']:raise IntegrityError('runtime compatibility: '+str(env['compatibility_errors']))
        spec=verify_model(root,model_path);metadata=read(Path(model_path)/'config.json');quant=dict(metadata['quantization_config'])
        pretrained_config,override=memory_config(model_path)
        self.model_path=Path(model_path)
        if metadata['model_type']!='qwen2' or metadata['max_position_embeddings']!=32768 or quant['bnb_4bit_quant_type']!='nf4' or not quant['bnb_4bit_use_double_quant'] or not quant['load_in_4bit']:raise IntegrityError('model context/quantization protocol')
        torch.backends.cuda.matmul.allow_tf32=False
        os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
        torch.manual_seed(cfg['seed']);torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();start=time.perf_counter()
        self.model=AutoModelForCausalLM.from_pretrained(str(model_path),local_files_only=True,trust_remote_code=False,
             device_map={'':'cuda:0'},config=pretrained_config,dtype=torch.float16,attn_implementation='eager')
        self.model.eval();torch.cuda.synchronize();elapsed=time.perf_counter()-start
        validation=inspect_model(self.model)
        validation['configuration_override']=override
        assert_model(validation)
        # Verify original bytes again after loading. No save_pretrained/dequantize/requantize.
        if verify_model(root,model_path)!=spec:raise IntegrityError('source model artifacts changed during load')
        gc=self.model.generation_config
        gc.do_sample=False;gc.num_beams=1;gc.temperature=None;gc.top_k=None;gc.top_p=None;gc.repetition_penalty=1.0
        self.runtime={'environment':env,'model_artifacts':spec,'model_artifact_digest':digest(spec),
          'tokenizer_identity_digest':digest(read(self.root/'tokenizer_identity.json')),'prompt_version':cfg['version'],'decoding':cfg,
          'effective_generation_config':gc.to_dict(),'per_call_overrides':{'max_new_tokens':512,'do_sample':False,'num_beams':1,'eos_token_id':self.tok.eos_token_id,'pad_token_id':self.tok.pad_token_id},
          'attention_implementation':'eager','allow_tf32':False,'quantization_compute_dtype':'float16','linear4bit_modules':validation['linear4bit_modules'],
          'load_validation':validation,'pretrained_config_override':override,'loader_protocol':'task633b-prequantized-autoconfig-fp16-v2',
          'model_load_seconds':elapsed,'model_load_peak_allocated_bytes':torch.cuda.max_memory_allocated(),'model_load_peak_reserved_bytes':torch.cuda.max_memory_reserved()}
    def generate(self,r):
        import torch
        ids=self.tok.apply_chat_template(r['messages'],tokenize=True,add_generation_prompt=True,return_tensors='pt').to('cuda:0')
        if ids.shape[1]+512>min(self.cfg['max_total_tokens'],self.model.config.max_position_embeddings):raise IntegrityError('actual model context overflow')
        before=inspect_model(self.model);assert_model(before)
        observed={}
        def observe(key,t):
            value={'dtype':str(t.dtype),'device':str(t.device)}
            values=observed.setdefault(key,[])
            for item in values:
                if item['dtype']==value['dtype'] and item['device']==value['device']:
                    item['calls']+=1;return
            values.append({**value,'calls':1})
        def prehook(module,args):
            if args:observe('linear4bit_input',args[0])
        def posthook(module,args,result):observe('linear4bit_output',result)
        def model_hook(module,args,result):
            logits=getattr(result,'logits',None)
            if logits is not None:observe('model_logits',logits)
        from bitsandbytes.nn import Linear4bit
        first=next(m for m in self.model.modules() if isinstance(m,Linear4bit))
        handles=[first.register_forward_pre_hook(prehook),first.register_forward_hook(posthook),self.model.register_forward_hook(model_hook)]
        torch.manual_seed(self.cfg['seed']);torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();start=time.perf_counter()
        try:
            with torch.inference_mode():
                result=self.model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=512,do_sample=False,num_beams=1,
                             eos_token_id=self.tok.eos_token_id,pad_token_id=self.tok.pad_token_id)
        finally:
            for handle in handles:handle.remove()
        torch.cuda.synchronize();seconds=time.perf_counter()-start;tokens=result[0,ids.shape[1]:].tolist()
        inference={'raw_text':self.tok.decode(tokens,skip_special_tokens=True),'generated_token_ids':tokens,'input_tokens':ids.shape[1],
          'output_tokens':len(tokens),'seconds':seconds,'tokens_per_second':len(tokens)/seconds if seconds else None,
          'ended_with_eos':bool(tokens and tokens[-1]==self.tok.eos_token_id),'hit_max_output_tokens':len(tokens)==512,
          'possibly_truncated':len(tokens)==512 and (not tokens or tokens[-1]!=self.tok.eos_token_id),
          'gpu_peak_allocated_bytes':torch.cuda.max_memory_allocated(),'gpu_peak_reserved_bytes':torch.cuda.max_memory_reserved()}
        after=inspect_model(self.model);activation=validate_activation(observed)
        inference['runtime_validation']={'before':before,'after':after,'activation':activation,
          'source_config_sha256_after':sha(self.model_path/'config.json')}
        if not hasattr(self,'source_digest_after_inference'):
            try:self.source_digest_after_inference=digest(verify_model(self.root,self.model_path))
            except Exception as e:raise ModelValidationError({'failed_conditions':[{'condition':'POST_INFERENCE_SOURCE_ARTIFACT_IDENTITY','observed':str(e)}]},inference) from e
        inference['runtime_validation']['source_artifact_digest_after_first_inference']=self.source_digest_after_inference
        assert_model(after,inference);assert_model(activation,inference)
        if inference['runtime_validation']['source_config_sha256_after']!=self.runtime['pretrained_config_override']['source_config_sha256_before']:
            raise ModelValidationError({'failed_conditions':[{'condition':'SOURCE_CONFIG_BYTES_CHANGED'}]},inference)
        return inference
    def failure_resources(self):
        import torch
        return {'gpu_peak_allocated_bytes':torch.cuda.max_memory_allocated(),'gpu_peak_reserved_bytes':torch.cuda.max_memory_reserved()}
