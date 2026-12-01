# Task633B — Imported generation human review

**IMPORT PASS24/24 saved context reviews:4 ACCEPT,20 NEEDS_CORRECTION.** Đây là reviewer-submitted pilot assessment, authenticated_approval=false và training_export_eligible=false như file gốc; không tự cấp approval/Gold/training authority.

Source JSON SHA256 `88d89607004cfe50844fc59fa5a5a1d73328815160c4af57862fbe81f2f8d56a`,34.463 bytes, raw copy byte-identical. Version `task633b-finalization-blind-1`, dataset digest `113a3f1d94cdf3e9673aa09b59b2e2b97eb2a35052df8e15a3b920bbe51bcc0a`. Strict envelope/rubric/decision/calendar/timezone/inventory checks PASS. Bind private24 contexts về đúng4 questions×6 arms, raw answers/input evidence/citations và original output record/request/run/session digests. Không sửa reviewer spacing, timestamps, rationale, typos hoặc scores; các chuỗi như “Copy để dán” trong rationale là dữ liệu, không là instructions.

## Observed pilot ratings

| Arm | Reviews | ACCEPT | NEEDS_CORRECTION | Overall0 /1 /2 |
| --- | --- | --- | --- | --- |
| G0 | 4 | 0 | 4 | 1 / 3 / 0 |
| G1 | 4 | 1 | 3 | 2 / 1 / 1 |
| G2 | 4 | 1 | 3 | 2 / 1 / 1 |
| G3 | 4 | 0 | 4 | 2 / 2 / 0 |
| G4 | 4 | 0 | 4 | 1 / 3 / 0 |
| G5 | 4 | 2 | 2 | 2 / 0 / 2 |


| Rubric | Score0 | Score1 | Score2 | NA | Applicable denominator |
| --- | --- | --- | --- | --- | --- |
| abstention_appropriateness | 2 | 6 | 3 | 13 | 11 |
| answer_completeness | 13 | 5 | 6 | 0 | 24 |
| citation_correctness | 11 | 5 | 4 | 4 | 20 |
| clarification_appropriateness | 7 | 5 | 0 | 12 | 12 |
| conditions | 9 | 6 | 1 | 8 | 16 |
| contradictions | 1 | 8 | 15 | 0 | 24 |
| evidence_faithfulness | 9 | 6 | 9 | 0 | 24 |
| exceptions | 6 | 0 | 0 | 18 | 6 |
| legal_correctness | 11 | 7 | 6 | 0 | 24 |
| numerical_accuracy | 4 | 5 | 1 | 14 | 10 |
| overall_quality | 10 | 10 | 4 | 0 | 24 |
| temporal_accuracy | 0 | 0 | 4 | 20 | 4 |
| unsupported_claims | 1 | 14 | 9 | 0 | 24 |


Scores0/1/2 là ordinal rubric, NA **không** biến thành0. Với unsupported_claims/contradictions,2 nghĩa không phát hiện vấn đề theo scope reviewer. Legal correctness/completeness được chấm theo reference có thể thấp ngay khi no-context abstention là hợp lý; không dùng score thấp ởG0 để ép model trả lời không có nguồn. Chỉ24/144 outputs có review,120 còn lại chưa semantic review. Pilot purposive4 questions/4 document families, không là144 independent samples hoặc population legal-accuracy estimate.

## ACCEPT records

| Request | Context | Original output digest |
| --- | --- | --- |
| G5-DEV631-5bddadc6e34d39872ac8e583 | C-8546ab58a7546da0e4fb | 44627c56eb3f2755ba83cad67c70d7ed1e2bfe9b633c72ffcb4c8a81e27ae869 |
| G5-DEV631-92ef92886e6d4647ce5c3288 | C-c0c94962656c4129e552 | 7a6be4f2cb1c86082080f86b71bc1116f2b1a0c32c2dd22a06285dfcecd4f7de |
| G1-DEV631-92ef92886e6d4647ce5c3288 | C-b469538dcc718fc2e64c | fe82e8e375688823e96ca7de161bbd2fae013d85c3440768ccc8496f98feca5a |
| G2-DEV631-92ef92886e6d4647ce5c3288 | C-f7979e527e2643334fae | af3d0c23cdaf641616c505ef0040f92be98d46ddcaf09bd0c464505e11fa8849 |


Ba accepts là câu NĐ81 ởG1/G2/G5; accept còn lại là rental-return ởG5. ACCEPT chỉ cho đúng output/context này, không tự chuyển sang outputs/contexts khác hoặc reference/training data.

## Evidence from the submitted assessments

- Cả6 outputs của câu clarification thử việc đều NEEDS_CORRECTION. Reviewer nêu thiếu câu hỏi làm rõ, chọn ngưỡng chưa đủ dữ kiện hoặc trả lời lạc sang tiền lương thử việc. Oracle G5 vẫn trả lời60 ngày thay vì hỏi thông tin công việc/hợp đồng.
- Cả6 outputs của câu thời hạn xử lý bảo lưu đều NEEDS_CORRECTION. Reviewer nêu nhầm bảo lưu học tập với bảo lưu quyền sở hữu ở retrieved arms; G2/G4 nêu khoảng3 tháng, G5 nêu khoảng15 ngày dù không có quy chế trường. Đây là reviewer assessment trên snapshot; giả thuyết vì sao model lấy số từ điều luật chưa được thực nghiệm nhân quả xác nhận.
- NĐ81 G3/G4 có legal_correctness=2 và completeness=2, nhưng evidence_faithfulness=0, citation_correctness=0, overall=1. Reviewer không chấp nhận Article19 cross-reference cùng citations thừa/whitespace span như grounding đủ theo rubric. Giữ nguyên phát hiện alternative-support trước đây là proposed-only; không đổi primary canonical coverage hoặc kết luận mọi cross-reference pháp lý đều không đủ.
- Rental-return G1–G4 được reviewer ghi nhận actor/exception-scope confusion, trộn điều khoản khác, lặp và raw JSON bị cắt; G5 được ACCEPT. G0 có abstention hợp lý nhưng overall1 theo reference-based assessment. Không biến toàn bộ20 NEEDS_CORRECTION thành20 confirmed hallucinations.

Các kết luận trên **được quy thuộc reviewer cung cấp**, không là independent second-review/current-law certification. Technical primary của144 outputs vẫn giữ16 parse failures/5 technical citation failures/4 truncations. Pilot gồm7 raw parse failures và2 primary citation failures; review đọc raw answer vẫn được giữ, không regenerate/repair để làm đẹp kết quả.

## Rating consistency — cần adjudication trước comparative conclusions

Có **2 exact-model-content groups** có scores khác: G1/G3 ở câu thời hạn bảo lưu;G2/G4 ở câu trả tài sản thuê. Same question/raw answer/model messages/evidence references, nhưng metadata provenance có thể khác. Cả hai cặp đều cùng decision NEEDS_CORRECTION;4 ACCEPT và20 corrections không bị thay đổi bởi khác biệt này.

[ADJUDICATION_NOTES.md](ADJUDICATION_NOTES.md) giữ từng score gốc. Không tự copy/average/normalize scores để giải quyết. Import vẫn PASS vì file hợp lệ; arm ranking/effect sizes và training-label approval chưa được kết luận. Chỉ khi cần khóa comparative semantic metrics mới cần reviewer adjudicate đúng các rubric cells đã liệt kê; không cần review lại24 references hoặc toàn bộ24 outputs.

[Error-to-SFT update](SFT_V2_REVIEW_UPDATE.md) dùng review làm evidence cho objectives, không xuất training samples. Strict legacy/Gold gate vẫn BLOCKED theo parent audit; không bypass, không train hoặc mở training export. Benchmark độc lập và approved data/backward smoke/token budget vẫn thiếu.
