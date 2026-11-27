# 6.29B finalization — đã ghi lựa chọn, còn mẫu12 cần xác nhận

17 original +10 B revisions không còn điều kiện lựa chọn;1 B revision chọn có điều kiện;2excluded (06/10). Selected28 không phải training-ready hoặc human-approved.

- [Decision record](researcher_decision_record.md) / [checklist](finalized_selection_checklist.csv).
- [Mẫu12: nguyên văn nguồn, original, B revision và đề xuất mới](sample_12_focused_review.md). Đề xuất mới chưa tự chọn; mẫu12 HUMAN_CONFIRMATION_REQUIRED.
- [Selection report](pilot_selection_report.md), [lessons](pilot_lessons_learned.md), [đề xuất6.30](task630_expansion_proposal.md).
- [Verification](verification.json), [actual tests](test_results.txt).

Data: `data_pipeline/data/v2/sft/task629b_finalization/`. Selected payload là candidate-only, bảo toàn original/revision IDs/digests và lineage; không input trainer.

Human content approval NOT_VERIFIED_BY_THIS_REQUEST; authenticated approval NOT_PROVIDED. Expert/independent benchmark PENDING; gate BLOCKED. Chưa Task6.30 execution, Drive/Colab hoặc fine-tuning.

Read-only reproduction: `python3 -B docs/task73_remediation/v2/task629b_finalization/finalize_pilot.py --reproduce`
Tests: `python3 -B -m unittest discover -s docs/task73_remediation/v2/task629b_finalization -p test_finalize_pilot.py -v`
