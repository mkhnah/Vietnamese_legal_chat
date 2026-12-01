# Adjudication notes — retain submitted ratings

Import không bị chặn bởi các khác biệt này: schema và payload bindings đều hợp lệ. Đây là intra-review consistency flags, không phải bằng chứng identity/process không hợp lệ. Không sửa raw JSON hoặc tự quyết reviewer nào đúng. Không gộp các contexts khác nhau chỉ vì answer giống.

Chỉ liệt kê nhóm có **same question + raw answer + exact model messages + evidence references**. Các provenance/chunk metadata không dùng làm câu hỏi hoặc bằng chứng model có thể vẫn khác. Trước khi dùng arm-level ordinal comparison để claim hiệu quả, reviewer cần giữ hoặc revise/adjudicate các cells bên dưới vào **một receipt mới** có parent review SHA và rationale; không ghi đè export này.

## Group1

| Record | Request | Blind context |
| --- | --- | --- |
| 1 | G1-DEV631-1851f6becf7c3cb2eac35247 | C-7361afdbfbcd5cfdd615 |
| 2 | G3-DEV631-1851f6becf7c3cb2eac35247 | C-343d8c3e2a1e2a73c155 |

| Rubric | Record1 | Record2 |
| --- | --- | --- |
| contradictions | 1 | 2 |
| numerical_accuracy | NA | 2 |

## Group2

| Record | Request | Blind context |
| --- | --- | --- |
| 1 | G2-DEV631-5bddadc6e34d39872ac8e583 | C-9b57b66976f94d2ce86f |
| 2 | G4-DEV631-5bddadc6e34d39872ac8e583 | C-d30311ca69cf4554130b |

| Rubric | Record1 | Record2 |
| --- | --- | --- |
| contradictions | 0 | 1 |
| evidence_faithfulness | 0 | 1 |
| legal_correctness | 0 | 1 |
| overall_quality | 0 | 1 |
| temporal_accuracy | NA | 2 |
| unsupported_claims | 0 | 1 |

Cả hai groups đều giữ NEEDS_CORRECTION ở mọi record. Không có automatic rejection của submitted reviews, không đòi review lại references và không tự tạo adjudication/human approval. Trước adjudication, báo cáo chỉ mô tả raw submitted distributions với limitation này.
