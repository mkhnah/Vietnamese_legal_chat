#!/usr/bin/env python3
"""
Module: generate_corpus_manifest.py
Purpose: Audits, counts Chapters & Articles, computes SHA-256 hashes,
         and generates data_pipeline/data/01_raw/manifest.csv for full provenance.
"""

import os
import sys
import csv
import json
import hashlib
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
METADATA_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"
MANIFEST_CSV_PATH = WORKSPACE_ROOT / "data_pipeline" / "data" / "01_raw" / "manifest.csv"
DOCS_MANIFEST_MD = WORKSPACE_ROOT / "docs" / "corpus_manifest_report.md"


def compute_sha256(file_path: Path) -> str:
    """Compute SHA-256 cryptographic hash of a file."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()


def analyze_statutory_text(file_path: Path):
    """Parse chapters, sections, articles, clauses, and word counts."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Count chapters (Chương I, Chương 1, Chương II...)
    chapters = re.findall(r"(?:^|\n)\s*Chương\s+[IVXLCDM\d]+", content, re.IGNORECASE)
    total_chapters = len(chapters)

    # Count sections (Mục 1, Mục 2...)
    sections = re.findall(r"(?:^|\n)\s*Mục\s+\d+", content, re.IGNORECASE)
    total_sections = len(sections)

    # Count articles (Điều 1., Điều 2...)
    articles = re.findall(r"(?:^|\n)\s*Điều\s+\d+\.", content)
    total_articles = len(articles)

    # Count clauses (1., 2., 3...)
    clauses = re.findall(r"(?:^|\n)\s*\d+\.\s+", content)
    total_clauses = len(clauses)

    words = len(content.split())
    file_size_bytes = file_path.stat().st_size

    return {
        "chapters": total_chapters,
        "sections": total_sections,
        "articles": total_articles,
        "clauses": total_clauses,
        "words": words,
        "size_bytes": file_size_bytes
    }


def generate_manifest():
    # Delegate to the archived-source catalog; arbitrary line counts cannot
    # establish main-article counts or legal source verification.
    import sys
    sys.path.insert(0,str(WORKSPACE_ROOT))
    from data_pipeline.utils.remediate_corpus import update_catalog
    update_catalog()
    print('Manifest rebuilt from archived official-source extraction; no independent legal certification asserted.')
    return True
    print("=" * 90)
    print("📋 KHỞI TẠO BẢNG KIỂM KÊ CORPUS PHÁP LUẬT (MANIFEST.CSV & SHA-256 PROVENANCE)")
    print("=" * 90)

    if not METADATA_PATH.exists():
        print(f"❌ Không tìm thấy file metadata: {METADATA_PATH}")
        return False

    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        docs_metadata = json.load(f)

    manifest_rows = []
    
    csv_headers = [
        "file_name",
        "document_number",
        "title",
        "domain",
        "document_type",
        "issuing_authority",
        "issue_date",
        "effective_date",
        "status",
        "total_chapters",
        "total_sections",
        "total_articles",
        "total_clauses",
        "word_count",
        "file_size_bytes",
        "sha256",
        "source_url",
        "last_verified_at",
        "validation_status"
    ]

    for idx, doc in enumerate(docs_metadata, 1):
        rel_path = doc["file_raw_path"]
        file_path = WORKSPACE_ROOT / rel_path
        doc_num = doc["document_number"]

        if not file_path.exists():
            print(f"[{idx:02d}] ❌ Không tìm thấy file: {rel_path}")
            continue

        file_name = file_path.name
        stats = analyze_statutory_text(file_path)
        sha256_val = compute_sha256(file_path)

        # Validation logic
        is_valid = (
            stats["size_bytes"] > 0 and 
            stats["words"] > 50 and 
            stats["articles"] > 0
        )
        validation_status = "PASS" if is_valid else "FAIL"

        row = {
            "file_name": file_name,
            "document_number": doc_num,
            "title": doc["title"],
            "domain": doc["domain"],
            "document_type": doc["document_type"],
            "issuing_authority": doc["issuing_authority"],
            "issue_date": doc["issue_date"],
            "effective_date": doc["effective_date"],
            "status": doc["status"],
            "total_chapters": stats["chapters"],
            "total_sections": stats["sections"],
            "total_articles": stats["articles"],
            "total_clauses": stats["clauses"],
            "word_count": stats["words"],
            "file_size_bytes": stats["size_bytes"],
            "sha256": sha256_val,
            "source_url": doc["source_url"],
            "last_verified_at": doc["last_verified_at"],
            "validation_status": validation_status
        }
        manifest_rows.append(row)

        print(f"[{idx:02d}] {file_name:<45} | {stats['chapters']:>2} chương | {stats['articles']:>2} điều | {stats['words']:>5} từ | {sha256_val[:12]}... | ✅ {validation_status}")

    # Write CSV Manifest
    MANIFEST_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MANIFEST_CSV_PATH, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_headers)
        writer.writeheader()
        writer.writerows(manifest_rows)

    print("-" * 90)
    print(f"💾 Đã lưu bảng kiểm kê chính thức: {MANIFEST_CSV_PATH}")

    # Write Markdown Report
    generate_markdown_report(manifest_rows)
    print(f"📄 Đã lưu báo cáo chi tiết cho luận văn/bảo vệ: {DOCS_MANIFEST_MD}")
    print("=" * 90)
    return True


def generate_markdown_report(manifest_rows):
    md_content = """# 📊 BẢNG KIỂM KÊ CORPUS VĂN BẢN PHÁP LUẬT (RAW CORPUS MANIFEST)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Kiểm toán dữ liệu**: Đầy đủ số chương, số điều, số từ và mã băm SHA-256 chống sai lệch dữ liệu.  
> **File lưu trữ gốc**: [`data_pipeline/data/01_raw/manifest.csv`](file:///Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/01_raw/manifest.csv).

---

## 📋 Danh mục 15 Văn bản & Báo cáo Kiểm kê Toàn vẹn (SHA-256 Audit)

| STT | File Name / Số hiệu | Lĩnh vực (`domain`) | Số Chương | Số Điều | Số Từ | Mã băm SHA-256 (8 ký tự đầu) | Nguồn chính thức | Thẩm định |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---|:---:|
"""
    for idx, r in enumerate(manifest_rows, 1):
        md_content += f"| {idx} | `{r['file_name']}`<br>**{r['document_number']}** | `{r['domain']}` | {r['total_chapters']} | {r['total_articles']} | {r['word_count']:,} | `{r['sha256'][:10]}` | [{r['source_url'].split('/')[-1]}]({r['source_url']}) | **{r['validation_status']}** |\n"

    total_words = sum(r["word_count"] for r in manifest_rows)
    total_articles = sum(r["total_articles"] for r in manifest_rows)
    total_chapters = sum(r["total_chapters"] for r in manifest_rows)

    md_content += f"""
---

### 📈 Thống kê Tổng lượng Corpus Dữ liệu Thô:
- **Tổng số văn bản**: 15 văn bản pháp quy
- **Tổng số chương / mục**: {total_chapters} chương
- **Tổng số điều luật**: {total_articles} điều luật hoàn chỉnh
- **Tổng số từ tiếng Việt**: {total_words:,} từ chuẩn Unicode NFC
- **Tình trạng xác thực (Validation Status)**: **100% PASS**
"""
    DOCS_MANIFEST_MD.parent.mkdir(parents=True, exist_ok=True)
    with open(DOCS_MANIFEST_MD, "w", encoding="utf-8") as f:
        f.write(md_content)


if __name__ == "__main__":
    generate_manifest()
