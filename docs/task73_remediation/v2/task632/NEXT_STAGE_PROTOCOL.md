# Chuẩn bị C–F — chưa có scored results

Đây là kế hoạch trước khi thấy kết quả, không phải configuration selection dựa trên số liệu. Không có freeze manifest, metrics CSV, scored traces hoặc development evaluation report giả.

Freeze pipeline `data_pipeline.experimental.task632.freeze` đã chuẩn bị và có regression tests. Nó strict-validate actual revision JSON cho đúng 5 payloads, không nhận draft-only, original review hoặc tự cấp authenticated/Gold flags; revalidate sources/facets/parent bindings; gọi integrity guard; lưu raw revision review byte-identical và review history; chọn đúng accepted inventory, quarantine phần còn lại. Không thay payload gốc chỉ để sửa status. Manifest lưu accepted status/provenance riêng, distributions, families, bindings, eligibility và limitations.

Sau review và guard hợp lệ:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task632.freeze /absolute/path/task632_revision_review.json --expected-sha256 RESEARCHER_PINNED_DIGEST
```

Hiện không chạy lệnh freeze vì chưa có actual revision review. Sai khác TODO ban đầu đã được giải quyết từ bên ngoài các thao tác của assistant, không nới guard; authentication vẫn không được suy diễn từ sidecar. Kết quả về sau nằm trong content-addressed `task632/freeze/<dataset_version>/`, rồi đăng ký exact outputs trong seal version tiếp theo. Không overwrite manifest cũ. C–F runner/analysis sẽ tiếp tục sau checkpoint, chưa tạo scientific results.

Giữ 1540 sources, 16009 units, 1840/1863/1867 chunks, pinned BGE-M3/CLS/float32/Cosine, PyVi preprocessing, domain/filter policy, RRF k60 và branch depth100. Hybrid có tối đa200 candidates trước fusion, khác single branch100: báo pool/cost riêng, không coi pool advantage là ưu thế khoa học. Không rebuild embeddings. [Component audit](index_reuse_verification.json) đã kiểm SHA6 indexes, persisted5570 vectors exact float32 cache, manifests/dependencies và216 old traces mà không tải model hoặc ghi index.

Queries hiện không đổi nên trace reuse **có thể** dùng sau khi query hash/text, corpus, branch configuration, chunk/index seal, model identity và full per-query trace integrity được đối chiếu. Traces gốc giữ original payload digests và null metrics; annotation-version mới phải có derived scoring identity, không gán digest revision vào old traces. Nếu query/config thay đổi, chạy retrieval mới. Không coi current null diagnostics là scored results.

Primary metric đề xuất trước kết quả: complete required-evidence coverage ở BGE budget2048 trên ANSWERABLE có annotation đủ và checklist nguồn/điều kiện/evidence/facets/answerability OK. Tie-break theo canonical coverage rồi token efficiency; nếu vẫn hòa dùng chi phí thấp hơn. Đây là tiêu chí đề xuất, cần xác nhận denominator sau human review; không tối ưu trên independent test.

Secondary: rank Recall/Precision(actual-returned và padded)/MRR ở K1/3/5/10/15; canonical coverage; complete evidence; facet coverage là proxy union spans, không chứng nhận legal semantics; nDCG chỉ secondary variant-specific theo đúng universe/chunk grades. Context budgets1024/2048/4096 gồm headers/specials theo BGE, chưa phải generation budget. Tách raw retrieved evidence với restored context; đo restoration ablation riêng. Denominator thiếu hoặc chỉ rationale abstention/clarification giữ UNKNOWN/NOT_APPLICABLE, không zero-fill.

Latency ghi cold/warm, query/cache/model loading, thứ tự thực thi, retrieval và assembly tách biệt. Chưa repeated/counterbalanced study thì chỉ exploratory. Ghi redundancy/overflow, không cắt legal text âm thầm; so cùng budget và inventory.

Error analysis sau scored run mới phân loại wrong article/clause, missing parent/condition/exception, fragmentation, numerical/temporal mismatch, cross-reference, irrelevant retrieval, redundant context và overflow. Không tự gán semantic error category chỉ từ một metric thấp.

So sánh paired theo câu hỏi eligible chung cho E7–E1/E4, E8–E2/E5, E9–E3/E6 và hybrid–single trong từng chunker; báo eligible counts, failures và source-family clusters. Dataset này chỉ có 4 document families, quá ít để tuyên bố ý nghĩa thống kê từ cluster bootstrap; ưu tiên paired descriptive differences. Không chọn ngưỡng statistical sau khi nhìn scores.

Independent benchmark đề xuất: xác định sampling/quota theo đời sống sinh viên và answerability trước khi gán nhãn; nhóm document family và dependency/near-alias closure, rà exposure với SFT/development; review thật và freeze riêng, không dùng để tuning. Chưa chứng nhận semantic independence chỉ vì source IDs khác nhau.

Generation giai đoạn sau: chọn base model và tokenizer trước, pin revision/prompt/decoding; ngân sách context phải đếm lại bằng generation tokenizer. Answer rubric blind gồm correct actor, conditions/exceptions, temporal/numeric logic, citation entailment, support completeness, clarification/abstention và unsupported claims. Ablations chunking/retrieval/restoration/generation phải tách; không mở training hoặc independent test trong checkpoint này.

Threats: small development set, four family clusters, researcher self-declared provenance, snapshot/current-law gap, incomplete semantic dependency closure, reference selection bias, variant-specific nDCG, hybrid computational advantage và hardware/cache/order effects. Chưa có final retrieval configuration, final context budget hoặc scientific novelty claim.
