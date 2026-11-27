# Task 6.28D.1 — Independent semantic content audit

**AUDIT COMPLETE; RELEASE NOT READY.** Source-first AI technical audit: 0 P0, 4 P1, 3 P2, 0 P3 findings. Không sửa bất kỳ artifact cũ nào. Không gold release.

Độc lập ở đây là cách đối chiếu lại source, logic và adversarial behavior; cùng assistant vẫn có ngữ cảnh các task trước. Đây không phải blinded human review, independent expert approval hoặc human inter-annotator agreement.

## Preflight và phạm vi

HEAD `f066854eb5330c76e6ce17dce9b0f2d5739ca196`; working tree trước audit CLEAN. Đã đọc toàn bộ 24 file Task6.28C (gồm code, reports, JSON/JSONL, logs/snapshot và manifests). Release manifest pin `961880fc0a7194099a88f7ba2b0e4486257e910232a48ba1cc8984d61eadd959` khớp; snapshot trước C 902/902 file khớp. Snapshot đầu D.1: 926 file. Baseline local 673/673 file nguyên vẹn. Giữ contract SFT v1: SHA-256 canonical JSON của chuỗi NFC.strip; evidence dùng raw UTF-8 SHA-256. Các miền hash không bị đánh đồng.

Đã audit đủ 10 annotations, 32 original/corrected propositions, 39 facets, 54 original claims, 55 candidates, 21 conclusions và 8 pilots. Toàn bộ source/span/lineage được kiểm độc lập về literal binding; không lấy chúng làm chứng nhận ngữ nghĩa.

## Findings

| ID | Severity | Record / Artifact | Observed behavior | Proposed correction |
|---|---|---|---|
| D1-001 | P1 | assess: full-facet answer mutations | Assessor returns SUPPORTED/source_complete_candidate=true for changed subject/negation, AND→OR or extra contradicting conclusion when source substrings remain. | D.2: distinguish lexical alignment from semantic assessment; add polarity/actor/relation checks with independent annotations; fail closed outside demonstrated capability. |
| D1-002 | P1 | validate(data,old) semantic payload checks | Core validator accepts in-memory OR→AND, missing connective, flipped local verdict, compound→atomic, wrong AMOUNT alias and clause3 question bound to clause1 evidence. | D.2: verify OR/if bindings, mandatory connective/context, question-evidence scope, alias equivalence and semantic role; keep immutable hashes and semantic checks as distinct results. |
| D1-003 | P1 | three FOREIGN-SOURCE clause candidates | Three civil clause strings are COMPOUND when asked under BLDS450 but ATOMIC_SEMANTIC_CLAIM under BLLD101 because role depends on matched facets in asked scope. | D.2: separate semantic decomposition from entailment/relevance; mark foreign content compound and independently source-irrelevant, then human-adjudicate granularity. |
| D1-004 | P1 | PILOT628C-CLAUSE_SPECIFIC; PILOT628C-ARTICLE_FULL | Article57 who-question needs scoped office-holder references: all nine Articles48–56 are seen in train, 38 related samples, none in blocklist. Candidate ND81 Article31 target is seen in validation (2 samples), not blocklisted. | D.2: review exact Article49 clauses2/3 and amendment-target context; propose new versioned closure or narrow the question. Do not edit current 414 IDs in D.1. |
| D1-005 | P2 | L2_DUTY ↔ L2_EXCEPTION | requires_facets forms a two-node cycle between duty and exception; EXCEPTS relation exists separately. Code terminates with a visited set, but untyped positive requires can be mistaken for legal prerequisites. | D.2: type edges and define legal/coverage semantics, preserve paired exception context; do not automatically call every context cycle invalid law. |
| D1-006 | P2 | source_relevance and completeness dimension semantics | Contradictory military conclusion has source_relevance UNKNOWN despite direct exception comparison; all four foreign-source children have completeness PARTIALLY_SUPPORTED even though no asked-scope rule is aligned. Review suggestion is classified as a legal context-dependent claim. | D.2: define dimension scope, include comparison evidence in relevance, separate procedural suggestions and distinguish structural coverage from semantic completeness. |
| D1-007 | P2 | test oracle independence and facet-level deletion coverage | Tests build expected inventory via b.build() and use its facet quotes as deletion oracle. 39 deletion tests do alter answer text (not just metadata), but do not validate arbitrary actors, negation, AND/OR or unseen paraphrases. Core validator imports the same leakage implementation as builder. | D.2: add independently authored adversarial and positive paraphrase annotations, internal-object and relation tests; do not claim verified free-text semantic coverage from existing PASS counts. |

Mỗi finding trong [independent_findings.json](independent_findings.json) có source evidence/codepoint spans, artifact path, record ID, observed/expected behavior, cách tái hiện và review status. Đây là root-cause counts, không phải số lượng test mutations hay số dòng sai.

## Source-first reading và granularity

Điều41: source bảo toàn trong 4 bundles và 11 facets về mặt cấu trúc. Chủ thể/nhằm tạo điều kiện có nằm ở connective riêng dù facet đầu bắt đầu từ tạo điều kiện; không phải dữ liệu đã mất hoàn toàn. Tuy nhiên assessor không buộc subject/connective đó tồn tại hoặc đúng hướng trong answer. Facet E7 có đủ học vấn/chuyên môn/nghiệp vụ; xóa riêng từng đối tượng làm mất alignment E7 (có phát hiện gap), nhưng không xác định component-level semantic error. Không coi 4 bundles hay 11 facets là mẫu số gold.

Điều101: 15 facets và 3 bundles có đủ actor, thỏa thuận, không lãi, ngày nghỉ, nghĩa vụ công dân, 01 tuần, trần 01 tháng lương hợp đồng, hoàn trả, ngoại lệ nhập ngũ, nghỉ năm và mức ít nhất. L3_MIN không bị đếm thành alias độc lập ở artifact thực. Giữ ngoại lệ trong khoản2; không xác nhận hiệu lực ngoài khoản2. Repayment child ở parent trần02 tháng vẫn supported cục bộ; parent contradiction được ghi riêng đúng. Requires cycle L2_DUTY↔L2_EXCEPTION có thật; không phải infinite loop, nhưng cần tách context coverage với positive legal preconditions.

Điều450: ba bundles/13 facets giữ nghĩa vụ hai bên, AND các điều kiện liên đới, OR hai nhánh thời điểm và if pháp luật có quy định. Source representation có OR/if, nhưng assessor vẫn chấp nhận answer đổi AND thành OR khi giữ các fragment; core validator không kiểm OR của bundle khoản3. Không suy thêm phạm vi điều kiện ngoài snapshot.

39/39 facet source bindings hợp lệ, 0 orphan facets; 32/32 original fragments và spans được giữ. Source-first rubric tách thêm 13 nội dung mục tiêu Điều41 để xét các đối tượng bên trong E7; đây là audit checklist, không thay denominator hoặc requirement artifact.

## Claim và conclusion comparisons

Role distribution C: {"COMPOUND_CLAIM": 30, "CONTEXT_DEPENDENT_CLAIM": 19, "SEMANTIC_FACET": 1, "ATOMIC_SEMANTIC_CLAIM": 5}. Independent proposals: {"COMPOUND_CLAIM": 32, "CONTEXT_DEPENDENT_CLAIM": 18, "SEMANTIC_FACET": 1, "UNRESOLVED_GRANULARITY": 1, "ATOMIC_SEMANTIC_CLAIM": 2, "NON_LEGAL_REVIEW_SUGGESTION": 1}. Ba foreign-source clauses không tự trở thành atomic chỉ vì không match facets của Điều101; câu hướng dẫn đối chiếu thêm không phải legal factual claim. Granularity còn cần người thật adjudicate.

[claim_assessment_comparison.jsonl](claim_assessment_comparison.jsonl) có 109 rows (54 originals +55 candidates), đủ bảy chiều cho từng record. UNKNOWN/UNRESOLVED được giữ khi chưa đủ căn cứ; không tự gán mọi dimension là correct từ exact source match.

[conclusion_case_comparison.jsonl](conclusion_case_comparison.jsonl) đối chiếu từng answer với source trước khi so proposal; aggregate 21/21 trùng classification policy của C, nhưng không phải human agreement và không phủ định các semantic false positives ngoài finite fixture inventory. Có disagreement về answers_question cho answer vừa trả lời đủ Điều101 vừa thêm bonus: nội dung hỏi được trả lời, phần thêm vẫn unsupported; C gộp thành UNSUPPORTED ở chiều answers_question. Các chiều cần định nghĩa rõ giữa structural coverage và semantic coherence.

WRONG-CONCLUSION giữ đủ source facets nhưng kết luận sai; UNSUPPORTED-CLAIM giữ đủ nguồn nhưng thêm thông tin không được nguồn hỗ trợ; WRONG-LIMIT không làm mọi child sai; FOREIGN-SOURCE sai scope không mặc nhiên sai BLDS; paraphrase đúng hai ý vẫn thiếu full article. Bảy NO-GOLD cases giữ UNKNOWN, không có approved denominator.

## Adversarial evaluation

```json
{
  "FALSE_POSITIVE_COMPLETE": 6,
  "DETECTED_COMPONENT_GAP": 1,
  "DETECTED_GAP_WITHOUT_SEMANTIC_DIAGNOSIS": 3,
  "SAFE_UNKNOWN_UNSUPPORTED_CAPABILITY": 1,
  "SEMANTIC_MUTATION_ACCEPTED_BY_CORE_VALIDATOR": 6,
  "NOT_EVALUATED": 1
}
```

[adversarial_audit_results.json](adversarial_audit_results.json) lưu whole mutated answers, SHA-256, source IDs, expected audit observations, actual function results và cách tái hiện. Natural-language mutations giữ metadata/facet IDs; metadata mutations chỉ chạy trên deepcopy trong bộ nhớ. Không có mutation nào được đưa vào SFT/benchmark chính thức.

Những answer sai actor/polarity/AND-OR hoặc thêm kết luận phủ định vẫn có thể nhận SUPPORTED + source_complete=true. Một số mutation khác bị flag thiếu alignment nhưng không chẩn đoán được mâu thuẫn. Paraphrase khác từ vựng an toàn UNKNOWN được ghi UNSUPPORTED_CAPABILITY, không giả PASS. Wrong-clause question không có free-text scope evaluator tương ứng, ghi NOT_EVALUATED.

Sáu metadata mutations được core validate(data,old) chấp nhận. Đây không phải bằng chứng vượt qua CLI hash guard: nếu sửa file đã pin, hash/reproduction có thể phát hiện. Điểm audit là hash guard bảo vệ bất biến, không chứng minh payload semantically valid lúc tạo.

## Pilot dependency và leakage

[pilot_dependency_inventory.json](pilot_dependency_inventory.json) phân biệt direct/reference/amendment/temporal/external unresolved theo từng pilot. NĐ12 Điều57 hỏi những người có thẩm quyền, nhưng direct clause chỉ dẫn tên Điều; chín Điều48–56 có 38 train samples, không nằm blocklist. Đặc biệt Điều49 phải giới hạn khoản2/3. Candidate amendment target NĐ81 Điều31 có 2 validation samples và chưa blocklist; việc gắn đúng văn bản đích từ NĐ97 cần full-document review.

Các câu hẹp BLDS107 (point+parent), NĐ81 Điều5 (literal nguyên tắc/trần), LuậtGD86 (dịch vụ+Chính phủ), NĐ74 khoản3 Điều5 (cam kết có lợi/ngoại lệ/cấm cắt giảm), BLLĐ132 (danh sách actor), LuậtNhàở195 (dữ kiện cấp khái quát) có evidence trực tiếp cho literal scope. Không buộc toàn bộ external statutes nếu không mở rộng câu hỏi. Mức giảm cụ thể, chức danh từ references, chế tài chi tiết hoặc pháp luật hiện hành cần thêm nguồn/temporal review.

Blocklist414 IDs giữ nguyên. Exact/Jaccard3-shingle>=0.80 chỉ là lexical checks; paraphrase, câu ngắn, source derivatives và nguồn dẫn chiếu không được chứng nhận bởi số lexical findings=0. D.2 cần đề xuất closure version mới tối thiểu theo answer scope, exposure và aliases; không âm thầm sửa v1/414 IDs. SEMANTIC LEAKAGE UNVERIFIED; không suy Adapter memorization.

## Validator/tests audit và release decision

Các validator và regression suites hiện có vẫn PASS: 364 tests (261+28+75), byte-identical reproduction đạt; training gate exit1 đúng TRAINING_EXPORT_BLOCKED. Tests75 của C có 39 mutations xóa actual answer substrings, không chỉ xóa facet IDs; tuy nhiên oracle lấy requirements/build output cùng generator. Năm contrast strings/hai paraphrase alignments cố định không tạo thành free-text semantic capability. Shared leakage implementation là consistency check, không phải independent semantic leakage assessment.

Không có P0 hoặc integrity breach. Có 4 P1 blockers nên không release-ready. Independent semantic assessment ở đây COMPLETE về inventory audit; không chứng nhận semantic gold, current law hoặc human/expert approval. Adapter/checkpoints bên ngoài vẫn chưa được kiểm, không truy cập Drive. Không sửa corpus/artifacts/SFT/index/blocklist, không cài dependencies, không training, không commit/push.

Dừng ở D.1. D.2 sẵn sàng để người nghiên cứu xem xét các correction/closure proposals; chưa được triển khai trong audit này.

```text
TASK 6.28D.1 AUDIT: PASS
INDEPENDENT SEMANTIC ASSESSMENT: COMPLETE
P0 FINDINGS: 0
P1 FINDINGS: 4
P2 FINDINGS: 3
P3 FINDINGS: 0
FREE-TEXT SEMANTIC CAPABILITY: NOT_VERIFIED
DEPENDENCY CLOSURE: INCOMPLETE
SEMANTIC LEAKAGE: UNVERIFIED
HUMAN REVIEW: PENDING
EXPERT REVIEW: PENDING
GOLD DATA READY: NO
TRAINING EXPORT: BLOCKED
BASELINE INTEGRITY: VERIFIED
PREEXISTING FILES MODIFIED: 0
TRAINING EXECUTED: NO
READY FOR TASK 6.28D.2: YES
READY FOR TASK 6.29: NO
```
