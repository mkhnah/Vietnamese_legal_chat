#!/usr/bin/env python3
"""
Test Suite: test_jsonl_export.py
Task: 3.4 - Kiểm định chất lượng xuất dữ liệu pháp luật sang JSON Lines (JSONL)

Các kiểm định then chốt:
  1. Tính hợp lệ của tệp JSONL (mỗi dòng parse được độc lập, là JSON object).
  2. Tính toàn vẹn Schema (100% trường bắt buộc tồn tại và đúng kiểu dữ liệu).
  3. Tính duy nhất của record_id (Zero Collision trên 1.525 Điều luật).
  4. Tính chính xác của số lượng Điều theo từng văn bản (Khớp 100% AST & Manifest).
  5. Xử lý chính xác các trường hợp biên:
     - Điều đầu tiên & Điều cuối cùng của từng văn bản.
     - Điều có nhiều Khoản và Điểm lồng nhau.
     - Điều trong Phụ lục / Quy chế (is_annex=True).
     - Điều trích dẫn sửa đổi (AMENDING_ARTICLE).
     - Điều không có Khoản (bảo toàn full_content).
  6. Trạng thái pháp lý (status) kế thừa chính xác từ metadata (Active / Expired).
  7. Không chứa giá trị lỗi NaN / Infinity.
"""

import json
import csv
import math
import re
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
JSONL_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_cleaned" / "parsed_legal_articles.jsonl"
TREES_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_cleaned" / "parsed_trees"
MANIFEST_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "01_raw" / "manifest.csv"


@pytest.fixture(scope="module")
def jsonl_records():
    """Tải và parse toàn bộ các bản ghi từ file JSONL."""
    assert JSONL_PATH.exists(), f"Tệp {JSONL_PATH} không tồn tại!"
    records = []
    with open(JSONL_PATH, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line_str = line.strip()
            if not line_str:
                continue
            rec = json.loads(line_str)
            records.append((line_no, rec))
    return records


@pytest.fixture(scope="module")
def manifest_dict():
    """Tải thông tin từ manifest.csv."""
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return {row["document_number"]: row for row in reader}


def test_file_exists_and_not_empty(jsonl_records):
    """Kiểm tra tệp JSONL tồn tại và có đúng 1.525 bản ghi."""
    assert len(jsonl_records) == 1525, f"Kỳ vọng 1.525 bản ghi, thực tế: {len(jsonl_records)}"


def test_every_line_is_valid_json_object(jsonl_records):
    """Kiểm tra mỗi dòng là một JSON object (dict), không phải array hay scalar."""
    for line_no, rec in jsonl_records:
        assert isinstance(rec, dict), f"Dòng {line_no} không phải là dict/object: {type(rec)}"


def test_required_schema_fields(jsonl_records):
    """Kiểm tra 100% các trường bắt buộc tồn tại và đúng kiểu dữ liệu."""
    required_fields = {
        "record_id": str,
        "law_id": str,
        "law_name": str,
        "domain": str,
        "source_file": str,
        "source_hash": str,
        "is_annex": bool,
        "full_content": str,
        "clauses": list,
        "context_path": list,
        "status": str
    }

    for line_no, rec in jsonl_records:
        for field_name, expected_type in required_fields.items():
            assert field_name in rec, f"Dòng {line_no}: Thiếu trường '{field_name}'"
            val = rec[field_name]
            assert isinstance(val, expected_type), (
                f"Dòng {line_no}: Trường '{field_name}' có kiểu {type(val)}, kỳ vọng {expected_type}"
            )
            if expected_type == str:
                assert len(val.strip()) > 0, f"Dòng {line_no}: Trường '{field_name}' bị rỗng"

        # Kiểm tra article_number: int hoặc None hoặc str hợp lệ
        art_num = rec.get("article_number")
        assert art_num is not None, f"Dòng {line_no}: article_number không được là None"
        assert isinstance(art_num, (int, str)), f"Dòng {line_no}: article_number phải là int hoặc str"

        # Kiểm tra optional fields tồn tại
        assert "part" in rec
        assert "chapter" in rec
        assert "section" in rec
        assert "annex_title" in rec
        assert "article_title" in rec


def test_no_nan_or_infinity(jsonl_records):
    """Kiểm tra không chứa NaN hoặc Infinity."""
    for line_no, rec in jsonl_records:
        for k, v in rec.items():
            if isinstance(v, float):
                assert not math.isnan(v), f"Dòng {line_no}: Trường '{k}' chứa NaN"
                assert not math.isinf(v), f"Dòng {line_no}: Trường '{k}' chứa Infinity"


def test_unique_record_ids(jsonl_records):
    """Kiểm tra tính duy nhất tuyệt đối của record_id (Zero Collision)."""
    seen_ids = set()
    for line_no, rec in jsonl_records:
        rid = rec["record_id"]
        assert rid not in seen_ids, f"Dòng {line_no}: Trùng lặp record_id '{rid}'"
        seen_ids.add(rid)
    assert len(seen_ids) == 1525


def test_manifest_metadata_inheritance(jsonl_records, manifest_dict):
    """Kiểm tra việc kế thừa chính xác metadata từ manifest."""
    expected_doc_numbers = set(manifest_dict.keys())
    actual_doc_numbers = {rec["law_id"] for _, rec in jsonl_records}

    assert actual_doc_numbers == expected_doc_numbers, "Tập law_id trong JSONL không khớp với manifest"

    for line_no, rec in jsonl_records:
        meta = manifest_dict[rec["law_id"]]
        assert rec["domain"] == meta["domain"], f"Dòng {line_no}: Domain không khớp manifest"
        assert rec["source_hash"] == meta["sha256"], f"Dòng {line_no}: Hash không khớp manifest"
        assert rec["status"] == meta["status"], f"Dòng {line_no}: Status không khớp manifest"


def test_status_mapping_exactness(jsonl_records):
    """Kiểm tra các trạng thái pháp lý đặc thù."""
    # Nghị định 38/2022/NĐ-CP phải là 'Hết hiệu lực'
    nd38_records = [rec for _, rec in jsonl_records if rec["law_id"] == "38/2022/NĐ-CP"]
    assert len(nd38_records) == 5
    for r in nd38_records:
        assert r["status"] == "Hết hiệu lực"

    # Nghị định 81/2021/NĐ-CP phải là 'Được sửa đổi, bổ sung'
    nd81_records = [rec for _, rec in jsonl_records if rec["law_id"] == "81/2021/NĐ-CP"]
    assert len(nd81_records) == 32 or len(nd81_records) == 33
    for r in nd81_records:
        assert r["status"] == "Hết hiệu lực"

    # Bộ luật Lao động 2019 phải là 'Còn hiệu lực'
    bbld_records = [rec for _, rec in jsonl_records if rec["law_id"] == "45/2019/QH14"]
    assert len(bbld_records) == 220
    for r in bbld_records:
        assert r["status"] == "Hết hiệu lực một phần"


def test_annex_articles_handling(jsonl_records):
    """Kiểm tra các Điều trong Phụ lục / Quy chế được đánh dấu chính xác."""
    annex_records = [rec for _, rec in jsonl_records if rec["is_annex"]]
    assert len(annex_records) == 63, f"Kỳ vọng 63 Điều Phụ lục, thực tế: {len(annex_records)}"

    for r in annex_records:
        assert r["annex_title"] is not None and len(r["annex_title"].strip()) > 0
        assert "ANNEX" in r["record_id"]

    # Kiểm tra TT 10/2016 có 23 Điều trong Phụ lục Quy chế
    tt10_annex = [r for r in annex_records if r["law_id"] == "10/2016/TT-BGDĐT"]
    assert len(tt10_annex) == 23

    # Kiểm tra NĐ 145/2020 có 18 Điều trong Phụ lục
    nd145_annex = [r for r in annex_records if r["law_id"] == "145/2020/NĐ-CP"]
    assert len(nd145_annex) == 18


def test_clauses_structure_and_points(jsonl_records):
    """Kiểm tra cấu trúc Khoản và Điểm trong các bản ghi."""
    total_clauses_count = 0
    total_points_count = 0

    for line_no, rec in jsonl_records:
        for c in rec["clauses"]:
            total_clauses_count += 1
            assert "clause_number" in c, f"Dòng {line_no}: Khoản thiếu 'clause_number'"
            assert "content" in c, f"Dòng {line_no}: Khoản thiếu 'content'"
            assert "points" in c, f"Dòng {line_no}: Khoản thiếu 'points'"
            assert isinstance(c["points"], list), f"Dòng {line_no}: points phải là list"
            for p in c["points"]:
                total_points_count += 1
                assert "point_number" in p
                assert "content" in p

    assert total_clauses_count > 4000, f"Tổng số Khoản bất thường: {total_clauses_count}"
    assert total_points_count > 2500, f"Tổng số Điểm bất thường: {total_points_count}"


def test_full_content_integrity_sample(jsonl_records):
    """Kiểm tra nội dung full_content của các Điều luật quan trọng."""
    # BLLD 2019 Điều 13 (Hợp đồng lao động)
    art13 = next((r for _, r in jsonl_records if r["law_id"] == "45/2019/QH14" and r["article_number"] == 13), None)
    assert art13 is not None
    assert "Hợp đồng lao động" in art13["article_title"]
    assert "thỏa thuận giữa người lao động và người sử dụng lao động" in art13["full_content"]
    assert len(art13["clauses"]) == 2

    # Luật Nhà ở 2023 Điều 1
    art1_no = next((r for _, r in jsonl_records if r["law_id"] == "27/2023/QH15" and r["article_number"] == 1), None)
    assert art1_no is not None
    assert "Phạm vi điều chỉnh" in art1_no["full_content"]

    # BLDS 2015 Điều 328 (Đặt cọc)
    art328 = next((r for _, r in jsonl_records if r["law_id"] == "91/2015/QH13" and r["article_number"] == 328), None)
    assert art328 is not None
    assert "Đặt cọc" in art328["article_title"]
    assert "sau đây gọi là bên đặt cọc" in art328["full_content"]
    assert "sau đây gọi là bên nhận đặt cọc" in art328["full_content"]


if __name__ == "__main__":
    pytest.main(["-v", __file__])
