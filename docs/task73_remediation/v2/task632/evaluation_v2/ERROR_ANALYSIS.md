# Error analysis — scoped development evidence

[189 eligible query×configuration records](error_analysis.json) tại rank5/context2048 chứa flags tự động; đây là annotation coverage proxies, không tự phán quyết sai pháp lý. Các loại wrong subject/condition/exception/numeric/time và semantic cross-reference cần adjudication thật khi có output generation, chưa có ở task này.

Hai tình huống đã đối chiếu trực tiếp với source mappings và assembly events:

1. **Giá thuê tài sản mặc định — DEV631-d556f36b5435337ef155d9a9.** BM25 E1/E4/E7 đặt Điều473 ởrank10; top5 không có approved article evidence. Complete context2048 vẫn1 vì assembly dùngdepth100 và giữ được bundle này. Đây là vấn đề ordering/lexical retrieval ởtop5, không phải Gold sai hoặc evidence absent toàn pool. Không đổi annotation để nâng scores.
2. **Lương làm thêm ngày nghỉ hằng tuần — DEV631-27ee5e1fb0544e614830f492.** E2 dense có Điều98 ởrank4, Recall@5=1, MRR@5=.25. Sau các higher-ranked bundles, thêm Điều98 cần2177tokens>2048 nên bị skip; returned context1981tokens, coverage/facets0. Đây là rank-order/context-budget interaction. E2/E5/E8 đều thiếu đúng một câu tại2048;4096 khắc phục complete metric trên bộ này. Không quy lỗi này thành structure-aware tốt/xấu hơn.

175/189 records có BUDGET_OVERFLOW_BUNDLE_SKIPPED: chỉ phản ánh ít nhất một bundle trong100 bị loại, không phải175 câu trả lời sai.43 có raw selected span overlap; compact interval union loại canonical duplicates.3 flags zero evidence tại rank5 là cùng câu giá thuê ở3 BM25 variants;3 missing-facet flags2048 là cùng câu lương làm thêm ở3 Dense variants. Không cộng chúng như các lỗi độc lập.

Không có RESTORATION_RECOVERED_REQUIRED_EVIDENCE flag tại2048 trong annotation scope hiện tại. Cross-reference counts UNKNOWN không được đổi thành cross-reference failure nếu chưa biết required target. Không có actual numeric/temporal mismatch hoặc unsupported generated answer để đếm vì chưa chạy generation. Các approved spans có thể bao trọn khoản; việc không cover một phần có thể làm fail một facet rộng dù thông tin ngắn hơn đủ cho câu hỏi. Muốn thu hẹp spans phải review payload/annotations mới, không sửa sau khi thấy results.

Ưu tiên follow-up: đánh giá ranking/selection tradeoff trên benchmark riêng; ablate restoration với same candidate pool và matched context budgets; review semantic dependencies; chỉ sau đó thêm generation/blind legal rubric. Không tuning independent test hoặc mở SFT/training từ các flags này.
