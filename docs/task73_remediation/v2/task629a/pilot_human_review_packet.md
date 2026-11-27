# Pilot SFT v2 — 100% human review required

Task6.29A CANDIDATE_ONLY / SNAPSHOT_ONLY. Không Gold, không training-ready. Decisions/corrections/reviewer rationale/name/time để trống. Bounded source alignment không phải semantic approval. Chọn ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW ở6.29B; không tự map sang gold enum.

## SFTV2-14a01ee70aec7bb97785ec97f49f76c657f57ae9e47027c4640b707412d74550

**Question:** Hãy trình bày đầy đủ nội dung của Bộ Luật lao động số 45/2019/QH14, Điều 77 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 77.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77"
    ],
    "evidence_ids": [
      "EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77"
    ],
    "evidence_ids": [
      "EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ Luật lao động số 45/2019/QH14; documents=45/2019/QH14; articles=[77]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77`; raw UTF8 hash `d93e83aeb58e6d4c30801c4cda1da6eeb2f52d117ec657aa3dfe89d1354abda6`

```text
Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.
```

**Evidence units / spans:**
- EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f; [0,282); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-44c2c2137799e56de95892ebb52df93d2ea6d6feb13faad7a25515ed93355c8b → EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- rights: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- obligations: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- quantities: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77", "projection_record_sha256": "c4b43d8d299eb66410735d10ace5ef2b3963df2c47ee47d0aab01da65e6fdab8", "raw_utf8_sha256": "d93e83aeb58e6d4c30801c4cda1da6eeb2f52d117ec657aa3dfe89d1354abda6", "source_location": {"line": 1377, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_461be49398e121363f0dea63"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-289da7695df3c09fb343776b4b894a739fc2779897734144db45bb6e02c66f41

**Question:** Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Luật Giáo dục số 43/2019/QH14, Điều 57 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Proposed answer:**

```text
Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57.
```

**Type / question scope / answer scope:** RIGHTS_AND_OBLIGATIONS

```json
{
  "question": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57"
    ],
    "evidence_ids": [
      "EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57"
    ],
    "evidence_ids": [
      "EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Giáo dục số 43/2019/QH14; documents=43/2019/QH14; articles=[57]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57`; raw UTF8 hash `309961c1b34c6d4c86b9e1d9ff65c80ad0d84b7b996de6b440409a27e8310779`

```text
Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.
```

**Evidence units / spans:**
- EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1; [0,253); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-d56c735bb2d82da994b4e7a50d8f1acc7181b0f6c6389fd027f04c6421769eb6 → EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,253)
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,253)
- logical_relations: EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,253)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57", "projection_record_sha256": "5431ee8b082ce1200447e4f03d584a1f3607ec129b728af924828952db268ad1", "raw_utf8_sha256": "309961c1b34c6d4c86b9e1d9ff65c80ad0d84b7b996de6b440409a27e8310779", "source_location": {"line": 111, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_7507c21803fe8830be7b751f"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-28bea2d40ec6bc064b7ce5446a505d8989d4192458dc0773f8dc48b398c48c00

**Question:** Hãy trình bày đầy đủ nội dung của Bộ luật Dân sự số 91/2015/QH13, Điều 564 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564"
    ],
    "evidence_ids": [
      "EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564"
    ],
    "evidence_ids": [
      "EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ luật Dân sự số 91/2015/QH13; documents=91/2015/QH13; articles=[564]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564`; raw UTF8 hash `2bdc2051243c25cb35e39c320a1a1d82bad30238b138f943e6407b24557ad6f2`

```text
Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.
```

**Evidence units / spans:**
- EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862; [0,447); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-0463a473d3c1a8eea255f0c376afaf456eefeb2c88bfb1dd583334985f72ee22 → EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- exceptions: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- obligations: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- quantities: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- logical_relations: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564", "projection_record_sha256": "42f14797ceccd943c17d6630e1e8ef0c557e3fa7e5414516260745e7a43d52f5", "raw_utf8_sha256": "2bdc2051243c25cb35e39c320a1a1d82bad30238b138f943e6407b24557ad6f2", "source_location": {"line": 973, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_24c43ea15c6bb089572af8c9"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, EXCEPTIONS, NUMERIC, MULTI_CLAUSE_COVERAGE

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-28d7619dc770aab3661f86b418ca472b78c5713244f05bea123d5ad75ef8bf87

**Question:** Đọc Bộ luật Dân sự số 91/2015/QH13, Điều 564, cần giữ cả quy tắc và trường hợp loại trừ nào? Trích nguyên văn quy định có ngoại lệ.

**Proposed answer:**

```text
Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564.
```

**Type / question scope / answer scope:** EXCEPTIONS

```json
{
  "question": {
    "kind": "EXCEPTIONS",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564"
    ],
    "evidence_ids": [
      "EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "EXCEPTIONS",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564"
    ],
    "evidence_ids": [
      "EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ luật Dân sự số 91/2015/QH13; documents=91/2015/QH13; articles=[564]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564`; raw UTF8 hash `2bdc2051243c25cb35e39c320a1a1d82bad30238b138f943e6407b24557ad6f2`

```text
Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.
```

**Evidence units / spans:**
- EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862; [0,447); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-0463a473d3c1a8eea255f0c376afaf456eefeb2c88bfb1dd583334985f72ee22 → EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- exceptions: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- obligations: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- quantities: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)
- logical_relations: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,447)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564", "projection_record_sha256": "42f14797ceccd943c17d6630e1e8ef0c557e3fa7e5414516260745e7a43d52f5", "raw_utf8_sha256": "2bdc2051243c25cb35e39c320a1a1d82bad30238b138f943e6407b24557ad6f2", "source_location": {"line": 973, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_24c43ea15c6bb089572af8c9"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, EXCEPTIONS, NUMERIC, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-2a2eb654e5385177ef2b610d8edd8ca1514fde42a34b2aada5709ad3be187882

**Question:** Hãy trình bày đầy đủ nội dung của Luật Giáo dục số 43/2019/QH14, Điều 106 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 106. Nguyên tắc hợp tác quốc tế về giáo dục
Nhà nước mở rộng, phát triển hợp tác quốc tế về giáo dục theo nguyên tắc tôn trọng độc lập, chủ quyền quốc gia, bình đẳng và các bên cùng có lợi.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 106.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106"
    ],
    "evidence_ids": [
      "EV2-5286da18b9e803429df85c2b62796198f38245c3cf059da9595fcbb9f1ffdfe9"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106"
    ],
    "evidence_ids": [
      "EV2-5286da18b9e803429df85c2b62796198f38245c3cf059da9595fcbb9f1ffdfe9"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Giáo dục số 43/2019/QH14; documents=43/2019/QH14; articles=[106]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106`; raw UTF8 hash `c7229b626ed4ff00f71ef1e1ba17f639933b72d000ff97404051028e35b99c63`

```text
Điều 106. Nguyên tắc hợp tác quốc tế về giáo dục
Nhà nước mở rộng, phát triển hợp tác quốc tế về giáo dục theo nguyên tắc tôn trọng độc lập, chủ quyền quốc gia, bình đẳng và các bên cùng có lợi.
```

**Evidence units / spans:**
- EV2-5286da18b9e803429df85c2b62796198f38245c3cf059da9595fcbb9f1ffdfe9; [0,194); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-5997f6cbd8c9b984f76429ef3e069439f59e737a4e3ca0bc1c3c26dd7ebd9c82 → EV2-5286da18b9e803429df85c2b62796198f38245c3cf059da9595fcbb9f1ffdfe9

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-5286da18b9e803429df85c2b62796198f38245c3cf059da9595fcbb9f1ffdfe9 [0,194)
- logical_relations: EV2-5286da18b9e803429df85c2b62796198f38245c3cf059da9595fcbb9f1ffdfe9 [0,194)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106", "projection_record_sha256": "f8d443295adead1f3c8f24ff6b368b973017e2667cad8b080a9b80b3471462d1", "raw_utf8_sha256": "c7229b626ed4ff00f71ef1e1ba17f639933b72d000ff97404051028e35b99c63", "source_location": {"line": 160, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_61ab78c5208a89a459fd6aa7"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** LOW; BOUNDED_DIRECT_RESTATEMENT_OR_NONLEGAL_CLARIFICATION

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-2e0a5bafd97f7b38d0f6407dd1625e7c48d65d71aaefb0f6aa901d5c95ee6f5f

**Question:** Nội dung trọn vẹn được ghi tại Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Proposed answer:**

```text
Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76"
    ],
    "evidence_ids": [
      "EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76"
    ],
    "evidence_ids": [
      "EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động; documents=145/2020/NĐ-CP; articles=[76]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76`; raw UTF8 hash `f0be3364adc2bafbe63eef8f568ba55d6adaa2ba9a9ba191b40edddcd300b575`

```text
Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.
```

**Evidence units / spans:**
- EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb; [0,354); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-c138915ca5374c1985ac0472b4d2172b8b9860ddf804e79c47f0a08978d04bf8 → EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)
- obligations: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)
- quantities: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)
- logical_relations: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76", "projection_record_sha256": "17e224945f5ba74f08d88d42e6235cd431abc76c152a613453276368f2dbb51b", "raw_utf8_sha256": "f0be3364adc2bafbe63eef8f568ba55d6adaa2ba9a9ba191b40edddcd300b575", "source_location": {"line": 1238, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_1fbcc80744a94a4102159653"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** LOW; BOUNDED_DIRECT_RESTATEMENT_OR_NONLEGAL_CLARIFICATION

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-42bafb34a5cf778fbf9a4a615a78dfd33b79b6c67f950102ea0bb220508ad57d

**Question:** Hãy trình bày đầy đủ nội dung của Bộ luật Dân sự số 91/2015/QH13, Điều 346 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346"
    ],
    "evidence_ids": [
      "EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346"
    ],
    "evidence_ids": [
      "EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ luật Dân sự số 91/2015/QH13; documents=91/2015/QH13; articles=[346]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346`; raw UTF8 hash `8ee1e4b400f69753843557b4df2da52664989db6125db9c0e40fe027d10061cb`

```text
Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.
```

**Evidence units / spans:**
- EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6; [0,263); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-24dbe6040d4a535b5c33e89b464f5ead7a2ee6da8f9d50e160f574327d39d02d → EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- rights: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- obligations: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- quantities: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- logical_relations: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346", "projection_record_sha256": "384a469eff17aeb8392a50d2276824f35ab56161e9f695a0b56f48f7707eeac3", "raw_utf8_sha256": "8ee1e4b400f69753843557b4df2da52664989db6125db9c0e40fe027d10061cb", "source_location": {"line": 755, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_f1002151d3ff5cd9f6cc151d"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-4a3ab842dbfacfb91afe036c6d8fa89df89e1405a01fae24674d80fdd25eaa66

**Question:** Hãy trình bày đầy đủ nội dung của Bộ Luật lao động số 45/2019/QH14, Điều 62 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề
1. Hai bên phải ký kết hợp đồng đào tạo nghề trong trường hợp người lao động được đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại ở trong nước hoặc nước ngoài từ kinh phí của người sử dụng lao động, kể cả kinh phí do đối tác tài trợ cho người sử dụng lao động.
Hợp đồng đào tạo nghề phải làm thành 02 bản, mỗi bên giữ 01 bản.
2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:
a) Nghề đào tạo;
b) Địa điểm, thời gian và tiền lương trong thời gian đào tạo;
c) Thời hạn cam kết phải làm việc sau khi được đào tạo;
d) Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo;
đ) Trách nhiệm của người sử dụng lao động;
e) Trách nhiệm của người lao động.
3. Chi phí đào tạo bao gồm các khoản chi có chứng từ hợp lệ về chi phí trả cho người dạy, tài liệu học tập, trường, lớp, máy, thiết bị, vật liệu thực hành, các chi phí khác hỗ trợ cho người học và tiền lương, tiền đóng bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp cho người học trong thời gian đi học. Trường hợp người lao động được gửi đi đào tạo ở nước ngoài thì chi phí đào tạo còn bao gồm chi phí đi lại, chi phí sinh hoạt trong thời gian đào tạo.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 62.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62"
    ],
    "evidence_ids": [
      "EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62"
    ],
    "evidence_ids": [
      "EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ Luật lao động số 45/2019/QH14; documents=45/2019/QH14; articles=[62]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62`; raw UTF8 hash `58de1e19d6338e0cc0d0993b1d56175828daa2bacccbceb0d297c2daabdd240d`

```text
Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề
1. Hai bên phải ký kết hợp đồng đào tạo nghề trong trường hợp người lao động được đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại ở trong nước hoặc nước ngoài từ kinh phí của người sử dụng lao động, kể cả kinh phí do đối tác tài trợ cho người sử dụng lao động.
Hợp đồng đào tạo nghề phải làm thành 02 bản, mỗi bên giữ 01 bản.
2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:
a) Nghề đào tạo;
b) Địa điểm, thời gian và tiền lương trong thời gian đào tạo;
c) Thời hạn cam kết phải làm việc sau khi được đào tạo;
d) Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo;
đ) Trách nhiệm của người sử dụng lao động;
e) Trách nhiệm của người lao động.
3. Chi phí đào tạo bao gồm các khoản chi có chứng từ hợp lệ về chi phí trả cho người dạy, tài liệu học tập, trường, lớp, máy, thiết bị, vật liệu thực hành, các chi phí khác hỗ trợ cho người học và tiền lương, tiền đóng bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp cho người học trong thời gian đi học. Trường hợp người lao động được gửi đi đào tạo ở nước ngoài thì chi phí đào tạo còn bao gồm chi phí đi lại, chi phí sinh hoạt trong thời gian đào tạo.
```

**Evidence units / spans:**
- EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d; [0,1225); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-8e76274b2dbce2efe2fd2c7083200042bf4dec8889e2ff7288d6f33d02362420 → EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,1225)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,1225)
- rights: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,1225)
- obligations: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,1225)
- quantities: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,1225)
- logical_relations: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,1225)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62", "projection_record_sha256": "f7da248fd04e0b47dc4056146cf0cca4a123edc627940fe06874da3c228ac645", "raw_utf8_sha256": "58de1e19d6338e0cc0d0993b1d56175828daa2bacccbceb0d297c2daabdd240d", "source_location": {"line": 1362, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_42ae7163a8458b9aeb075b28"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, MULTI_CLAUSE_COVERAGE

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-4bbdc8fa21542a40cdd6064d6ea39abb8f500e7e611ee389cee51918b5b747ba

**Question:** Tôi muốn đọc nội dung của Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Proposed answer:**

```text
Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:

1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74, khoản 1.
```

**Type / question scope / answer scope:** CLAUSE_SPECIFIC

```json
{
  "question": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74"
    ],
    "evidence_ids": [
      "EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28"
    ],
    "clause_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74"
    ],
    "evidence_ids": [
      "EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28"
    ],
    "clause_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động; documents=145/2020/NĐ-CP; articles=[74]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74`; raw UTF8 hash `3d291c6444bc0c9ce349305294834c8f9ac5177b9c5b867bddfa8f40d5fa082f`

```text
Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.
```

**Evidence units / spans:**
- EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28; [179,300); REQUIRED
- EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c; [0,178); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-9d64ec62545239fd5e6fc563943e8da7e89743d2bb79698751d0d3fd8879b230 → EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,178)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28 [179,300)
- actors: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,178)
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28 [179,300); EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,178)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c", "to": "EV2-ed24f3b6405d349c93ba13a7bd3343b36f243b6cd4766451ca9884031cd2be28", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74", "projection_record_sha256": "aa058d6bce9497e27ef7a61226c4227046e5877a826377188e5168c143cd167c", "raw_utf8_sha256": "3d291c6444bc0c9ce349305294834c8f9ac5177b9c5b867bddfa8f40d5fa082f", "source_location": {"line": 1236, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74", "evidence_id": "EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c", "source_span": {"start": 0, "end": 178, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_5e768b85df59df5a5731bd70"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-4d32278b6ea0c041e048be7978ae4d53efc6232ffae58c0d0c153b8ef69945b1

**Question:** Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Bộ luật Dân sự số 91/2015/QH13, Điều 346 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Proposed answer:**

```text
Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.
```

**Type / question scope / answer scope:** RIGHTS_AND_OBLIGATIONS

```json
{
  "question": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346"
    ],
    "evidence_ids": [
      "EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346"
    ],
    "evidence_ids": [
      "EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ luật Dân sự số 91/2015/QH13; documents=91/2015/QH13; articles=[346]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346`; raw UTF8 hash `8ee1e4b400f69753843557b4df2da52664989db6125db9c0e40fe027d10061cb`

```text
Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.
```

**Evidence units / spans:**
- EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6; [0,263); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-24dbe6040d4a535b5c33e89b464f5ead7a2ee6da8f9d50e160f574327d39d02d → EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- rights: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- obligations: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- quantities: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- logical_relations: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346", "projection_record_sha256": "384a469eff17aeb8392a50d2276824f35ab56161e9f695a0b56f48f7707eeac3", "raw_utf8_sha256": "8ee1e4b400f69753843557b4df2da52664989db6125db9c0e40fe027d10061cb", "source_location": {"line": 755, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_f1002151d3ff5cd9f6cc151d"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-504ea1568d97c1170796c73d4d8f58749bbc19d7d80fd25c907e55661a4bb21b

**Question:** Ở Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Proposed answer:**

```text
Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.

Nguồn (snapshot): Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17.
```

**Type / question scope / answer scope:** CONDITIONS

```json
{
  "question": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17"
    ],
    "evidence_ids": [
      "EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17"
    ],
    "evidence_ids": [
      "EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo; documents=81/2021/NĐ-CP; articles=[17]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17`; raw UTF8 hash `db139156c6cc3159f40474523ff566dc02cc739561f52095c9d5997c29e0e196`

```text
Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.
```

**Evidence units / spans:**
- EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78; [0,507); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-cabb712bffc4ca2575a941cd2b83a074dfc6e04ede8e5686f9f1570645b7bd17 → EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)
- logical_relations: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17", "projection_record_sha256": "7e10ae163e59324fa55af8f14a2cb8f4e33f14a385154c87782645169b227d18", "raw_utf8_sha256": "db139156c6cc3159f40474523ff566dc02cc739561f52095c9d5997c29e0e196", "source_location": {"line": 186, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_0c6d999e39c4544f299d6ba2"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-6716ba61d1bc7af0156743a771050f08dbfa94b48dd57e99ad088770500ee8f1

**Question:** Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17. Có thể kết luận áp dụng cho tôi ngay không?

**Proposed answer:**

```text
Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.
```

**Type / question scope / answer scope:** CLARIFICATION

```json
{
  "question": {
    "kind": "CLARIFICATION",
    "source_record_ids": [
      "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17"
    ],
    "evidence_ids": [],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [
      "subject",
      "case_facts"
    ],
    "required_dependency_source_ids": [],
    "legal_determination": false
  },
  "answer": {
    "kind": "CLARIFICATION",
    "source_record_ids": [
      "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17"
    ],
    "evidence_ids": [],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [
      "subject",
      "case_facts"
    ],
    "required_dependency_source_ids": [],
    "legal_determination": false
  }
}
```

**Official source identity:** Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo; documents=81/2021/NĐ-CP; articles=[17]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17`; raw UTF8 hash `db139156c6cc3159f40474523ff566dc02cc739561f52095c9d5997c29e0e196`

```text
Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.
```

**Evidence units / spans:**
- EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78; [0,507); OPTIONAL_CLARIFICATION_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** 

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: [No lexical-role candidate; not proof of absence]
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17", "projection_record_sha256": "7e10ae163e59324fa55af8f14a2cb8f4e33f14a385154c87782645169b227d18", "raw_utf8_sha256": "db139156c6cc3159f40474523ff566dc02cc739561f52095c9d5997c29e0e196", "source_location": {"line": 186, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_0c6d999e39c4544f299d6ba2"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-6ac3bd64b61f90ecb7526a44fbf646a03f319e3ad51fe9fd3867f4fc78f518bd

**Question:** Hãy trích Bộ luật Dân sự số 91/2015/QH13, Điều 564, khoản 1, điểm a và giữ nguyên phần dẫn làm rõ chủ thể, điều kiện của điểm.

**Proposed answer:**

```text
Điều 564. Ủy quyền lại

1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:

a) Có sự đồng ý của bên ủy quyền;

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564, khoản 1, điểm a.
```

**Type / question scope / answer scope:** POINT_SPECIFIC

```json
{
  "question": {
    "kind": "POINT_SPECIFIC",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564"
    ],
    "evidence_ids": [
      "EV2-c5ef75d0262866b904ed87293d4841be698bb5dc08e8256b3b107840e444c040"
    ],
    "clause_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564::CLAUSE-1"
    ],
    "point_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564::CLAUSE-1::POINT-a"
    ],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "POINT_SPECIFIC",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564"
    ],
    "evidence_ids": [
      "EV2-c5ef75d0262866b904ed87293d4841be698bb5dc08e8256b3b107840e444c040"
    ],
    "clause_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564::CLAUSE-1"
    ],
    "point_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564::CLAUSE-1::POINT-a"
    ],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ luật Dân sự số 91/2015/QH13; documents=91/2015/QH13; articles=[564]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564`; raw UTF8 hash `2bdc2051243c25cb35e39c320a1a1d82bad30238b138f943e6407b24557ad6f2`

```text
Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.
```

**Evidence units / spans:**
- EV2-c5ef75d0262866b904ed87293d4841be698bb5dc08e8256b3b107840e444c040; [103,136); REQUIRED
- EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862; [0,22); PARENT_CONTEXT
- EV2-2426987916a39b847b590da75d87ea7b482a93ae73a219f3d7207a1f9f8a26c5; [23,102); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-8f0a5c09cedcc8c226a7af3962ccd1e4ca314bb4d7db4dcf81cb7edee5834bfc → EV2-c5ef75d0262866b904ed87293d4841be698bb5dc08e8256b3b107840e444c040

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-2426987916a39b847b590da75d87ea7b482a93ae73a219f3d7207a1f9f8a26c5 [23,102)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-2426987916a39b847b590da75d87ea7b482a93ae73a219f3d7207a1f9f8a26c5 [23,102)
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862 [0,22); EV2-2426987916a39b847b590da75d87ea7b482a93ae73a219f3d7207a1f9f8a26c5 [23,102)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862", "to": "EV2-c5ef75d0262866b904ed87293d4841be698bb5dc08e8256b3b107840e444c040", "status": "PROPOSED"}, {"type": "CONTEXT_REQUIRED", "from": "EV2-2426987916a39b847b590da75d87ea7b482a93ae73a219f3d7207a1f9f8a26c5", "to": "EV2-c5ef75d0262866b904ed87293d4841be698bb5dc08e8256b3b107840e444c040", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564", "projection_record_sha256": "42f14797ceccd943c17d6630e1e8ef0c557e3fa7e5414516260745e7a43d52f5", "raw_utf8_sha256": "2bdc2051243c25cb35e39c320a1a1d82bad30238b138f943e6407b24557ad6f2", "source_location": {"line": 973, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564", "evidence_id": "EV2-303dc1676e078f5b3c25eb95280587cea2d57fdfe4a9a8b424e265f383eb9862", "source_span": {"start": 0, "end": 22, "unit": "unicode_codepoint", "end_exclusive": true}}, {"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564", "evidence_id": "EV2-2426987916a39b847b590da75d87ea7b482a93ae73a219f3d7207a1f9f8a26c5", "source_span": {"start": 23, "end": 102, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_24c43ea15c6bb089572af8c9"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, EXCEPTIONS, NUMERIC, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-6c4f750d7b60c33a4aa0083322585d7b049cd0062396f5c0b58febeba69a1266

**Question:** Hãy trình bày đầy đủ nội dung của Luật Giáo dục số 43/2019/QH14, Điều 57 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57"
    ],
    "evidence_ids": [
      "EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57"
    ],
    "evidence_ids": [
      "EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Giáo dục số 43/2019/QH14; documents=43/2019/QH14; articles=[57]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57`; raw UTF8 hash `309961c1b34c6d4c86b9e1d9ff65c80ad0d84b7b996de6b440409a27e8310779`

```text
Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.
```

**Evidence units / spans:**
- EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1; [0,253); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-d56c735bb2d82da994b4e7a50d8f1acc7181b0f6c6389fd027f04c6421769eb6 → EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,253)
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,253)
- logical_relations: EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,253)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57", "projection_record_sha256": "5431ee8b082ce1200447e4f03d584a1f3607ec129b728af924828952db268ad1", "raw_utf8_sha256": "309961c1b34c6d4c86b9e1d9ff65c80ad0d84b7b996de6b440409a27e8310779", "source_location": {"line": 111, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_7507c21803fe8830be7b751f"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC, MULTI_CLAUSE_COVERAGE

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-73e8ce7ab76a3130c0a41cd98da3303ccecab75ebe23b4b30b2435eb77917206

**Question:** Ở Bộ luật Dân sự số 91/2015/QH13, Điều 346, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Proposed answer:**

```text
Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.
```

**Type / question scope / answer scope:** CONDITIONS

```json
{
  "question": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346"
    ],
    "evidence_ids": [
      "EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346"
    ],
    "evidence_ids": [
      "EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ luật Dân sự số 91/2015/QH13; documents=91/2015/QH13; articles=[346]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346`; raw UTF8 hash `8ee1e4b400f69753843557b4df2da52664989db6125db9c0e40fe027d10061cb`

```text
Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.
```

**Evidence units / spans:**
- EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6; [0,263); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-24dbe6040d4a535b5c33e89b464f5ead7a2ee6da8f9d50e160f574327d39d02d → EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- rights: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- obligations: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- quantities: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)
- logical_relations: EV2-e8201622835fda681cbce5ad096a7af3d2253d9c362554fbc4d287ebe57374f6 [0,263)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346", "projection_record_sha256": "384a469eff17aeb8392a50d2276824f35ab56161e9f695a0b56f48f7707eeac3", "raw_utf8_sha256": "8ee1e4b400f69753843557b4df2da52664989db6125db9c0e40fe027d10061cb", "source_location": {"line": 755, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_f1002151d3ff5cd9f6cc151d"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-77bda4d363d1c184e82dbdbf02693b2fe4e2b0d8194dc9aef3d3d1435dedb3d0

**Question:** Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Bộ Luật lao động số 45/2019/QH14, Điều 77 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Proposed answer:**

```text
Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 77.
```

**Type / question scope / answer scope:** RIGHTS_AND_OBLIGATIONS

```json
{
  "question": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77"
    ],
    "evidence_ids": [
      "EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77"
    ],
    "evidence_ids": [
      "EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ Luật lao động số 45/2019/QH14; documents=45/2019/QH14; articles=[77]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77`; raw UTF8 hash `d93e83aeb58e6d4c30801c4cda1da6eeb2f52d117ec657aa3dfe89d1354abda6`

```text
Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.
```

**Evidence units / spans:**
- EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f; [0,282); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-44c2c2137799e56de95892ebb52df93d2ea6d6feb13faad7a25515ed93355c8b → EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- rights: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- obligations: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- quantities: EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f [0,282)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77", "projection_record_sha256": "c4b43d8d299eb66410735d10ace5ef2b3963df2c47ee47d0aab01da65e6fdab8", "raw_utf8_sha256": "d93e83aeb58e6d4c30801c4cda1da6eeb2f52d117ec657aa3dfe89d1354abda6", "source_location": {"line": 1377, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_461be49398e121363f0dea63"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-79fa02434d17c943abde2be239741fdf6eb57d06e9cb1565bf961545510ff643

**Question:** Tôi muốn đọc nội dung của Luật Giáo dục số 43/2019/QH14, Điều 57, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Proposed answer:**

```text
Điều 57. Hội đồng tư vấn trong nhà trường

1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57, khoản 1.
```

**Type / question scope / answer scope:** CLAUSE_SPECIFIC

```json
{
  "question": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57"
    ],
    "evidence_ids": [
      "EV2-eb7f87e152b0ccde2599cbd92c7fe86b5347d7c3d33acf129ff29c4363c946a2"
    ],
    "clause_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57"
    ],
    "evidence_ids": [
      "EV2-eb7f87e152b0ccde2599cbd92c7fe86b5347d7c3d33acf129ff29c4363c946a2"
    ],
    "clause_ids": [
      "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Giáo dục số 43/2019/QH14; documents=43/2019/QH14; articles=[57]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57`; raw UTF8 hash `309961c1b34c6d4c86b9e1d9ff65c80ad0d84b7b996de6b440409a27e8310779`

```text
Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.
```

**Evidence units / spans:**
- EV2-eb7f87e152b0ccde2599cbd92c7fe86b5347d7c3d33acf129ff29c4363c946a2; [42,169); REQUIRED
- EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1; [0,41); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-ec79341c3a2d3c638abd6350120b59ccd60144a5f8018cf1d7f42667ebfe3e03 → EV2-eb7f87e152b0ccde2599cbd92c7fe86b5347d7c3d33acf129ff29c4363c946a2

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-eb7f87e152b0ccde2599cbd92c7fe86b5347d7c3d33acf129ff29c4363c946a2 [42,169); EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1 [0,41)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1", "to": "EV2-eb7f87e152b0ccde2599cbd92c7fe86b5347d7c3d33acf129ff29c4363c946a2", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57", "projection_record_sha256": "5431ee8b082ce1200447e4f03d584a1f3607ec129b728af924828952db268ad1", "raw_utf8_sha256": "309961c1b34c6d4c86b9e1d9ff65c80ad0d84b7b996de6b440409a27e8310779", "source_location": {"line": 111, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57", "evidence_id": "EV2-1a0a81746c792984565ba89b0a2a3146dc0a89a8b84fb25960be17f3cd3309b1", "source_span": {"start": 0, "end": 41, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_7507c21803fe8830be7b751f"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-7a86eb8daf827a91fe95aa3b728e5cadebe10e0f4b57fc7876988efd5d724b8d

**Question:** Hãy trình bày đầy đủ nội dung của Luật Nhà ở số 27/2023/QH15, Điều 187 theo snapshot, gồm cả các đoạn không đánh số.

**Proposed answer:**

```text
Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187"
    ],
    "evidence_ids": [
      "EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187"
    ],
    "evidence_ids": [
      "EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Nhà ở số 27/2023/QH15; documents=27/2023/QH15; articles=[187]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187`; raw UTF8 hash `18c77d0cfb9c2b4f00d98d495fcc0f60f401718f4c2fa4634ea02937bcef7563`

```text
Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.
```

**Evidence units / spans:**
- EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255; [0,506); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-5206b5e4df74d7a3f6c55c3f9c387590959566fe7b08ab31efb3f5a71ca10645 → EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- rights: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- obligations: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- quantities: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187", "projection_record_sha256": "98b316a020d5b537b7a7c1924729a5b45a25e1e98673ec4d8bff2581b8f3e2ce", "raw_utf8_sha256": "18c77d0cfb9c2b4f00d98d495fcc0f60f401718f4c2fa4634ea02937bcef7563", "source_location": {"line": 398, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_66187b0f6115b470233d0fa1"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, MULTI_CLAUSE_COVERAGE

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-7b672f12a1a92fbc1691ad0cda07718c017ea07dfe188c248450e4b8c7956265

**Question:** Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về Bộ Luật lao động số 45/2019/QH14, Điều 77. Có thể kết luận áp dụng cho tôi ngay không?

**Proposed answer:**

```text
Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.
```

**Type / question scope / answer scope:** CLARIFICATION

```json
{
  "question": {
    "kind": "CLARIFICATION",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77"
    ],
    "evidence_ids": [],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [
      "subject",
      "case_facts"
    ],
    "required_dependency_source_ids": [],
    "legal_determination": false
  },
  "answer": {
    "kind": "CLARIFICATION",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77"
    ],
    "evidence_ids": [],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [
      "subject",
      "case_facts"
    ],
    "required_dependency_source_ids": [],
    "legal_determination": false
  }
}
```

**Official source identity:** Bộ Luật lao động số 45/2019/QH14; documents=45/2019/QH14; articles=[77]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77`; raw UTF8 hash `d93e83aeb58e6d4c30801c4cda1da6eeb2f52d117ec657aa3dfe89d1354abda6`

```text
Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.
```

**Evidence units / spans:**
- EV2-58e70c640e751ee498dbce8d736c30619a9d5d1fa1012e352855432083cc7a1f; [0,282); OPTIONAL_CLARIFICATION_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** 

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: [No lexical-role candidate; not proof of absence]
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77", "projection_record_sha256": "c4b43d8d299eb66410735d10ace5ef2b3963df2c47ee47d0aab01da65e6fdab8", "raw_utf8_sha256": "d93e83aeb58e6d4c30801c4cda1da6eeb2f52d117ec657aa3dfe89d1354abda6", "source_location": {"line": 1377, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_461be49398e121363f0dea63"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-7c8feb20686128b3a45063e46295f9ff8a0cab163644f1d77fc1ed259e460961

**Question:** Tôi muốn đọc nội dung của Luật Nhà ở số 27/2023/QH15, Điều 187, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Proposed answer:**

```text
Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung

1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187, khoản 1.
```

**Type / question scope / answer scope:** CLAUSE_SPECIFIC

```json
{
  "question": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187"
    ],
    "evidence_ids": [
      "EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c"
    ],
    "clause_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187"
    ],
    "evidence_ids": [
      "EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c"
    ],
    "clause_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Nhà ở số 27/2023/QH15; documents=27/2023/QH15; articles=[187]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187`; raw UTF8 hash `18c77d0cfb9c2b4f00d98d495fcc0f60f401718f4c2fa4634ea02937bcef7563`

```text
Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.
```

**Evidence units / spans:**
- EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c; [52,168); REQUIRED
- EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255; [0,51); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-e72a75b9407fae91bb9b5a0dafba1734c718a9aeb2c8500a01955df077ec13a7 → EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c [52,168)
- rights: EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c [52,168)
- obligations: EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c [52,168)
- quantities: EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c [52,168); EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,51)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255", "to": "EV2-87b06b5d9db5f7f23a66c0d7adc18a2d12662bc0e48d5a752071fee1f8e5593c", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187", "projection_record_sha256": "98b316a020d5b537b7a7c1924729a5b45a25e1e98673ec4d8bff2581b8f3e2ce", "raw_utf8_sha256": "18c77d0cfb9c2b4f00d98d495fcc0f60f401718f4c2fa4634ea02937bcef7563", "source_location": {"line": 398, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187", "evidence_id": "EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255", "source_span": {"start": 0, "end": 51, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_66187b0f6115b470233d0fa1"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-88ae2eb848cbe4ea43c859d9e26a0df5f2c69b30d7ffb3fdc295263d401385df

**Question:** Hãy trình bày chung các khoản được chỉ rõ tại Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 1, 2, giữ nguyên điều kiện và phạm vi của từng khoản.

**Proposed answer:**

```text
Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề

1. Hai bên phải ký kết hợp đồng đào tạo nghề trong trường hợp người lao động được đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại ở trong nước hoặc nước ngoài từ kinh phí của người sử dụng lao động, kể cả kinh phí do đối tác tài trợ cho người sử dụng lao động.
Hợp đồng đào tạo nghề phải làm thành 02 bản, mỗi bên giữ 01 bản.

2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:
a) Nghề đào tạo;
b) Địa điểm, thời gian và tiền lương trong thời gian đào tạo;
c) Thời hạn cam kết phải làm việc sau khi được đào tạo;
d) Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo;
đ) Trách nhiệm của người sử dụng lao động;
e) Trách nhiệm của người lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 1, 2.
```

**Type / question scope / answer scope:** MULTI_CLAUSE

```json
{
  "question": {
    "kind": "MULTI_CLAUSE",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62"
    ],
    "evidence_ids": [
      "EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10",
      "EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147"
    ],
    "clause_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-1",
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-2"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "MULTI_CLAUSE",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62"
    ],
    "evidence_ids": [
      "EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10",
      "EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147"
    ],
    "clause_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-1",
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-2"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ Luật lao động số 45/2019/QH14; documents=45/2019/QH14; articles=[62]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62`; raw UTF8 hash `58de1e19d6338e0cc0d0993b1d56175828daa2bacccbceb0d297c2daabdd240d`

```text
Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề
1. Hai bên phải ký kết hợp đồng đào tạo nghề trong trường hợp người lao động được đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại ở trong nước hoặc nước ngoài từ kinh phí của người sử dụng lao động, kể cả kinh phí do đối tác tài trợ cho người sử dụng lao động.
Hợp đồng đào tạo nghề phải làm thành 02 bản, mỗi bên giữ 01 bản.
2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:
a) Nghề đào tạo;
b) Địa điểm, thời gian và tiền lương trong thời gian đào tạo;
c) Thời hạn cam kết phải làm việc sau khi được đào tạo;
d) Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo;
đ) Trách nhiệm của người sử dụng lao động;
e) Trách nhiệm của người lao động.
3. Chi phí đào tạo bao gồm các khoản chi có chứng từ hợp lệ về chi phí trả cho người dạy, tài liệu học tập, trường, lớp, máy, thiết bị, vật liệu thực hành, các chi phí khác hỗ trợ cho người học và tiền lương, tiền đóng bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp cho người học trong thời gian đi học. Trường hợp người lao động được gửi đi đào tạo ở nước ngoài thì chi phí đào tạo còn bao gồm chi phí đi lại, chi phí sinh hoạt trong thời gian đào tạo.
```

**Evidence units / spans:**
- EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10; [99,429); REQUIRED
- EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147; [430,765); REQUIRED
- EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d; [0,98); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-37444d751574084d2ba679b11a9442d99b357403b303dcb02bffa0511a6c662b → EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10; FACET-7c746c63952ee171f1a68c718ff30f21fa5e9789f76c62c1d1dddc6923597667 → EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10 [99,429); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,765)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10 [99,429); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,765); EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,98)
- rights: EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10 [99,429); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,765)
- obligations: EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10 [99,429); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,765)
- quantities: EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10 [99,429); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,765); EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,98)
- logical_relations: EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10 [99,429); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,765); EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,98)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d", "to": "EV2-87fa47bed78374b6e22311be265c36b988f2965013dc6c8474497a7c401f7a10", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62", "projection_record_sha256": "f7da248fd04e0b47dc4056146cf0cca4a123edc627940fe06874da3c228ac645", "raw_utf8_sha256": "58de1e19d6338e0cc0d0993b1d56175828daa2bacccbceb0d297c2daabdd240d", "source_location": {"line": 1362, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62", "evidence_id": "EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d", "source_span": {"start": 0, "end": 98, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_42ae7163a8458b9aeb075b28"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-9d3f6074952cf7a86ab945aa601f2223b58add3e7a0c6b07da47d1a7ed70aaaf

**Question:** Tôi muốn đọc nội dung của Luật Nhà ở số 27/2023/QH15, Điều 118, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Proposed answer:**

```text
Điều 118. Nội dung quản lý, sử dụng nhà ở

1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 118, khoản 1.
```

**Type / question scope / answer scope:** CLAUSE_SPECIFIC

```json
{
  "question": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118"
    ],
    "evidence_ids": [
      "EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9"
    ],
    "clause_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CLAUSE_SPECIFIC",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118"
    ],
    "evidence_ids": [
      "EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9"
    ],
    "clause_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118::CLAUSE-1"
    ],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Nhà ở số 27/2023/QH15; documents=27/2023/QH15; articles=[118]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118`; raw UTF8 hash `f2e8d848d3e40bc53bef2e83ad8214c9293ade92c7ca43275d404138d3818dd8`

```text
Điều 118. Nội dung quản lý, sử dụng nhà ở
1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.
2. Quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử.
3. Quản lý, sử dụng nhà ở thuộc tài sản công.
4. Bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở.
```

**Evidence units / spans:**
- EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9; [42,91); REQUIRED
- EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb; [0,41); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-82db2f0af1d50b6c87e69a8111e0c18cfeb4c624ccc91ae576f5d6d4b8296a62 → EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9 [42,91); EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb [0,41)
- logical_relations: EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9 [42,91)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb", "to": "EV2-b5c21c553a80fe6e604fed92fcbc84b6cc1b6bcbbb80709e0c0f1e82b188bdb9", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118", "projection_record_sha256": "154bb9abb414f76a97aba199b5b3217344fb482ffd5bed1d9d883585967f0e23", "raw_utf8_sha256": "f2e8d848d3e40bc53bef2e83ad8214c9293ade92c7ca43275d404138d3818dd8", "source_location": {"line": 329, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118", "evidence_id": "EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb", "source_span": {"start": 0, "end": 41, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_4ff2f28ddcfa56fc22b6196b"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-9d4074b9114037b6b1e52669a5b6e4152e3c9fd3d56a437daaa01c5991e418a5

**Question:** Hãy trích Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 2, điểm a và giữ nguyên phần dẫn làm rõ chủ thể, điều kiện của điểm.

**Proposed answer:**

```text
Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề

2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:

a) Nghề đào tạo;

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 2, điểm a.
```

**Type / question scope / answer scope:** POINT_SPECIFIC

```json
{
  "question": {
    "kind": "POINT_SPECIFIC",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62"
    ],
    "evidence_ids": [
      "EV2-e7c2dcb4afb4fce55809b6f93648b7149efa80792ab2e4f4ce6914d852097500"
    ],
    "clause_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-2"
    ],
    "point_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-2::POINT-a"
    ],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "POINT_SPECIFIC",
    "source_record_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62"
    ],
    "evidence_ids": [
      "EV2-e7c2dcb4afb4fce55809b6f93648b7149efa80792ab2e4f4ce6914d852097500"
    ],
    "clause_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-2"
    ],
    "point_ids": [
      "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62::CLAUSE-2::POINT-a"
    ],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Bộ Luật lao động số 45/2019/QH14; documents=45/2019/QH14; articles=[62]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62`; raw UTF8 hash `58de1e19d6338e0cc0d0993b1d56175828daa2bacccbceb0d297c2daabdd240d`

```text
Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề
1. Hai bên phải ký kết hợp đồng đào tạo nghề trong trường hợp người lao động được đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại ở trong nước hoặc nước ngoài từ kinh phí của người sử dụng lao động, kể cả kinh phí do đối tác tài trợ cho người sử dụng lao động.
Hợp đồng đào tạo nghề phải làm thành 02 bản, mỗi bên giữ 01 bản.
2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:
a) Nghề đào tạo;
b) Địa điểm, thời gian và tiền lương trong thời gian đào tạo;
c) Thời hạn cam kết phải làm việc sau khi được đào tạo;
d) Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo;
đ) Trách nhiệm của người sử dụng lao động;
e) Trách nhiệm của người lao động.
3. Chi phí đào tạo bao gồm các khoản chi có chứng từ hợp lệ về chi phí trả cho người dạy, tài liệu học tập, trường, lớp, máy, thiết bị, vật liệu thực hành, các chi phí khác hỗ trợ cho người học và tiền lương, tiền đóng bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp cho người học trong thời gian đi học. Trường hợp người lao động được gửi đi đào tạo ở nước ngoài thì chi phí đào tạo còn bao gồm chi phí đi lại, chi phí sinh hoạt trong thời gian đào tạo.
```

**Evidence units / spans:**
- EV2-e7c2dcb4afb4fce55809b6f93648b7149efa80792ab2e4f4ce6914d852097500; [493,509); REQUIRED
- EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d; [0,98); PARENT_CONTEXT
- EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147; [430,492); PARENT_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-d68ceed90393559692a13b5ce3ecebcfe588cac4c6dde5fce70280be3331d04c → EV2-e7c2dcb4afb4fce55809b6f93648b7149efa80792ab2e4f4ce6914d852097500

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,98)
- rights: [No lexical-role candidate; not proof of absence]
- obligations: EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,492)
- quantities: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,98); EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147 [430,492)
- logical_relations: EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d [0,98)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** [{"type": "CONTEXT_REQUIRED", "from": "EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d", "to": "EV2-e7c2dcb4afb4fce55809b6f93648b7149efa80792ab2e4f4ce6914d852097500", "status": "PROPOSED"}, {"type": "CONTEXT_REQUIRED", "from": "EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147", "to": "EV2-e7c2dcb4afb4fce55809b6f93648b7149efa80792ab2e4f4ce6914d852097500", "status": "PROPOSED"}]

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62", "projection_record_sha256": "f7da248fd04e0b47dc4056146cf0cca4a123edc627940fe06874da3c228ac645", "raw_utf8_sha256": "58de1e19d6338e0cc0d0993b1d56175828daa2bacccbceb0d297c2daabdd240d", "source_location": {"line": 1362, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [{"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62", "evidence_id": "EV2-476b7ab9e600ae2a97f498fe0f0701b889fc01042fd695b35c59c01cffa59e3d", "source_span": {"start": 0, "end": 98, "unit": "unicode_codepoint", "end_exclusive": true}}, {"source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62", "evidence_id": "EV2-7d6f6a163874e709be4190782c190c530a1f623f2d0f0c6e47d48b80abf25147", "source_span": {"start": 430, "end": 492, "unit": "unicode_codepoint", "end_exclusive": true}}], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_42ae7163a8458b9aeb075b28"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-ac5a7d61e7ef75d508c714f081d7caa8cb6c040d88f25b8b28844d3c3008ad46

**Question:** Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về Luật Nhà ở số 27/2023/QH15, Điều 118. Có thể kết luận áp dụng cho tôi ngay không?

**Proposed answer:**

```text
Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.
```

**Type / question scope / answer scope:** CLARIFICATION

```json
{
  "question": {
    "kind": "CLARIFICATION",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118"
    ],
    "evidence_ids": [],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [
      "subject",
      "case_facts"
    ],
    "required_dependency_source_ids": [],
    "legal_determination": false
  },
  "answer": {
    "kind": "CLARIFICATION",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118"
    ],
    "evidence_ids": [],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [
      "subject",
      "case_facts"
    ],
    "required_dependency_source_ids": [],
    "legal_determination": false
  }
}
```

**Official source identity:** Luật Nhà ở số 27/2023/QH15; documents=27/2023/QH15; articles=[118]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118`; raw UTF8 hash `f2e8d848d3e40bc53bef2e83ad8214c9293ade92c7ca43275d404138d3818dd8`

```text
Điều 118. Nội dung quản lý, sử dụng nhà ở
1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.
2. Quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử.
3. Quản lý, sử dụng nhà ở thuộc tài sản công.
4. Bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở.
```

**Evidence units / spans:**
- EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb; [0,270); OPTIONAL_CLARIFICATION_CONTEXT

**Required content facets (PROPOSED, not independent rules/Gold):** 

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: [No lexical-role candidate; not proof of absence]
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118", "projection_record_sha256": "154bb9abb414f76a97aba199b5b3217344fb482ffd5bed1d9d883585967f0e23", "raw_utf8_sha256": "f2e8d848d3e40bc53bef2e83ad8214c9293ade92c7ca43275d404138d3818dd8", "source_location": {"line": 329, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_4ff2f28ddcfa56fc22b6196b"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "UNKNOWN",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "UNKNOWN",
    "assessment_capability": "UNSUPPORTED_FREE_TEXT_CAPABILITY",
    "semantic_complete": false,
    "method": "No demonstrated whole-input interpretation",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-b7c0ca3d932df5e2abc488f4e0b558f3c9bbf73cc9942f6a0952753935f3f073

**Question:** Nội dung trọn vẹn được ghi tại Luật Nhà ở số 27/2023/QH15, Điều 118 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Proposed answer:**

```text
Điều 118. Nội dung quản lý, sử dụng nhà ở
1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.
2. Quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử.
3. Quản lý, sử dụng nhà ở thuộc tài sản công.
4. Bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 118.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118"
    ],
    "evidence_ids": [
      "EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118"
    ],
    "evidence_ids": [
      "EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Nhà ở số 27/2023/QH15; documents=27/2023/QH15; articles=[118]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118`; raw UTF8 hash `f2e8d848d3e40bc53bef2e83ad8214c9293ade92c7ca43275d404138d3818dd8`

```text
Điều 118. Nội dung quản lý, sử dụng nhà ở
1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.
2. Quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử.
3. Quản lý, sử dụng nhà ở thuộc tài sản công.
4. Bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở.
```

**Evidence units / spans:**
- EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb; [0,270); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-2268331b4ac97accfc01152bc3a83d7de15b95154c6744220a5609fc1b5523c3 → EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb [0,270)
- logical_relations: EV2-9a20de3e0d296cabbd24ee28cbd0b7747885b4487b98710d8e86bee90a6288eb [0,270)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118", "projection_record_sha256": "154bb9abb414f76a97aba199b5b3217344fb482ffd5bed1d9d883585967f0e23", "raw_utf8_sha256": "f2e8d848d3e40bc53bef2e83ad8214c9293ade92c7ca43275d404138d3818dd8", "source_location": {"line": 329, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_4ff2f28ddcfa56fc22b6196b"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; NUMERIC, MULTI_CLAUSE_COVERAGE

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-c4fa74a20487c075f6807e2d1aaefec4e553b292091274ef3574115dc984a02e

**Question:** Nội dung trọn vẹn được ghi tại Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Proposed answer:**

```text
Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.

Nguồn (snapshot): Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17"
    ],
    "evidence_ids": [
      "EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17"
    ],
    "evidence_ids": [
      "EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo; documents=81/2021/NĐ-CP; articles=[17]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17`; raw UTF8 hash `db139156c6cc3159f40474523ff566dc02cc739561f52095c9d5997c29e0e196`

```text
Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.
```

**Evidence units / spans:**
- EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78; [0,507); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-cabb712bffc4ca2575a941cd2b83a074dfc6e04ede8e5686f9f1570645b7bd17 → EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)
- logical_relations: EV2-7471248a5379b741941453209df9de3c530052d7f9ef2f8034c516e7736d9f78 [0,507)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17", "projection_record_sha256": "7e10ae163e59324fa55af8f14a2cb8f4e33f14a385154c87782645169b227d18", "raw_utf8_sha256": "db139156c6cc3159f40474523ff566dc02cc739561f52095c9d5997c29e0e196", "source_location": {"line": 186, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_0c6d999e39c4544f299d6ba2"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-cc7caaaddb3b50e05dd7fe62140a6c5f2f66568a6338e2cdd6de09ec33631131

**Question:** Ở Luật Nhà ở số 27/2023/QH15, Điều 187, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Proposed answer:**

```text
Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187.
```

**Type / question scope / answer scope:** CONDITIONS

```json
{
  "question": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187"
    ],
    "evidence_ids": [
      "EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187"
    ],
    "evidence_ids": [
      "EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Luật Nhà ở số 27/2023/QH15; documents=27/2023/QH15; articles=[187]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187`; raw UTF8 hash `18c77d0cfb9c2b4f00d98d495fcc0f60f401718f4c2fa4634ea02937bcef7563`

```text
Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.
```

**Evidence units / spans:**
- EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255; [0,506); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-5206b5e4df74d7a3f6c55c3f9c387590959566fe7b08ab31efb3f5a71ca10645 → EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- rights: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- obligations: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- quantities: EV2-b3a60c29562118929789f041f5e12462626459840bbff6476a3c945670b92255 [0,506)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187", "projection_record_sha256": "98b316a020d5b537b7a7c1924729a5b45a25e1e98673ec4d8bff2581b8f3e2ce", "raw_utf8_sha256": "18c77d0cfb9c2b4f00d98d495fcc0f60f401718f4c2fa4634ea02937bcef7563", "source_location": {"line": 398, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_66187b0f6115b470233d0fa1"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-f0a100a028e904c550f1856ae15025d144aea30db110d2414af4ede1e7ffa72c

**Question:** Ở Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Proposed answer:**

```text
Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74.
```

**Type / question scope / answer scope:** CONDITIONS

```json
{
  "question": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74"
    ],
    "evidence_ids": [
      "EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "CONDITIONS",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74"
    ],
    "evidence_ids": [
      "EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động; documents=145/2020/NĐ-CP; articles=[74]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74`; raw UTF8 hash `3d291c6444bc0c9ce349305294834c8f9ac5177b9c5b867bddfa8f40d5fa082f`

```text
Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.
```

**Evidence units / spans:**
- EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c; [0,466); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-e2ea4c31e8e946ce79b8d5d9ae8ac5b1375e8fa152f03109ba7d9a2be6b07533 → EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- actors: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74", "projection_record_sha256": "aa058d6bce9497e27ef7a61226c4227046e5877a826377188e5168c143cd167c", "raw_utf8_sha256": "3d291c6444bc0c9ce349305294834c8f9ac5177b9c5b867bddfa8f40d5fa082f", "source_location": {"line": 1236, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_5e768b85df59df5a5731bd70"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, COMPLEX_SCOPE_OR_CONTEXT

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-f9bba0f04f3b2fdda50965d4806905faa8694a8211a757441aed99fc71b7fe13

**Question:** Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Proposed answer:**

```text
Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76.
```

**Type / question scope / answer scope:** RIGHTS_AND_OBLIGATIONS

```json
{
  "question": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76"
    ],
    "evidence_ids": [
      "EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "RIGHTS_AND_OBLIGATIONS",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76"
    ],
    "evidence_ids": [
      "EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động; documents=145/2020/NĐ-CP; articles=[76]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76`; raw UTF8 hash `f0be3364adc2bafbe63eef8f568ba55d6adaa2ba9a9ba191b40edddcd300b575`

```text
Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.
```

**Evidence units / spans:**
- EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb; [0,354); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-c138915ca5374c1985ac0472b4d2172b8b9860ddf804e79c47f0a08978d04bf8 → EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: [No lexical-role candidate; not proof of absence]
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: [No lexical-role candidate; not proof of absence]
- actors: [No lexical-role candidate; not proof of absence]
- rights: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)
- obligations: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)
- quantities: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)
- logical_relations: EV2-cded23cdd48d3ab04fef327e4f0b2c8dfa63709d4b19d2d4e332650ca60ef0fb [0,354)

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76", "projection_record_sha256": "17e224945f5ba74f08d88d42e6235cd431abc76c152a613453276368f2dbb51b", "raw_utf8_sha256": "f0be3364adc2bafbe63eef8f568ba55d6adaa2ba9a9ba191b40edddcd300b575", "source_location": {"line": 1238, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": [], "validation_sample_ids": ["sft_1fbcc80744a94a4102159653"], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** LOW; BOUNDED_DIRECT_RESTATEMENT_OR_NONLEGAL_CLARIFICATION

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______

## SFTV2-fa5efafc9a962c40c114e4860fd156f8dcda0cbcb77892e332de170d0ffdf5f4

**Question:** Nội dung trọn vẹn được ghi tại Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Proposed answer:**

```text
Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74.
```

**Type / question scope / answer scope:** ARTICLE_FULL

```json
{
  "question": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74"
    ],
    "evidence_ids": [
      "EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  },
  "answer": {
    "kind": "ARTICLE_FULL",
    "source_record_ids": [
      "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74"
    ],
    "evidence_ids": [
      "EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c"
    ],
    "clause_ids": [],
    "point_ids": [],
    "information_gaps": [],
    "required_dependency_source_ids": [],
    "legal_determination": true
  }
}
```

**Official source identity:** Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động; documents=145/2020/NĐ-CP; articles=[74]. Chapter/section is hierarchy, not official title.

**Nguyên văn nguồn cần đối chiếu:** `DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74`; raw UTF8 hash `3d291c6444bc0c9ce349305294834c8f9ac5177b9c5b867bddfa8f40d5fa082f`

```text
Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.
```

**Evidence units / spans:**
- EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c; [0,466); REQUIRED

**Required content facets (PROPOSED, not independent rules/Gold):** FACET-e2ea4c31e8e946ce79b8d5d9ae8ac5b1375e8fa152f03109ba7d9a2be6b07533 → EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c

**Conditions / exceptions / actors / obligations / quantitative and logical proposals:**
- conditions: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- exceptions: [No lexical-role candidate; not proof of absence]
- limitations: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- actors: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- rights: [No lexical-role candidate; not proof of absence]
- obligations: [No lexical-role candidate; not proof of absence]
- quantities: EV2-f7dbfe3322842821cae06167c1c1809eb7e5df0dc4a7a8745868fa9b049bd53c [0,466)
- logical_relations: [No lexical-role candidate; not proof of absence]

Các field trên chỉ gợi ý unit nguyên văn cần đọc ngay phía trên; chưa xác nhận actor/action hoặc condition scope tự động. **Typed parent relations:** []

**Dependencies / lineage:** {"dependency_source_ids": [], "direct": [{"source_record_id": "DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74", "projection_record_sha256": "aa058d6bce9497e27ef7a61226c4227046e5877a826377188e5168c143cd167c", "raw_utf8_sha256": "3d291c6444bc0c9ce349305294834c8f9ac5177b9c5b867bddfa8f40d5fa082f", "source_location": {"line": 1236, "path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"}}], "context": [], "dependency": []}

**Historical exposure:** {"train_sample_ids": ["sft_5e768b85df59df5a5731bd70"], "validation_sample_ids": [], "base_model_pretraining_exposure": "UNKNOWN", "semantic_exposure": "UNKNOWN", "memorization_proven": false}

**Risk:** HIGH; CONDITIONS, NUMERIC, MULTI_CLAUSE_COVERAGE

**Automated screening:**

```json
{
  "structural_validity": "INDEPENDENT_TECHNICAL_PASS",
  "source_identity_correctness": "APPROVED_PROJECTION_BOUND",
  "evidence_relevance": "DECLARED_SCOPE_EXACT_UNITS",
  "local_claim_correctness": "SUPPORTED",
  "parent_contextual_validity": "SOURCE_CONTEXT_RETAINED_REVIEW_REQUIRED",
  "dependency_satisfaction": "NO_EXTERNAL_REQUIRED_FOR_SCOPED_EXTRACTIVE_SOURCE",
  "question_level_completeness": "HUMAN_REVIEW_REQUIRED",
  "contradiction": "NOT_VERIFIED_FREE_TEXT",
  "unsupported_additions": "NO_GENERATED_LEGAL_INFERENCE_EXTRACTIVE_CONTRACT",
  "human_review_status": "PENDING",
  "bounded_assessor_result": {
    "semantic_assessment": "SUPPORTED",
    "assessment_capability": "EXACT_SOURCE_ALIGNMENT",
    "semantic_complete": true,
    "method": "Whole-input normalized equality to entire declared source scope; not substring matching.",
    "limitations": [
      "Snapshot only; arbitrary free text NOT_VERIFIED; human/expert review pending."
    ]
  }
}
```

**Known limitations:** role/relation extraction is lexical proposal; entire quotation preserves wording but legal completeness/relevance require actual review. No current-law certification, unseen pretraining claim or semantic leakage guarantee. Practical application not generated without facts; no general legal paraphrase backend. Pilot must be reviewed100%, no sampling approval.

**Human decision:** ______

**Human correction:** ______

**Reviewer rationale:** ______

**Reviewer identity / time / scope:** ______
