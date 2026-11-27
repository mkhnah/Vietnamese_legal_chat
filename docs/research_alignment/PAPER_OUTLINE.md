# Paper outline — chưa có kết quả để điền

Tên Việt giữ nguyên RESEARCH_SCOPE; tên Anh là dự kiến. Không viết abstract khẳng định cải thiện hay novelty khi chưa đo.

1. Introduction: student-life legal QA tiếng Việt, scope snapshot, vấn đề evidence fragmentation và truy xuất; RQ1–RQ3.
2. Related work: các nhóm trong search plan, chỉ citations đã đọc/xác minh; engineering integration và scientific gap phân biệt.
3. Corpus and benchmark: admitted sources, hierarchy/spans/provenance, review protocol, student relevance, dependency-family split và contamination limitations.
4. Methods: fixed/recursive/structure chunking, parent restoration, BM25/PyVi, BGE-M3/Qdrant, RRF; same context budget/prompt/model.
5. Experimental design: E1–E9, controlled variables, predeclared endpoints, cluster-paired CI và ablations; optional SFT tách riêng.
6. Results: bảng retrieval rank+budget, rubric generation, performance/compute, confidence intervals, paired contrasts; để trống cho tới run thật, báo negative findings.
7. Analysis: clause/point/intro/exception/numeric/cross-reference/annex errors; source dependence; model vs retrieval errors; reviewer uncertainty.
8. Limitations and responsible scope: snapshot không current-law certification, corpus nhỏ, unresolved semantics, pretraining exposure UNKNOWN, reviewer/authentication limits.
9. Conclusion: chỉ kết luận được dữ liệu hỗ trợ. Reproducibility appendix: hashes/configs/runtime, metrics definitions, source-span mapping, reviewer process, audit artifacts và external unverified inventory.

Figures/tables dự kiến: source→evidence→chunk→retrieval→context pipeline; E1–E9 matrix; length/budget trade-offs; canonical coverage/latency curves; error taxonomy. Không đưa số SFT candidates hoặc training loss thành kết quả chính của RQ1–RQ3.
