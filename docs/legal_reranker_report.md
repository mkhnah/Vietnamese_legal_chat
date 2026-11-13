# Task 6.5 — Cross-Encoder Legal Reranker

**Ngày kiểm chứng: 11/11/2026. Chức năng: PASS. Hiệu năng ≤100 ms/15 cặp: CHƯA ĐẠT. Task 6.5 chưa đánh dấu DONE toàn bộ.** Đã chạy model thật trên CPU và MPS, tích hợp với ứng viên Hybrid thật, kiểm tra API/CLI và regression. Bằng chứng đầy đủ: [legal_reranker_verification.json](legal_reranker_verification.json).

## 1. Audit và phạm vi

Đã đọc `backend/src/search.py`, `backend/src/vectorize.py`, `backend/import_data.py`, Settings/dependencies, `tests/test_hybrid_search.py`, báo cáo Task 6.4 và schema `SearchResult`/`HybridSearchResult` trước khi code. Hybrid hiện trả tối đa 15 chunks, có toàn bộ payload trong `metadata`, nội dung `chunk_text`, raw branch scores/ranks và `score`/`rrf_score` của RRF.

Thêm reranker thành bước tùy chọn sau Hybrid, giữ nguyên toàn bộ code/hành vi mặc định của Task 6.1–6.4. Không thay công thức RRF/domain filter. Settings cũ có default reranker-large/batch 16 nhưng chưa được nối với search; constructor/CLI mới dùng **base/batch 8** theo yêu cầu Task 6.5, không sửa Settings. Có thể truyền model/device/batch tường minh.

Các file của task:

- `backend/src/rerank.py`: `LegalReranker`, dataclass kế thừa, lỗi, chọn device, inference, timing và CLI.
- `backend/benchmark_reranker.py`: lấy ứng viên thật và đo benchmark có thể chạy lại, mỗi model/device đo trong process riêng.
- `tests/test_legal_reranker.py`: mock unit tests và integration với model thật tách riêng.
- Báo cáo này, JSON bằng chứng và phần Task 6.5 trong `TODO.md`.

Không thêm dependency; dùng `torch`, `transformers`, NumPy và dataclass hiện có. Không cần FlagEmbedding hoặc một hệ thống retrieval thứ hai.

## 2. API và tương thích kết quả

```python
from backend.src.search import hybrid_search
from backend.src.rerank import LegalReranker

reranker = LegalReranker(device="mps", batch_size=1)  # Khởi tạo một lần, dùng lại.
candidates = hybrid_search("hợp đồng lao động", domain="labor", top_k=15)
results = reranker.rerank("hợp đồng lao động", candidates, top_k=5)
```

Chọn `device="cpu"` nếu không có MPS; `device=None` tự chọn CUDA → MPS → CPU theo thiết bị khả dụng. Thiết bị tường minh không khả dụng hoặc inference không tương thích gây lỗi; không âm thầm đổi device/model. Constructor mặc định `model_name="BAAI/bge-reranker-base"`, `batch_size=8`, `max_length=512`.

`RerankedSearchResult` **kế thừa `HybridSearchResult`**. Giữ nguyên `chunk_id`, `chunk_text`, toàn bộ metadata, `score`/`rrf_score`, dense/BM25 ranks và scores. Thêm `rerank_score`, `rerank_rank`, `rrf_rank`, độ dài cặp trước/sau và cờ `rerank_truncated`. `source="rerank"` mô tả bước xử lý; metadata pháp lý được sao chép độc lập.

`rerank_score` là **raw model logit**, có thể âm; không phải xác suất đã hiệu chỉnh. Không sigmoid hoặc softmax, không cộng RRF vào logit, không sửa điểm để ưu tiên đáp án. `score` kế thừa vẫn là RRF, không bị thay bằng logit.

Input tối đa 15 candidates; lớn hơn gây lỗi thay vì tự cắt danh sách. `top_k` mặc định 5, có thể lấy 3; giới hạn output là 5, hoặc ít hơn nếu số ứng viên nhỏ hơn. Query trắng, candidates rỗng hoặc `top_k <= 0` trả `[]` trước khi load model.

## 3. Model, revision, cache và inference

- Model đã thử thật: **`BAAI/bge-reranker-base`**.
- Revision cố định: **`2cfc18c9415c912f9d8155881c133215df768a70`**.
- Dùng `AutoTokenizer` và `AutoModelForSequenceClassification`, cùng encode `(query, chunk_text)` trong một forward pass: đây là Cross-Encoder, không phải cosine giữa hai embeddings.
- Một relevance logit/cặp; float32, `eval()`, tắt gradients, `torch.inference_mode()`, padding theo batch. Có lock để bảo vệ lazy loading/inference/timing trên một instance.
- Model chỉ load một lần cho mỗi instance. Ghi model/revision/device/dtype và versions thư viện. Cache đầy đủ được dùng offline; mặc định `local_files_only=True`. CLI chỉ cho phép tải khi truyền `--allow-download`.
- Đã tải `model.safetensors` **1.112.206.140 bytes ≈1,11 GB**, cùng config/tokenizer, vào Hugging Face cache ngoài repository. Không upload dataset/model hoặc fine-tune. Không re-embed corpus.
- Máy kiểm chứng **Apple M2, RAM 8 GiB**, CUDA không có; CPU 4 Torch threads và MPS đều chạy được. Không bật fallback MPS về CPU.
- API hỗ trợ chọn **large** tường minh, revision `55611d7bca2a7133960a6d3b71e083071bbfc312`. Chưa tải/chạy large: phép so sánh này là tùy chọn; ưu tiên đo base trên máy 8 GiB dùng chung RAM/GPU. Manifest large có trọng số khoảng 2,24 GB. Không có số liệu chất lượng/latency large và không suy ra kết quả của large từ base.

[Model card chính thức](https://huggingface.co/BAAI/bge-reranker-base/blob/2cfc18c9415c912f9d8155881c133215df768a70/README.md) liệt kê base/large cho tiếng Trung và tiếng Anh; task này thử trực tiếp tiếng Việt, không giả định score cao đồng nghĩa chính xác pháp luật Việt Nam.

## 4. Truncation và chính sách lỗi

Giới hạn **512 token cho cả query + chunk + special tokens**, theo model/tokenizer đã load. Đếm trước khi inference. Giữ toàn bộ query; query không còn chỗ cho document gây lỗi. Khi cặp vượt giới hạn:

- `truncation_policy="warn"` mặc định: chỉ cắt phần đuôi document phục vụ inference, log số cặp bị cắt; lưu `original_tokens`, `used_tokens`, cờ truncation cho **tất cả 15 cặp** trong `last_run` và từng output. Chuỗi chunk và metadata trả về vẫn nguyên bản.
- `truncation_policy="error"`: từ chối chấm điểm nếu bất kỳ cặp nào bị vượt giới hạn.

Trong 9 query, **34/135 cặp (25,19%)** cần truncation, cùng số lượng trên CPU/MPS. Cặp dài nhất 798 token; cặp đó giữ khoảng 64,16% số token. Tổng token cặp từ 47.361 xuống 44.887. Top 1 query `học phí đại học` là một cặp bị cắt. Vì vậy không loại trừ việc mất chứng cứ ở đuôi chunk; chưa đo ablation chất lượng giữa full-context và truncated, và không coi truncation là vô hại. Giới hạn 512 là giới hạn chuẩn của model, không giảm xuống để chạy cho đủ 100 ms.

Duplicate ID giống hoàn toàn: giữ lần đầu, log warning và chỉ chấm một lần. Duplicate khác metadata/text/RRF gây lỗi. Thiếu ID/text, metadata không khớp ID/text, score RRF không finite, model score NaN/Inf hoặc shape sai đều gây lỗi rõ ràng. Không trả kết quả một phần hoặc bỏ lỗi để tiếp tục. Log không chứa query riêng tư, secret hoặc nội dung exception thô từ thư viện.

Tie-breaking: logit giảm dần → thứ hạng RRF cũ → `chunk_id`. Khôi phục thứ tự RRF bằng quy tắc Task 6.4 (`rrf_score` giảm dần, ID tăng dần) kể cả khi caller gửi danh sách bị đảo thứ tự. Các input/output metadata không dùng chung dữ liệu lồng nhau có thể sửa ngoài ý muốn.

## 5. Lấy ứng viên Hybrid thật và bảo toàn dữ liệu

Chạy lại nhánh Hybrid hiện có để lấy **15 candidates/query cho 9 trường hợp**: bảy query bắt buộc và hai query có thêm số hiệu. Dùng ba domain nguồn `labor`, `education`, `housing`. Không build BM25, không sửa tokenizer, không encode lại 1.815 chunks.

Đã đọc toàn bộ **1.815 ID/payload/vector** Qdrant trước và sau khi lấy ứng viên; đối chiếu payload với nguồn, ID với UUID mapping Task 6.2, vector 1024 chiều/finite. Snapshot schema, count và hash toàn bộ points khớp. Các request capture chỉ gồm GET và POST search/scroll/count; không ghi point/schema. CLI end-to-end cũng được quét toàn bộ trước/sau, khớp snapshot ban đầu.

SHA-256 giữ nguyên:

- Nguồn: `20fc818b1515e7eec5c421304dca1180864371a159a134e5f620f3c2bad4a811`.
- BM25 artifact: `bcbef22ce1cc61e6a45c67821d891e6f48cf133832b3919ecba78fd67bdbb842`.

Mỗi lượt CPU và MPS chấm đủ **135 cặp**, trả 45 rows; **90/90 output rows** giữ nguyên metadata/RRF/text so với ứng viên. Cả hai thiết bị cho **cùng thứ tự top 5 ở 9/9 query**; độ lệch raw logit lớn nhất khoảng `2.24e-05`. Không yêu cầu logits float32 khác thiết bị phải giống từng bit.

## 6. Kết quả pháp lý và top 5 trước/sau

Đối chiếu source metadata và nội dung, không kết luận đúng pháp luật từ score. Năm query có anchor Điều/Khoản/số hiệu được kiểm tra cơ học: top 1 khớp các anchor yêu cầu từ **3/5 → 5/5**, gồm **2 cải thiện, 0 suy giảm top 1 theo tiêu chí này**. Đây là kiểm tra anchor trên 5 ví dụ, không phải legal accuracy, Recall@k hoặc kết quả trên benchmark gán nhãn.

- `Điều 115` không có số hiệu: top 1 vẫn là Điều 115 Nghị định 145/2020/NĐ-CP; Điều 115 Bộ luật Lao động 45/2019/QH14 lên từ hạng RRF 3 lên hạng rerank 2. Query mơ hồ không chứng minh người dùng muốn văn bản nào.
- `Khoản 2 Điều 20` không có số hiệu: top 1 giữ nguyên Điều 20 Nghị định 12/2022/NĐ-CP; metadata nguồn có khoản 2. Tuy nhiên **chunk phụ lục `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` lên hạng 2**, cao hơn Điều 20 Bộ luật Lao động ở hạng 3. Điều 20 Nghị định 145/2020/NĐ-CP từ hạng RRF 2 rơi khỏi top 5. Có **5 cặp đảo thứ tự** mà chunk không khớp anchor được đặt trên chunk khớp. Đây là suy giảm ở danh sách ứng viên cần ghi nhận dù top 1 không giảm theo anchor.
- `Điều 115 45/2019/QH14`: top 1 từ một chunk Điều 4 phụ lục Nghị định 145 sang đúng Điều 115 Bộ luật Lao động; tiêu đề nguồn là “Nghỉ việc riêng, nghỉ không hưởng lương”.
- `Khoản 2 Điều 20 45/2019/QH14`: top 1 từ một chunk Điều 11 phụ lục Nghị định 145 sang đúng Điều 20 Bộ luật Lao động. Metadata có khoản 2; body nguồn bắt đầu khoản này bằng nội dung khi hợp đồng tại điểm b khoản 1 hết hạn mà người lao động vẫn tiếp tục làm việc. Kiểm tra này dựa trên nguồn có sẵn, không tự sửa hoặc tạo nội dung luật.
- `tiền đặt cọc`: giữ Điều 328 Bộ luật Dân sự ở top 1. `quyền yêu cầu`: giữ Điều 365 ở top 1.
- `học phí đại học`: top 1 chuyển sang Điều 11 Nghị định 81/2021/NĐ-CP. `hợp đồng lao động`: chuyển từ Điều 20 sang Điều 13 Bộ luật Lao động, phù hợp chủ đề chung của query; không đủ nhãn để gọi đó là tăng accuracy.
- Query chỉ có `45/2019/QH14`: top 1 thay đổi Điều 110 → Điều 45 nhưng vẫn cùng số hiệu. Không có số Điều yêu cầu để xác định một điều duy nhất.

Các bảng sau dùng **CPU, batch 8** cho lượt kiểm tra nội dung. Cột RRF là điểm trước rerank; cột logit chỉ dùng sau rerank. Mọi metadata/ranks đầy đủ và audit cả 15 vị trí nằm trong JSON.

**Query `Điều 115`, domain `labor`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `labor_145_2020_n_cp_art115` (0.032786885) | `labor_145_2020_n_cp_art115` | 5.310162 |
| 2 | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` (0.016129032) | `labor_45_2019_qh14_art115` | 4.801040 |
| 3 | `labor_45_2019_qh14_art115` (0.016129032) | `labor_145_2020_n_cp_art1` | -2.009594 |
| 4 | `labor_45_2019_qh14_art135` (0.015873016) | `labor_145_2020_n_cp_annex_vi_artpl-vi` | -2.976525 |
| 5 | `labor_145_2020_n_cp_annex_iii_art3_part6` (0.015625000) | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` | -4.240834 |

**Query `Khoản 2 Điều 20`, domain `labor`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `labor_12_2022_n_cp_art20` (0.029761905) | `labor_12_2022_n_cp_art20` | 0.646369 |
| 2 | `labor_145_2020_n_cp_art20` (0.029380456) | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | -0.930684 |
| 3 | `labor_145_2020_n_cp_annex_v_art11_part1` (0.016393443) | `labor_45_2019_qh14_art20` | -1.251079 |
| 4 | `labor_145_2020_n_cp_annex_iii_2_art2` (0.016129032) | `labor_145_2020_n_cp_annex_v_artpl-v_part6` | -1.789991 |
| 5 | `labor_45_2019_qh14_art20` (0.016129032) | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | -1.928179 |

**Query `tiền đặt cọc`, domain `housing`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `housing_91_2015_qh13_art328` (0.032786885) | `housing_91_2015_qh13_art328` | 3.154480 |
| 2 | `housing_91_2015_qh13_art552` (0.032258065) | `housing_91_2015_qh13_art307` | 0.270447 |
| 3 | `housing_91_2015_qh13_art561` (0.031024531) | `housing_91_2015_qh13_art658` | -0.221417 |
| 4 | `housing_91_2015_qh13_art280` (0.030158730) | `housing_91_2015_qh13_art519` | -0.336764 |
| 5 | `housing_91_2015_qh13_art440` (0.029877369) | `housing_91_2015_qh13_art552` | -0.451023 |

**Query `học phí đại học`, domain `education`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `education_34_2018_qh14_art1_part34` (0.032266458) | `education_81_2021_n_cp_art11_part3` | 5.476569 |
| 2 | `education_81_2021_n_cp_art11_part6` (0.031778058) | `education_34_2018_qh14_art1_part34` | 5.355978 |
| 3 | `education_81_2021_n_cp_art11_part4` (0.031754032) | `education_81_2021_n_cp_art11_part5` | 4.848455 |
| 4 | `education_81_2021_n_cp_art11_part5` (0.030834915) | `education_81_2021_n_cp_art11_part1` | 4.671993 |
| 5 | `education_81_2021_n_cp_art11_part1` (0.030536131) | `education_81_2021_n_cp_art11_part2` | 4.084070 |

**Query `hợp đồng lao động`, domain `labor`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `labor_45_2019_qh14_art20` (0.031754032) | `labor_45_2019_qh14_art13` | 8.753185 |
| 2 | `labor_45_2019_qh14_art28` (0.030309989) | `labor_45_2019_qh14_art14` | 6.976133 |
| 3 | `labor_45_2019_qh14_art14` (0.030213539) | `labor_45_2019_qh14_art21` | 6.812753 |
| 4 | `labor_45_2019_qh14_art22` (0.030092073) | `labor_45_2019_qh14_art20` | 6.180450 |
| 5 | `labor_45_2019_qh14_art13` (0.029551337) | `labor_45_2019_qh14_art22` | 5.315830 |

**Query `quyền yêu cầu`, domain `housing`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `housing_91_2015_qh13_art365` (0.032786885) | `housing_91_2015_qh13_art365` | 3.427334 |
| 2 | `housing_91_2015_qh13_art170` (0.031054405) | `housing_91_2015_qh13_art169` | 2.314907 |
| 3 | `housing_91_2015_qh13_art340` (0.029957523) | `housing_91_2015_qh13_art447` | 1.225635 |
| 4 | `housing_91_2015_qh13_art368` (0.029709507) | `housing_91_2015_qh13_art582` | 0.896366 |
| 5 | `housing_91_2015_qh13_art169` (0.029437229) | `housing_91_2015_qh13_art368` | 0.546872 |

**Query `45/2019/QH14`, domain `labor`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `labor_45_2019_qh14_art110` (0.016393443) | `labor_45_2019_qh14_art45` | 6.054101 |
| 2 | `labor_45_2019_qh14_art45` (0.016393443) | `labor_45_2019_qh14_art159` | 5.867795 |
| 3 | `labor_45_2019_qh14_art106` (0.016129032) | `labor_45_2019_qh14_art124` | 5.501727 |
| 4 | `labor_45_2019_qh14_art159` (0.016129032) | `labor_45_2019_qh14_art206` | 4.973231 |
| 5 | `labor_145_2020_n_cp_annex_iii_art4_part5` (0.015873016) | `labor_45_2019_qh14_art106` | 4.816637 |

**Query `Điều 115 45/2019/QH14`, domain `labor`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `labor_145_2020_n_cp_annex_iii_art4_part5` (0.016393443) | `labor_45_2019_qh14_art115` | 6.147036 |
| 2 | `labor_45_2019_qh14_art115` (0.016393443) | `labor_45_2019_qh14_art135` | 1.967871 |
| 3 | `labor_145_2020_n_cp_annex_v_art10` (0.016129032) | `labor_45_2019_qh14_art45` | 1.721806 |
| 4 | `labor_145_2020_n_cp_annex_i_artpl-i_part1` (0.015873016) | `labor_45_2019_qh14_art159` | 0.696904 |
| 5 | `labor_45_2019_qh14_art159` (0.015625000) | `labor_145_2020_n_cp_annex_iii_art4_part3` | -1.817562 |

**Query `Khoản 2 Điều 20 45/2019/QH14`, domain `labor`**

| Hạng | Trước: chunk_id (RRF) | Sau: chunk_id | Raw logit |
|---:|---|---|---:|
| 1 | `labor_145_2020_n_cp_annex_v_art11_part1` (0.016393443) | `labor_45_2019_qh14_art20` | 4.341896 |
| 2 | `labor_45_2019_qh14_art20` (0.016393443) | `labor_45_2019_qh14_art2` | 0.333728 |
| 3 | `labor_145_2020_n_cp_annex_iii_artpl-iii_part2` (0.016129032) | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | -0.522346 |
| 4 | `labor_145_2020_n_cp_annex_iii_art1` (0.015873016) | `labor_145_2020_n_cp_annex_i_artpl-i_part1` | -1.244205 |
| 5 | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` (0.015625000) | `labor_145_2020_n_cp_annex_iii_art3_part1` | -1.603109 |


## 7. Benchmark hiệu năng

Đo riêng model load, chuẩn bị đủ 15 cặp, inference, sắp xếp/tạo kết quả và tổng rerank **không gồm cold model load**. Chuẩn bị gồm validation/metadata checks và tokenization; inference gồm padding batch, chuyển device, forward và lấy scores. CUDA/MPS được synchronize để không đo nhầm thời gian enqueue. Không chạy CPU và MPS benchmark đồng thời.

Model load từ cache trong process đã import thư viện: **CPU 1,196 giây; MPS 6,546 giây**. Đây không phải thời gian tải model qua mạng hoặc tổng startup Python. Lần inference đầu có thể thêm chi phí khởi tạo/compile; không dùng nó làm số warm latency.

Benchmark cố định query `hợp đồng lao động`, domain `labor`, **15 candidates thật**, float32/max_length 512; 5/15 cặp cần truncation theo giới hạn chuẩn. Mỗi cấu hình batch có **1 warm-up và 5 lượt đo**. Không giảm số ứng viên, không giảm max_length giữa các cấu hình. Constructor vẫn mặc định batch 8; batch 1 là cấu hình tốt nhất **trong phép đo này**, có thể chọn tường minh.

| Thiết bị | Batch | Mean ms | p50 ms | p95 ms | ≤100 ms |
|---|---:|---:|---:|---:|---|
| CPU | 1 | 1910.04 | 1880.49 | 1984.28 | Chưa đạt |
| CPU | 4 | 2558.26 | 2569.08 | 2588.02 | Chưa đạt |
| CPU | 8 | 2495.02 | 2471.96 | 2629.63 | Chưa đạt |
| MPS | 1 | 755.90 | 756.65 | 762.85 | Chưa đạt |
| MPS | 4 | 946.08 | 947.87 | 959.47 | Chưa đạt |
| MPS | 8 | 934.46 | 932.69 | 957.30 | Chưa đạt |

Phân rã từng giai đoạn, đơn vị ms:

| Thiết bị | Batch | Giai đoạn | Mean ms | p50 ms | p95 ms |
|---|---:|---|---:|---:|---:|
| CPU | 1 | Chuẩn bị 15 cặp | 16.782 | 17.002 | 17.800 |
| CPU | 1 | Inference | 1892.896 | 1862.207 | 1967.546 |
| CPU | 1 | Sort/tạo output | 0.357 | 0.336 | 0.414 |
| CPU | 1 | Tổng, không load | 1910.042 | 1880.487 | 1984.283 |
| CPU | 4 | Chuẩn bị 15 cặp | 18.152 | 18.082 | 19.344 |
| CPU | 4 | Inference | 2539.761 | 2552.150 | 2569.520 |
| CPU | 4 | Sort/tạo output | 0.338 | 0.339 | 0.343 |
| CPU | 4 | Tổng, không load | 2558.259 | 2569.084 | 2588.024 |
| CPU | 8 | Chuẩn bị 15 cặp | 17.586 | 17.699 | 18.923 |
| CPU | 8 | Inference | 2477.082 | 2452.850 | 2610.912 |
| CPU | 8 | Sort/tạo output | 0.343 | 0.347 | 0.353 |
| CPU | 8 | Tổng, không load | 2495.018 | 2471.959 | 2629.630 |
| MPS | 1 | Chuẩn bị 15 cặp | 23.012 | 22.940 | 24.869 |
| MPS | 1 | Inference | 732.304 | 731.487 | 739.076 |
| MPS | 1 | Sort/tạo output | 0.574 | 0.551 | 0.663 |
| MPS | 1 | Tổng, không load | 755.904 | 756.651 | 762.851 |
| MPS | 4 | Chuẩn bị 15 cặp | 29.527 | 36.508 | 37.463 |
| MPS | 4 | Inference | 915.185 | 916.238 | 924.166 |
| MPS | 4 | Sort/tạo output | 1.338 | 1.549 | 2.246 |
| MPS | 4 | Tổng, không load | 946.080 | 947.869 | 959.469 |
| MPS | 8 | Chuẩn bị 15 cặp | 25.599 | 18.948 | 38.899 |
| MPS | 8 | Inference | 907.810 | 904.812 | 918.520 |
| MPS | 8 | Sort/tạo output | 1.036 | 1.001 | 2.017 |
| MPS | 8 | Tổng, không load | 934.465 | 932.690 | 957.296 |

**Không cấu hình nào đạt 100 ms**, kể cả MPS. Tốt nhất là MPS batch 1: mean khoảng 755,90 ms, p50 756,65 ms, p95 762,85 ms. CPU batch 1: mean 1.910,04 ms, p50 1.880,49 ms, p95 1.984,28 ms. Chỉ có 5 mẫu/cấu hình nên p95 là thống kê mô tả nhỏ, chưa đủ cho cam kết production. Số đo chưa bao gồm Hybrid retrieval hoặc generation.

CLI end-to-end `Hybrid → rerank` được chạy process riêng, CPU/batch 1, trả đúng 5 IDs/order đã đo và giữ metadata gốc. Tổng thời gian khoảng **12,99 giây** gồm startup, load model, retrieval/rerank và đối soát Qdrant, không phải warm latency rerank.

## 8. Automated tests và regression

Môi trường tái sử dụng `/tmp/legal_task64_venv`: Python 3.11.15, Torch 2.4.1, Transformers 4.45.2, sentence-transformers 3.1.1, NumPy 1.26.4, qdrant-client 1.9.2, HTTPX 0.27.2, rank-bm25 0.2.2, PyVi 0.1.1, pytest 8.4.2.

**280 PASS, 2 SKIPPED trong 41,42 giây**:

- **53 unit tests reranker** với mock model/tokenizer và Torch inference-mode thật: device/load-once/revision, batch scoring, ranking/top-k, rỗng/invalid input, duplicate ID, NaN/Inf/shape, bảo toàn metadata/RRF, tie-breaking, logits không phụ thuộc softmax, model failure, truncation và timing.
- **1 integration reranker thật**: chấm lại cả 9 query trên candidates từ Qdrant/Hybrid thật, kiểm tra structure, thứ tự, score finite, metadata/RRF và input không bị sửa.
- **55 tests Hybrid**, gồm **1 integration Hybrid/Qdrant/BGE-M3 thật** chạy lại trong lượt nghiệm thu này.
- **77 tests BM25** và **94 tests Task 6.1–6.2** PASS.
- Hai live tests cũ theo cờ `RUN_QDRANT_INTEGRATION` và `RUN_QDRANT_IMPORT_INTEGRATION` không bật vì đi qua ensure/import; không ghi là PASS. Các integration chỉ đọc liên quan Task 6.4–6.5 đã chạy thật.

Lượt mock-only trước khi có model không được dùng làm bằng chứng model thật. Benchmark CPU/MPS và CLI được chạy thêm ngoài pytest; kết quả của chúng có trong JSON.

## 9. Chạy lại

Từ repository root với Python đã cài dependencies backend và model cache đầy đủ:

```bash
python -m backend.benchmark_reranker capture --output /tmp/legal_candidates.json
python -m backend.benchmark_reranker measure --candidates /tmp/legal_candidates.json \
  --output /tmp/reranker_cpu.json --device cpu --batches 1 4 8 --runs 5 --warmup 1
python -m backend.benchmark_reranker measure --candidates /tmp/legal_candidates.json \
  --output /tmp/reranker_mps.json --device mps --batches 1 4 8 --runs 5 --warmup 1
python -m backend.src.rerank 'hợp đồng lao động' --domain labor --device mps --batch-size 1
```

Mặc định chạy offline, không có cache đầy đủ sẽ báo lỗi. Chỉ thêm `--allow-download` ở CLI rerank khi muốn cho phép tải model đã chọn. Weights được lưu ngoài repository trong cache Hugging Face, không commit vào Git.

Chạy pytest nghiệm thu bằng interpreter đã dùng thực tế:

```bash
RUN_RERANKER_INTEGRATION=1 RERANKER_CANDIDATES_PATH=/tmp/task65_candidates.json \
RERANKER_TEST_DEVICE=cpu RUN_HYBRID_INTEGRATION=1 HF_HUB_OFFLINE=1 \
TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
  /tmp/legal_task64_venv/bin/python -m pytest tests/test_legal_reranker.py \
  tests/test_hybrid_search.py tests/test_bm25_search.py \
  tests/test_qdrant_vector_manager.py tests/test_import_data.py -q
```

`/tmp/task65_candidates.json` là output capture dùng trong lượt nghiệm thu; nếu tạo file tên khác, đổi `RERANKER_CANDIDATES_PATH` tương ứng. Cờ integration không bật thì unit tests vẫn chạy và tests model/server thật được skip rõ ràng.

## 10. Nghiệm thu và giới hạn còn lại

| Tiêu chí | Kết quả |
|---|---|
| Module/class/API, tích hợp Hybrid hiện có | PASS |
| Model base thật trên CPU/MPS, cache/revision/inference mode | PASS |
| Giữ metadata, chunk/text, RRF; bổ sung rerank fields | PASS |
| Batch, empty/top-k/duplicate/ties/failure/invalid score | PASS |
| Truncation được kiểm soát và ghi nhận | PASS về cơ chế; còn rủi ro mất bằng chứng ở đuôi |
| Unit/integration/regression và CLI | PASS |
| Benchmark thực tế, warm-up, p50/p95/mean | PASS về việc đo |
| ≤100 ms cho 15 cặp | **CHƯA ĐẠT** |
| Model large, benchmark gán nhãn quy mô lớn | Chưa thử/đo; so sánh large là tùy chọn |

Không có dữ liệu để tuyên bố reranker luôn cải thiện chất lượng pháp lý. Query Điều/Khoản/số hiệu vẫn có kết quả sai căn cứ ở các vị trí thấp hơn; ngoài tập ứng viên Hybrid thì reranker không tìm lại được. Không thêm citation hard-filter, sửa RRF, generation hoặc fine-tuning để ép kết quả. Model chưa được fine-tune/đánh giá benchmark pháp luật tiếng Việt có nhãn, score không được hiệu chỉnh.

Muốn nghiệm thu đủ mục tiêu latency cần đo tiếp trên phần cứng mạnh hơn hoặc thực hiện tối ưu inference trong một phạm vi được xác định riêng, đồng thời kiểm tra lại chất lượng và truncation. Hiện trạng ghi trong TODO là **đã triển khai/kiểm chứng chức năng, chưa DONE toàn bộ do hiệu năng**.

Đối chiếu snapshot 711 file trước task (bao gồm bản `TODO.md` đang có thay đổi Task 6.4 của người dùng): chỉ phần Task 6.5 trong TODO được sửa thêm; **710 file cũ khác giữ nguyên**. Code/config/reports Task 6.1–6.4, corpus, BM25 artifact, `.env` và dữ liệu SFT/benchmark không đổi. Đã kiểm tra Git diff/whitespace; không sửa phần Task 6.4 đã viết lại ngày 11/11.
