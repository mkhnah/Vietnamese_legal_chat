# Báo cáo sinh dữ liệu SFT — Task 5.3

Sinh bằng template trích xuất xác định; không gọi LLM/API. Phạm vi là bản chụp corpus, chưa chứng nhận pháp luật hiện hành.

## Kết quả chạy

| Chỉ tiêu | Số lượng |
|---|---:|
| Dòng nguồn đã đọc | 1502 |
| Bản ghi nguồn hợp lệ, duy nhất | 1213 |
| Bản ghi nguồn bị loại | 289 |
| Đơn vị quy định đã xét | 5176 |
| Đơn vị không đủ chất lượng/độ dài | 376 |
| Tổng mẫu đã sinh | 4800 |
| Mẫu bị validator loại | 0 |
| Mẫu trùng bị loại | 14 |
| Mẫu hợp lệ duy nhất trước giới hạn mục tiêu | 4786 |
| Mẫu hợp lệ không chọn do giới hạn mục tiêu | 2286 |
| Mẫu được chọn | 2500 |
| Thiếu hụt so với mục tiêu | 0 |
| Mẫu có căn cứ xác định | 2500 |
| Mẫu xác minh độc lập hiệu lực pháp luật | 0 |

Tỷ lệ căn cứ xác định: 2500/2500 = 100%. Đây là đối chiếu corpus, không phải xác nhận tính xác thực nguồn hoặc hiệu lực.

Kiểm định đọc lại JSONL: {"total": 2500, "valid": 2500, "errors": [], "success": true}

## Lý do loại

- Nguồn: `{"amendment_requires_review": 14, "invalid_clause": 1, "no_separate_article_body": 274}`
- Đơn vị: `{"insufficient_or_long_evidence": 376}`
- Mẫu: `{}`
- Trùng: `{"duplicate_exact": 10, "duplicate_near": 4}`

## Phân bố theo lĩnh vực

| Nhóm | Số mẫu |
|---|---:|
| education | 386 |
| housing | 1254 |
| labor | 860 |

## Phân bố theo văn bản (số hiệu)

| Nhóm | Số mẫu |
|---|---:|
| 08/2021/TT-BGDĐT | 1 |
| 10/2016/TT-BGDĐT | 72 |
| 12/2022/NĐ-CP | 215 |
| 145/2020/NĐ-CP | 271 |
| 2699/QĐ-BCT | 1 |
| 27/2023/QH15 | 477 |
| 34/2018/QH14 | 3 |
| 43/2019/QH14 | 221 |
| 45/2019/QH14 | 372 |
| 74/2024/NĐ-CP | 2 |
| 81/2021/NĐ-CP | 86 |
| 91/2015/QH13 | 776 |
| 97/2023/NĐ-CP | 3 |

## Phân bố theo loại instruction

| Nhóm | Số mẫu |
|---|---:|
| conditions | 550 |
| direct | 738 |
| exceptions | 307 |
| practical_checklist | 84 |
| responsibilities | 407 |
| rights | 414 |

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
  "generator_version": "1.0",
  "max_evidence_words": 160,
  "near_duplicate_threshold": 0.85,
  "input_sha256": "aa295500c0e33266e33abd2df35635c0c5ceb13a7da0b112d08cc00fa9fe2379",
  "metadata_sha256": "fb455aeb2594beacc9e30facafe9879e2dd3944abc69b999b4ce93d9d8a40481",
  "generator_sha256": "6e2c49049fc91f29882a8c453c3ca0ceca38e65904979f3ba17b22446f1d591b",
  "dataset_sha256": "a48c07f8b5fc28640323f55d620ef69977bc8eb99950e3edfae17e09a27c5869"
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
- Các tài liệu audit sẵn có ghi nhận nguồn rút gọn/khác kết cấu, đặc biệt TT 08/2021 và bảng giá điện. Khớp corpus không chứng minh nguồn đúng bản công bố chính thức.
- strict bổ sung đối chiếu tiêu đề Điều và schema/NFC chuẩn. Các kiểm tra căn cứ/không thêm quy phạm áp dụng cả khi không bật strict.
- Chọn ngẫu nhiên có seed trong các nhóm (lĩnh vực, loại instruction), lần lượt lấy mỗi nhóm để hạn chế một văn bản lớn lấn át. Không nhân bản để bù thiếu.
- JSONL và báo cáo ghi nguyên tử từng file; dry-run chỉ ghi báo cáo. Không có xác minh chuyên gia hoặc hiệu lực bên ngoài trong pipeline này.
