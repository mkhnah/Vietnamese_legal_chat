# Training blockers — actual probes and legitimate extension design

| Blocker | Actual status / evidence | Required remedy |
|---|---|---|
|Unmanifested protected namespace | Strict legacy exit1,16 docs/research_alignment paths; recorded in training_blockers.json and strict_training_gate.log | Independently authorized versioned consumer migration, retaining exact legacy anchor+extension hashes, control-path review and negative tests; do not overwrite old manifest |
|Historical bytes | Initial exact parent seal PASS;2363 prior files captured; final exact union checked separately | Any drift aborts; observed intake hashes never replace frozen expected hashes |
|Missing external provenance |3 groups still EXTERNAL_UNVERIFIED | Exact authorized external artifact inventories/hashes/provenance if historical continuation/comparison is desired; never claim recovery from local tokenizer copy |
|Semantic Gold approval | load_context() actually blocked at its own strict baseline; semantic assessment not reached | Resolve legitimate strict migration, then actual independent semantic/reviewer authority and approved payload release; candidate flags are not approval |
|Approved data |70 research payloads not approved serialized training messages | Reviewed data/authority, source closure, exact file and message hashes, component train/val split |
|Independent benchmark |180 reservations;0 questions,0 reviewed/frozen final benchmark | Human relevance/closure/exposure decisions, independent author/review, complete reviewed freeze before SFT expansion |
|Runtime | Historical T4 inference succeeded; no Task634 backward/PEFT optimizer run | Separate candidate environment lock, actual CUDA one-step backward, finite gradients, observed VRAM/time/OOM and exact source checks |
|Configuration | Candidate r16/alpha32/2048; max_steps and supervised-token budget null | Bind positive budgets after approved real-token histogram; reject recipe/model/tokenizer mismatches |

Actual entrypoints checked independently: CLI validate_gold_annotations_v2 --require-gold-ready exits1; direct semantic load_context() raises baseline_failed; Task633 approved_data() raises at the same strict preflight before consuming a release. None is called PASS. require_training_export recomputes semantic readiness and requires approved Gold; its unexecuted post-preflight status is NOT_REACHED, not proven green. No monkeypatch or alternate loader was used to obtain a success.

Historical `llm_finetuning_serving/finetune/train_llama.py` was inspected separately: it uses Task7.2 v1 dataset audit/policy and explicit modes, not the Task633 v2 semantic Gold route. It was not executed and must not be used to evade v2 approval. Task634 execute() calls approved()→Task633 approved_data() on every smoke/train attempt.

Exact registration is implemented in task634.guard: literal parent digest, complete historical bindings, only Task634 authorized prefixes, exact new paths/hashes, no overlap with historical/control files, safe relative paths/no symlinks, fail on extra/missing/drift/manifest tamper. A new exact seal verifies this checkout. It does **not** remove any protected path from old inventory, disable strict mode, change historical expected hashes, fake a researcher signature, or open a Gold gate. Original strict callers still FAIL.

The three external groups are task73_full_adapter, task73_full_checkpoints and task72_qwen_tokenizer_bundle. Adapter/checkpoints are historical Drive hints with unknown existence/hashes; old tokenizer temp path is missing. Newly pinned Qwen tokenizer/assets and unadapted weights from actual633B permit fresh-base research provenance without claiming external adapter continuation. These missing artifacts block historical continuation/comparison, not a fresh adapter by themselves; fresh training is still blocked by data/benchmark/gates/runtime.
