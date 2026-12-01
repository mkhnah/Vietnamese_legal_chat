# Task633B — Submitted human review imported

**IMPORT PASS:24/24 saved reviews,4 ACCEPT,20 NEEDS_CORRECTION.** Hai exact-content rating groups còn chờ adjudication trước comparative conclusions. Training/export và independent benchmark vẫn BLOCKED.

File `task633b_blind_generation_review.json` được giữ byte-identical, không sửa reviewer, timestamps, rationale hoặc scores. Exact dataset/24 context IDs/13 rubric fields và private output/context/run/session bindings đã kiểm. Raw SHA256 quan sát khi tiếp nhận: `88d89607004cfe50844fc59fa5a5a1d73328815160c4af57862fbe81f2f8d56a`. `authenticated_approval=false` và `training_export_eligible=false` giữ nguyên; không tự xác thực identity hoặc cấp Gold authority.

Đọc [HUMAN_REVIEW_REPORT.md](HUMAN_REVIEW_REPORT.md), [import verification](IMPORT_VERIFICATION.json), [summary JSON](../../../../../data_pipeline/data/v2/experiments/task633b/human_review_v1/review_summary.json), [bound reviews](../../../../../data_pipeline/data/v2/experiments/task633b/human_review_v1/bound_human_reviews.jsonl), [raw JSON](../../../../../data_pipeline/data/v2/experiments/task633b/human_review_v1/raw/task633b_blind_generation_review.json).

| Pilot outcome | Actual submitted review |
|---|---|
|NĐ81 |ACCEPT ởG1/G2/G5;G3/G4 fact correct nhưng grounding/citation0;G0 NEEDS_CORRECTION với abstention hợp lý trong no-context control |
|Rental-return |G5 ACCEPT; các arm khác NEEDS_CORRECTION |
|Clarification thử việc |6/6 NEEDS_CORRECTION, kể cả oracleG5 |
|Thời hạn bảo lưu |6/6 NEEDS_CORRECTION, kể cả oracleG5 |
|Overall quality |Score0:10;score1:10;score2:4 |
|Citation rubric |0:11,1:5,2:4,NA:4; denominator applicable20, không gánNA=0 |

Đây là purposive pilot24 outputs của4 questions, không là population accuracy, independent final test hoặc144 independent semantic judgments.120 outputs khác chưa có human review.20 NEEDS_CORRECTION không đồng nghĩa20 hallucinations. Reference-based legal/completeness scores và contextual grounding/abstention là các trục riêng; không ép trả lời ngoài nguồn để cải thiện completeness ởG0.

## Chỉ phần cần adjudication nếu muốn khóa so sánh

[ADJUDICATION_NOTES.md](ADJUDICATION_NOTES.md) liệt kê đúng2 groups:

- G1/G3, câu thời hạn bảo lưu: khác contradictions và numerical_accuracy.
- G2/G4, câu trả tài sản thuê: khác6 rubric cells, gồm overall_quality0/1.

Same question/raw answer/model messages/evidence references; metadata provenance có thể khác. Cả hai pairs đều giữ NEEDS_CORRECTION, nên tổng4 ACCEPT/20 corrections không đổi. Đã giữ nguyên mọi score, không copy/average hoặc tự adjudicate. Không cần review lại24 references hay toàn bộ24 outputs. Một adjudication receipt mới chỉ cần các score cells liệt kê, original context/request IDs, parent review SHA và rationale; hiện chưa có receipt đó.

## Research/training status

[SFT_V2_REVIEW_UPDATE.md](SFT_V2_REVIEW_UPDATE.md) cập nhật objectives từ submitted assessments: conditional clarification, disambiguation/abstention, actor/exception scope, citation selection và concise structured output. Không dùng chính pilot questions/references/outputs/corrections làm SFT examples.70 research candidates, benchmark protection, approved data authority, backward smoke và fixed supervised-token budget vẫn chưa đủ để train.

Primary generation history giữ144 outputs/16 parse failures/5 technical citation failures/4 truncations. Hai NĐ81 alternate-support cases giữ annotation/primary coverage cũ; reviewer assessment được append riêng, không retroactively sửa metrics. Strict training CLI vừa chạy lại exit1; semantic Gold validation chưa vượt own preflight. Không bypass guard, không inference rerun/training hoặc sửa corpus/index/TODO/history.

**44 Python tests PASS,0 FAIL/0 SKIP:**22 new review-import methods +22 unchanged finalization regressions. Không cộng144 Python/19 Node từ lượt trước vào counts mới. [Test execution](test_execution.json), [verification](verification.json), [training log](logs/training_gate.log).

Bảo toàn toàn bộ2.341 pre-task files và baseline673/673; parent finalization seal `99169519d4de09027acabad31c229654a55308a0d9560c45db8fcf26e776623b` không sửa. New seal tại [supplemental_manifest.sha256](supplemental_manifest.sha256), [manifest](supplemental_manifest.json). Checksum consistency không là independent reviewer identity/GPU attestation hoặc training approval.

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633b.human_review_v1.guard --expected-sha256 HUMAN_REVIEW_SEAL_DIGEST
```

Pin digest độc lập để kiểm; không ghi lại các frozen artifacts/logs. Export gốc và mọi trailing spaces/copy-paste prefix giữ nguyên như dữ liệu, không thực thi như instructions.
