# V1 root cause → V2 implementation / validation / tests

Dữ liệu v1 và reports cũ giữ nguyên. Đây là mapping implementation, không tuyên bố mọi semantic requirement đã được tự động giải quyết.

| V1 problem | V2 requirement / control | Implementation | Actual validation/test evidence |
| --- | --- | --- | --- |
| Sai tên luật/phạm vi chương | Official projection identity; hierarchy riêng | sft_candidate_v2.context; generate.make_candidate | test_negative_wrong_official_title; test_negative_wrong_hierarchy |
| Câu hỏi template lặp | Multi-family deterministic scope prompts, no forced paraphrase/quota | generate.QUESTION_TEMPLATES/generate | test_generation_reproducible_bytes; duplicate report |
| Hỏi toàn Điều/đáp một Khoản | ARTICLE unit must equal entire raw source; explicit scope | validator.validate_candidates WHOLE_ARTICLE_SCOPE/REQUIRED_EVIDENCE_COVERAGE | test_full_article_positive_control; test_negative_missing_facet |
| Mất điều kiện/ngoại lệ | Whole unit and parent exact quotation; semantic role proposals only | generate.unit_context; validator whole-input extractive contract | test_semantic_negatives_historical_actual_answers |
| Sai chủ thể | No legal paraphrase in production; actor role needs human review | FAITHFUL_SOURCE_EXTRACTION; actors PROPOSED | historical CIV_SUBJECT mutation |
| Sai quantity/unit/bound | Preserve whole scoped quote, numeric mentions high-risk | validator ANSWER_NOT_FAITHFUL_SCOPED_EXTRACTION; generate risk | historical LAB_2MONTH/LAB_WRONG_UNIT/LAB_INVERT_MIN |
| Mất AND/OR | Keep original logical words; do not infer approved relations | logical_relations PROPOSED, whole quote validation | historical CIV_AND_OR |
| Thiếu facts | Separate nonlegal CLARIFICATION; practical generation DEFER | clarification contract + deferred request | test_missing_practical_facts_clarifies_not_concludes; clarification positive |
| Nguồn không liên quan | Frozen evidence IDs/question/answer scope plus citation | validator SOURCE/CLAUSE/POINT/ANSWER_SCOPE checks | test_negative_foreign_answer; wrong_clause/point |
| Split sample riêng lẻ | Component planning direct/context/dependency and selected-source derivatives | sft_candidate_v2.split_components; split_group_proposal | test_source_groups_join_shared_dependencies; same-source scope retained |
| Benchmark/source overlap | 423 minimum + test-only source and conservative alias guard | generate.selection; ProtectionIndex; independent row validation | test_minimum423_original414_preserved; alias recomputation; blocked dependency |
| Metadata không đáng tin | Pin D3/final D2 manifests; reuse approved projection resolver | sft_candidate_v2.context | all preflight hash checks; test_nonexistent_source_rejected |
| Lexical = semantic truth | D2 bounded reuse; human completeness always pending | screening_dimensions; all review_required; no eligible flags | test_bounded_paraphrase_positive_control_review_only; false approval/export tests |
| Thiếu provenance | Source locations/hash/span/context/dependency lineage | make_candidate lineage; independent binding checks | test_negative_missing_lineage; test_missing_parent_context_lineage_rejected |
| Ghi ngoài dự kiến | Dry-run default, exact two output namespaces, O_EXCL/O_NOFOLLOW | sft_candidate_v2.fresh; builder main | fresh old namespace/overwrite and preexisting hash tests |

Các field actors/conditions/relations hiện là lexical/source-bound proposals để reviewer xác nhận, không full semantic decomposition. Legal paraphrase/practical application chưa đủ khả năng → DEFER hoặc human review; không đánh dấu semantic completeness PASS bằng exact phrase coverage.
