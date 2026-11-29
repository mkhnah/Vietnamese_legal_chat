# Task 6.32 — Development benchmark finalization

**TASK 6.32: PARTIAL — Stage A/B hoàn thành; dừng đúng checkpoint human review.**

Tên đề tài: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Mở **[workspace review 5 revisions](revision_review.html)**, review đúng payload/evidence/facets mới rồi export `task632_revision_review.json` và gửi lại. Không cần review lại 19 originals accepted vì các payload đó giữ nguyên. JSON gốc đã import byte-identical, không chỉnh reviewer/provenance.

| Acceptance item | Actual status |
|---|---|
| ORIGINAL REVIEW IMPORT | PASS — 24 saved; 19 ACCEPT_AS_DEVELOPMENT, 5 NEEDS_CORRECTION |
| REVISION PROPOSALS | PASS — 5 stable IDs, parent/new digests, diff, rationale, sources/facets; PENDING_HUMAN_REVIEW |
| AI-assisted review | Source audit hoàn thành; cùng assistant, không có blinded independent second-model/human approval |
| REVISION HUMAN REVIEW | PENDING — chưa nhận JSON review của 5 payload mới |
| DEVELOPMENT FREEZE | NOT_RUN — pipeline đã chuẩn bị và test; chưa tạo freeze manifest |
| ACCEPTED DEVELOPMENT COUNT | 19 original decisions; 0 accepted revisions; chưa có frozen evaluation inventory |
| GUARD COMPATIBILITY | Extended consistency PASS ở checkout cuối; strict legacy FAIL exit1 cho16 alignment paths; authentication NOT_COMPLETED |
| HISTORICAL INTEGRITY | PASS đối với prior seal ở checkout cuối; TODO drift đầu task và external restoration được ghi riêng |
| INDEX REUSE/VERIFICATION | PASS component audit: 6 indexes,5570 vectors exact cache match,216 traces preserved; không rebuild |
| E1–E9 DEVELOPMENT EVALUATION | NOT_RUN — chờ actual revision review/freeze/integrity preflight |
| METRIC ELIGIBILITY | Chưa release; 18/19 original accepts ANSWERABLE đủ positive checklist theo rule đã chuẩn bị; UNANSWERABLE tách riêng |
| EXPLORATORY STATISTICAL ANALYSIS | NOT_RUN — không có scored results; 4 source-family clusters, không ép statistical inference |
| CONFIGURATION SELECTION | NOT_DONE — chỉ chuẩn bị tiêu chí trước kết quả |
| INDEPENDENT TEST READINESS | BLOCKED — chưa có independent reviewed/frozen Gold |
| TRAINING EXPORT | BLOCKED |
| SCIENTIFIC NOVELTY | NOT_ESTABLISHED |

Q22 được thêm canonical evidence khoản3 Điều24 BLLĐ để hỗ trợ câu hỏi về loại/thời hạn hợp đồng, bên cạnh Điều25. Nguồn đã admitted và đã xuất hiện trong câu6 development gốc; không thay corpus. Các câu hỏi/answerability không đổi; chỉ thay reference answer/facets/evidence mapping theo [revision guide](REVISION_REVIEW.md). Không chuyển review của payload gốc sang revision.

Kiểm thử thực tế ở lượt này: **117 Python PASS,2 SKIP** trên119 methods Task632/631/631B, trong đó24 tests mới Task632 PASS. Hai live retrieval tests cũ không bật opt-in; không báo chúng đã chạy. **20 Node workspace mới +16 Node workspace gốc PASS**; gồm DOM event workflow, autosave/save/navigation/import/export và multisource hashes. Core legacy thực rerun90 methods:88 PASS,1 FAIL,1 method ERROR, thêm2 setUpClass ERROR (errors3). Không cộng tests lịch sử chưa chạy hoặc lần lặp. [Python results](python_regressions.json) gồm116 PASS+2 SKIP và [control-path test bổ sung](guard_control_regression.json) thêm1 PASS, [legacy core](legacy_core_results.json), [logs](logs/).

Baseline673/673 khớp. Prior1451 historical files và331 Task631B artifacts khớp cuối lượt;2 control files cũ cũng được giữ. Snapshot đầu Task632 có1784 files, trong đó TODO đã lệch seal trước task; trong lúc làm TODO trở về historical SHA từ thay đổi bên ngoài các thao tác của assistant. Giữ [snapshot](pre_task_snapshot.json), [diff](TODO_preexisting.diff), [transition](checkout_transition.json), [guard investigation](guard_investigation.json) và [current consistency verification](guard_current_verification.json). Không dùng observed snapshot để hợp thức hóa historical drift.

70 accepted SFT payload hashes và binding digest kiểm lại; pilot19 vẫn NEEDS_EXPERT_REVIEW ngoài70 accepted, expert PENDING; holdout414⊂423⊂437. Weights BGE-M3 local SHA khớp, không tải lại.3 external groups EXTERNAL_UNVERIFIED. [Preservation checks](preservation_checks.json), [index audit](index_reuse_verification.json).

Đọc [import report](REVIEW_IMPORT_REPORT.md), [guard compatibility](GUARD_COMPATIBILITY.md), [migration history](MIGRATION_PROPOSAL.md), [C–F protocol draft](NEXT_STAGE_PROTOCOL.md), [verification cuối](verification_v2.json). Bản verification.json trước supplemental control-path test được giữ nguyên, không cộng lặp counts. Code tại [`data_pipeline/experimental/task632`](../../../../data_pipeline/experimental/task632/), dữ liệu tại [`data_pipeline/data/v2/experiments/task632`](../../../../data_pipeline/data/v2/experiments/task632/).

```sh
# Tái lập artifacts A/B, immutable: chỉ chấp nhận output byte-identical.
.venv/task631b/bin/python -B -m data_pipeline.experimental.task632.prepare /Users/minhkhanhnguyen/Downloads/task631_development_review.json
# Audit component chỉ đọc; không chạy model/retrieval hoặc ghi index.
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 .venv/task631b/bin/python -B -m data_pipeline.experimental.task632.audit
# Consistency theo sidecar; chưa thay thế independent researcher trust anchor.
.venv/task631b/bin/python -B -m data_pipeline.experimental.task632.guard --expected-sha256 "$(cat docs/task73_remediation/v2/task632/extension_manifest.sha256)"
```

Không gọi strict legacy FAIL là PASS. Không tạo metrics/scored traces/freeze cho stage chưa thực hiện. Chưa training, generation, official independent evaluation, Drive/Colab, SFT expansion, sửa TODO/roadmap, global environment hoặc commit/push. Khi nhận JSON mới, tiếp tục C–F theo authorization hiện có, giữ nguyên các seal và review history đã tạo.
