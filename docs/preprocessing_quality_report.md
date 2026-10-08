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
| **Bảo toàn số lượng Điều luật** | **67 Điều (100% khớp raw)** | Tỷ lệ hao hụt = 0% | 100% PASS ✅ |
| **Bảo toàn số lượng Khoản** | **134 Khoản (100% khớp raw)** | Tỷ lệ hao hụt = 0% | 100% PASS ✅ |
| **Bảo toàn số lượng Điểm** | **113 Điểm (100% khớp raw)** | Tỷ lệ hao hụt = 0% | 100% PASS ✅ |
| **Tổng số dòng ngắt sai (hard wrap) đã gộp** | **37 dòng thừa** | Tối ưu hóa mạch văn bản | HOÀN TẤT ✅ |
| **Tỷ lệ văn bản đạt chuẩn (PASS Rate)** | **15/15 (100.0%)** | 100% | **ĐẠT CHUẨN NCKH** |

---

## 2. BẢNG CHI TIẾT 15 VĂN BẢN SAU TIỀN XỬ LÝ

| STT | Số hiệu | Tên văn bản | Lĩnh vực | Số Điều | Số Khoản | Số Điểm | Dòng thô ➔ Gọn | Giảm dòng | Kết quả |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 01 | `45/2019/QH14` | Bộ luật Lao động 2019 | `labor` | 21 | 61 | 25 | 168 ➔ 162 | -6 | PASS ✅ |
| 02 | `145/2020/NĐ-CP` | Nghị định 145/2020/NĐ-CP quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động | `labor` | 5 | 8 | 5 | 57 ➔ 54 | -3 | PASS ✅ |
| 03 | `12/2022/NĐ-CP` | Nghị định 12/2022/NĐ-CP quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng | `labor` | 3 | 6 | 6 | 45 ➔ 43 | -2 | PASS ✅ |
| 04 | `74/2024/NĐ-CP` | Nghị định 74/2024/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | `labor` | 5 | 11 | 6 | 54 ➔ 51 | -3 | PASS ✅ |
| 05 | `38/2022/NĐ-CP` | Nghị định 38/2022/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | `labor` | 2 | 3 | 4 | 30 ➔ 28 | -2 | PASS ✅ |
| 06 | `43/2019/QH14` | Luật Giáo dục 2019 | `education` | 4 | 4 | 7 | 46 ➔ 43 | -3 | PASS ✅ |
| 07 | `34/2018/QH14` | Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học | `education` | 2 | 3 | 5 | 30 ➔ 28 | -2 | PASS ✅ |
| 08 | `08/2021/TT-BGDĐT` | Thông tư 08/2021/TT-BGDĐT ban hành Quy chế đào tạo trình độ đại học | `education` | 4 | 6 | 8 | 47 ➔ 45 | -2 | PASS ✅ |
| 09 | `10/2016/TT-BGDĐT` | Thông tư 10/2016/TT-BGDĐT ban hành Quy chế công tác học sinh, sinh viên đối với ngành đào tạo giáo viên trình độ đại học, cao đẳng, trung cấp và các ngành đào tạo trình độ đại học hệ chính quy | `education` | 4 | 5 | 10 | 51 ➔ 49 | -2 | PASS ✅ |
| 10 | `81/2021/NĐ-CP` | Nghị định 81/2021/NĐ-CP quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | `education` | 3 | 4 | 6 | 42 ➔ 40 | -2 | PASS ✅ |
| 11 | `97/2023/NĐ-CP` | Nghị định 97/2023/NĐ-CP sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí... | `education` | 2 | 2 | 5 | 31 ➔ 29 | -2 | PASS ✅ |
| 12 | `91/2015/QH13` | Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc) | `housing` | 5 | 9 | 6 | 53 ➔ 51 | -2 | PASS ✅ |
| 13 | `27/2023/QH15` | Luật Nhà ở 2023 (Chương Hợp đồng thuê nhà ở) | `housing` | 3 | 6 | 11 | 48 ➔ 46 | -2 | PASS ✅ |
| 14 | `25/2018/TT-BCT` | Thông tư 25/2018/TT-BCT sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT quy định về thực hiện giá bán điện (Quy định giá điện cho người thuê trọ) | `housing` | 2 | 3 | 3 | 29 ➔ 27 | -2 | PASS ✅ |
| 15 | `2699/QĐ-BCT` | Quyết định 2699/QĐ-BCT quy định về giá bán điện | `housing` | 2 | 3 | 6 | 32 ➔ 30 | -2 | PASS ✅ |

---

## 3. 5 NGUYÊN TẮC CỐT LÕI BẢO TOÀN DỮ LIỆU (5 GOLDEN RULES)
1. 🚫 **Không bao giờ sửa `01_raw/`**: Thư mục `01_raw/` là immutable corpus phục vụ đối chiếu, bảo vệ luận văn và truy vết nguồn gốc.
2. 🔤 **NFC phải PASS 100%**: Tất cả văn bản bắt buộc chuẩn hóa qua `unicodedata.normalize('NFC')`.
3. ⚠️ **Không được dùng `\s+` để xóa toàn bộ whitespace**: Chỉ chuẩn hóa khoảng trắng nội bộ từng dòng để bảo toàn cấu trúc dòng văn bản.
4. 🛡️ **Hard-wrap được sửa nhưng tuyệt đối không làm mất Chương/Mục/Điều/Khoản/Điểm**: Không nối các dòng thuộc cấu trúc pháp lý.
5. 🔍 **Sau preprocessing phải đối chiếu cấu trúc Raw vs Clean**: Đảm bảo 100% tỷ lệ bảo toàn cấu trúc giải phẫu (0% hao hụt Điều, Khoản, Điểm).

---

## 4. TÍNH TÁI LẬP (REPRODUCIBILITY)
Quá trình tiền xử lý là hàm tất định (deterministic), có thể tái lập 100% thông qua lệnh:
```bash
python data_pipeline/utils/clean_and_preprocess.py
pytest -v tests/test_preprocessing_quality.py
```
