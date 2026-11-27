# Task 6.28D.3 — Research review ready

**PREPARATION PASS; release chưa được phê duyệt.** Không thay assessor/validator/policy, không tạo SFT, không training, không mở gate.

Đọc theo thứ tự:

1. [Decision checklist](researcher_decision_checklist.md):9 quyết định cần người nghiên cứu thật xác nhận; mọi ô đang trống.
2. [Final review packet](final_research_review_packet.md):219 items nhiều cấp, nhóm theo10 câu hỏi; nguồn nguyên văn, facets/propositions, claims/parents và21 actual answers trong một nơi, thêm8 pilot drafts.
3. [Benchmark scope proposals](benchmark_scope_decisions.md): đề xuất **A** cho Điều57, **IDENTIFY** cho Điều2 NĐ97; giữ historical exposure38 train/2 validation.
4. [Policy proposal](research_release_policy_proposal.md) và [SFT v2 plan](sft_v2_readiness_plan.md): phân biệt training candidates và independent evaluation gold; LevelB chỉ conditional proposal, current gate không đổi.

Tra cứu khi cần: [finding release impacts](finding_release_impact_matrix.json), [semantic capability limits và40 case review](semantic_capability_limitations.md), [closure423proposal](holdout_closure_proposal.json), [verification](verification.json).

## Các kết luận cần dùng để quyết định

- Baseline local 673/673; manifest cuốiD.2 và 940file snapshot trướcD.2 hợp lệ; **977 files trướcD.3 không thay đổi**. Initial D.2 manifest chỉ historical/superseded, không lấy làm authoritative state.
- Chạy lại69 D.2 tests và actual-file validator PASS; historical 433 tests được kế thừa, không gọi là chạy lại toàn 433. Gate chạy thực tế vẫn exit 1 với TRAINING_EXPORT_BLOCKED.
- Đối chiếu40 answer cases:22 non-abstentions được review riêng theo bounded source-consistency,18 UNKNOWN (17 safe overall abstentions,1 unnecessary ởhai local paraphrase facts).5 positive controls và6 old false positives được kiểm riêng. Không gọi55% là accuracy hoặc generalization; metadata 6mutations tách denominator.
-7 findings có intended-use restrictions/release conditions; không đổi MITIGATED thành RESOLVED. Actual semantic/human approval vẫn chưa có.
- Closure proposal 423 IDs giữ 414+9; chưa active reservation. A có exposed dependencies ở38 train samples; IDENTIFY dùng source+document context, target content có2 validation samples chỉ required khi mở sang EXPLAIN. Không gọi source seen là memorization, không gọi base model unseen.
-1.117 source records là upper bound sau metadata+reservation, không training-ready. Pilot first curation wave tối đa25 distinct source records có căn cứ strata, không hứa số samples. Alias/dependency/content/review có thể giảm pool.

Dừng ở preparation. Người nghiên cứu cần điền lựa chọn thật ởchecklist, chỉ định reviewer/independent benchmark review và quyết địnhpolicy trước mọi release/next-task authorization. Không tạo D.4/D.5, không tự chuyển 6.29.
