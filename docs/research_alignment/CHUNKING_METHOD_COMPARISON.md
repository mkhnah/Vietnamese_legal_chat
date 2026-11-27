# Chunking: thực trạng và phương pháp so sánh

Đường chạy thực: `export_chunks.py` và `structure_aware_chunker.split_article_to_chunks` chuyển record `source_compared` sang `verified_chunking.split_verified_record`. Vì vậy mô tả thuật toán clause/point grouping trong hàm legacy không đủ để mô tả corpus đang index.

Production giữ toàn Điều nếu ≤800 tokens gồm header; nếu dài thì tìm whitespace boundary gần 600 tokens, ưu tiên newline Khoản/Điểm khi đạt ≥55% target. Nhãn `clause_group/point_group` được suy từ clause intersections; không chứng minh chunk là một đơn vị pháp lý tự đủ nghĩa. `inject_context_header` strip whitespace hai đầu; 270 rendered bodies khác source slice ở whitespace ranh giới, nhưng 1.545 partitions nối lại nguồn đầy đủ và mọi rendered body khớp slice.strip(). Không phát hiện mất nội dung theo phép kiểm tra này; không gọi đó là byte-identical rendered text.

| Cấp / thuộc tính | Evidence/parser v2 | Retrieval chunks hiện tại |
|---|---|---|
| Văn bản, Phần, Chương, Mục | Hierarchy/source fields | Có trường metadata và heading |
| Tiểu mục | AST hierarchy/source identity | Không có trường subsection trong 1.815 chunks; không đủ định danh chỉ dùng heading |
| Điều | 1.521 ARTICLE admitted | Article identity + source_record_id |
| Khoản/Điểm | 4.282 CLAUSE / 2.787 POINT, parent IDs và spans | clause_ids/point_ids; point label có thể thiếu ở continuation; không có parent_evidence_id |
| Đoạn không đánh số | 7.400 UNNUMBERED, parent containment | Giữ text trong spans, không là đơn vị retrieval riêng |
| Phụ lục | 19 SUPPLEMENT admitted, cấu trúc nguồn | Legacy có 20 supplements; xử lý như spans, chưa chứng minh table semantics |
| Fingerprints/citations | Source hash, hierarchy, provenance | source_content_sha256/span, heading; cần mapping canonical v2 |
| Điều kiện/ngoại lệ/tham chiếu | Tags/annotations/proposals; semantic coverage partial | Text được giữ; không bảo đảm relevant dependency cùng nằm trong retrieved context |

Thống kê đọc từ artifact cũ: 1.815 chunks; levels article 1.442, clause_group 235, point_group 97, sentence_fallback 41. Token counts lưu sẵn: min65, median299, mean341,40, p95=600, max800; **chưa retokenize lần này**. Đây không phải kết quả E1–E9 trên admitted corpus.

Thiết kế ba adapter trên cùng snapshot 1.540, cùng tokenizer BGE-M3 pinned và common document/article identity header (tính cả header vào budget). Baselines không được truy cập semantic structure để chọn boundary; vẫn được giữ canonical spans và metadata để đánh giá công bằng.

| Phương pháp | Quy tắc đề xuất ban đầu | Grid development nhỏ |
|---|---|---|
| A Fixed-size | Windows 600 tokens, overlap60; dùng tokenizer offsets để map Unicode, không decode/re-encode làm mất text | Size400/600/800 × overlap0/10% |
| B Recursive | Thử paragraph→newline→sentence→whitespace→token fallback; max600, overlap tối đa60, không bỏ separators | Cùng size/overlap grid A |
| C Structure-aware | Điều ngắn giữ nguyên; Điều dài nhóm Khoản; Khoản dài nhóm Điểm cùng intro; fallback có continuation links | Cùng size grid; restoration policy cố định trước test |

600/800 là cấu hình xuất phát từ implementation hiện có, không kết luận optimum. Cho A/B/C cùng số trial development. Công bố effective token sizes và overhead; tách raw body spans khỏi header/context additions. Baseline fixed có thể cắt qua ranh giới pháp lý vì đây là biến thí nghiệm, nhưng không được mất source text khỏi toàn bộ index.

C xử lý Điều dài bằng nhiều child chunks có parent IDs, không xóa nội dung để đạt target. Intro và các đoạn điều kiện/ngoại lệ bắt buộc có canonical spans riêng; restoration lấy tối thiểu dependencies đã đánh dấu, loại trùng source spans, giữ thứ tự và provenance. Khoản nhiều điểm giữ liên kết sibling; câu dẫn và đoạn kết không số phải được xét. Tham chiếu sang Điều khác chỉ restore dependency đã resolve; unresolved phải báo UNKNOWN/clarification, không tự suy ra nghĩa từ số Điều. Điều vượt context giữ đầy đủ trong corpus; context selector chọn evidence bundle phù hợp, ghi overflow/incomplete và abstain nếu không đủ. Không cắt nửa legal unit rồi báo complete.

Đánh giá riêng chunk-only và context sau restoration. Main C dùng restoration; ablation tắt restoration và thêm restoration tương đương cho A/B để phân biệt lợi ích cấu trúc với việc thêm context. Log chunk count, min/p50/p95/max/mean tokens, overlap thực, index bytes, build time, coverage, fragmentation, condition/exception preservation theo EVALUATION_METRICS. Không có số thực nghiệm mới trong tài liệu này.
