# Research questions — Task634

**Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

| RQ | Independent factor | Outcomes / null-compatible interpretation |
|---|---|---|
| RQ1 | Fixed / Recursive / Structure-aware, matched canonical corpus and budgets | Recall/MRR/evidence completeness; structure may help, tie or hurt |
| RQ2 | BM25 / Dense / Hybrid one-based RRF k60 | Paired retrieval/evidence outcomes and total cost; hybrid pool has two branches |
| RQ3 | E1 Fixed+BM25 versus E9 Structure+Hybrid, plus factorial controls | Legal correctness, grounding and citation quality; joint contrast cannot attribute effects to one component |
| RQ4 | Exact base versus fresh QLoRA adapter, four matched context regimes | Schema, supported answers, conditional clarification/abstention; no assumed fine-tuning gain |

RQ1/RQ2 require the full3×3 matrix; RQ3 uses factorial ablations to avoid confounding chunker and retriever. All comparisons may be null or negative. Task632 did not establish structure superiority; Task633B pilot4 questions is not a representative error-rate estimate. Novelty remains NOT_ESTABLISHED. Independent test must be unopened when configuration/checkpoint is selected.
