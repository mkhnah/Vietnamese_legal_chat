# Pilot versus batch1

```json
{
  "original_pilot30": {
    "types": {
      "ARTICLE_FULL": 11,
      "RIGHTS_AND_OBLIGATIONS": 4,
      "EXCEPTIONS": 1,
      "CLAUSE_SPECIFIC": 4,
      "CONDITIONS": 4,
      "CLARIFICATION": 3,
      "POINT_SPECIFIC": 2,
      "MULTI_CLAUSE": 1
    },
    "fixed_whole_article_prompt_count": 11
  },
  "selected_pilot28": {
    "types": {
      "ARTICLE_FULL": 11,
      "CLAUSE_SPECIFIC": 5,
      "CONDITIONS": 5,
      "CLARIFICATION": 3,
      "POINT_SPECIFIC": 2,
      "RIGHTS_AND_OBLIGATIONS": 1,
      "MULTI_CLAUSE": 1
    },
    "human_reviewed": 28,
    "accepted": 27,
    "needs_expert": 1
  },
  "new_batch": {
    "generated_candidates": 43,
    "retained_candidates": 43,
    "distinct_new_source_union": 24,
    "required_dependency_sources": 0,
    "contextual_extra_distinct_sources": 0,
    "pilot_accepted": 27,
    "pilot_reviewed": 28,
    "pilot_needs_expert": 1,
    "human_review_pending_new_batch": 43,
    "human_approved_new_batch": 0,
    "holdout_violations": 0,
    "unresolved_lineage": 0,
    "question_types": {
      "RIGHTS_AND_OBLIGATIONS": 6,
      "CLAUSE_SPECIFIC": 9,
      "CONDITIONS": 7,
      "ARTICLE_FULL": 8,
      "MULTI_CLAUSE": 5,
      "CLARIFICATION": 3,
      "POINT_SPECIFIC": 2,
      "EXCEPTIONS": 3
    },
    "domains": {
      "labor": 15,
      "education": 14,
      "housing": 14
    },
    "documents": {
      "45/2019/QH14": 15,
      "43/2019/QH14": 14,
      "91/2015/QH13": 13,
      "27/2023/QH15": 1
    },
    "risk": {
      "HIGH": 43
    },
    "bounded_screening": {
      "UNKNOWN": 29,
      "SUPPORTED": 14
    },
    "deferred_requests": 2,
    "normalized_full_source_quote_bodies": 14,
    "full_quote_count_method": "raw count exact body string; normalized count NFC/casefold/whitespace collapsed, both include heading and exclude only citation suffix; not a usefulness or completeness score",
    "full_article_quote_bodies": 10
  },
  "comparison_limitations": "Counts/contract properties only, not naturalness accuracy, boundedSUPPORTED accuracy or model improvement."
}
```

43new questions do not require snapshot text in every question; exact scope in metadata/evidence. Technical alignment neither proves relevance nor replaces actual human review. Same-source different intent retained. Shortage per type in distributionJSON; practical generation deferred rather than fabricated.
