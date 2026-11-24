# Legacy benchmark leakage — read-only audit

Source overlap không phải bằng chứng Adapter memorization. Seen-source vẫn có thể dùng đánh giá trong phạm vi đã công bố; không gọi đó là independent unseen-source evaluation.

63 distinct source records overlap; 126/150 câu bị ảnh hưởng; 181 train và 12 validation samples liên quan.

Seen-source: 126; unseen theo declared source IDs: 9; mixed: 13; negative không source: 15.

Exact question pairs: 0; near pairs: 0. NFC/casefold word 3-shingles Jaccard >=0.80; near is a review candidate, not semantic proof.

Full-source fingerprint matches: 198 benchmark-reference rows; metadata fingerprint mismatches: 0; unresolved lineage: 0.

Fingerprint match ở đây xác nhận dùng chung nguồn được resolve, không khẳng định trùng câu trả lời hay supporting quote.

## Theo văn bản

| Văn bản | Sources | Questions | Train | Val |
|---|---:|---:|---:|---:|
| 10/2016/TT-BGDĐT | 8 | 33 | 36 | 0 |
| 12/2022/NĐ-CP | 5 | 7 | 12 | 0 |
| 145/2020/NĐ-CP | 1 | 3 | 3 | 0 |
| 27/2023/QH15 | 7 | 26 | 23 | 0 |
| 43/2019/QH14 | 4 | 8 | 20 | 0 |
| 45/2019/QH14 | 23 | 39 | 61 | 7 |
| 74/2024/NĐ-CP | 2 | 2 | 3 | 0 |
| 81/2021/NĐ-CP | 2 | 6 | 11 | 0 |
| 91/2015/QH13 | 11 | 22 | 12 | 5 |

## Theo loại câu hỏi

| Loại | Questions tổng | Questions ảnh hưởng | Sources | Train | Val |
|---|---:|---:|---:|---:|---:|
| direct | 60 | 54 | 51 | 151 | 10 |
| negative | 30 | 14 | 18 | 51 | 2 |
| scenario | 60 | 58 | 49 | 147 | 7 |

Một source/sample có thể liên quan nhiều câu hỏi/loại nên không cộng các strata để suy tổng distinct. JSON đi kèm có đủ source→question→sample links, fingerprint matches và duplicate pairs để tái kiểm.

Giới hạn: chưa chứng nhận semantic paraphrase leakage hay hiệu lực pháp luật hiện hành; negative unanswerable không có source là hợp lệ. Không sửa/xóa benchmark v1.

## Đính chính phạm vi fingerprint

Bản này thay thế phần fingerprint của first-pass report. Generator v1 hash canonical JSON của chuỗi NFC.strip; evidence hash UTF-8 nguyên văn. Đối chiếu đúng contract: 2.158/2.158 train và 294/294 validation hợp lệ, 0 integrity mismatch. 2.452 raw-vs-JSON differences trong first pass là khác miền hash, không phải lỗi dataset. Giữ first pass nguyên vẹn để truy vết; không sử dụng trường mismatches ở đó như số lỗi.
