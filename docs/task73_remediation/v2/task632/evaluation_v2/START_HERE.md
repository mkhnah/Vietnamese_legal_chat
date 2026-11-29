# Task6.32 — Reviewed development evaluation, active evaluation_v2

**DEVELOPMENT C–F: COMPLETED. Overall Task6.32: PARTIAL do independent digest authentication chưa hoàn tất; strict historical callers vẫn giữ namespace FAIL.** Đây là nghiên cứu development, không phải independent final test hoặc training release.

## Kết quả chính

- Actual revision review:5/5 ACCEPT_AS_DEVELOPMENT, exact IDs/payload/dataset digest. Raw JSON lưu byte-identical; không sửa provenance hoặc diễn giải các markdown/citation remnants thành instructions.
- Freeze:24 accepted questions =19 originals +5 revisions;5 old NEEDS_CORRECTION payloads quarantine. Distribution21 ANSWERABLE,2 CLARIFICATION,1 UNANSWERABLE. [Freeze manifest](../../../../../data_pipeline/data/v2/experiments/task632/freeze/e858f5685f54fa3e4af52b2f2064dce0550c760199694ce1b7f748a6c749475a/manifest.json).
- Scored matrix E1–E9:216 new derived traces bằng verified historical retrieval reuse;648 context assemblies chạy lại, khớp exact canonical JSON;1728 metric rows.21 ANSWERABLE là denominator, ba câu còn lại giữ null retrieval scores.
- Budget2048: BM25/Hybrid21/21 complete required evidence; Dense20/21. Budget4096: cả9 configs21/21. Budget1024: Hybrid19/21, single-branch18/21.
- Không thấy complete-evidence benefit của structure-aware so với fixed/recursive trong sample này. Default development đề xuất **E1 Fixed+BM25 / BGE2048** theo primary/tie-break đã ghi trước scores; chênh efficiency với E4/E7 rất nhỏ, không scientific superiority.
-4 document families, không ép bootstrap CI/significance. Không generation, independent test, training hoặc mở SFT export.

## Actual acceptance

| Item | Status |
|---|---|
| Original review import | PASS24 /19 accepts+5 corrections |
| Revision proposals / actual human review | PASS5 revised payloads;5 actual accepts |
| Development freeze / accepted count | PASS24 reviewed development only |
| Guard compatibility | PASS exact execution-plan consistency; strict legacy exit1; independent authentication NOT_COMPLETED |
| Historical integrity | PASS prior1451 +331 Task631B artifacts, Task632 A/B52 artifacts và các controls không đổi; baseline673/673 |
| Index reuse | PASS6 unchanged indexes bound to prior5570 exact float32-vector audit; weights SHA rechecked |
| E1–E9 development evaluation | PASS216 derived scored traces;0 successful-attempt failures;648 contexts within budgets |
| Metric eligibility |21 eligible;2 clarification+1 unanswerable separate, không zero imputation |
| Statistical analysis | Paired descriptive comparisons; no inference với4 clusters |
| Configuration selection | E1 /2048 BGE proposed for development; E9 retained as research hypothesis/ablation |
| Independent test readiness | BLOCKED — chưa independent reviewed/frozen Gold |
| Training export | BLOCKED |
| Scientific novelty | NOT_ESTABLISHED |

[Evaluation report](EVALUATION_REPORT.md), [analysis JSON](analysis.json), [error analysis](ERROR_ANALYSIS.md), [configuration rationale](CONFIGURATION_SELECTION.md), [independent benchmark/generation protocol](INDEPENDENT_BENCHMARK_PROTOCOL.md), [verification](verification.json), [execution](execution.json), [review import](../evaluation_v1/revision_import_report.json), [runtime preflight](../evaluation_v1/runtime_preflight.json).

[Metrics CSV](../../../../../data_pipeline/data/v2/experiments/task632/evaluation_v2/metrics.csv), [metrics JSON](../../../../../data_pipeline/data/v2/experiments/task632/evaluation_v2/metrics.json), [per-query traces](../../../../../data_pipeline/data/v2/experiments/task632/evaluation_v2/).

## Preservation và limits

V1 scoring attempt dừng trước trace đầu vì tuple/list comparison sau JSON serialization. Giữ nguyên v1 code/plan/run manifest; [investigation](failure_investigation.json). V2 kiểm exact canonical bytes, không tolerance hoặc bỏ fields.8 distinct tests PASS,0 SKIP ở final named invocation ([log](tests.log)); không cộng sáu tests chạy trước đó hoặc117 historical Python/36 Node từ lượt A/B. Legacy core suite không rerun trong continuation này; report cũ1 FAIL/3 ERROR giữ nguyên, strict preflight hiện tại vẫn exit1 cho16 alignment paths. Không báo historical suites xanh.

70 accepted SFT payload hashes/binding digest, holdout414⊂423⊂437 và pilot19 NEEDS_EXPERT_REVIEW ngoài accepted được kiểm lại/bảo toàn.3 external groups EXTERNAL_UNVERIFIED. Không sửa corpus, old code/manifests, TODO/roadmap, environment global, không tải weights, Drive/Colab, commit/push.

Retrieval timings là historical warm-run measurements được reuse, assembly timings là CPU replay mới; exploratory, không counterbalanced study. Raw-selected/restored canonical coverage@2048 bằng nhau trên189 eligible cells; không coi đây là full restoration-off ablation hoặc semantic completeness. Parent/dependency closure và current-law verification vẫn UNKNOWN. Budget là BGE tokenizer, chưa generation tokenizer.

## Kiểm tra lại

A/B START_HERE và seal cũ giữ như lịch sử, không overwrite để báo stage mới. CLI guard cũ có thể reject newly appended outputs vì exact inventory; dùng versioned execution-plan + final seal ở đây. Không sửa guard để bỏ unknown files.

Từ repository root, lệnh sau chỉ kiểm consistency với sidecar. Muốn authentication phải pin digest độc lập do researcher cung cấp; sidecar không phải chữ ký/trust anchor:

```sh
.venv/task631b/bin/python -B - <<'PYVERIFY'
from data_pipeline.experimental.task632.common import *
from data_pipeline.experimental.task632.evaluation_v2.guard import PLAN, verify
from data_pipeline.experimental.task631b.guard import safe, inventory
folder = DOCS / 'evaluation_v2'
seal = strict_load(safe(ROOT, str((folder/'final_seal.json').relative_to(ROOT))))
assert digest(seal) == (folder/'final_seal.sha256').read_text().strip()
assert verify(strict_load(PLAN), '430ad6a6c66fae636aca40d29132a5c8d77615fa7d88f5798d5516ea6cb9bb49')['status'] == 'PASS_CONSISTENCY'
for path, expected in seal['files'].items():
    assert sha(safe(ROOT, path)) == expected, path
controls = {str((folder/name).relative_to(ROOT)) for name in ['final_seal.json', 'final_seal.sha256']}
assert inventory(ROOT) == set(seal['files']) | controls
print('PASS consistency; strict legacy remains FAIL; authentication not inferred')
PYVERIFY
```

Không chạy lại runner vào active output namespace: publication immutable và execution plan yêu cầu fresh outputs. Muốn retrieval/query/config mới cần attempt version và exact plan mới, không reuse incompatible traces. Chỉ gửi independent benchmark/protocol hoặc generation task riêng khi muốn tiến sang nghiên cứu tiếp theo; không cần review lại24 accepted development payloads nếu chúng không đổi.
