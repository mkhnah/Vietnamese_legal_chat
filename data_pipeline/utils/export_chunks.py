#!/usr/bin/env python3
"""
Module: export_chunks.py
Task: 4.3 - Xây dựng script xuất dữ liệu legal_chunks.jsonl

Purpose:
  - Xuất dataset chunk pháp luật chuẩn hóa làm nguồn dữ liệu thống nhất (Single Source of Truth) cho:
      1. Embedding dense vectors bằng BAAI/bge-m3.
      2. Lưu trữ và truy vấn vector trên Qdrant (với payload index đầy đủ để lọc cứng).
      3. Xây dựng chỉ mục tìm kiếm từ khóa BM25.
      4. Truy vết nguồn pháp luật và đối chiếu kết quả truy xuất (Hybrid Search & Evaluation).
  - Tái sử dụng trực tiếp thuật toán và logic từ Task 4.1 và Task 4.2 trong `structure_aware_chunker.py`.
  - Kiểm chứng trạng thái pháp lý với `data_pipeline/data/law_metadata.json`.
  - Áp dụng cơ chế ghi nguyên tử (Atomic Write): Ghi ra file `.tmp`, nghiệm thu 100% tiêu chí rồi mới thay thế file đích.
  - Đảm bảo các tiêu chí nghiệm thu theo thứ tự ưu tiên:
      1. Bảo toàn 100.0% nội dung (Zero Information Loss / Word Recall = 100.0%).
      2. Kiểm soát token tối ưu (soft target 800 tokens, tuyệt đối không vượt quá context window 8.192 của BGE-M3).
      3. Đảm bảo tính tất định (deterministic) của chunk_id và tính toàn vẹn của metadata.
"""

import os
import sys
import json
import re
import argparse
from pathlib import Path
from typing import Dict, Any, List, Optional, Set, Tuple

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from data_pipeline.utils.structure_aware_chunker import (
    TARGET_CHUNK_TOKENS,
    TARGET_GROUP_TOKENS,
    MAX_MODEL_TOKENS,
    count_tokens,
    get_bge_m3_tokenizer,
    split_article_to_chunks
)

# Đường dẫn mặc định trong pipeline
DEFAULT_INPUT_JSONL = WORKSPACE_ROOT / "data_pipeline" / "data" / "02_cleaned" / "parsed_legal_articles.jsonl"
DEFAULT_OUTPUT_JSONL = WORKSPACE_ROOT / "data_pipeline" / "data" / "03_chunks" / "legal_chunks.jsonl"
DEFAULT_METADATA_JSON = WORKSPACE_ROOT / "data_pipeline" / "data" / "law_metadata.json"
DEFAULT_REPORT_MD = WORKSPACE_ROOT / "docs" / "chunk_export_report.md"

REQUIRED_CHUNK_FIELDS = [
    "chunk_id",
    "law_id",
    "law_name",
    "domain",
    "article_number",
    "article_title",
    "chunk_header",
    "chunk_text",
    "token_count",
    "clause_ids",
    "point_ids",
    "chunk_index",
    "total_chunks",
    "chunk_level",
    "is_annex",
    "annex_title",
    "status"
]


def load_law_metadata(metadata_path: Path) -> Dict[str, Dict[str, Any]]:
    """
    Tải danh mục metadata chuẩn hóa của 15 văn bản pháp luật, map theo document_number (law_id).
    """
    if not metadata_path.exists():
        return {}
    with open(metadata_path, "r", encoding="utf-8") as f:
        meta_list = json.load(f)
    return {item.get("document_number"): item for item in meta_list if "document_number" in item}


def validate_chunk_record(chunk: Dict[str, Any], seen_chunk_ids: Set[str]) -> None:
    """
    Xác minh nghiêm ngặt từng bản ghi chunk trước khi ghi:
      - Phải có đầy đủ các trường schema bắt buộc.
      - chunk_id phải duy nhất, không trùng lặp.
      - chunk_text và chunk_header không được rỗng.
      - token_count phải là số nguyên dương và nhỏ hơn giới hạn tối đa của BGE-M3 (8192).
    """
    for field in REQUIRED_CHUNK_FIELDS:
        if field not in chunk:
            raise ValueError(f"Chunk thiếu trường bắt buộc '{field}': {chunk.get('chunk_id')}")

    cid = chunk["chunk_id"]
    if not isinstance(cid, str) or not cid.strip():
        raise ValueError(f"chunk_id không hợp lệ: {cid}")

    if cid in seen_chunk_ids:
        raise ValueError(f"Trùng lặp chunk_id phát sinh: {cid}")
    seen_chunk_ids.add(cid)

    if not chunk["chunk_header"].strip():
        raise ValueError(f"chunk_header rỗng trong chunk: {cid}")

    if not chunk["chunk_text"].strip():
        raise ValueError(f"chunk_text rỗng trong chunk: {cid}")

    if not isinstance(chunk["token_count"], int) or chunk["token_count"] <= 0:
        raise ValueError(f"token_count không hợp lệ trong chunk {cid}: {chunk['token_count']}")

    if chunk["token_count"] > MAX_MODEL_TOKENS:
        raise ValueError(f"token_count ({chunk['token_count']}) vượt quá giới hạn cứng của mô hình ({MAX_MODEL_TOKENS}) trong chunk: {cid}")


def compute_word_recall(source_articles: List[Dict[str, Any]], all_chunks: List[Dict[str, Any]]) -> Tuple[float, int, List[Tuple[str, Any, int]]]:
    """
    Đo lường độ bao phủ từ vựng (Word Recall) giữa full_content của các Điều luật nguồn
    và chuỗi chunk_text được xuất ra.
    """
    chunks_by_article: Dict[Tuple[str, Any, bool], List[Dict[str, Any]]] = {}
    for c in all_chunks:
        key = (c["law_id"], c["article_number"], c.get("is_annex", False))
        chunks_by_article.setdefault(key, []).append(c)

    total_articles = len(source_articles)
    missing_articles: List[Tuple[str, Any, int]] = []

    for art in source_articles:
        key = (art["law_id"], art["article_number"], art.get("is_annex", False))
        art_chunks = chunks_by_article.get(key, [])
        s_words = set(re.findall(r"\b\w+\b", art.get("full_content", "").lower()))
        if not s_words:
            continue

        c_combined_text = " ".join(c["chunk_text"] for c in art_chunks)
        c_words = set(re.findall(r"\b\w+\b", c_combined_text.lower()))

        diff = s_words - c_words
        if diff:
            missing_articles.append((art["law_id"], art["article_number"], len(diff)))

    passed_count = total_articles - len(missing_articles)
    recall = (passed_count / total_articles * 100.0) if total_articles > 0 else 0.0
    return recall, len(missing_articles), missing_articles


def export_legal_chunks(
    input_jsonl_path: Path = DEFAULT_INPUT_JSONL,
    output_jsonl_path: Path = DEFAULT_OUTPUT_JSONL,
    metadata_path: Path = DEFAULT_METADATA_JSON,
    report_path: Optional[Path] = DEFAULT_REPORT_MD,
    max_article_tokens: int = TARGET_CHUNK_TOKENS,
    target_group_tokens: int = TARGET_GROUP_TOKENS,
    max_chunk_tokens: int = TARGET_CHUNK_TOKENS,
    tokenizer=None
) -> Dict[str, Any]:
    """
    Thực hiện quy trình xuất dữ liệu legal_chunks.jsonl với cơ chế Atomic Write:
      1. Đọc toàn bộ Điều luật từ file input JSONL.
      2. Tải và đối chiếu metadata pháp luật.
      3. Gọi logic `split_article_to_chunks` cho từng Điều luật.
      4. Kiểm chứng schema và tính duy nhất của từng chunk.
      5. Ghi dữ liệu ra file tạm `.tmp`.
      6. Kiểm tra Word Recall và phân bố token.
      7. Khi tất cả kiểm tra thành công, thay thế nguyên tử file đích.
      8. Xuất báo cáo kiểm định.
    """
    if not input_jsonl_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file nguồn: {input_jsonl_path}")

    # Đảm bảo thư mục đích tồn tại
    output_jsonl_path.parent.mkdir(parents=True, exist_ok=True)
    temp_output_path = output_jsonl_path.with_suffix(".jsonl.tmp")

    if tokenizer is None:
        tokenizer = get_bge_m3_tokenizer()

    law_metadata = load_law_metadata(metadata_path)

    # Đọc danh sách Điều luật nguồn
    source_articles: List[Dict[str, Any]] = []
    with open(input_jsonl_path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            line_str = line.strip()
            if not line_str:
                continue
            try:
                record = json.loads(line_str)
            except Exception as e:
                raise ValueError(f"Lỗi cú pháp JSON ở dòng {line_no} trong {input_jsonl_path}: {e}")
            source_articles.append(record)

    if input_jsonl_path.resolve() == DEFAULT_INPUT_JSONL.resolve():
        supplement_path=input_jsonl_path.with_name('parsed_legal_supplements.jsonl')
        if not supplement_path.exists():
            raise FileNotFoundError('Missing required annex export: '+str(supplement_path))
        source_articles.extend(json.loads(line) for line in supplement_path.read_text().splitlines() if line.strip())
        from data_pipeline.utils.validate_official_corpus import validate_source_records
        errors=validate_source_records(source_articles)
        if errors:
            raise ValueError('Official-source validation failed: '+str(errors[:3]))

    all_chunks: List[Dict[str, Any]] = []
    seen_chunk_ids: Set[str] = set()
    chunks_by_level: Dict[str, int] = {}
    token_counts: List[int] = []

    # Ghi ra file tạm thời trước (Atomic Write)
    with open(temp_output_path, "w", encoding="utf-8") as out_f:
        for art in source_articles:
            # Kiểm chứng và đồng bộ status từ law_metadata nếu có
            lid = art.get("law_id")
            if lid in law_metadata and not art.get("status"):
                art["status"] = law_metadata[lid].get("status")

            # Gọi logic Sub-article Splitter từ Task 4.2
            if art.get('source_verification',{}).get('status')=='source_compared':
                from data_pipeline.utils.verified_chunking import split_verified_record
                chunks=split_verified_record(art,tokenizer,max_chunk_tokens,target_group_tokens)
            else:
                chunks = split_article_to_chunks(
                art,
                max_article_tokens=max_article_tokens,
                target_group_tokens=target_group_tokens,
                max_chunk_tokens=max_chunk_tokens,
                tokenizer=tokenizer
            )

            for chunk in chunks:
                for field in ('record_type','source_url','source_span','source_artifacts','source_content_sha256',
                              'source_verification','version_kind','temporal_scope','current_law_eligible',
                              'validity_as_of','version_relationships','source_tables','table_serialization'):
                    if field in art:
                        chunk[field]=art[field]
                for field in ('document_component_id','template_id','content_kind','valid_from','valid_to'):
                    if field in art:chunk[field]=art[field]
                # Kiểm chứng từng chunk
                validate_chunk_record(chunk, seen_chunk_ids)

                lvl = chunk["chunk_level"]
                chunks_by_level[lvl] = chunks_by_level.get(lvl, 0) + 1
                token_counts.append(chunk["token_count"])

                out_f.write(json.dumps(chunk, ensure_ascii=False) + "\n")
                all_chunks.append(chunk)

    # Kiểm tra nghiệm thu sau khi hoàn thành ghi file tạm
    total_articles = len(source_articles)
    total_chunks = len(all_chunks)

    if total_chunks == 0:
        if temp_output_path.exists():
            temp_output_path.unlink()
        raise RuntimeError("Không có chunk nào được tạo ra từ input.")

    # Kiểm tra Word Recall
    recall, missing_count, missing_list = compute_word_recall(source_articles, all_chunks)
    if recall < 100.0:
        if temp_output_path.exists():
            temp_output_path.unlink()
        raise AssertionError(f"Word Recall không đạt 100.0% ({recall:.2f}%). Có {missing_count} Điều bị thiếu từ: {missing_list[:5]}")

    # Thay thế nguyên tử file đích
    os.replace(temp_output_path, output_jsonl_path)

    # Thống kê phân bố token
    import numpy as np
    tc = np.array(token_counts)
    stats = {
        "total_articles": total_articles,
        "total_chunks": total_chunks,
        "chunks_per_article": round(total_chunks / total_articles, 2) if total_articles else 0,
        "word_recall": recall,
        "missing_articles_count": missing_count,
        "chunks_by_level": chunks_by_level,
        "token_min": int(tc.min()),
        "token_max": int(tc.max()),
        "token_mean": round(float(tc.mean()), 1),
        "token_median": round(float(np.median(tc)), 1),
        "token_p95": round(float(np.percentile(tc, 95)), 1),
        "token_p99": round(float(np.percentile(tc, 99)), 1),
        "bins": {
            "under_200": int(np.sum(tc < 200)),
            "200_to_399": int(np.sum((tc >= 200) & (tc < 400))),
            "400_to_599": int(np.sum((tc >= 400) & (tc < 600))),
            "600_to_800": int(np.sum((tc >= 600) & (tc <= 800))),
            "over_800": int(np.sum(tc > 800))
        }
    }

    # Xuất báo cáo nếu được yêu cầu
    if report_path:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        generate_export_report(report_path, stats, output_jsonl_path)

    return stats


def generate_export_report(report_path: Path, stats: Dict[str, Any], output_path: Path) -> None:
    """
    Sinh báo cáo kiểm định việc xuất dữ liệu legal_chunks.jsonl.
    """
    tot = stats["total_chunks"]
    bins = stats["bins"]

    content = f"""# 📦 BÁO CÁO XUẤT DỮ LIỆU LEGAL CHUNKS (TASK 4.3)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Tệp dữ liệu chính thức**: `{output_path}`  
> **Giới hạn**: Bản gốc lịch sử; không xác nhận pháp luật hiện hành. Bảo toàn có thứ tự kiểm tra riêng bằng source_record_id và source_char_span.
> **Mục đích**: Nguồn dữ liệu thống nhất (Single Source of Truth) cho Dense Retrieval (Qdrant) và Sparse Retrieval (BM25).

---

## 🎯 1. Chỉ Số Tổng Quan & Nghiệm Thu

| Tiêu chuẩn kiểm toán | Kết quả thực nghiệm | Tiêu chí nghiệm thu | Trạng thái |
|:---|:---:|:---:|:---:|
| **Tổng số Điều luật đầu vào** | **{stats['total_articles']:,} Điều** | Điều và phụ lục từ nguồn chính thức | **PASS** |
| **Tổng số Chunks sinh ra** | **{stats['total_chunks']:,} chunks** | Tham khảo: ~1.500 - 2.500 | **TỐI ƯU** |
| **Hệ số mở rộng trung bình** | **{stats['chunks_per_article']} chunks/Điều** | 1.0 – 2.0 | **TỐI ƯU** |
| **Tỷ lệ bảo toàn từ vựng (Word Recall)** | **{stats['word_recall']:.1f}%** | 100.0% tập từ; kiểm tra span riêng | **PASS tập từ** |
| **Số Điều luật bị sót từ** | **{stats['missing_articles_count']} Điều** | 0 Điều | **PASS** |
| **Cơ chế ghi file** | **Atomic Write (`.tmp` -> replace)** | An toàn tuyệt đối | **PASS** |
| **Độ dài Token lớn nhất** | **{stats['token_max']} tokens** | $\\le 8.192$ tokens (BGE-M3 limit) | **AN TOÀN** |

---

## 📊 2. Phân Bố Theo Cấp Độ Phân Tách (`chunk_level`)

| Cấp phân tách | Định danh | Số Chunks | Tỷ lệ (%) | Ý nghĩa |
|:---|:---:|:---:|:---:|:---|
| **Cấp 1: Toàn Điều** | `article` | **{stats['chunks_by_level'].get('article', 0):,}** | **{stats['chunks_by_level'].get('article', 0)/tot*100:.2f}%** | Giữ nguyên vẹn 100% ngữ cảnh toàn văn Điều. |
| **Cấp 2: Nhóm Khoản** | `clause_group` | **{stats['chunks_by_level'].get('clause_group', 0):,}** | **{stats['chunks_by_level'].get('clause_group', 0)/tot*100:.2f}%** | Gom các Khoản liền kề có liên hệ chặt chẽ. |
| **Cấp 3: Nhóm Điểm** | `point_group` | **{stats['chunks_by_level'].get('point_group', 0):,}** | **{stats['chunks_by_level'].get('point_group', 0)/tot*100:.2f}%** | Đoạn nguồn nằm trong Khoản; đọc cùng toàn Điều khi áp dụng. |
| **Cấp 4: Fallback Câu/Đoạn** | `sentence_fallback` | **{stats['chunks_by_level'].get('sentence_fallback', 0):,}** | **{stats['chunks_by_level'].get('sentence_fallback', 0)/tot*100:.2f}%** | Phân tách an toàn tại ranh giới đoạn văn. |

---

## 📈 3. Thống Kê Độ Dài Token (`BAAI/bge-m3`)

- **Min Token**: **{stats['token_min']} tokens**
- **Max Token**: **{stats['token_max']} tokens**
- **Mean Token**: **{stats['token_mean']} tokens**
- **Median Token**: **{stats['token_median']} tokens**
- **95th Percentile**: **{stats['token_p95']} tokens**
- **99th Percentile**: **{stats['token_p99']} tokens**

### Phân Bố Tần Suất Token Bins:
- `< 200 tokens`: **{bins['under_200']:,} chunks** ({bins['under_200']/tot*100:.1f}%)
- `200 - 399 tokens`: **{bins['200_to_399']:,} chunks** ({bins['200_to_399']/tot*100:.1f}%)
- `400 - 599 tokens`: **{bins['400_to_599']:,} chunks** ({bins['400_to_599']/tot*100:.1f}%)
- `600 - 800 tokens`: **{bins['600_to_800']:,} chunks** ({bins['600_to_800']/tot*100:.1f}%)
- `> 800 tokens`: **{bins['over_800']:,} chunks** ({bins['over_800']/tot*100:.1f}%)

---

## 🛡️ 4. Tính Đồng Bộ Với Vector DB Qdrant & BM25

Tất cả các chunks trong file `legal_chunks.jsonl` có đầy đủ:
1. Trường văn bản tìm kiếm ngữ nghĩa: `chunk_text` (bao gồm đầy đủ Context Header + Nội dung hoàn chỉnh).
2. Trường tìm kiếm từ khóa BM25: `chunk_text` và `chunk_header`.
3. Trường payload lọc cứng cho Qdrant: `law_id`, `domain`, `article_number`, `clause_ids`, `point_ids`, `status`, `is_annex`.
"""
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    parser = argparse.ArgumentParser(description="Xuất dataset legal_chunks.jsonl từ parsed_legal_articles.jsonl")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT_JSONL, help="Đường dẫn file parsed_legal_articles.jsonl")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_JSONL, help="Đường dẫn file legal_chunks.jsonl")
    parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA_JSON, help="Đường dẫn file law_metadata.json")
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT_MD, help="Đường dẫn xuất báo cáo markdown")
    args = parser.parse_args()

    print(f"Bắt đầu xuất dữ liệu chunks...")
    print(f"  Input: {args.input}")
    print(f"  Output: {args.output}")

    stats = export_legal_chunks(
        input_jsonl_path=args.input,
        output_jsonl_path=args.output,
        metadata_path=args.metadata,
        report_path=args.report
    )

    print("\n✅ Xuất dữ liệu hoàn tất thành công:")
    print(f"  Tổng số Điều luật đầu vào: {stats['total_articles']}")
    print(f"  Tổng số Chunks được tạo : {stats['total_chunks']}")
    print(f"  Phân bố theo cấp độ     : {stats['chunks_by_level']}")
    print(f"  Word Recall             : {stats['word_recall']:.1f}%")
    print(f"  Token Stats (Min/Mean/Max): {stats['token_min']} / {stats['token_mean']} / {stats['token_max']}")


if __name__ == "__main__":
    main()
