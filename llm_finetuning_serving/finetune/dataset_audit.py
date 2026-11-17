"""Task 7.2 read-only, full-dataset audit; independent of CUDA/3B weights.

Reuses Task 5.4 source-unit and exact extractive checks without rerunning its
generator or rewriting its outputs. Legal currentness remains UNVERIFIED.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import itertools
import json
import math
from pathlib import Path
import re

from llm_finetuning_serving.data_processing import audit_sft_dataset as prior
from .data_preprocessing import parse_sample, encode_sample, walk_strings
from .training_config import ROOT, MODEL, TrainingConfig, safe_output

DATA = ROOT / "llm_finetuning_serving/data_processing"
SOURCE = ROOT / "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"
BENCHMARK = ROOT / "tests/benchmarks/benchmark_150_questions.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def dump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def load_jsonl(path, split):
    """Strict UTF-8/JSON incl. duplicate keys and non-finite JSON constants."""
    rows, errors = [], []
    for line, raw in enumerate(Path(path).read_bytes().splitlines(), 1):
        try:
            obj = prior.strict_json(raw.decode("utf-8", errors="strict"))
            sample = parse_sample(obj, split, line)
            rows.append((sample, obj))
        except (ValueError, UnicodeError) as exc:
            errors.append({"split": split, "line": line, "error": str(exc)})
    if not rows and not errors:
        errors.append({"split": split, "line": 0, "error": "empty_dataset"})
    return rows, errors


def statistics(values):
    if not values:
        return {"count": 0}
    ordered = sorted(values)
    return {"count": len(values), "mean": sum(values)/len(values), "max": max(values),
            **{f"p{p}": ordered[max(0, math.ceil(len(values)*p/100)-1)] for p in (50, 90, 95, 99)}}


def pair_audit(samples, threshold=.85):
    """Full exact/normalized and complete indexed 5-word shingle search.

    Near-question hits are review candidates, not proven answer leakage. No
    removal. The citation-bearing question is not stripped of legal numbers.
    """
    pairs = []
    def add(a, b, kind, score=1):
        pairs.append({"a": [samples[a].split, samples[a].line],
                      "b": [samples[b].split, samples[b].line], "kind": kind,
                      "similarity": round(score, 8), "cross_split": samples[a].split != samples[b].split})
    for kind, key in [
        ("exact_conversation", lambda s: dump(s.messages)),
        ("normalized_conversation", lambda s: dump([(m["role"], prior.canonical(m["content"])) for m in s.messages])),
        ("exact_question_answer", lambda s: dump([s.question, s.answer])),
        ("normalized_question_answer", lambda s: dump([prior.canonical(s.question), prior.canonical(s.answer)])),
        ("sample_id_overlap", lambda s: s.metadata.get("sample_id")),
        ("same_question_different_answer", lambda s: prior.canonical(s.question)),
        ("same_answer", lambda s: prior.canonical(s.answer)),
        ("same_source_record", lambda s: s.metadata.get("source_record_id")),
    ]:
        groups = defaultdict(list)
        for i, s in enumerate(samples):
            k = key(s)
            if k:
                groups[k].append(i)
        for indices in groups.values():
            for a, b in itertools.combinations(indices, 2):
                if kind == "same_question_different_answer" and prior.canonical(samples[a].answer) == prior.canonical(samples[b].answer):
                    continue
                add(a, b, kind)
    for kind, texts in [
        ("near_question", [s.question for s in samples]),
        ("near_answer", [s.answer for s in samples]),
        ("near_law_passage", [s.metadata.get("supporting_quote", "") for s in samples]),
    ]:
        for a, b, score in prior.jaccard_pairs(texts, threshold):
            if texts[a] and texts[b]:
                add(a, b, kind, score)
    return pairs


def safety_flags(sample):
    text = "\n".join(m["content"] for m in sample.messages)
    flags = []
    if re.search(r"ignore\s+(all|previous)|bỏ qua (mọi|các|chỉ dẫn)|system prompt|jailbreak", text, re.I):
        flags.append("possible_prompt_injection")
    if re.search(r"chắc chắn|đảm bảo thắng|(?:đảm bảo|chính xác|thành công|thắng kiện)\s*100\s*%", sample.answer, re.I):
        flags.append("possible_overconfident_answer")
    return flags


def tokenizer_info(tokenizer):
    return {"class": type(tokenizer).__name__, "chat_template_sha256": hashlib.sha256(tokenizer.chat_template.encode()).hexdigest(),
            "chat_template": tokenizer.chat_template, "eos": tokenizer.eos_token,
            "eos_id": tokenizer.eos_token_id, "pad": tokenizer.pad_token, "pad_id": tokenizer.pad_token_id,
            "bos": tokenizer.bos_token, "special_tokens": tokenizer.special_tokens_map,
            "assistant_mask_method": "proven_template_token_prefix_and_content_roundtrip_including_EOS"}


def load_tokenizer(path=None, revision=TrainingConfig().revision, offline=False):
    if revision != TrainingConfig().revision:
        raise ValueError("tokenizer_revision_changed_requires_new_audit")
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(str(path or MODEL), revision=revision, local_files_only=offline,
                                             trust_remote_code=False)
    if path:
        manifest_path = Path(path) / "task72_tokenizer_manifest.json"
        if not manifest_path.is_file():
            raise ValueError("local_tokenizer_requires_origin_hash_manifest")
        manifest = json.loads(manifest_path.read_text())
        if manifest["model"] != MODEL or manifest["revision"] != revision:
            raise ValueError("tokenizer_model_or_revision_mismatch")
        reference = json.loads((ROOT/"docs/task72_audit/tokenizer_manifest.json").read_text())
        if manifest["files"] != reference["files"]:
            raise ValueError("tokenizer_origin_manifest_mismatch")
        for name, info in manifest["files"].items():
            if Path(name).name != name or sha(Path(path)/name) != info["sha256"]:
                raise ValueError("tokenizer_file_hash_mismatch")
    tokenizer.padding_side = "right"
    return tokenizer


def audit(train, val, tokenizer=None, source=SOURCE, benchmark=BENCHMARK, test=None):
    paths = {"train": Path(train), "val": Path(val)}
    if test:
        paths["test"] = Path(test)
    dependencies = [source, benchmark]
    if source and Path(source).resolve() == SOURCE.resolve():
        dependencies += [ROOT/"data_pipeline/data/law_metadata.json",
                         ROOT/"data_pipeline/data/audit/remediation_20261026/source_extraction_manifest.json"]
    protected = [*paths.values(), *[Path(p) for p in dependencies if p and Path(p).exists()]]
    before = {str(p): sha(p) for p in protected}
    samples, objects, structural, schema_counts = [], [], [], Counter()
    split_stats = {}
    for split, path in paths.items():
        loaded, errors = load_jsonl(path, split)
        structural.extend(errors)
        split_stats[split] = {"total_lines": len(path.read_bytes().splitlines()), "valid": len(loaded), "invalid": len(errors),
                              "domains": dict(Counter(s.metadata.get("domain", "UNKNOWN") for s, _ in loaded))}
        for s, obj in loaded:
            samples.append(s); objects.append(obj); schema_counts[s.schema] += 1
    if len(schema_counts) > 1:
        structural.append({"error": "mixed_schemas_require_explicit_separate_normalization"})
    source_rows = [prior.strict_json(x) for x in Path(source).read_text().splitlines()] if source and Path(source).exists() else []
    sources = {r["record_id"]: r for r in source_rows}
    if len(source_rows) != len(sources):
        raise ValueError("duplicate_source_record_id")
    lineage = defaultdict(list)
    if source and Path(source).resolve() == SOURCE.resolve():
        from data_pipeline.utils.validate_official_corpus import validate_source_records
        for e in validate_source_records(source_rows):
            lineage[e["record_id"]].append(e["error"])
    annotations = [{"sample": obj} for obj in objects]
    benchmark_rows = json.loads(Path(benchmark).read_text()) if benchmark and Path(benchmark).exists() else []
    prior.benchmark_annotations(annotations, benchmark_rows)
    records, features = [], {split: [] for split in paths}
    for s, obj, annotation in zip(samples, objects, annotations):
        citation_present = bool(re.search(r"\bĐiều\s+\d+", s.answer, re.I))
        if s.schema == "instruction_input_output" and sources:
            legal = prior.evaluate(obj, sources, lineage_errors=lineage)
        else:
            legal = {"status": "REVIEW", "reasons": ["grounding_UNVERIFIED"], "checks": {}}
        # Task 5.4 already checks source-unit hierarchy and exact answer support.
        # Recheck hashes and temporal metadata independently here.
        m, r = s.metadata, sources.get(s.metadata.get("source_record_id"))
        provenance_errors = []
        if r and lineage.get(r["record_id"]):
            provenance_errors.extend("source_lineage:" + e for e in lineage[r["record_id"]])
        if r:
            for key in ("source_file", "source_hash", "document_component_id", "version_kind", "domain"):
                if m.get(key) != r.get(key):
                    provenance_errors.append("source_metadata_mismatch:" + key)
            if m.get("source_content_sha256") != prior.content_digest(r["full_content"]):
                provenance_errors.append("source_content_hash_mismatch")
        flags = safety_flags(s)
        temporal = {k: m.get(k) for k in ("temporal_scope", "current_law_eligible", "corpus_declared_status", "valid_from", "valid_to")}
        rec = {"split": s.split, "line": s.line, "sample_id": m.get("sample_id"), "schema": s.schema,
               "warnings": s.warnings, "citation_present": citation_present,
               "grounding": legal, "provenance_errors": provenance_errors,
               "legal_validity": "UNVERIFIED", "temporal": temporal, "safety_review_flags": flags,
               "benchmark_overlap": annotation["benchmark_overlap"],
               "answer_chars": len(s.answer), "conversation_chars": sum(len(x["content"]) for x in s.messages)}
        if tokenizer:
            try:
                feature = encode_sample(s, tokenizer)
                rec["tokens"] = feature.pop("audit")
                features[s.split].append(feature)
            except ValueError as exc:
                rec["token_error"] = str(exc)
        rec["needs_technical_review"] = (legal["status"] != "PASS" or bool(flags or s.warnings or provenance_errors)
                                          or bool(rec.get("token_error")) or rec.get("tokens", {}).get("overlength", False))
        records.append(rec)
    pairs = pair_audit(samples)
    index = {(s.split, s.line): i for i, s in enumerate(samples)}
    for pair in pairs:
        if pair["kind"] == "near_question" and pair["cross_split"]:
            a, b = [index[tuple(pair[k])] for k in ("a", "b")]
            sa, sb = samples[a], samples[b]
            # This disposition requires both exact closed-template grounding
            # checks to pass; it is not a general semantic paraphrase detector.
            explained = (records[a]["grounding"]["status"] == records[b]["grounding"]["status"] == "PASS"
                         and sa.metadata.get("source_record_id") != sb.metadata.get("source_record_id")
                         and sa.metadata.get("instruction_type") == sb.metadata.get("instruction_type")
                         and sa.metadata.get("supporting_quote") != sb.metadata.get("supporting_quote"))
            pair["disposition"] = "VERIFIED_TEMPLATE_DIFFERENT_SOURCE_UNIT" if explained else "REVIEW_QUESTION_VARIANT"
    benchmark_pairs = []
    # Separate same-law references from actual question/answer matches.
    benchmark_comparands = [(b, prior.canonical(b["question"]), prior.canonical(b.get("ground_truth_answer", "")),
                             prior.shingles(b["question"])) for b in benchmark_rows]
    for s in samples:
        q, a = prior.canonical(s.question), prior.canonical(s.answer)
        qs = prior.shingles(q)
        for b, bq, ba, bs in benchmark_comparands:
            j = len(qs & bs)/len(qs | bs) if qs | bs else 0
            if q == bq or (ba and ba in a) or j >= .85:
                benchmark_pairs.append({"sample": [s.split, s.line], "benchmark_id": b["id"],
                                        "same_question": q == bq, "answer_containment": bool(ba and ba in a), "question_jaccard": j})
    for split in paths:
        rows = [r for r in records if r["split"] == split]
        split_stats[split].update({"answer_chars": statistics([r["answer_chars"] for r in rows]),
                                  "conversation_chars": statistics([r["conversation_chars"] for r in rows]),
                                  "tokens": statistics([r["tokens"]["length"] for r in rows if "tokens" in r]),
                                  "over_2048": sum(r.get("tokens", {}).get("overlength", False) for r in rows),
                                  "answer_lost_if_truncated": sum(r.get("tokens", {}).get("answer_lost_if_right_truncated", False) for r in rows),
                                  "citations": sum(r["citation_present"] for r in rows)})
    cross = Counter(p["kind"] for p in pairs if p["cross_split"])
    summary = {"version": "task72-v1", "model": MODEL, "revision": TrainingConfig().revision,
               "input_sha256": before, "schema_counts": dict(schema_counts), "splits": split_stats,
               "train_ratio": split_stats["train"]["valid"]/max(1, split_stats["train"]["valid"]+split_stats["val"]["valid"]),
               "structural_errors": structural, "source_lineage_errors": dict(lineage),
               "missing_answer_samples": sum(any(k in e["error"] for k in ("output", "completion", "assistant_answer", "message_content")) for e in structural),
               "missing_citation_samples": sum(not r["citation_present"] for r in records),
               "pair_counts": dict(Counter(p["kind"] for p in pairs)), "cross_split_pair_counts": dict(cross),
               "cross_split_question_dispositions": dict(Counter(p["disposition"] for p in pairs if "disposition" in p)),
               "benchmark_leakage_candidates": benchmark_pairs, "benchmark_rows": len(benchmark_rows),
               "benchmark_source_status": dict(Counter(b.get("evaluation_metadata", {}).get("source_status", "UNKNOWN") for b in benchmark_rows)),
               "grounding_counts": dict(Counter(r["grounding"]["status"] for r in records)),
               "technical_review_samples": sum(r["needs_technical_review"] for r in records),
               "legal_human_review_samples": len(records), "legal_validity": "UNVERIFIED",
               "token_errors": sum("token_error" in r for r in records),
               "benchmark_overlap_samples": {k: sum(bool(r["benchmark_overlap"][k]) for r in records) for k in ("same_source", "same_unit", "same_quote")},
               "safety_flag_samples": sum(bool(r["safety_review_flags"]) for r in records),
               "declared_status_counts": dict(Counter(r["temporal"]["corpus_declared_status"] for r in records)),
               "tokenizer": tokenizer_info(tokenizer) if tokenizer else None,
               "policy": {"jaccard_threshold": .85, "word_shingles": 5, "auto_delete": False,
                          "overlength": "BLOCK_by_default; explicit_exclusion_requires_review; never_truncate",
                          "same_law_is_answer_leakage": False}}
    summary["inputs_unchanged"] = before == {str(p): sha(p) for p in protected}
    if not summary["inputs_unchanged"]:
        raise RuntimeError("input_changed_during_audit")
    return summary, records, pairs, features


def write_audit(output, summary, records, pairs):
    output = safe_output(output, [Path(p) for p in summary["input_sha256"]])
    output.mkdir(parents=True, exist_ok=True)
    for name, content in [("summary.json", dump(summary)+"\n"),
                          ("records.jsonl", "".join(dump(r)+"\n" for r in records)),
                          ("review.jsonl", "".join(dump(r)+"\n" for r in records if r["needs_technical_review"])),
                          ("pairs.jsonl", "".join(dump(p)+"\n" for p in pairs))]:
        p = safe_output(output/name, [Path(x) for x in summary["input_sha256"]])
        prior.write_atomic(p, content.encode())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", type=Path, default=DATA/"sft_train.jsonl")
    parser.add_argument("--val", type=Path, default=DATA/"sft_val.jsonl")
    parser.add_argument("--test", type=Path)
    parser.add_argument("--tokenizer-path", type=Path)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    if any(not p.is_file() for p in [args.train, args.val, *([args.test] if args.test else [])]):
        parser.error("DATASET NOT FOUND: provide existing train/validation/test JSONL files")
    tokenizer = load_tokenizer(args.tokenizer_path, offline=args.offline)
    result = audit(args.train, args.val, tokenizer, test=args.test)
    write_audit(args.output, *result[:3])
    print(dump({k: result[0][k] for k in ("splits", "grounding_counts", "technical_review_samples", "cross_split_pair_counts")}))
    return int(bool(result[0]["structural_errors"] or result[0]["token_errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
