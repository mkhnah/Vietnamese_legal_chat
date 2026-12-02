"""Explicit future execution primitives. Every backward/train path rechecks the original Gold gate."""
import json,hashlib,importlib.metadata,os,sys,time,uuid
from pathlib import Path
from .common import *
TARGETS=['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj']

class TokenMeter:
    def __init__(self,limit,consumed=0):
        if type(limit) is not int or type(consumed) is not int or not 0<=consumed<=limit or limit<=0:raise ContractError('invalid supervised-token meter')
        self.limit=limit;self.consumed=consumed
    def add(self,n):
        if type(n) is not int or n<=0 or self.consumed+n>self.limit:raise ContractError('supervised-token budget exceeded/invalid')
        self.consumed+=n;return self.consumed

def require_budget(m):
    for k in ('max_steps','supervised_token_budget'):
        if type(m.get(k)) is not int or m[k]<=0:raise ContractError('positive pinned '+k+' required')
    return m

def approved(manifest,expected,tokenizer,migration_approval=None):
    from .release import approved_data
    features,counts,m=approved_data(manifest,expected,tokenizer,migration_approval)
    require_budget(m)
    if m.get('base_model')!=MODEL or m.get('base_revision')!=REVISION or m.get('base_weights_sha256')!=WEIGHTS:raise ContractError('release base model mismatch')
    if m.get('max_sequence_length')!=2048:raise ContractError('training max sequence mismatch')
    if not m.get('benchmark_protection_manifest_digest') or not m.get('approved_training_recipe_digest'):raise ContractError('missing benchmark/recipe pin')
    if m['approved_training_recipe_digest']!=digest(read(DOCS/'QLORA_V2_CONFIG.json')):raise ContractError('approved recipe differs from actual Task634 candidate configuration')
    return features,counts,m

def validate_targets(model):
    from collections import Counter
    from bitsandbytes.nn import Linear4bit
    targets=Counter(n.rsplit('.',1)[-1] for n,x in model.named_modules() if isinstance(x,Linear4bit))
    expected={x:model.config.num_hidden_layers for x in TARGETS}
    if dict(targets)!=expected:raise ContractError('actual Linear4bit target mismatch '+str(dict(targets)))
    return dict(targets)

def load_base(package,model_path):
    from data_pipeline.experimental.task633b.recovery_v2.portable.inference import verify_model,tokenizer
    from data_pipeline.experimental.task633b.recovery_v2.portable.diagnostics import memory_config,inspect_model,assert_model
    from transformers import AutoModelForCausalLM
    import torch
    if not torch.cuda.is_available() or 'T4' not in torch.cuda.get_device_name(0):raise ContractError('actual Tesla T4 required')
    spec=verify_model(package,model_path)
    if spec['files']['model.safetensors']['sha256']!=WEIGHTS:raise ContractError('exact weights')
    config,override=memory_config(model_path)
    model=AutoModelForCausalLM.from_pretrained(str(model_path),local_files_only=True,trust_remote_code=False,config=config,dtype=torch.float16,device_map={'':'cuda:0'},attn_implementation='eager')
    report=inspect_model(model);assert_model(report);validate_targets(model)
    if verify_model(package,model_path)!=spec:raise ContractError('disk model changed')
    return model,tokenizer(package),{'model':report,'override':override,'targets':validate_targets(model),'weights_sha256':WEIGHTS,'tokenizer_digest':digest(read(Path(package)/'tokenizer_identity.json'))}

def post_adapter_check(model):
    import torch
    from bitsandbytes.nn import Linear4bit
    params=list(model.named_parameters());trainable=[(n,p) for n,p in params if p.requires_grad]
    if not trainable or any('lora_' not in n for n,p in trainable):raise ContractError('only fresh LoRA parameters may train')
    if any(p.device.type!='cuda' or p.device.index!=0 for _,p in params):raise ContractError('adapter/base placement')
    quant=[m for m in model.modules() if isinstance(m,Linear4bit)]
    if not quant or any(m.compute_dtype!=torch.float16 or m.weight.quant_state.quant_type!='nf4' or not m.weight.quant_state.nested for m in quant):raise ContractError('post-PEFT NF4/FP16/double state')
    # PEFT prepare_model_for_kbit_training intentionally upcasts nonquantized base tensors to FP32.
    # The old unadapted inspect_model(NO_PEFT,FLOATING_PARAMETERS_FP16) is never weakened or reused here.
    return {'adapter_protocol':'task634-fresh-lora-1','trainable_names':[n for n,p in trainable],'trainable_parameters':sum(p.numel() for _,p in trainable),'compute_dtype':'float16','nonquantized_upcast_policy':'PEFT stability FP32; autocast forward FP16; original disk bytes unchanged','valid':True}

def fresh_trainer(base,tokenizer,features,manifest,out,smoke=False):
    from transformers import Trainer,TrainingArguments,set_seed,TrainerCallback
    from peft import prepare_model_for_kbit_training,get_peft_model,LoraConfig
    from datasets import Dataset
    from llm_finetuning_serving.finetune.data_preprocessing import AssistantCollator
    import torch
    if getattr(base,'peft_config',None):raise ContractError('smoke adapter must never be continued as training adapter')
    require_budget(manifest);set_seed(42);base.config.use_cache=False
    base=prepare_model_for_kbit_training(base,use_gradient_checkpointing=True)
    model=get_peft_model(base,LoraConfig(r=16,lora_alpha=32,lora_dropout=0,bias='none',target_modules=TARGETS,task_type='CAUSAL_LM'))
    checked=post_adapter_check(model);budget=manifest['supervised_token_budget'];limit=1 if smoke else manifest['max_steps']
    class BudgetTrainer(Trainer):
        supervised_tokens_consumed=0
        gradient_observation=None
        def compute_loss(self,model,inputs,return_outputs=False,num_items_in_batch=None):
            if model.training:
                n=int((inputs['labels']!=-100).sum().item())
                self.supervised_tokens_consumed=TokenMeter(budget,self.supervised_tokens_consumed).add(n)
            return super().compute_loss(model,inputs,return_outputs=return_outputs,num_items_in_batch=num_items_in_batch)
        def training_step(self,*args,**kwargs):
            loss=super().training_step(*args,**kwargs)
            gs=[p.grad for p in self.model.parameters() if p.requires_grad and p.grad is not None]
            report={'gradient_dtype_distribution':{str(dt):sum(g.dtype==dt for g in gs) for dt in {g.dtype for g in gs}},'gradient_tensors':len(gs),'all_finite':bool(gs) and all(torch.isfinite(g).all().item() for g in gs),'any_nonzero':any(torch.count_nonzero(g).item()>0 for g in gs)}
            self.gradient_observation=report
            if not report['all_finite'] or not report['any_nonzero']:raise ContractError('no finite nonzero LoRA backward gradient')
            return loss
    out=Path(out)
    if out.exists():raise ContractError('fresh output directory required; resume separately checks exact manifest')
    args=TrainingArguments(output_dir=str(out),max_steps=limit,per_device_train_batch_size=1,per_device_eval_batch_size=1,gradient_accumulation_steps=8,learning_rate=2e-4,fp16=True,bf16=False,gradient_checkpointing=True,optim='paged_adamw_8bit',lr_scheduler_type='cosine',seed=42,data_seed=42,eval_strategy='steps',eval_steps=50,save_strategy='steps',save_steps=50,save_total_limit=2,logging_steps=1 if smoke else 5,report_to=[],push_to_hub=False,remove_unused_columns=False,dataloader_num_workers=0,label_names=['labels'],prediction_loss_only=True)
    trainer=BudgetTrainer(model=model,args=args,train_dataset=Dataset.from_list(features['train']),eval_dataset=Dataset.from_list(features['val']),data_collator=AssistantCollator(tokenizer.pad_token_id),processing_class=tokenizer)
    return trainer,checked

def identity(manifest,package,release_digest):
    return {'version':'task634-training-attempt-1','release_digest':release_digest,'model':MODEL,'revision':REVISION,'weights_sha256':WEIGHTS,'tokenizer_digest':digest(read(Path(package)/'tokenizer_identity.json')),'recipe_digest':manifest['approved_training_recipe_digest'],'benchmark_protection_digest':manifest['benchmark_protection_manifest_digest'],'max_steps':manifest['max_steps'],'supervised_token_budget':manifest['supervised_token_budget'],'seed':42,'packages':{n:importlib.metadata.version(n) for n in ['torch','transformers','bitsandbytes','accelerate','peft','datasets']}}

def validate_checkpoint(cp,expected_identity):
    cp=Path(cp)
    if cp.is_symlink() or not cp.is_dir() or not cp.name.startswith('checkpoint-'):raise ContractError('unsafe resume checkpoint')
    seal=read(cp/'task634_checkpoint_manifest.json')
    if seal['run_identity']!=expected_identity:raise ContractError('checkpoint recipe/release/model/env mismatch')
    files={p.name for p in cp.iterdir() if p.is_file()}
    if any(p.is_symlink() or p.is_dir() for p in cp.iterdir()) or files!=set(seal['files'])|{'task634_checkpoint_manifest.json'}:raise ContractError('exact checkpoint inventory')
    if not {'trainer_state.json','optimizer.pt','scheduler.pt','adapter_config.json','adapter_model.safetensors'}<=files:raise ContractError('resume state incomplete')
    for n,h in seal['files'].items():
        if '/' in n or '\\' in n or n in ('.','..') or sha(cp/n)!=h:raise ContractError('checkpoint bytes differ')
    return cp

def checkpoint_seal(cp,run_identity):
    cp=Path(cp);name='task634_checkpoint_manifest.json'
    if (cp/name).exists():raise ContractError('checkpoint already sealed')
    if any(p.is_symlink() or not p.is_file() for p in cp.iterdir()):raise ContractError('checkpoint must contain ordinary files')
    (cp/name).write_bytes(canonical({'run_identity':run_identity,'files':{p.name:sha(p) for p in sorted(cp.iterdir())}})+b'\n')

def execute(package,model_path,manifest_path,release_digest,output,mode='smoke',resume=None,migration_approval=None):
    """No call is made in Task634. Called only on T4 after original semantic approval gates open."""
    import torch
    if mode not in ('smoke','train'):raise ContractError('mode')
    from data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer,verify_model
    tok=tokenizer(package);features,counts,manifest=approved(manifest_path,release_digest,tok,migration_approval)
    rid=identity(manifest,package,release_digest);out=Path(output)
    if resume:
        if mode!='train' or Path(resume).resolve().parent!=out.resolve():raise ContractError('resume only own full-training checkpoints')
        if (out/'execution.json').exists():raise ContractError('completed published attempt cannot be resumed')
        validate_checkpoint(resume,rid)
        if read(out/'run_identity.json')!=rid:raise ContractError('run identity')
    elif out.exists():raise ContractError('fresh smoke/train namespace required')
    if mode=='train':
        smoke=read(Path(manifest['backward_smoke_receipt_path']))
        if smoke.get('status')!='PASS_ACTUAL_CUDA_BACKWARD' or smoke.get('run_identity')!=rid or not smoke.get('gradient_observation',{}).get('all_finite'):raise ContractError('matching actual backward smoke required')
    model,tok,pre=load_base(package,model_path)
    # Trainer constructor is given a fresh temporary name on resume, then its exact output directory is restored.
    fresh=out if not resume else out.with_name(out.name+'-resume-constructor-'+uuid.uuid4().hex)
    trainer,post=fresh_trainer(model,tok,features,manifest,fresh,smoke=mode=='smoke')
    if resume:
        trainer.args.output_dir=str(out)
        state=read(Path(resume)/'task634_tokens.json');trainer.supervised_tokens_consumed=state['supervised_tokens']
    else:
        out.mkdir(parents=True,exist_ok=True);(out/'run_identity.json').write_bytes(canonical(rid)+b'\n')
    from transformers import TrainerCallback
    class CheckpointAudit(TrainerCallback):
        def on_save(self,args,state,control,**kwargs):
            cp=Path(args.output_dir)/('checkpoint-'+str(state.global_step))
            (cp/'task634_tokens.json').write_bytes(canonical({'supervised_tokens':trainer.supervised_tokens_consumed})+b'\n')
            checkpoint_seal(cp,rid)
    trainer.add_callback(CheckpointAudit())
    from collections import Counter
    from bitsandbytes.nn import Linear4bit
    activations={}
    def observe(key,tensor):
        if not torch.is_tensor(tensor):return
        if tensor.device.type!='cuda' or tensor.device.index!=0 or tensor.dtype not in (torch.float16,torch.float32):raise ContractError('training activation CUDA0/float dtype mismatch')
        activations.setdefault(key,Counter())[str(tensor.dtype)+'@'+str(tensor.device)]+=1
    first=next(m for m in trainer.model.modules() if isinstance(m,Linear4bit))
    def before(m,args):
        if args:observe('first_linear4bit_input',args[0])
    def after(m,args,out):observe('first_linear4bit_output',out)
    def final(m,args,out):
        observe('model_logits',getattr(out,'logits',None));observe('model_loss',getattr(out,'loss',None))
    hooks=[first.register_forward_pre_hook(before),first.register_forward_hook(after),trainer.model.register_forward_hook(final)]
    torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();start=time.perf_counter()
    try:
        result=trainer.train(resume_from_checkpoint=str(resume) if resume else None)
        torch.cuda.synchronize();post_adapter_check(trainer.model)
        validation=trainer.evaluate() # includes end-of-run validation even when <50 steps
        if verify_model(package,model_path)['files']['model.safetensors']['sha256']!=WEIGHTS:raise ContractError('disk base identity')
        report={'status':'PASS_ACTUAL_CUDA_BACKWARD' if mode=='smoke' else 'TRAINING_COMPLETED','run_identity':rid,'actual_steps':trainer.state.global_step,'supervised_tokens_consumed':trainer.supervised_tokens_consumed,'gradient_observation':trainer.gradient_observation,'seconds':time.perf_counter()-start,'peak_allocated_bytes':torch.cuda.max_memory_allocated(),'peak_reserved_bytes':torch.cuda.max_memory_reserved(),'validation':validation,'pre_adapter':pre,'post_adapter':post,'token_audit':counts,'actual_activation_dtype_devices':{k:dict(v) for k,v in activations.items()}}
        (out/'execution.json').write_bytes(canonical(report)+b'\n')
        if mode=='train':trainer.save_model(str(out/'adapter'));tok.save_pretrained(str(out/'adapter'))
        return report
    except Exception as exc:
        fail=out/'failures';fail.mkdir(exist_ok=True)
        (fail/(uuid.uuid4().hex+'.json')).write_bytes(canonical({'status':'FAILED_NOT_COMPLETED','exception_type':type(exc).__name__,'error':str(exc),'run_identity':rid,'supervised_tokens_consumed':trainer.supervised_tokens_consumed,'peak_allocated_bytes':torch.cuda.max_memory_allocated(),'peak_reserved_bytes':torch.cuda.max_memory_reserved()})+b'\n')
        raise
    finally:
        for hook in hooks:hook.remove()
        (out/'consumed_tokens.json').write_bytes(canonical({'supervised_tokens':trainer.supervised_tokens_consumed})+b'\n')
        trainer.save_state()
        for cp in out.glob('checkpoint-*'):
            if not (cp/'task634_checkpoint_manifest.json').exists():checkpoint_seal(cp,rid)
