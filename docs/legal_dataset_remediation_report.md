# Khắc phục corpus pháp luật đến Task 5.3 — 26/10/2026

Đã thay dữ liệu nguồn của 15 văn bản bằng trích xuất từ tệp được công bố trên cổng chính thức, sửa parser/export/chunking và tái sinh benchmark 150 câu cùng SFT 2.500 mẫu. Các bản gốc được giữ theo thời điểm; chưa xây dựng corpus hợp nhất hay chứng nhận áp dụng pháp luật hiện hành.

| Chỉ tiêu | Trước sửa | Sau sửa |
|---|---:|---:|
| Văn bản trong phạm vi | 15 | 15 |
| Bản ghi Điều | 1.502 | 1,525 |
| Phụ lục không có cấu trúc Điều được xuất riêng | 0 | 20 |
| Chunk | 1.825 | 1,815 |
| Benchmark | 150 | 150 |
| SFT | 2.500 | 2,500 |
| Kiểm thử offline | 190 | 207 passed in 8.92s |

Số Điều sau sửa: 1.462 Điều thân + 45 Điều quy chế TT08/TT10 + 18 Điều hợp đồng/biểu mẫu NĐ145. Các Điều biểu mẫu không được dùng làm mẫu SFT về quy tắc pháp luật. 20 khối phụ lục gồm NĐ145 (6), NĐ74 (1), NĐ38 (1), TT10 (1), NĐ81 (10), QĐ2699 (1). Khối phụ lục NĐ145 cố ý giữ cả biểu mẫu, có thể trùng nội dung với phần chiếu Điều; source_record_id phân biệt rõ.

## Bốn lỗi nghiêm trọng

- TT08: bỏ bản nguồn bốn Điều viết sẵn; phục hồi 3 Điều Thông tư và 22 Điều Quy chế. Giới hạn đăng ký nằm ở khoản 4 Điều 7 Quy chế, có đúng 2/3 và 3/2; không còn mức 10/30 tín chỉ tự tạo. Văn bản đính chính 2684/BGDĐT-GDĐH được lưu bằng quan hệ riêng, không âm thầm sửa bản gốc.
- QĐ2699: phục hồi 4 Điều và 126 hàng phụ lục từ bản PDF Bộ Công Thương, có ghi trang cho từng hàng. Không gắn điều kiện thuê trọ vào Điều 1. Benchmark giá điện dẫn phụ lục mục 4.1 và Điều 1 về VAT.
- Luật Nhà ở, Điều 2: đủ khoản 1–24; nội dung Phần sở hữu được giữ trong khoản, không biến thành node PART.
- NĐ81, Điều 20: đủ khoản 1–11, phần cuối khoản 2 b, ngoại lệ và mức hỗ trợ. Full content và các khoản đều khớp đoạn nguồn có thứ tự.

## Các lỗi khác đã xử lý

Phụ lục thiếu được thu lại và xuất với record_type=annex. TT10 giữ 27 hàng vi phạm, đủ 7 cột và phần hàng 24 tiếp sang trang sau. Chuỗi ký tự bảng lương NĐ74 được đối chiếu với Word gốc rồi chỉ phục hồi khoảng trắng/hàng/cột. Bản HTML cổng nguồn lặp câu cuối Điều 5 NĐ74; bản Word và PDF trang 4 cho thấy chỉ một lần, bản làm việc theo Word.

Đã sửa lọc chữ ký xóa nhầm phụ lục khi bảng dài nằm trong ít dòng, nối thẻ br làm dính Chương II với tên chương, xử lý nhãn điểm a1/c1, tiêu đề và số Điều metadata sai. Dữ liệu có source_record_id, document_component_id, template_id khi phù hợp, URL, SHA-256 tệp gốc và raw, source_span và source_char_span. Hai script nhập dữ liệu cũ đã bị chặn để không ghi đè bằng literal/cache chưa xác minh.

## Nguồn và phạm vi

| Văn bản | Điều | Khối phụ lục riêng | Trạng thái khai báo có đối chiếu | Trang nguồn |
|---|---:|---:|---|---|
| 45/2019/QH14 | 220 | 0 | Hết hiệu lực một phần | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/139264) |
| 145/2020/NĐ-CP | 133 | 6 | Hết hiệu lực một phần | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/152668) |
| 12/2022/NĐ-CP | 64 | 0 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/153913) |
| 74/2024/NĐ-CP | 5 | 1 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/168670) |
| 38/2022/NĐ-CP | 5 | 1 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/154245) |
| 43/2019/QH14 | 115 | 0 | Còn hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/136042) |
| 34/2018/QH14 | 3 | 0 | Còn hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/137459) |
| 08/2021/TT-BGDĐT | 25 | 0 | Còn hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/147704) |
| 10/2016/TT-BGDĐT | 26 | 1 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/106917) |
| 81/2021/NĐ-CP | 33 | 10 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/149789) |
| 97/2023/NĐ-CP | 3 | 0 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/167499) |
| 91/2015/QH13 | 689 | 0 | Còn hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/95942) |
| 27/2023/QH15 | 198 | 0 | Hết hiệu lực một phần | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/169032) |
| 25/2018/TT-BCT | 2 | 0 | Hết hiệu lực | [Nguồn](https://vbpl.vn/van-ban/chi-tiet/132200) |
| 2699/QĐ-BCT | 4 | 1 | Biểu giá đã được thay thế | [Nguồn](https://vbpl.vn/TW/Pages/vbpq-toanvan.aspx?ItemID=169729) |

Nguồn HTML được kiểm tra bảo toàn ký tự không phải khoảng trắng theo thứ tự. DOC được chuyển bằng textutil trên macOS và đọc XML; bảng chỉ phục hồi khi chuỗi ký tự khớp hoàn toàn. TT08/TT10 dùng lớp chữ PDF; nội dung chạy trang bị loại có nhật ký. QĐ2699 là chép đối chiếu bằng mắt của agent từ PDF scan, chưa có nhập kép/chuyên gia độc lập. Tệp do cổng chính thức lưu trữ có thể chứa watermark bên thứ ba; không khẳng định đã xác thực chữ ký số hoặc xuất xứ biên tập từ hosting/hash.

## Kiểm định và tái lập

validate_official_corpus.py kiểm tra hash tệp nguồn bất biến, raw đã trích xuất, từng đoạn nguồn của 1.545 bản ghi Điều/phụ lục và toàn bộ 1,815 chunk. Chuỗi chunk liên tiếp phải phủ đầy đủ nội dung, đúng thứ tự và không thêm/xóa ký tự ngoài chuẩn hóa khoảng trắng đầu/cuối. Không có danh sách ngoại lệ cho ba Điều dài như kiểm thử cũ. Token thực đo bằng BAAI/bge-m3: trung bình 341.4, lớn nhất 800, không dùng ước lượng trong export chính thức.

Benchmark giữ 50 câu/domain, 20 direct + 20 scenario + 10 negative/domain; mọi câu giữ needs_review. SFT dùng seed 42, đủ 2.500 mẫu, validator đọc lại đạt 2.500/2.500; source_status.legal_validity vẫn là not_independently_verified. Không mặc định mỗi văn bản đều phải góp mẫu, không nhân bản để bù số lượng.

```sh
python data_pipeline/utils/rebuild_verified_corpus.py --promote
python data_pipeline/utils/remediate_corpus.py
python data_pipeline/utils/export_chunks.py
python data_pipeline/utils/validate_official_corpus.py
python data_pipeline/utils/refresh_benchmark_sources.py
python tests/benchmarks/generate_benchmark_150.py
python -m tests.benchmarks.audit_benchmark_150
python llm_finetuning_serving/data_processing/create_sft_dataset.py --strict
python llm_finetuning_serving/data_processing/validate_sft_dataset.py --strict
python data_pipeline/src/analyze_chunk_token_distribution.py
python -m pytest tests --ignore=tests/test_llm_connection.py --ignore=tests/test_database_health.py -q
```

Tệp nguồn đã tải nằm trong data_pipeline/data/audit/remediation_20261026/official; yêu cầu requests, BeautifulSoup, PyMuPDF và tokenizer trong data_pipeline/requirements.txt. textutil cần macOS. Không dùng OCR làm bản xác nhận nguồn tự động.

## Đối chiếu 37 phát hiện ban đầu

FIXED_TECHNICAL_SCOPE là đã sửa lỗi trong corpus/pipeline bằng chứng kèm theo; không phải chuyên gia xác nhận luật. MITIGATED_SNAPSHOT_ONLY là đã sửa trạng thái, quan hệ phiên bản và chặn nhãn current-law; chưa hoàn tất hợp nhất, điều khoản chuyển tiếp hoặc lọc RAG theo ngày.

| Phát hiện | Mức | Kết quả |
|---|---|---|
| LSA-001 | CRITICAL | FIXED_TECHNICAL_SCOPE |
| LSA-002 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-003 | CRITICAL | FIXED_TECHNICAL_SCOPE |
| LSA-004 | CRITICAL | FIXED_TECHNICAL_SCOPE |
| LSA-005 | CRITICAL | FIXED_TECHNICAL_SCOPE |
| LSA-006 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-007 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-008 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-009 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-010 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-011 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-012 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-013 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-014 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-015 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-016 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-017 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-018 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-019 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-020 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-021 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-022 | HIGH | MITIGATED_SNAPSHOT_ONLY |
| LSA-023 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-024 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-025 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-026 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-027 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-028 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-029 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-030 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-031 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-032 | MEDIUM | MITIGATED_SNAPSHOT_ONLY |
| LSA-033 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-034 | MEDIUM | FIXED_TECHNICAL_SCOPE |
| LSA-035 | HIGH | FIXED_TECHNICAL_SCOPE |
| LSA-036 | LOW | FIXED_TECHNICAL_SCOPE |
| LSA-037 | LOW | FIXED_TECHNICAL_SCOPE |

## Bảo toàn và giới hạn còn lại

Bản trước sửa: baseline_before_fixes.tar.gz, đã đọc lại và kiểm hash đủ 158 tệp. Hash archive: `8a585c7be0ac297fcd346edb2cf32ef8d4b72be9e9137c9b2a63cc890f3041b9`. Audit cũ và 37 phát hiện được giữ nguyên; before_after_hashes.json ghi thay đổi chủ động, remediation_manifest.json ghi hash đầu ra mới. Chứng cứ trước sửa không bị viết lại để giả lập lịch sử tải.

Kết quả 207 passed in 8.92s không đồng nghĩa đúng pháp luật 100%. Cần thẩm định pháp lý độc lập và nhập kép bản scan QĐ2699 trước chứng nhận nghiên cứu về độ chính xác pháp lý; phải kiểm tra chuỗi sửa đổi/chuyển tiếp và luật mới trước dùng tư vấn hiện hành. Riêng Luật34 có khác biệt giữa nhãn còn hiệu lực của cổng và quan hệ thay khung Luật125; hệ thống giữ hai chứng cứ và không xác nhận tự động. Công việc hoàn thành trong phạm vi tái dựng dữ liệu, benchmark và script SFT đến 5.3; không thực hiện train, chia tập 5.5 hoặc nạp/deploy hệ thống.
