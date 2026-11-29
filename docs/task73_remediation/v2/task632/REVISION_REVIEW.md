# Review đúng năm payload mới

Mở [workspace 5 revisions](revision_review.html) trong browser. Trang hoạt động offline, kiểm tra SHA bằng WebCrypto trước khi hiển thị. Nếu browser báo lỗi WebCrypto, dùng browser hỗ trợ secure context/file local; không bỏ bước digest verification.

Mỗi mẫu hiển thị original question/answer, comment thực, revised answer, diff, parent ID/digest, revision ID/digest, toàn bộ canonical article và highlighted evidence, facets mới cùng source/span mapping. Q22 hiển thị cả Điều25 và khoản3 Điều24; các nguồn đều trong corpus admitted.

| Câu gốc | Thay đổi | Evidence/facets cần đối chiếu |
|---|---|---|
| 2 | Thêm cuối mỗi học kỳ chính | >24; nhánh OR với >50%; trường lựa chọn điều kiện; không áp dụng đồng nhất; giới hạn hai lần liên tiếp |
| 8 | Làm rõ hai bên thỏa thuận và đối tượng so sánh | Thời điểm giao kết; quyền/nghĩa vụ với người làm trọn thời gian; các quyền còn lại |
| 20 | Nêu bên thuê là người không trả tiền | Trả theo kỳ; ba kỳ liên tiếp; quyền bên cho thuê; ngoại lệ thỏa thuận/pháp luật |
| 22 | Hỏi làm rõ trực tiếp | Công việc/chức danh/trình độ theo Điều25; loại/thời hạn hợp đồng có thêm Điều24(3); không chọn số ngày |
| 23 | Hỏi lý do rồi dữ kiện theo từng trường hợp | Điểm d riêng cho lý do cá nhân; chứng nhận điều trị điểm c; không gộp điều kiện với điều động/đại diện quốc gia; quy chế trường |

Answer đề xuất của bạn được giữ nguyên; phần bổ sung chủ yếu là facets chi tiết và evidence Điều24(3) cho Q22. Câu hỏi và answerability của năm mẫu không đổi. [Isolation check](revision_isolation.json) xác nhận nguồn không giao 437 protected sources hoặc 70 accepted SFT source bindings. Nguồn Điều24 đã có trong câu6 gốc; đây là thêm mapping trong revision, không thêm corpus. Document-family exposure vẫn có, toàn bộ dependency closure/semantic independence UNKNOWN.

Review cả answer và evidence/facets hiển thị. Các trường reviewer, thời gian, checklist và quyết định đều để trống ban đầu. Chọn thời điểm thực, điền phạm vi/rationale/limitations rồi **Lưu quyết định đã đối chiếu**. Autosave chỉ lưu draft; chỉnh sửa sau khi save sẽ bỏ saved flag. Export `task632_revision_review.json`; Import JSON backup chỉ nhận đúng dataset/revision digests, không nhận review của payload gốc. Việc EXCLUDE/DEFER/NEEDS_EXPERT_REVIEW vẫn hợp lệ; không ép đủ 24 accepted.

[AI-assisted audit](ai_assisted_review.json) là lượt đối chiếu nguồn riêng của cùng assistant triển khai; không phải human approval hoặc blinded independent second-model review. Các nhận xét vẫn cần bạn đối chiếu, không được dùng thay quyết định thật.

Sau khi gửi JSON mới, Task6.32 tiếp tục C–F theo authorization hiện có, không cần viết lại prompt. Freeze còn phụ thuộc guard integrity và trust anchor; xem [migration proposal](MIGRATION_PROPOSAL.md). Không sửa decision của payload cũ thành accept để bỏ qua review revision.
