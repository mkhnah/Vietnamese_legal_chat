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
