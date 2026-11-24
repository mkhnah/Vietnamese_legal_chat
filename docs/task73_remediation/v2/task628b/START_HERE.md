# Task 6.28B — Kết quả nghiệm thu và hướng dẫn kiểm duyệt

Ngày 24/11/2026. **PREPARATION PASS**, không phải gold release. Dừng tại 6.28B, chưa chuyển 6.29, chưa được chạy SFT generator v2 hoặc training.

## Bắt đầu kiểm duyệt

1. Đọc [research_review_packet.md](research_review_packet.md): đủ 10 câu hỏi/phạm vi, nguyên văn nguồn, 32 proposition assessments, answer claims và các quyết định cần xác nhận.
2. Điền [research_review_checklist.md](research_review_checklist.md): 10 annotations, 32 propositions, 54 original claims, 21 conclusions (6 facets mỗi conclusion) và 8 pilot drafts. Mọi ô quyết định/reviewer/ngày/lý do đang trống. Chọn ACCEPT / REJECT / NEEDS_CORRECTION / INSUFFICIENT_SOURCE / NEEDS_EXPERT_REVIEW. Đây chưa phải signed receipts.
3. Đọc **[legacy_benchmark_leakage_report_verified.md](legacy_benchmark_leakage_report_verified.md)** để dùng kết quả fingerprint đúng contract. Bản JSON authoritative là `legacy_benchmark_leakage_audit_verified.json`. Không dùng trường `source_fingerprint_mismatches` trong first pass làm số lỗi: nó so raw UTF-8 hash với JSON-string hash, khác miền mã hóa. Đính chính được xuất fresh-only, không ghi đè bản trước.
4. Người nghiên cứu duyệt snapshot không thay thế independent reviewer. Giữ nguyên schema enums, registry và authenticated workflow của 6.28A. Không biến AI_SOURCE_CHECKED hoặc ACCEPT trong checklist thành HUMAN_REVIEWED/EXPERT_APPROVED. Cần danh tính thật, scope, receipts và expertise evidence phù hợp.

## Số liệu nghiệm thu

| Hạng mục | Kết quả |
|---|---:|
| Annotations đã đối chiếu | 10/10 |
| Propositions đối chiếu exact source/span | 32/32 |
| Propositions đề xuất sửa cấu trúc | 17 |
| Original claims đã kiểm segmentation | 54/54 |
| Original claims cần sửa segmentation/scope đề xuất | 29 |
| Atomic claim candidates (giữ parent context) | 55 |
| Conclusions có checklist đủ 6 facets | 21/21 |
| Legacy overlapping source records | 63 |
| Benchmark questions có seen-source exposure | 126/150 |
| Train / validation samples liên quan | 181 / 12 |
| Exact / near question pairs (Jaccard >=0.80) | 0 / 0 |
| SFT v1 source fingerprints đúng JSON-string contract | 2452/2452 |
| Integrity mismatch thực tế | 0 |
| Source records inventory | 1545 |
| Unseen-by-ID/content-check research reservations mới | 397 |
| Prior 6.28A draft sources giữ riêng | 14 |
| Cross-document content-pair candidates | 83 |
| Sources loại thêm khỏi holdout do alias của nguồn đã dùng | 6 |
| Future SFT blocked IDs (397 +14 +3 aliases) | 414 |
| Unit/regression tests PASS | 289 (261 kế thừa +28 mới) |
| Baseline local SHA-256 | 673/673 |
| Toàn bộ file có trước task giữ nguyên | 874/874 |

17 đề xuất sửa cấu trúc không phải 17 quy định sai. Điều 41: giữ liên kết nhằm/để/góp phần và toàn bộ mục tiêu khi gộp. Điều 101: ngưỡng 01 tuần không phải hạn hoàn trả; tránh đếm trùng mức ở khoản 3; ngoại lệ nhập ngũ phải gắn quy tắc khoản 2 và chờ xác nhận phạm vi. Điều 450: giữ nghĩa vụ cả hai bên, các điều kiện đồng thời khoản 2 và quan hệ hoặc/nếu của hai nhánh thời điểm khoản 3.

Legacy: 126 seen-source questions (bao gồm 13 mixed seen/unseen), 9 unseen theo declared IDs, 15 negative không source. 198 benchmark-reference rows có full-source fingerprint overlap; đây không phải 198 distinct questions hay 198 answer duplicates. Nguồn/samples có thể xuất hiện ở nhiều loại câu hỏi nên không cộng các strata để suy số distinct. Không có bằng chứng Adapter memorization chỉ từ các số overlap này.

## Benchmark v2 và holdout

Kế hoạch 150 câu: ARTICLE_FULL 20, CLAUSE_SPECIFIC 20, POINT_SPECIFIC 15, MULTI_CLAUSE 20, CONDITIONS 20, EXCEPTIONS 15, RIGHTS_AND_OBLIGATIONS 20, PRACTICAL_APPLICATION 20. Primary types loại trừ nhau cho planning, secondary tags không loại trừ nhau. Đây là target nghiên cứu chưa được chứng minh tối ưu; điều chỉnh theo nguồn sạch và năng lực review.

Pilot: **8 drafts, mỗi primary type 1**, thuộc 8 văn bản và 3 collection domains (education 3, labor 3, housing 2); mọi `answer=null`, chưa có approved benchmark. Có 4 MULTI_UNIT và 4 SINGLE_UNIT; chưa có annex/supplement hoặc câu multi-source. Các strata này phải bổ sung khi có nguồn/dependency review phù hợp, không giả dữ liệu để đủ chỉ tiêu. Draft practical hiện kiểm tra việc nhận diện dữ kiện thiếu, chưa phải bài giải vụ việc có facts đầy đủ.

Reservation được tính trước khi tạo pilot. Near-content kiểm ở full source-record bằng word 5-shingle Jaccard >=0.80 hoặc shorter containment >=0.90, ít nhất 20 shared shingles; exact normalized matches kiểm thêm CLAUSE/POINT/SUPPLEMENT. Near-unit aliases và semantic paraphrases chưa được chứng nhận toàn diện. 430 source records có article-reference candidates; 10 văn bản có local version relationships được inventory để duyệt. Chưa tuyên bố amendment/cross-reference closure ngữ nghĩa hoàn chỉnh.

`future_sft_source_blocklist.json` bổ sung closure chính xác từ 397 reserved +14 prior drafts đến 414 IDs, gồm 3 aliases bổ sung, trong đó 2 IDs đã có ở legacy SFT. Đây là rủi ro của draft cũ cần kiểm tra, không làm v1 bị sửa hoặc biến draft cũ thành gold. Không dùng prior 14 drafts như benchmark độc lập đã duyệt.

Future SFT phải loại mọi article/clause/point/supplement/paraphrased QA/synthetic QA/summary derivative có lineage đến blocklist; thiếu lineage phải BLOCK. Multi-source cần ghi và reserve mọi source ID, giải quyết references rồi tính lại closure; nếu có nguồn đã thấy phải đổi exposure stratum hoặc loại khỏi unseen evaluation. Đây là chính sách reservation, **chưa tích hợp generator v2**. RAG retrieval corpus được giữ nguồn; không sửa/rebuild index.

## Bằng chứng và giới hạn

[execution_results.json](execution_results.json) và [test_results.txt](test_results.txt) lưu command/exit/output thực. Baseline, metadata, projection, evidence, gold validators PASS về integrity; `--require-gold-ready` exit 1 đúng kỳ vọng TRAINING_EXPORT_BLOCKED. Independent packet validator kiểm input/artifact hashes, spans, refs, gates, count reconciliation và tái tạo byte-identical. Các tests mới có negative mutations để bắt sai hash/span/approval/ref/holdout/count và kiểm hash-domain contract.

`task628b_manifest.json` pin first-pass packet; `task628b_release_manifest.json` pin bản authoritative cùng addenda, chỉ rõ supersession. [verification.json](verification.json) chứa inventory đầy đủ mọi file mới và SHA-256, snapshot/Git/baseline hậu kiểm. Không commit/push, không sửa TODO hoặc file trước task.

Human review PENDING, expert review PENDING. Chưa có semantic gold hoặc independent benchmark đã duyệt; training export và SFT generator v2 vẫn NO. Hiệu lực hiện hành chưa được xác minh độc lập. Adapter lịch sử `/content/drive/MyDrive/Legal_Chat_Backup/task73_full/adapter`, checkpoint và Qwen tokenizer ngoài repo vẫn EXTERNAL_UNVERIFIED; không truy cập hay chỉnh sửa.

## Danh sách file mới

- `data_pipeline/data/v2/gold/task628b/atomic_claim_candidates.jsonl`
- `data_pipeline/data/v2/gold/task628b/benchmark_v2_design.json`
- `data_pipeline/data/v2/gold/task628b/future_sft_source_blocklist.json`
- `data_pipeline/data/v2/gold/task628b/gold_content_audit.json`
- `data_pipeline/data/v2/gold/task628b/holdout_source_reservation.json`
- `data_pipeline/data/v2/gold/task628b/legacy_benchmark_leakage_audit.json`
- `data_pipeline/data/v2/gold/task628b/legacy_benchmark_leakage_audit_verified.json`
- `data_pipeline/data/v2/gold/task628b/pilot_benchmark_candidates.jsonl`
- `data_pipeline/data/v2/gold/task628b/pilot_leakage_report.json`
- `data_pipeline/data/v2/gold/task628b/proposition_review_candidates.jsonl`
- `data_pipeline/data/v2/gold/task628b/review_readiness_report.json`
- `data_pipeline/data/v2/gold/task628b/task628b_manifest.json`
- `data_pipeline/data/v2/gold/task628b/task628b_release_manifest.json`
- `docs/task73_remediation/v2/task628b/START_HERE.md`
- `docs/task73_remediation/v2/task628b/execution_results.json`
- `docs/task73_remediation/v2/task628b/legacy_benchmark_leakage_report.md`
- `docs/task73_remediation/v2/task628b/legacy_benchmark_leakage_report_verified.md`
- `docs/task73_remediation/v2/task628b/pre_task_snapshot.json`
- `docs/task73_remediation/v2/task628b/prepare_review.py`
- `docs/task73_remediation/v2/task628b/reconcile_fingerprints.py`
- `docs/task73_remediation/v2/task628b/research_review_checklist.md`
- `docs/task73_remediation/v2/task628b/research_review_packet.md`
- `docs/task73_remediation/v2/task628b/task628b_report.md`
- `docs/task73_remediation/v2/task628b/test_fingerprint_contract.py`
- `docs/task73_remediation/v2/task628b/test_results.txt`
- `docs/task73_remediation/v2/task628b/test_review.py`
- `docs/task73_remediation/v2/task628b/validate_packet.py`
- `docs/task73_remediation/v2/task628b/verification.json`

```text
TASK 6.28B PREPARATION: PASS
GOLD CONTENT AUDIT: COMPLETE
RESEARCH REVIEW PACKET: READY
HUMAN REVIEW: PENDING
EXPERT REVIEW: PENDING
LEGACY BENCHMARK LEAKAGE AUDIT: COMPLETE
HOLDOUT RESERVATION: READY
PILOT BENCHMARK: DRAFT
GOLD DATA READY: NO
V1 BASELINE INTEGRITY: VERIFIED
V1 FILES MODIFIED: 0
SFT DATASET MODIFIED: NO
TRAINING EXECUTED: NO
READY FOR SFT GENERATOR V2: NO
```

HOLDOUT READY nghĩa là reservation manifest phục vụ nghiên cứu đã có, không phải phê duyệt độc lập hoặc semantic release. V1 VERIFIED chỉ áp dụng local; external chưa được xác minh.
