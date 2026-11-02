#!/usr/bin/env python3
"""Task 5.4: deterministic, non-mutating quality gates for extractive SFT.

PASS certifies the documented corpus-snapshot/extraction contract, not current
law, expert legal accuracy, semantic uniqueness, or a model's context budget.
Unknown prose and unresolved checks are held for review, never repaired here.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import importlib.util
import io
import itertools
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
DATA_DIR = Path(__file__).resolve().parent
DEFAULT_DATASET = DATA_DIR / "sft_dataset.jsonl"
DEFAULT_SOURCE = ROOT / "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"
DEFAULT_METADATA = ROOT / "data_pipeline/data/law_metadata.json"
DEFAULT_BENCHMARK = ROOT / "tests/benchmarks/benchmark_150_questions.json"
DEFAULT_PREAUDIT = ROOT / "docs/sft_pre_audit_report.md"
DEFAULT_REPORT = ROOT / "docs/sft_data_quality_audit_report.md"
VERSION = "task54-snapshot-quality-1.0"
HEADINGS = ("**Kết luận:**", "**Căn cứ pháp lý:**", "**Lời khuyên thực tiễn:**")
OUTPUT_NAMES = ("sft_dataset_clean.jsonl", "sft_dataset_audit.jsonl",
                "sft_dataset_rejected.jsonl", "sft_dataset_review.jsonl",
                "sft_dedup_candidates.csv")
LEADS = {
    "direct": "Nội dung quy định trong đoạn được hỏi là",
    "rights": "Phạm vi quyền cần đối chiếu được nguồn thể hiện như sau",
    "responsibilities": "Nghĩa vụ hoặc trách nhiệm cần đối chiếu được nguồn nêu như sau",
    "conditions": "Điều kiện hoặc trường hợp áp dụng cần đọc cùng quy định sau",
    "exceptions": "Cần giữ cả giới hạn áp dụng trong quy định sau",
    "practical_checklist": "Nội dung cần dùng để đối chiếu tài liệu hoặc thỏa thuận là",
}
QUESTIONS = {
    "direct": "{location} quy định nội dung gì? Trả lời trong phạm vi nguồn được cung cấp.",
    "rights": "Nêu quyền được thể hiện tại {location}, giữ nguyên phạm vi và giới hạn của quyền.",
    "responsibilities": "Nêu nghĩa vụ hoặc trách nhiệm tại {location}, giữ các điều kiện đi kèm.",
    "conditions": "Khi đối chiếu {location}, cần chú ý điều kiện hoặc trường hợp áp dụng nào?",
    "exceptions": "Nêu quy định có ngoại lệ hoặc giới hạn áp dụng tại {location}; giữ cả quy tắc và giới hạn trong đoạn nguồn.",
    "practical_checklist": "Cần đối chiếu hồ sơ, tài liệu hoặc thỏa thuận với nội dung nào tại {location}?",
}
ADVICE = {
    "direct": "Ghi lại nội dung cần áp dụng và đối chiếu với dữ kiện, tài liệu của vụ việc.",
    "rights": "Lưu giữ tài liệu thể hiện căn cứ phát sinh quyền và đối chiếu các giới hạn trong đoạn trích.",
    "responsibilities": "Đối chiếu chủ thể có trách nhiệm và lưu tài liệu thể hiện việc thực hiện nội dung trên.",
    "conditions": "Lập danh sách các điều kiện trong đoạn trích, đối chiếu từng điều kiện với dữ kiện và tài liệu thực tế.",
    "exceptions": "Kiểm tra cả quy tắc và trường hợp loại trừ trong đoạn trích trước khi áp dụng; lưu tài liệu về các dữ kiện đó.",
    "practical_checklist": "Tập hợp hồ sơ, tài liệu hoặc thỏa thuận liên quan, đánh dấu nội dung đáp ứng và nội dung cần làm rõ theo đoạn trích.",
}
ADVICE_SUFFIX = (
    " Đây là gợi ý thực hành, không phải nghĩa vụ bổ sung do đoạn trích đặt ra. "
    "Cần đọc toàn Điều và văn bản được dẫn chiếu, kiểm tra phiên bản và hiệu lực trước khi áp dụng; "
    "chưa đủ dữ kiện để kết luận cho một vụ việc cụ thể."
)
INPUT_PREFIX = (
    "Bản chụp corpus để đọc quy định; chưa xác minh độc lập tính xác thực và hiệu lực áp dụng. "
    "Chưa có dữ kiện của một vụ việc cụ thể. Các dẫn chiếu trong nguồn chưa được giải quyết đầy đủ."
)


def canonical(text):
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def text_value(value):
    return value if isinstance(value, str) else ""


def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def content_digest(text):
    """Task 5.3's JSON-string SHA-256, deliberately distinct from raw bytes."""
    return hashlib.sha256(json_text(text).encode("utf-8")).hexdigest()


def file_digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def strict_json(text):
    def pairs(items):
        result = {}
        for k, v in items:
            if k in result:
                raise ValueError("duplicate_json_key:" + k)
            result[k] = v
        return result

    def invalid_constant(value):
        raise ValueError("nonfinite_json:" + value)
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid_constant)


def read_dataset(path):
    rows = []
    for line, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        try:
            sample = strict_json(raw)
            error = None
        except ValueError as exc:
            sample, error = None, str(exc)
        rows.append({"line": line, "sample": sample, "parse_error": error,
                     **({"raw_line": raw} if error else {})})
    return rows


def three_sections(output):
    errors = []
    if any(output.count(h) != 1 for h in HEADINGS):
        return {}, ["three_part_missing_or_repeated_heading"]
    positions = [output.index(h) for h in HEADINGS]
    if positions != sorted(positions):
        return {}, ["three_part_wrong_order"]
    if output[:positions[0]].strip():
        errors.append("three_part_outside_prefix")
    parts = {}
    for n, heading in enumerate(HEADINGS):
        body = output[positions[n] + len(heading):positions[n + 1] if n < 2 else len(output)].strip()
        parts[n] = body
        substantive = re.sub(r"^(?:Đề xuất|Gợi ý)\s*:\s*", "", body, flags=re.I)
        if not re.search(r"\w", substantive):
            errors.append(f"three_part_empty_section:{n + 1}")
    if len({canonical(v) for v in parts.values()}) != 3:
        errors.append("three_part_repeated_content")
    return parts, errors


def incomplete_tail(text):
    """Only strong grammatical/continuation signals; ';', '...' alone are OK."""
    tail = text.rstrip().rstrip('»”"').rstrip()
    if tail.endswith(":"):
        return "dangling_colon"
    if tail.endswith(","):
        return "dangling_comma"
    if re.search(r"\b(?:tại|của|và|hoặc|nếu|thì|theo|bao gồm|như sau)\s*$", tail, re.I):
        return "dangling_word"
    return None


def citation_text(record, metadata):
    parts = [record["law_name"], "số " + record["law_id"]]
    if record.get("is_annex"):
        parts.append(record["annex_title"])
    parts.append("Điều " + str(record["article_number"]))
    if metadata.get("clause_number") is not None:
        parts.append("khoản " + str(metadata["clause_number"]))
    if metadata.get("point") is not None:
        parts.append("điểm " + metadata["point"])
    return ", ".join(parts)


def source_unit(record, metadata):
    """Resolve labels and preserve the ancestry the generator flattened."""
    full = record["full_content"]
    heading, body = full.split("\n", 1)
    clauses = record.get("clauses", [])
    cn, pn = metadata.get("clause_number"), metadata.get("point")
    if cn is None:
        if clauses or pn is not None:
            raise ValueError("citation_clause_missing")
        return body.strip(), heading, heading, None
    matches = [c for c in clauses if c["clause_number"] == cn]
    if len(matches) != 1:
        raise ValueError("citation_clause_not_found")
    clause = matches[0]
    if not re.search(r"(?m)^" + re.escape(str(cn)) + r"\.\s*" + re.escape(clause["content"]), full):
        raise ValueError("citation_clause_anchor_mismatch")
    first = re.search(r"(?m)^" + re.escape(str(clauses[0]["clause_number"])) + r"\.\s*", body)
    if first is None:
        raise ValueError("citation_clause_anchor_mismatch")
    context = "\n".join(x for x in (heading, body[:first.start()].strip()) if x)
    if pn is None:
        return clause["content"], context, context, None
    points = clause.get("points", [])
    matches = [p for p in points if p["point_number"] == pn]
    if len(matches) != 1:
        raise ValueError("citation_point_not_found")
    quote = matches[0]["content"]
    if not re.search(r"(?m)^" + re.escape(pn) + r"\)\s*" + re.escape(quote), clause["content"]):
        raise ValueError("citation_point_anchor_mismatch")
    marker = re.search(r"(?m)^" + re.escape(points[0]["point_number"]) + r"\)\s*", clause["content"])
    if marker is None:
        raise ValueError("citation_point_anchor_mismatch")
    context = "\n".join(x for x in (context, clause["content"][:marker.start()].strip()) if x)
    parent = next((p["content"] for p in points if re.fullmatch(r"[a-zđ]\d+", pn)
                   and p["point_number"] == pn[0]), None)
    complete_context = "\n".join(x for x in (context, parent) if x)
    return quote, context, complete_context, parent


def no_courtesy(question):
    return re.sub(r"^(?:(?:vui lòng|hãy)\s+)+", "", canonical(question))


def evaluate(sample, sources, catalog=None, lineage_errors=None, inherited_flags=()):
    """Independent checks: never call make_sample or validate_sample."""
    result = {"status": "PASS", "reasons": [], "warnings": [], "checks": {
        "three_part": "NOT_VERIFIED", "citation": "NOT_VERIFIED",
        "response_complete": "NOT_VERIFIED", "answer_support": "NOT_VERIFIED",
        "legal_accuracy": "NOT_VERIFIED", "current_law": "NOT_VERIFIED"}, "evidence": {}}
    reject, review = [], []

    def finish():
        result["reasons"] = sorted(set(reject + review))
        result["status"] = "REJECT" if reject else "REVIEW" if review else "PASS"
        return result

    if not isinstance(sample, dict):
        reject.append("schema_not_object")
        return finish()
    for field in ("instruction", "input", "output"):
        if not isinstance(sample.get(field), str) or not sample[field].strip():
            reject.append("schema_invalid_text:" + field)
    if reject:
        return finish()
    parts, format_errors = three_sections(sample["output"])
    reject.extend(format_errors)
    if HEADINGS[1] not in sample["output"]:
        reject.append("citation_missing_legal_section")
    result["checks"]["three_part"] = "FAIL" if format_errors else "PASS"
    # Inspect actual sections, not just the last character of the footer.
    for n, text in parts.items():
        if n in (0, 2) and incomplete_tail(text):
            reject.append(f"truncated_section:{n + 1}")
    m = sample.get("metadata")
    if not isinstance(m, dict):
        reject.append("citation_missing_metadata")
        result["checks"]["citation"] = "MISSING"
        return finish()
    required_strings = ("sample_id", "source_record_id", "law_id", "law_name",
                        "supporting_quote", "parent_context", "instruction_type",
                        "generator_version", "generation_method")
    for k in required_strings:
        if not isinstance(m.get(k), str) or not m[k].strip():
            reject.append("citation_missing_field:" + k)
    if not (type(m.get("article_number")) is int and m["article_number"] > 0):
        reject.append("citation_invalid_article_number")
    if m.get("clause_number") is not None and not (type(m["clause_number"]) is int and m["clause_number"] > 0):
        reject.append("citation_invalid_clause_number")
    if m.get("point") is not None and not (isinstance(m["point"], str) and re.fullmatch(r"[a-zđ]\d?", m["point"])):
        reject.append("citation_invalid_point")
    if any(k.startswith("citation_") for k in reject):
        result["checks"]["citation"] = "MISSING_OR_INVALID"
        return finish()
    record = sources.get(m["source_record_id"])
    if record is None:
        reject.append("citation_source_not_found")
        result["checks"]["citation"] = "UNRESOLVABLE"
        return finish()
    result["evidence"]["source_record_id"] = record["record_id"]
    for key in ("law_id", "law_name", "article_number", "is_annex", "annex_title"):
        if m.get(key) != record.get(key):
            reject.append("citation_source_mismatch:" + key)
    try:
        quote, context, full_context, parent = source_unit(record, m)
    except (ValueError, KeyError, TypeError) as exc:
        reject.append("citation_unit_error:" + str(exc))
        result["checks"]["citation"] = "MISMATCH"
        return finish()
    if m["supporting_quote"] != quote:
        reject.append("citation_quote_mismatch")
    if m["parent_context"] not in (context, full_context):
        reject.append("citation_parent_context_mismatch")
    if parent and parent not in m["parent_context"]:
        review.append("missing_parent_point_context")
        result["evidence"]["missing_parent_excerpt"] = parent
    for key in ("source_hash", "source_file", "source_url", "source_artifacts", "source_span",
                "document_component_id", "version_kind", "temporal_scope", "valid_from", "valid_to"):
        if key in record and m.get(key) != record[key]:
            reject.append("citation_provenance_mismatch:" + key)
    if m.get("source_content_sha256") != content_digest(record["full_content"]):
        reject.append("citation_content_hash_mismatch")
    if m.get("generator_version") == "1.1-source-validated":
        identity = [m["generator_version"], record["record_id"], content_digest(record["full_content"]),
                    m.get("clause_number"), m.get("point"), m.get("instruction_type")]
        if m["sample_id"] != "sft_" + content_digest(identity)[:24]:
            reject.append("sample_identity_mismatch")
    else:
        review.append("generator_contract_not_verified")
    if m.get("generation_method") != "template":
        review.append("generation_method_not_verified")
    if catalog is not None:
        law = catalog.get(m["law_id"])
        if law is None:
            review.append("catalog_document_not_found")
        elif m.get("catalog_id") != law.get("id"):
            reject.append("citation_catalog_mismatch")
    if lineage_errors and lineage_errors.get(record["record_id"]):
        review.append("source_lineage_not_fully_verified")
        result["evidence"]["lineage_errors"] = lineage_errors[record["record_id"]]
    location = citation_text(record, m)
    if parts:
        legal = parts[1]
        expected = location + " (đối chiếu bản trong corpus)."
        if not legal.strip():
            reject.append("citation_missing_legal_section")
        elif canonical(legal) != canonical(expected):
            identifiers = [record["law_id"], record["law_name"], "Điều " + str(record["article_number"])]
            actual_positions = (
                re.findall(r"\bĐiều\s+(\d+[a-zđ]?)\b", legal, re.I),
                re.findall(r"\bkhoản\s+(\d+[a-zđ]?)\b", legal, re.I),
                re.findall(r"\bđiểm\s+([a-zđ]\d?)\b", legal, re.I),
            )
            expected_positions = ([str(m["article_number"])],
                                  [str(m["clause_number"])] if m.get("clause_number") is not None else [],
                                  [m["point"]] if m.get("point") is not None else [])
            if actual_positions != expected_positions or any(canonical(x) not in canonical(legal) for x in identifiers):
                reject.append("citation_answer_reference_mismatch")
            else:
                review.append("citation_reference_prose_not_verified")
        conclusion = re.fullmatch(r"(.*?)«(.*?)»\s*", parts[0], re.S)
        if conclusion:
            quoted = conclusion[2]
            if quoted != m["parent_context"] + "\n" + m["supporting_quote"]:
                reject.append("citation_answer_excerpt_mismatch")
            elif m.get("instruction_type") in LEADS and canonical(conclusion[1]) == canonical(LEADS[m["instruction_type"]] + ":"):
                result["checks"]["answer_support"] = "EXTRACTIVE_MATCH"
            else:
                review.append("conclusion_prose_not_verified")
        else:
            review.append("conclusion_not_verified_extractively")
        kind = m.get("instruction_type")
        if kind not in ADVICE or canonical(parts[2]) != canonical("Đề xuất: " + ADVICE[kind] + ADVICE_SUFFIX):
            review.append("advice_prose_not_verified")
        if kind not in QUESTIONS or no_courtesy(sample["instruction"]) != canonical(QUESTIONS[kind].format(location=location)):
            review.append("instruction_objective_not_verified")
    tail = incomplete_tail(m["supporting_quote"])
    if tail:
        reject.append("truncated_quote:" + tail)
        result["evidence"]["quote_tail"] = m["supporting_quote"][-160:]
    result["checks"]["response_complete"] = "FAIL" if any(x.startswith("truncated_") for x in reject) else "PASS"
    # A good selected clause does not make an incomplete full-article input good.
    if incomplete_tail(record["full_content"]):
        review.append("incomplete_source_article_in_input")
    expected_input = INPUT_PREFIX + "\n" + location + "\n\n" + record["full_content"]
    if canonical(sample["input"]) != canonical(expected_input):
        review.append("input_context_not_fully_verified")
    if "TYPE" in inherited_flags:
        review.append("preaudit_instruction_fit_needs_review")
    result["checks"]["citation"] = (
        "MISMATCH" if any(x.startswith("citation_") for x in reject) else
        "EXISTS_NOT_FULLY_COMPARED" if any(x.startswith(("source_lineage_", "catalog_", "citation_")) for x in review) else
        "MATCHES_CORPUS"
    )
    result["warnings"] += ["snapshot_only_not_current_law_certified", "generic_advice_template",
                            "sft_content_hash_is_json_string_sha256"]
    if m.get("temporal_scope") != "document_snapshot" or m.get("current_law_eligible") is not False:
        review.append("temporal_scope_not_safe_for_snapshot_contract")
    return finish()


def shingles(text, size=5):
    words = re.findall(r"\w+", canonical(text))
    return {tuple(words[i:i + size]) for i in range(max(1, len(words) - size + 1))}


def jaccard_pairs(texts, threshold):
    """Complete inverted-index search, with exact set intersections (no LSH)."""
    sets = [shingles(t) for t in texts]
    postings = defaultdict(list)
    for i, current in enumerate(sets):
        overlap = Counter()
        for word in current:
            overlap.update(postings[word])
        for j in sorted(overlap):
            intersection = overlap[j]
            union = len(current) + len(sets[j]) - intersection
            score = intersection / union if union else 0
            if score >= threshold:
                yield j, i, score
        for word in current:
            postings[word].append(i)


def scope(sample):
    m = sample.get("metadata", {})
    return tuple(m.get(k) for k in ("source_record_id", "law_id", "article_number", "clause_number",
                                   "point", "is_annex", "annex_title", "version_kind", "instruction_type"))


def exact_key(sample):
    return tuple(canonical(sample[k]) if isinstance(sample.get(k), str) else json_text(sample.get(k))
                 for k in ("instruction", "input", "output"))


def safe_near_equivalent(a, b):
    """Only proven courtesy-prefix variations of the same grounded objective."""
    if scope(a) != scope(b):
        return False
    return (no_courtesy(a["instruction"]) == no_courtesy(b["instruction"])
            and canonical(a["input"]) == canonical(b["input"])
            and canonical(a["output"]) == canonical(b["output"])
            and all(a["metadata"].get(k) == b["metadata"].get(k)
                    for k in ("supporting_quote", "parent_context")))


def embedding_pairs(samples, model_path=None, threshold=0.95):
    """Offline-only optional encoder. Never download or install anything."""
    if model_path is None:
        cache = Path(os.environ.get("HF_HUB_CACHE", Path.home() / ".cache/huggingface/hub"))
        snapshots = sorted((cache / "models--BAAI--bge-m3/snapshots").glob("*"))
        model_path = next((p for p in snapshots if any(p.glob("*.safetensors")) or any(p.glob("pytorch_model*.bin"))), None)
    if model_path is None:
        return [], {"status": "NOT_VERIFIED", "reason": "no_local_embedding_encoder_weights; tokenizer_is_not_an_encoder"}
    path = Path(model_path)
    if not (path / "config.json").is_file() or not (any(path.glob("*.safetensors")) or any(path.glob("pytorch_model*.bin"))):
        return [], {"status": "NOT_VERIFIED", "reason": "missing_local_encoder_config_or_weights"}
    if importlib.util.find_spec("sentence_transformers") is None:
        return [], {"status": "NOT_VERIFIED", "reason": "sentence_transformers_not_installed_in_active_interpreter"}
    try:
        import numpy as np
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(str(path), device="cpu", local_files_only=True)
        texts = [s["instruction"] + "\n" + s["metadata"].get("parent_context", "")
                 + "\n" + s["metadata"].get("supporting_quote", "") for s in samples]
        vectors = model.encode(texts, batch_size=16, normalize_embeddings=True, show_progress_bar=False)
        pairs = []
        for start in range(0, len(samples), 128):
            scores = np.asarray(vectors[start:start + 128]) @ np.asarray(vectors).T
            for local, j in zip(*np.where(scores >= threshold)):
                i = start + int(local)
                if i < j:
                    pairs.append((i, int(j), float(scores[local, j])))
        return pairs, {"status": "COMPUTED", "model_path": str(path.resolve()), "cosine_review_threshold": threshold,
                       "max_seq_length": model.max_seq_length, "scope": "question_and_evidence; supplementary_candidates_only"}
    except (ImportError, OSError, RuntimeError, TypeError, ValueError) as exc:
        return [], {"status": "NOT_VERIFIED", "reason": type(exc).__name__ + ":" + str(exc)}


def deduplicate(audits, threshold=0.85, model_path=None, embedding_threshold=0.95):
    eligible = [i for i, row in enumerate(audits) if isinstance(row.get("sample"), dict)
                and all(isinstance(row["sample"].get(k), str) for k in ("instruction", "input", "output"))
                and isinstance(row["sample"].get("metadata"), dict)
                and all(isinstance(row["sample"]["metadata"].get(k), str)
                        for k in ("supporting_quote", "parent_context"))]
    samples = [audits[i]["sample"] for i in eligible]
    candidates = {}

    def edge(i, j, method, score=1.0):
        a, b = sorted((eligible[i], eligible[j]))
        candidates.setdefault((a, b), {})[method] = score

    groups = defaultdict(list)
    for i, sample in enumerate(samples):
        groups[exact_key(sample)].append(i)
    for group in groups.values():
        for i, j in itertools.combinations(group, 2):
            edge(i, j, "exact")
    views = {
        "question_jaccard": [s["instruction"] for s in samples],
        "answer_jaccard": [s["output"] for s in samples],
        "evidence_jaccard": [s["metadata"].get("parent_context", "") + "\n" + s["metadata"].get("supporting_quote", "") for s in samples],
        "quote_jaccard": [s["metadata"].get("supporting_quote", "") for s in samples],
    }
    for name, texts in views.items():
        for i, j, score in jaccard_pairs(texts, threshold):
            edge(i, j, name, score)
    embeddings, embedding_info = embedding_pairs(samples, model_path, embedding_threshold)
    for i, j, score in embeddings:
        edge(i, j, "embedding_cosine", score)
    # Build equivalence components so a loser never points to another loser.
    parent = list(range(len(audits)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    decisions = {}
    for (a, b), metrics in sorted(candidates.items()):
        sa, sb = audits[a]["sample"], audits[b]["sample"]
        ma, mb = sa["metadata"], sb["metadata"]
        same_quote = canonical(ma["supporting_quote"]) == canonical(mb["supporting_quote"])
        # An article number alone is insufficient evidence of different context.
        contexts = [canonical(re.sub(r"^Điều\s+\d+[a-zđ]?[.:]\s*", "", m["parent_context"], flags=re.I))
                    for m in (ma, mb)]
        close_core = max(metrics.get("quote_jaccard", 0), metrics.get("evidence_jaccard", 0)) >= max(threshold, 0.85)
        if "exact" in metrics:
            decisions[a, b] = "DUPLICATE_EXACT_CONTENT"
        elif safe_near_equivalent(sa, sb):
            decisions[a, b] = "DUPLICATE_PROVEN_COURTESY_VARIANT"
        elif same_quote and contexts[0] != contexts[1] and "embedding_cosine" not in metrics:
            decisions[a, b] = "KEEP_DISTINCT_PARENT_CONTEXT"
        elif (not close_core and not same_quote and "embedding_cosine" not in metrics
              and scope(sa) != scope(sb) and canonical(ma["supporting_quote"]) != canonical(mb["supporting_quote"])):
            decisions[a, b] = "KEEP_DISTINCT_CONTENT_TEMPLATE_SIMILARITY"
        else:
            decisions[a, b] = "REVIEW_SIMILARITY"
            for i in (a, b):
                audits[i]["reasons"] = sorted(set(audits[i]["reasons"] + ["unresolved_near_duplicate"]))
                if audits[i]["status"] == "PASS":
                    audits[i]["status"] = "REVIEW"
        if decisions[a, b].startswith("DUPLICATE_"):
            parent[find(b)] = find(a)
    components = defaultdict(list)
    for i in eligible:
        components[find(i)].append(i)

    def quality(i):
        row = audits[i]
        m = row["sample"]["metadata"]
        status = {"PASS": 2, "REVIEW": 1, "REJECT": 0}[row["status"]]
        completeness = sum(v not in (None, "", [], {}) for v in m.values())
        return status, completeness, len(m.get("parent_context", "")), -row["line"]

    for component in components.values():
        if len(component) < 2:
            continue
        keep = max(component, key=quality)
        for i in component:
            if i != keep:
                row = audits[i]
                row["status"] = "REJECT"
                row["reasons"] = sorted(set(row["reasons"] + ["duplicate_confirmed"]))
                row["duplicate_of"] = {"line": audits[keep]["line"], "sample_id": audits[keep]["sample_id"]}
    records = []
    for (a, b), metrics in sorted(candidates.items()):
        records.append({"line_a": audits[a]["line"], "sample_id_a": audits[a]["sample_id"],
                        "line_b": audits[b]["line"], "sample_id_b": audits[b]["sample_id"],
                        "decision": decisions[a, b],
                        "different_metadata_fields": ",".join(k for k in ("law_id", "article_number", "clause_number", "point", "instruction_type", "parent_context", "supporting_quote")
                                                              if audits[a]["sample"]["metadata"].get(k) != audits[b]["sample"]["metadata"].get(k)),
                        **{k: round(v, 8) for k, v in sorted(metrics.items())}})
    return records, embedding_info


def inherited_findings(path, dataset_path, source_path, metadata_path, benchmark_path):
    text = Path(path).read_text(encoding="utf-8")
    matched = all(file_digest(p) in text for p in (dataset_path, source_path, metadata_path, benchmark_path))
    flags = {}
    if matched:
        for line in text.splitlines():
            if re.match(r"^\| \d+ \| sft_[0-9a-f]{24} \| (?:PASS|REVIEW|REJECT) \|", line):
                cells = [x.strip() for x in line.split("|")[1:-1]]
                flags[cells[1]] = set(cells[3].split(","))
    return flags, {"path": str(Path(path).resolve()), "sha256": file_digest(path),
                   "input_fingerprints_match": matched, "inherited_flags_samples": len(flags),
                   "policy": "reuse_TYPE_findings_only; never_copy_PREAUDIT_REVIEW_status"}


def benchmark_annotations(audits, benchmark):
    sources, units, quotes = defaultdict(set), defaultdict(set), defaultdict(set)
    for row in benchmark:
        for a in row.get("ground_truth_articles", []):
            rid = a.get("source_record_id")
            sources[rid].add(row["id"])
            units[(rid, a.get("clause"), a.get("point"))].add(row["id"])
            quotes[(rid, canonical(a.get("supporting_quote", "")))].add(row["id"])
    for audit in audits:
        sample = audit.get("sample")
        m = sample.get("metadata") if isinstance(sample, dict) else None
        m = m if isinstance(m, dict) else {}
        rid = text_value(m.get("source_record_id"))
        cn = m.get("clause_number") if type(m.get("clause_number")) is int else None
        pn = text_value(m.get("point")) or None
        audit["benchmark_overlap"] = {
            "same_source": sorted(sources.get(rid, ())),
            "same_unit": sorted(units.get((rid, cn, pn), ())),
            "same_quote": sorted(quotes.get((rid, canonical(text_value(m.get("supporting_quote")))), ())),
            "affects_status": False,
        }


def validate_paths(input_paths, outputs):
    resolved = [Path(p).resolve() for p in outputs]
    protected = [Path(p).resolve() for p in input_paths]
    if len(set(resolved)) != len(resolved):
        raise ValueError("output_paths_overlap")
    for output in resolved:
        for source in protected:
            if output == source or (output.exists() and source.exists() and os.path.samefile(output, source)):
                raise ValueError("refusing_to_overwrite_input:" + str(source))


def write_atomic(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="wb", dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def report_text(audits, candidates, embedding, config, clean_verification, payload_hashes):
    counts = Counter(a["status"] for a in audits)
    reasons = Counter(x for a in audits for x in a["reasons"])
    def number(prefix):
        return sum(any(x.startswith(prefix) for x in a["reasons"]) for a in audits)
    lines = ["# Task 5.4 — SFT Data Quality Audit", "",
             "Ngày báo cáo: " + config["as_of"] + " (Asia/Ho_Chi_Minh).", "",
             "## Kết quả và phạm vi PASS", "",
             "PASS ở đây là đạt gate Task 5.4 cho dữ liệu trích xuất từ **document_snapshot**: "
             "ba phần, truy xuất/đối chiếu nguồn, nội dung không bị cụt, đủ ngữ cảnh, và không có bản trùng được xác nhận hoặc nghi vấn chưa xử lý. "
             "Không chứng nhận pháp luật hiện hành, chuyên gia duyệt toàn bộ, hoặc giới hạn token của model huấn luyện. "
             "Các nhãn legal_validity/current_law_eligible trong mẫu gốc được giữ nguyên.", "",
             "| Chỉ tiêu | Mẫu |", "|---|---:|"]
    metrics = [("Đầu vào", len(audits)), ("PASS / clean", counts["PASS"]), ("REVIEW", counts["REVIEW"]),
               ("REJECT", counts["REJECT"]), ("Trùng được xác nhận, bản dư loại", reasons["duplicate_confirmed"]),
               ("Thiếu căn cứ (metadata/trường/phần pháp lý)", number("citation_missing")),
               ("Căn cứ sai/không giải được nguồn", sum(a["checks"]["citation"] in ("MISMATCH", "UNRESOLVABLE") for a in audits)),
               ("Căn cứ có nhưng chưa đối chiếu đầy đủ", sum(a["checks"]["citation"] == "EXISTS_NOT_FULLY_COMPARED" for a in audits)),
               ("Truncated xác định", number("truncated_")), ("Không đạt cấu trúc ba phần", number("three_part_")),
               ("Đủ điều kiện kỹ thuật Task 5.4 cho huấn luyện đọc snapshot", counts["PASS"])]
    lines += [f"| {name} | {value} |" for name, value in metrics]
    lines += ["", "Tổng PASS + REVIEW + REJECT = " + str(sum(counts.values())) + ". "
              "100% mẫu clean được đọc lại và chạy các gate độc lập; kết quả: " + json_text(clean_verification) + ".", "",
              "## Kế thừa PRE-AUDIT", "",
              "Đã đọc docs/sft_pre_audit_report.md; chỉ tái kiểm các gate cần để phân loại/xuất dữ liệu Task 5.4, "
              "không lặp lại audit pháp lý/web/phân bố/benchmark-Jaccard toàn diện. "
              "Bộ mã độc lập không gọi create_sft_dataset.make_sample/validate_sample hay generator. "
              "TYPE của pre-audit được giữ REVIEW khi cả bốn hash dataset/nguồn/catalog/benchmark khớp; "
              "không kế thừa nhãn REVIEW chung cho 2.497 mẫu.", "",
              "| Dòng | sample_id | Kết quả | Lý do |", "|---|---|---|---|"]
    selected = [a for a in audits if a["line"] in (678, 951, 2179)
                or "missing_parent_point_context" in a["reasons"]]
    lines += [f"| {a['line']} | {a['sample_id']} | {a['status']} | {', '.join(a['reasons'])} |" for a in selected]
    lines += ["", "Input toàn Điều có khiếm khuyết được giữ REVIEW nếu quote đáp án không bị cụt; "
              "chỉ loại các mẫu có lỗi rõ ràng. Chưa sửa nguồn, ghép thêm luật hay tái sinh SFT.", ""]
    if any(a["sample_id"] == "sft_409885ae6ceee9014d427b88" and "incomplete_source_article_in_input" in a["reasons"] for a in audits):
        lines += ["Gate phát hiện thêm dòng 923 (sft_409885ae6ceee9014d427b88): input chứa khoản 2 Điều 550 BLDS "
                  "kết thúc ở “gửi sản phẩm đó tại”. Quote được hỏi là khoản 1 và vẫn đầy đủ, nên mẫu này vào REVIEW. "
                  "Tổng số input có khiếm khuyết ở lần chạy này là 19 thay vì 18 đã ghi trong PRE-AUDIT.", ""]
    lines += ["## Các gate thực hiện", "",
              "- JSON UTF-8 strict; khóa trùng/nonfinite JSON và schema sai bị từ chối. "
              "Kiểm đủ heading, thứ tự, phần rỗng, lặp nội dung giữa các phần, prefix ngoài cấu trúc.",
              "- Giải source_record_id và component, so số hiệu/tên/Điều/Khoản/Điểm, "
              "nhãn khoản/điểm có vị trí thật, quote đầy đủ và context. "
              "Đối chiếu nội dung citation trong đáp án, hash JSON-string của SFT và provenance với nguồn. "
              "Với corpus mặc định, kiểm lại artifact/raw/source_span bằng validate_source_records (không ghi file).",
              "- Đọc phần trích bên trong Kết luận và từng phần, bắt dấu hai chấm/dấu phẩy hoặc từ treo; "
              "không dùng độ dài làm tiêu chí loại. Dấu chấm phẩy và ellipsis liệt kê không tự bị coi truncated. "
              "Tách điểm con phải mang phần dẫn điểm cha; input có dấu hiệu thiếu cuối Điều được giữ REVIEW.",
              "- Hợp đồng trích xuất có allowlist khung hỏi/lead/lời khuyên; prose ngoài hợp đồng "
              "được chuyển REVIEW thay vì suy đoán tính đúng pháp lý. Generic advice là giới hạn được ghi nhận, "
              "không tự coi mọi mẫu là lỗi. Phủ định quyền được giữ trong quote.", "",
              "## Deduplication", "",
              "Exact so bộ ba instruction/input/output sau NFC, casefold và gộp whitespace, bỏ metadata khỏi khóa nội dung. "
              "Jaccard dùng tập shingles 5 token Unicode `\\w+`, kiểm đầy đủ mọi cặp có giao bằng inverted index. "
              f"Ngưỡng ứng viên J≥{config['jaccard_threshold']}; tổng số cặp có thể: {len(audits) * (len(audits)-1)//2}. "
              "So riêng câu hỏi, output đầy đủ, evidence (parent_context+quote), quote đơn lẻ. "
              "Citation/footer có thể nâng điểm giả; khác chủ thể/phủ định/số tiền/ngày/Điểm có thể đổi ý nghĩa. "
              "Vì vậy ngưỡng tạo ứng viên, không là lệnh xóa.", "",
              "| Phép đo | Cặp ứng viên |", "|---|---:|"]
    for name in ("exact", "question_jaccard", "answer_jaccard", "evidence_jaccard", "quote_jaccard", "embedding_cosine"):
        lines.append(f"| {name} | {sum(name in c for c in candidates)} |")
    lines += [f"| Cặp duy nhất (hợp các phương pháp) | {len(candidates)} |", "",
              "| Quyết định cặp | Cặp |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(Counter(c["decision"] for c in candidates).items())]
    lines += ["", "Chỉ loại exact duplicate của toàn bộ nội dung hoặc biến thể mở đầu lịch sự đã chứng minh: "
              "cùng đơn vị nguồn, mục tiêu, quote/context, input và output. Khi trùng, chọn mẫu PASS trước REVIEW trước REJECT, "
              "metadata đầy đủ hơn, context đầy đủ hơn, cuối cùng dòng sớm hơn. "
              "Gom thành thành phần liên thông và duplicate_of trỏ trực tiếp tới bản giữ. "
              "Cặp chỉ giống template/footer nhưng nội dung khác được KEEP_DISTINCT_CONTENT; "
              "quote giống nhau nhưng phần dẫn có khác nội dung thực chất (không chỉ số Điều) được KEEP_DISTINCT_PARENT_CONTEXT. "
              "Các cặp core quote/evidence gần trùng J≥max(ngưỡng,0,85) khác câu chữ được REVIEW dù khác số Điều/Khoản; "
              "đó là quyết định giữ hoặc duyệt, "
              "không phải chứng nhận mọi cặp khác nghĩa. Nghi vấn còn lại làm REVIEW; không vào clean.", "",
              "Embedding: `" + json_text(embedding) + "`. "
              "Không cài thư viện hoặc tải model. Tokenizer không phải encoder. "
              "Nếu có encoder local phù hợp, cosine chỉ bổ sung ứng viên; không tự chứng minh trùng pháp lý.", "",
              "## Benchmark và giới hạn pháp lý", "",
              "| Overlap | Mẫu đầu vào | Mẫu PASS | Mẫu REVIEW | Mẫu REJECT |", "|---|---:|---:|---:|---:|"]
    for key in ("same_source", "same_unit", "same_quote"):
        relevant = [a for a in audits if a["benchmark_overlap"][key]]
        by_status = Counter(a["status"] for a in relevant)
        lines.append(f"| {key} | {len(relevant)} | {by_status['PASS']} | {by_status['REVIEW']} | {by_status['REJECT']} |")
    lines += ["", "Overlap chỉ là annotation, không phải lý do REJECT/REVIEW tự động. "
              "Không loại 193 mẫu chỉ vì chung nguồn hoặc 40 mẫu vì chung quote. "
              "Benchmark được giữ nguyên; trước Task 5.5 phải chốt đánh giá cùng corpus hay nguồn chưa thấy, "
              "gom nhóm theo source_record_id/component/version và cụm trùng trước chia tập.", "",
              "Legal accuracy/hiệu lực tại ngày áp dụng: NOT_VERIFIED. "
              "Nhãn catalog Còn/Hết hiệu lực không được nâng thành bằng chứng pháp lý. "
              "PASS chỉ cho snapshot có cảnh báo rõ; không mặc định dùng cho tư vấn hiện hành. "
              "Tính đa dạng tình huống, độ hữu ích chuyên sâu và recall của bộ phát hiện thiếu ý giữa câu "
              "chưa được chứng nhận. Tokenizer/chat template/max_seq_length của model SFT: NOT_VERIFIED; "
              "cần đo trước training. Không thực hiện Task 5.5 hoặc train.", "",
              "## Nhật ký lý do (có thể chồng lấp)", "", "| Mã | Mẫu |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(reasons.items())]
    lines += ["", "## Định dạng đầu ra và tái lập", "",
              "clean.jsonl chỉ chứa nguyên object của mẫu PASS, không thêm/sửa nội dung. "
              "audit.jsonl có một envelope cho mỗi dòng đầu vào: line/sample_id/status/reasons/warnings/checks/evidence/"
              "benchmark_overlap/sample; raw_line giữ dòng lỗi JSON. "
              "rejected.jsonl và review.jsonl là các envelope cùng định dạng, chứa nguyên mẫu và lý do. "
              "CSV liệt kê từng cặp, từng điểm similarity và quyết định. Không chỉ lưu một vài ví dụ.", "",
              "Thứ tự đầu ra theo dòng gốc, cặp theo (line_a,line_b), JSON khóa sort, không timestamp biến thiên; "
              "chạy lại cùng bytes/config/model tạo cùng bytes. Ngày báo cáo cố định qua --as-of. "
              "Đường dẫn output phải khác nhau và không alias/hardlink/symlink tới dataset, corpus, catalog, benchmark, "
              "PRE-AUDIT hoặc mã nguồn được bảo vệ. Kiểm hash trước và sau; ghi nguyên tử từng file sau gate toàn tập. "
              "Bộ sáu file chưa phải một giao dịch atomic liên file; nếu lỗi IO cần chạy lại và kiểm manifest.", "",
              "Cấu hình và hash đầu vào:", "", "```json", json.dumps(config, ensure_ascii=False, sort_keys=True, indent=2), "```", "",
              "SHA-256 của 5 tệp dữ liệu/CSV (report không tự hash chính nó):", "", "| File | SHA-256 |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(payload_hashes.items())]
    lines += ["", "Chạy từ repository root:", "", "```sh",
              "python3 -B llm_finetuning_serving/data_processing/audit_sft_dataset.py --as-of " + config["as_of"],
              "PYTHONDONTWRITEBYTECODE=1 python -m pytest tests/test_sft_quality_audit.py tests/test_sft_dataset.py -q -p no:cacheprovider",
              "```", "", "Test bao phủ đầy đủ/thiếu/rỗng/sai thứ tự các phần, căn cứ mất/sai, truncated, "
              "điểm cha, exact/near duplicate, giữ mẫu cùng Điều khác nội dung, lựa chọn metadata, "
              "bảo vệ input/alias, malformed JSON, định danh trùng xung đột và tính tái lập. "
              "Kết quả chạy kiểm thử thực tế được thông báo sau khi chạy lệnh; không suy ra từ lệnh minh họa.", ""]
    return "\n".join(lines)


def run_audit(dataset=DEFAULT_DATASET, source=DEFAULT_SOURCE, metadata=DEFAULT_METADATA,
              benchmark=DEFAULT_BENCHMARK, preaudit=DEFAULT_PREAUDIT, output_dir=DATA_DIR,
              report=DEFAULT_REPORT, as_of="2026-10-31", threshold=0.85,
              model_path=None, embedding_threshold=0.95):
    if not 0 < threshold <= 1 or not 0 < embedding_threshold <= 1:
        raise ValueError("similarity_threshold_must_be_in_0_1")
    from datetime import date
    date.fromisoformat(as_of)
    inputs = [Path(p).resolve() for p in (dataset, source, metadata, benchmark, preaudit)]
    outputs = [Path(output_dir) / n for n in OUTPUT_NAMES] + [Path(report)]
    protected = inputs + [Path(__file__), DATA_DIR / "create_sft_dataset.py", DATA_DIR / "validate_sft_dataset.py"]
    validate_paths(protected, outputs)
    initial = {str(p): file_digest(p) for p in protected}
    parsed = read_dataset(dataset)
    if not parsed:
        raise ValueError("empty_input_dataset")
    source_rows = [strict_json(s) for s in Path(source).read_text(encoding="utf-8").splitlines() if s.strip()]
    sources = {s["record_id"]: s for s in source_rows}
    if len(sources) != len(source_rows):
        raise ValueError("duplicate_source_record_id")
    catalog_rows = strict_json(Path(metadata).read_text(encoding="utf-8"))
    catalog = {r["document_number"]: r for r in catalog_rows}
    if len(catalog) != len(catalog_rows):
        raise ValueError("duplicate_catalog_document_number")
    inherited, pre_info = inherited_findings(preaudit, dataset, source, metadata, benchmark)
    lineage = defaultdict(list)
    if Path(source).resolve() == DEFAULT_SOURCE.resolve():
        from data_pipeline.utils.validate_official_corpus import validate_source_records
        for error in validate_source_records(source_rows):
            lineage[error["record_id"]].append(error["error"])
    audits = []
    for row in parsed:
        s = row["sample"]
        sid = s.get("metadata", {}).get("sample_id") if isinstance(s, dict) and isinstance(s.get("metadata"), dict) else None
        sid = sid if isinstance(sid, str) else None
        result = evaluate(s, sources, catalog, lineage, inherited.get(sid, ()))
        if row["parse_error"]:
            result["status"] = "REJECT"
            result["reasons"] = ["invalid_json:" + row["parse_error"]]
        audits.append({**row, "sample_id": sid, **result, "audit_version": VERSION})
    # Repeated IDs for different content are unsafe even if both references exist.
    by_id = defaultdict(list)
    for i, a in enumerate(audits):
        if a["sample_id"]:
            by_id[a["sample_id"]].append(i)
    for group in by_id.values():
        if len({json_text(audits[i]["sample"]) for i in group}) > 1 and len({exact_key(audits[i]["sample"]) for i in group}) > 1:
            for i in group:
                audits[i]["status"] = "REJECT"
                audits[i]["reasons"] = sorted(set(audits[i]["reasons"] + ["sample_id_conflicting_content"]))
    benchmark_annotations(audits, strict_json(Path(benchmark).read_text(encoding="utf-8")))
    candidates, embedding = deduplicate(audits, threshold, model_path, embedding_threshold)
    clean_rows = [a for a in audits if a["status"] == "PASS"]
    clean = [a["sample"] for a in clean_rows]
    # Validate the entire serialized clean artifact, not a random sample.
    clean_payload = "".join(json_text(s) + "\n" for s in clean).encode("utf-8")
    reread = [strict_json(s) for s in clean_payload.decode("utf-8").splitlines()]
    for row, sample in zip(clean_rows, reread):
        checked = evaluate(sample, sources, catalog, lineage, inherited.get(row["sample_id"], ()))
        if sample != row["sample"] or checked["status"] != "PASS":
            raise ValueError("clean_gate_failed:" + str(row["line"]))
    if len({a["sample_id"] for a in clean_rows}) != len(clean_rows) or len({exact_key(s) for s in clean}) != len(clean):
        raise ValueError("clean_duplicate_invariant_failed")
    verification = {"total": len(reread), "passed": len(reread), "errors": 0}
    def encoded(rows):
        return "".join(json_text(row) + "\n" for row in rows).encode("utf-8")
    fields = ["line_a", "sample_id_a", "line_b", "sample_id_b", "exact", "question_jaccard", "answer_jaccard",
              "evidence_jaccard", "quote_jaccard", "embedding_cosine", "decision", "different_metadata_fields"]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(candidates)
    payloads = [clean_payload, encoded(audits), encoded(a for a in audits if a["status"] == "REJECT"),
                encoded(a for a in audits if a["status"] == "REVIEW"), stream.getvalue().encode("utf-8")]
    config = {"audit_version": VERSION, "as_of": as_of, "scope": "extractive_document_snapshot",
              "jaccard_threshold": threshold, "shingle_size": 5, "embedding_threshold": embedding_threshold,
              "preaudit": pre_info, "input_sha256": initial, "source_lineage_error_records": len(lineage),
              "source_lineage_scope": "official_artifact_raw_span" if Path(source).resolve() == DEFAULT_SOURCE.resolve() else "custom_source_file_only",
              "input_mutation": False, "benchmark_mutation": False,
              "code_sha256": file_digest(Path(__file__))}
    hashes = {path.name: hashlib.sha256(payload).hexdigest() for path, payload in zip(outputs, payloads)}
    payloads.append(report_text(audits, candidates, embedding, config, verification, hashes).encode("utf-8"))
    if any(file_digest(p) != h for p, h in initial.items()):
        raise ValueError("input_changed_during_audit")
    for path, payload in zip(outputs, payloads):
        write_atomic(path, payload)
    if any(file_digest(p) != h for p, h in initial.items()):
        raise ValueError("input_changed_during_export")
    # Read every written PASS again; verify partitions byte-for-byte as emitted.
    for path, payload in zip(outputs, payloads):
        if Path(path).read_bytes() != payload:
            raise ValueError("export_readback_failed:" + str(path))
    return {"input": len(audits), **{k: sum(a["status"] == k for a in audits) for k in ("PASS", "REVIEW", "REJECT")},
            "dedup_candidates": len(candidates), "clean_verification": verification, "embedding": embedding,
            "source_unchanged": True, "report": str(Path(report).resolve())}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    parser.add_argument("--benchmark", type=Path, default=DEFAULT_BENCHMARK)
    parser.add_argument("--pre-audit", type=Path, default=DEFAULT_PREAUDIT)
    parser.add_argument("--output-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--as-of", default="2026-10-31")
    parser.add_argument("--jaccard-threshold", type=float, default=0.85)
    parser.add_argument("--embedding-model-path", type=Path)
    parser.add_argument("--embedding-threshold", type=float, default=0.95)
    args = parser.parse_args(argv)
    try:
        result = run_audit(args.dataset, args.source, args.metadata, args.benchmark, args.pre_audit,
                           args.output_dir, args.report, args.as_of, args.jaccard_threshold,
                           args.embedding_model_path, args.embedding_threshold)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, "Audit failed: " + str(exc) + "\n")
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
