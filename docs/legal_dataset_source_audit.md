# Kiểm toán nguồn và nội dung dataset pháp luật Việt Nam

> Ngày kiểm toán: **26/10/2026**, múi giờ Việt Nam. Kết luận toàn dataset: **FAIL**. Báo cáo không thay đổi dữ liệu gốc.

## 1. Executive Summary

**Dataset hiện tại chưa đúng và chưa đủ tin cậy để làm corpus toàn văn đã xác thực hoặc trả lời pháp luật hiện hành.** Có lỗi nội dung đã xác nhận trực tiếp từ PDF chính thức; không chỉ là nguồn chưa truy cập được.

Phạm vi thực tế: **15 văn bản, 1.502 bản ghi Điều, 1.825 chunk**. Phát hiện **37 mục lỗi/rủi ro đã ghi nhận**, gồm **4 CRITICAL**, **17 HIGH**, **14 MEDIUM**, **2 LOW**. Số mục lỗi không phải số Điều lỗi và các mục có thể cùng xuất phát từ một nguyên nhân.

Bốn nhóm CRITICAL: TT08 tự ghi mức 10/30 tín chỉ và dẫn sai Điều; QĐ2699 bị viết lại thành hai Điều không đúng bản gốc; xuất Điều 2 Luật Nhà ở làm mất các khoản 20–24; xuất Điều 20 NĐ81 làm mất nhiều khoản, ngoại lệ và mức hỗ trợ. Hai raw TT08/QĐ2699 khớp nội dung viết sẵn trong script tạo dữ liệu, không phải chứng cứ tải nguyên văn.

Kết quả riêng từng văn bản: **14 FAIL, 1 UNVERIFIED, 0 PASS, 0 PASS_WITH_WARNINGS**. FAIL có thể do nội dung, thiếu phụ lục, hiệu lực hoặc quan hệ phiên bản; không có nghĩa toàn bộ nội dung của cả 14 raw đều sai. Bộ luật Dân sự là UNVERIFIED vì chưa hoàn tất thẩm định toàn văn, dù đã có nguồn chính thức và nhiều đoạn khớp.

**190/190 test hiện có đạt** trên bản sao cách ly. Điều này không phủ định các lỗi pháp lý: test chủ yếu kiểm tra tính nhất quán nội bộ, thậm chí dùng tập từ hoặc miễn kiểm tra gap cho TT08.

## 2. Phạm vi và thời điểm kiểm toán

Đã đọc metadata/manifest, 15 raw, 15 tệp 02_clean, 15 tệp 02_cleaned, 15 AST, toàn bộ JSONL Điều/chunk; xem script tạo/nạp cache, clean, parse và export. Đã mở SQLite trong scratch ở chế độ chỉ đọc để tìm đầu mối; các URL trong SQLite được xem là gợi ý, không là bằng chứng xác thực. Một link Luật Nhà ở trong SQLite trỏ tới Luật43/2024, nên nguồn đối chiếu cuối cùng được tìm lại độc lập.

Đã tải 15 trang đối chiếu chính thức và 18 PDF đính kèm (gồm thư đính chính và các văn bản chia nhiều tệp); lưu byte gốc, URL yêu cầu/đích, thời điểm tải và SHA-256. Đã trích xuất/OCR toàn bộ các bản đối chiếu của 15 văn bản và chạy so sánh tự động trên tất cả 1.502 record. Xem trực tiếp các trang PDF trọng điểm cho lỗi đã xác nhận; **không tuyên bố đã đọc thủ công tất cả Khoản/Điểm hoặc xác nhận mọi ô bảng**.

Ngày audit theo thời gian phía người dùng; last_verified_at=2026-10-08 trong metadata là tuyên bố cũ của dataset, không được dùng làm bằng chứng. Các lần GET được ghi thời điểm riêng trong manifest nguồn. Không gọi API LLM, không dùng/ghi .env, API key hoặc token.

## 3. Cấu trúc dataset thực tế

```text
data_pipeline/data/
  law_metadata.json                         15 metadata
  01_raw/{labor,education,housing}/*.txt      15 raw; tổng 2.207.152 bytes
  01_raw/manifest.csv                        15 hàng, nhãn PASS của kiểm tra nội bộ
  02_clean/{domain}/*.txt                    15 bản chuẩn hóa
  02_cleaned/{domain}/*.txt                  15 bản lọc
  02_cleaned/parsed_trees/{domain}/*.json     15 AST
  02_cleaned/parsed_legal_articles.jsonl      1.502 bản ghi
  03_chunks/legal_chunks.jsonl               1.825 chunk
  validation/expected_articles.json          kỳ vọng nội bộ
  audit/                                    bằng chứng và kết quả lần này
scratch/crawled_raw_html/*.txt               14 cache văn bản
scratch/vn_law.sqlite                       nguồn phụ trợ, chỉ đọc
```

Không có thư mục 02_processed trong corpus này. Các thư mục lao_dong/giao_duc/thue_tro ở raw chỉ có .gitkeep; dữ liệu thực nằm dưới labor/education/housing. Ba nhãn domain phù hợp cách chia đề tài, không thấy lỗi gán domain trong phạm vi kiểm tra. Nội dung BLDS và Luật Nhà ở là toàn luật theo số Điều thực có, dù title có chú thích chương/phạm vi thuê nhà.

## 4. Danh sách văn bản và nguồn chính thức

Tất cả các link metadata cũ hiện chuyển về trang chủ vbpl.vn. Điều đó chứng minh chúng không còn là link đối chiếu dùng được; **không tự chứng minh trước đây chúng trỏ đến văn bản nào**. Mã ItemID trong DOC_MAPPING khác metadata là dấu hiệu provenance không nhất quán, chưa đủ để kết luận mọi URL từng trỏ sai văn bản.

| Số hiệu | Tên/trích yếu đầy đủ trên nguồn | Nguồn đối chiếu chính thức đã tải | Bản đối chiếu | Kết quả |
|---|---|---|---|---|
| 45/2019/QH14 | Bộ Luật Lao động | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=198540) | Bản gốc và phần đính kèm | FAIL |
| 145/2020/NĐ-CP | Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=201967) | Bản gốc và phần đính kèm | FAIL |
| 12/2022/NĐ-CP | Quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=205182) | Bản gốc và phần đính kèm | FAIL |
| 74/2024/NĐ-CP | Quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=210536) | Bản gốc và phần đính kèm | FAIL |
| 38/2022/NĐ-CP | Quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=205950) | Bản gốc và phần đính kèm | FAIL |
| 43/2019/QH14 | Luật Giáo dục | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=197310) | Bản gốc và phần đính kèm | FAIL |
| 34/2018/QH14 | Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=206102) | Bản gốc và phần đính kèm | FAIL |
| 08/2021/TT-BGDĐT | Ban hành Quy chế đào tạo trình độ đại học | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=203159) | Gốc + quy chế/phụ lục; TT08 có thêm đính chính | FAIL |
| 10/2016/TT-BGDĐT | Ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=184784) | Bản gốc và phần đính kèm | FAIL |
| 81/2021/NĐ-CP | Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=203950) | Bản gốc và phần đính kèm | FAIL |
| 97/2023/NĐ-CP | Sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=209344) | Bản gốc và phần đính kèm | FAIL |
| 91/2015/QH13 | Bộ Luật Dân sự | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=183188) | Bản gốc và phần đính kèm | UNVERIFIED |
| 27/2023/QH15 | Luật Nhà ở | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=209627) | Bản gốc và phần đính kèm | FAIL |
| 25/2018/TT-BCT | Sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT ngày 29 tháng 5 năm 2014 của Bộ trưởng Bộ Công Thương quy định về thực hiện giá bán điện | [Trang nguồn](https://vanban.chinhphu.vn/?pageid=27160&docid=195145) | Bản gốc và phần đính kèm | FAIL |
| 2699/QĐ-BCT | Quyết định quy định về giá bán điện | [Trang nguồn](https://moit.gov.vn/van-ban-phap-luat/van-ban-dieu-hanh/quyet-dinh-quy-dinh-ve-gia-ban-dien.html) | Bản gốc và phần đính kèm | FAIL |

Danh sách đầy đủ URL PDF, SHA-256 từng bản nguồn và từng raw/clean/cleaned: [manifest audit](../data_pipeline/data/audit/legal_dataset_audit_manifest.json). HTTP 200, hash giống manifest nội bộ và số Điều khớp đều không được coi là xác nhận nguồn pháp luật.

## 5. Đối chiếu metadata

| Số hiệu | Ban hành / hiệu lực metadata | Cơ quan | Đánh giá |
|---|---|---|---|
| 45/2019/QH14 | 2019-11-20 / 2021-01-01 | Quốc hội | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 145/2020/NĐ-CP | 2020-12-14 / 2021-02-01 | Chính phủ | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 12/2022/NĐ-CP | 2022-01-17 / 2022-01-17 | Chính phủ | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 74/2024/NĐ-CP | 2024-06-30 / 2024-07-01 | Chính phủ | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 38/2022/NĐ-CP | 2022-06-12 / 2022-07-01 | Chính phủ | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 43/2019/QH14 | 2019-06-14 / 2020-07-01 | Quốc hội | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 34/2018/QH14 | 2018-11-19 / 2019-07-01 | Quốc hội | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 08/2021/TT-BGDĐT | 2021-03-18 / 2021-05-03 | Bộ Giáo dục và Đào tạo | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 10/2016/TT-BGDĐT | 2016-04-05 / 2016-05-23 | Bộ Giáo dục và Đào tạo | Ngày/cơ quan khớp trang nguồn; tên sai phạm vi |
| 81/2021/NĐ-CP | 2021-08-27 / 2021-10-15 | Chính phủ | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 97/2023/NĐ-CP | 2023-12-31 / 2023-12-31 | Chính phủ | Ngày/cơ quan khớp trang nguồn; title bị rút gọn ... |
| 91/2015/QH13 | 2015-11-24 / 2017-01-01 | Quốc hội | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 27/2023/QH15 | 2023-11-27 / 2024-08-01 | Quốc hội | Ngày hiệu lực đã sửa theo Luật43/2024, thiếu quan hệ phiên bản |
| 25/2018/TT-BCT | 2018-09-12 / 2018-10-26 | Bộ Công Thương | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |
| 2699/QĐ-BCT | 2024-10-11 / 2024-10-11 | Bộ Công Thương | Ngày/cơ quan khớp trang nguồn; hiệu lực hiện tại đánh giá riêng |

Số hiệu và cơ quan/ ngày ban hành của 15 mục khớp định danh trang đối chiếu; tên chính thức TT10 sai và tên NĐ97 không đầy đủ. Tên BLDS/Luật Nhà ở có chú thích phạm vi nên cần tách tên chính thức khỏi tên hiển thị. Không có id hoặc document_number trùng giữa 15 mục. Không suy ra toàn văn đúng từ việc metadata định danh đúng.

| Số hiệu | total_articles metadata | Số Điều JSONL | Điều thân JSONL | Ghi chú |
|---|---|---|---|---|
| 45/2019/QH14 | 220 | 220 | 220 | Không dùng số lượng làm bằng chứng nội dung |
| 145/2020/NĐ-CP | 115 | 133 | 115 | Thân + phụ lục/quy chế/trích dẫn cần tách |
| 12/2022/NĐ-CP | 57 | 64 | 64 | Không dùng số lượng làm bằng chứng nội dung |
| 74/2024/NĐ-CP | 6 | 5 | 5 | Không dùng số lượng làm bằng chứng nội dung |
| 38/2022/NĐ-CP | 6 | 5 | 5 | Không dùng số lượng làm bằng chứng nội dung |
| 43/2019/QH14 | 115 | 115 | 115 | Không dùng số lượng làm bằng chứng nội dung |
| 34/2018/QH14 | 3 | 3 | 3 | Không dùng số lượng làm bằng chứng nội dung |
| 08/2021/TT-BGDĐT | 24 | 4 | 4 | Thân + phụ lục/quy chế/trích dẫn cần tách |
| 10/2016/TT-BGDĐT | 18 | 26 | 3 | Thân + phụ lục/quy chế/trích dẫn cần tách |
| 81/2021/NĐ-CP | 33 | 33 | 33 | Không dùng số lượng làm bằng chứng nội dung |
| 97/2023/NĐ-CP | 3 | 3 | 3 | Không dùng số lượng làm bằng chứng nội dung |
| 91/2015/QH13 | 689 | 689 | 689 | Không dùng số lượng làm bằng chứng nội dung |
| 27/2023/QH15 | 198 | 198 | 198 | Không dùng số lượng làm bằng chứng nội dung |
| 25/2018/TT-BCT | 5 | 2 | 2 | Không dùng số lượng làm bằng chứng nội dung |
| 2699/QĐ-BCT | 4 | 2 | 2 | Không dùng số lượng làm bằng chứng nội dung |

Ví dụ BLLĐ có 222 heading regex trong manifest nhưng 220 Điều thân vì có trích dẫn sửa đổi; không kết luận thừa hai Điều. NĐ145 có 115 Điều thân và 18 record Điều mẫu trong phụ lục. NĐ81 manifest đếm 32 nhưng có 33 Điều, do cách nhận diện dấu chấm; cần tránh báo thiếu Điều dựa riêng regex.

## 6. Đối chiếu nội dung từng văn bản

Chuẩn hóa so sánh: Unicode NFC và gom khoảng trắng; giữ số, dấu phủ định, dấu câu, dấu nối và toàn bộ số ở bảng. Bỏ marker trang do công cụ thêm và dòng header Công báo; giữ các dòng số trang khác vì xóa nhầm có thể mất số tiền. Ranh giới Điều nhận diện độc lập với parser corpus; trường hợp cùng số Điều có nhiều ứng viên chỉ được xếp hạng hỗ trợ, không chứng nhận đúng ánh xạ.

| Số hiệu | Record dataset | Ghép được số Điều vào nguồn | Khớp chuỗi chuẩn hóa | Kết luận/phát hiện |
|---|---|---|---|---|
| 45/2019/QH14 | 220 | 218 | 37 | LSA-021 |
| 145/2020/NĐ-CP | 133 | 133 | 13 | LSA-012; LSA-022 |
| 12/2022/NĐ-CP | 64 | 63 | 4 | LSA-018 |
| 74/2024/NĐ-CP | 5 | 5 | 0 | LSA-008; LSA-013 |
| 38/2022/NĐ-CP | 5 | 5 | 1 | LSA-011 |
| 43/2019/QH14 | 115 | 115 | 24 | LSA-020 |
| 34/2018/QH14 | 3 | 3 | 0 | LSA-019 |
| 08/2021/TT-BGDĐT | 4 | 3 | 0 | LSA-001; LSA-002 |
| 10/2016/TT-BGDĐT | 26 | 26 | 2 | LSA-010 |
| 81/2021/NĐ-CP | 33 | 33 | 4 | LSA-005; LSA-009; LSA-014 |
| 97/2023/NĐ-CP | 3 | 3 | 1 | LSA-015 |
| 91/2015/QH13 | 689 | 688 | 196 | UNVERIFIED: chưa thẩm định toàn văn |
| 27/2023/QH15 | 198 | 198 | 2 | LSA-004 |
| 25/2018/TT-BCT | 2 | 2 | 0 | LSA-016 |
| 2699/QĐ-BCT | 2 | 2 | 0 | LSA-003; LSA-017 |

Bảng này là **screening**, không phải bảng PASS. Khớp số Điều không xác nhận đúng nội dung. Khớp chuỗi OCR/PDF không bảo đảm bảng biểu, cấu trúc con hoặc phiên bản áp dụng. Các sai khác chưa phân xử được giữ nguyên là REVIEW_REQUIRED. [CSV theo từng record](../data_pipeline/data/audit/article_source_comparisons.csv) và [diff có ngữ cảnh](../data_pipeline/data/audit/article_source_differences.json) cho phép kiểm tra lại.

Các record chưa ghép được bằng OCR: BLLĐ Điều 43,219; BLDS Điều56; NĐ12 Điều14; TT08 Điều23. Bốn mục đầu chưa được coi là lỗi dataset, vì có thể do OCR/heading. Riêng Điều23 TT08 không tồn tại trong Quy chế, đã đối chiếu trực tiếp cấu trúc PDF và là lỗi xác nhận. Không biến toàn bộ phần khác OCR thành lỗi pháp luật.

## 7. Điều/Khoản/Điểm thiếu, thừa hoặc sai đã xác nhận

| Văn bản/vị trí | Sai khác trọng yếu | Tầng dữ liệu | Mã |
|---|---|---|---|
| TT08 Điều9 so với Quy chế Điều7 khoản4 a,b | 10/30 tín chỉ thay cho giới hạn theo tỷ lệ 2/3 và 3/2; dẫn sai Điều | raw→AST→Điều→chunk | LSA-001 |
| TT08 thân1–3; Quy chế1–8,12–22; Điều23 giả | Thiếu 22 Điều nguồn theo phạm vi thành phần; chỉ có 4 Điều dựng/rút gọn | raw trở đi | LSA-002 |
| QĐ2699 Điều1–4/phụ lục | Nội dung hai Điều bị viết lại, thiếu cấu trúc/phụ lục, sai người ký | raw trở đi | LSA-003 |
| Luật Nhà ở Điều2 khoản20–24 | Mất nội dung từ khoản20, mất giới hạn 50% của định nghĩa thuê mua | AST→Điều→chunk; raw vẫn còn | LSA-004 |
| NĐ81 Điều20 cuối khoản2b, khoản3–11 | Mất nghĩa vụ đóng chênh lệch, ngoại lệ, thời hạn, 150.000đ và truy lĩnh | AST→Điều→chunk; raw vẫn còn | LSA-005 |
| NĐ74, NĐ81, TT10 phụ lục | Thiếu địa bàn/biểu mẫu/khung kỷ luật | 01_raw trở đi | LSA-008–010 |
| NĐ38 và NĐ145 các phụ lục không có Điều | Có ở raw nhưng không nằm trong dataset ARTICLE/chunk | export | LSA-011–012 |
| NĐ74 cuối Điều5 | Đoạn trách nhiệm bị lặp một lần | raw trở đi | LSA-036 |

Không có bằng chứng để kết luận mọi Khoản/Điểm còn lại đều đúng; danh sách trên là lỗi xác nhận tối thiểu, không phải cam kết đã tìm hết lỗi.

## 8. Hiệu lực và phiên bản

| Số hiệu | Dataset đang ghi | Kết quả đối chiếu tại ngày audit |
|---|---|---|
| 45/2019/QH14 | Còn hiệu lực | Hết hiệu lực một phần theo bản chỉ mục CSDL; toàn chuỗi đến ngày audit UNVERIFIED. |
| 145/2020/NĐ-CP | Còn hiệu lực | Có sửa đổi/bãi bỏ một phần theo CSDL; toàn chuỗi đến ngày audit UNVERIFIED. |
| 12/2022/NĐ-CP | Còn hiệu lực | Hết hiệu lực từ 10/09/2026; xét chuyển tiếp NĐ283. |
| 74/2024/NĐ-CP | Còn hiệu lực | Hết hiệu lực từ 01/01/2026 theo NĐ293. |
| 38/2022/NĐ-CP | Hết hiệu lực | Hết hiệu lực từ 01/07/2024 theo Điều 5 NĐ74. |
| 43/2019/QH14 | Còn hiệu lực | Đã được Luật123/2025 sửa đổi; toàn lịch sử hiện hành UNVERIFIED. |
| 34/2018/QH14 | Còn hiệu lực | Khung Luật08/2012 đã sửa đổi bị thay thế từ 01/01/2026; xét Điều46 Luật125. |
| 08/2021/TT-BGDĐT | Còn hiệu lực | UNVERIFIED về hiệu lực đầy đủ tại 26/10/2026; đã tải thư đính chính 2024. |
| 10/2016/TT-BGDĐT | Còn hiệu lực | UNVERIFIED về hiệu lực đầy đủ tại 26/10/2026. |
| 81/2021/NĐ-CP | Được sửa đổi, bổ sung | Bị thay thế từ 03/09/2025 theo Điều29 NĐ238. |
| 97/2023/NĐ-CP | Còn hiệu lực | Bị thay thế từ 03/09/2025 theo Điều29 NĐ238. |
| 91/2015/QH13 | Còn hiệu lực | CSDL chỉ mục ghi Còn hiệu lực; xác nhận toàn lịch sử tại ngày audit UNVERIFIED. |
| 27/2023/QH15 | Còn hiệu lực | Ngày hiệu lực đã sửa thành 01/08/2024; toàn lịch sử đến ngày audit UNVERIFIED. |
| 25/2018/TT-BCT | Còn hiệu lực | Hết hiệu lực theo TT60 từ 02/12/2025, trừ xét chuyển tiếp Điều20. |
| 2699/QĐ-BCT | Còn hiệu lực | Biểu giá đã có biểu thay sau đó từ 10/05/2025; toàn chuỗi giá tại 26/10/2026 UNVERIFIED. |

Nguồn điều khoản hiệu lực đã lưu: [NĐ293](https://vanban.chinhphu.vn/?pageid=27160&docid=215832), [NĐ238](https://vanban.chinhphu.vn/?pageid=27160&docid=215169), [TT60](https://vanban.chinhphu.vn/?pageid=27160&docid=216125), [QĐ1279](https://vanban.chinhphu.vn/?pageid=27160&docid=213617), [NĐ283/2026](https://vanban.chinhphu.vn/?pageid=27160&docid=218871), [Luật125](https://vanban.chinhphu.vn/?pageid=27160&docid=216506), [Luật123](https://vanban.chinhphu.vn/?pageid=27160&docid=216504), [Luật43/2024](https://vanban.chinhphu.vn/?pageid=27160&docid=211201). PDF và OCR giữ trong sources/status_*; hai thông tin BLLĐ/NĐ145 dựa trên nguồn chỉ mục chính thức, giới hạn ghi rõ trong LSA-021/022.

Dataset hiện trộn mục tiêu lưu văn bản gốc với mô tả “hiện hành/mới nhất”. Bản gốc chưa sửa **không tự là lỗi** nếu dùng nghiên cứu lịch sử và có nhãn phiên bản. Nhầm nó thành luật áp dụng ngày 26/10/2026 là lỗi. Với tình huống trước ngày thay thế, phải xét quy định chuyển tiếp; không loại bỏ cơ học mọi văn bản hết hiệu lực.

Mô hình đề xuất: document_id + version_id + version_kind (original/amendment/consolidation), source_artifact_id, issued_at, valid_from/to, checked_as_of; quan hệ amends/repeals/supersedes/consolidates theo Điều/Khoản khi cần; giữ component_id cho Thông tư/Quy chế/phụ lục; truy xuất theo ngày sự kiện. Không tự ghép luật sửa đổi vào raw gốc hoặc coi VBHN là văn bản gốc.

## 9. Parsing, cleaning và chunking

Kết quả tốt trong phạm vi kỹ thuật: 15/15 hash raw khớp manifest; 1.502/1.502 record và 1.825/1.825 chunk tham chiếu đúng hash raw đã khai báo; UTF-8 đọc được; không trùng record_id/chunk_id; không thấy chunk ghép sang law_id của văn bản khác. Đây là **lineage nội bộ**, không phải nguồn chính thức.

1.754/1.825 chunk là đoạn liên tục khớp sau NFC/khoảng trắng; 71 chunk còn lại ghép dẫn nhập và các nhóm nội dung có chủ đích. Tất cả 1.825 có từng dòng nằm trong Điều ứng viên và là dãy token theo thứ tự. Kết quả này không chứng minh không mất điều kiện khi đứng riêng; cũng không sửa được nội dung Điều đã thiếu trước chunking. Ba nhóm Điều mẫu NĐ145 còn mơ hồ khi join bằng khóa số Điều (6 record), cần source_record_id.

clean_legal_noise bỏ quốc hiệu, tiêu ngữ, căn cứ, chữ ký và nơi nhận theo thiết kế. Đây không tự là lỗi pháp lý khi bản gốc và legal_bases/audit được giữ để truy vết. Các Điều thi hành vẫn hiện diện ở những văn bản kiểm tra cấu trúc; lỗi chính đã xác nhận nằm ở nguồn raw dựng sẵn, phụ lục thiếu và parser PART quá rộng. Không dùng chỉ số cleaned_body nằm trong cleaned_text để tuyên bố “bảo toàn 100%” so với nguồn chính thức.

209 record Điều và 275 chunk có part sai do ba node PART giả trong hai văn bản. Các bảng ở nguồn PDF/HTML bị chuyển thành các dòng liên tiếp; chưa xác minh mọi quan hệ hàng/cột, nên không cấp PASS cho mức học phí/bảng điện/bảng địa bàn chỉ vì số còn xuất hiện.

## 10. Danh sách lỗi theo mức độ

| Mức độ | Số mục | Ý nghĩa |
|---|---|---|
| CRITICAL | 4 | Sai/mất nội dung có thể thay đổi kết luận pháp lý |
| HIGH | 17 | Thiếu phạm vi, phụ lục, hiệu lực hoặc chứng nhận quá mức |
| MEDIUM | 14 | Metadata, ngữ cảnh, lineage và số lượng kỳ vọng |
| LOW | 2 | Trình bày hoặc đoạn lặp chưa thấy thay đổi nội dung pháp lý |

Mỗi mục dưới đây có giá trị hiện có, đối chiếu chính thức/đối chiếu kỹ thuật, URL, bằng chứng, ảnh hưởng và hướng sửa. CSV có cùng trường dữ liệu: [legal_dataset_audit_findings.csv](../data_pipeline/data/audit/legal_dataset_audit_findings.csv).

### LSA-001 — CRITICAL — 08/2021/TT-BGDĐT

- **Vị trí:** Raw Điều 9 khoản 1 a,b; JSONL/chunk art9; tệp: `data_pipeline/data/01_raw/education/08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Giới hạn tuyệt đối tối thiểu 10, tối đa 30 tín chỉ; ghi Điều 9 là Đăng ký học tập.
- **Đối chiếu:** Quy chế: Điều 7 khoản 4 a,b quy định giới hạn 2/3 và 3/2 khối lượng trung bình theo kế hoạch chuẩn. Điều 9 là Đánh giá và tính điểm học phần.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=203159
- **Bằng chứng cục bộ:** sources/TT_08_2021_TT_BGDDT_attachment_1.pdf trang vật lý 8–10; review_pages/*page8.png; generator_literal_matches trong lineage_checks.json
- **Ảnh hưởng Legal Chat:** Chatbot có thể kết luận sai về quyền đăng ký học và dẫn sai Điều.
- **Khắc phục:** Cách ly 4 chunk; tạo bản raw sửa riêng từ PDF gồm Thông tư và Quy chế; đánh số theo phạm vi văn bản con.

### LSA-002 — HIGH — 08/2021/TT-BGDĐT

- **Vị trí:** Toàn văn; Điều 10,11,23 trong raw; tệp: `data_pipeline/data/01_raw/education/08_2021_TT_BGDDT_Quy_Che_Dao_Tao_DH.txt; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Chỉ có các Điều 9,10,11,23; Điều 23 tự gắn nhãn Hiệu lực thi hành; không phân biệt thân Thông tư/Quy chế.
- **Đối chiếu:** Thân Thông tư có 3 Điều; Quy chế có 22 Điều. Thiếu 3 Điều thân và các Điều 1–8,12–22 Quy chế; Điều 23 Quy chế không tồn tại. Các Điều 10,11 cũng bị rút gọn/đặt lại tiêu đề.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=203159
- **Bằng chứng cục bộ:** sources/TT_08_2021_TT_BGDDT_attachment_1.pdf trang 1–22; article_source_comparisons.csv; nguyên văn raw 1.953 bytes
- **Ảnh hưởng Legal Chat:** Thiếu điều kiện, ngoại lệ và căn cứ; corpus không phải toàn văn.
- **Khắc phục:** Lưu đủ 25 Điều với document_component_id; giữ thư đính chính 2684/BGDĐT-GDĐH ngày 05/06/2024 như quan hệ phiên bản riêng.

### LSA-003 — CRITICAL — 2699/QĐ-BCT

- **Vị trí:** Raw Điều 1–2, chữ ký và phụ lục; 2 chunk tương ứng; tệp: `data_pipeline/data/01_raw/housing/2699_QD_BCT_Gia_Ban_Dien_Hien_Hanh.txt; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Tự viết Điều 1 thành bảng sáu bậc; thêm điều kiện hợp đồng thuê dưới 12 tháng; Điều 2 là tổ chức thực hiện; ghi Nguyễn Hồng Diên ký.
- **Đối chiếu:** PDF có 4 Điều và phụ lục: Điều 1 ban hành phụ lục, Điều 2 giá bình quân 2.103,1159 đồng/kWh, Điều 3 thời gian áp dụng, Điều 4 trách nhiệm; ký thay Bộ trưởng là Trương Thanh Hoài. Điều kiện thuê trọ không phải nội dung Điều 1 quyết định này.
- **Nguồn:** https://moit.gov.vn/van-ban-phap-luat/van-ban-dieu-hanh/quyet-dinh-quy-dinh-ve-gia-ban-dien.html
- **Bằng chứng cục bộ:** sources/QD_2699_QD_BCT_attachment_1.pdf trang 2–8; review_pages/*page2.png; raw khớp literal trong collect_scoped_laws.py
- **Ảnh hưởng Legal Chat:** Gán quy tắc của văn bản khác cho quyết định; nguồn dẫn và cấu trúc pháp lý sai.
- **Khắc phục:** Cách ly 2 chunk và dựng bản sửa riêng gồm đủ 4 Điều/phụ lục; không tự đưa quy tắc thuê trọ vào văn bản nguồn.

### LSA-004 — CRITICAL — 27/2023/QH15

- **Vị trí:** Điều 2 khoản 20–24; JSONL full_content và chunk art2; tệp: `data_pipeline/data/02_cleaned/parsed_trees/housing/27_2023_QH15_Luat_Nha_O.json; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** JSONL dừng ở nhãn 20.; các định nghĩa còn lại nằm ngoài Điều, trong node PART giả.
- **Đối chiếu:** PDF còn đầy đủ định nghĩa phần sở hữu riêng/chung, thuê mua, nhà có sẵn, nhà hình thành trong tương lai; khoản 22 có giới hạn trả trước không quá 50%. Raw/cleaned vẫn giữ chúng.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=209627
- **Bằng chứng cục bộ:** sources/LUAT_27_2023_QH15_attachment_1.pdf trang 3; review_pages/*page3.png; 02_cleaned/housing/27_2023_QH15_Luat_Nha_O.txt dòng 45–57; lineage_checks.json
- **Ảnh hưởng Legal Chat:** Mất định nghĩa và giới hạn có ý nghĩa về quyền sở hữu/thuê mua khi RAG truy xuất Điều 2.
- **Khắc phục:** Sửa regex PART có kiểm tra tiêu đề; phục hồi khoản 20–24 từ raw; xuất lại AST/JSONL/chunk sang bản riêng rồi đối chiếu có thứ tự.

### LSA-005 — CRITICAL — 81/2021/NĐ-CP

- **Vị trí:** Điều 20: cuối khoản 2 b và khoản 3–11; tệp: `data_pipeline/data/02_cleaned/parsed_trees/education/81_2021_ND_CP_Hoc_Phi.json; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** full_content chỉ có khoản 1 và khoản 2 a,b. Câu bắt đầu Phần còn lại trở thành PART; các khoản 3–11 đi vào node đó.
- **Đối chiếu:** PDF giữ phần người học phải đóng, cơ chế cấp trực tiếp, các trường hợp không áp dụng, thời gian cấp bù, mức hỗ trợ 150.000 đồng/học sinh/tháng và quyền truy lĩnh.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=203950
- **Bằng chứng cục bộ:** sources/ND_81_2021_ND_CP_attachment_1.pdf trang 25–26; review_pages/*page26.png; 02_cleaned/education/81_2021_ND_CP_Hoc_Phi.txt dòng 208; parsed_legal_articles.jsonl Điều 20
- **Ảnh hưởng Legal Chat:** RAG bỏ mất ngoại lệ, đối tượng, thời hạn và số tiền hỗ trợ; dễ trả lời sai quyền lợi.
- **Khắc phục:** Khôi phục toàn bộ khoản 2 b–11; kiểm tra nội dung đầy đủ theo thứ tự và số lần xuất hiện, không chỉ tập từ.

### LSA-006 — MEDIUM — 27/2023/QH15

- **Vị trí:** Metadata part/context_path/chunk_header Điều 3–198; tệp: `data_pipeline/data/02_cleaned/parsed_trees/housing/27_2023_QH15_Luat_Nha_O.json; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** 196 bản ghi Điều và 254 chunk nhận Phần sở hữu chung... làm tổ tiên giả.
- **Đối chiếu:** Đây là nội dung định nghĩa trong Điều 2; không phải Phần của Luật.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=209627
- **Bằng chứng cục bộ:** lineage_checks.json: suspicious_structure_nodes và false_part_article_contexts; chunk JSONL
- **Ảnh hưởng Legal Chat:** Header nhiễu và sai phân cấp; sai bộ lọc ngữ cảnh và citation lineage.
- **Khắc phục:** Tạo lại ngữ cảnh từ cấu trúc hợp lệ; không dùng câu nội dung làm tiêu đề Phần.

### LSA-007 — MEDIUM — 81/2021/NĐ-CP

- **Vị trí:** Metadata part/context_path/chunk_header Điều 21–33; tệp: `data_pipeline/data/02_cleaned/parsed_trees/education/81_2021_ND_CP_Hoc_Phi.json; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** 13 bản ghi Điều và 21 chunk nhận Phần còn lại người học phải đóng... làm Phần.
- **Đối chiếu:** Câu này thuộc Điều 20 khoản 2 b, không phải một cấp cấu trúc.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=203950
- **Bằng chứng cục bộ:** lineage_checks.json; chunk JSONL có part dài hơn 80 ký tự
- **Ảnh hưởng Legal Chat:** Ngữ cảnh truy xuất sai và định danh record phình theo nội dung khoản.
- **Khắc phục:** Sửa parser và tái tạo tổ tiên; bổ sung kiểm tra phủ định với câu bắt đầu bằng Phần.

### LSA-008 — HIGH — 74/2024/NĐ-CP

- **Vị trí:** Phụ lục bị thiếu ngay ở 01_raw; tệp: `data_pipeline/data/01_raw/labor/74_2024_ND_CP_Luong_Toi_Thieu.txt`.
- **Hiện có:** Raw kết thúc ở phần thân/quy chế, không chứa phụ lục thực tế của PDF.
- **Đối chiếu:** Danh mục địa bàn vùng I–IV có trong bản chính thức.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=210536
- **Bằng chứng cục bộ:** sources/ND_74_2024_ND_CP_attachment_1.pdf trang 5–9
- **Ảnh hưởng Legal Chat:** Thiếu căn cứ xác định vùng lương, hồ sơ hoặc mức xử lý; không thể gọi raw là toàn văn.
- **Khắc phục:** Thu thập phụ lục vào bản sửa riêng; giữ cấu trúc bảng và ánh xạ tới văn bản mẹ.

### LSA-009 — HIGH — 81/2021/NĐ-CP

- **Vị trí:** Phụ lục bị thiếu ngay ở 01_raw; tệp: `data_pipeline/data/01_raw/education/81_2021_ND_CP_Hoc_Phi.txt`.
- **Hiện có:** Raw kết thúc ở phần thân/quy chế, không chứa phụ lục thực tế của PDF.
- **Đối chiếu:** Các phụ lục I–X, gồm biểu mẫu đề nghị/xác nhận và tổng hợp có trong bản chính thức.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=203950
- **Bằng chứng cục bộ:** sources/ND_81_2021_ND_CP_attachment_1.pdf trang 34–48
- **Ảnh hưởng Legal Chat:** Thiếu căn cứ xác định vùng lương, hồ sơ hoặc mức xử lý; không thể gọi raw là toàn văn.
- **Khắc phục:** Thu thập phụ lục vào bản sửa riêng; giữ cấu trúc bảng và ánh xạ tới văn bản mẹ.

### LSA-010 — HIGH — 10/2016/TT-BGDĐT

- **Vị trí:** Phụ lục bị thiếu ngay ở 01_raw; tệp: `data_pipeline/data/01_raw/education/10_2016_TT_BGDDT_Quy_Che_HSSV.txt`.
- **Hiện có:** Raw kết thúc ở phần thân/quy chế, không chứa phụ lục thực tế của PDF.
- **Đối chiếu:** Phụ lục Một số nội dung vi phạm và khung xử lý kỷ luật sinh viên có trong bản chính thức.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=184784
- **Bằng chứng cục bộ:** sources/TT_10_2016_TT_BGDDT_attachment_1.pdf trang 17–19
- **Ảnh hưởng Legal Chat:** Thiếu căn cứ xác định vùng lương, hồ sơ hoặc mức xử lý; không thể gọi raw là toàn văn.
- **Khắc phục:** Thu thập phụ lục vào bản sửa riêng; giữ cấu trúc bảng và ánh xạ tới văn bản mẹ.

### LSA-011 — HIGH — 38/2022/NĐ-CP

- **Vị trí:** Phụ lục không có cấu trúc Điều tại bước export; tệp: `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Danh mục vùng lương: raw/cleaned có nhưng không xuất thành chunk.
- **Đối chiếu:** Phụ lục là nội dung đi kèm văn bản chính thức, cần được truy xuất nếu corpus tuyên bố toàn văn.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=205950
- **Bằng chứng cục bộ:** sources/ND_38_2022_ND_CP_attachment_1.pdf trang 4–8; kiểm tra raw so với legal_chunks.jsonl
- **Ảnh hưởng Legal Chat:** RAG mất nội dung quy phạm mặc dù số Điều và vocabulary recall của các Điều đều đạt.
- **Khắc phục:** Thêm loại record annex/table/form thay vì chỉ xuất ARTICLE; đo coverage trên toàn nội dung quy phạm.

### LSA-012 — HIGH — 145/2020/NĐ-CP

- **Vị trí:** Phụ lục không có cấu trúc Điều tại bước export; tệp: `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Các danh mục không có Điều như nghề cho thuê lại lao động và nơi không được đình công; các chuỗi Phiên dịch/Biên dịch/Tốc ký và Công ty Điều hành đường ống Tây Nam có trong raw nhưng vắng khỏi toàn bộ chunk của nghị định.
- **Đối chiếu:** Phụ lục là nội dung đi kèm văn bản chính thức, cần được truy xuất nếu corpus tuyên bố toàn văn.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=201967
- **Bằng chứng cục bộ:** sources/ND_145_2020_ND_CP_attachment_1.pdf các Phụ lục II,VI; kiểm tra raw so với legal_chunks.jsonl
- **Ảnh hưởng Legal Chat:** RAG mất nội dung quy phạm mặc dù số Điều và vocabulary recall của các Điều đều đạt.
- **Khắc phục:** Thêm loại record annex/table/form thay vì chỉ xuất ARTICLE; đo coverage trên toàn nội dung quy phạm.

### LSA-013 — HIGH — 74/2024/NĐ-CP

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực; mô tả mới nhất.
- **Đối chiếu:** Nghị định 293/2025/NĐ-CP Điều 5: có hiệu lực 01/01/2026, Nghị định 74 hết hiệu lực từ thời điểm đó.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=215832
- **Bằng chứng cục bộ:** sources/status_293_2025_pdf_1.ocr.txt
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-014 — HIGH — 81/2021/NĐ-CP

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Được sửa đổi, bổ sung; chỉ liên kết Nghị định 97.
- **Đối chiếu:** Nghị định 238/2025/NĐ-CP Điều 29 khoản 1 thay thế từ 03/09/2025.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=215169
- **Bằng chứng cục bộ:** sources/status_238_2025_pdf_1.ocr.txt trang 28
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-015 — HIGH — 97/2023/NĐ-CP

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực.
- **Đối chiếu:** Nghị định 238/2025/NĐ-CP Điều 29 khoản 1 thay thế cả Nghị định 97 từ 03/09/2025.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=215169
- **Bằng chứng cục bộ:** sources/status_238_2025_pdf_1.ocr.txt trang 28
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-016 — HIGH — 25/2018/TT-BCT

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực; amended_by=null.
- **Đối chiếu:** Thông tư 60/2025/TT-BCT Điều 21 khoản 2 b quy định hết hiệu lực từ 02/12/2025, cần xét chuyển tiếp Điều 20.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=216125
- **Bằng chứng cục bộ:** sources/status_60_2025_pdf_1.ocr.txt trang 20–21
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-017 — HIGH — 2699/QĐ-BCT

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Biểu giá hiện hành; Còn hiệu lực.
- **Đối chiếu:** Quyết định 1279/QĐ-BCT ngày 09/05/2025 quy định giá mới áp dụng từ 10/05/2025. Không thể dùng biểu 2699 làm biểu hiện hành vào ngày kiểm toán. Không suy diễn rằng PDF 1279 tự chứng minh toàn bộ chuỗi giá đến 26/10/2026.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=213617
- **Bằng chứng cục bộ:** sources/status_1279_2025_pdf_1.ocr.txt trang 1–2
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-018 — HIGH — 12/2022/NĐ-CP

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực; amended_by=null.
- **Đối chiếu:** Nghị định 283/2026/NĐ-CP Điều 66 khoản 1,4 có hiệu lực 10/09/2026 và quy định Nghị định 12 hết hiệu lực; phải xét Điều 67 chuyển tiếp.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=218871
- **Bằng chứng cục bộ:** sources/status_283_2026_pdf_1.ocr.txt trang 99–100
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-019 — HIGH — 34/2018/QH14

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực, chưa có quan hệ thay thế.
- **Đối chiếu:** Luật 125/2025/QH15 Điều 45 khoản 3 quy định Luật Giáo dục đại học 08/2012 đã sửa đổi, gồm Luật 34/2018, hết hiệu lực từ 01/01/2026, trừ chuyển tiếp Điều 46. Cần mô hình quan hệ thay thế và áp dụng chuyển tiếp, không coi bản 2018 là khung hiện hành đầy đủ.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=216506
- **Bằng chứng cục bộ:** sources/status_125_2025_pdf_1.ocr.txt trang 24–25
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-020 — HIGH — 43/2019/QH14

- **Vị trí:** status/amended_by; các chunk kế thừa status; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** amended_by=null, dùng nguyên văn 2019 với nhãn Còn hiệu lực.
- **Đối chiếu:** Luật 123/2025/QH15 sửa đổi nhiều Điều; Điều 2 quy định hiệu lực từ 01/01/2026 với một số khoản từ 01/07/2026. Metadata không thể biểu thị bản gốc là bản đã cập nhật.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=216504
- **Bằng chứng cục bộ:** sources/status_123_2025_pdf_1.ocr.txt
- **Ảnh hưởng Legal Chat:** Có thể trả lời pháp luật hiện hành bằng nội dung lịch sử hoặc mức cũ.
- **Khắc phục:** Lưu valid_from/valid_to, quan hệ sửa đổi/thay thế và chuyển tiếp; lọc theo ngày tình huống; giữ nguyên bản gốc.

### LSA-021 — HIGH — 45/2019/QH14

- **Vị trí:** status/amended_by; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực; amended_by=null.
- **Đối chiếu:** CSDL ghi Hết hiệu lực một phần. Bằng chứng ở đây là nội dung trang chính thức được công cụ tìm kiếm lập chỉ mục; không tải được trang trực tiếp. Chưa xác nhận đầy đủ toàn bộ chuỗi sửa đổi đến ngày kiểm toán.
- **Nguồn:** https://vbpl.moj.gov.vn/TW/Pages/vbpq-thuoctinh.aspx?ItemID=139264&Keyword=
- **Bằng chứng cục bộ:** search_status_evidence.json
- **Ảnh hưởng Legal Chat:** Che mất lịch sử sửa đổi và có thể áp dụng nhầm điều khoản cũ.
- **Khắc phục:** Ghi trạng thái hiệu lực một phần và nguồn chứng cứ; hoàn tất đối chiếu từng sửa đổi trước khi cho phép current-law RAG.

### LSA-022 — HIGH — 145/2020/NĐ-CP

- **Vị trí:** status/amended_by; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Còn hiệu lực; amended_by=null.
- **Đối chiếu:** CSDL liệt kê sửa đổi/bãi bỏ một phần bởi 35/2022,10/2024,129/2025. Bằng chứng ở đây là nội dung trang chính thức được công cụ tìm kiếm lập chỉ mục; không tải được trang trực tiếp. Chưa xác nhận đầy đủ toàn bộ chuỗi sửa đổi đến ngày kiểm toán.
- **Nguồn:** https://vbpl.moj.gov.vn/bolaodong/Pages/vbpq-thuoctinh.aspx?ItemID=152668&Keyword=&dvid=318
- **Bằng chứng cục bộ:** search_status_evidence.json
- **Ảnh hưởng Legal Chat:** Che mất lịch sử sửa đổi và có thể áp dụng nhầm điều khoản cũ.
- **Khắc phục:** Ghi trạng thái hiệu lực một phần và nguồn chứng cứ; hoàn tất đối chiếu từng sửa đổi trước khi cho phép current-law RAG.

### LSA-023 — MEDIUM — ALL

- **Vị trí:** source_url của 15/15 metadata và manifest; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** 15 deep-link vbpl.vn đều nhận HTTP 200 nhưng final_url=https://vbpl.vn/; không chứa số hiệu văn bản.
- **Đối chiếu:** Trang chủ cổng mới không phải bản đối chiếu đúng văn bản. Đã tìm nguồn thay thế chính thức riêng cho từng văn bản.
- **Nguồn:** https://vbpl.vn/
- **Bằng chứng cục bộ:** source_download_manifest.json: *_metadata; các response HTML và SHA-256 lưu nguyên trạng
- **Ảnh hưởng Legal Chat:** Mất đường truy xuất công khai; bộ kiểm tra chỉ xét status_code có thể cho PASS sai.
- **Khắc phục:** Lưu requested_url/final_url, định danh văn bản và bản tải bất biến; kiểm tra nội dung định danh sau redirect.

### LSA-024 — MEDIUM — 10/2016/TT-BGDĐT

- **Vị trí:** title trong metadata/manifest/law_name; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Quy chế công tác học sinh, sinh viên đối với ngành đào tạo giáo viên... và các ngành đào tạo trình độ đại học hệ chính quy.
- **Đối chiếu:** Tên chính thức: Ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=184784
- **Bằng chứng cục bộ:** sources/TT_10_2016_TT_BGDDT_official.txt; PDF trang 1
- **Ảnh hưởng Legal Chat:** Mô tả nhầm phạm vi đối tượng; header của 30 chunk kế thừa tên sai.
- **Khắc phục:** Tách official_title chính xác khỏi display_title hoặc mô tả lĩnh vực.

### LSA-025 — MEDIUM — 12/2022/NĐ-CP

- **Vị trí:** metadata.total_articles; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** 57
- **Đối chiếu:** 64 Điều thân
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=205182
- **Bằng chứng cục bộ:** PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn
- **Ảnh hưởng Legal Chat:** Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.
- **Khắc phục:** Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.

### LSA-026 — MEDIUM — 74/2024/NĐ-CP

- **Vị trí:** metadata.total_articles; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** 6
- **Đối chiếu:** 5 Điều thân
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=210536
- **Bằng chứng cục bộ:** PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn
- **Ảnh hưởng Legal Chat:** Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.
- **Khắc phục:** Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.

### LSA-027 — MEDIUM — 38/2022/NĐ-CP

- **Vị trí:** metadata.total_articles; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** 6
- **Đối chiếu:** 5 Điều thân
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=205950
- **Bằng chứng cục bộ:** PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn
- **Ảnh hưởng Legal Chat:** Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.
- **Khắc phục:** Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.

### LSA-028 — MEDIUM — 08/2021/TT-BGDĐT

- **Vị trí:** metadata.total_articles; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** 24
- **Đối chiếu:** 3 Điều thân + 22 Điều Quy chế
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=203159
- **Bằng chứng cục bộ:** PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn
- **Ảnh hưởng Legal Chat:** Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.
- **Khắc phục:** Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.

### LSA-029 — MEDIUM — 10/2016/TT-BGDĐT

- **Vị trí:** metadata.total_articles; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** 18
- **Đối chiếu:** 3 Điều thân + 23 Điều Quy chế
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=184784
- **Bằng chứng cục bộ:** PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn
- **Ảnh hưởng Legal Chat:** Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.
- **Khắc phục:** Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.

### LSA-030 — MEDIUM — 25/2018/TT-BCT

- **Vị trí:** metadata.total_articles; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** 5
- **Đối chiếu:** 2 Điều thân
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=195145
- **Bằng chứng cục bộ:** PDF chính thức trong attachment_download_manifest.json; article_source_comparisons.csv; cần phân biệt thân/phụ lục/trích dẫn
- **Ảnh hưởng Legal Chat:** Kỳ vọng bao phủ sai; có thể bỏ sót hoặc báo thiếu Điều giả.
- **Khắc phục:** Định nghĩa rõ main_article_count/attached_regulation_article_count; tạo ground truth độc lập từ nguồn.

### LSA-031 — MEDIUM — 97/2023/NĐ-CP

- **Vị trí:** title; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Tên kết thúc bằng dấu ... sau cụm quản lý học phí.
- **Đối chiếu:** Trang nguồn chính thức ghi đầy đủ tên văn bản sửa đổi Nghị định 81.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=209344
- **Bằng chứng cục bộ:** sources/ND_97_2023_ND_CP_official.txt
- **Ảnh hưởng Legal Chat:** Tên đầy đủ không được lưu; citation và tra cứu khó tái lập.
- **Khắc phục:** Lưu official_title đầy đủ và display_title rút gọn ở trường riêng.

### LSA-032 — MEDIUM — 27/2023/QH15

- **Vị trí:** Điều 197 khoản 1; metadata.effective_date/amended_by; tệp: `data_pipeline/data/law_metadata.json`.
- **Hiện có:** Raw bản gốc ghi 01/01/2025, metadata ghi 01/08/2024 nhưng amended_by=null.
- **Đối chiếu:** Ngày 01/08/2024 trong metadata là đúng theo Điều 2 Luật 43/2024/QH15; bản gốc được giữ lịch sử là hợp lệ. Thiếu quan hệ phiên bản giải thích khác biệt, không phải lỗi bắt buộc phải sửa raw thành bản mới.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=211201
- **Bằng chứng cục bộ:** sources/LUAT_27_2023_QH15_attachment_2.pdf Điều 197; sources/status_43_2024_pdf_1.ocr.txt Điều 2
- **Ảnh hưởng Legal Chat:** Chatbot có thể nhầm thời điểm áp dụng khi đọc body so với metadata.
- **Khắc phục:** Ghi version_kind=original, sửa amended_by/validity events và phạm vi thời gian; không ghi đè nguyên văn bản gốc.

### LSA-033 — MEDIUM — ALL

- **Vị trí:** Chuỗi nguồn raw→nguồn pháp lý gốc; tệp: `data_pipeline/data/law_metadata.json; data_pipeline/data/01_raw/manifest.csv; data_pipeline/utils/collect_scoped_laws.py; data_pipeline/utils/upgrade_fulltext_corpus.py`.
- **Hiện có:** Có hash raw và URL khai báo, nhưng không có bản HTTP/PDF gốc, redirect, phương thức trích xuất và thời điểm tải cho từng raw. 13 raw được chép từ cache .txt; 2 raw khớp chuỗi viết sẵn trong script.
- **Đối chiếu:** Các bản tải chính thức trong lần audit chứng minh nguồn đối chiếu, không chứng minh ngược lần thu thập ban đầu dùng đúng nguồn/phiên bản.
- **Nguồn:** Kiểm tra nội bộ; đối chiếu nguồn từng văn bản ở mục 4.
- **Bằng chứng cục bộ:** collect_scoped_laws.py; upgrade_fulltext_corpus.py DOC_MAPPING; scratch/crawled_raw_html; lineage_checks.json
- **Ảnh hưởng Legal Chat:** Nguồn gốc lịch sử của 15 raw vẫn UNVERIFIED; khó tái lập nghiên cứu.
- **Khắc phục:** Lưu tệp nguồn bất biến, extraction_method/version, retrieved_at, source_hash và output_hash; không sửa nhật ký cũ để giả lập bằng chứng quá khứ.

### LSA-034 — MEDIUM — 145/2020/NĐ-CP

- **Vị trí:** Reverse join chunk→record trong Phụ lục III; tệp: `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** 3 nhóm có cùng law_id/article_number/is_annex/annex_title, mỗi nhóm ứng với 2 record; chunk không lưu record_id.
- **Đối chiếu:** Hai mẫu khác nhau có thể đánh lại cùng số Điều; cần định danh mẫu/phụ lục và khóa record nguồn.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=201967
- **Bằng chứng cục bộ:** lineage_checks.json: ambiguous_article_groups; toàn bộ 1.825 chunk thiếu record_id
- **Ảnh hưởng Legal Chat:** Join theo số Điều không đủ để xác định duy nhất node nguồn dù chunk_id không trùng.
- **Khắc phục:** Lưu source_record_id, component_id, template_id và span; không dựa riêng số Điều để ghép nguồn.

### LSA-035 — HIGH — ALL

- **Vị trí:** Các báo cáo PASS hiện có và quality metrics; tệp: `docs/corpus_manifest_report.md; data_pipeline/data/01_raw/manifest.csv; data_pipeline/utils/clean_legal_noise.py; data_pipeline/utils/export_chunks.py; tests/test_statutory_tree_integrity.py`.
- **Hiện có:** Manifest 15/15 PASS; báo cáo cũ nói toàn văn/toàn vẹn 100%. Test còn miễn kiểm tra gap cho riêng TT08. norm_fidelity chỉ xét cleaned_body nằm trong cleaned_text; word recall dùng tập từ.
- **Đối chiếu:** Những phép kiểm này không xác nhận tính chính thống, đúng phiên bản, số lần từ xuất hiện, thứ tự hay khoản bị mất ngoài ARTICLE.
- **Nguồn:** Kiểm tra nội bộ; đối chiếu nguồn từng văn bản ở mục 4.
- **Bằng chứng cục bộ:** docs/corpus_manifest_report.md; clean_legal_noise.py; export_chunks.py compute_word_recall; tests/test_statutory_tree_integrity.py; existing_tests.log
- **Ảnh hưởng Legal Chat:** 190 test đạt vẫn cho qua ít nhất 4 nhóm sai nội dung trọng yếu; nhãn PASS dễ gây tin cậy quá mức.
- **Khắc phục:** Tách pipeline_check_status khỏi legal_source_verification; ground truth độc lập, kiểm tra chuỗi theo thứ tự và chứng cứ nguồn.

### LSA-036 — LOW — 74/2024/NĐ-CP

- **Vị trí:** Cuối Điều 5 trong raw/JSONL; tệp: `data_pipeline/data/01_raw/labor/74_2024_ND_CP_Luong_Toi_Thieu.txt; data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl; data_pipeline/data/03_chunks/legal_chunks.jsonl`.
- **Hiện có:** Câu Các Bộ trưởng, Thủ trưởng... chịu trách nhiệm thi hành xuất hiện hai lần liên tiếp.
- **Đối chiếu:** PDF trang 4 chỉ có một lần; nội dung trách nhiệm không đổi nhưng đoạn bị nhân đôi.
- **Nguồn:** https://vanban.chinhphu.vn/?pageid=27160&docid=210536
- **Bằng chứng cục bộ:** sources/ND_74_2024_ND_CP_attachment_1.pdf trang 4; review_pages/*page4.png
- **Ảnh hưởng Legal Chat:** Nhiễu nội dung và có thể tăng trọng số truy xuất; chưa thấy thay đổi quyền/nghĩa vụ ở đoạn này.
- **Khắc phục:** Xóa bản lặp ở bản sửa riêng sau đối chiếu; giữ raw ban đầu.

### LSA-037 — LOW — ALL

- **Vị trí:** Raw→02_clean: chuẩn hóa trình bày; tệp: `data_pipeline/data/02_clean/; data_pipeline/utils/clean_and_preprocess.py`.
- **Hiện có:** Nối dấu phân cách đầu trang vào Số hiệu; bỏ soft hyphen; bỏ một số dấu nối năm học.
- **Đối chiếu:** Không phát hiện mất số tiền/tuổi/tỷ lệ trong các vùng thay đổi raw→02_clean đã liệt kê; khác biệt chính ở trình bày. Việc raw đã sai từ trước không được bước clean sửa.
- **Nguồn:** Kiểm tra nội bộ; đối chiếu nguồn từng văn bản ở mục 4.
- **Bằng chứng cục bộ:** raw_to_clean_differences.json
- **Ảnh hưởng Legal Chat:** Rủi ro chủ yếu ở khả năng đọc/đối chiếu; không đánh đồng với lỗi nội dung đã xác nhận.
- **Khắc phục:** Giữ chính sách chuẩn hóa có phiên bản; lưu patch/diff và bảng biểu có cấu trúc.

## 11. Bao phủ và giới hạn

| Chỉ tiêu | Kết quả | Cách hiểu |
|---|---|---|
| Định danh được nguồn đối chiếu chính thức | 15/15 = 100% | Trang nguồn + PDF đã tải; không xác nhận provenance lịch sử |
| Xác minh cách tải của raw lịch sử | 0/15 = 0% | UNVERIFIED; các PDF audit được tải mới |
| Văn bản có screening nội dung toàn bộ record | 15/15 = 100% | So sánh tự động, có OCR và kết quả cần review |
| Văn bản đối chiếu pháp lý đầy đủ mọi Khoản/Điểm/phụ lục | 0/15 = 0% | Không có văn bản đủ điều kiện PASS |
| Record ghép được số Điều vào nguồn | 1497/1502 = 99.67% | Chỉ alignment theo số; có trường hợp trùng ứng viên |
| Record khớp chuỗi chuẩn hóa nguồn trích xuất | 284/1502 = 18.91% | Không phải tỷ lệ Điều đã thẩm định pháp lý |
| Điều được chứng nhận đầy đủ nội dung pháp lý/phiên bản | 0/1502 = 0% | Lỗi trọng yếu đã xác nhận không đồng nghĩa mọi phần còn lại đã kiểm xong |
| Văn bản thiếu chứng nhận toàn văn | 15/15 | Gồm 14 FAIL và 1 UNVERIFIED; không chỉ 1 văn bản còn hạn chế |
| Hash corpus gốc không thay đổi | 70/70 | Raw, clean, AST, JSONL, metadata, manifest và validation được giữ nguyên |

Giới hạn: OCR tiếng Việt có lỗi, đôi khi nhận nhầm cả dòng; PDF text-layer của Công báo có khoảng trắng tách âm tiết. Fuzzy matching chỉ xếp ứng viên, không chấm đúng pháp luật. Chưa đọc thủ công tất cả bảng, phụ lục, Điều/Khoản/Điểm, toàn chuỗi sửa đổi đến 26/10/2026; chưa kiểm tra nội dung đang nằm trong Qdrant/BM25 hay đối chiếu với index chạy thật. Dữ liệu trong hệ thống phục vụ có thể khác JSONL tại repo.

## 12. Dataset đủ tin cậy cho mục đích nào?

**Chưa đủ cho nghiên cứu tuyên bố corpus pháp luật nguyên văn/chính xác, đánh giá chất lượng tư vấn pháp lý hoặc hỏi đáp pháp luật hiện hành.** Có thể dùng như dữ liệu lỗi có nhãn để nghiên cứu kiểm tra pipeline, hoặc thử nghiệm kỹ thuật nội bộ sau khi công bố đầy đủ hạn chế. Không dùng nhãn PASS cũ làm gold standard hay dùng nội dung này để chứng minh kết luận pháp lý.

Nghiên cứu lịch sử chỉ khả thi sau khi phục hồi nguồn đúng, đủ phụ lục và quản lý phiên bản; không cần thay toàn bộ bản gốc bằng bản mới nhất. Các luật hết hiệu lực vẫn có giá trị nghiên cứu và có thể áp dụng cho sự kiện quá khứ theo quy định chuyển tiếp.

## 13. Kế hoạch khắc phục theo ưu tiên

1. **P0 — chặn lỗi nội dung:** cách ly 4 chunk TT08 và 2 chunk QĐ2699; tạo bản sửa raw riêng từ nguồn đã lưu. Sửa parser PART; phục hồi Điều2 Luật Nhà ở khoản20–24 và Điều20 NĐ81; xuất lại AST/Điều/chunk vào thư mục mới, giữ bản trước audit.
2. **P0 — thời điểm áp dụng:** cập nhật quan hệ thay thế/sửa đổi cho lương, học phí, xử phạt, điện và giáo dục; thêm ngày tình huống/validity filter, xét chuyển tiếp; hoàn tất xác minh trước khi cho phép trả lời hiện hành.
3. **P1 — toàn văn và truy vết:** bổ sung các phụ lục thiếu; xuất cả bảng/danh mục/biểu mẫu không có Điều. Thêm khóa record/component/template, source span, URL nguồn đang dùng và hash bản gốc tải về.
4. **P1 — metadata:** sửa tên TT10, tên đầy đủ NĐ97 và 6 kỳ vọng số Điều; phân biệt thân/quy chế/phụ lục/trích dẫn; sửa cây ngữ cảnh của 209 Điều/275 chunk.
5. **P2 — xác minh độc lập:** đối chiếu mọi khoản/điểm và bảng từ nguồn, phân xử diff OCR, giữ kết quả từng đoạn và người/phương thức kiểm tra; chưa đủ thì UNVERIFIED. Tách chứng nhận pháp lý khỏi kiểm tra kỹ thuật.
6. **P2 — nghiệm thu:** test tái hiện hai câu Phần... bị nhận nhầm, mất khoản/ngoại lệ, phụ lục không có Điều, phiên bản và trùng số trong mẫu; kiểm tra độ bao phủ có thứ tự và số lần từ; rà soát nguồn trước khi cấp PASS. Chỉ rebuild chỉ mục phục vụ sau khi corpus sửa được nghiệm thu.

## Phụ lục: kiểm tra và tái lập

Đã chạy bộ test hiện có trong `/private/tmp/legal_source_audit_testcopy`, sao chép code/data/docs nhưng loại `.env` và thư mục audit để test ghi báo cáo/AST không đụng corpus gốc. Lệnh: `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false python -m pytest -q tests --ignore=tests/test_llm_connection.py --ignore=tests/test_database_health.py`. Lượt cuối: **190 passed in 112.89s**; [log](../data_pipeline/data/audit/existing_tests_final.log). Hai tệp tích hợp API/DB nằm ngoài audit nguồn, không gọi để tránh phụ thuộc dịch vụ bên ngoài.

Các công cụ audit bổ sung chỉ ghi vào audit/: `audit_source_downloads.py` (GET/--attachments), `audit_extract_pdfs.py` (pypdf, giữ marker trang), `audit_pdf_ocr.swift` (macOS PDFKit/Vision, tiếng Việt vi-VT theo danh sách hỗ trợ máy), `audit_dataset_lineage.py`, `audit_official_articles.py`, `write_legal_source_audit.py`. Chuẩn bị snapshot hash trước khi chạy lại lineage; giữ bản sources hiện tại để tái lập vì nguồn web có thể đổi. Các nguồn trạng thái bổ sung được liệt kê đầy đủ trong status_download_manifest.json/status_attachment_manifest.json.

SHA-256 chỉ kiểm tra tính bất biến và liên kết tệp; không so hash TXT với PDF để tuyên bố nội dung pháp luật giống nhau. Không có sửa đổi hoặc ghi đè corpus gốc trong lần audit này.
