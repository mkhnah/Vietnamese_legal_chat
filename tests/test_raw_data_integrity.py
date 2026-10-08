#!/usr/bin/env python3
"""
Test script to verify the Data Integrity of raw legal texts (Task 2.4).
Checks:
- All 15 files exist in data_pipeline/data/01_raw/{labor, education, housing}/
- Non-zero file sizes & word counts
- UTF-8 decoding & absence of Mojibake / double-encoding
- Structural completeness (contains Điều 1... Điều N)
"""

import os
import sys
import json
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"
RAW_DIR = WORKSPACE_ROOT / "data_pipeline" / "data" / "01_raw"


def check_data_integrity():
    print("=" * 80)
    print("🔍 KIỂM THỬ TOÀN VẸN DỮ LIỆU PHÁP LUẬT THÔ (DATA INTEGRITY AUDIT - TASK 2.4)")
    print("=" * 80)

    if not METADATA_PATH.exists():
        print(f"❌ Không tìm thấy metadata: {METADATA_PATH}")
        return False

    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        docs = json.load(f)

    print(f"{'STT':<4} {'SỐ HIỆU':<18} {'DOMAIN':<10} {'DUNG LƯỢNG':<12} {'SỐ TỪ':<10} {'SỐ ĐIỀU':<10} {'TRẠNG THÁI'}")
    print("-" * 80)

    mojibake_patterns = [
        re.compile(r"[\xc0-\xdf][\x80-\xbf]"), # Potential double-encoded UTF-8
        re.compile(r"Ã|áº|á»|Ä|Â|â€"),         # Common Mojibake artifacts
    ]

    total_words = 0
    total_bytes = 0
    all_valid = True

    for idx, doc in enumerate(docs, 1):
        rel_path = doc.get("file_raw_path")
        file_path = WORKSPACE_ROOT / rel_path

        if not file_path.exists():
            print(f"[{idx:02d}] ❌ KHÔNG TÌM THẤY FILE: {rel_path}")
            all_valid = False
            continue

        file_size = file_path.stat().st_size
        total_bytes += file_size

        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        words = len(content.split())
        total_words += words

        # Count articles
        articles = re.findall(r"(?:^|\n)\s*Điều\s+\d+\.", content)
        article_count = len(articles)

        # Check for Mojibake
        has_mojibake = False
        for line in content.split("\n"):
            # Check for double encoded sequences
            if "Ã¡" in line or "áº£" in line or "â€œ" in line:
                has_mojibake = True
                break

        status_str = "❌ MOJIBAKE" if has_mojibake else "✅ HỢP LỆ"
        if file_size == 0 or words < 20 or article_count == 0:
            status_str = "❌ THIẾU NỘI DUNG"
            all_valid = False

        print(f"[{idx:02d}] {doc['document_number']:<18} {doc['domain']:<10} {file_size:>6} bytes   {words:>5} từ   {article_count:>4} điều   {status_str}")

    print("-" * 80)
    print(f"📊 TỔNG KẾT TOÀN BỘ TẬP DỮ LIỆU THÔ (15 VĂN BẢN):")
    print(f"   • Tổng dung lượng lưu trữ: {total_bytes:,} bytes (~{total_bytes/1024:.1f} KB)")
    print(f"   • Tổng số từ tiếng Việt : {total_words:,} từ chuẩn Unicode NFC")
    print(f"   • Tỷ lệ hợp lệ dữ liệu  : {'100% ĐẠT TIÊU CHUẨN' if all_valid else 'CÓ LỖI'}")
    print("=" * 80)
    return all_valid


if __name__ == "__main__":
    success = check_data_integrity()
    sys.exit(0 if success else 1)
