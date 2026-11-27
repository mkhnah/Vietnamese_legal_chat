# Batch1 — candidate review only

New version source-objective specs are AI proposals, not human review. [Actual generation report](batch1_generation_report.md), [generator improvement](generator_improvement_report.md), [comparison](pilot_vs_batch1_comparison.md).

Review every new Q/A in [packet](batch1_human_review_packet.md) and record actual decisions in [CSV](batch1_review_checklist.csv). Human fields blank; source text grouped once per record, all QA present. [Review budget](review_budget_estimation.md). Source/evidence/digest/holdout/history metadata live in data namespace. Training export BLOCKED; no actual train/val split or Gold release. Task6.30B is next human review only, not executed by AI.

Read-only reproduce: `python3 -B docs/task73_remediation/v2/task630a/batch1/generate_batch.py --reproduce`
Tests/logs/manifest verification in `test_results.txt` and `verification.json` after final QA.
