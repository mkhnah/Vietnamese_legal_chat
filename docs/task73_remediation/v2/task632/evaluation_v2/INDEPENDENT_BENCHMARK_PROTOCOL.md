# Independent benchmark và grounded generation — proposal sau development

Đây là protocol đề xuất, chưa có independent Gold, chưa chạy generation hoặc official test. Development scores không dùng làm bằng chứng scientific superiority; cấu hình chọn ở [configuration rationale](CONFIGURATION_SELECTION.md) cần được khóa trước test.

## Sampling và exposure

Đề xuất 150 câu sau pilot annotation độc lập: mỗi domain education/labor/housing khoảng50; ANSWERABLE110, CLARIFICATION20, UNANSWERABLE20, phân tầng direct lookup, clause-specific, conditions/exceptions, numerical/temporal, multi-clause và practical application. Quota là mục tiêu thiết kế, không ép mẫu thiếu căn cứ để đạt số lượng. Không tái sử dụng 24 câu development, 70 accepted SFT, proposals hoặc paraphrase gần của chúng.

Lấy source-family theo document catalog, thêm dependency và alias closure trước khi chia nhóm. Rà exposure với toàn bộ SFT, development, legacy benchmark và holdout414/423/437; giữ các holdouts và provenance hiện có. Chưa đủ nhiều unseen document families trong corpus hiện tại thì không tuyên bố unseen-family generalization. Muốn thêm corpus phải có authorization/admission riêng; không đưa QĐ2699 chưa admitted vào nghiên cứu này.

Hai người review độc lập nếu có thể, ít nhất một người đủ chuyên môn cho tranh chấp semantics; adjudication ghi người/thời điểm/rationale và exact payload/source digests. Không tự tạo expert approval. Mỗi reference ghi subject, condition, exception, AND/OR, số liệu/thời điểm, dependency support và answerability; canonical evidence chỉ dùng làm denominator khi được review rõ phạm vi. Freeze inventory, annotations, queries, scoring policy và source-family grouping trước khi thử official test.

## Configuration và generation

Chọn retrieval/context configuration chỉ từ development theo criterion đã ghi trước scores; giữ một cấu hình chính và các ablations đăng ký trước. Không tuning bằng independent test. Dùng same corpus/model/index/filter với every configuration; báo depth100 mỗi branch, hybrid pool tối đa200, final K và context tokens tách biệt.

Giai đoạn generation đề xuất dùng một base model đã pin revision, không fine-tuning trong task này. Model cụ thể chưa được nghiệm thu runtime/generation ở đây. Đếm lại context bằng generation tokenizer, không chuyển thẳng BGE2048 thành generation2048. Budget đề xuất cho lượt kế tiếp: canonical context tối đa2048 generation tokens và max_new_tokens512; phải kiểm prompt+query+headers+context+answer allowance không vượt model window trước khi chạy. Pin tokenizer, prompt, decoding, seed, dependency environment và cache/cold-warm state. Không tải weights hoặc truy cập Drive/Colab trong task hiện tại.

Prompt yêu cầu trả lời theo snapshot được cấp, trích source/article/clause, giữ actor/conditions/exceptions, hỏi lại khi thiếu dữ kiện, abstain khi thiếu evidence. Không điền kiến thức ngoài context; grounded generation không chứng nhận luật hiện hành. Ghi mọi overflow và cách loại bundle, không cắt legal text âm thầm.

## Blind rubric và ablations

Ẩn experiment/model labels; randomize thứ tự câu trả lời; reviewers dùng cùng source và rubric. Chấm0/1/2 cho question relevance, legal actor, rights/obligations, conditions/exceptions, numeric/temporal logic, citation entailment, evidence/facet completeness, unsupported claims và appropriate clarification/abstention. Báo disagreement và adjudication thật; không coi model judge là human/legal expert.

Ablations tối thiểu:3 chunkers × BM25/dense/hybrid, restoration on/off ở cùng context budget, generation với cùng frozen context, base-vs-adapter chỉ khi adapter provenance và authorization đủ. Raw selected spans vs restored context trên development hiện tại không thay cho complete restoration-off retrieval-budget experiment; phân biệt rõ.

## Statistical plan và validity

Primary retrieval metric theo approved required-evidence denominator; generation primary rubric cần preregister trước test. Paired comparisons trên cùng câu eligible, cluster theo document family/dependency grouping. Current development chỉ4 families nên không thực hiện cluster-bootstrap inference/p-values. Với independent test tương lai, thiết kế số clusters và power/CI-width trước; nếu quá ít clusters tiếp tục descriptive reporting, không ép significance. Multiple comparisons/secondary metrics ghi trước và điều chỉnh theo protocol được duyệt.

Threats: nhỏ và lệ thuộc nguồn, semantic leakage không bị loại chỉ bằng lexical screen, nguồn snapshot có thể cũ, annotation spans có thể bao trọn khoản và làm denominator nghiêm ngặt, cross-reference closure UNKNOWN, variant-specific nDCG, hybrid pool/cost khác, cache/hardware/order effects, same-assistant tooling audit và reviewer self-declared authentication. Những giới hạn này phải theo cùng báo cáo/paper; scientific novelty NOT_ESTABLISHED.
