# Task 6.28B — Báo cáo chuẩn bị kiểm duyệt

Ngày: 24/11/2026. Preparation PASS; human/expert PENDING; gold chưa sẵn sàng. Chỉ dùng snapshot local, không xác minh pháp luật hiện hành.

## Nội dung đã đối chiếu

```json
{
  "annotations": 10,
  "propositions": 32,
  "claims": 54,
  "conclusions": 21,
  "propositions_needing_structural_correction": 17,
  "claims_needing_segmentation_or_scope_correction": 29,
  "atomic_claim_candidates": 55
}
```

32 fragments đều exact source/span. 17 đề xuất sửa cấu trúc không đồng nghĩa 17 quy định sai: 11 mảnh mục tiêu cần gộp context, 3 mảnh lao động (ngưỡng thời gian/chồng lấp mức), 3 mảnh thời điểm BLDS. 15 mảnh còn lại vẫn cần duyệt dependencies.

Điều 41: không thấy mất cụm mục tiêu literal trong inventory; cần giữ nhằm/để/góp phần. Điều 101: giữ thỏa thuận, không lãi, nghĩa vụ công dân, 01 tuần, 01 tháng, hoàn trả, nhập ngũ và nghỉ hằng năm. Điều 450: giữ hai nghĩa vụ khoản 1, các điều kiện đồng thời khoản 2 và hai nhánh thời điểm khoản 3. Không suy hiệu lực hay thêm quy định ngoài nguồn.

Các claim được đánh giá theo nội dung và exact spans, không theo tên fixture. Heading bị loại khỏi substantive claims; compound được tách tại vị ngữ độc lập nhưng giữ parent context. Việc tách còn là AI proposal, chưa phải gold atomicity. Từng conclusion có sáu facets để người duyệt điền.

Legacy: 63 source IDs; 126 câu benchmark; 181 train, 12 val liên quan. Xem [báo cáo leakage](legacy_benchmark_leakage_report.md). Không suy Adapter memorization.

## Holdout và pilot

Đã inventory 1545 source records; 397 reserved research holdout; 14 nguồn draft cũ giữ riêng. Đóng closure của cross-document full-source near matches và source/clause/point/supplement exact matches trước khi tạo câu pilot. Near-unit aliases chưa được kiểm tra toàn diện.

Phát hiện 83 content-pair candidates; 6 source aliases bị loại thêm. Đây là lexical candidate detection, không phải chứng nhận tương đương pháp lý.

Reservation là kế hoạch loại khỏi future SFT mọi article/clause/point/supplement/paraphrase/synthetic QA/summary derivative. Chưa tích hợp generator v2 vì ngoài scope. RAG được giữ nguồn, không thay index. Cross-reference/amendment inventory được ghi để duyệt trước release; chưa tuyên bố dependency closure ngữ nghĩa hoàn chỉnh.

Pilot distribution:

```json
{
  "POINT_SPECIFIC": 1,
  "EXCEPTIONS": 1,
  "CONDITIONS": 1,
  "PRACTICAL_APPLICATION": 1,
  "RIGHTS_AND_OBLIGATIONS": 1,
  "MULTI_CLAUSE": 1,
  "CLAUSE_SPECIFIC": 1,
  "ARTICLE_FULL": 1
}
```

Thiết kế 150 primary types: {"ARTICLE_FULL": 20, "CLAUSE_SPECIFIC": 20, "POINT_SPECIFIC": 15, "MULTI_CLAUSE": 20, "CONDITIONS": 20, "EXCEPTIONS": 15, "RIGHTS_AND_OBLIGATIONS": 20, "PRACTICAL_APPLICATION": 20}. Đây là target nghiên cứu ban đầu; không ép số lượng. Pilot tối đa 24, hiện một ứng viên mỗi nhóm có nguồn cấu trúc phù hợp; answer=null. Supplement/multi-source và các strata chưa đủ phải bổ sung sau kiểm duyệt, không giả gold.

## Tài liệu và quyết định còn chờ

Bắt đầu từ [research review packet](research_review_packet.md) và [checklist](research_review_checklist.md). Mọi ô reviewer/quyết định trống. Researcher self-review không được ánh xạ thành independent approval. Giữ enum, authentication và training gate 6.28A. Research-grade release chỉ là đề xuất tương lai, chưa áp dụng.

Artifacts JSON/JSONL ở data_pipeline/data/v2/gold/task628b; mỗi artifact và input được hash trong task628b_manifest.json. prepare_review.py mặc định read-only, --write fresh-only; validate_packet.py đối soát spans, references, gates và reproducibility. Xem verification.json và test_results.txt cho kiểm thử/hậu kiểm thực tế.

External Adapter/checkpoints/Qwen tokenizer vẫn EXTERNAL_UNVERIFIED. Không network/API/model/training/SFT export hoặc commit/push; dừng sau 6.28B.
