# Task633B finalization — Actual T4 generation

**ACTUAL GENERATION144/144; ARTIFACT IMPORT VERIFIED; TECHNICAL AUDIT COMPLETE. HUMAN SEMANTIC REVIEW PENDING. INDEPENDENT TEST/TRAINING BLOCKED.**

Tên đề tài: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Đã nhận `task633b_results_v1.zip`, nhưng execution manifest bên trong là **task633b-generation-execution-2** và đúng v2 package pin; tên file không quyết định version. SHA256 result ZIP `3bd291c9c468f22c875be326333f3d26c421b974fca1920264c9535c03bb65cc` và startup ZIP `a210ae728619c90e609000a9f1c6ddfdaf74b2d8bf98012416d9f5870ca0ad97` khớp literals researcher cung cấp. [Import verification](IMPORT_VERIFICATION.json) kiểm exact inventory/checksums,144 request/question/context bindings, raw token decode, actual Qwen budgets, canonical source hashes/spans/citations, resource/failure logs và model/prompt/decoding/tokenizer. Không gọi inference trên Mac.

## Technical results

| Arm | Inference | Strict schema | Parse failures | Citation valid /all | Citation valid /parsed | Truncated |
| --- | --- | --- | --- | --- | --- | --- |
| G0 | 24/24 | 23/24 (95.83%) | 1 | 23/24 | 23/23 | 0 |
| G1 | 24/24 | 22/24 (91.67%) | 2 | 20/24 | 20/22 | 1 |
| G2 | 24/24 | 19/24 (79.17%) | 5 | 19/24 | 19/19 | 1 |
| G3 | 24/24 | 22/24 (91.67%) | 2 | 20/24 | 20/22 | 1 |
| G4 | 24/24 | 19/24 (79.17%) | 5 | 18/24 | 18/19 | 1 |
| G5 | 24/24 | 23/24 (95.83%) | 1 | 23/24 | 23/23 | 0 |
| ALL | 144/144 | 128/144 (88.89%) | 16 | 123/144 | 123/128 | 4 |


Citation validity ở bảng là **label membership của parser frozen**, không phải claim support hoặc legal correctness. G0 không có nguồn và citations rỗng có thể hợp lệ kỹ thuật; không gọi đó là grounding tốt.16 parse failures giữ nguyên raw; citation validity của chúng là null, không được tính là5 citation failures hoặc tự gán0/1. Primary numerator123 citation-valid outputs trên144, và123/128 trên outputs parsed. Không phát hiện MISSING_CITATION trong parsed RAG ANSWER outputs; không đánh giá presence/validity primary cho16 unparseable outputs.

16 parse failures = **11 schema enum sai** (SNAPSHOT5, SUFFICIENT_EVIDENCE6) + **4 malformed JSON** + **1 outer Markdown fence**. Cả4 malformed JSON cũng chạm512 tokens và thiếu phần kết; unescaped control/newline xuất hiện trước điểm cắt nên không quy tất cả lỗi JSON chỉ cho truncation. Bỏ outer fence ở một nhánh diagnostic riêng cứu được1 schema parse; primary16 vẫn giữ nguyên. Không sửa enums/newlines hoặc regenerate outputs.

G2/G4 cùng5 parse failures: ở cả5 cặp, **messages, input text/references/spans và generated token IDs giống hệt nhau**. Trên toàn24 câu, messages giống14/24, raw outputs giống17/24; full context objects giống0/24 vì metadata/chunk provenance khác. Không coi đây là10 lỗi độc lập hoặc kết luận hai retrieval methods giống nhau trên mọi câu.

**Câu NĐ81:** G3/G4 thiếu annotated Article15 span192:249 nên canonical coverage0; tuy nhiên actual context có **Article19** liên hệ giấy xác nhận khuyết tật với **khoản2 Điều15**, được labelS3 bao phủ. Cả hai output nói khoản2, khớp fact cốt lõi của reference. Đây là **alternative-support/annotation-gap candidate**, chưa thể kết luận hallucination hoặc hoàn toàn thiếu căn cứ. Không đổi annotation/coverage primary; reviewer cần đối chiếu đoạn Article19 và từng citation. [Alternative evidence audit](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/alternative_evidence_audit.json).

## Distributions and resources

| Arm | Input tokens median /P95 | Output tokens median /P95 | Latency median /P95 (s) | Generation allocated /reserved (MiB) |
| --- | --- | --- | --- | --- |
| G0 | 312.0 / 318.85 | 88.5 / 126.10 | 8.728 / 12.646 | 2105.9 / 3056.0 |
| G1 | 2302.0 / 2337.55 | 166.5 / 265.65 | 18.705 / 28.033 | 2811.1 / 3116.0 |
| G2 | 2308.5 / 2343.95 | 139.5 / 223.85 | 16.403 / 25.692 | 2815.6 / 3116.0 |
| G3 | 2252.5 / 2337.55 | 162.0 / 265.65 | 18.324 / 29.756 | 2811.1 / 3116.0 |
| G4 | 2295.5 / 2344.10 | 124.0 / 222.70 | 13.766 / 23.894 | 2815.6 / 3116.0 |
| G5 | 535.5 / 712.85 | 99.0 / 151.25 | 10.086 / 15.844 | 2156.3 / 3116.0 |
| ALL | 2248.5 / 2338.00 | 119.0 / 224.00 | 12.726 / 25.407 | 2815.6 / 3116.0 |


P95 dùng linear interpolation tại index(n−1)×0.95 (type7). CSV có min/Q25/median/Q75/P95/max. Tổng actual output tokens **19.889**; generation seconds recompute theo sorted request IDs **2196.858954210999**; aggregate **9.053380492123186 tokens/s**. Thứ tự cộng float khác có thể lệch ở các chữ số cuối; không thay records hoặc dùng tolerance để bỏ drift. Latency chưa counterbalanced và khác độ dài output/context, không suy scientific speed superiority.

| Arm | ANSWER | CLARIFY | INSUFFICIENT_EVIDENCE | UNPARSEABLE |
| --- | --- | --- | --- | --- |
| G0 | 6 | 5 | 12 | 1 |
| G1 | 14 | 2 | 6 | 2 |
| G2 | 15 | 0 | 4 | 5 |
| G3 | 14 | 1 | 7 | 2 |
| G4 | 16 | 0 | 3 | 5 |
| G5 | 22 | 0 | 1 | 1 |
| ALL | 87 | 8 | 33 | 16 |


Actions chỉ là outputs, không semantic correctness. Có24 câu hỏi (21ANSWERABLE/2CLARIFICATION/1UNANSWERABLE), chạy6 cấu hình; **không phải144 câu hỏi độc lập**. Chỉ4 document-family clusters. Không p-values, CI hoặc khẳng định Hybrid/structure-aware vượt trội. G5 là oracle **annotated** evidence, không là semantic oracle hoàn hảo.

![Technical compliance](figures/technical_compliance.svg)
![Token inputs](figures/input_tokens.svg)
![Token outputs](figures/output_tokens.svg)
![Latency](figures/latency.svg)
![GPU](figures/gpu_memory.svg)
![Actions](figures/answerability.svg)
![Paired errors](figures/paired_errors.svg)
![Annotated evidence](figures/annotated_evidence.svg)

## Runtime, preservation and review

Producer logs có3 sessions (load/smoke/full),252 Linear4bit modules NF4/double/uint8, actual compute FP16;434 parameters ở cuda:0,182 floating parameters FP16,1 FP32 buffer ở cuda:0,1.260 quant-state tensors ở cuda:0, không PEFT/adapter. Trước/sau và activation checks hợp lệ144/144. Original config SHA và weight manifest hash vẫn bound. Các logs này được researcher cung cấp qua checksum, **không là independent remote attestation hoặc xác thực danh tính researcher**.

Hai v1 startup failures được lưu nguyên bytes cùng v1 seal/recovery history. Source state export không có toàn bộ notebook stdout/stderr; không tạo bổ sung log giả. Baseline673/673 và toàn bộ2.268 pre-task files được final seal kiểm lại. Strict legacy/Gold preflight vẫn exit1 cho16 alignment paths; không bypass hoặc đổi thành PASS. Không sửa corpus/index/reviews/TODO/roadmap/history, không download model, training hoặc SFT export.

**Chỉ cần review một workspace:** [blind_generation_review.html](blind_generation_review.html), đúng pilot đã chọn trước generation:4 câu ×6 nhánh,24 outputs,17 nhóm raw answer trùng chính xác,24 quyết định theo context. Ẩn arm/config/request IDs và technical verdicts; nội dung context vẫn có thể cho reviewer đoán intervention nên blinding không tuyệt đối. Reference đã freeze để đối chiếu, không phải review lại24 references. Mọi scores/danh tính/decision ban đầu trống. Export `task633b_blind_generation_review.json` sau review thực tế.

Generation technical completion không mở training gate.70 research candidates vẫn chưa train-ready: hash70/70, direct development-target overlap0, nhưng7 candidates trùng source đã xuất hiện trong model-input contexts và41 overlap4 target families; full dependency/semantic closure chưa chứng nhận. [SFT plan](SFT_V2_ERROR_DRIVEN_PLAN.md), [benchmark protection](INDEPENDENT_BENCHMARK_PROTECTION.md).

Phân biệt cuối lượt: **execution observed in supplied T4 artifacts; import PASS; technical audit COMPLETE; human semantics PENDING; independent benchmark BLOCKED; QLoRA training BLOCKED.**
