# Task 7.2 — Training readiness

> Cập nhật sau phê duyệt overlength (17/11/2026): đã chọn lại 2.042 train / 286 validation, tạm loại 124, giữ nguyên dữ liệu gốc. Trạng thái hiện tại **GPU EXECUTION PENDING**. Xem [báo cáo mới](task72_gpu_dry_run_report.md) và [verification mới](task72_gpu_dry_run_verification.json). Phần dưới giữ kết quả baseline trước phê duyệt; các thông tin “chưa duyệt policy” không còn là blocker của lượt mới. Smoke/full vẫn chưa được phê duyệt.

Ngày 17/11/2026. **AUDIT COMPLETE / DATASET BLOCKED. Chưa READY FOR FULL TRAINING.**

## Kết quả nghiệm thu 18 mục

| # | Nội dung | Kết quả thực tế |
|---|---|---|
| 1 | Dataset tồn tại? | Có, train/val trong data_processing; không có SFT test set riêng. |
| 2 | Số mẫu | 2.158 train / 294 val. |
| 3 | Schema | 2.452 hợp lệ; 0 lỗi nghiêm trọng. |
| 4 | Duplicates | Exact/normalized: 0; near answer 11, near law 128, near question 471 là ứng viên, không xóa. |
| 5 | Leakage | Exact/source/near answer/law xuyên Train/Val: 0; 40 near question khác nguồn theo template đã đối chiếu. Không có benchmark question/answer match theo phép kiểm đã nêu. |
| 6 | >2.048 tokens | 124: train 116 / val 8. |
| 7 | Mất đáp án nếu truncate | 124: mất toàn bộ 100, một phần 24. Không truncate thực tế. |
| 8 | Citation | Có, 2.452 khớp snapshot corpus; không xác nhận luật hiện hành. |
| 9 | Human review | 124 quyết định kỹ thuật độ dài; cả 2.452 còn thiếu thẩm định pháp lý độc lập. |
| 10 | Chat template | Tokenizer đúng model/revision, actual template và assistant EOS/masking kiểm tra trên toàn tập, 0 lỗi. |
| 11 | LoRA injection | Code có kiểm r16/alpha32/7 modules và trainable params; **NOT_RUN trên GPU thật**. |
| 12 | Dry run PASS? | **Không**. Đã chạy CLI thật, exit 2: overlength policy chưa duyệt và CUDA unavailable. Unit test mocked dispatch PASS không thay thế dry run GPU. |
| 13 | Smoke đã chạy? | Chưa; chỉ triển khai mode 1 optimizer step, chờ người dùng cho phép. |
| 14 | Peak VRAM training | **Chưa đo**; không dùng 1,95 GiB inference làm training VRAM. |
| 15 | OOM? | Chưa quan sát vì chưa chạy GPU/training; không suy ra “không có rủi ro OOM”. |
| 16 | Sẵn sàng full? | Chưa: phải duyệt 124 mẫu, chạy GPU dry run, smoke được phép, rồi phê duyệt full. |
| 17 | File thay đổi | Bốn module finetune, requirements audit riêng, notebook, tests, báo cáo/bằng chứng, .gitignore, phần Task 7.2 trong TODO. |
| 18 | Task 6.1–6.5 | Không sửa code/corpus/index/benchmark; hash bảo toàn. Regression có ghi rõ test PASS/SKIP trong verification. Không đo lại live Qdrant hoặc hiệu năng Task 6.5. |

## Pipeline đã triển khai

`train_llama.py` giữ tên theo kế hoạch nhưng chỉ dùng `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, commit cố định. Model loading: FastLanguageModel, dtype=None, 4-bit, max_seq_length=2048. QLoRA r16, alpha32, dropout0, bias none, q/k/v/o/gate/up/down projections. Kiểm adapter injection thật khi có CUDA, không nâng cấu hình thành kết quả thực thi.

Mặc định lr2e-4, batch2, accumulation4, 3 epochs, cosine, adamw_8bit, seed42. Chỉ dùng batch1/accum8 hoặc adamw_torch khi operator cấu hình tường minh. FP16/BF16 được chọn theo CUDA capability và bf16 support; T4 compute 7.5 dùng FP16. Unsloth checkpointing, dynamic padding, log memory/loss, save mỗi 50 optimizer steps, validation mỗi 50 và cuối full run. Không tự xóa checkpoint cũ bằng retention limit. Người vận hành cần dự trù dung lượng lưu checkpoint.

Sử dụng Transformers **Trainer** trên dữ liệu đã tokenize và mask, thay vì để SFTTrainer/TRL dựng lại labels hoặc tự thêm EOS; đây là lựa chọn triển khai để giữ các invariant đã kiểm tra độc lập với thay đổi TRL. Vẫn dùng Unsloth FastLanguageModel/PEFT và kernel của Unsloth. Phiên bản TRL/runtime được ghi lại; compatibility Unsloth–Trainer–optimizer chỉ được nghiệm thu khi dry run/smoke thật trên Colab PASS, hiện chưa tuyên bố thành công.

Dry run kiểm dữ liệu/schema/leakage/template/token/labels trước, rồi khi đủ điều kiện CUDA mới load model, inject LoRA, dựng TrainingArguments/optimizer/dataloader và đo model memory. **Không gọi trainer.train hoặc forward/backward**. Nếu dữ liệu/GPU bị chặn, không giả vờ đã qua các bước model. Memory envelope chỉ phục vụ dự trù, không phải benchmark hay cam kết vừa T4.

Smoke có output `/smoke`, chọn các mẫu hợp lệ dài nhất, đúng 1 optimizer step; báo loss/thời gian/peak allocated/reserved. Full có output `/full`, yêu cầu `--train --approve-full-training`, snapshot acknowledgement, và smoke execution.json PASS cùng config/hash/GPU. Resume chỉ chấp nhận checkpoint chứa state/optimizer/scheduler/adapter trong đúng thư mục full và manifest không đổi. Không tự thay max_seq_length, xóa cache hoặc checkpoint khi OOM; execution.json ghi cấu hình thất bại và đề xuất batch1/accum8.

## Môi trường và cách chạy

Local là macOS arm64, Torch 2.4.1 kiểm tra CUDA=False, 0 thiết bị NVIDIA. Môi trường audit tạm khác dùng Transformers 4.57.6, tokenizer-only; không cài Unsloth hoặc tải model 3B. Dependency audit nằm riêng trong `finetune/requirements-audit.txt`. Không thay requirements cũ hay stack backend. Các pin Torch<2.5/Transformers<4.46 trong requirements tổng của dự án là stack cũ; **không cài đè vào Colab Task 7.1**.

Thông số Task 7.1 do người dùng cung cấp: T4 14,56 GiB, Torch 2.14.1+cu130, Unsloth 2026.11.5, peak inference 1,95 GiB. Chưa tái xác minh notebook/runtime đó trong lần làm việc này; không dùng chúng làm số đo Task 7.2. Notebook mới kiểm tra runtime hiện có và xuất version JSON, không tự nâng cấp môi trường. Khi cần dựng runtime mới phải dùng hướng dẫn cài đặt Unsloth phù hợp rồi lưu environment lock sau khi smoke PASS.

```sh
# Mặc định chỉ preflight. Dùng thư mục run mới để không ghi đè log/checkpoint.
python -m llm_finetuning_serving.finetune.train_llama \
  --dry-run --output-dir outputs/task72/colab_preflight
```

Lệnh này hiện bị chặn vì mẫu dài. Sau khi duyệt chính sách, có thể thêm `--exclude-overlength` để tạo lựa chọn riêng có manifest; không tự động áp dụng trong lần này. Full/smoke mặc định tắt trong notebook. Chỉ khi được cho phép mới bật các cell tương ứng; không chạy training từ lệnh audit.

Nếu được cho phép smoke, cùng policy đã duyệt:

```sh
python -m llm_finetuning_serving.finetune.train_llama --smoke-train \
  --acknowledge-snapshot --output-dir outputs/task72/approved_run
# Thêm --exclude-overlength chỉ sau khi duyệt; giữ policy giống nhau giữa dry/smoke/full.
# Sau smoke PASS và PHÊ DUYỆT FULL riêng:
python -m llm_finetuning_serving.finetune.train_llama --train --approve-full-training \
  --acknowledge-snapshot --output-dir outputs/task72/approved_run \
  --smoke-report outputs/task72/approved_run/smoke/execution.json
```

Notebook: [Task_7_2_QLoRA_Finetuning.ipynb](../notebooks/Task_7_2_QLoRA_Finetuning.ipynb). Kiểm CUDA/package/model/dataset/hash/audit/tokenstats/LoRA, chạy dry, các cell smoke/full/adapter/log tách riêng. `RUN_SMOKE_TRAINING=False`, `RUN_FULL_TRAINING=False`. Chọn Run All mặc định không training. Không tự upload dataset/corpus/log hay adapter. Trước khi Colab reset phải giữ lại thư mục run/checkpoint và cùng repo/data; notebook không tự mount/upload Drive.

## Bằng chứng và việc còn lại

[Dataset audit](task72_dataset_audit_report.md), [verification JSON](task72_verification.json), [execution dry run thật](task72_audit/local_dry_run.json), [snapshot file/hash](task72_audit/before_snapshot.json). Kiểm thử: **192 PASS** cho bộ SFT (Task 5 và Task 7.2), **391 PASS / 6 SKIP** cho regression Task 6.1–6.5. Sáu integration test cần dịch vụ/model/cache thật nên chưa được xác nhận trong lần này. CPU tests không tải trọng số 3B; test tokenizer thật dùng đường dẫn offline tường minh. Mock GPU chỉ kiểm chứng luồng điều khiển, không chứng nhận adapter hoặc memory.

Chưa thực hiện: GPU LoRA injection, GPU dry PASS, smoke, full 3 epochs, adapter/checkpoint huấn luyện, loss convergence, merge, GGUF, serving và Task 7.3–7.5. Dừng ở readiness; không yêu cầu phê duyệt full khi các gate còn chưa đạt.
