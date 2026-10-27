# Kiểm tra parser pháp luật — 26/10/2026

Kết quả kỹ thuật dưới đây chỉ mô tả cấu trúc đã nhận diện. Không tự xác nhận nguồn hoặc hiệu lực pháp lý từ số node hay PASS của parser. Xem kiểm tra nguồn có thứ tự tại data_pipeline/data/audit/remediation_20261026/validation.json.

| STT | Tệp | Lĩnh vực | Chương | Mục | Điều thân | Điều gồm đính kèm | Khoản | Điểm | Kết quả |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt` | `education` | 5 | 0 | 3 | 25 | 88 | 120 | **PASS** |
| 2 | `10_2016_TT_BGDDT_Quy_Che_HSSV.txt` | `education` | 6 | 0 | 3 | 26 | 85 | 54 | **PASS** |
| 3 | `34_2018_QH14_Luat_Giao_Duc_Dai_Hoc.txt` | `education` | 0 | 0 | 3 | 3 | 39 | 157 | **PASS** |
| 4 | `43_2019_QH14_Luat_Giao_Duc.txt` | `education` | 9 | 13 | 115 | 115 | 329 | 149 | **PASS** |
| 5 | `81_2021_ND_CP_Hoc_Phi.txt` | `education` | 6 | 3 | 33 | 33 | 126 | 85 | **PASS** |
| 6 | `97_2023_ND_CP_Sua_Doi_Hoc_Phi.txt` | `education` | 0 | 0 | 3 | 3 | 10 | 11 | **PASS** |
| 7 | `25_2018_TT_BCT_Gia_Dien_Thue_Tro.txt` | `housing` | 0 | 0 | 2 | 2 | 8 | 0 | **PASS** |
| 8 | `2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt` | `housing` | 0 | 0 | 4 | 4 | 0 | 0 | **PASS** |
| 9 | `27_2023_QH15_Luat_Nha_O.txt` | `housing` | 13 | 36 | 198 | 198 | 780 | 609 | **PASS** |
| 10 | `91_2015_QH13_Bo_Luat_Dan_Su_Thue_Nha.txt` | `housing` | 27 | 39 | 689 | 689 | 1418 | 312 | **PASS** |
| 11 | `12_2022_ND_CP_Xu_Phat_Lao_Dong.txt` | `labor` | 6 | 3 | 64 | 64 | 334 | 565 | **PASS** |
| 12 | `145_2020_ND_CP_Huong_Dan_BLLD.txt` | `labor` | 12 | 19 | 115 | 133 | 401 | 418 | **PASS** |
| 13 | `38_2022_ND_CP_Luong_Toi_Thieu_Het_HL.txt` | `labor` | 0 | 0 | 5 | 5 | 12 | 10 | **PASS** |
| 14 | `45_2019_QH14_Bo_Luat_Lao_Dong.txt` | `labor` | 17 | 24 | 220 | 220 | 640 | 287 | **PASS** |
| 15 | `74_2024_ND_CP_Luong_Toi_Thieu.txt` | `labor` | 0 | 0 | 5 | 5 | 12 | 10 | **PASS** |

Thống kê đo từ cây: 15 văn bản, 8 Phần, 101 Chương, 137 Mục, 27 Tiểu mục, 1462 Điều thân, 63 Điều quy chế/biểu mẫu, 1525 Điều tổng cộng. Có 4282 node Khoản, 2787 node Điểm và 22 khối Phụ lục/Quy chế.

Parser chỉ nhận Phần có số/ordinal. Cụm Phần sở hữu riêng, Phần sở hữu chung, Phần còn lại được giữ trong nội dung. Article metadata lưu source_content nguyên văn theo source_span; exporter lấy đoạn này thay cho lắp lại câu chữ. Header HTML có thẻ br được giữ ranh giới, không dính Chương II với tên chương. Điểm a1/c1 được giữ nguyên nhãn nguồn.

Nhật ký trường hợp đặc biệt, tối đa 30 dòng:

- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 4) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Luật này áp dụng đối với cơ sở giáo d' được bảo toàn trong Khoản 1
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 6) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Sửa đổi, bổ sung Điều 4 như sau:' được bảo toàn trong Khoản 2
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 8) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Cơ sở giáo dục đại học là cơ sở giáo ' được bảo toàn trong Khoản 2
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 9) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Trường đại học, học viện (sau đây gọi' được bảo toàn trong Khoản 2
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 20) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '3. Sửa đổi, bổ sung Điều 6 như sau:' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 22) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Các trình độ đào tạo của giáo dục đại' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 23) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Hình thức đào tạo để cấp văn bằng các' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 24) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '3. Cơ sở giáo dục đại học được tổ chức h' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 25) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '4. Chính phủ quy định trình độ đào tạo đ' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 26) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '4. Sửa đổi, bổ sung Điều 7 như sau:' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 28) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Cơ sở giáo dục đại học có tư cách phá' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 30) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Loại hình cơ sở giáo dục đại học bao ' được bảo toàn trong Khoản 12
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 35) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '3. Các loại hình cơ sở giáo dục đại học ' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 36) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '4. Căn cứ vào năng lực và yêu cầu phát t' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 39) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '5. Chính phủ quy định chi tiết việc công' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 40) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '5. Sửa đổi, bổ sung Điều 9 như sau:' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 42) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Xếp hạng cơ sở giáo dục đại học nhằm ' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 43) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Cơ sở giáo dục đại học chủ động lựa c' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 44) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '3. Pháp nhân phi thương mại Việt Nam đượ' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 45) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '6. Sửa đổi, bổ sung Điều 11 như sau:' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 47) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Việc lập quy hoạch mạng lưới cơ sở gi' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 48) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Quy hoạch mạng lưới cơ sở giáo dục đạ' được bảo toàn trong Điểm b
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 52) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '3. Việc lập, thẩm định, phê duyệt, công ' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 53) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '7. Sửa đổi, bổ sung Điều 12 như sau:' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 55) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '1. Phát triển giáo dục đại học để đào tạ' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 56) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '2. Phân bổ ngân sách và nguồn lực cho gi' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 58) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '3. Ưu tiên đầu tư phát triển một số cơ s' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 60) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '4. Thực hiện xã hội hóa giáo dục đại học' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 61) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '5. Có chính sách đồng bộ để bảo đảm quyề' được bảo toàn trong Điểm c
- **`34_2018_QH14_Luat_Giao_Duc_Dai_Hoc`** (Dòng 62) - `[INTERNAL_NUMBERED_LIST_PRESERVED]`: Danh sách số nội bộ '6. Gắn đào tạo với nhu cầu sử dụng lao đ' được bảo toàn trong Điểm c

Các Điều sửa đổi lồng nhau và biểu mẫu cần được đọc trong ngữ cảnh văn bản mẹ. Không suy từ phân cấp tự động sang thẩm định pháp lý độc lập. Phụ lục không có Điều được xuất riêng; cấu trúc bảng nguyên bản và file nguồn bất biến được giữ trong manifest trích xuất.
