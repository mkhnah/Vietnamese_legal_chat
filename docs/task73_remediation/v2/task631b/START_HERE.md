# Task 6.31B — Runtime recovery và development experimental readiness

**TASK 6.31B TECHNICAL IMPLEMENTATION: PARTIAL.** Runtime đã khôi phục và E1–E9 diagnostic chạy thật thành công. Các consumer/tests lịch sử gọi strict legacy guard vẫn chặn16 alignment paths; giữ nguyên chúng theo giới hạn bảo vệ historical code. Development evaluation tiếp tục chờ human review/freeze.

| Hạng mục | Actual status |
|---|---|
| Dependency recovery | PASS; isolated venv, pip check PASS; version-range deviations ghi rõ |
| Real tokenizer validation | PASS; cùng tokenizer BGE của pipeline, max600 gồm special tokens |
| Guard compatibility | Extended PASS; strict legacy FAIL exit1; callers cũ giữ nguyên |
| Historical byte integrity | PASS:1451 pre-task files, gồm1185 trước Task6.31; baseline673/673 |
| Experimental indexes | PASS:3 BM25 +3 dense; active dense seal v2 qua reopen |
| BM25 live runtime | PASS |
| Dense live runtime | PASS trên MPS từ cache local |
| Hybrid live runtime | PASS; actual RRF/filter/mapping tests |
| E1–E9 diagnostics | 216/216 OK; resume216; actual replay216 digest khớp |
| Development review | HUMAN_REVIEW_PENDING; chưa có actual review JSON |
| Development evaluation readiness | BLOCKED review/freeze |
| Independent benchmark readiness | BLOCKED; chưa có independent reviewed/frozen Gold |
| Training export | BLOCKED; CLI dừng ở strict baseline preflight |

Kiểm thử cuối: **95 Python tests PASS,0 SKIP** (60 Task6.31 +35 Task6.31B; hai import tests từng skip đã chạy, và hai tests mới kiểm indexes/retrieval thật);16 Node tests PASS;225 legacy retrieval tests PASS,3 integration legacy SKIP;8 finalization tests PASS. Core legacy suite thực chạy90 methods:88 PASS,1 FAIL,1 method ERROR, thêm2 setUpClass ERROR (tổng errors3); hai classes bị chặn không thực thi các methods còn lại. Không cộng các lần chạy đầu/lặp hoặc historical counts vào số cuối.

Lỗi phát hiện và đã sửa: raw vector fingerprint ngay sau upsert không đại diện persisted Qdrant1.11.3; giữ manifests/lượt diagnostic v1 thất bại và thêm roundtrip seal v2. Toàn bộ5570 persisted vectors khớp exact float32 bytes với embedding cache, không dùng tolerance. [Investigation](qdrant_roundtrip_investigation.json), [reopen verification](roundtrip_fix_validation.json), [regression results](regression_results.json).

Three variants: fixed1840, recursive1863, structure1867 chunks; coverage100% ở cùng1540 source IDs/hashes,16009 evidence units; [rebuild byte-identical](chunk_reproduction.json). Overlap thực59–61 tokens quanh target60 offsets, [measurement](overlap_validation.json); không tuyên bố mọi overlap đúng60 tokens. BM25 PyVi resources khớp legacy: [verification](pyvi_reuse_validation.json). 70 accepted payloads, pilot19 NEEDS_EXPERT_REVIEW ngoài accepted và holdout414⊂423⊂437 giữ nguyên;3 external groups vẫn EXTERNAL_UNVERIFIED.

MPS build:1388,95s (~23,15 phút),2410 unique encodings +3160 cache hits; CPU RSS peak923287552bytes (~880,5MiB), không phải toàn bộ GPU/unified memory. Máy Apple M2/8GB;29 snapshots đoạn cuối build có minimum system free14%. GPU full-build peak không đo được; chỉ có model-smoke allocated/driver snapshots. Không ghi nhận OOM; lượt CPU dừng có chủ ý sau154 embeddings được giữ riêng. Chi tiết diagnostics wall-clock/RSS và index sizes nằm trong [resource report](resource_consumption.json) và [canonical runtime audit](canonical_runtime_audit.json). Đây là diagnostics, không phải latency study counterbalanced hay scientific results.

WARN tokenization >8192 xuất hiện khi đếm nguyên source/bundle context dự kiến vượt budget; các đoạn này không được đưa nguyên vào embedding model. Mọi actual embedding chunk≤600, query kiểm model limit, selected context≤budget và overflow được ghi rõ. Metrics cần reviewed Gold vẫn UNKNOWN/null trên24 candidates; không có số benchmark được công bố. Model weights SHA sau chạy khớp cache ban đầu; không tải weights, sửa global Python, corpus, review cũ, TODO/roadmap hoặc commit/push.


Tên đề tài giữ nguyên: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Các deliverables versioned:

- [Runtime recovery](RUNTIME_RECOVERY.md), [dependency environment](dependency_environment.json), [cached dependency reuse](environment_reuse.json), [requirements lock](requirements.lock), [model smoke](model_smoke.json).
- [Real tokenizer validation](real_tokenizer_validation.json); [source contract và ba chunk variants](../../../../data_pipeline/data/v2/experiments/task631b/chunks/).
- [Index build](index_build_report.json); [isolated index manifests](../../../../data_pipeline/data/v2/experiments/task631b/indexes/).
- [Guard compatibility](GUARD_COMPATIBILITY.md), [guard verification](guard_verification.json), [exact extension manifest](extension_manifest.json).
- [Review importer](REVIEW_IMPORT.md); [workspace gốc24 câu hỏi](../task631/development_review.html).
- [Verification](verification.json), [logs](logs/), [experiment configuration](../../../../data_pipeline/data/v2/experiments/task631b/experiment_config.json), [E1–E9 per-query traces](../../../../data_pipeline/data/v2/experiments/task631b/runs/diagnostic_v2/).

Code mới tại [`data_pipeline/experimental/task631b/`](../../../../data_pipeline/experimental/task631b/), tái sử dụng source contract, chunkers, context assembly, metric fixtures và RRF Task6.31, cùng BM25 engine lịch sử. Giữ nguyên toàn bộ artifacts Task6.31, candidate dataset và review workspace. Sửa lỗi runtime trong namespace mới: tránh import production settings khi load model; local cached SentenceTransformer/Qdrant; identity/cache có backend; dense schema/vector/payload validation; errors thiếu branch rõ ràng; resume kiểm trace integrity.

## Chạy lại

Từ repository root, dùng venv cô lập đã tạo. MPS cần terminal có quyền GPU; trong sandbox có thể chỉ thấy CPU.

```sh
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
.venv/task631b/bin/python -m pip check
.venv/task631b/bin/python -B -m data_pipeline.experimental.task631b.build_indexes --device mps
.venv/task631b/bin/python -B -m data_pipeline.experimental.task631b.runner --device mps --run-name diagnostic_v2
.venv/task631b/bin/python -B -m data_pipeline.experimental.task631b.runner --device mps --run-name diagnostic_v2 --reproduce
.venv/task631b/bin/python -B -m data_pipeline.experimental.task631b.verify
TASK631B_LIVE=1 TASK631B_DEVICE=mps .venv/task631b/bin/python -B -m unittest tests.test_task631b tests.test_task631_harness
node --test tests/test_task631_review.cjs
```

Build rerun kiểm/reuse indexes và in resource report mới ra stdout, không ghi đè report build đầu. Run resume không sửa traces; `--reproduce` truy hồi/assemble lại để so deterministic digest, latency đo mới chỉ ra stdout. Dùng run name mới nếu code/config/dependency identity thay đổi. Không redirect stdout vào frozen reports. Chunk artifacts đã tồn tại là immutable; muốn thay cấu hình cần namespace/version mới.

Extended guard yêu cầu expected digest canonical của extension manifest do caller pin. Có thể đọc `extension_manifest.sha256` để kiểm consistency tại checkout hiện tại; lưu digest độc lập nếu cần kiểm manifest tampering sau này. Sidecar không phải authenticated trust root. Lệnh:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task631b.guard --expected-sha256 "$(cat docs/task73_remediation/v2/task631b/extension_manifest.sha256)"
```

Mỗi index chỉ chứa1.540 admitted sources;5 nguồn QĐ2699/7 legacy chunks bị loại khỏi projection mới, giữ trong lịch sử. Dense dùng BGE-M3 pinned revision/CLS/float32/COSINE, batch2, Qdrant local. BM25 giữ PyVi preprocessing và parameters cũ; RRF k60 one-based, stable chunk IDs. Ba variants cùng source hashes, tokenizer, query set, branch depth100, Top-K1/3/5/10/15, budgets1024/2048/4096, restoration policy. Hybrid dùng hai nhánh nên chi phí/pool khác single branch phải được tính khi nghiên cứu chính thức.

Context budgets bao gồm synthetic headers và special tokens theo BGE tokenizer, không chứng nhận generation-token budget. Không cắt legal text âm thầm; bundle overflow ghi rõ và skip. Cross-reference/semantic completeness UNKNOWN. Metric definitions/denominators giữ nguyên Task6.31: canonical interval union; precision actual-returned và padded riêng; nDCG secondary variant-specific. Unreviewed required evidence giữ UNKNOWN/null, không biến thành benchmark scores. Candidate lexical screen và direct-source isolation được giữ; document-family overlap vẫn có, independence chưa established.

Chưa có review JSON thật. Thực hiện human review24 questions và import theo [hướng dẫn](REVIEW_IMPORT.md). Không nâng thành Gold/SFT hay mở training gate. Benchmark độc lập và official scientific evaluation vẫn cần review/freeze riêng.
