# Task 5.4 — SFT Data Quality Audit

Ngày báo cáo: 2026-10-31 (Asia/Ho_Chi_Minh).

## Kết quả và phạm vi PASS

PASS ở đây là đạt gate Task 5.4 cho dữ liệu trích xuất từ **document_snapshot**: ba phần, truy xuất/đối chiếu nguồn, nội dung không bị cụt, đủ ngữ cảnh, và không có bản trùng được xác nhận hoặc nghi vấn chưa xử lý. Không chứng nhận pháp luật hiện hành, chuyên gia duyệt toàn bộ, hoặc giới hạn token của model huấn luyện. Các nhãn legal_validity/current_law_eligible trong mẫu gốc được giữ nguyên.

| Chỉ tiêu | Mẫu |
|---|---:|
| Đầu vào | 2500 |
| PASS / clean | 2452 |
| REVIEW | 45 |
| REJECT | 3 |
| Trùng được xác nhận, bản dư loại | 0 |
| Thiếu căn cứ (metadata/trường/phần pháp lý) | 0 |
| Căn cứ sai/không giải được nguồn | 0 |
| Căn cứ có nhưng chưa đối chiếu đầy đủ | 0 |
| Truncated xác định | 3 |
| Không đạt cấu trúc ba phần | 0 |
| Đủ điều kiện kỹ thuật Task 5.4 cho huấn luyện đọc snapshot | 2452 |

Tổng PASS + REVIEW + REJECT = 2500. 100% mẫu clean được đọc lại và chạy các gate độc lập; kết quả: {"errors":0,"passed":2452,"total":2452}.

## Kế thừa PRE-AUDIT

Đã đọc docs/sft_pre_audit_report.md; chỉ tái kiểm các gate cần để phân loại/xuất dữ liệu Task 5.4, không lặp lại audit pháp lý/web/phân bố/benchmark-Jaccard toàn diện. Bộ mã độc lập không gọi create_sft_dataset.make_sample/validate_sample hay generator. TYPE của pre-audit được giữ REVIEW khi cả bốn hash dataset/nguồn/catalog/benchmark khớp; không kế thừa nhãn REVIEW chung cho 2.497 mẫu.

| Dòng | sample_id | Kết quả | Lý do |
|---|---|---|---|
| 91 | sft_31971ca8f8c91f738b9f061a | REVIEW | missing_parent_point_context |
| 678 | sft_7d7baea19e379b6a7c140c3d | REJECT | truncated_quote:dangling_colon, truncated_section:1 |
| 792 | sft_81c4e11f4b81583895e8c4f9 | REVIEW | missing_parent_point_context |
| 951 | sft_60be37aa35c1bda72deec2f5 | REJECT | incomplete_source_article_in_input, truncated_quote:dangling_word, truncated_section:1 |
| 1706 | sft_ad6307bd69c5401ec2711af5 | REVIEW | missing_parent_point_context |
| 2058 | sft_dfd8fa4d51f29c63a43b8f99 | REVIEW | missing_parent_point_context |
| 2094 | sft_8633c72bef74fbc2c4320f17 | REVIEW | missing_parent_point_context |
| 2147 | sft_9544978ddfb08040ad38629e | REVIEW | missing_parent_point_context |
| 2179 | sft_e62ca17ae0b36962456457d1 | REJECT | incomplete_source_article_in_input, truncated_quote:dangling_comma, truncated_section:1 |

Input toàn Điều có khiếm khuyết được giữ REVIEW nếu quote đáp án không bị cụt; chỉ loại các mẫu có lỗi rõ ràng. Chưa sửa nguồn, ghép thêm luật hay tái sinh SFT.

Gate phát hiện thêm dòng 923 (sft_409885ae6ceee9014d427b88): input chứa khoản 2 Điều 550 BLDS kết thúc ở “gửi sản phẩm đó tại”. Quote được hỏi là khoản 1 và vẫn đầy đủ, nên mẫu này vào REVIEW. Tổng số input có khiếm khuyết ở lần chạy này là 19 thay vì 18 đã ghi trong PRE-AUDIT.

## Các gate thực hiện

- JSON UTF-8 strict; khóa trùng/nonfinite JSON và schema sai bị từ chối. Kiểm đủ heading, thứ tự, phần rỗng, lặp nội dung giữa các phần, prefix ngoài cấu trúc.
- Giải source_record_id và component, so số hiệu/tên/Điều/Khoản/Điểm, nhãn khoản/điểm có vị trí thật, quote đầy đủ và context. Đối chiếu nội dung citation trong đáp án, hash JSON-string của SFT và provenance với nguồn. Với corpus mặc định, kiểm lại artifact/raw/source_span bằng validate_source_records (không ghi file).
- Đọc phần trích bên trong Kết luận và từng phần, bắt dấu hai chấm/dấu phẩy hoặc từ treo; không dùng độ dài làm tiêu chí loại. Dấu chấm phẩy và ellipsis liệt kê không tự bị coi truncated. Tách điểm con phải mang phần dẫn điểm cha; input có dấu hiệu thiếu cuối Điều được giữ REVIEW.
- Hợp đồng trích xuất có allowlist khung hỏi/lead/lời khuyên; prose ngoài hợp đồng được chuyển REVIEW thay vì suy đoán tính đúng pháp lý. Generic advice là giới hạn được ghi nhận, không tự coi mọi mẫu là lỗi. Phủ định quyền được giữ trong quote.

## Deduplication

Exact so bộ ba instruction/input/output sau NFC, casefold và gộp whitespace, bỏ metadata khỏi khóa nội dung. Jaccard dùng tập shingles 5 token Unicode `\w+`, kiểm đầy đủ mọi cặp có giao bằng inverted index. Ngưỡng ứng viên J≥0.85; tổng số cặp có thể: 3123750. So riêng câu hỏi, output đầy đủ, evidence (parent_context+quote), quote đơn lẻ. Citation/footer có thể nâng điểm giả; khác chủ thể/phủ định/số tiền/ngày/Điểm có thể đổi ý nghĩa. Vì vậy ngưỡng tạo ứng viên, không là lệnh xóa.

| Phép đo | Cặp ứng viên |
|---|---:|
| exact | 0 |
| question_jaccard | 501 |
| answer_jaccard | 13 |
| evidence_jaccard | 0 |
| quote_jaccard | 154 |
| embedding_cosine | 0 |
| Cặp duy nhất (hợp các phương pháp) | 658 |

| Quyết định cặp | Cặp |
|---|---:|
| KEEP_DISTINCT_CONTENT_TEMPLATE_SIMILARITY | 504 |
| KEEP_DISTINCT_PARENT_CONTEXT | 144 |
| REVIEW_SIMILARITY | 10 |

Chỉ loại exact duplicate của toàn bộ nội dung hoặc biến thể mở đầu lịch sự đã chứng minh: cùng đơn vị nguồn, mục tiêu, quote/context, input và output. Khi trùng, chọn mẫu PASS trước REVIEW trước REJECT, metadata đầy đủ hơn, context đầy đủ hơn, cuối cùng dòng sớm hơn. Gom thành thành phần liên thông và duplicate_of trỏ trực tiếp tới bản giữ. Cặp chỉ giống template/footer nhưng nội dung khác được KEEP_DISTINCT_CONTENT; quote giống nhau nhưng phần dẫn có khác nội dung thực chất (không chỉ số Điều) được KEEP_DISTINCT_PARENT_CONTEXT. Các cặp core quote/evidence gần trùng J≥max(ngưỡng,0,85) khác câu chữ được REVIEW dù khác số Điều/Khoản; đó là quyết định giữ hoặc duyệt, không phải chứng nhận mọi cặp khác nghĩa. Nghi vấn còn lại làm REVIEW; không vào clean.

Embedding: `{"reason":"no_local_embedding_encoder_weights; tokenizer_is_not_an_encoder","status":"NOT_VERIFIED"}`. Không cài thư viện hoặc tải model. Tokenizer không phải encoder. Nếu có encoder local phù hợp, cosine chỉ bổ sung ứng viên; không tự chứng minh trùng pháp lý.

## Benchmark và giới hạn pháp lý

| Overlap | Mẫu đầu vào | Mẫu PASS | Mẫu REVIEW | Mẫu REJECT |
|---|---:|---:|---:|---:|
| same_source | 193 | 193 | 0 | 0 |
| same_unit | 51 | 51 | 0 | 0 |
| same_quote | 40 | 40 | 0 | 0 |

Overlap chỉ là annotation, không phải lý do REJECT/REVIEW tự động. Không loại 193 mẫu chỉ vì chung nguồn hoặc 40 mẫu vì chung quote. Benchmark được giữ nguyên; trước Task 5.5 phải chốt đánh giá cùng corpus hay nguồn chưa thấy, gom nhóm theo source_record_id/component/version và cụm trùng trước chia tập.

Legal accuracy/hiệu lực tại ngày áp dụng: NOT_VERIFIED. Nhãn catalog Còn/Hết hiệu lực không được nâng thành bằng chứng pháp lý. PASS chỉ cho snapshot có cảnh báo rõ; không mặc định dùng cho tư vấn hiện hành. Tính đa dạng tình huống, độ hữu ích chuyên sâu và recall của bộ phát hiện thiếu ý giữa câu chưa được chứng nhận. Tokenizer/chat template/max_seq_length của model SFT: NOT_VERIFIED; cần đo trước training. Không thực hiện Task 5.5 hoặc train.

## Nhật ký lý do (có thể chồng lấp)

| Mã | Mẫu |
|---|---:|
| incomplete_source_article_in_input | 19 |
| missing_parent_point_context | 6 |
| preaudit_instruction_fit_needs_review | 2 |
| truncated_quote:dangling_colon | 1 |
| truncated_quote:dangling_comma | 1 |
| truncated_quote:dangling_word | 1 |
| truncated_section:1 | 3 |
| unresolved_near_duplicate | 20 |

## Định dạng đầu ra và tái lập

clean.jsonl chỉ chứa nguyên object của mẫu PASS, không thêm/sửa nội dung. audit.jsonl có một envelope cho mỗi dòng đầu vào: line/sample_id/status/reasons/warnings/checks/evidence/benchmark_overlap/sample; raw_line giữ dòng lỗi JSON. rejected.jsonl và review.jsonl là các envelope cùng định dạng, chứa nguyên mẫu và lý do. CSV liệt kê từng cặp, từng điểm similarity và quyết định. Không chỉ lưu một vài ví dụ.

Thứ tự đầu ra theo dòng gốc, cặp theo (line_a,line_b), JSON khóa sort, không timestamp biến thiên; chạy lại cùng bytes/config/model tạo cùng bytes. Ngày báo cáo cố định qua --as-of. Đường dẫn output phải khác nhau và không alias/hardlink/symlink tới dataset, corpus, catalog, benchmark, PRE-AUDIT hoặc mã nguồn được bảo vệ. Kiểm hash trước và sau; ghi nguyên tử từng file sau gate toàn tập. Bộ sáu file chưa phải một giao dịch atomic liên file; nếu lỗi IO cần chạy lại và kiểm manifest.

Cấu hình và hash đầu vào:

```json
{
  "as_of": "2026-10-31",
  "audit_version": "task54-snapshot-quality-1.0",
  "benchmark_mutation": false,
  "code_sha256": "86338a808a3bd738af83f0dda3955cedca5065f36516dbbc3a987cbb538cf136",
  "embedding_threshold": 0.95,
  "input_mutation": false,
  "input_sha256": {
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl": "702aecf73b384192ae006e0cd7e0038b4b5a8509a984b010b85fd59b2f574c52",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/law_metadata.json": "16aa11301977e6a0403e51cd11d3dace04d515c19cac6a4a2dd9de7bc442e875",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/docs/sft_pre_audit_report.md": "ef13452319fade19ea519b2a40a60a6643f3e20f4379e747ce52b0002e5a2b47",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/audit_sft_dataset.py": "86338a808a3bd738af83f0dda3955cedca5065f36516dbbc3a987cbb538cf136",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/create_sft_dataset.py": "572d9dc80ebd6b2d4cfb1c3e68500107f511af19ad90d5810bf7dcb6d830347e",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset.jsonl": "7cb21b7738873a95b0235c2e10d980f29f24a2bc704057ddbf384b92cec2e68b",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/validate_sft_dataset.py": "94285c3bf8938f15569d22ddf82926cfd31ba33341471149177fe9da95b57752",
    "/Users/minhkhanhnguyen/Downloads/Legal_Chat/tests/benchmarks/benchmark_150_questions.json": "f4a1aab2b96419eb8bca2a6a3b7f02eb61ff003c45aee61dd3958c7f8ea2444e"
  },
  "jaccard_threshold": 0.85,
  "preaudit": {
    "inherited_flags_samples": 2500,
    "input_fingerprints_match": true,
    "path": "/Users/minhkhanhnguyen/Downloads/Legal_Chat/docs/sft_pre_audit_report.md",
    "policy": "reuse_TYPE_findings_only; never_copy_PREAUDIT_REVIEW_status",
    "sha256": "ef13452319fade19ea519b2a40a60a6643f3e20f4379e747ce52b0002e5a2b47"
  },
  "scope": "extractive_document_snapshot",
  "shingle_size": 5,
  "source_lineage_error_records": 0,
  "source_lineage_scope": "official_artifact_raw_span"
}
```

SHA-256 của 5 tệp dữ liệu/CSV (report không tự hash chính nó):

| File | SHA-256 |
|---|---|
| sft_dataset_audit.jsonl | de2ae4bf860cfb720e1255f5c68e3d485e2616afd2fd15fa100982f104ec5566 |
| sft_dataset_clean.jsonl | 405537fc7b9535743cba1e9010b2373345d7c42b9bba8566efa258ad22ded3d5 |
| sft_dataset_rejected.jsonl | 4ecf0bdb181a5da51e1fe7075c557ceaa59852c6c7ec5ac948323701f46a1d35 |
| sft_dataset_review.jsonl | 535a55c76bbf29ab82dfa65a3ef90204977d9e1aaf372dba122e07fe601dd0a6 |
| sft_dedup_candidates.csv | 6fbc796fb707708fd8e869c96f57f98c15b5cd451e344932d9088caf6e50893f |

Chạy từ repository root:

```sh
python3 -B llm_finetuning_serving/data_processing/audit_sft_dataset.py --as-of 2026-10-31
PYTHONDONTWRITEBYTECODE=1 python -m pytest tests/test_sft_quality_audit.py tests/test_sft_dataset.py -q -p no:cacheprovider
```

Test bao phủ đầy đủ/thiếu/rỗng/sai thứ tự các phần, căn cứ mất/sai, truncated, điểm cha, exact/near duplicate, giữ mẫu cùng Điều khác nội dung, lựa chọn metadata, bảo vệ input/alias, malformed JSON, định danh trùng xung đột và tính tái lập. Kết quả chạy kiểm thử thực tế được thông báo sau khi chạy lệnh; không suy ra từ lệnh minh họa.
