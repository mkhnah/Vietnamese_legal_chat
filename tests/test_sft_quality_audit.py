"""Task 5.4 regression gates, safe exports, and deterministic decisions."""
import copy
import csv
import hashlib
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from llm_finetuning_serving.data_processing import audit_sft_dataset as audit
from llm_finetuning_serving.data_processing import create_sft_dataset as generator


@pytest.fixture
def source():
    return {
        "record_id": "fixture::7", "law_id": "FIXTURE", "law_name": "Văn bản kiểm thử",
        "domain": "labor", "article_number": 7, "article_title": "Quyền và nghĩa vụ",
        "is_annex": False, "annex_title": None,
        "temporal_scope": "document_snapshot", "version_kind": "original",
        "full_content": "Điều 7. Quyền và nghĩa vụ\n1. Bên giao có nghĩa vụ lưu giữ tài liệu giao nhận.\n2. Bên nhận có quyền kiểm tra tài liệu giao nhận.",
        "clauses": [
            {"clause_number": 1, "content": "Bên giao có nghĩa vụ lưu giữ tài liệu giao nhận.", "points": []},
            {"clause_number": 2, "content": "Bên nhận có quyền kiểm tra tài liệu giao nhận.", "points": []},
        ],
    }


def make(source, unit=0):
    normalized = generator.normalize_record(source, strict=True)
    return generator.make_sample(normalized, list(generator.source_units(normalized))[unit])


def check(sample, source):
    return audit.evaluate(sample, {source["record_id"]: source})


def envelope(sample, source, line):
    return {"line": line, "sample_id": sample["metadata"]["sample_id"], "sample": sample, **check(sample, source)}


def test_all_parts_and_grounded_snapshot_pass_without_expert_claim(source):
    sample = make(source)
    result = check(sample, source)
    assert result["status"] == "PASS"
    assert result["checks"]["citation"] == "MATCHES_CORPUS"
    assert result["checks"]["current_law"] == "NOT_VERIFIED"
    assert sample["metadata"]["current_law_eligible"] is False


@pytest.mark.parametrize("heading", audit.HEADINGS)
def test_missing_each_part(source, heading):
    sample = make(source)
    sample["output"] = sample["output"].replace(heading, "")
    result = check(sample, source)
    assert result["status"] == "REJECT"
    assert "three_part_missing_or_repeated_heading" in result["reasons"]


@pytest.mark.parametrize("part", range(3))
def test_empty_each_section(source, part):
    sample = make(source)
    sections, _ = audit.three_sections(sample["output"])
    sections[part] = " \n ** "
    sample["output"] = "\n\n".join(h + " " + sections[i] for i, h in enumerate(audit.HEADINGS))
    result = check(sample, source)
    assert result["status"] == "REJECT"
    assert f"three_part_empty_section:{part + 1}" in result["reasons"]


def test_only_advice_label_is_empty(source):
    sample = make(source)
    sample["output"] = sample["output"].split(audit.HEADINGS[2])[0] + audit.HEADINGS[2] + " Đề xuất:"
    assert "three_part_empty_section:3" in check(sample, source)["reasons"]


def test_order_prefix_and_repeated_content(source):
    sample = make(source)
    sample["output"] = audit.HEADINGS[1] + " A\n" + audit.HEADINGS[0] + " B\n" + audit.HEADINGS[2] + " C"
    assert "three_part_wrong_order" in check(sample, source)["reasons"]
    sample["output"] = "intro\n" + "\n".join(h + " Cùng nội dung." for h in audit.HEADINGS)
    result = check(sample, source)
    assert "three_part_outside_prefix" in result["reasons"]
    assert "three_part_repeated_content" in result["reasons"]


@pytest.mark.parametrize("field", ["law_id", "law_name", "source_record_id", "supporting_quote"])
def test_missing_legal_evidence(source, field):
    sample = make(source)
    sample["metadata"].pop(field)
    result = check(sample, source)
    assert result["status"] == "REJECT"
    assert "citation_missing_field:" + field in result["reasons"]


@pytest.mark.parametrize("field,value", [("law_id", "WRONG"), ("law_name", "Tên khác"),
                                         ("article_number", 99), ("clause_number", 99),
                                         ("supporting_quote", "Nội dung không có trong nguồn.")])
def test_mismatched_source(source, field, value):
    sample = make(source)
    sample["metadata"][field] = value
    result = check(sample, source)
    assert result["status"] == "REJECT"
    assert result["checks"]["citation"] == "MISMATCH"


def test_answer_citation_wrong_clause_is_rejected(source):
    sample = make(source)
    sample["output"] = sample["output"].replace("khoản 1 (đối chiếu", "khoản 9 (đối chiếu")
    assert check(sample, source)["status"] == "REJECT"


def test_unresolvable_source(source):
    sample = make(source)
    sample["metadata"]["source_record_id"] = "missing"
    assert check(sample, source)["checks"]["citation"] == "UNRESOLVABLE"


@pytest.mark.parametrize("ending", ["tại", "Chính phủ,", "như sau:"])
def test_truncated_source_quote_rejected_even_with_complete_footer(source, ending):
    source["clauses"][0]["content"] = "Bên giao có nghĩa vụ lưu giữ tài liệu " + ending
    source["full_content"] = "Điều 7. Quyền và nghĩa vụ\n1. " + source["clauses"][0]["content"] + "\n2. " + source["clauses"][1]["content"]
    result = check(make(source), source)
    assert result["status"] == "REJECT"
    assert any(x.startswith("truncated_quote:") for x in result["reasons"])


def test_semicolon_ellipsis_and_complete_sentence_without_period_are_not_truncated():
    for text in ["Lưu giữ tài liệu giao nhận;", "Các loại tài liệu, chứng từ,...", "Theo quy định của Bộ luật này"]:
        assert audit.incomplete_tail(text) is None


def test_missing_parent_context_is_review_not_silently_repaired(source):
    lead = "Bên giao có nghĩa vụ thực hiện công việc sau đây:"
    text = "Trường hợp có điều kiện đặc biệt, bên giao thực hiện các bước như sau:"
    child = "Bên giao phải lưu giữ tài liệu giao nhận đầy đủ " + "nội dung liên quan " * 45 + "."
    content = lead + "\na) " + text + "\na1) " + child
    source["full_content"] = "Điều 7. Quyền và nghĩa vụ\n1. " + content
    source["clauses"] = [{"clause_number": 1, "content": content, "points": [
        {"point_number": "a", "content": text}, {"point_number": "a1", "content": child}]}]
    sample = make(source, 1)
    before = copy.deepcopy(sample)
    result = check(sample, source)
    assert result["status"] == "REVIEW"
    assert "missing_parent_point_context" in result["reasons"]
    assert sample == before


def test_incomplete_article_input_holds_other_good_clause(source):
    source["clauses"][1]["content"] = "Bên nhận thực hiện các công việc tại"
    source["full_content"] = "Điều 7. Quyền và nghĩa vụ\n1. " + source["clauses"][0]["content"] + "\n2. " + source["clauses"][1]["content"]
    result = check(make(source), source)
    assert result["status"] == "REVIEW"
    assert "incomplete_source_article_in_input" in result["reasons"]


def test_exact_duplicate_chooses_better_metadata_and_direct_survivor(source):
    first = make(source)
    second = copy.deepcopy(first)
    second["metadata"]["extra_provenance"] = "more complete"
    third = copy.deepcopy(first)
    rows = [envelope(s, source, i) for i, s in enumerate([first, second, third], 1)]
    candidates, _ = audit.deduplicate(rows)
    assert len(candidates) == 3
    assert [r["status"] for r in rows] == ["REJECT", "PASS", "REJECT"]
    assert rows[0]["duplicate_of"]["line"] == rows[2]["duplicate_of"]["line"] == 2


def test_near_duplicate_prefix_proven_same_objective(source):
    first = make(source)
    second = copy.deepcopy(first)
    second["instruction"] = "Vui lòng " + first["instruction"]
    rows = [envelope(first, source, 1), envelope(second, source, 2)]
    assert rows[1]["status"] == "PASS"
    candidates, _ = audit.deduplicate(rows, threshold=0.7)
    assert len(candidates) == 1
    assert candidates[0]["decision"] == "DUPLICATE_PROVEN_COURTESY_VARIANT"
    assert rows[1]["status"] == "REJECT"


def test_same_article_different_contents_retained(source):
    rows = [envelope(make(source, n), source, n + 1) for n in [0, 1]]
    candidates, _ = audit.deduplicate(rows, threshold=0.1)
    assert candidates
    assert all(c["decision"] == "KEEP_DISTINCT_CONTENT_TEMPLATE_SIMILARITY" for c in candidates)
    assert [a["status"] for a in rows] == ["PASS", "PASS"]


def test_quote_identical_but_different_parent_actor_retained(source):
    other = copy.deepcopy(source)
    other["record_id"] = "fixture::8"
    other["article_number"] = 8
    other["article_title"] = "Trách nhiệm của bên nhận"
    other["full_content"] = other["full_content"].replace("Điều 7. Quyền và nghĩa vụ", "Điều 8. Trách nhiệm của bên nhận")
    rows = [envelope(make(source), source, 1), envelope(make(other), other, 2)]
    candidates, _ = audit.deduplicate(rows)
    assert candidates
    assert all(a["status"] == "PASS" for a in rows)
    assert not any(a["decision"].startswith("DUPLICATE") for a in candidates)


def test_jaccard_inverted_index_equals_brute_force():
    texts = ["một hai ba bốn năm sáu bảy", "một hai ba bốn năm sáu tám", "khác hoàn toàn", "một hai ba bốn năm sáu bảy"]
    actual = {(a, b): v for a, b, v in audit.jaccard_pairs(texts, .2)}
    expected = {}
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            a, b = audit.shingles(texts[i]), audit.shingles(texts[j])
            score = len(a & b) / len(a | b)
            if score >= .2:
                expected[i, j] = score
    assert actual == expected


def test_close_core_is_review_even_when_article_numbers_differ(source):
    first_source = copy.deepcopy(source)
    content = "Bên giao có nghĩa vụ lưu giữ tài liệu " + " ".join(f"nội_dung_{i}" for i in range(70)) + " an toàn."
    first_source["clauses"][0]["content"] = content
    first_source["full_content"] = "Điều 7. Quyền và nghĩa vụ\n1. " + content + "\n2. " + source["clauses"][1]["content"]
    second_source = copy.deepcopy(first_source)
    second_source["record_id"] = "fixture::8"
    second_source["article_number"] = 8
    second_source["clauses"][0]["content"] = content.replace("an toàn", "đầy đủ")
    second_source["full_content"] = second_source["full_content"].replace("Điều 7.", "Điều 8.").replace("an toàn", "đầy đủ")
    rows = [envelope(make(first_source), first_source, 1), envelope(make(second_source), second_source, 2)]
    candidates, _ = audit.deduplicate(rows)
    assert candidates[0]["decision"] == "REVIEW_SIMILARITY"
    assert all(a["status"] == "REVIEW" for a in rows)
    assert not any("duplicate_of" in a for a in rows)


@pytest.mark.parametrize("metadata", [None, [], {"sample_id": []}, {"supporting_quote": 4}])
def test_bad_metadata_shapes_rejected_without_crashing_exports(audit_files, metadata):
    sample = json.loads(audit_files["dataset"].read_text())
    sample["metadata"] = metadata
    audit_files["dataset"].write_text(audit.json_text(sample) + "\n")
    result = audit.run_audit(**audit_files)
    assert result["REJECT"] == 1 and result["PASS"] == 0


def test_embedding_tokenizer_only_is_skipped_without_network(tmp_path):
    (tmp_path / "config.json").write_text("{}")
    pairs, info = audit.embedding_pairs([], tmp_path)
    assert pairs == []
    assert info["status"] == "NOT_VERIFIED"
    assert "weights" in info["reason"]


@pytest.fixture
def audit_files(tmp_path, source):
    dataset, source_file, metadata, benchmark, preaudit = [tmp_path / n for n in ["input.jsonl", "source.jsonl", "metadata.json", "benchmark.json", "preaudit.md"]]
    dataset.write_text(audit.json_text(make(source)) + "\n", encoding="utf-8")
    source_file.write_text(audit.json_text(source) + "\n", encoding="utf-8")
    metadata.write_text('[{"document_number":"FIXTURE","id":null}]')
    # Sharing this source and exact quote must not affect status.
    benchmark.write_text(json.dumps([{"id": "FIX_B1", "ground_truth_articles": [{
        "source_record_id": source["record_id"], "clause": 1, "point": None,
        "supporting_quote": source["clauses"][0]["content"]}]}], ensure_ascii=False))
    preaudit.write_text("# Fixture PRE-AUDIT\nNo expert certification.\n")
    return dict(dataset=dataset, source=source_file, metadata=metadata, benchmark=benchmark,
                preaudit=preaudit, output_dir=tmp_path / "out", report=tmp_path / "report.md")


def test_exports_partitions_reproducible_and_inputs_unchanged(audit_files):
    before = {k: Path(v).read_bytes() for k, v in audit_files.items() if k not in ("output_dir", "report")}
    first = audit.run_audit(**audit_files)
    assert first["PASS"] == 1 and first["REJECT"] == first["REVIEW"] == 0
    paths = [audit_files["output_dir"] / n for n in audit.OUTPUT_NAMES] + [audit_files["report"]]
    output_before = {p: p.read_bytes() for p in paths}
    assert audit.run_audit(**audit_files) == first
    assert all(p.read_bytes() == content for p, content in output_before.items())
    assert all(Path(audit_files[k]).read_bytes() == content for k, content in before.items())
    envelope_row = json.loads((audit_files["output_dir"] / "sft_dataset_audit.jsonl").read_text())
    assert envelope_row["benchmark_overlap"]["same_quote"] == ["FIX_B1"]
    clean = json.loads((audit_files["output_dir"] / "sft_dataset_clean.jsonl").read_text())
    assert clean == json.loads(audit_files["dataset"].read_text())
    assert envelope_row["sample"] == clean
    assert len(list(csv.DictReader((audit_files["output_dir"] / "sft_dedup_candidates.csv").open()))) == 0


@pytest.mark.parametrize("target", ["dataset", "source", "metadata", "benchmark", "preaudit"])
def test_report_cannot_overwrite_any_input(audit_files, target):
    protected = audit_files[target]
    before = protected.read_bytes()
    audit_files["report"] = protected
    with pytest.raises(ValueError, match="refusing_to_overwrite_input"):
        audit.run_audit(**audit_files)
    assert protected.read_bytes() == before


@pytest.mark.parametrize("link_type", ["symlink", "hardlink"])
def test_output_alias_cannot_overwrite_input(audit_files, link_type):
    out = audit_files["output_dir"]
    out.mkdir()
    target = out / "sft_dataset_clean.jsonl"
    if link_type == "symlink":
        target.symlink_to(audit_files["dataset"])
    else:
        target.hardlink_to(audit_files["dataset"])
    with pytest.raises(ValueError, match="refusing_to_overwrite_input"):
        audit.run_audit(**audit_files)


def test_malformed_json_is_logged_not_silently_lost(audit_files):
    with audit_files["dataset"].open("a") as f:
        f.write('{broken\n{"metadata":{},"metadata":{}}\nNaN\n')
    result = audit.run_audit(**audit_files)
    assert result["input"] == 4
    assert result["PASS"] == 1
    assert result["REJECT"] == 3
    rejected = list(map(json.loads, (audit_files["output_dir"] / "sft_dataset_rejected.jsonl").open()))
    assert all("raw_line" in a for a in rejected)


def test_conflicting_sample_id_does_not_enter_clean(audit_files, source):
    first, second = make(source, 0), make(source, 1)
    second["metadata"]["sample_id"] = first["metadata"]["sample_id"]
    audit_files["dataset"].write_text("\n".join(map(audit.json_text, [first, second])) + "\n")
    result = audit.run_audit(**audit_files)
    assert result["PASS"] == 0
    assert result["REJECT"] == 2


def test_inherited_review_requires_hash_match_and_not_blanket_status(audit_files, source):
    sid = make(source)["metadata"]["sample_id"]
    files = [audit_files[k] for k in ["dataset", "source", "metadata", "benchmark"]]
    flags = "\n".join(audit.file_digest(p) for p in files)
    audit_files["preaudit"].write_text(flags + f"\n| 1 | {sid} | REVIEW | QSIM | — |\n")
    assert audit.run_audit(**audit_files)["PASS"] == 1
    audit_files["preaudit"].write_text(flags + f"\n| 1 | {sid} | REVIEW | TYPE | — |\n")
    assert audit.run_audit(**audit_files)["REVIEW"] == 1
    audit_files["preaudit"].write_text(f"\n| 1 | {sid} | REVIEW | TYPE | — |\n")
    assert audit.run_audit(**audit_files)["PASS"] == 1


def test_actual_preaudit_three_truncations_and_six_parent_cases():
    dataset = audit.DEFAULT_DATASET
    source_file = audit.DEFAULT_SOURCE
    if not dataset.exists() or not source_file.exists():
        pytest.skip("local heavy corpus is not checked into every checkout")
    samples = [json.loads(s) for s in dataset.read_text().splitlines()]
    records = {r["record_id"]: r for r in map(json.loads, source_file.read_text().splitlines())}
    for line in [678, 951, 2179]:
        result = audit.evaluate(samples[line - 1], records)
        assert result["status"] == "REJECT"
        assert any(r.startswith("truncated_quote:") for r in result["reasons"])
    for line in [91, 792, 1706, 2058, 2094, 2147]:
        result = audit.evaluate(samples[line - 1], records)
        assert result["status"] == "REVIEW"
        assert "missing_parent_point_context" in result["reasons"]
