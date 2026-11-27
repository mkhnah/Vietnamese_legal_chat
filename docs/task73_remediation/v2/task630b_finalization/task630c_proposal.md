# Task 6.30C — đề xuất mở rộng có kiểm soát

PROPOSAL READY. EXECUTION NOT_AUTHORIZED. SNAPSHOT_ONLY / CANDIDATE_ONLY.

Đây là kế hoạch để người nghiên cứu xem xét, không phải policy sampling đã áp dụng hoặc lệnh sinh batch mới. Contract Batch1 đã hoàn tất bằng quyết định và thông tin reviewer/timezone/checklist người dùng cung cấp riêng cho payload sửa mẫu 37; xem [báo cáo finalization](finalization_report.md). Pilot 19 tiếp tục NEEDS_EXPERT_REVIEW, nằm ngoài accepted scope. C vẫn cần authorization riêng trước thực thi.

## Căn cứ từ dữ liệu đã kiểm duyệt

Hai lượt content review ban đầu gồm 28 pilot + 43 Batch1 = 71 quyết định; không phải 71 mẫu accepted độc lập. Pilot có 27 accepted và một disposition chờ chuyên gia. Batch1 có 42 accepted và một NEEDS_CORRECTION lịch sử. Xác nhận chat mới chấp nhận payload sửa của mẫu 37 là sự kiện bổ sung, không được xóa quyết định cũ hoặc tự hoàn thiện danh tính/thời điểm/checklist.

Phân tích actual accepted hiện tại có 70 mẫu, 35 source records thuộc 6 văn bản. Có 41 extractive, 9 paraphrase, 3 structured explanation, 4 multi-clause synthesis, 8 conditional explanation, 5 clarification; practical application chưa có. Đây là phân loại hình thức trả lời theo payload và kiểm tra trích xuất, không phải chứng nhận năng lực suy luận. Bốn pilot mang nhãn targeted restatement vẫn trích nguyên văn nguồn và được tính vào extractive. Domain là collection label: education 21, housing 25, labor 24. BLDS chiếm phần lớn housing; cân bằng domain không chứng minh đa dạng văn bản.

Payload sửa mẫu 37 tăng một CONDITIONS / housing / CONDITIONAL_EXPLANATION so với tập 69 trước đó. Xem [số liệu và danh sách cặp trùng](quality_analysis.json) để phân biệt trạng thái trước correction với final actual accepted. Việc ghi nhận content review không nâng các nhãn semantic UNKNOWN trong payload đã freeze thành chứng nhận tự động.

Một correction trong 43 quyết định Batch1 (2,33%; hoặc 1/71 = 1,41% trên hai lượt ban đầu) phản ánh nhận xét người nghiên cứu về phạm vi diễn đạt câu hỏi mẫu 37. Selected B revision đã có “được giao kết, thực hiện”; không kết luận nó thiếu cụm này. Bản sửa mới gọi rõ ba nhánh và ngoại lệ. Tỷ lệ quan sát này không ước lượng error rate toàn corpus. Các 22 AI refinement proposals không phải 22 lỗi do người nghiên cứu phát hiện. Các quyết định lựa chọn pilot trước đó cũng không thay thế 71 content-review records.

## Thứ tự triển khai đề xuất

1. **Dùng checkpoint B đã đóng.** Recheck manifest mới, ID/digest và history original → B revision → correction revision cùng quyết định tương ứng trước C. Accepted inventory chỉ dành cho nghiên cứu snapshot, không sửa các snapshot/manifest cũ. Authenticated approval và training release vẫn là gate riêng.
2. **Duyệt phạm vi C riêng.** Chọn nguồn, giới hạn source union (gồm contextual/required dependencies), candidate budget và review budget theo inventory đủ bằng chứng. Không tự kế thừa quota 50/100 của A thành authorization mới. Không full generation, không training export. Giữ snapshot-only; việc xác minh luật hiện hành cần phạm vi và nguồn độc lập được giao riêng.
3. **Đóng băng graph nguồn trước sinh.** Reuse corpus resolver/evidence engine, official document identity và fingerprints. Giữ 414 original ⊆ 423 minimum ⊆ 437 effective protected IDs; kiểm tra direct/context/required dependency, aliases, derivatives và version relationships. Graph closure chưa được chứng minh toàn corpus: dependency/alias chưa giải quyết phải defer hoặc quarantine, không coi lexical-clear là semantic-clear. Gán family/component trước chọn nguồn; bảo toàn cùng group cho mọi version/revision và những nguồn liên thuộc. Chưa tạo train/val split.
4. **Cải thiện generator theo mục tiêu hỏi.** Tách intent/type khỏi answer strategy. Lưu question objective, phạm vi điều/khoản/điểm, danh sách required facets và claim → evidence spans trước dựng câu trả lời. Câu hỏi tiếng Việt cụ thể, tránh yêu cầu “trình bày toàn bộ” khi chỉ cần một nghĩa vụ. Tạo targeted explanation khi có lợi về hiểu nghĩa; vẫn giữ câu trích nguyên văn khi thuật ngữ/điều kiện cần nguyên văn. Không ép paraphrase hay tỷ lệ template để đạt số đẹp.
5. **Bảo toàn nội dung trước đa dạng hóa.** Mọi transformation phải so actor, nghĩa vụ/quyền, polarity, điều kiện, ngoại lệ, số lượng/đơn vị, deadline và mốc tính, AND/OR, parent context. Duy trì regression Điều 41/450, nghĩa vụ giao vật, đặt cọc Điều 328, cầm cố Điều 311, bảo lãnh tương lai Điều 336; giữ case “không áp dụng” không tự đồng nghĩa EXCEPTIONS. Số Điều/khoản/số hiệu không phải đại lượng pháp lý; kiểm tra cả số viết bằng chữ như “một lần”. Không hạ risk chỉ vì xóa numeric false positive.
6. **Practical application có evidence đủ mới tạo.** Chọn bounded facts với toàn bộ điều kiện cần thiết, ghi giả định rõ trong câu hỏi và từng bước kết luận gắn evidence. Nếu thiếu dữ kiện, tạo clarification hoặc defer; nếu cần nhiều nguồn, tất cả dependencies phải admitted và thuộc graph. Không tự kết luận về hiệu lực thỏa thuận/tranh chấp thực tế ngoài snapshot. Ưu tiên mục tiêu benchmark còn thiếu thay vì chỉ đổi câu chữ của cùng quy tắc.
7. **Review, sửa và freeze theo micro-batch.** Từng candidate có stable ID, full payload digest, source lineage, strategy và exposure strata. So exact QA, word-shingle overlap và intent redundancy với lịch sử; giữ same-source khác mục tiêu. Revision phải nhận quyết định mới theo digest mới. Giữ mọi lỗi/rejected lineage, không thay đổi metadata cũ để hợp thức hóa kết quả. Chỉ accepted-for-research đi vào inventory nghiên cứu; không đóng gói thành training-ready data.

## Risk, budget và sampling chỉ ở mức đề xuất

Giữ nguyên nhãn đang freeze: actual accepted 68 HIGH + 1 LOW; nếu mẫu 37 hoàn tất sẽ là 69 HIGH + 1 LOW. Nhãn này gồm các risk proposals đã có, không phải kết quả phân tầng mới được chuyên gia phê duyệt. Một mẫu LOW không đủ chứng minh sampling an toàn.

Đối với C, đề xuất đánh giá riêng các axis: ambiguity/dependency pháp lý; điều kiện/ngoại lệ/negation/AND-OR; numeric và temporal; mức transformation; đủ dữ kiện để áp dụng; version relationships và exposure. High-risk gồm suy luận tình huống, paraphrase/synthesis có nhiều nhánh, dependency hoặc vấn đề pháp lý chưa giải quyết: full review mọi candidate. LOW chỉ được đề xuất nếu objective đơn giản, nguồn/parent context đầy đủ, không thiếu dependency/điều kiện và rule/answer có kiểm tra nguồn; sampling vẫn phải được phê duyệt riêng. Không dùng độ dài câu trả lời làm proxy chất lượng hay risk.

Review budget cần đo thời gian đọc/đối chiếu thực tế trên một micro-batch, không suy từ timestamp hiện có vốn chỉ ghi một thời điểm. Budget = số HIGH × thời gian full review đo được + số LOW được review × thời gian đo được + giờ correction/re-review + giờ expert/benchmark và dự phòng. Kích thước batch bị giới hạn bởi khả năng hoàn tất review này, không bởi khả năng generator xuất file.

Nếu sau calibration có đủ LOW, có thể trình policy stratified random sampling theo document/source family, type, strategy, numeric/temporal và exposure. Freeze frame, seed, inclusion probability và cách cân trọng số trước lấy mẫu; báo tổng generated, thực sự reviewed và unreviewed riêng, không gán unreviewed thành human-reviewed. Minh họa thiết kế độc lập: để có 95% xác suất phát hiện ít nhất một lỗi khi error prevalence là 5% cần khoảng 59 lượt độc lập; ở 1% cần khoảng 299 (n = ceil(log(0,05)/log(1-p))). Đây không phải cỡ mẫu được duyệt, không chứng minh không lỗi và không áp máy móc cho dữ liệu cùng source component hoặc strata nhỏ. Cần xử lý finite population, cluster dependence và mức bảo đảm từng stratum trước chốt policy.

**Stopping criteria:** hết review budget thì ngừng sinh thêm và giữ pending; bất kỳ critical error về sai chủ thể/nghĩa vụ, phủ định, điều kiện/ngoại lệ, đại lượng/mốc tính, unsupported conclusion, holdout hoặc broken lineage thì dừng phát hành micro-batch, quarantine source family/component liên quan và rà lại mọi candidate/revision bị ảnh hưởng. Chỉ tiếp tục sau root-cause fix, regression PASS và re-review; không xóa dấu vết lỗi. Với lỗi presentation không critical, ghi correction queue và review lại payload sửa. Ngưỡng tolerable noncritical error cần người nghiên cứu duyệt trước; chưa tự đặt tỷ lệ chấp nhận.

## Independent benchmark trước huấn luyện

Chỉ định reviewer độc lập, freeze references/rubric/question intents và holdout ngoài candidate construction trước đánh giá. Dùng source components không chồng candidate/dependency/alias; giữ benchmark cần expert riêng với researcher snapshot review. Phủ rule lookup, multi-clause, điều kiện/ngoại lệ, temporal/numeric, clarification và practical application khi có evidence đủ. Kiểm tra nguồn/rubric độc lập và ghi version/snapshot; chưa xác nhận luật hiện hành. Không dùng pilot selection hoặc các 71 quyết định làm benchmark Gold, không dùng loss hay số test kỹ thuật để tuyên bố Adapter tốt hơn.

## Nghiệm thu C dự kiến

- Nguồn/quota/review budget được phê duyệt; frozen identities và protection checks PASS; unresolved dependencies được loại khỏi phạm vi sinh.
- Mỗi QA có objective, answer scope, claims/facets và evidence; targeted regression PASS, deterministic generation/digests và lineage tái lập.
- Full review HIGH; LOW chỉ theo policy được duyệt riêng. Actual disposition và actual human-reviewed count minh bạch, mọi correction có re-review đúng payload.
- Exact/near/intent redundancy và historical exposure được báo cáo; không chia source component hoặc alternative versions qua các tập.
- Benchmark độc lập và expert capacity được ghi đúng trạng thái. Không mở release/training gate chỉ vì candidate preparation hoặc content review hoàn tất.

Không thay Dataset v1, Adapter, RAG index, Gold schema/registry/gates; không Drive/Colab, dependency upgrade, training, commit/push. Training release và xuất dữ liệu vẫn là nhiệm vụ được phê duyệt riêng.
