# Import review thực — Task 6.32

**PASS: nhập đúng 24 quyết định; 19 ACCEPT_AS_DEVELOPMENT, 5 NEEDS_CORRECTION.**

File gốc đọc lại từ `/Users/minhkhanhnguyen/Downloads/task631_development_review.json`, 61.189 bytes. SHA-256: `f090af50c6a94ebf63f7e6591481849b071b7376df3bc01be0988128086d254b`. [Bản lưu byte-identical](../../../../data_pipeline/data/v2/experiments/task632/review_import/f090af50c6a94ebf63f7e6591481849b071b7376df3bc01be0988128086d254b/original_review.json).

Dataset digest: `2c72b198e7e13d428c3572b7d79c13b4ba74bd679393ef2adef2f6fd8d04df3a`. Canonical review digest: `47b7aa9600549b280f4dd35b14b57613f5eeb578f0ad2f8082669426eda1bc8f`; khác raw-file SHA do định dạng JSON.

Importer tái sử dụng validator Task6.31B: strict JSON không duplicate keys/nonfinite, exact envelope và 24 IDs/digests, snapshot, sources/spans, facets/answerability, saved flag, reviewer fields, timezone/calendar, checklist, decision, rationale, correction text và limitations. Bản JSON được import giữ nguyên mọi human fields. Danh tính tự khai `Nguyễn Minh Khánh` có một record thừa space cuối; giữ nguyên raw value. Thời điểm từ `2026-11-28T06:43:52.917Z` đến `2026-11-29T13:21:08.990Z`. Không suy diễn authentication từ tên/thời điểm.

Import trong namespace Task632, không gọi writer Task631B để tránh thêm output vào seal cũ. Đây là tiếp nhận và kiểm tra review, không phải experiment preflight PASS: sai khác TODO được ghi riêng, không được miễn trừ. Trường `integrity_status` trong JSON report ghi trạng thái **tại thời điểm import**; TODO trở về historical hash sau đó, xem checkout_transition và verification cuối lượt.

[Report máy đọc](review_import_report.json) chứa exact accepted bindings, revision bindings và provenance; [validated review](../../../../data_pipeline/data/v2/experiments/task632/review_import/f090af50c6a94ebf63f7e6591481849b071b7376df3bc01be0988128086d254b/validated_review.json) giữ 24 records. Năm proposal text do importer cũ sinh được lưu riêng cùng thư mục; chúng khác với năm payload revision đầy đủ ở namespace `revisions`.

19 payload accepted không đổi câu hỏi, answer, evidence hoặc facets. Không yêu cầu review lại chúng; chưa phát hiện lỗi mới trong kiểm tra có mục tiêu này, không tuyên bố đã có independent semantic re-review. 5 revisions thay đổi answer/facets và cần review đúng digest mới. Các proposals, originals và raw review đều được bảo toàn.

Không cấp EXPERT_APPROVED, independent Gold, current-law verification hoặc training eligibility.
