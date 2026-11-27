# Batch1 generation — actual results

```json
{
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
}
```

First controlled batch43 curated objectives/24sources; other sources lack source-reviewed objective specs in this version, not necessarily source errors. Practical facts/general paraphrase not established. No expansion into deferred902 or unsupported type to fill100.

Every new pair PENDING full human content review. Source24/proposed43 is an intentional controlled objective registry size, not a claim every other eligible source is unusable. Amendment metadata retained for affected education/housing sources; objectives only ask pinned original provisions, no amended/consolidated/current-law determination or use of amendment documents as evidence. Such current-law intents would DEFER. No approved training set, no train/val assignment, no model improvement claim. Source metadata identity is pinned, current-law validity not verified. Full source inventory recomputed, no902deferred sources opened.
