# Stage I — inventory frozen, content review pending

Đã xác minh baseline/manifests/old artifacts và ghi lựa chọn compact12 đúng nguyên văn. 17original +10B revisions +1compact revision =28;06/10 vẫn loại do redundancy, không tạo mẫu bù. Outstanding selection conditions0, human content reviewed0/pending28. Không gọi inventory này training-ready.

Digest toàn record được tách khỏi identity digest. Compact revision liên kết original→B revision→focused proposal→compact; bốn nhóm có evidence IDs/hash/Unicode spans, thêm span địa lý riêng. Các27payload khác giữ nguyên. Giữ source lineage, historical exposure, source-component groups và risk proposals; không new source/dependency/assigned split. Protection414/423/437 không đổi trong scope đã khai báo, chưa global semantic closure.

Dedup được tính lại trên28QA; xem pilot_review_status.json để lấy actual pair scores/counts. Cặp shared-answer không tự bị xóa; lexical Jaccard không phải semantic duplicate verdict. Các original/revision cũ, kể cả06/10, không sửa.

Mandatory checkpoint: người nghiên cứu review toàn28actual selected pairs với digest/identity/timezone timestamp/scope/decision/rationale/limitations. NEEDS_CORRECTION phải xử lý và review lại payload sửa; DEFER/EXCLUDE/NEEDS_EXPERT_REVIEW không thuộc accepted subset. Không yêu cầu mọi item accept. Chốt actual accepted/deferred/excluded/pending và scope trước xem xét StageII.

Ba trạng thái độc lập: (1) actual researcher content review completed, (2) authenticated approval verified, (3) dataset release authorized. HTML/CSV chỉ thu thập (1), chưa xác thực danh tính/chữ ký và không tạo (2)/(3). Kết quả tải xuống là submission cần kiểm tra, không phải receipt.

STAGE II BLOCKED_PENDING_PILOT_REVIEW. New expansion candidates0; generator improvement plan only; không batch1 namespace, full generation, training serialization, training files, RAG/Adapter changes, Drive/Colab, dependencies hoặc training. Kiểm tra gate thật expected exit1 TRAINING_EXPORT_BLOCKED; actual logs/hashes ở verification/test_results.
