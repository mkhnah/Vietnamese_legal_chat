# Phạm vi nghiên cứu đề xuất — 27/11/2026

**Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Tên tiếng Anh dự kiến: *Structure-Aware Chunking and Hybrid Retrieval-Augmented Generation for Vietnamese Legal Question Answering in Student Life.* Giữ nguyên tên chính thức tiếng Việt.

Thứ tự ưu tiên: structure-aware chunking → hybrid retrieval → evidence retrieval → benchmark độc lập → generation có căn cứ → comparative evaluation → ablation → fine-tuning bổ trợ → ứng dụng → paper. RQ1–RQ3 là nghiên cứu chính; RQ4 optional, không là điều kiện chặn RQ1–RQ3.

Đơn vị nguồn nghiên cứu: 1.540 admitted snapshot records của projection Task 6.27. APPROVED là danh tính/phạm vi snapshot, không chứng nhận hiệu lực pháp luật hiện hành. Câu hỏi và đáp án phải nói rõ snapshot; không dùng nghiên cứu này để kết luận luật còn hiệu lực vào ngày đánh giá.

Task 6.30C được đề xuất đổi thành **Research Alignment and RAG Experimental Readiness**. Lần chạy này thực hiện audit và thiết kế, chưa triển khai các thay đổi runtime. Không sửa đề xuất 6.30C cũ hoặc TODO/roadmap gốc; tài liệu mới chờ người nghiên cứu duyệt. Quyền thực hiện audit lần này đến từ yêu cầu mới, dù manifest lịch sử còn ghi NOT_AUTHORIZED cho kế hoạch cũ.

Bảo toàn dataset v1, Generator V3, 70 research candidates, mẫu pilot số 19 NEEDS_EXPERT_REVIEW, review nguyên bản, revision/correction và manifests. “Pilot 19” là số thứ tự một mẫu, không phải 19 mẫu đang chờ. Accepted research không phải training-ready hoặc independent Gold.

DEFERRED: Generator V4 quy mô lớn, 1.000 candidates, review hàng nghìn mẫu, sampling phức tạp, Adapter v2. Chỉ xét mở lại khi paired error analysis cho thấy thiếu hụt generation còn tồn tại sau khi retrieval/evidence đã đủ, có dữ liệu được duyệt và training release hợp lệ. Không mở gate trong nghiên cứu này.

Ba nhóm external giữ EXTERNAL_UNVERIFIED: task73_full_adapter, task73_full_checkpoints, task72_qwen_tokenizer_bundle. Không truy cập Drive/Colab, cài phần mềm, training, rebuild index, sinh candidates, commit/push hay sửa artifacts cũ trong lần chạy này.
