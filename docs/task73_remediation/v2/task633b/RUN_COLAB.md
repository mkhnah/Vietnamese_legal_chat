# Chạy thủ công trên Colab T4

Agent chưa có Colab runtime được kết nối và không thực thi notebook. Local probe vẫn CUDA=false, thiếu exact Qwen weights/bitsandbytes/accelerate. Các bước sau do researcher chạy trên Colab; không cài hoặc tải weights trên MacBook.

1. Mở [generation_T4.ipynb](generation_T4.ipynb) bằng Colab **Upload notebook**. Chọn Runtime → Change runtime type → T4 GPU.
2. Cell1 kiểm GPU/VRAM/CUDA/Python và versions hiện có. Không coi Colab hiện tại đã tương thích.
3. Cell2 chỉ khi chủ động bật `ALLOW_COLAB_PACKAGE_INSTALL=True`: tạo `/content/task633b_venv`, cài Torch2.9.1 CUDA12.8 và8 direct dependencies pinned. Có thể giữ flagFalse nếu exact venv đã được chuẩn bị. Không dùng global MacBook. Đây là candidate environment recipe chưa CUDA-smoke verified; full transitive `pip freeze`/`pip check` được lưu lúc chạy, không giả một transitive lock đã thử trên T4.
4. Cell3 điền **hai literal dưới đây từ báo cáo Mac**, rồi upload duy nhất [task633b_colab_v1.zip](../../../../data_pipeline/data/v2/experiments/task633b/task633b_colab_v1.zip). Kiểm archive hash trước khi import code, canonical manifest, exact inventory, frozen Task633 anchor,144 request/context digests và CUDA compatibility. Dừng nếu có sai khác.

```text
EXPECTED_ARCHIVE_SHA256=68620aab75bc95975bab73d09a1508071dfbb7e37cdbf94e02bb84ddeb227feb
EXPECTED_PACKAGE_MANIFEST=ba10c6844e8db39c6fbd7adfc585828b205c409290c839a2011b73d0bd08fa2f
```

5. Cell4 sử dụng exact local/cache `model.safetensors`; nếu chưa có cache thì mặc định dừng. Muốn tải khoảng2,05GB **trên Colab**, chủ động bật `ALLOW_EXACT_WEIGHT_DOWNLOAD=True`. Chỉ download revision `2672b588848527e456d320c11926c794539f47d5`, kiểm SHA256 `f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad`. Không latest, GGUF/model khác hoặc adapter. Có thể upload/copy exact regular weight file vào `/content/task633b_exact_model/model.safetensors`; config/generation_config nhỏ lấy từ package.
6. Cell5 load unadapted base, verify actual Linear4bit/FP16, record device/memory/load time rồi worker kết thúc. Cell6 load cùng model và sinh6 smoke requests đã định trước (câu NĐ81, G0–G5), giữ raw text/token IDs, parse/citation failures, EOS/512 cap/time/memory. Không sửa prompt theo từng nhánh. Các load stages tạo sessions riêng, không lẫn load time vào per-request latency.
7. Cell7 chạy đầy đủ144, reuse6 smoke records. Resume bằng chạy lại Cell7 với nguyên `STATE`, package/environment/model/protocol; successes và parse-failed raw outputs không bị sinh lại. Failed inference chỉ retry khi chủ động `--retry-failed`, giữ mọi attempt cũ; không đổi model/prompt/length âm thầm. OOM dừng, ghi lại failure. Runtime/protocol thay đổi cần state/attempt/version mới, không merge.
8. Cell8 export7 files với checksums vào ZIP mới, in request coverage/resources và **RESULT_ZIP_SHA256**. Nếu thiếu outputs, giữ partial diagnostic; importer chính sẽ từ chối incomplete144. Không bỏ failures khỏi denominator. `*.partial` không được tự promote; complete attempt thiếu checkpoint có thể chạy `invoke("recover")` rồi resume mà không inference lại.
9. Cell9 download result ZIP về Mac. Gửi ZIP và SHA256 đã in ở Cell8. Không mount/upload Drive hoặc external storage, không commit/push. Nếu model loading chưa thành công, không có primary export: giữ `STATE/startup_failures` và stderr để báo blocker, không tạo fake144 rows.

## Checkpoint qua disconnect

`STATE` có execution manifest, sessions, immutable attempts và latest per-request checkpoints. Colab disk tạm thời có thể mất khi VM reset; per-request checkpoint không tự đồng bộ ra ngoài. Không có Drive mount. Sau smoke hoặc một đoạn full run, có thể thêm cell thủ công để tải **chỉ STATE**, không model/venv:

```python
BACKUP=Path('/content/task633b_checkpoint_v1.zip')  # tên mới mỗi lần
with zipfile.ZipFile(BACKUP,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(STATE.rglob('*')):
        assert not p.is_symlink()
        if p.is_file(): z.write(p,str(p.relative_to(STATE)))
print('CHECKPOINT_SHA256',hashlib.sha256(BACKUP.read_bytes()).hexdigest())
colab_files.download(str(BACKUP))
```

Nếu kernel còn nguyên, chạy lại Cell7, không cần upload/extract package lại. Sau VM reset cần upload package/checkpoint vào runtime mới; khôi phục STATE **trước Cell5** và chỉ khi checkpoint hash đã đối chiếu. Dùng `portable.core.archive_read` (trong verified package) để kiểm hash/path/duplicates/size trước extract, `portable.runner.state_records` kiểm request/attempt/run bindings. Không dùng `extractall` với ZIP chưa kiểm. Nếu environment mới khác runtime contract cũ, resume sẽ dừng; giữ run cũ và tạo attempt/version riêng, không hạ guard. Checkpoint đang có `*.partial` là forensic data, chưa là successful output.

## Import trên Mac

Sau khi có ZIP đầy đủ, dùng venv cũ, từ repository root:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task633b.import_results /Users/minhkhanhnguyen/Downloads/task633b_results_v1.zip --expected-archive-sha256 RESULT_ZIP_SHA256_FROM_COLAB --expected-task633b INDEPENDENT_TASK633B_FINAL_SEAL_PIN
```

Final Task633B seal digest được in ở final response/sidecar để đối chiếu độc lập; không tự coi sidecar là authority. Importer kiểm raw hashes, exact144/group/question/request/context/model/tokenizer/prompt/decoding/session bindings, token decode, failure/resource denominators và local canonical citations. Original ZIP và7 files lưu byte-identical trong versioned folder theo archive SHA. Chỉ khi24 pilot-selected requests đều có actual raw output mới tạo blind workspace; parse failures vẫn được review. Nếu thiếu actual outputs do inference failures, báo rõ số lượng và giữ pending, không tự bù answer. Import tạo supplemental seal, không sửa seal hiện tại. Muốn import một run tiếp sau cần kiểm/đăng ký tiếp exact inventory theo supplemental seal, không bỏ unknown paths.
