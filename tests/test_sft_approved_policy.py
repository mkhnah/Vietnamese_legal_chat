"""Approved exclusion/manifest and non-computing GPU preflight contracts (CPU)."""
import copy
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from llm_finetuning_serving.finetune import train_llama as run
from llm_finetuning_serving.finetune import dataset_manifest as manifest
from llm_finetuning_serving.finetune.data_preprocessing import parse_sample, encode_sample
from llm_finetuning_serving.finetune.dataset_audit import sha, tokenizer_info
from llm_finetuning_serving.finetune.training_config import TrainingConfig, ROOT
from tests.test_sft_preprocessing import TokenizerFixture


@pytest.fixture
def fixture_selection(tmp_path):
    t = TokenizerFixture()
    for k, v in {"eos_token": "<EOS>", "pad_token": "<PAD>", "bos_token": None, "special_tokens_map": {}}.items():
        setattr(t, k, v)
    rows = {"train": [{"prompt": "Câu hỏi ngắn", "completion": "Trả lời 1"},
                      {"prompt": "Câu hỏi dài " * 300, "completion": "Trả lời 2"}],
            "val": [{"prompt": "Câu hỏi khác", "completion": "Trả lời 3"}]}
    paths, features, records = {}, {}, []
    for split, objs in rows.items():
        p = tmp_path/(split+".jsonl")
        p.write_text("".join(json.dumps(o, ensure_ascii=False)+"\n" for o in objs))
        paths[split] = p
        features[split] = []
        for i, obj in enumerate(objs, 1):
            f = encode_sample(parse_sample(obj, split, i), t)
            records.append({"split": split, "line": i, "sample_id": None, "tokens": f.pop("audit"),
                            "provenance_errors": [], "safety_review_flags": [], "warnings": []})
            features[split].append(f)
    summary = {"structural_errors": [], "token_errors": 0, "tokenizer": tokenizer_info(t),
               "input_sha256": {str(p.resolve()): sha(p) for p in paths.values()},
               "grounding_counts": {"PASS": 3}, "cross_split_pair_counts": {}, "pair_counts": {},
               "benchmark_leakage_candidates": []}
    selected, excluded, blockers = run.select_features(summary, records, features, True)
    assert not blockers
    c = TrainingConfig()
    policy = {"policy_name": "fixture_only", "approval": {"approved": True}, "truncate": False,
              "model": c.model, "revision": c.revision, "chat_template_sha256": tokenizer_info(t)["chat_template_sha256"],
              "max_seq_length": 2048, "source_sha256": {s: sha(p) for s, p in paths.items()},
              "expected_counts": {"train": {"total": 2, "selected": 1, "excluded": 1}, "val": {"total": 1, "selected": 1, "excluded": 0}},
              "expected_selected_total": 2, "expected_excluded_total": 1}
    pp = tmp_path/"policy.json"; pp.write_text(json.dumps(policy))
    return dict(summary=summary, records=records, features=features, selected=selected, excluded=excluded,
                config=c, tokenizer=t, paths=paths, policy_path=pp)


def test_manifest_counts_identity_hash_and_original_preservation(fixture_selection):
    f = fixture_selection
    before = {s: sha(p) for s, p in f["paths"].items()}
    a = manifest.build_manifest(**f, created_at="first")
    b = manifest.build_manifest(**f, created_at="second")
    assert a["selection_sha256"] == b["selection_sha256"] and a["samples"] == b["samples"]
    assert a["counts"]["train"] == {"total": 2, "selected": 1, "excluded": 1}
    assert a["totals"] == {"total": 3, "selected": 2, "excluded": 1}
    assert a["samples"]["train"]["excluded"][0]["token_count"] > 2048
    assert a["samples"]["val"]["selected"][0]["sample_id"].startswith("val:")
    assert before == {s: sha(p) for s, p in f["paths"].items()}
    assert all("completion" not in e and "text" not in e for split in a["samples"].values() for entries in split.values() for e in entries)


def test_manifest_idempotence_and_tampering_rejected(fixture_selection, tmp_path):
    a = manifest.build_manifest(**fixture_selection, created_at="first")
    p = tmp_path/"run/dataset_manifest.json"
    manifest.write_manifest(p, a)
    b = manifest.build_manifest(**fixture_selection, created_at="second")
    assert manifest.write_manifest(p, b)["created_at_UTC"] == "first"
    damaged = json.loads(p.read_text()); damaged["samples"]["train"]["selected"][0]["sample_id"] = "tampered"
    p.write_text(json.dumps(damaged))
    before = p.read_bytes()
    with pytest.raises(ValueError, match="existing_manifest_differs"):
        manifest.write_manifest(p, b)
    assert p.read_bytes() == before


@pytest.mark.parametrize("field,value,reason", [
    ("expected_selected_total", 99, "total_mismatch"),
    ("max_seq_length", 4096, "limit_mismatch"),
    ("revision", "bad", "limit_mismatch"),
    ("truncate", True, "not_approved"),
    ("source_sha256", {"train": "changed", "val": "changed"}, "source_hash_mismatch")])
def test_policy_mismatches_stop_instead_of_forcing_counts(fixture_selection, field, value, reason):
    p = fixture_selection["policy_path"]
    policy = json.loads(p.read_text()); policy[field] = value; p.write_text(json.dumps(policy))
    with pytest.raises(ValueError, match=reason):
        manifest.build_manifest(**fixture_selection)


def test_illegal_exclusion_and_truncated_feature_block(fixture_selection):
    f = fixture_selection
    f["excluded"][0]["reason"] = "something_else"
    with pytest.raises(ValueError, match="unreported"):
        manifest.build_manifest(**f)
    f["excluded"][0]["reason"] = "explicit_overlength_exclusion"
    f["features"]["train"][0]["input_ids"].pop()
    with pytest.raises(ValueError, match="truncated_feature"):
        manifest.build_manifest(**f)


def test_bad_assistant_mask_blocks_manifest(fixture_selection):
    f = fixture_selection
    f["features"]["val"][0]["labels"][0] = f["features"]["val"][0]["input_ids"][0]
    with pytest.raises(ValueError, match="assistant_labels_invalid"):
        manifest.build_manifest(**f)


class TensorFixture:
    def __init__(self, data, device="cuda"):
        self.data, self.device = data, SimpleNamespace(type=device)
        self.shape = (len(data), len(data[0]))
    def detach(self): return self
    def cpu(self): return self
    def tolist(self): return self.data


def test_dataloader_checks_exact_labels_padding_and_placement():
    f = {"input_ids": [1, 2, 3], "labels": [-100, 2, 3]}
    batch = {"input_ids": TensorFixture([[1, 2, 3, 0]]), "labels": TensorFixture([[-100, 2, 3, -100]]),
             "attention_mask": TensorFixture([[1, 1, 1, 0]])}
    model = SimpleNamespace(parameters=lambda: iter([SimpleNamespace(device=SimpleNamespace(type="cuda"))]))
    assert run.check_batch(batch, [f], model)["labels_match_audited_features"]
    batch["labels"].data[0][-1] = 0
    with pytest.raises(ValueError, match="padding_failure"):
        run.check_batch(batch, [f], model)
    batch["labels"].device.type = "cpu"
    with pytest.raises(ValueError, match="batch_not_on_CUDA"):
        run.check_batch(batch, [f], model)


def test_approved_policy_does_not_approve_training():
    policy = json.loads(manifest.DEFAULT_POLICY.read_text())
    assert policy["approval"]["approved"]
    assert not policy["approval"]["smoke_training_approved"] and not policy["approval"]["full_training_approved"]
    args = run.arguments(["--dry-run", "--exclude-overlength"])
    assert args.mode == "dry_run" and args.exclude_overlength


def test_notebook_only_offers_dry_run_and_never_installs_or_trains():
    nb = json.loads((ROOT/"notebooks/Task_7_2_QLoRA_Finetuning.ipynb").read_text())
    code = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
    assert "EXCLUDE_OVERLENGTH = True" in code and "MAX_SEQ_LENGTH = 2048" in code
    assert '"--dry-run"' in code and '"--exclude-overlength"' in code
    for forbidden in ("--smoke-train", '"--train"', "trainer.train(", "optimizer.step(", "pip install"):
        assert forbidden not in code
