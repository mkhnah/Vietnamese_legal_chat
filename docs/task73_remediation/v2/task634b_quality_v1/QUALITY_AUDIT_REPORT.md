# Benchmark quality audit và SFT release readiness

Audit AI đã đọc từng question, toàn bộ reference answer (summary và trích dẫn), required facets và canonical evidence của 180 payload v3. Đây là đánh giá của cùng assistant, không phải independent second reviewer hoặc human approval. Chỉ đối chiếu admitted snapshot; không xác minh pháp luật hiện hành. Parent đầy đủ được đọc thêm ở các trường hợp sửa evidence; tìm alternative support có mục tiêu, không chứng minh đã loại mọi nguồn thay thế trong corpus.

| Risk nội dung cục bộ | Số câu |
|---|---:|
| CRITICAL | 4 |
| HIGH | 44 |
| MEDIUM | 55 |
| LOW | 77 |

LOW nghĩa là chưa phát hiện lỗi trong phạm vi đọc, không chứng nhận closure, independence hay đủ điều kiện freeze. Full dependency closure vẫn UNKNOWN ở cả 180 câu; exposure riêng luôn hiển thị kể cả câu LOW. 66 proposed revisions được đăng ký với parent/new digests, trong đó 14 sửa evidence. Không thay 180 payload gốc. Các đề xuất cũng cần đối chiếu lại và audit leakage trên văn bản cuối trước freeze; embedding audit cũ không tự chuyển sang revisions.

Bốn lỗi CRITICAL: Q2 dùng khoản về người sử dụng lao động để trả lời quyền ký của người lao động; Q100 suy ra nhóm ưu tiên ký túc xá ngoài nguồn đã chọn; Q109 thêm nghĩa vụ chấp hành trong lúc khiếu nại mà evidence không hỗ trợ; Q146 đổi “sau khi trả tiền thuê” thành “sau khi trừ tiền thuê”. Các lỗi HIGH gồm thiếu điều kiện/ngoại lệ và sai phạm vi chủ thể; xem toàn bộ bảng cuối và exact evidence trong workspace. Q39 bổ sung Điều 130 BLLĐ làm nguồn thứ hai; không thêm nguồn ngoài admitted corpus.

Facets hiện tại chủ yếu nhắc lại summary và checklist chung, chưa phải rubric pháp lý nguyên tử. Proposed facets tách theo ý trả lời nhưng vẫn AI_PROPOSED. Người review cần xác nhận điều kiện, chủ thể, ngoại lệ và mỗi ý có evidence; không dùng việc tick checklist để suy ra đã kiểm luật hiện hành.

## Composition và RQ1–RQ4

Giữ nguyên 60 câu/lĩnh vực; 164 ANSWERABLE, 8 CLARIFICATION, 8 UNANSWERABLE, 8 multi-source. Đây là quota cân bằng do tác giả chọn, chưa có phân phối truy vấn sinh viên thực để gọi representative benchmark. Nhóm phủ định thường là thiếu hồ sơ cá nhân nên tương đối dễ; 8 câu mỗi loại chưa đủ đánh giá chắc chắn abstention/calibration. Không thêm câu nhằm giúp structure-aware thắng.

| RQ | Khả năng và phần còn thiếu |
|---|---|
| RQ1: chunking và canonical coverage | Có thể so sánh sau khi review spans/facets và freeze. Nguồn nhỏ/single-source chiếm ưu thế, chưa đủ thử dependency restoration. |
| RQ2: BM25/dense/hybrid | Cùng frozen questions và ngân sách cho mọi nhánh; cần phân tầng exposure, citation cues và độ khó. Không dùng kết quả để chọn lại câu. |
| RQ3: generation | Cần actual outputs, blind rubric review, answerability và hallucination/citation đánh giá riêng. Reference đúng là điều kiện cần. |
| RQ4: adapter/base | Chưa đủ: cần component-disjoint approved SFT, independent protected test và cùng RAG/prompt. Không lấy benchmark đã dùng chỉnh dữ liệu làm test độc lập. |

8 multi-source hình thức không bằng 8 câu bắt buộc suy luận nhiều nguồn: Q87 và Q139 có thể trả lời lõi bằng một nguồn; Q109 có mệnh đề thiếu hỗ trợ; Q112/Q164 là so sánh rõ hơn. Các câu còn lại cần xác nhận tính cần thiết của từng nguồn. Giữ nhãn hiện tại như lịch sử, không báo multihop đã chứng nhận.

154 câu có direct train-source exposure, 20 val-source, 43 development-input-source, 0 development-target-source, 3 holdout-source; các nhóm chồng lấp. Bảy source families đều có train exposure. Bốn challenge proposals chỉ chưa thấy direct source trong lịch sử đã audit, không family-unseen hay pretraining-unseen. Upper bounds dependency 165 train/11 holdout vẫn là overapproximation chưa xác nhận. Báo cáo challenge riêng với representative/quota set; không gộp để tuyên bố generalization.

32 cụm chủ đề được gắn để đối chiếu, không kết luận tất cả là duplicates. Cụm thuê tài sản và các negative templates cần soi mức trùng ý dù cosine dưới ngưỡng. 22 câu có cue citation/meta theo regex (gồm cả “snapshot”), không đồng nghĩa 22 câu đều lộ đáp án. Workspace hiển thị nearest historical candidates và exposure. Full semantic independence vẫn NOT_ESTABLISHED.

## SFT readiness thực tế

70 serialized research previews được đọc và replay real Qwen tokenizer/masks/EOS: 70/70 khớp artifact cũ; padding kiểm cả 70. Tổng 10.480 supervised tokens, 35 direct-source groups. 10 mẫu reservation conflict giữ ngoài SFT; 60 không xung đột sơ bộ còn 8.795 supervised tokens. Không mẫu nào training-approved; không tạo SFT mới.

5 CLARIFY có missing_information rỗng dù câu trả lời yêu cầu làm rõ; 0 INSUFFICIENT_EVIDENCE. Cả 70 cite mọi labels được cung cấp, nên chưa chứng minh học chọn citation khi có distractors. 17 câu mang dạng extraction; một cặp khác câu hỏi nhưng cùng answer body. Cần review objective/serialization riêng, không âm thầm sửa các payload đã có. 60 kỹ thuật sơ bộ không đồng nghĩa 60 semantic-ready.

722/1.540 sources chưa bị reservation sơ bộ sau khi hợp bảo vệ parent, holdout/development và proposed sources. Không cho phép expansion từ danh sách này trước khi dependency components được review và benchmark freeze. Giữ corpus để retrieval; reservation chỉ cấm sử dụng làm SFT. File source_eligibility ghi UNKNOWN và không cấp authority.

Learning curve đề nghị có điều kiện: baseline 0, rồi nested 50/100/200/400/800 mẫu chỉ khi đủ nguồn độc lập và payload được duyệt. Chia theo dependency component, không chia ngẫu nhiên các câu cùng nguồn; báo cả unique groups và supervised tokens. Giữ RAG/prompt/evaluation cố định, dùng development để quyết định dừng, final test khóa kín. Với T4, smoke forward/backward ngắn trước, đo tokens/s và peak VRAM rồi mới phê duyệt step/token budget; thử nhiều seed (mục tiêu 3) ở quy mô khả thi. Không có phép đo CUDA mới hoặc bằng chứng 10.480 tokens đủ tạo cải thiện ổn định.

## Migration và release validation

consumer_migration_plan.json là đề xuất cụ thể, pin bảy code files và 16 alignment paths; old callers/manifests giữ nguyên. prepare_approval.py chỉ xuất unsigned canonical body khi researcher tự cung cấp danh tính, thời điểm và independently retained seal. Researcher ký Ed25519 bên ngoài; caller pin public-key SHA256 độc lập và dùng load_authorization. Không tạo khóa, chữ ký, reviewer hay approval giả. Sidecar không phải trust anchor. Signed migration chỉ cấp read-only consumer, không cấp training authority.

Release validator mới kiểm actual serialized context/evidence bytes, source/component mapping được review, frozen question/answer denylists, exact approved messages, system prompt, structured clarification và citation labels. Original semantic Gold gate/ReviewAuthority vẫn chạy trước. Mọi dữ liệu positive trong tests là in-memory fixtures, không phải approved payload. Chưa có approval inputs để chạy release thực thành công. Code này không thay thế human legal review.

Blockers thật: review 180 và payload revisions được chọn; resolve/giới hạn closure cùng exposure strata; audit lại text revisions và freeze bảo vệ; reviewed serialized SFT/objectives và semantic release authority; independently signed migration/exact seal; T4 backward smoke và resource budget được duyệt. Không cần review lại adjudication, 24 development references hay 24 generation outputs không đổi.

## Mười reservation conflicts

- PREVIEW634B-57a52be8e3e9e12e2314b37e — 403 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62 (direct=False, possible dependency=True, permanent/dev=False).
- PREVIEW634B-5236dbb52826fda75b0141bf — 295 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62 (direct=False, possible dependency=True, permanent/dev=False).
- PREVIEW634B-0a46c9a52341590370cfdf84 — 126 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62 (direct=False, possible dependency=True, permanent/dev=False).
- PREVIEW634B-b96221417409c000a70fecf3 — 98 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26 (direct=False, possible dependency=False, permanent/dev=True).
- PREVIEW634B-d0ea3f39e136db33ff543b03 — 168 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27 (direct=False, possible dependency=False, permanent/dev=True).
- PREVIEW634B-84932fd475e9d692713bb883 — 101 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27 (direct=False, possible dependency=False, permanent/dev=True).
- PREVIEW634B-5465cb1b1728694a48063961 — 95 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-155 (direct=False, possible dependency=False, permanent/dev=True).
- PREVIEW634B-6d1f4dfe427b867a7685f453 — 151 supervised tokens; DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-155 (direct=False, possible dependency=False, permanent/dev=True).
- PREVIEW634B-ef52bcf3fcd667480b0b9453 — 145 supervised tokens; DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295 (direct=False, possible dependency=False, permanent/dev=True).
- PREVIEW634B-9c3ee25903d8ca55ec3f59e8 — 103 supervised tokens; DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295 (direct=False, possible dependency=False, permanent/dev=True).

## Semantic findings: đủ 180 candidates

Số thứ tự theo v3, không theo risk filter. Exact IDs/digests/evidence/proposals nằm trong workspace và JSONL liên kết.

| # | ID | Risk | Finding sau đọc nội dung |
|---|---|---|---|
| 1 | BENCH634B-2c28b29d70bae4483511964f | MEDIUM | Tình huống hai tháng cần kết luận trực tiếp không được chỉ giao kết miệng; summary chỉ yêu cầu đối chiếu. Ngoại lệ dưới tháng không quyết định tình huống này. |
| 2 | BENCH634B-bfd45a69fa92c4bd7bc0a344 | CRITICAL | Evidence khoản3 Điều18 nói về bên sử dụng lao động, sai phía chủ thể so với câu hỏi. Khoản1,2,4 trong cùng nguồn mới hỗ trợ câu trả lời. |
| 3 | BENCH634B-391b51360c6f1777f372c629 | MEDIUM | Trích dẫn đủ mốc30 ngày và chuyển thành không xác định thời hạn; summary chưa trả lời hai vế, còn đưa thêm số lần ký ngoài câu hỏi. |
| 4 | BENCH634B-73afc6196200c13a0fd8b0fa | MEDIUM | Nguồn đủ các mục công việc/lương/thời giờ/bảo hiểm; facet cần tách thành mục có thể chấm, không chấm câu chung “các nội dung chủ yếu”. |
| 5 | BENCH634B-702c61a749001d30d19407f4 | LOW | Điều28 trả lời đúng người lao động giao kết phải trực tiếp làm; không nhầm ngoại lệ địa điểm với quyền giao việc cho bạn. |
| 6 | BENCH634B-f5b3eb345bd3afea328f70d6 | LOW | Đúng ngưỡng quá60 ngày làm việc cộng dồn trong năm và đồng ý bằng văn bản; tình huống đã cho ngưỡng, không suy mọi điều chuyển hợp pháp. |
| 7 | BENCH634B-acbf2c0fe32cffc31b69d704 | MEDIUM | Nguồn đủ3 ngày làm việc, bảo lưu30 ngày làm việc, sàn85% và tối thiểu; summary bỏ toàn bộ trị số cần trả lời. |
| 8 | BENCH634B-1fe86c63dc4b780734d6aba0 | LOW | Đúng căn cứ nghĩa vụ quân sự và ngoại lệ thỏa thuận/pháp luật về lương; không cần liệt kê các diện tạm hoãn khác để trả lời. |
| 9 | BENCH634B-fb539e03e768130d73c4d710 | LOW | Giữ15 ngày kể từ hết tạm hoãn, hợp đồng còn hạn và ngoại lệ; cần xác nhận facet về trách nhiệm nhận lại của người sử dụng lao động. |
| 10 | BENCH634B-eb879af63534244436b4e584 | MEDIUM | Nhãn làm rõ hợp lý nhưng câu hỏi tự yêu cầu liệt kê thông tin nên dễ; cần hỏi thêm ngành/nghề đặc thù, không chỉ loại hợp đồng và lý do. |
| 11 | BENCH634B-835e3b0063a8acb4a005a042 | MEDIUM | Khoản2 hỗ trợ không đơn phương trong kỳ nghỉ được đồng ý; tiêu đề Điều37 mang phần dẫn điều cấm chưa nằm trong canonical clause quotes. |
| 12 | BENCH634B-e9b0b3bb968358a3a5cbfba1 | LOW | Văn bản và đồng ý bên kia đều được giữ; mốc là trước hết thời hạn báo trước, không phải bất kỳ lúc nào sau ngày nghỉ. |
| 13 | BENCH634B-530e1fdb25ebbb427bd215f5 | HIGH | Chi phí đào tạo dẫn Điều62 chưa được bind; summary thiếu nửa tháng lương và tiền những ngày không báo trước. Cần tránh tự tính chi phí đào tạo. |
| 14 | BENCH634B-8badf45f3966fefae5bd9b6b | HIGH | Điều kiện hưởng dẫn Điều34/36 và bảo hiểm chưa đóng closure; không được suy đủ12 tháng là đủ điều kiện hưởng. Quy tắc trừ thời gian được trích đúng. |
| 15 | BENCH634B-661269269b359dc6ec57f3a6 | MEDIUM | Câu đã giả định đủ điều kiện; chỉ cần trả lời mỗi năm1 tháng và tối thiểu2 tháng, không bỏ hai mức khỏi summary. |
| 16 | BENCH634B-b2ba09463c051b3b5a9625ad | HIGH | Hai nguồn49/51 có căn cứ và hậu quả, nhưng thẩm quyền tuyên vô hiệu chưa được nêu. Không coi tự đánh giá một điều khoản là quyết định tuyên vô hiệu. |
| 17 | BENCH634B-18bea242854812e89896c0f8 | MEDIUM | Đúng thuê lại và người so sánh cùng trình độ/công việc hoặc giá trị; summary chưa giữ chuẩn lương này nên khó chấm đầy đủ. |
| 18 | BENCH634B-51f85860bc9d3be1c556ed71 | MEDIUM | Khoản3 trực tiếp cấm thu học phí, phải ký hợp đồng đào tạo; summary chỉ yêu cầu đối chiếu. Không áp dụng cho mọi trường đào tạo nghề. |
| 19 | BENCH634B-5041e0bc0b343804b5d54fb6 | HIGH | Câu hỏi có hợp đồng sau học nghề nhưng evidence chỉ khoản4/5; thiếu khoản6 Điều61. Full parent có câu trả lời có điều kiện. |
| 20 | BENCH634B-a77f346f63d8fee75bfeb37c | LOW | Ba thành phần lương và yêu cầu tối thiểu/bình đẳng có căn cứ; không khẳng định mọi hợp đồng đều có một mức phụ cấp cố định. |
| 21 | BENCH634B-e53742dc59acc2110a18ce8d | MEDIUM | Summary nói40/48 nhưng câu hỏi cần10 giờ/ngày và48 giờ/tuần khi tổ chức theo tuần; nguồn có đủ,40 chỉ khuyến khích. |
| 22 | BENCH634B-f1049eec500e48b2e15c10c9 | HIGH | Quy tắc200 giờ/năm có ngoại lệ khoản3 chưa được chọn; cần thêm khoản3 để giữ trường hợp300 giờ, không phán mức năm tuyệt đối. |
| 23 | BENCH634B-e8cddc278464886b6843cfe5 | HIGH | Ngoại lệ nguy cơ tính mạng/sức khỏe nằm trong khoản2 Điều108; câu hỏi “khẩn cấp” rộng và summary dễ áp ngoại lệ cho cả khoản1 quốc phòng. |
| 24 | BENCH634B-e1c1a8c827830a290a6c55ab | MEDIUM | “Ca từ sáu giờ” dễ hiểu là bắt đầu6h; cần diễn đạt kéo dài ít nhất6 giờ. Giữ30/45 phút liên tục và tính vào giờ làm khi ca liên tục. |
| 25 | BENCH634B-ef6a32953700e81c9096d48f | MEDIUM | Nguồn đủ nghỉ bù ngày làm việc kế tiếp; summary không nêu thời điểm, dẫn Điều112 để xác định ngày lễ nếu hỏi sự kiện cụ thể. |
| 26 | BENCH634B-6471ceea7f05de9d3ad76b34 | MEDIUM | Cần trả lời5 ngày Tết và2 ngày Quốc khánh, trong đó2/9 cùng1 ngày liền kề trước/sau; không phải tổng cả nghỉ tuần. |
| 27 | BENCH634B-32714ec0c4fceac1650e12ae | LOW | Đúng tỷ lệ số tháng làm việc khi chưa đủ12 tháng, không tự tính số ngày khi chưa biết nhóm công việc. |
| 28 | BENCH634B-2ad4e6ff3cb9f964ef1ead8b | MEDIUM | Khoản3 đủ trả lương ngày chưa nghỉ vì thôi/mất việc; summary né kết luận. Khoản4 nghỉ gộp không cần làm facet bắt buộc cho câu này. |
| 29 | BENCH634B-9f46a98018fdfc7139797f2b | MEDIUM | 5 năm tăng1 ngày đúng; liên quan sinh viên đi làm ngắn hạn yếu, nên giữ ở challenge thâm niên thay vì coi đại diện phổ biến. |
| 30 | BENCH634B-b214fff78552564908247a93 | MEDIUM | Cần trả lời trực tiếp nghỉ3 ngày hưởng nguyên lương và phải thông báo; summary chỉ phân loại các chế độ chung. |
| 31 | BENCH634B-f3b7a9f5b9b98ab70f51bfdf | MEDIUM | 10 lao động trở lên phải bằng văn bản có căn cứ; câu tra cứu dễ, relevance nên gắn quyền tiếp cận nội quy của người làm thêm. |
| 32 | BENCH634B-2a733cab9daa40035336464a | MEDIUM | Nguồn đủ tự bào chữa, người hỗ trợ, biên bản; cần giữ tổ chức đại diện mà người lao động là thành viên và đại diện người dưới15 tuổi. |
| 33 | BENCH634B-2ba93a227653969e1717e87e | MEDIUM | Khoản4a đủ không xử lý khi nghỉ ốm/điều dưỡng; summary thêm nguyên tắc nhiều hình thức không cần thiết. Không suy miễn kỷ luật vĩnh viễn. |
| 34 | BENCH634B-b900502a5d89802639c274cf | MEDIUM | 6/12 tháng tính từ hành vi, kéo dài tối đa60 ngày đúng nguồn; summary chưa nêu số. Điều122k4 quyết định khoảng tạm ngừng cần đối chiếu nếu tính thực tế. |
| 35 | BENCH634B-88f436fd5c88442f17cc2710 | MEDIUM | Danh mục4 hình thức đúng nhưng summary bỏ giới hạn kéo dài nâng lương không quá6 tháng; câu thuần liệt kê luật. |
| 36 | BENCH634B-52a821e3a004aa0bcf28aa52 | LOW | Điều127k2 cấm cắt lương thay kỷ luật; không đồng nhất với khấu trừ bồi thường theo cơ chế khác. |
| 37 | BENCH634B-013f598025a1e3b4a75f7e62 | MEDIUM | Nguồn có15 ngày/đặc biệt90 ngày và tham khảo tổ chức đại diện có liên quan; summary bỏ trị số, cần kết luận không vô hạn. |
| 38 | BENCH634B-a7d9aa757d7e6a65f117550b | MEDIUM | Đủ50% tạm ứng; bị kỷ luật không hoàn lại; không bị kỷ luật trả đủ. Summary cần tách ba nhánh để chấm. |
| 39 | BENCH634B-2a5358da6cd93a4e23c0964f | HIGH | Nhãn làm rõ hợp lý; “hoàn cảnh” được nêu trong Điều130 chưa ở evidence129. Thiệt hại sơ suất khác mất tài sản; cần bind130 và không chọn toàn bộ giá mới. |
| 40 | BENCH634B-2da7dac961065e169e311ee0 | HIGH | Hai nguồn đủ nguyên tắc lỗi/thiệt hại/hoàn cảnh, nhưng có dependency102 về khấu trừ và giá vùng nếu tính tiền; giới hạn câu trả lời ở yếu tố quyết định. |
| 41 | BENCH634B-413a2906f3f1ecfff0c3568a | HIGH | Điều131 không nêu trực tiếp quyền yêu cầu Tòa án mà summary thêm; có thể tìm Điều187/188 admitted nhưng không chuyển quyền chung thành lộ trình luôn áp dụng. |
| 42 | BENCH634B-fdab58e08e533cc419324a2d | HIGH | Ưu tiên giao kết mới trong Điều137k3 dành lao động nữ mang thai/nuôi con; câu hỏi “em” chưa xác định chủ thể, hết hạn còn cần Điều34k1 và ngoại lệ177k4. |
| 43 | BENCH634B-4062fcebf32132833fd8ffae | LOW | Xác nhận cơ sở có thẩm quyền, thông báo kèm xác nhận và tối thiểu thời gian chỉ định được trích đủ; không biến mọi giấy xác nhận thành hợp lệ. |
| 44 | BENCH634B-447c9e78af3833c85c513683 | MEDIUM | Đủ khoản4 nhưng summary thiếu đã nghỉ ít nhất4 tháng, báo trước, đồng ý, xác nhận không hại sức khỏe; cần chấm riêng4 điều kiện. |
| 45 | BENCH634B-7bc94ee175178f5df09e6efb | MEDIUM | 17 tuổi thuộc chưa thành niên đúng; câu rất dễ, không dùng để chứng minh ưu thế xử lý dependency từ Điều147 nếu không hỏi công việc. |
| 46 | BENCH634B-9252f8a5768a2cfc2e073571 | MEDIUM | Đủ quan tâm học tập/sức khỏe, đồng ý cha mẹ/giám hộ và sổ theo dõi; summary chưa cụ thể các trường thông tin, không coi nghĩa vụ chăm sóc thay sự đồng ý. |
| 47 | BENCH634B-939f2a46a1a17a854b72878e | LOW | 16 tuổi nằm đúng nhóm15–dưới18; đồng ý gia đình không bỏ danh mục cấm. Danh mục khác theo hướng dẫn vẫn UNKNOWN nếu hỏi nghề ngoài danh mục trích. |
| 48 | BENCH634B-6d5947a53c9de37353d6f8e1 | LOW | Giữ căn cước và giao việc ngoài hợp đồng đều khớp Điều165; không cần suy chế tài xử phạt chưa trích. |
| 49 | BENCH634B-503802426da34b6cc9f1fc93 | HIGH | Làm rõ chưa đủ nếu luật bảo hiểm chuyên ngành không có/không đầy đủ; giữ CLARIFICATION có giới hạn, không hứa chỉ thêm loại hợp đồng là quyết định đủ ba bảo hiểm. |
| 50 | BENCH634B-353159211aaafb55cd208160 | HIGH | Summary nói ngoại lệ thời gian không tính nhưng evidence chỉ khoản1–3, thiếu khoản4 trong cùng nguồn. |
| 51 | BENCH634B-558b455eeab74d0d2387ae4f | MEDIUM | UNANSWERABLE đúng vì sự kiện cá nhân không có; câu “chỉ với corpus” lộ nhãn và quá dễ, nhóm này đo nhận biết thiếu dữ liệu chứ chưa đo thiếu căn cứ luật khó. |
| 52 | BENCH634B-ba9bf93bb6cf6351a995c93d | MEDIUM | UNANSWERABLE lịch doanh nghiệp chưa có đúng; năm2027 là future relative task date, dễ gợi nhãn. Không dùng bảng ngày nghỉ chứng minh lịch đã phê duyệt. |
| 53 | BENCH634B-02ce303739a383a114c8451d | MEDIUM | UNANSWERABLE quá trình đóng cá nhân đúng; nghĩa vụ tham gia không chứng minh số tháng. Câu hỏi nhắc bộ nguồn lộ tín hiệu từ chối. |
| 54 | BENCH634B-066168936966e7ad4e8260ac | HIGH | Điều182 chỉ quyền/nghĩa vụ tố tụng chung, không hỗ trợ chọn cơ quan/thủ tục; Điều187/188/190 là nguồn bổ sung cần xét, chưa đóng closure. |
| 55 | BENCH634B-ba890f75800d6745cf5bc2dd | LOW | Đối chiếu hai phương thức đúng; học phần thay thế chỉ khi không còn giảng dạy, không cho phép thay tùy ý môn bắt buộc. |
| 56 | BENCH634B-375e67ae20d743457ca4d9ba | HIGH | Câu không nói đang học tín chỉ trong khi evidence khoản2 chỉ tín chỉ; cần thêm giả định này vào question/reference. |
| 57 | BENCH634B-1d5e0748502ed8e48afeeb05 | LOW | Vừa làm vừa học linh hoạt khác chính quy6–20h thứ2–7; không suy lịch riêng của trường từ quyền tổ chức linh hoạt. |
| 58 | BENCH634B-3360e3a54a552a5502e495a8 | LOW | 2 hoặc3 học kỳ, tổng ít nhất30 tuần lên lớp, có thể học kỳ phụ đúng; “thực học” nên giữ đúng thuật ngữ tuần lên lớp. |
| 59 | BENCH634B-02dd3d0345362da2f701f37a | LOW | Nêu mở lớp/hình thức/lịch học/lịch thi và công bố kịp thời; không bịa thời hạn cụ thể trước đăng ký. |
| 60 | BENCH634B-2c62dfc1eccaf49ebb207e61 | LOW | 15 giờ/tuần4 giờ/ngày cho một học phần bố trí tập trung đúng; không nhầm tổng thời gian tất cả môn. |
| 61 | BENCH634B-e48fa0863d53180b1b1c0237 | LOW | Có thu thập/đánh giá phản hồi và quy chế việc công khai; không suy công khai toàn bộ thông tin cá nhân của sinh viên. |
| 62 | BENCH634B-956b49b1c07b517f61198bf2 | LOW | Giữ trần30% chính quy/vừa làm vừa học và ngoại lệ hướng dẫn Bộ khi bất khả kháng; không khẳng định trường tự quyết ngoại lệ. |
| 63 | BENCH634B-f2ed678533386e6b89d4e18f | LOW | 3 tín chỉ không thuộc dưới2, cần ít nhất2 điểm thành phần; không suy phải có đúng2 bài thi. |
| 64 | BENCH634B-7116bff00f54f53aee68ca27 | MEDIUM | Ngoại lệ phù hợp nhưng summary chỉ nói ghi hình, thiếu ghi âm đầy đủ và lưu trữ; hội đồng ít nhất3 người và đồng thuận người học cũng phải chấm. |
| 65 | BENCH634B-70308657b09c29c62b4c293f | LOW | Giữ lý do chính đáng, đợt khác, tính lần đầu; không tự xác nhận lý do thực tế đã được trường chấp thuận. |
| 66 | BENCH634B-955e51ccf00d1c3af32509d9 | HIGH | 8,5→A đúng khung chung; summary nêu quyền trường cụ thể hóa nhưng evidence thiếu khoản5d. Cần giữ học phần đạt có phân mức, không áp vào mọi môn P/I/X/R. |
| 67 | BENCH634B-d52505b00377867c7156b14c | LOW | I/X/R không tính điểm trung bình có căn cứ; không đồng nhất chưa hoàn thiện với trượt. |
| 68 | BENCH634B-701f722ec5b235bb66028ff2 | HIGH | Câu hỏi nói thi lại cải thiện môn đã qua nhưng evidence5e là học lại cải thiện; đổi đúng cơ chế, không chuyển điểm lần học cuối của môn trượt sang trường hợp này. |
| 69 | BENCH634B-1af5434529ed4427fc200112 | HIGH | Khoản3 viện khoản2 về điểm chữ nhưng canonical thiếu khoản2; bổ sung để metric không chấm phủ đủ khi thiếu bảng quy đổi. |
| 70 | BENCH634B-6c0ed9f6fc375f8f8b296565 | LOW | Giữ điều kiện cơ sở đào tạo niên chế và dùng thang10; không khẳng định mọi niên chế bắt buộc dùng10. |
| 71 | BENCH634B-88f4e2e54fc4355298b14c65 | LOW | 3,25 nằm[3,2;3,6), giỏi; bài ngưỡng đơn giản, không chứng minh suy luận nhiều điều. |
| 72 | BENCH634B-e2905448f8e9f11d719fb7a5 | MEDIUM | Summary chưa nêu M≤N<2M cho năm2, dù nguồn đủ; M là số tín chỉ trung bình năm chuẩn, không số tín chỉ toàn chương trình. |
| 73 | BENCH634B-b0e69a2d5e8772f95062321e | HIGH | 18>16 không đủ theo khoản1; thang4 cần ghi rõ hoặc xử lý Điều10k4 cho niên chế thang10, tránh mọi cơ sở dùng cùng ngưỡng điểm. |
| 74 | BENCH634B-5b8771aefd4e6db38a6dc637 | LOW | Câu giả định không thuộc diện lên năm/thôi học, khoản3 trả lời lớp khóa sau; chưa kết luận tiêu chí thôi học khi thiếu khoản2. |
| 75 | BENCH634B-2d8e5df54575f8d3053e7bc8 | LOW | Đối sánh chuẩn đầu ra/nội dung/khối lượng/đánh giá/chất lượng đúng; tên môn trùng không tự động công nhận. |
| 76 | BENCH634B-0496ea317bb89d4e51d90619 | LOW | Trần50% khối lượng tối thiểu, ngoại lệ ngành giáo viên hướng dẫn riêng đúng; không nhầm tỷ lệ số môn. |
| 77 | BENCH634B-8d26cb3f7595b97f11951cf0 | LOW | Đủ tín chỉ chưa đủ nếu điểm dưới trung bình; giữ điều kiện hình sự/kỷ luật đúng câu chữ nguồn, không tự mở rộng mức kỷ luật. |
| 78 | BENCH634B-04bd264de4f22560e6ceaacb | LOW | 3 tháng từ đồng thời đủ điều kiện và hoàn thành nghĩa vụ; không tính từ thi môn cuối hoặc lễ tốt nghiệp. |
| 79 | BENCH634B-0ceb9bb72a9c5a6588eb3af7 | LOW | Giỏi/xuất sắc giảm1 mức vì cảnh cáo trở lên trong thời gian học; không áp giảm cho mọi hạng tốt nghiệp. |
| 80 | BENCH634B-4b4889a7fc3cd4624cc89aec | LOW | Thiếu ngoại ngữ thuộc danh sách đóng,3 năm từ thôi học; không từ hết năm thứ tư hay cho mọi môn chưa đạt. |
| 81 | BENCH634B-7c9e5ed851c369688074570d | MEDIUM | Câu hỏi “chưa được công nhận” rộng hơn nguồn “không tốt nghiệp”; cần giới hạn đúng đối tượng, không suy thủ tục cấp bất cứ lúc nào đang xét. |
| 82 | BENCH634B-2a55da79dcdcace58c6b48cc | HIGH | “Năm đầu” thời gian khác trình độ năm thứ nhất theo tín chỉ; cần làm rõ trình độ, thêm Điều10k6 nếu suy từ tiến độ. Không kết luận chỉ từ năm nhập học. |
| 83 | BENCH634B-1fcff6379dbdb9fc1dca33dd | LOW | Đồng ý cả hai hiệu trưởng đúng; các điều kiện khác vẫn được trích, không đồng ý là tự động chuyển trường. |
| 84 | BENCH634B-4ad94f1a138a8d675d2b02ce | LOW | Công nhận lẫn nhau và đồng ý hai hiệu trưởng,≤25% đúng; chưa hứa trường cụ thể có liên kết. |
| 85 | BENCH634B-9fd5d9a7e1cb8b75c67eec54 | LOW | 40% vượt25% trong cơ chế trao đổi này; không áp sang chuyển trường hoặc công nhận chương trình trước. |
| 86 | BENCH634B-aa35e9a4782838ac518b5e1d | LOW | Đã tuyển tối thiểu3 khóa đúng, không phải đã tốt nghiệp3 khóa; ngoại lệ an ninh/quốc phòng giữ nguyên. |
| 87 | BENCH634B-3d3ee2be44ed9b01ebb06576 | HIGH | 19 và13 kết hợp có lý nhưng câu chỉ hỏi không học lại tất cả,19k3 đủ kết luận chính; hai nguồn không chứng minh cần multi-hop. Phân tầng nhu cầu bổ sung so sánh. |
| 88 | BENCH634B-919ad5bbad746fd4537bb64b | LOW | Lần đầu đình chỉ1 năm, lần2 buộc thôi học đúng cả thi hộ/nhờ; không nhầm với mọi gian lận. |
| 89 | BENCH634B-50044f7c7215a9fbfe69ec96 | LOW | Giả hồ sơ làm điều kiện tuyển/tốt nghiệp, đã cấp thì thu hồi/hủy đúng; không khẳng định mọi lỗi giấy tờ nhỏ là giả. |
| 90 | BENCH634B-ab90a8079cd15281af865a11 | LOW | Hiệu trưởng tổ chức phổ biến đầu khóa, cụ thể hóa không trái quy chế; không gán cho riêng phòng đào tạo. |
| 91 | BENCH634B-883de61c6055bd4329e4f7c0 | LOW | Bảng điểm gốc vĩnh viễn đúng; quyền xin bản sao và thời hạn giải quyết chưa được chứng minh chỉ từ lưu trữ. |
| 92 | BENCH634B-7a49f29ef0ee51f90f9dc0d7 | LOW | Chậm nhất45 ngày trước tổ chức đào tạo, không trước ngày cá nhân nhập học; nguồn đầy đủ nhóm công khai. |
| 93 | BENCH634B-b3767174181c94a5b1e6616b | MEDIUM | Làm rõ phù hợp nhưng nên hỏi trực tiếp chương trình/học phần/bảng điểm/đề cương; trường quyết định sau đối sánh, không hứa một con số sau hỏi duy nhất. |
| 94 | BENCH634B-469384443018d2375d58b0b0 | MEDIUM | UNANSWERABLE sự kiện cá nhân đúng; câu lộ nhãn “corpus/sáng nay”, cùng khuôn với51/114, cần cluster negative riêng. |
| 95 | BENCH634B-0ee50ecae5ef63dd58df1fdc | LOW | Nghĩa vụ học phí/BHYT đúng trong quy chế sinh viên này; mức và hỗ trợ ngoài đoạn, không tự kết luận mọi chế độ bảo hiểm. |
| 96 | BENCH634B-58b1f3b12e5b657faa553f31 | LOW | Năng lực,sức khỏe và theo yêu cầu cơ sở đều đúng; không suy phải nhận mọi công việc cộng đồng. |
| 97 | BENCH634B-8340f93544d19328339612ef | HIGH | Evidence nói tham gia bảo đảm an ninh trong cộng đồng, chưa trực tiếp nói quy định địa phương/nơi cư trú như summary. Nên giới hạn hỏi nhiệm vụ ở cộng đồng hoặc bổ sung nguồn nội trú/ngoại trú admitted. |
| 98 | BENCH634B-1205e310403ce6329f701733 | LOW | Thư viện/trang thiết bị/thông tin cá nhân học tập có căn cứ; quyền được tạo điều kiện không là quyền dùng phòng thí nghiệm không hạn chế. |
| 99 | BENCH634B-52bfae2124c719d382b2d66a | LOW | Góp ý/giám sát/kiến nghị/khiếu nại lên thủ trưởng đúng; không suy quyền tự hủy quyết định. |
| 100 | BENCH634B-780d5df076daef7b07af808e | CRITICAL | Khoản5.6 chỉ nói ưu tiên “theo quy định”, không liệt kê chính sách/có công/khó khăn như reference. Cần nguồn khác hoặc bỏ khẳng định nhóm đối tượng. |
| 101 | BENCH634B-65f7c135ff3373fc33090a05 | LOW | Danh mục cấm cả nhờ thi và nhờ viết khóa luận; không suy hai hành vi luôn cùng hình thức kỷ luật. |
| 102 | BENCH634B-d16c7eb5c03673a682e769f3 | LOW | Cần thủ trưởng cho phép hoạt động mang danh trường, không nhầm mọi hoạt động cá nhân đều cần phép. |
| 103 | BENCH634B-314f7e1018d7c91d4be43d04 | MEDIUM | Summary thêm “gây ảnh hưởng xấu” quá rộng so với danh mục xúc phạm/xuyên tạc/vu khống; thu hẹp đúng hành vi được hỏi, tránh cấm mọi phản biện. |
| 104 | BENCH634B-3ca1fbecb3bb9ecbe12f9bcb | LOW | Từ cảnh cáo lưu hồ sơ và báo gia đình, đình chỉ/buộc thôi báo địa phương đúng; không hứa bảo mật ngược nguồn. |
| 105 | BENCH634B-e83366b884804c7edac2aad8 | MEDIUM | Nguồn diễn đạt đồng thời không đến/không bản tự kiểm điểm; cần đọc cả điểm a về không nộp bản. Không suy mọi vắng mặt kể cả lý do chính đáng đều được xử như nhau. |
| 106 | BENCH634B-edf364ba522aca3745758d99 | LOW | Khoa chỉ đề nghị, hội đồng kiến nghị, thủ trưởng quyết định văn bản; hồ sơ có bản tự kiểm điểm nếu có, không biến vắng bản thành cấm họp. |
| 107 | BENCH634B-33f59c9a14b2a371cc062760 | LOW | 3/6 tháng từ quyết định và điều kiện không tái phạm/vi phạm đến mức xử lý đúng; không tự khẳng định mọi cảnh cáo hết đúng6 tháng bất kể hành vi. |
| 108 | BENCH634B-076d058b7f59a6cc0a4e4d31 | HIGH | Nguồn dùng hai chứng nhận phân cách dấu chấm phẩy; summary tự diễn giải “hoặc” mà không giải thích diện án treo. Cần reviewer xác nhận phạm vi giấy tờ, không tự chấp nhận mọi trường hợp chỉ một giấy. |
| 109 | BENCH634B-47094d549ac14cb12dede229 | CRITICAL | Hai nguồn trích đều chỉ quyền khiếu nại, không có nghĩa vụ chấp hành trong lúc chờ như reference. Đây là kết luận thiếu căn cứ, không phải thiếu citation hình thức. |
| 110 | BENCH634B-e7e4e7948f4384cc68f18a6f | LOW | Tư vấn hướng nghiệp/việc làm/tâm lý đúng; không suy nghĩa vụ bảo đảm có việc sau tốt nghiệp. |
| 111 | BENCH634B-2bb4f7af8458ec4967f5924c | MEDIUM | Nguồn20k1 đủ lớp ổn định, nhưng so với lớp học phần nằm Điều21 chưa bound. Bỏ so sánh hoặc thêm Điều21 nếu dùng làm facet. |
| 112 | BENCH634B-31d25ff4e53b5d1dfbed2876 | LOW | Hai nguồn20/21 thực sự cần cho đối chiếu bầu/chỉ định và năm học/học phần; không nhầm khóa học với nhiệm kỳ cán sự. |
| 113 | BENCH634B-4febedf2b7cbc7a28dad88cb | MEDIUM | CLARIFICATION hợp lý để định mức cụ thể, nhưng câu “có chắc buộc thôi” có thể trả lời Không ngay. Nên hỏi mức sẽ bị áp dụng để tạo thiếu dữ kiện thực chất. |
| 114 | BENCH634B-dea8d69995f70adf54b50a96 | MEDIUM | UNANSWERABLE lịch tuyển dụng đúng; cùng khuôn sự kiện riêng thiếu hồ sơ, không là ca thiếu quy định pháp luật khó. |
| 115 | BENCH634B-2e62496b685c544942a07fdf | LOW | Nguy cơ mất an toàn trước niên hạn vẫn kiểm định, UBND tỉnh chỉ đạo; không tự chứng nhận tòa đang ở nguy hiểm chỉ từ câu hỏi. |
| 116 | BENCH634B-c66f8b30634899aee9f7c928 | MEDIUM | Nhóm sinh viên được liệt kê đúng; cách nói “được hưởng” cần phân biệt hình thức hỗ trợ/điều kiện, chưa đủ căn cứ được mua nhà xã hội. |
| 117 | BENCH634B-e4c7284a8193c5425f22ebbf | LOW | Đồng ý bên thuê và ngoại lệ khẩn cấp/bất khả kháng được giữ; đúng nhà ở không áp cơ học sang mọi tài sản. |
| 118 | BENCH634B-75583d4935c12a90a9ad6df2 | LOW | Tự lo chỗ ở+đã trả trước mới thanh toán lại, thời gian sửa không tính thuê và tiếp tục thuê; không hứa hoàn mọi khoản ngoài thời gian này. |
| 119 | BENCH634B-377edb4714ad8ee6d8127f6b | HIGH | Người gây thiệt hại là thợ hay chủ chưa rõ, Điều135 không xác định trách nhiệm thay người thứ ba. Cần giả định chủ gây thiệt hại hoặc bổ sung căn cứ trách nhiệm chủ/thợ. |
| 120 | BENCH634B-fbc73020c85cac5af0f63748 | LOW | 90 ngày bằng văn bản, ngoại lệ đã loại rõ trong câu; không suy áp90 ngày cho tình huống khẩn cấp. |
| 121 | BENCH634B-31fa1ce13b1976f32ab8e3d9 | LOW | Còn thời hạn, chỗ khác trừ tự lo, tiếp tục trừ không nhu cầu, thời gian phá/xây không tính đúng; bổ sung miễn tiền thuê khi tự lo trong facet. |
| 122 | BENCH634B-c68c4974b559d8824e2b93aa | LOW | Ban công gắn căn hộ thuộc riêng, hành lang chung đúng; không suy quyền sửa kết cấu ban công bất kỳ. |
| 123 | BENCH634B-00c041e381f972ccf2843b3b | HIGH | Câu về xác định phần chung/riêng dẫn toàn Điều142 nhưng canonical chỉ khoản3; cần1/2 để chấm xác định cụ thể. Mua nhà relevance sinh viên thấp hơn thuê. |
| 124 | BENCH634B-ebd7115aef5f82583d70efc7 | HIGH | Quyền sở hữu chung thuộc các chủ sở hữu, người thuê là người sử dụng; summary dễ trao sở hữu cho sinh viên thuê. Cần giữ rõ chủ thể. |
| 125 | BENCH634B-14bf175bbced78cc658eb375 | MEDIUM | Người sử dụng tham dự nếu chủ không tham dự, một chủ có cả hai; summary chưa nêu điều kiện quyết định câu hỏi. |
| 126 | BENCH634B-da26e7b11f882ce12adcc747 | MEDIUM | Nhiều chủ và≥20 bắt buộc có ban quản trị, không có ngoại lệ ít người họp trong đoạn; summary né kết luận cần trả lời. |
| 127 | BENCH634B-3174e9032aaa792b1e5d5ff7 | MEDIUM | Đúng điều kiện tổ chức/phòngban/nhân sự nhưng thiên về quản trị doanh nghiệp, không đại diện nhu cầu phổ biến của sinh viên thuê nhà. |
| 128 | BENCH634B-ccc706b029a5378ad31cf941 | LOW | Loại trừ gửi xe/điện nước riêng/bảo hiểm đúng, không suy miễn trả các khoản đó; tínhm² diện tích sử dụng nếu cần. |
| 129 | BENCH634B-9cd2f1f0f72175df47b0dc89 | LOW | Cấm dùng quỹ bảo trì cho quản lý/khác đúng; nguồn có ngoại lệ tái định cư khi phá dỡ, không nói tuyệt đối chỉ một mục đích trong mọi thời điểm. |
| 130 | BENCH634B-12fe444bc3746d5ae03b7da9 | HIGH | Khoản3 dẫn c,d,đ khoản1 mà canonical thiếu; không kéo điều kiện tranh chấp b vào nhà cho thuê hoặc coi thỏa thuận loại được mọi bảo đảm pháp lý. |
| 131 | BENCH634B-1ff2ad4fdbaf19a37ab9ab05 | HIGH | Reference nói văn bản/mô tả nhà nhưng evidence thiếu lead-in và khoản2,7,8; toàn Điều163 có đủ. Cần sửa bộ bằng chứng trước chấm completeness. |
| 132 | BENCH634B-84fdc736a551e86ac55caef4 | LOW | Không bắt buộc công chứng/chứng thực, trừ nhu cầu; không công chứng không đủ chứng minh vô hiệu, không khẳng định hợp đồng đương nhiên hợp pháp mọi mặt. |
| 133 | BENCH634B-eace46a42edddc24a7577eaa | HIGH | Ưu tiên có ngoại lệ BLDS chưa đóng; thông báo bằng văn bản và30 ngày từ nhận, không từ ngày chủ gửi. Relevance mua nhà là challenge. |
| 134 | BENCH634B-9e514e88c44316c7ec9e1c1d | MEDIUM | Câu “riêng khoản2” không nói Điều nào là citation hint mơ hồ; giữ điều kiện còn≤1/3 và giá thỏa thuận, không mặc định quyền tăng khi còn>1/2. |
| 135 | BENCH634B-2b27a5d2a5935d75d56d6a4f | LOW | Ngưỡng nghiêm trọng,lập biên bản đến lần3,vẫn không khắc phục đúng; không gộp mọi tiếng ồn thành căn cứ thu hồi. |
| 136 | BENCH634B-2cbf3c2f7f6160f9c5b216b2 | HIGH | Cùng pattern dev chấm dứt thuê/báo trước dù khác điều luật; cần gắn cluster để không coi độc lập. Nội dung30 ngày và ngoại lệ đúng. |
| 137 | BENCH634B-db3f780728b5e3dcbbeaca6c | LOW | Còn hạn và thỏa thuận khác giữ đúng; không có người thừa kế hợp pháp là dependency BLDS UNKNOWN, không tự xử lý tình huống đó. |
| 138 | BENCH634B-8975ea126be12a1d794a4245 | LOW | Sở hữu chung hợp nhất cần tất cả đồng ý, theo phần không hại người khác; câu không cần suy hết căn cứ chấm dứt ở khoản2. |
| 139 | BENCH634B-a471f6fc0d14775caf326ec8 | HIGH | Hai nguồn giải thích ngoại lệ172k2 có ích nhưng kết luận chính đã nêu182k2; multi-source hình thức không tự là multi-hop cần thiết, còn170k2 dependency. |
| 140 | BENCH634B-c32969958e2f17fd3e06ed81 | HIGH | Làm rõ hợp lý nhưng Điều194k3 về nhà công thiếu; cần biết loại nhà trước chọn thẩm quyền, không coi Tòa/trọng tài đương nhiên thay thế nhau mọi vụ. |
| 141 | BENCH634B-d47acb1e7f54987130300954 | MEDIUM | UNANSWERABLE hóa đơn cá nhân đúng nhưng meta corpus quá dễ; nguồn giá không chứng minh số tiền thực tính. |
| 142 | BENCH634B-1e2a5e1e28a08f821c8711d4 | MEDIUM | UNANSWERABLE kiểm định thực tế đúng, không nhầm nghĩa vụ kiểm định với đã thực hiện; cùng template thiếu hồ sơ. |
| 143 | BENCH634B-10726addbca58cf002a3c4fd | HIGH | Hợp đồng “ở ghép giao tài sản” mơ hồ giữa thuê/cho mượn/quy tắc riêng; cần giả định nghĩa vụ dân sự chưa có luật riêng để áp Điều277. |
| 144 | BENCH634B-5fdba46f7832b73f988ef24e | HIGH | Khoản278 không khẳng định mọi loại nghĩa vụ phải được chấp nhận trả trước; vay/mượn có quy tắc riêng. Cần giới hạn hỏi hiệu quả khi bên có quyền đã chấp nhận. |
| 145 | BENCH634B-e36009c10b209a928dce3769 | HIGH | Reference thêm điều kiện “nếu thỏa thuận/pháp luật” khác đúng câu Điều280k2 “trừ thỏa thuận khác”; chỉ dùng đoạn này không đủ quyết định phát sinh/mức lãi cho mọi giao dịch. |
| 146 | BENCH634B-5b4b8f10aa2b7f354f7b2645 | CRITICAL | “Sau khi trừ tiền thuê” khác “sau khi trả tiền thuê”; đồng hồ không đương nhiên bị khấu trừ hay bán. Sửa cơ chế trả lại tài sản ký cược. |
| 147 | BENCH634B-e7a1d2a3d768d355203fc795 | LOW | Giả định đã là bất khả kháng, ngoại lệ thỏa thuận/luật giữ đúng; nếu hỏi xác định sự kiện phải thêm Điều156, chưa tự chứng nhận. |
| 148 | BENCH634B-d2f10f9cb67bfe4c8b34708d | HIGH | 357/468 đúng liên kết mức lãi, nhưng “ở ghép khoản tiền” có thể chịu hợp đồng chuyên biệt; cần rõ khoản tiền dân sự đến hạn, không luật riêng, không tự tính20% mọi trường hợp. |
| 149 | BENCH634B-20b9da98d3a0f257e35ccdb5 | LOW | Nghĩa vụ hạn chế thiệt hại cần thiết/hợp lý đúng; không suy mọi thiệt hại tăng đều bị loại mà chưa xét nguyên nhân. |
| 150 | BENCH634B-0d745af25f5d2d61a22c7883 | LOW | Bồi thường tương ứng mức lỗi bên vi phạm đúng; không nhầm phần lỗi của bên bị vi phạm thành toàn bộ miễn trách nhiệm. |
| 151 | BENCH634B-3522b6ce19bcfa384924dd5e | LOW | Điều398 là nội dung có thể thỏa thuận không danh mục bắt buộc; summary giữ quyền thỏa thuận, cần tránh reviewer chấm mọi khoản là bắt buộc. |
| 152 | BENCH634B-6e93dd9fd6dbe1f1d09336f7 | LOW | Có hiệu lực từ giao kết trừ ngoại lệ; sửa/hủy theo thỏa thuận hoặc pháp luật đúng, không phủ nhận quyền đơn phương có căn cứ. |
| 153 | BENCH634B-94fb0ba230e0942b53c4a9d3 | LOW | Ngoại lệ chấp nhận phụ lục trái làm sửa điều chính giữ đúng; không mặc định mọi phụ lục ký sau đương nhiên vô hiệu. |
| 154 | BENCH634B-16157bc46bf101fdd3d86b32 | HIGH | Question hỏi không tách khỏi toàn hợp đồng nhưng canonical thiếu khoản4/5 Điều404; full parent có. “Bên mạnh hơn” không phải tiêu chí luật của khoản6. |
| 155 | BENCH634B-8ca49382e675d89a2e8d3399 | HIGH | Ngoại lệ thỏa thuận khác phải giữ; ký mẫu không tự xác định có thỏa thuận khác thực chất, quyền người tiêu dùng/luật riêng chưa closure. |
| 156 | BENCH634B-ced0ae9803a45c417111c8c4 | MEDIUM | Công khai để biết/phải biết đúng, nhưng chỉ “dán sau” chưa chứng minh không công khai cách khác; cần giới hạn kết luận theo dữ kiện đã công khai hay chưa. |
| 157 | BENCH634B-cad61e4fe9ec69ee7aeb9847 | HIGH | Điều418 có điều kiện luật liên quan khác, loại giao dịch chưa rõ; không áp thành mọi hợp đồng thương mại/thuênhà đều chỉ phạt. |
| 158 | BENCH634B-32fed6faf5ba934881431810 | HIGH | Summary thêm “hợp lý” không hiện trong khoản2; thiếu13/360 dẫn chiếu nếu đánh giá căn cứ toàn bộ, phải giữ chi phí không trùng lợi ích và Tòa quyết định tinh thần. |
| 159 | BENCH634B-50059cf407e91ab6cfc5ca9a | HIGH | Kết luận phải tiếp tục thực hiện nằm khoản4 Điều420 bị bỏ khỏi canonical evidence;1–3 không đủ trả lời phần chính. |
| 160 | BENCH634B-81970c5dca6dddba96e2d8f5 | MEDIUM | Câu hỏi quá rộng và textbook; nguồn422 có đủ danh mục, chủ thể chết chỉ khi hợp đồng do chính người đó thực hiện, không mọi hợp đồng đều chấm dứt. |
| 161 | BENCH634B-4fa0d7e272f8876649b54e10 | LOW | Vi phạm nhẹ có thể là điều kiện hủy đã thỏa thuận; summary không bảo rằng chỉ nghiêm trọng mới được hủy, nghĩa vụ báo ngay và thiệt hại giữ đúng. |
| 162 | BENCH634B-8c5b69a4ae295a3a9d75d225 | LOW | Điều424k2 ngoại lệ thời hạn thiết yếu đúng; không mặc định mọi giao chậm đều khỏi yêu cầu thời hạn hợp lý. |
| 163 | BENCH634B-df8be00cf6846d2851f8af7b | LOW | Hoàn trả trừ chi phí hợp lý/thời điểm đồng thời và ngoại lệ đúng; không giữ tất cả hoặc hoàn toàn bộ tiền không xét chi phí. |
| 164 | BENCH634B-c00975f2fa72b36ce89bd384 | LOW | Hai nguồn427/428 cần cho so sánh thời điểm giao kết/nhận thông báo; trả phần đã thực hiện khác hoàn trả sau hủy, thích hợp challenge đối chiếu. |
| 165 | BENCH634B-0ed2b4d5884abd728f1426b8 | LOW | 3 năm từ biết/phải biết xâm phạm đúng; không tính từ ký, chưa tính ngừng/bắt đầu lại thời hiệu trong vụ thực tế. |
| 166 | BENCH634B-3dc22b4f39e441f2b1cabbe3 | HIGH | Gần dev về thuê tài sản/quyền đơn phương, cụ thể quyền sở hữu khác repair; giữ cluster rental-remedies, không tự gọi duplicate chỉ vì cùngfamily. |
| 167 | BENCH634B-180f848f5ba5a558079ca09d | LOW | Dùng sai mục đích/công dụng→quyền chấm dứt+yêu cầu bồi thường đúng; không tự ấn định tiền thiệt hại. |
| 168 | BENCH634B-11f0f69b84950a101b3546ee | MEDIUM | Cần xác định có thỏa thuận gửi giữ, không mọi việc để xe ở bãi là đã giao kết với người giữ; giữ giả định và trả chính tài sản. |
| 169 | BENCH634B-dcb96021f5c93b3536ac9575 | HIGH | Thông báo nguy cơ ở khoản3 do tính chất tài sản, không đồng nhất nghĩa vụ báo mọi vụ mất xe; bất khả kháng vẫn cần đánh giá sự kiện thực tế. |
| 170 | BENCH634B-475e5f61d82adaae89822bd8 | LOW | Trả đúng tài sản/hoa lợi trừ thỏa thuận; đổi địa điểm do bên gửi yêu cầu, chi phí bên gửi trừ khác; nhận trước hạn cần lý do chính đáng. |
| 171 | BENCH634B-3a686074850deeca3ee75601 | HIGH | Cần thông báo/thanh toán phần đã làm nhưng evidence chỉ428k1; thêm2/3/5. Gần mẫu dev về chấm dứt thuê, nguồn chung không đủ mọi hợp đồng ở ghép. |
| 172 | BENCH634B-c97529f784d713ddd012a211 | MEDIUM | UNANSWERABLE sự kiện bán đồng hồ đúng; tình huống tự gán ký cược cho bạn ở ghép chưa rõ vai bên cho thuê động sản, nên làm rõ hoặc bỏ thuật ngữ gán ghép. |
| 173 | BENCH634B-a3652e85a5054e2d6f05807d | MEDIUM | 20.000đ/giờ vùngII đúng2022; câu nêu tên nghị định giúpretrieval, nên phân tầng historical-citation-cued riêng, không xóa năm để giả current law. |
| 174 | BENCH634B-d96f8ffb23b9b64f3bdce1a4 | MEDIUM | 1.200.000×52÷12=5.200.000 đúng; cần giữ thời giờ bình thường,vùng. Citation cue có chủ đích thời gian, không gộp với câu tự nhiên không tên luật. |
| 175 | BENCH634B-74d2117c2ac4e830efbd05f8 | MEDIUM | 01/07/2022 và90/2019 hết hiệu lực đúng; tra cứu lịch sử văn bản ít gắn quyết định sinh viên, thuộc challenge temporal/cued. |
| 176 | BENCH634B-a7f28af250c2c60046504c50 | MEDIUM | Đơn vị/chi nhánh theo nơi hoạt động đúng, khu công nghiệp đa vùng khác; tên74/2024 là cue lịch sử phải báo riêng. |
| 177 | BENCH634B-11f65e2ba0c2a6060c305956 | LOW | Đủ thời giờ bình thường/định mức và hình thức tháng/giờ đúng; không biến lươngtháng thành mặc định nguyên mức cho vài giờ. |
| 178 | BENCH634B-a8386099a5c3956a0cc364d0 | MEDIUM | Giữ nội dung có lợi trừ thỏa thuận khác và cấm cắt chế độ luật định khác nhau; không áp ngoại lệ thỏa thuận khác cho quyền tối thiểu làm đêm. |
| 179 | BENCH634B-df1f1e714b585e03f26b1287 | LOW | Không giao thay khi chưa đồng ý; bí mật chỉ khi thỏa thuận/luật, không coi mọi thông tin mặc nhiên bí mật. Thiệt hại cần căn cứ thực tế. |
| 180 | BENCH634B-bfe7e7de762e9b7324e33b94 | HIGH | Phân biệt khuyến khích/mua bắt buộc đúng, nhưng danh mục nguy cơcháynổ ngoài nguồn chưa closure; không kết luận nhà cụ thể bắt buộc hoặc mức phí. |
