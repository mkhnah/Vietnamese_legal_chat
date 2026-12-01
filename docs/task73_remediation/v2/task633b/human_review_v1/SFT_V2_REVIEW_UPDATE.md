# SFT v2 update after the submitted pilot review

**REVIEW SIGNAL AVAILABLE FOR24 OUTPUTS; TRAINING RELEASE STILL BLOCKED.** Bổ sung vào kế hoạch finalization_v1, không overwrite plan/reference/raw output/review cũ.4 ACCEPT/20 NEEDS_CORRECTION là assessments trên fixed purposive pilot, không phải20 hallucinations hoặc measured population accuracy.

| Review evidence | Training objective hypothesis | Intervention boundary |
|---|---|---|
|Clarification thử việc:6/6 NEEDS_CORRECTION; G5 vẫn chọn60 ngày | Hỏi điều kiện cần thiết, giữ conditional rules, không biến một nhánh thành kết luận cho người hỏi | SFT clarification/answerability examples **ngoài protected benchmark** sau review; không dùng chính câu pilot/correction làm sample |
|Thời hạn bảo lưu:6/6 NEEDS_CORRECTION; confusion học tập/quyền sở hữu, unsupported3 tháng/15 ngày | Sense disambiguation; không chuyển số ở điều khác thành deadline; ask school/rules or abstain | Retrieval relevance/context negatives + generator grounding, không chỉ sửa action enum |
|Rental-return retrieved arms: actor/exception scope, unrelated provisions, verbosity/truncation | Actor/obligation binding, phạt chỉ khi có thỏa thuận, concise complete JSON | Semantic SFT + prompt/output-format ablations; giữ512-token primary history, không sửa outputs |
|NĐ81G3/G4 fact correct nhưng grounding/citation0 theo reviewer | Cite only supported nonempty evidence, trace cross-reference with reviewer-approved sufficiency | Annotation/context/citation quality; không dạy model “canonical missing = luôn abstain” hoặc phủ nhận mọi alternate support |
|4 ACCEPT ở cụ thểG1/G2/G5 contexts | Preserve directly supported concise responses | Không tự promote thành train examples, copy scores sang context khác hoặc mở Gold gate |

Technical findings toàn144 vẫn là11 enum failures,4 malformed/truncated JSON và1 Markdown fence; review bổ sung semantics cho24, không thay primary parser results. Correct action có thể đi cùng wrong answer, hoặc correct fact có thể đi cùng weak grounding; objectives phải giữ các trục này riêng.20 corrections không được dùng làm một nhãn nhị phân “hallucination” chung.

Hai nhóm scores khác trên exact model-visible content còn chờ adjudication. Không dùng chênh G2/G4 hoặc G1/G3 từ những nhóm đó để chọn model/config, đặt quotas hay claim superiority. Rationale của một submitted reviewer không là independent second review hoặc current-law verification.120 outputs khác vẫn chưa có semantic judgments; payer/study-leave candidates ngoài pilot chưa được review ở lượt này.

Kế hoạch composition/recipe trước đây tiếp tục là proposal: source-grounded synthesis, conditions/exceptions, clarification, reviewed insufficient-evidence contexts, citation alignment và strict concise schema. Chưa đổi ratios thành actual sample counts, chưa tạo datasets/messages/exports.70 research candidates vẫn không là approved training release; known7 context-source overlaps/41 target-family overlaps, protected21 target sources/137 input sources và holdout437 vẫn phải xử lý theo exposure/component policy.

Không đưa24 development questions/references,144 outputs hoặc các rationale/corrections/paraphrases của chúng vào train/val. Cần independent benchmark protection/freeze trước SFT expansion, complete alias/dependency/semantic leakage audit, approved payload/reviewer authority và strict migration hợp lệ. Training budget/steps/supervised tokens chưa freeze. Inference T4 PASS không thay backward smoke; no actual fine-tuning trong lượt này.

Matched future protocol giữ base/revision/tokenizer/prompts/contexts/decoding/parser/output cap cố định giữa base và fresh adapter; prompt/parser/context fixes cần arms riêng. Khóa checkpoint trên validation/development rồi final independent test; không tune theo test labels. Giữ NA denominators và adjudication receipts, không chuyển ordinal scores thành population legal accuracy.
