# Research-grade release policy — proposal, chưa có hiệu lực

## Policy hiện có và ranh giới

Đã đọc `data_pipeline/schemas/gold_annotation_v2.py`, `data_pipeline/utils/gold_review_workflow_v2.py`, `data_pipeline/utils/validate_gold_annotations_v2.py`, registry và quality gate6.28A. Enum hiện có DRAFT/AI_PROPOSED/SOURCE_CHECKED/HUMAN_REVIEWED/EXPERT_APPROVED/REJECTED/NEEDS_REVIEW được giữ nguyên. Các Level A/B/C dưới đây là **phân loại phương pháp nghiên cứu được đề xuất**, không schema states mới hoặc phép map approval tự động.

Workflow thực tế yêu cầu registry SHA trusted out-of-band, identity evidence, public key, source/question-type scope; receipt có target digest/kind/decision/scope, explicit human action, timestamp có timezone, rationale và chữ ký được verify (`gold_review_workflow_v2.py:11–66`). Chỉ danh tính/key có chữ ký không tự chứng minh năng lực pháp luật. EXPERT cần expertise evidence; expert escalation phải từ HUMAN_REVIEWED và người khác (`:76–92`). Freeze một annotation không release dataset (`:114–134`). Registry hiện rỗng; D.3 không enroll reviewer, tạo event/signature/receipt hay đổi policy.

Gate hiện tại chặn khi thiếu authenticated reviewer, approved annotations/propositions, verified denominator, reviewed claims/conclusions và independent benchmark (`validate_gold_annotations_v2.py:239–260`). Vì vậy **Level B proposal hoặc researcher tick checklist không đủ tự mở training export**. Policy hiện tại chấp nhận HUMAN_REVIEWED hoặc EXPERT_APPROVED ở một số objects nếu authenticated đúng contract; không được suy mọi object đều cần EXPERT_APPROVED. Independent benchmark requirement vẫn riêng và không được bỏ bằng cách đổi tên training data.

Candidate schema6.28A giữ answer=null; approved reference answers/release cần separately frozen workflow/artifact, không sửa candidate tại chỗ cho “ready”. Mọi thay đổi policy/release path phải có quyết định riêng, scope cụ thể và triển khai được phê duyệt sau này; task này không làm.

## Ba mức đề xuất

| Level đề xuất | Bằng chứng cần | Tên gọi/intended use | Không cho phép |
| --- | --- | --- | --- |
| A — AI_PROPOSED | Source IDs/hash/span, structural validation, AI semantic proposal; no actual human approval | Candidate preparation/screening/research review packet | Không gọi Gold hoặc tự export training |
| B — RESEARCHER_REVIEWED | Người thật đã đối chiếu snapshot; identity/time/scope/decision/rationale thực tế, traceable provenance, nêu limitations; authenticated workflow phù hợp release policy | Có thể phù hợp SFT nghiên cứu snapshot-only nếu policy release riêng được chấp nhận | Không gọi independent expert approval; không tự nâng enum/gate bằng tên Level B |
| C — EXPERT_VALIDATED | Reviewer chuyên môn phù hợp; expertise evidence, scoped authenticated receipts, giải quyết tranh luận/denominator | Phù hợp verified expert annotation trong scope được duyệt | Không suy current-law validity ngoài phạm vi; không gọi benchmark độc lập nếu reviewer/process không độc lập |

## Level B cho SFT nghiên cứu: đề xuất chấp nhận có điều kiện

Lợi ích: dataset nguồn hữu hạn có thể được curator kiểm có trách nhiệm mà không chờ general semantic engine hoặc legal expert duyệt mọi câu đơn giản. Hạn chế và chi phí review minh bạch, phù hợp thí nghiệm học cách trả lời dựa trên snapshot. Rủi ro: curator hiểu sai conditions/exceptions, common-mode error với AI, thiếu cross-reference/parent/metadata scope, overconfidence và leakage; một chữ ký không đảm bảo nội dung đúng.

Điều kiện được đề xuất:

1. Scope công bố rõ snapshot date/hash, không tư vấn luật hiện hành; official_title tách chapter/topic scope. Không mô tả corpus là hiện hành nếu chưa kiểm riêng.
2. Source-grounded, lineage đến unit/span; câu hỏi bao nhiêu khoản phải bao phủ đúng bấy nhiêu, không mất actor/quantity/unit/AND/OR/conditions/exceptions. Unsupported additions, missing required evidence hoặc unresolved necessary dependencies bị DEFER/EXCLUDE, không tự chữa luật.
3. Với pilot đầu tiên: người nghiên cứu duyệt **100% actual question-answer pairs**, không chỉ nguồn. All high-risk multi-clause/exception/amendment/practical-application items cần full review; tranh luận pháp lý chuyển chuyên gia hoặc loại khỏi release scope.
4. Với full research dataset: giữ full review của high-risk items; cho low-risk direct restatements dùng source-group-stratified human sampling **chỉ nếu researcher chấp nhận sampling policy riêng**. Chọn số mẫu/tỷ lệ dựa trên pilot error rate, desired confidence, subgroup sizes và review budget; chưa áp một tỷ lệ tùy tiện. Tìm lỗi critical → quarantine cả affected generator family/source group và review100% phần ảnh hưởng.
5. Cả sampled lẫn fully reviewed phải có lineage cụ thể; **không gán RESEARCHER_REVIEWED/HUMAN_REVIEWED cho từng unreviewed item**. Sampling evidence chỉ chứng minh review của batch/process trong phạm vi được policy cho phép; không được lách per-item approval hiện tại.
6. Benchmark/source holdout closure và evaluation rubric được kiểm độc lập trước dùng để đo cải tiến; v1 train/val exposure report giữ nguyên. Người review benchmark không dựa duy nhất vào output model đang đo. Freeze reference answers trước scoring.
7. Sau review chỉ được release subset có policy/quyết định thực tế, separately frozen manifest và workflow được phê duyệt. Hiện gate vẫn BLOCKED; D.3 không tạo dữ liệu, release subset hoặc training run.

Loại trừ: source identity chưa giải quyết, pháp luật hiện hành chưa verified nhưng answer khẳng định hiện hành, text/required source không truy xuất được, alias/dependency closure chưa đủ cho câu hỏi, source phạm vi benchmark, nguồn sai/câu trả lời mâu thuẫn, advice ngoài căn cứ, unsupported legal interpretation và regression fixture/test-note đóng giả factual answer. Clarification có thể tách thành loại riêng khi không đưa ra khẳng định luật và scope/rubric được duyệt, không dùng required set rỗng để bypass verified denominator.

## Training candidates khác evaluation gold

| Yêu cầu | Training candidates proposal | Evaluation gold proposal |
| --- | --- | --- |
| Mục đích | Học trả lời có nguồn và đủ scope; output linh hoạt theo question type | Đo chất lượng và so base/adapter trên reference/rubric độc lập |
| Grounding | Source IDs/spans + quality screening; high-risk fully reviewed, low-risk sampling conditional policy | Từng reference answer, required propositions/relations/denominator phải được xác nhận |
| Review | Curator thật; không áp expert review mọi mẫu đơn giản máy móc; policy hiện tại chưa thay đổi | Independent reviewer provenance và adjudication; expert cho nội dung tranh luận; không coi AI-only là Gold |
| Leakage | Loại required holdout refs/aliases/derivatives và group-level split | Review direct/dependency exposure, amendment/ref closure, semantic leakage limitations; reference frozen |
| UNKNOWN | Defer hoặc human review, không đương nhiên reject vì lexical mismatch | Không làm ground truth khi required evidence/answer/rubric chưa verified |
| Tên gọi khoa học | Snapshot-grounded research SFT candidates/researcher-reviewed subset theo bằng chứng thật | Chỉ gọi reviewed evaluation gold khi đạt release policy/provenance thực tế |

## Công bố khoa học và exit conditions

Công bố metadata/source snapshots + hashes; số items actual reviewed vs sampled/unreviewed và người review/thẩm quyền thật; annotation disagreements/adjudication/exclusions; fixed-template remediation và question diversity theo coverage needs; source-level split và dependency/alias reservations; v1 exposure strata; semantic assessor capability/abstention không phải accuracy; benchmark-size/stratum limitations và expert/current-law verification còn thiếu. Không nói model luật dùng được thực tế chỉ từ loss giảm hoặc40 fixtures.

**Điều kiện để đề xuất chuyển6.29:** researcher chấp nhận scope snapshot-only và policy phân biệt training/evaluation; chọn hai benchmark scopes và frozen closure; giao người review và hoàn thành review/references/rubric với provenance theo intended use; xác nhận excluded/deferred sets; phê duyệt riêng release/policy path nếu khác gate hiện tại; kiểm integrity/leakage/versioned manifests. Nếu6.29 chỉ thiết kế/generation candidate, phải được giao scope đó riêng và gate vẫn đóng; nếu6.29 cần export/train thì phải thỏa policy đã phê duyệt. D.3 không tự suy rằng acceptance checklist nghĩa là cho chạy6.29.

Researcher policy decision: ______. Reviewer/expert availability: ______. Independent benchmark reviewer: ______. Không có quyết định nào được điền bởi AI.
