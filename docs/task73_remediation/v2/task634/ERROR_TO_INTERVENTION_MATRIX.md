# Error-to-intervention matrix — preserve Task633B primary results

| Observed evidence | Candidate intervention | Isolated experiment and dependency |
|---|---|---|
|11 invalid action enums:5 SNAPSHOT,6 SUFFICIENT_EVIDENCE | Schema prompt, constrained decoder, then SFT enum supervision | Same frozen development requests; parser/decoder variation separate from adapter effect; primary raw failures retained |
|1 Markdown fence | Explicit no-fence prompt or narrowly documented outer-fence normalization | Diagnostic normalized view separately scored; never silently repair raw primary |
|4 malformed JSON +512-token truncation, same rental question | Concision/escaping supervision, output planning, constrained decoding | Do not auto-increase cap in matched base/adapter study; test alternative cap as separate factor with resource costs |
|5 technical citation failures among128 parsed outputs | Label constraint/prompt/citation training | Preserve parse failures as null citation verdict, report128 applicable and144 total; label validity separate from claim support |
|G3/G4 NĐ81 primary span omitted but Article19 cross-reference present; human faithfulness/citation0 | Evidence annotation/alternate-support review, context assembly and citation relevance | Do not equate primary coverage0 with no evidence or train automatic refusal; new reviewed alternate sets must be versioned |
|All6 clarification outputs NEEDS_CORRECTION; oracle guesses60 days | Conditional clarification objective + missing-facts prompt | No job level assumed from student identity; unseen source-diverse scenarios, not rewritten pilot questions |
|All6 study-leave-deadline outputs NEEDS_CORRECTION; even oracle invents number | Corpus-insufficiency/abstention objective and answerability prompt | Distinguish school-specific missing rule from missing user fact; no invented deadline labels |
|Rental return only oracle ACCEPT | Retrieval/context completeness, concise actor/obligation/exception synthesis | Check sufficient context before attributing to model; same512 cap for matched test |
|Two exact-content rating groups,8 discrepant cells | Human annotation adjudication | New receipt only; until then no comparative semantic claims using disputed cells |

Prompt refinement, parser normalization, constrained decoding, retrieval, assembly, annotation and SFT are separate factors. Freeze Task633B as baseline; every intervention uses a new manifest/namespace and its own matched control. G2/G4 identical5 failure pairs are paired observations, not10 independent phenomena. The purposive human pilot24 outputs/4 questions supplies hypotheses, not population error prevalence.20 corrections does not mean20 hallucinations, and G0's context-limited abstention must not be penalized into unsupported answering.
