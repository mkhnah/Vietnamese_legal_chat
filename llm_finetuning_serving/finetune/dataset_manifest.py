"""Approved, loss-preserving SFT selection manifest. Never writes source data."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path

from .data_preprocessing import AssistantCollator
from .dataset_audit import dump, sha, tokenizer_info
from .training_config import ROOT, safe_output

DEFAULT_POLICY = ROOT / "docs/task72_overlength_policy.json"


def digest(value):
    return hashlib.sha256(dump(value).encode()).hexdigest()


def feature_checks(feature, record, tokenizer, limit):
    ids, labels, attention = [feature[k] for k in ("input_ids", "labels", "attention_mask")]
    n = len(ids)
    if n != len(labels) or n != len(attention) or n != record["tokens"]["length"]:
        raise ValueError("selection_changed_or_truncated_feature")
    if n > limit or attention != [1]*n:
        raise ValueError("selected_sample_overlength_or_pre_padded")
    expected = [-100]*n
    for start, end in record["tokens"]["assistant_spans"]:
        if not 0 <= start < end <= n or ids[end-1] != tokenizer.eos_token_id:
            raise ValueError("selected_assistant_span_or_EOS_invalid")
        expected[start:end] = ids[start:end]
    if labels != expected or not any(v != -100 for v in labels):
        raise ValueError("selected_assistant_labels_invalid")


def build_manifest(summary, records, features, selected, excluded, config, tokenizer,
                   paths, policy_path=DEFAULT_POLICY, created_at=None):
    policy = json.loads(Path(policy_path).read_text())
    if not policy["approval"]["approved"] or policy.get("truncate") is not False:
        raise ValueError("overlength_policy_not_approved_or_allows_truncation")
    info = tokenizer_info(tokenizer)
    if (policy["model"], policy["revision"], policy["chat_template_sha256"], policy["max_seq_length"]) != (
            config.model, config.revision, info["chat_template_sha256"], config.max_seq_length):
        raise ValueError("approved_model_revision_template_or_limit_mismatch")
    entries, sources = {}, {}
    excluded_keys = {(r["split"], r["line"]) for r in excluded}
    if len(excluded_keys) != len(excluded) or any(r["reason"] != "explicit_overlength_exclusion" for r in excluded):
        raise ValueError("unreported_or_duplicate_exclusion")
    seen_ids, selected_vectors = set(), set()
    counts = {}
    for split, path in paths.items():
        path = Path(path).resolve()
        file_hash = sha(path)
        if summary["input_sha256"].get(str(path)) != file_hash or policy["source_sha256"].get(split) != file_hash:
            raise ValueError("approved_source_hash_mismatch:" + split)
        raw_lines = path.read_bytes().splitlines()
        rs = [r for r in records if r["split"] == split]
        if len(rs) != len(raw_lines) or len(features[split]) != len(rs):
            raise ValueError("selection_source_record_alignment_error")
        sources[split] = {"path": str(path), "sha256": file_hash, "bytes": path.stat().st_size}
        entries[split] = {"selected": [], "excluded": []}
        actual_selected = []
        for r, f in zip(rs, features[split]):
            line_hash = hashlib.sha256(raw_lines[r["line"]-1]).hexdigest()
            stable_line_id = f"{split}:{file_hash}:{r['line']}:{line_hash}"
            sid = r.get("sample_id") or stable_line_id
            if sid in seen_ids:
                raise ValueError("duplicate_sample_id_in_selection_manifest")
            seen_ids.add(sid)
            entry = {"sample_id": sid, "stable_source_line_id": stable_line_id, "line": r["line"],
                     "source_line_sha256": line_hash, "token_count": len(f["input_ids"])}
            is_long = len(f["input_ids"]) > config.max_seq_length
            if ((split, r["line"]) in excluded_keys) != is_long:
                raise ValueError("exclusion_does_not_match_actual_token_count")
            if is_long:
                entry["reason"] = "formatted_tokens_exceed_max_seq_length"
                entries[split]["excluded"].append(entry)
            else:
                feature_checks(f, r, tokenizer, config.max_seq_length)
                vector_hash = digest(f["input_ids"])
                if vector_hash in selected_vectors:
                    raise ValueError("duplicate_selected_token_sequence")
                selected_vectors.add(vector_hash)
                entries[split]["selected"].append(entry)
                actual_selected.append(f)
        if actual_selected != selected[split]:
            raise ValueError("selected_features_do_not_match_manifest")
        counts[split] = {"total": len(rs), **{key: len(v) for key, v in entries[split].items()}}
    if len(excluded_keys) != sum(c["excluded"] for c in counts.values()):
        raise ValueError("excluded_records_outside_source_splits")
    if counts != policy["expected_counts"]:
        raise ValueError("approved_selection_count_mismatch:" + dump(counts))
    totals = {k: sum(c[k] for c in counts.values()) for k in ("total", "selected", "excluded")}
    if totals["selected"] != policy["expected_selected_total"] or totals["excluded"] != policy["expected_excluded_total"]:
        raise ValueError("approved_selection_total_mismatch")
    all_features = [f for fs in selected.values() for f in fs]
    shortest, longest = min(all_features, key=lambda f: len(f["input_ids"])), max(all_features, key=lambda f: len(f["input_ids"]))
    padded = AssistantCollator(tokenizer.pad_token_id).lists([shortest, longest])
    if any(label != -100 for labels, mask in zip(padded["labels"], padded["attention_mask"])
           for label, attention in zip(labels, mask) if not attention):
        raise ValueError("selected_padding_labels_not_masked")
    core = {"policy_name": policy["policy_name"], "policy_sha256": sha(policy_path),
            "source_sha256": {s: v["sha256"] for s, v in sources.items()},
            "tokenizer": {"name": config.model, "revision": config.revision,
                          "chat_template_sha256": info["chat_template_sha256"]},
            "max_seq_length": config.max_seq_length, "counts": counts, "totals": totals, "samples": entries}
    versions = {}
    for p in ("transformers", "tokenizers", "jinja2", "torch", "unsloth"):
        try:
            versions[p] = importlib.metadata.version(p)
        except importlib.metadata.PackageNotFoundError:
            versions[p] = "NOT_INSTALLED"
    return {"manifest_version": "task72-approved-selection-v1", **core,
            "selection_sha256": digest(core), "sources": sources, "policy_approval": policy["approval"],
            "created_at_UTC": created_at or datetime.now(timezone.utc).isoformat(), "tool_versions": versions,
            "checks": {"all_selected_within_limit": True, "no_truncation": True,
                       "assistant_labels_and_EOS": True, "padding_masked": True,
                       "selected_duplicate_token_sequences": 0,
                       "cross_split_pairs": summary["cross_split_pair_counts"],
                       "question_pair_dispositions": summary.get("cross_split_question_dispositions", {})}}


def write_manifest(path, manifest, protected=()):
    """Idempotent same selection; preserve original timestamp and tool metadata."""
    path = safe_output(path, protected)
    if path.exists():
        prior = json.loads(path.read_text())
        keys = ("policy_name", "policy_sha256", "source_sha256", "tokenizer", "max_seq_length", "counts", "totals", "samples")
        if digest({k: prior[k] for k in keys}) != prior["selection_sha256"] or prior["selection_sha256"] != manifest["selection_sha256"]:
            raise ValueError("existing_manifest_differs_use_new_run_directory")
        return prior
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation: never overwrite a manifest concurrently produced by another process.
    with path.open("x", encoding="utf-8") as stream:
        stream.write(dump(manifest)+"\n")
    return manifest
