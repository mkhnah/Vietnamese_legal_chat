# Task 7.2 — Dataset audit

Ngày: 17/11/2026. Trạng thái: **AUDIT COMPLETE / DATASET BLOCKED**. Không huấn luyện, sửa, xóa hoặc ghi đè mẫu gốc.

## Phạm vi và đầu vào

Đã đọc `docs/sft_pre_audit_report.md`, `docs/sft_data_quality_audit_report.md`, `docs/sft_split_report.md` và tái sử dụng hàm đối chiếu nguồn của Task 5.4. Không chạy generator hoặc toàn bộ PRE-AUDIT. Train/validation là các mẫu PASS của Task 5.4, tách nhóm ở Task 5.5. PASS này chỉ có nghĩa là hợp đồng trích xuất từ **document_snapshot**, không xác nhận luật hiện hành.

| Tập | Mẫu | Bytes | Tỷ lệ |
|---|---:|---:|---:|
| Train | 2.158 | 14.894.153 | 88,009788% |
| Validation | 294 | 1.919.846 | 11,990212% |
| Tổng | 2.452 | 16.813.999 | 100% |

Đường dẫn: `llm_finetuning_serving/data_processing/sft_train.jsonl`, `sft_val.jsonl`. Không tìm thấy SFT test set hay notebook `Task_7_1_Unsloth_GPU_Setup.ipynb` trong repo. Benchmark riêng có 150 câu tại `tests/benchmarks/benchmark_150_questions.json`, tất cả còn `needs_review`.

SHA-256:

```text
train c35a5b1a9b0bcb5f2de7d5e6fc77a7f9a2a96826233378afccd16bc58208f070
val   1df4a3a149deb185242bc3222b0afc5ce144be4a8f918c2d60f25f443146bd6c
```

Snapshot trước chỉnh sửa gồm 698 file / 355.896.841 bytes trong các cây dữ liệu/code/báo cáo được khảo sát và TODO. Git ban đầu chỉ có `M TODO.md`; các thay đổi đó được giữ lại, chỉ cập nhật thêm trạng thái Task 7.2. Chi tiết file, kích thước và hash: [before_snapshot.json](task72_audit/before_snapshot.json).

## Cấu trúc, domain và độ dài

2.452/2.452 mẫu có schema `instruction/input/output/metadata` hợp lệ. Không có JSON lỗi/khóa trùng, dòng trắng, null hay sai kiểu ở trường bắt buộc, role sai, trường không hỗ trợ, ký tự điều khiển, lỗi Unicode hoặc câu trả lời rỗng. Null trong metadata tùy chọn như khoản/điểm được giữ nguyên. Parser phát hiện ba họ schema; dữ liệu trộn họ schema bị chặn, không âm thầm hợp nhất.

| Domain | Train | Validation |
|---|---:|---:|
| education | 387 | 53 |
| housing | 1.040 | 142 |
| labor | 731 | 99 |

| Thước đo | Train | Validation |
|---|---:|---:|
| Độ dài đáp án trung bình, ký tự | 902,31 | 902,02 |
| Đáp án dài nhất, ký tự | 1.463 | 1.445 |
| Hội thoại trung bình, ký tự nội dung | 3.235,54 | 2.963,27 |
| Hội thoại dài nhất, ký tự nội dung | 18.186 | 8.252 |
| Token trung bình, có chat template | 997,13 | 919,29 |
| Token dài nhất | 5.306 | 2.486 |
| p50 | 781 | 750 |
| p90 | 1.681 | 1.604 |
| p95 | 2.129 | 1.714 |
| p99 | 3.866 | 2.431 |
| Vượt 2.048 tokens | **116** | **8** |
| Mất nội dung assistant nếu cắt phải ở 2.048 | **116** | **8** |

Percentile dùng nearest-rank. Tokenizer là **đúng** `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, commit `2672b588848527e456d320c11926c794539f47d5`; chỉ tải các file tokenizer (~15,9 MB), không tải trọng số 3B. Hash từng file có trong [tokenizer_manifest.json](task72_audit/tokenizer_manifest.json).

124 mẫu dài: 100 mẫu mất toàn bộ đáp án, 24 mẫu mất một phần; không có trường hợp chỉ mất EOS. Nguyên nhân chủ yếu là input giữ toàn Điều để bảo toàn ngữ cảnh, rồi output lặp phần trích dẫn được chọn. Không dùng độ dài từ/char để suy ra token hay tự rút gọn luật. Danh sách đầy đủ theo split/dòng/sample_id/token span: [review.jsonl](task72_audit/review.jsonl).

**Chính sách mặc định: chặn training.** Cần duyệt 124 mẫu và chọn một phương án riêng. Script hỗ trợ cờ tường minh `--exclude-overlength`: chỉ bỏ khỏi lựa chọn training dẫn xuất, lưu manifest, không xóa/sửa dòng gốc. Nếu duyệt cách này thì còn 2.042 train / 286 validation; phải xem lại độ bao phủ domain/Điều vì loại mẫu dài có thể gây thiên lệch. Lần thực thi hiện tại chưa bật cờ. Một phương án khác là thiết kế lại context có kiểm chứng riêng; Task 7.2 này chưa tự thực hiện.

## Duplicate và leakage

| Kiểm tra | Cặp toàn tập | Cặp xuyên Train/Val |
|---|---:|---:|
| Exact conversation / exact question-answer | 0 | 0 |
| Normalized conversation / question-answer | 0 | 0 |
| sample_id trùng | 0 | 0 |
| Cùng câu hỏi, khác đáp án | 0 | 0 |
| Cùng đáp án đã normalize | 0 | 0 |
| Cùng source_record_id | 3.323 | 0 |
| Jaccard câu hỏi ≥0,85 | 471 | 40 |
| Jaccard đáp án ≥0,85 | 11 | 0 |
| Jaccard supporting_quote ≥0,85 | 128 | 0 |

Normalization chỉ phục vụ so sánh: Unicode NFC, casefold, gộp whitespace. Jaccard trên 5-word shingles Unicode; dùng inverted index với giao tập chính xác, không LSH/lấy mẫu. Ngưỡng 0,85 kế thừa Task 5.5 để có thể so sánh lại bằng chứng. Không tính embedding hoặc tải encoder mới.

40 cặp câu hỏi xuyên tập đều qua kiểm tra template trích xuất khép kín của Task 5.4, cùng loại instruction nhưng khác đơn vị nguồn và quote. Chúng được ghi `VERIFIED_TEMPLATE_DIFFERENT_SOURCE_UNIT`; không coi việc cùng mẫu câu/citation là rò rỉ đáp án. 11/128 cặp gần đáp án/đoạn luật đều nằm cùng tập. Không xóa mẫu nào. Danh sách mọi cặp: [pairs.jsonl](task72_audit/pairs.jsonl).

Benchmark: **193 mẫu chung source, 51 chung đơn vị khoản/điểm, 40 chung quote**, giữ nguyên toàn bộ. Không thấy câu hỏi trùng normalized, đáp án benchmark bị chứa nguyên normalized trong SFT hoặc câu hỏi có Jaccard ≥0,85 với benchmark. Chưa có bằng chứng rò rỉ đáp án theo các phép kiểm này; đây không phải chứng minh độc lập ngữ nghĩa tuyệt đối. Cùng nguồn luật được phép trong đánh giá RAG cùng corpus. Benchmark còn needs_review nên không dùng làm nhãn pháp lý cuối cùng hay chứng nhận chất lượng mô hình. Test set độc lập: không có trong repo, không dựng dữ liệu giả thay thế.

## Grounding, hiệu lực và safety

2.452 mẫu có citation; thiếu căn cứ: **0**. Tất cả đối chiếu được số hiệu, tên văn bản, Điều/Khoản/Điểm, ngữ cảnh cha và trích dẫn với nguồn `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`. Kiểm tra literal source slice, hash artifact/raw và lineage qua validator hiện có: **0 lỗi**. Các section và prose theo hợp đồng template được đối chiếu, không chỉ tìm chữ “Điều”. Không suy ra các dẫn chiếu nằm bên trong quy định đã được giải quyết hết.

Grounding theo snapshot: **PASS 2.452, REVIEW 0, REJECT 0**. Đây không phải PASS sẵn sàng training vì 124 mẫu vẫn quá dài. Hiệu lực pháp luật và thẩm định độc lập: **UNVERIFIED cho cả 2.452 mẫu**; không dùng LLM tự chấm luật. Metadata `current_law_eligible=false`, `temporal_scope=document_snapshot` được giữ nguyên.

Catalog/corpus đang khai báo: 1.059 “Còn hiệu lực”, 342 “Hết hiệu lực”, 1.051 “Hết hiệu lực một phần”. 342 mẫu có valid_to, những mẫu còn lại không đủ mốc hết hiệu lực để chứng minh luật hiện hành. Không tự loại/sửa bản chụp lịch sử hoặc nâng nhãn “Còn hiệu lực” thành bằng chứng pháp lý tại ngày sử dụng. Muốn dùng tư vấn hiện hành cần chuyên gia duyệt phiên bản/thời điểm và giải quyết dẫn chiếu.

Safety dùng heuristic phát hiện chỉ dẫn chèn trong tham chiếu, assertion quá tự tin, kết hợp gate citation/extractive support để phát hiện bịa/sửa nguồn. Không có mẫu bị heuristic cuối cùng gắn cờ. Sáu hit “100%” thử nghiệm ban đầu là “Nhà nước nắm giữ 100% vốn điều lệ”, đã đối chiếu nội dung và sửa bộ dò để không đánh đồng tỷ lệ vốn với độ chắc chắn. Không sửa dữ liệu. Không coi 0 hit là chứng nhận an toàn tuyệt đối.

Human review: **124 mẫu cần quyết định kỹ thuật về độ dài**; **2.452 mẫu chưa được thẩm định pháp lý độc lập**. Hai số có phạm vi khác nhau, không cộng thành số lỗi. Dữ liệu là câu hỏi template và có nội dung dân sự rộng trong domain housing; hiệu quả tình huống thực tế chưa được xác nhận bằng training/evaluation.

## Chat template, labels và tái lập

Dùng `apply_chat_template(..., tokenize=True, add_generation_prompt=False)` một lần cho hội thoại hoàn chỉnh; không nối tay special token hoặc tokenize lại với add_special_tokens. System mặc định của Qwen chỉ xuất hiện một lần. EOS `<|im_end|>` = 151645; pad `<|vision_pad|>` = 151654; BOS = None.

Template này không có generation markers cho assistant mask sẵn. Pipeline chứng minh token prefix bằng template của prompt có generation header và template đến từng assistant, rồi kiểm tra decode token nội dung khớp nguyên đáp án. Chỉ content assistant và EOS mang label; header/system/user/trailing newline/padding = -100. Mọi mẫu được kiểm tra, không có all-masked labels hay lỗi roundtrip. Template không có prefix ổn định sẽ bị chặn. Dynamic collator giữ nguyên labels, kể cả tokenizer có pad trùng EOS.

Chạy audit hai lần cho cùng input/config/tokenizer cho cùng SHA-256 ở cả summary/records/review/pairs. Không timestamp trong payload audit; nhật ký runtime riêng. Manifest và các hash được lưu tại [task72_verification.json](task72_verification.json). Hash trước/sau của corpus, dataset, benchmark, BM25 và code Task 6 được đối soát. Không kết nối để mutate Qdrant.

Lệnh tái lập:

```sh
python -m llm_finetuning_serving.finetune.dataset_audit --output docs/task72_audit
# Tokenizer cache local có manifest đúng model/revision:
python -m llm_finetuning_serving.finetune.dataset_audit \
  --tokenizer-path /path/to/pinned_tokenizer --offline --output /path/to/new_audit
```

Tham khảo API chính thức: [Hugging Face chat templates](https://huggingface.co/docs/transformers/en/chat_templating), [Transformers Trainer](https://huggingface.co/docs/transformers/main_classes/trainer), [Unsloth fine-tuning guide](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide). Không dùng các tài liệu API làm bằng chứng xác thực pháp luật.
