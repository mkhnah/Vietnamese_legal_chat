"""Task 7.2 mode, safety and configuration contracts without loading weights."""
import copy
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from llm_finetuning_serving.finetune import train_llama as run
from llm_finetuning_serving.finetune.training_config import TrainingConfig, precision, oom_advice, safe_output, ROOT


def test_config_defaults_and_cli_overrides(tmp_path):
    c = TrainingConfig().validate()
    assert (c.r, c.lora_alpha, c.batch_size, c.gradient_accumulation_steps, c.epochs) == (16, 32, 2, 4, 3)
    p = tmp_path/"config.json"
    p.write_text('{"seed": 123}')
    assert TrainingConfig.load(p, batch_size=1).seed == 123
    assert run.arguments(["--batch-size", "1"]).batch_size == 1
    assert run.arguments([]).mode == "dry_run"


@pytest.mark.parametrize("args", [["--train"], ["--dry-run", "--smoke-train"], ["--resume-from-checkpoint", "check"]])
def test_approval_and_mode_guards(args):
    with pytest.raises(SystemExit):
        run.arguments(args)


def test_t4_precision_and_oom_do_not_mutate_config():
    c = TrainingConfig()
    assert precision((7, 5), True) == {"bf16": False, "fp16": True}
    assert precision((8, 0), True) == {"bf16": True, "fp16": False}
    advice = oom_advice(c)
    assert (advice["suggested_batch_size"], advice["suggested_gradient_accumulation_steps"]) == (1, 8)
    assert advice["automatically_applied"] is False and c.batch_size == 2


@pytest.mark.parametrize("kw", [{"r": 8}, {"max_seq_length": 1024}, {"epochs": 1}, {"model": "other"}, {"batch_size": 0}])
def test_config_rejects_invalid_contract(kw):
    with pytest.raises(ValueError):
        TrainingConfig(**kw).validate()


def test_output_alias_symlink_hardlink_fresh_and_repository_guards(tmp_path):
    src = tmp_path/"source.jsonl"; src.write_text("{}")
    link = tmp_path/"alias"; link.symlink_to(src)
    hard = tmp_path/"hard"; hard.hardlink_to(src)
    for p in [src, link, hard, tmp_path, ROOT/"backend/new"]:
        with pytest.raises(ValueError):
            safe_output(p, [src])
    out = tmp_path/"out"; out.mkdir(); (out/"checkpoint").write_text("keep")
    with pytest.raises(ValueError):
        safe_output(out, fresh=True)
    assert (out/"checkpoint").read_text() == "keep"


def test_dry_run_never_calls_train_smoke_and_full_do_once():
    t = Mock()
    run.dispatch("dry_run", t)
    t.train.assert_not_called()
    run.dispatch("smoke", t)
    t.train.assert_called_once_with(resume_from_checkpoint=None)
    t.reset_mock()
    run.dispatch("train", t, Path("checkpoint-5"))
    t.train.assert_called_once_with(resume_from_checkpoint="checkpoint-5")


def fixture_summary():
    return {"structural_errors": [], "token_errors": 0, "tokenizer": {}, "grounding_counts": {"PASS": 2},
            "cross_split_pair_counts": {}, "pair_counts": {}, "benchmark_leakage_candidates": []}


def test_long_policy_is_explicit_and_preserves_full_feature():
    summary = fixture_summary()
    records = [{"split": s, "line": i, "sample_id": str(i), "provenance_errors": [], "safety_review_flags": [], "warnings": [],
                "tokens": {"overlength": n > 2048}} for s, i, n in [("train", 1, 3000), ("train", 2, 100), ("val", 1, 100)]]
    f = lambda n: {"input_ids": [1]*n}
    features = {"train": [f(3000), f(100)], "val": [f(100)]}
    assert run.select_features(summary, records, features)[2] == ["overlength_policy_requires_explicit_review"]
    selected, excluded, blockers = run.select_features(summary, records, features, True)
    assert not blockers and len(selected["train"]) == 1 and len(excluded) == 1
    assert len(features["train"][0]["input_ids"]) == 3000


def test_leakage_and_grounding_block_training():
    summary = fixture_summary()
    summary["cross_split_pair_counts"]["near_law_passage"] = 1
    summary["grounding_counts"] = {"REJECT": 1}
    blockers = run.select_features(summary, [], {})[2]
    assert "split_leakage" in blockers and "unresolved_grounding" in blockers


def test_resume_manifest_and_dispatch_contract(tmp_path):
    p = tmp_path/"manifest.json"
    p.write_text('{"input_sha256": "before"}')
    run.check_resume_manifest(p, {"input_sha256": "before"})
    with pytest.raises(ValueError, match="resume_input"):
        run.check_resume_manifest(p, {"input_sha256": "after"})
    trainer = Mock()
    assert run.dispatch("dry_run", trainer) is None
    trainer.train.assert_not_called()
    run.dispatch("train", trainer, tmp_path/"checkpoint-50")
    trainer.train.assert_called_once_with(resume_from_checkpoint=str(tmp_path/"checkpoint-50"))


def test_smoke_evidence_matches_dataset_config_and_gpu():
    c = TrainingConfig()
    summary = {"input_sha256": {"train": "original"}}
    smoke = {"status": "GPU SMOKE TEST PASSED", "global_step": 1, "training_called": True,
             "smoke_test": "PASS", "input_sha256": summary["input_sha256"], "config": c.dict(),
             "exclude_overlength": False, "acknowledge_snapshot": True, "gpu_before": {"name": "T4"}}
    assert run.smoke_matches(smoke, summary, c, {"name": "T4"}, False)
    smoke["global_step"] = 3
    assert not run.smoke_matches(smoke, summary, c, {"name": "T4"}, False)


def test_mocked_gpu_dry_execution_does_not_train(tmp_path, monkeypatch):
    # This proves dispatch only; it does not claim real LoRA/CUDA success.
    from tests.test_sft_preprocessing import TokenizerFixture
    t = TokenizerFixture()
    for k, v in {"eos_token": "<EOS>", "pad_token": "<PAD>", "bos_token": None, "special_tokens_map": {}}.items():
        setattr(t, k, v)
    a = run.arguments(["--dry-run", "--output-dir", str(tmp_path/"out")])
    summary = fixture_summary(); summary.update(input_sha256={}, splits={"train": {}, "val": {}})
    monkeypatch.setattr(run, "gpu_status", lambda: {"cuda_available": True, "name": "MOCK"})
    monkeypatch.setattr(run, "load_tokenizer", lambda *args: t)
    monkeypatch.setattr(run, "audit", lambda *args, **kw: (summary, [], [], {}))
    monkeypatch.setattr(run, "write_audit", lambda *args: None)
    monkeypatch.setattr(run, "select_features", lambda *args: ({"train": [{}], "val": [{}]}, [], []))
    trainer = Mock()
    monkeypatch.setattr(run, "build_trainer", lambda *args: (trainer, t, {"trainable_parameters": 10}, {}))
    monkeypatch.setitem(sys.modules, "unsloth", SimpleNamespace())
    monkeypatch.setitem(sys.modules, "torch", SimpleNamespace(cuda=SimpleNamespace(reset_peak_memory_stats=lambda: None,
                        max_memory_allocated=lambda: 1, max_memory_reserved=lambda: 1)))
    result = run.execute(a)
    assert result["status"] == "PIPELINE READY" and not result["training_called"]
    trainer.train.assert_not_called()
    assert (tmp_path/"out/dry_run/execution.json").is_file()


def test_notebook_training_defaults_off_and_code_compiles():
    notebook = json.loads((ROOT/"notebooks/Task_7_2_QLoRA_Finetuning.ipynb").read_text())
    source = "\n".join("".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "code")
    assert "RUN_FULL_TRAINING = False" in source and "RUN_SMOKE_TRAINING = False" in source
    for c in notebook["cells"]:
        if c["cell_type"] == "code":
            compile("".join(c["source"]), "notebook", "exec")
