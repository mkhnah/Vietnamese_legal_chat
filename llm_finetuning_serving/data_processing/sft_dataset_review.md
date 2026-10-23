# Biên bản kiểm tra mẫu SFT — Task 5.3

Ngày kiểm tra: 23/10/2026, Asia/Ho_Chi_Minh. Đối chiếu kỹ thuật và đọc mẫu bởi tác nhân triển khai; không phải thẩm định của chuyên gia pháp luật.

- Dataset SHA-256: `a48c07f8b5fc28640323f55d620ef69977bc8eb99950e3edfae17e09a27c5869`.
- Corpus SHA-256: `aa295500c0e33266e33abd2df35635c0c5ceb13a7da0b112d08cc00fa9fe2379`.
- Generator SHA-256: `6e2c49049fc91f29882a8c453c3ca0ceca38e65904979f3ba17b22446f1d591b`.
- Chọn ngẫu nhiên với seed 53: một mẫu từ mỗi nhóm (domain, instruction_type), 18 mẫu; thêm các trường hợp không có khoản và nguồn cần chú ý nếu có trong tập được chọn.
- Đối chiếu trực tiếp với JSON nguồn gốc theo record_id, số hiệu, số Điều, số khoản/điểm và nội dung tương ứng; xác nhận phần dẫn vẫn có trong toàn Điều. Đọc phần kết luận/căn cứ/lời khuyên để kiểm tra phạm vi và phân biệt đề xuất với nghĩa vụ.

## Kết quả kiểm thử và chạy thật

```sh
python -m pytest tests/test_sft_dataset.py tests/test_jsonl_export.py tests/test_statutory_parser.py tests/test_benchmark_schema.py -q
```

Kết quả: **124 passed in 2.08s**; gồm 61 test SFT mới và 63 test hồi quy sẵn có. Không sửa test cũ. Đây là nhóm test liên quan; không chạy test kết nối API/DB hoặc tải mô hình.

```sh
python3 llm_finetuning_serving/data_processing/create_sft_dataset.py --strict --dry-run --report /tmp/legal_sft_dry_run.md
python3 llm_finetuning_serving/data_processing/create_sft_dataset.py --strict
python3 llm_finetuning_serving/data_processing/validate_sft_dataset.py --strict
```

- Dry-run: 4.786 mẫu đủ chuẩn khác biệt, chọn 2.500, thiếu hụt 0; không ghi JSONL.
- Chạy thật: 2.500 mẫu được ghi, validator độc lập đọc lại đạt 2.500/2.500, không lỗi.
- Chạy lại toàn corpus với cùng seed 42: SHA-256 dataset và báo cáo giống hệt. Kiểm tra bằng so sánh hash byte thực tế trước và sau lần chạy.
- Báo cáo SHA-256: `d41fd4c7aaf3acaffe224d89049c9a06e6ab6a45f1c5b471054c5b61d73605ae`.
- Trong workspace, python3 Homebrew không có pytest; dùng python Anaconda đã cài pytest để chạy test. Pipeline/validator vẫn chạy bằng python3, không cài thêm dependency.

## Các mẫu được đối chiếu

| Dòng JSONL | Sample ID | Lĩnh vực / nhiệm vụ | Căn cứ trong corpus | Cách chọn | Kết quả |
|---:|---|---|---|---|---|
| 1609 | `sft_9ea8522c863112289baf98e3` | education / conditions | 81/2021/NĐ-CP, Điều 15, khoản 12 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 2178 | `sft_bdf9baed3756c75575fe5218` | education / direct | 43/2019/QH14, Điều 53, khoản 3 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1900 | `sft_5dc4ec0148eaaae480dae7b3` | education / exceptions | 43/2019/QH14, Điều 114, khoản 2 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 992 | `sft_33815ee7430c51dad16f894a` | education / practical_checklist | 10/2016/TT-BGDĐT, Điều 10, khoản 1, điểm b (quy chế/phụ lục theo nhãn corpus) | ngẫu nhiên theo nhóm | Khớp nguồn |
| 2152 | `sft_333fd8eb1164b0aaf7f28ef2` | education / responsibilities | 81/2021/NĐ-CP, Điều 12, khoản 4 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 2107 | `sft_c78d2a3e88d1f02f3f70d421` | education / rights | 43/2019/QH14, Điều 83, khoản 1 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1227 | `sft_921ea735e348976bcf81500a` | housing / conditions | 91/2015/QH13, Điều 439, khoản 1 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 2445 | `sft_6abb5bf14c0516dd50f21cd9` | housing / direct | 27/2023/QH15, Điều 33, khoản 1, điểm đ | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1856 | `sft_0e42ae69f1f9647bb2f4cee5` | housing / exceptions | 91/2015/QH13, Điều 145, khoản 1 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1687 | `sft_c962e7bf3358282267678873` | housing / practical_checklist | 27/2023/QH15, Điều 198, khoản 5, điểm e | ngẫu nhiên theo nhóm | Khớp nguồn |
| 937 | `sft_bd01a894e09d7e1b86fca8b5` | housing / responsibilities | 27/2023/QH15, Điều 21, khoản 2, điểm d | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1978 | `sft_03c8d9d76ca7c37e50b7b45e` | housing / rights | 91/2015/QH13, Điều 270, khoản 2 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1232 | `sft_af5d31b010ad9c712b8d146f` | labor / conditions | 145/2020/NĐ-CP, Điều 28, khoản 4, điểm b | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1816 | `sft_a4bfd45dde292a34b87f1291` | labor / direct | 12/2022/NĐ-CP, Điều 27, khoản 2 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 110 | `sft_efa3f4de2ad4e0c7bfcdb857` | labor / exceptions | 12/2022/NĐ-CP, Điều 6, khoản 3, điểm g | ngẫu nhiên theo nhóm | Khớp nguồn |
| 241 | `sft_3cf0e5d463d15bd137b1bb68` | labor / practical_checklist | 12/2022/NĐ-CP, Điều 7, khoản 5, điểm d | ngẫu nhiên theo nhóm | Khớp nguồn |
| 780 | `sft_8adb9c28b152ba8579dbf825` | labor / responsibilities | 145/2020/NĐ-CP, Điều 35, khoản 2 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1676 | `sft_6df56665031ffdbe5e4199d3` | labor / rights | 12/2022/NĐ-CP, Điều 53, khoản 2 | ngẫu nhiên theo nhóm | Khớp nguồn |
| 1980 | `sft_ee178d13696821e1fbd2d153` | housing / exceptions | 91/2015/QH13, Điều 259 | bổ sung: không có khoản | Khớp nguồn |
| 573 | `sft_d3be7c2e44983e5f042139c8` | education / direct | 08/2021/TT-BGDĐT, Điều 10, khoản 1 | bổ sung: nguồn TT 08 rút gọn | Khớp nguồn |
| 1552 | `sft_d89b240b6edde4a3e7e91370` | housing / direct | 2699/QĐ-BCT, Điều 2, khoản 1 | bổ sung: nguồn QĐ 2699 trong corpus | Khớp nguồn |

Tổng đối chiếu: 21 lượt chọn, 21 mẫu khác nhau.

## Nhận xét khi đọc mẫu

- Phần dẫn được giữ trong các mẫu tách điểm, chẳng hạn NĐ 12 Điều 6 khoản 3 điểm g: quy tắc phạt tổ chức gấp 02 lần đi cùng ngoại lệ điều ước, không chỉ trích riêng tên chủ thể.
- Điều 114 khoản 2 Luật Giáo dục giữ ngoại lệ dẫn chiếu Điều 115; không biến đoạn về hiệu lực trong snapshot thành xác nhận pháp luật tại ngày kiểm tra.
- Thời hạn 06 tháng trong BLDS Điều 270 khoản 2 và 07 ngày làm việc trong NĐ 145 Điều 28 khoản 4 điểm b có trong đúng đoạn nguồn được dẫn; không do template tự đặt.
- Nghĩa vụ/quyền được nêu trong phạm vi quy định và chưa có vụ việc cụ thể. Những dẫn chiếu ngoài đoạn trích chỉ được giữ nguyên, chưa được giải quyết hoặc áp dụng tổng hợp.
- Kiểm tra mẫu đã phát hiện và sửa các nhãn nhiệm vụ sai do cụm “tạo điều kiện”, “được trừ khi”, “không có quyền” và định nghĩa đối tượng nghĩa vụ; mỗi lỗi có regression test. Các nhãn còn lại vẫn cần người đọc pháp lý đánh giá.
- Nguồn TT 08/2021 và QĐ 2699 có cảnh báo rút gọn/khác kết cấu trong audit có sẵn. Mẫu chỉ diễn đạt bản corpus, chưa xác nhận bản công bố chính thức; cần kiểm duyệt hoặc loại khỏi tập huấn luyện trước khi dùng tư vấn thực tế.
- Các nguồn toàn Bộ luật Dân sự có domain housing do schema corpus, bao gồm nội dung ngoài thuê nhà (ví dụ quốc tịch/thừa kế). Pipeline giữ nhãn gốc; domain này không chứng minh mọi mẫu thuộc chủ đề thuê trọ.
- Khớp 21 mẫu trong bảng không chứng minh 2.500 mẫu đúng pháp luật. Chưa thẩm định chuyên gia, kiểm tra hiệu lực hiện hành, đánh giá ngữ nghĩa toàn tập hoặc huấn luyện mô hình.
