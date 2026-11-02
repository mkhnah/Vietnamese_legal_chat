"""Task 5.5: immutable PASS-only inputs, whole groups, stratification, leakage."""
import copy
import csv
import hashlib
import json
from pathlib import Path
import sys
from collections import Counter

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from llm_finetuning_serving.data_processing import split_sft_dataset as split


def fixture_sample(domain, number, per_domain=30):
    # Synthetic data; not presented as a provision of actual Vietnamese law.
    group = number // 2 if number < per_domain - 4 else number
    label = hashlib.sha256(f"{domain}:{number}".encode()).hexdigest()
    quote = "Nội dung kiểm thử " + " ".join(label[i:i + 4] for i in range(0, 64, 4)) + "."
    return {
        "instruction": f"Câu hỏi kiểm thử {domain} số {number} {label[:12]}?",
        "input": "Nguồn tổng hợp kiểm thử " + label,
        "output": "**Kết luận:** " + quote + "\n\n**Căn cứ pháp lý:** Văn bản giả lập " + label
                  + "\n\n**Lời khuyên thực tiễn:** Nội dung kiểm thử " + label,
        "metadata": {
            "sample_id": f"fixture_{domain}_{number:03d}", "domain": domain,
            "law_id": "FIXTURE_" + domain, "article_number": group + 1,
            "clause_number": number % 2 + 1, "point": None, "is_annex": False, "annex_title": None,
            "source_record_id": f"fixture::{domain}::{group}",
            "document_component_id": "FIXTURE_" + domain + "::body",
            "version_kind": "original", "source_hash": "d" * 64,
            "parent_context": f"Điều {group + 1}. Nội dung kiểm thử {domain}", "supporting_quote": quote,
            "current_law_eligible": False, "source_status": {"legal_validity": "not_independently_verified"},
            "extra_nested_metadata": {"keep": [None, True, "nguyên văn tiếng Việt"]},
        },
    }


def make_files(tmp_path, samples, candidates=()):
    tmp_path.mkdir(parents=True, exist_ok=True)
    source = tmp_path / "sft_dataset_clean.jsonl"
    # Retain extra whitespace to ensure the splitter doesn't reserialize JSON.
    source.write_text("".join(" " + json.dumps(s, ensure_ascii=False) + " \n" for s in samples), encoding="utf-8")
    proof = tmp_path / "sft_dataset_audit.jsonl"
    rows = [{"sample_id": s["metadata"]["sample_id"], "status": "PASS", "sample": s} for s in samples]
    for n, status in [(98, "REVIEW"), (99, "REJECT")]:
        sample = fixture_sample("labor", n)
        rows.append({"sample_id": sample["metadata"]["sample_id"], "status": status, "sample": sample})
    proof.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    candidate_path = tmp_path / "sft_dedup_candidates.csv"
    fields = ["sample_id_a", "sample_id_b", "decision", *split.SCORES]
    with candidate_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(candidates)
    report = tmp_path / "sft_data_quality_audit_report.md"
    report.write_text("# Fixture Task 5.4\n" + "\n".join(f"| {p.name} | {split.file_digest(p)} |" for p in [source, proof, candidate_path]), encoding="utf-8")
    # Must not be parsed or used as data; their bytes are only protected.
    (tmp_path / "sft_dataset_review.jsonl").write_text("DO NOT USE REVIEW RECORDS")
    (tmp_path / "sft_dataset_rejected.jsonl").write_text("DO NOT USE REJECTED RECORDS")
    return dict(input_path=source, audit_path=proof, candidates_path=candidate_path,
                audit_report=report, train_path=tmp_path / "out/sft_train.jsonl",
                val_path=tmp_path / "out/sft_val.jsonl", report_path=tmp_path / "out/sft_split_report.md",
                expected_count=len(samples))


@pytest.fixture
def samples():
    return [fixture_sample(d, n) for d in split.DOMAINS for n in range(30)]


@pytest.fixture
def files(tmp_path, samples):
    return make_files(tmp_path, samples)


def read(path):
    return [json.loads(s) for s in Path(path).read_text(encoding="utf-8").splitlines()]


def test_whole_dataset_split_counts_strata_and_no_source_leakage(files, samples):
    result = split.run_split(**files)
    train, val = read(files["train_path"]), read(files["val_path"])
    assert len(train) + len(val) == len(samples)
    assert len(val) == 11 and len(train) == 79
    assert abs(len(val) / len(samples) - .12) <= 1 / len(samples)
    assert result["targets_met_exactly"]
    assert all(value == 0 for value in result["leakage"].values())
    targets = {"education": 4, "housing": 4, "labor": 3}
    assert Counter(s["metadata"]["domain"] for s in val) == targets
    train_sources = {s["metadata"]["source_record_id"] for s in train}
    assert not train_sources & {s["metadata"]["source_record_id"] for s in val}
    assert not {s["metadata"]["sample_id"] for s in train} & {s["metadata"]["sample_id"] for s in val}


def test_original_schema_metadata_and_json_line_bytes_preserved(files, samples):
    split.run_split(**files)
    originals = files["input_path"].read_bytes().splitlines()
    original_map = {s["metadata"]["sample_id"]: s for s in samples}
    output = []
    for path in (files["train_path"], files["val_path"]):
        raw = path.read_bytes()
        assert raw.endswith(b"\n") and all(line.strip() for line in raw.splitlines())
        assert all(line in originals for line in raw.splitlines())
        for row in read(path):
            assert row == original_map[row["metadata"]["sample_id"]]
            assert set(row) == {"instruction", "input", "output", "metadata"}
            output.append(row)
    assert len(output) == len(samples)


def test_same_seed_identical_artifacts_and_different_seed_changes_partition(files):
    first = split.run_split(**files, seed=42)
    paths = [files[k] for k in ("train_path", "val_path", "report_path")]
    before = {p: p.read_bytes() for p in paths}
    assert split.run_split(**files, seed=42) == first
    assert {p: p.read_bytes() for p in paths} == before
    split.run_split(**files, seed=43)
    assert files["val_path"].read_bytes() != before[files["val_path"]]


def test_all_task54_inputs_unchanged(files):
    protected = {p: p.read_bytes() for p in files["input_path"].parent.iterdir() if p.is_file()}
    split.run_split(**files)
    assert all(p.read_bytes() == value for p, value in protected.items())


def test_exact_question_answer_duplicates_are_grouped_not_removed(tmp_path, samples):
    changed = copy.deepcopy(samples)
    changed[6]["instruction"] = changed[0]["instruction"]
    changed[6]["output"] = changed[0]["output"]
    # Input and metadata remain distinct, so checking a full-row hash isn't enough.
    files = make_files(tmp_path, changed)
    result = split.run_split(**files)
    assert result["input"] == len(changed)
    val_ids = {s["metadata"]["sample_id"] for s in read(files["val_path"])}
    assert (changed[0]["metadata"]["sample_id"] in val_ids) == (changed[6]["metadata"]["sample_id"] in val_ids)
    assert result["leakage"]["exact_question_answer_overlap"] == 0


def test_fresh_near_pair_and_transitive_source_groups_not_cut(tmp_path, samples):
    changed = copy.deepcopy(samples)
    quote = " ".join(f"từ_{i}" for i in range(80))
    changed[0]["metadata"]["supporting_quote"] = quote
    changed[6]["metadata"]["supporting_quote"] = quote + " thêm"
    files = make_files(tmp_path, changed)
    proof, _ = split.verify_pass_proof(changed, files["audit_path"], files["audit_report"], files["candidates_path"], files["input_path"])
    groups, pairs, info = split.build_groups(changed, files["candidates_path"], set(proof))
    g = next(g for g in groups if 0 in g["members"])
    assert {0, 1, 6, 7} <= set(g["members"])
    assert pairs[0, 6]["must_link"]
    assert info["fresh_similarity_pairs"]["quote_jaccard"] >= 1
    result = split.run_split(**files)
    assert result["leakage"]["must_link_near_pairs_crossing"] == 0


def test_csv_proven_pairs_grouped_even_below_fresh_jaccard(tmp_path, samples):
    a, b = samples[0]["metadata"]["sample_id"], samples[9]["metadata"]["sample_id"]
    candidates = [{"sample_id_a": a, "sample_id_b": b, "decision": "DUPLICATE_PROVEN_COURTESY_VARIANT"}]
    files = make_files(tmp_path, samples, candidates)
    split.run_split(**files)
    val_ids = {s["metadata"]["sample_id"] for s in read(files["val_path"])}
    assert (a in val_ids) == (b in val_ids)


def test_csv_template_only_similarity_does_not_merge_unrelated_sources(tmp_path, samples):
    a, b = samples[0]["metadata"]["sample_id"], samples[9]["metadata"]["sample_id"]
    files = make_files(tmp_path, samples, [{"sample_id_a": a, "sample_id_b": b,
                                           "decision": "KEEP_DISTINCT_CONTENT_TEMPLATE_SIMILARITY", "question_jaccard": .99}])
    groups, pairs, _ = split.build_groups(samples, files["candidates_path"], {s["metadata"]["sample_id"] for s in samples})
    assert not pairs[0, 9]["must_link"]
    assert not any({0, 9} <= set(g["members"]) for g in groups)


def test_alias_source_records_same_article_grouped_and_components_distinguished(tmp_path, samples):
    changed = copy.deepcopy(samples)
    for i in [6, 7]:
        changed[i]["metadata"]["article_number"] = changed[0]["metadata"]["article_number"]
    files = make_files(tmp_path, changed)
    groups, _, _ = split.build_groups(changed, files["candidates_path"], {s["metadata"]["sample_id"] for s in changed})
    assert any({0, 1, 6, 7} <= set(g["members"]) for g in groups)
    for i in [6, 7]:
        changed[i]["metadata"]["document_component_id"] += "::regulation"
        changed[i]["metadata"]["is_annex"] = True
        changed[i]["metadata"]["annex_title"] = "Quy chế kiểm thử"
    groups, _, _ = split.build_groups(changed, files["candidates_path"], {s["metadata"]["sample_id"] for s in changed})
    assert not any({0, 6} <= set(g["members"]) for g in groups)


def test_mixed_domain_group_stays_whole_and_strata_can_still_be_exact(tmp_path, samples):
    # One cross-domain quote cluster; distinct samples remain distinct.
    changed = copy.deepcopy(samples)
    for i in [0, 30, 60]:
        changed[i]["metadata"]["supporting_quote"] = "Nội dung căn cứ dùng chung trong kiểm thử."
    files = make_files(tmp_path, changed)
    result = split.run_split(**files)
    val_ids = {s["metadata"]["sample_id"] for s in read(files["val_path"])}
    assert len({changed[i]["metadata"]["sample_id"] in val_ids for i in [0, 1, 30, 31, 60, 61]}) == 1
    assert result["targets_met_exactly"]


def test_infeasible_quotas_prioritize_groups_and_report_deviation(tmp_path):
    # 3 indivisible domain groups: cannot make a 12% holdout with all domains.
    samples = [fixture_sample(d, 0) for d in split.DOMAINS]
    files = make_files(tmp_path, samples)
    result = split.run_split(**files)
    assert result["train"] + result["validation"] == 3
    assert all(x == 0 for x in result["leakage"].values())
    assert "Không thể có đủ domain" in files["report_path"].read_text()


def test_unreachable_integer_target_reports_fallback_without_cutting_groups(tmp_path):
    # Three 10-record groups, so a 4-record validation target is unreachable.
    samples = []
    for d in split.DOMAINS:
        for number in range(10):
            sample = fixture_sample(d, number)
            sample["metadata"].update(source_record_id="one_group::" + d, article_number=1,
                                      parent_context="Điều 1. Nhóm kiểm thử " + d)
            samples.append(sample)
    files = make_files(tmp_path, samples)
    result = split.run_split(**files)
    assert result["validation"] == 10 and result["train"] == 20
    assert not result["targets_met_exactly"]
    assert all(v == 0 for v in result["leakage"].values())
    assert "Không khớp đồng thời toàn bộ quota nguyên" in files["report_path"].read_text()


def test_group_solver_fallback_matches_brute_force_for_small_problem():
    groups, offset = [], 0
    for d, weights in [("education", [3, 7]), ("housing", [10]), ("labor", [4])]:
        for weight in weights:
            groups.append({"id": f"g{offset}", "members": list(range(offset, offset + weight)), "domains": {d: weight}})
            offset += weight
    totals = {"education": 10, "housing": 10, "labor": 4}
    selected, info = split.choose_groups(groups, totals)
    target, targets = split.target_counts(totals, .12)
    lcm = __import__("math").lcm(*totals.values())
    def objective(ns):
        counts = Counter()
        for g in groups:
            if g["members"][0] in ns:
                counts.update(g["domains"])
        return abs(len(ns) - target), sum((counts[d] - targets[d]) ** 2 * (lcm // totals[d]) for d in split.DOMAINS)
    options = []
    for mask in range(1, 2 ** len(groups) - 1):
        ns = {i for n, g in enumerate(groups) if mask & (1 << n) for i in g["members"]}
        options.append(objective(ns))
    assert objective(selected) == min(options)
    assert not info["targets_met_exactly"]


def test_single_connected_component_cannot_be_cut(tmp_path):
    samples = [fixture_sample(d, 0) for d in split.DOMAINS]
    for s in samples:
        s["metadata"]["supporting_quote"] = "Cùng một đoạn căn cứ kiểm thử đầy đủ."
    files = make_files(tmp_path, samples)
    with pytest.raises(ValueError, match="without_cutting_a_single_group"):
        split.run_split(**files)
    assert not files["train_path"].exists()


@pytest.mark.parametrize("status", ["REVIEW", "REJECT"])
def test_never_import_review_or_reject_records(files, status):
    audit_rows = read(files["audit_path"])
    excluded = next(row["sample"] for row in audit_rows if row["status"] == status)
    original = read(files["input_path"])
    files["input_path"].write_text("\n".join(map(split.json_text, original[:-1] + [excluded])) + "\n")
    with pytest.raises(ValueError, match="exact_task54_PASS_partition"):
        split.run_split(**files)


def test_clean_content_must_equal_audited_pass(files):
    samples = read(files["input_path"])
    samples[0]["output"] += " Đã sửa đáp án."
    files["input_path"].write_text("\n".join(map(split.json_text, samples)) + "\n")
    with pytest.raises(ValueError, match="differs_from_audited_PASS"):
        split.run_split(**files)


@pytest.mark.parametrize("name", ["input_path", "audit_path", "candidates_path", "audit_report"])
def test_no_output_can_overwrite_input(files, name):
    source = files[name]
    before = source.read_bytes()
    files["train_path"] = source
    with pytest.raises(ValueError, match="refusing_to_overwrite_input"):
        split.run_split(**files)
    assert source.read_bytes() == before


@pytest.mark.parametrize("link_kind", ["symlink", "hardlink"])
def test_alias_protection(files, link_kind):
    files["train_path"].parent.mkdir()
    if link_kind == "symlink":
        files["train_path"].symlink_to(files["input_path"])
    else:
        files["train_path"].hardlink_to(files["input_path"])
    with pytest.raises(ValueError, match="refusing_to_overwrite_input"):
        split.run_split(**files)


def test_task54_review_file_is_protected_even_for_custom_input_directory(files):
    files["report_path"] = files["input_path"].parent / "sft_dataset_review.jsonl"
    with pytest.raises(ValueError, match="refusing_to_overwrite_input"):
        split.run_split(**files)


def test_stale_candidate_csv_is_rejected_before_any_export(files):
    with files["candidates_path"].open("a") as stream:
        stream.write("\n")
    with pytest.raises(ValueError, match="task54_report_hash_mismatch"):
        split.run_split(**files)
    assert not files["train_path"].exists()


@pytest.mark.parametrize("problem", ["blank", "duplicate_id", "unknown_domain", "source_identity", "nonfinite_json"])
def test_invalid_input_rejected(files, problem):
    samples = read(files["input_path"])
    if problem == "blank":
        files["input_path"].write_bytes(files["input_path"].read_bytes() + b"\n")
    elif problem == "nonfinite_json":
        files["input_path"].write_bytes(files["input_path"].read_bytes() + b"NaN\n")
    else:
        if problem == "duplicate_id":
            samples[1]["metadata"]["sample_id"] = samples[0]["metadata"]["sample_id"]
        elif problem == "unknown_domain":
            samples[0]["metadata"]["domain"] = "lao_dong"
        elif problem == "source_identity":
            samples[1]["metadata"]["article_number"] += 1
        files["input_path"].write_text("\n".join(map(split.json_text, samples)) + "\n")
    with pytest.raises(ValueError):
        split.run_split(**files)
    assert not files["train_path"].exists()


def test_leakage_validator_rejects_a_manually_cut_source_group(samples):
    groups = [{"id": "g", "members": [0, 1], "domains": {"education": 2}}]
    proof = {s["metadata"]["sample_id"]: {"status": "PASS"} for s in samples}
    with pytest.raises(ValueError, match="leakage_check_failed"):
        split.leakage_checks(samples, groups, {}, {0}, proof)


def test_hamilton_targets_for_actual_dataset():
    total, counts = split.target_counts({"labor": 830, "education": 440, "housing": 1182}, .12)
    assert total == 294
    assert counts == {"labor": 99, "education": 53, "housing": 142}
