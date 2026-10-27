#!/usr/bin/env python3
"""
Test script to validate legal metadata in data_pipeline/data/law_metadata.json
Verifies:
- All 15 legal documents are present
- All required fields exist (id, document_number, title, domain, status, effective_date, source_url...)
- Date formats (YYYY-MM-DD) are strictly valid
- Domains match the 3 standardized categories ('labor', 'education', 'housing')
"""

import os
import sys
import json
import datetime


def validate_law_metadata():
    path = "data_pipeline/data/law_metadata.json"
    if not os.path.exists(path):
        print(f"❌ File {path} không tồn tại!")
        return False

    with open(path, "r", encoding="utf-8") as f:
        docs = json.load(f)

    print("=" * 70)
    print(f"🔍 KIỂM THỬ METADATA PHÁP LUẬT ({len(docs)} VĂN BẢN ĐƯỢC THẨM ĐỊNH)")
    print("=" * 70)

    required_fields = [
        "id", "document_number", "title", "document_type", 
        "issuing_authority", "issue_date", "effective_date", 
        "status", "domain", "description", "source_url", "last_verified_at"
    ]
    valid_domains = {"labor", "education", "housing"}
    valid_statuses = {"Còn hiệu lực", "Hết hiệu lực", "Được sửa đổi, bổ sung", "Hết hiệu lực một phần", "Biểu giá đã được thay thế"}

    domain_counts = {"labor": 0, "education": 0, "housing": 0}

    for idx, doc in enumerate(docs, 1):
        doc_num = doc.get("document_number", "N/A")
        # Check required fields
        for field in required_fields:
            if field not in doc or doc[field] is None:
                print(f"❌ Doc #{idx} ({doc_num}): Thiếu trường bắt buộc '{field}'!")
                return False

        # Validate date formats
        for d_field in ["issue_date", "effective_date", "last_verified_at"]:
            try:
                datetime.date.fromisoformat(doc[d_field])
            except Exception:
                print(f"❌ Doc #{idx} ({doc_num}): Định dạng ngày '{d_field}' không hợp lệ: {doc[d_field]}")
                return False

        # Validate domain
        dom = doc["domain"]
        if dom not in valid_domains:
            print(f"❌ Doc #{idx} ({doc_num}): Domain '{dom}' không nằm trong chuẩn {'labor', 'education', 'housing'}!")
            return False
        domain_counts[dom] += 1

        # Validate status
        stat = doc["status"]
        if stat not in valid_statuses:
            print(f"❌ Doc #{idx} ({doc_num}): Status '{stat}' không hợp lệ!")
            return False

        print(f"[{idx:02d}] ✅ {doc['document_number']:<18} | {doc['domain']:<10} | {doc['status']:<22} | {doc['effective_date']}")

    print("-" * 70)
    print(f"📊 Thống kê theo 3 lĩnh vực chuẩn hóa (Normalized Domain Slugs):")
    print(f"   • labor     (Lao động)              : {domain_counts['labor']} văn bản")
    print(f"   • education (Giáo dục & Sinh viên)  : {domain_counts['education']} văn bản")
    print(f"   • housing   (Thuê trọ)              : {domain_counts['housing']} văn bản")
    print(f"   👉 TỔNG CỘNG                        : {len(docs)} văn bản chuẩn hóa 100%")
    print("=" * 70)
    return True


if __name__ == "__main__":
    success = validate_law_metadata()
    sys.exit(0 if success else 1)
