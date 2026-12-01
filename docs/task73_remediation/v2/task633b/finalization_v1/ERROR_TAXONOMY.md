# Error taxonomy — observed technical conditions versus semantic candidates

Primary unit là một request/output, liên kết question ID và arm.144 requests từ24 câu ×6 arms; lỗi cùng câu giữa các arms là paired, không độc lập. Không cộng các nhãn chồng lấn để suy tổng số outputs lỗi.

| Label | Rule / meaning | Status |
| --- | --- | --- |
| INVALID_JSON | Strict JSON decode nguyên raw thất bại; gồm1 Markdown wrapper +4 malformed/truncated JSON | Technical observed |
| MARKDOWN_CODE_FENCE | Raw bắt đầu bằng outer code fence; subset INVALID_JSON trong lần chạy này | Technical observed |
| OUTPUT_SCHEMA_VIOLATION | JSON đọc được nhưng frozen four-field schema/types/action enum sai | Technical observed;11 enums |
| TRUNCATED_OUTPUT | 512 output tokens và không kết thúc EOS; producer possibly_truncated; không tự suy lỗi semantics | Technical observed;4 |
| INVALID_CITATION_ID | Frozen parser thành công nhưng citations không thuộc exact labels được cấp hoặc vi phạm G0 rule | Technical observed;5; null trên parse failures |
| MISSING_CITATION | Parsed RAG ANSWER nhưng citations rỗng; separate presence screen, không sửa frozen parser | Technical observed;0 trên eligible outputs |
| RETRIEVAL_CONTEXT_INSUFFICIENCY | Required ANNOTATED canonical spans chưa đủ trong non-G0 ANSWERABLE input | Observed annotation-coverage deficit; NOT semantic insufficiency verdict |
| UNSUPPORTED_CLAIM_CANDIDATE | ANSWER khi required annotated evidence thiếu/no-context, hoặc narrow source-attribution anomaly | Requires human review; alternative Article19 support can invalidate this screen |
| INCORRECT_ANSWER_CANDIDATE | Narrow study-leave document attribution or payer/internal contradiction screen | AI proposal only |
| INCOMPLETE_ANSWER_CANDIDATE | Lexical cues hand-specified from frozen reference missing; synonyms/implicit facts cause false positives | AI proposal only; not facet-level semantic grading |
| WRONG_ANSWERABILITY_CANDIDATE | Action differs from frozen question stratum; complete annotated evidence required for unnecessary-abstention screen | AI proposal only; question-level answerability differs from per-context answerability |
| UNNECESSARY_ABSTENTION_CANDIDATE | ANSWERABLE + complete annotated evidence + CLARIFY/INSUFFICIENT_EVIDENCE | AI proposal only |
| CLARIFICATION_FAILURE_CANDIDATE | Clarification stratum action/explicit request-for-info cue missing | AI proposal only; conditional explanations may be adequate |
| GENERATOR_FAILURE_CANDIDATE | Technical format failure or semantic candidate while required annotated evidence complete | Attribution candidate only; full semantic dependency closure UNKNOWN |

Per-request ledger giữ primary parse/action/citation fields, candidate notes, context spans/missing annotations và separate diagnostic JSON. `raw_text_sha256`/`context_text_sha256` là SHA256 của **canonical JSON scalar** để so equality; raw ZIP/file hashes và record_digest bảo vệ bytes nguồn. Không dùng các trường này như raw-UTF8 text hashes.

Candidate counts là số outputs được **screen để xem lại**, không là semantic/legal error rates. Không có flag không có nghĩa PASS semantic. Human review vẫn0. Không có current-law certification.

Diagnostic normalization chỉ strip một outer ```json fence rồi chạy lại strict schema. Không đổi enum, không sửa newline/quote, không sinh lại câu trả lời, không đưa kết quả diagnostic vào primary numerator/denominator. Answerability trong invalid-schema JSON được xem dưới diagnostic-only, không promote thành primary action.
