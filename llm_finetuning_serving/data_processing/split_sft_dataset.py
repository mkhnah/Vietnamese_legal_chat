#!/usr/bin/env python3
"""Task 5.5: split all audited PASS records, stratified without cutting groups.

Input is exclusively sft_dataset_clean.jsonl. Task 5.4 audit/CSV are immutable
evidence, never alternative sources for training records. Original JSON lines
are reused verbatim. No model, legal inference, regeneration or training.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import hashlib
import io
import itertools
import json
import math
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from llm_finetuning_serving.data_processing.audit_sft_dataset import (
    canonical, file_digest, jaccard_pairs, json_text, strict_json, validate_paths, write_atomic,
)

VERSION = "task55-group-stratified-1.0"
DATA = Path(__file__).resolve().parent
DOMAINS = ("education", "housing", "labor")
DEFAULT_INPUT = DATA / "sft_dataset_clean.jsonl"
DEFAULT_AUDIT = DATA / "sft_dataset_audit.jsonl"
DEFAULT_CANDIDATES = DATA / "sft_dedup_candidates.csv"
DEFAULT_AUDIT_REPORT = ROOT / "docs/sft_data_quality_audit_report.md"
DEFAULT_REPORT = ROOT / "docs/sft_split_report.md"
TRAIN = DATA / "sft_train.jsonl"
VAL = DATA / "sft_val.jsonl"
THRESHOLD = 0.85
SCORES = ("exact", "question_jaccard", "answer_jaccard", "evidence_jaccard", "quote_jaccard", "embedding_cosine")
DECISIONS = {"DUPLICATE_EXACT_CONTENT", "DUPLICATE_PROVEN_COURTESY_VARIANT", "REVIEW_SIMILARITY",
             "KEEP_DISTINCT_PARENT_CONTEXT", "KEEP_DISTINCT_CONTENT_TEMPLATE_SIMILARITY"}


def article_key(sample):
    m = sample["metadata"]
    return (m["law_id"], m["document_component_id"], m["article_number"], m["is_annex"],
            m.get("annex_title"), m["version_kind"], m["source_hash"])


def content_key(sample, fields=("instruction", "output")):
    return tuple(canonical(sample[k]) for k in fields)


def read_clean(path, expected_count):
    records, raw_lines, seen, source_identities = [], [], set(), {}
    for line_number, raw in enumerate(Path(path).read_bytes().splitlines(), 1):
        if not raw.strip():
            raise ValueError(f"blank_input_line:{line_number}")
        sample = strict_json(raw.decode("utf-8", errors="strict"))
        if not isinstance(sample, dict) or set(sample) != {"instruction", "input", "output", "metadata"}:
            raise ValueError(f"invalid_schema:{line_number}")
        if any(not isinstance(sample[k], str) or not sample[k].strip() for k in ("instruction", "input", "output")):
            raise ValueError(f"invalid_text:{line_number}")
        m = sample["metadata"]
        if not isinstance(m, dict):
            raise ValueError(f"invalid_metadata:{line_number}")
        for key in ("sample_id", "domain", "source_record_id", "law_id", "document_component_id",
                    "version_kind", "source_hash", "supporting_quote", "parent_context"):
            if not isinstance(m.get(key), str) or not m[key].strip():
                raise ValueError(f"invalid_metadata_field:{line_number}:{key}")
        if m["domain"] not in DOMAINS:
            raise ValueError("unknown_domain:" + m["domain"])
        if type(m.get("article_number")) is not int or m["article_number"] < 1:
            raise ValueError(f"invalid_article:{line_number}")
        if type(m.get("is_annex")) is not bool:
            raise ValueError(f"invalid_annex:{line_number}")
        if m.get("clause_number") is not None and (type(m["clause_number"]) is not int or m["clause_number"] < 1):
            raise ValueError(f"invalid_clause:{line_number}")
        if m.get("point") is not None and not isinstance(m["point"], str):
            raise ValueError(f"invalid_point:{line_number}")
        if m["sample_id"] in seen:
            raise ValueError("duplicate_sample_id:" + m["sample_id"])
        seen.add(m["sample_id"])
        identity = article_key(sample) + (m["domain"],)
        rid = m["source_record_id"]
        if rid in source_identities and source_identities[rid] != identity:
            raise ValueError("conflicting_source_record_identity:" + rid)
        source_identities[rid] = identity
        records.append(sample)
        raw_lines.append(raw + b"\n")
    if expected_count is not None and len(records) != expected_count:
        raise ValueError(f"unexpected_pass_count:{len(records)} != {expected_count}")
    if len(records) < 2:
        raise ValueError("need_at_least_two_samples")
    if {s["metadata"]["domain"] for s in records} != set(DOMAINS):
        raise ValueError("input_must_contain_exactly_three_declared_domains")
    return records, raw_lines


def verify_pass_proof(samples, audit_path, report_path, candidates_path, input_path):
    """Require a one-to-one match to the immutable Task 5.4 PASS partition."""
    proof, counts = {}, Counter()
    for raw in Path(audit_path).read_text(encoding="utf-8").splitlines():
        row = strict_json(raw)
        if not isinstance(row, dict) or row.get("status") not in {"PASS", "REVIEW", "REJECT"}:
            raise ValueError("invalid_task54_audit_status")
        sid = row.get("sample_id")
        if not isinstance(sid, str) or sid in proof:
            raise ValueError("invalid_or_duplicate_task54_audit_id")
        if not isinstance(row.get("sample"), dict) or row["sample"].get("metadata", {}).get("sample_id") != sid:
            raise ValueError("task54_audit_identity_mismatch")
        proof[sid] = row
        counts[row["status"]] += 1
    pass_ids = {sid for sid, row in proof.items() if row["status"] == "PASS"}
    clean_ids = {s["metadata"]["sample_id"] for s in samples}
    if pass_ids != clean_ids:
        raise ValueError("clean_is_not_the_exact_task54_PASS_partition")
    for sample in samples:
        if sample != proof[sample["metadata"]["sample_id"]]["sample"]:
            raise ValueError("clean_content_differs_from_audited_PASS")
    # Task 5.4 report has a SHA-256 manifest for these artifacts. Reject stale CSV.
    report = Path(report_path).read_text(encoding="utf-8")
    for path in (input_path, audit_path, candidates_path):
        expected_row = f"| {Path(path).name} | {file_digest(path)} |"
        if expected_row not in report:
            raise ValueError("task54_report_hash_mismatch:" + str(path))
    return proof, dict(sorted(counts.items()))


class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))

    def find(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[max(a, b)] = min(a, b)


def build_groups(samples, candidates_path, audited_ids, threshold=THRESHOLD):
    index = {s["metadata"]["sample_id"]: i for i, s in enumerate(samples)}
    uf = UnionFind(len(samples))
    unions = Counter()

    def join_keys(name, key):
        known = {}
        for i, sample in enumerate(samples):
            value = key(sample)
            if value in known:
                uf.join(known[value], i)
                unions[name] += 1
            else:
                known[value] = i

    join_keys("source_record_id", lambda s: s["metadata"]["source_record_id"])
    join_keys("legal_article_version", article_key)
    base_source_groups = len({uf.find(i) for i in range(len(samples))})
    for name, fields in [("exact_question_answer", ("instruction", "output")),
                         ("exact_question", ("instruction",)), ("exact_answer", ("output",)),
                         ("exact_triple", ("instruction", "input", "output"))]:
        join_keys(name, lambda s, fields=fields: content_key(s, fields))
    pairs, csv_total, csv_excluded = {}, 0, 0

    def pair(a, b):
        return pairs.setdefault(tuple(sorted((a, b))), {"methods": {}, "must_link": False, "task54_decision": ""})

    with Path(candidates_path).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"sample_id_a", "sample_id_b", "decision", *SCORES}
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not required <= set(reader.fieldnames):
            raise ValueError("invalid_task54_candidate_csv_schema")
        seen = set()
        for row in reader:
            csv_total += 1
            a, b = row["sample_id_a"], row["sample_id_b"]
            if a == b or a not in audited_ids or b not in audited_ids or row["decision"] not in DECISIONS:
                raise ValueError("invalid_task54_candidate_reference_or_decision")
            ids = tuple(sorted((a, b)))
            if ids in seen:
                raise ValueError("duplicate_task54_candidate_pair")
            seen.add(ids)
            scores = {}
            for method in SCORES:
                if row[method] != "":
                    value = float(row[method])
                    if not math.isfinite(value) or not 0 <= value <= 1.000001:
                        raise ValueError("invalid_candidate_similarity")
                    scores[method] = min(value, 1.0)
            if a not in index or b not in index:
                csv_excluded += 1
                continue
            info = pair(index[a], index[b])
            info["task54_decision"] = row["decision"]
            info["methods"].update({"task54_" + k: v for k, v in scores.items()})
            # Grouping for leakage is deliberately more conservative than dedup.
            # Equal quotes in different parent contexts remain separate samples.
            info["must_link"] = (row["decision"].startswith("DUPLICATE_") or row["decision"] == "REVIEW_SIMILARITY"
                                 or any(scores.get(k, 0) >= threshold for k in ("exact", "answer_jaccard", "evidence_jaccard", "quote_jaccard", "embedding_cosine")))
    views = {
        "answer_jaccard": [s["output"] for s in samples],
        "evidence_jaccard": [s["metadata"]["parent_context"] + "\n" + s["metadata"]["supporting_quote"] for s in samples],
        "quote_jaccard": [s["metadata"]["supporting_quote"] for s in samples],
    }
    for method, texts in views.items():
        for a, b, score in jaccard_pairs(texts, threshold):
            info = pair(a, b)
            info["methods"][method] = score
            info["must_link"] = True
    for (a, b), info in sorted(pairs.items()):
        if info["must_link"]:
            uf.join(a, b)
    components = defaultdict(list)
    for i in range(len(samples)):
        components[uf.find(i)].append(i)
    groups = []
    for members in components.values():
        members = sorted(members, key=lambda i: samples[i]["metadata"]["sample_id"])
        identity = hashlib.sha256(json_text([samples[i]["metadata"]["sample_id"] for i in members]).encode()).hexdigest()[:24]
        groups.append({"id": "group_" + identity, "members": members,
                       "domains": dict(Counter(samples[i]["metadata"]["domain"] for i in members))})
    groups.sort(key=lambda g: g["id"])
    info = {"base_source_groups": base_source_groups, "final_groups": len(groups),
            "largest_group_samples": max(len(g["members"]) for g in groups),
            "mixed_domain_groups": sum(len(g["domains"]) > 1 for g in groups),
            "task54_candidate_rows": csv_total, "task54_both_PASS_pairs": csv_total - csv_excluded,
            "task54_excluded_endpoint_pairs": csv_excluded,
            "must_link_near_pairs": sum(p["must_link"] for p in pairs.values()),
            "fresh_similarity_pairs": dict(Counter(k for p in pairs.values() for k in p["methods"] if not k.startswith("task54_"))),
            "key_union_links": dict(sorted(unions.items()))}
    return groups, pairs, info


def target_counts(totals, val_fraction):
    fraction = Fraction(str(val_fraction))
    if not 0 < fraction < 1:
        raise ValueError("validation_fraction_must_be_between_0_and_1")
    total = sum(totals.values())
    target = total * fraction
    n_val = (2 * target.numerator + target.denominator) // (2 * target.denominator)
    n_val = max(1, min(total - 1, n_val))
    ideal = {d: Fraction(n_val * totals[d], total) for d in DOMAINS}
    counts = {d: ideal[d].numerator // ideal[d].denominator for d in DOMAINS}
    order = sorted(DOMAINS, key=lambda d: (-(ideal[d] - counts[d]), d))
    for d in order[:n_val - sum(counts.values())]:
        counts[d] += 1
    return n_val, counts


def reachable_groups(groups):
    """Subset-sum with immutable backpointers: never split or reuse a group."""
    reachable = {0: None}
    for group in groups:
        weight = len(group["members"])
        for old in sorted(tuple(reachable), reverse=True):
            new = old + weight
            if new not in reachable:
                reachable[new] = (old, group["id"])
    return reachable


def reconstruct(reachable, target):
    result = set()
    while target:
        previous, group_id = reachable[target]
        result.add(group_id)
        target = previous
    return result


def choose_groups(groups, totals, val_fraction=0.12, seed=42):
    if type(seed) is not int:
        raise ValueError("seed_must_be_an_integer")
    if len(groups) < 2:
        raise ValueError("cannot_create_nonempty_train_and_validation_without_cutting_a_single_group")
    n_val, targets = target_counts(totals, val_fraction)
    rng = random.Random(seed)
    pure = {d: [] for d in DOMAINS}
    mixed = []
    for group in groups:
        if len(group["domains"]) == 1:
            pure[next(iter(group["domains"]))].append(group)
        else:
            mixed.append(group)
    for d in DOMAINS:
        rng.shuffle(pure[d])
    rng.shuffle(mixed)
    reachable = {d: reachable_groups(pure[d]) for d in DOMAINS}
    preferred = tuple(rng.random() < val_fraction for _ in mixed)
    masks = [preferred]
    if len(mixed) <= 7:
        other = list(itertools.product((False, True), repeat=len(mixed)))
        rng.shuffle(other)
        masks += [m for m in other if m != preferred]
        exhaustive_options = True
    else:
        # Bounded seeded search; ratio deviations are reported, never hide a cut.
        masks += [(False,) * len(mixed), (True,) * len(mixed), tuple(not x for x in preferred)]
        masks += [tuple(rng.random() < val_fraction for _ in mixed) for _ in range(124)]
        masks = list(dict.fromkeys(masks))
        exhaustive_options = False
    lcm = math.lcm(*(totals[d] for d in DOMAINS))
    best = None
    tried = 0
    for mask in masks:
        tried += 1
        chosen_mixed = {g["id"] for g, selected in zip(mixed, mask) if selected}
        mixed_counts = Counter()
        for g in mixed:
            if g["id"] in chosen_mixed:
                mixed_counts.update(g["domains"])
        remaining = {d: targets[d] - mixed_counts[d] for d in DOMAINS}
        if all(remaining[d] in reachable[d] for d in DOMAINS):
            choices = remaining
            objective = (0, 0)
        else:
            # For a fixed mixed assignment, optimize global count first and
            # squared domain deviations second, exactly over reachable sums.
            states = {0: (0, ())}
            for d in DOMAINS:
                following = {}
                for subtotal, (cost, chosen) in states.items():
                    for value in sorted(reachable[d]):
                        actual = mixed_counts[d] + value
                        candidate_cost = cost + (actual - targets[d]) ** 2 * (lcm // totals[d])
                        new_total = subtotal + actual
                        if new_total not in following or candidate_cost < following[new_total][0]:
                            following[new_total] = (candidate_cost, chosen + (value,))
                states = following
            feasible = [v for v in states if 0 < v < sum(totals.values())]
            if not feasible:
                continue
            total = min(feasible, key=lambda v: (abs(v - n_val), states[v][0], v))
            choices = dict(zip(DOMAINS, states[total][1]))
            objective = (abs(total - n_val), states[total][0])
        selected = set(chosen_mixed)
        for d in DOMAINS:
            selected.update(reconstruct(reachable[d], choices[d]))
        if best is None or objective < best[0]:
            best = objective, selected
        if objective == (0, 0):
            break
    if best is None:
        raise ValueError("no_nonempty_group_preserving_partition")
    val_indices = {i for g in groups if g["id"] in best[1] for i in g["members"]}
    info = {"target_val_total": n_val, "target_val_by_domain": targets,
            "target_rounding": "nearest_total_half_up_then_Hamilton_largest_remainders",
            "method": "union_find_groups_seeded_subset_sum_per_domain_with_mixed_group_search",
            "mixed_assignments_tried": tried, "all_mixed_assignments_available": exhaustive_options,
            "targets_met_exactly": best[0] == (0, 0),
            "optimization": "absolute_total_count_error_then_integer_weighted_squared_domain_error"}
    return val_indices, info


def leakage_checks(samples, groups, pairs, val_indices, proof):
    train_indices = set(range(len(samples))) - val_indices
    if not train_indices or not val_indices:
        raise ValueError("empty_partition")
    def overlap(key):
        return len({key(samples[i]) for i in train_indices} & {key(samples[i]) for i in val_indices})
    checks = {
        "sample_id_overlap": overlap(lambda s: s["metadata"]["sample_id"]),
        "exact_question_answer_overlap": overlap(content_key),
        "exact_question_overlap": overlap(lambda s: content_key(s, ("instruction",))),
        "exact_answer_overlap": overlap(lambda s: content_key(s, ("output",))),
        "exact_triple_overlap": overlap(lambda s: content_key(s, ("instruction", "input", "output"))),
        "source_record_id_overlap": overlap(lambda s: s["metadata"]["source_record_id"]),
        "legal_article_version_overlap": overlap(article_key),
        "clause_unit_overlap": overlap(lambda s: article_key(s) + (s["metadata"].get("clause_number"), s["metadata"].get("point"))),
        "split_components": sum(bool(set(g["members"]) & val_indices) and bool(set(g["members"]) & train_indices) for g in groups),
        "must_link_near_pairs_crossing": sum(info["must_link"] and ((a in val_indices) != (b in val_indices)) for (a, b), info in pairs.items()),
        "non_PASS_samples_used": sum(proof[s["metadata"]["sample_id"]]["status"] != "PASS" for s in samples),
    }
    if any(checks.values()):
        raise ValueError("leakage_check_failed:" + json_text(checks))
    informational = {
        "shared_law_ids": sorted({samples[i]["metadata"]["law_id"] for i in train_indices}
                                 & {samples[i]["metadata"]["law_id"] for i in val_indices}),
        "template_question_candidate_pairs_crossing": sum(not info["must_link"] and ((a in val_indices) != (b in val_indices)) for (a, b), info in pairs.items()),
    }
    return checks, informational


def protected_paths(inputs, outputs):
    protected = set(Path(p).resolve() for p in inputs)
    # Protect all existing Task 5.3/5.4 artifacts/code, not only the clean file.
    for directory in {DATA, Path(inputs[0]).resolve().parent}:
        for p in directory.iterdir():
            if p.is_file() and p.suffix in {".jsonl", ".csv", ".md", ".py"} and p.name not in {"sft_train.jsonl", "sft_val.jsonl", "sft_split_report.md"}:
                protected.add(p.resolve())
    for name in ("docs/sft_pre_audit_report.md", "docs/sft_data_quality_audit_report.md",
                 "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "data_pipeline/data/law_metadata.json",
                 "tests/benchmarks/benchmark_150_questions.json"):
        p = ROOT / name
        if p.exists():
            protected.add(p.resolve())
    validate_paths(protected, outputs)
    return {str(p): file_digest(p) for p in sorted(protected)}


def verify_written(train_bytes, val_bytes, samples, raw_lines, val_indices):
    parsed_train = [strict_json(line.decode("utf-8")) for line in train_bytes.splitlines()]
    parsed_val = [strict_json(line.decode("utf-8")) for line in val_bytes.splitlines()]
    expected_train = [s for i, s in enumerate(samples) if i not in val_indices]
    expected_val = [s for i, s in enumerate(samples) if i in val_indices]
    if parsed_train != expected_train or parsed_val != expected_val:
        raise ValueError("export_schema_or_content_not_preserved")
    if len(parsed_train) + len(parsed_val) != len(samples):
        raise ValueError("export_count_mismatch")
    if train_bytes != b"".join(r for i, r in enumerate(raw_lines) if i not in val_indices) or val_bytes != b"".join(r for i, r in enumerate(raw_lines) if i in val_indices):
        raise ValueError("export_original_json_lines_not_preserved")
    return {"train_json_objects": len(parsed_train), "val_json_objects": len(parsed_val),
            "all_samples_used_once": True, "schema_metadata_text_preserved": True,
            "original_JSON_line_bytes_preserved": True, "blank_output_lines": 0}


def report_text(samples, groups, pairs, val_indices, proof, config, group_info, solver, checks, info, exports, hashes):
    n = len(samples)
    totals = Counter(s["metadata"]["domain"] for s in samples)
    val_counts = Counter(s["metadata"]["domain"] for i, s in enumerate(samples) if i in val_indices)
    lines = ["# Task 5.5 — Phân chia SFT Train/Validation", "", "Ngày báo cáo: " + config["as_of"] + " (Asia/Ho_Chi_Minh).", "",
             "## Kết quả", "", f"Chỉ dùng **{n} mẫu PASS** từ `sft_dataset_clean.jsonl`, đã so toàn bộ object và ID với nhật ký Task 5.4. "
             "Không lấy mẫu từ review/rejected, không thêm/bớt mẫu và không sửa câu hỏi, input, đáp án hay metadata. "
             "Dòng JSON gốc được dùng nguyên byte nội dung; mỗi dòng đầu ra kết thúc bằng LF.", "",
             "| Tập | Số mẫu | Tỷ lệ thực tế | Mục tiêu |", "|---|---:|---:|---:|",
             f"| Train | {n-len(val_indices)} | {(n-len(val_indices))/n*100:.6f}% | {(1-config['val_fraction'])*100:.2f}% |",
             f"| Validation | {len(val_indices)} | {len(val_indices)/n*100:.6f}% | {config['val_fraction']*100:.2f}% |",
             f"| Tổng | {n} | 100% | 100% |", "",
             "| Domain (metadata.domain) | Tổng | Train | Validation | Val/domain | Val mục tiêu nguyên | Sai lệch mẫu |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for d in DOMAINS:
        lines.append(f"| {d} | {totals[d]} | {totals[d]-val_counts[d]} | {val_counts[d]} | {val_counts[d]/totals[d]*100:.6f}% | {solver['target_val_by_domain'][d]} | {val_counts[d]-solver['target_val_by_domain'][d]:+d} |")
    lines += ["", "Seed: **" + str(config["seed"]) + "**. Làm tròn tổng validation tới số nguyên gần nhất (half-up), "
              "sau đó phân bổ quota domain bằng Hamilton/largest remainder. Không dùng khoảng mục tiêu cũ "
              "2.200–2.600 / 300–400 để bổ sung mẫu REVIEW/REJECT.", "",
              "## Phương pháp giữ nhóm và phân tầng", "",
              "1. Union-find theo `source_record_id` và khóa Điều/phiên bản "
              "`(law_id, document_component_id, article_number, is_annex, annex_title, version_kind, source_hash)`. "
              "Các Khoản/Điểm cùng Điều ở cùng tập. Khác component thân/quy chế hoặc phiên bản không bị đồng nhất chỉ bởi số Điều.",
              "2. Gom thêm exact câu hỏi–đáp án, câu hỏi, đáp án và bộ ba instruction/input/output "
              "sau NFC + casefold + gộp whitespace; normalization chỉ dùng so sánh, không ghi lại nội dung.",
              f"3. Đọc toàn bộ CSV Task 5.4, xác nhận hash với báo cáo audit, và tính lại Jaccard shingle 5 token Unicode `\\w+` "
              f"trên toàn tập sạch cho output đầy đủ, evidence=parent_context+quote, quote. Ngưỡng **≥{config['jaccard_threshold']}**. "
              "Mọi cặp đạt ngưỡng trong các góc nhìn này hoặc được CSV xác nhận/nghi trùng cần duyệt được giữ cùng tập, "
              "kể cả Task 5.4 đã giữ chúng vì khác chủ thể/ngữ cảnh. Đây là ràng buộc chống leakage, không xóa hay kết luận chúng là bản sao.",
              "4. Cặp chỉ giống câu hỏi do citation/template và được Task 5.4 ghi KEEP_DISTINCT_CONTENT được thống kê riêng, "
              "không tự nối toàn bộ luật/domain. Điểm cao ở output do footer vẫn được gom một cách bảo thủ. "
              "Không tải model hoặc tính embedding mới; điểm embedding hiện có trong CSV nếu có cũng được dùng ràng buộc.",
              "5. Xáo thứ tự nhóm bằng PRNG seed cố định trên ID nhóm sắp xếp ổn định. Nhóm thuần domain được chọn bằng subset-sum "
              "nguyên nhóm; thử assignment nhóm đa domain rồi tìm quota còn lại. Nếu không khớp quota, "
              "tối ưu độ lệch tổng số mẫu trước, độ lệch domain bình phương có trọng số sau, giữ nguyên nhóm. "
              "Tìm kiếm nhóm đa domain đầy đủ khi ≤7 nhóm, tối đa 128 phương án có seed khi lớn hơn; dừng sớm nếu đạt quota. "
              "Không khẳng định tối ưu toàn cục khi tìm kiếm bị giới hạn.", "",
              "Thống kê nhóm/ứng viên:", "", "```json", json.dumps(group_info, ensure_ascii=False, sort_keys=True, indent=2), "```", "",
              "Kết quả bộ chọn quota:", "", "```json", json.dumps(solver, ensure_ascii=False, sort_keys=True, indent=2), "```", ""]
    if solver["targets_met_exactly"]:
        lines += ["Đạt đúng quota số nguyên cho cả ba domain đồng thời giữ nguyên các nhóm. "
                  "Sai lệch phần trăm 88/12 chỉ do số mẫu phải là số nguyên; không mất mẫu vì group split.", ""]
    else:
        lines += ["**Không khớp đồng thời toàn bộ quota nguyên.** Các sai lệch có trong bảng domain và tổng. "
                  "Ưu tiên giữ nhóm chống leakage, không cắt nhóm để đạt tỷ lệ; kết quả này cần được đánh giá theo sai lệch đã công bố.", ""]
    absent = [d for d in DOMAINS if val_counts[d] == 0 or val_counts[d] == totals[d]]
    if absent:
        lines += ["**Không thể có đủ domain ở cả hai tập với phương án giữ nhóm hiện tại:** " + ", ".join(absent) + ".", ""]
    lines += ["## Kiểm tra sau phân chia", "", "| Phép kiểm bắt buộc | Số vi phạm |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in checks.items()]
    lines += ["", "Đã kiểm parser JSONL trên toàn bộ hai payload, rồi đọc lại file sau ghi và so bytes, ID, object, "
              "schema và metadata với đầu vào. Kết quả: `" + json_text(exports) + "`.", "",
              "Các số 0 chỉ xác nhận quy tắc đã chọn, không chứng nhận độc lập hoàn toàn về ngữ nghĩa hoặc luật chưa từng thấy. "
              "Các `law_id` dùng chung vẫn được phép vì split ở cấp Điều/phiên bản và cụm trùng, không holdout cả văn bản. "
              "Không đánh dấu cặp khác tình huống là duplicate chỉ vì cùng Điều; chúng vẫn được giữ nguyên và ở cùng tập do source-level separation.", "",
              "Thông tin không phải lỗi theo chính sách đã chọn:", "", "```json", json.dumps(info, ensure_ascii=False, sort_keys=True, indent=2), "```", "",
              "| Loại cặp Task 5.4 / tính lại | Cặp trong tập sạch | Cắt qua Train/Val | Chính sách |", "|---|---:|---:|---|"]
    methods = sorted({k for p in pairs.values() for k in p["methods"]})
    for method in methods:
        selected = [(a, b) for (a, b), p in pairs.items() if method in p["methods"]]
        cross = sum((a in val_indices) != (b in val_indices) for a, b in selected)
        policy = "Thông tin template/citation" if method == "task54_question_jaccard" else "Giữ cùng tập"
        lines.append(f"| {method} | {len(selected)} | {cross} | {policy} |")
    lines += ["", "## Benchmark và giới hạn", "",
              "Không sửa hoặc lọc benchmark. Shared source/quote với benchmark từ Task 5.4 là annotation, "
              "không loại các mẫu PASS khỏi split. Nếu đo năng lực trên luật chưa thấy hoặc câu hỏi benchmark độc lập, "
              "cần thiết kế đánh giá riêng; báo cáo này chỉ nghiệm thu chống leakage Train/Validation theo quy tắc nêu trên.", "",
              "| Annotation benchmark từ Task 5.4 | Train | Validation | Tổng |", "|---|---:|---:|---:|"]
    for key in ("same_source", "same_quote"):
        indices = {i for i, s in enumerate(samples) if proof[s["metadata"]["sample_id"]].get("benchmark_overlap", {}).get(key)}
        lines.append(f"| {key} | {len(indices-val_indices)} | {len(indices & val_indices)} | {len(indices)} |")
    lines += ["", "Giữ nguyên `legal_validity=not_independently_verified`, `current_law_eligible=false` nếu có. "
              "Chưa chứng nhận hiệu lực pháp luật, paraphrase similarity bằng embedding hoặc tính bảo toàn sau tokenizer/chat template "
              "của model đích (NOT_VERIFIED). Không fine-tuning, LoRA/QLoRA, tải model hoặc Task 5.6.", "",
              "## Bảo toàn và tái lập", "",
              "Kiểm SHA-256 trước/sau cho các đầu vào và mọi artifact/code Task 5.3/5.4 được liệt kê bên dưới; không ghi đè "
              "dataset gốc/clean, review/rejected, audit/CSV/report cũ, benchmark hoặc corpus. "
              "Kiểm đường dẫn resolve/symlink/hardlink trước ghi. Mỗi file được ghi nguyên tử; ba file không phải một giao dịch atomic liên file. "
              "Cùng input bytes, CSV/audit, cấu hình, seed và code cho cùng assignment và bytes; thứ tự dòng trong mỗi tập theo thứ tự đầu vào. "
              "Khác seed có thể chọn nhóm khác, nhưng không được phá ràng buộc leakage.", "",
              "Lệnh chạy:", "", "```sh", "python3 -B llm_finetuning_serving/data_processing/split_sft_dataset.py --seed 42 --as-of " + config["as_of"],
              "PYTHONDONTWRITEBYTECODE=1 python -m pytest tests/test_sft_split.py tests/test_sft_dataset.py tests/test_sft_quality_audit.py -q -p no:cacheprovider",
              "```", "", "Cấu hình:", "", "```json", json.dumps(config, ensure_ascii=False, sort_keys=True, indent=2), "```", "",
              "SHA-256 đầu ra:", "", "| File | SHA-256 |", "|---|---|"]
    lines += [f"| {name} | {value} |" for name, value in sorted(hashes.items())]
    lines += ["", "## Phụ lục: assignment của mọi nhóm", "",
              "Mỗi sample_id nằm đúng một nhóm; các sample_id, source_record_id và vector domain được ghi để truy vết. "
              "Nhóm nối xuyên source qua quote giống nhau được giữ nguyên, không nhân bản mẫu.", "",
              "| group_id | Tập | Mẫu | Domain | source_record_id | sample_id |", "|---|---|---:|---|---|---|"]
    for g in groups:
        split = "validation" if g["members"][0] in val_indices else "train"
        sources = sorted({samples[i]["metadata"]["source_record_id"] for i in g["members"]})
        ids = [samples[i]["metadata"]["sample_id"] for i in g["members"]]
        lines.append("| " + " | ".join([g["id"], split, str(len(ids)), json_text(g["domains"]), "; ".join(sources), "; ".join(ids)]).replace("\n", " ") + " |")
    return "\n".join(lines) + "\n"


def run_split(input_path=DEFAULT_INPUT, audit_path=DEFAULT_AUDIT, candidates_path=DEFAULT_CANDIDATES,
              audit_report=DEFAULT_AUDIT_REPORT, train_path=TRAIN, val_path=VAL, report_path=DEFAULT_REPORT,
              seed=42, val_fraction=0.12, threshold=THRESHOLD, expected_count=2452, as_of="2026-11-02"):
    from datetime import date
    date.fromisoformat(as_of)
    if not 0 < threshold <= 1:
        raise ValueError("jaccard_threshold_must_be_in_0_1")
    outputs = [Path(train_path), Path(val_path), Path(report_path)]
    initial = protected_paths([input_path, audit_path, candidates_path, audit_report, Path(__file__)], outputs)
    samples, raw_lines = read_clean(input_path, expected_count)
    proof, audit_counts = verify_pass_proof(samples, audit_path, audit_report, candidates_path, input_path)
    groups, pairs, group_info = build_groups(samples, candidates_path, set(proof), threshold)
    totals = Counter(s["metadata"]["domain"] for s in samples)
    val_indices, solver = choose_groups(groups, totals, val_fraction, seed)
    checks, info = leakage_checks(samples, groups, pairs, val_indices, proof)
    train_payload = b"".join(raw for i, raw in enumerate(raw_lines) if i not in val_indices)
    val_payload = b"".join(raw for i, raw in enumerate(raw_lines) if i in val_indices)
    exports = verify_written(train_payload, val_payload, samples, raw_lines, val_indices)
    config = {"split_version": VERSION, "as_of": as_of, "seed": seed, "val_fraction": val_fraction,
              "domain_field": "metadata.domain", "domains": list(DOMAINS), "jaccard_threshold": threshold,
              "shingle_size": 5, "expected_PASS_count": expected_count, "task54_audit_counts": audit_counts,
              "input_sha256": initial, "code_sha256": file_digest(Path(__file__)),
              "output_order": "original_input_order", "records_dropped_or_added": 0}
    hashes = {Path(train_path).name: hashlib.sha256(train_payload).hexdigest(), Path(val_path).name: hashlib.sha256(val_payload).hexdigest()}
    report_payload = report_text(samples, groups, pairs, val_indices, proof, config, group_info, solver, checks, info, exports, hashes).encode("utf-8")
    if any(file_digest(p) != h for p, h in initial.items()):
        raise ValueError("protected_input_changed_during_split")
    for path, payload in zip(outputs, (train_payload, val_payload, report_payload)):
        write_atomic(path, payload)
    if any(file_digest(p) != h for p, h in initial.items()):
        raise ValueError("protected_input_changed_during_export")
    for path, payload in zip(outputs, (train_payload, val_payload, report_payload)):
        if path.read_bytes() != payload:
            raise ValueError("output_readback_failed:" + str(path))
    verify_written(Path(train_path).read_bytes(), Path(val_path).read_bytes(), samples, raw_lines, val_indices)
    return {"input": len(samples), "train": len(samples)-len(val_indices), "validation": len(val_indices),
            "domains": {d: {"total": totals[d], "validation": sum(samples[i]["metadata"]["domain"] == d for i in val_indices)} for d in DOMAINS},
            "groups": len(groups), "leakage": checks, "targets_met_exactly": solver["targets_met_exactly"],
            "protected_inputs_unchanged": True, "report": str(Path(report_path).resolve())}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--audit", type=Path, default=DEFAULT_AUDIT)
    parser.add_argument("--candidates", type=Path, default=DEFAULT_CANDIDATES)
    parser.add_argument("--audit-report", type=Path, default=DEFAULT_AUDIT_REPORT)
    parser.add_argument("--train", type=Path, default=TRAIN)
    parser.add_argument("--val", type=Path, default=VAL)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--val-fraction", type=float, default=0.12)
    parser.add_argument("--jaccard-threshold", type=float, default=THRESHOLD)
    parser.add_argument("--expected-count", type=int, default=2452)
    parser.add_argument("--as-of", default="2026-11-02")
    args = parser.parse_args(argv)
    try:
        result = run_split(args.input, args.audit, args.candidates, args.audit_report, args.train, args.val,
                           args.report, args.seed, args.val_fraction, args.jaccard_threshold, args.expected_count, args.as_of)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, "Split failed: " + str(exc) + "\n")
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
