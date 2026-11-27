# Hybrid retrieval audit

`backend/src/search.py` là implementation dùng chung. Artifact BM25 khớp checksum envelope, source SHA và toàn bộ 1.815 document rows. Index gzip 1.899.119 bytes; đây là disk size BM25 cũ, không phải size Qdrant hoặc variant experimental.

Dense: `backend/import_data.py` pin BAAI/bge-m3 revision `5617a9f61b028005a4858fdac845db406aefb181`, 1.024 chiều, normalized vectors, float32/CLS; collection `legal_scoped_collection`. `DenseSearchEngine` kiểm schema COSINE, chỉ encode query, local-files-only, chặn pooling fallback và query quá giới hạn. Exact Qdrant search, domain keyword filter trước topK; validate point ID từ chunk ID. Chưa có startup full-collection admission/hash check trong mỗi dense-only call: kiểm schema không đủ chứng minh mọi point là admitted snapshot. Hybrid đối chiếu retrieved payload với canonical BM25 documents, nhưng canonical đó hiện là corpus legacy 1.545.

Sparse: BM25Okapi k1=1,5, b=0,75, epsilon=0,25; NFC/casefold, normalize dấu gạch và mã văn bản; PyVi compound + constituent tokens, không xóa stopwords; features Điều/Khoản/Điểm và linked khoản@điều. Exact domain scope trước scoring với global IDF. Pure citation query có ràng buộc metadata riêng. Đây là BM25 có preprocessing pháp lý: phải dùng cùng tokenizer/features cho E1/E4/E7 và khai báo rõ, không gọi là raw BM25.

RRF: `score(d)=Σ_b 1/(60+rank_b(d))`, rank one-based; merge chỉ bằng stable chunk_id. Duplicate trong nhánh chỉ đóng góp lần đầu, vị trí rank tiếp theo không bị renumber. Conflicting metadata/unknown ID gây lỗi. Ties sort `(-score, chunk_id)`. Nhánh trả empty hợp lệ vẫn fuse nhánh còn lại; exception là failure, không giả thành empty hoặc silent degradation. Domain được kiểm ở cả nhánh và fusion. Dense tie-break sau server topK chưa giải quyết tie nằm đúng cutoff: cần ghi candidate IDs thực tế hoặc tie overfetch/complete score policy khi tái lập strict.

Default branch top20, fusion cap15; caller topK>15 vẫn tối đa15. Chưa dùng Recall@20 trên API này rồi coi đủ20. Main protocol dùng K=1/3/5/10/15; budget mode cần adapter candidate depth riêng, ghi đúng effective config và chi phí hai nhánh. Collection cố định cũng cần parameter hóa cho ba index experimental sau duyệt, không đổi production default trước khi review.

Runtime lịch sử 10/11: 226 tests passed,2 skipped (cờ integration khác); gồm hybrid live1; 1.815 source metadata matched points,299 fused rows,90 RRF scores đối chiếu. Source/index hash vẫn khớp hôm nay. Chưa kiểm live server/model cache hôm nay; Python hiện tại thiếu dependencies, không tải/cài mới.

Reranker là optional sau E1–E9. Báo cáo 11/11 ghi performance unmet và default `warn`; sliding/legal-aware windows có coverage verification nhưng chưa có relevance Gold. Không tự đổi model large/base hoặc policy rồi gán kết quả cho RRF. Nếu thêm: pin model revision, window/aggregation/topN và đo thêm latency; không dùng rerank ở riêng E9 trong ma trận chính.
