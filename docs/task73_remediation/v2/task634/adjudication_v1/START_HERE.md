# Task634 — adjudication completed, active confirmed view

**8/8 rubric discrepancies resolved;0 pending.** User chat confirmation fixes group2 temporal_accuracy at2/2. JSON raw remains1/1 with “Chọn 2” rationale; the separate confirmation records exactly what the user selected.

- [Adjudication report](ADJUDICATION_REPORT.md), [active summary](confirmed_adjudication_summary.json), [verification](verification.json), [tests](test_execution.json).
- [Raw receipt](../../../../../data_pipeline/data/v2/experiments/task634/adjudication_v1/raw/task634_adjudication_receipt.json), [separate actual user confirmation](../../../../../data_pipeline/data/v2/experiments/task634/adjudication_v1/confirmation/user_confirmation.json).
- [Active derived review](../../../../../data_pipeline/data/v2/experiments/task634/adjudication_v1/confirmed/derived_review_view.json), [change ledger](../../../../../data_pipeline/data/v2/experiments/task634/adjudication_v1/confirmed/score_change_ledger.jsonl).

All actual source data remain untouched. The provisional7-applied/1-held intake view is preserved as history; use **confirmed/** and confirmed_adjudication_summary.json for current descriptive analysis. Overall ratings now0:9 /1:11 /2:4; decisions4ACCEPT/20NEEDS_CORRECTION unchanged. No need to export a replacement JSON or review24 references/outputs again.

Next real dependency remains the [Task634 benchmark/protection workflow](../START_HERE.md), not further adjudication: relevance/full closure/exposure-stratum judgments for180 source cards, independent question authoring/review/freeze,then approved serialized SFT release.180 cards are not180 independent questions;154 have legacy train-source exposure. Training gate still exit1; no training approval or GPU smoke is inferred.

Checksum consistency after this append requires the new exact seal, not the historical parent's exact-inventory CLI:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task634.adjudication_v1.guard --expected-sha256 INDEPENDENTLY_RETAINED_NEW_SEAL_DIGEST
.venv/task631b/bin/python -B -m unittest data_pipeline.experimental.task634.adjudication_v1.tests data_pipeline.experimental.task634.tests data_pipeline.experimental.task633b.human_review_v1.tests -v
```

Parent Task634 seal and its START_HERE remain immutable historical artifacts. Sidecar checksum is not signature/reviewer authentication. Reproduction prints/reads outputs without redirecting into frozen reports; new imports or decisions need a fresh registered version.
