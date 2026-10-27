# Kiểm tra phân đoạn nguồn — 26/10/2026

Đầu vào: 1.525 Điều và 20 khối phụ lục. Đầu ra: 1,815 chunk, đo thật bằng tokenizer BAAI/bge-m3; trung bình 341.4, lớn nhất 800 token.

Bản nguồn đã đối chiếu dùng verified_chunking.py: giữ đoạn ký tự liên tục, ưu tiên ranh giới khoản/điểm khi vừa ngân sách, dùng ranh giới khoảng trắng khi đoạn quá dài. Nối source_char_span phải phủ toàn bộ full_content đúng thứ tự. Không dùng tập từ làm bằng chứng bảo toàn và không miễn trừ các Điều dài. Hàm public split_article_to_chunks cũng chọn nhánh này khi nhận bản ghi source_compared. Nhánh cũ tiếp tục phục vụ fixture và đầu vào ngoài corpus đã xác minh.

Phân bố: {'article': 1442, 'clause_group': 235, 'point_group': 97, 'sentence_fallback': 41}. chunk_level mô tả phạm vi phân đoạn, chưa chứng nhận mỗi chunk có đủ mọi điều kiện/ngoại lệ để áp dụng độc lập. Phải đọc toàn Điều và các văn bản dẫn chiếu trước áp dụng. source_record_id cho phép khôi phục ngữ cảnh; bảng giữ TSV và source_tables với cell spans, source page nếu có.

Kiểm định hash artifact/raw, source_span và 1.545 bản ghi → chunk: data_pipeline/data/audit/remediation_20261026/validation.json. Số token chi tiết và biểu đồ: [báo cáo token](chunk_token_distribution_report.md). Không suy độ đúng pháp lý hay luật hiện hành từ PASS kỹ thuật.
