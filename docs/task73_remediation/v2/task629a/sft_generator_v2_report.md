# Task6.29A — Implementation acceptance

IMPLEMENTATION PASS trong phạm vi CANDIDATE_ONLY, SNAPSHOT_ONLY và nguồn không có required-reference ambiguity. Không phải training hoặc release approval.

Đã triển khai schema, deterministic selector/generator, independent technical validator, effective pilot protection, exact/near dedup reports, connected source-group split planning,100%review packet/checklist, provenance và fresh-only/reproducible artifacts.

# Pilot candidate generation — actual results

Không training-ready dataset, không train/validation files, không Gold. Source-bound extractive candidates chỉ giúp giảm biến đổi wording; vẫn cần người thật duyệt question relevance/completeness/role và scope.

| Metric | Actual |
| --- | --- |
| generated_candidates | 30 |
| retained_pilot_candidates | 30 |
| structurally_valid_candidates | 30 |
| bounded_screening_supported | 20 |
| semantic_unknown | 10 |
| deferred_generation_requests | 1 |
| excluded_candidates | 0 |
| human_review_pending | 30 |
| human_approved | 0 |
| release_eligible | 0 |
| training_export_eligible | 0 |

## question_type_counts

| Stratum | Count |
| --- | --- |
| ARTICLE_FULL | 11 |
| CLARIFICATION | 3 |
| CLAUSE_SPECIFIC | 4 |
| CONDITIONS | 4 |
| EXCEPTIONS | 1 |
| MULTI_CLAUSE | 1 |
| POINT_SPECIFIC | 2 |
| RIGHTS_AND_OBLIGATIONS | 4 |

## domain_counts

| Stratum | Count |
| --- | --- |
| education | 7 |
| housing | 12 |
| labor | 11 |

## document_counts

| Stratum | Count |
| --- | --- |
| 145/2020/NĐ-CP | 5 |
| 27/2023/QH15 | 6 |
| 43/2019/QH14 | 4 |
| 45/2019/QH14 | 6 |
| 81/2021/NĐ-CP | 3 |
| 91/2015/QH13 | 6 |

## risk_counts

| Stratum | Count |
| --- | --- |
| HIGH | 27 |
| LOW | 3 |

SCREENING SUPPORTED chỉ faithful-source alignment trong phạm vi bounded D.2; không semantic Gold. UNKNOWN valid-source candidates vẫn review pending, không tự reject.1deferred generation request về PRACTICAL_APPLICATION không phải một QA đã sinh hoặc một false legal example; actual deferred QA candidates=0. No external generation backend/paraphrase model; deterministic question templates có controlled diversity theo scope nhưng vẫn có repetition/formulaic language, chưa natural-language generalization.

Exact normalized QA removed: 0; exact question pairs: 0; shared exact answer pairs: 13; near question candidates: 1; shared-source pairs retained: 28. Full article vàconditions/rights questions có thể cùng extractive answer, khác objective và vẫn cần reviewer quyết định có redundancy không; không tăngquota bằng paraphrase tự động hoặc xóa mù same-source scopes.

Holdout/alias/dependency violations và unresolved lineage ở actual retained pilot:0 theo declared scoped guards. Historical near/exact question candidates: 0 (nếu có cần review, không semantic duplicate verdict). Semantic leakage và base-model exposure UNVERIFIED/UNKNOWN. Split chỉ source-component proposal, không split assignment.

## Tests / integrity

# Regression / adversarial execution — Task6.29A

Các tests dùng actual corpus/evidence, historical fixtures chỉ test, không generation inputs cho pilot. Không model/service mocks hoặc LLM. Expected technical error codes được khai báo trong tests riêng; mutation IDs được tính lại để không chỉ fail vì stale candidate ID. Whole-answer mutation fail là **extractive contract violation**, không tuyên bố đã có general semantic diagnosis.

| Executed suite | PASS |
| --- | --- |
| Existing core (metadata/corpus/evidence/gold/baseline) | 261 |
| Task628B | 28 |
| Task628C | 75 |
| Task628D2 | 69 |
| New generator/validator/protection/repro tests | 59 |
| Unique executed tests | 492 |

Mọi suite trên thực sự chạy trong6.29A. No failed/skipped tests trong final logs. New six named positive controls: full-article, clause, point+parent, multi-clause, clarification và test-only annotated bounded paraphrase; allPASS và training_export_eligible=false. Ba unchanged historical full-source alignments được đối chiếu riêng; protected/required-reference constraints không bị bỏ ở production.

Negative coverage gồm title/article/clause/point/hash/span/parent/dependency, actor/min-max/quantity/unit/AND-OR/condition/exception qua actual historical answer mutations, foreign answer/unsupported addition, current-law/reviewer/export flags, holdout/alias injection và alias recomputation từ source chứ không chỉ set membership, missing lineage/context, IDcollision,>25union, overwrite/old namespace và missing/corrupted/hash-corrupted manifests. `test_semantic_negatives_historical_actual_answers` thực hiện11mutated actual strings trong một unittest method, không cộng chúng thành11 tests độc lập trong tổng.

Semantic abstention trên actual pilot: 10/30. Không gọi tỷ lệ non-UNKNOWN làaccuracy. Outside extractive contract/known D.2 forms là UNKNOWN/REVIEW_REQUIRED; chưa kiểm semantic free-text tổng quát. Pilot counts và allhuman approvals pending có trong quality report.

987pre-existing project files được snapshot theo phạm vi task trước (.git/env secrets/runtime caches excluded); baseline local673/673. External Adapter/checkpoints/tokenizer vẫn EXTERNAL_UNVERIFIED, không truy cập Drive. Không thay gold enums/workflow/registry/gate, old metadata/corpus/SFT/benchmark/index. Git tracked/staged diff empty, no commit/push. Final verification pin actual manifest, runtime validator, gate exit1 và preexisting hashes.

## Blockers / limitations cho bước sau

Không có blocker kỹ thuật cho review pilot. Toàn bộ30actual pairs phải được người nghiên cứu review ở6.29B; chưa có expert hoặc independent benchmark reviewer. Chưa approved219D3items, chưa frozen global semantic alias/dependency closure; conditional LevelB direction không mở gate. Có false deferrals do conservative reference triage, lexical role annotations không full semantic decomposition, generic legal paraphrase/practical/multi-source inference chưa triển khai cho pilot này. Nếu muốn broaden generation scope cần resolved evidence và task authorization riêng; không cần remediation vô hạn để review current pilot.

Dừng6.29A; không tự chạy6.29B/6.30 hoặc fine-tuning.
