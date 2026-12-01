# Resume tại Colab T4 đang mở

Không chạy lại Cell1–4. Không restart, pip install hay tải weights.

1. Giữ notebook v1 và outputs. Chọn **File → Download → Download .ipynb** để giữ cả traceback/warning đang hiển thị. Những stdout/stderr cũ chưa được ghi thành file không thể khôi phục chỉ từ state.
2. Dán toàn bộ [RECOVER_COLAB.py](RECOVER_COLAB.py) vào **một cell mới trong notebook đang mở**, chạy rồi upload `task633b_colab_v2.zip`. Pins đã điền sẵn từ checkout này. Cell kiểm ZIP/manifest trước khi chạy code; tạo ROOT/STATE v2 mới với suffix riêng, giữ v1 nguyên trạng.
3. Cell tự xuất/download `task633b_v1_startup_logs_<suffix>.zip`, chứa bytes hiện có trong `/content/task633b_run_v1` cùng manifest/checksums. Nếu folder hoặc startup logs thiếu, report ghi thiếu; không tạo log lỗi thay thế. Sau đó kiểm lại venv/T4, SHA256 cả ba model files và chạy **Cell5 `load`** mới. Không gọi stage `model` hoặc cho phép download.

Weights được tái sử dụng: `/content/task633b_exact_model/model.safetensors`, 2.054.625.552 bytes, SHA256 `f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad`. Model/revision/tokenizer/protocol giữ nguyên. Cả config.json và generation_config.json cũng phải khớp exact hashes; recovery không sửa/copy đè chúng.

Sau khi `load` exit0, giữ nguyên ROOT/STATE/PY/MODEL và chạy cell này (thay Cell6):

```python
invoke("smoke")  # sáu requests G0–G5 đã chọn từ v1, không thêm request
smoke_ids = strict_json((ROOT/"pilot_selection.json").read_bytes())["smoke_request_ids"]
smoke = [strict_json((STATE/"records"/(rid+".json")).read_bytes()) for rid in smoke_ids]
assert len(smoke)==6 and all(t["status"]!="INFERENCE_FAILED" for t in smoke)
for t in smoke:
    rv=t["inference"]["runtime_validation"]
    assert rv["before"]["valid"] and rv["after"]["valid"] and rv["activation"]["valid"]
    print(t["request_id"],t["status"],rv["after"]["compute_dtype_distribution"],rv["activation"])
```

Nếu smoke có lỗi inference/dtype/CUDA, giữ logs và dừng để điều tra; không sửa protocol. Parse/citation failures vẫn là actual outputs cần giữ, không tự chạy lại để làm đẹp kết quả. Nếu đủ sáu actual inference outputs với runtime validation hợp lệ, chạy Cell7–9 tương đương:

```python
invoke("full")  # reuse sáu smoke outputs, chỉ gọi138 còn lại
RESULT_ZIP=Path("/content/task633b_results_v2_"+tag+".zip")
invoke("export","--output",str(RESULT_ZIP))
print("RESULT_ZIP_SHA256",hashlib.sha256(RESULT_ZIP.read_bytes()).hexdigest())
colab_files.download(str(RESULT_ZIP))
```

Không chạy lại recovery cell để resume một run đã bắt đầu vì cell này cố ý tạo namespace mới. Giữ ROOT/STATE hiện tại, dùng `invoke("full")` để resume. Kết quả/attempts cũ không được ghi đè; retry failures chỉ khi ghi rõ nguyên nhân và dùng flag explicit. Khi một lần export đã tồn tại, dùng filename export mới.

Nếu v2 dừng trước khi có execution manifest, xuất toàn state (bao gồm `console/*.log` đã tee stdout/stderr và `startup_failures/*.json`) như sau; đây là forensic ZIP, không phải result ZIP 144:

```python
FAILED_ZIP=Path("/content/task633b_v2_failed_startup_"+uuid.uuid4().hex[:12]+".zip")
subprocess.run([str(PY),"-B","-m","portable.preserve_v1","--state",str(STATE),"--output",str(FAILED_ZIP)],cwd=ROOT,check=True)
print("FAILED_LOG_SHA256",hashlib.sha256(FAILED_ZIP.read_bytes()).hexdigest())
colab_files.download(str(FAILED_ZIP))
```

Tên module `preserve_v1` mô tả mục đích ban đầu; nó chỉ sao bytes của state được chỉ định, không tạo hoặc promote inference.

## Import trên Mac khi có actual result ZIP

Dùng importer mới, không dùng importer v1. Đọc/pin độc lập digest tại [extension_manifest.sha256](extension_manifest.sha256). Lệnh sau cần điền SHA256 result ZIP thực do Colab in ra và digest seal mới:

```sh
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 .venv/task631b/bin/python -B -m data_pipeline.experimental.task633b.recovery_v2.import_results /absolute/path/task633b_results_v2_SUFFIX.zip --expected-archive-sha256 RESULT_SHA256 --expected-task633b RECOVERY_V2_SEAL_DIGEST
```

Importer kiểm exact v2 package/execution binding, original/effective config, independent load diagnostics, trước/sau inference, activation FP16/CUDA, model/tokenizer/contexts/decoding, raw token decode và local canonical citations. Nó giữ nguyên ZIP, derives cùng pilot24 đã chọn và tạo supplemental import seal; không tự cấp human review/Gold/training approval. Checksum logs không phải independent remote hardware attestation. Chưa có actual results để import ở checkout này.
