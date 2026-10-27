# Báo cáo sinh dữ liệu SFT — Task 5.3

Sinh bằng template trích xuất xác định; không gọi LLM/API. Phạm vi là bản chụp corpus, chưa chứng nhận pháp luật hiện hành.

## Kết quả chạy

| Chỉ tiêu | Số lượng |
|---|---:|
| Dòng nguồn đã đọc | 1525 |
| Bản ghi nguồn hợp lệ, duy nhất | 1492 |
| Bản ghi nguồn bị loại | 33 |
| Đơn vị quy định đã xét | 5555 |
| Đơn vị không đủ chất lượng/độ dài | 357 |
| Tổng mẫu đã sinh | 5198 |
| Mẫu bị validator loại | 0 |
| Mẫu trùng bị loại | 15 |
| Mẫu hợp lệ duy nhất trước giới hạn mục tiêu | 5183 |
| Mẫu hợp lệ không chọn do giới hạn mục tiêu | 2683 |
| Mẫu được chọn | 2500 |
| Thiếu hụt so với mục tiêu | 0 |
| Mẫu có căn cứ xác định | 2500 |
| Mẫu xác minh độc lập hiệu lực pháp luật | 0 |

Tỷ lệ căn cứ xác định: 2500/2500 = 100%. Đây là đối chiếu corpus, không phải xác nhận tính xác thực nguồn hoặc hiệu lực.

Kiểm định đọc lại JSONL: {"total": 2500, "valid": 2500, "errors": [], "success": true}

## Lý do loại

- Nguồn: `{"amendment_requires_review": 15, "form_template_not_legal_rule": 18}`
- Đơn vị: `{"insufficient_or_long_evidence": 357}`
- Mẫu: `{}`
- Trùng: `{"duplicate_exact": 11, "duplicate_near": 4}`

## Phân bố theo lĩnh vực

| Nhóm | Số mẫu |
|---|---:|
| education | 440 |
| housing | 1210 |
| labor | 850 |

## Phân bố theo văn bản (số hiệu)

| Nhóm | Số mẫu |
|---|---:|
| 08/2021/TT-BGDĐT | 83 |
| 10/2016/TT-BGDĐT | 63 |
| 12/2022/NĐ-CP | 194 |
| 145/2020/NĐ-CP | 254 |
| 27/2023/QH15 | 442 |
| 34/2018/QH14 | 2 |
| 38/2022/NĐ-CP | 3 |
| 43/2019/QH14 | 208 |
| 45/2019/QH14 | 395 |
| 74/2024/NĐ-CP | 4 |
| 81/2021/NĐ-CP | 83 |
| 91/2015/QH13 | 768 |
| 97/2023/NĐ-CP | 1 |

## Phân bố theo loại instruction

| Nhóm | Số mẫu |
|---|---:|
| conditions | 575 |
| direct | 709 |
| exceptions | 309 |
| practical_checklist | 85 |
| responsibilities | 411 |
| rights | 411 |

## Cấu hình và truy vết

```json
{
  "input": "/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl",
  "output": "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset.jsonl",
  "report": "/Users/minhkhanhnguyen/Downloads/Legal_Chat/llm_finetuning_serving/data_processing/sft_dataset_report.md",
  "metadata": "/Users/minhkhanhnguyen/Downloads/Legal_Chat/data_pipeline/data/law_metadata.json",
  "target_count": 2500,
  "seed": 42,
  "strict": true,
  "domain": null,
  "dry_run": false,
  "generation_method": "template",
  "generator_version": "1.1-source-validated",
  "max_evidence_words": 160,
  "near_duplicate_threshold": 0.85,
  "input_sha256": "702aecf73b384192ae006e0cd7e0038b4b5a8509a984b010b85fd59b2f574c52",
  "metadata_sha256": "16aa11301977e6a0403e51cd11d3dace04d515c19cac6a4a2dd9de7bc442e875",
  "generator_sha256": "572d9dc80ebd6b2d4cfb1c3e68500107f511af19ad90d5810bf7dcb6d830347e",
  "dataset_sha256": "7cb21b7738873a95b0235c2e10d980f29f24a2bc704057ddbf384b92cec2e68b"
}
```

## Thiết kế và giới hạn

- Schema nguồn Task 3.4: law_id chính là số hiệu; nối law_metadata.document_number để lấy catalog_id/ngày. Không dùng title danh mục để ghi đè tên nguồn.
- record_id được giữ; khi thiếu, sinh synthetic SHA-256 và ghi pipeline_generated. Thiếu lĩnh vực/ngày để null, không suy đoán. Thiếu tên/số hiệu/Điều/nội dung thì loại.
- Mỗi đơn vị chỉ có một mục tiêu học tập. Khoản dài có điểm được tách theo điểm thật, giữ tiêu đề Điều và phần dẫn; không cắt câu để bỏ ngoại lệ. Toàn Điều nằm trong input.
- Một số bản ghi upstream gộp cả nội dung vào article_title/full_content trên một dòng. Pipeline loại no_separate_article_body, không đoán ranh giới tiêu đề/nội dung. Tiêu đề Điều được giữ trong parent_context để bảo toàn phạm vi như danh sách hành vi bị cấm.
- Không sinh tình huống cá nhân, không diễn giải tự do hoặc giải quyết dẫn chiếu. Bản sửa đổi có cấu trúc lồng Điều được loại để tránh nhầm khoản/điểm của văn bản được sửa.
- Kết luận dùng nguyên văn quy định ngắn, không tự gán đúng/sai. Phần lời khuyên được ghi rõ là đề xuất. Đây là SFT đọc quy định có ngữ cảnh, chưa thay thế dữ liệu tư vấn đã được chuyên gia biên tập.
- citation_match=matches_corpus và corpus_presence=present độc lập với legal_validity=not_independently_verified. corpus_declared_status/catalog_declared_status và ngày chỉ sao từ nguồn, không xác minh lại.
- Validator giải tham chiếu tới bản ghi/khoản/điểm, đối chiếu quote, ngữ cảnh, metadata và toàn bộ câu trả lời với template cho phép. Không chỉ kiểm tra regex. Validator này không đánh giá được văn diễn giải LLM tùy ý.
- Khử trùng nội dung căn cứ trên toàn corpus: token chính xác và Jaccard shingle 5 từ ≥ 0,85; bỏ boilerplate và tên văn bản khi so sánh. Không bảo đảm phát hiện mọi tương đương ngữ nghĩa.
- Các loại instruction được bật theo dấu hiệu trong nội dung. Dấu hiệu từ vựng không thay thế phân tích ngữ nghĩa pháp lý; cần kiểm duyệt thủ công trước huấn luyện.
- Không đọc đáp án/câu hỏi benchmark để sinh dữ liệu. Các điều luật có thể trùng nguồn benchmark; chưa tách train/validation/test theo văn bản và chưa đánh giá rò rỉ khi dùng làm benchmark truy hồi.
- Corpus mặc định đã được trích xuất lại từ tệp trên cổng chính thức. load_sources bắt buộc kiểm hash artifact/raw và đoạn nguồn có thứ tự; lưu source_artifacts/source_url/source_span. Các biểu mẫu NĐ145 bị loại. Đây là kiểm tra nguồn kỹ thuật, chưa có thẩm định pháp lý độc lập.
- strict bổ sung đối chiếu tiêu đề Điều và schema/NFC chuẩn. Các kiểm tra căn cứ/không thêm quy phạm áp dụng cả khi không bật strict.
- Chọn ngẫu nhiên có seed trong các nhóm (lĩnh vực, loại instruction), lần lượt lấy mỗi nhóm để hạn chế một văn bản lớn lấn át. Không nhân bản để bù thiếu.
- JSONL và báo cáo ghi nguyên tử từng file; dry-run chỉ ghi báo cáo. Không có xác minh chuyên gia hoặc hiệu lực bên ngoài trong pipeline này.
