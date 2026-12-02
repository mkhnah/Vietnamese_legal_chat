# Task6.34 — integrated benchmark/SFT/QLoRA preparation

**TASK6.34: PARTIAL — technical preparation complete; release/runtime tracks remain blocked.** No independent benchmark questions, new SFT samples, CUDA backward or training have been created/run. [Track report](TASK634_REPORT.md) states every status separately.

1. **Only8 disputed rubric cells:** open [REVIEW_ADJUDICATION.html](REVIEW_ADJUDICATION.html). Two groups, original output/evidence/scores/bindings; choose keep-distinct with rationale or revise. All new decisions start blank. Save both groups and export `task634_adjudication_receipt.json`. Raw review stays unchanged. This blocks comparative semantic claims using these cells only; it does not block benchmark authoring/technical preparation. No need to review24 references or24 outputs again.
2. **Independent benchmark batch:** read [composition](BENCHMARK_COMPOSITION.md), [protocol](INDEPENDENT_BENCHMARK_PROTOCOL.md), [protection report](BENCHMARK_PROTECTION_REPORT.md), [leakage audit](LEAKAGE_AUDIT.json). One180-slot source authoring batch is ready at `data_pipeline/data/v2/experiments/task634/benchmark_authoring_queue.json`; slots are not legal questions. Human decisions needed: student-life relevance, full alias/dependency closure and exposure strata, then independent author/review of new questions/reference/evidence. Canonical9 exposure families differ from historical13 identifiers; see [reconciliation](family_alias_reconciliation.json). Do not call the proposed final test family-unseen180.
3. **Before SFT expansion:** freeze actual benchmark question/reference/alternate evidence and reviewed protected closure. Current reservation explicitly blocks newSFT. [70-row audit](SFT_V2_CANDIDATE_AUDIT.jsonl), [dataset design](SFT_V2_DATASET_DESIGN.md), [interventions](ERROR_TO_INTERVENTION_MATRIX.md) are complete technical preparation; no research acceptance is elevated to training authority. Approve only genuinely new serialized training messages with independent authority; do not redo unchanged research review for formality.
4. **Resolve real release gates:** [blockers](TRAINING_BLOCKERS_REPORT.md) separates namespace/integrity/external/semantic/data/benchmark/runtime/config issues. Original strict training CLI still exits1 on16 alignment paths. Task634 exact extension seal does not open it. A legitimate independently authorized consumer migration and actual semantic Gold release are required; no frozen manifest rewrite.3 external groups remain unverified; fresh-base work does not imply legacy adapter/checkpoint recovery.
5. **Remote T4 after data/protection/gates:** [QLoRA notebook](QLORA_V2_T4.ipynb), [candidate config](QLORA_V2_CONFIG.json), [protocol](QLORA_V2_EXPERIMENT_PROTOCOL.md).13 unexecuted stages,isolated venv without ensurepip,exact existing weights/FP16 prequantized loading,actual masks,budget,one-step backward,fresh adapter training,validation/export/checkpoint logs and matched8-arm plan. No local CUDA smoke/training PASS is claimed. A partial633B generation package cannot replace the exact repository/Gold gate. Actual independent adapter generation awaits its own sealed execution after approved exports.
6. **Scientific lock:** [RQ](RESEARCH_QUESTIONS.md), [evaluation protocol](SCIENTIFIC_EVALUATION_PROTOCOL.md). E1 Fixed+BM25 baseline versus E9 Structure+Hybrid hypothesis;3×3 retrieval and8 matched base/adapter arms,paired question/component analysis,independent test unopened until all locks. No assumed winner or novelty.

Local checks from repository root (do not redirect into sealed logs):

```sh
.venv/task631b/bin/python -B -m unittest data_pipeline.experimental.task634.tests data_pipeline.experimental.task633b.human_review_v1.tests data_pipeline.experimental.task633b.finalization_v1.tests -v
node --test data_pipeline/experimental/task634/test_adjudication.cjs
.venv/task631b/bin/python -B -m data_pipeline.experimental.task634.guard --expected-sha256 INDEPENDENTLY_RETAINED_TASK634_DIGEST
```

Receipt import after actual decisions requires a **fresh versioned output namespace** and new seal; never write into the sealed active Task634 workspace:

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task634.adjudication /Users/minhkhanhnguyen/Downloads/task634_adjudication_receipt.json --validate-only
# Read-only validation prints the receipt SHA; permanent import follows in a fresh registered version.
```

[verification.json](verification.json), [test_execution.json](test_execution.json), [extension manifest](extension_manifest.json) and [digest](extension_manifest.sha256). Digest sidecar is consistency only. Keep raw results/reviews and all historical seal controls unchanged. The remaining researcher work is human judgment/authority and remote GPU execution, not repeated routine technical confirmation.
