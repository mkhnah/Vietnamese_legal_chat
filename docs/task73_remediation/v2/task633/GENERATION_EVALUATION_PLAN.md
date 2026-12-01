# Generation evaluation và error diagnosis — chưa có answers

**Actual generated answers=0; human reviewed generated answers=0.** Không có generation score, unsupported-claim rate hoặc oracle performance; các giá trị này là UNKNOWN/null. [144 requests](../../../../data_pipeline/data/v2/experiments/task633/requests.jsonl) được chuẩn bị cho24 frozen development questions; giữ nguyên accepted references. Không chạy independent final test.

| Group | Context | Vai trò |
|---|---|---|
| G0 | Không RAG | Unadapted instruction LLM, không giả có nguồn |
| G1 | E1 Fixed + BM25 | Development default control |
| G2 | E3 Fixed + Hybrid | Hybrid comparison |
| G3 | E7 Structure + BM25 | Chunking comparison |
| G4 | E9 Structure + Hybrid | Research hypothesis, không ưu tiên kết quả |
| G5 | Reviewed canonical evidence | Oracle diagnostic, không deployable retrieval |

Cùng model/revision, prompt, decoding, questions và ngân sách Qwen. Run manifest phải pin trước inference; fresh outputs, actual token IDs/raw output/parse status, runtime versions, wall time, GPU allocated/reserved và request digest. Sau run tạo seal mới; không chạy lặp vào immutable namespace. Adapter v1 branches DEFERRED vì provenance chưa xác minh. Notebook nằm tại [generation T4 readiness](notebooks/generation_T4_readiness.ipynb), tất cả cells chưa thực thi.

Code [blind review builder](../../../../data_pipeline/experimental/task633/review.py) chỉ nhận actual generated traces, giữ run/request digest; từ chối empty/non-inference data. Chưa tạo workspace HTML vì chưa có outputs. Template và DOM tests dùng fixtures in-memory, không xuất thành generation evidence. UI ẩn group/model/config IDs; answer giống **exact raw text trên cùng question** chỉ hiển thị một answer group, giữ từng distinct context và private mapping đầy đủ tới runs. Answer text vẫn có thể vô tình làm lộ kiểu hệ thống; đây là blinding danh tính cấu hình, không bảo đảm người review không đoán được.

UI hiển thị question, unchanged reviewed reference, canonical sources/facets, generated answer, actual input evidence, proposed technical findings và rubric12 tiêu chí. Reviewer, timestamp có timezone, decision/rationale và scores đều để trống; draft không là approval, không auto-approve, không nâng authentication hoặc training release. Evidence faithfulness được lưu riêng cho từng context; không chuyển review từ câu trả lời giống nhau sang context khác.

Pilot khả thi: trước khi nhìn output, chọn development số1,6,17,22,23,24 theo thứ tự freeze (education/labor/rental, hai clarification, unanswerable), review G0/G1/G4/G5: **24 run outputs tối đa**, trước dedup. Nếu điều kiện review cho phép, mở toàn bộ144; báo selected/run/context/answer denominators và completed saved review riêng. Partial review không suy ra phần chưa review. Nếu muốn đổi sampling sau khi thấy lỗi, ghi rõ exploratory và không coi là random sample. Không yêu cầu review lại24 references.

Rubric ordinal0/1/2/NA: legal correctness, completeness, citation correctness, faithfulness, unsupported claims, contradictions, conditions, exceptions, numerical accuracy, temporal accuracy, clarification và abstention. Điểm cao nghĩa tốt; NA loại khỏi denominator theo tiêu chí, không thay bằng0. Báo distribution, per-query paired differences và số reviewer/disagreement/adjudication. Chỉ có4 family clusters nên chưa ép inference/significance.

**Claim-level rates** cần annotation riêng: atomize substantive claims, đánh dấu supported/unsupported/contradicted/undetermined và span; unsupported-rate denominator là claims đã xét đủ bằng chứng, contradicted-rate tương tự, luôn công khai unknown và answer counts. UI ordinal ratings hiện có không tự chuyển thành claim-level rates. Citation precision dùng citation-claim links đã human review; technical known-label ratio báo riêng, không thay semantic citation correctness. Không dùng exact match/BLEU/ROUGE hay cùng model sinh-tự chấm làm correctness độc lập.

Chẩn đoán thực trước generation: [prepared-context audit](generation_context_analysis.json) cho G1/G2 đủ annotated evidence21/21, G3/G4 **20/21**, G5 21/21, G0 0/21 by design. Cùng câu về khoản2 Điều15 NĐ81 thiếu ở G3/G4 dưới Qwen2.048 do whole-bundle budgeting/order; các missing-facet flags là proposal cần đối chiếu, không phải legal verdict. Overflow trên24 queries: G1/G3=20, G2/G4=24; đây là có ít nhất một bundle bị skip, không đồng nghĩa context rỗng hoặc answer sai. Kết quả BGE2.048 Task632 vẫn BM25/Hybrid21/21; hai budgets khác tokenizer/context construction, không đảo kết luận lịch sử.

Error ledger tương lai tách retrieval (wrong source/missing/fragmented), assembly (parent/dependency/order/overflow) và generation (correct evidence nhưng sai actor/AND-OR/condition/exception/numeric/time, invented citation, unsupported conclusion, không clarify/abstain). G5 so với retrieved-context giúp chẩn đoán phần có thể do generation, không chứng minh causal attribution tuyệt đối. Khi evidence thiếu, ưu tiên sửa retrieval/assembly trước khi dùng SFT để bù kiến thức. Chưa có actual generation errors để chọn nhóm SFT theo tần suất.
