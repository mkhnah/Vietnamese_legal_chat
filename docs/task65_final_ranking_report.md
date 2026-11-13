# Task 6.5 — Final legal ranking verification

**Ngày kiểm chứng: 13/11/2026. TASK 6.5: FUNCTIONALLY COMPLETE – PERFORMANCE PENDING.**

Bằng chứng: [task65_final_verification.json](task65_final_verification.json). Citation-aware hoạt động opt-in; default vẫn `warn` / `cross_encoder` / FP32. Đây là diagnostic trên đúng 9 queries, 15 candidates/query. Không gán nhãn relevance hoặc triển khai đánh giá Retrieval toàn hệ thống.

## 1. Phạm vi, khảo sát và baseline

Đã đọc `backend/src/search.py`, `rerank.py`, `rerank_windows.py`, `backend/benchmark_reranker.py`, `tests/test_legal_reranker.py`, `tests/test_reranker_windows.py`, hai báo cáo và hai verification JSON của baseline/truncation fix; đối chiếu schema 1.815 chunks, Settings và artifact BM25. Kiểm tra thêm benchmark 150 câu hiện hữu: cả 150 `needs_review`; không chỉnh sửa, gán nhãn hoặc dùng bộ này tính metrics trong nhiệm vụ hiện tại.

Snapshot trước sửa gồm 720 file. Có sẵn thay đổi chưa commit trong TODO và các file Task 6.5; giữ nguyên chúng. Chỉ hai file có trước được sửa trong lần này: `backend/src/rerank.py`, `backend/benchmark_reranker.py`. Bốn báo cáo cũ giữ nguyên byte/hash. Kiểm thử baseline offline trước sửa: 331 PASS/5 SKIPPED do chưa bật integration; mốc lịch sử chạy integration vẫn là 334 PASS/2 SKIPPED.

## 2. Root cause dựa trên dữ liệu thực

`Khoản 2 Điều 20` không nêu văn bản. Cả ba Điều 20 của Nghị định 12, Nghị định 145 và Bộ luật Lao động đều là ứng viên có cùng anchor; không xác định một văn bản duy nhất từ query này. Retrieval đã lấy được đủ ba; vấn đề hạ Nghị định 145 khỏi Top-5 xảy ra sau reranking.

| Chunk | RRF rank | Warn rank | Legal-aware rank | Citation-aware rank | Legal-aware raw logit | Window scores | Selected |
|---|---:|---:|---:|---:|---:|---|---:|
| `labor_12_2022_n_cp_art20` | 1 | 1 | 1 | 1 | 0.646366 | 0.646366 | 0 |
| `labor_145_2020_n_cp_art20` | 2 | 7 | 7 | 3 | -2.741511 | -2.741511 | 0 |
| `labor_45_2019_qh14_art20` | 5 | 3 | 4 | 2 | -1.251081 | -1.251081 | 0 |
| `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | 8 | 5 | 2 | 8 | -0.275523 | -1.928179, -0.275523 | 1 |
| `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` | 15 | 2 | 3 | 9 | -0.930686 | -0.930686, -3.610898 | 0 |

- Nghị định 145 Điều 20 chỉ có một window, cặp 334 tokens; raw logit −2,741511 không do truncation hoặc header lặp. Cross-Encoder xếp nó thấp hơn các đoạn biểu mẫu có liên hệ ngữ nghĩa. Score không chứa ràng buộc metadata.
- Phụ lục IV part1 có hai windows; window thứ hai được chọn, source token range `[440, 600]`, thêm 83 tokens header nguồn. Max pooling nâng logit từ −1,928179 lên −0,275523 so với window đầu. Vì thế phụ lục từ hạng 5 ở truncate lên hạng 2 ở legal-aware dù `article_number=pl-iv`, `is_annex=true`. Metadata có sẵn thông tin phân biệt; baseline chưa sử dụng nó trong ordering.
- Phụ lục III part13 chọn window đầu; điểm vẫn −0,930686. Trường hợp này cho thấy chunk phụ lục còn có thể được xếp cao ngay cả khi max pooling không tăng điểm.
- Header ghi rõ nguồn/phụ lục và chiếm budget; nó không cưỡng chế model tuân theo citation. Đối chiếu sliding cùng dữ liệu cho thấy score phụ lục IV là −0,623239, nhưng các mode khác cả header/window construction. Chưa cô lập ảnh hưởng nhân quả của header và không thực hiện Ablation Study.

**Nội dung source của selected window phụ lục IV** (chỉ trích xuất phục vụ audit, không decode/re-encode cho inference):

>  trong bằng chấm công thì không bắt buộc có các cột này trong bản thỏa thuận.
> (3) Có thể ghi thỏa thuận riêng theo từng ngày hoặc theo tuần, theo tháng hoặc thỏa thuận kết hợp nhiều nội dung về thời giờ làm thêm.
> Mẫu số 02/PLIV
> TÊN CƠ QUAN CHỦ QUẢN TÊN DOANH NGHIỆP, CƠ SỞ SẢN XUẤT, KINH DOANH ________ Số: ............. V/v: Tổ chức làm thêm từ trên 200 giờ đến 300 giờ trong năm	CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM Độc lập - Tự do - Hạnh phúc ________________________ ...., ngày .... tháng ... năm ....
> Kính gửi: Sở Lao động - Thương binh và Xã hội

JSON ghi nguyên văn selected source span, header bổ sung, window scores, metadata và ranks của toàn bộ 15 candidates cho cả hai query trọng tâm.

`Khoản 2 Điều 20 45/2019/QH14` có số hiệu tường minh: Điều 20 Bộ luật Lao động là ứng viên duy nhất trong 15 khớp đầy đủ law/article/clause/component. Logit tăng từ −1,251081 ở query không số hiệu lên 4,341896; Top-1 vốn đã đúng anchor và giữ nguyên sau citation-aware. Điều 20 Nghị định 145 không có trong Top-15 của query kèm số hiệu; reranker không tạo thêm ứng viên.

## 3. Citation validation và quy tắc ordering

`backend/src/legal_citation.py` chuẩn hóa Unicode NFKC, khoảng trắng/dấu gạch và số hiệu (ví dụ NĐ/ND); parse riêng law/article/clause/point/component/annex_label, có cờ explicit và ambiguous_scope. Nhiều tham chiếu được giữ thành các nhóm riêng; không lấy law của nhóm A ghép với Điều của nhóm B. Khi không xác định chắc phạm vi nhiều Khoản/Điểm, đánh dấu chưa xác định. Query không có law_id không được gán một law_id.

Đối chiếu nhãn chính xác, không dùng substring Điều 20/200. `is_annex`, `document_component_id` và nhãn phụ lục phân biệt body với annex. Attached regulation được giữ là thành phần riêng và cần scope tường minh; không tự đồng nhất mọi văn bản đính kèm với điều luật chính. Clause/point cùng có trong hai danh sách phẳng chưa chứng minh cùng cha: kiểm tra nhãn đầu dòng trong nguồn để xác nhận parentage. Metadata thiếu → UNRESOLVED; metadata mâu thuẫn heading/header/component → MISMATCH hoặc UNRESOLVED, kèm reason.

`ranking_strategy="citation_aware"` dùng lexicographic key giảm dần:

```text
(status_tier, law_check, article_check, clause_check, point_check, component_check,
 parent_check, annex_check, raw_logit, -original_rrf_rank)
status_tier: MATCH=2, UNRESOLVED=1, MISMATCH=0
check: True=2, unknown/not-requested=1, False=0
```

Một nhóm tham chiếu khớp đầy đủ đủ để ứng viên được ưu tiên; không chứng nhận nó trả lời đầy đủ query cần nhiều căn cứ. Query không citation giữ ordering raw logit/RRF. Nếu không ứng viên khớp đầy đủ, giữ đủ candidates và công khai `KEEP_ALL_WITH_UNVERIFIED_CITATION`. Các vị trí backfill MISMATCH vẫn có thể xuất hiện; caller phải đọc citation_audit, không coi toàn Top-5 là căn cứ đã xác minh.

`rerank_score` và `score`/`rrf_score` giữ nguyên. `citation_match_score` là tỷ lệ checks True/total checks trong nhóm được chọn, chỉ là diagnostic, không dùng làm xác suất. `final_ranking_score=null` vì không cộng điểm scalar; `final_ranking_key` lưu tuple thực tế. Cả 15 ứng viên được chấm và có audit; cách này cho phép nâng một ứng viên từ rank 7 thay vì chỉ sort lại output Top-5.

## 4. Diagnostic 9 query — CPU FP32/batch 1

Dùng fixture gốc có canonical SHA-256 `f39ea75d4ea9766613bfe2b7ee12e3ce05af3d1480c1fc6fab436e00e8e528c2`. Model/tokenizer cùng revision `2cfc18c9415c912f9d8155881c133215df768a70`, max_length 512, overlap 64. Citation-aware trong bảng chạy trên legal-aware windows. Mỗi ô sau Hybrid có dạng `chunk_id` [RRF rank → final rank; raw logit; citation status; MAIN/ANNEX]. Không có nhãn ground truth mới, không tính accuracy/MRR/nDCG/Recall.

### `Điều 115`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `labor_145_2020_n_cp_art115` | `labor_145_2020_n_cp_art115` [1→1; 5.3102; MATCH; MAIN] | `labor_145_2020_n_cp_art115` [1→1; 5.3102; MATCH; MAIN] | `labor_145_2020_n_cp_art115` [1→1; 5.3102; MATCH; MAIN] | `labor_145_2020_n_cp_art115` [1→1; 5.3102; MATCH; MAIN] |
| 2 | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` | `labor_45_2019_qh14_art115` [3→2; 4.8010; MATCH; MAIN] | `labor_45_2019_qh14_art115` [3→2; 4.8010; MATCH; MAIN] | `labor_45_2019_qh14_art115` [3→2; 4.8010; MATCH; MAIN] | `labor_45_2019_qh14_art115` [3→2; 4.8010; MATCH; MAIN] |
| 3 | `labor_45_2019_qh14_art115` | `labor_145_2020_n_cp_art1` [10→3; -2.0096; MISMATCH; MAIN] | `labor_145_2020_n_cp_art1` [10→3; -2.0096; MISMATCH; MAIN] | `labor_145_2020_n_cp_art1` [10→3; -2.0096; MISMATCH; MAIN] | `labor_145_2020_n_cp_art1` [10→3; -2.0096; MISMATCH; MAIN] |
| 4 | `labor_45_2019_qh14_art135` | `labor_145_2020_n_cp_annex_vi_artpl-vi` [15→4; -2.9765; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_vi_artpl-vi` [15→4; -2.9765; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_vi_artpl-vi` [15→4; -2.9765; MISMATCH; ANNEX] | `labor_45_2019_qh14_art135` [4→4; -5.0039; MISMATCH; MAIN] |
| 5 | `labor_145_2020_n_cp_annex_iii_art3_part6` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` [2→5; -4.2408; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` [2→5; -4.2408; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_artpl-iii_part9` [2→5; -3.9494; MISMATCH; ANNEX] | `labor_145_2020_n_cp_art112` [6→5; -6.0266; MISMATCH; MAIN] |

### `Khoản 2 Điều 20`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `labor_12_2022_n_cp_art20` | `labor_12_2022_n_cp_art20` [1→1; 0.6464; MATCH; MAIN] | `labor_12_2022_n_cp_art20` [1→1; 0.6464; MATCH; MAIN] | `labor_12_2022_n_cp_art20` [1→1; 0.6464; MATCH; MAIN] | `labor_12_2022_n_cp_art20` [1→1; 0.6464; MATCH; MAIN] |
| 2 | `labor_145_2020_n_cp_art20` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` [15→2; -0.9307; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` [8→2; -0.6232; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` [8→2; -0.2755; MISMATCH; ANNEX] | `labor_45_2019_qh14_art20` [5→2; -1.2511; MATCH; MAIN] |
| 3 | `labor_145_2020_n_cp_annex_v_art11_part1` | `labor_45_2019_qh14_art20` [5→3; -1.2511; MATCH; MAIN] | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` [15→3; -0.9307; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` [15→3; -0.9307; MISMATCH; ANNEX] | `labor_145_2020_n_cp_art20` [2→3; -2.7415; MATCH; MAIN] |
| 4 | `labor_145_2020_n_cp_annex_iii_2_art2` | `labor_145_2020_n_cp_annex_v_artpl-v_part6` [6→4; -1.7900; MISMATCH; ANNEX] | `labor_45_2019_qh14_art20` [5→4; -1.2511; MATCH; MAIN] | `labor_45_2019_qh14_art20` [5→4; -1.2511; MATCH; MAIN] | `labor_45_2019_qh14_art2` [14→4; -2.1347; MISMATCH; MAIN] |
| 5 | `labor_45_2019_qh14_art20` | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` [8→5; -1.9282; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_v_artpl-v_part6` [6→5; -1.7900; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_v_artpl-v_part6` [6→5; -1.5932; MISMATCH; ANNEX] | `labor_12_2022_n_cp_art35_part2` [11→5; -3.3168; MISMATCH; MAIN] |

### `tiền đặt cọc`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `housing_91_2015_qh13_art328` | `housing_91_2015_qh13_art328` [1→1; 3.1545; NO_CITATION; MAIN] | `housing_91_2015_qh13_art328` [1→1; 3.1545; NO_CITATION; MAIN] | `housing_91_2015_qh13_art328` [1→1; 3.1545; NO_CITATION; MAIN] | `housing_91_2015_qh13_art328` [1→1; 3.1545; NO_CITATION; MAIN] |
| 2 | `housing_91_2015_qh13_art552` | `housing_91_2015_qh13_art307` [7→2; 0.2704; NO_CITATION; MAIN] | `housing_91_2015_qh13_art307` [7→2; 0.2704; NO_CITATION; MAIN] | `housing_91_2015_qh13_art307` [7→2; 0.2704; NO_CITATION; MAIN] | `housing_91_2015_qh13_art307` [7→2; 0.2704; NO_CITATION; MAIN] |
| 3 | `housing_91_2015_qh13_art561` | `housing_91_2015_qh13_art658` [15→3; -0.2214; NO_CITATION; MAIN] | `housing_91_2015_qh13_art658` [15→3; -0.2214; NO_CITATION; MAIN] | `housing_91_2015_qh13_art658` [15→3; -0.2214; NO_CITATION; MAIN] | `housing_91_2015_qh13_art658` [15→3; -0.2214; NO_CITATION; MAIN] |
| 4 | `housing_91_2015_qh13_art280` | `housing_91_2015_qh13_art519` [6→4; -0.3368; NO_CITATION; MAIN] | `housing_91_2015_qh13_art519` [6→4; -0.3368; NO_CITATION; MAIN] | `housing_91_2015_qh13_art519` [6→4; -0.3368; NO_CITATION; MAIN] | `housing_91_2015_qh13_art519` [6→4; -0.3368; NO_CITATION; MAIN] |
| 5 | `housing_91_2015_qh13_art440` | `housing_91_2015_qh13_art552` [2→5; -0.4510; NO_CITATION; MAIN] | `housing_91_2015_qh13_art552` [2→5; -0.4510; NO_CITATION; MAIN] | `housing_91_2015_qh13_art552` [2→5; -0.4510; NO_CITATION; MAIN] | `housing_91_2015_qh13_art552` [2→5; -0.4510; NO_CITATION; MAIN] |

### `học phí đại học`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `education_34_2018_qh14_art1_part34` | `education_81_2021_n_cp_art11_part3` [6→1; 5.4766; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part3` [6→1; 5.4766; NO_CITATION; MAIN] | `education_34_2018_qh14_art1_part34` [1→1; 5.3560; NO_CITATION; MAIN] | `education_34_2018_qh14_art1_part34` [1→1; 5.3560; NO_CITATION; MAIN] |
| 2 | `education_81_2021_n_cp_art11_part6` | `education_34_2018_qh14_art1_part34` [1→2; 5.3560; NO_CITATION; MAIN] | `education_34_2018_qh14_art1_part34` [1→2; 5.3560; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part3` [6→2; 5.3051; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part3` [6→2; 5.3051; NO_CITATION; MAIN] |
| 3 | `education_81_2021_n_cp_art11_part4` | `education_81_2021_n_cp_art11_part5` [4→3; 4.8485; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part5` [4→3; 4.8485; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part5` [4→3; 4.8485; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part5` [4→3; 4.8485; NO_CITATION; MAIN] |
| 4 | `education_81_2021_n_cp_art11_part5` | `education_81_2021_n_cp_art11_part1` [5→4; 4.6720; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part1` [5→4; 4.6720; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part1` [5→4; 4.6720; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part1` [5→4; 4.6720; NO_CITATION; MAIN] |
| 5 | `education_81_2021_n_cp_art11_part1` | `education_81_2021_n_cp_art11_part2` [9→5; 4.0841; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part2` [9→5; 4.0841; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part2` [9→5; 4.0841; NO_CITATION; MAIN] | `education_81_2021_n_cp_art11_part2` [9→5; 4.0841; NO_CITATION; MAIN] |

### `hợp đồng lao động`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art13` [5→1; 8.7532; NO_CITATION; MAIN] | `labor_45_2019_qh14_art13` [5→1; 8.7532; NO_CITATION; MAIN] | `labor_45_2019_qh14_art13` [5→1; 8.7532; NO_CITATION; MAIN] | `labor_45_2019_qh14_art13` [5→1; 8.7532; NO_CITATION; MAIN] |
| 2 | `labor_45_2019_qh14_art28` | `labor_45_2019_qh14_art14` [3→2; 6.9761; NO_CITATION; MAIN] | `labor_45_2019_qh14_art14` [3→2; 6.9761; NO_CITATION; MAIN] | `labor_45_2019_qh14_art14` [3→2; 6.9761; NO_CITATION; MAIN] | `labor_45_2019_qh14_art14` [3→2; 6.9761; NO_CITATION; MAIN] |
| 3 | `labor_45_2019_qh14_art14` | `labor_45_2019_qh14_art21` [8→3; 6.8128; NO_CITATION; MAIN] | `labor_45_2019_qh14_art21` [8→3; 6.8128; NO_CITATION; MAIN] | `labor_45_2019_qh14_art21` [8→3; 6.9156; NO_CITATION; MAIN] | `labor_45_2019_qh14_art21` [8→3; 6.9156; NO_CITATION; MAIN] |
| 4 | `labor_45_2019_qh14_art22` | `labor_45_2019_qh14_art20` [1→4; 6.1804; NO_CITATION; MAIN] | `labor_45_2019_qh14_art20` [1→4; 6.1804; NO_CITATION; MAIN] | `labor_45_2019_qh14_art20` [1→4; 6.1804; NO_CITATION; MAIN] | `labor_45_2019_qh14_art20` [1→4; 6.1804; NO_CITATION; MAIN] |
| 5 | `labor_45_2019_qh14_art13` | `labor_45_2019_qh14_art22` [4→5; 5.3158; NO_CITATION; MAIN] | `labor_45_2019_qh14_art22` [4→5; 5.3158; NO_CITATION; MAIN] | `labor_45_2019_qh14_art22` [4→5; 5.3158; NO_CITATION; MAIN] | `labor_45_2019_qh14_art22` [4→5; 5.3158; NO_CITATION; MAIN] |

### `quyền yêu cầu`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `housing_91_2015_qh13_art365` | `housing_91_2015_qh13_art365` [1→1; 3.4273; NO_CITATION; MAIN] | `housing_91_2015_qh13_art365` [1→1; 3.4273; NO_CITATION; MAIN] | `housing_91_2015_qh13_art365` [1→1; 3.4273; NO_CITATION; MAIN] | `housing_91_2015_qh13_art365` [1→1; 3.4273; NO_CITATION; MAIN] |
| 2 | `housing_91_2015_qh13_art170` | `housing_91_2015_qh13_art169` [5→2; 2.3149; NO_CITATION; MAIN] | `housing_91_2015_qh13_art169` [5→2; 2.3149; NO_CITATION; MAIN] | `housing_91_2015_qh13_art169` [5→2; 2.3149; NO_CITATION; MAIN] | `housing_91_2015_qh13_art169` [5→2; 2.3149; NO_CITATION; MAIN] |
| 3 | `housing_91_2015_qh13_art340` | `housing_91_2015_qh13_art447` [6→3; 1.2256; NO_CITATION; MAIN] | `housing_91_2015_qh13_art447` [6→3; 1.2256; NO_CITATION; MAIN] | `housing_91_2015_qh13_art447` [6→3; 1.2256; NO_CITATION; MAIN] | `housing_91_2015_qh13_art447` [6→3; 1.2256; NO_CITATION; MAIN] |
| 4 | `housing_91_2015_qh13_art368` | `housing_91_2015_qh13_art582` [7→4; 0.8964; NO_CITATION; MAIN] | `housing_91_2015_qh13_art582` [7→4; 0.8964; NO_CITATION; MAIN] | `housing_91_2015_qh13_art582` [7→4; 0.8964; NO_CITATION; MAIN] | `housing_91_2015_qh13_art582` [7→4; 0.8964; NO_CITATION; MAIN] |
| 5 | `housing_91_2015_qh13_art169` | `housing_91_2015_qh13_art368` [4→5; 0.5469; NO_CITATION; MAIN] | `housing_91_2015_qh13_art368` [4→5; 0.5469; NO_CITATION; MAIN] | `housing_91_2015_qh13_art368` [4→5; 0.5469; NO_CITATION; MAIN] | `housing_91_2015_qh13_art368` [4→5; 0.5469; NO_CITATION; MAIN] |

### `45/2019/QH14`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `labor_45_2019_qh14_art110` | `labor_45_2019_qh14_art45` [2→1; 6.0541; MATCH; MAIN] | `labor_45_2019_qh14_art45` [2→1; 6.0541; MATCH; MAIN] | `labor_45_2019_qh14_art45` [2→1; 6.0541; MATCH; MAIN] | `labor_45_2019_qh14_art45` [2→1; 6.0541; MATCH; MAIN] |
| 2 | `labor_45_2019_qh14_art45` | `labor_45_2019_qh14_art159` [4→2; 5.8678; MATCH; MAIN] | `labor_45_2019_qh14_art159` [4→2; 5.8678; MATCH; MAIN] | `labor_45_2019_qh14_art159` [4→2; 5.8678; MATCH; MAIN] | `labor_45_2019_qh14_art159` [4→2; 5.8678; MATCH; MAIN] |
| 3 | `labor_45_2019_qh14_art106` | `labor_45_2019_qh14_art124` [12→3; 5.5017; MATCH; MAIN] | `labor_45_2019_qh14_art124` [12→3; 5.5017; MATCH; MAIN] | `labor_45_2019_qh14_art124` [12→3; 5.5017; MATCH; MAIN] | `labor_45_2019_qh14_art124` [12→3; 5.5017; MATCH; MAIN] |
| 4 | `labor_45_2019_qh14_art159` | `labor_45_2019_qh14_art206` [14→4; 4.9732; MATCH; MAIN] | `labor_45_2019_qh14_art206` [14→4; 4.9732; MATCH; MAIN] | `labor_45_2019_qh14_art206` [14→4; 4.9732; MATCH; MAIN] | `labor_45_2019_qh14_art206` [14→4; 4.9732; MATCH; MAIN] |
| 5 | `labor_145_2020_n_cp_annex_iii_art4_part5` | `labor_45_2019_qh14_art106` [3→5; 4.8166; MATCH; MAIN] | `labor_45_2019_qh14_art106` [3→5; 4.8166; MATCH; MAIN] | `labor_45_2019_qh14_art106` [3→5; 4.8166; MATCH; MAIN] | `labor_45_2019_qh14_art106` [3→5; 4.8166; MATCH; MAIN] |

### `Điều 115 45/2019/QH14`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `labor_145_2020_n_cp_annex_iii_art4_part5` | `labor_45_2019_qh14_art115` [2→1; 6.1470; MATCH; MAIN] | `labor_45_2019_qh14_art115` [2→1; 6.1470; MATCH; MAIN] | `labor_45_2019_qh14_art115` [2→1; 6.1470; MATCH; MAIN] | `labor_45_2019_qh14_art115` [2→1; 6.1470; MATCH; MAIN] |
| 2 | `labor_45_2019_qh14_art115` | `labor_45_2019_qh14_art135` [10→2; 1.9679; MISMATCH; MAIN] | `labor_45_2019_qh14_art135` [10→2; 1.9679; MISMATCH; MAIN] | `labor_45_2019_qh14_art135` [10→2; 1.9679; MISMATCH; MAIN] | `labor_45_2019_qh14_art135` [10→2; 1.9679; MISMATCH; MAIN] |
| 3 | `labor_145_2020_n_cp_annex_v_art10` | `labor_45_2019_qh14_art45` [6→3; 1.7218; MISMATCH; MAIN] | `labor_45_2019_qh14_art45` [6→3; 1.7218; MISMATCH; MAIN] | `labor_45_2019_qh14_art45` [6→3; 1.7218; MISMATCH; MAIN] | `labor_45_2019_qh14_art45` [6→3; 1.7218; MISMATCH; MAIN] |
| 4 | `labor_145_2020_n_cp_annex_i_artpl-i_part1` | `labor_45_2019_qh14_art159` [5→4; 0.6969; MISMATCH; MAIN] | `labor_45_2019_qh14_art159` [5→4; 0.6969; MISMATCH; MAIN] | `labor_45_2019_qh14_art159` [5→4; 0.6969; MISMATCH; MAIN] | `labor_45_2019_qh14_art159` [5→4; 0.6969; MISMATCH; MAIN] |
| 5 | `labor_45_2019_qh14_art159` | `labor_145_2020_n_cp_annex_iii_art4_part3` [15→5; -1.8176; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_art4_part3` [15→5; -1.8176; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_art4_part3` [15→5; -1.8176; MISMATCH; ANNEX] | `labor_145_2020_n_cp_art1` [12→5; -3.6234; MISMATCH; MAIN] |

### `Khoản 2 Điều 20 45/2019/QH14`

| Rank | Hybrid RRF | Warn | Sliding | Legal-aware | Citation-aware |
|---:|---|---|---|---|---|
| 1 | `labor_145_2020_n_cp_annex_v_art11_part1` | `labor_45_2019_qh14_art20` [2→1; 4.3419; MATCH; MAIN] | `labor_45_2019_qh14_art20` [2→1; 4.3419; MATCH; MAIN] | `labor_45_2019_qh14_art20` [2→1; 4.3419; MATCH; MAIN] | `labor_45_2019_qh14_art20` [2→1; 4.3419; MATCH; MAIN] |
| 2 | `labor_45_2019_qh14_art20` | `labor_45_2019_qh14_art2` [14→2; 0.3337; MISMATCH; MAIN] | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` [5→2; 1.1204; MISMATCH; ANNEX] | `labor_45_2019_qh14_art2` [14→2; 0.3337; MISMATCH; MAIN] | `labor_45_2019_qh14_art2` [14→2; 0.3337; MISMATCH; MAIN] |
| 3 | `labor_145_2020_n_cp_annex_iii_artpl-iii_part2` | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` [15→3; -0.5223; MISMATCH; ANNEX] | `labor_45_2019_qh14_art2` [14→3; 0.3337; MISMATCH; MAIN] | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` [15→3; -0.5223; MISMATCH; ANNEX] | `labor_145_2020_n_cp_art45` [11→3; -1.9969; MISMATCH; MAIN] |
| 4 | `labor_145_2020_n_cp_annex_iii_art1` | `labor_145_2020_n_cp_annex_i_artpl-i_part1` [13→4; -1.2442; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_artpl-iii_part13` [15→4; -0.5223; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` [5→4; -0.9613; MISMATCH; ANNEX] | `labor_145_2020_n_cp_art2` [9→4; -5.8245; MISMATCH; MAIN] |
| 5 | `labor_145_2020_n_cp_annex_iv_artpl-iv_part1` | `labor_145_2020_n_cp_annex_iii_art3_part1` [10→5; -1.6031; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_i_artpl-i_part1` [13→5; -1.2442; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_art3_part1` [10→5; -1.5229; MISMATCH; ANNEX] | `labor_145_2020_n_cp_annex_iii_art3_part1` [10→5; -1.5229; MISMATCH; ANNEX] |

Top-1 của citation-aware giữ nguyên ở 9/9 query so với legal-aware. Top-5 thay đổi ở 4 query có Điều/Khoản: `Điều 115`, `Khoản 2 Điều 20` và hai query kèm số hiệu. Bốn query không citation giữ nguyên cả Top-5; query chỉ số hiệu cũng giữ nguyên Top-5. Ở query mơ hồ Khoản 2 Điều 20, ba ứng viên khớp anchor được gom lên hạng 1–3, không áp đặt Nghị định 145 là đáp án duy nhất.

Giới hạn còn lại: query `học phí đại học` vẫn kế thừa thay đổi Top-1 giữa warn (Điều 11 Nghị định 81 part3) và legal-aware (Điều 1 Luật 34 part34). Citation-aware không có citation để giải quyết trường hợp này. Backfill của query có số hiệu vẫn có thể có sai số hiệu/Điều vì chỉ một ứng viên khớp đầy đủ; các row đó được gắn MISMATCH. Chưa có bằng chứng chất lượng ngữ nghĩa tổng quát để đổi default.

## 5. Coverage, backward compatibility và CPU/MPS

| Mode | Pairs | Full coverage | Document tokens covered/original | Windows | Lost tokens | CPU/MPS same Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| warn | 135 | 101 | 43,612/46,086 | 135 | 2474 | 9/9 |
| sliding_window | 135 | 135 | 46,086/46,086 | 169 | 0 | 9/9 |
| legal_aware_window | 135 | 135 | 46,086/46,086 | 169 | 0 | 9/9 |
| citation_aware | 135 | 135 | 46,086/46,086 | 169 | 0 | 9/9 |

Cả CPU và MPS cho cùng ranges và full coverage ở window modes; mọi pair ≤512 tokens. Citation-aware giữ nguyên toàn bộ 135 raw logits của legal-aware trên từng thiết bị (đúng từng float trong lượt chạy này). Độ lệch CPU/MPS lớn nhất trên mọi window là khoảng 2,3939e−5; tolerance 1e−4. Warn tái lập Top-5 lịch sử ở 9/9 query, sai số logits nằm trong 1e−4. Baseline `error`, duplicate ID, empty/query dài và RRF/metadata được kiểm thử hồi quy.

## 6. GPU notebook và hiệu năng

**Colab notebook: DONE phần chuẩn bị; CUDA benchmark: PENDING.** Máy Apple M2, RAM 8 GiB, đã chạy diagnostic CPU/MPS; không có CUDA/NVIDIA; chưa thực thi GPU matrix trên Colab hoặc máy CUDA riêng. Không upload fixture, corpus hoặc model. Không triển khai ONNX, quantization, bucketing hoặc tối ưu semantics; optimization PENDING sau khi có số đo CUDA.

`notebooks/task65_reranker_gpu_benchmark.ipynb` có 7 code cells: environment; dependencies tối thiểu; load pinned base; fixture hash; matrix 18 cấu hình; kết quả; export JSON/CSV. FP32/FP16 × batch 1/4/8 × truncate/sliding/legal-aware. Giữ CUDA PyTorch của runtime, không sửa requirements local. Có warm-up 1/query, 3 đo/query, CUDA synchronize, reset peak VRAM từng lượt, model load time riêng, timing samples, stages/mean/p50/p95, padding waste, coverage/ranking/logit deltas so với FP32 batch1 của cùng policy. FP16 là cấu hình riêng; không coi nó tương đương MPS FP32.

Gói cục bộ [task65_reranker_bundle.zip](../notebooks/fixtures/task65_reranker_bundle.zip) chứa mã cần chạy và đúng 135 cặp; không chứa toàn corpus/BM25/vectors/.env/weights. Notebook kiểm tra SHA bundle, manifest từng file và canonical SHA fixture. Upload mặc định tắt; người dùng cần duyệt dữ liệu và tự cung cấp bundle được phép dùng, hoặc chạy trên CUDA riêng. Smoke tests đã chạy toàn bộ 7 cells ở nhánh CPU và import/chạy bundle tách biệt không cần corpus/index. Chưa chứng nhận nhánh CUDA bằng smoke CPU.

### Số đo lịch sử, không phải benchmark mới

| MPS FP32 policy | Historical warm mean ms |
|---|---:|
| Truncate | 766.66 |
| Sliding | 966.43 |
| Legal-aware | 1506.21 |

Các số trên nằm nguyên trong báo cáo truncation fix ngày 11/11/2026. Lượt diagnostic hiện tại chỉ chạy một inference/query/mode và có cold shapes; timings mới được lưu trong JSON để truy vết, không gọi là warm benchmark và không thay thế số đo cũ. Chưa có GPU model/CUDA latency/peak VRAM mới để nghiệm thu ≤100 ms. Chỉ notebook được chuẩn bị; mục tiêu hiệu năng vẫn chưa đạt.

Tài liệu dùng cho CUDA instrumentation: [PyTorch synchronization/timing](https://docs.pytorch.org/docs/stable/notes/cuda.html), [peak memory](https://docs.pytorch.org/docs/stable/generated/torch.cuda.memory.max_memory_allocated.html), [Colab runtime availability](https://research.google.com/colaboratory/faq.html).

## 7. Tests, integrity và Git diff

Regression liên quan: **395 PASS, 2 SKIPPED, 0 FAIL**. Các tests cũ không sửa/xóa. Hai test live ensure/import vẫn opt-in và để tắt vì có khả năng ghi collection; đã chạy Hybrid integration thật và kiểm tra payload/vector chỉ đọc thay thế. Tests mới gồm parser, nhiều citations, missing/conflict metadata, phụ lục, stable ties, raw score/RRF, đủ 15 candidates, rank7 promotion, defaults, duplicate/query dài/coverage, CPU/MPS evidence, bảo vệ bốn báo cáo, bundle và notebook CPU smoke. Sau sửa công cụ GPU, 9 smoke/tool tests chạy lại PASS. Một lượt phụ trong sandbox bị OpenMP chặn shared memory (8 PASS/1 lỗi môi trường); giữ nguyên tests và chạy lại ngoài sandbox với cùng quyền như regression chính: 9 PASS/0 FAIL. Chi tiết lượt thử được giữ trong JSON.

Qdrant localhost ban đầu không kết nối được vì Docker Desktop đang dừng. Đã mở lại Docker Desktop; container hiện hữu `legal_qdrant` healthy. Quét toàn bộ 1.815 UUID/payload/vector 1024 chiều, đối chiếu nguồn và snapshot lịch sử trước/sau live queries. Schema/count/points SHA không đổi; mọi request chỉ GET hoặc POST search/scroll/count. Chín danh sách Hybrid live giữ nguyên ID/order/RRF so với fixture khóa. Không gọi ensure_collection, upsert, delete, rebuild BM25 hoặc encode corpus.

- Source SHA-256: `20fc818b1515e7eec5c421304dca1180864371a159a134e5f620f3c2bad4a811`.
- BM25 SHA-256: `bcbef22ce1cc61e6a45c67821d891e6f48cf133832b3919ecba78fd67bdbb842`.
- Points SHA-256: `4a02b73782e45eec0a9c807c7451ad5016de96a57991d55d8b0a0babfb475a31`.

So sánh hash toàn bộ 720 file có trước: chỉ `backend/src/rerank.py` và `backend/benchmark_reranker.py` đổi; source, RRF/domain filtering, `rerank_windows.py`, TODO, requirements, thư mục SFT và mọi artifact/báo cáo Task 6.1–6.4 giữ nguyên. Git diff thực tế đã xem với bản snapshot vì các file Task 6.5 ban đầu chưa tracked; `git diff --check` và whitespace checks sạch. Không stage/commit/reset/clean.

File mới: `backend/src/legal_citation.py`, `tests/test_legal_citation.py`, `tests/test_reranker_citation.py`, `tests/test_reranker_benchmark.py`, notebook, bundle fixture, báo cáo này và verification JSON. Benchmark được mở rộng trong module hiện hữu; không tạo pipeline đánh giá Retrieval toàn hệ thống.

## 8. Cách chạy và trạng thái nghiệm thu

```bash
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false
python -m backend.benchmark_reranker restore_candidates --output /tmp/task65_candidates_reproduced.json
python -m backend.benchmark_reranker diagnose_citations --candidates /tmp/task65_candidates_reproduced.json --device cpu --output /tmp/task65_diag_fresh.json
python -m backend.src.rerank "Khoản 2 Điều 20" --domain labor --device mps --batch-size 1 --truncation-policy legal_aware_window --ranking-strategy citation_aware
# On an authorized CUDA runtime, allow downloading the pinned public base model:
unset HF_HUB_OFFLINE TRANSFORMERS_OFFLINE
python -m backend.benchmark_reranker gpu_matrix --device cuda --candidates /tmp/task65_candidates_reproduced.json --output /tmp/task65_cuda_fresh.json --runs 3 --warmup 1
```

Các action diagnostic/bundle/GPU yêu cầu output mới để tránh ghi đè bằng chứng. Nếu sửa code/bundle để chạy lại notebook, tạo bundle mới và cập nhật EXPECTED_BUNDLE_SHA256 sau khi review; fixture canonical hash phải giữ nguyên. Hash đối chứng tính trên `cases` gồm đúng query, candidates, text, metadata, ranks và scores; byte-hash của file JSON được lưu riêng. Bundle không mang HTTP/collection audit ngoài model input nên byte-hash phần bao JSON có thể khác fixture gốc, trong khi canonical cases phải giống hệt.

| Hạng mục | Trạng thái |
|---|---|
| Baseline/data integrity | DONE |
| Citation validation + opt-in strategy + diagnostic | DONE |
| Regression tests và notebook CPU smoke | DONE |
| Notebook + exact fixture chuẩn bị | DONE |
| CUDA GPU benchmark / latency ≤100 ms / optimization | PENDING |
| Task 6.5 đầy đủ mọi tiêu chí | PARTIAL — performance pending |

**Giữ citation-aware experimental/opt-in.** Metadata matching cải thiện đúng regression trên các ví dụ nhưng không chứng minh accuracy pháp lý rộng, và partial/multiple/attached-regulation references vẫn cần review. MATCH xác nhận cấu trúc nguồn; nó không chứng minh selected window hiểu đủ mọi điều kiện/ngoại lệ của toàn Điều luật. Default tiếp tục cross_encoder/warn/FP32. Có thể bắt đầu Task 7.1 song song khi người dùng yêu cầu vì code/tests/data đã ổn định; nhiệm vụ này không thực hiện bất kỳ công việc Giai đoạn 7–9 nào.
