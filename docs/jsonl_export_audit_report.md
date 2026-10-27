# 📊 BÁO CÁO KIỂM ĐỊNH XUẤT DỮ LIỆU JSONL (TASK 3.4 AUDIT REPORT)
> **Đề tài**: Trợ lý ảo tư vấn Pháp luật Việt Nam sử dụng Structure-Aware Hybrid RAG & Fine-tuned SLM 3B.  
> **Tệp xuất**: `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`  
> **Quy cách mã hóa**: UTF-8 (`ensure_ascii=False`), Atomic Write Replacement.  
> **Số lượng bản ghi**: **1,525 Điều luật** (1,462 Điều thân + 63 Điều Phụ lục/Quy chế).  
> **Dung lượng tệp**: **8653.93 KB**.

---

## 🔬 1. Bảng Thống Kê Chi Tiết 15 Văn Bản Pháp Luật Xuất JSONL

| STT | Tên file văn bản | Lĩnh vực | Số hiệu văn bản | Tổng Điều | Điều thân | Điều Phụ lục | Tổng từ | Trạng thái pháp lý | Kết luận |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt` | `education` | `08/2021/TT-BGDĐT` | 25 | 3 | 22 | 8,940 | `Còn hiệu lực` | **PASS** |
| 2 | `10_2016_TT_BGDDT_Quy_Che_HSSV.txt` | `education` | `10/2016/TT-BGDĐT` | 26 | 3 | 23 | 6,679 | `Hết hiệu lực` | **PASS** |
| 3 | `34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt` | `education` | `34/2018/QH14` | 3 | 3 | 0 | 16,885 | `Còn hiệu lực` | **PASS** |
| 4 | `43_2019_QH14_Luat_Giao_Duc.txt` | `education` | `43/2019/QH14` | 115 | 115 | 0 | 21,888 | `Còn hiệu lực` | **PASS** |
| 5 | `81_2021_ND_CP_Hoc_Phi.txt` | `education` | `81/2021/NĐ-CP` | 33 | 33 | 0 | 18,657 | `Hết hiệu lực` | **PASS** |
| 6 | `97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt` | `education` | `97/2023/NĐ-CP` | 3 | 3 | 0 | 2,483 | `Hết hiệu lực` | **PASS** |
| 7 | `25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt` | `housing` | `25/2018/TT-BCT` | 2 | 2 | 0 | 1,213 | `Hết hiệu lực` | **PASS** |
| 8 | `2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt` | `housing` | `2699/QĐ-BCT` | 4 | 4 | 0 | 133 | `Biểu giá đã được thay thế` | **PASS** |
| 9 | `27_2023_QH15_Luat_Nha_O.txt` | `housing` | `27/2023/QH15` | 198 | 198 | 0 | 74,991 | `Hết hiệu lực một phần` | **PASS** |
| 10 | `91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt` | `housing` | `91/2015/QH13` | 689 | 689 | 0 | 81,183 | `Còn hiệu lực` | **PASS** |
| 11 | `12_2022_ND_CP_Xu_Phat_Lao_Dong.txt` | `labor` | `12/2022/NĐ-CP` | 64 | 64 | 0 | 39,370 | `Hết hiệu lực` | **PASS** |
| 12 | `145_2020_ND_CP_Huong_Dan_BLLD.txt` | `labor` | `145/2020/NĐ-CP` | 133 | 115 | 18 | 46,300 | `Hết hiệu lực một phần` | **PASS** |
| 13 | `38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt` | `labor` | `38/2022/NĐ-CP` | 5 | 5 | 0 | 1,227 | `Hết hiệu lực` | **PASS** |
| 14 | `45_2019_QH14_Bo_Luat_Lao_Dong.txt` | `labor` | `45/2019/QH14` | 220 | 220 | 0 | 41,103 | `Hết hiệu lực một phần` | **PASS** |
| 15 | `74_2024_ND_CP_Luong_Toi_Thieu.txt` | `labor` | `74/2024/NĐ-CP` | 5 | 5 | 0 | 1,321 | `Hết hiệu lực` | **PASS** |
| **Σ** | **Toàn bộ 15 văn bản** | **3 domains** | **15/15** | **1,525** | **1,462** | **63** | **362,373** | **100% khớp** | **100% PASS** |

---

## 🛡️ 2. Tiêu Chí Thẩm Định Chất Lượng & Tuân Thủ Chuẩn Mực

1. **Chuẩn JSON Lines**:
   - 100% các dòng đều là JSON Object độc lập, parse thành công bằng `json.loads()`.
   - Không chứa các giá trị không hợp lệ (`NaN`, `Infinity`, `-Infinity`).
   - Thiết lập `ensure_ascii=False`, hiển thị tiếng Việt có dấu tự nhiên, nguyên bản.

2. **Khóa Chính Toàn Cục Duy Nhất (`record_id`)**:
   - 100% các bản ghi có `record_id` duy nhất chống va chạm trên toàn bộ hệ thống (kế thừa `node_id` của AST).
   - Phân lập rõ ràng giữa Điều thuộc thân văn bản (`is_annex=false`) và Điều trong Phụ lục/Quy chế đính kèm (`is_annex=true`, `annex_title` cụ thể).

3. **Bảo Toàn Ngữ Cảnh Phả Hệ (`context_path`)**:
   - Toàn bộ 1,525 bản ghi đều mang chuỗi phả hệ `context_path` đầy đủ từ Tiêu đề văn bản → Chương → Mục → Điều.
   - Sẵn sàng cung cấp nguyên liệu trực tiếp cho **Task 4.1 (Context Header Injection)**.

4. **Trạng Thái Pháp Lý Minh Bạch (`status`)**:
   - Kế thừa chuẩn xác từ `manifest.csv` và `law_metadata.json`:
     - Trạng thái theo danh mục có nguồn đối chiếu tại ngày 26/10/2026; không mặc định các văn bản còn hiệu lực.
     - version_kind=original, temporal_scope=document_snapshot, current_law_eligible=false.
     - Kết quả schema/tập từ không phải chứng nhận nội dung; đối chiếu hash và đoạn nguồn có thứ tự tại `data_pipeline/data/audit/remediation_20261026/validation.json`.

---

## 🎯 3. Tính Sẵn Sàng Chuyển Giao Cho Giai Đoạn 4
File `parsed_legal_articles.jsonl` đã hoàn tất kiểm định nghiêm ngặt và đạt chuẩn chất lượng cao nhất để chuyển giao sang:
- **Task 4.1**: Cài đặt logic Context Header Injection.
- **Task 4.2**: Cài đặt logic Sub-article Splitter (Tách theo Khoản cho điều luật > 800 tokens).
- **Task 4.3**: Xuất tập dữ liệu chunks `data_pipeline/data/03_chunks/legal_chunks.jsonl`.
