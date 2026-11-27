# Task 6.30B — finalization và đóng Batch1

TASK 6.30B FINALIZATION: PASS — research candidate scope only.

Mẫu 37 đã được ghi nhận ACCEPT_AS_SCOPED đối với revision `SFTV2-REV630B-CORRECTION-d43f1594154d28d53420fc7fd8bf5f0d412d1f7f0c568421c43ce91bb0cecbc1`, payload SHA-256 `29428d6565837e252f3c20f954d0e65c2831843f7d904a1f7987aa7170fa1db2`. Hash tính lại từ toàn payload bằng JSON UTF-8 sorted keys/compact separators khớp. Workflow completion logic hiện tại đã kiểm tra reviewer Nguyễn Minh Khánh, thời điểm do người dùng khai báo `2026-11-27T20:40:07+07:00`, scope/rationale/limitations và 10 checklist OK. Không dùng giờ import làm giờ human review; không chuyển checklist từ bản cũ.

Quyết định và thông tin bổ sung xuất phát từ hai xác nhận chat thực tế của người dùng, ghi trong [decision record](researcher_correction_decision.json). Đây là declared researcher content review, chưa xác thực độc lập danh tính, hành vi đối chiếu, chữ ký hoặc approval. Không tạo receipt/signature, không tự mở release/training gate.

## Inventory và lịch sử

| Chỉ tiêu | Kết quả |
|---|---:|
| Batch1 original inventory / researcher reviewed |43 / 43|
| Batch1 accepted |43|
| Outstanding correction / pending Batch1 |0 / 0|
| Pilot accepted |27|
| Pilot 19 NEEDS_EXPERT_REVIEW (ngoài accepted) |1|
| Tổng accepted phạm vi nghiên cứu |70|

[Accepted inventory](accepted_inventory.json) chứa 70 bindings duy nhất với ID/digest/group và đường dẫn payload. [Batch1 accepted candidates](batch1_accepted_research_candidates.jsonl) giữ 42 accepted records cũ nguyên vẹn và payload correction mới với review record riêng. Không tạo instruction/train/val export. Frozen payload vẫn giữ các nhãn generation-time PENDING/AI/UNKNOWN; trạng thái content review hiện tại nằm trong bản ghi ngoài payload để không làm đổi digest hoặc ngầm nâng semantic certification.

[Batch1 history](batch1_review_history.jsonl) có 44 events: toàn bộ 43 bản ghi ban đầu nguyên vẹn, rồi một quyết định mới cho đúng payload sửa mẫu 37. NEEDS_CORRECTION cũ vẫn gắn với selected B revision cũ. Original → B revision → correction revision có hash liên kết; mọi original/revision/proposal/JSON review gốc và manifest cũ giữ nguyên. Không yêu cầu review lại 42 mẫu đã accepted. Pilot accepted27 và pilot19 giữ nguyên.

Mẫu 1: rationale từ file đã nộp còn nguyên nhãn NHÁP DO AI và đoạn diễn đạt bị nối vào lời dẫn AI. Nhãn này mô tả nguồn lời dẫn, không tự phủ nhận quyết định ACCEPT_AS_SCOPED mà người dùng khai báo, cũng không chứng minh authorship hay authenticated approval. Không xóa, viết lại hoặc ký thay; hash riêng rationale ở report JSON. File review gốc SHA-256 `7867f4fbae099a9556d2c54f6344407aa9f45faf29ab28617619da1a60df701e` và file pilot gốc SHA-256 `2b74415f1ae80c8ffffe91a0b7cb2d43185c3835815a6a4e2a9c0a57a16d0d88` đã đối chiếu lại, không đổi.

## Chất lượng actual accepted payloads

Số liệu tính lại từ 27 pilot và 43 Batch1 thực sự được chấp nhận, không lấy phân phối giả định trước human review. [Quality JSON](quality_analysis.json) giữ riêng before-correction và final accepted, raw strategy labels, chuẩn hóa reporting families, cặp redundancy và exposure. Pilot revisions dùng schema khác nên domain/type/risk lấy từ frozen selected wrapper, không tự điền metadata vào payload.

| Question type | Pilot | Batch1 | Tổng |
|---|---:|---:|---:|
|ARTICLE_FULL|11|8|19|
|CLARIFICATION|2|3|5|
|CLAUSE_SPECIFIC|5|9|14|
|CONDITIONS|5|7|12|
|EXCEPTIONS|0|3|3|
|MULTI_CLAUSE|1|5|6|
|POINT_SPECIFIC|2|2|4|
|RIGHTS_AND_OBLIGATIONS|1|6|7|
|PRACTICAL_APPLICATION|0|0|0|

| Domain (collection label) | Pilot | Batch1 | Tổng |
|---|---:|---:|---:|
|education|7|14|21|
|housing|11|14|25|
|labor|9|15|24|

| Answer family | Pilot | Batch1 | Tổng |
|---|---:|---:|---:|
|CLARIFICATION|2|3|5|
|CONDITIONAL_EXPLANATION|0|8|8|
|FAITHFUL_PARAPHRASE|2|7|9|
|MULTI_CLAUSE_SYNTHESIS|0|4|4|
|STRUCTURED_EXPLANATION|0|3|3|
|VERBATIM_EXTRACTIVE|23|18|41|

Extractive 41/70 = 58,57%; strict paraphrase 9/70 = 12,86%. Batch1 extractive 18/43 = 41,86%, so với original40/43; pilot23/27 = 85,19%. Không coi structured/conditional/synthesis là strict paraphrase hoặc bằng chứng suy luận đúng. Loại clarification ra thì extractive là 41/65 = 63,08%. Bốn pilot có nhãn targeted source restatement nhưng answer body là nguyên văn nguồn sau NFC/casefold/whitespace normalization; tính extractive thay vì tăng giả số paraphrase.

Risk theo frozen labels/existing proposals: HIGH69, LOW1 (pilot có LOW1 từ trước). Không hạ risk hoặc áp sampling. Các nhãn risk/transformation/type không phải expert adjudication độc lập.

Source diversity: Batch1 24 sources/4 documents, pilot11/6, union35/6 và 35 declared source groups. Không có nguồn mới. Candidate counts theo văn bản: 45/2019/QH14=20; 43/2019/QH14=18; 91/2015/QH13=18; 27/2023/QH15=7; 145/2020/NĐ-CP=4; 81/2021/NĐ-CP=3. Domain balance không xóa được lệch văn bản: 13/14 housing Batch1 đến từ BLDS.

Revision selection: Batch1 22/43 = 51,16% (21 B revisions + một correction của B revision); pilot accepted10/27 = 37,04%; combined32/70 = 45,71%. Không đếm alternative hoặc correction cũ thành mẫu accepted thứ hai. Human correction: Batch1 1/43 = 2,33%; trên 71 quyết định ban đầu là 1/71 = 1,41%. Pilot có một expert disposition, không có NEEDS_CORRECTION trong lượt content review. Đây là thống kê quan sát trên tập nhỏ được chọn có chủ đích, không phải error rate tổng thể.

Lỗi/nhận xét thực tế được người nghiên cứu ghi: mẫu37 yêu cầu câu hỏi gọi rõ các nhánh giao kết/thực hiện và ngoại lệ. Nhận xét ban đầu nhắc câu gốc; selected B revision đã có “được giao kết, thực hiện”, nên không gán lỗi thiếu cụm đó cho selected payload. Bản correction làm rõ ba nhánh; answer không đổi. Không gọi 22 AI proposals là 22 lỗi pháp lý do người nghiên cứu xác nhận. Pilot19 tiếp tục chờ chuyên gia; không suy từ rationale một phạm vi hẹp để đổi disposition. Lựa chọn loại pilot06/10 do redundancy trước đây cũng không phải xác nhận lỗi pháp luật.

Redundancy trên final70: 0 exact-QA pairs, 0 exact-question pairs, 0 near-question candidates; 1 exact-answer pair trong pilot với câu hỏi khác, giữ nguyên quyết định người nghiên cứu. Có 42 cặp cùng source trong union (23 pilot,19 Batch1); cùng nguồn hoặc câu trả lời không đủ để xóa nếu mục tiêu khác nhau. Near dùng word3 Jaccard ≥0,8 hoặc shorter containment ≥0,9 với ≥10 shared shingles; NFC/casefold/whitespace. Không embedding/model download, không semantic duplicate certification và không tự xóa.

Historical exposure: 54/70 có source trong legacy train,13/70 trong legacy validation,0 trong cả hai theo sample IDs; tổng67/70 có một trong hai exposure này. Batch1 là34 train/6 val, pilot20 train/7 val. Exposure giữ theo payload, không gán lại split và không suy memorization/base-model pretraining; semantic exposure vẫn UNKNOWN. Không dùng tập này làm benchmark độc lập.

Giới hạn: human review là snapshot scope tự khai có hỗ trợ AI; chưa độc lập xác thực hành vi/identity, chưa expert/claim-level closure hoặc semantic Gold toàn corpus. Technical hashes/spans không chứng minh mọi entailment, completeness hay absence of unsupported claims trong free text. Chưa xác minh luật hiện hành, version consolidation, global dependency/semantic alias closure, semantic leakage hay practical reasoning. Independent benchmark reviewer/reference/rubric chưa hoàn tất. Không chứng minh Adapter tốt hơn base model.

## Verification

9 authoritative parent manifests và 1.147 distinct bound files khớp hash; [parent validation](parent_manifest_validation.json). Final payload checks:70 whole-payload digests,165 distinct standard source spans per payload,60 source-fingerprint mappings ở những payload có schema này. Pilot revision evidence kiểm qua source spans/claim bindings và manifest lineage, không tự tạo field fingerprint thiếu. Correction giữ parent ID/hash và nguồn/evidence/context/group/exposure/scope của original. Holdout414⊆423⊆437 nguyên vẹn; direct/context/dependency và evidence bindings không chạm protected IDs; 0 group conflicts. Không chứng nhận global semantic closure.

Baseline LOCAL673/673 PASS;3 external groups EXTERNAL_UNVERIFIED, không truy cập Drive/Colab. Toàn bộ1.154 pre-existing files nguyên SHA-256, modified0/missing0 theo [snapshot](pre_finalization_snapshot.json) với exclusions đã ghi (Git/env/cache thư viện/symlinks). Tất cả file mới chỉ trong namespace finalization; không cleanup/archive, sửa TODO hoặc sửa artifact cũ. Git tracked/staged diff trống; không stage/commit/push.

| Suite thực chạy | Cases | Kết quả |
|---|---:|---|
|baseline|35|PASS|
|evidence|57|PASS|
|semantic remediation|69|PASS|
|pilot import|8|PASS|
|batch generator|24|PASS|
|review preparation|18|PASS|
|workspace JS/DOM|25|PASS|
|finalization|8|PASS|

244 distinct test cases PASS,0 failed/0 skipped; không cộng357 test lịch sử hoặc các lượt chạy lại. [Actual logs](test_results.txt) chứa lệnh và kết quả. Read-only reproduction của quality report byte-identical; không chạy generator chế độ ghi. Training gate thực tế `validate_gold_annotations_v2.py --require-gold-ready` trả exit1 `TRAINING_EXPORT_BLOCKED`, đúng policy.

## Kế hoạch kế tiếp và trạng thái cuối

[Task 6.30C proposal](task630c_proposal.md) đề xuất source-first intent/claim generation, đa dạng targeted answers theo bằng chứng, practical application khi đủ facts/dependencies, risk axes, full review HIGH, LOW sampling chỉ sau calibration/phê duyệt riêng, review budget/stopping/quarantine, holdout/source components và independent benchmark. Chưa triển khai C hoặc áp sampling policy.

```text
TASK 6.30B FINALIZATION: PASS
SAMPLE 37 CORRECTION: ACCEPT_AS_SCOPED — EXACT PAYLOAD / COMPLETE DECLARED REVIEW
BATCH1 ACCEPTED: 43
PILOT ACCEPTED: 27
TOTAL ACCEPTED: 70
EXPERT REVIEW PENDING: 1 (pilot19, outside accepted)
OUTSTANDING CORRECTIONS: 0
AUTHENTICATED APPROVAL: NOT_PROVIDED
BASELINE INTEGRITY: LOCAL673/673; EXTERNAL3 UNVERIFIED
MANIFEST VALIDATION: PASS (parent chain and new manifest)
TESTS EXECUTED: 244 distinct cases; PASSED244; FAILED0; SKIPPED0
PREEXISTING FILES MODIFIED: 0/1154
TASK 6.30C PROPOSAL: READY
TASK 6.30C EXECUTION: NOT_AUTHORIZED
GOLD DATA READY: NO
TRAINING EXPORT: BLOCKED
TRAINING EXECUTED: NO
```
