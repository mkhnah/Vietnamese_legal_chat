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
