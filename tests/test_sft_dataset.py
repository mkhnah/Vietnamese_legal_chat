"""Source-grounding, failure handling, reproducibility and CLI tests for Task 5.3."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unicodedata

import pytest


def test_task72_audit_reproducible_nonmutating_with_split_overlap(tmp_path):
    from llm_finetuning_serving.finetune.dataset_audit import audit, dump, sha
    train, val = tmp_path/"train.jsonl", tmp_path/"val.jsonl"
    content = json.dumps({"prompt": "Câu hỏi kiểm thử", "completion": "Câu trả lời kiểm thử"}, ensure_ascii=False)+"\n"
    train.write_text(content); val.write_text(content)
    before = [sha(train), sha(val)]
    a = audit(train, val, source=None, benchmark=None)
    b = audit(train, val, source=None, benchmark=None)
    assert dump(a[:3]) == dump(b[:3])
    assert a[0]["cross_split_pair_counts"]["exact_conversation"] == 1
    assert a[0]["grounding_counts"] == {"REVIEW": 2}
    assert before == [sha(train), sha(val)]


def test_task72_mixed_schema_is_not_silently_merged(tmp_path):
    from llm_finetuning_serving.finetune.dataset_audit import audit
    train, val = tmp_path/"train.jsonl", tmp_path/"val.jsonl"
    train.write_text(json.dumps({"prompt": "Hỏi", "completion": "Đáp"})+"\n")
    val.write_text(json.dumps({"instruction": "Hỏi", "input": "", "output": "Đáp"})+"\n")
    summary = audit(train, val, source=None, benchmark=None)[0]
    assert summary["structural_errors"] == [{"error": "mixed_schemas_require_explicit_separate_normalization"}]


def test_task72_reuses_citation_source_check_not_just_schema(tmp_path, record):
    from llm_finetuning_serving.finetune.dataset_audit import audit
    sample, sources = sample_for(record)
    sample["output"] = sample["output"].replace("Điều 7", "Điều 999")
    source, train, val = [tmp_path/n for n in ("source.jsonl", "train.jsonl", "val.jsonl")]
    source.write_text(json.dumps(next(iter(sources.values())), ensure_ascii=False)+"\n")
    for p in (train, val):
        p.write_text(json.dumps(sample, ensure_ascii=False)+"\n")
    summary, records, *_ = audit(train, val, source=source, benchmark=None)
    assert not summary["structural_errors"]
    assert summary["grounding_counts"] == {"REJECT": 2}
    assert "citation_answer_reference_mismatch" in records[0]["grounding"]["reasons"]

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from llm_finetuning_serving.data_processing import create_sft_dataset as sft


@pytest.fixture
def record():
    # Synthetic fixture, deliberately not presented as a real law in the corpus.
    return {
        "record_id": "fixture::art7", "law_id": "FIXTURE", "law_name": "Văn bản kiểm thử",
        "domain": "labor", "article_number": 7, "article_title": "Quyền và nghĩa vụ",
        "is_annex": False, "annex_title": None,
        "full_content": "Điều 7. Quyền và nghĩa vụ\n1. Bên giao có nghĩa vụ lưu giữ tài liệu giao nhận.\n2. Bên nhận có quyền kiểm tra tài liệu giao nhận.",
        "clauses": [
            {"clause_number": 1, "content": "Bên giao có nghĩa vụ lưu giữ tài liệu giao nhận.", "points": []},
            {"clause_number": 2, "content": "Bên nhận có quyền kiểm tra tài liệu giao nhận.", "points": []},
        ],
    }


def write_source(tmp_path, rows):
    path = tmp_path / "source.jsonl"
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return path


def run(tmp_path, rows, **kwargs):
    source = write_source(tmp_path, rows)
    return sft.run_pipeline(source, tmp_path / "out/sft.jsonl", report_path=tmp_path / "report/run.md",
                            metadata_path=None, strict=True, **kwargs)


def sample_for(record):
    r = sft.normalize_record(record, strict=True)
    return sft.make_sample(r, next(sft.source_units(r))), {r["record_id"]: r}


def test_valid_jsonl_and_output_paths(tmp_path, record):
    stats = run(tmp_path, [record])
    path = tmp_path / "out/sft.jsonl"
    samples = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert stats["source"]["valid_records"] == 1
    assert len(samples) == stats["validation"]["total"] == 2
    assert (tmp_path / "report/run.md").is_file()
    assert all(set(s) == {"instruction", "input", "output", "metadata"} for s in samples)
    for sample in samples:
        assert all(h in sample["output"] for h in sft.HEADINGS)
        assert sample["metadata"]["source_status"]["legal_validity"] == "not_independently_verified"


def test_invalid_line_does_not_discard_valid_records(tmp_path, record):
    path = write_source(tmp_path, [record])
    with path.open("a", encoding="utf-8") as stream:
        stream.write('{broken\n\n[]\n')
    records, stats = sft.load_sources(path, strict=True)
    assert len(records) == 1
    assert stats["lines_read"] == 4
    assert stats["rejected"] == {"invalid_json": 1, "blank_line": 1, "not_object": 1}


@pytest.mark.parametrize("field,value,reason", [
    ("full_content", "", "missing_content"),
    ("full_content", None, "missing_content"),
    ("law_id", "", "missing_legal_metadata"),
    ("law_name", None, "missing_legal_metadata"),
    ("article_number", None, "invalid_article_number"),
    ("article_number", True, "invalid_article_number"),
    ("clauses", {}, "invalid_clauses"),
    ("domain", [], "invalid_optional_field_type"),
    ("is_annex", "true", "invalid_annex_type"),
])
def test_invalid_source(tmp_path, record, field, value, reason):
    record[field] = value
    records, stats = sft.load_sources(write_source(tmp_path, [record]), strict=True)
    assert not records
    assert stats["rejected"] == {reason: 1}


def test_insufficient_content(tmp_path, record):
    record.update(full_content="Điều 7. Quyền và nghĩa vụ\nNgắn.", clauses=[])
    _, stats = sft.load_sources(write_source(tmp_path, [record]))
    assert stats["rejected"] == {"insufficient_content": 1}


def test_clause_and_point_integrity(record):
    content = "Bên giao có nghĩa vụ:\na) Lưu giữ tài liệu giao nhận đầy đủ;\nb) Bảo quản chứng từ liên quan cẩn thận."
    record.update(full_content="Điều 7. Quyền và nghĩa vụ\n1. " + content,
                  clauses=[{"clause_number": 1, "content": content, "points": [
                      {"point_number": "a", "content": "Lưu giữ tài liệu giao nhận đầy đủ;"},
                      {"point_number": "b", "content": "Bảo quản chứng từ liên quan cẩn thận."},
                  ]}])
    sample, sources = sample_for(record)
    assert sample["metadata"]["clause_number"] == 1
    assert sample["metadata"]["point"] is None  # Entire short clause includes both points.
    assert not sft.validate_sample(sample, sources, strict=True)
    record["clauses"][0]["points"][0]["point_number"] = "c"
    with pytest.raises(sft.SourceError, match="point_content_mismatch"):
        sft.normalize_record(record)


def test_long_clause_points_preserve_parent_context(record):
    lead = "Bên giao có nghĩa vụ thực hiện các công việc sau đây:"
    points = [{"point_number": p, "content": f"Lưu giữ tài liệu {p} đầy đủ và bảo quản cẩn thận " + "nội dung liên quan " * 15 + "."} for p in "abc"]
    content = lead + "\n" + "\n".join(f"{p['point_number']}) {p['content']}" for p in points)
    record.update(full_content="Điều 7. Quyền và nghĩa vụ\n1. " + content,
                  clauses=[{"clause_number": 1, "content": content, "points": points}])
    r = sft.normalize_record(record)
    units = list(sft.source_units(r))
    assert [u.point for u in units] == ["a", "b", "c"]
    for u in units:
        sample = sft.make_sample(r, u)
        assert lead in sample["output"]
        assert content in sample["input"]
        assert f"điểm {u.point}" in sample["output"]
        assert not sft.validate_sample(sample, {r["record_id"]: r}, strict=True)


def test_no_clauses_does_not_invent_clause(record):
    record.update(full_content="Điều 7. Quyền và nghĩa vụ\nCác bên thỏa thuận việc giao nhận tài liệu liên quan.", clauses=[])
    sample, sources = sample_for(record)
    assert sample["metadata"]["clause_number"] is None
    assert sample["metadata"]["point"] is None
    assert "khoản" not in sample["output"]
    assert not sft.validate_sample(sample, sources, strict=True)


@pytest.mark.parametrize("change", ["article", "clause", "quote", "id", "validity", "law_name", "source_hash"])
def test_citation_and_provenance_tampering_rejected(record, change):
    sample, sources = sample_for(record)
    field, value = {
        "article": ("article_number", 999), "clause": ("clause_number", 999),
        "quote": ("supporting_quote", "Nội dung không có trong nguồn"),
        "id": ("sample_id", "fake"), "validity": ("source_status", {"legal_validity": "verified"}),
        "law_name": ("law_name", "Luật tự đặt"), "source_hash": ("source_content_sha256", "fake"),
    }[change]
    sample["metadata"][field] = value
    assert sft.validate_sample(sample, sources, strict=True)


@pytest.mark.parametrize("extra", [" Phạt 50 triệu đồng.", " Phải khiếu nại trong 30 ngày.", " Không áp dụng cho người thuê nhà."])
def test_unsupported_normative_prose_rejected(record, extra):
    sample, sources = sample_for(record)
    sample["output"] += extra
    assert "unsupported_or_modified_answer" in sft.validate_sample(sample, sources)


@pytest.mark.parametrize("heading", sft.HEADINGS)
def test_missing_sections(record, heading):
    sample, sources = sample_for(record)
    sample["output"] = sample["output"].replace(heading, "")
    assert "missing_or_unordered_sections" in sft.validate_sample(sample, sources)


@pytest.mark.parametrize("value", ["TODO", "None", "null", "{{answer}}"])
def test_placeholders_rejected(record, value):
    sample, sources = sample_for(record)
    sample["output"] += value
    assert "placeholder" in sft.validate_sample(sample, sources)


@pytest.mark.parametrize("field,value", [("instruction", []), ("input", None), ("output", ""), ("instruction", " ")])
def test_sample_types_and_empty_fields(record, field, value):
    sample, sources = sample_for(record)
    sample[field] = value
    assert sft.validate_sample(sample, sources)


def test_exact_and_near_duplicate_evidence(record):
    sample, _ = sample_for(record)
    dedup = sft.Deduplicator()
    assert dedup.check(sample) is None
    other = copy.deepcopy(sample)
    other["instruction"] = "Một cách hỏi khác có cùng căn cứ"
    other["metadata"]["sample_id"] = "another"
    assert dedup.check(other) == "duplicate_exact"
    a = copy.deepcopy(sample)
    a["metadata"].update(sample_id="long", parent_context="", supporting_quote=" ".join(f"từ{i}" for i in range(100)))
    b = copy.deepcopy(a)
    b["metadata"].update(sample_id="long2", supporting_quote=a["metadata"]["supporting_quote"] + " thêm")
    assert dedup.check(a) is None
    assert dedup.check(b) == "duplicate_near"


def test_duplicate_source_records(tmp_path, record):
    _, stats = sft.load_sources(write_source(tmp_path, [record, record]))
    assert stats["valid_records"] == 1
    assert stats["rejected"] == {"duplicate_record": 1}


def test_shortfall_is_reported_without_padding(tmp_path, record):
    stats = run(tmp_path, [record], target_count=2500)
    assert stats["eligible"] == stats["validation"]["total"] == 2
    assert "2498" in (tmp_path / "report/run.md").read_text()


def test_same_seed_consistent_bytes_ids_and_report(tmp_path, record):
    first = run(tmp_path, [record], seed=17)
    path = tmp_path / "out/sft.jsonl"
    report = tmp_path / "report/run.md"
    before, report_before = path.read_bytes(), report.read_bytes()
    second = run(tmp_path, [record], seed=17)
    assert path.read_bytes() == before
    assert report.read_bytes() == report_before
    assert first == second


def test_input_order_does_not_change_output(tmp_path, record):
    other = copy.deepcopy(record)
    other.update(record_id="fixture::other", law_id="OTHER")
    run(tmp_path, [record, other], seed=7)
    before = (tmp_path / "out/sft.jsonl").read_bytes()
    run(tmp_path, [other, record], seed=7)
    assert (tmp_path / "out/sft.jsonl").read_bytes() == before


def test_unicode_and_generated_source_id(tmp_path, record):
    record.pop("record_id")
    decomposed = json.loads(unicodedata.normalize("NFD", json.dumps(record, ensure_ascii=False)))
    a, _ = sft.load_sources(write_source(tmp_path, [decomposed]), strict=True)
    b, _ = sft.load_sources(write_source(tmp_path, [record]), strict=True)
    assert a == b
    assert a[0]["record_id"].startswith("synthetic:")
    assert a[0]["record_id_origin"] == "pipeline_generated"


def test_missing_optional_metadata_stays_missing(record):
    record.pop("domain")
    sample, _ = sample_for(record)
    assert sample["metadata"]["domain"] is None
    assert sample["metadata"]["issue_date"] is None
    assert sample["metadata"]["catalog_id"] is None
    assert "None" not in sample["output"]


def test_catalog_join_uses_number_preserves_source_name(record):
    r = sft.normalize_record(record)
    catalog = {"FIXTURE": {"id": "INTERNAL", "title": "Tên khác trong danh mục", "status": "Hết hiệu lực", "issue_date": "2000-01-01"}}
    sample = sft.make_sample(r, next(sft.source_units(r)), catalog)
    assert sample["metadata"]["catalog_id"] == "INTERNAL"
    assert sample["metadata"]["law_name"] == record["law_name"]
    assert sample["metadata"]["catalog_declared_status"] == "Hết hiệu lực"
    assert sample["metadata"]["source_status"]["legal_validity"] == "not_independently_verified"


def test_missing_input_does_not_touch_existing_output(tmp_path):
    out = tmp_path / "old.jsonl"
    out.write_text("existing")
    with pytest.raises(FileNotFoundError):
        sft.run_pipeline(tmp_path / "missing", out, report_path=tmp_path / "r.md", metadata_path=None)
    assert out.read_text() == "existing"
    assert not (tmp_path / "r.md").exists()


def test_dry_run_preserves_dataset(tmp_path, record):
    run(tmp_path, [record])
    path = tmp_path / "out/sft.jsonl"
    original = path.read_bytes()
    stats = run(tmp_path, [record], dry_run=True, target_count=1)
    assert path.read_bytes() == original
    assert stats["validation"]["total"] == 1
    assert stats["config"]["dry_run"] is True


def test_readback_validator_detects_corruption_and_duplicate(tmp_path, record):
    sample, sources = sample_for(record)
    path = tmp_path / "out.jsonl"
    path.write_text(json.dumps(sample) + "\n" + json.dumps(sample) + "\n{oops\n")
    result = sft.validate_dataset(path, sources, strict=True)
    assert result["total"] == 3 and result["valid"] == 1
    assert result["errors"][0]["errors"] == ["duplicate_exact"]
    assert result["errors"][1]["errors"] == ["invalid_json"]


def test_alias_paths_cannot_overwrite_source(tmp_path, record):
    source = write_source(tmp_path, [record])
    with pytest.raises(ValueError, match="ghi đè"):
        sft.run_pipeline(source, source, report_path=tmp_path / "r.md", metadata_path=None)
    with pytest.raises(ValueError, match="ghi đè"):
        sft.run_pipeline(source, tmp_path / "r.md", report_path=tmp_path / "r.md", metadata_path=None)


def test_empty_corpus_is_honest(tmp_path):
    stats = run(tmp_path, [])
    assert stats["validation"]["total"] == 0
    assert "0/0 — không áp dụng" in (tmp_path / "report/run.md").read_text()


def test_cli_runs_from_other_cwd_and_missing_path(tmp_path, record):
    source = write_source(tmp_path, [record])
    command = [sys.executable, str(Path(sft.__file__)), "--input", str(source),
               "--output", str(tmp_path / "cli.jsonl"), "--report", str(tmp_path / "cli.md"), "--strict"]
    result = subprocess.run(command, cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["selected"] == 2
    validator = ROOT / "llm_finetuning_serving/data_processing/validate_sft_dataset.py"
    result = subprocess.run([sys.executable, str(validator), "--input", str(source),
                             "--dataset", str(tmp_path / "cli.jsonl"), "--strict"],
                            cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["success"]
    command[command.index("--input") + 1] = str(tmp_path / "missing")
    result = subprocess.run(command, cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 2
    assert "Lỗi:" in result.stderr


def test_amendment_and_unidentified_annex_excluded(record):
    record["article_title"] = "Sửa đổi, bổ sung một số điều"
    with pytest.raises(sft.SourceError, match="amendment_requires_review"):
        sft.normalize_record(record)
    record.update(article_title="Quyền và nghĩa vụ", is_annex=True)
    with pytest.raises(sft.SourceError, match="missing_annex_identity"):
        sft.normalize_record(record)


def test_invalid_target(tmp_path, record):
    with pytest.raises(ValueError, match="target-count"):
        run(tmp_path, [record], target_count=0)


def test_strict_title_check(record):
    record["article_title"] = "Tiêu đề không khớp"
    with pytest.raises(sft.SourceError, match="article_title_mismatch"):
        sft.normalize_record(record, strict=True)


def test_single_line_upstream_body_is_not_guessed(record):
    record.update(full_content="Điều 7. Quyền và nghĩa vụ Các bên cần giao nhận tài liệu đầy đủ.", clauses=[])
    with pytest.raises(sft.SourceError, match="no_separate_article_body"):
        sft.normalize_record(record)


def test_prohibition_heading_is_preserved(record):
    record.update(article_title="Các hành vi bị nghiêm cấm",
                  full_content="Điều 7. Các hành vi bị nghiêm cấm\n1. Giữ bản chính tài liệu của bên giao nhận.",
                  clauses=[{"clause_number": 1, "content": "Giữ bản chính tài liệu của bên giao nhận.", "points": []}])
    sample, _ = sample_for(record)
    assert "Các hành vi bị nghiêm cấm" in sample["output"]


def test_rights_in_mixed_title_use_explicit_rule(record):
    r = sft.normalize_record(record)
    units = list(sft.source_units(r))
    assert sft.instruction_type(r, units[0]) == "responsibilities"
    assert sft.instruction_type(r, units[1]) == "rights"


def test_encouragement_is_not_an_application_condition(record):
    record.update(article_title="Hợp tác giáo dục",
                  full_content="Điều 7. Hợp tác giáo dục\n1. Nhà nước khuyến khích, tạo điều kiện để hợp tác giáo dục.",
                  clauses=[{"clause_number": 1, "content": "Nhà nước khuyến khích, tạo điều kiện để hợp tác giáo dục.", "points": []}])
    sample, _ = sample_for(record)
    assert sample["metadata"]["instruction_type"] == "direct"


def test_boolean_is_not_a_clause_number(record):
    sample, sources = sample_for(record)
    sample["metadata"]["clause_number"] = True
    assert "metadata_source_mismatch" in sft.validate_sample(sample, sources)


@pytest.mark.parametrize("title,content,expected", [
    ("Chính sách hỗ trợ", "Khoản chi này được tính vào chi phí được trừ khi xác định thu nhập.", "direct"),
    ("Người thừa kế", "Nếu không có quyền hưởng di sản thì áp dụng quy định khác.", "conditions"),
    ("Đối tượng của nghĩa vụ", "Đối tượng của nghĩa vụ là tài sản, công việc phải thực hiện hoặc không được thực hiện.", "direct"),
])
def test_lexical_false_positives_do_not_create_objectives(record, title, content, expected):
    record.update(article_title=title, full_content=f"Điều 7. {title}\n1. {content}",
                  clauses=[{"clause_number": 1, "content": content, "points": []}])
    sample, _ = sample_for(record)
    assert sample["metadata"]["instruction_type"] == expected
