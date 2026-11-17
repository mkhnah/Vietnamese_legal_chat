# Task 7.2 — Approved overlength policy & Colab GPU dry run

Ngày: 17/11/2026. **GPU EXECUTION PENDING**. Đã hoàn tất lựa chọn dữ liệu trên CPU theo phê duyệt; chưa chạy dry run trên Colab/Tesla T4. Không chạy smoke, full training, forward/backward hoặc optimizer step trong pipeline dry run.

## Kết quả mới và phạm vi

Lượt này kế thừa audit Task 7.2, không xây lại pipeline. Đã kiểm tra Git status/diff trước sửa và lưu snapshot SHA-256 của 718 file tại `outputs/task72/approved_run/pre_change_snapshot.json`. Các thay đổi chưa commit từ trước được giữ lại. Chỉ mở rộng preflight/manifest, notebook, thêm tests và cập nhật tài liệu/trạng thái Task 7.2; không sửa code hoặc dữ liệu Task 6.1–6.5.

Số liệu dưới đây được tính lại từ toàn bộ JSONL với tokenizer/template cố định, không lấy số baseline làm kết quả chạy mới và không dùng phép trừ để chọn mẫu:

| Tập | Tổng đọc được | Được chọn | Tạm loại do >2.048 tokens | Max token của mẫu được chọn |
|---|---:|---:|---:|---:|
| Train | 2.158 | **2.042** | **116** | **2.048** |
| Validation | 294 | **286** | **8** | **1.757** |
| Tổng | 2.452 | **2.328** | **124** | 2.048 |

Policy được người dùng phê duyệt trong yêu cầu mới: [task72_overlength_policy.json](task72_overlength_policy.json). Chỉ phê duyệt tạm loại mẫu dài cho lượt thử đầu tiên và GPU dry run; **không phê duyệt smoke/full training**. Không sửa model, revision, max_seq_length hoặc nội dung luật; không đưa mẫu dài trở lại lựa chọn.

Hash nguồn trước/sau vẫn giữ nguyên:

```text
sft_train.jsonl c35a5b1a9b0bcb5f2de7d5e6fc77a7f9a2a96826233378afccd16bc58208f070
sft_val.jsonl   1df4a3a149deb185242bc3222b0afc5ce144be4a8f918c2d60f25f443146bd6c
```

Model/tokenizer: `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, revision `2672b588848527e456d320c11926c794539f47d5`. Template SHA-256: `cd8e9439f0570856fd70470bf8889ebd8b5d1107207f67a5efb46e342330527f`. EOS 151645; padding 151654. Không tải trọng số 3B trên local trong lượt này.

## Manifest và kiểm chứng dữ liệu

Manifest thực tế: [dataset_manifest.json](../outputs/task72/approved_run/dataset_manifest.json). Có đường dẫn/hash nguồn, policy/approval, model/revision/template hash, giới hạn 2.048, tổng/selected/excluded của từng tập, từng sample_id và source-line identifier/hash, token count, lý do loại, thời điểm tạo và phiên bản công cụ. Không chứa nội dung luật đầy đủ. Nếu thiếu sample_id, helper dùng split/file hash/dòng/line-content hash mà không sửa dữ liệu nguồn.

`selection_sha256 = f8fc69ea2918ff94b1b34374bf66b9c8f884295a8c2b4f17c9a0c7766da90488`.

Đã chạy hai lượt CLI CPU kiểm tra lại trên dữ liệu thật: danh sách chọn/loại cho cùng selection hash. Manifest được tái sử dụng khi fingerprint khớp, giữ timestamp gốc; không ghi đè manifest khác. Timestamp/tool metadata không được dùng làm định danh lựa chọn. Code đếm từ tokenized features thực tế, sau đó so policy expected counts; lệch hash/model/template/count sẽ dừng, không ép đủ số mẫu.

Đã kiểm tra trên toàn tập: template token-prefix và decode assistant khớp nguyên đáp án; labels system/user/header/trailing newline là -100, assistant content và EOS được tính loss. Trên lựa chọn mới, kiểm tra lại độ dài/attention/labels/EOS theo span đã audit và dynamic padding từ mẫu ngắn nhất/dài nhất. Không có truncation, all-masked labels hoặc mẫu được chọn >2.048. Chỉ có một lý do tạm loại: vượt giới hạn sau chat formatting.

Không tạo duplicate token sequence mới; ID và source-line identifier duy nhất. Train/validation vẫn giữ tách nguồn; việc chọn tập con không thêm cặp trùng. Các cặp near-question từ audit toàn nguồn chỉ là template khác đơn vị luật đã đối chiếu, không coi cùng citation là rò rỉ đáp án. Verification mới đối soát riêng các mẫu được chọn với dòng gốc. Hiệu lực pháp luật và thẩm định pháp lý độc lập vẫn **UNVERIFIED**, không được nâng thành “luật hiện hành đã xác minh”.

## CLI đã thực thi và trạng thái GPU

Đã thực thi trên **macOS arm64 / Torch 2.4.1 / CUDA=False** để kiểm tra phần dữ liệu và điều phối:

```sh
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
/tmp/legal_task72_regression/bin/python -m llm_finetuning_serving.finetune.train_llama \
  --dry-run --exclude-overlength \
  --tokenizer-path /tmp/task72_qwen_tokenizer --offline \
  --output-dir outputs/task72/approved_run
```

Exit code **2** là dừng an toàn vì thiếu CUDA; **không phải GPU dry run đã PASS hoặc đã thất bại trên T4**. [execution.json](../outputs/task72/approved_run/dry_run/execution.json) ghi `GPU EXECUTION PENDING`, selected_counts 2.042/286, policy_applied=true, optimizer_steps=0, training_called/forward_called/backward_called=false. Blocker duy nhất: CUDA required. Lượt kiểm tra CPU ban đầu được giữ tại `dry_run_initial_cpu_check/`, không xóa log.

Coding agent không có kết nối tới Colab GPU trong lượt này. LoRA injection, model 4-bit, Trainer/optimizer/dataloader trên GPU đều **NOT_RUN**. VRAM total/free/allocated/reserved trên T4, lỗi runtime xformers/triton/bitsandbytes và tính tương thích kernel chưa được kiểm chứng. Thông số T4/Unsloth/Torch và inference peak 1,95 GiB của Task 7.1 là baseline do người dùng cung cấp, không phải số đo training hoặc kết quả mới.

## Notebook Colab được cập nhật

Dùng chính [Task_7_2_QLoRA_Finetuning.ipynb](../notebooks/Task_7_2_QLoRA_Finetuning.ipynb), có 10 code cells:

1. Runtime: Python/OS, GPU/CUDA/capability/VRAM, Torch/Transformers/Unsloth/PEFT/Accelerate/BitsAndBytes/Triton, xformers nếu có; import và pip check. Không tự cài/nâng package; mismatch dừng và in hướng dẫn.
2. Repo: chọn existing hoặc clone GitHub HTTPS; không token hardcode, push hoặc upload tự động. Clone chưa chứa thay đổi local chưa commit thì phải cung cấp code mới bằng phương thức được phép.
3. Dataset: kiểm file đọc được, SHA và schema; thiếu SFT/corpus/artifact nguồn thì dừng trước load model, không tạo giả.
4. `EXCLUDE_OVERLENGTH=True`, `MAX_SEQ_LENGTH=2048`; full audit/selection, kiểm labels và manifest rồi đối chiếu kỳ vọng.
5. Model: cố định Qwen/revision/4-bit/dtype None/2048.
6. LoRA: r16/alpha32/dropout0/bias none và 7 projections. Actual injection nằm trong CLI cell 8 để tránh load hai model; cell 9 in actual trainable/total/percentage/targets.
7. Training config: lr2e-4, batch2, accum4, epochs3, cosine, AdamW8bit, seed42, Unsloth checkpointing, T4 FP16; không tự đổi.
8. Chạy CLI dry run với approved policy; không train hoặc forward/backward/optimizer step.
9. Đọc JSON thật, kiểm CUDA/T4, thành công từng stage, batch/labels, counts/fingerprint, exit code và zero optimizer steps.
10. Chỉ in “GPU DRY RUN PASSED – WAITING FOR SMOKE APPROVAL” nếu các assert từ kết quả thật đạt; không có cell thực thi smoke/full.

Lệnh **chạy trên Colab**, từ repo root sau khi đủ code/data/runtime:

```sh
python -m llm_finetuning_serving.finetune.train_llama \
  --dry-run --exclude-overlength \
  --output-dir outputs/task72/approved_run
```

Nếu thư mục dry_run đã có, chọn RUN_NAME/output-dir mới để giữ bằng chứng cũ. Manifest root có thể tồn tại từ cell 4 và được CLI kiểm lại. Outputs đang được Git ignore; không đưa weights/checkpoint/dataset riêng tư vào Git. Notebook không tự upload log/data. Không chạy requirements cũ của toàn dự án đè lên môi trường Colab đang hoạt động.

## GPU preflight đã bổ sung

Khi có T4 thật, CLI kiểm dependency/import trước model, load 4-bit và xác nhận Linear4bit, kiểm LoRA trainable parameters, total/percentage và actual targets. Dựng Trainer, optimizer, dataloader và prepare một batch; đối chiếu token/labels với features đã audit, xác minh model parameters/batch ở CUDA và padding được mask. Không forward, backward hoặc optimizer step; optimizer state chỉ có thể được kiểm chứng đầy đủ sau smoke được phê duyệt.

Ghi riêng memory sau load model, sau LoRA, sau Trainer, sau optimizer và dataloader; có batch shape, total/free/allocated/reserved. Không dùng inference peak làm training peak, không cam kết training sẽ không OOM sau dry PASS. OOM ghi lỗi/cấu hình và đề xuất batch1/accum8; không tự áp dụng, giảm 2048 hoặc xóa checkpoint/cache.

Tham khảo implementation API chính thức: [Trainer](https://huggingface.co/docs/transformers/main_classes/trainer), [Trainer source](https://github.com/huggingface/transformers/blob/main/src/transformers/trainer.py), [Unsloth guide](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide). Compatibility thực tế của runtime người dùng vẫn phải được xác nhận bằng execution.json từ Colab.

## Nghiệm thu 18 mục

| # | Câu hỏi | Kết quả mới |
|---|---|---|
| 1 | Áp dụng exclude-overlength? | Có, tường minh theo policy đã phê duyệt. |
| 2 | Hash gốc giữ nguyên? | Có, train/val và các artifact SFT/corpus/Task 6 đối soát trước/sau. |
| 3 | Đúng 2.042 train / 286 val? | Có, đếm lại từ tokenized features. |
| 4 | Đúng 124 tạm loại? | Có, 116 train + 8 val; manifest lưu đầy đủ danh sách/token count/lý do. |
| 5 | Truncate? | Không. |
| 6 | Chat template đúng? | Tokenizer/model/revision/template hash khớp baseline; kiểm toàn tập mới. |
| 7 | Assistant labels? | Hợp lệ trên CPU; EOS và padding được kiểm. Batch CUDA còn pending. |
| 8 | LoRA chạy CUDA? | NOT_RUN. |
| 9 | Model load 4-bit mới? | NOT_RUN. Không lấy kết quả Task 7.1 làm kết quả mới. |
| 10 | Optimizer khởi tạo GPU? | NOT_RUN; có implementation/diagnostics. |
| 11 | Dataloader khởi tạo GPU? | NOT_RUN; CPU feature/collator đã kiểm. |
| 12 | GPU dry run? | **GPU EXECUTION PENDING**, không PASS/FAIL trên T4 khi chưa chạy. |
| 13 | GPU memory? | Chưa đo T4; training peak chưa có. |
| 14 | Lỗi extension? | Chưa kiểm trên Colab; không suy ra lỗi CUDA từ việc thiếu extension trên Mac. |
| 15 | Tests? | **204 PASS / 0 SKIP / 0 FAIL** SFT; **391 PASS / 6 SKIP / 0 FAIL** Task 6 regression. |
| 16 | Task 6 thay đổi? | Không; code/data/tests/benchmark/index giữ hash. Sáu test tích hợp cần dịch vụ/model/cache thật còn skip. |
| 17 | Đủ điều kiện đề xuất smoke? | Chưa: phải có GPU dry PASS thật trước, sau đó chờ người dùng phê duyệt riêng. |
| 18 | Pending? | Cung cấp repo/data/runtime Colab, chạy notebook cells 1–10, kiểm execution JSON và VRAM; dừng chờ smoke approval. |

Test mới tập trung policy/count mismatch, stable identifiers, manifest consistency/idempotence/tampering, bảo toàn source hash, label/padding/device và notebook không có lệnh training/install. Không sửa tests cũ để thay kết quả. Regression live Qdrant và real-model vẫn không được coi là PASS nếu skipped.

Machine-readable evidence: [task72_gpu_dry_run_verification.json](task72_gpu_dry_run_verification.json). Baseline `task72_verification.json`/dataset audit vẫn được giữ nguyên để phân biệt lịch sử với kết quả mới. **Dừng ở đây; smoke/full chưa được phê duyệt và chưa chạy.**
