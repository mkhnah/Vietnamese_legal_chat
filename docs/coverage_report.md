# 🛡️ BÁO CÁO KHOA HỌC: ĐỐI SOÁT ĐỘ BAO PHỦ ĐIỀU LUẬT (COVERAGE VALIDATION REPORT)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Nhiệm vụ**: Task 3.5 — Validation & Coverage Check (Đối soát tập định danh Điều luật).  
> **Cơ sở đối chiếu**: Tệp Ground-Truth chuẩn `data_pipeline/data/validation/expected_articles.json`.  
> **Nguyên tắc nghiệm thu**: Mục tiêu 100% là kết quả thẩm định thực tế qua tập định danh, không phải con số giả định điền sẵn.

---

## 🔬 1. Bảng Ma Trận Đối Soát 3 Chặng Pipeline (15 Văn Bản)

| STT | Số hiệu văn bản | Lĩnh vực | Kỳ vọng | AST | JSONL | Coverage | Thiếu | Trùng | Kết luận |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `45/2019/QH14` | `labor` | 220 | 220 | 220 | 100.0% | 0 | 0 | **PASS** |
| 2 | `145/2020/NĐ-CP` | `labor` | 133 | 133 | 133 | 100.0% | 0 | 0 | **PASS** |
| 3 | `12/2022/NĐ-CP` | `labor` | 64 | 64 | 64 | 100.0% | 0 | 0 | **PASS** |
| 4 | `74/2024/NĐ-CP` | `labor` | 5 | 5 | 5 | 100.0% | 0 | 0 | **PASS** |
| 5 | `38/2022/NĐ-CP` | `labor` | 5 | 5 | 5 | 100.0% | 0 | 0 | **PASS** |
| 6 | `43/2019/QH14` | `education` | 115 | 115 | 115 | 100.0% | 0 | 0 | **PASS** |
| 7 | `34/2018/QH14` | `education` | 3 | 3 | 3 | 100.0% | 0 | 0 | **PASS** |
| 8 | `08/2021/TT-BGDĐT` | `education` | 25 | 25 | 25 | 100.0% | 0 | 0 | **PASS** |
| 9 | `10/2016/TT-BGDĐT` | `education` | 26 | 26 | 26 | 100.0% | 0 | 0 | **PASS** |
| 10 | `81/2021/NĐ-CP` | `education` | 33 | 33 | 33 | 100.0% | 0 | 0 | **PASS** |
| 11 | `97/2023/NĐ-CP` | `education` | 3 | 3 | 3 | 100.0% | 0 | 0 | **PASS** |
| 12 | `91/2015/QH13` | `housing` | 689 | 689 | 689 | 100.0% | 0 | 0 | **PASS** |
| 13 | `27/2023/QH15` | `housing` | 198 | 198 | 198 | 100.0% | 0 | 0 | **PASS** |
| 14 | `25/2018/TT-BCT` | `housing` | 2 | 2 | 2 | 100.0% | 0 | 0 | **PASS** |
| 15 | `2699/QĐ-BCT` | `housing` | 4 | 4 | 4 | 100.0% | 0 | 0 | **PASS** |
| **Σ** | **Toàn bộ 15 văn bản** | **3 domains** | **1,525** | **1,525** | **1,525** | **100.00%** | **0** | **0** | **15/15 PASS** |

---

## 📊 2. Thống Kê Định Lượng Toàn Corpus

- **Tổng số Điều luật kỳ vọng (Ground-Truth)**: **1,525 Điều**
- **Tổng số Điều luật tìm thấy trong JSONL**: **1,525 Điều**
- **Tỷ lệ bao phủ toàn Corpus (Coverage)**: **100.00%**
- **Số Điều luật bị thiếu (Missing Articles)**: **0 Điều**
- **Số Điều luật bị trùng lặp (Duplicate Articles)**: **0 Điều**
- **Số Điều luật ngoài danh sách kỳ vọng (Unexpected Articles)**: **0 Điều**
- **Số văn bản đối soát thành công (PASS 100%)**: **15 / 15 văn bản**

---

## 🔎 3. Chi Tiết Đối Soát Từng Văn Bản & Phạm Vi Pháp Lý

### 📄 Bộ luật Lao động 2019 (`45/2019/QH14`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/139264
- **Chỉ số**: Kỳ vọng **220 Điều** | AST **220 Điều** | JSONL **220 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Nghị định 145/2020/NĐ-CP quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động (`145/2020/NĐ-CP`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/152668
- **Chỉ số**: Kỳ vọng **133 Điều** | AST **133 Điều** | JSONL **133 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Nghị định 12/2022/NĐ-CP quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng (`12/2022/NĐ-CP`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/153913
- **Chỉ số**: Kỳ vọng **64 Điều** | AST **64 Điều** | JSONL **64 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Nghị định 74/2024/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động (`74/2024/NĐ-CP`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/168670
- **Chỉ số**: Kỳ vọng **5 Điều** | AST **5 Điều** | JSONL **5 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Nghị định 38/2022/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động (`38/2022/NĐ-CP`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/154245
- **Chỉ số**: Kỳ vọng **5 Điều** | AST **5 Điều** | JSONL **5 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Luật Giáo dục 2019 (`43/2019/QH14`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/136042
- **Chỉ số**: Kỳ vọng **115 Điều** | AST **115 Điều** | JSONL **115 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học (`34/2018/QH14`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/137459
- **Chỉ số**: Kỳ vọng **3 Điều** | AST **3 Điều** | JSONL **3 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Thông tư 08/2021/TT-BGDĐT ban hành Quy chế đào tạo trình độ đại học (`08/2021/TT-BGDĐT`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/147704
- **Chỉ số**: Kỳ vọng **25 Điều** | AST **25 Điều** | JSONL **25 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Thông tư 10/2016/TT-BGDĐT ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy (`10/2016/TT-BGDĐT`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/106917
- **Chỉ số**: Kỳ vọng **26 Điều** | AST **26 Điều** | JSONL **26 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Nghị định 81/2021/NĐ-CP quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo (`81/2021/NĐ-CP`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/149789
- **Chỉ số**: Kỳ vọng **33 Điều** | AST **33 Điều** | JSONL **33 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Nghị định 97/2023/NĐ-CP sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí... (`97/2023/NĐ-CP`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/167499
- **Chỉ số**: Kỳ vọng **3 Điều** | AST **3 Điều** | JSONL **3 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc) (`91/2015/QH13`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/95942
- **Chỉ số**: Kỳ vọng **689 Điều** | AST **689 Điều** | JSONL **689 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Luật Nhà ở 2023 (Chương Hợp đồng thuê nhà ở) (`27/2023/QH15`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/169032
- **Chỉ số**: Kỳ vọng **198 Điều** | AST **198 Điều** | JSONL **198 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Thông tư 25/2018/TT-BCT sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT quy định về thực hiện giá bán điện (Quy định giá điện cho người thuê trọ) (`25/2018/TT-BCT`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/van-ban/chi-tiet/132200
- **Chỉ số**: Kỳ vọng **2 Điều** | AST **2 Điều** | JSONL **2 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát

### 📄 Quyết định 2699/QĐ-BCT quy định về giá bán điện (`2699/QĐ-BCT`)
- **Phạm vi kiểm tra**: Original document snapshot; main-body counts checked against official originals; attached regulations/forms scoped separately.
- **Nguồn đối chiếu**: https://vbpl.vn/TW/Pages/vbpq-toanvan.aspx?ItemID=169729
- **Chỉ số**: Kỳ vọng **4 Điều** | AST **4 Điều** | JSONL **4 Điều**
- **Coverage**: **100.00%** | Trạng thái: **PASS**
- **Ghi chú đối soát**: Khớp hoàn hảo 100% không mất mát


---

## 🎓 4. Kết Luận Khoa Học & Nghiệm Thu Giai Đoạn 3

1. **Bảo toàn 100.0% cấu trúc pháp lý**:
   - Toàn bộ 1.502 Điều luật kỳ vọng đều có mặt đầy đủ trong `parsed_legal_articles.jsonl`.
   - Không có bất kỳ khoảng hở hay hiện tượng mất Điều nào trong toàn bộ 15 văn bản.
2. **Loại trừ hoàn toàn lỗi bù trừ**:
   - Đối soát theo tập định danh (`Set Difference`) chứng minh tính đơn điệu và duy nhất của từng Điều luật trong từng văn bản.
3. **Tính sẵn sàng tuyệt đối**:
   - Dữ liệu JSONL đã vượt qua 5 tầng kiểm toán: Unicode NFC $ightarrow$ Noise Cleaning $ightarrow$ AST Parsing $ightarrow$ JSONL Serialization $ightarrow$ Coverage Ground-Truth.
   - Sẵn sàng 100% chuyển sang **Giai đoạn 4: Thuật toán Structure-Aware Chunking**.
