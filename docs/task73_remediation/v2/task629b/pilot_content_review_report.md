# 6.29B — AI-assisted content review

SNAPSHOT_ONLY / CANDIDATE_ONLY; review 30/30 actual pairs sau khi đọc nguyên văn 11 nguồn. Source-first AI analysis không phải human/expert approval hoặc kiểm chứng luật hiện hành.

## Kết quả

```json
{
  "original_candidates": 30,
  "ai_reviewed": 30,
  "coverage_percent": 100.0,
  "decisions": {
    "ACCEPT_AS_SCOPED": 18,
    "NEEDS_CORRECTION": 12
  },
  "question_type_issues": 3,
  "answer_redundancy_issue_pairs": 9,
  "risk_issue_candidates": 15,
  "numeric_structural_only_candidates": 12,
  "risk_upgrade_proposals": 2,
  "revision_proposals": 12
}
```

## Câu hỏi, scope và đáp án

Giữ 11 ARTICLE_FULL, 4 CLAUSE_SPECIFIC, 2 POINT_SPECIFIC, 1 MULTI_CLAUSE cho mục tiêu tra cứu giới hạn. Đã đối chiếu các thành phần được hỏi, phần dẫn cha và nội dung cuối; không coi extractive accuracy tự chứng minh relevance, completeness hoặc usefulness. 12 đề xuất sửa có lý do theo từng actual ID, không sinh thêm mẫu/nguồn. Hai câu BLDS346 có thể dùng chung định nghĩa ngắn nhưng cần researcher quyết định giá trị đa dạng; không buộc diễn giải lại chỉ để khác chuỗi.

Ba type cần đổi: Giáo dục57 RIGHTS → CLAUSE_SPECIFIC (chủ thể thành lập/chức năng); BLDS564 EXCEPTIONS → CONDITIONS; NĐ145/76 RIGHTS → ARTICLE_FULL (định nghĩa). BLDS346 RIGHTS/CONDITIONS giữ enum nhưng hỏi rõ chủ thể/quyền có điều kiện, không suy thêm mọi nghĩa vụ. LAB77 giữ nghĩa vụ gửi, đủ 10 ngày từ ký, 01 bản và đúng cơ quan nhận. NĐ145/76 không suy nghĩa vụ bố trí phòng từ định nghĩa; sau sửa vẫn gần cùng intent ARTICLE_FULL, researcher có thể chỉ chọn một.

BLDS564 false exception do regex `trừ` match trong `trường hợp` (`docs/task73_remediation/v2/task629a/sft_candidate_v2.py:78–83`); không có mệnh đề ngoại lệ. Không diễn giải quyền cho phép thành ngoại lệ. EDU57 khoản2 dẫn điều lệ: chỉ nêu nơi quy định, không trả lời nội dung điều lệ chưa có. Không thêm dependency để mở rộng scope.

Đáp án sửa targeted hoặc extractive khi toàn nguồn ngắn/cần thiết. Riêng BLDS564 và NĐ81/17 có AI-proposed paraphrase với mỗi factual claim gắn exact source span. Toàn bộ revision semantic UNKNOWN_NOT_AUTOMATICALLY_ASSESSED; không sửa validator/extractive contract6.29A. Clarification có context spans cho thiết kế prompt, không gán factual legal coverage; ba câu không kết luận cá nhân hoặc yêu cầu PII không cần thiết.

## Redundancy — denominator độc lập

Raw exact: 19 chuỗi khác nhau / 30 đáp án; 11 occurrences sau lần đầu; 13 unordered exact-answer pairs / 435 possible pairs. Normalized NFC/casefold/collapse-whitespace giữ citation: 13 pairs; không gọi đó là semantic duplicates. 20/30 đáp án có body bằng toàn raw source sau bỏ đúng suffix citation. Kết quả provisional comparison: khớp; không dùng làm expected assertion.

Pair audit gồm same-source hoặc shared-answer; từng pair được phân loại và giải thích. 9 issue pairs là ưu tiên researcher xem xét, không phải số mẫu lỗi hoặc phải xóa. Cùng nguồn/cùng đáp án có thể hợp lý cho ngưỡng toàn bộ, định nghĩa ngắn hoặc intent tra cứu khác. Generic clarification cần sửa; không tự xóa candidate.

## Risk

Original {'HIGH': 27, 'LOW': 3}; 12 candidates có lý do NUMERIC chỉ do số thứ tự khoản/list, không có đại lượng số body. Số Điều header, số hiệu trong Q/citation được phân loại riêng; detector A chỉ xét body nên chúng không phải nguyên nhân kích hoạt body NUMERIC. BLDS564 false EXCEPTIONS cũng cần bỏ lý do. Point-specific LAB62 khoản2 điểm a thừa kế NUMERIC từ 02/01 bản ở khoản1 ngoài required/contextual answer spans; risk audit ghi riêng source-level và selected-evidence quantities. Đây là vấn đề scope của lý do risk, không tự hạ HIGH. LEGAL_QUANTITY thực sự chỉ ở LAB62 (02/01 bản), LAB77 (10 ngày/01 bản), ND145/74 (số lao động/tỷ lệ). Không có chữ số không đồng nghĩa không có điều kiện định tính. Không hạ risk: HIGH cũ giữ HIGH theo lý do scope/conditions/role; đề xuất nâng hai ND145/76 LOW lên HIGH do chuỗi thuộc tính/AND-OR và type. EDU106 LOW giữ LOW. Review100% bất kể risk.

## So với advisory 18 giữ / 12 sửa

Độc lập đạt cùng tổng18/12, không dùng nó làm quota. Không có mapping per-ID của advisory nên không khẳng định từng ID đồng ý/khác. Mỗi kết luận có rationale tại review JSONL/packet. Không ép ND74/ND17 có answer khác chỉ vì cùng full quote; chuyên biệt hóa câu hỏi và giữ các điều kiện cần. Chỉ sửa paraphrase trong artifact đề xuất, không biến thành sample approved.

## Lineage và ranh giới

Giữ original414 ⊆ accepted423 ⊆ effective437, 11 primary IDs và dependency IDs rỗng. Mọi proposal chỉ dẫn đến source/evidence hiện có; nguồn, span, fingerprint, historical exposure và source-component split proposal giữ nguyên; không assigned split. Semantic leakage UNVERIFIED, historical train/validation exposure không bị xóa. Nếu reviewer cần giải quyết ngoài scope hoặc tranh luận pháp lý, dùng DEFER/NEEDS_EXPERT_REVIEW. Không sửa closure/gate/registry/corpus/index/Adapter, không truy cập Drive/Colab, không train.

AI ACCEPT_AS_SCOPED chỉ là đề xuất. Cả original lẫn revision vẫn HUMAN_REVIEW_REQUIRED; không cộng thành hai approved samples. HUMAN APPROVED ITEMS0; EXPERT/INDEPENDENT BENCHMARK PENDING; GOLD DATA READY NO; TRAINING EXPORT BLOCKED. Authenticated review/release workflow D.3 vẫn áp dụng; CSV tick không tự mở gate.
