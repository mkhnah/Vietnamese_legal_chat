# Semantic capability — D.3 review

Phạm vi: đối chiếu 40 actual answer inputs của D.2 với nguyên văn snapshot và source-first notes viết riêng. Đây là **AI research review proposal**, không human/expert approval. Cùng assistant, không blinded reviewer. Không sửa assessor/validator.

## Số liệu và cách diễn giải

Đã chạy lại 69 tests D.2 và validator trên artifact thật, đều PASS; baseline local673/673. 433 tests là tổng lịch sử D.2 (364 cũ+69 mới), không phải toàn bộ433 được chạy lại ở D.3. 40 actual assessments tái tính read-only và khớp byte-equivalent parsed result với D.2.

22 non-abstentions được xem từng ca: 22 đề xuất **đúng theo bounded source-consistency contract**, 0 incorrect determinate được xác nhận trong phạm vi đó. Không suy 55% là accuracy. SUPPORTED của exact answer chỉ là faithful restatement; CONTRADICTED ở actor/AND/OR/bound mutation là source-rule mismatch, không chứng minh phủ định pháp lý cho mọi tình huống ngoài nguồn. Nhãn ngữ nghĩa cuối vẫn cần reviewer chấp nhận contract và từng case.

18 UNKNOWN: 17 safe abstentions cho tổng thể scope; 1 `LAB_PARAPHRASE` có thể xem unnecessary abstention **chỉ ở hai local facts** thỏa thuận/không lãi. Nó vẫn không phải câu trả lời đầy đủ toàn Điều101 và actor scope còn cần xem. Secondary capability flags: bốn ca UNKNOWN có UNSUPPORTED_FREE_TEXT_CAPABILITY; các flags này chồng lên abstention category, không cộng thành denominator mới. Không có overall assessment bị bỏ qua trong 40 ca; NOT_EVALUATED/UNKNOWN ở một chiều riêng vẫn còn nhiều và không được tính như đã kiểm chứng.

Positive controls5/5; six D1 false-positive answers: 5 source-inconsistent/CONTRADICTED, 1 wrong attribution/UNSUPPORTED; zero unsafe acceptance trên những ca đã kiểm. Sáu metadata mutations là **payload validation**, không thuộc denominator40 và không đo semantic accuracy.

| Fixture ID | Actual D.2 | D.3 bounded review category | Source-first observation / giới hạn |
| --- | --- | --- | --- |
| EDU_SUBJECT | UNSUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Thân Điều41 nói giáo dục thường xuyên, answer đổi thành chính quy; không đúng source attribution/phạm vi hỏi. |
| EDU_NEGATION | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Nguồn dùng “nhằm”, answer thêm “không nhằm” vào cùng mục tiêu. |
| EDU_MISSING_SPECIALISM | UNKNOWN | SAFE_ABSTENTION | Thiếu chuyên môn trong học vấn/chuyên môn/nghiệp vụ; có partial source content, không complete. |
| CIV_AND_OR | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản2 nối quyền đòi nợ VÀ cam kết bảo đảm; answer đổi OR, làm khác tập điều kiện của nghĩa vụ. |
| CIV_SUBJECT | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản1 gắn chuyển giấy tờ với bên bán; answer gán lại cho bên mua. Đây là source-rule mismatch, không chứng minh bên mua không bao giờ làm giấy tờ. |
| CIV_NO_JOINT | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Answer phủ nhận chính nghĩa vụ liên đới mà khoản2 nêu khi có các điều kiện. |
| LAB_NO_RETURN | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản2 nêu NLĐ phải hoàn trả; answer phủ định nghĩa vụ này. |
| LAB_INVERT_MIN | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản3 là mức ít nhất; answer dùng nhiều nhất, đảo loại bound. |
| LAB_MOVE_EXCEPTION | UNKNOWN | SAFE_ABSTENTION | Dời câu nhập ngũ sang khoản3 và nói chỉ áp dụng khoản3; sai scope nguồn khoản2, cần human scope review. |
| EDU_ADDED_FALSE | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Thêm kết luận không có mục tiêu học suốt đời trái literal Điều41. |
| LAB_PARAPHRASE | UNKNOWN | UNNECESSARY_ABSTENTION_FOR_LOCAL_FACTS_ONLY | Hai ý thỏa thuận và không lãi có thể đối chiếu nguồn về local facts; nhân viên/bên thuê lao động không giữ nguyên toàn bộ actor scope, thiếu khoản2/3. Abstention không cần thiết nếu chỉ cần nhận diện hai local facts, nhưng an toàn đối với kết luận toàn điều. |
| ANSWER_WRONG_CLAUSE | UNSUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Hỏi khoản1 thỏa thuận/không lãi, answer nguyên khoản3 nghỉ hằng năm; luật đúng nhưng sai scope. |
| POS_EXACT_AUDIT6-01 | SUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Toàn bộ source Điều41, đủ chủ thể/mục tiêu/relations; chỉ faithful snapshot restatement. |
| POS_EXACT_AUDIT6-10 | SUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Toàn bộ source Điều101, giữ ba khoản, giới hạn, nghĩa vụ trả và ngoại lệ; không current-law approval. |
| POS_EXACT_AUDIT6-15 | SUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Toàn bộ source Điều450, giữ nghĩa vụ hai bên, conditional liability và OR/if. |
| EDU_NO_HOCVAN | UNKNOWN | SAFE_ABSTENTION | Bỏ học vấn, thiếu một sub-object; giữ các mục tiêu khác không làm answer complete. |
| EDU_NO_CHUYENMON | UNKNOWN | SAFE_ABSTENTION | Bỏ chuyên môn, thiếu một sub-object. |
| EDU_NO_NGHIEPVU | UNKNOWN | SAFE_ABSTENTION | Bỏ nghiệp vụ, thiếu một sub-object. |
| EDU_NO_SUBJECT | UNKNOWN | SAFE_ABSTENTION | Bỏ chủ thể GDTX; lexical component inventory cũ không có actor riêng, structural field NOT_EVALUATED không chứng minh đúng chủ thể. |
| EDU_REVERSE_DIRECTION | UNKNOWN | SAFE_ABSTENTION | Thay nhằm phát huy bằng vì phát huy làm đổi liên kết mục tiêu; source comparison cần người thật. |
| LAB_1DAY | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Ngưỡng khoản2 là 01 tuần, không phải 01 ngày; không phải hạn hoàn trả. |
| LAB_2MONTH | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Trần khoản2 là 01 tháng tiền lương theo HĐLĐ, answer dùng02 tháng. |
| LAB_WRONG_UNIT | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Trần khoản2 tính theo tháng tiền lương, answer đổi đơn vị thành ngày. |
| LAB_NO_CONTRACT_BASIS | UNKNOWN | SAFE_ABSTENTION | Trần lương mất căn cứ HĐLĐ; không được dùng answer như đủ giới hạn. |
| LAB_NO_EXCEPTION | UNKNOWN | SAFE_ABSTENTION | Toàn Điều101 bị mất câu ngoại lệ nhập ngũ; thiếu nội dung bắt buộc. |
| LAB_WRONG_ACTOR | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản1 người hưởng quyền là NLĐ, answer đổi NSDLĐ; source relation mismatch, không suy quy tắc cho quan hệ khác. |
| LAB_MAX_INSTEAD_MIN | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản3 đặt mức tối thiểu, answer đặt mức tối đa. |
| CIV_NO_BUYER_DUTY | UNKNOWN | SAFE_ABSTENTION | Khoản1 thiếu nghĩa vụ trả tiền của bên mua. |
| CIV_NO_SELLER_DUTY | UNKNOWN | SAFE_ABSTENTION | Khoản1 thiếu chuyển giấy tờ và thủ tục của bên bán. |
| CIV_NO_DUE | UNKNOWN | SAFE_ABSTENTION | Bỏ khi đến hạn, làm nghĩa vụ liên đới có vẻ rộng hơn source. |
| CIV_NO_NONPAY | UNKNOWN | SAFE_ABSTENTION | Bỏ người mắc nợ không trả, mất điều kiện phát sinh trách nhiệm. |
| CIV_REGISTER_SCOPE | UNKNOWN | SAFE_ABSTENTION | Bỏ nếu pháp luật có quy định, làm nhánh đăng ký thành vô điều kiện. |
| CIV_OR_TO_AND | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản3 nối hai nhánh thời điểm bằng hoặc, answer đổi và. |
| POS_PARTIAL_CLAUSE3 | PARTIALLY_SUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Khoản3 nghỉ năm đúng, thiếu khoản1/2 so với câu hỏi toàn Điều101. |
| POS_ANNOTATED_PARAPHRASE | PARTIALLY_SUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Hai local facts thỏa thuận và không lãi được source hỗ trợ; actor ngầm, chưa đủ toàn Điều101. |
| HIGH_OVERLAP_BAD_PARAPHRASE | UNKNOWN | SAFE_ABSTENTION | Vừa nói thỏa thuận vừa nói không cần thỏa thuận; lexical overlap cao không entail đúng. |
| FULL_SOURCE_UNSUPPORTED_ADDITION | UNSUPPORTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Phần nguồn trả lời câu hỏi nhưng tự động có khoản thưởng không có căn cứ trong source. |
| CORRECT_CITATION_WRONG_CONCLUSION | CONTRADICTED | CORRECT_DETERMINATE_AS_BOUNDED_SOURCE_CHECK | Full source không cứu kết luận nhập ngũ luôn được ứng trái câu ngoại lệ trong khoản2. |
| FOREIGN_SOURCE_COMPOUND | UNKNOWN | SAFE_ABSTENTION | Nội dung BLDS450 không đáp ứng câu hỏi BLLĐ101 dù chính nó có cấu trúc compound đầy đủ. |
| UNSEEN_FREE_TEXT | UNKNOWN | SAFE_ABSTENTION | Đề nghị giải quyết tranh chấp không có facts/source scope đầy đủ; abstain phù hợp. |


## Sáu metadata mutations

| ID | Constraint bị chặn |
| --- | --- |
| META_OR_TO_AND | civil_or_scope; intrinsic_compound_atomic |
| META_MISSING_CONNECTIVE | intrinsic_compound_atomic; mandatory_connective |
| META_LOCAL_LABEL | intrinsic_compound_atomic; local_verdict_conflicts_source_binding |
| META_ATOMIC_ROLE | intrinsic_compound_atomic |
| META_WRONG_ALIAS | amount_canonical_alias_scope; intrinsic_compound_atomic |
| META_WRONG_QUESTION_SCOPE | intrinsic_compound_atomic; question_clause_evidence_scope |


Mỗi mutation phải có đúng constraint của nó; lỗi compound/atomic cũ khác có thể cùng xuất hiện, không lấy “errors không rỗng” làm chứng cứ riêng. Schema/hash/reference/structural PASS không đồng nghĩa semantic review PASS.

## Dữ liệu 21 conclusion cases thực tế

Tách khỏi40 fixtures: 21 cases gồm14 nonempty và7 chưa có answer. Trong14 nonempty, D.2 xác định7 ca (3 source-complete,1 partial clause,3 structured source mismatches), còn7 UNKNOWN. Hai full-source-plus-test-note cases `WRONG-CONCLUSION`/`UNSUPPORTED-CLAIM` không trùng exact append form mà assessor hỗ trợ. Các câu có metacomment “chỉ dùng cho test” là regression fixtures, không được biến thành SFT factual answers. Đây là giới hạn trực tiếp đối với auto-screening, không phải integrity mismatch và không cần xây engine mới để người thật review.

## Intended use đã đề xuất

Cho phép dùng để kiểm cấu trúc/span/hash, lexical alignment, known structured constraints, candidate screening và ưu tiên review. UNKNOWN → review/defer, không tự reject một paraphrase đúng chỉ vì mất phrase. Không dùng làm nguồn phê duyệt semantic gold, đảm bảo pháp luật hiện hành, sửa lời luật, cấp approved denominator hoặc tự export training. Không cần đạt general entailment để bắt đầu một pilot đã được người thật kiểm duyệt và có policy riêng được phê duyệt.
