# Task6.33B — CUDA generation execution package

**TASK633B: PARTIAL. Package/notebook/importer/tests đã hoàn thành; actual CUDA generation NOT_RUN:0/144.** Phiên này chỉ có MacBook, chưa có Colab/T4 runtime được kết nối. Không tạo generated answers hoặc blind-review workspace giả.

Tên đề tài giữ nguyên: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

## Chạy ngay khi có Colab T4

1. Mở/upload **[generation_T4.ipynb](generation_T4.ipynb)** vào Colab; chọn T4 GPU.
2. Làm theo **[RUN_COLAB.md](RUN_COLAB.md)**, Cell1–Cell9. Installation/download flags mặc địnhFalse; chỉ bật chủ động trên Colab.
3. Cell3 upload **[task633b_colab_v1.zip](../../../../data_pipeline/data/v2/experiments/task633b/task633b_colab_v1.zip)**, ZIP4,700,054bytes,25files; điền hai literal từ báo cáo này:

```text
EXPECTED_ARCHIVE_SHA256=68620aab75bc95975bab73d09a1508071dfbb7e37cdbf94e02bb84ddeb227feb
EXPECTED_PACKAGE_MANIFEST=ba10c6844e8db39c6fbd7adfc585828b205c409290c839a2011b73d0bd08fa2f
```

4. Cell4 kiểm exact weights/cache. Nếu phải tải, bật download flag riêng cho đúng model/revision đã pin. Không tải trên Mac; không fallback model hoặc gắn adapter.
5. Cell6 smoke6requests → Cell7 đủ144 (reuse smoke) → Cell8 export/resources → Cell9 download ZIP. **Gửi result ZIP cùng SHA256 in ở Cell8** để import và tạo pilot review.

Package chứa code standalone,144 requests gốc, request/context digests, prompt/config/decoding, tokenizer, metadata/model SHA, requirements, integrity/resume/export code và notebook. Không chứa Qdrant/BGE/indexes, repo đầy đủ, weights, SFT samples, reference answers/facets hoặc secrets. [Receipt](package_receipt.json), [actual archive validation](package_validation.json).

## Actual acceptance

| Item | Actual status |
|---|---|
| COLAB PACKAGE | PASS portable integrity/token/stdlib checks; notebook9 code cells compile, chưa thực thi |
| INDEPENDENT DIGEST VERIFICATION | PASS đúng researcher literal Task633 `e1eec3dbf76ce4c71ebfffd4ea9f228dc4373c5d50471a4899b3c6e982e262e4`; không là signature/reviewer authentication |
| MODEL ARTIFACT READINESS | Expected hashes pinned, actual weights chưa có local; recipe chưa T4 load/smoke verified |
| CUDA/T4 RUNTIME | NOT_CONNECTED / NOT_RUN |
| ACTUAL GENERATION |0/144;144 not attempted |
| SUCCESSFUL OUTPUTS |0; không có raw model answers |
| FAILED OUTPUTS |0 inference attempts; không gọi144 pending là144 failures |
| GENERATION RESULT INTEGRITY | Importer/tests ready; chưa nhận actual Colab ZIP |
| BLIND REVIEW PILOT | Freeze4questions×6arms=24;0generated/0human reviews; chưa tạo UI |
| SFT ERROR-DRIVEN OBJECTIVES | DEFERRED chờ actual reviewed errors; không tự tạo Dataset/adapter |
| TRAINING EXPORT | BLOCKED; old gate giữ nguyên |
| HISTORICAL INTEGRITY | PASS2.145prior files gồm2.092pre-Task633;baseline673/673;6indexes/5.570vectors exact read-only audit |
| STRICT LEGACY GUARD | FAIL/exit1 nguyên trạng16alignment paths; không sửa old callers/manifests |

Model: `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` @`2672b588848527e456d320c11926c794539f47d5`. Chỉ đọc small public commit metadata để pin **model.safetensors2.054.625.552bytes**, SHA256 `f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad`; không tải weights. Model artifact manifest canonical digest `d6f1df6cf8610c8c3f2b451aa1a75d436300ee80344a7b66277ec6ed45e343cc` đã bound trong new package. Kiểm/copy package pins từ Mac trước khi thực thi; public commit metadata không là chữ ký researcher. Prior manifests được transitively bound bởi Task633 literal, không yêu cầu pin lại lịch sử. [Integrity/runtime/results protocol](EXECUTION_PROTOCOL.md), [local runtime probe](local_runtime_probe.json).

Giữ prompt/decoding/context Task633: greedy,beam1,seed42,512 output allowance, Qwen evidence2048/sequence4096; unadapted NF4/double/FP16, eager attention/TF32false được freeze như CUDA execution protocol mới trước outputs. Candidate Colab venv dùng Torch2.9.1cu128,Transformers4.57.3,Accelerate1.11.0,BitsAndBytes0.48.2 và các pins trong package; **không coi candidate recipe là actual installed CUDA environment**. Actual full package freeze, model load/time/VRAM, tokens/EOS/length, latency, OOM/parse/citation failures và all attempts sẽ được thu lúc chạy.

Resume kiểm model/environment/prompt/context identity; không regenerate successes hoặc sửa parse-failed text. Explicit failed retry giữ old attempts; OOM dừng, không tự đổi max length/model. Checkpoint backup/restore qua disconnect cần user download/upload, không Drive mount; hướng dẫn trong RUN_COLAB. Kết quả chỉ được import khi exact144 bindings đã đủ, gồm failures, không loại khỏi denominator. Raw result ZIP/files giữ byte-identical; source span và token decode kiểm lại local. Producer logs/hash không phải remote hardware attestation hoặc human legal approval.

## Diagnosis giữ nguyên contexts

G1/E1=21/21,G2/E3=21/21,G3/E7=20/21,G4/E9=20/21,G5=21/21 complete evidence, denominator21ANSWERABLE. Với câu NĐ81, tất cả4 retrieval arms đã có required evidence tại **rank1**; raw Structure678tokens nhưng restored bundle2.067>2.048 vì12disjoint spans/header lặp. Fixed717→2.031tokens,11spans nên fit. Đây là context assembly diagnostic, chưa là generation error. **Không sửa144 frozen contexts**; chỉ đề xuất versioned ablation giảm whitespace-gap/header overhead. [ND81 report](ND81_DIAGNOSIS.md), [rank/span/bundle JSON](nd81_context_diagnosis.json), [header profile](nd81_header_profile.json).

## Review/import và SFT

Pilot IDs đã freeze trước outputs trong [selection](pilot_selection.json):2ANSWERABLE (NĐ81 clause-specific known assembly issue + BLDS482 multi-clause rental),1BLLĐ CLARIFICATION revision,1TT08 UNANSWERABLE. Có đủ6arms mỗi câu; purposive diagnostic24runs, không representative của144 hoặc independent test. Frozen Task633 UI được tái sử dụng sau actual import, dedup exact same raw answer theo question, giữ context-specific faithfulness và private run/session/record mapping. Không precheck hoặc auto-approve; không review lại24 unchanged references. Parse failures vẫn là raw outputs cần review; failed inference chưa có answer không được bù bằng AI proposal.

Importer command và expected archive SHA được giải thích trong RUN_COLAB. Nó tạo local version theo ZIPsha và supplemental seal sau valid import; không sửa Task633/Task633B old seals. Chưa có actual reviewed generation errors, nên **chưa chọn SFT objectives**, không train Adapterv2 hoặc mở training gate. Sau actual human review mới so G0/retrieved/oracle để tách missing retrieval, assembly và generation errors; không suy causal certainty.

## Verification

**32 Task633B Python tests +27 Task633 regression tests PASS;0FAIL,0SKIP** trong final named invocations. Không cộng lượt25tests trước hoặc các historical suites. Một command kiểm portable verifier bằng **Python `-S` stdlib-only** cũng PASS. Các synthetic responses/runtime logs chỉ nằm TemporaryDirectory/in-memory cho contract tests, không là actual inference evidence. Final tests kiểm tampered package/results/duplicate paths, exact144 bindings, real Qwen counts, raw/parser/citation/EOS/resource fields, resume/retry/OOM/recovery, incomplete denominator và blank blind pilot mapping. [Test execution](test_execution.json), [logs](logs/), [verification](verification.json).

Lượt test đầu25methods có18PASS/7ERROR do nhầm anchor control là member tự hash trong chính manifest; đã sửa self-reference bằng canonical researcher pin và source membership checks, không bỏ guard. Lượt final32+27 là số báo cáo; các lượt lặp không cộng. Header-profile probe đầu có unused import sai, đã bỏ; không output inference phát sinh.

Archive/token validation thực khoảng3.55giây, CPU process peakRSS478,167,040bytes (~456.0MiB); không phải GPU/unified-memory peak hoặc full-task measurement. Chưa model-load/generation latency/GPU/training memory measurements. Resource fields tương lai giữnull khi chưa có run, không điền số ước lượng thành kết quả.

[Preservation](preservation_verification.json):1.540sources/16.009units,24frozen questions,70accepted SFT research candidates, pilot19 NEEDS_EXPERT_REVIEW ngoài70/expertPENDING, holdout414⊂423⊂437 và3external groups EXTERNAL_UNVERIFIED giữ nguyên. Không rebuild retrieval/index, sửa corpus/TODO/roadmap/historical code/manifests, environment Mac/global, actual Colab access, SFT expansion, training, independent final test, commit/push.

Task633B final [extension manifest](extension_manifest.json) và [sidecar](extension_manifest.sha256) chỉ convenience consistency; final canonical digest cần researcher đối chiếu/lưu độc lập. Kiểm lại:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633b.guard --expected-sha256 "$(cat docs/task73_remediation/v2/task633b/extension_manifest.sha256)"
```

Dừng đúng boundary: **chờ researcher thực thi notebook trên T4 và trả result ZIP**. Khi nhận ZIP, tiếp tục import/blind pilot bằng code đã chuẩn bị; không cần dựng lại pipeline.
