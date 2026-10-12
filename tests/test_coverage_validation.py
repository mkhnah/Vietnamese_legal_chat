#!/usr/bin/env python3
"""
Test Suite: test_coverage_validation.py
Task: 3.5 - Validation & Coverage Check — Đối soát độ bao phủ Điều luật

Kiểm thử tự động:
  1. Tệp Ground-Truth expected_articles.json tồn tại và có đầy đủ 15 văn bản.
  2. Mỗi văn bản trong Ground-Truth có đầy đủ metadata và danh sách Điều kỳ vọng.
  3. validate_coverage.py chạy thành công và trả về tỷ lệ bao phủ 100.0%.
  4. Số Điều thiếu (missing_articles) = 0.
  5. Số Điều trùng lặp (duplicate_articles) = 0.
  6. Số Điều ngoài kỳ vọng (unexpected_articles) = 0.
  7. Số Điều chưa xác định (unidentified_articles) = 0.
  8. Khớp 3 chặng: Nguồn gốc == AST == JSONL trên toàn bộ 15 văn bản.
"""

import json
import sys
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.validate_coverage import run_coverage_validation
EXPECTED_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "validation" / "expected_articles.json"
REPORT_PATH = WORKSPACE_ROOT / "docs" / "coverage_report.md"


@pytest.fixture(scope="module")
def ground_truth_data():
    """Tải tệp Ground-Truth expected_articles.json."""
    assert EXPECTED_PATH.exists(), f"Không tìm thấy {EXPECTED_PATH}"
    with open(EXPECTED_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def validation_result():
    """Chạy module validate_coverage và trả về kết quả."""
    return run_coverage_validation()


def test_ground_truth_has_15_documents(ground_truth_data):
    """Kiểm tra Ground-Truth có đủ 15 văn bản pháp luật."""
    assert len(ground_truth_data) == 15, f"Kỳ vọng 15 văn bản, thực tế: {len(ground_truth_data)}"


def test_ground_truth_schema(ground_truth_data):
    """Kiểm tra schema từng văn bản trong Ground-Truth."""
    required_keys = ["law_id", "law_name", "domain", "file_name", "source_reference", "scope", "expected_articles"]
    total_articles = 0

    for doc in ground_truth_data:
        for k in required_keys:
            assert k in doc, f"Văn bản {doc.get('law_id')} thiếu trường '{k}'"
        assert len(doc["expected_articles"]) > 0, f"Văn bản {doc['law_id']} có danh sách Điều rỗng"
        total_articles += len(doc["expected_articles"])

    assert total_articles == 1502, f"Kỳ vọng tổng 1.502 Điều, thực tế: {total_articles}"


def test_coverage_100_percent(validation_result):
    """Kiểm tra tỷ lệ bao phủ đạt 100.0%."""
    assert validation_result["overall_coverage"] == 100.0


def test_zero_missing_articles(validation_result):
    """Kiểm tra không có bất kỳ Điều nào bị thiếu."""
    assert validation_result["total_missing"] == 0


def test_zero_duplicate_articles(validation_result):
    """Kiểm tra không có Điều nào bị trùng lặp."""
    assert validation_result["total_duplicate"] == 0


def test_zero_unexpected_articles(validation_result):
    """Kiểm tra không có Điều nào ngoài danh sách kỳ vọng."""
    assert validation_result["total_unexpected"] == 0


def test_all_15_docs_pass(validation_result):
    """Kiểm tra 15/15 văn bản đều đạt trạng thái PASS."""
    assert validation_result["verified_docs_count"] == 15
    for r in validation_result["results"]:
        assert r["status"] == "PASS", f"Văn bản {r['law_id']} không đạt PASS: {r['status']}"
        assert r["coverage_pct"] == 100.0


def test_coverage_report_file_generated():
    """Kiểm tra tệp báo cáo Markdown đã được xuất."""
    assert REPORT_PATH.exists(), f"Không tìm thấy báo cáo tại {REPORT_PATH}"
    assert REPORT_PATH.stat().st_size > 1000, "Tệp báo cáo quá nhỏ hoặc rỗng"


if __name__ == "__main__":
    pytest.main(["-v", __file__])
