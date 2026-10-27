# Kiểm tra cây cấu trúc pháp luật — 26/10/2026

Đây là kiểm tra cấu trúc nội bộ. Vocabulary Recall chỉ đo tập từ, không chứng minh thứ tự, số lần xuất hiện, tính đúng pháp luật hay hiệu lực hiện tại. Kiểm tra đoạn nguồn có thứ tự và hash nằm ở `data_pipeline/data/audit/remediation_20261026/validation.json`.

## Đối chiếu từ vựng

| STT | Tệp | Lĩnh vực | Từ nguồn | Từ tái dựng | Recall | Từ thiếu | Kết quả |
|---|---|---|---|---|---|---|---|
| 1 | `08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt` | `education` | 9,019 | 9,019 | **100.0%** | 0 | **PASS** |
| 2 | `10_2016_TT_BGDDT_Quy_Che_HSSV.txt` | `education` | 7,913 | 7,913 | **100.0%** | 0 | **PASS** |
| 3 | `34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt` | `education` | 16,885 | 16,885 | **100.0%** | 0 | **PASS** |
| 4 | `43_2019_QH14_Luat_Giao_Duc.txt` | `education` | 22,124 | 22,124 | **100.0%** | 0 | **PASS** |
| 5 | `81_2021_ND_CP_Hoc_Phi.txt` | `education` | 21,060 | 21,060 | **100.0%** | 0 | **PASS** |
| 6 | `97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt` | `education` | 2,483 | 2,483 | **100.0%** | 0 | **PASS** |
| 7 | `25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt` | `housing` | 1,213 | 1,213 | **100.0%** | 0 | **PASS** |
| 8 | `2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt` | `housing` | 1,311 | 1,311 | **100.0%** | 0 | **PASS** |
| 9 | `27_2023_QH15_Luat_Nha_O.txt` | `housing` | 75,506 | 75,506 | **100.0%** | 0 | **PASS** |
| 10 | `91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt` | `housing` | 81,968 | 81,968 | **100.0%** | 0 | **PASS** |
| 11 | `12_2022_ND_CP_Xu_Phat_Lao_Dong.txt` | `labor` | 39,600 | 39,600 | **100.0%** | 0 | **PASS** |
| 12 | `145_2020_ND_CP_Huong_Dan_BLLD.txt` | `labor` | 49,925 | 49,925 | **100.0%** | 0 | **PASS** |
| 13 | `38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt` | `labor` | 2,470 | 2,470 | **100.0%** | 0 | **PASS** |
| 14 | `45_2019_QH14_Bo_Luat_Lao_Dong.txt` | `labor` | 41,537 | 41,537 | **100.0%** | 0 | **PASS** |
| 15 | `74_2024_ND_CP_Luong_Toi_Thieu.txt` | `labor` | 2,651 | 2,651 | **100.0%** | 0 | **PASS** |

Số văn bản vượt kiểm tra từ vựng: 15/15. Đây là kết quả đo, không phải chứng nhận nội dung.

## Dải Điều

| STT | Tệp | Dải Điều thân | Điều thân | Điều đính kèm | Trùng | Khuyết | Kết quả |
|---|---|---|---|---|---|---|---|
| 1 | `08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt` | Điều 1..3 | 3 | 22 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 2 | `10_2016_TT_BGDDT_Quy_Che_HSSV.txt` | Điều 1..3 | 3 | 23 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 3 | `34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt` | Điều 1..3 | 3 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 4 | `43_2019_QH14_Luat_Giao_Duc.txt` | Điều 1..115 | 115 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 5 | `81_2021_ND_CP_Hoc_Phi.txt` | Điều 1..33 | 33 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 6 | `97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt` | Điều 1..3 | 3 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 7 | `25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt` | Điều 1..2 | 2 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 8 | `2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt` | Điều 1..4 | 4 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 9 | `27_2023_QH15_Luat_Nha_O.txt` | Điều 1..198 | 198 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 10 | `91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt` | Điều 1..689 | 689 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 11 | `12_2022_ND_CP_Xu_Phat_Lao_Dong.txt` | Điều 1..64 | 64 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 12 | `145_2020_ND_CP_Huong_Dan_BLLD.txt` | Điều 1..115 | 115 | 18 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 13 | `38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt` | Điều 1..5 | 5 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 14 | `45_2019_QH14_Bo_Luat_Lao_Dong.txt` | Điều 1..220 | 220 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |
| 15 | `74_2024_ND_CP_Luong_Toi_Thieu.txt` | Điều 1..5 | 5 | 0 | 0 (Không trùng) | 0 (Liên tục) | **PASS** |

TT08 gồm 3 Điều của Thông tư và 22 Điều của Quy chế. TT10 gồm 3 Điều của Thông tư và 23 Điều của Quy chế, cùng phụ lục kỷ luật riêng. Các Điều của hợp đồng/biểu mẫu NĐ145 được phân biệt bằng component/template ID; không coi chúng là các Điều thân trùng nhau.

## Quan hệ trong cây

| STT | Tệp | Lĩnh vực | Node | ID duy nhất | Lỗi | Kết quả |
|---|---|---|---|---|---|---|
| 1 | `08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt` | `education` | 240 | 240 | 0 | **PASS** |
| 2 | `10_2016_TT_BGDDT_Quy_Che_HSSV.txt` | `education` | 174 | 174 | 0 | **PASS** |
| 3 | `34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt` | `education` | 200 | 200 | 0 | **PASS** |
| 4 | `43_2019_QH14_Luat_Giao_Duc.txt` | `education` | 620 | 620 | 0 | **PASS** |
| 5 | `81_2021_ND_CP_Hoc_Phi.txt` | `education` | 266 | 266 | 0 | **PASS** |
| 6 | `97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt` | `education` | 25 | 25 | 0 | **PASS** |
| 7 | `25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt` | `housing` | 11 | 11 | 0 | **PASS** |
| 8 | `2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt` | `housing` | 6 | 6 | 0 | **PASS** |
| 9 | `27_2023_QH15_Luat_Nha_O.txt` | `housing` | 1,637 | 1,637 | 0 | **PASS** |
| 10 | `91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt` | `housing` | 2,515 | 2,515 | 0 | **PASS** |
| 11 | `12_2022_ND_CP_Xu_Phat_Lao_Dong.txt` | `labor` | 973 | 973 | 0 | **PASS** |
| 12 | `145_2020_ND_CP_Huong_Dan_BLLD.txt` | `labor` | 990 | 990 | 0 | **PASS** |
| 13 | `38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt` | `labor` | 29 | 29 | 0 | **PASS** |
| 14 | `45_2019_QH14_Bo_Luat_Lao_Dong.txt` | `labor` | 1,189 | 1,189 | 0 | **PASS** |
| 15 | `74_2024_ND_CP_Luong_Toi_Thieu.txt` | `labor` | 29 | 29 | 0 | **PASS** |

Số văn bản vượt kiểm tra quan hệ cây: 15/15. Không suy ra độ tin cậy tuyệt đối hoặc mô hình không ảo giác từ kết quả này. Các bản ghi giữ source_content và source_span thay cho việc tái dựng lại câu chữ pháp luật từ cây. Phụ lục không có Điều nằm trong parsed_legal_supplements.jsonl. Corpus chứa bản gốc lịch sử, chưa hợp nhất và chưa được chuyên gia pháp lý độc lập chứng nhận.
