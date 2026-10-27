#!/usr/bin/env python3
"""
Test Suite: test_noise_cleaning.py
Task: 3.2 - Kiểm thử chất lượng bộ lọc nhiễu văn bản pháp luật có kiểm soát (Structure-Safe Noise Cleaner)

Phương pháp thẩm định: Hệ đánh giá chất lượng kép (Dual-Metric Evaluation Framework):
  1. Độ chính xác loại bỏ nhiễu hành chính (Noise Removal Precision & Zero Residual Noise):
     - Xác minh toàn bộ dòng nhiễu hành chính (Quốc hiệu, tiêu ngữ, ngày tháng độc lập, chữ ký, nơi nhận)
       được nhận diện và loại bỏ.
     - Kiểm tra toàn văn không còn bất kỳ dòng nhiễu hành chính tồn dư nào (Residual Noise Count = 0).
  2. Tỷ lệ bảo toàn nội dung quy phạm pháp luật (Normative Content Fidelity & Zero Structural Loss):
     - Bảo toàn 100% các thành phần cấu trúc (Chương, Mục, Điều, Khoản, Điểm).
     - Bảo toàn 100% Điều khoản thi hành / hiệu lực chuyển tiếp.
     - Bảo toàn 100% Phụ lục pháp lý đính kèm (Annexes).
     - Chuỗi ký tự quy phạm đạt độ chính xác bảo toàn tuyệt đối (Fidelity Rate = 100.0%).
"""

import json
import re
import sys
from pathlib import Path
import pytest

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORKSPACE_ROOT))
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"
CLEAN_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_clean"
CLEANED_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_cleaned"

from data_pipeline.utils.clean_legal_noise import (
    clean_legal_noise,
    clean_legal_noise_with_audit,
    count_statutory_elements,
    detect_residual_noise,
)


@pytest.fixture(scope="module")
def metadata():
    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def test_cleaned_files_exist_and_non_empty(metadata):
    """Ensure all 15 cleaned files exist in 02_cleaned and are non-empty."""
    assert len(metadata) == 15
    for doc in metadata:
        domain = doc["domain"]
        filename = Path(doc["file_raw_path"]).name
        target_file = CLEANED_DIR / domain / filename
        assert target_file.exists(), f"Missing cleaned file: {target_file}"
        assert target_file.stat().st_size > 0, f"Cleaned file is empty: {target_file}"


def test_zero_residual_administrative_noise(metadata):
    """
    METRIC 1: Noise Removal Precision & Zero Residual Noise in Normative Body.
    Scans the normative statutory body of each cleaned file line-by-line.
    Asserts zero leftover administrative lines (Quốc hiệu, tiêu ngữ, chữ ký, nơi nhận).
    """
    for doc in metadata:
        domain = doc["domain"]
        filename = Path(doc["file_raw_path"]).name
        cleaned_file = CLEANED_DIR / domain / filename

        with open(cleaned_file, "r", encoding="utf-8") as f:
            cleaned_text = f.read()

        # If file contains an Annex/Attached Regulation, test the normative body preceding it
        annex_match = re.search(r"(?m)^\s*(?:PHỤ LỤC|Phụ lục|QUY CHẾ|Quy chế)\s+", cleaned_text)
        if annex_match:
            normative_body = cleaned_text[:annex_match.start()]
        else:
            normative_body = cleaned_text

        residual_infractions = detect_residual_noise(normative_body)
        assert len(residual_infractions) == 0, (
            f"Residual administrative noise found in normative body of {filename}: {residual_infractions}"
        )


def test_statutory_elements_zero_loss(metadata):
    """
    METRIC 2A: Structural Integrity.
    Ensure zero loss of Chapters, Sections, Articles, Clauses, and Points after noise filtering.
    """
    for doc in metadata:
        domain = doc["domain"]
        filename = Path(doc["file_raw_path"]).name
        src_file = CLEAN_DIR / domain / filename
        cleaned_file = CLEANED_DIR / domain / filename

        with open(src_file, "r", encoding="utf-8") as f:
            src_text = f.read()
        with open(cleaned_file, "r", encoding="utf-8") as f:
            cleaned_text = f.read()

        src_counts = count_statutory_elements(src_text)
        cleaned_counts = count_statutory_elements(cleaned_text)

        assert cleaned_counts["chapters"] == src_counts["chapters"], (
            f"Chapters mismatch in {filename}: {cleaned_counts['chapters']} vs {src_counts['chapters']}"
        )
        assert cleaned_counts["sections"] == src_counts["sections"], (
            f"Sections mismatch in {filename}: {cleaned_counts['sections']} vs {src_counts['sections']}"
        )
        assert cleaned_counts["articles"] == src_counts["articles"], (
            f"Articles mismatch in {filename}: {cleaned_counts['articles']} vs {src_counts['articles']}"
        )
        assert cleaned_counts["clauses"] == src_counts["clauses"], (
            f"Clauses mismatch in {filename}: {cleaned_counts['clauses']} vs {src_counts['clauses']}"
        )
        assert cleaned_counts["points"] == src_counts["points"], (
            f"Points mismatch in {filename}: {cleaned_counts['points']} vs {src_counts['points']}"
        )


def test_enforcement_provisions_preserved(metadata):
    """
    METRIC 2B: Critical Statutory Provisions.
    Ensure all enforcement/effective date provisions are preserved.
    """
    for doc in metadata:
        domain = doc["domain"]
        filename = Path(doc["file_raw_path"]).name
        cleaned_file = CLEANED_DIR / domain / filename

        with open(cleaned_file, "r", encoding="utf-8") as f:
            cleaned_text = f.read()

        counts = count_statutory_elements(cleaned_text)
        assert counts["enforcement"] is True, f"Enforcement provision lost in {filename}"


def test_annex_preserved_when_present(metadata):
    """
    METRIC 2C: Annex Preservation.
    Ensure statutory annexes are preserved (e.g. Decree 74/2024/ND-CP).
    """
    for doc in metadata:
        domain = doc["domain"]
        filename = Path(doc["file_raw_path"]).name
        src_file = CLEAN_DIR / domain / filename
        cleaned_file = CLEANED_DIR / domain / filename

        with open(src_file, "r", encoding="utf-8") as f:
            src_text = f.read()
        with open(cleaned_file, "r", encoding="utf-8") as f:
            cleaned_text = f.read()

        src_counts = count_statutory_elements(src_text)
        cleaned_counts = count_statutory_elements(cleaned_text)

        if src_counts["annex"]:
            assert cleaned_counts["annex"] is True, f"Annex was lost in {filename}"
            assert any(label in cleaned_text for label in ("PHỤ LỤC", "Phụ lục", "QUY CHẾ", "Quy chế"))


def test_normative_content_fidelity_audit(metadata):
    """
    METRIC 2D: Substring & Character-Level Normative Fidelity.
    Verifies that clean_legal_noise_with_audit produces 100.0% normative fidelity rate.
    """
    for doc in metadata:
        domain = doc["domain"]
        filename = Path(doc["file_raw_path"]).name
        src_file = CLEAN_DIR / domain / filename

        with open(src_file, "r", encoding="utf-8") as f:
            raw_text = f.read()

        _, audit = clean_legal_noise_with_audit(raw_text, filename=filename)

        assert audit["status"] == "PASS", f"Audit failed for {filename}: {audit['notes']}"
        assert audit["metrics"]["normative_fidelity_rate"] == 100.0, (
            f"Normative fidelity rate below 100% for {filename}"
        )
        assert audit["metrics"]["noise_removal_precision"] == 100.0, (
            f"Noise removal precision below 100% for {filename}"
        )
        assert audit["metrics"]["residual_noise_lines"] == 0, (
            f"Residual noise detected for {filename}"
        )


def test_clean_legal_noise_end_to_end():
    """Ensure direct clean_legal_noise function returns cleaned string and preserves structure."""
    sample_text = (
        "QUỐC HỘI\n"
        "Số: 99/2025/QH15\n"
        "CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM\n"
        "Độc lập - Tự do - Hạnh phúc\n\n"
        "Hà Nội, ngày 01 tháng 01 năm 2025\n\n"
        "LUẬT MẪU KIỂM THỬ\n\n"
        "Căn cứ Hiến pháp;\n"
        "Quốc hội ban hành Luật.\n\n"
        "Chương I\n"
        "QUY ĐỊNH CHUNG\n\n"
        "Điều 1. Phạm vi điều chỉnh\n"
        "1. Luật này quy định về thử nghiệm.\n"
        "a) Điểm thứ nhất;\n"
        "b) Điểm thứ hai.\n\n"
        "Điều 2. Hiệu lực thi hành\n"
        "1. Luật này có hiệu lực từ ngày 01 tháng 01 năm 2026.\n\n"
        "CHỦ TỊCH QUỐC HỘI\n"
        "(Đã ký) Nguyễn Văn A\n"
    )

    cleaned = clean_legal_noise(sample_text)
    # Check noise removal
    assert len(detect_residual_noise(cleaned)) == 0
    assert "QUỐC HỘI" not in cleaned
    assert "Số: 99/2025/QH15" not in cleaned
    assert "(Đã ký)" not in cleaned
    # Check structure preservation
    assert "Chương I" in cleaned
    assert "Điều 1. Phạm vi điều chỉnh" in cleaned
    assert "Điều 2. Hiệu lực thi hành" in cleaned
    assert "1. Luật này quy định về thử nghiệm." in cleaned
    assert "a) Điểm thứ nhất;" in cleaned
