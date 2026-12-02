# Task634B quality audit — workspace review mới

**AI semantic audit: hoàn thành 180/180. Human review/freeze: PENDING. Training: BLOCKED.** Payload v3 và toàn bộ lịch sử giữ nguyên.

Mở **[BENCHMARK_REVIEW.html](BENCHMARK_REVIEW.html)**. Đây là workspace duy nhất cho lượt review này, gồm nguyên bản, exact evidence, facets, AI findings, exposure và 66 đề xuất sửa có lineage riêng.

1. Lọc CRITICAL/HIGH trước, rồi theo lĩnh vực/nhóm; search hỗ trợ tiếng Việt không dấu.
2. Đọc câu hỏi, answer và nguồn. Nếu dùng đề xuất, nhấn chọn đề xuất rồi đối chiếu chính payload mới; thao tác này chưa ACCEPT và không chuyển approval cũ.
3. Điền reviewer/thời điểm thực, checklist và quyết định từng câu. Không chắc closure hoặc nội dung thì ghi UNKNOWN/NEEDS_CORRECTION; không ép ACCEPT để đủ số lượng.
4. Export **task634b_quality_review.json** để sao lưu/gửi lại. Autosave nằm trên browser; import đúng backup để resume. Backup v3 cũ đúng dataset digest được tiếp nhận; không chấp nhận digest khác. Progress chỉ đếm saved review của payload hiện tại, không phải Gold.

Risk: **4 CRITICAL / 44 HIGH / 55 MEDIUM / 77 LOW**. LOW không là human approval; closure vẫn UNKNOWN. 66 proposals chưa tự thay composition gốc 164/8/8 và 8 multi-source.

[Báo cáo semantic đủ 180 câu, composition, SFT và blockers](QUALITY_AUDIT_REPORT.md), [audit summary](audit_summary.json), [SFT replay](sft_audit_summary.json), [migration plan chưa ký](consumer_migration_plan.json), [verification](verification.json), [test execution](test_execution.json).

Source data và JSONL tại data_pipeline/data/v2/experiments/task634b_quality_v1: semantic_audit, proposed_revisions, alternative_evidence, reservation_conflicts, source_eligibility. Không có review/freeze/Gold/training approval mới. 70 previews giữ nguyên; 5 structured CLARIFY cần sửa/review trước release. Không mặc định 60 technically feasible đủ cho training.

Kiểm consistency bằng .venv/task631b/bin/python -B -m data_pipeline.experimental.task634b_quality_v1.guard --expected-sha256 DIGEST_GIỮ_ĐỘC_LẬP. Sidecar chỉ kiểm consistency. CLI cũ có exact inventory nên vẫn FAIL với paths mới; không sửa để bỏ unknown files. Sau seal không chạy builders vào namespace này; intake/revision tiếp theo dùng version mới.
