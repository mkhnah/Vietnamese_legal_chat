# Import development review

Giữ nguyên [workspace24 câu hỏi](../task631/development_review.html) và candidates Task6.31. Chưa nhận JSON review thật, trạng thái **HUMAN_REVIEW_PENDING**.

Sau khi người review export JSON, từ repository root chạy:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task631b.review_import /absolute/path/task631_development_review.json
```

Importer đọc schema chính xác `task631-review-1`, so dataset digest, đủ24 IDs không trùng, exact payload digests, source hashes/spans, facets và answerability của payload gốc. Saved records cần reviewer identity, timezone timestamp hợp lệ, scope, decision, rationale, limitations và đủ checklist. Không suy diễn dữ kiện thiếu; draft giữ pending. Checks OK là tự khai, không phải authenticated approval.

Kết quả append-only nằm trong `data_pipeline/data/v2/experiments/task631b/review_import/<input_digest>/validated_review.json`. NEEDS_CORRECTION sinh một revision proposal riêng có ID/digest và trạng thái PENDING_REVIEW_OF_NEW_PAYLOAD. Proposal chưa phải payload đã sửa/approved; cần materialize và review đúng revision ở bước tiếp theo, không tái dùng approval của payload gốc. Giữ nguyên câu hỏi và review xuất gốc; importer không sửa reference answer hoặc tự cấp evidence status KNOWN.

Không tạo blank review export để giả là người đã gửi dữ liệu. Fixtures với danh tính SYNTHETIC chỉ nằm trong tests tạm. Development review không chuyển câu hỏi thành independent Gold hoặc SFT samples, và mọi output vẫn training_export_eligible=false.

Sau khi import thật, release manifest Task6.31B sẽ phát hiện các output mới chưa đăng ký: tạo exact extension manifest version mới dưới authorization tương ứng, không sửa seal cũ. Không ghi output review vào reports đã freeze.
