# Task 6.5 — Sửa truncation bằng legal-aware sliding window

**Ngày kiểm chứng: 11/11/2026. Sửa truncation: PASS. Mục tiêu ≤100 ms/15 candidates: CHƯA ĐẠT. Giữ default `warn`.**

Bằng chứng đầy đủ: [legal_reranker_truncation_fix_verification.json](legal_reranker_truncation_fix_verification.json). Hai file baseline `legal_reranker_report.md` và `legal_reranker_verification.json` được giữ nguyên từng byte. Baseline cũ vẫn là 34/135 cặp bị cắt, CPU 1.910,04 ms, MPS 755,90 ms; các số đo dưới đây là thí nghiệm mới.

## 1. Khảo sát, nguyên nhân và tương thích

Đã đọc implementation reranker, Hybrid Search/RRF, benchmark, tests, hai báo cáo baseline và schema của 1.815 chunks. Nguồn thực tế dùng `chunk_text`, `chunk_header`, `clause_ids`, `point_ids`, `is_annex`, `document_component_id` cùng metadata phân cấp đầy đủ. Task 6.1–6.4, source, BM25 artifact, dependencies và TODO không thay đổi trong lần sửa này.

Giới hạn 512 tính cả query, document và 4 special tokens của XLM-R. Code cũ dùng `truncation="only_second"`; vì vậy 34/135 cặp dài mất đuôi document, dù output vẫn chứa chuỗi chunk gốc. Cặp dài nhất 798 token. Constructor/CLI thực tế mặc định `warn`, không phải tên `truncate` trong prompt. Giữ nguyên default này, thêm `truncate` làm alias cùng hành vi/scores; `error` vẫn từ chối cặp dài. Không thay default sang window.

## 2. Thuật toán và bảo toàn nội dung

- `sliding_window`: tokenize query/document đầy đủ bằng tokenizer đúng revision; budget = 512 − query tokens − special tokens. Giữ nguyên query trong mọi cửa sổ, sử dụng trực tiếp các token IDs của document gốc, không decode/re-encode đoạn cắt. Overlap yêu cầu 64 tokens, tự giảm khi budget/span quá nhỏ để luôn tiến tới và không tạo gap.
- `legal_aware_window`: nhận diện ranh giới dòng Điều/Khoản/Điểm bằng offset của fast tokenizer, đối chiếu nhãn metadata hiện có. Ưu tiên kết thúc ở ranh giới tự nhiên và giữ một đơn vị còn vừa budget trong một window. Khoản/điểm quá dài được chia tiếp bằng token windows. Ở ranh giới pháp lý, overlap có thể giảm đến 0 để giữ đơn vị tiếp theo nguyên vẹn; đoạn quá dài dùng overlap theo budget.
- Header chỉ được lặp khi `chunk_header` là prefix chính xác trong nguồn và chiếm ≤1/3 budget. Sử dụng token IDs prefix gốc, tính vào budget, bỏ lặp header nếu cần để giữ trọn đơn vị luật. `added_header` ghi nội dung nguồn, số token và số token thêm theo từng window; mọi quyết định bỏ header có audit. Không tạo phần dẫn của điểm cha, không remap phụ lục sang Điều của văn bản chính.
- Mỗi window ≤512 token. Kiểm tra ranges half-open `[start,end)` theo document token gốc, tính hợp ranges, kiểm tra IDs/overlap và SHA-256 document tái dựng. Query quá dài, token coverage lỗi hoặc logits NaN/Inf gây lỗi rõ ràng, không trả kết quả một phần.
- Chunk score = `max(window_scores)`, raw logit, không phải xác suất. Mỗi ID chỉ trả một kết quả; tie giữa windows chọn window đầu; tie giữa chunks dùng thứ hạng RRF cũ rồi ID. Giữ nguyên chunk text, toàn bộ metadata, raw dense/BM25 scores/ranks và RRF.
- Output thêm `window_count`, `window_token_ranges`, `window_scores`, `selected_window_index`, `original_token_count`, `effective_token_count`, `full_document_coverage`, `added_header`. Hai token count này chỉ đếm document, không đếm query/header lặp; `pair_tokens_original` tính cả query/special, `pair_tokens_used` là pair của window được chọn. `last_run` audit đủ 15 ứng viên.

## 3. Coverage và chi phí token

| Policy | Cặp mất token | Cặp nhiều windows | Tổng windows | Windows/candidate | Tokens cặp đã xử lý | Document gốc / bao phủ |
|---|---:|---:|---:|---:|---:|---:|
| `truncate` | 34/135 | 0 | 135 | 1.0000 | 44,887 | 46,086 / 43,612 |
| `sliding_window` | 0/135 | 34 | 169 | 1.2519 | 49,881 | 46,086 / 46,086 |
| `legal_aware_window` | 0/135 | 34 | 169 | 1.2519 | 53,367 | 46,086 / 46,086 |

Các tổng token/windows tính một lượt trên 135 cặp, không nhân warm-up/lượt đo. Tokens đã xử lý bao gồm query, special, overlap và header lặp. Cả hai thiết bị có cùng ranges/counts. Window modes đều tái dựng đúng IDs nguồn cho 135/135 cặp, mọi pair nằm trong 512 tokens. Legal-aware thêm header nguồn ở 29 windows, tổng 2,833 header tokens.

## 4. Benchmark CPU và MPS

`BAAI/bge-reranker-base`, revision `2cfc18c9415c912f9d8155881c133215df768a70`, tokenizer cùng revision; FP32, batch 1, max_length 512, overlap yêu cầu 64. Apple M2 RAM 8 GiB, CPU 4 Torch threads; model cache có sẵn, không tải model/dependency. Mỗi device load một lần; chạy tuần tự 3 policies. Mỗi query/policy warm-up 1 lần rồi đo 3 lần, tổng 27 samples/policy/device. CPU và MPS chạy tuần tự, không chạy test/heavy inference đồng thời. Có synchronize MPS trước/sau inference. Đơn vị latency là một lần rerank toàn bộ 15 candidates, loại thời gian load và retrieval. Bảng là phân bố gộp 27 samples của 9 queries; mẫu còn ít, không phải SLA hoặc tải production.

| Device | Policy | Prepare mean ms | Inference mean ms | Aggregation/sort mean ms | Total mean ms | p50 ms | p95 ms |
|---|---|---:|---:|---:|---:|---:|---:|
| CPU | `truncate` | 22.50 | 1,805.49 | 3.40 | 1,831.39 | 1,879.04 | 2,538.41 |
| CPU | `sliding_window` | 16.18 | 2,059.33 | 2.96 | 2,078.47 | 2,173.50 | 3,011.39 |
| CPU | `legal_aware_window` | 17.37 | 2,258.61 | 2.60 | 2,278.61 | 2,413.46 | 3,487.89 |
| MPS | `truncate` | 24.40 | 737.90 | 4.34 | 766.66 | 797.56 | 981.37 |
| MPS | `sliding_window` | 18.86 | 944.27 | 3.28 | 966.43 | 905.92 | 1,525.06 |
| MPS | `legal_aware_window` | 20.79 | 1,482.42 | 2.98 | 1,506.21 | 1,645.55 | 2,199.44 |

`sort` là thời gian max pooling + tạo output + sorting; baseline gồm cả coverage audit. JSON lưu mean/p50/p95 từng stage và từng query, cùng toàn bộ samples. Các audit mới thêm overhead nhỏ vào baseline đo lại; không sửa số đo baseline lịch sử.

| Device | Policy | Process lifetime peak RSS GiB | MPS allocated max snapshot GiB | MPS driver max snapshot GiB |
|---|---|---:|---:|---:|
| CPU | `truncate` | 0.891 | — | — |
| CPU | `sliding_window` | 0.891 | — | — |
| CPU | `legal_aware_window` | 0.891 | — | — |
| MPS | `truncate` | 0.644 | 1.036 | 2.119 |
| MPS | `sliding_window` | 0.644 | 1.036 | 2.120 |
| MPS | `legal_aware_window` | 0.644 | 1.036 | 2.128 |

RSS lấy `ru_maxrss`: đỉnh toàn vòng đời process, bao gồm load và các policy đã chạy trước; không dùng để suy ra RAM tăng riêng của từng policy. MPS là snapshot sau lượt chạy, không phải GPU peak thực. RAM/GPU dùng chung bộ nhớ, không cộng hai số này. Cả window modes đều chưa đạt ≤100 ms; không đánh đồng khắc phục truncation với đạt hiệu năng.

## 5. So sánh thứ hạng và regression pháp lý

Bảng sau dùng CPU/batch 1 của thí nghiệm mới. Mỗi ô giữ nguyên `chunk_id` để phân biệt văn bản, Điều, phần chunk và phụ lục. JSON chứa scores/ranks/metadata hashes đầy đủ cho 15 ứng viên và mọi window. Không có relevance labels hợp lệ ánh xạ đủ 135 cặp này: không báo MRR@5/nDCG@5/Hit@5/accuracy. Kiểm tra Điều/Khoản/số hiệu là diagnostic cơ học, không dùng điều chỉnh score và không là ground truth pháp lý.

### `Điều 115` — `labor`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `labor_145_2020_n_cp_art115` | `labor_145_2020_n_cp_art115` | `labor_145_2020_n_cp_art115` | `labor_145_2020_n_cp_art115` |
| 2 | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` | `labor_45_2019_qh14_art115` | `labor_45_2019_qh14_art115` | `labor_45_2019_qh14_art115` |
| 3 | `labor_45_2019_qh14_art115` | `labor_145_2020_n_cp_art1` | `labor_145_2020_n_cp_art1` | `labor_145_2020_n_cp_art1` |
| 4 | `labor_45_2019_qh14_art135` | `labor_145_2020_n_cp_annex_vi_artpl-vi` | `labor_145_2020_n_cp_annex_vi_artpl-vi` | `labor_145_2020_n_cp_annex_vi_artpl-vi` |
| 5 | `labor_145_2020_n_cp_annex_iii_art3_part6` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` |

### `Khoản 2 Điều 20` — `labor`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `labor_12_2022_n_cp_art20` | `labor_12_2022_n_cp_art20` | `labor_12_2022_n_cp_art20` | `labor_12_2022_n_cp_art20` |
| 2 | `labor_145_2020_n_cp_art20` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` |
| 3 | `labor_145_2020_n_cp_annex_v_art11_part1` | `labor_45_2019_qh14_art20` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` |
| 4 | `labor_145_2020_n_cp_annex_iii_2_art2` | `labor_145_2020_n_cp_annex_v_artpl-v_part6` | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art20` |
| 5 | `labor_45_2019_qh14_art20` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | `labor_145_2020_n_cp_annex_v_artpl-v_part6` | `labor_145_2020_n_cp_annex_v_artpl-v_part6` |

### `tiền đặt cọc` — `housing`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `housing_91_2015_qh13_art328` | `housing_91_2015_qh13_art328` | `housing_91_2015_qh13_art328` | `housing_91_2015_qh13_art328` |
| 2 | `housing_91_2015_qh13_art552` | `housing_91_2015_qh13_art307` | `housing_91_2015_qh13_art307` | `housing_91_2015_qh13_art307` |
| 3 | `housing_91_2015_qh13_art561` | `housing_91_2015_qh13_art658` | `housing_91_2015_qh13_art658` | `housing_91_2015_qh13_art658` |
| 4 | `housing_91_2015_qh13_art280` | `housing_91_2015_qh13_art519` | `housing_91_2015_qh13_art519` | `housing_91_2015_qh13_art519` |
| 5 | `housing_91_2015_qh13_art440` | `housing_91_2015_qh13_art552` | `housing_91_2015_qh13_art552` | `housing_91_2015_qh13_art552` |

### `học phí đại học` — `education`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `education_34_2018_qh14_art1_part34` | `education_81_2021_n_cp_art11_part3` | `education_81_2021_n_cp_art11_part3` | `education_34_2018_qh14_art1_part34` |
| 2 | `education_81_2021_n_cp_art11_part6` | `education_34_2018_qh14_art1_part34` | `education_34_2018_qh14_art1_part34` | `education_81_2021_n_cp_art11_part3` |
| 3 | `education_81_2021_n_cp_art11_part4` | `education_81_2021_n_cp_art11_part5` | `education_81_2021_n_cp_art11_part5` | `education_81_2021_n_cp_art11_part5` |
| 4 | `education_81_2021_n_cp_art11_part5` | `education_81_2021_n_cp_art11_part1` | `education_81_2021_n_cp_art11_part1` | `education_81_2021_n_cp_art11_part1` |
| 5 | `education_81_2021_n_cp_art11_part1` | `education_81_2021_n_cp_art11_part2` | `education_81_2021_n_cp_art11_part2` | `education_81_2021_n_cp_art11_part2` |

### `hợp đồng lao động` — `labor`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art13` | `labor_45_2019_qh14_art13` | `labor_45_2019_qh14_art13` |
| 2 | `labor_45_2019_qh14_art28` | `labor_45_2019_qh14_art14` | `labor_45_2019_qh14_art14` | `labor_45_2019_qh14_art14` |
| 3 | `labor_45_2019_qh14_art14` | `labor_45_2019_qh14_art21` | `labor_45_2019_qh14_art21` | `labor_45_2019_qh14_art21` |
| 4 | `labor_45_2019_qh14_art22` | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art20` |
| 5 | `labor_45_2019_qh14_art13` | `labor_45_2019_qh14_art22` | `labor_45_2019_qh14_art22` | `labor_45_2019_qh14_art22` |

### `quyền yêu cầu` — `housing`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `housing_91_2015_qh13_art365` | `housing_91_2015_qh13_art365` | `housing_91_2015_qh13_art365` | `housing_91_2015_qh13_art365` |
| 2 | `housing_91_2015_qh13_art170` | `housing_91_2015_qh13_art169` | `housing_91_2015_qh13_art169` | `housing_91_2015_qh13_art169` |
| 3 | `housing_91_2015_qh13_art340` | `housing_91_2015_qh13_art447` | `housing_91_2015_qh13_art447` | `housing_91_2015_qh13_art447` |
| 4 | `housing_91_2015_qh13_art368` | `housing_91_2015_qh13_art582` | `housing_91_2015_qh13_art582` | `housing_91_2015_qh13_art582` |
| 5 | `housing_91_2015_qh13_art169` | `housing_91_2015_qh13_art368` | `housing_91_2015_qh13_art368` | `housing_91_2015_qh13_art368` |

### `45/2019/QH14` — `labor`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `labor_45_2019_qh14_art110` | `labor_45_2019_qh14_art45` | `labor_45_2019_qh14_art45` | `labor_45_2019_qh14_art45` |
| 2 | `labor_45_2019_qh14_art45` | `labor_45_2019_qh14_art159` | `labor_45_2019_qh14_art159` | `labor_45_2019_qh14_art159` |
| 3 | `labor_45_2019_qh14_art106` | `labor_45_2019_qh14_art124` | `labor_45_2019_qh14_art124` | `labor_45_2019_qh14_art124` |
| 4 | `labor_45_2019_qh14_art159` | `labor_45_2019_qh14_art206` | `labor_45_2019_qh14_art206` | `labor_45_2019_qh14_art206` |
| 5 | `labor_145_2020_n_cp_annex_iii_art4_part5` | `labor_45_2019_qh14_art106` | `labor_45_2019_qh14_art106` | `labor_45_2019_qh14_art106` |

### `Điều 115 45/2019/QH14` — `labor`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `labor_145_2020_n_cp_annex_iii_art4_part5` | `labor_45_2019_qh14_art115` | `labor_45_2019_qh14_art115` | `labor_45_2019_qh14_art115` |
| 2 | `labor_45_2019_qh14_art115` | `labor_45_2019_qh14_art135` | `labor_45_2019_qh14_art135` | `labor_45_2019_qh14_art135` |
| 3 | `labor_145_2020_n_cp_annex_v_art10` | `labor_45_2019_qh14_art45` | `labor_45_2019_qh14_art45` | `labor_45_2019_qh14_art45` |
| 4 | `labor_145_2020_n_cp_annex_i_artpl-i_part1` | `labor_45_2019_qh14_art159` | `labor_45_2019_qh14_art159` | `labor_45_2019_qh14_art159` |
| 5 | `labor_45_2019_qh14_art159` | `labor_145_2020_n_cp_annex_iii_art4_part3` | `labor_145_2020_n_cp_annex_iii_art4_part3` | `labor_145_2020_n_cp_annex_iii_art4_part3` |

### `Khoản 2 Điều 20 45/2019/QH14` — `labor`

| Hạng | Hybrid | Truncate | Sliding | Legal-aware |
|---:|---|---|---|---|
| 1 | `labor_145_2020_n_cp_annex_v_art11_part1` | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art20` |
| 2 | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art2` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | `labor_45_2019_qh14_art2` |
| 3 | `labor_145_2020_n_cp_annex_iii_artpl-iii_part2` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | `labor_45_2019_qh14_art2` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` |
| 4 | `labor_145_2020_n_cp_annex_iii_art1` | `labor_145_2020_n_cp_annex_i_artpl-i_part1` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` |
| 5 | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | `labor_145_2020_n_cp_annex_iii_art3_part1` | `labor_145_2020_n_cp_annex_i_artpl-i_part1` | `labor_145_2020_n_cp_annex_iii_art3_part1` |

### Đối chiếu bắt buộc

Các nhận xét bên dưới phân biệt biến động thứ hạng với chất lượng pháp lý đã được gán nhãn. Query chỉ có Điều/Khoản mà thiếu số hiệu có thể trỏ nhiều văn bản; không tự chọn một văn bản làm đáp án duy nhất.

- `Điều 115`: Top-1 giữ `labor_145_2020_n_cp_art115` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `Khoản 2 Điều 20`: Top-1 giữ `labor_12_2022_n_cp_art20` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `tiền đặt cọc`: Top-1 giữ `housing_91_2015_qh13_art328` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `học phí đại học`: Top-1 truncate `education_81_2021_n_cp_art11_part3`; legal_aware_window: `education_34_2018_qh14_art1_part34`. Cần relevance labels để kết luận tăng/giảm accuracy.
- `hợp đồng lao động`: Top-1 giữ `labor_45_2019_qh14_art13` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `quyền yêu cầu`: Top-1 giữ `housing_91_2015_qh13_art365` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `45/2019/QH14`: Top-1 giữ `labor_45_2019_qh14_art45` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `Điều 115 45/2019/QH14`: Top-1 giữ `labor_45_2019_qh14_art115` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.
- `Khoản 2 Điều 20 45/2019/QH14`: Top-1 giữ `labor_45_2019_qh14_art20` ở cả ba modes; xem bảng để kiểm tra các vị trí còn lại.

Đối với `Khoản 2 Điều 20`, theo dõi riêng Điều 20 Nghị định 145 và các chunk phụ lục; giữ `is_annex`/component nguồn thay vì coi nhãn Điều giống nhau là cùng căn cứ. Dấu — nghĩa là không nằm trong 15 candidates ban đầu:

| Query | Chunk | Hybrid rank | Truncate rank | Sliding rank | Legal-aware rank |
|---|---|---:|---:|---:|---:|
| `Khoản 2 Điều 20` | `labor_145_2020_n_cp_art20` | 2 | 7 | 7 | 7 |
| `Khoản 2 Điều 20` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | 15 | 2 | 3 | 3 |
| `Khoản 2 Điều 20` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | 8 | 5 | 2 | 2 |
| `Khoản 2 Điều 20` | `labor_45_2019_qh14_art20` | 5 | 3 | 4 | 4 |
| `Khoản 2 Điều 20 45/2019/QH14` | `labor_145_2020_n_cp_art20` | — | — | — | — |
| `Khoản 2 Điều 20 45/2019/QH14` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | 15 | 3 | 4 | 3 |
| `Khoản 2 Điều 20 45/2019/QH14` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | 5 | 6 | 2 | 4 |
| `Khoản 2 Điều 20 45/2019/QH14` | `labor_45_2019_qh14_art20` | 2 | 1 | 1 | 1 |

`Khoản 2 Điều 20`: Điều 20 Nghị định 145 vẫn hạng 7 ở cả ba modes (Hybrid hạng 2); Điều 20 Bộ luật Lao động từ hạng 3 xuống 4 ở hai window modes. Phụ lục III part13 từ hạng 2 xuống 3, nhưng phụ lục IV part1 lại từ 5 lên 2: regression căn cứ vẫn tồn tại và có suy giảm thứ hạng của một ứng viên khớp Điều. Với query kèm `45/2019/QH14`, phụ lục IV part1 lên hạng 2 ở sliding; legal-aware hạ xuống 4, là cải thiện diagnostic so với sliding, nhưng vẫn cao hơn baseline vốn ngoài Top-5. Top-1 có số hiệu giữ đúng các anchor metadata ở cả ba modes. Cơ chế window không giải quyết triệt để regression căn cứ: các phụ lục không khớp Điều được hỏi vẫn có thể được max pooling nâng hạng; cần đọc thứ hạng cụ thể trên bảng, không tuyên bố full coverage đã sửa được legal ranking. Với các query có số hiệu, kiểm tra chặt law_id/article_number/clause_ids và phụ lục riêng; với query chủ đề rộng như học phí, đổi Top-1 giữa hai văn bản là biến động cần đánh giá thủ công, chưa có bằng chứng để gán nhãn tốt hơn.

## 6. Kiểm thử và bằng chứng bảo toàn

Kết quả: **334 PASS, 2 SKIPPED, 0 FAIL**. Bao gồm unit tests mới; inference thực với model cache cho đủ 9×15 cặp; regression Task 6.1–6.5 và Hybrid integration với Qdrant thật. Hai test ghi/ensure/import live vẫn opt-in và không bật, theo ràng buộc không sửa collection. Thay vào đó kiểm tra collection hiện hữu bằng scroll/count/schema và pipeline read-only.

Tests mới bao phủ: ngắn/vừa 512/vượt 512/cặp 798/nhiều windows; query dài/budget hết; 4 special tokens; overlap nhỏ/lớn; gap/IDs sai; ranh giới khoản/điểm; đơn vị còn vừa phải giữ trọn; khoản/điểm quá dài; đuôi có ngoại lệ, phủ định, tiền và thời hạn; phụ lục trùng số Điều; header không đúng prefix/quá dài; max logit/tie; duplicate IDs/empty/logits lỗi; metadata/RRF; default warn/alias truncate/error; phục hồi fixture tái lập và từ chối ghi đè baseline. Integration trích token IDs từ model inputs thật và tái dựng document độc lập, kiểm tra cả hai window modes.

Baseline mới tái lập đúng Top-5 của 9/9 query cũ, độ lệch tối đa toàn bộ 135 raw logits: 8.5830688e-06.

| Policy | CPU/MPS cùng Top-5 | Max absolute window-logit delta |
|---|---:|---:|
| `truncate` | 9/9 | 2.3938715e-05 |
| `sliding_window` | 9/9 | 2.3938715e-05 |
| `legal_aware_window` | 9/9 | 2.3938715e-05 |

Tolerance tests: atol=1e-4, rtol=1e-4; cùng ranges và selected results, không đòi float32 khác thiết bị giống bit. Fixture giữ nguyên query/candidate order/scores/text/metadata; canonical SHA-256 `f39ea75d4ea9766613bfe2b7ee12e3ce05af3d1480c1fc6fab436e00e8e528c2`.

SHA-256 nguồn và BM25 giữ nguyên:

- Source: `20fc818b1515e7eec5c421304dca1180864371a159a134e5f620f3c2bad4a811`.
- BM25: `bcbef22ce1cc61e6a45c67821d891e6f48cf133832b3919ecba78fd67bdbb842`.

Đã so sánh hash toàn bộ 716 file có trước lần sửa: chỉ `backend/src/rerank.py` và `backend/benchmark_reranker.py` thay đổi; `TODO.md`, tests cũ, báo cáo baseline và Task 6.1–6.4 giữ nguyên. Live verification quét đủ 1.815 ID/payload/vector 1024 chiều, so sánh schema/count/hash trước/sau CLI với snapshot baseline; payload trùng nguồn, UUID mapping đúng, vectors finite. HTTP chỉ GET hoặc POST search/scroll/count; không có request ghi. Kết quả chi tiết trong `live_pipeline` của JSON.

## 7. Cách tái lập

Dùng môi trường Python đã có đủ dependencies/model cache (trong phiên này `/tmp/legal_task64_venv/bin/python`). Không cần lại fixture tạm cũ: phục hồi chính xác từ audit baseline và corpus đã kiểm tra hash.

```bash
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false
python -m backend.benchmark_reranker restore_candidates --output /tmp/task65_candidates_restored.json
python -m backend.benchmark_reranker compare_windows --candidates /tmp/task65_candidates_restored.json --output /tmp/task65_cpu_windows.json --device cpu --runs 3 --warmup 1 --window-batch-size 1 --window-overlap 64
python -m backend.benchmark_reranker compare_windows --candidates /tmp/task65_candidates_restored.json --output /tmp/task65_mps_windows.json --device mps --runs 3 --warmup 1 --window-batch-size 1 --window-overlap 64
RUN_WINDOW_INTEGRATION=1 WINDOW_COMPARE_PATH=docs/legal_reranker_truncation_fix_verification.json RUN_RERANKER_INTEGRATION=1 RERANKER_CANDIDATES_PATH=/tmp/task65_candidates_restored.json RERANKER_TEST_DEVICE=cpu RUN_HYBRID_INTEGRATION=1 python -m pytest tests/test_reranker_windows.py tests/test_legal_reranker.py tests/test_hybrid_search.py tests/test_bm25_search.py tests/test_qdrant_vector_manager.py tests/test_import_data.py -q
python -m backend.src.rerank "Khoản 2 Điều 20 45/2019/QH14" --domain labor --device mps --batch-size 1 --truncation-policy legal_aware_window
```

So sánh thiết bị trong test sử dụng JSON bằng chứng của lần đo này. Muốn đối chiếu hai lượt đo mới, tạo JSON chứa `{"cpu": <CPU output>, "mps": <MPS output>}` và truyền đường dẫn đó qua `WINDOW_COMPARE_PATH`. Benchmark từ chối candidates khác baseline và output trùng source/BM25/hai báo cáo baseline; không ghi đè số đo cũ.

## 8. Git diff và file bàn giao

- Cập nhật `backend/src/rerank.py`: policies, inference windows, max pooling, fields/audit/CLI; giữ baseline và error.
- Cập nhật `backend/benchmark_reranker.py`: phục hồi candidates, đo ba policies, timings/memory/ranking và guard báo cáo cũ.
- Thêm `backend/src/rerank_windows.py`: token-ID planner, legal boundaries, header/budget và coverage.
- Thêm `tests/test_reranker_windows.py`: unit/integration/regression mới; không sửa tests baseline.
- Thêm báo cáo này và `docs/legal_reranker_truncation_fix_verification.json`.

Working tree trước khi làm đã có thay đổi `TODO.md` và các file Task 6.5 chưa tracked; không commit/stage hoặc ghi đè chúng. `git diff --check` và whitespace check cho các file mới đều sạch; JSON hợp lệ. Danh sách thay đổi ở đây so với snapshot đầu lần sửa, vì diff với HEAD còn chứa công việc trước đó.

## 9. Giới hạn và kết luận nghiệm thu

Sửa truncation đạt coverage 100% trên tất cả đầu vào hợp lệ đã kiểm tra; 34 cặp dài được xử lý nhiều windows, không mất đuôi âm thầm. Giữ corpus, metadata, IDs/RRF và các task trước. Có benchmark thật CPU/MPS, regression ranking và tests.

Coverage đủ không chứng minh model hiểu toàn bộ Điều: các điều kiện/ngoại lệ cách xa nhau có thể nằm khác windows; max pooling chỉ chọn một bằng chứng mạnh và có thiên lệch ưu tiên chunk nhiều windows. Parser ranh giới dựa nhãn đầu dòng và metadata có sẵn, có thể nhầm số dòng bảng với khoản; đây là gợi ý cấu trúc, không chứng nhận căn cứ. Mô hình không được fine-tune thêm cho nhiệm vụ này; không có đánh giá pháp lý gán nhãn để chứng minh chất lượng toàn diện.

**Không đề xuất bật `legal_aware_window` làm default hiện tại.** Đã loại bỏ mất token nhưng chưa đạt ≤100 ms và vẫn có regression căn cứ/phụ lục. Cho phép bật tường minh khi cần ưu tiên coverage, đồng thời đánh giá thủ công và đo latency trên workload thực. Nghiệm thu sửa truncation và mục tiêu latency của toàn Task 6.5 là hai trạng thái độc lập.
