# Pilot lessons learned — kế hoạch, chưa triển khai

## Question generation

Giữ ARTICLE_FULL khi người dùng thật sự cần toàn Điều; chuyên biệt hóa chủ thể, quyền/nghĩa vụ, điều kiện, mốc thời hạn hoặc phạm vi khoản/điểm khi mục tiêu hẹp. Không để câu hỏi generic quyền/nghĩa vụ phủ lên mọi nguồn chứa “được/phải”. Giáo dục57 là chủ thể thành lập/chức năng; ND145/76 là định nghĩa; BLDS564 là trường hợp cho phép, substring “trừ” trong “trường hợp” không phải legal exception. BLDS346 có quyền chiếm giữ gắn điều kiện, không tạo mọi nghĩa vụ khác.

## Natural-language diversity

Dùng cách hỏi tự nhiên như “ai phải gửi”, “gửi khi nào/cho ai”, “trường hợp nào”, “cần làm rõ gì”; đa dạng theo intent và nhu cầu đánh giá, không paraphrase chỉ để tăng số lượng. Không bắt buộc user question chứa “snapshot”. Đề xuất bảo toàn phạm vi trong metadata pin source/version, evidence context và system instruction nêu chỉ đối chiếu corpus snapshot, chưa xác minh hiệu lực hiện hành. Cách serialization cụ thể phải được duyệt và kiểm riêng; task này chưa thay training serialization hoặc system prompt đang dùng.

## Answer quality

Trả lời đúng câu hỏi, giữ actor/điều kiện/ngoại lệ thực có, parent context, AND/OR, đơn vị và mốc thời hạn. Không trích toàn Điều tự động khi chỉ cần một phần; nguồn ngắn hoặc các trường hợp đều cần thì giữ đầy đủ có thể đúng. Không cắt mất điều kiện để tạo khác biệt chuỗi. Mỗi factual paraphrase cần claim-to-span traceability và người thật đối chiếu; source match không tự chứng minh relevance/completeness/usefulness. Clarification hỏi dữ kiện riêng theo nguồn, không yêu cầu PII hoặc tự kết luận quyền lợi.

## Diversity từ dữ liệu thực tế

Xem bảng original30/selected28/unconditional27 trong selection report. EXCEPTIONS không còn sau sửa sai type; PRACTICAL_APPLICATION chưa có cả trước lẫn sau. Không ép quota hai loại này từ nguồn không phù hợp hoặc tình huống bịa. ARTICLE_FULL, CLAUSE_SPECIFIC, POINT_SPECIFIC, MULTI_CLAUSE, CONDITIONS, RIGHTS_AND_OBLIGATIONS, CLARIFICATION được đếm riêng; không suy mọi enum đều còn mẫu. Pilot11nguồn/6văn bản và ít multi-clause không đại diện toàn corpus; không suy tỷ lệ tối ưu để scale từ pilot nhỏ. Tỷ lệ kế hoạch phải dựa inventory nguồn đủ scope + gaps benchmark độc lập + error rate thật sau human review, chưa ấn định quota tùy tiện.

## Review strategy

Mở rộng bằng batches nhỏ, mỗi batch freeze manifest, source-component lineage và review packet. Full review mọi high-risk candidate; low-risk sampling chỉ sau policy riêng được người nghiên cứu chấp nhận, với strata/domain/source/type và sai số mục tiêu. Chưa áp sampling ngay cho pilot. Không gán HUMAN_REVIEWED cho từng item chưa được duyệt hoặc dùng selection thay authenticated review. Gặp lỗi critical (sai actor/phạm vi/ngoại lệ/logic hoặc nguồn) thì quarantine generator family/source group liên quan, xác định phần ảnh hưởng trước batch tiếp; không tự tạo endless remediation khi chỉ cần reviewer quyết định. Tách candidate review phục vụ training khỏi independent benchmark reference/gold review; không dùng benchmark để bù training hoặc gọi AI-only rubric là Gold.
