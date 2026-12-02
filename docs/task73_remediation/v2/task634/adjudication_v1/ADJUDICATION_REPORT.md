# Task634 — actual adjudication imported and confirmed

**8/8 rubric cells resolved;0 pending.** Raw submitted receipt is byte-identical. It sets all8 actions REVISE. The initial score/rationale hold is preserved in intake artifacts; the active view is confirmed_adjudication_summary.json and confirmed/derived_review_view.json.

Group1(G1/G3 study-leave question): contradictions2/2; numerical_accuracy NA/NA. Researcher rationale distinguishes incorrect legal relevance from direct contradiction with supplied text. No automatic legal verdict was substituted.

Group2(G2/G4 rental return): contradictions1/1, evidence_faithfulness1/1, legal_correctness1/1, overall_quality1/1, unsupported_claims1/1, **temporal_accuracy2/2**. The JSON originally supplied temporal scores1/1 but rationale said “Chọn 2”. The actual user explicitly answered “2 cho cả hai context” in chat. This is stored separately with the exact question/reply, receipt/dataset/context bindings and an automated observation timestamp; no human timestamp or signature was invented. Raw scores1/1 and the original rationale remain unchanged in the submitted receipt.

| View | Overall0 | Overall1 | Overall2 | Decisions |
|---|---:|---:|---:|---|
|Original submitted human reviews |10 |10 |4 |4ACCEPT /20NEEDS_CORRECTION |
|Confirmed derived adjudicated view |9 |11 |4 |4ACCEPT /20NEEDS_CORRECTION unchanged |

Eight original context-score values change across16 addressed entries. Both exact-content pairs now have equal complete13-rubric score vectors. All other human fields and nonaddressed scores remain verbatim. Temporal distribution:19NA,5 applicable scores2; pending0. Numerical distribution:15NA,9 applicable; NA is not0. Citation distribution remains0:11,1:5,2:4,NA4/applicable20.

These are actual submitted/confirmed ordinal ratings of24 contexts for4 purposively selected questions.120 outputs remain without human review. No superiority, independent-test accuracy, causal improvement or model behavior change is inferred. Schema/citation primary counts remain144 outputs,16 parsing failures,5 technical citation failures and4 truncations. Original technical traces, raw responses and review summaries are frozen unchanged.

No new generation, SFT candidate/data approval, independent benchmark review/freeze, training or CUDA backward occurred. Strict Gold CLI was rerun and exits1; original guard/semantic policy stays intact. Same70 research payloads, holdout414⊂423⊂437,pilot19 pending outside70,model/index/corpus/TODO/roadmap/history are protected by the preserved parent seal.3 external artifact groups remain unverified. Receipt checksum and self-declared researcher identity are not authenticated approval.

99 Python methods PASS,0FAIL/ERROR/SKIP in final named invocation:26 adjudication methods,51 unchanged Task634 methods and22 unchanged human-import methods actually rerun. The earlier89-pass invocation is kept but not added. No Node suite rerun because the browser workspace did not change.
