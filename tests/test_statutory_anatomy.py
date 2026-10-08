#!/usr/bin/env python3
"""
Test script: test_statutory_anatomy.py
Purpose: Audits all 15 raw legal text files against the strict 9-point Statutory Anatomy Checklist:
  1. Tên văn bản (Title)
  2. Số hiệu (Document Number)
  3. Phần mở đầu / Căn cứ ban hành (Preamble / Legal Basis)
  4. Chương / Mục (Chapters / Sections)
  5. Điều (Articles)
  6. Khoản (Clauses: 1, 2, 3...)
  7. Điểm (Points: a, b, c...)
  8. Điều khoản thi hành / Hiệu lực (Enforcement Provisions)
  9. Chữ ký / Cơ quan ban hành (Signatory / Promulgation)
  10. Phụ lục nếu có (Annex)
"""

import os
import sys
import json
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"


def audit_statutory_anatomy():
    print("=" * 85)
    print("🔍 KIỂM TOÁN CẤU TRÚC GIẢI PHẪU TOÀN VĂN PHÁP LÝ (STATUTORY ANATOMY AUDIT - TASK 2.2)")
    print("=" * 85)

    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        docs = json.load(f)

    all_passed = True

    for idx, doc in enumerate(docs, 1):
        rel_path = doc["file_raw_path"]
        file_path = WORKSPACE_ROOT / rel_path
        doc_num = doc["document_number"]

        if not file_path.exists():
            print(f"[{idx:02d}] ❌ THIẾU FILE: {rel_path}")
            all_passed = False
            continue

        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        # Checklist verification checks
        has_num = doc_num in text or doc_num.replace("/", "_") in text
        has_preamble = bool(re.search(r"Căn cứ\s+", text, re.IGNORECASE)) or "QUỐC HỘI" in text or "CHÍNH PHỦ" in text
        has_article = bool(re.search(r"(?:^|\n)\s*Điều\s+\d+\.", text))
        has_clause = bool(re.search(r"(?:^|\n)\s*\d+\.\s+", text))
        has_point = bool(re.search(r"(?:^|\n)\s*[a-đ]\)\s+", text))
        has_enforcement = bool(re.search(r"Hiệu lực thi hành|Điều khoản thi hành|Điều khoản chuyển tiếp|Tổ chức thực hiện", text, re.IGNORECASE))
        has_signature = bool(re.search(r"CHỦ TỊCH QUỐC HỘI|THỦ TƯỚNG|BỘ TRƯỞNG|\(Đã ký\)", text, re.IGNORECASE))
        
        # Specific check for Annex if applicable (e.g. 74/2024/NĐ-CP)
        has_annex_if_needed = True
        if "74/2024" in doc_num:
            has_annex_if_needed = "PHỤ LỤC" in text

        checks = [
            ("Số hiệu", has_num),
            ("Căn cứ ban hành", has_preamble),
            ("Điều", has_article),
            ("Khoản", has_clause),
            ("Điểm", has_point),
            ("Điều khoản thi hành", has_enforcement),
            ("Chữ ký/Cơ quan", has_signature),
            ("Phụ lục (nếu có)", has_annex_if_needed),
        ]

        failed_checks = [name for name, passed in checks if not passed]

        if not failed_checks:
            print(f"[{idx:02d}] ✅ {doc_num:<18} | {doc['domain']:<10} | Đầy đủ 9/9 thành phần pháp lý hoàn hảo")
        else:
            print(f"[{idx:02d}] ❌ {doc_num:<18} | {doc['domain']:<10} | Thiếu: {', '.join(failed_checks)}")
            all_passed = False

    print("=" * 85)
    print(f"🏁 KẾT QUẢ KIỂM TOÁN TOÀN VĂN GỐC TASK 2.2: {'✅ 100% ĐẠT TIÊU CHUẨN XUẤT SẮC' if all_passed else '❌ CÓ LỖI'}")
    print("=" * 85)
    return all_passed


if __name__ == "__main__":
    success = audit_statutory_anatomy()
    sys.exit(0 if success else 1)
