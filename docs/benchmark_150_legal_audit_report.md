# Audit pháp lý benchmark 150 câu — Task 5.2

Ngày đối chiếu: **21/10/2026**, Asia/Ho_Chi_Minh. Phạm vi: **15 văn bản corpus hiện có**; không bổ sung văn bản, luật hoặc chunk vào corpus. Đây là audit hỗ trợ bằng đọc nội dung và kiểm tra kỹ thuật, **không phải chứng nhận của chuyên gia pháp luật**.

## A. Tổng quan và phạm vi bảo đảm

Giữ nguyên 150 ID `LD_001..LD_050`, `GD_001..GD_050`, `TT_001..TT_050`. Mỗi domain có 20 direct, 20 scenario, 10 negative. Tổng: 60 direct, 60 scenario, 30 negative; 120 answerable và 30 unanswerable. Negative gồm 15 out_of_scope và 15 insufficient_info.

| Chỉ tiêu | Kết quả | Ý nghĩa |
|---|---:|---|
| Có lỗi liên kết/quote/cấu trúc điều khoản/ngôn ngữ thời gian trước sửa | 130/150 | Không phải số đáp án sai pháp luật; quote diễn giải/ghi tắt cũng bị phát hiện |
| Schema + kiểm tra liên kết nguồn sau sửa | 150 pass, 0 fail | Đối soát với chính corpus, không xác minh tính xác thực của corpus |
| Không có tuyên bố ‘hiện hành/hiện nay/quy định hiện tại’ trong Q/A | 150/150 | Kiểm tra ngôn ngữ, không chứng minh hiệu lực |
| Đã thay ít nhất một trường | 150 | Bao gồm metadata, quote, nhãn nguồn |
| Câu hỏi hoặc đáp án đã thay | 135 | Có cả thu hẹp phạm vi, sửa nội dung, chuẩn hóa từ chối |
| Giữ nguyên cả câu hỏi và đáp án | 15 | Có thể vẫn sửa reference/rubric/metadata |
| Nguồn được thẩm định pháp lý độc lập | 0/150 | 150 câu giữ `needs_review` |
| Được xác nhận đúng tại mốc tình huống | 0/150 được chứng nhận độc lập | Ngày/phiên bản có được đối chiếu kỹ thuật; hiệu lực pháp lý vẫn cần kiểm tra |
| Được xác nhận là pháp luật tại ngày đánh giá | 0/150 | Bộ này chủ đích dùng snapshot văn bản |
| Trùng chính xác / cận trùng câu hỏi (Jaccard ≥ 0,85) | 0 / 0 | Không thay thế đánh giá tương đồng ngữ nghĩa |
| Số chunk được dẫn / văn bản được dẫn | 79 / 11 | Corpus có 15 văn bản; không tuyên bố mọi văn bản đều có câu hỏi |

Trước sửa có 192 trường hợp quote không khớp đúng điều khoản được dẫn, 179 quote không nằm trong chunk được chọn, 20 điều/khoản/điểm không có trong bản corpus, 12 chunk không có reference tương ứng, 8 liên kết khoản–chunk sai, 5 reference không có chunk tương ứng, 31 nhãn phụ lục không khớp tên corpus và 10 câu có ngôn ngữ thời gian chưa được xác minh. Một câu có thể có nhiều lỗi; các số này không cộng thành số câu. Nhãn phụ lục khác tên đầy đủ và quote diễn giải là lỗi truy vết, không tự chứng minh kết luận pháp lý sai.

Định nghĩa trạng thái:

- `corpus-grounded correctness`: đối chiếu nội dung Q/A và rubric với bản văn trong các chunk được chọn; bảng review ghi rõ giới hạn. Máy chỉ kiểm tra liên kết và quote, không tự suy ra quan hệ hỗ trợ pháp lý.
- `temporal legal validity`: có đúng quy định áp dụng ở mốc tình huống không. Chưa được chứng nhận độc lập, kể cả khi ngày trong metadata có vẻ phù hợp.
- `current-law validity`: có đúng pháp luật áp dụng ngày 21/10/2026 không. Không đánh giá và không tuyên bố cho bộ snapshot này.
- `source_status=verified`: cần thẩm định pháp lý độc lập, người thẩm định và bằng chứng trong `legal_review.json`; script không tự cấp nhãn. `needs_review` là đã đối chiếu kỹ thuật/corpus nhưng còn chờ thẩm định; `unverified` là chưa đối chiếu nội dung.

### Đường dẫn đã xác nhận

| Vai trò | Đường dẫn thực tế |
|---|---|
| Benchmark | `tests/benchmarks/benchmark_150_questions.json` |
| Nguồn dữ liệu | `tests/benchmarks/data_labor.py`, `data_education.py`, `data_housing.py` |
| Generator | `tests/benchmarks/generate_benchmark_150.py` |
| Schema | `tests/benchmarks/benchmark_question.schema.json` |
| Validator | `data_pipeline/utils/benchmark_schema_validator.py` |
| Kiểm tra nguồn | `data_pipeline/utils/benchmark_legal_audit.py` |
| Metadata / điều đã parse / chunk | `data_pipeline/data/law_metadata.json`; `data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl`; `data_pipeline/data/03_chunks/legal_chunks.jsonl` |
| Review cố định và bản trước sửa | `tests/benchmarks/legal_review.json` (`questions[ID].before`) |
| Bảng audit 150 dòng | `docs/benchmark_150_legal_audit.json` |
| Tái tạo bảng audit | `python -m tests.benchmarks.audit_benchmark_150` |

Repository đã có thay đổi chưa commit ở `TODO.md`, ba module dữ liệu, JSON benchmark và test ngay khi bắt đầu. Bản so sánh “trước” được chụp từ trạng thái người dùng này, không giả định `git HEAD` là dữ liệu đầu vào. Không reset thay đổi trước đó.

## B. Các vấn đề và quyết định sửa

### Những câu ưu tiên

| ID | Trước sửa và bằng chứng | Quyết định sau sửa | Xác nhận |
|---|---|---|---|
| LD_005 | Đã có đủ tám mức lương trước audit. Khoản 1 Điều 3 NĐ 74 trong corpus có cả tháng và giờ: I 4.960.000/23.800; II 4.410.000/21.200; III 3.860.000/18.600; IV 3.450.000/16.600 | Giữ số liệu, chốt tháng 08/2024, rubric buộc đủ hai đơn vị/bốn vùng, thay quote bằng trích đoạn thật | Test wage_rubric + source checks |
| LD_034 | Chỉ nêu trụ sở, thiếu nơi làm việc/đủ giờ/định mức và suy lương thử việc tự động vi phạm. Điều 3, 4 NĐ 74 và Điều 26 BLLĐ tách hai phép đối chiếu | Nêu trực tiếp dữ kiện tình huống. 4.500.000 < 4.960.000, thiếu 460.000; riêng 3.825.000/4.500.000 = 85%. Không đánh đồng hai phép kiểm tra | Schema, source, frozen Q/A/rubric review |
| GD_016 | Q/A hiện có đã phù hợp điểm a khoản 2 Điều 7 Quy chế kèm TT 10. Có ba danh hiệu và điều kiện loại trừ | Giữ Q/A, chuẩn hóa tên Quy chế và quote thực tế. Không biến thành quy định học bổng | Test point_text + source checks |
| GD_017 | Q/A hiện có đã phù hợp Điều 13 về khiếu nại khen thưởng/kỷ luật | Giữ Q/A và phạm vi, không thêm thời hạn/cơ quan đích danh/thủ tục tố tụng; chuẩn hóa reference/quote | Source + review checks |
| GD_022 | Điều 85 khoản 1 hỗ trợ ngưỡng học tập/rèn luyện; Điều 7 hỗ trợ danh hiệu, không thay điều kiện học bổng. Đáp án kết luận toàn bộ quyết định quá mạnh | Hỏi đúng hai vấn đề có thể đối chiếu. Rèn luyện Trung bình không đạt ngưỡng; nói rõ corpus thiếu văn bản chi tiết/quỹ/chỉ tiêu, không thẩm định cả quyết định | Test scholarship_does_not_reuse_award_rule + source checks |
| GD_023 | Điều 7 khoản 2 điểm a loại trừ sinh viên bị kỷ luật; Điều 9 quy định khiển trách. Tình huống chưa rõ tình trạng tại thời điểm xét | Nêu quyết định còn thi hành vào thời điểm xét; chỉ kết luận danh hiệu, không lan sang học bổng/mọi quyền lợi | Source + frozen review |
| GD_034 | Điểm d khoản 1 Điều 10 giao Thủ trưởng quyết định; khoản 2 là hồ sơ. Đáp án cũ tự kết luận vô hiệu | Dẫn điểm c, d khoản 1; khoa đề nghị, Hội đồng kiến nghị, Thủ trưởng quyết định. Không tự gán hệ quả vô hiệu | Source/quote/provision checks |
| GD_048 | Corpus không có bảng đổi 75 điểm rèn luyện; Điều 85 chỉ nêu tiêu chí chính sách | Giữ negative, answerable=false; thiếu căn cứ quy đổi và xếp loại học tập; không tuyên bố pháp luật không có bảng quy đổi | Test scholarship + refusal review |
| GD_050 | Bản Điều 11 TT 08 nói học tập và bị rút gọn; Điều 9 TT 10 là kỷ luật, không đủ xử lý riêng mọi kết quả rèn luyện | Giữ negative; không xác nhận tự động đuổi học, không nói học tập là nguyên nhân duy nhất. Dẫn Điều 9/10 TT 10 cho điều kiện/trình tự và nêu thiếu quy định chi tiết | Source + refusal review |
| TT_001 | Điện thuê trọ ở khoản 5 Điều 1 TT 25, không phải khoản 4. Điều kiện thuê dưới 12 tháng VÀ không kê khai đủ. Không đủ corpus sửa đổi/chuyển tiếp để chốt hóa đơn hoặc giá áp dụng mọi kỳ | Chuyển thành bài đọc hai snapshot riêng: bản gốc 2018 và bảng 11/10/2024. Nêu ký hợp đồng, tạm trú, kê khai, tỷ lệ định mức, VAT; không kết luận mọi giá 4.000 là trái luật | Test electricity_uses_conjunction_and_separate_snapshots |
| TT_016, TT_019 | Các mức giá đã khớp bản bảng trong corpus. Corpus lưu bảng trong Điều 1 và không có metadata phụ lục riêng như reference cũ | Giữ số liệu, ghi snapshot lịch sử 11/10/2024, sửa reference theo biểu diễn thật trong corpus; chưa chứng nhận kết cấu văn bản gốc hoặc hiệu lực sau đó | Source + temporal language checks |

### Những nhóm lỗi khác đã xử lý

- Lao động: sửa Điều 28 → 29 ở LD_033; khoản 3 → 2 Điều 122 ở LD_036; điểm xử phạt thử việc tại Điều 10 NĐ 12; phân biệt khung cá nhân/tổ chức khi giữ mức phạt; không suy đủ tuổi hưu là đủ điều kiện hưởng lương hưu; không hứa trợ cấp thất nghiệp; phân biệt lập biên bản tại thời điểm và thu thập chứng cứ sau đó; không gán hạn 14 ngày thanh toán cho mọi thủ tục bảo hiểm.
- Giáo dục: sửa 6/12 thành 3/6 tháng ở GD_015 và GD_032; bỏ quỹ học bổng 8% không có trong nguồn; không gán quyền/hồ sơ/mức kỷ luật/tốt nghiệp/thi lại vào điều không chứa quy định đó. Một số câu được thay/thu hẹp khi bản TT 08 trong corpus không đủ hoặc lệch kết cấu, giữ nguyên ID và question_type. Đây là thay đổi nội dung benchmark, không được coi là cùng phiên bản đánh giá cũ.
- Thuê trọ: sửa hệ thống khoản Điều 172 theo Luật 2023 (khoản 2 bên cho thuê, khoản 3 bên thuê, khoản 4 báo trước), thời điểm hiệu lực ở khoản 2 Điều 164, thời hạn trả tiền ở khoản 1 Điều 481. Không coi đủ báo trước tự tạo quyền chấm dứt/hoàn cọc; không tự suy quyền trừ chi phí sửa chữa vào tiền thuê; không kết tội hình sự từ căn cứ thuê nhà; bổ sung Điều 554/557 thực sự có trong BLDS corpus khi hỏi mất xe, giữ ngoại lệ bất khả kháng.
- Negative: bỏ các khẳng định luật/quy trình ngoài corpus không cần thiết; phân biệt thiếu thông tin với bác tiền đề sai, giữ lý do từ chối và các dữ kiện cần bổ sung; negative có chunk chỉ dẫn điều kiện/giới hạn chứ không chứng minh kết luận cá nhân.
- Quote: thay văn diễn giải/ghép dấu ba chấm bằng trích đoạn liên tục thực sự trong điều khoản và chunk được dẫn. Trích đoạn là neo truy vết, không tự chứng minh hỗ trợ toàn bộ đáp án. Review nội dung được lưu tách biệt.

### Bảng quyết định đủ 150 ID

Căn cứ bên dưới đều được đối chiếu với thân chunk, không chỉ tên/ID. `legal_review.json` lưu toàn bộ Q/A/reference trước sửa; `benchmark_150_legal_audit.json` lưu toàn bộ Q/A/reference sau sửa, lỗi trước/sau, lý do từ chối, temporal scope, rubric và hash nguồn. Mỗi hàng vượt schema, `check_question_sources` và `check_review`; đây là xác nhận kỹ thuật. Chưa có hàng nào được xác nhận bởi chuyên gia pháp luật độc lập.

| ID | Vấn đề / quyết định và lý do | Căn cứ sau sửa | Q/A |
|---|---|---|---|
| LD_001 | Bổ sung đầy đủ ngoại lệ hình thức tại Điều 14, tránh chỉ nêu người dưới 15 tuổi. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 14 khoản 1; 45/2019/QH14 / Điều 14 khoản 2; 45/2019/QH14 / Điều 32 khoản 2 | Đã thay/thu hẹp |
| LD_002 | Gắn thêm căn cứ Điều 24 cho ý không thử việc hợp đồng dưới một tháng. Trước sửa còn: chunk_without_reference, quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 24 khoản 3; 45/2019/QH14 / Điều 25; 45/2019/QH14 / Điều 26 | Giữ nguyên |
| LD_003 | Bổ sung ý nâng lương và đào tạo vào rubric. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 21 khoản 1 | Giữ nguyên |
| LD_004 | Không đưa mức phạt thiếu phân biệt cá nhân/tổ chức và biện pháp chưa gán nguồn. Trước sửa còn: quote_not_in_provision. | 45/2019/QH14 / Điều 17 khoản 1; 12/2022/NĐ-CP / Điều 9 khoản 2 điểm a; 12/2022/NĐ-CP / Điều 6 khoản 1; 12/2022/NĐ-CP / Điều 9 khoản 3 điểm d | Đã thay/thu hẹp |
| LD_005 | Giữ đủ tám mức lương đã có; khóa snapshot tại tháng 08/2024. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 74/2024/NĐ-CP / Điều 3 khoản 1 | Đã thay/thu hẹp |
| LD_006 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 105 khoản 1; 45/2019/QH14 / Điều 105 khoản 2 | Giữ nguyên |
| LD_007 | Giới hạn câu hỏi trong trường hợp làm thêm thông thường của Điều 107. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 107 khoản 2; 45/2019/QH14 / Điều 107 khoản 3 | Đã thay/thu hẹp |
| LD_008 | Bao phủ các khoản về lương ban đêm đã nêu trong đáp án. | 45/2019/QH14 / Điều 98 | Giữ nguyên |
| LD_009 | Bao phủ khoản 2 về nghỉ tỷ lệ theo tháng. Trước sửa còn: quote_not_in_provision. | 45/2019/QH14 / Điều 113 khoản 1 điểm a; 45/2019/QH14 / Điều 113 khoản 2; 45/2019/QH14 / Điều 114 | Giữ nguyên |
| LD_010 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. | 45/2019/QH14 / Điều 115 khoản 1 | Giữ nguyên |
| LD_011 | Ý cấm phạt lương phải có thêm khoản 2 Điều 127. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 102; 45/2019/QH14 / Điều 127 khoản 2 | Giữ nguyên |
| LD_012 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 124 | Giữ nguyên |
| LD_013 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 127 | Giữ nguyên |
| LD_014 | Bổ sung điều kiện quấy rối tình dục đã được quy định trong nội quy. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 125 | Đã thay/thu hẹp |
| LD_015 | Trả lời đủ phần trình tự; bổ sung khoản 3–4 Điều 70 và ngoại lệ họp vắng mặt. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 122; 145/2020/NĐ-CP / Điều 70 | Đã thay/thu hẹp |
| LD_016 | Rubric phải có nhóm ngành nghề đặc thù. | 45/2019/QH14 / Điều 35 khoản 1 | Giữ nguyên |
| LD_017 | Khôi phục ngoại lệ Điều 29, khoản 4 Điều 97 và thỏa thuận tuổi hưu. Rubric phải bao phủ đủ bảy nhóm và các ngoại lệ. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 35 khoản 2 | Đã thay/thu hẹp |
| LD_018 | Không tự gán hạn thanh toán sang thời hạn xác nhận bảo hiểm. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 48 khoản 1; 45/2019/QH14 / Điều 48 khoản 3 điểm a | Đã thay/thu hẹp |
| LD_019 | Không đồng nhất đủ tuổi hưu với đủ điều kiện hưởng lương hưu; bao phủ cả ba khoản. | 45/2019/QH14 / Điều 46 | Đã thay/thu hẹp |
| LD_020 | Dẫn toàn Điều 41 thay cho quote gán sai khoản và bổ sung trợ cấp ở khoản 3. Rubric bao phủ cả phương án không nhận lại có thỏa thuận. Trước sửa còn: quote_not_in_provision. | 45/2019/QH14 / Điều 41 | Đã thay/thu hẹp |
| LD_021 | Sửa sai điểm xử phạt thử việc; thu hẹp về hai hành vi được hỏi, tránh khung tiền phạt sai chủ thể. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 26; 45/2019/QH14 / Điều 102 khoản 1; 45/2019/QH14 / Điều 127 khoản 2; 12/2022/NĐ-CP / Điều 10 khoản 2 điểm c | Đã thay/thu hẹp |
| LD_022 | Chỉ kết luận tỷ lệ khấu trừ, không suy đoán vùng lương để tính trách nhiệm tổng. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 102 khoản 3 | Đã thay/thu hẹp |
| LD_023 | Mô tả yêu cầu công việc thay vì suy từ bằng cấp; sửa 90 ngày và điểm b khoản 2. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 25; 12/2022/NĐ-CP / Điều 10 khoản 2 điểm b | Đã thay/thu hẹp |
| LD_024 | Không áp dụng Điều 41 về đơn phương chấm dứt trực tiếp cho mọi trường hợp sa thải. Rubric không được giữ kết luận bồi thường Điều 41 đã bỏ khỏi đáp án. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 125 khoản 4 | Đã thay/thu hẹp |
| LD_025 | Bỏ vô hiệu; phân biệt đại diện người lao động là thành viên và điều kiện họp vắng mặt. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 122 khoản 1; 145/2020/NĐ-CP / Điều 70 khoản 2 | Đã thay/thu hẹp |
| LD_026 | Loại mức phạt công ty áp nhầm khung cá nhân; thêm nguồn biện pháp hoàn trả. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 17 khoản 1; 45/2019/QH14 / Điều 17 khoản 2; 12/2022/NĐ-CP / Điều 9 khoản 2 điểm a; 12/2022/NĐ-CP / Điều 9 khoản 2 điểm b; 12/2022/NĐ-CP / Điều 9 khoản 3 điểm d; 12/2022/NĐ-CP / Điều 9 khoản 3 điểm đ | Đã thay/thu hẹp |
| LD_027 | Đủ giả định công việc không đặc thù để chốt hạn báo trước 30 ngày. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 36 khoản 1 điểm a; 45/2019/QH14 / Điều 36 khoản 2 điểm b; 45/2019/QH14 / Điều 41 khoản 1 | Đã thay/thu hẹp |
| LD_028 | Thu hẹp kết luận theo Điều 37, không thêm chế tài không trích dẫn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 37 khoản 3 | Đã thay/thu hẹp |
| LD_029 | Bỏ hướng dẫn cơ quan/lãi tố tụng ngoài căn cứ; làm rõ ngày nghỉ và giới hạn 14/30 ngày. Trước sửa còn: quote_not_in_provision. | 45/2019/QH14 / Điều 48 khoản 1; 45/2019/QH14 / Điều 48 khoản 3 điểm a | Đã thay/thu hẹp |
| LD_030 | 60 giờ không phải dải giờ dùng định mức phạt; đạt trần ngày không phải vi phạm thứ ba. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 107 khoản 2; 12/2022/NĐ-CP / Điều 18 khoản 4 | Đã thay/thu hẹp |
| LD_031 | Giới hạn công việc không đặc thù; tách thời hạn thanh toán và nghĩa vụ bảo hiểm. Trước sửa còn: quote_not_in_provision. | 45/2019/QH14 / Điều 35 khoản 1 điểm a; 45/2019/QH14 / Điều 48 | Đã thay/thu hẹp |
| LD_032 | Bỏ các khoản lãi/trợ cấp chưa có nguồn, chỉ trả lời quyền không báo trước. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 35 khoản 2 điểm b | Đã thay/thu hẹp |
| LD_033 | Sửa Điều 28 thành Điều 29; đúng điều kiện thời gian và văn bản. Trước sửa còn: chunk_without_reference, clause_without_chunk, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 29 khoản 1; 45/2019/QH14 / Điều 29 khoản 2 | Đã thay/thu hẹp |
| LD_034 | Bổ sung nơi làm việc thực tế, đủ giờ/định mức; không suy từ lương chính thức sai ra thử việc sai. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 74/2024/NĐ-CP / Điều 3 khoản 1; 74/2024/NĐ-CP / Điều 4 khoản 1; 45/2019/QH14 / Điều 26 | Đã thay/thu hẹp |
| LD_035 | Nêu rõ hưởng lương ngày và làm ban ngày để phép tính 400% đủ dữ kiện. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 98 khoản 1 điểm c; 45/2019/QH14 / Điều 112 khoản 1 điểm đ | Đã thay/thu hẹp |
| LD_036 | Điều cấm nhiều hình thức cho một hành vi nằm khoản 2, không phải khoản 3. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 122 khoản 2; 45/2019/QH14 / Điều 124 | Đã thay/thu hẹp |
| LD_037 | Sửa điểm xử phạt thử nhiều lần: điểm a; phân biệt khung phạt cá nhân và công ty. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 25; 45/2019/QH14 / Điều 27 khoản 1; 12/2022/NĐ-CP / Điều 10 khoản 2 điểm a | Đã thay/thu hẹp |
| LD_038 | Không bảo đảm hưởng trợ cấp thất nghiệp chỉ từ có thời gian đóng BHTN. | 45/2019/QH14 / Điều 46 khoản 2 | Đã thay/thu hẹp |
| LD_039 | Bỏ vô hiệu và mức phạt nhầm chủ thể/biện pháp chưa dẫn; tập trung hành vi bị cấm. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 127 khoản 2; 45/2019/QH14 / Điều 102 khoản 1; 12/2022/NĐ-CP / Điều 19 khoản 3 điểm b | Đã thay/thu hẹp |
| LD_040 | Phân biệt phát hiện sau và lập biên bản tại thời điểm; thêm khoản về quyết định. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 122 khoản 1; 45/2019/QH14 / Điều 125 khoản 4; 145/2020/NĐ-CP / Điều 70 | Đã thay/thu hẹp |
| LD_041 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. Trước sửa còn: unverified_current_law_language. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| LD_042 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| LD_043 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| LD_044 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| LD_045 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| LD_046 | Không coi đủ tuổi hưu là tự động mất trợ cấp. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 46 | Đã thay/thu hẹp |
| LD_047 | Câu hỏi khả năng khiếu nại khác với đánh giá hợp pháp khấu trừ. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 102; 45/2019/QH14 / Điều 127 khoản 2 | Đã thay/thu hẹp |
| LD_048 | Loại giả định Chủ nhật không trùng lễ và không làm đêm khi dữ kiện còn thiếu. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 98; 45/2019/QH14 / Điều 111 khoản 2 | Đã thay/thu hẹp |
| LD_049 | Làm rõ nhóm dưới 12 tháng trong ngoại lệ điều trị và không gộp mọi hợp đồng xác định hạn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 45/2019/QH14 / Điều 36 khoản 1 điểm b; 45/2019/QH14 / Điều 37 khoản 1 | Đã thay/thu hẹp |
| LD_050 | Không suy thời gian thử việc từ bằng cấp cá nhân; negative đòi nhận diện thiếu thông tin công việc. | 45/2019/QH14 / Điều 25 | Đã thay/thu hẹp |
| GD_001 | Corpus Điều 10 Thông tư 08 thiếu khoản quy đổi; thay bằng quyền được thông tin có nguồn đầy đủ. Trước sửa còn: chunk_without_reference, clause_without_chunk, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk, unverified_current_law_language. | 10/2016/TT-BGDĐT / Điều 5 khoản 2 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_002 | Corpus không có bảng xếp loại GPA được đáp án dẫn; thay bằng lưu danh hiệu đã có nguồn. Trước sửa còn: chunk_without_reference, clause_without_chunk, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 7 khoản 2 điểm a (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_003 | Đoạn Điều 11 corpus rút gọn, khác kết cấu nguồn chính thức; dùng điều kiện kỷ luật rõ nguồn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 9 khoản 1 điểm c (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_004 | Không giữ kết luận thời gian học tối đa thiếu nguồn; thay điều kiện tiếp nhận sau đình chỉ. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk, unverified_current_law_language. | 10/2016/TT-BGDĐT / Điều 11 khoản 3 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_005 | Corpus Điều 9 không chứa quyền rút học phần/điểm F; thay quyền nghỉ học có trong corpus. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 khoản 3 điểm g (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_006 | Đáp án cũ gán quyền học bổng/cử tuyển không nằm Điều 83 và bỏ các quyền khác. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 83 | Đã thay/thu hẹp |
| GD_007 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 82 | Giữ nguyên |
| GD_008 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 22 | Giữ nguyên |
| GD_009 | Bao phủ quyền ký túc xá/văn bằng và giới hạn theo quy chế, không bịa quyền đối thoại. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_010 | Không gán mốc hoàn thành chưa có; bao phủ các nghĩa vụ chính đúng Điều 4. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk, unverified_current_law_language. | 10/2016/TT-BGDĐT / Điều 4 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_011 | Loại mô tả thêm; bao phủ các nhóm hành vi đúng Điều 6. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 6 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_012 | Không quên nhắc nhở/phê bình và thời hạn đình chỉ theo án treo. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 9 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_013 | Trả lời đủ hồ sơ, không tự thêm thành phần cố vấn/khoa vào họp lớp. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 10 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_014 | Không có khoản 5 Điều 10; nghĩa vụ thông báo kỷ luật có phân mức. Trước sửa còn: annex_label_mismatch, chunk_without_reference, clause_without_chunk, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 10 khoản 1 điểm d (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 9 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_015 | Sửa thời hạn khiển trách/cảnh cáo từ 6/12 thành 3/6 tháng theo corpus. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 11 khoản 1 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 11 khoản 2 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_016 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 7 khoản 2 điểm a (Quy chế kèm theo) | Giữ nguyên |
| GD_017 | Không thấy lỗi nội dung cần sửa trong lần đối chiếu corpus này; sửa quote/nhãn trạng thái nếu cần. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 13 (Quy chế kèm theo) | Giữ nguyên |
| GD_018 | Danh sách cũ thiếu nhóm và tự giới hạn mức độ khuyết tật; giới hạn vào các nhóm xác định trong Điều 15. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 81/2021/NĐ-CP / Điều 15 | Đã thay/thu hẹp |
| GD_019 | Không mở rộng nhóm nghề nặng nhọc thuộc giáo dục nghề nghiệp sang mọi sinh viên đại học. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 81/2021/NĐ-CP / Điều 16 | Đã thay/thu hẹp |
| GD_020 | Bỏ quỹ 8%, chu kỳ xét và nhóm học bổng chính sách không được Điều 85 hỗ trợ. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 85 | Đã thay/thu hẹp |
| GD_021 | Không suy quyền buộc thôi học từ GPA/lần cảnh báo khi thiếu quy chế và corpus rút gọn. Trước sửa còn: missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 4 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_022 | Phân biệt tiêu chí chính sách học bổng Điều 85 với danh hiệu Điều 7; không kết luận toàn bộ quyết định. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 85 khoản 1; 10/2016/TT-BGDĐT / Điều 7 khoản 2 điểm a (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_023 | Xác định kỷ luật trong năm xét, không trộn học bổng/quyền lợi khác. Trước sửa còn: annex_label_mismatch. | 10/2016/TT-BGDĐT / Điều 7 khoản 2 điểm a (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 9 khoản 1 điểm a (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_024 | Không có bảng khung thi hộ trong corpus; chỉ hỏi hành vi cấm và cơ chế xét, không bịa mức 01 năm. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk, unverified_current_law_language. | 10/2016/TT-BGDĐT / Điều 6 khoản 2 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 9 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_025 | Không gán khoản 6 Điều 5, cơ quan Bộ và quyền khởi kiện khi nguồn không quy định. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 10 khoản 1 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 13 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_026 | Bổ sung không thuộc nhóm miễn riêng và xác định snapshot chính sách. Không tự thêm hồ sơ giấy khai sinh; đề bài xác định phân loại đối tượng/địa bàn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 81/2021/NĐ-CP / Điều 16 khoản 1 điểm c | Đã thay/thu hẹp |
| GD_027 | Thu hẹp về miễn học phí, bổ sung diện trợ cấp được dẫn; không tự gán học bổng chính sách. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 81/2021/NĐ-CP / Điều 15 khoản 3 | Đã thay/thu hẹp |
| GD_028 | Không coi đủ tín chỉ tự động đủ tốt nghiệp; chỉ kiểm tra quyền học rút ngắn có nguồn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk, unverified_current_law_language. | 43/2019/QH14 / Điều 83 khoản 3; 43/2019/QH14 / Điều 83 khoản 5 | Đã thay/thu hẹp |
| GD_029 | Không có căn cứ miễn điểm F khi rút học phần; chuyển sang yêu cầu thông tin quy chế cùng tình huống. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 khoản 2 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_030 | Điểm GPA không đủ loại trừ mọi tiêu chí cảnh báo; thay tình huống chấm dứt khiển trách có đủ dữ kiện. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 11 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_031 | Corpus không có chế độ thi lại/học lại; thay bằng quyền kiến nghị cụ thể có nguồn. Trước sửa còn: chunk_without_reference, clause_without_chunk, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 khoản 5 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_032 | Cảnh cáo chấm dứt sau 06 tháng; không xác nhận đủ mọi điều kiện tốt nghiệp. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 11 khoản 2 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_033 | Giới hạn quyền văn bằng và cấm ép đóng góp; thêm quyền khiếu nại đúng nguồn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 83 khoản 5; 43/2019/QH14 / Điều 22 khoản 6; 10/2016/TT-BGDĐT / Điều 5 khoản 7 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 5 khoản 5 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_034 | Thẩm quyền tại điểm d khoản 1 Điều 10, không phải khoản 2/Điều 18; bỏ vô hiệu. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 10 khoản 1 điểm c (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 10 khoản 1 điểm d (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_035 | Không gán quyền phúc khảo/quy trình vào Điều 13 chỉ nói khen thưởng-kỷ luật. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 khoản 5 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_036 | Không suy cấp bù/toàn bộ mức học phí trường tự chủ từ Điều 15; chỉ xác định nhóm miễn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 81/2021/NĐ-CP / Điều 15 khoản 2 | Đã thay/thu hẹp |
| GD_037 | Không tự động buộc thôi học do không đăng ký tín chỉ; đối chiếu nghĩa vụ và trình tự có nguồn. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 4 khoản 1 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 4 khoản 2 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 9 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 10 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_038 | Bỏ khung đánh nhau không có trong corpus; xác định điều kiện đặc biệt nghiêm trọng và quy trình. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 9 khoản 1 điểm d (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 10 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_039 | Corpus không chứng minh quy trình đổi trọng số; chỉ hỏi quyền thông tin và kiến nghị. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 khoản 2 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 5 khoản 5 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_040 | Corpus không có điều kiện tốt nghiệp/giấy chứng chỉ đã nêu; hỏi giới hạn suy luận từ quyền văn bằng. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 5 khoản 7 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_041 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| GD_042 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. Trước sửa còn: unverified_current_law_language. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| GD_043 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| GD_044 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. Trước sửa còn: unverified_current_law_language. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| GD_045 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| GD_046 | Không bịa tỷ lệ vắng 20–30%; giữ negative thiếu quy chế/dữ kiện. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 9 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 10 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_047 | Bản corpus có mốc 6,5 thuộc C, nên không dùng nó để tạo negative thiếu mốc; thay bằng thiếu dữ kiện tình trạng kỷ luật. Trước sửa còn: chunk_without_reference, clause_without_chunk, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 11 khoản 2 (Quy chế kèm theo) | Đã thay/thu hẹp |
| GD_048 | Không suy 75 điểm thành xếp loại; không tuyên bố thẩm quyền quy đổi khi nguồn không có. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 43/2019/QH14 / Điều 85 khoản 1 | Đã thay/thu hẹp |
| GD_049 | Negative cũng phải khóa phiên bản chính sách, đúng điểm a khoản 2. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 81/2021/NĐ-CP / Điều 16 khoản 2 điểm a | Đã thay/thu hẹp |
| GD_050 | Không nói chỉ có nguyên nhân học tập gây buộc thôi học; negative nhận diện thiếu quy chế rèn luyện. Trước sửa còn: annex_label_mismatch, quote_not_in_provision, quote_not_in_selected_chunk. | 10/2016/TT-BGDĐT / Điều 9 (Quy chế kèm theo); 10/2016/TT-BGDĐT / Điều 10 khoản 1 (Quy chế kèm theo) | Đã thay/thu hẹp |
| TT_001 | Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Không coi 2.271 là giá mọi trường hợp; tách snapshot bản gốc 2018 và bảng 2024, không chứng nhận áp dụng kết hợp. Trước sửa còn: annex_label_mismatch, chunk_without_reference, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk, reference_without_chunk. | 25/2018/TT-BCT / Điều 1 khoản 5; 2699/QĐ-BCT / Điều 1 | Đã thay/thu hẹp |
| TT_002 | Thời điểm hiệu lực nằm ngay khoản 2 Điều 164, không phải khoản 3. Rubric thời điểm hiệu lực đúng khoản 2 Điều 164. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 163; 27/2023/QH15 / Điều 164 khoản 2 | Đã thay/thu hẹp |
| TT_003 | Không thay từ chối giao kết/thực hiện bằng mọi vi phạm trong rubric. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 328 | Giữ nguyên |
| TT_004 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Thu hẹp quyền bên cho thuê đúng các điều được dẫn, thêm Điều 482. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 170; 27/2023/QH15 / Điều 172 khoản 2; 27/2023/QH15 / Điều 172 khoản 4; 91/2015/QH13 / Điều 479 khoản 1; 91/2015/QH13 / Điều 480; 91/2015/QH13 / Điều 481 khoản 1; 91/2015/QH13 / Điều 482 khoản 1 | Đã thay/thu hẹp |
| TT_005 | Bỏ nghĩa vụ điện/nước và thông báo thế chấp không nằm nguồn; giữ ba nghĩa vụ tài sản thuê. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk, unverified_current_law_language. | 91/2015/QH13 / Điều 476; 91/2015/QH13 / Điều 477; 91/2015/QH13 / Điều 478 | Đã thay/thu hẹp |
| TT_006 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Không gán tự khấu trừ vào Điều 477 khoản 2; thêm các căn cứ thực sự hỗ trợ. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 476; 91/2015/QH13 / Điều 477; 91/2015/QH13 / Điều 478; 91/2015/QH13 / Điều 328 khoản 2; 27/2023/QH15 / Điều 173 khoản 2; 27/2023/QH15 / Điều 172 khoản 3; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_007 | Không thêm yêu cầu đồng ý bằng văn bản khi Điều 172 chỉ nói đồng ý. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 475; 91/2015/QH13 / Điều 479; 91/2015/QH13 / Điều 480; 91/2015/QH13 / Điều 481; 91/2015/QH13 / Điều 482; 27/2023/QH15 / Điều 172 khoản 2 điểm d | Đã thay/thu hẹp |
| TT_008 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Viết lại đủ trường hợp khoản 2 Điều 172 và đúng lý do đã thỏa thuận, không phải lý do chính đáng. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 2; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_009 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Phân biệt hủy bỏ với đơn phương; điều kiện hư hỏng nặng không thêm đe dọa an toàn. Rubric không tự mở rộng mọi thế chấp/tranh chấp đều hạn chế sử dụng. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 3; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_010 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Sửa khoản 3 thành khoản 4 Điều 172 trong đáp án. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_011 | Nêu đúng nhà không thuộc tài sản công, đủ trường hợp và 90 ngày hợp đồng không xác định hạn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 171 | Đã thay/thu hẹp |
| TT_012 | Không bỏ ngoại lệ cải tạo và điều chỉnh giá khoản 2 Điều 170. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 473; 27/2023/QH15 / Điều 170 | Đã thay/thu hẹp |
| TT_013 | Khoản 3 Điều 477 cho yêu cầu thanh toán chi phí hợp lý, không đương nhiên tự trừ tiền thuê. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 477; 91/2015/QH13 / Điều 479 | Đã thay/thu hẹp |
| TT_014 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Sửa đúng điểm đ khoản 2 và không thêm hình thức chấp thuận bắt buộc. Rubric đúng điểm đ khoản 2. Trước sửa còn: missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 475; 27/2023/QH15 / Điều 170 khoản 4; 27/2023/QH15 / Điều 172 khoản 2 điểm đ; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_015 | Bỏ nghĩa vụ thông báo chuyển chủ không nằm Điều 173. Rubric bảo lưu thỏa thuận khác. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 173 khoản 2 | Đã thay/thu hẹp |
| TT_016 | Khóa bản biểu giá tại 11/10/2024, không mô tả giá tại ngày đánh giá. Trước sửa còn: annex_label_mismatch, chunk_without_reference, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk, reference_without_chunk. | 2699/QĐ-BCT / Điều 1 | Đã thay/thu hẹp |
| TT_017 | Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Tách ký hợp đồng dài hạn với cấp định mức khi kê khai đủ, bản gốc 2018. Rubric phân biệt hợp đồng điện với định mức kê khai. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 25/2018/TT-BCT / Điều 1 khoản 5 | Đã thay/thu hẹp |
| TT_018 | Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Đổi hoặc thành và; không thêm điều cấm thu chênh lệch không nằm khoản trích. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 25/2018/TT-BCT / Điều 1 khoản 5 | Đã thay/thu hẹp |
| TT_019 | Giữ số liệu có corpus, ghi snapshot lịch sử. Trước sửa còn: annex_label_mismatch, chunk_without_reference, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk, reference_without_chunk. | 2699/QĐ-BCT / Điều 1 | Đã thay/thu hẹp |
| TT_020 | Không quên phương án cọc trừ nghĩa vụ trả tiền và thỏa thuận. Rubric không khẳng định luôn phải hoàn toàn bộ không xét thỏa thuận. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 328 khoản 2; 91/2015/QH13 / Điều 482 khoản 1; 91/2015/QH13 / Điều 479 khoản 1 | Đã thay/thu hẹp |
| TT_021 | Đủ dữ kiện hết nghĩa vụ/thỏa thuận cọc; bỏ gán chiếm giữ trái phép và thủ tục tố tụng. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 479 khoản 1; 91/2015/QH13 / Điều 482 khoản 1; 91/2015/QH13 / Điều 328 khoản 2 | Đã thay/thu hẹp |
| TT_022 | Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Không đủ lịch sử áp dụng điện để kết luận dứt khoát; giữ tình huống hai vấn đề dưới dạng kiểm tra giới hạn. Trước sửa còn: annex_label_mismatch, chunk_without_reference, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk, reference_without_chunk, unverified_current_law_language. | 27/2023/QH15 / Điều 172 khoản 1; 27/2023/QH15 / Điều 172 khoản 2; 27/2023/QH15 / Điều 172 khoản 4; 2699/QĐ-BCT / Điều 1 | Đã thay/thu hẹp |
| TT_023 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Bỏ kết tội hình sự/cơ quan can thiệp từ căn cứ dân sự; đủ dữ kiện báo trước. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 1; 27/2023/QH15 / Điều 172 khoản 2; 27/2023/QH15 / Điều 172 khoản 4; 91/2015/QH13 / Điều 478 khoản 1 | Đã thay/thu hẹp |
| TT_024 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Tự sửa có thể yêu cầu thanh toán nhưng không tự khấu trừ thuê nếu thiếu căn cứ/thỏa thuận. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 477 khoản 3 | Đã thay/thu hẹp |
| TT_025 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Không bỏ trường hợp cải tạo; sửa khoản về giá và quyền bên thuê. Rubric đúng tình huống và bảo lưu khoản 2 Điều 170. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 473 khoản 1; 27/2023/QH15 / Điều 170; 27/2023/QH15 / Điều 172 khoản 3 điểm b; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_026 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Báo trước đủ không tự tạo quyền chấm dứt/được hoàn cọc; thu hẹp phân tích pháp lý có thể trả lời. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 3; 27/2023/QH15 / Điều 172 khoản 4; 91/2015/QH13 / Điều 328 | Đã thay/thu hẹp |
| TT_027 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Không thêm chế tài hành chính/cơ quan từ nghĩa vụ dân sự. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 478 khoản 1; 27/2023/QH15 / Điều 172 khoản 1; 27/2023/QH15 / Điều 172 khoản 2; 27/2023/QH15 / Điều 173 khoản 2 | Đã thay/thu hẹp |
| TT_028 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Thống nhất đúng ba tháng; lý do không trả theo thỏa thuận; đủ ngoại lệ báo trước. Đặt ba tháng nợ 9–11/2024 sau mốc hiệu lực Luật Nhà ở trong metadata, tránh phát sinh một phần trước 01/08/2024. Trước sửa còn: missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 2 điểm b; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_029 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Đúng điểm d/đ khoản 2, báo trước có ngoại lệ; bỏ kết luận sai hoàn toàn và biện pháp không dẫn. Rubric không giữ nhầm điểm c/d của Luật cũ. Trước sửa còn: missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 475; 27/2023/QH15 / Điều 172 khoản 2 điểm d; 27/2023/QH15 / Điều 172 khoản 2 điểm đ; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_030 | Bổ sung giả định không có thỏa thuận khác để kết luận tiếp tục thuê dứt khoát. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 173 khoản 2 | Đã thay/thu hẹp |
| TT_031 | Bỏ Điều 22 BLDS bị nhầm với Hiến pháp và quyền thay khóa/khẩn cấp không có nguồn. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 478 khoản 1 | Đã thay/thu hẹp |
| TT_032 | Thiệt hại 400k chỉ đủ chốt khi không có thiệt hại/thỏa thuận khác, thêm nguồn Điều 13. | 91/2015/QH13 / Điều 479 khoản 1; 91/2015/QH13 / Điều 13 | Đã thay/thu hẹp |
| TT_033 | Không công chứng không tự làm vô hiệu, nhưng không bảo đảm mọi điều kiện hiệu lực khác. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 163; 27/2023/QH15 / Điều 164 khoản 2 | Đã thay/thu hẹp |
| TT_034 | Đủ giả định không có thỏa thuận cọc khác. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 328 khoản 2 | Đã thay/thu hẹp |
| TT_035 | Bỏ người sử dụng lao động và lý giải khấu hao ngoài căn cứ; sửa khoản 1 về giá. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 473 khoản 1; 27/2023/QH15 / Điều 170 khoản 1 | Đã thay/thu hẹp |
| TT_036 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Căn cứ dùng sai mục đích không tự cho chấm dứt ngay, đúng điểm c khoản 2. Trước sửa còn: missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 2 điểm c; 27/2023/QH15 / Điều 172 khoản 4; 91/2015/QH13 / Điều 480 | Đã thay/thu hẹp |
| TT_037 | Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Chỉ đọc bản gốc, bổ sung kê khai/cam kết, không suy 100% điều kiện hoặc xử phạt. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 25/2018/TT-BCT / Điều 1 khoản 5 | Đã thay/thu hẹp |
| TT_038 | Không tự kết luận vô hiệu do lừa dối hay hoàn mọi khoản; đúng khoản 3 Điều 160. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 160 khoản 3; 27/2023/QH15 / Điều 160 khoản 1 điểm d | Đã thay/thu hẹp |
| TT_039 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Thời hạn trả tiền tại khoản 1 Điều 481; không bỏ tập quán để kết luận ngày 10 không vi phạm. Trước sửa còn: missing_provision, quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 481 khoản 1 | Đã thay/thu hẹp |
| TT_040 | Không bịa câu Điều 482 về chìa khóa; không mặc định cọc tự bảo đảm mọi khoản bồi thường. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 328; 91/2015/QH13 / Điều 482 khoản 1 | Đã thay/thu hẹp |
| TT_041 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| TT_042 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| TT_043 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| TT_044 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| TT_045 | Negative chỉ từ chối trong phạm vi corpus, không tự chỉ định luật/quy trình bên ngoài. | Không viện dẫn; từ chối vì thiếu nguồn ngoài phạm vi. | Đã thay/thu hẹp |
| TT_046 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Phân biệt khả năng khởi kiện với tính hợp pháp giá thuê; không coi mọi điều khoản tăng đều hợp lệ. Rubric không giả định có điều khoản tăng là luôn hợp lệ. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 473; 27/2023/QH15 / Điều 170; 27/2023/QH15 / Điều 172 khoản 3 điểm b | Đã thay/thu hẹp |
| TT_047 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Không đồng nhất thiếu điều khoản phạt cọc với không mất; không cho miễn mọi nghĩa vụ khi có lý do đi. Rubric bao phủ chế độ cọc mặc định, không chỉ điều khoản phạt. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 91/2015/QH13 / Điều 328; 27/2023/QH15 / Điều 172 khoản 3; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |
| TT_048 | Điều 554–557 thực sự có trong BLDS corpus; thêm nguồn và ngoại lệ bất khả kháng, không phân loại out_of_scope. | 91/2015/QH13 / Điều 554; 91/2015/QH13 / Điều 557 khoản 4 | Đã thay/thu hẹp |
| TT_049 | Điện thuê trọ tại khoản 5 Điều 1, không phải khoản 4. Negative thiếu kỳ hóa đơn, sản lượng, điều kiện và lịch sử áp dụng; không áp bảng cũ làm giá mọi kỳ. Trước sửa còn: annex_label_mismatch, chunk_without_reference, missing_provision, quote_not_in_provision, quote_not_in_selected_chunk, reference_without_chunk. | 25/2018/TT-BCT / Điều 1 khoản 5; 2699/QĐ-BCT / Điều 1 | Đã thay/thu hẹp |
| TT_050 | Sửa kết cấu Điều 172 theo Luật Nhà ở 2023: bên cho thuê khoản 2, bên thuê khoản 3, báo trước khoản 4. Bảo lưu thỏa thuận khác; 24 giờ không tự hợp pháp hoặc tự trái luật trong mọi trường hợp. Trước sửa còn: quote_not_in_provision, quote_not_in_selected_chunk. | 27/2023/QH15 / Điều 172 khoản 3; 27/2023/QH15 / Điều 172 khoản 4 | Đã thay/thu hẹp |

## C. Giới hạn và phần chưa xác minh

1. **Lỗi kỹ thuật đã xử lý trong bộ benchmark:** schema, ID/domain/phân bố, law/chunk tồn tại, văn bản/Điều/Khoản/Điểm/Quy chế, quote thật và quan hệ hai chiều reference–chunk. Khi corpus thiếu, validator thất bại thay vì âm thầm bỏ kiểm tra. Các kiểm tra này không xác minh tính chuẩn xác của nguồn thu thập.
2. **Hỗ trợ nội dung:** đã đọc Q/A, rubric và các thân điều khoản được dùng, bỏ kết luận vượt nguồn hoặc thay câu bằng nhiệm vụ có thể đối chiếu. Trạng thái corpus_reviewed/reviewed_with_limits là kết quả audit hỗ trợ, không phải nhãn do thuật toán suy ra entailment. Cần người thẩm định độc lập đọc lại, đặc biệt các kết luận dân sự về cọc, sửa chữa, thiệt hại và phân loại đối tượng học phí.
3. **Corpus không đồng đều:** TT 08/2021 chỉ có một số điều rút gọn, thiếu nhiều khoản/điểm mà đáp án cũ viện dẫn; ví dụ Điều 9 trong corpus mang tên đăng ký học tập, trong khi kết cấu văn bản gốc cần đối chiếu lại. Đã bỏ các reference trực tiếp của benchmark tới bản TT 08 này và thay/thu hẹp câu tương ứng; chưa sửa nguồn raw, parser hoặc tái thu thập. QĐ 2699 lưu bảng dưới Điều 1, chưa bảo toàn đầy đủ kết cấu quyết định/phụ lục gốc. Không coi đây là corpus pháp luật chuẩn đầy đủ.
4. **Hiệu lực và thời điểm:** metadata có nhãn hiệu lực/last_verified_at và URL nhưng audit không tái chứng nhận các nhãn đó. Không kiểm tra đầy đủ chuỗi sửa đổi/chuyển tiếp. Điện có hai snapshot khác nhau; học phí đọc bản NĐ 81 trong corpus; lương đọc NĐ 74 tại tháng 08/2024. Các mốc snapshot không tự xác nhận toàn bộ quy phạm áp dụng ở ngày tình huống. TT_028 đặt nợ tháng 9–11/2024 tránh vắt qua ngày 01/08/2024 trong metadata; đây chỉ là kiểm tra nhất quán dựa trên metadata.
5. **Phạm vi chưa đủ nguồn nổi bật:** GD_048 thiếu bảng quy đổi rèn luyện và điều kiện học bổng chi tiết; GD_050 thiếu quy định xử lý riêng rèn luyện; TT_001/017/018/037/049 thiếu chuỗi sửa đổi/chuyển tiếp điện; TT_016/019 chưa xác minh kết cấu bản gốc/hiệu lực về sau; GD_018/019/026/027/036/049 chưa chứng nhận chính sách học phí tại ngày đánh giá. Tất cả 150 ID còn cần thẩm định độc lập và đều liệt kê ở `summary.unresolved_independent_review_ids`.
6. **Retrieval và bài báo:** gán chunk bao phủ các điều khoản được dẫn, chưa chứng minh exhaustive relevance trên toàn corpus. Precision/Recall/MRR/nDCG phải phân biệt positive, negative insufficient_info và out_of_scope; không dùng chunk điều kiện của negative như bằng chứng đủ kết luận. Không báo 0 hallucination hoặc 100% legal correctness từ test.
7. **Phiên bản/độ khó:** 135 Q/A thay đổi, gồm các câu chuyển trọng tâm do thiếu nguồn; số văn bản được viện dẫn giảm từ 12 xuống 11 dù corpus vẫn 15. Cần định danh phiên bản mới, hiệu chỉnh độ khó và coverage, thẩm định hai người/giải quyết bất đồng, kiểm tra trùng ngữ nghĩa và contamination trước khi so sánh số liệu nghiên cứu. 15 out_of_scope dùng cùng khung từ chối; cần đánh giá nguy cơ mô hình học câu trả lời mẫu thay vì ranh giới phạm vi.
8. **Nguồn chính thức bên ngoài:** chỉ dùng để đối chiếu một phần các văn bản đã thuộc corpus, không thêm căn cứ văn bản khác vào benchmark. Việc kết quả tìm kiếm đề xuất văn bản khác không được dùng để kết luận quy định thay thế hay hiệu lực hiện tại.

### Nhật ký nguồn web (21/10/2026)

- [74/2024/NĐ-CP](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-74-2024-nd-cp-quy-dinh-muc-luong-toi-thieu-vung-119240701122135822.htm): Full official text in search extraction; corroborates wage table and effective start, not current validity.
- [10/2016/TT-BGDĐT](https://vbpl.vn/TW/Pages/vbpq-toanvan.aspx?ItemID=106917): Full text fetch failed (403); search identifies document; no full-text external verification claimed.
- [08/2021/TT-BGDĐT](https://vbpl.vn/TW/Pages/vbpq-toanvan.aspx?ItemID=147704): Full text fetch failed (403). Official gazette PDF hosted by public university surfaced; article structure differs from reduced corpus. Flagged for re-ingestion, not silently repaired.
- [2699/QĐ-BCT](https://moit.gov.vn/van-ban-phap-luat/van-ban-dieu-hanh/quyet-dinh-quy-dinh-ve-gia-ban-dien.html): Official document listing found in search; full-text fetch timed out. Table not independently certified from signed attachment.
- [2699/QĐ-BCT](https://khuyencong.quangtri.gov.vn/uploads/khuyen-cong/2025_01/dac-san-cong-thuong-so-4-2024.pdf): Government publication search excerpt corroborates 2024 table context; not certification of original decision anatomy or current validity.

Truy cập đầy đủ một số trang VBPL trả 403, trang Bộ Công Thương trả timeout; không đánh dấu xác minh toàn văn từ một kết quả tìm kiếm. Nội dung lương theo Điều 3 NĐ 74 được nguồn Chính phủ đối chiếu; việc này không xác nhận hiệu lực tại ngày đánh giá. Không mở rộng nghiên cứu hay nhập văn bản ngoài 15 văn bản corpus.

## D. Lệnh và kết quả kiểm thử thực tế

Môi trường: `/opt/anaconda3/bin/python`, Python 3.13.9, pytest 8.4.2. Lệnh `python3 -m pytest tests/test_benchmark_schema.py -v` ban đầu không chạy được vì Python Homebrew 3.14 chưa cài pytest; chuyển sang môi trường `python` có sẵn, không cài thêm hoặc sửa assertion để vượt test.

| Lệnh | Kết quả |
|---|---|
| `python -m pytest tests/test_benchmark_schema.py -v` trước sửa | 21 passed |
| `python tests/benchmarks/generate_benchmark_150.py` | Exit 0; 150 câu; giữ phân bố/ID; 0 exact/near duplicate |
| `python data_pipeline/utils/benchmark_schema_validator.py --strict` | Exit 0; 150/150; không cảnh báo validator |
| `python -m tests.benchmarks.audit_benchmark_150` | Exit 0; sinh bảng 150 dòng; kỹ thuật 150 pass/0 fail |
| `python -m tests.benchmarks.audit_benchmark_150 --check` | Exit 0; artifact khớp tái tính |
| `python -m pytest tests/test_benchmark_schema.py -v` sau sửa | 44 passed |
| `python -m pytest tests/ -v` sau sửa, có quyền mạng | 130 passed, 1 warning |
| `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python -m pytest tests/ -v` (chẩn đoán môi trường) | 130 passed, 1 warning; có thể dùng fallback của code cũ, không thay cho lần có mạng |
| Generator chạy lại từ `/private/tmp` trong test tái lập | JSON không đổi từng byte, nguồn Python = JSON |
| `git diff --check` | Exit 0 |

Hai lượt `pytest tests/ -v` ban đầu trong sandbox bị chờ truy vấn Hugging Face và đã ngắt: baseline 101 test đã pass trước khi ngắt; lượt sau sửa 63 test đã pass trước khi ngắt. Đây không phải kết quả toàn bộ suite. Bản transformers hiện tại vẫn gọi model_info dù tokenizer đã được cache; lần kiểm tra đầy đủ có quyền mạng đã hoàn tất. Không sửa chunker, monkeypatch tokenizer hoặc bỏ test để đạt kết quả.

Cảnh báo duy nhất: `tests/test_llm_connection.py::test_groq_connection` phát `PytestReturnNotNoneWarning` vì trả về bool. Đây là giới hạn test có sẵn: pass không chứng minh kết nối dịch vụ Groq thành công. Không chỉnh test này ngoài phạm vi để che cảnh báo.

Các test mới kiểm tra tình huống âm thực sự: luật/chunk tồn tại nhưng không liên quan, quote trong sai khoản vẫn tồn tại, điểm không tồn tại, chunk thiếu reference, corpus rỗng/mất, sai kiểu dữ liệu, tuyên bố “hiện hành”, review hết hạn khi Q/A/rubric/nguồn đổi, và gán verified khi chưa thẩm định. Có regression riêng lương giờ, học bổng và điều kiện AND/thuế/snapshot điện. Test không tự đánh giá toàn bộ suy luận pháp lý.

Log cuối được lưu tại `docs/benchmark_150_validation.log`; mọi kết quả pháp lý chưa xác minh vẫn được giữ trong bảng audit, không chuyển thành verified do test pass.

## E. Trạng thái cuối và cách tái lập

Đã hoàn thành sửa dữ liệu nguồn, generator, validator, test và báo cáo có thể kiểm tra lại cho benchmark snapshot. Chưa đủ căn cứ tuyên bố benchmark đúng pháp luật 100%, phản ánh quy định áp dụng ngày 21/10/2026, hoặc sẵn sàng công bố như bộ dữ liệu đã được chuyên gia pháp luật xác nhận.

```bash
python tests/benchmarks/generate_benchmark_150.py
python data_pipeline/utils/benchmark_schema_validator.py --strict
python -m tests.benchmarks.audit_benchmark_150 --check
python -m pytest tests/test_benchmark_schema.py -v
python -m pytest tests/ -v
```

Generator kiểm tra hash Q/A, rubric, chunk, ba file corpus/metadata và tính hợp lệ trước khi thay JSON bằng tệp tạm. Thay dữ liệu hoặc corpus sẽ làm review cũ không còn hợp lệ; phải đọc và cập nhật review có chủ đích, không có bước tự động cấp verified. Schema không thêm trường bắt buộc/đổi enum, nên vẫn tương thích cấu trúc cũ; chỉ làm rõ ý nghĩa nhãn và tập chunk. Bộ mẫu được đồng bộ từ LD_001 đã audit.

### Các file thay đổi trong lần audit

- Ba module dữ liệu nguồn; JSON benchmark, JSON mẫu, schema và generator trong `tests/benchmarks/`.
- `tests/benchmarks/legal_review.json` và `tests/benchmarks/audit_benchmark_150.py` (mới).
- `data_pipeline/utils/benchmark_schema_validator.py`, `data_pipeline/utils/benchmark_legal_audit.py` (mới).
- `tests/test_benchmark_schema.py` (giữ các assertion cũ, bổ sung kiểm tra nguồn/thời gian/review/tái lập).
- Báo cáo này, bảng JSON audit, log validation; cập nhật ý nghĩa trạng thái trong `docs/benchmark_schema_design.md` và bỏ tuyên bố chứng nhận 100% ở Task 5.2 trong `TODO.md`.

Không thay file metadata pháp luật, corpus raw/parsed/chunks hoặc nhập dữ liệu vào dịch vụ bên ngoài.
