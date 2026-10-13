# 📦 BÁO CÁO XUẤT DỮ LIỆU LEGAL CHUNKS (TASK 4.3)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Tệp dữ liệu chính thức**: `/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/03_chunks/legal_chunks.jsonl`  
> **Mục đích**: Nguồn dữ liệu thống nhất (Single Source of Truth) cho Dense Retrieval (Qdrant) và Sparse Retrieval (BM25).

---

## 🎯 1. Chỉ Số Tổng Quan & Nghiệm Thu

| Tiêu chuẩn kiểm toán | Kết quả thực nghiệm | Tiêu chí nghiệm thu | Trạng thái |
|:---|:---:|:---:|:---:|
| **Tổng số Điều luật đầu vào** | **1,502 Điều** | 1.502 Điều | **PASS** |
| **Tổng số Chunks sinh ra** | **1,802 chunks** | Tham khảo: ~1.500 - 2.500 | **TỐI ƯU** |
| **Hệ số mở rộng trung bình** | **1.2 chunks/Điều** | 1.0 – 2.0 | **TỐI ƯU** |
| **Tỷ lệ bảo toàn từ vựng (Word Recall)** | **100.0%** | 100.0% (Zero Information Loss) | **HOÀN HẢO** |
| **Số Điều luật bị sót từ** | **0 Điều** | 0 Điều | **PASS** |
| **Cơ chế ghi file** | **Atomic Write (`.tmp` -> replace)** | An toàn tuyệt đối | **PASS** |
| **Độ dài Token lớn nhất** | **970 tokens** | $\le 8.192$ tokens (BGE-M3 limit) | **AN TOÀN** |

---

## 📊 2. Phân Bố Theo Cấp Độ Phân Tách (`chunk_level`)

| Cấp phân tách | Định danh | Số Chunks | Tỷ lệ (%) | Ý nghĩa |
|:---|:---:|:---:|:---:|:---|
| **Cấp 1: Toàn Điều** | `article` | **1,404** | **77.91%** | Giữ nguyên vẹn 100% ngữ cảnh toàn văn Điều. |
| **Cấp 2: Nhóm Khoản** | `clause_group` | **300** | **16.65%** | Gom các Khoản liền kề có liên hệ chặt chẽ. |
| **Cấp 3: Nhóm Điểm** | `point_group` | **85** | **4.72%** | Khoản dài được gom theo Điểm kèm câu dẫn nhập. |
| **Cấp 4: Fallback Câu/Đoạn** | `sentence_fallback` | **13** | **0.72%** | Phân tách an toàn tại ranh giới đoạn văn. |

---

## 📈 3. Thống Kê Độ Dài Token (`BAAI/bge-m3`)

- **Min Token**: **98 tokens**
- **Max Token**: **970 tokens**
- **Mean Token**: **354.5 tokens**
- **Median Token**: **309.5 tokens**
- **95th Percentile**: **659.0 tokens**
- **99th Percentile**: **780.9 tokens**

### Phân Bố Tần Suất Token Bins:
- `< 200 tokens`: **287 chunks** (15.9%)
- `200 - 399 tokens`: **890 chunks** (49.4%)
- `400 - 599 tokens`: **481 chunks** (26.7%)
- `600 - 800 tokens`: **138 chunks** (7.7%)
- `> 800 tokens`: **6 chunks** (0.3%)

---

## 🛡️ 4. Tính Đồng Bộ Với Vector DB Qdrant & BM25

Tất cả các chunks trong file `legal_chunks.jsonl` có đầy đủ:
1. Trường văn bản tìm kiếm ngữ nghĩa: `chunk_text` (bao gồm đầy đủ Context Header + Nội dung hoàn chỉnh).
2. Trường tìm kiếm từ khóa BM25: `chunk_text` và `chunk_header`.
3. Trường payload lọc cứng cho Qdrant: `law_id`, `domain`, `article_number`, `clause_ids`, `point_ids`, `status`, `is_annex`.
