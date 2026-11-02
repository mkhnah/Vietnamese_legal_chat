# PRE-AUDIT dataset SFT trước Task 5.4

Ngày kiểm tra: **31/10/2026, Asia/Ho_Chi_Minh**. Phạm vi: kiểm tra bản đang có trong workspace; chỉ đề xuất nhãn, chưa triển khai Task 5.4, chưa lọc/sửa/tái sinh/chia tập/huấn luyện.

## 1. Tổng quan và kết luận quyết định

**Chưa đủ điều kiện đưa toàn bộ dataset vào tập sạch.** Đã đọc toàn bộ 2.500 dòng SFT và đối chiếu với 1.525 bản ghi nguồn, danh mục 15 văn bản và benchmark 150 câu. Validator hiện có trả về 2.500 hợp lệ về kỹ thuật, nhưng pre-audit phát hiện 3 mẫu có nội dung trả lời thiếu rõ ràng mà validator này chấp nhận.

| Phân loại đề xuất | Số mẫu | Ý nghĩa |
| --- | --- | --- |
| PASS | 0 | Chưa mẫu nào có đủ bằng chứng về chất lượng nội dung và phạm vi pháp lý để chứng nhận tập sạch |
| REVIEW | 2497 | Không có lỗi REJECT đã xác nhận; còn cần thẩm định ngữ nghĩa/pháp lý và các rủi ro bên dưới |
| REJECT | 3 | Dòng 678, 951, 2179; giữ nguyên mẫu gốc, chỉ đề xuất loại khỏi bản sạch trong Task 5.4 |
| Tổng | 2500 | Ba nhãn loại trừ lẫn nhau; có sổ phân loại từng sample_id ở Phụ lục C |

REJECT ưu tiên hơn REVIEW; không suy ra PASS từ việc không tìm thấy lỗi. REVIEW không đồng nghĩa mẫu sai pháp luật. Hiệu lực hiện hành của từng quy định tại 31/10/2026: **NOT_VERIFIED**; độ đúng pháp lý độc lập của toàn bộ mẫu: **NOT_VERIFIED**. Các số 2.497/3 là phân loại kiểm tra đề xuất, không ghi vào metadata gốc.

| Chỉ tiêu đo trực tiếp | Giá trị |
| --- | --- |
| Dung lượng JSONL | 17,550,439 bytes |
| Dòng / JSON object đọc được | 2500 |
| Bản ghi Điều nguồn | 1525 |
| Nguồn được load_sources(strict=True) chấp nhận | 1492 |
| Nguồn không được chọn làm nguồn SFT | 15 amendment_requires_review; 18 form_template_not_legal_rule |
| Văn bản có mẫu SFT / văn bản trong catalog | 13 / 15 |
| source_record_id khác nhau trong SFT | 1116 |
| Mẫu sinh bằng template | 2500 (100%) |

33 bản ghi nguồn bị loader loại là hành vi thiết kế của Task 5.3, không phải 33 lỗi trong dataset SFT hiện tại. Không chạy lại generator, kể cả dry-run. Các báo cáo 5.3 được dùng để đối chiếu lịch sử; số liệu dưới đây được tính lại từ JSONL hiện có.

### 1.1. Phân bố thực tế

| Domain | Số mẫu | Tỷ lệ |
| --- | --- | --- |
| education | 440 | 17.60% |
| housing | 1210 | 48.40% |
| labor | 850 | 34.00% |

| Instruction type | Số mẫu | Tỷ lệ |
| --- | --- | --- |
| conditions | 575 | 23.00% |
| direct | 709 | 28.36% |
| exceptions | 309 | 12.36% |
| practical_checklist | 85 | 3.40% |
| responsibilities | 411 | 16.44% |
| rights | 411 | 16.44% |

| Domain | conditions | direct | exceptions | practical_checklist | responsibilities | rights |
| --- | --- | --- | --- | --- | --- | --- |
| education | 102 | 237 | 13 | 13 | 45 | 30 |
| labor | 236 | 236 | 60 | 43 | 130 | 145 |
| housing | 237 | 236 | 236 | 29 | 236 | 236 |

| law_id | Số mẫu | Tỷ lệ | Trạng thái catalog đang khai báo |
| --- | --- | --- | --- |
| 08/2021/TT-BGDĐT | 83 | 3.32% | Còn hiệu lực |
| 10/2016/TT-BGDĐT | 63 | 2.52% | Hết hiệu lực |
| 12/2022/NĐ-CP | 194 | 7.76% | Hết hiệu lực |
| 145/2020/NĐ-CP | 254 | 10.16% | Hết hiệu lực một phần |
| 25/2018/TT-BCT | 0 | 0.00% | Hết hiệu lực |
| 2699/QĐ-BCT | 0 | 0.00% | Biểu giá đã được thay thế |
| 27/2023/QH15 | 442 | 17.68% | Hết hiệu lực một phần |
| 34/2018/QH14 | 2 | 0.08% | Còn hiệu lực |
| 38/2022/NĐ-CP | 3 | 0.12% | Hết hiệu lực |
| 43/2019/QH14 | 208 | 8.32% | Còn hiệu lực |
| 45/2019/QH14 | 395 | 15.80% | Hết hiệu lực một phần |
| 74/2024/NĐ-CP | 4 | 0.16% | Hết hiệu lực |
| 81/2021/NĐ-CP | 83 | 3.32% | Hết hiệu lực |
| 91/2015/QH13 | 768 | 30.72% | Còn hiệu lực |
| 97/2023/NĐ-CP | 1 | 0.04% | Hết hiệu lực |

housing/education = 1210/440 = **2,75 lần**; practical_checklist chỉ 85/2500. Riêng BLDS có 768/2500 = **30,72%**. Đây là mất cân bằng đo được, chưa chứng minh tự thân một tỷ lệ là sai. Nhãn housing bao gồm toàn bộ nhiều nội dung dân sự: dòng 8 hỏi người không được công chứng/chứng thực di chúc (Điều 637 BLDS), không phải tình huống thuê trọ. Cần duyệt mức phù hợp domain; không tự đổi nhãn. Hai văn bản không góp mẫu là 25/2018/TT-BCT và 2699/QĐ-BCT; thiếu bao phủ khác với lỗi citation.

## 2. Schema, kiểu dữ liệu, encoding và metadata

Phương pháp: đọc bytes, giải mã UTF-8 strict; parse từng dòng với phát hiện khóa JSON trùng; duyệt đệ quy chuỗi để so với Unicode NFC; kiểm trường/type/null, định dạng số và ngày, hash và ID. Bổ sung đối chiếu toàn bộ metadata với nguồn/catalog qua validator hiện có. Không chuẩn hóa rồi ghi lại dữ liệu.

| Phép kiểm | Kết quả |
| --- | --- |
| Lỗi UTF-8 / BOM / ký tự thay thế U+FFFD | 0 / không có / 0 mẫu |
| Dòng trắng / JSON lỗi / khóa JSON trùng | 0 / 0 / 0 |
| Object không đúng 4 khóa instruction,input,output,metadata | 0 |
| instruction/input/output sai kiểu, rỗng hoặc chỉ khoảng trắng | 0 |
| Metadata thiếu trường so với schema thực của generator | 0; mỗi mẫu đủ 36 trường |
| sample_id trùng / ID ổn định không khớp | 0 / 0 |
| Chuỗi SFT không ở NFC | 0 trường; kiểm đệ quy toàn bộ mẫu |
| full_content/law_name nguồn không ở NFC | 0 bản ghi trong 1525 |
| Sai kiểu/giá trị số Điều, Khoản, Điểm, bool phụ lục | 0 lỗi phát hiện |
| Sai hex SHA-256, ngày ISO, source_span hoặc nguồn artifact rỗng | 0 lỗi phát hiện |
| Sai bộ giá trị source_status / law_number khác law_id | 0 / 0 |
| Metadata khác dữ liệu generator dựng từ nguồn/catalog | 0 (theo hợp đồng hash/template hiện tại) |

### 2.1. Trường được yêu cầu và tên thực tế

| Tên trong yêu cầu | Tên thực tế / phép đối chiếu |
| --- | --- |
| law_id, law_name, article_number, clause_number | metadata cùng tên; nối source_record_id, giữ component phụ lục và đối chiếu nguồn |
| point_number | metadata.point; nối clauses[].points[].point_number |
| source_excerpt | metadata.supporting_quote; so sánh nội dung khoản/điểm/Điều và vị trí nhãn |
| parent_context | metadata.parent_context; kiểm tiêu đề và phần dẫn với nguồn, bổ sung xét cấu trúc cha–con |
| source_hash | SHA-256 bytes file raw theo catalog.file_raw_path; đối chiếu artifact/extraction manifest |
| source_content_sha256 | Có ở cả hai tầng nhưng công thức khác nhau; xem mục 2.3 |

Không coi point_number/source_excerpt thiếu schema chỉ vì tên thực tế là point/supporting_quote. source_record_id là liên kết nhiều-một nên được phép lặp giữa các mẫu; khóa duy nhất của mẫu là metadata.sample_id.

| Metadata | Kiểu / số lượng quan sát | Null |
| --- | --- | --- |
| sample_id | str: 2500 | 0 |
| domain | str: 2500 | 0 |
| law_id | str: 2500 | 0 |
| law_name | str: 2500 | 0 |
| law_number | str: 2500 | 0 |
| catalog_id | str: 2500 | 0 |
| article_number | int: 2500 | 0 |
| clause_number | NoneType: 160, int: 2340 | 160 |
| point | NoneType: 1933, str: 567 | 1933 |
| is_annex | bool: 2500 | 0 |
| annex_title | NoneType: 2355, str: 145 | 2355 |
| source_record_id | str: 2500 | 0 |
| source_record_id_origin | str: 2500 | 0 |
| source_content_sha256 | str: 2500 | 0 |
| source_file | str: 2500 | 0 |
| source_hash | str: 2500 | 0 |
| source_url | str: 2500 | 0 |
| source_artifacts | list: 2500 | 0 |
| source_span | dict: 2500 | 0 |
| temporal_scope | str: 2500 | 0 |
| document_component_id | str: 2500 | 0 |
| valid_from | str: 2500 | 0 |
| valid_to | NoneType: 2152, str: 348 | 2152 |
| version_kind | str: 2500 | 0 |
| current_law_eligible | bool: 2500 | 0 |
| source_verification | dict: 2500 | 0 |
| supporting_quote | str: 2500 | 0 |
| parent_context | str: 2500 | 0 |
| generation_method | str: 2500 | 0 |
| generator_version | str: 2500 | 0 |
| instruction_type | str: 2500 | 0 |
| source_status | dict: 2500 | 0 |
| corpus_declared_status | str: 2500 | 0 |
| catalog_declared_status | str: 2500 | 0 |
| issue_date | str: 2500 | 0 |
| effective_date | str: 2500 | 0 |

### 2.2. Ý nghĩa null

clause_number=null ở 160 mẫu là đơn vị cả Điều; point=null ở 1.933 mẫu là không chọn một điểm riêng; annex_title=null ở 2.355 mẫu khớp is_annex=false. Đây là null hợp lệ. valid_to=null ở 2.152 mẫu chỉ biểu thị không có mốc kết thúc trong bản chụp, **không phải bằng chứng còn hiệu lực**. Không có null ở law_id, law_name, supporting_quote, parent_context, source_hash hoặc source_url.

### 2.3. Bất nhất công thức hash nội dung giữa hai tầng

**2.500/2.500 mẫu** có metadata.source_content_sha256 khác trường cùng tên của bản ghi nguồn. Đây không phải source_hash bị sai: hash file raw vẫn khớp. Nguyên nhân xác định từ code:

```python
# parsed_legal_articles.jsonl / validate_official_corpus.py
sha256(full_content.encode("utf-8")).hexdigest()
# SFT / create_sft_dataset.py::digest
sha256(json.dumps(full_content, ensure_ascii=False,
                  sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
```

Hai công thức đều tái lập được nhưng cùng tên trường dễ làm công cụ provenance nối sai. Không đánh REJECT chỉ vì khác hợp đồng hash đã được generator dùng nhất quán. Task 5.4 cần đặc tả/phiên bản hóa ý nghĩa hash trong báo cáo hoặc schema đích; không ghi đè hash trong dữ liệu hiện tại.

## 3. Định dạng ba phần và chất lượng nội dung từng phần

Tách phần theo đúng ba heading, kiểm đúng một lần/heading, đúng thứ tự, không có prefix ngoài cấu trúc, phần không rỗng; so toàn bộ output với template được tái dựng trong bộ nhớ để phát hiện cả suffix bị thêm. So trùng chính xác nội dung các phần sau chuẩn hóa. Đối chiếu kết luận với supporting_quote và parent_context; phần căn cứ phải có tên, số hiệu, Điều và Khoản/Điểm khi áp dụng. Đây là kiểm tra hỗ trợ trích xuất; không phải kiểm định suy luận pháp lý.

| Loại lỗi / đánh giá | Số mẫu | Kết luận |
| --- | --- | --- |
| Thiếu, lặp heading; sai thứ tự | 0 | Không phát hiện |
| Phần rỗng hoặc chỉ có heading | 0 | Không phát hiện |
| Nội dung trước heading đầu / phần thêm khác template | 0 | Không phát hiện theo hợp đồng template |
| Hai phần trùng nguyên nội dung | 0 | Không phát hiện; tương đương ngữ nghĩa chưa kiểm độc lập |
| Căn cứ thiếu thông tin định danh cụ thể | 0 | Có law_name, law_id và vị trí quy định |
| Kết luận không chứa quote/context theo metadata | 0 | Đủ bằng chứng sao chép kỹ thuật |
| Kết luận thiếu nội dung rõ ràng | 3 | Dòng 678, 951, 2179; chi tiết mục 5 |
| Lời khuyên có văn bản và hành động đề xuất | 2500 | Không rỗng; không đặt thêm quy phạm trong template |
| Lời khuyên dùng nội dung cố định theo loại | 2500 | Chỉ 6 đoạn khác nhau; chưa đạt tiêu chí hướng dẫn theo tình huống |
| Độ phù hợp ngữ nghĩa/pháp lý đầy đủ của kết luận | 2500 | NOT_VERIFIED ở cấp chứng nhận; có sàng lọc máy và đọc mẫu |

Căn cứ được định danh cụ thể nhưng không trích lại điều khoản trong phần “Căn cứ pháp lý”; nguyên văn nằm trong “Kết luận”. Đây là thiết kế trích xuất, không bị coi thiếu heading. Tuy nhiên, ba phần đủ không bảo đảm kết luận hoàn chỉnh: ba trường hợp REJECT đều có đủ ba heading và footer hoàn chỉnh.

Lời khuyên có hành động như lưu tài liệu/đối chiếu điều kiện nhưng không xác định tài liệu, thủ tục, cơ quan hay bước phù hợp cho từng câu hỏi. Đánh giá: **có nội dung thực hành cơ bản, giá trị giải thích riêng cho câu hỏi chưa đủ**; không gán 2.500 lỗi rỗng hoặc 2.500 hallucination.

## 4. Căn cứ pháp lý và khả năng truy xuất nguồn

### 4.1. Kết quả đối chiếu toàn bộ

Đọc trực tiếp corpus để so law_id/law_name/Điều; giải Khoản và Điểm qua cấu trúc nguồn và nhãn có vị trí trong full_content. So supporting_quote bằng nội dung đầy đủ tương ứng và substring; so parent_context từng dòng. load_sources(strict=True) và validate_source_records kiểm nhãn có thứ tự, hash artifact/raw, đoạn dòng source_span và danh tính văn bản. Chỉ gọi hàm đọc/kiểm định; không gọi run_validation mặc định vì hàm đó ghi file.

| Tầng bằng chứng | Kết quả | Giới hạn |
| --- | --- | --- |
| Citation tồn tại trong corpus | 2500/2500 | Đủ record/component/Điều; 2340 có Khoản, 567 có Điểm |
| Quote khớp đơn vị nguồn | 2500/2500 | Khớp bản được lưu; bản nguồn vẫn có thể thiếu/sai |
| law_id/law_name và metadata trỏ nhầm nguồn | 0 lỗi đối chiếu | law_name có các chú thích phạm vi của catalog; không bảo đảm đúng tên chính thức |
| parent_context khớp chuỗi nguồn | 2500/2500 | Không chứng minh đủ mọi cấp cha; có 6 trường hợp ở mục 4.2 |
| Hash/artifact/raw/source_span nguồn | 1525 bản ghi; 0 lỗi validate_source_records | Đối chiếu tệp lưu trữ, không xác thực chữ ký số hoặc bản công bố độc lập cho từng Điều |
| Output thêm hoặc sửa văn so với template cho phép | 0 | Không loại trừ nguồn lỗi hoặc template hỏi sai mục tiêu |
| Diễn giải chính xác về pháp lý | NOT_VERIFIED (2500 mẫu) | Không có duyệt chuyên gia; không có diễn giải tự do ngoài template |
| Hiệu lực của quy định tại 31/10/2026 | NOT_VERIFIED (2500 mẫu) | Không kiểm đủ chuỗi sửa đổi, đính chính, hợp nhất, chuyển tiếp và từng phạm vi áp dụng |

Không có bằng chứng số tiền/thời hạn tự tạo ngoài template: kết luận là nguyên văn, phần lời khuyên ghi rõ là đề xuất. Tuy vậy, **không được kết luận “zero hallucination” hoặc “đúng pháp luật 100%”** từ phép so chuỗi. Dòng 951 và 2179 chứng minh một mẫu có thể hoàn toàn khớp corpus mà vẫn sai chất lượng nội dung.

### 4.2. Thiếu cấp cha khi tách điểm có hậu tố số

Có **6 mẫu** point mang nhãn c1/c3/a1/a2/a4/a5; tất cả không mang đoạn dẫn của điểm c/a vào parent_context/output. Toàn Điều vẫn có trong input. Đây là rủi ro mất phạm vi khi mô hình học câu trả lời tách rời; đề xuất REVIEW, chưa tự kết luận quy tắc pháp lý sai.

| Dòng | sample_id | Vị trí |
| --- | --- | --- |
| 91 | sft_31971ca8f8c91f738b9f061a | 145/2020/NĐ-CP, Điều 8, khoản 4, điểm c1 |
| 792 | sft_81c4e11f4b81583895e8c4f9 | 145/2020/NĐ-CP, Điều 8, khoản 4, điểm c3 |
| 1706 | sft_ad6307bd69c5401ec2711af5 | 145/2020/NĐ-CP, Điều 38, khoản 2, điểm a5 |
| 2058 | sft_dfd8fa4d51f29c63a43b8f99 | 145/2020/NĐ-CP, Điều 54, khoản 1, điểm a4 |
| 2094 | sft_8633c72bef74fbc2c4320f17 | 145/2020/NĐ-CP, Điều 38, khoản 2, điểm a2 |
| 2147 | sft_9544978ddfb08040ad38629e | 145/2020/NĐ-CP, Điều 38, khoản 2, điểm a1 |

Ví dụ dòng 792 trích c3 khoản 4 Điều 8 NĐ145 nhưng phần dẫn c về người lao động tiếp tục làm việc sau tái cấu trúc không có trong câu trả lời; câu chuyện phạm vi nằm trong input. Đồng thời dòng 678 lấy riêng phần dẫn c mà không kèm c1–c3 (REJECT ở mục 5).

### 4.3. Trạng thái thời gian đang khai báo

| catalog_declared_status | Mẫu | Diễn giải được phép |
| --- | --- | --- |
| Còn hiệu lực | 1061 | Chỉ là nhãn sao từ catalog; chưa tái xác minh từng quy định đến ngày audit |
| Hết hiệu lực | 348 | Chỉ là nhãn sao từ catalog; chưa tái xác minh từng quy định đến ngày audit |
| Hết hiệu lực một phần | 1091 | Chỉ là nhãn sao từ catalog; chưa tái xác minh từng quy định đến ngày audit |

348 mẫu mang trạng thái “Hết hiệu lực” và valid_to có ngày trước ngày audit: NĐ12 (194), NĐ81 (83), TT10 (63), NĐ74 (4), NĐ38 (3), NĐ97 (1). 1.091 mẫu thuộc văn bản “Hết hiệu lực một phần” không thể suy ra tất cả các Điều được hỏi đều hết hiệu lực. 1.061 mẫu có nhãn “Còn hiệu lực” cũng chưa được chứng nhận tại 31/10/2026.

Toàn bộ mẫu có temporal_scope=document_snapshot, version_kind=original, current_law_eligible=false và independent_legal_review=false. Được phép nghiên cứu đọc bản lịch sử sau khi duyệt chất lượng; chưa được chuyển thành tư vấn hiện hành. Null valid_to và ngày “last_verified_at” của catalog không thay thế xác minh pháp lý. Metadata SFT không giữ version_relationships/validity_as_of của nguồn; cần tra lại nguồn/catalog khi kiểm duyệt.

### 4.4. Thông tư 08/2021 và Quyết định 2699/QĐ-BCT

**TT08:** corpus có 25 bản ghi: 3 Điều thân Thông tư và 22 Điều Quy chế. SFT có **83 mẫu**, gồm 82 mẫu Quy chế và 1 mẫu Điều 3 thân Thông tư (dòng 1676). Không có mẫu SFT hỏi Điều 2 thân Thông tư. Không nhầm Điều 2 Quy chế với Điều 2 Thông tư. Tệp PDF gốc được lưu và hash khớp manifest:

`data_pipeline/data/audit/remediation_20261026/official/TT_08_2021_TT_BGDDT/03_1.pdf`

SHA-256: `897169d108a247657f0f978d3251577ab5c15a66c5ea6b18a66ec171e8ed9695`.

Dòng **2197**, `sft_b364bb7218b0aa34f729d595`, khoản 4 Điều 7 Quy chế giữ đủ tỷ lệ **2/3** và **3/2** cùng phần dẫn. Không quan sát lỗi 10/30 tín chỉ của bản audit cũ trong mẫu này. Đây là đối chiếu bản corpus đã phục hồi, chưa phải xác minh toàn bộ 83 mẫu với từng trang PDF độc lập.

Catalog giữ quan hệ đính chính 2684/BGDĐT-GDĐH ngày 05/06/2024. [Trang Công báo chính thức](https://congbao.chinhphu.vn/van-ban/cong-van-so-2684-bgddt-gddh-42032.htm) xác nhận có văn bản đính chính. Không âm thầm áp dụng đính chính vào bản gốc. URL vbpl.vn dạng /van-ban/chi-tiet/147704 không truy cập được qua công cụ web trong phiên kiểm tra; trang Chính phủ dạng docid chỉ trả khung điều hướng. Vì vậy chưa dùng các trang đó để tuyên bố xác minh hiệu lực hiện hành: **NOT_VERIFIED**.

**QĐ2699:** có **4 Điều** trong parsed_legal_articles.jsonl, phụ lục giá nằm ở parsed_legal_supplements.jsonl, và **0 mẫu SFT**. Không quy lỗi QĐ2699 vào 2.500 mẫu vì tên văn bản từng có lỗi ở phiên bản trước. Benchmark có 5 câu dẫn văn bản này: TT_001, TT_016, TT_019, TT_022, TT_049. [Trang Bộ Công Thương](https://moit.gov.vn/van-ban-phap-luat/van-ban-dieu-hanh/quyet-dinh-quy-dinh-ve-gia-ban-dien.html) có số hiệu, ngày và tệp đính kèm; local artifact:

`data_pipeline/data/audit/sources/QD_2699_QD_BCT_attachment_1.pdf`

SHA-256: `88b40145eb1ca5d9f200b94c0c1b5579c5a960a885d682f9a825906be74af0db`.

Manifest ghi QĐ2699 được agent chép đối chiếu bằng mắt từ scan; chưa có nhập kép/chuyên gia độc lập. Chưa tái kiểm toàn phụ lục trong pre-audit SFT: **NOT_VERIFIED**. Catalog ghi biểu giá bị thay từ 10/05/2025; có [QĐ1279 trên máy chủ Bộ Công Thương](https://moit.gov.vn/upload/2005517/fck/files/QD1279-QD-BCT_7917a.pdf) và [thông báo áp dụng của EVN](https://pcdongnai.evnspc.vn/CMS_Article?AID=F02F21WEB-202505-0000000016&MID=F02-MNU202105-00000015). Chỉ chứng minh có mốc thay giá năm 2025; không suy ra biểu giá nào đang hiện hành tại 31/10/2026. Không chọn một số hiệu tồn tại làm bằng chứng đúng nội dung.

## 5. Truncated responses và nội dung mất

Không dùng độ dài làm điều kiện loại. Kiểm cả kết thúc output, kết thúc quote trong phần Kết luận, dấu hai chấm cần danh sách theo sau, liên từ/giới từ treo, dấu nháy và các marker token/ellipsis; so với nguồn và đọc lại ứng viên.

| Bộ phát hiện | Số mẫu | Đánh giá sau đối chiếu |
| --- | --- | --- |
| Output mất heading / kết thúc bất thường / thiếu dấu » | 0 / 0 / 0 | Footer template che được lỗi nằm trong quote |
| Quote kết thúc dấu hai chấm | 1 | Dòng 678: thiếu phần triển khai sau “như sau:” |
| Quote kết thúc bằng từ treo hoặc dấu phẩy | 2 | Dòng 951, 2179: thiếu thành phần câu |
| Quote không có dấu kết thúc tiêu chuẩn | 3 | 951, 1812, 2179; 1812 đủ câu về ngữ pháp, chỉ thiếu dấu chấm |
| Output chứa ellipsis/marker theo regex | 4 | 24, 1001, 1160, 1715; đều là dấu liệt kê trong nguồn/context, không chứng minh cắt token |
| Quote kết thúc dấu chấm phẩy | 507 | Thường là một điểm liệt kê hoàn chỉnh; không tự đánh truncated |
| Hợp các ứng viên colon/nonterminal/ellipsis/từ treo | 8 | Đọc lại 8 dòng; xác nhận 3 REJECT |
| Lỗi do giới hạn token khi sinh | NOT_VERIFIED / không có log finish_reason | Generator là template, không gọi LLM; chưa có bằng chứng cắt do sinh model |

### 5.1. Ba mẫu đề xuất REJECT

| Dòng / sample_id | Vị trí | Bằng chứng lỗi | Mức |
| --- | --- | --- | --- |
| 678 / sft_7d7baea19e379b6a7c140c3d | NĐ145, Điều 8, khoản 4, điểm c | Kết luận dừng ở “như sau:” trước các c1/c2/c3. Full input có nội dung đó nhưng output chỉ lấy phần dẫn. Lỗi chọn đơn vị/tách cấu trúc. | HIGH |
| 951 / sft_60be37aa35c1bda72deec2f5 | BLDS, Điều 374 | Quote kết thúc “… tài sản đã được gửi giữ tại”; thiếu nơi nhận gửi giữ và dẫn chiếu. Raw, cleaned, JSONL và HTML artifact cùng bị cụt. | CRITICAL |
| 2179 / sft_e62ca17ae0b36962456457d1 | Luật Nhà ở, Điều 191, khoản 17 | Quote kết thúc “… hoặc được Chính phủ,”; thiếu phần giao nhiệm vụ. Raw, cleaned, JSONL và HTML artifact cùng bị cụt. | CRITICAL |

Đã đọc trực tiếp hai HTML artifact bằng BeautifulSoup: đoạn thiếu có sẵn trong artifact, không chỉ phát sinh ở bước SFT. Hash chỉ bảo đảm bất biến bản thiếu đó. Có bằng chứng đối chiếu bổ sung:

- Điều 374 có phần tiếp về nơi nhận gửi giữ và khoản 2 Điều 355 trong [nguồn VBPL của Bộ Tư pháp](https://vbpl.moj.gov.vn/toaannhandantoicao/Pages/vbpq-toanvan.aspx?ItemID=95942&Keyword=91%2F2015%2FQH13) (nội dung chỉ mục tìm kiếm; mở trực tiếp trả 502) và [tài liệu giới thiệu BLDS trên Bộ Tư pháp](https://pbgdpl.moj.gov.vn/qt/tl-pbgdpl/Lists/Sach/Attachments/128/Tai%20lieu%20gioi%20thieu%20noi%20dung%20co%20ban%20BLDS%202015%20final.pdf). Việc thiếu ngữ pháp đã đủ làm REJECT; chưa tự chép lại câu đầy đủ vào corpus.
- Khoản 17 Điều 191 có đoạn tiếp về Thủ tướng giao nhiệm vụ trong [bản hợp nhất đăng Công báo năm 2025](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/2/44438/55432-1-2025525-52614-vbhn-vpqh.pdf). Nguồn đối chiếu khác phiên bản nên chỉ dùng bổ trợ nhận diện đoạn cụt, không dùng để tự sửa bản gốc hoặc xác nhận toàn bộ luật tại ngày audit.

**Ảnh hưởng lan vào input:** 17 mẫu dùng Điều 191, cùng có input toàn Điều chứa khoản 17 bị cụt; thêm dòng 951 là **18 mẫu** có input mang khiếm khuyết đã thấy. Chỉ 2 trong nhóm này có quote đáp án cụt rõ ràng; 16 mẫu còn lại giữ REVIEW với cờ SRC_INPUT. Không đánh REJECT toàn bộ 17 mẫu chỉ vì cùng Điều. Dòng 678 là trường hợp khác, nguồn có phần triển khai nhưng output không lấy.

### 5.2. False positive đã đọc lại

Dòng 1812, BLDS Điều 5 khoản 2: kết thúc “Bộ luật này”, đủ nội dung câu; không gọi là câu cụt chỉ vì thiếu dấu chấm. Dòng 24/1160/1715 dùng “...” cho danh sách; dòng 1001 có “...” trong parent_context của điều khoản chuyển tiếp. Không gán lỗi cắt token. Chưa chứng nhận toàn bộ nguồn không có thiếu sót ở giữa câu hoặc các lỗi ngôn ngữ khó phát hiện: **NOT_VERIFIED** ngoài các phép sàng lọc mô tả.

## 6. Deduplication ở ba cấp

### 6.1. Phương pháp và rủi ro ngưỡng

Exact: NFC + casefold + gộp whitespace; kiểm riêng instruction, input, output, bộ ba nội dung và evidence. Token dùng regex Unicode `\w+` (đơn vị từ cách trắng/âm tiết, không phải tách từ ngữ nghĩa tiếng Việt). Jaccard dùng tập shingles 5 token:

`J(A,B) = |A ∩ B| / |A ∪ B|`.

Đã tính đủ **3.123.750 cặp không thứ tự** cho mỗi góc nhìn bằng inverted index đếm giao; cặp không chung shingle có điểm 0. Không gộp mẫu hoặc xóa mẫu. So riêng câu hỏi, output đầy đủ, evidence=parent_context+supporting_quote và quote đơn lẻ. Ngưỡng 0,85 dùng tạo ứng viên; 0,70/0,80/0,90/0,95 dùng khảo sát độ nhạy. Các ngưỡng là cấu hình sàng lọc, chưa được hiệu chuẩn với nhãn chuyên gia.

Rủi ro trước khi áp dụng: câu hỏi có citation dài làm điểm giống cao dù khác khoản/điểm; footer/lời khuyên chung làm output giống cao; bỏ ngữ cảnh cha làm câu chữ giống nhau nhưng chủ thể hoặc loại tranh chấp khác. Một chữ “không”, một mức tiền hay ngày khác cũng có thể làm khác quy tắc. Không tự xóa theo Jaccard/embedding.

| Exact normalized | Nhóm trùng | Cặp | Mẫu liên quan | Bản dư nếu chỉ xét chuỗi |
| --- | --- | --- | --- | --- |
| instruction | 0 | 0 | 0 | 0 |
| input | 0 | 0 | 0 | 0 |
| output | 0 | 0 | 0 | 0 |
| triple | 0 | 0 | 0 | 0 |
| evidence | 0 | 0 | 0 | 0 |
| quote | 21 | 144 | 58 | 37 |
| sample_id | 0 | 0 | 0 | 0 |
| source_location | 620 | 3635 | 2004 | 1384 |

source_location trong bảng là (law_id, article_number, is_annex), chỉ mô tả chung căn cứ, **không phải trùng dữ liệu**. 21 nhóm quote giống nguyên văn có thể khác chủ thể/context; chưa có 37 bản được phép xóa. Exact thô cũng bằng 0 cho instruction/input/output/bộ ba vì so chuẩn hóa không phát hiện cặp nào.

| Jaccard ≥ | Câu hỏi: cặp / mẫu | Output đầy đủ: cặp / mẫu | Evidence: cặp / mẫu | Quote: cặp / mẫu |
| --- | --- | --- | --- | --- |
| 0.7 | 33306 / 1684 | 491 / 470 | 33 / 55 | 175 / 102 |
| 0.8 | 3193 / 601 | 64 / 90 | 7 / 14 | 167 / 87 |
| 0.85 | 501 / 196 | 13 / 26 | 0 / 0 | 154 / 78 |
| 0.9 | 54 / 48 | 1 / 2 | 0 / 0 | 149 / 68 |
| 0.95 | 18 / 30 | 0 / 0 | 0 / 0 | 147 / 64 |

### 6.2. Các ví dụ phân biệt cần giữ khi kiểm duyệt

| Cặp dòng | Quan sát | Phân loại đề xuất |
| --- | --- | --- |
| 1644 / 2436 | J câu hỏi 0,97402597; cùng Điều 10 TT10 nhưng điểm c là bước của khoa, điểm b là bước của chủ nhiệm lớp | Cùng mục tiêu template, nội dung thủ tục khác; REVIEW, không tự gộp |
| 835 / 872 | J output 0,90384615; quote giống hệt nhưng phần dẫn lần lượt Chánh Thanh tra Bộ / Sở | Khác chủ thể thẩm quyền; không phải exact duplicate mẫu |
| 380 / 1163 | Quote giống; Điều 197 về lợi ích, Điều 193 về quyền; J evidence 0,84210526 | Ngữ cảnh pháp lý khác, không xóa theo quote |
| 17 / 61 | Cùng câu “Chính phủ quy định chi tiết Điều này.” nhưng khác văn bản/Điều | Boilerplate nguồn chung; giá trị huấn luyện hạn chế, không tự kết luận cùng tình huống |

Không phát hiện bằng phép exact một mẫu lặp hoàn toàn. Các cặp “khác diễn đạt nhưng cùng mục tiêu huấn luyện” ở cấp ngữ nghĩa: **NOT_VERIFIED** toàn diện. 6 khung câu hỏi đo được cho thấy lặp mục tiêu hình thức; không phải bằng chứng mọi nội dung cùng nghĩa.

### 6.3. Embedding similarity

**NOT_VERIFIED, không có điểm embedding được tạo trong phiên này.** backend/requirements.txt có sentence-transformers; môi trường Anaconda thực có sentence-transformers 5.2.0, torch 2.10.0, transformers 4.57.3, numpy 2.3.5, scikit-learn 1.7.2. Tuy nhiên cache BAAI/bge-m3 chỉ có tokenizer, không có config/weights encoder (.safetensors hoặc pytorch_model*.bin). Thư mục data_pipeline/data/tokenizer/BAAI_bge-m3 cũng chỉ dành cho tokenizer. Cache embedding khác được kiểm có cấu hình nhưng thiếu weights; không dùng model ASR/YOLO làm embedding pháp luật.

Không tải mô hình hoặc cài môi trường trong pre-audit. Khi Task 5.4 có weights đã pin revision, đề xuất cosine ≥0,90 để REVIEW và ≥0,95 để ưu tiên duyệt, **không tự REJECT**. Phải hiệu chuẩn với cặp khác chủ thể, phủ định, mức tiền, dẫn chiếu và snapshot; lưu embedding riêng câu hỏi và phần nội dung trả lời, bỏ boilerplate bằng quy tắc xác định và giữ bản gốc để kiểm lại.

## 7. Benchmark leakage

Benchmark đọc được đúng 150 câu: 50/lao_dong, 50/giao_duc, 50/thue_tro; 60 direct, 60 scenario, 30 negative; 120 answerable=true và 30 false. Không sửa benchmark. Nhãn domain tương ứng labor↔lao_dong, education↔giao_duc, housing↔thue_tro chỉ dùng để diễn giải, không ghi lại.

So toàn bộ **375.000 cặp SFT–benchmark** cho từng phép từ vựng. So instruction với question; quote cốt lõi với ground_truth_answer để tránh footer làm loãng tín hiệu; thêm phép match source_record_id/Khoản/Điểm và supporting_quote, không chỉ regex số Điều.

| Phép kiểm | Cặp | Mẫu SFT | Câu benchmark | Diễn giải |
| --- | --- | --- | --- | --- |
| Exact instruction = question | 0 | 0 | 0 | Không thấy sao câu hỏi nguyên văn |
| Exact output = ground_truth_answer | 0 | 0 | 0 | Không thấy sao toàn bộ đáp án |
| J question, 5-shingle ≥0,30 | 0 | 0 | 0 | Max 0,03488372 (dòng 791 – GD_019) |
| J question, 3-shingle ≥0,30 | 0 | 0 | 0 | Max 0,10869565 (dòng 1321 – TT_011) |
| J quote/ground_truth_answer, 5-shingle ≥0,50 | 5 | 5 | 5 | Có giống nội dung đáp án dù câu hỏi khác |
| J quote/ground_truth_answer, 5-shingle ≥0,70 | 2 | 2 | 2 | Dòng 1783–LD_006 và 1211–LD_016 |
| J quote/ground_truth_answer, 5-shingle ≥0,85 | 0 | 0 | 0 | Không chứng minh độc lập ngữ nghĩa |
| Cùng source_record_id | 721 | 193 | 126 | Dùng chung Điều/component thực, chưa kết luận rò rỉ đáp án |
| Cùng source_record_id + Khoản + Điểm | 83 | 51 | 68 | Đơn vị quy định cụ thể trùng |
| Cùng supporting_quote tại cùng nguồn | 65 | 40 | 54 | Nguyên văn bằng chứng học đã có trong căn cứ benchmark |
| Quote SFT nằm trọn trong ground_truth_answer | 5 | 5 | 5 | So NFC/casefold/whitespace; là tín hiệu trùng một phần đáp án |
| Cùng nguồn ở câu negative | 76 | 53 | 14 | Chung nguồn không biến câu negative thành answerable |

Hai cặp answer Jaccard cao nhất: 1783–LD_006 = 0,71111111; 1211–LD_016 = 0,70634921. Có 193/2500 mẫu (**7,72%**) dùng nguồn cũng được 126/150 câu benchmark dẫn; 40 mẫu dùng quote y hệt supporting_quote của 54 câu benchmark. SFT và benchmark có chung corpus theo thiết kế. Đây là **overlap nguồn và nguy cơ đánh giá thiên lệch**, không tự chứng minh generator đã đọc/chép benchmark. Kiểm code generator không thấy bước đọc benchmark.

Không thể kết luận “không leakage” chỉ vì 0 cặp câu hỏi gần trùng ở ngưỡng cao. Template đặt câu hỏi theo vị trí Điều, benchmark đặt tình huống tự nhiên nên lexical score thấp. Rò rỉ/tương đương mục tiêu ở cấp ngữ nghĩa vẫn **NOT_VERIFIED** khi thiếu embedding và duyệt ngữ nghĩa. Nếu benchmark đánh giá RAG trên cùng kho luật, chung corpus có thể là thiết kế hợp lệ; nếu báo cáo năng lực trên quy định chưa từng xuất hiện trong SFT thì các nguồn trùng phải được giữ ngoài train trong **bản chia tập tương lai**, không xóa/sửa benchmark.

## 8. Template-generated data và ích lợi huấn luyện

Đã đối chiếu template tái dựng của cả 2.500 mẫu. Có 2.500 instruction khác chuỗi, 2.500 input khác chuỗi và 2.500 đoạn Kết luận khác chuỗi. Khi thay chính xác citation bằng <CITATION>, chỉ còn **6 khung câu hỏi**; Lời khuyên cũng chỉ có **6 đoạn**. Không có câu hỏi tình huống cá nhân được generator tạo: input của mọi mẫu nói chưa có dữ kiện vụ việc.

| Khung instruction sau bỏ citation | Mẫu |
| --- | --- |
| Nêu quyền được thể hiện tại <CITATION>, giữ nguyên phạm vi và giới hạn của quyền. | 411 |
| <CITATION> quy định nội dung gì? Trả lời trong phạm vi nguồn được cung cấp. | 709 |
| Khi đối chiếu <CITATION>, cần chú ý điều kiện hoặc trường hợp áp dụng nào? | 575 |
| Nêu quy định có ngoại lệ hoặc giới hạn áp dụng tại <CITATION>; giữ cả quy tắc và giới hạn trong đoạn nguồn. | 309 |
| Nêu nghĩa vụ hoặc trách nhiệm tại <CITATION>, giữ các điều kiện đi kèm. | 411 |
| Cần đối chiếu hồ sơ, tài liệu hoặc thỏa thuận với nội dung nào tại <CITATION>? | 85 |

Đánh giá định tính có căn cứ:

- Hữu ích để dạy đọc đoạn luật có ngữ cảnh, trích đúng vị trí và trình bày ba phần; không đủ chứng cứ rằng sẽ dạy suy luận tình huống hoặc tư vấn.
- Kết luận chủ yếu lặp nguyên văn nguồn, không chỉ ra vì sao quy định áp dụng, không giải quyết dẫn chiếu. 3 kết luận thiếu rõ ràng và 6 mẫu thiếu dẫn cấp cha cho thấy sao trích không bảo đảm đầy đủ.
- Loại instruction chọn bằng từ khóa trên cả tiêu đề/phần dẫn, dễ chọn sai mục tiêu. Dòng 17 có nhãn practical_checklist nhưng quote chỉ nói Chính phủ quy định chi tiết; dòng 37 có nhãn rights do tiêu đề hợp đồng nói “cổ phần có quyền biểu quyết”, trong khi quote hỏi nội dung công việc/nghĩa vụ của giám đốc.
- Có **16 ứng viên** practical_checklist mà hồ sơ/chứng từ/tài liệu/thỏa thuận chỉ xuất hiện trong context, không có trong quote. Đọc lại cho thấy nhiều mẫu vẫn phù hợp nhờ phần dẫn (ví dụ các loại giấy tờ ở Điều 24 NĐ145); không gọi cả 16 là sai. Có **4 ứng viên** rights chứa “không có quyền”; ví dụ dòng 729 có giới hạn quyền, đúng với yêu cầu giữ giới hạn; không tự đánh lỗi vì phủ định.
- Cụm “Chính phủ quy định chi tiết Điều này.” xuất hiện làm quote của 16 mẫu ở nhiều Điều khác nhau; một nhóm lặp nội dung nhưng thiếu giá trị giải thích. Nội dung dài/ngắn không là tiêu chí REJECT duy nhất.
- Toàn Điều có trong input làm tăng ngữ cảnh; đo theo whitespace: input min 76, median 314, max 3603 từ; output min 119, median 188, max 318 từ. Đây **không phải token count** của model huấn luyện. Cắt do tokenizer/chat template/max_seq_length của model đích: **NOT_VERIFIED** vì chưa chọn tokenizer/model đích.

Đọc kiểm tra kỹ thuật 18 mẫu đại diện được chọn xác định bằng dòng đầu tiên của mỗi (domain, instruction_type): 3, 6, 79, 102, 29, 24; 18, 2, 47, 40, 33, 37; 8, 7, 9, 17, 11, 1. Có đọc bổ sung toàn bộ 8 ứng viên truncation, 6 điểm hậu tố số, 16 ứng viên checklist, 4 ứng viên phủ định và các cặp dedup nêu ở mục 6. Không dùng tập đọc chọn có chủ đích này để suy ra tỷ lệ lỗi ngữ nghĩa toàn dataset; **không có tỷ lệ “đúng pháp lý” ước lượng**.

## 9. Bảng lỗi/rủi ro theo mức độ

CRITICAL là nội dung nguồn thiếu rõ ràng đã lan đến đáp án; HIGH là mất nội dung/cần gate trước chứng nhận tập sạch; MEDIUM là chất lượng, provenance hoặc ứng viên cần so ngữ cảnh. Mỗi dòng dưới là một loại phát hiện, số mẫu không được cộng vì chồng lấp. Nhãn thời gian/thiếu thẩm định là rủi ro hoặc thiếu bằng chứng, không tự quy là phát biểu sai pháp luật.

| Mã | Mức | Số mẫu ảnh hưởng/ứng viên | Phát hiện | Xử lý đề xuất |
| --- | --- | --- | --- | --- |
| C01 | CRITICAL | 2 | Nguồn artifact/raw bị cụt, đáp án sao đoạn cụt | REJECT 2 |
| H01 | HIGH | 1 | Đơn vị chỉ chứa phần dẫn “như sau:” thiếu c1–c3 | REJECT 1 |
| H02 | HIGH | 6 | Output của điểm con thiếu phần dẫn điểm cha | REVIEW 6 |
| H03 | HIGH | 2500 | Chưa đủ thẩm định nội dung pháp lý và thời gian đến ngày audit | NOT_VERIFIED; chặn PASS |
| H04 | HIGH | 40 | Quote bằng chứng trùng benchmark; cần quyết định thiết kế đánh giá | REVIEW; không chứng minh đã sao benchmark |
| M01 | MEDIUM | 2500 | Chỉ 6 khung hỏi và 6 lời khuyên; giá trị tình huống hạn chế | REVIEW |
| M02 | MEDIUM | 2500 | source_content_sha256 cùng tên nhưng khác công thức ở hai tầng | Đặc tả contract hash; không tự sửa |
| M03 | MEDIUM | 196 | 501 cặp câu hỏi J≥0,85; citation/template gây điểm cao | Ứng viên, không tự loại |
| M04 | MEDIUM | 26 | 13 cặp output J≥0,85; boilerplate và khác chủ thể | Ứng viên, không tự loại |
| M05 | MEDIUM | 18 | Input toàn Điều mang lỗi cụt đã thấy | 18 mẫu, gồm 2 REJECT và 16 REVIEW |
| M06 | MEDIUM | 2 | Loại instruction chưa phù hợp nội dung được hỏi qua đọc mẫu | REVIEW; không suy rộng số lỗi |

| Mức | Số loại phát hiện | Mẫu duy nhất có ít nhất một phát hiện mức này |
| --- | --- | --- |
| CRITICAL | 1 | 2 |
| HIGH | 4 | 2500 |
| MEDIUM | 6 | 2500 |
| LOW | 0 | 0 |

Không xác nhận lỗi LOW riêng trong bộ phép kiểm này. Các null hợp lệ, dấu chấm phẩy và ellipsis nguồn không được đếm thành lỗi. Ở mức mẫu: vẫn là 0 PASS, 2.497 REVIEW, 3 REJECT, không phải tổng các hàng lỗi.

## 10. Đề xuất cấu hình và các bước Task 5.4

**Chỉ là phương án triển khai sau pre-audit; chưa chạy các bước tạo dữ liệu dưới đây.**

1. **Đóng băng bản đầu vào.** Dùng SHA-256 trong Phụ lục A, seed=42 cho thao tác có ngẫu nhiên. Định nghĩa riêng schema thực và alias source_excerpt/point_number. Validator phải đọc thô trước chuẩn hóa và thu đủ mọi lỗi của một mẫu; tách kiểm tra độc lập khỏi hàm make_sample dùng chung với generator.
2. **Gate nội dung mất và nguồn lỗi.** Chuyển 3 ID REJECT sang danh sách cách ly ở artifact mới; kiểm lại 18 input có lỗi nguồn và 6 mẫu điểm con. Không sửa 2 mẫu nguồn chỉ bằng nối một câu từ Internet; đối chiếu đúng bản gốc, trang/đoạn, thời điểm và lưu bằng chứng để người có thẩm quyền biên tập. Cần công việc upstream được xác định rõ nếu sửa corpus; giữ bản đầu vào bất biến.
3. **Tách bốn trục bằng chứng.** Mỗi mẫu có kết quả corpus_presence, citation_match, legal_accuracy_review và temporal_review độc lập cùng reviewer, ngày, URL/artifact, span và lý do. Các TT08 phải giữ component thân/quy chế và lịch sử đính chính. QĐ2699 nếu sau này thêm mẫu cần nhập kép/duyệt scan và phạm vi lịch sử. Không dùng catalog.status để tự gán đúng luật hiện hành.
4. **Dedup nhiều góc nhìn.** Exact bộ ba nội dung được tạo nhóm, không mặc định loại theo quote. Dùng J5 trên câu hỏi và answer core/evidence; 0,70 để khảo sát, 0,85 REVIEW, 0,95 ưu tiên kiểm. Giữ ngữ cảnh cha, chủ thể, phủ định, con số, vị trí, version trong quyết định. Chỉ gộp khi người kiểm xác nhận cùng tình huống và mục tiêu; ghi cặp ID, điểm và lý do. Embedding BAAI/bge-m3 chỉ chạy khi đã có weights/revision và môi trường được chốt; cosine 0,90/0,95 chỉ tạo hàng đợi duyệt sau hiệu chuẩn.
5. **Kiểm soát benchmark trước chia tập.** Giữ benchmark nguyên vẹn. Lập mapping 193 mẫu dùng chung Điều, ưu tiên 51 cùng đơn vị và 40 cùng quote (các nhóm có thể chồng lấp). Chốt đánh giá trên cùng kho RAG hay trên nguồn chưa thấy trong SFT. Đề xuất holdout theo source_record_id + document_component_id + phiên bản, gom các cụm ngữ nghĩa trước phân tầng domain; nếu đo luật chưa thấy thì holdout theo law_id. Bước split thực thi ở Task 5.5; không random từng mẫu 88/12 trước xử lý chung nguồn.
6. **Duyệt template và tính phù hợp huấn luyện.** Đọc toàn bộ mẫu theo rubric: trả lời đúng câu hỏi, giữ chủ thể/điều kiện/ngoại lệ, căn cứ cụ thể, lời khuyên có ích và không thêm quy phạm. Ưu tiên 17/37, 16 ứng viên checklist và nhóm quote lặp. Chốt phạm vi domain và mục tiêu trích xuất hay hỏi đáp tình huống. Nếu cần biên tập hay sinh dữ liệu mới, đó là phạm vi tiếp theo được xác định riêng; không tự tái sinh để đủ 2.500.
7. **Đo token thật và gate phát hành.** Dùng đúng tokenizer + chat template của model SFT đích trên instruction+input+output; kiểm phần Kết luận/căn cứ/lời khuyên còn đủ sau packing/truncation. Không dùng BGE tokenizer làm bằng chứng độ dài cho model sinh khác. Chưa đủ model thì NOT_VERIFIED, không đặt số token ước lượng. Chỉ xuất tập sạch/version mới cùng manifest và quyết định từng ID sau khi các gate bắt buộc đạt; mọi lỗi/NOT_VERIFIED còn lại ở REVIEW hoặc tập lịch sử có phạm vi đã duyệt.

Cấu hình đề xuất (không áp dụng vào repository):

```yaml
input_mutation: false
seed: 42
read_utf8: strict
unicode: NFC_check_only
required_top_fields: [instruction, input, output, metadata]
required_sections: ["**Kết luận:**", "**Căn cứ pháp lý:**", "**Lời khuyên thực tiễn:**"]
collect_all_reasons: true
hash_contract: explicit_version_and_encoding
truncation:
  inspect_quote_and_each_section: true
  dangling_colon_requires_continuation: true
  semicolon_is_not_automatic_reject: true
  length_only_reject: false
dedup:
  normalize: NFC_casefold_whitespace
  tokens: unicode_word_regex
  shingle_size: 5
  jaccard_review: 0.85
  jaccard_priority_review: 0.95
  embedding_model: BAAI/bge-m3
  embedding_revision: REQUIRED_BEFORE_RUN
  cosine_review: 0.90
  cosine_priority_review: 0.95
  automatic_semantic_reject: false
benchmark_mutation: false
split_unit: source_record_component_version_and_duplicate_cluster
legal_accuracy: independent_review_required
current_law: NOT_VERIFIED_until_evidence_complete
target_tokenizer: REQUIRED_BEFORE_TRAINING
outputs: separate_versioned_artifacts_only_after_quality_gates
```

Tiêu chí chuyển PASS không chỉ là ba heading: schema/nguồn/đủ nội dung đạt; quan hệ cha–con đầy đủ; semantic fit và căn cứ đã được duyệt; temporal scope được kiểm rõ là bản lịch sử hay áp dụng tại ngày cụ thể; quyết định dedup/benchmark có nhật ký; không còn NOT_VERIFIED ở tiêu chí bắt buộc của phạm vi được chọn. Không ép quota PASS, không loại cả nhóm chung Điều, không sửa/xóa benchmark.

## Phụ lục A. Tệp thực tế, hash và bảo toàn

Cả 9 đường dẫn được yêu cầu đều tồn tại đúng chỗ; parsed_legal_articles.jsonl bị gitignore nên tìm thêm trên filesystem thực, không tạo tệp thay thế. Đã đọc thêm source_extraction_manifest.json, artifact/raw/cleaned được metadata tham chiếu, validate_official_corpus.py và các báo cáo lịch sử để kiểm chứng lineage. Không chạy test có fixture sinh dataset hoặc script promote/rebuild/export/audit có side effect.

| Đường dẫn từ repository root | SHA-256 |
| --- | --- |
| llm_finetuning_serving/data_processing/create_sft_dataset.py | 572d9dc80ebd6b2d4cfb1c3e68500107f511af19ad90d5810bf7dcb6d830347e |
| llm_finetuning_serving/data_processing/validate_sft_dataset.py | 94285c3bf8938f15569d22ddf82926cfd31ba33341471149177fe9da95b57752 |
| llm_finetuning_serving/data_processing/sft_dataset.jsonl | 7cb21b7738873a95b0235c2e10d980f29f24a2bc704057ddbf384b92cec2e68b |
| llm_finetuning_serving/data_processing/sft_dataset_report.md | 43b7664c4ac291e42a097c1dd3f8caba9a117325f925b801677de83efcba3680 |
| llm_finetuning_serving/data_processing/sft_dataset_review.md | 613e54d22b91132af6526fc2c2e8140a780e9f292887a0a01bccae67c6ad0856 |
| llm_finetuning_serving/data_processing/README.md | d8d3642d6dd9d213077caa08a0a4877e79c0c261d41ab5b16a819debf82d2095 |
| data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl | 702aecf73b384192ae006e0cd7e0038b4b5a8509a984b010b85fd59b2f574c52 |
| data_pipeline/data/law_metadata.json | 16aa11301977e6a0403e51cd11d3dace04d515c19cac6a4a2dd9de7bc442e875 |
| tests/benchmarks/benchmark_150_questions.json | f4a1aab2b96419eb8bca2a6a3b7f02eb61ff003c45aee61dd3958c7f8ea2444e |

Công cụ chạy kiểm tra: Python 3.14.4 stdlib ở `/opt/homebrew/opt/python@3.14/bin/python3.14`, json/hashlib/unicodedata/re/collections; code đọc/validator hiện có; BeautifulSoup trong Anaconda để kiểm hai HTML artifact; web search/open để tìm đối chứng chính thức. Không gọi API sinh mẫu. Không có thư viện/mô hình được cài hoặc tải thêm.

Lệnh CLI kiểm định đã chạy (chỉ in kết quả):

```sh
python3 -B llm_finetuning_serving/data_processing/validate_sft_dataset.py --strict
# {"total": 2500, "valid": 2500, "errors": [], "success": true}
```

Các phép bổ sung chạy bằng script tạm ngoài repository, chỉ đọc corpus/benchmark và ghi kết quả tạm trong /tmp; dùng -B/PYTHONDONTWRITEBYTECODE=1 để không tạo pycache. Báo cáo này lưu thuật toán, ngưỡng, ID ví dụ, phân bố và nhãn từng mẫu, không phụ thuộc tệp tạm để hiểu kết quả.

**Bảo toàn:** trước phân tích bổ sung đã chụp SHA-256 của 680 file trong workspace (bỏ .git và __pycache__). Kiểm đối chiếu cuối phiên được ghi ở cuối báo cáo. TODO.md và implementation_plan.md đã có thay đổi của người dùng trước audit, được giữ nguyên. Không sửa trạng thái của dataset hoặc triển khai Task 5.4.

## Phụ lục B. Giới hạn và NOT_VERIFIED

| Tiêu chí | Trạng thái | Lý do / công cụ cần tiếp theo |
| --- | --- | --- |
| Chứng nhận ngữ nghĩa/pháp lý từng mẫu | NOT_VERIFIED | Không có duyệt độc lập; so chuỗi và đọc ứng viên không thay thế chuyên gia |
| Hiệu lực toàn chuỗi từng Điều tại 31/10/2026 | NOT_VERIFIED | Snapshot cũ, chưa hợp nhất đủ sửa đổi/chuyển tiếp; nguồn online có lỗi truy cập |
| Đối chiếu toàn bộ TT08 từng trang PDF độc lập | NOT_VERIFIED | Có artifact/hash và spot check corpus; chưa duyệt pháp lý 83 mẫu |
| Nhập kép/chuyên gia QĐ2699 | NOT_VERIFIED | Có scan/lineage, 0 mẫu SFT; kiểm toàn biểu giá nằm ngoài phép so SFT |
| Embedding similarity và paraphrase leakage | NOT_VERIFIED | Có thư viện nhưng thiếu encoder weights phù hợp; không tạo điểm giả |
| Bảo toàn token sau chat template model huấn luyện | NOT_VERIFIED | Chưa có tokenizer/context config model đích |
| Mọi lỗi thiếu ý ở giữa câu, pháp lý khó hoặc nghĩa ngầm | NOT_VERIFIED | Heuristic bắt được 3 lỗi rõ ràng; không bảo đảm recall=100% |
| Nguồn trực tiếp của lỗi token sinh LLM | Không áp dụng cho generator template; log model NOT_VERIFIED | Không có LLM/finish_reason trong lần sinh Task 5.3 |

## Phụ lục C. Sổ phân loại từng mẫu (chỉ đề xuất)

Tất cả 2.500 dòng dưới thừa hưởng ba lý do chung: **V** = legal accuracy và hiệu lực hiện hành NOT_VERIFIED; **T** = dùng lời khuyên/khung hỏi cố định; **HC** = công thức source_content_sha256 khác tầng nguồn, cần giữ contract rõ ràng. V đủ để chặn PASS trong lần pre-audit này. Cờ thêm không phải mọi cờ đều là lỗi đã xác nhận:

- R_COLON / R_SENTENCE: REJECT vì thiếu nội dung đã đọc lại (678 / 951,2179).
- PARENT: điểm con thiếu phần dẫn cha trong output; SRC_INPUT: input chứa Điều có lỗi cụt đã thấy.
- QSIM / ASIM / ESIM: nằm trong cặp J5≥0,85 ở câu hỏi / output đầy đủ / quote; ứng viên, không tự kết luận trùng.
- QEX: quote thuộc nhóm giống chuỗi chính xác; khác ngữ cảnh có thể cần giữ.
- BS / BU / BQ / BA: cùng source / đơn vị / quote nguồn / quote nằm trọn trong đáp án benchmark. Cột benchmark liệt kê ID cùng source (không chứng minh cùng tình huống).
- TYPE: sai lệch mục tiêu template đã thấy ở đọc mẫu (17,37); CK: ứng viên checklist keyword chỉ trong context; RN: có “không có quyền”, cần giữ giới hạn khi đọc.
- END / ELL / SEMI: marker dấu câu/ellipsis/chấm phẩy để truy vết, không tự REJECT. Dòng 1812 END đã được đọc là thiếu dấu chấm, đủ ngữ pháp.

Mỗi sample_id xuất hiện đúng một dòng. Không có cờ thêm được biểu diễn bằng “—”; vẫn mang V,T,HC và vẫn là REVIEW.

| Dòng JSONL | sample_id | Đề xuất | Cờ thêm (ngoài V,T,HC) | Benchmark cùng source |
| --- | --- | --- | --- | --- |
| 1 | sft_db8e79d610f120bc14b8f3c3 | REVIEW | — | — |
| 2 | sft_84ec1c9bad7ac342886228cd | REVIEW | SEMI | — |
| 3 | sft_10d7a632eaac82fef49bf911 | REVIEW | — | — |
| 4 | sft_000893fb0f745f25be9118bf | REVIEW | SEMI | — |
| 5 | sft_3160a47e42c533f5217d1ff1 | REVIEW | — | — |
| 6 | sft_3a6eba658019d5dfe7e1d60b | REVIEW | — | — |
| 7 | sft_23403d86f01261bb1ca55a4d | REVIEW | BS,SEMI | TT_002,TT_033 |
| 8 | sft_73e4096075e58e3c965e1de4 | REVIEW | — | — |
| 9 | sft_5ac5a87e2e9ad5097248327a | REVIEW | BS | TT_002,TT_033 |
| 10 | sft_3cb2234e9944c81de10d6cf5 | REVIEW | — | — |
| 11 | sft_ecb64e30f36512e784f00366 | REVIEW | — | — |
| 12 | sft_a61d1fa9dd8cf12c4a120bb0 | REVIEW | — | — |
| 13 | sft_28b4031a21b370a8488ff763 | REVIEW | — | — |
| 14 | sft_d250ba811fc26e6a4249df07 | REVIEW | — | — |
| 15 | sft_8ff5320626ade5c1fc0059c8 | REVIEW | — | — |
| 16 | sft_0d8c0a16954b76cb2a911a5f | REVIEW | QSIM,SEMI | — |
| 17 | sft_171475f4396c271c745bda14 | REVIEW | CK,ESIM,QEX,QSIM,TYPE | — |
| 18 | sft_34d2649ec211d429b36f1ec8 | REVIEW | — | — |
| 19 | sft_7b44ee694ae9cad8876f14d5 | REVIEW | — | — |
| 20 | sft_3003844099b7538f2266cec1 | REVIEW | BS | LD_010 |
| 21 | sft_21c19aa3a2b56cb7d5570de0 | REVIEW | — | — |
| 22 | sft_259213dc848758022e238577 | REVIEW | SEMI | — |
| 23 | sft_a3b9bf7150a3d5c0ccb3fa38 | REVIEW | QSIM | — |
| 24 | sft_ce1b52e953f40cc3b63ad631 | REVIEW | BS,ELL,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 25 | sft_a22b7b5340839998e78f4e63 | REVIEW | — | — |
| 26 | sft_5da761dcccd8f89549476094 | REVIEW | — | — |
| 27 | sft_a898ebce042223b666d05f4e | REVIEW | — | — |
| 28 | sft_946319cd37de57b97b94c37b | REVIEW | — | — |
| 29 | sft_ed21d5d0426bc49be534d5d6 | REVIEW | — | — |
| 30 | sft_a97663b8f04158a31eca7930 | REVIEW | SEMI | — |
| 31 | sft_b296bdf5470cac92b43f283d | REVIEW | — | — |
| 32 | sft_e8c91345410f15e42e67c375 | REVIEW | — | — |
| 33 | sft_17b7608fa17ecf49f5837dea | REVIEW | SEMI | — |
| 34 | sft_8898c932943683912ba2dc40 | REVIEW | — | — |
| 35 | sft_b84965a03b43ec8883068886 | REVIEW | — | — |
| 36 | sft_70b57220dfc52ee1151f55dc | REVIEW | — | — |
| 37 | sft_967872c438659840f78241cb | REVIEW | TYPE | — |
| 38 | sft_7398d82e0cbfa42aedc3cb94 | REVIEW | SEMI | — |
| 39 | sft_1f361e3e01d72c166dc68848 | REVIEW | — | — |
| 40 | sft_ee7e9e7f11fbddaab810b2c7 | REVIEW | ASIM,QSIM,SEMI | — |
| 41 | sft_9c30dc3b13fca67e00ac81db | REVIEW | SEMI | — |
| 42 | sft_4a2ac52d83491fd686bc86b9 | REVIEW | — | — |
| 43 | sft_70aad3d198a752d8806a5b53 | REVIEW | — | — |
| 44 | sft_bfd7675fd079d95ea5452685 | REVIEW | — | — |
| 45 | sft_8c58bfb79dec031be7a320f3 | REVIEW | SEMI | — |
| 46 | sft_102e56720a7e4053a77b6e2c | REVIEW | SEMI | — |
| 47 | sft_b08645d28424194a08cc8da2 | REVIEW | — | — |
| 48 | sft_d452ea5692fe95f7e2c22d67 | REVIEW | SEMI | — |
| 49 | sft_26c9128cc141599905bd5a94 | REVIEW | — | — |
| 50 | sft_69fdf44eaf51255a5f170d8b | REVIEW | — | — |
| 51 | sft_708e97d14bc7c6d92a5eba8e | REVIEW | SEMI | — |
| 52 | sft_187d63c84280095315b35d9e | REVIEW | — | — |
| 53 | sft_244902a6fc4e2cc66bcf26db | REVIEW | — | — |
| 54 | sft_9c961a446ba74bd507c65a01 | REVIEW | — | — |
| 55 | sft_fb8b63026886d7463f17b29c | REVIEW | — | — |
| 56 | sft_351f6c5df7405601e40cf58a | REVIEW | SEMI | — |
| 57 | sft_aa7e6e570ce621978218f30b | REVIEW | — | — |
| 58 | sft_7521f54dabe8eb4d313db120 | REVIEW | — | — |
| 59 | sft_52b9428e180aa0fdf690f7d9 | REVIEW | — | — |
| 60 | sft_aa4f8a9901689ab5cdb8ebf2 | REVIEW | — | — |
| 61 | sft_80550fbe8366126d1d3e244b | REVIEW | ESIM,QEX | — |
| 62 | sft_75efb671be9b9a57fe43216d | REVIEW | — | — |
| 63 | sft_ea7be9a1040ea65d4fbb543a | REVIEW | — | — |
| 64 | sft_f2e036050b12ad6ef4c9e6d7 | REVIEW | — | — |
| 65 | sft_35d301e86f9aa9e10958f453 | REVIEW | SEMI | — |
| 66 | sft_1afc6cd5a2355f0b06bb6366 | REVIEW | — | — |
| 67 | sft_ee40e5908619dc08a8fbd6b9 | REVIEW | — | — |
| 68 | sft_43814bca0dfae739e7081f77 | REVIEW | — | — |
| 69 | sft_dd9533f3da542ce32b880f4f | REVIEW | SEMI | — |
| 70 | sft_e0ba1da47b3eb901e4f8feb6 | REVIEW | — | — |
| 71 | sft_879630a631f539b250a63594 | REVIEW | SEMI | — |
| 72 | sft_94a15fbce6514748a210b884 | REVIEW | SEMI | — |
| 73 | sft_2077caeae2900e5f78036d4a | REVIEW | — | — |
| 74 | sft_7fc37797c0658b4e64b1c826 | REVIEW | — | — |
| 75 | sft_e3ba24befad084f892b98a92 | REVIEW | — | — |
| 76 | sft_a2c40d62edcc41a98f929dd9 | REVIEW | — | — |
| 77 | sft_f5f6a94f8a2bbe7a0c00de0b | REVIEW | — | — |
| 78 | sft_d83e38d236e368a860a44e5e | REVIEW | — | — |
| 79 | sft_aca831e886e5f6dc1c02670a | REVIEW | — | — |
| 80 | sft_e1b2f345ae5a5e89b6296af6 | REVIEW | — | — |
| 81 | sft_0d87e5f81546034d2ef01b06 | REVIEW | — | — |
| 82 | sft_38016218811328d246c29b35 | REVIEW | — | — |
| 83 | sft_f53361d5f78919bc51d08cb6 | REVIEW | — | — |
| 84 | sft_039e4772c12ecebef3bddf08 | REVIEW | — | — |
| 85 | sft_450036c6eda533e4ab91cf39 | REVIEW | — | — |
| 86 | sft_850a460fff1bd2cfa1f1781f | REVIEW | — | — |
| 87 | sft_7e5c1865cf126b9f27f86426 | REVIEW | — | — |
| 88 | sft_5273e4050965610406fcac78 | REVIEW | SEMI | — |
| 89 | sft_71dc31c7e2cb8bd2cddcec03 | REVIEW | ESIM,QEX | — |
| 90 | sft_c54dcfcf1216fcdfefad285f | REVIEW | — | — |
| 91 | sft_31971ca8f8c91f738b9f061a | REVIEW | PARENT | — |
| 92 | sft_03810b0f5f6c547fac4b0549 | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 93 | sft_0cfd9e470fbc53e3007f06fa | REVIEW | SEMI | — |
| 94 | sft_e6d1583b5b166eed59796051 | REVIEW | — | — |
| 95 | sft_520d7cca3ffa2227213974b6 | REVIEW | — | — |
| 96 | sft_950d305d12511f6da11346e3 | REVIEW | — | — |
| 97 | sft_f268de28ac1f35bd32f61f6b | REVIEW | — | — |
| 98 | sft_73bafc163471defa3bde7b9f | REVIEW | CK,QSIM | — |
| 99 | sft_1b856027c47208ea058dc3cc | REVIEW | SEMI | — |
| 100 | sft_0beda9b2f910ade061f423bb | REVIEW | — | — |
| 101 | sft_455a8de41d845d258e896e1b | REVIEW | — | — |
| 102 | sft_19a2dff6ff6fe9050fc2fc2a | REVIEW | — | — |
| 103 | sft_d684666e6d51a97f178a789b | REVIEW | — | — |
| 104 | sft_de3f0b995fc72346d402806d | REVIEW | — | — |
| 105 | sft_4d9faff647e34a3d3e40cfca | REVIEW | — | — |
| 106 | sft_c3471552fc535f750df5e777 | REVIEW | BS | TT_004,TT_012,TT_014,TT_025,TT_035,TT_046 |
| 107 | sft_bb212d5946be6cae1d5a918c | REVIEW | SEMI | — |
| 108 | sft_1f848f5168cc1262cd108828 | REVIEW | SEMI | — |
| 109 | sft_a00a5bca8a117b9a98fdf880 | REVIEW | — | — |
| 110 | sft_e22a057ce33ec58b64bdc07e | REVIEW | — | — |
| 111 | sft_8353b95a3e5a085cd9c8c30a | REVIEW | — | — |
| 112 | sft_16da544abfc519cee8dbe955 | REVIEW | BS | LD_009 |
| 113 | sft_ad9c874db9d69529c4ba6279 | REVIEW | BS,QSIM,SEMI | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 114 | sft_431be4c026b2880152c58fbb | REVIEW | — | — |
| 115 | sft_cb15191f5eb06fe3442c97c0 | REVIEW | SEMI | — |
| 116 | sft_1cbd2a77d2d3a1f34bf10275 | REVIEW | — | — |
| 117 | sft_c0862e460056bc779bce7a8e | REVIEW | — | — |
| 118 | sft_58101e30c7a41439f6f94e6b | REVIEW | — | — |
| 119 | sft_635c2491553534f60986bf6e | REVIEW | — | — |
| 120 | sft_619d41ad604812f5332187e7 | REVIEW | SEMI | — |
| 121 | sft_2afa2bb8e81cc9a272b3832b | REVIEW | — | — |
| 122 | sft_c0a921f9848e50317f4b0a19 | REVIEW | ASIM | — |
| 123 | sft_446e0f3701228a3e410d12ae | REVIEW | — | — |
| 124 | sft_7e5d50b838e7ee967829d966 | REVIEW | — | — |
| 125 | sft_354938ffeb8788c4d5fc325c | REVIEW | — | — |
| 126 | sft_6953decea05e98d12e459eef | REVIEW | — | — |
| 127 | sft_7c92f9f9d389af1f62627f9e | REVIEW | — | — |
| 128 | sft_3fa9c6ab1454c7dd78934e0a | REVIEW | — | — |
| 129 | sft_ab642ea64f6abf73ec94e517 | REVIEW | — | — |
| 130 | sft_4ca023ed1f19cc6ac2cb9d38 | REVIEW | SEMI | — |
| 131 | sft_25e2975f383febc369a8dd25 | REVIEW | ASIM,ESIM,QEX,SEMI | — |
| 132 | sft_e27b2540b5e4eaf3b88f1226 | REVIEW | SEMI | — |
| 133 | sft_e92968271e6db08754ae2f7d | REVIEW | — | — |
| 134 | sft_30d168db9d95413874bd2bed | REVIEW | — | — |
| 135 | sft_b9cead6ddac5b45dcd1a83a2 | REVIEW | — | — |
| 136 | sft_15f6a399f279270707907a0a | REVIEW | — | — |
| 137 | sft_8bd4ed2c719cf6ca902c9dcf | REVIEW | — | — |
| 138 | sft_26f6eafc49c056abddf32676 | REVIEW | — | — |
| 139 | sft_2cb92dd6f28c677851c9f83d | REVIEW | — | — |
| 140 | sft_9d4feaf9332f86a0a5600379 | REVIEW | SEMI | — |
| 141 | sft_c824ae5b62417663df1f6aaf | REVIEW | BS,BU,QSIM | LD_004 |
| 142 | sft_48450e618396d76338520278 | REVIEW | BS,SEMI | LD_014,LD_024,LD_040 |
| 143 | sft_ab1ffb64ed0e2b75b6152882 | REVIEW | SEMI | — |
| 144 | sft_77ea6ea560cc3d303a50d912 | REVIEW | — | — |
| 145 | sft_bbc406503f9858b7e92ff82f | REVIEW | BS | GD_006,GD_028,GD_033 |
| 146 | sft_076fad6a7812329d810ec3f6 | REVIEW | — | — |
| 147 | sft_886f89d7a10289488501d313 | REVIEW | — | — |
| 148 | sft_2b86a7eac01dde77a2695c6d | REVIEW | — | — |
| 149 | sft_5d443c88c2f071bd59b9e9cb | REVIEW | — | — |
| 150 | sft_5d592840157fe378d9cdaee9 | REVIEW | SEMI | — |
| 151 | sft_ca847b0f37b87b3983536f1c | REVIEW | — | — |
| 152 | sft_e079ff35e334534750779b37 | REVIEW | — | — |
| 153 | sft_b25d502c81940ab9785c148e | REVIEW | — | — |
| 154 | sft_54e2888168079d13fa11f309 | REVIEW | — | — |
| 155 | sft_87ad2531096ef44e2694054a | REVIEW | ESIM | — |
| 156 | sft_7c1e57078a6d0fa4a7302600 | REVIEW | — | — |
| 157 | sft_3ae0a8db861cb44ff7299351 | REVIEW | — | — |
| 158 | sft_c0f4cdda154a3e816aff73b6 | REVIEW | QSIM | — |
| 159 | sft_d63bf427a3c2f99c1f9c1c86 | REVIEW | — | — |
| 160 | sft_05b73289b63b9322270b9cf2 | REVIEW | BS,BU | TT_048 |
| 161 | sft_d3c885399f3d0610472ab562 | REVIEW | — | — |
| 162 | sft_18d8a93df4596fbb16bb177d | REVIEW | — | — |
| 163 | sft_f3da25684f996887a641db29 | REVIEW | QSIM | — |
| 164 | sft_45a698c5902d3318c8e8649a | REVIEW | — | — |
| 165 | sft_39b8fdf1a6cac8e7ece41850 | REVIEW | SEMI | — |
| 166 | sft_d604fd59c5f756a7a5b5a143 | REVIEW | — | — |
| 167 | sft_d7bfad68268235601598a423 | REVIEW | SEMI | — |
| 168 | sft_d82256a3add73f10026a479e | REVIEW | BS | TT_005,TT_006 |
| 169 | sft_e64579da7155ec89fd87e823 | REVIEW | — | — |
| 170 | sft_a370f76511b9ba13b6a96d7c | REVIEW | — | — |
| 171 | sft_2a2f84207fc4c94f0e59b58a | REVIEW | — | — |
| 172 | sft_a29d6d92d81997382fe2f302 | REVIEW | — | — |
| 173 | sft_1ae12ea3f952afb10d240aa5 | REVIEW | SEMI | — |
| 174 | sft_958dfeb2e2076c6e3308a136 | REVIEW | — | — |
| 175 | sft_48d91abeb1f05a0a3f7d7cdf | REVIEW | CK,QSIM,SEMI | — |
| 176 | sft_e27cdc726e7d8c18cfd396c5 | REVIEW | — | — |
| 177 | sft_a444ee6e54808e87f7305f20 | REVIEW | SEMI | — |
| 178 | sft_8f444a21dd354b5127b91098 | REVIEW | ASIM,BQ,BS,BU,QSIM | GD_004,GD_015,GD_030,GD_032,GD_047 |
| 179 | sft_e49cb46265f13504a4ecc3c5 | REVIEW | — | — |
| 180 | sft_24afab2975b79d12b64fd574 | REVIEW | — | — |
| 181 | sft_e07f1321d34abaef67cb47fa | REVIEW | — | — |
| 182 | sft_a372da1eefa8c4413c7911a2 | REVIEW | BS,SEMI | TT_011 |
| 183 | sft_6fff5283386fb41f711ad2ac | REVIEW | — | — |
| 184 | sft_01c1f9a1d07bd06465d3e9c9 | REVIEW | — | — |
| 185 | sft_dc643f3de5168b13f7394207 | REVIEW | ESIM,QEX | — |
| 186 | sft_311130046cac77267d4182ca | REVIEW | — | — |
| 187 | sft_ee2d8eb314fcbb94098c5b62 | REVIEW | — | — |
| 188 | sft_d0e27bac1ba878443ee88851 | REVIEW | — | — |
| 189 | sft_188416cc2d11777f47df8545 | REVIEW | QSIM | — |
| 190 | sft_0875b408f0a2ca8789d40e33 | REVIEW | — | — |
| 191 | sft_db96492f74fff8d3fdb0e4f1 | REVIEW | ESIM,QEX | — |
| 192 | sft_5d6989f796fecd00ebbf16f6 | REVIEW | — | — |
| 193 | sft_4b22a280b028ab5587f2c701 | REVIEW | SEMI | — |
| 194 | sft_6b9c47298c0579b4af1dfe3f | REVIEW | — | — |
| 195 | sft_78e38d2fa16f8498fe44f0b5 | REVIEW | — | — |
| 196 | sft_5eb0b57c7a64e5cb5823556b | REVIEW | — | — |
| 197 | sft_2ec3f361390da437a8ac7af2 | REVIEW | BS | TT_004,TT_007,TT_020,TT_021,TT_040 |
| 198 | sft_b2da9ee2bbe039dbb14aebb2 | REVIEW | — | — |
| 199 | sft_be0893acf86a124ff2d63b1e | REVIEW | — | — |
| 200 | sft_1eaef071fba44c4f4d48c4d6 | REVIEW | ASIM,QSIM,SEMI | — |
| 201 | sft_284c4166addeab925436484b | REVIEW | — | — |
| 202 | sft_7b20a426cacbf7f69a558907 | REVIEW | QSIM,SEMI | — |
| 203 | sft_8545b47b8a04114d55e53caa | REVIEW | — | — |
| 204 | sft_e073438b9759a8a9ab113774 | REVIEW | BQ,BS,BU,QSIM | GD_011,GD_024 |
| 205 | sft_4679c1f5b32823a07edf68bc | REVIEW | — | — |
| 206 | sft_d39a882fd41709d95985c0c5 | REVIEW | — | — |
| 207 | sft_a10ad9dbb961cdfca1834199 | REVIEW | SEMI | — |
| 208 | sft_fc861ace38efd4ab927e0e54 | REVIEW | — | — |
| 209 | sft_923454904860ad747598f6b3 | REVIEW | — | — |
| 210 | sft_4173b4af7d609fb90f2309eb | REVIEW | — | — |
| 211 | sft_68dd63e5b1affce6ec946230 | REVIEW | — | — |
| 212 | sft_c8270aef029afd4a66285102 | REVIEW | — | — |
| 213 | sft_6f452321f4cb9423a176308f | REVIEW | SEMI | — |
| 214 | sft_c640f3946f20ee45dbae8995 | REVIEW | SEMI | — |
| 215 | sft_af41e24e3bf0761291b8af73 | REVIEW | — | — |
| 216 | sft_fa54a12bc3b3372bfc0fdfc9 | REVIEW | — | — |
| 217 | sft_a99ad8b1ab19fd50a215db66 | REVIEW | — | — |
| 218 | sft_6662e6b088c71e226e1a24b6 | REVIEW | SEMI | — |
| 219 | sft_2d64bb7208ea8ae189c5c982 | REVIEW | — | — |
| 220 | sft_56060071c3b94c1bb91d9701 | REVIEW | — | — |
| 221 | sft_555d491cbd914b201db468c1 | REVIEW | — | — |
| 222 | sft_99df7e4e3a38d5d6a25122fe | REVIEW | ESIM,QSIM,SEMI | — |
| 223 | sft_c85665e8839f0b9709a503f0 | REVIEW | — | — |
| 224 | sft_94699d8d1ae830ec23ae47da | REVIEW | — | — |
| 225 | sft_93d3984c53a69a03be6de110 | REVIEW | BS | LD_015,LD_025,LD_040 |
| 226 | sft_69ee4ce2343df304568690b1 | REVIEW | — | — |
| 227 | sft_f1d848f3e74a5aa85232d86d | REVIEW | — | — |
| 228 | sft_1c8577134a1ac344bbc7e776 | REVIEW | — | — |
| 229 | sft_3487d24e4dac957d72fce031 | REVIEW | SEMI | — |
| 230 | sft_7f54091cea7f430aba1372b7 | REVIEW | — | — |
| 231 | sft_542f306a3dfa3c6bb84e7273 | REVIEW | — | — |
| 232 | sft_16ce0772a509130e8235232e | REVIEW | — | — |
| 233 | sft_c9f6389bed0b3686fc9b6152 | REVIEW | — | — |
| 234 | sft_5d32b3e3195d89f4c1ef0d02 | REVIEW | — | — |
| 235 | sft_e2b3cf37ca3f9e91620040ce | REVIEW | — | — |
| 236 | sft_83e73a30a35b1cb9beb1c62d | REVIEW | — | — |
| 237 | sft_bf0c55d565a176e4df8e5c69 | REVIEW | — | — |
| 238 | sft_6600233695fe579ffb7907bb | REVIEW | SEMI | — |
| 239 | sft_a52cc6582d8a1cc78fd238a5 | REVIEW | — | — |
| 240 | sft_f25e712c7606cda7170dfd6b | REVIEW | ESIM,QEX | — |
| 241 | sft_dca14e3a733da9458a351659 | REVIEW | BS,BU,QSIM | GD_018,GD_027,GD_036 |
| 242 | sft_0fc4ace972865a2025ef83a9 | REVIEW | SEMI | — |
| 243 | sft_9ebbd4bf17044b8608aacbf3 | REVIEW | — | — |
| 244 | sft_b4609832e2fab6305bd7a38c | REVIEW | SEMI | — |
| 245 | sft_39c494b6b12c8ca39dd0d72c | REVIEW | — | — |
| 246 | sft_4642e0bbe7960b56c9f1042d | REVIEW | — | — |
| 247 | sft_807caa91898adc41aac7c048 | REVIEW | ESIM,QEX,SEMI | — |
| 248 | sft_dcf15d8d5fb312b6ec95bb0c | REVIEW | — | — |
| 249 | sft_9608d3ad6eb04470f4fc7792 | REVIEW | SEMI | — |
| 250 | sft_a144e336390c24616c41dd23 | REVIEW | — | — |
| 251 | sft_7da0b95af6f4c16d96f56d2d | REVIEW | — | — |
| 252 | sft_2570a3d27f113589a5096952 | REVIEW | BS | GD_006,GD_028,GD_033 |
| 253 | sft_7abdc6976cf4204c17d1bf0a | REVIEW | — | — |
| 254 | sft_6faf725edd69469d435e54c6 | REVIEW | — | — |
| 255 | sft_c992c9082f79e575e288e46a | REVIEW | — | — |
| 256 | sft_a3832dd54ca8d8ba2a27bb18 | REVIEW | QSIM | — |
| 257 | sft_92efe093ec43ead05d3b967c | REVIEW | SEMI | — |
| 258 | sft_ee1202662db2a1c665a58104 | REVIEW | SEMI | — |
| 259 | sft_998f0d66e05d783c4ebabbb3 | REVIEW | — | — |
| 260 | sft_ea554cada5eadad56227cf44 | REVIEW | BS,QSIM,SEMI | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 261 | sft_eee66e2f1533e8e630ba93c0 | REVIEW | — | — |
| 262 | sft_a71bd653a7579c0d3e3398f8 | REVIEW | — | — |
| 263 | sft_67629b958e0716b97227b2e9 | REVIEW | — | — |
| 264 | sft_444bd49ca0d780343b1acc76 | REVIEW | BS,SEMI | LD_039 |
| 265 | sft_94a740ccd21ed3a0be083e53 | REVIEW | SEMI | — |
| 266 | sft_afcd5cf5df02fda85db19fb4 | REVIEW | SEMI | — |
| 267 | sft_2fe5e738263b4b5319ebd4f7 | REVIEW | — | — |
| 268 | sft_95823c91bdcd937dc123fd1f | REVIEW | — | — |
| 269 | sft_71c4e1dddce80cfbe4492c1d | REVIEW | — | — |
| 270 | sft_7602f8878a01c76d895fc054 | REVIEW | — | — |
| 271 | sft_ce4d9284321cf23de624bd06 | REVIEW | — | — |
| 272 | sft_6b5ea724d2a440afffd72128 | REVIEW | BS,QSIM | GD_011,GD_024 |
| 273 | sft_542ef7114ae19ef21e9f5c27 | REVIEW | — | — |
| 274 | sft_edbdda6a00f7cec179750156 | REVIEW | SEMI | — |
| 275 | sft_a99d426c480f442f4b3cb2e2 | REVIEW | SEMI | — |
| 276 | sft_32cb8d9ae2856914cf6dbb5a | REVIEW | — | — |
| 277 | sft_3784bbb484b3497875cafd9d | REVIEW | ESIM,QEX | — |
| 278 | sft_7f226fc6f482be1cbc08f949 | REVIEW | ESIM,QEX | — |
| 279 | sft_4678d7ea1db77da17a8309d2 | REVIEW | — | — |
| 280 | sft_bf6458d1624d5ef21788e2a6 | REVIEW | — | — |
| 281 | sft_10a08b8e0aee2ac56483ce10 | REVIEW | — | — |
| 282 | sft_2838fb544c4a7cdcb990276b | REVIEW | — | — |
| 283 | sft_97e8d043a23498095a147b6e | REVIEW | BS | LD_035 |
| 284 | sft_e0220131d28b3ff48cffff87 | REVIEW | — | — |
| 285 | sft_f6272e00fdf9fc9281d756eb | REVIEW | — | — |
| 286 | sft_04af997a5b6ff56a7d516fa1 | REVIEW | — | — |
| 287 | sft_6691433a1b5bb7d465b5a51b | REVIEW | SEMI | — |
| 288 | sft_aab0a97d184184bff90d9dcb | REVIEW | — | — |
| 289 | sft_630c38761355e58f719702aa | REVIEW | — | — |
| 290 | sft_61c4b47072ef40bf42705634 | REVIEW | — | — |
| 291 | sft_01dc96ac7dc07e719e3d50bf | REVIEW | SEMI | — |
| 292 | sft_856ebf13004fb33724b57972 | REVIEW | — | — |
| 293 | sft_cdfc3cc61b98fb15a07c2a8c | REVIEW | — | — |
| 294 | sft_e6b84f4dc96c25b2ad5ab834 | REVIEW | — | — |
| 295 | sft_e95ac8945343adc092071eeb | REVIEW | — | — |
| 296 | sft_cdba720ea5c24497362bd54a | REVIEW | — | — |
| 297 | sft_ee3f41941d47076c775eb2da | REVIEW | — | — |
| 298 | sft_d6b58b56833900844d891cde | REVIEW | — | — |
| 299 | sft_5e45dc48b63f6260f8260c1a | REVIEW | SEMI | — |
| 300 | sft_586571417367761cc69431b3 | REVIEW | BS | LD_005,LD_034 |
| 301 | sft_c9651cc1c01519bcbe48d300 | REVIEW | — | — |
| 302 | sft_3319c22b7b8eeabb7507cd2a | REVIEW | — | — |
| 303 | sft_10bca7f75e62cedebcc52814 | REVIEW | — | — |
| 304 | sft_e531885dd592e51776f45fc0 | REVIEW | — | — |
| 305 | sft_b610ed4d209b11d44509e471 | REVIEW | — | — |
| 306 | sft_ce0688c3ab65b61d17c12d8b | REVIEW | SEMI | — |
| 307 | sft_65ec9196438a2f382fb382ef | REVIEW | — | — |
| 308 | sft_fa4111130884f070ccf9339a | REVIEW | — | — |
| 309 | sft_4250b79022369de3634a47e6 | REVIEW | — | — |
| 310 | sft_deade56935a7e6e7a136bf9c | REVIEW | — | — |
| 311 | sft_c8c8bb1275e70b7d6a87d2ec | REVIEW | — | — |
| 312 | sft_dde0aaf513feeaa717608269 | REVIEW | — | — |
| 313 | sft_d97b0a1e00495d64c88552a1 | REVIEW | — | — |
| 314 | sft_1fbcc80744a94a4102159653 | REVIEW | — | — |
| 315 | sft_5f48ebc6a4ef1a7c53d7e252 | REVIEW | — | — |
| 316 | sft_551af79b72828c2bd0b0b5e4 | REVIEW | — | — |
| 317 | sft_a0a9790161088ca36da39219 | REVIEW | — | — |
| 318 | sft_3c63b1d5dfb4f0314004c0eb | REVIEW | ASIM,BQ,BS,BU,QSIM | GD_004,GD_015,GD_030,GD_032,GD_047 |
| 319 | sft_e12b49c8a48f4c48a9cc3e76 | REVIEW | — | — |
| 320 | sft_1dd02b927085622c2a6c7cfe | REVIEW | SEMI | — |
| 321 | sft_0b3ffa104bc389bce1083816 | REVIEW | — | — |
| 322 | sft_6d8ada61ca214002ae27dc3e | REVIEW | SEMI | — |
| 323 | sft_aa22b80ecf005989b2f6c9df | REVIEW | — | — |
| 324 | sft_2a26f93ef54c54a5fd7cdac6 | REVIEW | — | — |
| 325 | sft_0faab9f338583d3e6f45b6ee | REVIEW | QSIM | — |
| 326 | sft_669249940cd56ea52af10280 | REVIEW | — | — |
| 327 | sft_43e2d37ece88d0c7a1f065a7 | REVIEW | SEMI | — |
| 328 | sft_7e38091e44173077d225f43b | REVIEW | SEMI | — |
| 329 | sft_9702ce0f9486f432e3f18eb5 | REVIEW | — | — |
| 330 | sft_ad3de985afb85b8d66ab149e | REVIEW | SEMI | — |
| 331 | sft_34b8ca34211b23232536b795 | REVIEW | — | — |
| 332 | sft_06e4d9b2002db869af6c1e10 | REVIEW | — | — |
| 333 | sft_6d3e16c7598c1a74597d9e66 | REVIEW | — | — |
| 334 | sft_0cec1304b83cba7a543831df | REVIEW | — | — |
| 335 | sft_53430ad054a10832e7c4dcca | REVIEW | SEMI | — |
| 336 | sft_6237d4118c7986cd42c2e596 | REVIEW | SEMI | — |
| 337 | sft_98982ce0f25d248b382a5edc | REVIEW | QSIM | — |
| 338 | sft_2f35f8f46fdca728adf5280e | REVIEW | — | — |
| 339 | sft_9563f5e5f008554aa29974e8 | REVIEW | — | — |
| 340 | sft_9eeaab85b1350c9e9f6a9787 | REVIEW | — | — |
| 341 | sft_d41c5a52d3a206920be8cb70 | REVIEW | — | — |
| 342 | sft_0cb3796b72a9c8f56298ac2f | REVIEW | ESIM,QSIM,SEMI | — |
| 343 | sft_18cf5bbfdff53dff3722ae34 | REVIEW | — | — |
| 344 | sft_fd5d0e9052c0b4e3212cb154 | REVIEW | SEMI | — |
| 345 | sft_53f9eac4c632fd8413e0d8ea | REVIEW | — | — |
| 346 | sft_b23beca7838ab57032d515f6 | REVIEW | SEMI | — |
| 347 | sft_451d0b256ecb2d5bea75b07b | REVIEW | — | — |
| 348 | sft_4c6a03857b631b81094156a9 | REVIEW | — | — |
| 349 | sft_c2966b97ff9b39e783df7b39 | REVIEW | — | — |
| 350 | sft_4ab303d2680fee05b3e8d563 | REVIEW | — | — |
| 351 | sft_ee9721767e30e0a865276dda | REVIEW | — | — |
| 352 | sft_6b9c7f171f8af61888ab518c | REVIEW | SEMI | — |
| 353 | sft_a97ef04ffd0b128c4f18719d | REVIEW | — | — |
| 354 | sft_5bb55787005ffc766a989e2a | REVIEW | ESIM,QEX | — |
| 355 | sft_32823f1b98a739988235fd3e | REVIEW | — | — |
| 356 | sft_2f2c8ae1843ef9f585b4d745 | REVIEW | — | — |
| 357 | sft_935086b472a440828cfec08c | REVIEW | — | — |
| 358 | sft_04ce7b0b9804f12ca1c056f9 | REVIEW | — | — |
| 359 | sft_88cb4c091c059fbb9497c788 | REVIEW | — | — |
| 360 | sft_068cd2230bc16b3333464e20 | REVIEW | — | — |
| 361 | sft_cb93b25abc1e21c9b372b7b8 | REVIEW | — | — |
| 362 | sft_0ff282d6e2d863e4e473b79b | REVIEW | — | — |
| 363 | sft_dabf14bcac38a7584d91bd0d | REVIEW | — | — |
| 364 | sft_703ed0b3a0992db3d39a19ce | REVIEW | ESIM,QEX | — |
| 365 | sft_dd2f6f3fe346d9f34ca7294b | REVIEW | — | — |
| 366 | sft_2d9f272809a298ccc918da51 | REVIEW | — | — |
| 367 | sft_2af053b304dcc2d3ba23c392 | REVIEW | — | — |
| 368 | sft_d932774d09cf16cca9c05506 | REVIEW | — | — |
| 369 | sft_83684c6b63a6434bfa156af8 | REVIEW | — | — |
| 370 | sft_f34f465ef9d8d9071f6c3ff0 | REVIEW | SEMI | — |
| 371 | sft_cb41884e96697d223d17cc7d | REVIEW | — | — |
| 372 | sft_eb1557e5ef033c612f329c71 | REVIEW | — | — |
| 373 | sft_82564dd1a72ee07b9232d7ea | REVIEW | — | — |
| 374 | sft_62306dc06354bf2a11b21934 | REVIEW | — | — |
| 375 | sft_ae7c127a6c868af5cb938f19 | REVIEW | BS | LD_016,LD_017,LD_031,LD_032 |
| 376 | sft_7a5120b2b21273c7c2bd5b2e | REVIEW | SEMI | — |
| 377 | sft_bd6d9f245c4540d0ff89e844 | REVIEW | SEMI | — |
| 378 | sft_a8236d28fe5c7f0aaf0de9e8 | REVIEW | — | — |
| 379 | sft_a5373be9760d90d50c6abe88 | REVIEW | — | — |
| 380 | sft_6449a6bbce4ad4700a4480eb | REVIEW | ASIM,ESIM,QEX | — |
| 381 | sft_fdfbefb0f5e888d55fd3b0a6 | REVIEW | — | — |
| 382 | sft_ca3381a2db502d6c86b1a59a | REVIEW | — | — |
| 383 | sft_b80466d92abd71316a4a9302 | REVIEW | — | — |
| 384 | sft_e4fea54d1c9e5cc74375b72d | REVIEW | SEMI | — |
| 385 | sft_c88bdfa1ab6df8020d4cd892 | REVIEW | — | — |
| 386 | sft_13c1773cc2b5cd69fea95fd5 | REVIEW | — | — |
| 387 | sft_1fcdd9cc5d561f5b87a6d009 | REVIEW | — | — |
| 388 | sft_a80c86650f01baa02333c676 | REVIEW | — | — |
| 389 | sft_b8f6b2e131802366e633fb16 | REVIEW | QSIM,SEMI | — |
| 390 | sft_513ece23cf264720a043bdd9 | REVIEW | SEMI | — |
| 391 | sft_8f15f3b343bc385076870538 | REVIEW | BS,SEMI | TT_002,TT_033 |
| 392 | sft_4c8e021e9e28069db810e327 | REVIEW | — | — |
| 393 | sft_14ef28af22ad7a6ca9f684ba | REVIEW | — | — |
| 394 | sft_d57d80e6f1c7be49addb265e | REVIEW | QSIM,SEMI | — |
| 395 | sft_f81475b12419eb32860b8814 | REVIEW | SRC_INPUT | — |
| 396 | sft_5be05ce5c9a0c3b8307c9850 | REVIEW | — | — |
| 397 | sft_28d46c001c15fc568eb4a382 | REVIEW | — | — |
| 398 | sft_f3d6c0c596d274074ada6894 | REVIEW | SEMI | — |
| 399 | sft_87b937f839d8cedc8a237641 | REVIEW | — | — |
| 400 | sft_4ffd73773f207488ba57bf20 | REVIEW | — | — |
| 401 | sft_161c9987872f0ccc72cd81bf | REVIEW | — | — |
| 402 | sft_07b4723860bda7ce956f4d24 | REVIEW | SEMI | — |
| 403 | sft_70efc86ee6b54e87865cbfeb | REVIEW | — | — |
| 404 | sft_268745296754cfd4e9ec3591 | REVIEW | — | — |
| 405 | sft_92ec7b34db0514b696725dcb | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 406 | sft_97f7a6666a664a8bdf1a4b09 | REVIEW | SRC_INPUT | — |
| 407 | sft_9ede755c84f272b049b2132a | REVIEW | — | — |
| 408 | sft_3b1e4d20df07c089daf61caf | REVIEW | — | — |
| 409 | sft_ead26e2a3046eb1286cf2afb | REVIEW | QSIM,SEMI | — |
| 410 | sft_86d939ced30a0c0d4cf41539 | REVIEW | — | — |
| 411 | sft_e3ae79666e4a62c9b78023a9 | REVIEW | — | — |
| 412 | sft_55d8a6127f4ac7f2afe0706b | REVIEW | — | — |
| 413 | sft_b6031a74475e02ddbbadd803 | REVIEW | — | — |
| 414 | sft_129cadef9d81dc99ffcec7ab | REVIEW | — | — |
| 415 | sft_5d1a3cd56667b0d2fbc25425 | REVIEW | — | — |
| 416 | sft_c80ba399423e70e285256a29 | REVIEW | — | — |
| 417 | sft_a89bb31d83fbde4490ef583b | REVIEW | — | — |
| 418 | sft_301c9b981b24d107b845d615 | REVIEW | — | — |
| 419 | sft_96c43686a2a8dafc4bfac4d2 | REVIEW | SEMI | — |
| 420 | sft_c42143ce260492b3bb38df83 | REVIEW | — | — |
| 421 | sft_a116e93e7f7794cf2d38d5b2 | REVIEW | BS | GD_006,GD_028,GD_033 |
| 422 | sft_6e39a87029ac05c9eca48141 | REVIEW | — | — |
| 423 | sft_182342fd51e4f606ab794011 | REVIEW | — | — |
| 424 | sft_8a17b50c9f7c7f10eb2bfff0 | REVIEW | — | — |
| 425 | sft_5ce24bf3790a821e2dcf01c7 | REVIEW | CK,QSIM,SEMI | — |
| 426 | sft_0714036b25fd253ccf588749 | REVIEW | — | — |
| 427 | sft_675d196aabee883f0054ad7a | REVIEW | — | — |
| 428 | sft_da7d2e7e8056d5b75aea2c30 | REVIEW | QSIM,SEMI | — |
| 429 | sft_e2a4aa5a390eec7aac3911d9 | REVIEW | QSIM,SEMI | — |
| 430 | sft_f2fb7b17ab449a35fce4e572 | REVIEW | — | — |
| 431 | sft_4f4bd8cf3d52e14ce2c96430 | REVIEW | SEMI | — |
| 432 | sft_42059032415fadbbfd29be80 | REVIEW | — | — |
| 433 | sft_8b717d98852ad85ebadf9d20 | REVIEW | — | — |
| 434 | sft_05621ea8399ed998e665edf6 | REVIEW | — | — |
| 435 | sft_3882848454978aeac671c256 | REVIEW | — | — |
| 436 | sft_d452dfe20e3050881f6b44dd | REVIEW | QSIM,SEMI | — |
| 437 | sft_e45f998ce40e86ca87e793dd | REVIEW | — | — |
| 438 | sft_e6a5cdc4afa1fc509d5b6af0 | REVIEW | — | — |
| 439 | sft_afdadcd8b1dc08bf41cdae63 | REVIEW | BS | GD_006,GD_028,GD_033 |
| 440 | sft_5e5973866aec3a550f39f15d | REVIEW | — | — |
| 441 | sft_f841211ec743ca61af3c294a | REVIEW | RN | — |
| 442 | sft_67818f565dc0a9ecc0827a8a | REVIEW | — | — |
| 443 | sft_5975d5617b14e95289570478 | REVIEW | — | — |
| 444 | sft_a05e6106809034ce7ce093dc | REVIEW | — | — |
| 445 | sft_90dba32220ec6de5104c3e3a | REVIEW | — | — |
| 446 | sft_4a8dd272b9bbfac254fffad8 | REVIEW | — | — |
| 447 | sft_b77c1079f4cb0801e6b77717 | REVIEW | ESIM | — |
| 448 | sft_7636a7fe67ba453f0ce302b5 | REVIEW | — | — |
| 449 | sft_81cbacfb31d27fe1c30240bf | REVIEW | — | — |
| 450 | sft_a541e59b70cad9127f156b3b | REVIEW | QSIM | — |
| 451 | sft_be51ef538e29e0284bbd340c | REVIEW | — | — |
| 452 | sft_9ba721dc1831e378954451d4 | REVIEW | — | — |
| 453 | sft_957a52513a185897886cc622 | REVIEW | — | — |
| 454 | sft_699c9c419b3e18940c8e955e | REVIEW | — | — |
| 455 | sft_67a4a058c10786a94b8fb075 | REVIEW | — | — |
| 456 | sft_aa6cb39556c4b38262381a6d | REVIEW | — | — |
| 457 | sft_1d08c3f4d4a3b4fe3e0f6262 | REVIEW | — | — |
| 458 | sft_328bafaafb5f454f24e61d95 | REVIEW | — | — |
| 459 | sft_0e3ba83015ee2f58b8262273 | REVIEW | BS,SEMI | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 460 | sft_d072d38117b9a5a916278343 | REVIEW | SEMI | — |
| 461 | sft_6ca1663e377c0d3f56c18a80 | REVIEW | BS | LD_039 |
| 462 | sft_1fafc6e6386d0a0c135ed457 | REVIEW | BS | LD_037 |
| 463 | sft_3b58c3fe3ed1afcf3246b23d | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 464 | sft_b08ae4cd5b239dc2a1cdc4c4 | REVIEW | — | — |
| 465 | sft_9748707dc4f26879cd929ee5 | REVIEW | SEMI | — |
| 466 | sft_ab2b4896a7ae28993e045eec | REVIEW | — | — |
| 467 | sft_0aaf426d50fe61d35feac6f9 | REVIEW | QSIM | — |
| 468 | sft_004c4c349b1414414b6b67d5 | REVIEW | — | — |
| 469 | sft_e9bd01a60f50567d9242c735 | REVIEW | — | — |
| 470 | sft_cabcef999fcdc80960769739 | REVIEW | — | — |
| 471 | sft_e0e15a120a88b1af79af1531 | REVIEW | BS | GD_006,GD_028,GD_033 |
| 472 | sft_bc867f13b5f119a51dbea861 | REVIEW | SRC_INPUT | — |
| 473 | sft_65e81fbaaa9c804c52fc6e1f | REVIEW | — | — |
| 474 | sft_83d89103b9cce532d1362e2f | REVIEW | SEMI | — |
| 475 | sft_d935533e954daee385865860 | REVIEW | — | — |
| 476 | sft_c531d300e032b8b8ebe878b6 | REVIEW | — | — |
| 477 | sft_e7a8084ca376a6a567a5384a | REVIEW | — | — |
| 478 | sft_98e5614d1160cc0ed78ab205 | REVIEW | SEMI | — |
| 479 | sft_28d0f5f81ce12cc6a863c9f0 | REVIEW | — | — |
| 480 | sft_2ff4c437b3d5975527aeea71 | REVIEW | — | — |
| 481 | sft_97919902410853d2a6f19d11 | REVIEW | — | — |
| 482 | sft_80eeac617d7521c963a70e18 | REVIEW | — | — |
| 483 | sft_085dde8c9fec016d59bda3de | REVIEW | — | — |
| 484 | sft_b84d710f71f66ca8beebbf6a | REVIEW | — | — |
| 485 | sft_b512c522215917a622e1e153 | REVIEW | — | — |
| 486 | sft_22c4523d490fb970e91e8f6b | REVIEW | — | — |
| 487 | sft_b1de04e11622f99d7a0996ad | REVIEW | — | — |
| 488 | sft_cb9db41cf04a387a18ba6cfe | REVIEW | SEMI | — |
| 489 | sft_fa2adf078102cbd5a1aa4744 | REVIEW | — | — |
| 490 | sft_1070e50036eb37d0dacd4422 | REVIEW | ESIM | — |
| 491 | sft_8e5b36b754024b6ece8dd7f8 | REVIEW | QSIM | — |
| 492 | sft_c4e551dab427f1a8e33791a3 | REVIEW | — | — |
| 493 | sft_addd499c1290ed41c83dcdfa | REVIEW | — | — |
| 494 | sft_c55c4d0258bab710d59d58af | REVIEW | SEMI | — |
| 495 | sft_c210bc4d96a66086e05bb68e | REVIEW | — | — |
| 496 | sft_364451a9b6d9f8fa9e3871a1 | REVIEW | ESIM,QEX,QSIM | — |
| 497 | sft_9f4aac65dbd2ee633332ffd3 | REVIEW | — | — |
| 498 | sft_61cb46ab83e118198be60587 | REVIEW | — | — |
| 499 | sft_a3af489cfae7788f6dbba0cf | REVIEW | — | — |
| 500 | sft_5a6a246023c156ecb5dfe5fb | REVIEW | — | — |
| 501 | sft_350d47ae534510bc23ad0700 | REVIEW | — | — |
| 502 | sft_09c37e5ddd0a93f1fad3deae | REVIEW | BS,ESIM,QEX | LD_008,LD_035,LD_048 |
| 503 | sft_f37f1c64f562a79f12529137 | REVIEW | — | — |
| 504 | sft_dde0b7371a8eb6211e162c06 | REVIEW | SEMI | — |
| 505 | sft_92fbf4cfc6c6258360d71923 | REVIEW | — | — |
| 506 | sft_fc3ad299802314bf1b557a16 | REVIEW | SEMI | — |
| 507 | sft_204cab5aa16b6690acabacba | REVIEW | ESIM,QSIM,SEMI | — |
| 508 | sft_86c6d1ae0ce545605679ded0 | REVIEW | — | — |
| 509 | sft_228ea5dc4526716b44177aa5 | REVIEW | SEMI | — |
| 510 | sft_0c6f9b38e2efd639645208e3 | REVIEW | — | — |
| 511 | sft_7ceffa8896d45719ad883e45 | REVIEW | SEMI | — |
| 512 | sft_ac51cc5171dbea73f845af23 | REVIEW | — | — |
| 513 | sft_d81dac506555b5f4885f9fd3 | REVIEW | QSIM | — |
| 514 | sft_dea4e5fce28c384d248a3961 | REVIEW | SEMI | — |
| 515 | sft_6d8527120485e8216688e852 | REVIEW | SEMI | — |
| 516 | sft_9d0c53ced020216811b4cd36 | REVIEW | CK,QSIM | — |
| 517 | sft_ae109d8feb91981dcb16bd14 | REVIEW | SEMI | — |
| 518 | sft_81823c610b8de3305a4bb5b3 | REVIEW | SEMI | — |
| 519 | sft_1f4efc19202ba17f6569eda3 | REVIEW | — | — |
| 520 | sft_eddfbfbb9f36f396fae9a390 | REVIEW | — | — |
| 521 | sft_81a9f6412d03b752bd449177 | REVIEW | — | — |
| 522 | sft_dc378da40e07c60075cf7028 | REVIEW | — | — |
| 523 | sft_41dce2d34a747c25e06c1cc0 | REVIEW | — | — |
| 524 | sft_d39a3a399695e6b1f976eaec | REVIEW | — | — |
| 525 | sft_31de59a98bc5c6ff2f270f8d | REVIEW | SEMI | — |
| 526 | sft_23191e246eb3282f4ac5325e | REVIEW | QSIM | — |
| 527 | sft_a163e0f84baffa5a81083f6e | REVIEW | QSIM | — |
| 528 | sft_2c32c338ea6b7ad7834daa7c | REVIEW | — | — |
| 529 | sft_657fc35509c81880cf16bf3a | REVIEW | — | — |
| 530 | sft_194af89022850f2d2025041c | REVIEW | — | — |
| 531 | sft_bbd9641268c1cd34c06faa25 | REVIEW | SEMI | — |
| 532 | sft_fe2662e28c342aee8883b52b | REVIEW | — | — |
| 533 | sft_67fdf57d13a6ea3017442a60 | REVIEW | — | — |
| 534 | sft_313d94e5b2059918955c243c | REVIEW | — | — |
| 535 | sft_72e859d62a96edd48be469cf | REVIEW | SEMI | — |
| 536 | sft_4c72a7f08c753f9a76a6a525 | REVIEW | BS | LD_007,LD_030 |
| 537 | sft_3136b8d3d67319f7ad6c51ab | REVIEW | — | — |
| 538 | sft_7aa7b6c184fb37792e4cadbd | REVIEW | — | — |
| 539 | sft_a9fc9b1a125b4f8e2e6f3251 | REVIEW | — | — |
| 540 | sft_179762f7a87be67d7abf0063 | REVIEW | SEMI | — |
| 541 | sft_2f74419fe54c773359cff398 | REVIEW | CK,QSIM,SEMI | — |
| 542 | sft_8156a8921e9c605a6b84d28b | REVIEW | — | — |
| 543 | sft_bed8370b90f670794871cc99 | REVIEW | — | — |
| 544 | sft_58a081f8b3976ab0362ff30a | REVIEW | BS,QSIM | GD_003,GD_012,GD_014,GD_023,GD_024,GD_037,GD_038,GD_046,GD_050 |
| 545 | sft_a53ce01250280a1d2fc09c17 | REVIEW | ASIM,SEMI | — |
| 546 | sft_7ee3a2b6d12f6c5a8409015e | REVIEW | QSIM | — |
| 547 | sft_2b624971ce7a23278fee14c8 | REVIEW | — | — |
| 548 | sft_f1e528cf7595a1c43298fabc | REVIEW | — | — |
| 549 | sft_015c797dbba5f43c192059c9 | REVIEW | — | — |
| 550 | sft_409ec3b5c57ecc5e0bb2746a | REVIEW | — | — |
| 551 | sft_6814a3c49baa1a91fb405dac | REVIEW | SEMI | — |
| 552 | sft_936eefcabc8a1a67742352da | REVIEW | — | — |
| 553 | sft_38b5435df58c9c5059dda940 | REVIEW | SEMI | — |
| 554 | sft_3b3056e98be9539a833cdefc | REVIEW | — | — |
| 555 | sft_6264db66fbb40db34d9f20ae | REVIEW | — | — |
| 556 | sft_c52d1dcf101f020c400a325b | REVIEW | — | — |
| 557 | sft_25dcdfcc581f4f2c00696cea | REVIEW | BS,SEMI | LD_002,LD_023,LD_037,LD_050 |
| 558 | sft_9ad1149cd3216e579b5ec7b1 | REVIEW | — | — |
| 559 | sft_dcf2828ca7b87e20d0104e6b | REVIEW | — | — |
| 560 | sft_dc299c584d4190950b3b6f04 | REVIEW | CK,QSIM,SEMI | — |
| 561 | sft_c7d664f72b4f0f0cf1c4af3e | REVIEW | — | — |
| 562 | sft_6a69d1bb13a049324721fdb1 | REVIEW | — | — |
| 563 | sft_9a1b3ad12c9fefbb86575b1b | REVIEW | — | — |
| 564 | sft_402a3898cfb68cb9fde4976a | REVIEW | — | — |
| 565 | sft_0686c747962e3ff476a633fd | REVIEW | — | — |
| 566 | sft_a42cae93171982f703a12209 | REVIEW | — | — |
| 567 | sft_2efad846941db59470662e5b | REVIEW | — | — |
| 568 | sft_fd716491076332a51c257e0c | REVIEW | SEMI | — |
| 569 | sft_32f0f7765993c96104bcef81 | REVIEW | SEMI | — |
| 570 | sft_de675cb9d874f120b1bbecda | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 571 | sft_073552695ab68f38a96813d7 | REVIEW | ESIM,QEX,SEMI | — |
| 572 | sft_1150a3a80a95dfcaf26797b1 | REVIEW | — | — |
| 573 | sft_ea8e2f8dd804598e4c6a36c6 | REVIEW | SRC_INPUT | — |
| 574 | sft_3f733863f6963ae1ac81c85c | REVIEW | — | — |
| 575 | sft_5eeb3aa89303bae47f90c485 | REVIEW | — | — |
| 576 | sft_3ee48adc3b9440389a3cef26 | REVIEW | — | — |
| 577 | sft_cfd8f8710d970b332ff5e73e | REVIEW | — | — |
| 578 | sft_bd0363c58b7d588b8ec850be | REVIEW | — | — |
| 579 | sft_3b50d63634f08c3ebc684ed0 | REVIEW | — | — |
| 580 | sft_aeed39b660bc36cc3b88cbfd | REVIEW | — | — |
| 581 | sft_b551ae0eb8f3765bf03ab78f | REVIEW | BS | TT_038 |
| 582 | sft_68591a9d4d0d0df86e13ce0c | REVIEW | — | — |
| 583 | sft_587172fc8e018a3d00593d42 | REVIEW | — | — |
| 584 | sft_1c42eb579b23e8b4cda5ba80 | REVIEW | — | — |
| 585 | sft_8794d0925598c1f22f3023ab | REVIEW | SEMI | — |
| 586 | sft_a7a8aa4f1446719a608d570c | REVIEW | QSIM | — |
| 587 | sft_4aa7322912b8bbf6f07e2e7b | REVIEW | ESIM | — |
| 588 | sft_e83891afca7558ef6e2a4e25 | REVIEW | — | — |
| 589 | sft_e0be827c5bac4436d21134ea | REVIEW | — | — |
| 590 | sft_a8a04f7a3ccc6f836f4ac6f8 | REVIEW | — | — |
| 591 | sft_1523b84d5123e90b0b239b33 | REVIEW | — | — |
| 592 | sft_eb601f7b16879be0793614a6 | REVIEW | BQ,BS,BU | LD_028,LD_049 |
| 593 | sft_2b2d8e8bd8cf184cf4bf0c92 | REVIEW | — | — |
| 594 | sft_2daeb4cb8a4afd3e2184b54b | REVIEW | — | — |
| 595 | sft_3c122ff2bf3d65e82a06918c | REVIEW | — | — |
| 596 | sft_3dba5dfc3d76a8efb59b1003 | REVIEW | SEMI | — |
| 597 | sft_4df357d2819909bf28246428 | REVIEW | — | — |
| 598 | sft_d8cb0eb9f62ce06c0958f9d8 | REVIEW | — | — |
| 599 | sft_0662931647b1fbce8fa7d473 | REVIEW | — | — |
| 600 | sft_47c100c49921fe7534b276d6 | REVIEW | — | — |
| 601 | sft_0a9404808295c46865623a2d | REVIEW | — | — |
| 602 | sft_d80fa7b447ed1a90f68c3458 | REVIEW | SEMI | — |
| 603 | sft_f49f9875a059b645deaef77d | REVIEW | — | — |
| 604 | sft_6d8f9a7738dd73b136f73dff | REVIEW | — | — |
| 605 | sft_aa6d5f00e1953eb27b11281e | REVIEW | BQ,BS,BU | TT_038 |
| 606 | sft_bcc30d49da35aae1e4865d16 | REVIEW | — | — |
| 607 | sft_6add3720623872b2c94bc69e | REVIEW | — | — |
| 608 | sft_6bf0ab751b71e7cb62f0723f | REVIEW | SEMI | — |
| 609 | sft_85bf08833b81a0ecf195e391 | REVIEW | — | — |
| 610 | sft_b14a027cd38a74e3ccbabe0d | REVIEW | — | — |
| 611 | sft_1091ddbc974305b3bbe4620f | REVIEW | — | — |
| 612 | sft_00d149f253fb53180d6818b8 | REVIEW | — | — |
| 613 | sft_aa21c0b8713718159bfbe574 | REVIEW | — | — |
| 614 | sft_077d16b4784a89540c654aba | REVIEW | SEMI | — |
| 615 | sft_ee5712630bd36c084e0348bf | REVIEW | — | — |
| 616 | sft_e160fb6fe5cd02c46f8ab91e | REVIEW | SEMI | — |
| 617 | sft_a8839527fff8f3e411045f2c | REVIEW | — | — |
| 618 | sft_aa9b7d27837352f7bd55eeac | REVIEW | — | — |
| 619 | sft_c1806af1eeb58ea390b761cc | REVIEW | — | — |
| 620 | sft_4ff2f28ddcfa56fc22b6196b | REVIEW | — | — |
| 621 | sft_8b02071d8d40d6d8746989ea | REVIEW | SRC_INPUT | — |
| 622 | sft_ebfce3360462db9cef3d2cce | REVIEW | SEMI | — |
| 623 | sft_6a5e51124c8023a2f84748c4 | REVIEW | BS,SEMI | TT_011 |
| 624 | sft_f6440669e62b9dfe5f92ad9f | REVIEW | SEMI | — |
| 625 | sft_4c69dc661a2ceb8b66912832 | REVIEW | — | — |
| 626 | sft_9bdd50c2791b02c7400f303d | REVIEW | SEMI | — |
| 627 | sft_bd4df545c51063aa24935de5 | REVIEW | SEMI | — |
| 628 | sft_f56bacd0eac457080e074f08 | REVIEW | — | — |
| 629 | sft_b8e5a22a8a20e841f5965997 | REVIEW | — | — |
| 630 | sft_a322a5504ae1f553d646109a | REVIEW | — | — |
| 631 | sft_655cd0cea67b9e34b9b183b6 | REVIEW | SEMI | — |
| 632 | sft_cdf0777171b1a66a6fe46506 | REVIEW | — | — |
| 633 | sft_efebf050a4c3ff2d54db34a4 | REVIEW | — | — |
| 634 | sft_6f3083e19439f61992b06589 | REVIEW | — | — |
| 635 | sft_f25a62e150b66356687dbbd6 | REVIEW | SEMI | — |
| 636 | sft_8b0df5b36320189d92b4f8bb | REVIEW | — | — |
| 637 | sft_c897843755c90e776bde378f | REVIEW | QSIM | — |
| 638 | sft_acd11c1e63d81fb9bbe6ef4e | REVIEW | — | — |
| 639 | sft_ad91d28cd4c1b2e2097c2f22 | REVIEW | SEMI | — |
| 640 | sft_e8da80d0ceb052ea576b2a97 | REVIEW | — | — |
| 641 | sft_1e3ed5eb4f24b10a00802bae | REVIEW | — | — |
| 642 | sft_2054ecb0143a33105cfe25bb | REVIEW | BS | GD_007 |
| 643 | sft_8212c9d00c95cb237a8e1f9d | REVIEW | — | — |
| 644 | sft_6ec3125ccf80904c598054a1 | REVIEW | — | — |
| 645 | sft_e20b8937b18676ee21154e9f | REVIEW | — | — |
| 646 | sft_484f4b069042582c4a60ae8b | REVIEW | — | — |
| 647 | sft_249a8605d3e721094af44bcb | REVIEW | — | — |
| 648 | sft_50e5538093dcc9f462bff755 | REVIEW | SEMI | — |
| 649 | sft_46e653d683559ed9fbeab5cb | REVIEW | SEMI | — |
| 650 | sft_62af6a51709f86f282fd0496 | REVIEW | — | — |
| 651 | sft_c4e1789952774d76597d4c32 | REVIEW | BS | LD_015,LD_025,LD_040 |
| 652 | sft_3b4e5e7337da2601c5ab91c9 | REVIEW | — | — |
| 653 | sft_66eedf7cd1e868156d00b309 | REVIEW | SEMI | — |
| 654 | sft_6073a20c1a4a6428e8a8b6db | REVIEW | — | — |
| 655 | sft_be1756aefc6de9f68c262ebe | REVIEW | — | — |
| 656 | sft_4787d14f16e7847d936f58b1 | REVIEW | — | — |
| 657 | sft_46eb269d936370c6a42c6fa6 | REVIEW | QSIM | — |
| 658 | sft_278d0f19d1b088117ae6741a | REVIEW | — | — |
| 659 | sft_624e5471752066db0d681419 | REVIEW | — | — |
| 660 | sft_6cb140bf73ac6cdb59c22c5d | REVIEW | SEMI | — |
| 661 | sft_a3978d533eacbd4cf6d5a501 | REVIEW | — | — |
| 662 | sft_63465886703aa41dba6142e8 | REVIEW | — | — |
| 663 | sft_27f1a193817adf58a04ded03 | REVIEW | — | — |
| 664 | sft_60e946bf844d2a95f0941664 | REVIEW | — | — |
| 665 | sft_82c793e44cc503792033b98a | REVIEW | — | — |
| 666 | sft_dd7b253dc6eada49ac053ae5 | REVIEW | SEMI | — |
| 667 | sft_8184407402cf623bcef2280c | REVIEW | SEMI | — |
| 668 | sft_86383be1271baa911c1a83f3 | REVIEW | — | — |
| 669 | sft_f7f7dc16cd97c7d21f6f693b | REVIEW | SEMI | — |
| 670 | sft_fc84146b8337d3a4ac354fa2 | REVIEW | — | — |
| 671 | sft_33615e62d63c8acce5dd3b7f | REVIEW | — | — |
| 672 | sft_feb02a8c13cad26226bcd51d | REVIEW | — | — |
| 673 | sft_ec94a149aeb9f5920a04642e | REVIEW | BS,QSIM,SEMI | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 674 | sft_0a7fd91bb1916ca528d264c3 | REVIEW | — | — |
| 675 | sft_c28ee04582da72dc6ecc01ec | REVIEW | — | — |
| 676 | sft_4979a92c068247b1b51aaf31 | REVIEW | — | — |
| 677 | sft_05337f586eae2c90047ec8d3 | REVIEW | — | — |
| 678 | sft_7d7baea19e379b6a7c140c3d | REJECT | R_COLON | — |
| 679 | sft_54c3617f6142e507c67fdaa0 | REVIEW | — | — |
| 680 | sft_255911f9b2f432cfd5dd7af9 | REVIEW | SEMI | — |
| 681 | sft_24eb092bca3648787db296c3 | REVIEW | — | — |
| 682 | sft_73783a1d4ec48f4eb10faa97 | REVIEW | — | — |
| 683 | sft_6fbc88e00080d2d25061d871 | REVIEW | — | — |
| 684 | sft_7ad91416a33aa4a69f73034b | REVIEW | — | — |
| 685 | sft_0af5ebacc56c1857cd4f2787 | REVIEW | — | — |
| 686 | sft_2d4f98596bce570c9e4156bc | REVIEW | — | — |
| 687 | sft_8986838193c26b59360b5378 | REVIEW | — | — |
| 688 | sft_8b4e2de28bfe948be69ef315 | REVIEW | — | — |
| 689 | sft_f8f8a92870e8d5cc1bccfcf4 | REVIEW | — | — |
| 690 | sft_62ec1db3cd40ecfa90b066e5 | REVIEW | — | — |
| 691 | sft_fda90aac3a1dee4efffb59ae | REVIEW | SEMI | — |
| 692 | sft_088537817685baad436e1bdc | REVIEW | — | — |
| 693 | sft_753622ccc16e6614a233a3c8 | REVIEW | — | — |
| 694 | sft_3edc0c6857be27d404000306 | REVIEW | — | — |
| 695 | sft_a2b8ef950733cffcd191965a | REVIEW | — | — |
| 696 | sft_b012cfa7efb835e06e28355b | REVIEW | BS | TT_004,TT_007,TT_020,TT_021,TT_040 |
| 697 | sft_4aa73a448b66aae4237990d3 | REVIEW | — | — |
| 698 | sft_c7baff0a1b6552ec5e53a20e | REVIEW | SEMI | — |
| 699 | sft_bc6a9b8cbe494644897f00a2 | REVIEW | SEMI | — |
| 700 | sft_1aaab6b5f2b23c96ee88277e | REVIEW | QSIM | — |
| 701 | sft_ce40ff0c062057833649af2c | REVIEW | — | — |
| 702 | sft_d36987c511dde20485f748d8 | REVIEW | SEMI | — |
| 703 | sft_95f56d17d8609704e802c47f | REVIEW | SEMI | — |
| 704 | sft_c113687cef02da0ffd88b4fe | REVIEW | — | — |
| 705 | sft_013dfde7ead5f8f8318f02c2 | REVIEW | — | — |
| 706 | sft_421c4125e39cccaed6f7d56c | REVIEW | — | — |
| 707 | sft_1f95a1764e6b3fce58994e75 | REVIEW | SEMI | — |
| 708 | sft_e026541e11dc5db74c8e7c2a | REVIEW | — | — |
| 709 | sft_ff2f2b0e68708562bdd7d079 | REVIEW | — | — |
| 710 | sft_48bf4b18673462c722087f9d | REVIEW | — | — |
| 711 | sft_7ebc0601ce175955ae410827 | REVIEW | SEMI | — |
| 712 | sft_85abfc9ddd44992754a66794 | REVIEW | ESIM,QEX | — |
| 713 | sft_421c1579dc58bb19364f6a60 | REVIEW | QSIM | — |
| 714 | sft_9232b29c92ee7c1ed36758ae | REVIEW | BS | GD_008,GD_033 |
| 715 | sft_4daffe290acac43b39e47739 | REVIEW | — | — |
| 716 | sft_1ab16193002faf8af29194c3 | REVIEW | BS | GD_020,GD_022,GD_048 |
| 717 | sft_c5d7cd9267a9143584f9a41f | REVIEW | — | — |
| 718 | sft_41f37d0885989d059a47fad3 | REVIEW | SEMI | — |
| 719 | sft_28927df2b87638915d4fa28e | REVIEW | — | — |
| 720 | sft_7091fa74f23f70cb8fed5e73 | REVIEW | — | — |
| 721 | sft_73cbd53275570b70ed6377fb | REVIEW | SRC_INPUT | — |
| 722 | sft_5e168212328dcdcab88be0da | REVIEW | — | — |
| 723 | sft_b07575a0597f511d7acfb3ea | REVIEW | QSIM,SEMI | — |
| 724 | sft_078014b299b3a0bee5797389 | REVIEW | — | — |
| 725 | sft_208ca06c4a662cfcf56aa5eb | REVIEW | — | — |
| 726 | sft_e738d7fdadf4d53a365aa4fd | REVIEW | BA,SEMI | — |
| 727 | sft_ca3c4ab2e61dc8959172c794 | REVIEW | BS,SEMI | LD_016,LD_017,LD_031,LD_032 |
| 728 | sft_5a9ffc7d2e95be0fba4e64db | REVIEW | — | — |
| 729 | sft_b79fd0364f84574b0eadae37 | REVIEW | RN | — |
| 730 | sft_bd1f2fafd274a659caf79355 | REVIEW | — | — |
| 731 | sft_1caf0329cb27bc50ecc119ce | REVIEW | QSIM,SEMI | — |
| 732 | sft_2f682d2bd5b367ba8bab57cc | REVIEW | CK,QSIM,SEMI | — |
| 733 | sft_c375b098df1bbed3b4839080 | REVIEW | SEMI | — |
| 734 | sft_e2775c723238b9e3d87debb1 | REVIEW | BA,BS,SEMI | LD_016,LD_017,LD_031,LD_032 |
| 735 | sft_9358a8dd6551e0f0e751209a | REVIEW | SEMI | — |
| 736 | sft_d5d4425b58d54ecfc8ebda81 | REVIEW | SRC_INPUT | — |
| 737 | sft_4e1a91a42d854d8ccab2df76 | REVIEW | — | — |
| 738 | sft_700fa4e843b1781d2740e430 | REVIEW | QSIM | — |
| 739 | sft_bba1f89cd672548b6ebba177 | REVIEW | — | — |
| 740 | sft_0f22dad32b2ee78d4984b0a2 | REVIEW | — | — |
| 741 | sft_e83797f32ba7209de9f4dba4 | REVIEW | — | — |
| 742 | sft_e7a9985e95d4bcea93006de9 | REVIEW | — | — |
| 743 | sft_c472c9b954c6216b1160de15 | REVIEW | — | — |
| 744 | sft_d98840071f3167a1a4a005db | REVIEW | SRC_INPUT | — |
| 745 | sft_e679d3b33c6253610bbcbbfd | REVIEW | — | — |
| 746 | sft_9068a1943b248a3302f1b150 | REVIEW | BS | LD_048 |
| 747 | sft_984c4c2b127777746650ec96 | REVIEW | — | — |
| 748 | sft_fa95e67563755202df938b6a | REVIEW | — | — |
| 749 | sft_b9545442b019dabf0ffa73b4 | REVIEW | — | — |
| 750 | sft_680f0edef34657b361d2c272 | REVIEW | — | — |
| 751 | sft_dc6007b9ad5e1469ceac22ac | REVIEW | SEMI | — |
| 752 | sft_9e415affe396fbaa175a436a | REVIEW | — | — |
| 753 | sft_b03ef51f0374c6e0c288619a | REVIEW | — | — |
| 754 | sft_67b797874e18d957094a31d6 | REVIEW | — | — |
| 755 | sft_5f9920f6d368b7e670f19661 | REVIEW | SEMI | — |
| 756 | sft_c28d670caa4f3ebf31f1c584 | REVIEW | — | — |
| 757 | sft_05af4ead77df259e1fbb3fea | REVIEW | — | — |
| 758 | sft_42ae7163a8458b9aeb075b28 | REVIEW | — | — |
| 759 | sft_546ddfefcf225eac9b981155 | REVIEW | BQ,BS,BU,SEMI | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 760 | sft_ef86e7890e0e15fdb6b33ece | REVIEW | — | — |
| 761 | sft_b1684604763a80e88dd5757d | REVIEW | SEMI | — |
| 762 | sft_b33ca38ea3da1c5566816e34 | REVIEW | — | — |
| 763 | sft_f091a3a4abe7ff3a4b646fcc | REVIEW | — | — |
| 764 | sft_d9fb2ac848803ede8f9dbe47 | REVIEW | — | — |
| 765 | sft_c82e12647786407408c1935a | REVIEW | — | — |
| 766 | sft_24d4424442bba927a9018640 | REVIEW | BS | GD_007 |
| 767 | sft_a5d1202c2f24e527b5deeb5e | REVIEW | BS | TT_005,TT_006,TT_013,TT_024 |
| 768 | sft_77ac91e63de06f7a1cff0014 | REVIEW | SEMI | — |
| 769 | sft_13fc7a948530bcc4c5eec35d | REVIEW | — | — |
| 770 | sft_39c9f7577eaaaf0be35005f1 | REVIEW | ESIM,QEX | — |
| 771 | sft_223a1510b848ec1494b34c6f | REVIEW | BS | LD_034 |
| 772 | sft_124a9c17121b9003e1c45e1c | REVIEW | — | — |
| 773 | sft_a615288fd91fa6bdc3bf085e | REVIEW | — | — |
| 774 | sft_0b56749464b7521e6b638b15 | REVIEW | — | — |
| 775 | sft_9bb9a54ca856eeb08380e946 | REVIEW | BS | LD_008,LD_035,LD_048 |
| 776 | sft_18e152fa65f2a98e44c0ff1c | REVIEW | — | — |
| 777 | sft_e9b5bff9b257a6a2cf0df296 | REVIEW | BS,ESIM,QEX | GD_020,GD_022,GD_048 |
| 778 | sft_b7f9d4a852ee0f7074743c59 | REVIEW | — | — |
| 779 | sft_6490368e744e4edef23e741a | REVIEW | — | — |
| 780 | sft_e03f785066b2de3e6cc754f8 | REVIEW | — | — |
| 781 | sft_7a0e61fa0349ec01df2da972 | REVIEW | — | — |
| 782 | sft_99ea2e9da4d26e4a1bcb5731 | REVIEW | — | — |
| 783 | sft_0d30125eac24a96c144ffe71 | REVIEW | BS,QSIM | GD_011,GD_024 |
| 784 | sft_a9541f778c4b7327974829d3 | REVIEW | — | — |
| 785 | sft_7f106067b8d710a88432c01b | REVIEW | — | — |
| 786 | sft_e98f4c3a1309a23fae8a8199 | REVIEW | ESIM,QEX | — |
| 787 | sft_1554054de4602a2bff050235 | REVIEW | BQ,BS,BU | TT_004,TT_007,TT_039 |
| 788 | sft_7101af02066d86fefb215ea0 | REVIEW | — | — |
| 789 | sft_6a63dff7270a81368f3853ee | REVIEW | — | — |
| 790 | sft_49bfca4f88926205c9782f05 | REVIEW | BS | LD_027,LD_049 |
| 791 | sft_2895ef2748b54c50905b7c0c | REVIEW | — | — |
| 792 | sft_81c4e11f4b81583895e8c4f9 | REVIEW | PARENT | — |
| 793 | sft_61acdb98af122c65d418a5f3 | REVIEW | SEMI | — |
| 794 | sft_d6085a7441f643bace112d06 | REVIEW | — | — |
| 795 | sft_0e4c9d5bca5ccbfa5d7dc380 | REVIEW | — | — |
| 796 | sft_5975f90a82f048e07a4abfd9 | REVIEW | SEMI | — |
| 797 | sft_ec565e54342cdd63cb20d9c8 | REVIEW | — | — |
| 798 | sft_c124410448aaa57fa672adc2 | REVIEW | — | — |
| 799 | sft_f474a54232bd1daf672027a7 | REVIEW | — | — |
| 800 | sft_c7126e1b1969e8f0b29a8a7d | REVIEW | — | — |
| 801 | sft_11950a1a0374d4530b1fa3d4 | REVIEW | — | — |
| 802 | sft_434dcbe44e845dd5291eda39 | REVIEW | — | — |
| 803 | sft_142684e22d830a244198162b | REVIEW | — | — |
| 804 | sft_54fbe7b46cd03d88588b66d2 | REVIEW | — | — |
| 805 | sft_912e319181bda34b95285d96 | REVIEW | — | — |
| 806 | sft_76d7273416005168b6fd78eb | REVIEW | — | — |
| 807 | sft_754ad4b9a2a4255a0118bb28 | REVIEW | BS,SEMI | LD_027,LD_049 |
| 808 | sft_20689a1ec70b5d8699deed7f | REVIEW | — | — |
| 809 | sft_ff96966c6a9d95a225f3fadc | REVIEW | QSIM,SEMI | — |
| 810 | sft_9e108b550fa5d90c84abaa6b | REVIEW | ESIM | — |
| 811 | sft_2eb32c8e2559cf1e3bd262ca | REVIEW | BS,BU | LD_018,LD_029,LD_031 |
| 812 | sft_aefd8fdf68075dca19acdce5 | REVIEW | — | — |
| 813 | sft_79e5bdd95ca094236bb9cbcd | REVIEW | — | — |
| 814 | sft_13b153622269239effe10920 | REVIEW | — | — |
| 815 | sft_54e3dd7da83677b21ce67d42 | REVIEW | QSIM,SEMI | — |
| 816 | sft_6af39dbe91c6431e87356384 | REVIEW | — | — |
| 817 | sft_d907a532464e69ce3d626600 | REVIEW | — | — |
| 818 | sft_92e92b5710348dac3b1aa9b9 | REVIEW | — | — |
| 819 | sft_188f7e2c38c4b582fe8edd67 | REVIEW | — | — |
| 820 | sft_b8a4d571242415a1cba59f0b | REVIEW | — | — |
| 821 | sft_6b9677c683e023869ef632ec | REVIEW | SEMI | — |
| 822 | sft_82cde6d97a71456b71825fe4 | REVIEW | SEMI | — |
| 823 | sft_32ae39c2b4e0d61df3d75f91 | REVIEW | SEMI | — |
| 824 | sft_6dcb2890944d38f6d4a53db6 | REVIEW | — | — |
| 825 | sft_8180355b1047d82dd5813413 | REVIEW | QSIM | — |
| 826 | sft_96902a10ea658023e1038c13 | REVIEW | — | — |
| 827 | sft_bf9a19276f2f4f60254d5b37 | REVIEW | — | — |
| 828 | sft_2c26d02c17510c0b7ceb672d | REVIEW | — | — |
| 829 | sft_527a4f26e6156932084f325d | REVIEW | ASIM,SEMI | — |
| 830 | sft_40091efe1a7def4751c69d0c | REVIEW | SEMI | — |
| 831 | sft_de61e8f41836ee68b7bbf2e8 | REVIEW | — | — |
| 832 | sft_d183554239bcf47ca17c427b | REVIEW | — | — |
| 833 | sft_83d8988128b1989e70b15987 | REVIEW | BS,SEMI | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 834 | sft_57722d6dce26a5739650380d | REVIEW | QSIM,SEMI | — |
| 835 | sft_edbc4068844eaea4324de826 | REVIEW | ASIM,ESIM,QEX,SEMI | — |
| 836 | sft_d99edfd944b0bfdb269d9a9a | REVIEW | — | — |
| 837 | sft_1a9eb1dab9fa50159d8c2ba9 | REVIEW | — | — |
| 838 | sft_123e29ad084584f3e0e39b48 | REVIEW | — | — |
| 839 | sft_cfd2b6651459d8f6888b52bf | REVIEW | — | — |
| 840 | sft_bec1fa29b2829aba6d58fa82 | REVIEW | SEMI | — |
| 841 | sft_612dfca091de26a266d5cbad | REVIEW | — | — |
| 842 | sft_71d18ea9f67686ebf40bb997 | REVIEW | — | — |
| 843 | sft_804f828b4e842dadb2f15ca8 | REVIEW | — | — |
| 844 | sft_d7a2070862cfc7da218a52cc | REVIEW | BS,QSIM,SEMI | GD_013,GD_014,GD_025,GD_034,GD_037,GD_038,GD_046,GD_050 |
| 845 | sft_09a93fb87c0f97a122e03c0a | REVIEW | — | — |
| 846 | sft_463a2e414a5909015cbe64b3 | REVIEW | QSIM | — |
| 847 | sft_839a7774a2204107c8f209cc | REVIEW | SEMI | — |
| 848 | sft_9a544db8926d4abcee6a91b7 | REVIEW | — | — |
| 849 | sft_389fa51efb1de75c7997af57 | REVIEW | — | — |
| 850 | sft_465e6dcac1caf2734781202e | REVIEW | — | — |
| 851 | sft_42c071b06a77e9fcda74a45c | REVIEW | BS,BU | LD_037 |
| 852 | sft_ee585813fc9e02b7bb17809e | REVIEW | — | — |
| 853 | sft_a8bbc08280aff610278dca45 | REVIEW | — | — |
| 854 | sft_ef1ab12b4f8aa24d91d7b78b | REVIEW | CK,QSIM | — |
| 855 | sft_2d3fb5eef6a2d396eee64f67 | REVIEW | — | — |
| 856 | sft_a73a0cdc8d909c8de7cda0e6 | REVIEW | — | — |
| 857 | sft_68cca923dcf9f61e783bcf77 | REVIEW | QSIM | — |
| 858 | sft_3bc3ec4770363c1e402e79d1 | REVIEW | ASIM | — |
| 859 | sft_d6cff1939913ba3ec4366132 | REVIEW | SEMI | — |
| 860 | sft_d399615e11f4c4d974942516 | REVIEW | — | — |
| 861 | sft_7828dfc3ab005b0eb5451d51 | REVIEW | — | — |
| 862 | sft_4634ff7eb16096fa90b1c100 | REVIEW | — | — |
| 863 | sft_f505354b4e73cfcc2589c972 | REVIEW | — | — |
| 864 | sft_3481c95952b5d4f93fb13533 | REVIEW | SEMI | — |
| 865 | sft_484f702b7ac8b27d58df69ea | REVIEW | — | — |
| 866 | sft_340156ff2619eee437715c0a | REVIEW | — | — |
| 867 | sft_ea0528f77a9daca0c88aebed | REVIEW | — | — |
| 868 | sft_cf17becc6e5fbf021ab2ee64 | REVIEW | SEMI | — |
| 869 | sft_ace7abde23d947df465896b6 | REVIEW | — | — |
| 870 | sft_fd3e3f79c5749c4abc4939de | REVIEW | — | — |
| 871 | sft_12b6374688c823697eabe79d | REVIEW | — | — |
| 872 | sft_ca1029d0ee63bb4a83955013 | REVIEW | ASIM,ESIM,QEX,SEMI | — |
| 873 | sft_2d76c6c65e3b89a9119af1ad | REVIEW | — | — |
| 874 | sft_b46e5039230d4c1492d966a7 | REVIEW | — | — |
| 875 | sft_91e51116922d1499476587df | REVIEW | — | — |
| 876 | sft_2468bdf7cf33d3fbc34fb45a | REVIEW | — | — |
| 877 | sft_aca367813aadabdb2ad144f8 | REVIEW | — | — |
| 878 | sft_c52c41018b1323f83ecfc69e | REVIEW | — | — |
| 879 | sft_afcdd6916e2ccc8a8a6476e5 | REVIEW | SEMI | — |
| 880 | sft_66c450c3644940b02a79924c | REVIEW | SEMI | — |
| 881 | sft_b6155cede7dfebf6d6fdfe84 | REVIEW | — | — |
| 882 | sft_efbaa64209a3fa38a90d78ff | REVIEW | — | — |
| 883 | sft_c39a3140b87b10d9aaa99bdf | REVIEW | — | — |
| 884 | sft_36f9be5e6ccced82fde3924c | REVIEW | SEMI | — |
| 885 | sft_2ebfc590c6df8f6d4ec05a57 | REVIEW | — | — |
| 886 | sft_501e0452cc1be9ad86234778 | REVIEW | — | — |
| 887 | sft_0b60539f9ae6b2cf9bc529a9 | REVIEW | — | — |
| 888 | sft_bc508a070475ffcc70874c0f | REVIEW | SEMI | — |
| 889 | sft_57fd73a97a8a9c8fc7ebf9a5 | REVIEW | — | — |
| 890 | sft_08147cb7423cf1e4666453dd | REVIEW | — | — |
| 891 | sft_e80b3ef7849574682faa3255 | REVIEW | — | — |
| 892 | sft_37d2b96ce7e76eb6922152bb | REVIEW | — | — |
| 893 | sft_ed1569a64a735d07bfbe3f82 | REVIEW | QSIM | — |
| 894 | sft_b8e36e26f0e427c7b3fcf3ca | REVIEW | — | — |
| 895 | sft_4275e3b876e94019e0fecff8 | REVIEW | — | — |
| 896 | sft_4def12fc5fad7159818b2dc4 | REVIEW | — | — |
| 897 | sft_9dc465ecf905ac4f9a6de338 | REVIEW | SEMI | — |
| 898 | sft_07f9c930f7455be0a6de16d2 | REVIEW | — | — |
| 899 | sft_2bb5a48fb0c1a7cab4a4878d | REVIEW | BQ,BS,BU | LD_001 |
| 900 | sft_62ed17da1d8915083938a53f | REVIEW | — | — |
| 901 | sft_5701945e860e04d0ffad0e8d | REVIEW | — | — |
| 902 | sft_4dfed0cf9fb8282e015f287c | REVIEW | — | — |
| 903 | sft_ab0fef812fe84f17b8a1b1e1 | REVIEW | — | — |
| 904 | sft_088e13c43e0baf65073d45a7 | REVIEW | — | — |
| 905 | sft_8308506fa0165fd31b2ee761 | REVIEW | ESIM,QEX | — |
| 906 | sft_0958c1d261b8d15b6661ace6 | REVIEW | — | — |
| 907 | sft_3b3b6ec470365dfcdeaf18a1 | REVIEW | — | — |
| 908 | sft_dcd2d64a91be744f6f3cd230 | REVIEW | — | — |
| 909 | sft_353e9e1cab1ba4f29252ac9e | REVIEW | BS,SEMI | LD_002,LD_023,LD_037,LD_050 |
| 910 | sft_be8c951057afdd3b55ee9e15 | REVIEW | SEMI | — |
| 911 | sft_912fa1ce60414ce9da6baa3b | REVIEW | — | — |
| 912 | sft_25cbf75da7b61a059d5779a4 | REVIEW | — | — |
| 913 | sft_9a75457d5410ce3983fa4b8d | REVIEW | — | — |
| 914 | sft_cbe0d9d65886b4c169b30752 | REVIEW | — | — |
| 915 | sft_7ed3d08d8fa772013d72aec1 | REVIEW | — | — |
| 916 | sft_15cc7a0fec7885b61db435bd | REVIEW | — | — |
| 917 | sft_14d8e54b3963a1005ef5097b | REVIEW | — | — |
| 918 | sft_6602c22642e3e8ec2c77ec7d | REVIEW | — | — |
| 919 | sft_e7c843ec3f91b33a7f5a9c16 | REVIEW | — | — |
| 920 | sft_17258704f74b4b52ff299b76 | REVIEW | — | — |
| 921 | sft_2472f0a4001be38bf0c08822 | REVIEW | SEMI | — |
| 922 | sft_a8a89791211146a90444c391 | REVIEW | — | — |
| 923 | sft_409885ae6ceee9014d427b88 | REVIEW | — | — |
| 924 | sft_fb72050924068ced244da96a | REVIEW | — | — |
| 925 | sft_68ea42999eb7e80b63615a45 | REVIEW | — | — |
| 926 | sft_12d95692a96e601ae8ddb981 | REVIEW | SEMI | — |
| 927 | sft_5f008f90708e1268b2aefe10 | REVIEW | — | — |
| 928 | sft_a3d78e929f95f0aace8f96c7 | REVIEW | — | — |
| 929 | sft_30a51823e86b74af36b87d41 | REVIEW | — | — |
| 930 | sft_e873bee129c61187ba6b7475 | REVIEW | — | — |
| 931 | sft_e81ab35ee8057dbd072ee353 | REVIEW | — | — |
| 932 | sft_b4690073006714b9aee100db | REVIEW | — | — |
| 933 | sft_03a67f14d3494dc9c80b5092 | REVIEW | — | — |
| 934 | sft_cd76f0ffad9f21a31e5a8bd6 | REVIEW | — | — |
| 935 | sft_2962c468d00132700b035e2f | REVIEW | ASIM,SEMI | — |
| 936 | sft_1dd196b2a264127b8f6a2d8c | REVIEW | — | — |
| 937 | sft_0be29045c80edef466ff25aa | REVIEW | — | — |
| 938 | sft_1973d7e8937367c28a638c4e | REVIEW | BQ,BS,BU | TT_004,TT_012,TT_014,TT_025,TT_035,TT_046 |
| 939 | sft_7ee686180a3220f9a20f745a | REVIEW | — | — |
| 940 | sft_ea345991578315e28161daae | REVIEW | SEMI | — |
| 941 | sft_1fd1b8f095ae1f6514f4aa69 | REVIEW | — | — |
| 942 | sft_c6fc3e0630fb84036b80d9df | REVIEW | BS,SEMI | LD_016,LD_017,LD_031,LD_032 |
| 943 | sft_810b86c109b46c6441a445ab | REVIEW | — | — |
| 944 | sft_62597697f6e509d558f570c2 | REVIEW | — | — |
| 945 | sft_b03cd1e36434a46b6717ad1b | REVIEW | — | — |
| 946 | sft_abb13e38ec6ba3b81991af51 | REVIEW | — | — |
| 947 | sft_8824c200001ce44c37a3f242 | REVIEW | SEMI | — |
| 948 | sft_83c81423b225f622229703d8 | REVIEW | — | — |
| 949 | sft_f4202ad2b62e2fbfa1374d9c | REVIEW | — | — |
| 950 | sft_d7aebc96a4e63eb038904461 | REVIEW | SEMI | — |
| 951 | sft_60be37aa35c1bda72deec2f5 | REJECT | END,R_SENTENCE,SRC_INPUT | — |
| 952 | sft_d994a2899ac1c3339458ed8f | REVIEW | — | — |
| 953 | sft_bd1af79bc5a80f2487bf516c | REVIEW | — | — |
| 954 | sft_e575ae01454b50a961df35cf | REVIEW | SEMI | — |
| 955 | sft_19af415a97eba715df729e46 | REVIEW | BQ,BS,BU | GD_006,GD_028,GD_033 |
| 956 | sft_de53b68362be51020363dd11 | REVIEW | — | — |
| 957 | sft_85300fec5b3fd41b9a0ef6ea | REVIEW | — | — |
| 958 | sft_5f003a0f4e71d36f978abc7b | REVIEW | SEMI | — |
| 959 | sft_6fb7e466795732e3c6735bcd | REVIEW | — | — |
| 960 | sft_204da8c1342a64a6a41d3a45 | REVIEW | — | — |
| 961 | sft_f06cf4f9ed0a94e612744ace | REVIEW | — | — |
| 962 | sft_3dad9e6d837c006cfb1aad23 | REVIEW | SEMI | — |
| 963 | sft_0d60b82a21f595498207a7be | REVIEW | CK,QSIM,SEMI | — |
| 964 | sft_0663eed9a367c12d84c9e77d | REVIEW | — | — |
| 965 | sft_39293156797b984efd4d3dae | REVIEW | — | — |
| 966 | sft_af1218f25153ad69b194fda2 | REVIEW | — | — |
| 967 | sft_665fbb6e9c30cfa67eade407 | REVIEW | — | — |
| 968 | sft_2eea3dedc92b7ee8c1c06e5d | REVIEW | — | — |
| 969 | sft_8f21994cbd63dc86632363d0 | REVIEW | — | — |
| 970 | sft_b1da22f6301941e7037b2b24 | REVIEW | SEMI | — |
| 971 | sft_dba282c038bd719d53c662f6 | REVIEW | — | — |
| 972 | sft_924000c51de7293499472144 | REVIEW | — | — |
| 973 | sft_7587c62615dae6404ca64b02 | REVIEW | — | — |
| 974 | sft_69ad78a52c9d3adc571395fc | REVIEW | — | — |
| 975 | sft_7cc4fafdbd003bf96978fa8e | REVIEW | ESIM,QEX | — |
| 976 | sft_407b840472d6fa534499fb99 | REVIEW | ASIM,ESIM,QEX,QSIM,SEMI | — |
| 977 | sft_625a29e0997cb8f4977c7dad | REVIEW | — | — |
| 978 | sft_77267e371c5a6693e95ea2a9 | REVIEW | — | — |
| 979 | sft_8e66d5f33cacd718f1d373b6 | REVIEW | — | — |
| 980 | sft_16e5597b3659802000f34cbd | REVIEW | SEMI | — |
| 981 | sft_5d12b573a38db089ee16d091 | REVIEW | QSIM | — |
| 982 | sft_2e602b8f2137f0e69037425b | REVIEW | — | — |
| 983 | sft_675f150e80811efc94db3d6f | REVIEW | ESIM,QEX | — |
| 984 | sft_e83df271bc6831c8170ce03d | REVIEW | — | — |
| 985 | sft_7bf909997fdef3934a366460 | REVIEW | — | — |
| 986 | sft_2ce8508782ce390190914315 | REVIEW | — | — |
| 987 | sft_2365119ebca340069426f8a4 | REVIEW | SEMI | — |
| 988 | sft_b5af63b28b8590eed3cecdfb | REVIEW | — | — |
| 989 | sft_c8479b708625f643bc73ae79 | REVIEW | — | — |
| 990 | sft_9c995594204fedf8922b4058 | REVIEW | — | — |
| 991 | sft_452c2f8da63f30377a987d59 | REVIEW | — | — |
| 992 | sft_1d1170174fa1d48e5aa222f5 | REVIEW | QSIM | — |
| 993 | sft_f219fd6dead2fa786423a97e | REVIEW | — | — |
| 994 | sft_d09ad8066e977de294cd42d9 | REVIEW | — | — |
| 995 | sft_ac0b56a7aeedaf55ea0ebbd0 | REVIEW | — | — |
| 996 | sft_a2f09a583f0b625a408af958 | REVIEW | SEMI | — |
| 997 | sft_d1aaea500cb4664cbf973f8e | REVIEW | — | — |
| 998 | sft_4146c589aad5d0484c6a89b0 | REVIEW | — | — |
| 999 | sft_2c71c7db22b30588b4e24610 | REVIEW | — | — |
| 1000 | sft_eb528be8eb4ed0853b7644dc | REVIEW | — | — |
| 1001 | sft_3052ccb3f81866ada6bab5b5 | REVIEW | ELL | — |
| 1002 | sft_5a5903f911d60c2c1e3b281f | REVIEW | — | — |
| 1003 | sft_61677a6af0669e91347921c8 | REVIEW | — | — |
| 1004 | sft_41bd56f6f679e6ba44cc418d | REVIEW | QSIM | — |
| 1005 | sft_5ded4c20760a040907634cdf | REVIEW | — | — |
| 1006 | sft_237497981891a874bce138c2 | REVIEW | — | — |
| 1007 | sft_e39db4140260462d8be5c9c5 | REVIEW | — | — |
| 1008 | sft_605430f3956057cba6efc55f | REVIEW | — | — |
| 1009 | sft_3552e0abeffea2288b611d64 | REVIEW | — | — |
| 1010 | sft_00a164a4af17aa677d1ecdb2 | REVIEW | SEMI | — |
| 1011 | sft_f5792ac0c90dfdd72eb7ea68 | REVIEW | — | — |
| 1012 | sft_7ce86ad19fb405441e708a95 | REVIEW | QSIM | — |
| 1013 | sft_41c8d104ea7292fe3eeff3eb | REVIEW | — | — |
| 1014 | sft_f9314affa8bab079409adb89 | REVIEW | QSIM,SEMI | — |
| 1015 | sft_99a11461b4b230c3b7b3c75c | REVIEW | — | — |
| 1016 | sft_affaa5421ed731fff1f8b58f | REVIEW | — | — |
| 1017 | sft_7543b7c95fbdff645faf9896 | REVIEW | SEMI | — |
| 1018 | sft_aebb49a094e0d5ec31c6f15f | REVIEW | QSIM | — |
| 1019 | sft_68f067a640af13561396576e | REVIEW | — | — |
| 1020 | sft_62f2f7df02ad1bd6aad69283 | REVIEW | SEMI | — |
| 1021 | sft_ca4587c40408fac709fecda1 | REVIEW | — | — |
| 1022 | sft_4206ea21f88ddcf57473c9a1 | REVIEW | SEMI | — |
| 1023 | sft_18ad9352b796cc5ab603f5a5 | REVIEW | SEMI | — |
| 1024 | sft_8931a7ff1c98f00d54d631df | REVIEW | BS | LD_028,LD_049 |
| 1025 | sft_6cfee4f865f2a74785149fc2 | REVIEW | SEMI | — |
| 1026 | sft_889fe94760986119850da7c5 | REVIEW | — | — |
| 1027 | sft_9ffe16d83de960bff66eb41b | REVIEW | — | — |
| 1028 | sft_2a48e834b5353f161d9fda93 | REVIEW | — | — |
| 1029 | sft_2d8fcad633480593dff17a28 | REVIEW | — | — |
| 1030 | sft_f9edbef43f5ceed42c2355b8 | REVIEW | — | — |
| 1031 | sft_ae3b19edc0d3358546d919d3 | REVIEW | — | — |
| 1032 | sft_00e820276aa30e142546ae68 | REVIEW | SEMI | — |
| 1033 | sft_f4a33adf7cf59eaa3ae3e28f | REVIEW | BS,SEMI | LD_016,LD_017,LD_031,LD_032 |
| 1034 | sft_55d886677620f07aeb600a0e | REVIEW | — | — |
| 1035 | sft_0e16b44cbd1a0260c0c327c2 | REVIEW | — | — |
| 1036 | sft_122dfa9a857c8f99fd2dd2d2 | REVIEW | — | — |
| 1037 | sft_6bb746f0a0fa512dfabbea74 | REVIEW | — | — |
| 1038 | sft_48d7516d34ac90e657be6555 | REVIEW | — | — |
| 1039 | sft_b48bd7ce2d2b2e27cedcfe1f | REVIEW | — | — |
| 1040 | sft_31b488f69240b6628a227f35 | REVIEW | — | — |
| 1041 | sft_ba7ef6c4bec8e13bc5d52a45 | REVIEW | — | — |
| 1042 | sft_e639caa4bd68e22fc2481249 | REVIEW | — | — |
| 1043 | sft_84f9b4fa1d4adde85f8f9584 | REVIEW | SEMI | — |
| 1044 | sft_45a4d16bf442cd7e85458e50 | REVIEW | — | — |
| 1045 | sft_5bb1079c1641e257f90f254d | REVIEW | — | — |
| 1046 | sft_fbe22ffc686a6afca4ff22b3 | REVIEW | — | — |
| 1047 | sft_31261bfc29703a4b652c807f | REVIEW | — | — |
| 1048 | sft_a33a7c458e2116278ffbc31d | REVIEW | — | — |
| 1049 | sft_ef152267a7e809b23c1dc828 | REVIEW | — | — |
| 1050 | sft_718bd8f0ed76e47591eca026 | REVIEW | SEMI | — |
| 1051 | sft_a89637b9648024da803ec2fe | REVIEW | — | — |
| 1052 | sft_ec1cf3c9be6766c59cc4d646 | REVIEW | SEMI | — |
| 1053 | sft_8c9810d23f66593377a59815 | REVIEW | — | — |
| 1054 | sft_ec74327588e1a71a84520024 | REVIEW | QSIM | — |
| 1055 | sft_c6f8755ee4e0006c3fd30b6c | REVIEW | — | — |
| 1056 | sft_4490c096569a21278d8c4957 | REVIEW | — | — |
| 1057 | sft_dcef69fb686328f305b3bff5 | REVIEW | — | — |
| 1058 | sft_973117cfe322cc82bd4464ac | REVIEW | BS | TT_004,TT_007,TT_036 |
| 1059 | sft_595247fdbfdea936803fea9f | REVIEW | BS,QSIM | GD_003,GD_012,GD_014,GD_023,GD_024,GD_037,GD_038,GD_046,GD_050 |
| 1060 | sft_d78e9e0fe47f31229d25c93c | REVIEW | — | — |
| 1061 | sft_959826a29b7d9787ef40c53f | REVIEW | — | — |
| 1062 | sft_e2b7139495e29dc414efa9b7 | REVIEW | QSIM | — |
| 1063 | sft_f5c8e256b1677e59b48ffa3b | REVIEW | — | — |
| 1064 | sft_c7e9d52911cb59f884c5f265 | REVIEW | SEMI | — |
| 1065 | sft_6197d06117900b71be56efc9 | REVIEW | — | — |
| 1066 | sft_6a40881882b7f28901465a75 | REVIEW | SEMI | — |
| 1067 | sft_088ef18520a17d8848b10095 | REVIEW | BS | LD_020,LD_027 |
| 1068 | sft_6e74473def8d42a12f65ac74 | REVIEW | — | — |
| 1069 | sft_afec16dd2a514df2d5d78cec | REVIEW | — | — |
| 1070 | sft_caea26ccb1249cb734a97093 | REVIEW | — | — |
| 1071 | sft_4a0d7af5f88060dee7efd91e | REVIEW | — | — |
| 1072 | sft_2428db8f6948fa5caeeb7ef4 | REVIEW | BQ,BS,BU | GD_006,GD_028,GD_033 |
| 1073 | sft_ff6cc17847364355218a7c4d | REVIEW | — | — |
| 1074 | sft_661387361e4343d5b6d3d36f | REVIEW | — | — |
| 1075 | sft_7e521ce673fb1fc4f2adf034 | REVIEW | — | — |
| 1076 | sft_d2ce9c3f979026c8fcca7708 | REVIEW | — | — |
| 1077 | sft_2ab5ee0c83135e117d04589c | REVIEW | — | — |
| 1078 | sft_5dfe4f5b45d71d73147ab4f3 | REVIEW | — | — |
| 1079 | sft_37f0cb95e4dbda8f6a5f061c | REVIEW | SEMI | — |
| 1080 | sft_018fd27d973d985df51b319e | REVIEW | SEMI | — |
| 1081 | sft_8cad91b70b13feaa039602ce | REVIEW | QSIM | — |
| 1082 | sft_91fdc8916125cd8c102205e1 | REVIEW | — | — |
| 1083 | sft_e34175d11a63206c944d9680 | REVIEW | — | — |
| 1084 | sft_d2fcde2c13b61b04ecd23e8a | REVIEW | — | — |
| 1085 | sft_f627c676fb01d4b09f30bb75 | REVIEW | — | — |
| 1086 | sft_2fae330c87ce8a48d3a62d5a | REVIEW | — | — |
| 1087 | sft_0782f5904daa4b5f02b37340 | REVIEW | — | — |
| 1088 | sft_5b98425ea812d3d3a510a939 | REVIEW | — | — |
| 1089 | sft_629ef09cf43b77be4ffb510d | REVIEW | SEMI | — |
| 1090 | sft_e70ccdd865014aa27f55ad41 | REVIEW | — | — |
| 1091 | sft_2a9d37f94fe8e43df8f931bc | REVIEW | ESIM,SEMI | — |
| 1092 | sft_a18fc4e1bd339cd9b3b3f4d8 | REVIEW | — | — |
| 1093 | sft_20c131bfb8d094586eb8e3c0 | REVIEW | SEMI | — |
| 1094 | sft_4b2f954729bb46f444ed7c6e | REVIEW | BS | LD_001 |
| 1095 | sft_66d96079fc1eb6e253238cd5 | REVIEW | — | — |
| 1096 | sft_a2c38a8346f62b4a769309b2 | REVIEW | — | — |
| 1097 | sft_bf2ef2750be8b6812ad95df1 | REVIEW | SEMI | — |
| 1098 | sft_dd0fd2da278760951d871fba | REVIEW | — | — |
| 1099 | sft_b9566d8499dfde10d8c3b00d | REVIEW | — | — |
| 1100 | sft_d2a8d9f53dcdcf1c9a5e39f5 | REVIEW | BS | LD_019,LD_038,LD_046 |
| 1101 | sft_53f4233ddd53da55568befab | REVIEW | — | — |
| 1102 | sft_84ba3935ce2b4442e580d01a | REVIEW | — | — |
| 1103 | sft_8269b4dab816d5db48bc83f1 | REVIEW | SEMI | — |
| 1104 | sft_cb6016d22d9ff53d432c4bf2 | REVIEW | BQ,BS,BU | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 1105 | sft_2c7453a0bac2acace7aa4e1e | REVIEW | — | — |
| 1106 | sft_61ab78c5208a89a459fd6aa7 | REVIEW | — | — |
| 1107 | sft_b286c36883b10fc3eb874dd8 | REVIEW | — | — |
| 1108 | sft_c731d8d0e4053215d736ff06 | REVIEW | — | — |
| 1109 | sft_81e759a1bf459dbaea0d6f60 | REVIEW | BS | LD_009 |
| 1110 | sft_47499356a719a4a192515174 | REVIEW | ESIM,QEX | — |
| 1111 | sft_654c5f56816252e041de94cd | REVIEW | — | — |
| 1112 | sft_c31361ee4a1e3f3398ed41d8 | REVIEW | — | — |
| 1113 | sft_8a4cfef5ac34937b6a75d73b | REVIEW | — | — |
| 1114 | sft_cef95e113e6553059b96e1de | REVIEW | — | — |
| 1115 | sft_45848253d6d440c49cf1a63e | REVIEW | BS,SEMI | TT_011 |
| 1116 | sft_eb7c161141bd7a0abc9cd158 | REVIEW | ESIM,QEX | — |
| 1117 | sft_f8c9a892d72387c70517e1d3 | REVIEW | — | — |
| 1118 | sft_07229d845fd78866facb119e | REVIEW | — | — |
| 1119 | sft_21ea7b55f59abbd83f7c1c53 | REVIEW | — | — |
| 1120 | sft_1db97710d9404b81ca79fede | REVIEW | BS | TT_005,TT_006 |
| 1121 | sft_ee97ea96741ddd92a206664a | REVIEW | — | — |
| 1122 | sft_8399e399fb726346dfccd031 | REVIEW | — | — |
| 1123 | sft_bae760cbce2d00d9f3fc0c36 | REVIEW | SEMI | — |
| 1124 | sft_3b9a12f496245994281a3daa | REVIEW | — | — |
| 1125 | sft_267ec90c5294a991c173e262 | REVIEW | SEMI | — |
| 1126 | sft_855c9be6ec59cb2b2a992b2c | REVIEW | — | — |
| 1127 | sft_d428783dce9ab4583286c7b2 | REVIEW | — | — |
| 1128 | sft_e733f8c106e39464512e47c0 | REVIEW | — | — |
| 1129 | sft_36d6d7ca01e14609fcb9da33 | REVIEW | — | — |
| 1130 | sft_26b3f46e54bece5d5a9999bb | REVIEW | — | — |
| 1131 | sft_14df191a7b1df8718161f61d | REVIEW | — | — |
| 1132 | sft_786c4f4673f1a98e700b33fd | REVIEW | SEMI | — |
| 1133 | sft_00a1dcf45ae3e9040a2daa58 | REVIEW | — | — |
| 1134 | sft_fd916dbe5836d84d8568c0b3 | REVIEW | — | — |
| 1135 | sft_6128bc17bada2bf90ada3f11 | REVIEW | — | — |
| 1136 | sft_2dcfd6d08d56befc27c19c93 | REVIEW | — | — |
| 1137 | sft_b4ef5571e6139b9e2bdad8d0 | REVIEW | CK,QSIM | — |
| 1138 | sft_9c9240bac80a315d2530af8a | REVIEW | — | — |
| 1139 | sft_5a14651ab8358ac85d615fbe | REVIEW | — | — |
| 1140 | sft_6d6a0a638e0b001811859247 | REVIEW | — | — |
| 1141 | sft_c14d4d13b93ac243f4e99e4a | REVIEW | SEMI | — |
| 1142 | sft_9ad27bfae5d92a1dec010e31 | REVIEW | SEMI | — |
| 1143 | sft_3722be038b920675d19f0146 | REVIEW | SEMI | — |
| 1144 | sft_153e3d473af313db3a2b4eac | REVIEW | — | — |
| 1145 | sft_69f31683e921ed875de8f4c2 | REVIEW | — | — |
| 1146 | sft_cf707b013006afd95ff2749d | REVIEW | BQ,BS,BU,SEMI | LD_027,LD_049 |
| 1147 | sft_facefa99b3f360eba55c6662 | REVIEW | QSIM | — |
| 1148 | sft_1cf079bcb6505bb0a3eda82b | REVIEW | — | — |
| 1149 | sft_98a6db6be12305f626c2de41 | REVIEW | ESIM,QEX | — |
| 1150 | sft_d410498c21c56376058f3bad | REVIEW | — | — |
| 1151 | sft_8b75f3cafc17d556fdd4eca4 | REVIEW | BS | LD_027,LD_049 |
| 1152 | sft_5193c03eb593a8da8a77d48c | REVIEW | SEMI | — |
| 1153 | sft_7c76dd7238cf57af0fede0f7 | REVIEW | — | — |
| 1154 | sft_aea83cfd22a0e1560b09cc5a | REVIEW | SEMI | — |
| 1155 | sft_cf26bed8126d23608b4de6e9 | REVIEW | — | — |
| 1156 | sft_8548d54f34a14ec161670836 | REVIEW | BS | LD_034 |
| 1157 | sft_445ebb84283569c2d1821447 | REVIEW | SEMI | — |
| 1158 | sft_8b82751ac2cd52fdf9af5b57 | REVIEW | — | — |
| 1159 | sft_b557ff7dd0815dbb754100d6 | REVIEW | — | — |
| 1160 | sft_4075dffaba817cd353026627 | REVIEW | ELL,QSIM | — |
| 1161 | sft_6f0388a36d984e3397b42dcf | REVIEW | — | — |
| 1162 | sft_7c6ee4fb3a4645e24464ac1a | REVIEW | — | — |
| 1163 | sft_8fd47e6e19519d4dc09ace3d | REVIEW | ASIM,ESIM,QEX | — |
| 1164 | sft_7b808814e118e517f192be48 | REVIEW | — | — |
| 1165 | sft_47305c53ba4f80f490a40a03 | REVIEW | QSIM | — |
| 1166 | sft_aaddc2c751b34043d6573e40 | REVIEW | — | — |
| 1167 | sft_b93c7cc05e0dff7aaa7e913d | REVIEW | — | — |
| 1168 | sft_89e192b6521df787ba496953 | REVIEW | — | — |
| 1169 | sft_2c43b10f380cf9fc4251bbfc | REVIEW | QSIM | — |
| 1170 | sft_42ebdd5a7ea07cb9775c3a8a | REVIEW | BS,SEMI | LD_027,LD_049 |
| 1171 | sft_4ad8bd28a29d62045b9a0287 | REVIEW | — | — |
| 1172 | sft_6e9b44c0c8f6b4977e5f0484 | REVIEW | — | — |
| 1173 | sft_041b2348b81c7ddf5e2e4759 | REVIEW | QSIM | — |
| 1174 | sft_db783b38c6733cda9186127e | REVIEW | BS,SEMI | TT_038 |
| 1175 | sft_4666092c31bcb237bc0e4eee | REVIEW | — | — |
| 1176 | sft_c07ead6a0bc3d46a02274d0e | REVIEW | — | — |
| 1177 | sft_919d798074d8cd175277f5c4 | REVIEW | — | — |
| 1178 | sft_142ac0f15a8b7adea43f7df9 | REVIEW | — | — |
| 1179 | sft_b5d17c8e91171c21db709948 | REVIEW | ESIM,QEX | — |
| 1180 | sft_66187b0f6115b470233d0fa1 | REVIEW | — | — |
| 1181 | sft_13fb0fcaad2a498a633c4d78 | REVIEW | BS | GD_019,GD_026,GD_049 |
| 1182 | sft_388d8a4e213d6317604728cb | REVIEW | — | — |
| 1183 | sft_0ef2787ac46e057e61a566f2 | REVIEW | SEMI | — |
| 1184 | sft_6a2781dbb64424171e368827 | REVIEW | — | — |
| 1185 | sft_7685d8b94f849bbaed2c69f5 | REVIEW | — | — |
| 1186 | sft_e4df7efa331b68338e0b0b6b | REVIEW | QSIM,SEMI | — |
| 1187 | sft_c4f9746be1e6b57b073efec7 | REVIEW | BS,BU | LD_015,LD_025,LD_036,LD_040 |
| 1188 | sft_719e9c3b14e5b6f59816282b | REVIEW | QSIM | — |
| 1189 | sft_80abb4f2583b297649c87077 | REVIEW | — | — |
| 1190 | sft_2a10ccc2fc7443fa7b435eb1 | REVIEW | — | — |
| 1191 | sft_78bf2aabe54aa0adc491cf7d | REVIEW | — | — |
| 1192 | sft_2bf21bbdbd88776002c274ab | REVIEW | — | — |
| 1193 | sft_342faacbf4434047279caf43 | REVIEW | — | — |
| 1194 | sft_d5f50680edea3804e26c9813 | REVIEW | — | — |
| 1195 | sft_c88de18e836cbb80c352478a | REVIEW | — | — |
| 1196 | sft_60bff24db14404a8e551262d | REVIEW | SEMI | — |
| 1197 | sft_784207f18eec47d11883fb2d | REVIEW | QSIM | — |
| 1198 | sft_8a69656b5b40deae1a14b648 | REVIEW | — | — |
| 1199 | sft_61381c469815b5894042ff95 | REVIEW | — | — |
| 1200 | sft_cf1c979dbe25d73076cb4c5c | REVIEW | — | — |
| 1201 | sft_52602307b9aba078f267868e | REVIEW | ESIM,QEX | — |
| 1202 | sft_ef4e1c735e7b7328f9252407 | REVIEW | — | — |
| 1203 | sft_82bb68bc1dbb8032decbdb44 | REVIEW | — | — |
| 1204 | sft_3857357991165481f759bc37 | REVIEW | SEMI | — |
| 1205 | sft_e49de2e026c132acce510cf7 | REVIEW | — | — |
| 1206 | sft_a9c2d51d9fb3cf0d0dbebbc2 | REVIEW | — | — |
| 1207 | sft_0cbed41c2b9ea336a29e503d | REVIEW | QSIM,SEMI | — |
| 1208 | sft_1dff44edb3b73657a3b5c7ea | REVIEW | — | — |
| 1209 | sft_2ffe5652efba0d3a9c4cee5d | REVIEW | — | — |
| 1210 | sft_5b9ab65dad6a48168addca4b | REVIEW | QSIM,SEMI | — |
| 1211 | sft_bd22e86563a136e656989e6d | REVIEW | BS,BU | LD_016,LD_017,LD_031,LD_032 |
| 1212 | sft_a135ad3736ca929a56550c57 | REVIEW | SEMI | — |
| 1213 | sft_47a60d822d565850f5fbe692 | REVIEW | — | — |
| 1214 | sft_8e4f578c467facc591b600f1 | REVIEW | SEMI | — |
| 1215 | sft_b4bbf19dd6e8db1ab9f9f142 | REVIEW | — | — |
| 1216 | sft_dc04cff0424a79e35fb57912 | REVIEW | — | — |
| 1217 | sft_c4cb6d2c8dd317ffc25562c3 | REVIEW | — | — |
| 1218 | sft_79241aaff82bc99faf4f1819 | REVIEW | BQ,BS,BU,QSIM | GD_010,GD_021,GD_037 |
| 1219 | sft_893a906787b8e0ea7b331ddd | REVIEW | — | — |
| 1220 | sft_bc2c1b18e09e4c651469c932 | REVIEW | — | — |
| 1221 | sft_a825bc7b6dd674976050974f | REVIEW | — | — |
| 1222 | sft_c1c797c0f833fcd6c9dceebd | REVIEW | SEMI | — |
| 1223 | sft_1a4afc221a4187ac4cb5b531 | REVIEW | — | — |
| 1224 | sft_5cf93cad45157481b89d655c | REVIEW | — | — |
| 1225 | sft_51b5e779707ba1a941ea76a3 | REVIEW | — | — |
| 1226 | sft_e7d4cca152dc0cdd3f92d805 | REVIEW | — | — |
| 1227 | sft_9d3789e3804e2e831953706d | REVIEW | — | — |
| 1228 | sft_150802d0383907e37bf59b6c | REVIEW | — | — |
| 1229 | sft_ef9ae5b2399ba804a51c93f6 | REVIEW | SEMI | — |
| 1230 | sft_1494ee05db91af5542c1462f | REVIEW | — | — |
| 1231 | sft_ca07638cf153a545685749b1 | REVIEW | — | — |
| 1232 | sft_5140e72d2a6970f23ec37787 | REVIEW | — | — |
| 1233 | sft_0cc22d08e66ff0fa5ce20f9d | REVIEW | — | — |
| 1234 | sft_242d417caa550f239b06fedb | REVIEW | — | — |
| 1235 | sft_e14fab9e9b70be23fc6d9a38 | REVIEW | BS | GD_008,GD_033 |
| 1236 | sft_826594a798498aa238241591 | REVIEW | — | — |
| 1237 | sft_9135381b358501eb491cb53b | REVIEW | — | — |
| 1238 | sft_2df0b45c6dd679dfe507f537 | REVIEW | QSIM | — |
| 1239 | sft_ed01b71e42da24902fdfcb51 | REVIEW | — | — |
| 1240 | sft_acb8580268f8f84e87b7bf86 | REVIEW | — | — |
| 1241 | sft_915f7455832744ebbd8158d3 | REVIEW | — | — |
| 1242 | sft_5f2e6a6bda1f9210c87de3af | REVIEW | BS | GD_006,GD_028,GD_033 |
| 1243 | sft_d248acf746148d62a81b7c98 | REVIEW | — | — |
| 1244 | sft_f28c5d608d6270a032e1342a | REVIEW | — | — |
| 1245 | sft_c6f400a6054460ab9ffcbc0f | REVIEW | — | — |
| 1246 | sft_5c3d1c9b167adf59aff92ed3 | REVIEW | — | — |
| 1247 | sft_433c32030f9acf7e6b1da15e | REVIEW | — | — |
| 1248 | sft_70eca78ccfcd1af78049a31f | REVIEW | BS,QSIM | GD_013,GD_014,GD_025,GD_034,GD_037,GD_038,GD_046,GD_050 |
| 1249 | sft_272e5e49766ebeb8c047ac3c | REVIEW | — | — |
| 1250 | sft_bb260e8dc1a1709b7c6f45fe | REVIEW | BS | GD_006,GD_028,GD_033 |
| 1251 | sft_1701dcddcd5de4bc4bda15fd | REVIEW | SEMI | — |
| 1252 | sft_202149ea26a8d926067921fe | REVIEW | — | — |
| 1253 | sft_a411c1629b90d80792bad8ba | REVIEW | SEMI | — |
| 1254 | sft_f6b43bf531b33177d8ed1ec7 | REVIEW | RN | — |
| 1255 | sft_b386aa5d6ccfc86782573217 | REVIEW | — | — |
| 1256 | sft_02e7f2adddcaec5e900628ec | REVIEW | — | — |
| 1257 | sft_9d71a18e62ee18674d3da954 | REVIEW | — | — |
| 1258 | sft_5c9ff0097b8bd6a186bb8bbc | REVIEW | BS | LD_011,LD_013,LD_021,LD_039,LD_047 |
| 1259 | sft_726f0082d966aabba631b00b | REVIEW | — | — |
| 1260 | sft_4a920f89e80d795109d59d15 | REVIEW | QSIM,SEMI | — |
| 1261 | sft_dd0abc33b3151d4f26bc7718 | REVIEW | — | — |
| 1262 | sft_d8d7db0407ac1dce5093df10 | REVIEW | — | — |
| 1263 | sft_99c9cdd3d366d59dc940b836 | REVIEW | — | — |
| 1264 | sft_a20ec907e49f59d033cdce59 | REVIEW | — | — |
| 1265 | sft_346c33811bbebbe7e4bd4ab5 | REVIEW | — | — |
| 1266 | sft_c35aa6508ec039ee842b8da5 | REVIEW | — | — |
| 1267 | sft_e00d067627f02eba5bff829d | REVIEW | — | — |
| 1268 | sft_d8aae2792600000b9a46f125 | REVIEW | ASIM,QSIM,SEMI | — |
| 1269 | sft_95aa2db3aef59cf360688af5 | REVIEW | — | — |
| 1270 | sft_3d4147600bf67bc2463d4965 | REVIEW | SEMI | — |
| 1271 | sft_a87d41f00296adabc9640192 | REVIEW | — | — |
| 1272 | sft_109ad7033e38500d8bacfafc | REVIEW | — | — |
| 1273 | sft_3748f5ea15a90b3b15f0c7b2 | REVIEW | SEMI | — |
| 1274 | sft_7594966e54f62615e9044dfe | REVIEW | — | — |
| 1275 | sft_ed8d02b6c54cca3a5b583a65 | REVIEW | QSIM,SEMI | — |
| 1276 | sft_022aa08b7c1279993b0fb44b | REVIEW | — | — |
| 1277 | sft_b91e998517506045c28de9f0 | REVIEW | — | — |
| 1278 | sft_c75632ee69d5460bb6d1962a | REVIEW | — | — |
| 1279 | sft_3e1597978f366912d8615a99 | REVIEW | — | — |
| 1280 | sft_b9edb5720066820503544597 | REVIEW | — | — |
| 1281 | sft_34bcf58d4b8b94499ebb9883 | REVIEW | — | — |
| 1282 | sft_dad04eec2986106a8893e068 | REVIEW | — | — |
| 1283 | sft_166cec80051fba495e0fb2c8 | REVIEW | — | — |
| 1284 | sft_6a802d0899e9e063d17d6487 | REVIEW | — | — |
| 1285 | sft_2f25476829d938708b71cae7 | REVIEW | — | — |
| 1286 | sft_d865977f065863d4d3e9696d | REVIEW | — | — |
| 1287 | sft_cec577c02eee5ac449d6f9f9 | REVIEW | — | — |
| 1288 | sft_7cd41ad142615ed97e711daa | REVIEW | — | — |
| 1289 | sft_eb55b0e399a3fd0948f6c9a2 | REVIEW | — | — |
| 1290 | sft_3d181c16767a5b6b365c920d | REVIEW | SEMI | — |
| 1291 | sft_fdf4a51d5a6ee9dc17879f81 | REVIEW | — | — |
| 1292 | sft_dea2bb1da67d58e7b4e5c900 | REVIEW | — | — |
| 1293 | sft_2c35a843dd8ed25347a57904 | REVIEW | — | — |
| 1294 | sft_37b29daf004f2818e2e4ba53 | REVIEW | — | — |
| 1295 | sft_e90480612696263698738d69 | REVIEW | BS | GD_010,GD_021,GD_037 |
| 1296 | sft_fff892b4116ff90418176d08 | REVIEW | SEMI | — |
| 1297 | sft_8659430b6f548be375538a45 | REVIEW | — | — |
| 1298 | sft_b49da69f94ba14ed81d6d004 | REVIEW | — | — |
| 1299 | sft_4cba2db608fde09fc6051979 | REVIEW | — | — |
| 1300 | sft_47a1d1b4920bd9a1a5b46fd8 | REVIEW | — | — |
| 1301 | sft_e866074045d6a6678cd0130c | REVIEW | — | — |
| 1302 | sft_1029f1768b108c53fecd039e | REVIEW | — | — |
| 1303 | sft_fa0b6f6f805c923c6b9d3d07 | REVIEW | — | — |
| 1304 | sft_d2f5898e0db403e785e5f713 | REVIEW | — | — |
| 1305 | sft_2005df392b46c5e389d60215 | REVIEW | — | — |
| 1306 | sft_de69970931fec2b8d57b368d | REVIEW | — | — |
| 1307 | sft_9667a4f45f4cb9782593c677 | REVIEW | — | — |
| 1308 | sft_78151f78b600b9ee1ce3b532 | REVIEW | — | — |
| 1309 | sft_b445238c21877a28d8168ac5 | REVIEW | SEMI | — |
| 1310 | sft_0e633c74671be97631183e60 | REVIEW | BS,QSIM | GD_011,GD_024 |
| 1311 | sft_6bbc20e270e9154787e7946a | REVIEW | — | — |
| 1312 | sft_da234eb6f3a1b681ca817bd4 | REVIEW | — | — |
| 1313 | sft_e1be1535a243b8aaf435fd61 | REVIEW | BS,BU,QSIM | GD_013,GD_014,GD_025,GD_034,GD_037,GD_038,GD_046,GD_050 |
| 1314 | sft_a7a705f92c57e97465df451a | REVIEW | — | — |
| 1315 | sft_438a8b657e28fec82f9b4568 | REVIEW | — | — |
| 1316 | sft_a6b17bdc4f01cbd9cfbfc915 | REVIEW | — | — |
| 1317 | sft_cff8f82338581c3d49118fac | REVIEW | — | — |
| 1318 | sft_8da1167eeb9059e0973e41ec | REVIEW | — | — |
| 1319 | sft_a91517e7923cf996f16db842 | REVIEW | BS,QSIM,SEMI | LD_004 |
| 1320 | sft_22c30b8c911879bc9519f96c | REVIEW | QSIM | — |
| 1321 | sft_970156974c5c7c97c4d87522 | REVIEW | — | — |
| 1322 | sft_ba1e02cdb9199af51749d57d | REVIEW | — | — |
| 1323 | sft_237b99ef46d4e5d59f3c53a4 | REVIEW | — | — |
| 1324 | sft_914319e094b7c4085fd9d2a3 | REVIEW | — | — |
| 1325 | sft_1c6b71231e1f0c35ac9f78bf | REVIEW | ESIM | — |
| 1326 | sft_bbea4d48b6af9b1ff903338b | REVIEW | — | — |
| 1327 | sft_52adf0728db1d6546efddc7d | REVIEW | — | — |
| 1328 | sft_b0c60ed02090b35fc40b001b | REVIEW | — | — |
| 1329 | sft_b54cd088b1054a44b51e8a63 | REVIEW | — | — |
| 1330 | sft_5b93cb6886ce84378bd5b406 | REVIEW | — | — |
| 1331 | sft_c8d149bb968a44364464be87 | REVIEW | — | — |
| 1332 | sft_e51a23161db0e674edd0dbaf | REVIEW | — | — |
| 1333 | sft_bf35961fb1d8be3b420ff54e | REVIEW | — | — |
| 1334 | sft_23e1770522cc82e821359699 | REVIEW | — | — |
| 1335 | sft_41f748a1d183976179828ec4 | REVIEW | SEMI | — |
| 1336 | sft_2953e689d39f654a2b5bcf0b | REVIEW | SEMI | — |
| 1337 | sft_7c895a002cfd93823d28f4c2 | REVIEW | — | — |
| 1338 | sft_09ac449eec2047bb65be09cf | REVIEW | — | — |
| 1339 | sft_d235883d53c0d466e6dd4e22 | REVIEW | SEMI | — |
| 1340 | sft_4f97879eef449f2d6e848bf1 | REVIEW | — | — |
| 1341 | sft_ff5280dcf0197aa3ce4f8e9a | REVIEW | — | — |
| 1342 | sft_7a29f3c4a19133df80e49b88 | REVIEW | — | — |
| 1343 | sft_78f020a292677baf6b427330 | REVIEW | — | — |
| 1344 | sft_2959eb0ef5390eff46cd2ec2 | REVIEW | — | — |
| 1345 | sft_0c6d999e39c4544f299d6ba2 | REVIEW | QSIM | — |
| 1346 | sft_2700b18c6bf6bf83aad7ad2e | REVIEW | — | — |
| 1347 | sft_d912756d43754e74de3d00ac | REVIEW | — | — |
| 1348 | sft_1533a35e5d6c884068e234c0 | REVIEW | BS,SEMI | LD_007,LD_030 |
| 1349 | sft_a77abd3d7b7800624a128af5 | REVIEW | BS | LD_018,LD_029,LD_031 |
| 1350 | sft_7a8d4616468f353469fd6b06 | REVIEW | — | — |
| 1351 | sft_59db99ba70fd3999b970ae89 | REVIEW | SEMI | — |
| 1352 | sft_e39b57496c8f7ad8aa3f660a | REVIEW | — | — |
| 1353 | sft_4f5e6f04c8d1ed091b88b14f | REVIEW | — | — |
| 1354 | sft_6d80f205054fb3b17b3cdd8f | REVIEW | ESIM,QEX | — |
| 1355 | sft_55b3fdd529a30564fe077bcb | REVIEW | — | — |
| 1356 | sft_a349add64bb232f5a09a9831 | REVIEW | — | — |
| 1357 | sft_6bee61b9f47790537e86bf57 | REVIEW | — | — |
| 1358 | sft_120a5b2e0f90bf2099b5a9a1 | REVIEW | SEMI | — |
| 1359 | sft_9266f42cd61b833c4218f130 | REVIEW | SEMI | — |
| 1360 | sft_e855517d52eae3309c45720f | REVIEW | BS | LD_018,LD_029,LD_031 |
| 1361 | sft_9880dfe33cd7c7e48f3fff00 | REVIEW | — | — |
| 1362 | sft_5c2a5c349c64c9a2ac1edbb2 | REVIEW | SEMI | — |
| 1363 | sft_c48f47a568888eb879277604 | REVIEW | — | — |
| 1364 | sft_fbe946370bc85882582fb146 | REVIEW | — | — |
| 1365 | sft_99628faec0145a8eba7956b4 | REVIEW | — | — |
| 1366 | sft_5318439c08cd1483a3d5a97b | REVIEW | — | — |
| 1367 | sft_3ea3a67a8e15c79d20f6fa9a | REVIEW | SEMI | — |
| 1368 | sft_8aa53e24ece82b666a3375b4 | REVIEW | BS,QSIM,SEMI | GD_019,GD_026,GD_049 |
| 1369 | sft_9ea9ad9b5e084667d35770ae | REVIEW | SEMI | — |
| 1370 | sft_df06be1c88dc0abd2a349cef | REVIEW | — | — |
| 1371 | sft_519bf35338502f9a18fe684f | REVIEW | — | — |
| 1372 | sft_ab98ae7b71407f3077c831ee | REVIEW | — | — |
| 1373 | sft_57df4b37c4bad1d2c40dc3ce | REVIEW | — | — |
| 1374 | sft_7507c21803fe8830be7b751f | REVIEW | — | — |
| 1375 | sft_8b061b25808fa88c638c2566 | REVIEW | ESIM,SEMI | — |
| 1376 | sft_e50a370f401c4bdfbf2fbea4 | REVIEW | ESIM,QEX | — |
| 1377 | sft_818243c53b5ce90685fe44d9 | REVIEW | — | — |
| 1378 | sft_0e1df85f63080626a0ef7d86 | REVIEW | — | — |
| 1379 | sft_46f592f804cfd2a286447830 | REVIEW | SEMI | — |
| 1380 | sft_f4ec2a9db667097c90257d38 | REVIEW | — | — |
| 1381 | sft_3612b9b40d9f448b7fd704c9 | REVIEW | — | — |
| 1382 | sft_5f1db95144b312cc8fbc391e | REVIEW | — | — |
| 1383 | sft_e956614e77bffd403bb79239 | REVIEW | — | — |
| 1384 | sft_a085b3cead4dda0a22a09df7 | REVIEW | — | — |
| 1385 | sft_6e62ed0be8a19362865463ef | REVIEW | ESIM,QEX | — |
| 1386 | sft_86c5b43ed2f5bb71be82c39d | REVIEW | BS | GD_006,GD_028,GD_033 |
| 1387 | sft_064a7141b81c9283e02aae49 | REVIEW | — | — |
| 1388 | sft_f538862df11e9530a2c9e710 | REVIEW | — | — |
| 1389 | sft_afff4a4726f23fab55520fc2 | REVIEW | BQ,BS,BU | LD_004,LD_026 |
| 1390 | sft_73ce1597e3c277d44bc4d578 | REVIEW | — | — |
| 1391 | sft_e34093e52e66fad1caedf0d1 | REVIEW | SEMI | — |
| 1392 | sft_1e787608765e42c43ea3ac11 | REVIEW | SEMI | — |
| 1393 | sft_b210494d69c4fcb278b530ab | REVIEW | — | — |
| 1394 | sft_306fc9e85730e280e8670dd8 | REVIEW | QSIM | — |
| 1395 | sft_9d858b82be25b49958ed7886 | REVIEW | — | — |
| 1396 | sft_6c7368ec78d0a31f041dc8d7 | REVIEW | SEMI | — |
| 1397 | sft_32f14c1d11d4ba51038149e3 | REVIEW | — | — |
| 1398 | sft_fb4273f43511876dc6d3aebb | REVIEW | — | — |
| 1399 | sft_305f780d25a3a7f509445804 | REVIEW | — | — |
| 1400 | sft_024aa8e3fad3f55d3e3f08be | REVIEW | — | — |
| 1401 | sft_93242a6719aaf9e40cb152d4 | REVIEW | BS | TT_004,TT_007,TT_039 |
| 1402 | sft_4a1030c37c12cc99a8cc4c57 | REVIEW | BS,SEMI | LD_007,LD_030 |
| 1403 | sft_ad54b8f237491799cbaa07c3 | REVIEW | — | — |
| 1404 | sft_d10ce390b70aef1a19e12049 | REVIEW | — | — |
| 1405 | sft_03befd43cd14e2a46aef56c2 | REVIEW | — | — |
| 1406 | sft_6e859aff2c7fe83a1192591f | REVIEW | SEMI | — |
| 1407 | sft_894b42ae1eab321f2a9eaa45 | REVIEW | — | — |
| 1408 | sft_d046600b6aa0e9c4edee2c8d | REVIEW | — | — |
| 1409 | sft_2df5e12ff7a32a8ad6e134b8 | REVIEW | QSIM | — |
| 1410 | sft_d304e0606e23b3967feabcf0 | REVIEW | — | — |
| 1411 | sft_dc1a5b8acd7c7e7d916bc676 | REVIEW | — | — |
| 1412 | sft_8fb30461467ef4716fe114d2 | REVIEW | BS,QSIM,SEMI | LD_004 |
| 1413 | sft_a2f9b9e5692c6ad219ee6551 | REVIEW | — | — |
| 1414 | sft_bcc9017661ca3cb1a8636892 | REVIEW | BS | TT_006,TT_015,TT_027,TT_030 |
| 1415 | sft_f80a91289e81bf1106d2b295 | REVIEW | — | — |
| 1416 | sft_f7142305df4c3efc8dd476d0 | REVIEW | — | — |
| 1417 | sft_bed9a7fd5bbf9263b65e6ec5 | REVIEW | BQ,BS,BU,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 1418 | sft_ed229d7d0005aedf33e7d86a | REVIEW | — | — |
| 1419 | sft_c541f9af815ac856746e6b50 | REVIEW | — | — |
| 1420 | sft_33717dbfa7387d028fd32b91 | REVIEW | QSIM | — |
| 1421 | sft_4da6cc8322c8819d00a527c2 | REVIEW | SEMI | — |
| 1422 | sft_f44c49f32bc7f1d81192930a | REVIEW | BQ,BS,BU,QSIM | GD_003,GD_012,GD_014,GD_023,GD_024,GD_037,GD_038,GD_046,GD_050 |
| 1423 | sft_511089c56d38b97b6b8e7789 | REVIEW | — | — |
| 1424 | sft_02e8bc034a56c17a0267b198 | REVIEW | — | — |
| 1425 | sft_94c7a54e72e3538d0e3a2756 | REVIEW | SEMI | — |
| 1426 | sft_a88b60f5dbb2c1099ac3ab32 | REVIEW | BQ,BS,BU,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 1427 | sft_285d46c1db6ff914cc69e4ea | REVIEW | ESIM,QEX,SEMI | — |
| 1428 | sft_6c000289f4d8e0a593de7160 | REVIEW | — | — |
| 1429 | sft_5769338ced71b99d7750bf3b | REVIEW | — | — |
| 1430 | sft_285918d4ca8d103814bef951 | REVIEW | — | — |
| 1431 | sft_b91b9f38a2407a3b6ac46e28 | REVIEW | — | — |
| 1432 | sft_566b85776e09ce3a59d83bd9 | REVIEW | — | — |
| 1433 | sft_ccff31aacb13491c889f3827 | REVIEW | QSIM | — |
| 1434 | sft_033615d29002b3fa0f4ca847 | REVIEW | — | — |
| 1435 | sft_d4b29a6eb42e4c2a8dec300d | REVIEW | BS,ESIM,QEX | LD_009 |
| 1436 | sft_f6821026b921092a3a3aa0d2 | REVIEW | — | — |
| 1437 | sft_7d5068305c32bb8d0f316ef9 | REVIEW | — | — |
| 1438 | sft_6315818cc5b612370123f76f | REVIEW | QSIM | — |
| 1439 | sft_4023acb9b7c70989408f0434 | REVIEW | — | — |
| 1440 | sft_461be49398e121363f0dea63 | REVIEW | — | — |
| 1441 | sft_b3e499b486d919b2c314c907 | REVIEW | SEMI | — |
| 1442 | sft_427c712bc0959e89a965a856 | REVIEW | — | — |
| 1443 | sft_034a2e2f998bacfd3d5af46d | REVIEW | SEMI | — |
| 1444 | sft_11584e28cdb8edbd70a2fe51 | REVIEW | BS,SEMI | TT_038 |
| 1445 | sft_8c2a51cf3cdf406e23a29412 | REVIEW | QSIM | — |
| 1446 | sft_42947128f838e97a9a40105e | REVIEW | — | — |
| 1447 | sft_65341bd5e29d364a557cc3cb | REVIEW | — | — |
| 1448 | sft_11d66dc7ee9a70b0622394f9 | REVIEW | — | — |
| 1449 | sft_72a7b7a55efaafb78274d10b | REVIEW | — | — |
| 1450 | sft_0c3f7da5edd5b662adb6a4d5 | REVIEW | — | — |
| 1451 | sft_70fb45cd97a6161ea44c851b | REVIEW | SEMI | — |
| 1452 | sft_aa54a38388e502e88ecf8904 | REVIEW | — | — |
| 1453 | sft_e3834e946c23af771d42847b | REVIEW | — | — |
| 1454 | sft_6722d9f26bbfb8875c447fd9 | REVIEW | — | — |
| 1455 | sft_a00d64954b20e65ace14d62f | REVIEW | — | — |
| 1456 | sft_c33a9d9c212fefe987d589ac | REVIEW | SEMI | — |
| 1457 | sft_acd82eed10eab71bec1eb5de | REVIEW | — | — |
| 1458 | sft_c05e04e5759f45f00f012222 | REVIEW | — | — |
| 1459 | sft_296459afc09a30a3c34d96e8 | REVIEW | — | — |
| 1460 | sft_69fa4af110a55f6b770e8550 | REVIEW | — | — |
| 1461 | sft_01c05e2f5c7ab4c6b91376fb | REVIEW | BS | GD_007 |
| 1462 | sft_c2aab5b24ae0caa95099d552 | REVIEW | SEMI | — |
| 1463 | sft_ebcba908e4f94e4c32ea8a30 | REVIEW | — | — |
| 1464 | sft_9c507179a71d2baab0cd230a | REVIEW | — | — |
| 1465 | sft_ce5a9e0b44ca7f8a40a825a9 | REVIEW | SEMI | — |
| 1466 | sft_a1cb2d07495c091c76899123 | REVIEW | BQ,BS,BU,QSIM | GD_004,GD_015,GD_030,GD_032,GD_047 |
| 1467 | sft_0a34f60d8fa67f4970dc417b | REVIEW | — | — |
| 1468 | sft_726cbce48770f56a8796c0ec | REVIEW | — | — |
| 1469 | sft_2fa653026cdf6545ac90941d | REVIEW | — | — |
| 1470 | sft_61fcf4fb73c8b130eb8a79ed | REVIEW | — | — |
| 1471 | sft_eb9455c04786a54bf2b3d70b | REVIEW | — | — |
| 1472 | sft_285c45192712571aa90a83cb | REVIEW | — | — |
| 1473 | sft_cc1b72164683466091e75aca | REVIEW | BQ,BS,BU | LD_009 |
| 1474 | sft_fdfef030d72cdba832503f47 | REVIEW | — | — |
| 1475 | sft_aac059cb6c5daf1b6a8fc1e1 | REVIEW | SEMI | — |
| 1476 | sft_3469bc10ccd43a90269b392b | REVIEW | — | — |
| 1477 | sft_83b480635b0588e6bdcba142 | REVIEW | — | — |
| 1478 | sft_e929a57f7a9683675b236120 | REVIEW | BS | GD_008,GD_033 |
| 1479 | sft_7d0787874710fadc2f62814a | REVIEW | SEMI | — |
| 1480 | sft_4952ea9d6ebf8fb23a50b33b | REVIEW | — | — |
| 1481 | sft_c1c7d37a52c917fc59da4028 | REVIEW | BQ,BS,BU | TT_048 |
| 1482 | sft_632593fbc7ce6adda7798191 | REVIEW | — | — |
| 1483 | sft_8e63f8d00c3fee0ebd9951b2 | REVIEW | — | — |
| 1484 | sft_b20b3080166c0ac9f3d58e4d | REVIEW | — | — |
| 1485 | sft_1aad6a854e53017d1ebddabd | REVIEW | — | — |
| 1486 | sft_078b2338b06450857a7787c2 | REVIEW | SEMI | — |
| 1487 | sft_bf8e00a3a964b8135ffb578c | REVIEW | — | — |
| 1488 | sft_fe4f1a3310470a6f3fc1c430 | REVIEW | — | — |
| 1489 | sft_ccc9a6ccd472e6f01ae213f3 | REVIEW | — | — |
| 1490 | sft_18366df51f36f9e6ea8876da | REVIEW | — | — |
| 1491 | sft_1cbfd6c17120cb63e95508c7 | REVIEW | — | — |
| 1492 | sft_7db6e54815b4d4a1bb1d9406 | REVIEW | — | — |
| 1493 | sft_4bd0a97e8c23d62229fe0374 | REVIEW | BS | LD_006 |
| 1494 | sft_dfd9008bec52140bad69810c | REVIEW | — | — |
| 1495 | sft_c07c18a14fa4a2e66c7bbb4d | REVIEW | BS | TT_048 |
| 1496 | sft_56279213ae4fd48dbc6afb87 | REVIEW | — | — |
| 1497 | sft_b862b286c5ba481ff3f9098f | REVIEW | — | — |
| 1498 | sft_02d291e937bcf26b74f4d142 | REVIEW | — | — |
| 1499 | sft_eebfc440d69fb7a08d691cab | REVIEW | — | — |
| 1500 | sft_e0015652ddb9342ae7e56539 | REVIEW | — | — |
| 1501 | sft_7b65b62cb9631daab7f43883 | REVIEW | BA,BQ,BS,BU | LD_006 |
| 1502 | sft_570ae29ea34730d5b0ac46b7 | REVIEW | — | — |
| 1503 | sft_d1eebd7972df57d6717a8881 | REVIEW | — | — |
| 1504 | sft_5bc6fc471bf374cbf0b2f866 | REVIEW | — | — |
| 1505 | sft_f90f247119b9788f531a4130 | REVIEW | — | — |
| 1506 | sft_dcd7837bc750683281d5f1ef | REVIEW | — | — |
| 1507 | sft_1b9b9aeb291c4ed54314a850 | REVIEW | SEMI | — |
| 1508 | sft_ffb63b5a0c950f929c9ea439 | REVIEW | SEMI | — |
| 1509 | sft_6a16f2de1a5403356aedf0fd | REVIEW | — | — |
| 1510 | sft_45e3084500bd30ca5afd8dc1 | REVIEW | QSIM | — |
| 1511 | sft_b6772099b4f4d156629f24f8 | REVIEW | ESIM,SEMI | — |
| 1512 | sft_824b5b55ccd69a544a020085 | REVIEW | — | — |
| 1513 | sft_3cad6fbdca3b32ff73b61282 | REVIEW | QSIM | — |
| 1514 | sft_695b316c68e09d5bb09cb127 | REVIEW | SEMI | — |
| 1515 | sft_5575b3f1e9808ef1a75b2be6 | REVIEW | — | — |
| 1516 | sft_9c6debb60e116eeaac124a5e | REVIEW | SEMI | — |
| 1517 | sft_a876449daaf2227a547f682b | REVIEW | ASIM,ESIM,QEX,QSIM,SEMI | — |
| 1518 | sft_ddd217dbd82ae8151a8c24fa | REVIEW | SEMI | — |
| 1519 | sft_fbdcb401061749e1de357850 | REVIEW | — | — |
| 1520 | sft_487f063e72a3a2d514261cd7 | REVIEW | — | — |
| 1521 | sft_6ab9e8a27ffc09f93ee46863 | REVIEW | — | — |
| 1522 | sft_beb741b281e93cbed8339341 | REVIEW | — | — |
| 1523 | sft_767f57e7e752b35643af14a6 | REVIEW | — | — |
| 1524 | sft_d65060d8c83cf79a59b854aa | REVIEW | — | — |
| 1525 | sft_900b30ce32fb427e34b721d7 | REVIEW | — | — |
| 1526 | sft_30122d93029380926eef5068 | REVIEW | — | — |
| 1527 | sft_0d8c1701c04bc9e546d7bf6e | REVIEW | — | — |
| 1528 | sft_eabdb888ec1ec5a94d0c2a21 | REVIEW | — | — |
| 1529 | sft_cccbab7936aeebec216f19ad | REVIEW | — | — |
| 1530 | sft_adf8ada08c834f607e24eef5 | REVIEW | SEMI | — |
| 1531 | sft_f74f2d94953f0e950f8d86c7 | REVIEW | — | — |
| 1532 | sft_14fedaa075322996eead99ab | REVIEW | — | — |
| 1533 | sft_19d64d6cafdb60d84d927350 | REVIEW | QSIM | — |
| 1534 | sft_60af6b3efcd62685073d9e28 | REVIEW | — | — |
| 1535 | sft_f77fe29805ffab4f7ee5b831 | REVIEW | — | — |
| 1536 | sft_902723b380df7a143acb157c | REVIEW | — | — |
| 1537 | sft_aa37e7385e0ac129bffb31e4 | REVIEW | SEMI | — |
| 1538 | sft_880bf9553d99643cbf19adfb | REVIEW | — | — |
| 1539 | sft_d45e6251371cd426e0fcfea8 | REVIEW | — | — |
| 1540 | sft_c222c5c4ddee97ecbb5e865d | REVIEW | SEMI | — |
| 1541 | sft_5bb83da4f236d671c95626ea | REVIEW | — | — |
| 1542 | sft_07000d72c19d4db85211442d | REVIEW | SEMI | — |
| 1543 | sft_78b2d3c88683a49c0e24a746 | REVIEW | SEMI | — |
| 1544 | sft_1d043ff7f23d2aa9497d77c1 | REVIEW | QSIM,SEMI | — |
| 1545 | sft_7ff82afd1fc622058c6b208f | REVIEW | — | — |
| 1546 | sft_42c8f6d8da25cc7043643fa0 | REVIEW | — | — |
| 1547 | sft_4551e9f23fb56a8a836f2548 | REVIEW | — | — |
| 1548 | sft_5d1eff968c61ef73fe729cb3 | REVIEW | — | — |
| 1549 | sft_dd254e7c2149f7ae005b3ace | REVIEW | — | — |
| 1550 | sft_675d6d8234bcbbdadd6b4ef5 | REVIEW | — | — |
| 1551 | sft_908ca29fb722c220ff3d854a | REVIEW | — | — |
| 1552 | sft_969200bb2d5296cf4474c40b | REVIEW | — | — |
| 1553 | sft_5dd22353c0cb69bdb8477188 | REVIEW | ESIM,QEX,SEMI | — |
| 1554 | sft_5183de9621ed4878db4a0652 | REVIEW | BS,BU | GD_017,GD_025 |
| 1555 | sft_df184fd2bb3132fcacc161b6 | REVIEW | SEMI | — |
| 1556 | sft_dd54ae7774ff95315f0effc3 | REVIEW | BQ,BS,BU,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 1557 | sft_5698f8caf5d655a39a4f133b | REVIEW | ASIM,ESIM,QEX | — |
| 1558 | sft_f3524525e4580b43400e8568 | REVIEW | — | — |
| 1559 | sft_fccdafbdad31fa908fa2b19c | REVIEW | — | — |
| 1560 | sft_fee51c353ba1e4acdbb54fea | REVIEW | — | — |
| 1561 | sft_c13c487ba12726a1683c1c3b | REVIEW | — | — |
| 1562 | sft_bc9b9779107414c25520a018 | REVIEW | — | — |
| 1563 | sft_1f9e4b37a488b613a2d8205e | REVIEW | — | — |
| 1564 | sft_fd2df49adde5d9d87598cd1f | REVIEW | — | — |
| 1565 | sft_efbb86d24f31a44a759fa5f5 | REVIEW | — | — |
| 1566 | sft_b47086e95bdc51fe41014eb2 | REVIEW | — | — |
| 1567 | sft_b1be995b2685ecca0e806da2 | REVIEW | — | — |
| 1568 | sft_611031d078aa941133307b03 | REVIEW | — | — |
| 1569 | sft_41b027bbcca3b21d5acaf2f2 | REVIEW | — | — |
| 1570 | sft_1e064e82105173113acf303b | REVIEW | — | — |
| 1571 | sft_3a98ea8849259e09cff534e4 | REVIEW | — | — |
| 1572 | sft_ee7de6fd1d7fef7966900fc8 | REVIEW | — | — |
| 1573 | sft_8f75e97895e8393355cc305e | REVIEW | BQ,BS,BU | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 1574 | sft_a5990ebf2b384c2d395d45e7 | REVIEW | SEMI | — |
| 1575 | sft_1cec2d717ba4dd58a207a2bb | REVIEW | — | — |
| 1576 | sft_7442040a8a18847ac2b01ebd | REVIEW | — | — |
| 1577 | sft_987aa8e51072434afee1b6d3 | REVIEW | — | — |
| 1578 | sft_ed9f186a74b43bbb12d13cd5 | REVIEW | BA,BS | LD_002,LD_023,LD_037,LD_050 |
| 1579 | sft_5459bad4b5654d84816afdcd | REVIEW | — | — |
| 1580 | sft_a026028ff74065261445f31f | REVIEW | QSIM | — |
| 1581 | sft_bab9677b3c0cac70b04e6e25 | REVIEW | SEMI | — |
| 1582 | sft_c58cd81f9f74cb0410e7c6b5 | REVIEW | — | — |
| 1583 | sft_046a82527ca5538418d94e26 | REVIEW | ESIM,QEX,SEMI | — |
| 1584 | sft_3f775c912ff35de1d8cb475c | REVIEW | — | — |
| 1585 | sft_3f0292a351eed059eb34b774 | REVIEW | — | — |
| 1586 | sft_c2c7f35822f2c3a388befb85 | REVIEW | — | — |
| 1587 | sft_9fde16cdc05e6a2137ce8afa | REVIEW | QSIM | — |
| 1588 | sft_6c494b20ca1e3eb33523e6a5 | REVIEW | SEMI | — |
| 1589 | sft_515ab68b95bc50f5fda1836e | REVIEW | SEMI | — |
| 1590 | sft_95262a13e919102c5ea11d9a | REVIEW | — | — |
| 1591 | sft_b824a898c124759653e53b13 | REVIEW | QSIM,SEMI | — |
| 1592 | sft_ad7ba5615192db8242cd5370 | REVIEW | — | — |
| 1593 | sft_faf2142a7c451863ca9838b7 | REVIEW | — | — |
| 1594 | sft_6afa77deeec22b0b3bd6d911 | REVIEW | — | — |
| 1595 | sft_cbcf5bfdc134d8562878e7a9 | REVIEW | — | — |
| 1596 | sft_6ab05f05dac1538738163bf5 | REVIEW | — | — |
| 1597 | sft_118e364c74aec152de4d678b | REVIEW | SEMI | — |
| 1598 | sft_c1e53567b954f5278e486fcf | REVIEW | — | — |
| 1599 | sft_827b8bf5fe955ce63ba29d33 | REVIEW | — | — |
| 1600 | sft_d955d78dbfc1bf720b2b44a8 | REVIEW | ESIM,QEX | — |
| 1601 | sft_3c6a21ee21d3565c644e0d85 | REVIEW | — | — |
| 1602 | sft_dbadb7bc294e3d94781dd731 | REVIEW | — | — |
| 1603 | sft_956cbf60d41c4d98ef8dcd4c | REVIEW | QSIM,SEMI | — |
| 1604 | sft_bf7d4c772b42ac3d8148be0f | REVIEW | SEMI | — |
| 1605 | sft_c1188a1cbc9279af2d2038d9 | REVIEW | — | — |
| 1606 | sft_1a8cebae87afe1299ca9ea41 | REVIEW | — | — |
| 1607 | sft_ab5b62f8764db33b7a84d361 | REVIEW | QSIM | — |
| 1608 | sft_bd851bf4daf7bbf3a2c238c5 | REVIEW | — | — |
| 1609 | sft_b5e0e7d9d4406c749cd3a818 | REVIEW | SEMI | — |
| 1610 | sft_780bcc0ca9f50481c74447af | REVIEW | — | — |
| 1611 | sft_3d41107243b421aa27b7ca2f | REVIEW | SEMI | — |
| 1612 | sft_a0b3097adc58a9db8aa601f8 | REVIEW | — | — |
| 1613 | sft_3af9ce68411b92af53e4a40e | REVIEW | — | — |
| 1614 | sft_08fe27f50314f0a24b895ec7 | REVIEW | — | — |
| 1615 | sft_58c068de130a80da87231dd0 | REVIEW | BS | LD_004 |
| 1616 | sft_15f14098429a08c42f28337e | REVIEW | — | — |
| 1617 | sft_dcf467f91abafceba7257afb | REVIEW | — | — |
| 1618 | sft_c40240a70b07256110c867f3 | REVIEW | — | — |
| 1619 | sft_f32d1681b7a855c3ac5dca43 | REVIEW | — | — |
| 1620 | sft_f3329ab8637fdadcb397ec94 | REVIEW | SEMI | — |
| 1621 | sft_f32cc652a1512125a7c50cec | REVIEW | — | — |
| 1622 | sft_c2ad150b9f5416c8f105528e | REVIEW | SEMI | — |
| 1623 | sft_05283bec05bd8a4684cf464a | REVIEW | QSIM | — |
| 1624 | sft_c948c4cfdccf8f7cdaf22617 | REVIEW | — | — |
| 1625 | sft_521680ec56dff4da07677e43 | REVIEW | — | — |
| 1626 | sft_672aa4bb69aa2aba017e3959 | REVIEW | — | — |
| 1627 | sft_809122b607e1347d7bd68233 | REVIEW | — | — |
| 1628 | sft_39cfb7af155b29f2746ffe5b | REVIEW | SEMI | — |
| 1629 | sft_04a2a953b220d8c2a41a30d5 | REVIEW | SEMI | — |
| 1630 | sft_22f468e93f913b76e17b341b | REVIEW | — | — |
| 1631 | sft_b282c6f2940217b9c756aef6 | REVIEW | — | — |
| 1632 | sft_e93945a8ae3885679a74c50f | REVIEW | — | — |
| 1633 | sft_c18d7ce5ca38007ae1237bb8 | REVIEW | — | — |
| 1634 | sft_476d17a549afa0d6a33f0e82 | REVIEW | — | — |
| 1635 | sft_c10d13dd5a8afc9ced98c0e7 | REVIEW | — | — |
| 1636 | sft_24c43ea15c6bb089572af8c9 | REVIEW | — | — |
| 1637 | sft_f3d0288eafa856f4a88dfb2c | REVIEW | — | — |
| 1638 | sft_2d0ce16c7f1d2ab515a774f4 | REVIEW | SEMI | — |
| 1639 | sft_0facbb7981c140e226186a18 | REVIEW | — | — |
| 1640 | sft_4a47eb5a3879429241e2defc | REVIEW | SEMI | — |
| 1641 | sft_77aa4fea8682b022a9f1cefe | REVIEW | — | — |
| 1642 | sft_45da72cab41d513f7ad3b8ab | REVIEW | — | — |
| 1643 | sft_8c2580bf5dd48503ea612adb | REVIEW | — | — |
| 1644 | sft_bf2abf604095e472d7360d6f | REVIEW | BQ,BS,BU,CK,QSIM,SEMI | GD_013,GD_014,GD_025,GD_034,GD_037,GD_038,GD_046,GD_050 |
| 1645 | sft_2bd2e45e012da0a684901922 | REVIEW | — | — |
| 1646 | sft_9e85d7f4808c8437b5ed26b9 | REVIEW | — | — |
| 1647 | sft_3035683ccfb3dd9f6e0b5038 | REVIEW | — | — |
| 1648 | sft_70e0c35af5e16c59f3901db9 | REVIEW | SEMI | — |
| 1649 | sft_c6e9d92281005ba43b9572c2 | REVIEW | QSIM,SEMI | — |
| 1650 | sft_cfd7e6c7fc90cabdba1bf64d | REVIEW | — | — |
| 1651 | sft_fe8673e82dbf18b8c9214fd0 | REVIEW | — | — |
| 1652 | sft_0c259e835401af0e9e19e82d | REVIEW | — | — |
| 1653 | sft_16ff2fa23d512a273ca3bfe5 | REVIEW | ESIM,QEX | — |
| 1654 | sft_1fff004ed6412944ec071630 | REVIEW | BQ,BS,BU,QSIM,SEMI | GD_003,GD_012,GD_014,GD_023,GD_024,GD_037,GD_038,GD_046,GD_050 |
| 1655 | sft_242224dbec9a00f82cf9f287 | REVIEW | — | — |
| 1656 | sft_e3967908e06bd294dff6d36d | REVIEW | — | — |
| 1657 | sft_179fdc63cb8c30fd55547cd8 | REVIEW | — | — |
| 1658 | sft_533fc36de178d24c3330e4df | REVIEW | — | — |
| 1659 | sft_ed1722f14a1af3bb2faae986 | REVIEW | — | — |
| 1660 | sft_02466900cee4eba6f50057fa | REVIEW | — | — |
| 1661 | sft_a7405b4d60c645cf4ad3b1e1 | REVIEW | BS | LD_015,LD_025,LD_040 |
| 1662 | sft_685b5fdf4dcbf895b450ecc9 | REVIEW | — | — |
| 1663 | sft_6d45a6fe54ed949057fef6b2 | REVIEW | — | — |
| 1664 | sft_b895b6c3f11a78e0bc9b46d8 | REVIEW | — | — |
| 1665 | sft_ca26d31aabc80d9120da1208 | REVIEW | — | — |
| 1666 | sft_00921696dd872546d492761c | REVIEW | ESIM | — |
| 1667 | sft_1727c8d41c05cfa3276259c7 | REVIEW | — | — |
| 1668 | sft_528242461cea871d0f8c36be | REVIEW | — | — |
| 1669 | sft_a61bca6fe85b3659290f1da7 | REVIEW | SEMI | — |
| 1670 | sft_3ee341ec83fe36f2163b8402 | REVIEW | BQ,BS,BU | LD_048 |
| 1671 | sft_3deff53cf61e692501e40b58 | REVIEW | SEMI | — |
| 1672 | sft_72e150a578ee2bbdc904142d | REVIEW | SEMI | — |
| 1673 | sft_2d91cdfb0f38e49a76d0cb07 | REVIEW | — | — |
| 1674 | sft_e9da6de7fd5f049208b4092f | REVIEW | — | — |
| 1675 | sft_f258ac0d4291f402e52713d0 | REVIEW | SEMI | — |
| 1676 | sft_2bbff7976ff3375bf185165e | REVIEW | — | — |
| 1677 | sft_ab0beacf6c48a3b5186330df | REVIEW | — | — |
| 1678 | sft_d8b777cde3dba2df12de42ad | REVIEW | — | — |
| 1679 | sft_d6cfac1fe2885bdcc19364dd | REVIEW | SEMI | — |
| 1680 | sft_260edf2ead60cf16c1825625 | REVIEW | — | — |
| 1681 | sft_8eb5cca8400631c50bbce750 | REVIEW | SEMI | — |
| 1682 | sft_7881d77c3cb5fd436e541c12 | REVIEW | ESIM,QEX,SEMI | — |
| 1683 | sft_fa38305e2213aaebe36c7403 | REVIEW | — | — |
| 1684 | sft_79097d887756f635f79b30f6 | REVIEW | — | — |
| 1685 | sft_d21beb4012a254f074897441 | REVIEW | — | — |
| 1686 | sft_20436804349ffa54e64f60cf | REVIEW | — | — |
| 1687 | sft_418067c1ff12f4c24ae4693f | REVIEW | QSIM,SEMI | — |
| 1688 | sft_b387d8c855299056827a56bc | REVIEW | — | — |
| 1689 | sft_e4b4e7b447a95c5f62788302 | REVIEW | — | — |
| 1690 | sft_efd0744894e5264bb6698d88 | REVIEW | — | — |
| 1691 | sft_d9c0409d90cb8d2fe08f76a2 | REVIEW | BS,QSIM | GD_011,GD_024 |
| 1692 | sft_d16e67cb943cfa4757da3d47 | REVIEW | — | — |
| 1693 | sft_39928cab4d7e74d066775492 | REVIEW | — | — |
| 1694 | sft_f3cb9538aa4a4fbdf8b4bb97 | REVIEW | BS,SEMI | LD_014,LD_024,LD_040 |
| 1695 | sft_e93d9bd53603514d7c26b6e3 | REVIEW | — | — |
| 1696 | sft_ba74df8c39b3e1c505ff25ce | REVIEW | SEMI | — |
| 1697 | sft_371972a79bbe4efab831604f | REVIEW | — | — |
| 1698 | sft_4ac66abfdd30bfabfb14b189 | REVIEW | SEMI | — |
| 1699 | sft_fd5f4e25ca71d651d5006676 | REVIEW | — | — |
| 1700 | sft_2e9cb5bd594a731bb3acd836 | REVIEW | — | — |
| 1701 | sft_00b435e8d97a7832a9a0db05 | REVIEW | BS,QSIM | LD_030 |
| 1702 | sft_5aaffa020a069472a0af4775 | REVIEW | — | — |
| 1703 | sft_8788c670d945f642057a00c1 | REVIEW | BS,SEMI | LD_016,LD_017,LD_031,LD_032 |
| 1704 | sft_f4836505171f5e77b27b9464 | REVIEW | — | — |
| 1705 | sft_7db4d1b02750e6269d5af223 | REVIEW | — | — |
| 1706 | sft_ad6307bd69c5401ec2711af5 | REVIEW | PARENT,SEMI | — |
| 1707 | sft_561472ff369474439bd501a7 | REVIEW | — | — |
| 1708 | sft_7e687f81c0e488180ea46f46 | REVIEW | — | — |
| 1709 | sft_e9d05b25aac35b593b21ded0 | REVIEW | — | — |
| 1710 | sft_8fa40e19b0f151812f029677 | REVIEW | QSIM | — |
| 1711 | sft_60f8a87e87c01f63e45b7f1d | REVIEW | — | — |
| 1712 | sft_1099dffa47cce5c9a67dd7f4 | REVIEW | QSIM | — |
| 1713 | sft_a61922ed50ac815cbe03f4a6 | REVIEW | SEMI | — |
| 1714 | sft_5d8a9106fd5a3865192a997e | REVIEW | BS | TT_048 |
| 1715 | sft_51c15beb227df2c6806efd62 | REVIEW | ELL,QSIM | — |
| 1716 | sft_ec95263098ae6d2ce300267c | REVIEW | ESIM,QEX | — |
| 1717 | sft_395de1cf1404f03e72769639 | REVIEW | — | — |
| 1718 | sft_8dbe9620bbcecdfa8e5f4a1c | REVIEW | — | — |
| 1719 | sft_d3d1ad8815fa6bb8ef07157c | REVIEW | SEMI | — |
| 1720 | sft_b8897ec408d8f26948b03ae9 | REVIEW | ESIM,QEX,QSIM | — |
| 1721 | sft_6ab274ddb27d321c3938b763 | REVIEW | — | — |
| 1722 | sft_fbc42bbf1b8795cd4c39eaa2 | REVIEW | — | — |
| 1723 | sft_d86ed704ec5749c11d22c994 | REVIEW | — | — |
| 1724 | sft_25f63650e05736225bd1c874 | REVIEW | — | — |
| 1725 | sft_d9e70ab2571025a942bfd802 | REVIEW | — | — |
| 1726 | sft_8748e81a2c2f8427fa0df5ae | REVIEW | — | — |
| 1727 | sft_30db271e714555525c89b999 | REVIEW | SEMI | — |
| 1728 | sft_6557f574011273c312cb36f7 | REVIEW | — | — |
| 1729 | sft_c6ca62e2743cb7eb139b7e95 | REVIEW | — | — |
| 1730 | sft_b3c79bd56963b7e2691ed407 | REVIEW | — | — |
| 1731 | sft_149ea2c8c67da2340a861de5 | REVIEW | — | — |
| 1732 | sft_d5225ffc29b568250a3e8d91 | REVIEW | SEMI | — |
| 1733 | sft_15d14714fa02fee158ad95b3 | REVIEW | — | — |
| 1734 | sft_a1d91ecb9ebb0f90cf4f9670 | REVIEW | — | — |
| 1735 | sft_df83c4124bf36807af004263 | REVIEW | — | — |
| 1736 | sft_d238a77d72215f1e52b58e32 | REVIEW | — | — |
| 1737 | sft_e930584307e67ee5d45168e6 | REVIEW | — | — |
| 1738 | sft_01f00637775cbdbf0a96063d | REVIEW | — | — |
| 1739 | sft_e28243ffe3f9a0d5d9a9842b | REVIEW | SEMI | — |
| 1740 | sft_a829f87815ea0a3db76977eb | REVIEW | — | — |
| 1741 | sft_db2512d77cb9b4aed5c8e4a2 | REVIEW | — | — |
| 1742 | sft_e1a26edc6ff760c8b8ca2523 | REVIEW | — | — |
| 1743 | sft_754519ee923f7d0b03c8737f | REVIEW | — | — |
| 1744 | sft_54e93c683ca51d15676805b4 | REVIEW | SEMI | — |
| 1745 | sft_e57dbd75dcfa12b3d451829f | REVIEW | — | — |
| 1746 | sft_dd3e9ce45e84695cb5c74f62 | REVIEW | — | — |
| 1747 | sft_1594ea2f9c4dcfb9e055131e | REVIEW | — | — |
| 1748 | sft_60d6bb4c4b838e9407cdf7f3 | REVIEW | SEMI | — |
| 1749 | sft_dee997d8ed9241f951b2e3e2 | REVIEW | — | — |
| 1750 | sft_a88e48f1beb9cd157e4104df | REVIEW | — | — |
| 1751 | sft_d36dddee3b784a0879ab6e2d | REVIEW | SEMI | — |
| 1752 | sft_ef8db8b3761684e41131bb15 | REVIEW | SEMI | — |
| 1753 | sft_48771524725023706848aa70 | REVIEW | — | — |
| 1754 | sft_2cc8ca16f171b5b419b116ad | REVIEW | — | — |
| 1755 | sft_a85eb2ebfeae7897e8c804b8 | REVIEW | — | — |
| 1756 | sft_a6207f60de1d892dd7f9e638 | REVIEW | ESIM,QEX | — |
| 1757 | sft_94546099494e3a1ac4ecb508 | REVIEW | — | — |
| 1758 | sft_8649e1324cec25ec803bd3c7 | REVIEW | — | — |
| 1759 | sft_23837542912cdda3dac2a012 | REVIEW | QSIM | — |
| 1760 | sft_244cd29de0cea41250f3a02e | REVIEW | SEMI | — |
| 1761 | sft_dcccc1189dc3ca7b827241f1 | REVIEW | — | — |
| 1762 | sft_78acafb194262d9affae22b4 | REVIEW | — | — |
| 1763 | sft_48ea798440ba566af7d9e9cc | REVIEW | — | — |
| 1764 | sft_29fa8ae6ae29850106c03e5a | REVIEW | — | — |
| 1765 | sft_9b29faff705b8b8f9c37e8b5 | REVIEW | — | — |
| 1766 | sft_57ec75ec066ba9ba6f1362ce | REVIEW | — | — |
| 1767 | sft_3c42305a8da87222692be8f8 | REVIEW | — | — |
| 1768 | sft_de96e04eea4166817757363a | REVIEW | — | — |
| 1769 | sft_914a1b92166e02116f657fbc | REVIEW | BS,SEMI | LD_002,LD_023,LD_037,LD_050 |
| 1770 | sft_b881b9c537bff6bddad2b323 | REVIEW | SEMI | — |
| 1771 | sft_1137535bc8d8cafc96a31bd1 | REVIEW | SEMI | — |
| 1772 | sft_ed90cadd232383ce32537983 | REVIEW | — | — |
| 1773 | sft_486447aa808f478f72c385bb | REVIEW | — | — |
| 1774 | sft_e4773f19e8137ccc1b7a8ff9 | REVIEW | — | — |
| 1775 | sft_ddc551b8bd6f9bbdd342a27c | REVIEW | — | — |
| 1776 | sft_dd3290ef3f5df0d400b69042 | REVIEW | — | — |
| 1777 | sft_fa7291e61c4f85d60569b3e5 | REVIEW | — | — |
| 1778 | sft_06b3130fc0cf785e476129f5 | REVIEW | — | — |
| 1779 | sft_a81fe868e568dd9dfd673605 | REVIEW | — | — |
| 1780 | sft_db3ede75a0ae27235470678d | REVIEW | — | — |
| 1781 | sft_7a65d3c5cbdc9f7f20d99c25 | REVIEW | — | — |
| 1782 | sft_4061f9250f76b6ec79a6f2f8 | REVIEW | — | — |
| 1783 | sft_6fd067aa56968d316ca86d77 | REVIEW | BQ,BS,BU | LD_006 |
| 1784 | sft_d9c2025ef4a172a32b195f85 | REVIEW | — | — |
| 1785 | sft_42be6c7615e823c78ab53d04 | REVIEW | — | — |
| 1786 | sft_367cf62758cfd2d151462dd4 | REVIEW | — | — |
| 1787 | sft_182d80269124d6a83436ace3 | REVIEW | — | — |
| 1788 | sft_bbe4df3d1252af37129627c0 | REVIEW | — | — |
| 1789 | sft_a412e33c2ee1a10afbefb5b9 | REVIEW | — | — |
| 1790 | sft_323082475c552448e333fd79 | REVIEW | — | — |
| 1791 | sft_b89f358a5413b27bd0f9e45e | REVIEW | — | — |
| 1792 | sft_4a50f586f2e7c33c812d0a87 | REVIEW | QSIM | — |
| 1793 | sft_25997511ce87f1303578b3b9 | REVIEW | — | — |
| 1794 | sft_8c28f849e1cefc297bdf2a22 | REVIEW | SEMI | — |
| 1795 | sft_ceb451775d7cbc007c235a8d | REVIEW | — | — |
| 1796 | sft_9bf2c29fd0d213e86c6fed3b | REVIEW | — | — |
| 1797 | sft_48bd6edecd8ab17199b97daf | REVIEW | — | — |
| 1798 | sft_41f871415523d1e21c4aff86 | REVIEW | — | — |
| 1799 | sft_1f5be4014df4a35b776ccdf8 | REVIEW | SEMI | — |
| 1800 | sft_ec46f4b937b761a5a178cc9e | REVIEW | — | — |
| 1801 | sft_ff27d8299b14c531b18023ee | REVIEW | — | — |
| 1802 | sft_afea4a47d4e5bc1a3cfd850e | REVIEW | — | — |
| 1803 | sft_3fd863889df6eb92b6c53888 | REVIEW | BS | LD_039 |
| 1804 | sft_4117fa65ea1f8a178150c3c1 | REVIEW | — | — |
| 1805 | sft_3239338e06aa9cf4886bff0a | REVIEW | — | — |
| 1806 | sft_aac45ff740a08ee072584b6c | REVIEW | — | — |
| 1807 | sft_1db083e1d7332eef6b7f45d7 | REVIEW | ASIM,ESIM,QEX,SEMI | — |
| 1808 | sft_1d9adaf9d9d511de111306e7 | REVIEW | SEMI | — |
| 1809 | sft_4c9669508567e548051b623f | REVIEW | — | — |
| 1810 | sft_6626a241212e83bf6429a914 | REVIEW | — | — |
| 1811 | sft_21917c54a868430f7c3eb0fb | REVIEW | — | — |
| 1812 | sft_5609506c7e117824f0c32a1e | REVIEW | END | — |
| 1813 | sft_6b2115cee558f76277d1287b | REVIEW | — | — |
| 1814 | sft_21bf42bffd7a736c6b864806 | REVIEW | — | — |
| 1815 | sft_0cac78535c1f6a5c5cef7328 | REVIEW | — | — |
| 1816 | sft_6be158b856f271eb7a89030b | REVIEW | — | — |
| 1817 | sft_d6dbb6627232c10e2b548850 | REVIEW | ESIM,QEX | — |
| 1818 | sft_81c44abc996e3d0dfed94c49 | REVIEW | SEMI | — |
| 1819 | sft_0ae82e95ab2d2632756df50e | REVIEW | — | — |
| 1820 | sft_e193965f3e0955088d4f4b17 | REVIEW | — | — |
| 1821 | sft_1012ce0a7e1e86ec3f2e7f99 | REVIEW | — | — |
| 1822 | sft_5592ccc62657991c0e0d462a | REVIEW | SEMI | — |
| 1823 | sft_df09b1d1ccdb269c777daf6b | REVIEW | — | — |
| 1824 | sft_3ae21cf3c1376b5a76395615 | REVIEW | SEMI | — |
| 1825 | sft_5f70e6047db09a9790c1e692 | REVIEW | — | — |
| 1826 | sft_a65893143eede36c2bfb6c80 | REVIEW | BS | LD_003 |
| 1827 | sft_2dca450400ac94d9c0b6fd41 | REVIEW | — | — |
| 1828 | sft_dc8059961c3571065bd55a0b | REVIEW | ESIM | — |
| 1829 | sft_bd0421036b00b4ccfc065d12 | REVIEW | — | — |
| 1830 | sft_bee66c02d87d23682252bf13 | REVIEW | — | — |
| 1831 | sft_9677a849780a77ba6214940e | REVIEW | — | — |
| 1832 | sft_a0e69ae22c64a40d159e792e | REVIEW | — | — |
| 1833 | sft_ef707a603fd4f9bbc427da57 | REVIEW | BS,BU | LD_007,LD_030 |
| 1834 | sft_868215361cb90c3ee6350fc2 | REVIEW | — | — |
| 1835 | sft_c62ca8bc13bedbd98debc2a4 | REVIEW | SEMI | — |
| 1836 | sft_2100d196dc1cc6c74007d29e | REVIEW | — | — |
| 1837 | sft_4e90aa7d643de4a67ea5b0f1 | REVIEW | BQ,BS,BU | LD_001 |
| 1838 | sft_15756e58a3848fe99d3fba59 | REVIEW | — | — |
| 1839 | sft_e69c994b6b5005ac89ebf2ca | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 1840 | sft_e0240dd7e7e4ec742b189c2f | REVIEW | — | — |
| 1841 | sft_ed9537ae09872d49435ac07b | REVIEW | SEMI | — |
| 1842 | sft_965dcf36e501c3211f8b470b | REVIEW | BQ,BS,BU | LD_002 |
| 1843 | sft_f131c26d5118a75ea76e82c5 | REVIEW | BQ,BS,BU | LD_010 |
| 1844 | sft_c5df5ddfb4961c61cf59e3b9 | REVIEW | — | — |
| 1845 | sft_c9acb8c2cc103080da1616b6 | REVIEW | — | — |
| 1846 | sft_6ba86ed1471e09eba8d27233 | REVIEW | — | — |
| 1847 | sft_713ac552bc911b5e8ed9ae85 | REVIEW | — | — |
| 1848 | sft_7bcaf22a19bbb2987f5ad871 | REVIEW | SEMI | — |
| 1849 | sft_e2660457929a12d06e7e3bfa | REVIEW | — | — |
| 1850 | sft_78ffc54089898328e3645bfa | REVIEW | — | — |
| 1851 | sft_ab678b41500d7d315e1b9de3 | REVIEW | SEMI | — |
| 1852 | sft_9c78e3fa2bfd4f2f5e7a9172 | REVIEW | QSIM,SEMI | — |
| 1853 | sft_11609b47a84b1f1b9934fcea | REVIEW | SEMI | — |
| 1854 | sft_0a6a332260de2be07035486a | REVIEW | BS,SEMI | LD_003 |
| 1855 | sft_7ef710542aaedb755b65e6f1 | REVIEW | SEMI | — |
| 1856 | sft_44d0c7aed037e8e2ce578eb5 | REVIEW | — | — |
| 1857 | sft_5f5de678a59ab055d4d6b7f4 | REVIEW | QSIM | — |
| 1858 | sft_bf73f760711c661c4cfd98e0 | REVIEW | SEMI | — |
| 1859 | sft_9ce47af83d99766232ba833c | REVIEW | SEMI | — |
| 1860 | sft_801a8e0d42f615855a189068 | REVIEW | SEMI | — |
| 1861 | sft_3e3743a849e752670967e27a | REVIEW | — | — |
| 1862 | sft_9a26e01d5dc1cf889dca3559 | REVIEW | SEMI | — |
| 1863 | sft_1d676ff9833e2ecac42dc813 | REVIEW | — | — |
| 1864 | sft_81327ba2d3d925b2c225fd1b | REVIEW | SEMI | — |
| 1865 | sft_e87c031014d5d06ca5e3c416 | REVIEW | QSIM | — |
| 1866 | sft_4e6b5a92dc9c02778fd06a74 | REVIEW | — | — |
| 1867 | sft_ff3563840d6f27316fa35267 | REVIEW | — | — |
| 1868 | sft_f8c2eb97e522643e88ee0887 | REVIEW | — | — |
| 1869 | sft_88e46b94e77786b9877c8153 | REVIEW | — | — |
| 1870 | sft_6eaae5040efeff5460bd1754 | REVIEW | — | — |
| 1871 | sft_6a453da3528f52051ce5e451 | REVIEW | — | — |
| 1872 | sft_0e2c91221098b31de4e4ffc4 | REVIEW | — | — |
| 1873 | sft_149e1622a89131e2c0f3216f | REVIEW | — | — |
| 1874 | sft_286230d4a42a271b170da5dd | REVIEW | — | — |
| 1875 | sft_040ad1edad2c67d00bdc2053 | REVIEW | — | — |
| 1876 | sft_1b13551d575435cac7d9376c | REVIEW | SEMI | — |
| 1877 | sft_94cbd012768669a3825e8cb9 | REVIEW | — | — |
| 1878 | sft_79d18ac9e904eb428771e48f | REVIEW | QSIM | — |
| 1879 | sft_d714f700844b6095c9c18198 | REVIEW | — | — |
| 1880 | sft_1eec0e07ceec6f3c06a3e884 | REVIEW | — | — |
| 1881 | sft_4a6de9afa486e87701123272 | REVIEW | — | — |
| 1882 | sft_0f455b36231b89efb6058e10 | REVIEW | — | — |
| 1883 | sft_17a2d7e09484ff726c29cee2 | REVIEW | — | — |
| 1884 | sft_e9f450bc13dac7d358016221 | REVIEW | — | — |
| 1885 | sft_c741d7f5e115d37e0601fa28 | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 1886 | sft_11096d1cf81c16f98824bed6 | REVIEW | — | — |
| 1887 | sft_ad00e47f37dc20ef8919e732 | REVIEW | — | — |
| 1888 | sft_3f42153bb8d8439645ca2f62 | REVIEW | — | — |
| 1889 | sft_50447294d1e2738b757ea6b0 | REVIEW | — | — |
| 1890 | sft_c326dd99b7e88746c84bc115 | REVIEW | — | — |
| 1891 | sft_a6c3a0043ed21c164b4dd903 | REVIEW | SEMI | — |
| 1892 | sft_02084b6f1ee5f53590261fac | REVIEW | — | — |
| 1893 | sft_0fc22f03230dcd2faab70346 | REVIEW | — | — |
| 1894 | sft_6dcb92c43da3e252a9b0c0ce | REVIEW | — | — |
| 1895 | sft_fc6a92c04eab3e1eec159871 | REVIEW | — | — |
| 1896 | sft_d9ff4aaac7ffda895639727c | REVIEW | — | — |
| 1897 | sft_b37420cc9f958182afdefb16 | REVIEW | — | — |
| 1898 | sft_36afb9bf629872903fec768c | REVIEW | — | — |
| 1899 | sft_a7756af973e16deefe69d282 | REVIEW | — | — |
| 1900 | sft_3652aa1c5edef9b095fcc5a0 | REVIEW | QSIM,SEMI | — |
| 1901 | sft_45e118ae6e3aa60e70a70081 | REVIEW | — | — |
| 1902 | sft_426c441a1131e2e7a39c748e | REVIEW | SRC_INPUT | — |
| 1903 | sft_b11370ed98f5cf36ab5c96a7 | REVIEW | — | — |
| 1904 | sft_621a213be8198f0f86c71716 | REVIEW | — | — |
| 1905 | sft_90aff7fe12518bc09be8d87f | REVIEW | — | — |
| 1906 | sft_53b88769a88cf57fa04b95e2 | REVIEW | BS,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 1907 | sft_d05036d502dbc347cae649d5 | REVIEW | — | — |
| 1908 | sft_6923592e6809849cae24686e | REVIEW | — | — |
| 1909 | sft_fa1057e18a5b96488e3bc81a | REVIEW | QSIM | — |
| 1910 | sft_b09d31d8a2a0541ecb36f8cf | REVIEW | SRC_INPUT | — |
| 1911 | sft_f1002151d3ff5cd9f6cc151d | REVIEW | — | — |
| 1912 | sft_004932f8c6555406fa285932 | REVIEW | — | — |
| 1913 | sft_39903a2465182713e36d3eba | REVIEW | — | — |
| 1914 | sft_5f6f5c9a7ef10a95d524f2db | REVIEW | — | — |
| 1915 | sft_080155832f144a3774f54e39 | REVIEW | SEMI | — |
| 1916 | sft_810e9ad821e4d12bc257a95f | REVIEW | — | — |
| 1917 | sft_29ec154bb92442c7a66e46a6 | REVIEW | — | — |
| 1918 | sft_0ec258c7b814a119b14f21d2 | REVIEW | ESIM,QEX | — |
| 1919 | sft_15252a58df871504973b341a | REVIEW | — | — |
| 1920 | sft_1ac496a1025ed99b8a9ff318 | REVIEW | — | — |
| 1921 | sft_fd15d603d50bbe84464f8dec | REVIEW | — | — |
| 1922 | sft_d91d6041ebca42526d416a49 | REVIEW | — | — |
| 1923 | sft_0f3b2039676fd5b035ba7d54 | REVIEW | SRC_INPUT | — |
| 1924 | sft_ef4680348b8e5e8715ffda28 | REVIEW | — | — |
| 1925 | sft_c0275e1ccc01909f373c7a04 | REVIEW | SEMI | — |
| 1926 | sft_f5b424e1db04fba1995a7f9a | REVIEW | QSIM,SEMI | — |
| 1927 | sft_e12809067f7de85e3d7cb52f | REVIEW | — | — |
| 1928 | sft_bf9df2ba3e02cc32d8acb049 | REVIEW | — | — |
| 1929 | sft_56ef16bc007715c5d33e19d5 | REVIEW | — | — |
| 1930 | sft_a77c547856527e5815a50fbb | REVIEW | SEMI | — |
| 1931 | sft_fc3cdce16cfd08e1316ab526 | REVIEW | SEMI | — |
| 1932 | sft_3ce842a1ac7e3be90ba0caef | REVIEW | BS,SEMI | LD_027,LD_049 |
| 1933 | sft_a7a307aa6551d242757a8f80 | REVIEW | — | — |
| 1934 | sft_140b88db701b30b3c60b1b06 | REVIEW | — | — |
| 1935 | sft_29d00a88d87d9b1e1804219f | REVIEW | BS | LD_011,LD_021,LD_022,LD_039,LD_047 |
| 1936 | sft_1d8da1aa97d2f986a75fabd3 | REVIEW | — | — |
| 1937 | sft_8da80f2669720a85f5aa26ca | REVIEW | SEMI | — |
| 1938 | sft_bdc7391c4d5d8a2a3e92e993 | REVIEW | QSIM,SEMI | — |
| 1939 | sft_416ae60fbc91f82929c67a5e | REVIEW | — | — |
| 1940 | sft_d7c451101d0911d31266254d | REVIEW | — | — |
| 1941 | sft_ef37b29c1ba1af19e0ecb89b | REVIEW | SEMI | — |
| 1942 | sft_642044ce4b10af349967b478 | REVIEW | — | — |
| 1943 | sft_561ee6d60c0a439966928134 | REVIEW | — | — |
| 1944 | sft_ed315a76ffca432bc7fb240d | REVIEW | — | — |
| 1945 | sft_3af3f17488f52c8392ae32bc | REVIEW | BS,QSIM,SEMI | GD_002,GD_016,GD_022,GD_023 |
| 1946 | sft_3941aef5fd84c6b1a509bd81 | REVIEW | — | — |
| 1947 | sft_e300f987331ba3a4936c6bfa | REVIEW | SEMI | — |
| 1948 | sft_00344b92d84a83bbd382cd2f | REVIEW | SRC_INPUT | — |
| 1949 | sft_396e082101a7f7ff35134dc1 | REVIEW | — | — |
| 1950 | sft_10563df0c4ef911889e3e510 | REVIEW | — | — |
| 1951 | sft_11695121d4b7a2f40b205e80 | REVIEW | — | — |
| 1952 | sft_d87ca2e77d0fdd002bbf9de8 | REVIEW | — | — |
| 1953 | sft_dba6803484376fb06952bbab | REVIEW | — | — |
| 1954 | sft_f1c23242ef5f7ca65a8ff76d | REVIEW | ESIM,QEX | — |
| 1955 | sft_7e9d2632652c4e3d5855ba89 | REVIEW | — | — |
| 1956 | sft_baa61fb1a5339460634851fa | REVIEW | ESIM | — |
| 1957 | sft_596334d386bd0bb2965b042a | REVIEW | — | — |
| 1958 | sft_6a8887aa0deef8d5bf999524 | REVIEW | — | — |
| 1959 | sft_44eee440c3c51f4c80867324 | REVIEW | — | — |
| 1960 | sft_b650fd186f8cc94a5f7cf77b | REVIEW | — | — |
| 1961 | sft_f715683451838a444a83db94 | REVIEW | QSIM | — |
| 1962 | sft_33f02b140084e7dc0e23ae0b | REVIEW | — | — |
| 1963 | sft_e173415969fe5dfb95dd984f | REVIEW | SEMI | — |
| 1964 | sft_66402bdb44e4ece46473cb4b | REVIEW | QSIM | — |
| 1965 | sft_784af698d4dc8651e4bb2728 | REVIEW | — | — |
| 1966 | sft_51c9ef7722a202b49de56c0f | REVIEW | — | — |
| 1967 | sft_5ef87eefdc96e909e8b73a5e | REVIEW | SEMI | — |
| 1968 | sft_6daa2073e001712487f097d1 | REVIEW | — | — |
| 1969 | sft_47f15cc48316b11d8ab0c00f | REVIEW | SEMI | — |
| 1970 | sft_5f9746ffca383d7fc13cd854 | REVIEW | — | — |
| 1971 | sft_4e3b4e24f279a375eb5af667 | REVIEW | — | — |
| 1972 | sft_cf2df5ec89f66dfa5e751bf1 | REVIEW | SRC_INPUT | — |
| 1973 | sft_5bb90dbd66f03743ac8e6f89 | REVIEW | BQ,BS,BU,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 1974 | sft_176d6f82f972c5c489e173f5 | REVIEW | BS | LD_003 |
| 1975 | sft_947e2c30df62f279e45e648c | REVIEW | ESIM,QEX | — |
| 1976 | sft_53b3f4fab51394495afc7688 | REVIEW | — | — |
| 1977 | sft_b5f81ccda4dacd0db8508e2b | REVIEW | — | — |
| 1978 | sft_aa782cc18984f1374a5052a4 | REVIEW | CK,QSIM,SEMI | — |
| 1979 | sft_c388b53a04dc6df7ac646ce9 | REVIEW | — | — |
| 1980 | sft_0e3a9cc698332458a8d6987b | REVIEW | — | — |
| 1981 | sft_fe1424de32f85cddf5eeae50 | REVIEW | — | — |
| 1982 | sft_fe51030ffe73425b7fa9d9ba | REVIEW | SEMI | — |
| 1983 | sft_c8c885d68ae9747192526c2a | REVIEW | QSIM | — |
| 1984 | sft_d97dec233e686ad97efc0834 | REVIEW | SEMI | — |
| 1985 | sft_be3b5575b9bc13a319b47df2 | REVIEW | — | — |
| 1986 | sft_40cae5b86dbb2390a0bf6edf | REVIEW | SEMI | — |
| 1987 | sft_dbfdd1a98881cc73c576c0ef | REVIEW | SEMI | — |
| 1988 | sft_6feebfa917e82c74ead238b3 | REVIEW | — | — |
| 1989 | sft_f25b515ae7ce1b408f58adb0 | REVIEW | — | — |
| 1990 | sft_9f0380a429e7604f0b71fdb4 | REVIEW | — | — |
| 1991 | sft_978df23e8c56fa3e2d33670b | REVIEW | — | — |
| 1992 | sft_92a1ee4aaa824ee50a7c976b | REVIEW | — | — |
| 1993 | sft_69f24b460a9aa49308fee203 | REVIEW | SEMI | — |
| 1994 | sft_aa475a1a1fe997a1daff7b0e | REVIEW | QSIM,SEMI | — |
| 1995 | sft_05642f69d27aae8f6bd10325 | REVIEW | SRC_INPUT | — |
| 1996 | sft_548fda472c9b6772cddc40ca | REVIEW | QSIM | — |
| 1997 | sft_616a22bf4453b87fa0081614 | REVIEW | SEMI | — |
| 1998 | sft_3572f0d7b297247981135c7d | REVIEW | — | — |
| 1999 | sft_42ce7ae9bf52d9751b7c43e2 | REVIEW | SEMI | — |
| 2000 | sft_b6e824cb52aaa42baa0ce50f | REVIEW | — | — |
| 2001 | sft_69331f771f5c0ca2e70d2e2e | REVIEW | QSIM,SEMI | — |
| 2002 | sft_3a5fd1f1625da8d7838efa41 | REVIEW | — | — |
| 2003 | sft_53ab37eaccf437abcdbeea22 | REVIEW | — | — |
| 2004 | sft_44636173956e6f21ca9bd68f | REVIEW | QSIM | — |
| 2005 | sft_b16909391075dc9dc031ee14 | REVIEW | — | — |
| 2006 | sft_2ac9ed7d0bc16bab62c2dda3 | REVIEW | — | — |
| 2007 | sft_93c29272289ca306db7f1435 | REVIEW | — | — |
| 2008 | sft_75531bb33e4c423b415f1661 | REVIEW | SEMI | — |
| 2009 | sft_c99887d201b19cf046a234f9 | REVIEW | BS | LD_007,LD_030 |
| 2010 | sft_5c8bdd4b38d9f39f294ca28b | REVIEW | — | — |
| 2011 | sft_044c70215ab32dcb7df0c9d6 | REVIEW | — | — |
| 2012 | sft_638310b2f407bb68d45959f2 | REVIEW | SEMI | — |
| 2013 | sft_0c351bdfc4bd0ce59994612d | REVIEW | SEMI | — |
| 2014 | sft_d8ee3b91e89a0dd2fe5b2686 | REVIEW | — | — |
| 2015 | sft_2930f491b2fa06b915c91c5f | REVIEW | BQ,BS,BU | TT_006,TT_015,TT_027,TT_030 |
| 2016 | sft_c49b92f461cc5d508f739c2f | REVIEW | — | — |
| 2017 | sft_3e3e687b67f3d6449cffea7c | REVIEW | — | — |
| 2018 | sft_a7dfda8b070fc548b23e754a | REVIEW | — | — |
| 2019 | sft_1f999ad90208626b90837f16 | REVIEW | — | — |
| 2020 | sft_eed4bcf03294df5caf34a4e5 | REVIEW | — | — |
| 2021 | sft_2b52bd0a1b7c3ecc170b521e | REVIEW | SEMI | — |
| 2022 | sft_02249cf891975d2c4dc4b415 | REVIEW | — | — |
| 2023 | sft_27c480c0389beed209be6670 | REVIEW | QSIM | — |
| 2024 | sft_ef1857153bea34b3ce18a0ee | REVIEW | — | — |
| 2025 | sft_b72faa1ebbce4d9988faab86 | REVIEW | BQ,BS,BU,QSIM | GD_018,GD_027,GD_036 |
| 2026 | sft_54af361cc41ff5c034029830 | REVIEW | — | — |
| 2027 | sft_38b0597048dfa0ddb92db76e | REVIEW | — | — |
| 2028 | sft_0b081685dbb075df4e7f9d8c | REVIEW | SEMI | — |
| 2029 | sft_900098d5830c272479c10271 | REVIEW | — | — |
| 2030 | sft_210e3c9101ea831d63db0c19 | REVIEW | — | — |
| 2031 | sft_59afb6862cea20a64fb14f13 | REVIEW | — | — |
| 2032 | sft_01f8df91b5b0d445da03bc1c | REVIEW | — | — |
| 2033 | sft_073dad87379108905306b041 | REVIEW | — | — |
| 2034 | sft_4f2036560c11c6f6e1a294e4 | REVIEW | — | — |
| 2035 | sft_23cf0a84a61d2028604f5ef7 | REVIEW | — | — |
| 2036 | sft_37c6315d5d37a3145684d4d3 | REVIEW | — | — |
| 2037 | sft_0a3d636b7797ca5bc45181db | REVIEW | — | — |
| 2038 | sft_b305bc30c67020a01ecd0ef3 | REVIEW | — | — |
| 2039 | sft_24de1196e8ef20c6f900a6e0 | REVIEW | — | — |
| 2040 | sft_2ed9c9d6689bef384f0fb89d | REVIEW | — | — |
| 2041 | sft_825e3ce4e92f4170e9fad412 | REVIEW | — | — |
| 2042 | sft_a33e47d84d6c4ca44a5bc927 | REVIEW | SEMI | — |
| 2043 | sft_38ce43a4d9d22bba167a53bd | REVIEW | BQ,BS,BU,SEMI | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 2044 | sft_3823375b8c0575b4fc655505 | REVIEW | — | — |
| 2045 | sft_497d647b2605870b50686862 | REVIEW | — | — |
| 2046 | sft_b2b2f03a0becc25bf2395c25 | REVIEW | — | — |
| 2047 | sft_6c6cd0eb04e45d2dc67b47b4 | REVIEW | — | — |
| 2048 | sft_a384cec35ffef94ae3ba370b | REVIEW | ESIM,QEX | — |
| 2049 | sft_1ce353c87fc59beb55bb1b4f | REVIEW | QSIM | — |
| 2050 | sft_fae522f829e4471ded00f82c | REVIEW | SEMI | — |
| 2051 | sft_ef4409fd42e6f7c7412e5aab | REVIEW | SEMI | — |
| 2052 | sft_49dd29d869b14fbb03358437 | REVIEW | — | — |
| 2053 | sft_d08945c23dbba86164a7d31d | REVIEW | — | — |
| 2054 | sft_fe3c8c2faf63bec6eacbab80 | REVIEW | QSIM,SEMI | — |
| 2055 | sft_c90747dc3a76e37dc5e70f11 | REVIEW | — | — |
| 2056 | sft_ff2b51580cef161d78ce2cd7 | REVIEW | — | — |
| 2057 | sft_342fb605cb6c14e0f91dbe03 | REVIEW | BS,SEMI | LD_003 |
| 2058 | sft_dfd8fa4d51f29c63a43b8f99 | REVIEW | PARENT | — |
| 2059 | sft_2c4c6d037358af9070ea2fe2 | REVIEW | SEMI | — |
| 2060 | sft_74c16c6838f1b8d0c6ca51bd | REVIEW | ESIM | — |
| 2061 | sft_d317c59ed391a1dcd1f89736 | REVIEW | — | — |
| 2062 | sft_abeea95584546fbf99122cce | REVIEW | SEMI | — |
| 2063 | sft_940a53bae9b0845af23d4795 | REVIEW | SEMI | — |
| 2064 | sft_c465e4c0e58afa4986eff970 | REVIEW | — | — |
| 2065 | sft_4e7e8880c1158e41d7c414cb | REVIEW | — | — |
| 2066 | sft_fbf2107b81397647b18f468c | REVIEW | — | — |
| 2067 | sft_375e0f731536215960ad7992 | REVIEW | BS | TT_005,TT_006,TT_023,TT_027,TT_031 |
| 2068 | sft_1bb2aae8c12acca21fa43b09 | REVIEW | — | — |
| 2069 | sft_701c661c0979a2389d24988b | REVIEW | BS,QSIM | GD_018,GD_027,GD_036 |
| 2070 | sft_37c50bc27a659747aa38a539 | REVIEW | — | — |
| 2071 | sft_43225508911e6f542a88a6e7 | REVIEW | — | — |
| 2072 | sft_f22b49895b576bee91de82a3 | REVIEW | — | — |
| 2073 | sft_c99c460138cf50eb50955988 | REVIEW | ASIM,ESIM,QEX | — |
| 2074 | sft_34f923d1269cd94bfa41dda8 | REVIEW | SEMI | — |
| 2075 | sft_a55cff714fed94988b1825bb | REVIEW | ASIM,ESIM,SEMI | — |
| 2076 | sft_df4b7c853456e46065f09166 | REVIEW | — | — |
| 2077 | sft_1293a7f475f7a846766f3bd7 | REVIEW | — | — |
| 2078 | sft_fac3407c14d4184b2c566ebd | REVIEW | — | — |
| 2079 | sft_495916ec007becca95042f68 | REVIEW | — | — |
| 2080 | sft_607eb4cd76e1bb5e7ea5dee1 | REVIEW | — | — |
| 2081 | sft_78c131d7ade9e79f9bf642b0 | REVIEW | QSIM | — |
| 2082 | sft_c82bfe5ee6910b16c98ef6bc | REVIEW | — | — |
| 2083 | sft_042aeac1d5723a389b5a83fd | REVIEW | — | — |
| 2084 | sft_a2972170600c23f552553e43 | REVIEW | SEMI | — |
| 2085 | sft_3d773ace05abe701c2d8f51c | REVIEW | — | — |
| 2086 | sft_aa3e311dedbcea141ef74946 | REVIEW | — | — |
| 2087 | sft_d89f78389e02aab8c894bf3f | REVIEW | — | — |
| 2088 | sft_212d1a70e7296e79dfb9add4 | REVIEW | SEMI | — |
| 2089 | sft_55ed69cc158e4be58fee2180 | REVIEW | — | — |
| 2090 | sft_378e89d65631cf2082959e5e | REVIEW | SEMI | — |
| 2091 | sft_b08f3920df1ee122b85dec26 | REVIEW | — | — |
| 2092 | sft_0e93df8006f83b82ede4278c | REVIEW | SEMI | — |
| 2093 | sft_5ce45acd050d22f8c0fbfa3d | REVIEW | — | — |
| 2094 | sft_8633c72bef74fbc2c4320f17 | REVIEW | PARENT,SEMI | — |
| 2095 | sft_2d0323fa8c5f62ed8bc5e78f | REVIEW | — | — |
| 2096 | sft_9facc9cbb1309963fed0b19b | REVIEW | — | — |
| 2097 | sft_b84612183296621c643175d7 | REVIEW | — | — |
| 2098 | sft_ad856ab6369aa31c296ae791 | REVIEW | BQ,BS,BU | TT_003,TT_006,TT_020,TT_021,TT_026,TT_034,TT_040,TT_047 |
| 2099 | sft_3989d7b2a252fbc99bc2d4d3 | REVIEW | — | — |
| 2100 | sft_1afd1dc4a6afda194e309983 | REVIEW | — | — |
| 2101 | sft_033241b2b3bebc6e275719e0 | REVIEW | — | — |
| 2102 | sft_5884d30daec073af6e33657e | REVIEW | — | — |
| 2103 | sft_04cf61b9669633392c72936e | REVIEW | BS,QSIM,SEMI | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 2104 | sft_1f77632bb2a3c7e6b9124862 | REVIEW | SEMI | — |
| 2105 | sft_d5d2ffa1ae77d3fbdc7ba6b6 | REVIEW | SEMI | — |
| 2106 | sft_8866d0575085c8c3af2e87a7 | REVIEW | BS | LD_021,LD_023,LD_037 |
| 2107 | sft_85a4306d9f59e66d976df0b9 | REVIEW | BS | LD_019,LD_038,LD_046 |
| 2108 | sft_f8e65367d44f6ae99d00babb | REVIEW | QSIM,SEMI | — |
| 2109 | sft_5ac76795d47b5a3a6644c98b | REVIEW | — | — |
| 2110 | sft_381d589353506cd6aa790f38 | REVIEW | SEMI | — |
| 2111 | sft_f72c78b1c84a6d4746cec6e8 | REVIEW | — | — |
| 2112 | sft_f259c777a10615c078564477 | REVIEW | BS,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 2113 | sft_6e35895839fd08bdc81618fd | REVIEW | ESIM,SEMI | — |
| 2114 | sft_cc6576af95e640803feea6b5 | REVIEW | — | — |
| 2115 | sft_98e43946b5d15c4ffd3ef57c | REVIEW | — | — |
| 2116 | sft_9e7edce68f2221398f00d571 | REVIEW | BS,QSIM | GD_011,GD_024 |
| 2117 | sft_43a6f11124c6674e309372b4 | REVIEW | — | — |
| 2118 | sft_4740db9af56b2d67587381c5 | REVIEW | SEMI | — |
| 2119 | sft_f57ea76b788a038d8d6818f5 | REVIEW | — | — |
| 2120 | sft_e9af9e5e6d76a91282e94f7e | REVIEW | — | — |
| 2121 | sft_964a3af0fc475d7cb2032702 | REVIEW | SEMI | — |
| 2122 | sft_9ec9020216c44439484ae255 | REVIEW | — | — |
| 2123 | sft_e0e85855cb2201425a3a0e7e | REVIEW | — | — |
| 2124 | sft_45ea3ce865cbe1bd7790c93a | REVIEW | SEMI | — |
| 2125 | sft_ba6a9004f149d32f84431803 | REVIEW | — | — |
| 2126 | sft_f50368302c9e18e498f292c7 | REVIEW | SEMI | — |
| 2127 | sft_4ca31ee9a3a1b8dbe5428a11 | REVIEW | — | — |
| 2128 | sft_a7217c7ad1c8c576231164dd | REVIEW | — | — |
| 2129 | sft_38486aba131a77b3466a3760 | REVIEW | QSIM | — |
| 2130 | sft_36e71fab0982dbd6cf4f5c07 | REVIEW | — | — |
| 2131 | sft_28f51de24bd36c5a950adbbc | REVIEW | — | — |
| 2132 | sft_281144ee8e883a044c1ca6b4 | REVIEW | — | — |
| 2133 | sft_90e0244bd6e5cc277214717d | REVIEW | — | — |
| 2134 | sft_dae9b7a82f14489c3967d09a | REVIEW | — | — |
| 2135 | sft_43f4db09c8840c0f58953971 | REVIEW | SEMI | — |
| 2136 | sft_067409731c1edc4628029c83 | REVIEW | — | — |
| 2137 | sft_1819b1f63e2644e28a9b3e45 | REVIEW | SEMI | — |
| 2138 | sft_77211d4e21e3e3263f9005a2 | REVIEW | SEMI | — |
| 2139 | sft_32a9870ea18b84ffcefc88c4 | REVIEW | — | — |
| 2140 | sft_1b743e9fbb48c04a4b649c13 | REVIEW | SEMI | — |
| 2141 | sft_d72a02a53f47b33d60dd573b | REVIEW | — | — |
| 2142 | sft_4c9d67d008b71807ad719c07 | REVIEW | — | — |
| 2143 | sft_295830ef0588dc2294d4c41e | REVIEW | SEMI | — |
| 2144 | sft_c37ffc0434bf6321d0e3892a | REVIEW | — | — |
| 2145 | sft_ac2868aa0a7ad593c960c3c1 | REVIEW | — | — |
| 2146 | sft_ec2dddf545007229ef74fcd0 | REVIEW | — | — |
| 2147 | sft_9544978ddfb08040ad38629e | REVIEW | PARENT,SEMI | — |
| 2148 | sft_f38c05f8b65012f4a2882c73 | REVIEW | — | — |
| 2149 | sft_3edc25d7fdb0e02af22b33bc | REVIEW | — | — |
| 2150 | sft_c856659658c39f2876e79551 | REVIEW | QSIM,SEMI | — |
| 2151 | sft_1440b28aa9de309acbce598d | REVIEW | RN | — |
| 2152 | sft_34a69568da1beb375e103db1 | REVIEW | — | — |
| 2153 | sft_52e8ba9cf21cacc7aa76dcd1 | REVIEW | — | — |
| 2154 | sft_adb8e9b01ae63e97b9f5b7db | REVIEW | — | — |
| 2155 | sft_d513abf6f3ff479daed5b2bb | REVIEW | — | — |
| 2156 | sft_d35f0f669fa434623cf70136 | REVIEW | SRC_INPUT | — |
| 2157 | sft_e39d53696840077efa1d412c | REVIEW | QSIM | — |
| 2158 | sft_8029d2ef61fa3b21782272a6 | REVIEW | ASIM | — |
| 2159 | sft_a1a319a2647bea049a387264 | REVIEW | — | — |
| 2160 | sft_cbf86f767b54fd77957ca738 | REVIEW | BS | GD_020,GD_022,GD_048 |
| 2161 | sft_519b225f0e0a3f722db9aaf8 | REVIEW | SEMI | — |
| 2162 | sft_a99c62b9c86c87316d67e5f4 | REVIEW | — | — |
| 2163 | sft_4b4c3bdd2d014f726c8ea090 | REVIEW | — | — |
| 2164 | sft_649d079c461846789540fa7d | REVIEW | — | — |
| 2165 | sft_46f68556f6e9fef693a9acd5 | REVIEW | — | — |
| 2166 | sft_6314c8f1dc7f70548402881a | REVIEW | — | — |
| 2167 | sft_82abd30c5607f47c6538431e | REVIEW | — | — |
| 2168 | sft_d21318d34e3e8080d9f3ba57 | REVIEW | — | — |
| 2169 | sft_80e1277367afe730a677c58a | REVIEW | — | — |
| 2170 | sft_536fde7fad35767742ade081 | REVIEW | — | — |
| 2171 | sft_7d9b3a9a06c8b8eb429582c4 | REVIEW | SEMI | — |
| 2172 | sft_ffb5e2e03a048e9304b755f7 | REVIEW | — | — |
| 2173 | sft_5ca63116af6d9c61f566f8e7 | REVIEW | — | — |
| 2174 | sft_7a963c59e49f9c11ae3180b9 | REVIEW | — | — |
| 2175 | sft_f5fe1b5c2189cce85045035d | REVIEW | — | — |
| 2176 | sft_dfc5c2b03259af53c3cc8968 | REVIEW | — | — |
| 2177 | sft_26eb6efb06b0928ec1deaf0a | REVIEW | — | — |
| 2178 | sft_7743812960f52821981ae2d5 | REVIEW | — | — |
| 2179 | sft_e62ca17ae0b36962456457d1 | REJECT | END,R_SENTENCE,SRC_INPUT | — |
| 2180 | sft_eb39d5f16f557ade863669e8 | REVIEW | — | — |
| 2181 | sft_076014acd07b747c42921e17 | REVIEW | — | — |
| 2182 | sft_66b01edb1f589108b7664fa1 | REVIEW | BS,SEMI | TT_038 |
| 2183 | sft_97764c07f69a08c2c962acc9 | REVIEW | — | — |
| 2184 | sft_72f1ce3a87c366ac8bf98862 | REVIEW | — | — |
| 2185 | sft_6f750e6ac10e5c5f3788e403 | REVIEW | — | — |
| 2186 | sft_862e2464aecb77c65404fe66 | REVIEW | ESIM,QEX,SEMI | — |
| 2187 | sft_34ea7fc5bcf7f8478c358196 | REVIEW | — | — |
| 2188 | sft_65e288020e294f07b5a218d4 | REVIEW | — | — |
| 2189 | sft_fd70794c980a31f721815fa7 | REVIEW | SEMI | — |
| 2190 | sft_0c1a2f3a8d0996a8f21dab8f | REVIEW | — | — |
| 2191 | sft_89f3ccd7cf26f4f47c651c31 | REVIEW | — | — |
| 2192 | sft_f5cd82c82ae4fb127f0aa0b2 | REVIEW | — | — |
| 2193 | sft_26b5e8388ebf1e86931f8ecf | REVIEW | — | — |
| 2194 | sft_6b2d2b77be3aa222874edca1 | REVIEW | SEMI | — |
| 2195 | sft_c51d8789fca921bc9ee46d64 | REVIEW | — | — |
| 2196 | sft_2ef2336992fb025766e53449 | REVIEW | SEMI | — |
| 2197 | sft_b364bb7218b0aa34f729d595 | REVIEW | — | — |
| 2198 | sft_cd21ed3d02940187aed73f97 | REVIEW | SEMI | — |
| 2199 | sft_f88534b33d5ea22b1cef238c | REVIEW | QSIM | — |
| 2200 | sft_3b716d1782dbf3e47e9db110 | REVIEW | — | — |
| 2201 | sft_4122e84793d437ce2c44aafb | REVIEW | — | — |
| 2202 | sft_5e768b85df59df5a5731bd70 | REVIEW | — | — |
| 2203 | sft_814090f4c1d89f84fc9e31da | REVIEW | — | — |
| 2204 | sft_41e631854eaa7683e78a1773 | REVIEW | QSIM,SEMI | — |
| 2205 | sft_ded79673c8d0bcb444bacd36 | REVIEW | — | — |
| 2206 | sft_84e4929fe4c902a9ce9977e9 | REVIEW | — | — |
| 2207 | sft_3f5fe4b1b567256587f9f534 | REVIEW | SEMI | — |
| 2208 | sft_98a40ffcdc1c21d2ba845c5c | REVIEW | — | — |
| 2209 | sft_d2e7fd4e3cc785331211d7c0 | REVIEW | — | — |
| 2210 | sft_1773745f4c4058aa4f9d72b4 | REVIEW | — | — |
| 2211 | sft_9427892975ff07666c2c8fa8 | REVIEW | QSIM | — |
| 2212 | sft_e565f4d3a157f00e8013a750 | REVIEW | — | — |
| 2213 | sft_405a3c41858c36a74aa7bee8 | REVIEW | — | — |
| 2214 | sft_44d3f4c9a9955d1afadadc52 | REVIEW | QSIM | — |
| 2215 | sft_10e9a8e3442983b9506a5a92 | REVIEW | — | — |
| 2216 | sft_7011caa0e3208bdfa9517063 | REVIEW | SEMI | — |
| 2217 | sft_c85aeca2378ad25749531cbb | REVIEW | SEMI | — |
| 2218 | sft_474c8c8b1b9c0f5f10e28fd5 | REVIEW | — | — |
| 2219 | sft_5df4e638433abbbb80bca156 | REVIEW | — | — |
| 2220 | sft_0d3c1ac16bebb7bb294d6b46 | REVIEW | QSIM,SEMI | — |
| 2221 | sft_d751571f379030bba1f59467 | REVIEW | — | — |
| 2222 | sft_093c2b67cea9395573112c32 | REVIEW | — | — |
| 2223 | sft_c4ecbde091ab4a9b822d10bd | REVIEW | — | — |
| 2224 | sft_37e524770449e7268183d661 | REVIEW | BS | LD_009 |
| 2225 | sft_3e0b41d66584777538380c01 | REVIEW | — | — |
| 2226 | sft_eb13fd1a5f6cfd66962fac94 | REVIEW | — | — |
| 2227 | sft_347384171a28b3a0da2d0f14 | REVIEW | — | — |
| 2228 | sft_45b4916da50f9c2965618882 | REVIEW | — | — |
| 2229 | sft_d8a1de27dc605007bd006ee8 | REVIEW | ESIM,QEX,SRC_INPUT | — |
| 2230 | sft_626abe672634a51b78b8b00b | REVIEW | — | — |
| 2231 | sft_388f53a0b0775b25fe9b5d98 | REVIEW | — | — |
| 2232 | sft_5db504e82b67b9ec54b1c6e5 | REVIEW | — | — |
| 2233 | sft_ba8a2f3bbc6decb829bd64e1 | REVIEW | — | — |
| 2234 | sft_e2935480a0d6fc3621014c99 | REVIEW | QSIM | — |
| 2235 | sft_1182433830aa928863e9cb3b | REVIEW | — | — |
| 2236 | sft_77650e99e0893c2bdad990da | REVIEW | — | — |
| 2237 | sft_81984aead3804009a13d38cf | REVIEW | — | — |
| 2238 | sft_2d84e82b6b2d110fdc190e3a | REVIEW | — | — |
| 2239 | sft_98fb1fa2702a95b6333580fe | REVIEW | — | — |
| 2240 | sft_4c9ff78f4fed3f0da5fc4649 | REVIEW | BQ,BS,BU | TT_005,TT_006,TT_013,TT_024 |
| 2241 | sft_fbf1d90f6b361da723b6d81d | REVIEW | — | — |
| 2242 | sft_2acc5f3d959a79068664860f | REVIEW | — | — |
| 2243 | sft_24370696d0370ee25499b599 | REVIEW | — | — |
| 2244 | sft_e257218ea22bccededeb6a60 | REVIEW | — | — |
| 2245 | sft_cef211b4f87269f924dfa41c | REVIEW | — | — |
| 2246 | sft_843819d2d0aa713a9d8388f1 | REVIEW | — | — |
| 2247 | sft_23fcd3177aba5dc2bcf55136 | REVIEW | ASIM,ESIM,QSIM,SEMI | — |
| 2248 | sft_ffbba0e80bb1db2540108599 | REVIEW | SEMI | — |
| 2249 | sft_c9629e635f66cf0cca37b57d | REVIEW | SEMI | — |
| 2250 | sft_1431a0b343e2853381d4878f | REVIEW | — | — |
| 2251 | sft_36bf42ffaf58d063a4ec5587 | REVIEW | — | — |
| 2252 | sft_bd6430e57d698ec5225408ff | REVIEW | — | — |
| 2253 | sft_c1c7cea442b65dd7e64fd8b1 | REVIEW | SEMI | — |
| 2254 | sft_8cb4e99cadc9b43599bc5fea | REVIEW | — | — |
| 2255 | sft_5c244d1f6a870da95282458b | REVIEW | SEMI | — |
| 2256 | sft_107dba31584d4ad558beae71 | REVIEW | CK,QSIM,SEMI | — |
| 2257 | sft_f522d70ee27c4ec2323ed0c5 | REVIEW | — | — |
| 2258 | sft_4d904c29eff4d990d38b4e28 | REVIEW | — | — |
| 2259 | sft_f71ba947648b51d9729f397f | REVIEW | — | — |
| 2260 | sft_6d45dcaf267fcc2bcaeb9b79 | REVIEW | SEMI | — |
| 2261 | sft_cf929f1c420414db8e765c80 | REVIEW | — | — |
| 2262 | sft_a06e2b5d79579543f5792a71 | REVIEW | — | — |
| 2263 | sft_d728c542dc2051833301b6c2 | REVIEW | — | — |
| 2264 | sft_9e7f5bed53bb022c376909df | REVIEW | BS | LD_004 |
| 2265 | sft_1d3e81207659cae8170b043a | REVIEW | SEMI | — |
| 2266 | sft_bb2ad0d54a933f7175f2938b | REVIEW | — | — |
| 2267 | sft_c2a295aeee1a96de0a31b4ea | REVIEW | — | — |
| 2268 | sft_fa6a970b2f2d9265abf78f23 | REVIEW | — | — |
| 2269 | sft_8207f5791e3a1b356ea20c13 | REVIEW | — | — |
| 2270 | sft_ca6f829722f9c8cecbc0a4f6 | REVIEW | — | — |
| 2271 | sft_9d1770519104bef4ca24a9ec | REVIEW | — | — |
| 2272 | sft_ae79bfec55cc05a0c3d0a892 | REVIEW | BS | GD_008,GD_033 |
| 2273 | sft_1e46d27d18c45bbdd076a80e | REVIEW | — | — |
| 2274 | sft_f34b6d306e44853bd281f121 | REVIEW | — | — |
| 2275 | sft_3ea14bc5943d1988f53bfdf5 | REVIEW | — | — |
| 2276 | sft_66c27663800464337c5042fa | REVIEW | — | — |
| 2277 | sft_1bd114ac4705c14eb0caa413 | REVIEW | — | — |
| 2278 | sft_6ac3ccf464b19df4ca920adf | REVIEW | — | — |
| 2279 | sft_e7e61dfb6427d9b8abeb3d1c | REVIEW | — | — |
| 2280 | sft_4f81af0027799a0c9b8c9b13 | REVIEW | — | — |
| 2281 | sft_9722352dadbcfe155e968547 | REVIEW | — | — |
| 2282 | sft_dbf2208814570494609c38a2 | REVIEW | BS | LD_039 |
| 2283 | sft_7581b317af926a0f3d9d3944 | REVIEW | — | — |
| 2284 | sft_c81b32ab2a58a65fd39716d1 | REVIEW | — | — |
| 2285 | sft_37a81f2430db56c8cdb40144 | REVIEW | — | — |
| 2286 | sft_10cd7c0b7f2cc5faf56257b4 | REVIEW | — | — |
| 2287 | sft_8aae09a25dd88cba5f15b005 | REVIEW | — | — |
| 2288 | sft_9f68719e307aaa999f4cd9dd | REVIEW | — | — |
| 2289 | sft_1558821226fe45d92789930a | REVIEW | QSIM | — |
| 2290 | sft_6c7266e5a4eff72258170357 | REVIEW | — | — |
| 2291 | sft_beed97a8874aa235d142be29 | REVIEW | — | — |
| 2292 | sft_283d4ef04f39b0c457f63360 | REVIEW | — | — |
| 2293 | sft_f33035c3b1b783ecab430ef4 | REVIEW | — | — |
| 2294 | sft_e6d67090adba7f494ec73f77 | REVIEW | SEMI | — |
| 2295 | sft_aa4bba0407f05220224718b7 | REVIEW | ASIM,ESIM,QSIM,SEMI | — |
| 2296 | sft_2ccdcb5dbc237fdf2e991571 | REVIEW | — | — |
| 2297 | sft_252c382e743ce59aa35c02d3 | REVIEW | QSIM,SEMI | — |
| 2298 | sft_04b0762a0672ad96e949f862 | REVIEW | SEMI | — |
| 2299 | sft_78895ca47905e0b16c9dead6 | REVIEW | — | — |
| 2300 | sft_5fa984b524383eb3e6dfc705 | REVIEW | — | — |
| 2301 | sft_2edc5d4213abdee8f2776587 | REVIEW | — | — |
| 2302 | sft_df98c51078383137a317624b | REVIEW | SEMI | — |
| 2303 | sft_973839c3fc5dc63717401dde | REVIEW | SEMI | — |
| 2304 | sft_95cc19cd1e561e5728c69bdc | REVIEW | — | — |
| 2305 | sft_8430f19d7881c91eed6f2e98 | REVIEW | — | — |
| 2306 | sft_c60295a94867396621644807 | REVIEW | BQ,BS,BU,SEMI | TT_004,TT_006,TT_007,TT_008,TT_009,TT_010,TT_014,TT_022,TT_023,TT_025,TT_026,TT_027,TT_028,TT_029,TT_036,TT_046,TT_047,TT_050 |
| 2307 | sft_14e90b2759c67f6bbf2c1a7d | REVIEW | — | — |
| 2308 | sft_fc8694ff55bd503b7545d15b | REVIEW | ASIM,QSIM,SEMI | — |
| 2309 | sft_872e679fe6ccaf4509f70fe7 | REVIEW | — | — |
| 2310 | sft_128134285c7fc29605b35107 | REVIEW | BS | LD_035 |
| 2311 | sft_aee89fd367aede9c6743e4b0 | REVIEW | BS,QSIM | GD_011,GD_024 |
| 2312 | sft_6d35359f97070428c3dfc8d5 | REVIEW | — | — |
| 2313 | sft_6ea1361f78c2b0ca6184ed2f | REVIEW | — | — |
| 2314 | sft_b4c14bdf1fbf00c0600acb63 | REVIEW | — | — |
| 2315 | sft_204807f9534ecec618406af9 | REVIEW | — | — |
| 2316 | sft_3bf9ef42e1295a2eab762f98 | REVIEW | — | — |
| 2317 | sft_8de8ef402d5e92d29dcef47e | REVIEW | — | — |
| 2318 | sft_05206611b68a45d9d184800c | REVIEW | CK,SEMI | — |
| 2319 | sft_1e09cf9f80e7b7247e3e6027 | REVIEW | BS | TT_006,TT_015,TT_027,TT_030 |
| 2320 | sft_6c83bdb27356c2e241fa0aed | REVIEW | — | — |
| 2321 | sft_c7712de751a7dac93b15fa88 | REVIEW | — | — |
| 2322 | sft_2a3c97d644402ca3ca3bbb9f | REVIEW | — | — |
| 2323 | sft_aff8fabd8c69933ec2d46bf2 | REVIEW | — | — |
| 2324 | sft_2bba9a7af5b6f6db9375b248 | REVIEW | BS,QSIM | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 2325 | sft_328c69f53bb9a23496e82acc | REVIEW | BS | LD_015,LD_025,LD_036,LD_040 |
| 2326 | sft_78bade3cd2b88378ce85a508 | REVIEW | — | — |
| 2327 | sft_9877a1defedf5625b0866b4a | REVIEW | — | — |
| 2328 | sft_af92ce5ac3248555a981d68f | REVIEW | — | — |
| 2329 | sft_1a0d922f44b645df0284dcf2 | REVIEW | — | — |
| 2330 | sft_a2ab264d4eee9fc8fe790dcc | REVIEW | BQ,BS,BU | LD_019,LD_038,LD_046 |
| 2331 | sft_7274069954394b913a7f3af5 | REVIEW | — | — |
| 2332 | sft_7e0a12cec34b052de6707193 | REVIEW | — | — |
| 2333 | sft_5acd1ecf16e75f8558f801a2 | REVIEW | — | — |
| 2334 | sft_56a48788b0f3d8dda2502ab7 | REVIEW | — | — |
| 2335 | sft_b9bdebca86eb803bd7549909 | REVIEW | — | — |
| 2336 | sft_cd5b0f0f559dbf906d1755c7 | REVIEW | SEMI | — |
| 2337 | sft_4eb32acace78b3e698c2888f | REVIEW | — | — |
| 2338 | sft_38b238394a4e39f8f88cd48a | REVIEW | — | — |
| 2339 | sft_47d7b3c00c034919ac29e107 | REVIEW | SEMI | — |
| 2340 | sft_59b5d06a907930e3c7f95318 | REVIEW | — | — |
| 2341 | sft_df145a9e6201d3435f5475b8 | REVIEW | — | — |
| 2342 | sft_c7a5eebeed23cc8a6bb6894f | REVIEW | SEMI | — |
| 2343 | sft_500864eae09dd238ba5dc7d0 | REVIEW | — | — |
| 2344 | sft_2776d978f790e5a228b86850 | REVIEW | — | — |
| 2345 | sft_a899d87ab929c01252cb5eef | REVIEW | SEMI | — |
| 2346 | sft_186fce5855da8b4e804399e6 | REVIEW | ESIM,QEX | — |
| 2347 | sft_33f99c66fbebf5427b0e752a | REVIEW | — | — |
| 2348 | sft_89f908a8c5ee43c1451b43ec | REVIEW | — | — |
| 2349 | sft_e0d3a86c4a9fc7000f8d4d1d | REVIEW | — | — |
| 2350 | sft_9bd91797cd1896205f9f19e8 | REVIEW | — | — |
| 2351 | sft_0bfa18e0317271d43462355a | REVIEW | — | — |
| 2352 | sft_1750710830a359200f3fed53 | REVIEW | — | — |
| 2353 | sft_1490809f614a54afd545c3b4 | REVIEW | — | — |
| 2354 | sft_167896d96b97669e5ed9b3c4 | REVIEW | — | — |
| 2355 | sft_7051aa1e8c8d4a2cda103cff | REVIEW | — | — |
| 2356 | sft_bed3a20dcab38d273c3c6eaf | REVIEW | — | — |
| 2357 | sft_03b179e9e0fcdc6581de08b4 | REVIEW | — | — |
| 2358 | sft_9e9f205412c80d1c705091cd | REVIEW | SEMI | — |
| 2359 | sft_d1121d21b81779229b579275 | REVIEW | — | — |
| 2360 | sft_5033994abd07c1e28d75833e | REVIEW | — | — |
| 2361 | sft_f90584b9b722bcf1675bf4e0 | REVIEW | — | — |
| 2362 | sft_6a3279186649b713233aaea0 | REVIEW | BA,BS,SEMI | LD_014,LD_024,LD_040 |
| 2363 | sft_3f650e58a32cb8d11c115396 | REVIEW | SEMI | — |
| 2364 | sft_3871eafcab9ec0b1e416c1f2 | REVIEW | — | — |
| 2365 | sft_eb7df42464884975f6d8e851 | REVIEW | — | — |
| 2366 | sft_67faf720569d959b32a7b473 | REVIEW | — | — |
| 2367 | sft_00143a6c2f365100485f28e9 | REVIEW | — | — |
| 2368 | sft_6313b403d734489be08640d6 | REVIEW | — | — |
| 2369 | sft_48ba030e756de4e221ad78a7 | REVIEW | — | — |
| 2370 | sft_2a5e1f89fa69e6e6e1779f73 | REVIEW | — | — |
| 2371 | sft_e859a6dd5ad83dbfb78551ae | REVIEW | QSIM,SEMI | — |
| 2372 | sft_97b66ad0965d63922abfc09e | REVIEW | — | — |
| 2373 | sft_f6a24aaf4f4327799ec94130 | REVIEW | — | — |
| 2374 | sft_58c99d9a37e93b2cced93a7d | REVIEW | BS,BU | TT_007,TT_014,TT_029 |
| 2375 | sft_e5d4ff093421fab4bcc92531 | REVIEW | — | — |
| 2376 | sft_1f8666c98c3fef54262f67b2 | REVIEW | — | — |
| 2377 | sft_e96de60c1db6e9a672c997c9 | REVIEW | — | — |
| 2378 | sft_a19a0c2b38c72085ad30f1b4 | REVIEW | — | — |
| 2379 | sft_446a3d33d1204aeccbb6a868 | REVIEW | — | — |
| 2380 | sft_5c274dd13bbff4afc80b655e | REVIEW | — | — |
| 2381 | sft_515c7092dc7b19816fa83f0e | REVIEW | — | — |
| 2382 | sft_f5734f074efbc1c0a99397de | REVIEW | — | — |
| 2383 | sft_b5217d412e78cefad7a1679d | REVIEW | — | — |
| 2384 | sft_6182d67b43c04c845d844141 | REVIEW | BS,SEMI | LD_027,LD_049 |
| 2385 | sft_0b6b79a49e7ffebb5ef4dcb0 | REVIEW | — | — |
| 2386 | sft_69751e56467a7ba1f2460f7a | REVIEW | — | — |
| 2387 | sft_106b54f119b0f6fba52e74e6 | REVIEW | BQ,BS,BU,SEMI | LD_016,LD_017,LD_031,LD_032 |
| 2388 | sft_999236eadee582b0fc87400d | REVIEW | — | — |
| 2389 | sft_65cd9a012e0107d1483b7b8d | REVIEW | — | — |
| 2390 | sft_3e306eae7b69fb2c314b79ec | REVIEW | — | — |
| 2391 | sft_da71ab4a12b79b86a12dbd5f | REVIEW | — | — |
| 2392 | sft_1795fe5db158df9f05fa9394 | REVIEW | — | — |
| 2393 | sft_a99fda3aaf14c3d6a2a36ce8 | REVIEW | — | — |
| 2394 | sft_7e05b5987af811543e69120e | REVIEW | — | — |
| 2395 | sft_21684a5676910de103f06fca | REVIEW | — | — |
| 2396 | sft_cc5aae0fc1f163534a5a357e | REVIEW | QSIM | — |
| 2397 | sft_e863900075fb6b20ef508905 | REVIEW | — | — |
| 2398 | sft_2f2dc45bb4bc184339a84734 | REVIEW | SEMI | — |
| 2399 | sft_a482d1aec0d57073f1737496 | REVIEW | SEMI | — |
| 2400 | sft_e2fc85bbbab2e59f2ba723b7 | REVIEW | QSIM | — |
| 2401 | sft_7c134cf94db30d0d985c568d | REVIEW | — | — |
| 2402 | sft_cd6d9fc9257a91f0fb292d43 | REVIEW | — | — |
| 2403 | sft_3a2462d2ccf5c0b28362b9b6 | REVIEW | — | — |
| 2404 | sft_5ea205bb2fc974dfb1e79d2b | REVIEW | SEMI | — |
| 2405 | sft_ce8a63cf68df0acb517c832a | REVIEW | SEMI | — |
| 2406 | sft_006a1548305c6a66ad3ef3d5 | REVIEW | — | — |
| 2407 | sft_b6ec019225de82f963815fa7 | REVIEW | — | — |
| 2408 | sft_bcb2bb3057e474f3c9073865 | REVIEW | SEMI | — |
| 2409 | sft_42ebc70febe6ba0aa8fefbd3 | REVIEW | — | — |
| 2410 | sft_bccf5c4c4743ccde123a4e88 | REVIEW | — | — |
| 2411 | sft_14e7b74b772e77d6ab4e7020 | REVIEW | SEMI | — |
| 2412 | sft_a15be08941505e8f90e04920 | REVIEW | — | — |
| 2413 | sft_4e2dab8162e17153c5816862 | REVIEW | SEMI | — |
| 2414 | sft_902472c202dd78ebb6f36b59 | REVIEW | SEMI | — |
| 2415 | sft_838c64eee2c1a5cce0d055fe | REVIEW | — | — |
| 2416 | sft_fd0085e783aa12854a97345d | REVIEW | — | — |
| 2417 | sft_1559fbf58c27fb025e27b0ee | REVIEW | — | — |
| 2418 | sft_fae9ea34bccebc34e5bfad5a | REVIEW | QSIM,SEMI | — |
| 2419 | sft_56e095528016b0ab113db2b0 | REVIEW | — | — |
| 2420 | sft_ec5856ba21e858ed1364291f | REVIEW | — | — |
| 2421 | sft_939a871beb759f6055edabeb | REVIEW | SEMI | — |
| 2422 | sft_996513e8305215d03a9d7757 | REVIEW | — | — |
| 2423 | sft_b9104d081bb008d475c0fe77 | REVIEW | — | — |
| 2424 | sft_0cdac21816537bf57a54800a | REVIEW | — | — |
| 2425 | sft_e06bc0a61df0ddf272d9f8fc | REVIEW | — | — |
| 2426 | sft_03b1dbe2b40b8c16bcaca00b | REVIEW | SEMI | — |
| 2427 | sft_b301adeef5578be4be2d3e82 | REVIEW | — | — |
| 2428 | sft_d54e42ffc35e2d5a5d92007d | REVIEW | SEMI | — |
| 2429 | sft_029dea1eed610499b963c656 | REVIEW | — | — |
| 2430 | sft_54141afe3e9e640c3779ed7e | REVIEW | — | — |
| 2431 | sft_7e70fccc3fafcef9219cf239 | REVIEW | SEMI | — |
| 2432 | sft_42f0b3f89278423c4a659e17 | REVIEW | — | — |
| 2433 | sft_f0535d242bb1518f0840fa76 | REVIEW | — | — |
| 2434 | sft_1cd1e9e7f4212e767699e37d | REVIEW | — | — |
| 2435 | sft_f37065f32b025e4b5b99f549 | REVIEW | — | — |
| 2436 | sft_f2ddce9a3f830feccfe72b0f | REVIEW | BS,CK,QSIM,SEMI | GD_013,GD_014,GD_025,GD_034,GD_037,GD_038,GD_046,GD_050 |
| 2437 | sft_2d0a88e7ca5d69fb331b68a9 | REVIEW | — | — |
| 2438 | sft_a592315f0fbb8dba3159b981 | REVIEW | — | — |
| 2439 | sft_51134282274386ad93bc9e29 | REVIEW | BS | LD_001 |
| 2440 | sft_0e6ced3e713c6b27dad9093d | REVIEW | — | — |
| 2441 | sft_37b2facb8d80abd3cabc649f | REVIEW | — | — |
| 2442 | sft_7d107bca8972a973acff1b65 | REVIEW | SEMI | — |
| 2443 | sft_fe7374beb1ad0d520addb34a | REVIEW | — | — |
| 2444 | sft_419c3fbf49bf4710da09dc2e | REVIEW | — | — |
| 2445 | sft_17f8ac4e17bda11178a8fcb6 | REVIEW | — | — |
| 2446 | sft_df186dc0e175faa16256618e | REVIEW | SEMI | — |
| 2447 | sft_ad6a6376ec1ee294a8a22a9a | REVIEW | SEMI | — |
| 2448 | sft_3bde0a92a7522d026a38e23c | REVIEW | — | — |
| 2449 | sft_e3b801481d965bcb354d1ddb | REVIEW | — | — |
| 2450 | sft_6468b514a3ac293aa245d9bd | REVIEW | — | — |
| 2451 | sft_0477624a1a8657b6b4cac4fe | REVIEW | — | — |
| 2452 | sft_78bb8ece8400d0f05fbf596c | REVIEW | QSIM | — |
| 2453 | sft_dbe534091ce8bb2bb938b404 | REVIEW | — | — |
| 2454 | sft_b64c17bc929bf82030458e9d | REVIEW | QSIM | — |
| 2455 | sft_de122a55339465e0b9dcd0a8 | REVIEW | — | — |
| 2456 | sft_fcc6fe54aa3fb7879d25fc8e | REVIEW | — | — |
| 2457 | sft_ccbfae113f52a94f0b17e8af | REVIEW | — | — |
| 2458 | sft_ad303cae062e6300958b7340 | REVIEW | — | — |
| 2459 | sft_c33df3004a0ff7cfbc54e330 | REVIEW | — | — |
| 2460 | sft_120f418c045291ec75153de8 | REVIEW | — | — |
| 2461 | sft_c8d381758eba5f10000e69c9 | REVIEW | — | — |
| 2462 | sft_5381d3ac97297c69bbfd339a | REVIEW | — | — |
| 2463 | sft_b6bd24511d91d78a6b94965c | REVIEW | — | — |
| 2464 | sft_a2388396b48c7cf6286e58df | REVIEW | — | — |
| 2465 | sft_ee1a20ca649e92ea3124a1f4 | REVIEW | — | — |
| 2466 | sft_9a5d489275a1466a2c95d2cb | REVIEW | — | — |
| 2467 | sft_d94e2a812796ce01fad9bd3c | REVIEW | — | — |
| 2468 | sft_cd8f0ed80584fc9a71767014 | REVIEW | — | — |
| 2469 | sft_7e4e9656ba4509a108ef53cb | REVIEW | — | — |
| 2470 | sft_8b1ae498fbcd98265e8bc7c9 | REVIEW | — | — |
| 2471 | sft_1e5aa5100d4e576f2d954a4d | REVIEW | — | — |
| 2472 | sft_9ed59978914a68fbe0776c45 | REVIEW | SEMI | — |
| 2473 | sft_b1dc2a950472b1af980a78f3 | REVIEW | SEMI | — |
| 2474 | sft_9e9bc42865c02cfd68612822 | REVIEW | — | — |
| 2475 | sft_50609ca24b253c9dfd6a7671 | REVIEW | — | — |
| 2476 | sft_a9c2addfd984fe00cdd6543f | REVIEW | — | — |
| 2477 | sft_49a533e2609bd6bb26383aee | REVIEW | — | — |
| 2478 | sft_9bbefe5eb3c5919c8d1c852b | REVIEW | — | — |
| 2479 | sft_ee07cbe4136c08b4fc1dcd1d | REVIEW | — | — |
| 2480 | sft_a5f490e8c0381bf8b87c6362 | REVIEW | SEMI | — |
| 2481 | sft_86d499acb114a01b288d04c5 | REVIEW | BS | LD_009 |
| 2482 | sft_7f6c021da53f6986a5dc55c7 | REVIEW | — | — |
| 2483 | sft_6919d395c96e6f5b80e693ee | REVIEW | SEMI | — |
| 2484 | sft_a11f21b2949607fb844f3430 | REVIEW | SEMI | — |
| 2485 | sft_ef87c07c764b7231cef024e5 | REVIEW | — | — |
| 2486 | sft_55288edb921163e646554a48 | REVIEW | — | — |
| 2487 | sft_2529c12cb7933d7105c245dd | REVIEW | BS | TT_004,TT_007,TT_013,TT_020,TT_021,TT_032 |
| 2488 | sft_08ae0bac66d4ad20889c84df | REVIEW | BS,QSIM,SEMI | GD_001,GD_005,GD_009,GD_029,GD_031,GD_033,GD_035,GD_039,GD_040 |
| 2489 | sft_1ee8dc825b3dbb6687d7055f | REVIEW | — | — |
| 2490 | sft_4607ac6fb42b1f401a261b60 | REVIEW | — | — |
| 2491 | sft_453492176eb69e583da18011 | REVIEW | — | — |
| 2492 | sft_51bed804c3d611294f7c783e | REVIEW | ESIM,QEX | — |
| 2493 | sft_4c49d482a1c7eb2c70f058c4 | REVIEW | — | — |
| 2494 | sft_2750657ed0c6aab3a26bf2c0 | REVIEW | — | — |
| 2495 | sft_114d8b55b5d3693f818fc3eb | REVIEW | — | — |
| 2496 | sft_85ef490588e6b6c162f70df7 | REVIEW | — | — |
| 2497 | sft_0a46ec289649e32702b007e5 | REVIEW | — | — |
| 2498 | sft_6fa71524c8751bb1a278fb09 | REVIEW | ASIM | — |
| 2499 | sft_0381bea459edc61b0f501bab | REVIEW | — | — |
| 2500 | sft_606d0653dd7e2256115bfcec | REVIEW | QSIM | — |

Đối chiếu bảo toàn cuối phiên: **680/680 file baseline khớp SHA-256**, 0 file baseline bị sửa/xóa; không có file mới khác ngoài `docs/sft_pre_audit_report.md` trong repository (bỏ .git/__pycache__). Chỉ báo cáo này được tạo. Tổng nhãn trong sổ: **0 PASS + 2497 REVIEW + 3 REJECT = 2500**.
