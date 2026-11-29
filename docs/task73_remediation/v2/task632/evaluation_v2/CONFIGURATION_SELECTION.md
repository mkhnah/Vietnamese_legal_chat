# Configuration selection rationale

**Development default đề xuất: E1 — fixed-size + PyVi BM25, BGE context budget2048.** Đây là lựa chọn theo protocol đã ghi trước scores ở execution_plan, không phải kết luận phương pháp khoa học tốt nhất.

Primary complete required-evidence@2048: E1/E3/E4/E6/E7/E9 cùng1.0; Dense configs20/21. Tie-break canonical coverage: sáu configs trên cùng1.0. Tie-break token efficiency: E1=.070867671, E4=.070793047, E7=.070799852, hybrid khoảng.045. E1 thắng số học ở criterion thứ ba; chưa cần dùng cost tie-break. Chênh E1 với E4/E7 rất nhỏ (~0.007percentage points efficiency), không coi có ý nghĩa thống kê hoặc ổn định ngoài sample.

Budget1024 mất complete evidence ở2–3/21 câu tùyretrieval;2048 giữ21/21 cho BM25/Hybrid,4096 không tăng complete của các configs này nhưng tăng context allowance.2048 là proposed development operating point theo primary đã preregister, chưa được chứng nhận bằng generation tokenizer.

Giữ E9 structure-aware+Hybrid làm hypothesis/ablation cho nghiên cứu; không ép chọn E9 để khớp tên đề tài. Tên đề tài giữ nguyên. Trên development nhỏ, chưa thấy complete-evidence improvement do structure-aware; Hybrid cải thiện top1/1024 trên một số câu nhưng dùng thêm branch/pool. Không đổi core implementation hoặc indexes để cherry-pick.

Configuration bind: corpus1540/source hashes hiện có, chunks fixed1840 size600/overlap target60 theo offsets và special/header budgets đã kiểm, BM25 PyVi parameters cũ, no domain filter, candidate depth100, context restoration policy Task631, rankK1/3/5/10/15 và budget sweep1024/2048/4096. Không thay historical experiment_config; lựa chọn mới nằm trong analysis.json và seal version này.

Trước independent test: khóa config/model/tokenizer/prompt/metric và source-family grouping; không dùng test để tuning. Nếu generation-tokenizer budget, legal completeness review hoặc independent experiment cho kết quả khác, cần versioned proposal và căn cứ riêng. Chưa có final generation model, generation-token quality hoặc authenticated independent test Gold.
