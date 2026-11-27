# Task 6.28D.2 — Semantic remediation & dependency closure

Trạng thái triển khai: **PARTIAL**. Đã bổ sung biện pháp kỹ thuật cho cả bảy findings, nhưng chưa khép lại khả năng đánh giá ngữ nghĩa văn bản tự do hoặc duyệt scope benchmark. Không phát hành Gold, không mở training gate. Người nghiên cứu cần đọc các giới hạn trước khi quyết định D.3.

## Kết quả có thể kiểm chứng

- Baseline local **673/673** và **940/940 file trước D.2** nguyên vẹn. Bao gồm snapshot 926 file trước D.1 và 14 báo cáo D.1. HEAD giữ nguyên `f066854eb5330c76e6ce17dce9b0f2d5739ca196`; không có tracked/staged diff, không commit/push.
- Tái hiện đúng **18/18** trường hợp D.1 trước remediation: 12 answer cases và 6 metadata cases. Kết quả trước sửa nằm ở `d1_reproduction_before.json`; bản answer/ID gốc được giữ trong mỗi fixture.
- **364 regression tests cũ + 69 tests D.2 = 433 PASS**. Validator D.2 đọc artifact thật và tách hash/schema/refs/structural constraints với `semantic_review_status=REVIEW_REQUIRED`. Log từng nhóm trong `test_results.txt`.
- 46 fixtures độc lập với builder: 40 answer cases và 6 metadata mutations. Đây là source-first AI technical cross-check cùng bối cảnh assistant, không phải blind annotation, IAA, human review hoặc legal expert approval.
- 0 unsafe SUPPORTED/semantic_complete trên các negatives đã kiểm. Trong sáu false positives cũ: 5 CONTRADICTED với comparison proof, 1 UNSUPPORTED do đổi chủ thể/phạm vi giáo dục. Không có ca nào được complete.
- Positive controls **5/5**, false negatives **0**. Determinate **22/40 (55%)**, abstention **18/40 (45%)**. Phát hiện mâu thuẫn đúng **14**, structural gap **18**, safe UNKNOWN **18**. Các tỷ lệ chỉ mô tả finite fixtures, không đo khả năng tổng quát.
- Metadata mutations **6/6** bị chặn đúng constraint riêng. Adapter cũng phát hiện compound/atomic issue vốn đã có ở C; kiểm thử từng mutation yêu cầu đúng error của mutation, không chỉ yêu cầu danh sách error không rỗng.

## Hành vi thay đổi và giới hạn

| Finding | Mức cũ | Trạng thái D.2 | Bằng chứng và giới hạn |
|---|---|---|---|
| D1-001 | P1 | MITIGATED | Whole-input equality, finite source-bound transformations và annotation registry; không dùng đủ fragments để cấp semantic SUPPORTED. Free-text entailment NOT_VERIFIED. |
| D1-002 | P1 | PARTIALLY_RESOLVED | Chặn OR/AND, mandatory connective, local label, atomicity, alias và clause scope. Typed/source-bound constraints được kiểm; arbitrary semantic verdict chưa thể tự xác nhận. |
| D1-003 | P1 | MITIGATED | Đối chiếu đủ 54 originals + 55 candidates; role API không nhận question/relevance. Granularity ngoài các cấu trúc đã biết giữ unresolved. |
| D1-004 | P1 | REVIEW_REQUIRED | Tám pilot có scoped inventory, A/B proposals, reservation candidate và exposure; chưa có lựa chọn scope được con người phê duyệt. |
| D1-005 | P2 | MITIGATED | EXCEPTS, CONTEXT_REQUIRED, coverage và positive precondition riêng; cycle policy theo type, ngoại lệ vẫn thuộc khoản 2. Legal interpretation ngoài phạm vi chờ review. |
| D1-006 | P2 | MITIGATED | Bảy claim dimensions/sáu conclusion facets có contract; relevance nhận comparison evidence; foreign answer không được partial completeness chỉ vì có nội dung; nonlegal advice tách riêng. Nhiều chiều vẫn REVIEW_REQUIRED. |
| D1-007 | P2 | PARTIALLY_RESOLVED | Expected observations viết riêng trước builder; 46 fixtures, component negatives và phép lexical leakage riêng. Chưa có oracle từ reviewer/chuyên gia độc lập. |

`finding_resolution_matrix.json` chứa root cause, before/after, correction, test evidence và limitations từng finding. Không có finding được gọi RESOLVED chỉ vì chuyển output sang UNKNOWN.

## Contract assessor

`semantic_assessor.py` nhận source text/record/scope cụ thể, không dispatch theo fixture ID, question ID hay expected label. Nó chỉ xác nhận:

1. Equality của **toàn bộ** answer với toàn bộ source scope, không có prefix/suffix chưa giải thích. Đây là faithful snapshot restatement, không phải xác minh pháp luật hiện hành hay entailment tổng quát.
2. Một số phép đổi actor, polarity, AND/OR, threshold/unit đã khai báo, với phần còn lại nguyên văn. Chỉ khi đúng dạng này mới chẩn đoán; diễn đạt khác UNKNOWN. Quoted bad phrases trong lời giải thích không tự kích hoạt contradiction.
3. Annotation registry hai ý thỏa thuận/không lãi: exact whole annotated answer, chỉ local facts và PARTIALLY_SUPPORTED; chủ thể ngầm và khoản 2/3 không được certify.
4. Exact clause đúng có thể PARTIALLY_SUPPORTED khi hỏi cả điều; exact clause sai phạm vi không đáp ứng câu hỏi.

Complete source prefix cộng nội dung mới có thể `answers_question=SUPPORTED`, trong khi overall UNKNOWN/UNSUPPORTED/CONTRADICTED tùy comparison proof; semantic_complete luôn false. Capability categories khác approval statuses. Classification Gold vẫn UNKNOWN, denominator chưa approved, training_eligible=false.

18 UNKNOWN negatives là giới hạn đã công bố, không được gọi là đã chẩn đoán đủ 18 lỗi. Việc bỏ chủ thể GDTX bị fail-closed nhưng legacy lexical component inventory không có một actor component riêng, nên structural_coverage vẫn NOT_EVALUATED. Xóa học vấn/chuyên môn/nghiệp vụ được kiểm như components riêng. Field `component_gap_observed` trong regression artifact là phép quan sát độc lập phần chữ bị bỏ, không phải bằng chứng engine đã hiểu quan hệ pháp lý.

## Claims, aliases và typed graph

`corrected_claim_assessments.jsonl` giữ đủ 109 rows cùng object superseded, spans và parent context có trong candidate. Original chưa có parent phong phú hơn không được bịa thêm. Three foreign civil clauses giữ COMPOUND trong bốn context: Điều 450, Điều 101, không đủ evidence, chưa xác định source. Cả supporting và contradictory comparison evidence đều có thể relevant.

Role distribution candidates mới: 32 COMPOUND, 19 CONTEXT_DEPENDENT, 3 UNRESOLVED, 1 NON_LEGAL_REVIEW_SUGGESTION; không ép role distribution giống D.1. Original rows: 31 compound, 11 heading/citation, 8 context, 3 unresolved, 1 review suggestion. Đây là AI proposals chứ không phải granularity Gold.

Alias AMOUNT giữ lineage/canonical proposition/L3_MIN, minimum wage-of-leave-days basis, annual-leave clause3 condition, source span/hash; coverage_increment=0. Untyped legacy requires_facets được giữ để truy vết, **không còn là semantics của graph mới**. Duty–exception là EXCEPTS và reciprocal context/coverage pairing; không có positive precondition “phải có ngoại lệ thì nghĩa vụ mới phát sinh”. Positive/alias cycles bị reject, explicit context pairing được phép.

## Benchmark, reservation và leakage

Xem `dependency_closure_report.md` và data artifacts. Blocklist B **414** giữ nguyên. Candidate mới **423** = original union 9 scoped reference records của phương án A, không có alias toàn-source mới qua phép exact normalization đã định nghĩa. Đây là candidate riêng, chưa kích hoạt vào SFT v2.

Khoản 3 Điều 31 NĐ81 không tự được reserve cho câu hỏi chỉ nhận diện điều/khoản bị bãi bỏ. Nếu hỏi giải thích nội dung khoản bị bãi bỏ, nó trở thành required và có hai validation samples lịch sử; scope này cần proposal/review tiếp. Không dùng số lượng dự kiến 424 để ép closure.

Independent lexical check: 2.616 historical questions (2.452 SFT + 150 benchmark + 14 prior draft questions), bổ sung 10 regression question scopes riêng; không exact/near matches ở ngưỡng word-3 Jaccard≥0.8. Một pair exact evidence fragment giữa Điều 48/49, cả hai đã trong candidate reservation; không tự xem chúng là toàn-source aliases. No whole-source normalized aliases mới, nhưng near-source và semantic derivatives vẫn UNVERIFIED. Shared historical B/C leakage code chỉ được gọi consistency validation trong log; không phải independent semantic leakage verification.

Không có assertion base model unseen hoặc Adapter memorization. Reserved future sources không xóa exposure lịch sử. Official pilot answers vẫn null; unresolved external/temporal references giữ nguyên và không được mở rộng tự động sang toàn bộ văn bản.

## Integrity, reproduction và QA

`pre_task_snapshot.json`, `preflight_results.json` ghi rõ 940 files, HEAD và hash domains. v1 SFT hash là SHA256 của JSON-encoded NFC.strip string; evidence hash là raw UTF-8 SHA256. Đã kiểm cả 2.452 samples, không so hai miền hash như cùng một contract.

QA lần đầu có một failure ở assertion structural gap cho subject chưa có trong lexical denominator và một error ở expected exception type của fresh-only guard. `initial_qa_results.txt` giữ nguyên thất bại này; sửa test theo contract thực tế, **không đổi semantic expected labels** hoặc thêm khả năng không tồn tại. Suite cuối 69 PASS.

15 data artifacts do builder tạo (không tính initial manifest) tái lập byte-identical. Hai source-first fixture/annotation files là inputs được pin, không phải expected labels do builder sinh. Initial `task628d2_manifest.json` giữ lại như publication record trước final QA; final `task628d2_release_manifest.json` là manifest **authoritative**, supersedes initial manifest và pin code/test cuối. Không tuyên bố initial manifest tái lập sau khi code/test QA thay đổi. Final manifest/hash verification và output log nằm trong `verification.json`.

Không file trước D.2 thay đổi. Tất cả artifacts mới nằm trong hai namespace D.2. Writer mặc định chỉ read/reproduce; --write dùng preflight + O_EXCL/O_NOFOLLOW và từ chối path cũ hoặc file tồn tại. Không cài dependency, tải model, gọi API, training, inference Adapter, truy cập Drive, rebuild Qdrant/BM25, commit hoặc push.

## Những việc cần người nghiên cứu duyệt

- Review source-first fixtures, role proposals, typed logical scope và semantic verdict proposals; chuyên gia pháp luật vẫn PENDING.
- Chọn A/B Điều 57, xác nhận target identity/phạm vi câu hỏi Điều 2 NĐ97, quyết định required closure tương ứng trước benchmark release.
- Thiết kế independent human/expert oracle và test paraphrase ngoài registry trước khi gọi free-text semantic capability verified.
- Xác minh Adapter/checkpoint bên ngoài theo quy trình riêng. Adapter lịch sử `/content/drive/MyDrive/Legal_Chat_Backup/task73_full/adapter` vẫn EXTERNAL_UNVERIFIED; không truy cập/tải/sửa.

D.3 chỉ sẵn sàng để **review có kiểm soát**, không phải phát hành Gold hay chạy Task 6.29. Dừng sau báo cáo này.
