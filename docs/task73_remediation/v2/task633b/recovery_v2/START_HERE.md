# Task633B — Prequantized NF4 FP16 recovery v2

**LOCAL FIX/PACKAGE: PASS. ACTUAL T4 LOAD/SMOKE: NOT_RUN. GENERATION:0/144.** Người dùng báo v1 Cell5 FAIL sau Cell1–4 PASS; raw Colab logs chưa được gửi vào checkout này. Không training, SFT release hoặc generation scores.

Mở [hướng dẫn resume](RUN_COLAB.md). Trong **Colab đang mở**, thêm một cell mới, dán [RECOVER_COLAB.py](RECOVER_COLAB.py), chạy và upload **[task633b_colab_v2.zip](../../../../../data_pipeline/data/v2/experiments/task633b/task633b_colab_v2.zip)**. Cell này thay Cell5: giữ `/content/task633b_venv`, kiểm và reuse `/content/task633b_exact_model`, tạo package/state v2 mới, xuất logs v1 trước khi load. Không pip install, tải weights hoặc restart; không chạy lại Cell1–4. Sau `load` exit0, chạy smoke sáu requests và kiểm trước/sau inference theo hướng dẫn rồi mới full144.

[Notebook v2](generation_T4_v2.ipynb) tương thích package mới; recovery trên existing session dùng cell riêng ở trên. [Importer v2](../../../../../data_pipeline/experimental/task633b/recovery_v2/import_results.py) chỉ nhận v2 diagnostics/results, giữ raw ZIP và pilot cũ. Importer cần pin của **seal recovery v2 tại [extension_manifest.sha256](extension_manifest.sha256)**; không dùng v1 seal. Seal bind importer/code/package/docs; là checksum consistency, không remote attestation hoặc human approval.

## Exact pins

```text
ZIP SHA256:
4401f57bfca73b58fca119ee22d074e3043ad7a09f5947cb90c9c99841d07d05
Package manifest digest (SHA256 compact sorted UTF8 JSON):
e1b502f95fd52b939ccd4368fb7b4b0a4d42b215e200c4edd1e5fc63fb6114ff
Weights model.safetensors SHA256, unchanged:
f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad
Model artifact manifest digest, unchanged:
d6f1df6cf8610c8c3f2b451aa1a75d436300ee80344a7b66277ec6ed45e343cc
```

Archive4.705.891 bytes,27 files;17 payload files byte-identical với v1. Model ID `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, revision `2672b588848527e456d320c11926c794539f47d5`, weights2.054.625.552 bytes. Requests144, contexts, tokenizer assets/identity, prompt, decoding, model metadata, dependency pins và prespecified pilot24/smoke6 giữ nguyên. [Package receipt](package_receipt.json), [package validation](package_validation.json).

## Fix và kiểm thử

V2 đọc original AutoConfig và chỉ override compute dtype thành FP16 trong memory trước from_pretrained; truyền `dtype=torch.float16`, không competing quantization_config. Giữ pretrained NF4/double/uint8 quantization fields và original disk bytes. Phép merge Transformers4.57.3 thật tái lập BF16 precedence cũ và FP16 sau sửa. Xem [giải thích và primary sources](LOADING_FIX.md), [source investigation](source_investigation.json).

Runtime vẫn chặn sai loaded4bit flag, zero Linear4bit, compute dtype khácFP16, NF4/double state sai, packed storage sai hoặc PEFT/adapter hiện diện. Kiểm actual parameter/buffer/quant-state device và floating parameter dtype lúc load và trước/sau mỗi inference; hooks ghi dtype/device qua mọi forward của Linear4bit đầu và model logits. Failure ghi từng condition độc lập; post-generation validation failure giữ raw output trong failed attempt. QuantState original dtype được quan sát, không ép đổi metadata.

Final named invocations: **122 Python PASS,8 Node PASS,0 FAIL,0 SKIP** =63 recovery v2 +32 unchanged v1 +27 Task633; Node8 review workflow. Initial58-test pass được giữ riêng, không cộng lặp. Các synthetic contracts không là CUDA/generated answers. Real tokenizer kiểm đủ144 budgets. Standalone package `python -S -B -m portable.runner --stage verify` exit0. [Test execution](test_execution.json), [logs](logs/).

Bảo toàn **2204/2204 pre-task files**, baseline673/673; exact v1 ZIP/package/seal, corpus/index/history/reviews/TODO và old guards không sửa. Strict legacy vẫn FAIL/exit1; không đổi thành PASS. Guard recovery v2 chỉ đăng ký exact new namespace, phải pin digest externally trước import. Không rerun legacy core/retrieval suites trong lượt này. [Preservation](preservation_verification.json), [verification](verification.json), [pre-task snapshot](pre_task_snapshot.json).

Gói mới giữ v1 aggregate error là bằng chứng thất bại, không suy ra năm điều kiện cũ đều PASS/FAIL. Chưa có raw T4 evidence để khẳng định repair runtime thành công. Human review generation vẫn0, training gate BLOCKED.

Kiểm consistency trên Mac bằng independently copied recovery seal:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633b.recovery_v2.guard --expected-sha256 RECOVERY_V2_SEAL_DIGEST
```

Không redirect lần kiểm lại vào frozen reports, không sửa namespace package_v2 đã publish. Gửi actual result ZIP và SHA256 Colab in ra để thực hiện import/review tiếp theo.
