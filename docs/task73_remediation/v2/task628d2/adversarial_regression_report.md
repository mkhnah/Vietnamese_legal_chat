# Adversarial regression — Task 6.28D.2

Đọc `semantic_remediation_and_closure_report.md` để hiểu capability limits. Expected observations được viết riêng trong `independent_adversarial_fixtures.jsonl`, không lấy từ builder. Cùng assistant và snapshot, chưa có blind/human/expert oracle.

| Chỉ số | Kết quả |
|---|---:|
| Fixtures tổng | 46 |
| Answer cases | 40 |
| Metadata mutations bị chặn đúng constraint | 6 |
| Unsafe false positives | 0 |
| Correct finite contradiction detections | 14 |
| Structural gaps | 18 |
| Safe UNKNOWN | 18 |
| Positive controls | 5/5 |
| Positive false negatives | 0 |
| Determinate | 22/40 = 55% |
| Abstention | 18/40 = 45% |

Sáu false positives D.1 → 5 CONTRADICTED + 1 UNSUPPORTED_SCOPE, 0 semantic complete. Full prefix + unsupported bonus vẫn answers_question=SUPPORTED nhưng overall=UNSUPPORTED. Citation đúng + military conclusion sai là CONTRADICTED. Missing object/conditions ngoài parser được UNKNOWN, không tự biến thiếu phrase thành mâu thuẫn.

Giữ đủ 18 historical IDs và answers trong fixture lineage. Added cases bao phủ actor/negation/AND/OR/direction/exception/min-max/amount-unit/clause, compound components, foreign content và metadata/alias tampering. Các test graph cycle/direction/span/parent, 109-row lineage, 2.452 hash contracts, reservation union và fresh-only writer dùng assertion riêng. Runtime suite: **69 mới + 364 cũ PASS**. Test count lấy từ log thực tế.

Test oracle vẫn là AI proposals. Các finite anchored transformations là phạm vi được công bố, chưa chứng minh free-text legal reasoning. UNKNOWN rate cao phải được giữ trong báo cáo; không dùng unsafe=0 như chứng nhận semantic coverage tổng quát.
