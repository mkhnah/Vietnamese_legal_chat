"""Readiness primitives only. This module never invokes training or exports candidates."""
from .common import *
from llm_finetuning_serving.finetune.data_preprocessing import parse_sample,encode_sample,AssistantCollator

RECIPE={'model':MODEL,'revision':REVISION,'fresh_adapter':True,'quantization':'NF4 double quant, float16 compute',
        'max_seq_length':2048,'r':16,'lora_alpha':32,'lora_dropout':0.0,'bias':'none',
        'target_modules':['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'],
        'learning_rate':2e-4,'batch_size':1,'gradient_accumulation_steps':8,'effective_batch_size':8,
        'seed':42,'scheduler':'cosine','optimizer':'paged_adamw_8bit','max_steps':None,
        'checkpoint_selection':'reviewed validation loss plus frozen development behavior; independent test unopened',
        'training_token_budget':'MUST_BE_PREDECLARED_AFTER_APPROVED_DATA_AUDIT','training_authorized_in_task633':False}

def audit_rows(rows,tokenizer,max_length=2048):
    """Exact template, response-only labels and EOS audit; never silently truncate."""
    features=[];counts={'samples':0,'total_tokens':0,'supervised_tokens':0,'max_length':0,'overlength':0}
    for i,row in enumerate(rows,1):
        item=encode_sample(parse_sample(row,line=i),tokenizer,max_length=max_length)
        audit=item.pop('audit');counts['samples']+=1
        counts['total_tokens']+=audit['length'];counts['supervised_tokens']+=audit['supervised_tokens']
        counts['max_length']=max(counts['max_length'],audit['length'])
        if audit['overlength']:counts['overlength']+=1
        features.append(item)
    if not features:raise ContractError('empty SFT split')
    if counts['overlength']:raise ContractError('overlength SFT requires separately reviewed reassembly, never truncation')
    return features,counts

def approved_data(manifest_path,expected_digest,tokenizer):
    """Future explicit independently pinned release, plus unchanged historical Gold gate.

    A same-directory sidecar or self-declared approval is not an authentication source.
    This function cannot pass with the current candidate review bundle.
    """
    from data_pipeline.schemas.gold_annotation_v2 import baseline_preflight,load_context
    from data_pipeline.utils.validate_gold_annotations_v2 import read_bundle,require_training_export
    baseline_preflight(ROOT)  # Current strict legacy FAIL is preserved, not waived here.
    bundle,_=read_bundle();require_training_export(load_context(),bundle)
    m=strict_load(manifest_path)
    if digest(m)!=expected_digest or m.get('release_scope')!='APPROVED_TRAINING_RELEASE':raise ContractError('no pinned training release')
    if not m.get('independent_reviewer_authority') or not m.get('leakage_audit_digest'):raise ContractError('missing reviewer/leakage provenance')
    features={};summary={};components={};seen=set()
    protected=set(m['protected_components'])
    # Protect every known development evidence source as well, irrespective of manifest declarations.
    dev={s['source_id'] for q in lines(FREEZE/'approved_development.jsonl') for s in q['canonical_evidence']}
    for split in ('train','val'):
        spec=m['splits'][split];path=Path(manifest_path).parent/spec['file']
        if Path(spec['file']).is_absolute() or '..' in Path(spec['file']).parts or path.is_symlink():raise ContractError('unsafe dataset path')
        if sha(path)!=spec['sha256']:raise ContractError('dataset bytes changed')
        rows=lines(path);components[split]=set()
        for row in rows:
            meta=row['metadata'];payload=digest(row['messages'])
            if payload in seen:raise ContractError('duplicate/cross-split payload')
            seen.add(payload)
            if m['approved_payload_digests'].get(meta['sample_id'])!=payload:raise ContractError('unapproved payload')
            cc=set(meta['dependency_component_ids']);components[split]|=cc
            if not cc or cc&protected or set(meta['source_record_ids'])&dev:raise ContractError('protected or development exposure')
        features[split],summary[split]=audit_rows(rows,tokenizer)
    if components['train']&components['val']:raise ContractError('source/dependency-component split leakage')
    if not isinstance(m.get('max_steps'),int) or m['max_steps']<=0:raise ContractError('predeclare training-token/step budget')
    return features,summary,m

def build_reviewed_trainer(local_base,features,tokenizer,output,max_steps):
    """Future T4 builder; construction is not a smoke run or training approval."""
    from peft import prepare_model_for_kbit_training,get_peft_model,LoraConfig
    from transformers import Trainer,TrainingArguments,set_seed
    from datasets import Dataset
    import torch
    if not torch.cuda.is_available():raise ContractError('CUDA/T4 runtime required')
    if not isinstance(max_steps,int) or max_steps<=0:raise ContractError('no fixed training budget')
    model=local_base.model
    if getattr(model,'peft_config',None):raise ContractError('fresh adapter required')
    set_seed(RECIPE['seed']);model.config.use_cache=False
    model=prepare_model_for_kbit_training(model,use_gradient_checkpointing=True)
    model=get_peft_model(model,LoraConfig(r=16,lora_alpha=32,lora_dropout=0,bias='none',
                                        target_modules=RECIPE['target_modules'],task_type='CAUSAL_LM'))
    args=TrainingArguments(output_dir=str(output),max_steps=max_steps,per_device_train_batch_size=1,
        per_device_eval_batch_size=1,gradient_accumulation_steps=8,learning_rate=2e-4,fp16=True,bf16=False,
        gradient_checkpointing=True,optim='paged_adamw_8bit',lr_scheduler_type='cosine',seed=42,data_seed=42,
        eval_strategy='steps',eval_steps=50,save_strategy='steps',save_steps=50,logging_steps=5,
        report_to=[],push_to_hub=False,remove_unused_columns=False,dataloader_num_workers=0,
        label_names=['labels'],prediction_loss_only=True)
    return Trainer(model=model,args=args,train_dataset=Dataset.from_list(features['train']),
                   eval_dataset=Dataset.from_list(features['val']),data_collator=AssistantCollator(tokenizer.pad_token_id),
                   processing_class=tokenizer)
