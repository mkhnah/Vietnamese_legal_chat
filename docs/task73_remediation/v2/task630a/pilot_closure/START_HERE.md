# Pilot28 — bắt đầu human content review

Selection đã chốt, gồm compact mẫu12. Nội dung chưa được người nghiên cứu đối chiếu đầy đủ:0/28reviewed,28pending. StageII dừng tại mandatory checkpoint.

1. Mở [workspace offline](pilot_review_workspace.html) bằng Chrome/Safari; không cần server, tài khoản hoặc dependencies. Hoặc đọc [packet](pilot_human_review_packet.md) và điền [CSV](pilot_human_review_checklist.csv).
2. Chọn từng mẫu, đọc selected Q/A cạnh nguyên văn nguồn và citation, đối chiếu8mục checklist. Nhập quyết định thật, reviewer identity, timestampISO8601cótimezone, scope, rationale, limitations. Các ô ban đầu trống, không có autoaccept.
3. Bấm “Lưu quyết định” để lưu draft trong browser (nếu hỗ trợ localStorage). Bấm “Tải JSON review” thường xuyên để backup; có thể nhập lại JSON cùng inventory/digests. Browser không tự ghi repository. Thông tin nhập chỉ ở máy, không fetch/upload. Nếu đổi browser hoặc xóa storage, dùng JSON backup; file localStorage không thay thế authenticated receipt.
4. Trả fileJSON hoặc CSV đã điền để kiểm tra actual28decisions và xử lýNEEDS_CORRECTION/re-review; DEFER/EXCLUDE/EXPERT không tínhaccepted. Không cần ép accept28mẫu. Chưa có kết quả review thật nên StageII không chạy.

Identity/timestamp do bạn thực sự cung cấp; công cụ không xác thực chữ ký. Human content review hoàn thành, authenticated approval và dataset release là ba trạng thái khác nhau; không mở training gate bằng checklist. Dữ liệu nguồn là pinned snapshot, chưa xác minh hiệu lực luật hiện hành.

Xem [mẫu12](sample12_revision_report.md), [closure report](pilot_closure_report.md), [kế hoạch StageII](stage2_preparation_plan.md), [verification](verification.json), [test log](test_results.txt).

Read-only reproduce: `python3 -B docs/task73_remediation/v2/task630a/pilot_closure/build_pilot_closure.py --reproduce`
