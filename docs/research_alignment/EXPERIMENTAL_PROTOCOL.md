# Protocol E1–E9 (proposed; chưa thực thi)

| Experiment | Chunking | Retrieval |
|---|---|---|
| E1 | Fixed-size | BM25 |
| E2 | Fixed-size | Dense |
| E3 | Fixed-size | Hybrid |
| E4 | Recursive | BM25 |
| E5 | Recursive | Dense |
| E6 | Recursive | Hybrid |
| E7 | Structure-aware | BM25 |
| E8 | Structure-aware | Dense |
| E9 | Structure-aware | Hybrid |

E9 là phương pháp đề xuất, chưa phải winner. Corpus chung là approved projection1.540; giữ nguyên snapshot text và fingerprints. Tạo namespace index mới riêng cho mỗi chunker chỉ sau khi được phép; không rebuild production index. Tất cả variants có cùng source universe, tokenizer, metadata filters, source identity và common heading convention. Evidence retrieval gold ở canonical source spans.

Khóa manifest gồm code commit + dirty/untracked file hashes, corpus/evidence/benchmark hashes, model/tokenizer revisions, BM25/PyVi resources, parameters/chunk overlaps, Qdrant version/metric/search mode, prompt hash, generation model revision, tokenizer/chat template, decoding, hardware/OS/device/dtype, seed và timestamps. Không đưa secrets vào manifest. Base instruct generation model cụ thể phải được lựa chọn theo tài nguyên/khả dụng trên development rồi pin trước test; hiện chưa lựa chọn, nên RQ3 chưa ready.

Main controls: BGE-M3 hiện có, RRF k60, BM25 defaults hiện có; branch depth20 và final15 cho rank mode. Tune chunk size/overlap bằng grid công bằng trong CHUNKING_METHOD_COMPARISON trên dev; nếu tune retrieval depth/parameters thì cùng budget trial và không đụng test. Domain filter dùng cùng điều kiện (main: không oracle domain; filtered dùng ground-truth domain chỉ như diagnostic được gắn nhãn).

Hai chế độ bắt buộc: (1) topK=1,3,5,10,15; (2) token budgets1.024/2.048/4.096, primary2.048. Budget tính bằng **generation tokenizer** cho toàn context thực đưa vào prompt, gồm headers, restored parents, dependencies và citations; giữ prompt/query/output reserves bằng nhau. Thu thêm candidate pool tối đa100 mỗi nhánh với experimental adapter, log depth và saturation; depth100 là đề xuất dev, khóa trước test. Không dùng cap15 production làm pool100 giả.

Context packing chung: rank order; source-span dedup; thêm bundle nguyên vẹn nếu còn chỗ, nếu không thì ghi skipped_over_budget và thử bundle tiếp theo; không cắt mất condition/exception để nhét. Log retrieved list trước packing, selected spans sau packing, restoration additions và omitted dependencies. Quá budget với evidence bắt buộc không được báo complete. So sánh latency/compute cả fusion hai nhánh; thêm matched-total-candidate-budget sensitivity để tránh lợi thế do số lượng candidates.

Generation: cùng instruct model, prompt snapshot-only với evidence IDs, temperature0, top_p1, max_new_tokens512 xuất phát; khóa effective defaults/seed nếu engine hỗ trợ, no sampling main. Không dùng adapter chưa xác minh. Mọi E giữ cùng context budget; không cho E9 prompt đặc biệt. Nếu output chạm max tokens, log truncation và chấm như output thật; không tự bỏ câu khó.

Ablations sau main: tắt parent restoration; bỏ dependency restoration (không tuyên bố câu trả lời đủ nghĩa); bỏ legal header; C không structure boundaries; Hybrid không rerank vs rerank đã pin; optional Base+RAG vs Adapter+same RAG khi gate hợp lệ. Thay một yếu tố mỗi lần, có safety/error log. Không bắt buộc train để hoàn thành main study.

Statistical plan: macro per-question paired delta trên cùng sealed questions. Primary retrieval comparisons4 của RQ1/RQ2; primary generation comparisons4 của RQ3, Holm correction trong mỗi family kiểm định. Source-family cluster là connected component của nguồn/dependency/version links; resample clusters với replacement 10.000 lần, giữ tất cả câu và tất cả systems trong cluster, tính paired delta/95% percentile CI. Large components và ít clusters làm CI yếu: báo số cluster/effective sample sizes, sensitivity document-level và mô tả nếu quá ít, không claim significance. Cluster sign-flip/permutation hai phía chỉ dùng khi assumptions exchangeability phù hợp; không suy p từ CI một cách máy móc. Seed thống kê20261127, effect sizes và full per-query outputs công bố. Test không chọn threshold/hyperparameters/metric; corrections sau seal phải có lý do, version và chạy lại mọi E, không chọn loại câu vì điểm.

Performance: fixed hardware; record cold start riêng, warm-up cố định5 query dev; timed test retrieval3 repetitions theo randomized/counterbalanced E order, p50/p95 và mean, cùng cache policy. Main deterministic quality1 run; generation stochastic sensitivity nếu có3 seeds định trước. Errors giữ trong run ledger, completion rate/error counts riêng, không xem technical errors là legal UNKNOWN. Không đủ output: study incomplete; báo cả successful-only và failure-sensitive denominators, không lén drop pair.

Threats: snapshot không current law; benchmark author/source dependence; small test; overlap/training/pretraining exposure UNKNOWN; unequal chunk granularity; restoration budget; lexical citation heuristics; reviewer disagreement; model/runtime drift; cache/hardware confounds. Cần báo nguồn/table/annex khó, out-of-corpus dependencies và không suy rộng toàn luật Việt Nam.

Tái lập audit hiện tại: từ repo root chạy `python3 -B docs/research_alignment/verify_read_only.py`; JSON stdout. Core unittest commands/logs trong verification.json; tests v1 strict guard phải đọc caveat namespace mới trong audit. Audit không cài package hoặc tạo index. Experiment runner và locked run manifests là deliverable tiếp theo, chưa tồn tại ở đây.
