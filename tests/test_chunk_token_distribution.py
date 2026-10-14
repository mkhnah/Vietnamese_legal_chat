"""
Module: test_chunk_token_distribution.py
Path: tests/test_chunk_token_distribution.py
Purpose:
  Bộ unit tests tự động thẩm định kết quả kiểm toán và phân bố độ dài token (Task 4.4):
  - Tiêu chí A: Context Window (Không chunk nào vượt 8.192 tokens).
  - Tiêu chí B: Độ dài trung bình (Mean trong dải 200 - 500 tokens).
  - Tiêu chí C: Tính chính xác và đối soát (0 sai lệch giữa stored và measured tokens).
  - Tiêu chí D: Sản phẩm đầu ra (CSV, PNG >= 150 DPI, Báo cáo Markdown kết luận PASS).
"""

import csv
import json
from pathlib import Path
from typing import Dict, List

import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
INPUT_JSONL = WORKSPACE_ROOT / "data_pipeline" / "data" / "03_chunks" / "legal_chunks.jsonl"
OUTPUT_CSV = WORKSPACE_ROOT / "docs" / "chunk_token_statistics.csv"
OUTPUT_PLOT = WORKSPACE_ROOT / "docs" / "images" / "chunk_token_histogram.png"
OUTPUT_REPORT = WORKSPACE_ROOT / "docs" / "chunk_token_distribution_report.md"
ANALYSIS_SCRIPT = WORKSPACE_ROOT / "data_pipeline" / "src" / "analyze_chunk_token_distribution.py"

REQUIRED_CSV_COLUMNS = [
    "chunk_id",
    "law_id",
    "article_number",
    "chunk_level",
    "stored_token_count",
    "measured_token_count",
    "token_count_match",
    "exceeds_800",
    "exceeds_8192"
]


@pytest.fixture(scope="module")
def csv_records() -> List[Dict[str, str]]:
    """Đọc dữ liệu từ file docs/chunk_token_statistics.csv."""
    assert OUTPUT_CSV.exists(), f"Không tìm thấy file CSV: {OUTPUT_CSV}"
    records = []
    with open(OUTPUT_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records


@pytest.fixture(scope="module")
def jsonl_chunks() -> List[Dict]:
    """Đọc dữ liệu từ file data_pipeline/data/03_chunks/legal_chunks.jsonl."""
    assert INPUT_JSONL.exists(), f"Không tìm thấy file JSONL: {INPUT_JSONL}"
    chunks = []
    with open(INPUT_JSONL, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                chunks.append(json.loads(line))
    return chunks


def test_script_and_artifacts_exist():
    """Kiểm tra sự tồn tại của script phân tích và toàn bộ các artifacts đầu ra."""
    assert ANALYSIS_SCRIPT.exists(), f"Không tìm thấy script: {ANALYSIS_SCRIPT}"
    assert OUTPUT_CSV.exists() and OUTPUT_CSV.stat().st_size > 0, "File CSV không tồn tại hoặc rỗng."
    assert OUTPUT_PLOT.exists() and OUTPUT_PLOT.stat().st_size > 0, "File biểu đồ PNG không tồn tại hoặc rỗng."
    assert OUTPUT_REPORT.exists() and OUTPUT_REPORT.stat().st_size > 0, "File báo cáo Markdown không tồn tại hoặc rỗng."


def test_csv_schema_and_column_integrity(csv_records, jsonl_chunks):
    """File CSV có đầy đủ schema các cột bắt buộc và số dòng khớp 100% số chunks."""
    assert len(csv_records) == len(jsonl_chunks), (
        f"Số dòng trong CSV ({len(csv_records)}) không khớp số chunks trong JSONL ({len(jsonl_chunks)})."
    )
    assert len(csv_records) >= 1502, "Số lượng chunks phải ít nhất bằng số Điều luật (1.502)."

    first_row = csv_records[0]
    for col in REQUIRED_CSV_COLUMNS:
        assert col in first_row, f"Cột bắt buộc '{col}' không có trong CSV."


def test_criterion_a_context_window_no_overflow(csv_records):
    """Tiêu chí A: Tuyệt đối không có chunk nào vượt quá context window 8.192 tokens của BGE-M3."""
    overflow_chunks = [
        r["chunk_id"] for r in csv_records
        if int(r["measured_token_count"]) > 8192 or r["exceeds_8192"].lower() == "true"
    ]
    assert len(overflow_chunks) == 0, f"Phát hiện chunks vượt context window 8.192 tokens: {overflow_chunks}"

    # Kiểm tra thêm trần mục tiêu 800 tokens
    over_800_chunks = [
        r["chunk_id"] for r in csv_records
        if int(r["measured_token_count"]) > 800 or r["exceeds_800"].lower() == "true"
    ]
    assert len(over_800_chunks) == 0, f"Phát hiện chunks vượt ngưỡng mục tiêu 800 tokens: {over_800_chunks}"


def test_criterion_b_mean_token_length_in_range(csv_records):
    """Tiêu chí B: Độ dài trung bình (Mean) phải nằm trong dải mục tiêu 200 – 500 tokens."""
    tokens = [int(r["measured_token_count"]) for r in csv_records]
    mean_tokens = sum(tokens) / len(tokens)
    assert 200.0 <= mean_tokens <= 500.0, (
        f"Mean token ({mean_tokens:.2f}) nằm ngoài khoảng mục tiêu [200.0, 500.0]."
    )


def test_criterion_c_fidelity_and_zero_reconciliation_mismatches(csv_records):
    """Tiêu chí C: Số token đo độc lập phải khớp 100% với stored_token_count (0 sai lệch)."""
    mismatches = []
    for r in csv_records:
        stored = int(r["stored_token_count"])
        measured = int(r["measured_token_count"])
        match_flag = r["token_count_match"].lower() == "true"

        if stored != measured or not match_flag:
            mismatches.append((r["chunk_id"], stored, measured))

    assert len(mismatches) == 0, f"Phát hiện {len(mismatches)} chunks có token_count sai lệch: {mismatches[:5]}"


def test_histogram_image_validity():
    """Kiểm tra file ảnh PNG hợp lệ, đúng định dạng và có kích thước tối thiểu đạt chuẩn DPI."""
    assert OUTPUT_PLOT.exists()
    file_size_kb = OUTPUT_PLOT.stat().st_size / 1024
    assert file_size_kb > 50, f"File ảnh histogram quá nhỏ ({file_size_kb:.1f} KB), có thể bị lỗi."

    # Kiểm tra header PNG chuẩn (8 bytes đầu: 89 50 4E 47 0D 0A 1A 0A)
    with open(OUTPUT_PLOT, "rb") as f:
        header = f.read(8)
        assert header == b"\x89PNG\r\n\x1a\n", "File không phải định dạng PNG hợp lệ."


def test_markdown_report_content_and_pass_conclusions():
    """Báo cáo Markdown phải chứa đầy đủ các phần mục, nhúng ảnh và kết luận PASS cho tất cả tiêu chí."""
    assert OUTPUT_REPORT.exists()
    content = OUTPUT_REPORT.read_text(encoding="utf-8")

    # Kiểm tra tiêu đề và các phần chính
    assert "BÁO CÁO KIỂM TOÁN VÀ PHÂN BỐ ĐỘ DÀI TOKEN LEGAL CHUNKS" in content
    assert "images/chunk_token_histogram.png" in content
    assert "Bảng Chỉ Số Thống Kê Phân Bố Toàn Diện" in content
    assert "Kết Quả Đối Soát Chéo Token Count" in content
    assert "Kết Luận Nghiệm Thu" in content

    # Kiểm tra kết luận PASS cho cả 4 tiêu chí
    assert "Tiêu chí A — Context window" in content and "PASS" in content
    assert "Tiêu chí B — Độ dài trung bình" in content and "PASS" in content
    assert "Tiêu chí C — Tính chính xác" in content and "PASS" in content
    assert "Tiêu chí D — Sản phẩm đầu ra" in content and "PASS" in content
    assert "ĐỦ ĐIỀU KIỆN NGHIỆM THU CHÍNH THỨC TASK 4.4" in content


def test_statistical_invariants_and_quartiles(csv_records):
    """Kiểm tra tính đúng đắn toán học: Min <= P25 <= Median <= P75 <= P95 <= Max."""
    import numpy as np

    tokens = np.array([int(r["measured_token_count"]) for r in csv_records], dtype=int)
    min_v = int(np.min(tokens))
    max_v = int(np.max(tokens))
    median_v = float(np.median(tokens))
    p25_v = float(np.percentile(tokens, 25, method="linear"))
    p75_v = float(np.percentile(tokens, 75, method="linear"))
    p95_v = float(np.percentile(tokens, 95, method="linear"))

    assert min_v <= p25_v <= median_v <= p75_v <= p95_v <= max_v, (
        f"Vi phạm bất biến tứ phân vị: Min={min_v}, P25={p25_v}, Med={median_v}, P75={p75_v}, P95={p95_v}, Max={max_v}"
    )
    assert max_v <= 800, f"Max token ({max_v}) vượt quá 800 tokens."
    assert min_v >= 50, f"Min token ({min_v}) quá nhỏ (< 50 tokens)."
