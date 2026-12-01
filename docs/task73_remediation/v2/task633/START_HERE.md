# Task6.33 — Legal RAG generation và fine-tuning readiness

**TASK6.33: PARTIAL.** Đã hoàn thành gói triển khai và readiness khả thi; actual generation bị chặn bởi thiếu exact Qwen weights/backend. **144 requests đã chuẩn bị,0 actual generated answers,0 human generation reviews.** Không chạy independent test hoặc training.

Tên đề tài giữ nguyên: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

| Acceptance item | Actual status |
|---|---|
| GROUNDING PIPELINE | IMPLEMENTED + contract tested; chưa end-to-end inference verified |
| BASE MODEL RUNTIME | BLOCKED — không có exact weights, thiếu bitsandbytes/accelerate và CUDA trong process |
| ADAPTER V1 PROVENANCE | EXTERNAL_UNVERIFIED; chưa áp dụng hoặc so sánh |
| GENERATION TOKEN BUDGET | PASS tokenizer Qwen thật;144/144 fit, metadata limit32.768; chưa runtime validation |
| GENERATION EXPERIMENTS | NOT_RUN; G0–G5 mỗi24 prepared requests |
| ACTUAL GENERATED ANSWERS |0; không tạo output inference giả |
| GENERATION HUMAN REVIEW |0; chỉ có builder/template đã test, chưa tạo workspace vì chưa có answers |
| RETRIEVAL ERROR ANALYSIS | Kết quả Task632 giữ nguyên; có audit context Qwen mới, chưa semantic verdict |
| GENERATION ERROR ANALYSIS | Proposal only; không có actual error rate |
| INDEPENDENT BENCHMARK READINESS | Protocol180 questions, scale150–200; chưa independent reviewed/frozen Gold |
| SFT V2 READINESS | Design only;70 research candidates không là training release; không tạo samples mới |
| QLORA V2 READINESS | Notebook/primitives prepared; chưa T4/backward smoke hoặc training budget/release |
| HISTORICAL INTEGRITY | PASS2.092 pre-task files, baseline673/673;6 indexes/5.570 vectors exact cache match |
| GUARD COMPATIBILITY | Exact Task633 inventory consistency qua seal; strict legacy FAIL/exit1 cho16 alignment paths |
| GUARD AUTHENTICATION | NOT_COMPLETED; chưa có researcher independent pin; sidecar không là trust anchor |
| TRAINING EXPORT | BLOCKED; actual CLI và semantic loader dừng strict preflight |
| SCIENTIFIC NOVELTY | NOT_ESTABLISHED |

Pipeline mới tại [Task633 code](../../../../data_pipeline/experimental/task633/): minimal query preprocessing → existing retrieval adapters → canonical context/Qwen budget → grounded prompt → exact local base model → strict JSON/citation parser → structured answer/citations/answerability/missing information/evidence references/snapshot disclosure. Code không fallback model, không certify snapshot là luật hiện hành, và không biến citation label hợp lệ thành legal correctness. Dense live indexes vẫn mang MPS identity; notebook T4 tái sử dụng prepared contexts, không load BGE cùng LLM hoặc giả danh backend khác.

Đã phục hồi5 tokenizer assets, exact hashes theo Task7.2, và2 model metadata files nhỏ; **không tải weights**. Qwen context budget2.048, total cap4.096, output allowance512; max context2.046, prompt2.347, total allowance2.859. Prompt không có reference answers/facets. G5 chỉ oracle canonical evidence, phân biệt support với clarification/abstention rationale. [Runtime/budget report](MODEL_RUNTIME.md), [budget verification](context_budget_verification.json), [prepared requests](../../../../data_pipeline/data/v2/experiments/task633/requests.jsonl).

Prepared Qwen context audit: G1/E1 vàG2/E3 đủ annotated evidence21/21 ANSWERABLE; G3/E7 vàG4/E9 **20/21**, thiếu cùng câu khoản2 Điều15 NĐ81 khi giữ nguyên bundle/budget/order; G5 21/21. Đây là technical coverage của model input, không là generation scores hoặc scientific superiority. Kết quả BGE Task632 giữ nguyên: budget1.024 Hybrid19/21, single18/21;2.048 BM25/Hybrid21/21,Dense20/21;4.096 cả9configs21/21. E1 vẫn là development default theo tiêu chí cũ, chưa chứng minh E9 superiority. [Context diagnostics](generation_context_analysis.json), [generation/review/error protocol](GENERATION_EVALUATION_PLAN.md).

Kiểm thử final named invocations: **27 Python contract PASS +8 finalization regression PASS;8 Node workflow PASS;0 FAIL,0 SKIP**. Tests kiểm tokenizer thật,144 request digests/budgets, không leak reference/facets, oracle roles, strict JSON/citation binding, blank/digest-bound blind review/dedup/context mapping/import/export, actual response masks/EOS/padding và notebooks chưa thực thi. Synthetic fixtures chỉ trong memory, không là generation outputs. Không rerun legacy core/retrieval/Task631–632 suites; lịch sử core1FAIL/3ERROR và strict FAIL không được đổi thành xanh. [Test execution](test_execution.json), [logs](logs/), [verification](verification.json).

Attempt history được giữ trong verification: tokenizer retrieval gặp sandbox DNS rồi tải allowlisted assets qua approved escalation; initial Node invocation7/8 do negative-test fixture truy cập element chưa tạo, đã sửa fixture; initial SFT audit cần bind selected ID qua review record do schema pilot khác; semantic loader thực chặn strict preflight và được ghi BLOCKED, không bypass. Chưa có failed CUDA generation run vì không đủ điều kiện load model.

Component audit chỉ đọc khoảng7,90giây, peak CPU RSS604.995.584bytes; tokenizer preparation khoảng121,32giây. Chưa đo generation latency/GPU peak/training memory; không coi CPU RSS là unified-memory hoặc full-task peak. [Component audit](component_audit.json), [model probe](model_runtime_readiness.json), [SFTv1 inventory](sft_v1_inventory.json), [training gate](training_gate.json).

70 accepted SFT payload hashes/binding digest, holdout414⊂423⊂437, pilot19 NEEDS_EXPERT_REVIEW ngoài70/expertPENDING và3 external groups EXTERNAL_UNVERIFIED được bảo toàn. Freeze24 accepted gồm21ANSWERABLE/2CLARIFICATION/1UNANSWERABLE;216 scored traces/648 context assemblies/1.728 metric rows cũ không đổi. Không sửa corpus/index/history/review cũ, TODO/roadmap hoặc environment global; không Drive/Colab access, SFT expansion, training, commit/push.

Đọc tiếp:

- [Independent benchmark protocol](INDEPENDENT_BENCHMARK_PROTOCOL.md): development4families,23single-source/1two-source,12/24citation-hint proxy; sampling/test component protection trước SFT.
- [SFT v2 readiness](SFT_V2_READINESS.md), [fresh QLoRA protocol](FINETUNING_V2_PROTOCOL.md).
- [Generation T4 notebook](notebooks/generation_T4_readiness.ipynb), [QLoRA T4 notebook](notebooks/qlora_v2_T4_readiness.ipynb): unexecuted, offline/local-only, flagsFalse, không actual training.
- [Literature review protocol](RELATED_WORK_SEARCH_PLAN.md); không fake papers/DOI hoặc novelty.
- [Authentication và exact digests](AUTHENTICATION.md); [final extension manifest](extension_manifest.json), [sidecar consistency digest](extension_manifest.sha256).

Kiểm consistency (không tự cấp authentication):

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633.guard --expected-sha256 "$(cat docs/task73_remediation/v2/task633/extension_manifest.sha256)"
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 .venv/task631b/bin/python -B -m unittest data_pipeline.experimental.task633.tests -v
node --test data_pipeline/experimental/task633/test_review.cjs
```

Không redirect output chạy lại vào frozen logs/reports. Inference tương lai cần independently pinned repository/model/environment manifests và exact local weights trên CUDA/T4; fresh run namespace, then new exact seal. Hiện không có pin độc lập, runtime hoặc scored generation output để phê duyệt. Training còn cần approved data/independent benchmark và strict migration hợp lệ riêng.

Bước có giá trị nghiên cứu cao nhất: **chạy unadapted exact Qwen trên144 prepared requests ở T4 khi runtime/artifact pins được cấp, rồi blind-review pilot24 run outputs đã định trước** để tách context failures khỏi generation failures. Chỉ sau actual error analysis mới quyết định SFT objectives/volume và training; không cần review lại24 unchanged references.
