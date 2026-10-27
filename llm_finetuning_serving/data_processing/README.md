# Task 5.3 — Sinh SFT từ corpus pháp luật

`create_sft_dataset.py` chạy bằng thư viện chuẩn Python, không cần API key hoặc
các gói huấn luyện. Đầu ra gốc là `sft_dataset.jsonl`: mỗi dòng có `instruction`,
`input`, `output`, `metadata`. `output` luôn có Kết luận, Căn cứ pháp lý và Lời
khuyên thực tiễn. Không có bước gọi LLM hoặc tạo lời diễn giải tự do.

Từ thư mục gốc repository:

```sh
python3 llm_finetuning_serving/data_processing/create_sft_dataset.py --strict --dry-run --report /tmp/legal_sft_dry_run.md
python3 llm_finetuning_serving/data_processing/create_sft_dataset.py --strict --target-count 2500 --seed 42
python3 llm_finetuning_serving/data_processing/validate_sft_dataset.py --strict
```

Các đường dẫn mặc định được tính theo vị trí script. Có thể gọi script bằng
đường dẫn tuyệt đối từ thư mục khác. Các đường dẫn được truyền qua CLI được giải
theo thư mục làm việc của người gọi. Dùng `--help` để xem `--input`, `--output`,
`--report`, `--metadata`, `--domain`, `--target-count`, `--seed`, `--strict`, `--dry-run`.
`--dry-run` vẫn kiểm định toàn bộ mẫu dự kiến và ghi báo cáo, giữ file JSONL cũ.
Tập dữ liệu hoặc báo cáo không được ghi đè lên input/metadata hoặc lên nhau.

Schema thực tế đã kiểm tra:

| Nguồn Task 3.4 / danh mục | Trường SFT / cách dùng |
|---|---|
| `record_id` | `source_record_id`; khi thiếu tạo SHA-256 ổn định, ghi `pipeline_generated` |
| `law_id` | Số hiệu văn bản, giữ trong `law_id` và `law_number` |
| `law_name` | Tên văn bản trong trích dẫn; không ghi đè bằng tên danh mục |
| `law_metadata.document_number` | Khóa nối chính xác với `law_id` |
| `law_metadata.id` | `catalog_id`, mã nội bộ khác với số hiệu |
| `article_number`, `article_title` | Số Điều, phạm vi quy định; đối chiếu dòng tiêu đề nguồn |
| `full_content` | Toàn Điều trong input, hash riêng của nội dung để truy vết |
| `clauses[].clause_number/content` | Khoản được đối chiếu với vị trí có nhãn thật trong toàn Điều |
| `clauses[].points[].point_number/content` | Điểm chỉ được dùng khi có nhãn và nội dung khớp nguồn |
| `is_annex`, `annex_title` | Phân biệt Điều trong văn bản và Điều trong quy chế/phụ lục |
| `domain` | Giữ `education/labor/housing` của nguồn, không dùng nhãn domain khác của benchmark |
| `status`, ngày trong danh mục | Nhãn/ngày khai báo từ corpus, không phải kết quả xác minh hiệu lực |

Một đơn vị quy định sinh một mẫu với một mục tiêu học tập. Chỉ chọn nhiệm vụ
quyền, trách nhiệm, điều kiện, ngoại lệ hoặc đối chiếu tài liệu khi có dấu hiệu
trong nguồn; còn lại hỏi trực tiếp nội dung quy định. Toàn Điều và các dẫn chiếu
được giữ trong input; câu trả lời giữ nguyên phần dẫn và đoạn quy định được hỏi.
Không tự đặt mức phạt, thời hạn, thủ tục hoặc dữ kiện cá nhân.

Parser nguồn đã được sửa và tái dựng ngày 26/10/2026; SFT vẫn loại bản ghi thiếu ranh giới tiêu đề/nội dung,
Điều sửa đổi lồng nhau, khoản/điểm không khớp hoặc căn cứ không đủ xác định.
Không cắt quy định thành các câu rời để đạt mục tiêu số lượng.
Khử trùng trên nội dung căn cứ trước khi lấy mẫu; chọn luân phiên các nhóm
(lĩnh vực, loại instruction) bằng seed, xuất ít hơn mục tiêu nếu không đủ.

Validator có thể chạy độc lập trên JSONL đã lưu. Nó giải tham chiếu tới nguồn,
kiểm tra cấu trúc, toàn bộ metadata, ID ổn định, quote và cả ba phần trả lời với
template được cho phép; không coi regex trích dẫn là bằng chứng hỗ trợ ngữ nghĩa.
Để kiểm định lời diễn giải do LLM hoặc con người viết, cần validator khác và
thẩm định nội dung. Kiểm tra exact token và Jaccard shingle 5 từ ≥ 0,85 chỉ là
khử trùng từ vựng, chưa thay thế đánh giá ngữ nghĩa.

Corpus mặc định bắt buộc vượt kiểm tra SHA-256 artifact/raw và source_span bằng validate_official_corpus.py trước khi sinh/kiểm định. Các bản ghi giữ URL tệp chính thức, hash, component và phạm vi thời gian. Phụ lục biểu mẫu NĐ145 không được dùng làm quy tắc SFT.

Trạng thái nguồn được tách riêng:

- `corpus_presence=present`: có trong nguồn đã đọc.
- `citation_match=matches_corpus`: liên kết và nội dung khớp bản nguồn.
- `legal_validity=not_independently_verified`: chưa xác minh độc lập tính xác
  thực, chuỗi sửa đổi, hiệu lực hoặc việc áp dụng ở một ngày cụ thể.

Xem [báo cáo tự sinh](sft_dataset_report.md) để biết số liệu, lý do loại,
phân bố, cấu hình và SHA-256 của lần chạy. Xem
[biên bản kiểm tra mẫu](sft_dataset_review.md) cho kết quả đối chiếu mẫu thực tế.
Chưa coi dữ liệu là tư vấn pháp luật được chuyên gia duyệt. Trước fine-tuning
cần kiểm duyệt nguồn/nội dung, chọn tokenizer và độ dài ngữ cảnh, chia tập theo
nguồn để đánh giá rò rỉ; pipeline này chưa thực hiện các bước đó.

Chạy kiểm thử bằng môi trường có `pytest` và `jsonschema`:

```sh
python -m pytest tests/test_sft_dataset.py tests/test_jsonl_export.py tests/test_statutory_parser.py tests/test_benchmark_schema.py -q
```

Script sinh dữ liệu dùng được với `python3` hiện có. Trong workspace này,
`python` là môi trường Anaconda đã có pytest; `python3` Homebrew chưa có pytest.
