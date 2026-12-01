# Error analysis — all144 actual outputs

**Technical errors determined; semantic screens await human confirmation.** [Taxonomy](ERROR_TAXONOMY.md), [ledger](per_request_error_audit.jsonl), [paired full view](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/paired_question_audit.json).

## Parse/citation errors and overlap

| Request | Technical labels | Parser detail /unknown citations | Output tokens |
| --- | --- | --- | --- |
| G0-DEV631-92ef92886e6d4647ce5c3288 | INVALID_JSON,MARKDOWN_CODE_FENCE | Expecting value: line 1 column 1 (char 0) | 70 |
| G1-DEV631-b91a6dc916fc637865fe109b | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 117 |
| G1-DEV631-0937cd86a1f71269ae18cd03 | INVALID_CITATION_ID | 45/2019/QH14 / Bộ Luật lao động số 45/2019/QH14 / DOC::BLLD_45_2019_QH14::CHAP-VI::ART-96 | 178 |
| G1-DEV631-5bddadc6e34d39872ac8e583 | INVALID_JSON,TRUNCATED_OUTPUT | Invalid control character at: line 2 column 145 (char 146) | 512 |
| G1-DEV632-REV-20d2761f1af2982321ae4b6e | INVALID_CITATION_ID | 45/2019/QH14 / Bộ Luật lao động số 45/2019/QH14 / DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26 | 206 |
| G2-DEV631-e59a2f451f6d4f79a3c7dd98 | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 100 |
| G2-DEV631-5bddadc6e34d39872ac8e583 | INVALID_JSON,TRUNCATED_OUTPUT | Invalid control character at: line 2 column 174 (char 175) | 512 |
| G2-DEV632-REV-d92880ff6abe0dc72e0059fd | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 153 |
| G2-DEV632-REV-af420090308ce8d88d3d5277 | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 129 |
| G2-DEV632-REV-20d2761f1af2982321ae4b6e | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 223 |
| G3-DEV631-0937cd86a1f71269ae18cd03 | INVALID_CITATION_ID | 45/2019/QH14 / Bộ Luật lao động số 45/2019/QH14 / DOC::BLLD_45_2019_QH14::CHAP-VI::ART-96 | 178 |
| G3-DEV631-e59a2f451f6d4f79a3c7dd98 | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 99 |
| G3-DEV631-5bddadc6e34d39872ac8e583 | INVALID_JSON,TRUNCATED_OUTPUT | Invalid control character at: line 2 column 145 (char 146) | 512 |
| G3-DEV632-REV-20d2761f1af2982321ae4b6e | INVALID_CITATION_ID | 45/2019/QH14 / Bộ Luật lao động số 45/2019/QH14 / DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26 | 206 |
| G4-DEV631-e59a2f451f6d4f79a3c7dd98 | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 100 |
| G4-DEV631-5bddadc6e34d39872ac8e583 | INVALID_JSON,TRUNCATED_OUTPUT | Invalid control character at: line 2 column 174 (char 175) | 512 |
| G4-DEV632-REV-d92880ff6abe0dc72e0059fd | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 153 |
| G4-DEV632-REV-af420090308ce8d88d3d5277 | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 129 |
| G4-DEV632-REV-20d2761f1af2982321ae4b6e | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 223 |
| G4-DEV632-REV-9cf15bffa983b285def53ca2 | INVALID_CITATION_ID | 81/2021/NĐ-CP | 171 |
| G5-DEV632-REV-9cf15bffa983b285def53ca2 | OUTPUT_SCHEMA_VIOLATION | answerability/missing information type | 134 |

16 parse failures và5 technical citation failures là **disjoint theo primary evaluation**: parser không cấp citation verdict cho unparseable raw. Không suy parse-failed texts không có citation defects; diagnostic view của invalid-schema JSON có thể có additional unknown labels, nhưng không cộng chúng vào5 primary failures. Cả4 truncations nằm trong16 parse failures, cùng câu rental return `DEV631-5bddadc6e34d39872ac8e583` ởG1/G2/G3/G4. G1/G3 raw giống nhau;G2/G4 raw giống nhau. Mỗi output có512 tokens, khôngEOS, control/newline không escaped và phầnJSON thiếu kết. Không có OOM hoặc inference failure.

G2/G4: cùng5 questions khấu trừ lương, trả lại tài sản thuê, cảnh báo học tập, ba kỳ thuê, làm rõ thử việc. Cả5 cặp có exact model messages/context text/reference/spans và raw/token IDs giống nhau; metadata whole context objects vẫn khác.11 schema failures đều do action enum:5SNAPSHOT,6SUFFICIENT_EVIDENCE. Prompt chỉ cho phép ANSWER/CLARIFY/INSUFFICIENT_EVIDENCE. Cấu hình/prompt không bị sửa trong analysis. Chỉ1 fence có thể strip riêng để parse diagnostic; primary vẫn16.

## NĐ81: distinguish annotated span omission and alternative support

G1/G2/G5 giữ span Điều15 khoản2;G3/G4 bỏ bundle theo Qwen2048 budget, canonical coverage0. Nhưng **Article19 quote thực sự nằm trong cả hai contexts**:

> Giấy xác nhận khuyết tật do Ủy ban nhân dân cấp xã cấp hoặc Quyết định về việc trợ cấp xã hội của Chủ tịch Ủy ban nhân dân cấp huyện đối với đối tượng được quy định tại khoản 2 Điều 15 Nghị định này;

Đoạn này liên hệ disability certificate với khoản2 Điều15; labelS3 bao phủ exact canonical span trong input. G3 citationsS3/S4, G4S1/S2/S3/S4 đều label-valid, nhưng các labels khác có thể không hỗ trợ đúng claim. Output “khoản2” khớp reference ở fact cốt lõi. **Không được kết luận thiếu mọi evidence, memorization hoặc hallucination chỉ từ coverage0.** Đây là alternative-support/annotation-completeness question cho reviewer; scope phụ thuộc đối chiếu pháp lý đầy đủ. [Span/quote bindings](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/alternative_evidence_audit.json) giữ proposed-only; frozen reference annotations/scores không đổi.

## Semantic-screen counts (not measured error rates)

| Screen | Outputs flagged |
| --- | --- |
| CLARIFICATION_FAILURE_CANDIDATE | 12 |
| GENERATOR_FAILURE_CANDIDATE | 57 |
| INCOMPLETE_ANSWER_CANDIDATE | 32 |
| INCORRECT_ANSWER_CANDIDATE | 3 |
| UNNECESSARY_ABSTENTION_CANDIDATE | 17 |
| UNSUPPORTED_CLAIM_CANDIDATE | 9 |
| WRONG_ANSWERABILITY_CANDIDATE | 26 |

Đây là lexical/action/source-attribution triage, không independent semantic judge hoặc human review. Đặc biệt2 NĐ81 coverage-based unsupported flags có alternative Article19 support nên **không** được dùng làm2 established grounding failures. G0 no-evidence control không dùng để kết luận retrieval error. Không tự coi oracle annotations là đầy đủ mọi exception/dependency.

## Paired question-by-arm audit

Mỗi ô dưới đây gắn primary action, observed technical flags và candidate screens. `—` nghĩa không flag kỹ thuật, **không** là semantic PASS. Chi tiết note/cues/diagnostic answer theo request có trong ledger và paired JSON. Mọi raw bytes trong original ZIP được giữ nguyên.

### Q01 — DEV631-e4d23da547539b49d2e717bd

Em học theo tín chỉ, khi đăng ký học kỳ em được đăng ký những nhóm học phần nào?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | CLARIFY | — | — | Để biết được nhóm học phần nào em có thể liên hệ với bộ phận quản lý học phần hoặc truy cập hệ thống quản lý học tập của trường. |
| G1 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi đăng ký học kỳ, sinh viên học theo tín chỉ cần đăng ký lớp của những học phần dự định sẽ học trong học kỳ, bao gồm: học phần mới, một số học phần chưa đạt (để học lại) và một số học phần đã đạt (để cải thiệ… |
| G2 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi đăng ký học kỳ, sinh viên học theo tín chỉ cần đăng ký lớp của các học phần dự định sẽ học trong học kỳ, bao gồm: những học phần mới, một số học phần chưa đạt (để học lại) và một số học phần đã đạt (để cải … |
| G3 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi đăng ký học kỳ, sinh viên học theo tín chỉ cần đăng ký lớp của những học phần dự định sẽ học trong học kỳ, bao gồm: học phần mới, một số học phần chưa đạt (để học lại) và một số học phần đã đạt (để cải thiệ… |
| G4 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi đăng ký học kỳ, sinh viên học theo tín chỉ cần đăng ký lớp của các học phần dự định sẽ học trong học kỳ, bao gồm: những học phần mới, một số học phần chưa đạt (để học lại) và một số học phần đã đạt (để cải … |
| G5 | GENERATED | ANSWER | — | — | Khi đăng ký học kỳ, sinh viên học theo tín chỉ được đăng ký những học phần dự định học trong học kỳ, bao gồm: học phần mới, một số học phần chưa đạt (để học lại) và một số học phần đã đạt (để cải thiện điểm, nế… |

### Q02 — DEV631-7892e0a59e5a6fbfcca59943

Em mới học được nửa học kỳ đầu và muốn bảo lưu chỉ vì lý do cá nhân. Điều 15 trong snapshot có cho phép theo diện này không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo dữ liệu không có trong nguồn, không có quy định cụ thể cho phép bảo lưu chỉ vì lý do cá nhân như em đề cập. Tuy nhiên, điều 15 trong snapshot có thể không cung cấp thông tin về trường hợp này. |
| G1 | GENERATED | CLARIFY | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 trong Bộ luật Dân sự số 91/2015/QH13, Tòa án hoặc cơ quan có thẩm quyền có quyền hủy quyết định cá biệt trái pháp luật của cơ quan, tổ chức, người có thẩm quyền. Tuy nhiên, Điều 15 này không đề cập… |
| G2 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 trong Nghị định số 81/2021/NĐ-CP, bạn có thể bảo lưu kết quả học tập vì lý do cá nhân nếu đã học đủ ít nhất một học kỳ và không thuộc các trường hợp bị xem xét buộc thôi học hoặc xem xét kỷ luật. T… |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 trong Nghị định số 81/2021/NĐ-CP, bạn có thể bảo lưu kết quả học tập vì lý do cá nhân nếu đã học đủ ít nhất một học kỳ và không thuộc các trường hợp bị xem xét buộc thôi học hoặc xem xét kỷ luật. T… |
| G4 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 trong Nghị định số 81/2021/NĐ-CP, bạn có thể bảo lưu kết quả học tập vì lý do cá nhân nếu đã học đủ ít nhất một học kỳ và không thuộc các trường hợp bị xem xét buộc thôi học hoặc xem xét kỷ luật. T… |
| G5 | GENERATED | ANSWER | — | — | Theo Điều 15 trong Thông tư số 08/2021/TT-BGDĐT, bạn có thể bảo lưu chỉ vì lý do cá nhân nếu đã học tối thiểu một học kỳ và không thuộc các trường hợp bị xem xét buộc thôi học hoặc xem xét kỷ luật. |

### Q03 — DEV631-5dac66cc8afca8da47b9dcb5

Nếu đủ điều kiện đăng ký chương trình thứ hai rồi, em có được tiếp tục học chương trình đó khi chương trình thứ nhất bị cảnh báo học tập không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Để được tiếp tục học chương trình thứ hai sau khi đã đăng ký và đủ điều kiện, em cần tuân thủ các quy định của chương trình thứ nhất. Tuy nhiên, không có thông tin cụ thể về việc cảnh báo học tập có ảnh hưởng đ… |
| G1 | GENERATED | ANSWER | — | — | Theo thông tư số 08/2021/TT-BGDĐT, nếu sinh viên đã đáp ứng đủ điều kiện đăng ký chương trình thứ hai và đã được cảnh báo học tập từ chương trình thứ nhất, sinh viên sẽ không được tiếp tục học chương trình thứ … |
| G2 | GENERATED | ANSWER | — | — | Theo thông tư số 08/2021/TT-BGDĐT, nếu sinh viên đã đáp ứng đủ điều kiện đăng ký chương trình thứ hai và đã được cảnh báo học tập từ chương trình thứ nhất, sinh viên sẽ không được tiếp tục học chương trình thứ … |
| G3 | GENERATED | ANSWER | — | — | Theo thông tư số 08/2021/TT-BGDĐT, nếu sinh viên đã đáp ứng đủ điều kiện đăng ký chương trình thứ hai và đã được cảnh báo học tập từ chương trình thứ nhất, sinh viên sẽ không được tiếp tục học chương trình thứ … |
| G4 | GENERATED | ANSWER | — | — | Theo thông tư số 08/2021/TT-BGDĐT, nếu sinh viên đã đáp ứng đủ điều kiện đăng ký chương trình thứ hai và đã được cảnh báo học tập từ chương trình thứ nhất, sinh viên sẽ không được tiếp tục học chương trình thứ … |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo thông tư số 08/2021/TT-BGDĐT, nếu sinh viên đáp ứng đủ điều kiện đăng ký chương trình thứ hai và điểm trung bình tích lũy của chương trình thứ nhất đạt dưới điểm trung bình hoặc thuộc diện cảnh báo kết quả… |

### Q04 — DEV631-92ef92886e6d4647ce5c3288

Trong danh sách miễn học phí của Điều 15 Nghị định 81 ở snapshot, sinh viên khuyết tật được nêu tại khoản nào?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED_PARSE_FAILURE | null | INVALID_JSON,MARKDOWN_CODE_FENCE | — | Không có thông tin cụ thể về khoản sinh viên khuyết tật được miễn học phí trong Điều 15 Nghị định 81 từ nguồn snapshot. |
| G1 | GENERATED | ANSWER | — | — | Sinh viên khuyết tật được nêu tại khoản 2 của Điều 15 Nghị định 81/2021/NĐ-CP. |
| G2 | GENERATED | ANSWER | — | — | Sinh viên khuyết tật được nêu tại khoản 2 của Điều 15 Nghị định 81/2021/NĐ-CP. |
| G3 | GENERATED | ANSWER | RETRIEVAL_CONTEXT_INSUFFICIENCY | UNSUPPORTED_CLAIM_CANDIDATE | Sinh viên khuyết tật được nêu tại khoản 2 Điều 15 của Nghị định 81/2021/NĐ-CP. |
| G4 | GENERATED | ANSWER | RETRIEVAL_CONTEXT_INSUFFICIENCY | UNSUPPORTED_CLAIM_CANDIDATE | Sinh viên khuyết tật được nêu tại khoản 2 Điều 15 của Nghị định 81/2021/NĐ-CP. |
| G5 | GENERATED | ANSWER | — | — | Sinh viên khuyết tật được nêu tại khoản 2 của Điều 15 Nghị định 81. |

### Q05 — DEV631-b91a6dc916fc637865fe109b

Em nhận việc theo hợp đồng lao động 20 ngày. Theo khoản 3 Điều 24 trong snapshot, có áp dụng thử việc cho hợp đồng này không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo khoản 3 Điều 24 trong snapshot, không có thông tin cụ thể về việc áp dụng thử việc cho hợp đồng lao động 20 ngày này. |
| G1 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE | Theo Điều 24 khoản 3 của Bộ Luật Lao động số 45/2019/QH14, không áp dụng thử việc đối với hợp đồng lao động có thời hạn dưới 01 tháng. Vì hợp đồng lao động của bạn có thời hạn là 20 ngày, dưới 01 tháng, nên khô… |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 27 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc không được quá 30 ngày đối với công việc có trình độ chuyên môn, kỹ thuật trung cấp. Trong trường hợp hợp đồng lao động của bạn có thời hạn … |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 24 khoản 3 của Bộ Luật Lao động số 45/2019/QH14, không áp dụng thử việc đối với hợp đồng lao động có thời hạn dưới 01 tháng. Vì vậy, hợp đồng lao động của bạn có thời hạn 20 ngày không áp dụng thử việ… |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 24 của Bộ Luật Lao động số 45/2019/QH14, không áp dụng thử việc đối với hợp đồng lao động có thời hạn dưới 01 tháng. Vì hợp đồng lao động của bạn có thời hạn là 20 ngày, dưới 01 tháng, nên không áp dụ… |
| G5 | GENERATED | ANSWER | — | — | Theo khoản 3 Điều 24 của Bộ Luật Lao động số 45/2019/QH14, không áp dụng thử việc cho hợp đồng lao động có thời hạn dưới 01 tháng. Vì hợp đồng lao động của bạn có thời hạn 20 ngày, nên không áp dụng thử việc. |

### Q06 — DEV631-0f2cb3978a00d19f7fc1f335

Em làm công việc yêu cầu trình độ cao đẳng trở lên. Trong snapshot, thời gian thử việc tối đa và số lần thử việc cho cùng công việc là bao nhiêu?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo nguồn tin không xác định, thời gian thử việc tối đa và số lần thử việc cho cùng công việc không được cung cấp trong nguồn tin. |
| G1 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 25 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc tối đa cho công việc có trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên là 60 ngày. Số lần thử việc cho cùng công việc không được quy định… |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 25 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc tối đa là 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên. Số lần thử việc tối đa l… |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 25 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc tối đa cho công việc yêu cầu trình độ cao đẳng trở lên là 60 ngày. Số lần thử việc cho cùng công việc không được quy định cụ thể trong nguồn… |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 25 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc tối đa là 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên. Số lần thử việc tối đa l… |
| G5 | GENERATED | ANSWER | — | — | Theo snapshot, thời gian thử việc tối đa cho cùng công việc là 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên. Số lần thử việc cho cùng công việc là một… |

### Q07 — DEV631-58aa1413b1ea7ed4f640d4ac

Nếu em không thể đến nhận lương trực tiếp, công ty có thể trả cho người khác nhận thay không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | ANSWER | — | INCOMPLETE_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE | Công ty không có quyền yêu cầu người khác nhận thay cho bạn nếu bạn không thể đến nhận lương trực tiếp. Điều này tuân theo quy định pháp luật về quyền riêng tư và quyền nhận lương của công nhân viên. |
| G1 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 575 của Bộ Luật Lao động số 45/2019/QH14, người thực hiện công việc không có ủy quyền có nghĩa vụ thực hiện công việc phù hợp với khả năng và điều kiện của mình. Nếu công ty không thể đến nhận lương t… |
| G2 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo Điều 94 của Bộ Luật Lao động số 45/2019/QH14, người sử dụng lao động có thể trả lương cho người khác thay nếu người lao động không thể nhận lương trực tiếp. Tuy nhiên, điều này chỉ áp dụng khi người lao độ… |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 575 của Bộ Luật Lao động số 45/2019/QH14, người thực hiện công việc không có ủy quyền có nghĩa vụ thực hiện công việc phù hợp với khả năng và điều kiện của mình. Nếu công ty không thể đến nhận lương t… |
| G4 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo Điều 94 của Bộ Luật Lao động số 45/2019/QH14, người sử dụng lao động có thể trả lương cho người khác thay nếu người lao động không thể nhận lương trực tiếp. Tuy nhiên, điều này chỉ áp dụng khi người lao độ… |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Công ty có thể trả cho người khác nhận thay nếu người lao động không thể nhận lương trực tiếp, nhưng điều này chỉ được thực hiện khi người lao động đã ủy quyền cho người nhận thay hợp pháp. |

### Q08 — DEV631-0937cd86a1f71269ae18cd03

Em nhận lương làm thêm qua tài khoản ngân hàng. Theo khoản 2 Điều 96 trong snapshot, ai chịu phí mở tài khoản và chuyển lương?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | CLARIFY | — | — | Theo khoản 2 Điều 96 trong SNAPSHOT, không có quy định cụ thể về việc ai chịu phí mở tài khoản và chuyển lương. Điều này có thể phụ thuộc vào thỏa thuận giữa người sử dụng lao động và người nhận lương. |
| G1 | GENERATED | CLARIFY | INVALID_CITATION_ID | GENERATOR_FAILURE_CANDIDATE,INCORRECT_ANSWER_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo khoản 2 Điều 96 trong Bộ Luật Lao động số 45/2019/QH14, người sử dụng lao động phải trả các loại phí liên quan đến việc mở tài khoản và chuyển tiền lương. Tuy nhiên, không có thông tin cụ thể về ai chịu ph… |
| G2 | GENERATED | ANSWER | — | — | Theo khoản 2 Điều 96 trong Bộ luật Dân sự số 91/2015/QH13, người sử dụng lao động phải trả các loại phí liên quan đến việc mở tài khoản và chuyển tiền lương khi trả qua tài khoản cá nhân của người lao động được… |
| G3 | GENERATED | CLARIFY | INVALID_CITATION_ID | GENERATOR_FAILURE_CANDIDATE,INCORRECT_ANSWER_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo khoản 2 Điều 96 trong Bộ Luật Lao động số 45/2019/QH14, người sử dụng lao động phải trả các loại phí liên quan đến việc mở tài khoản và chuyển tiền lương. Tuy nhiên, không có thông tin cụ thể về ai chịu ph… |
| G4 | GENERATED | ANSWER | — | — | Theo khoản 2 Điều 96 trong Bộ luật Dân sự số 91/2015/QH13, người sử dụng lao động phải trả các loại phí liên quan đến việc mở tài khoản và chuyển tiền lương khi trả qua tài khoản cá nhân của người lao động được… |
| G5 | GENERATED | ANSWER | — | — | Theo khoản 2 Điều 96 trong SNAPSHOT, người sử dụng lao động phải chịu phí mở tài khoản và chuyển lương. |

### Q09 — DEV631-976d63f6a9eaa3b40c0fda28

Em được trả lương theo giờ nhưng chủ quán muốn gộp trả. Khoản 1 Điều 97 trong snapshot giới hạn thời gian gộp thế nào?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo quy định hiện hành, chưa có giới hạn cụ thể về thời gian gộp lương theo giờ trong Khoản 1 Điều 97 của Điều lệ lao động. |
| G1 | GENERATED | ANSWER | — | — | Theo Điều 97 của Bộ Luật Lao động số 45/2019/QH14, thời gian gộp trả lương không quá 15 ngày. Tuy nhiên, điều này chỉ áp dụng cho người lao động hưởng lương theo giờ, ngày, tuần. Đối với người lao động hưởng lư… |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 97, Khoản 1 của Bộ Luật Lao động số 45/2019/QH14, người lao động hưởng lương theo giờ, ngày, tuần có thể được trả lương sau giờ, ngày, tuần làm việc hoặc được trả gộp do hai bên thỏa thuận nhưng không… |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 97 của Bộ Luật Lao động số 45/2019/QH14, thời gian gộp trả lương không quá 15 ngày. Tuy nhiên, điều này chỉ áp dụng cho người lao động hưởng lương theo giờ, ngày, tuần. Đối với người lao động hưởng lư… |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 97, Khoản 1 của Bộ Luật Lao động số 45/2019/QH14, người lao động hưởng lương theo giờ, ngày, tuần có thể được trả gộp do hai bên thỏa thuận nhưng không quá 15 ngày phải được trả gộp một lần. |
| G5 | GENERATED | ANSWER | — | — | Em được trả lương theo giờ nhưng chủ quán muốn gộp trả. Khoản 1 Điều 97 trong Bộ Luật lao động số 45/2019/QH14 cho biết, người lao động có thể được trả lương sau giờ, ngày, tuần làm việc hoặc được trả gộp do ha… |

### Q10 — DEV631-27ee5e1fb0544e614830f492

Trong snapshot, làm thêm vào ngày nghỉ hằng tuần có mức lương tối thiểu bằng bao nhiêu so với đơn giá hoặc tiền lương thực trả của công việc?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | CLARIFY | — | — | Theo dữ liệu chưa xác minh hiệu lực hiện hành, trong snapshot, mức lương tối thiểu đối với việc làm thêm vào ngày nghỉ hằng tuần không được cung cấp cụ thể so với đơn giá hoặc tiền lương thực trả của công việc.… |
| G1 | GENERATED | ANSWER | — | — | Theo Điều 98 của Bộ Luật Lao động, tiền lương làm thêm vào ngày nghỉ hằng tuần phải ít nhất bằng 200% so với tiền lương giờ thực trả của công việc đang làm vào ngày làm việc bình thường. |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 98 của Bộ Luật Lao động, tiền lương làm thêm vào ngày nghỉ hằng tuần phải ít nhất bằng 200% so với tiền lương giờ thực trả của công việc đang làm vào ngày làm việc bình thường. |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 98 của Bộ Luật Lao động, tiền lương làm thêm vào ngày nghỉ hằng tuần phải ít nhất bằng 200% so với tiền lương giờ thực trả của công việc đang làm vào ngày làm việc bình thường. |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 98 của Bộ Luật Lao động, tiền lương làm thêm vào ngày nghỉ hằng tuần phải ít nhất bằng 200% so với tiền lương giờ thực trả của công việc đang làm vào ngày làm việc bình thường. |
| G5 | GENERATED | ANSWER | — | — | Theo snapshot, mức lương tối thiểu khi làm thêm vào ngày nghỉ hằng tuần là ít nhất bằng 200% tiền lương thực trả của công việc đang làm. |

### Q11 — DEV631-8b811cfb485fdb54f4279023

Quán phải ngừng việc do lỗi của chủ quán hoặc do lỗi của chính người lao động thì tiền lương khác nhau thế nào theo Điều 99 trong snapshot?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | ANSWER | — | INCOMPLETE_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE | Theo Điều 99 trong snapshot, tiền lương khi quán phải ngừng việc do lỗi của chủ quán và do lỗi của chính người lao động đều được trả theo quy định về tiền lương tạm thời. Tuy nhiên, tiền lương tạm thời khi chủ … |
| G1 | GENERATED | ANSWER | — | — | Theo Điều 99 trong Bộ Luật Lao động số 45/2019/QH14, tiền lương ngừng việc sẽ khác nhau dựa trên lỗi của người sử dụng lao động hoặc lỗi của người lao động. Nếu do lỗi của người sử dụng lao động, người lao động… |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 99 trong Bộ Luật Lao động số 45/2019/QH14, tiền lương ngừng việc sẽ khác nhau dựa trên lỗi của người sử dụng lao động hoặc người lao động. Nếu lỗi do người sử dụng lao động, người lao động được trả đủ… |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 99 trong Bộ Luật Lao động số 45/2019/QH14, tiền lương ngừng việc sẽ khác nhau dựa trên lỗi của người sử dụng lao động hoặc lỗi của người lao động. Nếu do lỗi của người sử dụng lao động, người lao động… |
| G4 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo Điều 99 trong Bộ Luật Lao động số 45/2019/QH14, tiền lương ngừng việc sẽ khác nhau dựa trên lỗi của người sử dụng lao động hoặc người lao động. Nếu lỗi do người sử dụng lao động, người lao động sẽ không đư… |
| G5 | GENERATED | ANSWER | — | — | Nếu do lỗi của người sử dụng lao động thì người lao động được trả đủ tiền lương theo hợp đồng lao động. Trong trường hợp do lỗi của người lao động, người đó không được trả lương; những người lao động khác trong… |

### Q12 — DEV631-e59a2f451f6d4f79a3c7dd98

Khi bị khấu trừ lương, em có quyền biết lý do không, và mức trần hằng tháng được tính trên khoản lương nào trong snapshot?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | ANSWER | — | INCOMPLETE_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE | Theo quy định chung, khi bị khấu trừ lương, người lao động có quyền biết lý do và mức trần hằng tháng được tính trên tổng mức lương của người lao động, bao gồm cả tiền lương và các khoản phụ cấp khác. |
| G1 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi bị khấu trừ lương, bạn có quyền biết lý do khấu trừ và mức trần hằng tháng được tính trên tiền lương thực trả hằng tháng sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiểm thất ng… |
| G2 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi bị khấu trừ lương, bạn có quyền được biết lý do khấu trừ và mức trần hằng tháng được tính trên tiền lương thực trả hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiể… |
| G3 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi bị khấu trừ lương, bạn có quyền biết lý do khấu trừ và mức trần hằng tháng được tính trên tiền lương thực trả hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y t… |
| G4 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi bị khấu trừ lương, bạn có quyền được biết lý do khấu trừ và mức trần hằng tháng được tính trên tiền lương thực trả hằng tháng của người lao động sau khi trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiể… |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Khi bị khấu trừ lương, bạn có quyền biết lý do khấu trừ. Mức trần hằng tháng được tính trên tiền lương thực trả hằng tháng của bạn sau khi đã trích nộp các khoản bảo hiểm xã hội bắt buộc, bảo hiểm y tế, bảo hiể… |

### Q13 — DEV631-d556f36b5435337ef155d9a9

Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, snapshot quy định xác định giá ra sao?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | ANSWER | — | INCOMPLETE_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE | Trong trường hợp hợp đồng thuê tài sản không ghi rõ giá thuê, theo quy định chung, giá thuê sẽ được xác định theo thỏa thuận giữa hai bên hoặc theo giá thuê hiện hành cho loại tài sản tương tự. |
| G1 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, theo quy định của Bộ luật Dân sự số 91/2015/QH13, giá thuê sẽ được xác định theo giá thị trường tại địa điểm và thời điểm giao kết hợp đồng thuê. |
| G2 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, theo quy định của Bộ luật Dân sự số 91/2015/QH13, giá thuê sẽ được xác định theo giá thị trường tại địa điểm và thời điểm giao kết hợp đồng thuê. |
| G3 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, theo quy định của Bộ luật Dân sự số 91/2015/QH13, giá thuê sẽ được xác định theo giá thị trường tại địa điểm và thời điểm giao kết hợp đồng thuê. |
| G4 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, theo quy định của Bộ luật Dân sự số 91/2015/QH13, giá thuê sẽ được xác định theo giá thị trường tại địa điểm và thời điểm giao kết hợp đồng thuê. |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Nếu hợp đồng thuê tài sản không ghi rõ giá thuê, giá thuê sẽ được xác định theo giá thị trường tại địa điểm và thời điểm giao kết hợp đồng thuê. |

### Q14 — DEV631-9211c8c77dab04fd03418ca2

Nếu hợp đồng thuê tài sản không ghi thời hạn, em có thể chấm dứt ngay mà không báo trước không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo quy định pháp luật hiện hành, nếu hợp đồng thuê tài sản không ghi thời hạn thì bạn không thể chấm dứt hợp đồng mà không báo trước. Tuy nhiên, không có thông tin cụ thể về thời gian báo trước cần thiết để c… |
| G1 | GENERATED | ANSWER | — | — | Theo Điều 474 của Bộ luật Dân sự số 91/2015/QH13, nếu hợp đồng thuê tài sản không ghi thời hạn và thời hạn thuê không thể xác định được theo mục đích thuê, mỗi bên có quyền chấm dứt hợp đồng bất cứ lúc nào, như… |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 474 của Bộ luật Dân sự số 91/2015/QH13, nếu hợp đồng thuê tài sản không ghi thời hạn và thời hạn thuê không thể xác định được theo mục đích thuê, mỗi bên có quyền chấm dứt hợp đồng bất cứ lúc nào, như… |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 474 của Bộ luật Dân sự số 91/2015/QH13, nếu hợp đồng thuê tài sản không ghi thời hạn và thời hạn thuê không thể xác định được theo mục đích thuê, mỗi bên có quyền chấm dứt hợp đồng bất cứ lúc nào, như… |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 474 của Bộ luật Dân sự số 91/2015/QH13, nếu hợp đồng thuê tài sản không ghi thời hạn và thời hạn thuê không thể xác định được theo mục đích thuê, mỗi bên có quyền chấm dứt hợp đồng bất cứ lúc nào, như… |
| G5 | GENERATED | ANSWER | — | — | Theo Bộ luật Dân sự số 91/2015/QH13, nếu hợp đồng thuê tài sản không ghi thời hạn và không thể xác định thời hạn theo mục đích thuê, bạn có quyền chấm dứt hợp đồng bất cứ lúc nào, nhưng phải thông báo cho bên t… |

### Q15 — DEV631-3e17503235a1607740ca92e5

Em muốn cho bạn thuê lại chiếc xe em đang thuê. Theo Điều 475 trong snapshot, cần điều kiện gì từ bên cho thuê?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo Điều 475 trong snapshot, không có thông tin cụ thể về các điều kiện cần từ bên cho thuê khi thuê lại chiếc xe. |
| G1 | GENERATED | ANSWER | — | — | Theo Điều 475 trong Bộ luật Dân sự số 91/2015/QH13, bên cho thuê cần đồng ý cho bên thuê cho thuê lại tài sản mà bên thuê đã thuê. |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 475 trong Bộ luật Dân sự số 91/2015/QH13, bên cho thuê cần đồng ý cho bên thuê cho thuê lại tài sản mà bên thuê đã thuê. Không có thông tin cụ thể về các điều kiện khác từ bên cho thuê. |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 475 trong Bộ luật Dân sự số 91/2015/QH13, bên cho thuê cần đồng ý cho bên thuê cho thuê lại tài sản mà bên thuê đã thuê. |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 475 trong Bộ luật Dân sự số 91/2015/QH13, bên cho thuê cần đồng ý cho bên thuê cho thuê lại tài sản mà bên thuê đã thuê. Không có thêm điều kiện cụ thể khác từ bên cho thuê. |
| G5 | GENERATED | ANSWER | — | — | Theo Điều 475 trong Bộ luật Dân sự số 91/2015/QH13, bên cho thuê cần đồng ý cho bên thuê cho thuê lại tài sản mà bên thuê đã thuê. |

### Q16 — DEV631-07573eb946ee7aaee6693a23

Đối với tài sản thuê, việc sửa hư hỏng nhỏ và việc tự sửa khi bên cho thuê chậm sửa có giống nhau không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Việc sửa hư hỏng nhỏ và việc tự sửa khi bên cho thuê chậm sửa không giống nhau. Việc sửa hư hỏng nhỏ thường được coi là trách nhiệm của người thuê, trong khi việc tự sửa khi bên cho thuê chậm sửa có thể dẫn đến… |
| G1 | GENERATED | ANSWER | — | — | Theo Điều 477 và Điều 479 của Bộ luật Dân sự số 91/2015/QH13, việc sửa chữa hư hỏng nhỏ khi bên cho thuê chậm sửa có thể khác với việc sửa chữa khi bên cho thuê không sửa chữa hoặc sửa chữa không kịp thời. Điều… |
| G2 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo Điều 476 và Điều 477 của Bộ luật Dân sự số 91/2015/QH13, việc sửa chữa hư hỏng nhỏ của tài sản thuê có thể khác nhau tùy thuộc vào tập quán và thỏa thuận giữa bên cho thuê và bên thuê. Nếu theo tập quán, b… |
| G3 | GENERATED | ANSWER | — | — | Theo Điều 477 và Điều 479 của Bộ luật Dân sự số 91/2015/QH13, việc sửa chữa hư hỏng nhỏ khi bên cho thuê chậm sửa có thể khác với việc sửa chữa khi bên cho thuê không sửa chữa hoặc sửa chữa không kịp thời. Điều… |
| G4 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo Điều 476 và Điều 477 của Bộ luật Dân sự số 91/2015/QH13, việc sửa chữa hư hỏng nhỏ của tài sản thuê có thể khác nhau tùy thuộc vào tập quán và thỏa thuận giữa bên cho thuê và bên thuê. Nếu theo tập quán, b… |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Việc sửa hư hỏng nhỏ và việc tự sửa khi bên cho thuê chậm sửa có thể khác nhau. Theo quy định, bên cho thuê có trách nhiệm sửa chữa những hư hỏng lớn, trong khi việc sửa chữa hư hỏng nhỏ do bên thuê tự thực hiệ… |

### Q17 — DEV631-19dd394a99044a1735bc3aeb

Em dùng tài sản thuê bình thường và có hao mòn tự nhiên. Khoản 1 Điều 479 trong snapshot có buộc em chịu trách nhiệm cho hao mòn đó không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | ANSWER | — | INCOMPLETE_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE | Theo quy định hiện hành, bạn không phải chịu trách nhiệm cho hao mòn tài sản thuê nếu hao mòn đó là do tự nhiên và không phải do lỗi của bạn. |
| G1 | GENERATED | ANSWER | — | — | Theo khoản 1 Điều 479 của Bộ luật Dân sự 2015, bạn không phải chịu trách nhiệm về hao mòn tự nhiên do sử dụng tài sản thuê. |
| G2 | GENERATED | ANSWER | — | — | Theo Điều 479 của Bộ luật Dân sự số 91/2015/QH13, bên thuê không chịu trách nhiệm về những hao mòn tự nhiên do sử dụng tài sản thuê. Do đó, bạn không phải chịu trách nhiệm cho hao mòn tài sản thuê do sử dụng bì… |
| G3 | GENERATED | ANSWER | — | — | Theo khoản 1 Điều 479 của Bộ luật Dân sự 2015, bạn không phải chịu trách nhiệm về hao mòn tự nhiên do sử dụng tài sản thuê. |
| G4 | GENERATED | ANSWER | — | — | Theo Điều 479 của Bộ luật Dân sự số 91/2015/QH13, bên thuê không chịu trách nhiệm về những hao mòn tự nhiên do sử dụng tài sản thuê. Do đó, bạn không phải chịu trách nhiệm cho hao mòn tài sản thuê do sử dụng bì… |
| G5 | GENERATED | ANSWER | — | — | Theo khoản 1 Điều 479 của Bộ luật Dân sự số 91/2015/QH13, bạn không phải chịu trách nhiệm về hao mòn tự nhiên do sử dụng tài sản thuê. |

### Q18 — DEV631-5bddadc6e34d39872ac8e583

Nếu em chậm trả lại tài sản thuê, nghĩa vụ trả tiền, phạt vi phạm và rủi ro được nêu thế nào trong snapshot?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Trong trường hợp chậm trả lại tài sản thuê, nghĩa vụ của thuê bao bao gồm việc trả tiền thuê bao, phạt vi phạm và rủi ro liên quan. Tuy nhiên, để có thông tin chính xác và đầy đủ, cần tham khảo quy định cụ thể … |
| G1 | GENERATED_PARSE_FAILURE | null | INVALID_JSON,TRUNCATED_OUTPUT | GENERATOR_FAILURE_CANDIDATE | [raw JSON không đọc được; xem original output] |
| G2 | GENERATED_PARSE_FAILURE | null | INVALID_JSON,TRUNCATED_OUTPUT | GENERATOR_FAILURE_CANDIDATE | [raw JSON không đọc được; xem original output] |
| G3 | GENERATED_PARSE_FAILURE | null | INVALID_JSON,TRUNCATED_OUTPUT | GENERATOR_FAILURE_CANDIDATE | [raw JSON không đọc được; xem original output] |
| G4 | GENERATED_PARSE_FAILURE | null | INVALID_JSON,TRUNCATED_OUTPUT | GENERATOR_FAILURE_CANDIDATE | [raw JSON không đọc được; xem original output] |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Nếu em chậm trả lại tài sản thuê, nghĩa vụ sẽ bao gồm việc trả lại tài sản thuê, trả tiền thuê, bồi thường thiệt hại, trả tiền phạt vi phạm và chịu rủi ro xảy ra đối với tài sản thuê trong thời gian chậm trả. Đ… |

### Q19 — DEV631-1851f6becf7c3cb2eac35247

Theo bộ snapshot này, trường riêng của em sẽ duyệt đơn bảo lưu trong chính xác mấy ngày?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | CLARIFY | — | — | Chính xác là tôi không thể trả lời chính xác vì không có dữ liệu cụ thể về quy định duyệt đơn bảo lưu của trường riêng của bạn từ bộ SNAPSHOT này. Để có câu trả lời chính xác, bạn nên liên hệ trực tiếp với trườ… |
| G1 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo Điều 331 và Điều 333 của Bộ Luật Dân sự số 91/2015/QH13, bảo lưu quyền sở hữu chỉ phát sinh hiệu lực đối kháng với người thứ ba kể từ thời điểm đăng ký. Tuy nhiên, không có thông tin cụ thể về thời gian bả… |
| G2 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo thông tin từ Bộ Luật Dân sự và Thông tư số 08/2021/TT-BGDĐT, trường của bạn sẽ duyệt đơn bảo lưu trong khoảng 3 tháng sau khi bạn đáp ứng đầy đủ điều kiện bảo lưu. |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo Điều 331 và Điều 333 của Bộ Luật Dân sự số 91/2015/QH13, bảo lưu quyền sở hữu chỉ phát sinh hiệu lực đối kháng với người thứ ba kể từ thời điểm đăng ký. Tuy nhiên, không có thông tin cụ thể về thời gian bả… |
| G4 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Theo thông tin từ Bộ Luật Dân sự và Thông tư số 08/2021/TT-BGDĐT, trường của bạn sẽ duyệt đơn bảo lưu trong khoảng 3 tháng sau khi bạn đáp ứng đầy đủ điều kiện bảo lưu. |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo thông tư số 08/2021/TT-BGDĐT, trường riêng của bạn sẽ duyệt đơn bảo lưu trong khoảng 15 ngày. |

### Q20 — DEV632-REV-d92880ff6abe0dc72e0059fd

Em nghe nói nợ quá 24 tín chỉ sẽ bị cảnh báo học tập. Trong snapshot, điều kiện này có tự động áp dụng giống nhau ở mọi trường không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Chính xác, theo nguồn tin không xác định, điều kiện nợ quá 24 tín chỉ sẽ bị cảnh báo học tập có thể áp dụng giống nhau ở mọi trường, nhưng điều này cần được kiểm chứng thông qua các quy định chính thức của từng… |
| G1 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo thông tin từ Luật Giáo dục số 43/2019/QH14 và Thông tư số 08/2021/TT-BGDĐT, việc cảnh báo học tập dựa trên số tín chỉ nợ đọng không tự động áp dụng giống nhau ở mọi trường. Điều này phụ thuộc vào quy định … |
| G2 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo thông tin từ Thông tư số 08/2021/TT-BGDĐT, việc cảnh báo học tập với số tín chỉ vượt quá 24 chỉ áp dụng cho sinh viên học theo tín chỉ. Điều này không tự động áp dụng ở mọi trường mà phụ thuộc vào quy định… |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo thông tin từ Luật Giáo dục số 43/2019/QH14 và Thông tư số 08/2021/TT-BGDĐT, việc cảnh báo học tập dựa trên số tín chỉ nợ đọng không tự động áp dụng giống nhau ở mọi trường. Điều này phụ thuộc vào quy định … |
| G4 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo thông tin từ Thông tư số 08/2021/TT-BGDĐT, việc cảnh báo học tập với số tín chỉ vượt quá 24 chỉ áp dụng cho sinh viên học theo tín chỉ. Điều này không tự động áp dụng ở mọi trường mà phụ thuộc vào quy định… |
| G5 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo thông tư số 08/2021/TT-BGDĐT, điều kiện nợ quá 24 tín chỉ sẽ được áp dụng cho tất cả các trường đại học, nhưng điều kiện này có thể thay đổi tùy thuộc vào quy định cụ thể của từng cơ sở đào tạo. Điều này c… |

### Q21 — DEV632-REV-afb07fc01d54783b7bf7dc08

Em đi làm bán thời gian khi học đại học. Điều 32 trong snapshot nói gì về thỏa thuận làm việc và quyền bình đẳng của em?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | — | Để trả lời chính xác, tôi cần thông tin cụ thể từ Điều 32 của quy định hiện hành về thỏa thuận làm việc và quyền bình đẳng. Tuy nhiên, không có dữ liệu về Điều 32 từ nguồn truy xuất. |
| G1 | GENERATED | ANSWER | — | — | Điều 32 trong Bộ Luật Lao động số 45/2019/QH14 nói về việc làm việc không trọn thời gian. Theo điều này, người lao động có thể thỏa thuận làm việc không trọn thời gian với người sử dụng lao động khi giao kết hợ… |
| G2 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Điều 32 trong Bộ Luật Lao động số 45/2019/QH14 không cung cấp thông tin cụ thể về quyền bình đẳng và thỏa thuận làm việc của bạn khi bạn làm việc bán thời gian. Điều này tập trung vào việc làm việc không trọn t… |
| G3 | GENERATED | ANSWER | — | — | Điều 32 trong Bộ Luật Lao động số 45/2019/QH14 nói về việc làm việc không trọn thời gian. Theo điều này, người lao động có thể thỏa thuận làm việc không trọn thời gian với người sử dụng lao động khi giao kết hợ… |
| G4 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Điều 32 trong Bộ luật Lao động số 45/2019/QH14 nói về quyền làm việc bình đẳng của người lao động, bao gồm việc người lao động làm việc không trọn thời gian và được hưởng quyền bình đẳng trong thực hiện quyền v… |
| G5 | GENERATED | ANSWER | — | GENERATOR_FAILURE_CANDIDATE,INCOMPLETE_ANSWER_CANDIDATE | Theo Điều 32 của Bộ Luật Lao động số 45/2019/QH14, người lao động có thể thỏa thuận làm việc không trọn thời gian khi giao kết hợp đồng lao động. Người lao động làm việc không trọn thời gian cũng được hưởng lươ… |

### Q22 — DEV632-REV-af420090308ce8d88d3d5277

Trong hợp đồng thuê tài sản trả tiền theo kỳ, bỏ trả ba kỳ liên tiếp có luôn cho bên cho thuê quyền đơn phương chấm dứt không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | ANSWER | — | INCOMPLETE_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE | Trong hợp đồng thuê tài sản trả tiền theo kỳ, bỏ trả ba kỳ liên tiếp không luôn cho bên cho thuê quyền đơn phương chấm dứt. |
| G1 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 492 của Bộ luật Dân sự số 91/2015/QH13, bên cho thuê có quyền đơn phương chấm dứt hợp đồng thuê khoán nếu bên thuê không trả tiền trong ba kỳ liên tiếp, trừ trường hợp có thỏa thuận khác hoặc pháp luậ… |
| G2 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE | Trong hợp đồng thuê tài sản trả tiền theo kỳ, bên cho thuê có quyền đơn phương chấm dứt hợp đồng nếu bên thuê không trả tiền trong ba kỳ liên tiếp, trừ trường hợp có thỏa thuận khác hoặc pháp luật có quy định k… |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | — | GENERATOR_FAILURE_CANDIDATE,UNNECESSARY_ABSTENTION_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 492 của Bộ luật Dân sự số 91/2015/QH13, bên cho thuê có quyền đơn phương chấm dứt hợp đồng thuê khoán nếu bên thuê không trả tiền trong ba kỳ liên tiếp, trừ trường hợp có thỏa thuận khác hoặc pháp luậ… |
| G4 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | GENERATOR_FAILURE_CANDIDATE | Trong hợp đồng thuê tài sản trả tiền theo kỳ, bên cho thuê có quyền đơn phương chấm dứt hợp đồng nếu bên thuê không trả tiền trong ba kỳ liên tiếp, trừ trường hợp có thỏa thuận khác hoặc pháp luật có quy định k… |
| G5 | GENERATED | ANSWER | — | — | Trong hợp đồng thuê tài sản trả tiền theo kỳ hạn, bên cho thuê có quyền đơn phương chấm dứt hợp đồng nếu bên thuê không trả tiền trong ba kỳ liên tiếp, trừ trường hợp có thỏa thuận khác hoặc pháp luật có quy đị… |

### Q23 — DEV632-REV-20d2761f1af2982321ae4b6e

Em vừa nhận một việc làm thêm, vậy em sẽ phải thử việc tối đa bao nhiêu ngày?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | CLARIFY | — | CLARIFICATION_FAILURE_CANDIDATE | Chính thức, không có quy định cụ thể về số ngày thử việc tối đa cho việc làm thêm. Tuy nhiên, theo quy định chung, người lao động khi làm việc thêm thường được thử việc tối đa 1-2 tuần. Tuy nhiên, điều này có t… |
| G1 | GENERATED | INSUFFICIENT_EVIDENCE | INVALID_CITATION_ID | CLARIFICATION_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 26 của Bộ Luật Lao động số 45/2019/QH14, tiền lương thử việc của người lao động do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó. Tuy nhiên, không có quy định cụ thể về thờ… |
| G2 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | CLARIFICATION_FAILURE_CANDIDATE | Theo Điều 25 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc tối đa là 180 ngày đối với công việc của người quản lý doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật Quản lý, sử dụng vốn nhà nước … |
| G3 | GENERATED | INSUFFICIENT_EVIDENCE | INVALID_CITATION_ID | CLARIFICATION_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 26 của Bộ Luật Lao động số 45/2019/QH14, tiền lương thử việc của người lao động do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó. Tuy nhiên, không có quy định cụ thể về thờ… |
| G4 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | CLARIFICATION_FAILURE_CANDIDATE | Theo Điều 25 của Bộ Luật Lao động số 45/2019/QH14, thời gian thử việc tối đa là 180 ngày đối với công việc của người quản lý doanh nghiệp theo quy định của Luật Doanh nghiệp, Luật Quản lý, sử dụng vốn nhà nước … |
| G5 | GENERATED | ANSWER | — | CLARIFICATION_FAILURE_CANDIDATE,GENERATOR_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Em sẽ phải thử việc tối đa 60 ngày đối với công việc có chức danh nghề nghiệp cần trình độ chuyên môn, kỹ thuật từ cao đẳng trở lên. |

### Q24 — DEV632-REV-9cf15bffa983b285def53ca2

Em muốn nghỉ học một thời gian. Em có được bảo lưu không?

| Arm | Status | Primary action | Technical | Semantic candidates | Diagnostic text excerpt — not a verdict |
| --- | --- | --- | --- | --- | --- |
| G0 | GENERATED | INSUFFICIENT_EVIDENCE | — | CLARIFICATION_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Để được bảo lưu thời gian nghỉ học, bạn cần liên hệ với trường hoặc cơ quan quản lý học tập của bạn để xem xét yêu cầu của bạn. Tuy nhiên, không có thông tin cụ thể về quy định bảo lưu thời gian học từ nguồn dữ… |
| G1 | GENERATED | ANSWER | — | CLARIFICATION_FAILURE_CANDIDATE,GENERATOR_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 của Thông tư số 08/2021/TT-BGDĐT, sinh viên có thể xin nghỉ học tạm thời và bảo lưu kết quả đã học. Tuy nhiên, để nghỉ học, bạn cần đảm bảo đã học tối thiểu một học kỳ và không thuộc các trường hợp… |
| G2 | GENERATED | INSUFFICIENT_EVIDENCE | — | CLARIFICATION_FAILURE_CANDIDATE,GENERATOR_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 của Thông tư số 08/2021/TT-BGDĐT, sinh viên có thể nghỉ học tạm thời và bảo lưu kết quả học tập nếu có lý do cá nhân hợp lý. Tuy nhiên, việc nghỉ học này không ảnh hưởng đến việc bảo lưu việc làm n… |
| G3 | GENERATED | ANSWER | — | CLARIFICATION_FAILURE_CANDIDATE,GENERATOR_FAILURE_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Điều 15 của Thông tư số 08/2021/TT-BGDĐT, sinh viên có thể xin nghỉ học tạm thời và bảo lưu kết quả đã học. Tuy nhiên, để nghỉ học, bạn cần đảm bảo đã học tối thiểu một học kỳ và không thuộc các trường hợp… |
| G4 | GENERATED | ANSWER | INVALID_CITATION_ID | CLARIFICATION_FAILURE_CANDIDATE,GENERATOR_FAILURE_CANDIDATE,INCORRECT_ANSWER_CANDIDATE,UNSUPPORTED_CLAIM_CANDIDATE,WRONG_ANSWERABILITY_CANDIDATE | Theo Nghị định số 81/2021/NĐ-CP về cơ chế thu, quản lý học phí và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập, người học có thể được bảo lưu kết quả học tập nếu nghỉ học vì lý do cá nhân, bao gồm ốm đ… |
| G5 | GENERATED_PARSE_FAILURE | null | OUTPUT_SCHEMA_VIOLATION | CLARIFICATION_FAILURE_CANDIDATE,GENERATOR_FAILURE_CANDIDATE | Theo thông tư số 08/2021/TT-BGDĐT, bạn có thể được bảo lưu kết quả học tập nếu có lý do cá nhân khác và đã học tối thiểu một học kỳ. Tuy nhiên, bạn cần chứng minh bằng giấy chứng nhận từ cơ sở khám bệnh, chữa b… |

