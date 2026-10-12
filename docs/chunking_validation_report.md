# 🛡️ BÁO CÁO KIỂM TOÁN THUẬT TOÁN STRUCTURE-AWARE CHUNKING (TASK 4.2)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Module**: `data_pipeline/utils/structure_aware_chunker.py` & `backend/src/splitter.py`  
> **Căn cứ nghiệm thu**: 100% chunks tiêm Context Header chuẩn hóa, đo token bằng tokenizer `BAAI/bge-m3`, bảo toàn 100.0% Word Recall (Zero Information Loss), phân cấp 4 tầng thích ứng ngữ cảnh.

---

## 🔬 1. Tổng Quan Kiến Trúc Phân Tách 4 Cấp (Hierarchical Splitting Strategy)

Thuật toán Sub-article Splitter được thiết kế để phân đoạn 1.502 Điều luật trong corpus 15 văn bản pháp luật thành các đơn vị thông tin tối ưu cho mô hình Embedding Dense Vector (`BAAI/bge-m3`) và Sparse Search (BM25) mà không phá vỡ ranh giới ngữ nghĩa và hình thức văn bản quy phạm pháp luật.

```mermaid
flowchart TD
    A["Bản ghi Điều luật (parsed_legal_articles.jsonl)"] --> B{"Đo token chunk_text\n(đã tiêm Context Header)"}
    B -- "<= 800 tokens" --> C["CẤP 1: article\n(Giữ nguyên toàn bộ Điều thành 1 chunk)"]
    B -- "> 800 tokens" --> D{"Điều có Khoản (clauses)\nvà độ bao phủ >= 90%?"}
    D -- "Không / Liền khối / Khuyết Khoản" --> E["Cơ chế tái phân đoạn\nsegment_full_content_into_clauses"]
    E --> F{"Phân đoạn được\nKhoản mới?"}
    F -- "Không" --> G["CẤP 4: sentence_fallback\n(Tách ranh giới đoạn / câu an toàn)"]
    F -- "Có" --> H["Xử lý từng Khoản"]
    D -- "Có" --> H
    H --> I{"Độ dài Khoản con\n<= 800 tokens?"}
    I -- "Đúng" --> J["Gom nhóm Khoản liền kề\n(tổng <= 600-800 tokens)"]
    J --> K["CẤP 2: clause_group"]
    I -- "Sai (> 800 tokens)" --> L{"Khoản có danh sách Điểm\n(points)?"}
    L -- "Có" --> M["Gom nhóm Điểm liền kề\n(kèm clause_intro lặp lại)"]
    M --> N["CẤP 3: point_group"]
    L -- "Không / Điểm đơn lẻ > 800" --> G
```

### 4 Nguyên Tắc Kỹ Thuật Bắt Buộc:
1. **Đo Token Trên Hoàn Chỉnh `chunk_text`**: Đo lường bằng chính tokenizer của `BAAI/bge-m3` sau khi đã tiêm Context Header. Header trung bình chiếm ~127 tokens; việc đo trên toàn bộ văn bản đầu ra ngăn ngừa triệt để hiện tượng tràn context window.
2. **Soft Target 800 Tokens Tối Ưu Biểu Diễn Ngữ Nghĩa**: Ngưỡng 800 tokens là soft target cho dense vector biểu diễn chính xác trọng tâm pháp lý, phân biệt với giới hạn cứng tối đa của mô hình (8.192 tokens của BGE-M3).
3. **Bảo Toàn Phần Dẫn Nhập (Intro / Preamble Preservation)**:
   - Phần mở đầu Điều luật (trước Khoản 1) được giữ ở chunk đầu tiên.
   - Khi tách theo nhóm Điểm (Cấp 3), câu dẫn nhập của Khoản được sao chép ở đầu mỗi chunk con, gắn metadata `clause_intro` và `is_intro_replicated: True`. Tuyệt đối không đánh số lại Điểm (giữ nguyên a, b, c).
4. **Phân Tách Rạch Ròi Văn Bản & Payload Qdrant**: Chuỗi `chunk_text` dùng cho Embedding & BM25; các thuộc tính lọc cứng (`law_id`, `domain`, `article_number`, `clause_ids`, `point_ids`, `status`, `is_annex`) được lưu thành trường có cấu trúc sẵn sàng cho Qdrant Payload Indexing.

---

## 📊 2. Kết Quả Kiểm Toán Thực Nghiệm Toàn Corpus (1.502 Điều Luật)

Kiểm toán được thực hiện trực tiếp trên toàn bộ **1.502 Điều luật** từ file `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`.

### 2.1. Thống Kê Tổng Thể
| Chỉ số kiểm toán | Giá trị thực nghiệm | Tiêu chuẩn nghiệm thu | Đánh giá |
|:---|:---:|:---:|:---:|
| **Tổng số Điều luật đầu vào** | **1.502 Điều** | 1.502 Điều (Task 3.4 & 3.5) | **PASS** |
| **Tổng số Chunks sinh ra** | **1.802 chunks** | 1.500 – 2.500 chunks | **TỐI ƯU** |
| **Hệ số mở rộng trung bình** | **1.20 chunks / Điều** | 1.0 – 2.0 | **TỐI ƯU** |
| **Tỷ lệ bảo toàn từ vựng (Word Recall)** | **100.0%** | $\ge 100.0\%$ (Zero Loss) | **XUẤT SẮC** |
| **Số Điều luật bị sót từ** | **0 / 1.502** | 0 Điều | **HOÀN HẢO** |
| **Chunk bị cắt cụt giữa câu / giữa từ** | **0 / 1.802** | 0 chunk | **PASS** |

### 2.2. Phân Bố Chunks Theo Cấp Độ Phân Tách
| Cấp độ phân tách | Định danh (`chunk_level`) | Số lượng chunks | Tỷ lệ (%) | Ý nghĩa kỹ thuật |
|:---|:---:|:---:|:---:|:---|
| **Cấp 1: Toàn Điều** | `article` | **1.404** | **77.91%** | Điều ngắn/vừa $\le 800$ tokens được giữ nguyên vẹn 100% ngữ cảnh toàn văn Điều. |
| **Cấp 2: Nhóm Khoản** | `clause_group` | **300** | **16.65%** | Gom các Khoản liền kề có liên hệ chặt chẽ $\le 600 - 800$ tokens. |
| **Cấp 3: Nhóm Điểm** | `point_group` | **85** | **4.72%** | Khoản liệt kê nhiều Điểm được chia thành các nhóm Điểm kèm câu dẫn nhập. |
| **Cấp 4: Fallback Câu/Đoạn** | `sentence_fallback` | **13** | **0.72%** | Điểm hoặc khối văn bản đặc biệt dài được ngắt an toàn tại ranh giới đoạn văn. |
| **TỔNG CỘNG** | — | **1.802** | **100.0%** | Phân tầng cấu trúc pháp lý tự nhiên, tỷ lệ fallback cực thấp (< 1%). |

---

## 📈 3. Phân Bố Độ Dài Token (`BAAI/bge-m3`)

Mọi phép đo token được tính trên toàn bộ chuỗi `chunk_text` hoàn chỉnh (Context Header + Nội dung).

### 3.1. Các Chỉ Số Thống Kê Mô Tả
- **Min Token**: **98 tokens** (Điều quy định ngắn gọn, ví dụ hiệu lực thi hành kèm Header đầy đủ).
- **Max Token**: **970 tokens** (Phụ lục mẫu quyết định trong NĐ 145/2020 gồm các dòng chấm biểu mẫu).
- **Mean Token**: **354.5 tokens** (Rất lý tưởng cho mô hình BAAI/bge-m3).
- **Median Token**: **309.5 tokens**.
- **95th Percentile**: **659.0 tokens**.
- **99th Percentile**: **780.9 tokens** (99% chunks nằm dưới ngưỡng 781 tokens).

### 3.2. Biểu Đồ Tần Suất Độ Dài Token (Histogram Bins)
```text
  Độ dài Token     Số Chunks   Tỷ lệ (%)    Phân bố trực quan
  --------------------------------------------------------------------------------
  < 200 tokens        287       15.9%       ████████
  200 - 399 tokens    890       49.4%       █████████████████████████
  400 - 599 tokens    481       26.7%       █████████████
  600 - 800 tokens    138        7.7%       ████
  > 800 tokens          6        0.3%       ▍ (Thuộc biểu mẫu Phụ lục, max 970 << 8192)
  --------------------------------------------------------------------------------
  TỔNG CỘNG         1.802      100.0%       Tập trung cao độ tại khoảng 200 - 600 tokens
```

---

## 📚 4. Thống Kê Chi Tiết Từng Văn Bản Pháp Luật Trong Corpus

| STT | Số hiệu văn bản | Lĩnh vực | Số Điều | Số Chunks | Cấp 1 (art) | Cấp 2 (cg) | Cấp 3 (pg) | Cấp 4 (fb) | Token TB | Token Max |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `08/2021/TT-BGDĐT` | `education` | 4 | 4 | 4 | 0 | 0 | 0 | 151.2 | 184 |
| 2 | `10/2016/TT-BGDĐT` | `education` | 24 | 30 | 23 | 7 | 0 | 0 | 429.1 | 704 |
| 3 | `34/2018/QH14` | `education` | 3 | 73 | 2 | 20 | 46 | 5 | 528.1 | 932 |
| 4 | `43/2019/QH14` | `education` | 115 | 116 | 114 | 2 | 0 | 0 | 302.3 | 724 |
| 5 | `81/2021/NĐ-CP` | `education` | 34 | 61 | 22 | 30 | 9 | 0 | 519.2 | 795 |
| 6 | `97/2023/NĐ-CP` | `education` | 3 | 11 | 2 | 3 | 6 | 0 | 431.2 | 642 |
| 7 | `25/2018/TT-BCT` | `housing` | 2 | 4 | 1 | 3 | 0 | 0 | 444.5 | 598 |
| 8 | `2699/QĐ-BCT` | `housing` | 2 | 2 | 2 | 0 | 0 | 0 | 154.5 | 211 |
| 9 | `27/2023/QH15` | `housing` | 198 | 257 | 167 | 79 | 11 | 0 | 461.2 | 798 |
| 10 | `91/2015/QH13` | `housing` | 689 | 689 | 689 | 0 | 0 | 0 | 252.1 | 755 |
| 11 | `12/2022/NĐ-CP` | `labor` | 50 | 130 | 41 | 87 | 2 | 0 | 468.3 | 786 |
| 12 | `145/2020/NĐ-CP` | `labor` | 154 | 191 | 109 | 63 | 11 | 8 | 455.2 | 970 |
| 13 | `38/2022/NĐ-CP` | `labor` | 5 | 5 | 5 | 0 | 0 | 0 | 349.8 | 529 |
| 14 | `45/2019/QH14` | `labor` | 220 | 224 | 218 | 6 | 0 | 0 | 309.8 | 798 |
| 15 | `74/2024/NĐ-CP` | `labor` | 5 | 5 | 5 | 0 | 0 | 0 | 381.8 | 553 |
| — | **TOÀN CORPUS** | **3 Lĩnh vực** | **1.502** | **1.802** | **1.404** | **300** | **85** | **13** | **354.5** | **970** |

---

## 🔍 5. Kiểm Toán Các Tình Huống Biên & Cơ Chế Xử Lý Ngoại Lệ

### 5.1. Xử Lý Điều Luật Sửa Đổi Phức Tạp (Điều 219 BLLD 2019)
- **Đặc điểm**: Điều 219 sửa đổi đồng thời nhiều luật khác (Luật BHXH 2014, Bộ luật Tố tụng Dân sự 2015) với các cấu trúc Điều/Khoản trích dẫn lồng nhau, tổng cộng 1.653 từ (~2.100 tokens).
- **Giải pháp**: Tích hợp hàm `segment_full_content_into_clauses(full_content)` tự động phát hiện độ bao phủ nội dung của AST; phân đoạn trực tiếp thành **4 chunks** thuộc cấp `clause_group`:
  * Chunk 1: `labor_45_2019_qh14_art219_c1` (530 tokens) - Sửa đổi Điều 54 Luật BHXH.
  * Chunk 2: `labor_45_2019_qh14_art219_c2_4` (471 tokens) - Quy định về tuổi nghỉ hưu & suy giảm KNLĐ.
  * Chunk 3: `labor_45_2019_qh14_art219_c1_1` (540 tokens) - Điều kiện hưởng lương hưu 20 năm BHXH.
  * Chunk 4: `labor_45_2019_qh14_art219_c2` (657 tokens) - Sửa đổi Điều 32 Bộ luật Tố tụng Dân sự.
- **Kết quả**: **100.0% Word Recall (0 từ bị thiếu)**.

### 5.2. Điểm Đơn Lẻ Vượt Ngưỡng (Luật 34/2018/QH14 Điều 1 Khoản 12 Điểm c)
- **Đặc điểm**: Điểm c có độ dài 889 tokens (nhiều hơn ngưỡng trần 800 tokens).
- **Giải pháp**: Cơ chế Cấp 4 Fallback tự động nhận diện và phân tách Điểm c thành 2 đoạn an toàn tại dấu ngắt câu/đoạn:
  * Đoạn 1: 567 tokens (kèm câu dẫn nhập Khoản 12).
  * Đoạn 2: 407 tokens (kèm câu dẫn nhập Khoản 12).
- **Kết quả**: Không cắt ngang câu, bảo toàn đầy đủ câu dẫn nhập quy định về Hội đồng trường đại học.

### 5.3. Biểu Mẫu Phụ Lục Chứa Dòng Chấm Dài (NĐ 145/2020)
- **Đặc điểm**: Các mẫu văn bản thỏa thuận và quyết định xử lý kỷ luật lao động trong Phụ lục chứa chuỗi ký tự chấm lặp lại (`...............`).
- **Giải pháp**: Module `split_text_by_safe_boundaries` tách đoạn an toàn, giữ nguyên toàn bộ biểu mẫu chuẩn hành chính với kích thước tối đa 970 tokens.

---

## 🎯 6. Kết Luận & Sẵn Sàng Chuyển Giao Sang Task 4.3

1. **Chuẩn Hóa Kỹ Thuật**: Thuật toán `Structure-Aware Chunking` đã hoàn thành 100% các tiêu chí kỹ thuật:
   - Header định danh phong phú, nhất quán.
   - Phân cấp 4 tầng khoa học, minh bạch.
   - Bảo toàn 100.0% nội dung (Zero Information Loss).
   - Tương thích hoàn toàn với tokenizer `BAAI/bge-m3` và Vector DB Qdrant.
2. **Kiểm Thử Toàn Diện**:
   - `tests/test_sub_article_splitter.py`: **9/9 tests PASSED**.
   - Toàn bộ repo tests: **68/68 tests PASSED (100%)**.
3. **Chuyển Giao Pipeline**:
   - Module `data_pipeline/utils/structure_aware_chunker.py` và `backend/src/splitter.py` đã sẵn sàng phục vụ cho **Task 4.3** (Xuất file `data_pipeline/data/03_chunks/legal_chunks.jsonl`).
