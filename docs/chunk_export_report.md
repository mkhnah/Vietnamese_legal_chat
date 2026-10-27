# 📦 BÁO CÁO XUẤT DỮ LIỆU LEGAL CHUNKS (TASK 4.3)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Tệp dữ liệu chính thức**: `/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/03_chunks/legal_chunks.jsonl`  
> **Giới hạn**: Bản gốc lịch sử; không xác nhận pháp luật hiện hành. Bảo toàn có thứ tự kiểm tra riêng bằng source_record_id và source_char_span.
> **Mục đích**: Nguồn dữ liệu thống nhất (Single Source of Truth) cho Dense Retrieval (Qdrant) và Sparse Retrieval (BM25).

---

## 🎯 1. Chỉ Số Tổng Quan & Nghiệm Thu

| Tiêu chuẩn kiểm toán | Kết quả thực nghiệm | Tiêu chí nghiệm thu | Trạng thái |
|:---|:---:|:---:|:---:|
| **Tổng số Điều luật đầu vào** | **1,545 Điều** | Điều và phụ lục từ nguồn chính thức | **PASS** |
| **Tổng số Chunks sinh ra** | **1,815 chunks** | Tham khảo: ~1.500 - 2.500 | **TỐI ƯU** |
| **Hệ số mở rộng trung bình** | **1.17 chunks/Điều** | 1.0 – 2.0 | **TỐI ƯU** |
| **Tỷ lệ bảo toàn từ vựng (Word Recall)** | **100.0%** | 100.0% tập từ; kiểm tra span riêng | **PASS tập từ** |
| **Số Điều luật bị sót từ** | **0 Điều** | 0 Điều | **PASS** |
| **Cơ chế ghi file** | **Atomic Write (`.tmp` -> replace)** | An toàn tuyệt đối | **PASS** |
| **Độ dài Token lớn nhất** | **800 tokens** | $\le 8.192$ tokens (BGE-M3 limit) | **AN TOÀN** |

---

## 📊 2. Phân Bố Theo Cấp Độ Phân Tách (`chunk_level`)

| Cấp phân tách | Định danh | Số Chunks | Tỷ lệ (%) | Ý nghĩa |
|:---|:---:|:---:|:---:|:---|
| **Cấp 1: Toàn Điều** | `article` | **1,442** | **79.45%** | Giữ nguyên vẹn 100% ngữ cảnh toàn văn Điều. |
| **Cấp 2: Nhóm Khoản** | `clause_group` | **235** | **12.95%** | Gom các Khoản liền kề có liên hệ chặt chẽ. |
| **Cấp 3: Nhóm Điểm** | `point_group` | **97** | **5.34%** | Đoạn nguồn nằm trong Khoản; đọc cùng toàn Điều khi áp dụng. |
| **Cấp 4: Fallback Câu/Đoạn** | `sentence_fallback` | **41** | **2.26%** | Phân tách an toàn tại ranh giới đoạn văn. |

---

## 📈 3. Thống Kê Độ Dài Token (`BAAI/bge-m3`)

- **Min Token**: **65 tokens**
- **Max Token**: **800 tokens**
- **Mean Token**: **341.4 tokens**
- **Median Token**: **299.0 tokens**
- **95th Percentile**: **600.0 tokens**
- **99th Percentile**: **736.4 tokens**

### Phân Bố Tần Suất Token Bins:
- `< 200 tokens`: **429 chunks** (23.6%)
- `200 - 399 tokens`: **787 chunks** (43.4%)
- `400 - 599 tokens`: **498 chunks** (27.4%)
- `600 - 800 tokens`: **101 chunks** (5.6%)
- `> 800 tokens`: **0 chunks** (0.0%)

---

## 🛡️ 4. Tính Đồng Bộ Với Vector DB Qdrant & BM25

Tất cả các chunks trong file `legal_chunks.jsonl` có đầy đủ:
1. Trường văn bản tìm kiếm ngữ nghĩa: `chunk_text` (bao gồm đầy đủ Context Header + Nội dung hoàn chỉnh).
2. Trường tìm kiếm từ khóa BM25: `chunk_text` và `chunk_header`.
3. Trường payload lọc cứng cho Qdrant: `law_id`, `domain`, `article_number`, `clause_ids`, `point_ids`, `status`, `is_annex`.
