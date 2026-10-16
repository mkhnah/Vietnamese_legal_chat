# 📊 BÁO CÁO KIỂM TOÁN VÀ PHÂN BỐ ĐỘ DÀI TOKEN LEGAL CHUNKS (TASK 4.4)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Tệp dữ liệu đầu vào**: `data_pipeline/data/03_chunks/legal_chunks.jsonl`  
> **Tokenizer kiểm toán**: `BAAI/bge-m3` (Hugging Face `transformers` v4.57.3).  
> **Thời điểm thẩm định**: `2026-10-16 09:26:36`

---

## 🎯 1. Mục Tiêu & Phạm Vi Thẩm Định

Báo cáo này thực hiện kiểm toán độc lập trên toàn bộ corpus chunks nhằm:
1. Đo lường chính xác số token thực tế của từng chunk bằng tokenizer chính thức `BAAI/bge-m3`.
2. Kiểm tra tính tuân thủ tuyệt đối đối với **Giới hạn Cửa sổ ngữ cảnh phần cứng (Hardware Context Window 8.192 tokens)**.
3. Thẩm định **Độ dài trung bình (Mean Tokens)** có đạt dải mục tiêu tối ưu cho bộ máy Hybrid Retrieval (200 – 500 tokens) hay không.
4. Đối soát chéo 100% giữa trường `token_count` lưu sẵn trong file dữ liệu với kết quả đếm độc lập nhằm phát hiện bất kỳ sai lệch nào.

---

## 🔬 2. Cấu Hình Tokenizer & Chính Sách Đếm

* **Model Tokenizer**: `BAAI/bge-m3` (`XLMRobertaTokenizerFast`).
* **Phiên bản thư viện**: `transformers` **v4.57.3**, Python **v3.13.9** (Darwin 23.5.0).
* **Chính sách đếm độc lập đối soát (`measured_token_count`)**:
  - `tokenizer.encode(chunk_text, add_special_tokens=False)`.
  - Không áp dụng padding, đo chính xác trên toàn bộ `chunk_text` (đã bao gồm Context Header).
* **Chính sách inference thực tế (`inference_token_count`)**:
  - `tokenizer.encode(chunk_text, add_special_tokens=True)`.
  - Tự động bổ sung 2 special tokens (`<s>` và `</s>`) của mô hình BGE-M3 (tương ứng `measured_token_count + 2`).

---

## 📈 3. Bảng Chỉ Số Thống Kê Phân Bố Toàn Diện

| Chỉ số thống kê | Ký hiệu / Phương pháp | Giá trị đo được | Đơn vị | Tiêu chí tham chiếu |
|:---|:---:|:---:|:---:|:---|
| **Tổng số Điều luật đầu vào** | $N_{\text{art}}$ | **1.502** | Điều | Nguồn sạch Task 3 |
| **Tổng số Chunks kiểm toán** | $N$ | **1,825** | chunks | 100% JSONL hợp lệ (1,825/1,825) |
| **Token Nhỏ nhất (Minimum)** | $\text{Min}$ | **98** | tokens | $\ge 50$ tokens |
| **Token Lớn nhất (Maximum)** | $\text{Max}$ | **800** | tokens | $\le 800$ (Soft) / $\le 8.192$ (Hard) |
| **Token Trung bình (Mean)** | $\mu$ | **356.7** | tokens | **200.0 – 500.0 tokens** |
| **Trung vị (Median)** | $\text{Med}$ | **313.0** | tokens | Phân bố không lệch quá mức |
| **Độ lệch chuẩn (Std Dev)** | $\sigma$ | **160.9** | tokens | Độ tản mạn dữ liệu |
| **Tứ phân vị 25% (P25)** | $Q_1$ | **225.0** | tokens | Phương pháp Linear Interpolation |
| **Tứ phân vị 75% (P75)** | $Q_3$ | **474.0** | tokens | Phương pháp Linear Interpolation |
| **Khoảng tứ phân vị (IQR)** | $\text{IQR} = Q_3 - Q_1$ | **249.0** | tokens | Vùng tập trung 50% dữ liệu lõi |
| **Phân vị 95% (P95)** | $P_{95}$ | **663.4** | tokens | Kiểm soát biên trên |
| **Phân vị 99% (P99)** | $P_{99}$ | **770.5** | tokens | Kiểm soát cận biên trần |
| **Token Max (Kèm Special Tokens)** | $\text{Max}_{\text{inf}}$ | **802** | tokens | Khi nạp thực tế vào BGE-M3 |

---

## 🖼️ 4. Biểu Đồ Phân Bố Độ Dài Token (Histogram & Boxplot)

Biểu đồ trực quan hóa được lưu tại `images/chunk_token_histogram.png`:

![Token Length Distribution](images/chunk_token_histogram.png)

### Nhận xét biểu đồ:
1. **Phân bố tập trung lý tưởng**: Biểu đồ có dạng unimodal nghiêng phải nhẹ tự nhiên (right-skewed), tập trung cao độ quanh trung vị **313.0 tokens**, cực kỳ phù hợp với độ dài chuẩn của văn bản pháp luật sau khi đã chèn Context Header.
2. **Không có Outlier vượt trần**: Toàn bộ dữ liệu nằm gọn gàng bên trái vạch đỏ `Target Ceiling: 800 tokens`. Cực đại toàn bộ hệ thống là **800 tokens**, cách rất xa giới hạn phần cứng 8.192 tokens của BGE-M3 (chỉ chiếm **9.8%** context window).
3. **Vùng Retrieval tối ưu**: Có tới **62.4%** chunks rơi chính xác vào dải vàng 200 – 500 tokens (vùng xanh lá), bảo đảm mật độ ngữ nghĩa dày đặc cho Dense Retrieval và BM25.

---

## 📊 5. Phân Bố Chi Tiết Theo Các Nhóm Khoảng Token

| Khoảng số lượng Token | Ý nghĩa ngữ nghĩa | Số lượng Chunks | Tỷ lệ (%) | Đánh giá |
|:---|:---|:---:|:---:|:---|
| **< 100 tokens** | Điều ngắn, định nghĩa khái niệm đơn giản | **2** | **0.11%** | Rất ít, giữ trọn vẹn ngữ cảnh ngắn |
| **100 – 199 tokens** | Điều gọn gồm 1 Khoản hoặc nguyên tắc chung | **286** | **15.67%** | Vừa vặn, cô đọng |
| **200 – 500 tokens** | **Dải mục tiêu tối ưu (Optimal Retrieval Range)** | **1139** | **62.41%** | **Chiếm đa số chủ đạo** |
| **501 – 800 tokens** | Điều nhiều Khoản hoặc nhóm Điểm phức tạp | **398** | **21.81%** | Được kiểm soát an toàn $\le 800$ |
| **> 800 tokens** | Vượt ngưỡng mục tiêu chunking | **0** | **0.00%** | **0% (Tuyệt đối an toàn)** |
| **> 8.192 tokens** | Vượt context window phần cứng BGE-M3 | **0** | **0.00%** | **0% (Không bị cắt cụt)** |

---

## 🔍 6. Kết Quả Đối Soát Chéo Token Count (Fidelity Reconciliation)

* **Số lượng dòng hợp lệ đưa vào kiểm toán**: **1,825 / 1,825 dòng (100.0%)**.
* **Số dòng lỗi cú pháp JSON / thiếu trường**: **0 dòng**.
* **Số bản ghi có `stored_token_count == measured_token_count`**: **1,825 / 1,825 (100.00%)**.
* **Số bản ghi bị sai lệch**: **0 chunks**.
* **Kết luận đối soát**: **ĐỒNG NHẤT TUYỆT ĐỐI (100.0%)**. Trường `token_count` lưu sẵn trong `legal_chunks.jsonl` hoàn toàn khớp với tokenizer độc lập `BAAI/bge-m3`.

---

## 📌 7. Bảng Phân Tích Các Trường Hợp Biên (Boundary Analysis)

### 7.1. Top 5 Chunks có số Token Lớn Nhất (Biên trên $\le 800$)
| STT | Chunk ID | Lĩnh vực | Văn bản | Điều số | Token đo được | Token Inference |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| 1 | `education_34_2018_qh14_art1_c12_pb_3` | `education` | `34/2018/QH14` | 1 | **800** | 802 |
| 2 | `housing_27_2023_qh15_art71` | `housing` | `27/2023/QH15` | 71 | **798** | 800 |
| 3 | `labor_45_2019_qh14_art3` | `labor` | `45/2019/QH14` | 3 | **798** | 800 |
| 4 | `education_81_2021_n_cp_art23_c1` | `education` | `81/2021/NĐ-CP` | 23 | **795** | 797 |
| 5 | `housing_27_2023_qh15_art63` | `housing` | `27/2023/QH15` | 63 | **792** | 794 |

### 7.2. Top 5 Chunks có số Token Nhỏ Nhất (Biên dưới)
| STT | Chunk ID | Lĩnh vực | Văn bản | Điều số | Token đo được | Token Inference |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| 1 | `housing_2699_q_bct_art2` | `housing` | `2699/QĐ-BCT` | 2 | **98** | 100 |
| 2 | `education_97_2023_n_cp_art2` | `education` | `97/2023/NĐ-CP` | 2 | **99** | 101 |
| 3 | `housing_91_2015_qh13_art109` | `housing` | `91/2015/QH13` | 109 | **100** | 102 |
| 4 | `education_43_2019_qh14_art75` | `education` | `43/2019/QH14` | 75 | **100** | 102 |
| 5 | `housing_91_2015_qh13_art80` | `housing` | `91/2015/QH13` | 80 | **102** | 104 |

---

## 🏁 8. Kết Luận Nghiệm Thu (PASS / FAIL Evaluation)

| Tiêu chí | Nội dung yêu cầu | Kết quả thực nghiệm | Đánh giá |
|:---|:---|:---:|:---:|
| **Tiêu chí A — Context window** | Không có chunk nào vượt quá 8.192 tokens của BGE-M3 | Max = **800 tokens** (0 chunk > 8.192) | **PASS** |
| **Tiêu chí B — Độ dài trung bình** | Mean token phải nằm trong khoảng **200 – 500 tokens** | Mean = **356.7 tokens** | **PASS** |
| **Tiêu chí C — Tính chính xác** | Sử dụng đúng tokenizer BAAI/bge-m3, đối soát 100% | Sai lệch = **0 chunks** (0%) | **PASS** |
| **Tiêu chí D — Sản phẩm đầu ra** | Đầy đủ Script, CSV, Histogram PNG và Báo cáo | 4/4 artifacts tồn tại hợp lệ | **PASS** |
| **Tiêu chí Bổ sung — Soft Ceiling** | Toàn bộ corpus bảo đảm mục tiêu $\le 800$ tokens | Chunks > 800 = **0** | **PASS** |

### 🚀 Quyết định: **ĐỦ ĐIỀU KIỆN NGHIỆM THU CHÍNH THỨC TASK 4.4**.
Dataset `data_pipeline/data/03_chunks/legal_chunks.jsonl` hoàn toàn an toàn, sẵn sàng cho việc tính toán Embeddings Vector trên Qdrant và lập chỉ mục BM25 tại Giai đoạn 6.
