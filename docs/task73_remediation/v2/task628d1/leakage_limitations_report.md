# Leakage limitations — Task 6.28D.1

Blocklist 414 IDs remains unchanged. Lexical 3-shingle Jaccard>=0.80 is a candidate heuristic, not proof of semantic leakage absence.

- A source can be held out while its cross-referenced office holders, amended provision, paraphrase, summary or synthetic QA derivatives are seen in training.
- Different wording of the same rule can have low Jaccard. Short questions have few shingles; shared boilerplate can inflate similarity, while rephrasing erases overlap.
- Version/amendment/replacement relations need document identity, exact provision scopes and snapshot dates; neither a source hash nor question wording closes this graph.
- A genuine same-source synthetic QA remains exposed even if its question text never matches. A different-source question is not automatically unseen when reference closure reaches seen sources.

Local source-first evidence confirms nine NĐ12 Articles48–56 referenced by the Article57 who-question are in train (38 samples), outside the 414-ID blocklist. The likely NĐ97 Article2 amendment target, NĐ81 Article31, appears in validation (2 samples), outside the blocklist. The latter target identity/necessity needs review in full document context. Article49 requires scoped clauses2/3, not blanket promotion of all its provisions.

D.2 should propose a **new** reservation/closure version only after reviewer determines minimum answer dependencies. Record direct, referenced, amendment, temporal and unresolved external edges; carry exposure and alias provenance into all derivatives. Narrow questions that intentionally ask literal references, or relabel seen-reference evaluation; do not erase legacy SFT. RAG retrieval may retain sources. D.1 makes no reservation edits and does not claim all 8 narrow questions require entire external statutes.

SEMANTIC LEAKAGE: UNVERIFIED. No inference of Adapter memorization, no certification of current law.
