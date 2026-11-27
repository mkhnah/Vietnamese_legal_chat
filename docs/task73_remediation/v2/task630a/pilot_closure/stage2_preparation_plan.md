# Stage II preparation — plan only

## Checkpoint trước triển khai

Chưa thực thi StageII. Người nghiên cứu cần trả submission28mẫu; kiểm stable IDs + viewed payload digests, actual identity/timezone timestamp/scope/decision/rationale/checklist. Identity typed trong HTML không tự được xác thực. Review phải là hành động thực tế, không AI điền thay. NEEDS_CORRECTION còn mở phải sửa ở namespace mới và review lại bản đó; DEFER/EXCLUDE/EXPERT không tính accepted. Chốt review scope và counts, không suy 28 phải accept. Training release/gold workflow vẫn riêng và gate BLOCKED.

## Cải tiến generator dự kiến sau checkpoint

Tạo version mới sau khi đọc actual review lessons, không sửa implementation6.29A đã pin. Objective cụ thể trước lexical cues: definition khác quyền/nghĩa vụ; CONDITIONS khác EXCEPTIONS; “trừ” trong “trường hợp” không xác lập ngoại lệ. Natural Vietnamese Q theo nhu cầu hỏi ai/khi nào/điều kiện/cơ quan; không thay từ đồng nghĩa để tăng quota. Không bắt userQ luôn chứa “snapshot”; đề xuất scope qua metadata/evidence/system instruction, chưa đổi training serialization. Targeted extraction giữ parent/conditions/limits/AND-OR/quantity/unit/deadline; paraphrase chỉ proposal có claim spans, ngoài bounded capability giữUNKNOWN/HUMAN_REVIEW_REQUIRED. Clarification không kết luận thiếu facts; practical application chỉ khi giả định/facts/dependencies đủ, nếu không defer, không ép mẫu.

## Source, quota và review

Sau khi được phép StageII mới đối soát inventory lịch sử1545/1540/201/442/902, không hardcode làm kết quả mới, không coi201eligible là approved. Không tự vào902deferred hoặc QD2699 identity pending. Hard limits50distinct new sources (kể required dependencies/aliases/derivatives) và100new candidates, không cộng28pilot. Không tái sinh pilot để tăng số. Ba domains theo source suitability/review budget, không ép bằng nhau.

Soft targets do người nghiên cứu cung cấp, chưa là kết quả/không quota bắt buộc: ARTICLE_FULL15, CLAUSE_SPECIFIC15, POINT_SPECIFIC10, MULTI_CLAUSE10, CONDITIONS15, EXCEPTIONS10, RIGHTS_AND_OBLIGATIONS15, CLARIFICATION5, PRACTICAL_APPLICATION5. Báo shortage/reasons nếu evidence không đủ; ưu tiên quality. Full human review cả batch; low-risk sampling chưa được duyệt. Risk cần tách structural digits khỏi legal quantities; không hạ risk để giảm review.

Giữ414/423/437, check direct/dependency/parent/alias/derivative/amendment/fingerprints và exact/near content trước generation. Additional protection ghi riêng, defer affected source, không sửa frozen protection. Dedup trong batch và với28pilot, original/revisions loại, legacy train/val, benchmark/regression/gold; phân biệt same-source different intent với redundant answer; lexical không semantic verdict. Source-component split proposal, không assign train/val. Giữ historical exposure, base pretraining UNKNOWN, semantic leakage UNVERIFIED.

## Validation và giới hạn

Chỉ thêm tests nhắm lỗi actual generation rules khi triển khai version mới: actor/polarity/AND-OR/condition/exception/deadline/quantity/unit/type/numeric/parent/dependency/protection/identity/quota/approval/export. Không xây lại semantic framework hoặc test cho đủ số. Bố trí independent benchmark reviewer trước đánh giá; không gọi boundedSUPPORTED rate làaccuracy hoặc UNKNOWN là sai. Không tuyên bố model improvement khi chưa train/evaluate. Không cài model/dependencies nặng, paid API, Docker, Drive/Colab. Ghi deferral thật nếu rules không tạo được câu tự nhiên.

Giới hạn hiện tại: kế hoạch sẵn để xem sau review, implementation/generation StageII chưa bắt đầu và không được thực hiện trong lần chạy này.
