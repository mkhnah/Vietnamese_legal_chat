# Task633B finalization — Actual T4 results

**TECHNICAL FINALIZATION COMPLETED. HUMAN SEMANTIC REVIEW PENDING. INDEPENDENT BENCHMARK / QLORA TRAINING BLOCKED.**

Tên đề tài: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Đã import exact result ZIP từ researcher,144/144 actual outputs,24/24 ởG0–G5,0 inference failure/missing/duplicate/OOM. File tên `task633b_results_v1.zip` nhưng manifest là **execution v2**, khớp package/recovery pins. Không chạy lại model hoặc regenerate outputs trên Mac.

| Track | Actual status |
|---|---|
| Actual generation execution |144 outputs với matched producer T4 sessions/runtime; không independent hardware attestation |
| Artifact import verification |PASS exact researcher hashes, internal checksums, bindings/token decode, real tokenizer budgets và canonical spans/citations |
| Runtime FP16/NF4 |Producer logs có252 Linear4bit NF4/double modules computeFP16, no adapter; before/after/activation valid144/144 |
| Technical evaluation |COMPLETE;128 strict schema-compliant,16 raw parse failures,5 primary citation failures,4 truncated outputs |
| Human semantic review |PENDING;0 actual reviews; fixed pilot24 outputs ready |
| SFT70 audit |70 hashes PASS; not train-ready;7 candidates overlap actual context-exposed sources |
| Independent benchmark |BLOCKED; chưa independent reviewed/frozen Gold |
| QLoRA training |BLOCKED; strict preflight exit1, approved data/benchmark/backward smoke/token budget còn thiếu |
| Historical integrity |2.268 pre-task files và baseline673/673 giữ nguyên; strict legacy FAIL không đổi thành PASS |
| Tests this turn |144 Python PASS (=22 finalization +122 rerun regressions);19 Node PASS;0 FAIL/0 SKIP |

Đọc [FINAL_GENERATION_REPORT.md](FINAL_GENERATION_REPORT.md), [IMPORT_VERIFICATION.json](IMPORT_VERIFICATION.json), [ERROR_ANALYSIS.md](ERROR_ANALYSIS.md), [taxonomy](ERROR_TAXONOMY.md), [CSV metrics](generation_metrics.csv), [144-row audit](per_request_error_audit.jsonl), [resource report](RESOURCE_REPORT.md), [verification](verification.json), [test execution](test_execution.json). Biểu đồ8 standalone SVG tại [figures](figures/). Browser preview không khả dụng trong môi trường này; XML/hash figure checks và11 Node workflow tests mới PASS, không tự báo visual QA PASS.

## Findings cần giữ đúng nghĩa

16 parse failures =11 wrong-enum schema +4 malformed JSON (đồng thời512-token truncations) +1 Markdown fence. Diagnostic strip fence cứu1 schema parse nhưng **primary16 không đổi**.5 citation failures nằm trong128 parsed outputs; citation fields của16 parse failures vẫn null. Technical label validity không là semantic grounding/legal correctness.

G2/G4 cùng5 parse-failed questions; cả5 cặp có exact messages/context text/references/spans và raw token IDs giống nhau. Trên toàn24 câu,14 messages giống nhau,17 raw outputs giống nhau; full context objects vẫn khác metadata. Không xem lỗi ghép cặp thành independent observations hoặc suy Hybrid/structure superiority.

**NĐ81 G3/G4:** annotated Điều15 span bị skip nên coverage0, nhưng input có **Điều19 liên hệ giấy xác nhận khuyết tật với khoản2 Điều15**. Output trả lời khoản2 khớp fact reference; cần reviewer đánh giá alternative support/citations, không tự gọi hallucination hoặc hoàn toàn thiếu evidence. [Alternative-evidence audit](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/alternative_evidence_audit.json) là proposed-only; không đổi frozen annotation hoặc primary scores.

Tổng19.889 output tokens /2.196,858954210999 generation seconds =9,053380492123186 tokens/s. Peak generation allocated2.952.351.232/reserved3.267.362.816 bytes; allocated peak ở load cao hơn3.118.465.024. Không cộng peaks hoặc gọi đây là total system/GPU memory.24 paired questions từ4 families, không phải144 independent questions; latency chưa counterbalanced, không infer superiority hoặc semantic accuracy.

## Việc duy nhất cần reviewer làm ngay

Mở **[blind_generation_review.html](blind_generation_review.html)**, review fixed pilot **4 câu ×6 nhánh =24 outputs** rồi export `task633b_blind_generation_review.json`.

- Không review lại24 reference payloads đã freeze.
- 17 exact-raw answer groups giảm đọc lặp; vẫn24 context-specific decisions, không chuyển grounding/citation scores giữa contexts.
- Ẩn arm/config/request IDs và technical verdicts; input content có thể cho đoán intervention nên blinding không tuyệt đối.
- Mọi reviewer/time/scores/decision bắt đầu trống; autosave draft không tự là approval.
- Pilot purposive gồm7 parse failures và2 primary citation failures; không đại diện cho144 outputs hoặc đủ adjudicate các payer/study-leave candidates ngoài selection. Giữ selection cũ, không thay theo kết quả đã xem.

## SFT / benchmark next-stage design

[SFT_V2_ERROR_DRIVEN_PLAN.md](SFT_V2_ERROR_DRIVEN_PLAN.md) map actual errors sang schema/citation/conciseness objectives và các interventions parser/prompt/context/annotation riêng; semantic objectives chờ review.70 research candidates vẫn training_export_eligible=false và authenticated approval NOT_PROVIDED. Pilot19 expert pending ngoài70;holdout414⊂423⊂437 giữ nguyên;3 external groups EXTERNAL_UNVERIFIED.

[INDEPENDENT_BENCHMARK_PROTECTION.md](INDEPENDENT_BENCHMARK_PROTECTION.md) giữ known21 target sources/137 model-input sources và exposure strata, yêu cầu reviewed dependency/alias/semantic closure trước SFT. Không dùng24 development questions/references,144 outputs hoặc paraphrases/corrections làm training examples. Training CLI/semantic loader đều thực dừng ở strict preflight; không bypass. Chưa train, tạo SFT samples, thay corpus/index/history/TODO/roadmap, install global dependencies hoặc commit/push.

## Integrity / reproduction

- Result SHA256: `3bd291c9c468f22c875be326333f3d26c421b974fca1920264c9535c03bb65cc`.
- V1 startup ZIP SHA256: `a210ae728619c90e609000a9f1c6ddfdaf74b2d8bf98012416d9f5870ca0ad97`.
- Parent recovery seal: `37fb5c05bf5308bb6b25c37359c4afc60aa66b34f82ac0f7ee87b2a6686830ef`.
- New finalization seal: [supplemental_manifest.sha256](supplemental_manifest.sha256), [manifest](supplemental_manifest.json).

Raw result/startup ZIPs và extracted bytes giữ nguyên tại [raw](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/raw/). Hai v1 startup failures giữ generation_called=false; không fake notebook stdout/stderr còn thiếu. Hash consistency với researcher-provided literals không xác thực danh tính researcher hoặc independently attest remote GPU.

Pin digest mới độc lập rồi kiểm chỉ đọc:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633b.finalization_v1.guard --expected-sha256 FINALIZATION_SEAL_DIGEST
```

Artifacts đã publish là immutable; không redirect rerun logs vào frozen reports hoặc ghi lại namespace này. Code/importer-compatible validator tại [finalization_v1](../../../../../data_pipeline/experimental/task633b/finalization_v1/), histories/recovery v2 không sửa. Human review JSON tiếp theo cần import vào namespace mới với exact dataset/review bindings.
