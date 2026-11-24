# Task 6.28C — Semantic content remediation và research candidates

Ngày 24/11/2026. **IMPLEMENTATION PASS; SEMANTIC REMEDIATION CANDIDATES READY.** Các nhận xét là AI proposals theo snapshot, chưa phát hành semantic gold. Dừng tại 6.28C để người nghiên cứu kiểm tra.

Bắt đầu từ [review_packet.md](review_packet.md), sau đó điền [unsigned_review_checklist.md](unsigned_review_checklist.md). Mọi ô quyết định/reviewer/ngày/lý do đều trống. ACCEPT trong checklist không thay thế authenticated receipt và không mở training gate.

## Phạm vi và kết quả

| Hạng mục | Đối chiếu | Remediation |
|---|---:|---|
| Annotations | 10/10 | 3 targets có bundles; scope clause/point được làm rõ; 5 scope còn lại giữ thiếu thông tin |
| Original propositions | 32/32 | Giữ nguyên spans và lineage trong 32 corrected facet records; sửa label/alias/dependencies |
| Original claims | 54/54 | Có audit riêng, gồm heading/citation identity |
| Atomic candidates 6.28B | 55/55 | Đánh giá semantic role và 7 chiều riêng; không mặc định atomic độc lập |
| Conclusion cases | 21/21 | Expected semantic assessment proposals và đủ 6 facets; classification gold UNKNOWN |
| Pilot drafts | 8/8 | Rewrite tự nhiên trên đúng 8 nguồn cũ; answer=null, dependency review pending |

10 context bundles (4 Giáo dục, 3 Lao động, 3 Dân sự), 39 facet candidates (11/15/13) được tạo để kiểm tra nội dung và quan hệ. Đây không phải 39 quy định độc lập hoặc mẫu số gold. Bundles chỉ đủ khi giữ đủ facets/relations; không dùng số bundle làm coverage gold.

Role proposals trên 55 candidates:

```json
{
  "ATOMIC_SEMANTIC_CLAIM": 5,
  "COMPOUND_CLAIM": 30,
  "CONTEXT_DEPENDENT_CLAIM": 19,
  "SEMANTIC_FACET": 1
}
```

## Findings, severity và proposed corrections

| Finding ID | Severity | Phạm vi | Proposed correction |
|---|---|---|---|
| C-EDU-01 | P1 | AUDIT6-01 | 11 fragments được tổ chức thành 4 bundles nhưng phải kiểm đủ 11 facets và 3 quan hệ; không dùng bundle count làm gold denominator. |
| C-LAB-01 | P1 | AUDIT6-10 | DEADLINE→CONDITION cho ngưỡng 01 tuần; giữ ID legacy WRONG-DEADLINE, thêm semantic alias WRONG_DURATION_THRESHOLD. |
| C-LAB-02 | P1 | AUDIT6-10 | AMOUNT là alias của facet L3_MIN đã nằm trong quyền khoản 3; không đếm hai lần. |
| C-LAB-03 | P1 | AUDIT6-10 | Ngoại lệ nhập ngũ gắn khoản 2; không suy phạm vi ngoài khoản 2 hoặc thời hạn hoàn trả. |
| C-CIVIL-01 | P1 | AUDIT6-15 | Biểu diễn bốn điều kiện AND trước trách nhiệm liên đới; nghĩa vụ hai bên khoản 1 và OR/if thời điểm khoản 3 được giữ. |
| C-SCOPE-01 | P1 | SCOPE-CLAUSE | Required chỉ khoản 1 Điều 101; không bắt toàn Điều. |
| C-SCOPE-02 | P1 | SCOPE-POINT | Identity thật là điểm a khoản 4 Điều 2 Quy chế kèm TT08/2021, có lead-in và correction relationship pending. |
| C-SCOPE-03 | P2 | SCOPE-CONDITIONS/EXCEPTIONS/RIGHTS/PRACTICAL/UNRESOLVED | Năm scope còn thiếu dữ kiện giữ answer null; tạo clarification/abstention proposals, không gán denominator. |
| C-CLAIM-01 | P1 | ALL-CLAIMS | 55 atomic candidates không đều atomic; giữ semantic components/context và phân biệt local correctness với parent validity. |
| C-CLAIM-02 | P1 | WRONG-LIMIT | 02 tháng trái snapshot; repayment child vẫn locally supported, parent clause context contradicted. |
| C-CLAIM-03 | P1 | PARAPHRASE-UNREVIEWED | Hai ý thỏa thuận/không lãi được nguồn hỗ trợ về ngữ nghĩa; thiếu toàn Điều, actor implicit chờ review. |
| C-PILOT-01 | P1 | ALL-PILOTS | Rewrite tự nhiên theo 8 nguồn cũ; official answer null, không chứng nhận unseen khi dependency closure chưa đầy đủ. |

## Source evidence và lineage của remediation

Ba targets có exact source/quote/codepoint spans/SHA-256/evidence IDs trong `semantic_requirement_candidates.json`; mỗi corrected proposition giữ toàn bộ original_proposition. Full source được chép nguyên văn trong review packet, không diễn giải thêm luật.

### AUDIT6-01

Source: `DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41`.

- `AUDIT6-01-SEMANTIC-BUNDLE-1`: facets E1, E2, E3; exact span {'end': 146, 'end_exclusive': True, 'start': 71, 'unit': 'unicode_codepoint'}; evidence `EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770`.

- `AUDIT6-01-SEMANTIC-BUNDLE-2`: facets E4, E5, E6, E7; exact span {'end': 268, 'end_exclusive': True, 'start': 152, 'unit': 'unicode_codepoint'}; evidence `EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770`.

- `AUDIT6-01-SEMANTIC-BUNDLE-3`: facets E8, E9, E10; exact span {'end': 335, 'end_exclusive': True, 'start': 272, 'unit': 'unicode_codepoint'}; evidence `EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770`.

- `AUDIT6-01-SEMANTIC-BUNDLE-4`: facets E11; exact span {'end': 370, 'end_exclusive': True, 'start': 337, 'unit': 'unicode_codepoint'}; evidence `EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770`.

### AUDIT6-10

Source: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`.

- `AUDIT6-10-SEMANTIC-BUNDLE-1`: facets L1_ACTOR, L1_RIGHT, L1_AGREEMENT, L1_INTEREST; exact span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}; evidence `EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30`.

- `AUDIT6-10-SEMANTIC-BUNDLE-2`: facets L2_ACTOR, L2_DUTY, L2_DAYS, L2_CIVIC, L2_DURATION, L2_CAP, L2_RETURN, L2_EXCEPTION; exact span {'end': 521, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}; evidence `EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d`.

- `AUDIT6-10-SEMANTIC-BUNDLE-3`: facets L3_CONDITION, L3_RIGHT, L3_MIN; exact span {'end': 631, 'end_exclusive': True, 'start': 522, 'unit': 'unicode_codepoint'}; evidence `EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae`.

### AUDIT6-15

Source: `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450`.

- `AUDIT6-15-SEMANTIC-BUNDLE-1`: facets C1_CONDITION, C1_PAPERS, C1_PROCEDURE, C1_PAY; exact span {'end': 182, 'end_exclusive': True, 'start': 32, 'unit': 'unicode_codepoint'}; evidence `EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331`.

- `AUDIT6-15-SEMANTIC-BUNDLE-2`: facets C2_DEBT, C2_GUARANTEE, C2_JOINT, C2_DUE, C2_NONPAY; exact span {'end': 388, 'end_exclusive': True, 'start': 183, 'unit': 'unicode_codepoint'}; evidence `EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818`.

- `AUDIT6-15-SEMANTIC-BUNDLE-3`: facets C3_RECEIPT, C3_OR, C3_REGISTER, C3_LAW; exact span {'end': 602, 'end_exclusive': True, 'start': 389, 'unit': 'unicode_codepoint'}; evidence `EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e`.

Điều 41: giữ nhóm học, phát triển, việc làm/thích nghi và xã hội học tập; giữ cả ba quan hệ nhằm/để/góp phần. 11 negative facet-removal tests chứng minh từng mục tiêu thành phần không bị che bởi bundle count.

Điều 101: giữ người lao động ở khoản 1, thỏa thuận hai bên và không lãi; khoản 2 giữ người sử dụng lao động, số ngày nghỉ nghĩa vụ công dân, ngưỡng từ 01 tuần, trần 01 tháng tiền lương theo hợp đồng, hoàn trả và ngoại lệ nhập ngũ. Ngoại lệ gắn L2_DUTY, phạm vi ngoài khoản 2 NEEDS_REVIEW. Không suy hạn hoàn trả. Khoản 3 giữ nghỉ hằng năm, quyền tạm ứng và mức ít nhất; AMOUNT là alias của L3_MIN, không đếm thêm. Legacy case ID WRONG-DEADLINE giữ nguyên, thêm alias WRONG_DURATION_THRESHOLD.

Điều 450: khoản 1 giữ chuyển giấy tờ VÀ làm thủ tục của bên bán, trả tiền của bên mua; khoản 2 có AND của quyền đòi nợ, cam kết bảo đảm, đến hạn và không trả để chi phối trách nhiệm liên đới. Khoản 3 giữ OR giữa nhận giấy tờ và đăng ký; C3_REGISTER phụ thuộc C3_OR và C3_LAW. Cách gắn điều kiện vẫn là snapshot-based AI proposal chờ reviewer.

### Scope annotations

SCOPE-CLAUSE đề xuất required đúng khoản 1 Điều 101, không yêu cầu toàn Điều. SCOPE-POINT xác định từ hierarchy thật: **điểm a khoản 4 Điều 2 Quy chế đào tạo trình độ đại học kèm TT08/2021**; giữ nguyên parent lead-in và ghi nhận correction relationship chưa hợp nhất. Năm scope CONDITIONS/EXCEPTIONS/RIGHTS/PRACTICAL/UNRESOLVED có clarification/abstention proposals, answer=null và required set chưa xác lập; không tự tạo facts hay denominator.

### Local correctness và parent context

`C628C-ATOM-3447e91dfe2198ac53e44b22` — “và người lao động phải hoàn trả số tiền đã tạm ứng.” có local_claim_correctness=SUPPORTED proposal, contextual_validity=CONTRADICTED proposal và dependency_satisfaction=PARTIALLY_SUPPORTED proposal vì parent chứa trần 02 tháng. Child chứa 02 tháng có comparison span đối chiếu nguồn 01 tháng. Không truyền lỗi parent thành kết luận mọi child sai.

`C628C-ATOM-8dc4a679d42fe229e6c1f7be` — “Việc ứng lương do hai bên thỏa thuận và không tính lãi” có hai semantic components L1_AGREEMENT và L1_INTEREST, được đối chiếu theo ngữ nghĩa snapshot; local SUPPORTED proposal nhưng full-question completeness PARTIALLY_SUPPORTED. Actor ngầm và độ đầy đủ toàn Điều được review riêng. Paraphrase không bị bác chỉ vì khác nguyên văn.

Các chiều được tách: local correctness, contextual validity, dependency satisfaction, source relevance, completeness, unsupported additions và contradiction. Các labels nằm trong assessment_proposals; classification gold luôn UNKNOWN. Compound/facet/context-dependent records không được đánh dấu independently atomic. Headings vẫn có original-claim audit và lineage, không đưa vào denominator substantive claims.

## Expected assessments cho 21 conclusion cases

| Case ID | Proposal từ nội dung answer/source | Source facets aligned | Unmatched facets |
|---|---|---:|---:|
| AUDIT6-01-FULL-SOURCE | SUPPORTED | 11 | 0 |
| AUDIT6-10-FULL-SOURCE | SUPPORTED | 15 | 0 |
| AUDIT6-15-FULL-SOURCE | SUPPORTED | 13 | 0 |
| AUDIT6-15-CLAUSE3-ONLY | PARTIALLY_SUPPORTED | 4 | 9 |
| AUDIT6-01-PARTIAL-QUOTE | PARTIALLY_SUPPORTED | 1 | 10 |
| AUDIT6-10-MISSING-EXCEPTION | PARTIALLY_SUPPORTED | 14 | 1 |
| AUDIT6-10-MISSING-CONDITION | PARTIALLY_SUPPORTED | 14 | 1 |
| AUDIT6-10-WRONG-LIMIT | CONTRADICTED | 14 | 1 |
| AUDIT6-10-WRONG-DEADLINE | CONTRADICTED | 14 | 1 |
| AUDIT6-10-WRONG-SUBJECT | CONTRADICTED | 14 | 1 |
| AUDIT6-10-WRONG-CONCLUSION | CONTRADICTED | 15 | 0 |
| AUDIT6-10-UNSUPPORTED-CLAIM | UNSUPPORTED | 15 | 0 |
| AUDIT6-10-FOREIGN-SOURCE | UNSUPPORTED | 0 | 15 |
| AUDIT6-10-PARAPHRASE-UNREVIEWED | PARTIALLY_SUPPORTED | 2 | 13 |
| SCOPE-CLAUSE-NO-GOLD | UNKNOWN | 0 | 0 |
| SCOPE-POINT-NO-GOLD | UNKNOWN | 0 | 0 |
| SCOPE-CONDITIONS-NO-GOLD | UNKNOWN | 0 | 0 |
| SCOPE-EXCEPTIONS-NO-GOLD | UNKNOWN | 0 | 0 |
| SCOPE-RIGHTS-NO-GOLD | UNKNOWN | 0 | 0 |
| SCOPE-PRACTICAL-NO-GOLD | UNKNOWN | 0 | 0 |
| SCOPE-UNRESOLVED-NO-GOLD | UNKNOWN | 0 | 0 |

Các số aligned/unmatched chỉ phục vụ review theo tập facet ứng viên, không là semantic gold coverage. Ba FULL-SOURCE cases là source-complete candidates. WRONG-CONCLUSION và UNSUPPORTED-CLAIM cũng có thể chứa toàn nguồn nhưng phần thêm làm câu trả lời có vấn đề; source coverage không thay thế correctness. Foreign source là sai phạm vi Điều 101, không khẳng định quy định BLDS tự nó sai. Unsupported bonus không bị tự động coi là contradicted. Bảy case không answer giữ UNKNOWN cho cả sáu facets.

Sáu facets: answers_question, obligations_complete, exceptions_preserved, subjects_preserved, within_source, no_unverified_current_law_assertion. Mỗi case có rationale và so sánh source/answer thực; engine không lấy tên fixture để quyết định verdict. Tên/ID chỉ dùng để giữ lịch sử và liên kết review.

## Pilot rewrite và reservation

| Pilot ID | Câu hỏi mới |
|---|---|
| PILOT628C-ARTICLE_FULL | Theo Điều 2 Nghị định 97/2023/NĐ-CP trong snapshot, quy định nào bị bãi bỏ? |
| PILOT628C-CLAUSE_SPECIFIC | Theo khoản 1 Điều 57 Nghị định 12/2022/NĐ-CP, những người có thẩm quyền nào có thể giao quyền xử phạt vi phạm hành chính cho cấp phó? |
| PILOT628C-POINT_SPECIFIC | Theo điểm a khoản 1 Điều 107 Bộ luật Dân sự 2015, đất đai được xếp vào nhóm tài sản nào? |
| PILOT628C-MULTI_CLAUSE | Theo Điều 5 Nghị định 81/2021/NĐ-CP, việc xác định và điều chỉnh giá dịch vụ giáo dục, đào tạo phải tuân theo những nguyên tắc và giới hạn nào? |
| PILOT628C-CONDITIONS | Theo Điều 86 Luật Giáo dục 2019, học sinh, sinh viên được hưởng chế độ miễn, giảm giá vé khi sử dụng những dịch vụ nào, và việc hưởng chế độ này theo quy định của ai? |
| PILOT628C-EXCEPTIONS | Theo khoản 3 Điều 5 Nghị định 74/2024/NĐ-CP, các nội dung trả lương đã thỏa thuận có lợi hơn cho người lao động được xử lý thế nào? Trường hợp nào có thể xử lý khác và những chế độ nào người sử dụng lao động không được xóa bỏ hoặc cắt giảm? |
| PILOT628C-RIGHTS_AND_OBLIGATIONS | Theo Điều 132 Bộ luật Lao động 2019, những chủ thể nào có nghĩa vụ tuân thủ pháp luật về an toàn, vệ sinh lao động? |
| PILOT628C-PRACTICAL_APPLICATION | Khi xem xét một hành vi vi phạm pháp luật về nhà ở, cần làm rõ những dữ kiện nào trước khi xác định hình thức xử lý và nghĩa vụ bồi thường theo Điều 195 Luật Nhà ở 2023? |

Tám nguồn giữ nguyên source_record_ids và fingerprints. Official answer=null; `pilot_answer_proposals.jsonl` là tám hướng dẫn bằng chứng cho reviewer, answer proposal cũng null. Không dùng Adapter tạo ground truth và không đưa vào SFT.

Exact/near leakage được tính lại với train, validation, legacy benchmark, regression và 14 drafts 6.28A, cùng so sánh nội bộ pilot: **0 findings**, Jaccard word 3-shingles >=0.80. So sánh với draft 6.28B trước rewrite được ghi riêng như ancestry cùng nguồn, không trình bày thành câu độc lập mới.

Blocklist 414 IDs khớp nguyên trạng; không thêm source, không thay reservation/closure vì source set không đổi. Mọi derivative article/clause/point/supplement/paraphrased QA/synthetic QA/summary có lineage tới blocklist tiếp tục bị loại khỏi future SFT theo policy 6.28B. Generator chưa triển khai, không claim đã enforce ở training runtime.

Cross-reference và temporal review được ghi theo từng pilot: NĐ97 Điều2 dẫn khoản3 Điều31 chưa giải quyết văn bản đích; NĐ12 Điều57 dẫn Điều48/49/50–56, chỉ trả lời literal scope sẽ khác với yêu cầu suy tên chức danh; NĐ81 dẫn luật giá/cơ chế tự chủ; Luật Giáo dục dẫn quy định Chính phủ; NĐ74 có hiệu lực/replacement và chế độ có lợi hơn; BLLĐ132 và Luật Nhà ở195 cần văn bản áp dụng chi tiết nếu giải quyết vụ việc. Các local version relationships được giữ trong dependency report. **Không chứng nhận unseen độc lập hoặc current law khi closure chưa đầy đủ**. Muốn thêm nguồn phải tạo reservation/alias closure version mới trước release. RAG index không bị xóa hoặc rebuild.

## Kiểm thử, manifests và integrity

**364 tests PASS, 0 FAIL**: 261 baseline/metadata/projection/evidence/gold regressions, 28 tests 6.28B và 75 tests 6.28C. Có 39 negative facet-removal tests gồm 11 mục tiêu Điều41 và các điều kiện/nghĩa vụ/giới hạn ở Điều101/450; có mutations về source/answer spans, denominator, fake gold, compound atomicity, exception scope, AND liability, pilot answer/current-law và gate. Tests khác kiểm local-vs-parent, paraphrase-vs-completeness, empty scope, foreign relevance và unsupported-vs-contradiction.

Independent validator đọc artifact thật, kiểm toàn bộ input/artifact hashes, exact spans/SHA, 10/32/54/55/21/8 inventories, lineage, parent context, source bindings, enum/gates, dependency reservations và leakage tính lại. `--reproduce` đạt byte-identical. CLI --write lần thứ hai bị từ chối vì output tồn tại trước bất kỳ ghi mới nào; hash hậu kiểm giữ nguyên.

[execution_results.json](execution_results.json), [test_results.txt](test_results.txt) và [preflight_results.json](preflight_results.json) lưu command/exit/output thực. Metadata, corpus projection, evidence, gold, 6.28B và 6.28C validators PASS về integrity; `--require-gold-ready` exit 1 đúng kỳ vọng TRAINING_EXPORT_BLOCKED. V1 baseline local 673/673, toàn bộ 902 file có trước task không đổi; tracked/staged diff rỗng, HEAD giữ nguyên.

`task628c_manifest.json` pin các input và candidate artifacts; `task628c_release_manifest.json` bổ sung report/log/snapshot. [verification.json](verification.json) liệt kê mọi file mới cùng SHA-256 và hậu kiểm. Chỉ ghi mới trong namespace task628c; thêm semantic_requirement_candidates, original_claim_review_proposals và pilot_dependency_leakage_report để giữ đầy đủ bundle/facet, 54 heading-inclusive originals và dependency/leakage provenance.

## Giới hạn và bước cần người nghiên cứu kiểm tra

Đây là finite snapshot assessment cho các candidate/fixtures đã đọc; không chứng minh phát hiện mọi lỗi trong câu trả lời tự do. Các paraphrase alignments, facet completeness, exception scope và temporal/cross-reference dependencies cần người thật kiểm duyệt. Giữ nguyên enum và authenticated workflow 6.28A; không tạo reviewer, signatures, receipts hoặc approved gold denominator. Researcher review không thay independent/expert review.

Hiệu lực pháp luật hiện hành chưa được xác minh độc lập. Adapter lịch sử `/content/drive/MyDrive/Legal_Chat_Backup/task73_full/adapter`, checkpoints và Qwen tokenizer bên ngoài vẫn EXTERNAL_UNVERIFIED; không truy cập Google Drive hoặc sửa chúng. Không cài dependencies, gọi external API/model, sửa corpus/SFT/benchmark/index v1, chạy SFT generator/training, commit/push hoặc chuyển 6.29.

## Danh sách file mới

- `data_pipeline/data/v2/gold/task628c/candidate_lineage_mapping.json`

- `data_pipeline/data/v2/gold/task628c/conclusion_assessment_proposals.jsonl`

- `data_pipeline/data/v2/gold/task628c/corrected_annotation_candidates.jsonl`

- `data_pipeline/data/v2/gold/task628c/corrected_claim_candidates.jsonl`

- `data_pipeline/data/v2/gold/task628c/corrected_proposition_candidates.jsonl`

- `data_pipeline/data/v2/gold/task628c/original_claim_review_proposals.jsonl`

- `data_pipeline/data/v2/gold/task628c/pilot_answer_proposals.jsonl`

- `data_pipeline/data/v2/gold/task628c/pilot_dependency_leakage_report.json`

- `data_pipeline/data/v2/gold/task628c/rewritten_pilot_benchmark_candidates.jsonl`

- `data_pipeline/data/v2/gold/task628c/semantic_remediation_report.json`

- `data_pipeline/data/v2/gold/task628c/semantic_requirement_candidates.json`

- `data_pipeline/data/v2/gold/task628c/task628c_manifest.json`

- `data_pipeline/data/v2/gold/task628c/task628c_release_manifest.json`

- `docs/task73_remediation/v2/task628c/execution_results.json`

- `docs/task73_remediation/v2/task628c/pre_task_snapshot.json`

- `docs/task73_remediation/v2/task628c/preflight_results.json`

- `docs/task73_remediation/v2/task628c/remediate_candidates.py`

- `docs/task73_remediation/v2/task628c/review_packet.md`

- `docs/task73_remediation/v2/task628c/semantic_remediation_report.md`

- `docs/task73_remediation/v2/task628c/test_remediation.py`

- `docs/task73_remediation/v2/task628c/test_results.txt`

- `docs/task73_remediation/v2/task628c/unsigned_review_checklist.md`

- `docs/task73_remediation/v2/task628c/validate_candidates.py`

- `docs/task73_remediation/v2/task628c/verification.json`

```text
TASK 6.28C IMPLEMENTATION: PASS
SEMANTIC REMEDIATION CANDIDATES: READY
ANNOTATION REVIEW: PROPOSED
CLAIM REVIEW: PROPOSED
PILOT BENCHMARK: DRAFT
HUMAN REVIEW: PENDING
EXPERT REVIEW: PENDING
GOLD DATA READY: NO
TRAINING EXPORT: BLOCKED
V1 BASELINE INTEGRITY: VERIFIED
V1 FILES MODIFIED: 0
RAG INDEX MODIFIED: NO
SFT DATASET MODIFIED: NO
ADAPTER MODIFIED: NO
TRAINING EXECUTED: NO
READY FOR SFT GENERATOR V2: NO
```
