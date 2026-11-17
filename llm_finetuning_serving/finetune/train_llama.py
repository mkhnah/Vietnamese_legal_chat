#!/usr/bin/env python3
"""Task 7.2 Qwen QLoRA. Default action is a non-training GPU dry run.

Run as a module or directly. Training requires an explicit mode; full training
also requires --approve-full-training. No uploads, merging or serving.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import inspect
import json
from pathlib import Path
import sys
import time

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "llm_finetuning_serving.finetune"

from .training_config import ROOT, TARGETS, TrainingConfig, safe_output, precision, oom_advice
from .data_preprocessing import AssistantCollator
from .dataset_audit import DATA, audit, dump, load_tokenizer, tokenizer_info, write_audit
from .dataset_manifest import DEFAULT_POLICY, build_manifest, write_manifest


def arguments(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--dry-run", action="store_true")
    modes.add_argument("--smoke-train", action="store_true")
    modes.add_argument("--train", action="store_true")
    p.add_argument("--approve-full-training", action="store_true")
    p.add_argument("--acknowledge-snapshot", action="store_true", help="Accept document-snapshot scope, not current legal advice")
    p.add_argument("--exclude-overlength", action="store_true", help="Explicit reviewed exclusion, preserved in run manifest; never truncate")
    p.add_argument("--policy-file", type=Path, default=DEFAULT_POLICY)
    p.add_argument("--train-file", type=Path, default=DATA/"sft_train.jsonl")
    p.add_argument("--val-file", type=Path, default=DATA/"sft_val.jsonl")
    p.add_argument("--test-file", type=Path)
    p.add_argument("--tokenizer-path", type=Path)
    p.add_argument("--offline", action="store_true")
    p.add_argument("--config", type=Path)
    p.add_argument("--batch-size", type=int)
    p.add_argument("--gradient-accumulation-steps", type=int)
    p.add_argument("--learning-rate", type=float)
    p.add_argument("--seed", type=int)
    p.add_argument("--output-dir", type=Path, default=ROOT/"outputs/task72")
    p.add_argument("--resume-from-checkpoint", type=Path)
    p.add_argument("--smoke-report", type=Path, help="A successful real GPU execution.json required before full training")
    a = p.parse_args(argv)
    a.mode = "train" if a.train else "smoke" if a.smoke_train else "dry_run"
    if a.train and not a.approve_full_training:
        p.error("full training requires --approve-full-training")
    if a.resume_from_checkpoint and a.mode != "train":
        p.error("resume is only supported for explicit full training")
    return a


def gpu_status():
    try:
        import torch
    except ImportError:
        return {"cuda_available": False, "reason": "torch_not_installed"}
    if not torch.cuda.is_available():
        return {"cuda_available": False, "torch": torch.__version__, "reason": "CUDA_unavailable"}
    props = torch.cuda.get_device_properties(0)
    free, total = torch.cuda.mem_get_info(0)
    return {"cuda_available": True, "name": props.name, "capability": list(torch.cuda.get_device_capability(0)),
            "total_GiB": total/2**30, "free_GiB": free/2**30,
            "allocated_GiB": torch.cuda.memory_allocated()/2**30,
            "reserved_GiB": torch.cuda.memory_reserved()/2**30,
            "precision": precision(torch.cuda.get_device_capability(0), torch.cuda.is_bf16_supported())}


def memory_estimate(config, trainable_parameters=None):
    # Planning envelope, not a measurement or a fit guarantee. Activations and
    # workspaces vary with Unsloth/kernel versions. One-step GPU test required.
    adapter = (trainable_parameters or 30_000_000) * 12 / 2**30
    return {"method": "planning_envelope_only_not_measured",
            "quantized_base_GiB_range": [1.6, 2.6], "adapter_grad_optimizer_GiB_estimate": adapter,
            "activation_workspace_GiB_range": [2 * config.batch_size, 4 * config.batch_size],
            "estimated_total_GiB_range": [1.6 + adapter + 2*config.batch_size, 2.6 + adapter + 4*config.batch_size],
            "requires_gpu_smoke_test": True, "inference_peak_1_95_GiB_is_training_measurement": False}


def select_features(summary, records, features, exclude_overlength=False):
    blockers = []
    if summary["structural_errors"]:
        blockers.append("structural_errors")
    if summary["token_errors"] or summary["tokenizer"] is None:
        blockers.append("tokenization_or_label_errors")
    if summary["grounding_counts"].get("REJECT") or summary["grounding_counts"].get("REVIEW"):
        blockers.append("unresolved_grounding")
    if any(r["provenance_errors"] or r["safety_review_flags"] or r["warnings"] for r in records):
        blockers.append("unresolved_provenance_safety_or_unicode_review")
    if any(summary["cross_split_pair_counts"].get(k, 0) for k in
           ("exact_conversation", "normalized_conversation", "exact_question_answer", "normalized_question_answer",
            "sample_id_overlap", "same_answer", "same_source_record", "near_answer", "near_law_passage")):
        blockers.append("split_leakage")
    if summary["pair_counts"].get("same_question_different_answer"):
        blockers.append("question_answer_conflict_requires_review")
    if summary.get("cross_split_question_dispositions", {}).get("REVIEW_QUESTION_VARIANT"):
        blockers.append("unresolved_cross_split_question_variant")
    if summary["benchmark_leakage_candidates"]:
        blockers.append("benchmark_question_or_answer_leakage_review")
    long_rows = [r for r in records if r.get("tokens", {}).get("overlength")]
    if long_rows and not exclude_overlength:
        blockers.append("overlength_policy_requires_explicit_review")
    if blockers:
        return {}, [], blockers
    selected, excluded = {}, []
    for split, items in features.items():
        rs = [r for r in records if r["split"] == split]
        if len(rs) != len(items):
            raise ValueError("feature_record_alignment_error")
        selected[split] = []
        for r, f in zip(rs, items):
            if len(f["input_ids"]) > 2048:
                excluded.append({"split": split, "line": r["line"], "sample_id": r["sample_id"], "reason": "explicit_overlength_exclusion"})
            else:
                selected[split].append(f)
    if not selected.get("train") or not selected.get("val"):
        blockers.append("empty_selected_split")
    return selected, excluded, blockers


def verify_lora(model, config):
    peft = model.peft_config["default"]
    if (peft.r, peft.lora_alpha, peft.lora_dropout, peft.bias) != (config.r, config.lora_alpha, config.lora_dropout, config.bias):
        raise ValueError("injected_lora_config_mismatch")
    trainable = [(n, p) for n, p in model.named_parameters() if p.requires_grad]
    if not trainable or any("lora_" not in n for n, _ in trainable):
        raise ValueError("unexpected_or_missing_trainable_parameters")
    targets = {t: sum(p.numel() for n, p in trainable if "."+t+"." in n) for t in TARGETS}
    if not all(targets.values()):
        raise ValueError("missing_lora_target_modules")
    trainable_count = sum(p.numel() for _, p in trainable)
    total = model.get_nb_trainable_parameters()[1]
    return {"trainable_parameters": trainable_count, "total_parameters": total,
            "trainable_percentage": 100*trainable_count/total, "target_parameters": targets,
            "actual_target_modules": sorted(peft.target_modules),
            "r": peft.r, "alpha": peft.lora_alpha, "dropout": peft.lora_dropout, "bias": peft.bias}


def check_gpu_dependencies():
    """Import/version checks only; no installs or GPU kernels/forward passes."""
    import importlib
    from packaging.requirements import Requirement
    packages = {p: p for p in ("unsloth", "torch", "transformers", "peft", "accelerate", "bitsandbytes", "triton", "datasets")}
    packages["xformers"] = "xformers.ops"
    versions, errors = {}, []
    for name, module in packages.items():
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            versions[name] = "NOT_INSTALLED"
            if name != "xformers":
                errors.append("missing_dependency:" + name)
            continue
        try:
            importlib.import_module(module)
            for raw in importlib.metadata.requires(name) or []:
                requirement = Requirement(raw)
                if requirement.marker and not requirement.marker.evaluate({"extra": ""}):
                    continue
                try:
                    version = importlib.metadata.version(requirement.name)
                except importlib.metadata.PackageNotFoundError:
                    errors.append(f"{name}:missing:{requirement.name}")
                    continue
                if requirement.specifier and not requirement.specifier.contains(version, prereleases=True):
                    errors.append(f"{name}:requires:{requirement}:installed:{version}")
        except Exception as exc:
            errors.append(f"{name}:{type(exc).__name__}:{exc}")
    return {"versions": versions, "errors": sorted(set(errors)),
            "guidance": "Stop; inspect python -m pip check. Restore the working Task 7.1 stack and restart runtime; no automatic upgrades."}


def check_batch(batch, selected, model):
    """Check real dataloader labels against audited features; no forward call."""
    from .dataset_manifest import digest
    if any(p.device.type != "cuda" for p in model.parameters()):
        raise ValueError("model_parameters_not_entirely_on_CUDA")
    if any(v.device.type != "cuda" for v in batch.values()):
        raise ValueError("prepared_batch_not_on_CUDA")
    known = {digest(f["input_ids"]): f["labels"] for f in selected}
    ids, masks, labels = [batch[k].detach().cpu().tolist() for k in ("input_ids", "attention_mask", "labels")]
    for xs, mask, ys in zip(ids, masks, labels):
        n = sum(mask)
        if mask != [1]*n + [0]*(len(mask)-n) or known.get(digest(xs[:n])) != ys[:n]:
            raise ValueError("dataloader_changed_assistant_labels_or_token_sequence")
        if all(y == -100 for y in ys) or any(y != -100 for y in ys[n:]):
            raise ValueError("dataloader_label_or_padding_failure")
    return {"shape": list(batch["input_ids"].shape), "cuda_device": str(batch["input_ids"].device),
            "per_row_supervised_tokens": [sum(y != -100 for y in ys) for ys in labels],
            "labels_match_audited_features": True, "padding_masked": True}


def build_trainer(config, selected, audited_tokenizer, output, mode, offline=False, observer=None):
    # Import Unsloth before Transformers/PEFT in the process; execute() does so
    # before the tokenizer audit when CUDA is available.
    from unsloth import FastLanguageModel
    import torch
    from datasets import Dataset
    from transformers import Trainer, TrainingArguments, TrainerCallback, set_seed
    observer = observer if observer is not None else {}
    observer["dependencies"] = check_gpu_dependencies()
    if observer["dependencies"]["errors"]:
        raise RuntimeError("GPU_dependency_mismatch:" + dump(observer["dependencies"]))
    set_seed(config.seed)
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=config.model, revision=config.revision, max_seq_length=config.max_seq_length,
        dtype=None, load_in_4bit=True, local_files_only=offline)
    observer["memory_after_model_loading"] = gpu_status()
    observer["quantized_linear_modules"] = sum(type(m).__name__ == "Linear4bit" for m in model.modules())
    observer["model_loaded_4bit"] = bool(getattr(model, "is_loaded_in_4bit", False)) and observer["quantized_linear_modules"] > 0
    if not observer["model_loaded_4bit"]:
        raise ValueError("model_not_confirmed_4bit")
    tokenizer.padding_side = "right"
    if tokenizer_info(tokenizer) != tokenizer_info(audited_tokenizer):
        raise ValueError("runtime_tokenizer_changed_requires_reaudit")
    model = FastLanguageModel.get_peft_model(
        model, r=config.r, lora_alpha=config.lora_alpha, lora_dropout=config.lora_dropout,
        bias=config.bias, target_modules=list(TARGETS), use_gradient_checkpointing="unsloth", random_state=config.seed)
    lora = verify_lora(model, config)
    observer.update(lora_injected=True, memory_after_lora_injection=gpu_status())
    model.config.use_cache = False
    kwargs = dict(output_dir=str(output), per_device_train_batch_size=config.batch_size,
                  per_device_eval_batch_size=1, gradient_accumulation_steps=config.gradient_accumulation_steps,
                  learning_rate=config.learning_rate, num_train_epochs=config.epochs,
                  max_steps=1 if mode == "smoke" else -1, lr_scheduler_type=config.scheduler,
                  optim=config.optimizer, seed=config.seed, data_seed=config.seed,
                  gradient_checkpointing=True, logging_steps=1, save_strategy="steps", save_steps=50,
                  save_total_limit=None, eval_steps=50, prediction_loss_only=True, eval_accumulation_steps=1,
                  report_to=[], push_to_hub=False, remove_unused_columns=False, label_names=["labels"],
                  dataloader_num_workers=0, **precision(torch.cuda.get_device_capability(0), torch.cuda.is_bf16_supported()))
    params = inspect.signature(TrainingArguments).parameters
    evaluation_key = "eval_strategy" if "eval_strategy" in params else "evaluation_strategy"
    kwargs[evaluation_key] = "no" if mode == "smoke" else "steps"
    args = TrainingArguments(**kwargs)
    # Already tokenized and loss-masked; ordinary Trainer avoids TRL version
    # changes rebuilding labels or appending EOS to this exact-template data.
    # Unsloth FastLanguageModel patches/model kernels remain in use.
    count = min(len(selected["train"]), max(config.batch_size*config.gradient_accumulation_steps, 8))
    train_data = sorted(selected["train"], key=lambda f: len(f["input_ids"]), reverse=True)[:count] if mode == "smoke" else selected["train"]
    trainer_kwargs = dict(model=model, args=args, train_dataset=Dataset.from_list(train_data),
                          eval_dataset=Dataset.from_list(selected["val"]), data_collator=AssistantCollator(tokenizer.pad_token_id))
    trainer_params = inspect.signature(Trainer).parameters
    trainer_kwargs["processing_class" if "processing_class" in trainer_params else "tokenizer"] = tokenizer
    class MemoryMonitor(TrainerCallback):
        def on_log(self, args, state, control, logs=None, **kwargs):
            if logs is not None:
                logs.update(cuda_allocated_GiB=torch.cuda.memory_allocated()/2**30,
                            cuda_peak_allocated_GiB=torch.cuda.max_memory_allocated()/2**30,
                            cuda_reserved_GiB=torch.cuda.memory_reserved()/2**30)

    trainer = Trainer(**trainer_kwargs, callbacks=[MemoryMonitor()])
    observer.update(trainer_initialized=True, memory_after_trainer=gpu_status())
    trainer.create_optimizer()  # Validate optimizer integration without a step.
    observer.update(optimizer_initialized=trainer.optimizer is not None,
                    optimizer_class=type(trainer.optimizer).__name__, memory_after_optimizer=gpu_status())
    batch = next(iter(trainer.get_train_dataloader()))
    if not torch.any(batch["labels"] != -100) or torch.any(batch["labels"][batch["attention_mask"] == 0] != -100):
        raise ValueError("trainer_dataloader_label_or_padding_failure")
    batch = trainer._prepare_inputs(batch)
    observer.update(dataloader_initialized=True, batch=check_batch(batch, train_data, model),
                    memory_after_dataloader=gpu_status())
    return trainer, tokenizer, lora, kwargs


def dispatch(mode, trainer, resume=None):
    if mode == "dry_run":
        return None  # Deliberately no trainer.train() or forward/backward.
    if mode not in {"smoke", "train"}:
        raise ValueError("unknown_execution_mode")
    return trainer.train(resume_from_checkpoint=str(resume) if resume else None)


def check_resume_manifest(path, manifest):
    if not Path(path).is_file() or json.loads(Path(path).read_text()) != manifest:
        raise ValueError("resume_input_config_or_policy_mismatch")


def smoke_matches(smoke, summary, config, gpu, exclude_overlength):
    return (smoke.get("status") == "GPU SMOKE TEST PASSED" and smoke.get("global_step") == 1
            and smoke.get("training_called") is True and smoke.get("smoke_test") == "PASS"
            and smoke.get("input_sha256") == summary["input_sha256"] and smoke.get("config") == config.dict()
            and smoke.get("exclude_overlength") == exclude_overlength and smoke.get("acknowledge_snapshot") is True
            and smoke.get("gpu_before", {}).get("name") == gpu.get("name"))


def execute(a):
    config = TrainingConfig.load(a.config, batch_size=a.batch_size,
                                 gradient_accumulation_steps=a.gradient_accumulation_steps,
                                 learning_rate=a.learning_rate, seed=a.seed)
    # Smoke and dry run always live below separate directories, never main checkpoints.
    output = a.output_dir / ({"smoke": "smoke", "dry_run": "dry_run", "train": "full"}[a.mode])
    protected = [a.train_file, a.val_file, *([a.test_file] if a.test_file else [])]
    if a.config:
        protected.append(a.config)
    if a.smoke_report:
        protected.append(a.smoke_report)
    if a.exclude_overlength:
        protected.append(a.policy_file)
    output = safe_output(output, protected, fresh=not bool(a.resume_from_checkpoint))
    if a.resume_from_checkpoint:
        cp = a.resume_from_checkpoint.resolve()
        safe_output(a.resume_from_checkpoint, protected)
        if (cp.parent != output or not cp.name.startswith("checkpoint-")
                or not all((cp/n).is_file() for n in ("trainer_state.json", "optimizer.pt", "scheduler.pt", "adapter_config.json"))):
            raise ValueError("resume_requires_checkpoint_in_same_full_output")
    output.mkdir(parents=True, exist_ok=True)
    result = {"mode": a.mode, "status": "BLOCKED", "training_called": False,
              "config": config.dict(), "gpu_before": gpu_status(), "memory_estimate": memory_estimate(config),
              "lora_injection": "NOT_RUN", "dry_run": "NOT_PASSED", "smoke_test": "NOT_RUN",
              "gpu_dry_run_status": "GPU EXECUTION PENDING", "optimizer_steps": 0,
              "forward_called": False, "backward_called": False,
              "preflight": {k: False for k in ("model_loaded_4bit", "lora_injected", "trainer_initialized", "optimizer_initialized", "dataloader_initialized")}}
    try:
        if result["gpu_before"]["cuda_available"]:
            import unsloth  # Before AutoTokenizer/Transformers, per Unsloth requirement.
        tokenizer = load_tokenizer(a.tokenizer_path, config.revision, a.offline)
        summary, records, pairs, features = audit(a.train_file, a.val_file, tokenizer, test=a.test_file)
        selected, excluded, blockers = select_features(summary, records, features, a.exclude_overlength)
        result.update(dataset_counts=summary["splits"], excluded_overlength=excluded, blockers=blockers,
                      selected_counts={k: len(v) for k, v in selected.items()}, input_sha256=summary["input_sha256"],
                      exclude_overlength=a.exclude_overlength, acknowledge_snapshot=a.acknowledge_snapshot)
        if a.exclude_overlength and not blockers:
            selection = build_manifest(summary, records, features, selected, excluded, config, tokenizer,
                                       {"train": a.train_file, "val": a.val_file}, a.policy_file)
            selection_path = a.output_dir / "dataset_manifest.json"
            selection = write_manifest(selection_path, selection, protected)
            result.update(dataset_manifest_path=str(selection_path.resolve()),
                          selection_sha256=selection["selection_sha256"], policy_applied=True, selection_checks=selection["checks"],
                          selection_counts=selection["counts"], selection_totals=selection["totals"])
        manifest = {"config": config.dict(), "input_sha256": summary["input_sha256"],
                    "exclude_overlength": a.exclude_overlength, "acknowledge_snapshot": a.acknowledge_snapshot,
                    "excluded": excluded, "tokenizer": tokenizer_info(tokenizer)}
        manifest_path = safe_output(output/"run_manifest.json", protected)
        if a.resume_from_checkpoint:
            check_resume_manifest(manifest_path, manifest)
        else:
            manifest_path.write_text(dump(manifest)+"\n")
        write_audit(output/"audit", summary, records, pairs)
        if a.mode == "train":
            if not a.smoke_report or not a.smoke_report.is_file():
                blockers.append("successful_real_GPU_smoke_report_required")
            else:
                smoke = json.loads(a.smoke_report.read_text())
                if not smoke_matches(smoke, summary, config, result["gpu_before"], a.exclude_overlength):
                    blockers.append("smoke_report_config_inputs_or_GPU_mismatch")
        if a.mode != "dry_run" and not a.acknowledge_snapshot:
            blockers.append("explicit_snapshot_scope_acknowledgement_required")
        if not result["gpu_before"]["cuda_available"]:
            blockers.append("CUDA_required_for_QLoRA_dry_run_and_training")
        elif a.exclude_overlength and "T4" not in result["gpu_before"].get("name", ""):
            blockers.append("approved_Tesla_T4_runtime_required")
        elif result["gpu_before"].get("free_GiB", float("inf")) < result["memory_estimate"]["estimated_total_GiB_range"][0]:
            blockers.append("insufficient_free_VRAM_for_planning_lower_bound")
        if blockers:
            result["status"] = "DATASET BLOCKED" if any(b != "CUDA_required_for_QLoRA_dry_run_and_training" for b in blockers) else "GPU EXECUTION PENDING"
            if a.mode == "dry_run" and result["gpu_before"]["cuda_available"]:
                result["gpu_dry_run_status"] = "GPU DRY RUN FAILED"
            return result
        trainer, runtime_tokenizer, lora, args = build_trainer(config, selected, tokenizer, output, a.mode, a.offline, result["preflight"])
        result.update(lora_injection=lora, training_arguments=args, gpu_after_model=gpu_status(), dry_run="PASS")
        if a.mode == "smoke":
            result["smoke_sample_lengths"] = sorted([len(f["input_ids"]) for f in selected["train"]], reverse=True)[:max(config.batch_size*config.gradient_accumulation_steps, 8)]
        result["memory_estimate"] = memory_estimate(config, lora["trainable_parameters"])
        import torch
        torch.cuda.reset_peak_memory_stats()
        started = time.monotonic()
        result["training_called"] = a.mode != "dry_run"
        outcome = dispatch(a.mode, trainer, a.resume_from_checkpoint)
        result.update(elapsed_seconds=time.monotonic()-started,
                      peak_allocated_GiB=torch.cuda.max_memory_allocated()/2**30,
                      peak_reserved_GiB=torch.cuda.max_memory_reserved()/2**30)
        if a.mode == "dry_run":
            result["status"] = "PIPELINE READY"
            checks = result["preflight"]
            if all(checks.get(k) for k in ("model_loaded_4bit", "lora_injected", "trainer_initialized", "optimizer_initialized", "dataloader_initialized")):
                result["gpu_dry_run_status"] = "GPU DRY RUN PASSED – READY FOR SMOKE APPROVAL"
        else:
            result.update(train_loss=float(outcome.training_loss), global_step=trainer.state.global_step,
                          epoch=trainer.state.epoch, training_logs=trainer.state.log_history,
                          optimizer_steps=trainer.state.global_step, forward_called=True, backward_called=True)
            import math
            if not math.isfinite(result["train_loss"]):
                raise ValueError("non_finite_training_loss")
            if a.mode == "smoke":
                if trainer.state.global_step != 1:
                    raise ValueError("smoke_must_be_exactly_one_optimizer_step")
                result.update(status="GPU SMOKE TEST PASSED", smoke_test="PASS")
            else:
                if trainer.state.epoch is None or trainer.state.epoch < config.epochs - .01:
                    raise ValueError("training_did_not_complete_3_epochs")
                result["final_validation"] = trainer.evaluate()
                adapter = safe_output(output/"adapter", protected, fresh=True)
                trainer.save_model(str(adapter))
                runtime_tokenizer.save_pretrained(str(adapter))
                trainer.save_state()
                result["status"] = "TRAINING COMPLETED"
        return result
    except Exception as exc:
        if a.mode == "dry_run":
            result["gpu_dry_run_status"] = "GPU DRY RUN FAILED" if result["gpu_before"]["cuda_available"] else "GPU EXECUTION PENDING"
        result["error"] = {"type": type(exc).__name__, "message": str(exc)}
        if any(not p.is_file() for p in [a.train_file, a.val_file, *([a.test_file] if a.test_file else [])]):
            result["status"] = "DATASET NOT FOUND"
        if "out of memory" in str(exc).lower() or type(exc).__name__ == "OutOfMemoryError":
            result["oom"] = oom_advice(config)
            result["gpu_at_failure"] = gpu_status()
        if result["gpu_before"]["cuda_available"]:
            import torch
            result["gpu_on_failure"] = gpu_status()
            result["peak_allocated_GiB"] = torch.cuda.max_memory_allocated()/2**30
        return result
    finally:
        result["versions"] = {}
        for package in ("unsloth", "torch", "transformers", "trl", "peft", "datasets", "bitsandbytes", "accelerate", "triton", "xformers"):
            try:
                result["versions"][package] = importlib.metadata.version(package)
            except importlib.metadata.PackageNotFoundError:
                result["versions"][package] = "NOT_INSTALLED"
        safe_output(output/"execution.json", protected).write_text(dump(result)+"\n")


def main(argv=None):
    a = arguments(argv)
    result = execute(a)
    print(dump(result))
    if a.mode == "dry_run":
        return 0 if result["gpu_dry_run_status"] == "GPU DRY RUN PASSED – READY FOR SMOKE APPROVAL" else 2
    return 0 if result["status"] in {"GPU SMOKE TEST PASSED", "TRAINING COMPLETED"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
