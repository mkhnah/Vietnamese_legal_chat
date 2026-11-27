# Research questions và giả thuyết

| RQ | Câu hỏi | So sánh đã định trước | Endpoint chính |
|---|---|---|---|
| RQ1 | Structure-aware có cải thiện truy xuất so với fixed-size/recursive? | E9−E3, E9−E6; E7−E1/E4 và E8−E2/E5 hỗ trợ | Canonical evidence coverage tại budget 2.048 tokens |
| RQ2 | Hybrid có hơn BM25/dense riêng? | E9−E7, E9−E8; các hàng fixed/recursive hỗ trợ | Cùng endpoint retrieval |
| RQ3 | Kết hợp structure-aware + hybrid có cải thiện tính đúng, đầy đủ, citations? | Generation E9−E3, E9−E6, E9−E7, E9−E8 với cùng model/prompt/budget | Legal correctness rubric chuẩn hóa |
| RQ4 optional | Fine-tuning bổ sung giá trị khi RAG giữ nguyên? | Base instruct + fixed RAG config so với adapter hợp lệ + cùng config | Correctness, unsupported claims, cost |

H1/H2/H3: chênh lệch kỳ vọng dương; giả thuyết không là chênh lệch bằng 0. Dùng CI hai phía và kiểm định paired đã đăng ký trước. E9 có thể không tốt nhất; báo cả kết quả âm và trade-off. Không lấy thiếu training data làm giả thuyết mặc định.

RQ1 là tác động của phương pháp phân đoạn cộng restoration đã định nghĩa; ablation “tắt restoration” giúp phân biệt tác động boundary với context. RQ2 được diễn giải cùng số candidate và chi phí (hybrid dùng hai nhánh). RQ3 chỉ được trả lời sau review độc lập; source overlap/ROUGE/loss không thay thế legal correctness.
