# 📑 BÁO CÁO KIỂM TOÁN CHẤT LƯỢNG TIỀN XỬ LÝ VĂN BẢN (PREPROCESSING QUALITY AUDIT - TASK 3.1)

**Đề tài:** Hệ thống Chatbot Tư vấn Pháp luật Việt Nam cho Sinh viên & Người mới đi làm  
**Thời điểm thẩm định:** 2026-10-08  
**Phương pháp:** Chuẩn hóa Unicode NFC, loại bỏ ký tự điều khiển ẩn & xử lý Hard Wrap bảo toàn cấu trúc giải phẫu pháp luật.  

---

## 1. TỔNG QUAN KẾT QUẢ KIỂM TOÁN

| Chỉ số kiểm toán | Giá trị thực tế | Tiêu chuẩn chất lượng | Trạng thái |
| :--- | :---: | :---: | :---: |
| **Tổng số văn bản đã tiền xử lý** | **15/15 văn bản** | 15 văn bản | 100% PASS ✅ |
| **Chuẩn hóa Unicode** | **100% NFC** | `unicodedata.is_normalized('NFC')` | 100% PASS ✅ |
| **Loại bỏ ký tự `\\r`, `\\x0c`, `\\xa0`** | **0 ký tự tồn dư** | 0 ký tự | 100% PASS ✅ |
| **Lỗi Mojibake / Font Encoding** | **0 lỗi** | 0 lỗi | 100% PASS ✅ |
| **Bảo toàn số lượng Điều luật** | **1503 Điều (100% khớp raw)** | Tỷ lệ hao hụt = 0% | 100% PASS ✅ |
| **Bảo toàn số lượng Khoản** | **4405 Khoản (100% khớp raw)** | Tỷ lệ hao hụt = 0% | 100% PASS ✅ |
| **Bảo toàn số lượng Điểm** | **2675 Điểm (100% khớp raw)** | Tỷ lệ hao hụt = 0% | 100% PASS ✅ |
| **Tổng số dòng ngắt sai (hard wrap) đã gộp** | **2,200 dòng thừa** | Tối ưu hóa mạch văn bản | HOÀN TẤT ✅ |
| **Tỷ lệ văn bản đạt chuẩn (PASS Rate)** | **15/15 (100.0%)** | 100% | **ĐẠT CHUẨN NCKH** |

---

## 2. BẢNG CHI TIẾT 15 VĂN BẢN SAU TIỀN XỬ LÝ

| STT | Số hiệu | Tên văn bản | Lĩnh vực | Số Điều | Số Khoản | Số Điểm | Dòng thô ➔ Gọn | Giảm dòng | Kết quả |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 01 | `45/2019/QH14` | Bộ luật Lao động 2019 | `labor` | 222 | 646 | 287 | 1,405 ➔ 1,330 | -75 | PASS ✅ |
| 02 | `145/2020/NĐ-CP` | Nghị định 145/2020/NĐ-CP quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động | `labor` | 133 | 444 | 400 | 2,543 ➔ 1,649 | -894 | PASS ✅ |
| 03 | `12/2022/NĐ-CP` | Nghị định 12/2022/NĐ-CP quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng | `labor` | 64 | 334 | 565 | 1,067 ➔ 1,036 | -31 | PASS ✅ |
| 04 | `74/2024/NĐ-CP` | Nghị định 74/2024/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | `labor` | 5 | 12 | 10 | 66 ➔ 48 | -18 | PASS ✅ |
| 05 | `38/2022/NĐ-CP` | Nghị định 38/2022/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | `labor` | 5 | 16 | 10 | 157 ➔ 138 | -19 | PASS ✅ |
| 06 | `43/2019/QH14` | Luật Giáo dục 2019 | `education` | 115 | 328 | 150 | 755 ➔ 685 | -70 | PASS ✅ |
| 07 | `34/2018/QH14` | Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học | `education` | 3 | 187 | 157 | 460 ➔ 430 | -30 | PASS ✅ |
| 08 | `08/2021/TT-BGDĐT` | Thông tư 08/2021/TT-BGDĐT ban hành Quy chế đào tạo trình độ đại học | `education` | 4 | 6 | 8 | 47 ➔ 45 | -2 | PASS ✅ |
| 09 | `10/2016/TT-BGDĐT` | Thông tư 10/2016/TT-BGDĐT ban hành Quy chế công tác học sinh, sinh viên đối với ngành đào tạo giáo viên trình độ đại học, cao đẳng, trung cấp và các ngành đào tạo trình độ đại học hệ chính quy | `education` | 26 | 85 | 54 | 279 ➔ 233 | -46 | PASS ✅ |
| 10 | `81/2021/NĐ-CP` | Nghị định 81/2021/NĐ-CP quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | `education` | 32 | 126 | 85 | 605 ➔ 326 | -279 | PASS ✅ |
| 11 | `97/2023/NĐ-CP` | Nghị định 97/2023/NĐ-CP sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí... | `education` | 3 | 10 | 22 | 319 ➔ 67 | -252 | PASS ✅ |
| 12 | `91/2015/QH13` | Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc) | `housing` | 689 | 1418 | 312 | 3,007 ➔ 2,704 | -303 | PASS ✅ |
| 13 | `27/2023/QH15` | Luật Nhà ở 2023 (Chương Hợp đồng thuê nhà ở) | `housing` | 198 | 780 | 609 | 1,925 ➔ 1,809 | -116 | PASS ✅ |
| 14 | `25/2018/TT-BCT` | Thông tư 25/2018/TT-BCT sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT quy định về thực hiện giá bán điện (Quy định giá điện cho người thuê trọ) | `housing` | 2 | 10 | 0 | 99 ➔ 36 | -63 | PASS ✅ |
| 15 | `2699/QĐ-BCT` | Quyết định 2699/QĐ-BCT quy định về giá bán điện | `housing` | 2 | 3 | 6 | 32 ➔ 30 | -2 | PASS ✅ |

---

## 3. NGUYÊN TẮC BẢO TOÀN DỮ LIỆU & TÍNH TÁI LẬP (REPRODUCIBILITY)
1. **Immutable Raw Corpus**: Toàn bộ thư mục `data_pipeline/data/01_raw/` được giữ nguyên vẹn tuyệt đối làm căn cứ đối chiếu.
2. **Deterministic Preprocessing**: Quá trình tiền xử lý là hàm tất định (deterministic), có thể tái lập 100% thông qua lệnh:
   ```bash
   python data_pipeline/utils/clean_and_preprocess.py
   ```
3. **Structure Invariant Guarantee**: Bộ phân tích đã kiểm chứng 100% số Chương, Mục, Điều, Khoản, Điểm trước và sau tiền xử lý trùng khớp tuyệt đối, không xảy ra hiện tượng mất nội dung hoặc biến dạng ngữ nghĩa.
