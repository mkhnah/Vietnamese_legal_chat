# Kiểm kê implementation và bằng chứng

Trạng thái áp dụng cho đúng phạm vi ghi trong bảng. IMPLEMENTED_AND_VERIFIED có thể là xác minh local lần này hoặc runtime lịch sử được nêu rõ; không có nghĩa mọi điều kiện triển khai hiện tại đều đạt. Không lấy README/TODO làm chứng cứ hoàn tất. “NOT_IMPLEMENTED” nghĩa không tìm thấy implementation trong cây source đã kiểm tra, không chứng minh mọi external deployment đều không tồn tại.

| Thành phần | Phân loại | Bằng chứng / giới hạn | Ưu tiên |
|---|---|---|---|
| Metadata, parser, projection admitted | IMPLEMENTED_AND_VERIFIED | `data_pipeline/utils/clean_and_parse_laws.py`, `project_corpus_v2.py`, schemas; 1.540 hashes khớp; core tests lần này | Giữ, tái sử dụng |
| Evidence hierarchy v2 | IMPLEMENTED_AND_VERIFIED | `extract_legal_evidence_v2.py`, `evaluate_legal_coverage_v2.py`; 16.009 units, spans/hashes/parent containment khớp | P0: nối vào retrieval |
| Semantic evidence completeness | PARTIALLY_IMPLEMENTED | D.2 bounded assessor, UNKNOWN cho free-form; hash/quotation không chứng minh đủ nghĩa | P0: reviewer rubric |
| Retrieval chunker hiện hành | PARTIALLY_IMPLEMENTED | `export_chunks.py:215`, `verified_chunking.py`; contiguous spans, heading injection, thiếu parent/dependency restoration | P0 |
| Fixed token baseline độc lập | NOT_IMPLEMENTED | Không thấy adapter/config/manifest thí nghiệm riêng; whitespace fallback hiện có không phải baseline độc lập | P0 |
| Recursive baseline độc lập | NOT_IMPLEMENTED | Sentence fallback helper không phải recursive baseline so sánh trên cùng snapshot | P0 |
| Dense BGE-M3 + Qdrant | IMPLEMENTED_AND_VERIFIED | `backend/import_data.py`, `src/vectorize.py`, `src/search.py`; runtime 10/11, hash local khớp; runtime hiện tại chưa chạy lại | P0: reverify namespace riêng |
| BM25 + PyVi | IMPLEMENTED_AND_VERIFIED | `src/search.py`; checksum, document mapping, source fingerprint của index khớp lần này; runtime 08/11 | Giữ |
| Hybrid RRF | IMPLEMENTED_AND_VERIFIED | Code formula/ID/filter/error/tie và tests; runtime 10/11 (90 scores, 299 metadata rows); chưa chạy dependency suite lần này | Giữ, adapter cho E1–E9 |
| Reranker | OPTIONAL | `rerank.py`, `rerank_windows.py`; functional/window coverage verified lịch sử; target 100 ms chưa đạt, default warn còn truncation | Ablation sau |
| Retrieval runtime trong Python hiện có | BLOCKED | Thiếu pytest, PyVi, rank_bm25, transformers, qdrant_client, torch; không cài mới | Khôi phục môi trường sau duyệt |
| RAG answer pipeline hoàn chỉnh | NOT_IMPLEMENTED | Không thấy agent/brain/query_rewriter/legal_tools/chat app; retrieval/rerank CLI có thật nhưng chưa là QA đầu cuối | Sau retrieval harness |
| Backend REST chat và frontend | NOT_IMPLEMENTED | `frontend` chỉ init/requirements; backend không có app.py; TODO 8.1–8.5 chưa đủ code | Sau khoa học cốt lõi |
| Embedding/LLM service riêng | NOT_IMPLEMENTED | `embed_serving/scripts`, `llm_finetuning_serving/serving` là scaffolds; library embedding có trong import/search | Sau chọn generation model |
| PostgreSQL/Redis/Qdrant infra config | IMPLEMENTED_NOT_VERIFIED | Compose/init/config có; không kiểm tra dịch vụ sống lần này | Không chặn offline audit |
| Independent student benchmark phát hành | BLOCKED | Legacy 150 có schema/generator/audit nhưng leakage; v2 là candidates chưa approved Gold | P0 |
| Evaluation framework | PARTIALLY_IMPLEMENTED | Coverage/annotation validators, semantic fixtures và reranker benchmark có; thiếu runner 3×3, canonical retrieval metrics, paired statistics và generation scoring | P0 |
| Dataset v1/training configs | IMPLEMENTED_AND_VERIFIED | Baseline hashes bảo toàn; `training_config.py`, `train_llama.py`, manifests/preflight có; không xác nhận chất lượng pháp lý hoặc external training run | Giữ |
| Generator V3 và 70 accepted | IMPLEMENTED_AND_VERIFIED | Source-objective executor 6.30A; accepted analyzer tái lập, 165 evidence bindings, 60 fingerprints | Giữ, ngừng mở rộng |
| Adapter v1 thực tế | BLOCKED | Chỉ local references/manifests; bytes external chưa xác minh | Không chặn RQ1–RQ3 |
| SFT expansion / Adapter v2 | DEFERRED | Không cần cho E1–E9 | RQ4 optional |

Bằng chứng mới: 176 core unittest cases và 8 finalization cases PASS; đây là **184 tests**, không phải “673 tests”. 673 là số file baseline. Accepted analyzer tái lập byte-identical. Manifest audit kiểm tra 1.161 đường dẫn được bind trong các trường hash được hỗ trợ, không mismatch; đây không phải kiểm chứng chữ ký hoặc toàn bộ ngữ nghĩa của manifests.

Bằng chứng runtime lịch sử: `docs/bm25_search_verification.json`, `docs/hybrid_search_rrf_verification.json`, `docs/legal_reranker_verification.json`, `docs/legal_reranker_truncation_fix_verification.json`. Không nâng lịch sử thành live verification ngày 27/11. Không gọi Qdrant hoặc tải model lần này.

Dòng lịch sử 6.25→6.30B: freeze baseline → metadata overlay → projection → evidence/coverage → annotation/benchmark/leakage/semantic remediation D.1–D.3 → generator v2/pilot review → V3 và batch1 → finalization. Các báo cáo và source tương ứng đã được đối chiếu; các completion flags cũ chỉ có nghĩa trong scope riêng.

**Vướng mắc guard:** baseline verifier cố định xem mọi file mới dưới `docs/` ngoài allowlist v2 là `unmanifested_protected_path`. Namespace `docs/research_alignment/` do người dùng yêu cầu vì vậy làm strict guard báo VIOLATIONS sau khi tạo tài liệu, dù 673 bytes-bound files đều nguyên vẹn. Không sửa guard/manifest để che cảnh báo. Cần bổ sung ngoại lệ namespace đúng phạm vi trong implementation đã duyệt tiếp theo; không nới training gate. Kết quả baseline trước khi tạo tài liệu và kiểm tra hash sau được tách trong verification.json.
