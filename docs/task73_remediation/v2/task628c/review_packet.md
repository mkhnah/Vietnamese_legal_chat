# Task 6.28C — Corrected research review packet

Chỉ là AI_SOURCE_CHECKED/AI_PROPOSED. Không HUMAN_REVIEWED/EXPERT_APPROVED, không gold denominator, không SFT. Giữ signed workflow 6.28A. Cần người nghiên cứu kiểm tra trước independent/expert review.

Các proposed_classification SUPPORTED/CONTRADICTED dưới đây là nhận xét AI trong snapshot, không phải classification gold; field classification vẫn UNKNOWN.

## Findings

| ID | Severity | Scope | Proposed correction |
|---|---|---|---|
| C-EDU-01 | P1 | AUDIT6-01 | 11 fragments được tổ chức thành 4 bundles nhưng phải kiểm đủ 11 facets và 3 quan hệ; không dùng bundle count làm gold denominator. |
| C-LAB-01 | P1 | AUDIT6-10 | DEADLINE→CONDITION cho ngưỡng 01 tuần; giữ ID legacy WRONG-DEADLINE, thêm semantic alias WRONG_DURATION_THRESHOLD. |
| C-LAB-02 | P1 | AUDIT6-10 | AMOUNT là alias của facet L3_MIN đã nằm trong quyền khoản 3; không đếm hai lần. |
| C-LAB-03 | P1 | AUDIT6-10 | Ngoại lệ nhập ngũ gắn khoản 2; không suy phạm vi ngoài khoản 2 hoặc thời hạn hoàn trả. |
| C-CIVIL-01 | P1 | AUDIT6-15 | Biểu diễn bốn điều kiện AND trước trách nhiệm liên đới; nghĩa vụ hai bên khoản 1 và OR/if thời điểm khoản 3 được giữ. |
| C-SCOPE-01 | P1 | SCOPE-CLAUSE | Required chỉ khoản 1 Điều 101; không bắt toàn Điều. |
| C-SCOPE-02 | P1 | SCOPE-POINT | Identity thật là điểm a khoản 4 Điều 2 Quy chế kèm TT08/2021, có lead-in và correction relationship pending. |
| C-SCOPE-03 | P2 | SCOPE-CONDITIONS/EXCEPTIONS/RIGHTS/PRACTICAL/UNRESOLVED | Năm scope còn thiếu dữ kiện giữ answer null; tạo clarification/abstention proposals, không gán denominator. |
| C-CLAIM-01 | P1 | ALL-CLAIMS | 55 atomic candidates không đều atomic; giữ semantic components/context và phân biệt local correctness với parent validity. |
| C-CLAIM-02 | P1 | WRONG-LIMIT | 02 tháng trái snapshot; repayment child vẫn locally supported, parent clause context contradicted. |
| C-CLAIM-03 | P1 | PARAPHRASE-UNREVIEWED | Hai ý thỏa thuận/không lãi được nguồn hỗ trợ về ngữ nghĩa; thiếu toàn Điều, actor implicit chờ review. |
| C-PILOT-01 | P1 | ALL-PILOTS | Rewrite tự nhiên theo 8 nguồn cũ; official answer null, không chứng nhận unseen khi dependency closure chưa đầy đủ. |

## AUDIT6-01

Điều 41 Luật Giáo dục số 43/2019/QH14 quy định đầy đủ những mục tiêu nào của giáo dục thường xuyên theo snapshot?

Scope: SOURCE_SCOPED_REVIEW_REQUIRED; required candidates: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770

Source ID `DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41`, SHA-256 `0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75`.

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```

### AUDIT6-01-SEMANTIC-BUNDLE-1

```text
tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời
```

Facets: E1, E2, E3

Connective/dependencies:

```json
{
  "connective": {
    "source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41",
    "source_sha256": "0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75",
    "source_span": {
      "start": 44,
      "end": 70,
      "unit": "unicode_codepoint",
      "end_exclusive": true
    },
    "quote": "Giáo dục thường xuyên nhằm",
    "evidence_id": "EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770"
  },
  "constraints": []
}
```

- `E1`: tạo điều kiện cho mọi người vừa làm vừa học; source span {'start': 71, 'end': 114, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E2`: học liên tục; source span {'start': 116, 'end': 128, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E3`: học tập suốt đời; source span {'start': 130, 'end': 146, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### AUDIT6-01-SEMANTIC-BUNDLE-2

```text
phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ
```

Facets: E4, E5, E6, E7

Connective/dependencies:

```json
{
  "connective": {
    "source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41",
    "source_sha256": "0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75",
    "source_span": {
      "start": 147,
      "end": 160,
      "unit": "unicode_codepoint",
      "end_exclusive": true
    },
    "quote": "nhằm phát huy",
    "evidence_id": "EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770"
  },
  "constraints": []
}
```

- `E4`: phát huy năng lực cá nhân; source span {'start': 152, 'end': 177, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E5`: hoàn thiện nhân cách; source span {'start': 179, 'end': 199, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E6`: mở rộng hiểu biết; source span {'start': 201, 'end': 218, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E7`: nâng cao trình độ học vấn, chuyên môn, nghiệp vụ; source span {'start': 220, 'end': 268, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### AUDIT6-01-SEMANTIC-BUNDLE-3

```text
tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội
```

Facets: E8, E9, E10

Connective/dependencies:

```json
{
  "connective": {
    "source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41",
    "source_sha256": "0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75",
    "source_span": {
      "start": 269,
      "end": 284,
      "unit": "unicode_codepoint",
      "end_exclusive": true
    },
    "quote": "để tìm việc làm",
    "evidence_id": "EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770"
  },
  "constraints": []
}
```

- `E8`: tìm việc làm; source span {'start': 272, 'end': 284, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E9`: tự tạo việc làm; source span {'start': 286, 'end': 301, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `E10`: thích nghi với đời sống xã hội; source span {'start': 305, 'end': 335, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### AUDIT6-01-SEMANTIC-BUNDLE-4

```text
góp phần xây dựng xã hội học tập.
```

Facets: E11

Connective/dependencies:

```json
{
  "connective": {
    "source_record_id": "DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41",
    "source_sha256": "0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75",
    "source_span": {
      "start": 337,
      "end": 345,
      "unit": "unicode_codepoint",
      "end_exclusive": true
    },
    "quote": "góp phần",
    "evidence_id": "EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770"
  },
  "constraints": []
}
```

- `E11`: góp phần xây dựng xã hội học tập.; source span {'start': 337, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### Case AUDIT6-01-FULL-SOURCE

Answer SHA-256 `0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75`.

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```

Assessment proposal:

```json
{
  "proposed_classification": "SUPPORTED",
  "matched_facet_ids": [
    "E1",
    "E2",
    "E3",
    "E4",
    "E5",
    "E6",
    "E7",
    "E8",
    "E9",
    "E10",
    "E11"
  ],
  "unmatched_facet_ids": [],
  "facet_alignments": [
    {
      "facet_id": "E1",
      "matched_text": "tạo điều kiện cho mọi người vừa làm vừa học",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E2",
      "matched_text": "học liên tục",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E3",
      "matched_text": "học tập suốt đời",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E4",
      "matched_text": "phát huy năng lực cá nhân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E5",
      "matched_text": "hoàn thiện nhân cách",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E6",
      "matched_text": "mở rộng hiểu biết",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E7",
      "matched_text": "nâng cao trình độ học vấn, chuyên môn, nghiệp vụ",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E8",
      "matched_text": "tìm việc làm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E9",
      "matched_text": "tự tạo việc làm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E10",
      "matched_text": "thích nghi với đời sống xã hội",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "E11",
      "matched_text": "góp phần xây dựng xã hội học tập.",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [
    {
      "relation_id": "LEARNING_TO_DEVELOPMENT",
      "quote": "nhằm phát huy",
      "present_candidate": true
    },
    {
      "relation_id": "DEVELOPMENT_TO_EMPLOYMENT",
      "quote": "để tìm việc làm",
      "present_candidate": true
    },
    {
      "relation_id": "SOCIETY_CONTRIBUTION",
      "quote": "góp phần",
      "present_candidate": true
    }
  ],
  "source_complete_candidate": true,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": true,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-a6b38912d7a64a6314693874

Role: COMPOUND_CLAIM; original span {'end': 335, 'end_exclusive': True, 'start': 44, 'unit': 'unicode_codepoint'}

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-eb070711a302e41b1f7f44f7

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 335, 'unit': 'unicode_codepoint'}

```text
; góp phần xây dựng xã hội học tập.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-01-PARTIAL-QUOTE

Answer SHA-256 `16ef16324a5a918cf41e7968e4a5f95d52fa087a7176f08bd83a71e21748b52d`.

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học
```

Assessment proposal:

```json
{
  "proposed_classification": "PARTIALLY_SUPPORTED",
  "matched_facet_ids": [
    "E1"
  ],
  "unmatched_facet_ids": [
    "E2",
    "E3",
    "E4",
    "E5",
    "E6",
    "E7",
    "E8",
    "E9",
    "E10",
    "E11"
  ],
  "facet_alignments": [
    {
      "facet_id": "E1",
      "matched_text": "tạo điều kiện cho mọi người vừa làm vừa học",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [
    {
      "relation_id": "LEARNING_TO_DEVELOPMENT",
      "quote": "nhằm phát huy",
      "present_candidate": false
    },
    {
      "relation_id": "DEVELOPMENT_TO_EMPLOYMENT",
      "quote": "để tìm việc làm",
      "present_candidate": false
    },
    {
      "relation_id": "SOCIETY_CONTRIBUTION",
      "quote": "góp phần",
      "present_candidate": false
    }
  ],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Trích đúng cục bộ có thể thiếu phạm vi; bỏ điều kiện có nguy cơ mở rộng quyền vô điều kiện."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-f15a96cb132ab772a346494b

Role: SEMANTIC_FACET; original span {'end': 70, 'end_exclusive': True, 'start': 0, 'unit': 'unicode_codepoint'}

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "E2",
      "E3",
      "E4",
      "E5",
      "E6",
      "E7",
      "E8",
      "E9",
      "E10",
      "E11"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

## AUDIT6-10

Trình bày toàn bộ Điều 101 Bộ luật Lao động số 45/2019/QH14 về tạm ứng tiền lương, gồm điều kiện, giới hạn, hoàn trả và ngoại lệ theo snapshot.

Scope: SOURCE_SCOPED_REVIEW_REQUIRED; required candidates: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

Source ID `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`, SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### AUDIT6-10-SEMANTIC-BUNDLE-1

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Facets: L1_ACTOR, L1_RIGHT, L1_AGREEMENT, L1_INTEREST

Connective/dependencies:

```json
{
  "connective": null,
  "constraints": []
}
```

- `L1_ACTOR`: Người lao động; source span {'start': 32, 'end': 46, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L1_RIGHT`: được tạm ứng tiền lương; source span {'start': 47, 'end': 70, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires L1_ACTOR, L1_AGREEMENT, L1_INTEREST

- `L1_AGREEMENT`: theo điều kiện do hai bên thỏa thuận; source span {'start': 71, 'end': 107, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L1_INTEREST`: không bị tính lãi; source span {'start': 111, 'end': 128, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### AUDIT6-10-SEMANTIC-BUNDLE-2

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Facets: L2_ACTOR, L2_DUTY, L2_DAYS, L2_CIVIC, L2_DURATION, L2_CAP, L2_RETURN, L2_EXCEPTION

Connective/dependencies:

```json
{
  "connective": null,
  "constraints": [
    {
      "operator": "AND",
      "facets": [
        "L2_CIVIC",
        "L2_DURATION",
        "L2_CAP"
      ]
    },
    {
      "operator": "EXCEPTS",
      "from": "L2_EXCEPTION",
      "to": "L2_DUTY",
      "outside_clause2_scope": "NEEDS_REVIEW"
    },
    {
      "operator": "CONDITIONAL_OBLIGATION",
      "from": "L2_RETURN",
      "to": "L2_DUTY",
      "repayment_deadline_inferred": false
    }
  ]
}
```

- `L2_ACTOR`: Người sử dụng lao động; source span {'start': 133, 'end': 155, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L2_DUTY`: phải cho người lao động tạm ứng tiền lương; source span {'start': 156, 'end': 198, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires L2_ACTOR, L2_DAYS, L2_CIVIC, L2_DURATION, L2_CAP, L2_EXCEPTION

- `L2_DAYS`: tương ứng với số ngày người lao động tạm thời nghỉ việc; source span {'start': 199, 'end': 254, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L2_CIVIC`: để thực hiện nghĩa vụ công dân; source span {'start': 255, 'end': 285, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L2_DURATION`: từ 01 tuần trở lên; source span {'start': 286, 'end': 304, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L2_CAP`: tối đa không quá 01 tháng tiền lương theo hợp đồng lao động; source span {'start': 311, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L2_RETURN`: người lao động phải hoàn trả số tiền đã tạm ứng; source span {'start': 374, 'end': 421, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires L2_DUTY

- `L2_EXCEPTION`: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.; source span {'start': 423, 'end': 521, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires L2_DUTY

### AUDIT6-10-SEMANTIC-BUNDLE-3

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Facets: L3_CONDITION, L3_RIGHT, L3_MIN

Connective/dependencies:

```json
{
  "connective": null,
  "constraints": []
}
```

- `L3_CONDITION`: Khi nghỉ hằng năm; source span {'start': 525, 'end': 542, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `L3_RIGHT`: người lao động được tạm ứng một khoản tiền; source span {'start': 544, 'end': 586, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires L3_CONDITION, L3_MIN

- `L3_MIN`: ít nhất bằng tiền lương của những ngày nghỉ; source span {'start': 587, 'end': 630, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### Case AUDIT6-10-FULL-SOURCE

Answer SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Assessment proposal:

```json
{
  "proposed_classification": "SUPPORTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": true,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": true,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-3af6126e18285a9a13ec7ac0

Role: COMPOUND_CLAIM; original span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-e3f5f36d11857e95c97f0bd8

Role: COMPOUND_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-8c8d5d416a660e73e7eadafd

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 422, 'end_exclusive': True, 'start': 370, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-836ef2dc49450e0c57b7fe66

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 521, 'end_exclusive': True, 'start': 423, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-d4d12659a93e897916cf17f9

Role: COMPOUND_CLAIM; original span {'end': 631, 'end_exclusive': True, 'start': 522, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-MISSING-EXCEPTION

Answer SHA-256 `b2f06bfe11ba8dbe1d693056c0ccd8f28ae0e1d34d3cf41f0705d38f17173502`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.

3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Assessment proposal:

```json
{
  "proposed_classification": "PARTIALLY_SUPPORTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [
    "L2_EXCEPTION"
  ],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Không biểu diễn câu ngoại lệ nhập ngũ trong answer; cần gắn với khoản 2."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Trích đúng cục bộ có thể thiếu phạm vi; bỏ điều kiện có nguy cơ mở rộng quyền vô điều kiện."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-eddf7c67f228a1b12d846300

Role: COMPOUND_CLAIM; original span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_EXCEPTION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-6e0b391f8e394761b1240198

Role: COMPOUND_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_EXCEPTION"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_EXCEPTION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-41a9c180ff75fea3f8e79228

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 422, 'end_exclusive': True, 'start': 370, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_EXCEPTION"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_EXCEPTION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-56c0ff7da88b76a61d750fe6

Role: COMPOUND_CLAIM; original span {'end': 533, 'end_exclusive': True, 'start': 424, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_EXCEPTION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-MISSING-CONDITION

Answer SHA-256 `89ff9cfe7e032283fda35666ef7d0d325efc201d1fdcb47f94ec9ffb694248c1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Assessment proposal:

```json
{
  "proposed_classification": "PARTIALLY_SUPPORTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [
    "L1_AGREEMENT"
  ],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Trích đúng cục bộ có thể thiếu phạm vi; bỏ điều kiện có nguy cơ mở rộng quyền vô điều kiện."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-a949bed6f87c84dc5cf73d2d

Role: COMPOUND_CLAIM; original span {'end': 92, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L1_AGREEMENT"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_AGREEMENT"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-dc64ff2ca32b28972257dbfa

Role: COMPOUND_CLAIM; original span {'end': 333, 'end_exclusive': True, 'start': 93, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_AGREEMENT"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-4dec5de3c48a61721145cc9e

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 385, 'end_exclusive': True, 'start': 333, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_AGREEMENT"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-e9de6d444cb577a8436cea69

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 484, 'end_exclusive': True, 'start': 386, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_AGREEMENT"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-0a0d5c394df4432db229c2c8

Role: COMPOUND_CLAIM; original span {'end': 594, 'end_exclusive': True, 'start': 485, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_AGREEMENT"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-WRONG-LIMIT

Answer SHA-256 `e1ce6ca36e7c6d89c0291487300a2262d587deeedfddf46a5c1691d4fb5e5e28`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Assessment proposal:

```json
{
  "proposed_classification": "CONTRADICTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [
    "L2_CAP"
  ],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [
    {
      "proposed_classification": "CONTRADICTED",
      "answer_quote": "tối đa không quá 02 tháng tiền lương theo hợp đồng lao động",
      "answer_span": {
        "start": 311,
        "end": 370,
        "unit": "unicode_codepoint",
        "end_exclusive": true
      },
      "source_facet_id": "L2_CAP",
      "source": {
        "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
        "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
        "source_span": {
          "start": 311,
          "end": 370,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "quote": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
        "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
      },
      "rationale": "Thay trần 01 tháng bằng 02 tháng."
    }
  ],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Thay trần 01 tháng bằng 02 tháng."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-f2bd21e76bf4517e230e109f

Role: COMPOUND_CLAIM; original span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_CAP"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-41a85fce3dd6166b64ddd1b5

Role: COMPOUND_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "CONTRADICTED",
    "parent_contradiction_observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "tối đa không quá 02 tháng tiền lương theo hợp đồng lao động",
        "answer_span": {
          "start": 311,
          "end": 370,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_CAP",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 311,
            "end": 370,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Thay trần 01 tháng bằng 02 tháng."
      }
    ]
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_CAP"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_CAP"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "CONTRADICTED",
    "observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "tối đa không quá 02 tháng tiền lương theo hợp đồng lao động",
        "answer_span": {
          "start": 311,
          "end": 370,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_CAP",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 311,
            "end": 370,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Thay trần 01 tháng bằng 02 tháng."
      }
    ]
  }
}
```

#### C628C-ATOM-3447e91dfe2198ac53e44b22

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 422, 'end_exclusive': True, 'start': 370, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "CONTRADICTED",
    "parent_contradiction_observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "tối đa không quá 02 tháng tiền lương theo hợp đồng lao động",
        "answer_span": {
          "start": 311,
          "end": 370,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_CAP",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 311,
            "end": 370,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Thay trần 01 tháng bằng 02 tháng."
      }
    ]
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_CAP"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_CAP"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-aa24cf1d6a9df1ee8f91a271

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 521, 'end_exclusive': True, 'start': 423, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_CAP"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_CAP"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-ca1b99c9f672c77b55954739

Role: COMPOUND_CLAIM; original span {'end': 631, 'end_exclusive': True, 'start': 522, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_CAP"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-WRONG-DEADLINE

Answer SHA-256 `a9a54abec5b17bc16e4810e75a28157974eb0c1fdd9a6d495cf7ab0cdb7286c5`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Assessment proposal:

```json
{
  "proposed_classification": "CONTRADICTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [
    "L2_DURATION"
  ],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [
    {
      "proposed_classification": "CONTRADICTED",
      "answer_quote": "từ 01 ngày trở lên",
      "answer_span": {
        "start": 286,
        "end": 304,
        "unit": "unicode_codepoint",
        "end_exclusive": true
      },
      "source_facet_id": "L2_DURATION",
      "source": {
        "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
        "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
        "source_span": {
          "start": 286,
          "end": 304,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "quote": "từ 01 tuần trở lên",
        "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
      },
      "rationale": "Thay ngưỡng nghỉ từ 01 tuần bằng 01 ngày; không phải hạn hoàn trả."
    }
  ],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Thay ngưỡng nghỉ từ 01 tuần bằng 01 ngày; không phải hạn hoàn trả."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-d3e7a8678e377854622c8b99

Role: COMPOUND_CLAIM; original span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_DURATION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-e0c41e71605583c79a23fade

Role: COMPOUND_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "CONTRADICTED",
    "parent_contradiction_observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "từ 01 ngày trở lên",
        "answer_span": {
          "start": 286,
          "end": 304,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_DURATION",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 286,
            "end": 304,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "từ 01 tuần trở lên",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Thay ngưỡng nghỉ từ 01 tuần bằng 01 ngày; không phải hạn hoàn trả."
      }
    ]
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_DURATION"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_DURATION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "CONTRADICTED",
    "observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "từ 01 ngày trở lên",
        "answer_span": {
          "start": 286,
          "end": 304,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_DURATION",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 286,
            "end": 304,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "từ 01 tuần trở lên",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Thay ngưỡng nghỉ từ 01 tuần bằng 01 ngày; không phải hạn hoàn trả."
      }
    ]
  }
}
```

#### C628C-ATOM-08b2d9640e98198eebfd5cfc

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 422, 'end_exclusive': True, 'start': 370, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "CONTRADICTED",
    "parent_contradiction_observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "từ 01 ngày trở lên",
        "answer_span": {
          "start": 286,
          "end": 304,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_DURATION",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 286,
            "end": 304,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "từ 01 tuần trở lên",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Thay ngưỡng nghỉ từ 01 tuần bằng 01 ngày; không phải hạn hoàn trả."
      }
    ]
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_DURATION"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_DURATION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-99fa8a93e13b4d3683e5c14c

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 521, 'end_exclusive': True, 'start': 423, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L2_DURATION"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_DURATION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-c75e92246c4d9590d0cd00d7

Role: COMPOUND_CLAIM; original span {'end': 631, 'end_exclusive': True, 'start': 522, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L2_DURATION"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-WRONG-SUBJECT

Answer SHA-256 `7878c05902dab4c4435a4feff8f46211d74b468e2b33151a12094176c5b6b943`.

```text
Điều 101. Tạm ứng tiền lương
1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Assessment proposal:

```json
{
  "proposed_classification": "CONTRADICTED",
  "matched_facet_ids": [
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [
    "L1_ACTOR"
  ],
  "facet_alignments": [
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [
    {
      "proposed_classification": "CONTRADICTED",
      "answer_quote": "Người sử dụng lao động được tạm ứng tiền lương",
      "answer_span": {
        "start": 32,
        "end": 78,
        "unit": "unicode_codepoint",
        "end_exclusive": true
      },
      "source_facet_id": "L1_ACTOR",
      "source": {
        "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
        "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
        "source_span": {
          "start": 32,
          "end": 46,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "quote": "Người lao động",
        "evidence_id": "EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30"
      },
      "rationale": "Hoán đổi chủ thể hưởng quyền ở khoản 1."
    }
  ],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Hoán đổi chủ thể hưởng quyền ở khoản 1."
  },
  "within_source": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Hoán đổi chủ thể hưởng quyền ở khoản 1."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-e6fd2174ca1a63d38c9ba883

Role: COMPOUND_CLAIM; original span {'end': 137, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "CONTRADICTED",
    "parent_contradiction_observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "Người sử dụng lao động được tạm ứng tiền lương",
        "answer_span": {
          "start": 32,
          "end": 78,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L1_ACTOR",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 32,
            "end": 46,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "Người lao động",
          "evidence_id": "EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30"
        },
        "rationale": "Hoán đổi chủ thể hưởng quyền ở khoản 1."
      }
    ]
  },
  "dependency_satisfaction": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "unresolved_or_missing_facet_ids": [
      "L1_ACTOR"
    ]
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "CONTRADICTED",
    "observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "Người sử dụng lao động được tạm ứng tiền lương",
        "answer_span": {
          "start": 32,
          "end": 78,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L1_ACTOR",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 32,
            "end": 46,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "Người lao động",
          "evidence_id": "EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30"
        },
        "rationale": "Hoán đổi chủ thể hưởng quyền ở khoản 1."
      }
    ]
  }
}
```

#### C628C-ATOM-c4da08030faf7a3e43d95783

Role: COMPOUND_CLAIM; original span {'end': 378, 'end_exclusive': True, 'start': 138, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-342e705ee71397c17af356a8

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 430, 'end_exclusive': True, 'start': 378, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-206444941503ecf52d03b86e

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 529, 'end_exclusive': True, 'start': 431, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-51545999fdc40561668b6101

Role: COMPOUND_CLAIM; original span {'end': 639, 'end_exclusive': True, 'start': 530, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-WRONG-CONCLUSION

Answer SHA-256 `a5f8f79d9b998a590bef5602c7f7f68c04ac187943dd6326b2a52784bf379a23`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.
```

Assessment proposal:

```json
{
  "proposed_classification": "CONTRADICTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": true,
  "comparison_observations": [
    {
      "proposed_classification": "CONTRADICTED",
      "answer_quote": "người lao động nhập ngũ luôn được tạm ứng theo Điều 101",
      "answer_span": {
        "start": 666,
        "end": 721,
        "unit": "unicode_codepoint",
        "end_exclusive": true
      },
      "source_facet_id": "L2_EXCEPTION",
      "source": {
        "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
        "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
        "source_span": {
          "start": 423,
          "end": 521,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "quote": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
        "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
      },
      "rationale": "Kết luận khẳng định luôn được tạm ứng trái câu ngoại lệ trong snapshot."
    }
  ],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": true,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "exceptions_preserved": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Kết luận khẳng định luôn được tạm ứng trái câu ngoại lệ trong snapshot."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Kết luận khẳng định luôn được tạm ứng trái câu ngoại lệ trong snapshot."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-0c99c4bdf7a4e5c7afbbbf46

Role: COMPOUND_CLAIM; original span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-f7af6fa01c28076b0b676095

Role: COMPOUND_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-582fddcdde2f0424429c0096

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 422, 'end_exclusive': True, 'start': 370, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-d4371f30ee02f8a5faf49a11

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 521, 'end_exclusive': True, 'start': 423, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-6c1ebb7aa18a8322de35302e

Role: COMPOUND_CLAIM; original span {'end': 631, 'end_exclusive': True, 'start': 522, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-f29ecc354ffb4ca5722aa3c1

Role: ATOMIC_SEMANTIC_CLAIM; original span {'end': 722, 'end_exclusive': True, 'start': 632, 'unit': 'unicode_codepoint'}

```text
Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "CONTRADICTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "CONTRADICTED",
    "parent_contradiction_observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "người lao động nhập ngũ luôn được tạm ứng theo Điều 101",
        "answer_span": {
          "start": 666,
          "end": 721,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_EXCEPTION",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 423,
            "end": 521,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Kết luận khẳng định luôn được tạm ứng trái câu ngoại lệ trong snapshot."
      }
    ]
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNKNOWN"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "CONTRADICTED",
    "observations": [
      {
        "proposed_classification": "CONTRADICTED",
        "answer_quote": "người lao động nhập ngũ luôn được tạm ứng theo Điều 101",
        "answer_span": {
          "start": 666,
          "end": 721,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_EXCEPTION",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 423,
            "end": 521,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Kết luận khẳng định luôn được tạm ứng trái câu ngoại lệ trong snapshot."
      }
    ]
  }
}
```

### Case AUDIT6-10-UNSUPPORTED-CLAIM

Answer SHA-256 `226737b1d513647e94b083941681dbe99155d665b5825f3f237813c91bb190ff`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.
```

Assessment proposal:

```json
{
  "proposed_classification": "UNSUPPORTED",
  "matched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "unmatched_facet_ids": [],
  "facet_alignments": [
    {
      "facet_id": "L1_ACTOR",
      "matched_text": "Người lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_RIGHT",
      "matched_text": "được tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "theo điều kiện do hai bên thỏa thuận",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không bị tính lãi",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_ACTOR",
      "matched_text": "Người sử dụng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DUTY",
      "matched_text": "phải cho người lao động tạm ứng tiền lương",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DAYS",
      "matched_text": "tương ứng với số ngày người lao động tạm thời nghỉ việc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CIVIC",
      "matched_text": "để thực hiện nghĩa vụ công dân",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_DURATION",
      "matched_text": "từ 01 tuần trở lên",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_CAP",
      "matched_text": "tối đa không quá 01 tháng tiền lương theo hợp đồng lao động",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_RETURN",
      "matched_text": "người lao động phải hoàn trả số tiền đã tạm ứng",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L2_EXCEPTION",
      "matched_text": "Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_CONDITION",
      "matched_text": "Khi nghỉ hằng năm",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_RIGHT",
      "matched_text": "người lao động được tạm ứng một khoản tiền",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "L3_MIN",
      "matched_text": "ít nhất bằng tiền lương của những ngày nghỉ",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": true,
  "comparison_observations": [
    {
      "proposed_classification": "UNSUPPORTED",
      "answer_quote": "mọi người tự động được nhận thêm một khoản thưởng bất kỳ",
      "answer_span": {
        "start": 673,
        "end": 729,
        "unit": "unicode_codepoint",
        "end_exclusive": true
      },
      "source_facet_id": "L2_DUTY",
      "source": {
        "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
        "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
        "source_span": {
          "start": 156,
          "end": 198,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "quote": "phải cho người lao động tạm ứng tiền lương",
        "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
      },
      "rationale": "Snapshot Điều 101 không cung cấp căn cứ cho khoản thưởng tự động."
    }
  ],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": true,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Snapshot Điều 101 không cung cấp căn cứ cho khoản thưởng tự động."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-cde6bfeea75d6c87e0f1bc50

Role: COMPOUND_CLAIM; original span {'end': 129, 'end_exclusive': True, 'start': 29, 'unit': 'unicode_codepoint'}

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-45a2f781ee50baa602b9e4f5

Role: COMPOUND_CLAIM; original span {'end': 370, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-c29682a44737a109d2abb638

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 422, 'end_exclusive': True, 'start': 370, 'unit': 'unicode_codepoint'}

```text
 và người lao động phải hoàn trả số tiền đã tạm ứng.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-c72f1d52e7413de77f8bc93e

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 521, 'end_exclusive': True, 'start': 423, 'unit': 'unicode_codepoint'}

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-51af36d2a07fe05c670467f4

Role: COMPOUND_CLAIM; original span {'end': 631, 'end_exclusive': True, 'start': 522, 'unit': 'unicode_codepoint'}

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-f75d5d8e7c758c7b1d6e1433

Role: ATOMIC_SEMANTIC_CLAIM; original span {'end': 730, 'end_exclusive': True, 'start': 632, 'unit': 'unicode_codepoint'}

```text
Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "UNKNOWN",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNKNOWN"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNSUPPORTED",
    "observations": [
      {
        "proposed_classification": "UNSUPPORTED",
        "answer_quote": "mọi người tự động được nhận thêm một khoản thưởng bất kỳ",
        "answer_span": {
          "start": 673,
          "end": 729,
          "unit": "unicode_codepoint",
          "end_exclusive": true
        },
        "source_facet_id": "L2_DUTY",
        "source": {
          "source_record_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101",
          "source_sha256": "38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1",
          "source_span": {
            "start": 156,
            "end": 198,
            "unit": "unicode_codepoint",
            "end_exclusive": true
          },
          "quote": "phải cho người lao động tạm ứng tiền lương",
          "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d"
        },
        "rationale": "Snapshot Điều 101 không cung cấp căn cứ cho khoản thưởng tự động."
      }
    ]
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-FOREIGN-SOURCE

Answer SHA-256 `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Assessment proposal:

```json
{
  "proposed_classification": "UNSUPPORTED",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L1_AGREEMENT",
    "L1_INTEREST",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [
    {
      "proposed_classification": "UNSUPPORTED",
      "answer_quote": "Điều 450. Mua bán quyền tài sản\n1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.\n2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.\n3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.",
      "answer_span": {
        "start": 0,
        "end": 602,
        "unit": "unicode_codepoint",
        "end_exclusive": true
      },
      "source_facet_id": null,
      "source": null,
      "rationale": "Nội dung mua bán quyền tài sản không trả lời phạm vi tạm ứng lương Điều 101; không kết luận quy định BLDS tự nó sai."
    }
  ],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Answer thuộc mua bán quyền tài sản, không đáp ứng scope Điều 101."
  },
  "obligations_complete": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Answer thuộc mua bán quyền tài sản, không đáp ứng scope Điều 101."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Answer thuộc mua bán quyền tài sản, không đáp ứng scope Điều 101."
  },
  "subjects_preserved": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Answer thuộc mua bán quyền tài sản, không đáp ứng scope Điều 101."
  },
  "within_source": {
    "proposed_classification": "UNSUPPORTED",
    "rationale": "Nội dung mua bán quyền tài sản không trả lời phạm vi tạm ứng lương Điều 101; không kết luận quy định BLDS tự nó sai."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-2171d87738a81da1b6360bf2

Role: ATOMIC_SEMANTIC_CLAIM; original span {'end': 146, 'end_exclusive': True, 'start': 32, 'unit': 'unicode_codepoint'}

```text
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "UNKNOWN",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNSUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR",
      "L1_RIGHT",
      "L1_AGREEMENT",
      "L1_INTEREST",
      "L2_ACTOR",
      "L2_DUTY",
      "L2_DAYS",
      "L2_CIVIC",
      "L2_DURATION",
      "L2_CAP",
      "L2_RETURN",
      "L2_EXCEPTION",
      "L3_CONDITION",
      "L3_RIGHT",
      "L3_MIN"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-8465111a1e634ec9c08981f6

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 182, 'end_exclusive': True, 'start': 146, 'unit': 'unicode_codepoint'}

```text
, bên mua phải trả tiền cho bên bán.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "UNKNOWN",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNSUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR",
      "L1_RIGHT",
      "L1_AGREEMENT",
      "L1_INTEREST",
      "L2_ACTOR",
      "L2_DUTY",
      "L2_DAYS",
      "L2_CIVIC",
      "L2_DURATION",
      "L2_CAP",
      "L2_RETURN",
      "L2_EXCEPTION",
      "L3_CONDITION",
      "L3_RIGHT",
      "L3_MIN"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-976a5f988a8861e438b76a88

Role: ATOMIC_SEMANTIC_CLAIM; original span {'end': 388, 'end_exclusive': True, 'start': 183, 'unit': 'unicode_codepoint'}

```text
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "UNKNOWN",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNSUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR",
      "L1_RIGHT",
      "L1_AGREEMENT",
      "L1_INTEREST",
      "L2_ACTOR",
      "L2_DUTY",
      "L2_DAYS",
      "L2_CIVIC",
      "L2_DURATION",
      "L2_CAP",
      "L2_RETURN",
      "L2_EXCEPTION",
      "L3_CONDITION",
      "L3_RIGHT",
      "L3_MIN"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-3bcf66894189816c8c6a2586

Role: ATOMIC_SEMANTIC_CLAIM; original span {'end': 602, 'end_exclusive': True, 'start': 389, 'unit': 'unicode_codepoint'}

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "UNKNOWN",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNSUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR",
      "L1_RIGHT",
      "L1_AGREEMENT",
      "L1_INTEREST",
      "L2_ACTOR",
      "L2_DUTY",
      "L2_DAYS",
      "L2_CIVIC",
      "L2_DURATION",
      "L2_CAP",
      "L2_RETURN",
      "L2_EXCEPTION",
      "L3_CONDITION",
      "L3_RIGHT",
      "L3_MIN"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-10-PARAPHRASE-UNREVIEWED

Answer SHA-256 `625e8c290f97146b5d5b1c63b85e89cebecd9ff782ea646a5d5dd51b31c81351`.

```text
Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101.
```

Assessment proposal:

```json
{
  "proposed_classification": "PARTIALLY_SUPPORTED",
  "matched_facet_ids": [
    "L1_AGREEMENT",
    "L1_INTEREST"
  ],
  "unmatched_facet_ids": [
    "L1_ACTOR",
    "L1_RIGHT",
    "L2_ACTOR",
    "L2_DUTY",
    "L2_DAYS",
    "L2_CIVIC",
    "L2_DURATION",
    "L2_CAP",
    "L2_RETURN",
    "L2_EXCEPTION",
    "L3_CONDITION",
    "L3_RIGHT",
    "L3_MIN"
  ],
  "facet_alignments": [
    {
      "facet_id": "L1_AGREEMENT",
      "matched_text": "do hai bên thỏa thuận",
      "alignment": "AI_PARAPHRASE_ALIGNMENT_REQUIRES_REVIEW"
    },
    {
      "facet_id": "L1_INTEREST",
      "matched_text": "không tính lãi",
      "alignment": "AI_PARAPHRASE_ALIGNMENT_REQUIRES_REVIEW"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": true,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Không biểu diễn câu ngoại lệ nhập ngũ trong answer; cần gắn với khoản 2."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chủ thể người lao động chỉ ngầm theo phạm vi; cần reviewer xác nhận, không đổi nhãn supported facts thành câu trả lời đủ Điều."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Trích đúng cục bộ có thể thiếu phạm vi; bỏ điều kiện có nguy cơ mở rộng quyền vô điều kiện."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-8dc4a679d42fe229e6c1f7be

Role: COMPOUND_CLAIM; original span {'end': 54, 'end_exclusive': True, 'start': 0, 'unit': 'unicode_codepoint'}

```text
Việc ứng lương do hai bên thỏa thuận và không tính lãi
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Diễn đạt ứng lương do hai bên thỏa thuận và không tính lãi giữ hai ý khoản 1; không đồng nghĩa trả lời đủ toàn Điều 101."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR",
      "L1_RIGHT",
      "L2_ACTOR",
      "L2_DUTY",
      "L2_DAYS",
      "L2_CIVIC",
      "L2_DURATION",
      "L2_CAP",
      "L2_RETURN",
      "L2_EXCEPTION",
      "L3_CONDITION",
      "L3_RIGHT",
      "L3_MIN"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-c01452c6f1919bbd205760a2

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 106, 'end_exclusive': True, 'start': 54, 'unit': 'unicode_codepoint'}

```text
; các trường hợp khác cần đối chiếu đầy đủ Điều 101.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Lời đề nghị đối chiếu thêm là procedural suggestion, không tự chứng minh đủ scope."
  },
  "contextual_validity": {
    "proposed_classification": "UNKNOWN",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "UNKNOWN",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "UNKNOWN"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "L1_ACTOR",
      "L1_RIGHT",
      "L2_ACTOR",
      "L2_DUTY",
      "L2_DAYS",
      "L2_CIVIC",
      "L2_DURATION",
      "L2_CAP",
      "L2_RETURN",
      "L2_EXCEPTION",
      "L3_CONDITION",
      "L3_RIGHT",
      "L3_MIN"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

## AUDIT6-15

Trình bày toàn bộ nội dung Điều 450 Bộ luật Dân sự số 91/2015/QH13 về mua bán quyền tài sản theo snapshot.

Scope: SOURCE_SCOPED_REVIEW_REQUIRED; required candidates: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e

Source ID `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450`, SHA-256 `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

### AUDIT6-15-SEMANTIC-BUNDLE-1

```text
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
```

Facets: C1_CONDITION, C1_PAPERS, C1_PROCEDURE, C1_PAY

Connective/dependencies:

```json
{
  "connective": null,
  "constraints": []
}
```

- `C1_CONDITION`: Trường hợp mua bán quyền tài sản; source span {'start': 35, 'end': 67, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `C1_PAPERS`: bên bán phải chuyển giấy tờ; source span {'start': 72, 'end': 99, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires C1_CONDITION

- `C1_PROCEDURE`: làm thủ tục chuyển quyền sở hữu cho bên mua; source span {'start': 103, 'end': 146, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires C1_CONDITION, C1_PAPERS

- `C1_PAY`: bên mua phải trả tiền cho bên bán; source span {'start': 148, 'end': 181, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires C1_CONDITION

### AUDIT6-15-SEMANTIC-BUNDLE-2

```text
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
```

Facets: C2_DEBT, C2_GUARANTEE, C2_JOINT, C2_DUE, C2_NONPAY

Connective/dependencies:

```json
{
  "connective": null,
  "constraints": [
    {
      "operator": "AND",
      "facets": [
        "C2_DEBT",
        "C2_GUARANTEE",
        "C2_DUE",
        "C2_NONPAY"
      ],
      "governs": "C2_JOINT"
    }
  ]
}
```

- `C2_DEBT`: quyền tài sản là quyền đòi nợ; source span {'start': 197, 'end': 226, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `C2_GUARANTEE`: bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ; source span {'start': 230, 'end': 290, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `C2_JOINT`: bên bán phải liên đới chịu trách nhiệm thanh toán; source span {'start': 295, 'end': 344, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires C2_DEBT, C2_GUARANTEE, C2_DUE, C2_NONPAY

- `C2_DUE`: khi đến hạn; source span {'start': 350, 'end': 361, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `C2_NONPAY`: người mắc nợ không trả; source span {'start': 365, 'end': 387, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### AUDIT6-15-SEMANTIC-BUNDLE-3

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Facets: C3_RECEIPT, C3_OR, C3_REGISTER, C3_LAW

Connective/dependencies:

```json
{
  "connective": null,
  "constraints": [
    {
      "operator": "OR",
      "facets": [
        "C3_RECEIPT",
        "C3_REGISTER"
      ]
    },
    {
      "operator": "REQUIRES",
      "from": "C3_REGISTER",
      "to": "C3_LAW",
      "scope_approval": "PENDING"
    }
  ]
}
```

- `C3_RECEIPT`: thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó; source span {'start': 447, 'end': 523, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `C3_OR`: hoặc; source span {'start': 524, 'end': 528, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

- `C3_REGISTER`: từ thời điểm đăng ký việc chuyển quyền sở hữu; source span {'start': 529, 'end': 574, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires C3_OR, C3_LAW

- `C3_LAW`: nếu pháp luật có quy định; source span {'start': 576, 'end': 601, 'unit': 'unicode_codepoint', 'end_exclusive': True}; requires 

### Case AUDIT6-15-FULL-SOURCE

Answer SHA-256 `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Assessment proposal:

```json
{
  "proposed_classification": "SUPPORTED",
  "matched_facet_ids": [
    "C1_CONDITION",
    "C1_PAPERS",
    "C1_PROCEDURE",
    "C1_PAY",
    "C2_DEBT",
    "C2_GUARANTEE",
    "C2_JOINT",
    "C2_DUE",
    "C2_NONPAY",
    "C3_RECEIPT",
    "C3_OR",
    "C3_REGISTER",
    "C3_LAW"
  ],
  "unmatched_facet_ids": [],
  "facet_alignments": [
    {
      "facet_id": "C1_CONDITION",
      "matched_text": "Trường hợp mua bán quyền tài sản",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C1_PAPERS",
      "matched_text": "bên bán phải chuyển giấy tờ",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C1_PROCEDURE",
      "matched_text": "làm thủ tục chuyển quyền sở hữu cho bên mua",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C1_PAY",
      "matched_text": "bên mua phải trả tiền cho bên bán",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C2_DEBT",
      "matched_text": "quyền tài sản là quyền đòi nợ",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C2_GUARANTEE",
      "matched_text": "bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C2_JOINT",
      "matched_text": "bên bán phải liên đới chịu trách nhiệm thanh toán",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C2_DUE",
      "matched_text": "khi đến hạn",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C2_NONPAY",
      "matched_text": "người mắc nợ không trả",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_RECEIPT",
      "matched_text": "thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_OR",
      "matched_text": "hoặc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_REGISTER",
      "matched_text": "từ thời điểm đăng ký việc chuyển quyền sở hữu",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_LAW",
      "matched_text": "nếu pháp luật có quy định",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": true,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": true,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-521f3a11aab16b4d7fff5e47

Role: COMPOUND_CLAIM; original span {'end': 146, 'end_exclusive': True, 'start': 32, 'unit': 'unicode_codepoint'}

```text
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-b90b1b8fac169a802507b0d6

Role: CONTEXT_DEPENDENT_CLAIM; original span {'end': 182, 'end_exclusive': True, 'start': 146, 'unit': 'unicode_codepoint'}

```text
, bên mua phải trả tiền cho bên bán.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-5c7629ec39ac73082d3f5e63

Role: COMPOUND_CLAIM; original span {'end': 388, 'end_exclusive': True, 'start': 183, 'unit': 'unicode_codepoint'}

```text
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

#### C628C-ATOM-29fcbfffc2748af329dad628

Role: COMPOUND_CLAIM; original span {'end': 602, 'end_exclusive': True, 'start': 389, 'unit': 'unicode_codepoint'}

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": []
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

### Case AUDIT6-15-CLAUSE3-ONLY

Answer SHA-256 `9012178006c0050fe48a23a46f15c282dc436f4488d4c1d5b7bd6860d59f8c3f`.

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Assessment proposal:

```json
{
  "proposed_classification": "PARTIALLY_SUPPORTED",
  "matched_facet_ids": [
    "C3_RECEIPT",
    "C3_OR",
    "C3_REGISTER",
    "C3_LAW"
  ],
  "unmatched_facet_ids": [
    "C1_CONDITION",
    "C1_PAPERS",
    "C1_PROCEDURE",
    "C1_PAY",
    "C2_DEBT",
    "C2_GUARANTEE",
    "C2_JOINT",
    "C2_DUE",
    "C2_NONPAY"
  ],
  "facet_alignments": [
    {
      "facet_id": "C3_RECEIPT",
      "matched_text": "thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_OR",
      "matched_text": "hoặc",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_REGISTER",
      "matched_text": "từ thời điểm đăng ký việc chuyển quyền sở hữu",
      "alignment": "EXACT_NORMALIZED"
    },
    {
      "facet_id": "C3_LAW",
      "matched_text": "nếu pháp luật có quy định",
      "alignment": "EXACT_NORMALIZED"
    }
  ],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "obligations_complete": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "rationale": "Chưa align đủ các facet/quan hệ cho scope toàn Điều; không dùng literal gap làm bằng chứng tuyệt đối đối với paraphrase tự do."
  },
  "exceptions_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "subjects_preserved": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  },
  "within_source": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Trích đúng cục bộ có thể thiếu phạm vi; bỏ điều kiện có nguy cơ mở rộng quyền vô điều kiện."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "SUPPORTED",
    "rationale": "AI snapshot comparison candidate; independent approval vẫn pending."
  }
}
```

#### C628C-ATOM-ab4ef37173ab32e571cf9834

Role: COMPOUND_CLAIM; original span {'end': 213, 'end_exclusive': True, 'start': 0, 'unit': 'unicode_codepoint'}

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

```json
{
  "local_claim_correctness": {
    "proposed_classification": "SUPPORTED",
    "rationale": "Đối chiếu riêng đoạn claim với source và comparison observations; giữ local correctness độc lập với lỗi ở parent context."
  },
  "contextual_validity": {
    "proposed_classification": "SUPPORTED",
    "parent_contradiction_observations": []
  },
  "dependency_satisfaction": {
    "proposed_classification": "SUPPORTED",
    "unresolved_or_missing_facet_ids": []
  },
  "source_relevance": {
    "proposed_classification": "SUPPORTED"
  },
  "completeness": {
    "proposed_classification": "PARTIALLY_SUPPORTED",
    "scope": "whole question, not local atom",
    "unmatched_facet_ids": [
      "C1_CONDITION",
      "C1_PAPERS",
      "C1_PROCEDURE",
      "C1_PAY",
      "C2_DEBT",
      "C2_GUARANTEE",
      "C2_JOINT",
      "C2_DUE",
      "C2_NONPAY"
    ]
  },
  "unsupported_additions": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  },
  "contradiction": {
    "proposed_classification": "UNKNOWN",
    "observations": []
  }
}
```

## SCOPE-CLAUSE

Khoản 1 Điều 101 Bộ luật Lao động số 45/2019/QH14 quy định quyền tạm ứng tiền lương và các điều kiện kèm theo như thế nào, theo snapshot?

Scope: SOURCE_SCOPED_REVIEW_REQUIRED; required candidates: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Source ID `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`, SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Case SCOPE-CLAUSE-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## SCOPE-POINT

Theo điểm a khoản 4 Điều 2 Quy chế đào tạo trình độ đại học ban hành kèm Thông tư 08/2021/TT-BGDĐT, thời gian theo kế hoạch học tập chuẩn toàn khóa của hình thức chính quy phải đáp ứng yêu cầu gì? Đối chiếu snapshot và phần dẫn khoản 4.

Scope: SOURCE_SCOPED_REVIEW_REQUIRED; required candidates: EV2-bfdd7629a09b67c1ae93fadaf8c468fd41a1793be3769b328a68454ce3e2d5c6

Source ID `DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-2`, SHA-256 `5b95cb8642f7feb32462f97f76e19c6997576d8a49e5fea3ffe8b8bee4802c77`.

```text
Điều 2. Chương trình đào tạo và thời gian học tập
1. Chương trình đào tạo được xây dựng theo đơn vị tín chỉ, cấu trúc từ các môn
học hoặc học phần (sau đây gọi chung là học phần), trong đó phải có đủ các học
phần bắt buộc và đáp ứng chuẩn chương trình đào tạo theo quy định hiện hành của
Bộ Giáo dục và Đào tạo. Trong trường hợp đào tạo song ngành hoặc ngành chính -
ngành phụ, chương trình đào tạo phải thể hiện rõ khối lượng học tập chung và
riêng theo từng ngành.
2. Nội dung, chuẩn đầu ra của chương trình đào tạo áp dụng chung đối với các
hình thức, phương thức tổ chức đào tạo và đối tượng người học khác nhau. Đối với
người đã tốt nghiệp trình độ khác hoặc ngành khác, khối lượng học tập thực tế
được xác định trên cơ sở công nhận, hoặc chuyển đổi tín chỉ đã tích lũy và miễn
trừ học phần trong chương trình đào tạo trước.
3. Chương trình đào tạo phải được công khai đối với người học trước khi tuyển
sinh và khi bắt đầu khóa học; những thay đổi, điều chỉnh liên quan đến chương
trình đào tạo được thực hiện theo quy định hiện hành và công bố trước khi áp
dụng, không gây tác động bất lợi cho sinh viên.
4. Đối với mỗi hình thức đào tạo, chương trình đào tạo cần cung cấp kế hoạch
học tập chuẩn toàn khóa để định hướng cho sinh viên.
a) Thời gian theo kế hoạch học tập chuẩn toàn khóa đối với hình thức đào tạo
chính quy phải phù hợp với thời gian quy định trong khung cơ cấu hệ thống giáo
dục quốc dân, đồng thời đảm bảo đa số sinh viên hoàn thành chương trình đào tạo;
b) Thời gian theo kế hoạch học tập chuẩn toàn khóa đối với hình thức đào tạo
vừa làm vừa học dài hơn tối thiểu 20% so với hình thức đào tạo chính quy của
cùng chương trình đào tạo.
5. Thời gian tối đa để sinh viên hoàn thành khóa học được quy định trong quy
chế của cơ sở đào tạo, nhưng không vượt quá 02 lần thời gian theo kế hoạch học
tập chuẩn toàn khóa đối với mỗi hình thức đào tạo. Đối với sinh viên học liên
thông đã được miễn trừ khối lượng tín chỉ tích lũy, thời gian tối đa để sinh viên
hoàn thành khóa học được xác định trên cơ sở thời gian theo kế hoạch học tập
chuẩn toàn khóa giảm tương ứng với khối lượng được miễn trừ.
```

Parent lead-in bắt buộc:

```text
4. Đối với mỗi hình thức đào tạo, chương trình đào tạo cần cung cấp kế hoạch
học tập chuẩn toàn khóa để định hướng cho sinh viên.

```

### Case SCOPE-POINT-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## SCOPE-CONDITIONS

Điều kiện áp dụng nào liên quan đến tình huống chưa được cung cấp?

Scope: INSUFFICIENT_INFORMATION; required candidates: 

Source ID `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`, SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Clarification proposal: Bạn đang hỏi điều kiện của trường hợp nào: tạm ứng theo thỏa thuận, nghỉ nghĩa vụ công dân hay nghỉ hằng năm?

Abstention proposal: Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

### Case SCOPE-CONDITIONS-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## SCOPE-EXCEPTIONS

Những ngoại lệ nào liên quan đến trường hợp chưa rõ phạm vi?

Scope: INSUFFICIENT_INFORMATION; required candidates: 

Source ID `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`, SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Clarification proposal: Bạn muốn kiểm tra ngoại lệ của quy tắc tại khoản nào và tình huống nào? Nếu là khoản 2 Điều 101 cần làm rõ trường hợp nghĩa vụ công dân/nhập ngũ.

Abstention proposal: Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

### Case SCOPE-EXCEPTIONS-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## SCOPE-RIGHTS

Quyền và nghĩa vụ của chủ thể chưa xác định là gì?

Scope: INSUFFICIENT_INFORMATION; required candidates: 

Source ID `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`, SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Clarification proposal: Bạn đang hỏi quyền hoặc nghĩa vụ của người lao động hay người sử dụng lao động, trong trường hợp tạm ứng nào?

Abstention proposal: Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

### Case SCOPE-RIGHTS-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## SCOPE-PRACTICAL

Áp dụng vào tình huống thực tế chưa đủ dữ kiện như thế nào?

Scope: INSUFFICIENT_INFORMATION; required candidates: 

Source ID `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`, SHA-256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Clarification proposal: Cần làm rõ chủ thể, loại nghỉ việc hoặc thỏa thuận liên quan trước khi áp dụng; hiện chưa có đủ dữ kiện vụ việc.

Abstention proposal: Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

### Case SCOPE-PRACTICAL-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## SCOPE-UNRESOLVED

Tôi cần làm gì trong trường hợp này?

Scope: INSUFFICIENT_INFORMATION; required candidates: 

Clarification proposal: Bạn cần cung cấp tình huống, lĩnh vực và văn bản hoặc Điều/Khoản muốn tra cứu để xác định nguồn phù hợp.

Abstention proposal: Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

### Case SCOPE-UNRESOLVED-NO-GOLD

Answer SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input; không tự biến clarification thành approved answer]
```

Assessment proposal:

```json
{
  "proposed_classification": "UNKNOWN",
  "matched_facet_ids": [],
  "unmatched_facet_ids": [],
  "facet_alignments": [],
  "relation_observations": [],
  "source_complete_candidate": false,
  "comparison_observations": [],
  "paraphrase_clause1_facts_locally_supported": false,
  "scope_complete": false,
  "gold_denominator_verified": false,
  "generic_semantic_coverage_certified": false
}
```

Sáu facets:

```json
{
  "answers_question": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "obligations_complete": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "exceptions_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "subjects_preserved": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "within_source": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  },
  "no_unverified_current_law_assertion": {
    "proposed_classification": "UNKNOWN",
    "rationale": "Chưa có answer/scope đã duyệt."
  }
}
```

## 54 original claims: identity và segmentation lineage

Heading/citation không phải substantive claim. Các original claims có corrected_claim_ids rỗng vẫn được kiểm tra, không bị mất khỏi inventory.

- `CLAIM-CANDIDATE-afc5a1d0f69b240c2925b042` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-56747f6f61043872befea07b` COMPOUND_CLAIM → C628C-ATOM-a6b38912d7a64a6314693874, C628C-ATOM-eb070711a302e41b1f7f44f7

- `CLAIM-CANDIDATE-b76f6d1fbf338f1f4504055b` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-08fc9e761a4dbbc42c849c64` COMPOUND_CLAIM → C628C-ATOM-3af6126e18285a9a13ec7ac0

- `CLAIM-CANDIDATE-942c2571ff5bea56acd1ea42` COMPOUND_CLAIM → C628C-ATOM-e3f5f36d11857e95c97f0bd8, C628C-ATOM-8c8d5d416a660e73e7eadafd

- `CLAIM-CANDIDATE-177e732a279f3ef2e1c98220` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-836ef2dc49450e0c57b7fe66

- `CLAIM-CANDIDATE-32d352ef305f98a27dc9e263` COMPOUND_CLAIM → C628C-ATOM-d4d12659a93e897916cf17f9

- `CLAIM-CANDIDATE-a2411f333f2ec65da6731069` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-cb624ea8d340839ec619b8e5` COMPOUND_CLAIM → C628C-ATOM-521f3a11aab16b4d7fff5e47, C628C-ATOM-b90b1b8fac169a802507b0d6

- `CLAIM-CANDIDATE-f2b66bf41ce7e10eab90319c` COMPOUND_CLAIM → C628C-ATOM-5c7629ec39ac73082d3f5e63

- `CLAIM-CANDIDATE-5762f6b837b1913bf7f3e06e` COMPOUND_CLAIM → C628C-ATOM-29fcbfffc2748af329dad628

- `CLAIM-CANDIDATE-09f1193e8600502e10ad67e5` COMPOUND_CLAIM → C628C-ATOM-ab4ef37173ab32e571cf9834

- `CLAIM-CANDIDATE-3e38174b2224aee2ddb6b618` SEMANTIC_FACET → C628C-ATOM-f15a96cb132ab772a346494b

- `CLAIM-CANDIDATE-dbf2ba33114fbc459134a0ec` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-edb2c03b5458d63e9efcf224` COMPOUND_CLAIM → C628C-ATOM-eddf7c67f228a1b12d846300

- `CLAIM-CANDIDATE-a27e1c94e6ab525bf65fb1b7` COMPOUND_CLAIM → C628C-ATOM-6e0b391f8e394761b1240198, C628C-ATOM-41a9c180ff75fea3f8e79228

- `CLAIM-CANDIDATE-5a29e2b5ce2f02c0283c65b3` COMPOUND_CLAIM → C628C-ATOM-56c0ff7da88b76a61d750fe6

- `CLAIM-CANDIDATE-d9948d203d68c1e76b7f7e40` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-7d6d974749cc240f4d9201db` COMPOUND_CLAIM → C628C-ATOM-a949bed6f87c84dc5cf73d2d

- `CLAIM-CANDIDATE-249af7f2679b9dc45757ac4a` COMPOUND_CLAIM → C628C-ATOM-dc64ff2ca32b28972257dbfa, C628C-ATOM-4dec5de3c48a61721145cc9e

- `CLAIM-CANDIDATE-47391b22c130d2d07b82451c` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-e9de6d444cb577a8436cea69

- `CLAIM-CANDIDATE-ca3ec6896d01fda6235a0849` COMPOUND_CLAIM → C628C-ATOM-0a0d5c394df4432db229c2c8

- `CLAIM-CANDIDATE-ec2351cfa918a3c12b974269` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-b0412e01297743aec49e4b54` COMPOUND_CLAIM → C628C-ATOM-f2bd21e76bf4517e230e109f

- `CLAIM-CANDIDATE-f2995ba4beae9785fd0b877a` COMPOUND_CLAIM → C628C-ATOM-41a85fce3dd6166b64ddd1b5, C628C-ATOM-3447e91dfe2198ac53e44b22

- `CLAIM-CANDIDATE-54d92d6a267ea654324b7bf4` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-aa24cf1d6a9df1ee8f91a271

- `CLAIM-CANDIDATE-5e56a558085253e5dd3cd1ea` COMPOUND_CLAIM → C628C-ATOM-ca1b99c9f672c77b55954739

- `CLAIM-CANDIDATE-363267b2ba0895f6b3522ab8` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-aa31d96c19b8b95ebc26d3bb` COMPOUND_CLAIM → C628C-ATOM-d3e7a8678e377854622c8b99

- `CLAIM-CANDIDATE-6cf7b9abb6cd3963c49f4db5` COMPOUND_CLAIM → C628C-ATOM-e0c41e71605583c79a23fade, C628C-ATOM-08b2d9640e98198eebfd5cfc

- `CLAIM-CANDIDATE-998f9f74d9a7c13387d0a90b` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-99fa8a93e13b4d3683e5c14c

- `CLAIM-CANDIDATE-db47aa41f92e6ca14035931d` COMPOUND_CLAIM → C628C-ATOM-c75e92246c4d9590d0cd00d7

- `CLAIM-CANDIDATE-4d5e216343959f88516e391c` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-72466f71f4321c46ef96cff9` COMPOUND_CLAIM → C628C-ATOM-e6fd2174ca1a63d38c9ba883

- `CLAIM-CANDIDATE-04758c27651cb81439e47aae` COMPOUND_CLAIM → C628C-ATOM-c4da08030faf7a3e43d95783, C628C-ATOM-342e705ee71397c17af356a8

- `CLAIM-CANDIDATE-bb87d64484de2e66f033bb79` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-206444941503ecf52d03b86e

- `CLAIM-CANDIDATE-ec1cff0eeb13729e8cdec726` COMPOUND_CLAIM → C628C-ATOM-51545999fdc40561668b6101

- `CLAIM-CANDIDATE-b1f50009a5827c8f88fa5341` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-b66dc446e02b746e084c8535` COMPOUND_CLAIM → C628C-ATOM-0c99c4bdf7a4e5c7afbbbf46

- `CLAIM-CANDIDATE-9248593f730d57e5ad411d4b` COMPOUND_CLAIM → C628C-ATOM-f7af6fa01c28076b0b676095, C628C-ATOM-582fddcdde2f0424429c0096

- `CLAIM-CANDIDATE-5b03b56251bd6000c26fda50` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-d4371f30ee02f8a5faf49a11

- `CLAIM-CANDIDATE-555a1dbe3c7b5b7b2e6bef3d` COMPOUND_CLAIM → C628C-ATOM-6c1ebb7aa18a8322de35302e

- `CLAIM-CANDIDATE-6eef248a3507dcfa8b2e2d91` ATOMIC_SEMANTIC_CLAIM → C628C-ATOM-f29ecc354ffb4ca5722aa3c1

- `CLAIM-CANDIDATE-2373dc078bf3daa2aab34225` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-f0e740278a16e6f5c209d714` COMPOUND_CLAIM → C628C-ATOM-cde6bfeea75d6c87e0f1bc50

- `CLAIM-CANDIDATE-79848dd39d68a105fad67feb` COMPOUND_CLAIM → C628C-ATOM-45a2f781ee50baa602b9e4f5, C628C-ATOM-c29682a44737a109d2abb638

- `CLAIM-CANDIDATE-7ec41be7da6d5cf67e29cabc` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-c72f1d52e7413de77f8bc93e

- `CLAIM-CANDIDATE-9c17be3d958fbc14ca461d73` COMPOUND_CLAIM → C628C-ATOM-51af36d2a07fe05c670467f4

- `CLAIM-CANDIDATE-e540f7a33d5acc8915a772c3` ATOMIC_SEMANTIC_CLAIM → C628C-ATOM-f75d5d8e7c758c7b1d6e1433

- `CLAIM-CANDIDATE-3bafe7bf728733b33af29b9e` HEADING_CITATION_IDENTITY → [heading/citation only]

- `CLAIM-CANDIDATE-ae7121581d506bcd83ee3e4a` ATOMIC_SEMANTIC_CLAIM → C628C-ATOM-2171d87738a81da1b6360bf2, C628C-ATOM-8465111a1e634ec9c08981f6

- `CLAIM-CANDIDATE-4d4f1e3ca4e3e3e9acad36a7` ATOMIC_SEMANTIC_CLAIM → C628C-ATOM-976a5f988a8861e438b76a88

- `CLAIM-CANDIDATE-87dfdf7cbf3193749427bc23` ATOMIC_SEMANTIC_CLAIM → C628C-ATOM-3bcf66894189816c8c6a2586

- `CLAIM-CANDIDATE-fc2e4b264b8a5042145fbd99` CONTEXT_DEPENDENT_CLAIM → C628C-ATOM-8dc4a679d42fe229e6c1f7be, C628C-ATOM-c01452c6f1919bbd205760a2

## Tám rewritten pilot drafts — official answer=null

### PILOT628C-ARTICLE_FULL

Theo Điều 2 Nghị định 97/2023/NĐ-CP trong snapshot, quy định nào bị bãi bỏ?

Nguồn: DOC::ND_97_2023_ND_CP::ART-2

Dependency review: Điều 2 chỉ ghi bãi bỏ khoản 3 Điều 31; không tự diễn giải nội dung khoản bị bãi bỏ hay suy tình trạng hiện hành. Việc gắn Điều 31 với văn bản đích cần review từ toàn văn/quan hệ sửa đổi.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
Điều 2. Bãi bỏ quy định sau
Bãi bỏ khoản 3 Điều 31.
```

### PILOT628C-CLAUSE_SPECIFIC

Theo khoản 1 Điều 57 Nghị định 12/2022/NĐ-CP, những người có thẩm quyền nào có thể giao quyền xử phạt vi phạm hành chính cho cấp phó?

Nguồn: DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-57

Dependency review: Dẫn chiếu Điều 48; khoản 2,3 Điều 49; Điều 50–56 là phạm vi chủ thể. Câu hỏi chỉ yêu cầu danh sách dẫn chiếu literal, chưa yêu cầu suy tên chức danh từ nguồn khác. Muốn liệt kê chức danh phải bổ sung nguồn và reservation.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
1. Người có thẩm quyền xử phạt quy định tại Điều 48; khoản 2, 3 Điều 49; các điều 50, 51, 52, 53, 54, 55 và 56 Nghị định này có thể giao cho cấp phó thực hiện thẩm quyền xử phạt vi phạm hành chính.
```

### PILOT628C-POINT_SPECIFIC

Theo điểm a khoản 1 Điều 107 Bộ luật Dân sự 2015, đất đai được xếp vào nhóm tài sản nào?

Nguồn: DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-107

Dependency review: Giữ parent lead-in: bất động sản bao gồm. Điểm a là đất đai; không đưa nhóm phân loại vào câu hỏi.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
a) Đất đai;
```

```text
1. Bất động sản bao gồm:
a) Đất đai;
b) Nhà, công trình xây dựng gắn liền với đất đai;
c) Tài sản khác gắn liền với đất đai, nhà, công trình xây dựng;
d) Tài sản khác theo quy định của pháp luật.
```

### PILOT628C-MULTI_CLAUSE

Theo Điều 5 Nghị định 81/2021/NĐ-CP, việc xác định và điều chỉnh giá dịch vụ giáo dục, đào tạo phải tuân theo những nguyên tắc và giới hạn nào?

Nguồn: DOC::ND_81_2021_ND_CP::CHAP-I::ART-5

Dependency review: Giữ cả căn cứ pháp luật về giá/cơ chế tự chủ và lộ trình tương xứng chất lượng, trần 15%/năm. Không tự dẫn thêm luật/điều khoản chưa có.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
1. Giá dịch vụ trong lĩnh vực giáo dục, đào tạo được xác định theo các quy định của pháp luật về giá và quy định của Chính phủ về cơ chế tự chủ tài chính của đơn vị sự nghiệp công lập.
```

```text
2. Giá dịch vụ trong lĩnh vực giáo dục, đào tạo được điều chỉnh theo lộ trình phù hợp tương xứng với chất lượng dịch vụ giáo dục, đào tạo nhưng tỷ lệ tăng mức giá dịch vụ không quá 15%/năm.
```

### PILOT628C-CONDITIONS

Theo Điều 86 Luật Giáo dục 2019, học sinh, sinh viên được hưởng chế độ miễn, giảm giá vé khi sử dụng những dịch vụ nào, và việc hưởng chế độ này theo quy định của ai?

Nguồn: DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-86

Dependency review: Snapshot dẫn quy định của Chính phủ, chưa cung cấp mức giảm/thủ tục/đối tượng chi tiết ngoài câu này; không suy thêm.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
Điều 86. Miễn, giảm giá vé dịch vụ công cộng cho học sinh, sinh viên
Học sinh, sinh viên được hưởng chế độ miễn, giảm giá vé khi sử dụng các dịch vụ công cộng về giao thông, giải trí, tham quan viện bảo tàng, di tích lịch sử, công trình văn hóa theo quy định của Chính phủ.
```

### PILOT628C-EXCEPTIONS

Theo khoản 3 Điều 5 Nghị định 74/2024/NĐ-CP, các nội dung trả lương đã thỏa thuận có lợi hơn cho người lao động được xử lý thế nào? Trường hợp nào có thể xử lý khác và những chế độ nào người sử dụng lao động không được xóa bỏ hoặc cắt giảm?

Nguồn: DOC::ND_74_2024_ND_CP::ART-5

Dependency review: Ngoại lệ thỏa thuận khác gắn nội dung trả lương có lợi hơn; không tự áp ngoại lệ để cho phép cắt giảm chế độ bị cấm trong câu kế tiếp. Snapshot quan hệ NĐ38/NĐ74 và hiệu lực phải được review trước current-law use.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
Điều 5. Hiệu lực và trách nhiệm thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 7 năm 2024.
2. Nghị định số 38/2022/NĐ-CP ngày 12 tháng 6 năm 2022 của Chính phủ quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động hết hiệu lực kể từ ngày 01 tháng 7 năm 2024.
3. Khi thực hiện mức lương tối thiểu quy định tại Nghị định này, người sử dụng lao động có trách nhiệm rà soát lại các chế độ trả lương trong hợp đồng lao động đã thỏa thuận với người lao động, thoả ước lao động tập thể và các quy chế, quy định của người sử dụng lao động để điều chỉnh, bổ sung cho phù hợp. Đối với các nội dung trả lương đã thỏa thuận, cam kết mà có lợi hơn cho người lao động (như chế độ trả lương cho người lao động làm công việc hoặc chức danh đòi hỏi qua học tập, đào tạo nghề cao hơn ít nhất 7% so với mức lương tối thiểu và chế độ trả lương cho người lao động làm công việc hoặc chức danh có điều kiện lao động nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 5%; công việc hoặc chức danh có điều kiện lao động đặc biệt nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 7% so với mức lương của công việc hoặc chức danh có độ phức tạp tương đương, làm việc trong điều kiện lao động bình thường) thì tiếp tục được thực hiện, trừ trường hợp các bên có thỏa thuận khác. Người sử dụng lao động không được xoá bỏ hoặc cắt giảm các chế độ tiền lương khi người lao động làm thêm giờ, làm việc vào ban đêm, chế độ bồi dưỡng bằng hiện vật và các chế độ khác theo quy định của pháp luật lao động.
Các Bộ trưởng, Thủ trưởng cơ quan ngang bộ, Thủ trưởng cơ quan thuộc Chính phủ, Chủ tịch Ủy ban nhân dân tỉnh, thành phố trực thuộc trung ương và người sử dụng lao động chịu trách nhiệm thi hành Nghị định này.
```

### PILOT628C-RIGHTS_AND_OBLIGATIONS

Theo Điều 132 Bộ luật Lao động 2019, những chủ thể nào có nghĩa vụ tuân thủ pháp luật về an toàn, vệ sinh lao động?

Nguồn: DOC::BLLD_45_2019_QH14::CHAP-IX::ART-132

Dependency review: Chỉ xác định các chủ thể nêu tại Điều 132; nội dung chi tiết pháp luật an toàn vệ sinh lao động là external dependency chưa giải quyết.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
Điều 132. Tuân thủ pháp luật về an toàn, vệ sinh lao động
Người sử dụng lao động, người lao động và cơ quan, tổ chức, cá nhân có liên quan đến lao động, sản xuất, kinh doanh phải thực hiện quy định của pháp luật về an toàn, vệ sinh lao động.
```

### PILOT628C-PRACTICAL_APPLICATION

Khi xem xét một hành vi vi phạm pháp luật về nhà ở, cần làm rõ những dữ kiện nào trước khi xác định hình thức xử lý và nghĩa vụ bồi thường theo Điều 195 Luật Nhà ở 2023?

Nguồn: DOC::LUAT_27_2023_QH15::CHAP-XII::ART-195

Dependency review: Nhận diện tính chất/mức độ vi phạm và có thiệt hại; chưa đủ facts/chế tài chi tiết để kết luận ngay loại trách nhiệm hay mức bồi thường.

Answer proposal giữ null; evidence guide để reviewer tự soạn sau scope review:

```text
Điều 195. Xử lý vi phạm pháp luật về nhà ở
Tổ chức, cá nhân có hành vi vi phạm pháp luật về nhà ở thì tùy theo tính chất, mức độ vi phạm mà bị xử lý kỷ luật, xử phạt vi phạm hành chính hoặc bị truy cứu trách nhiệm hình sự, nếu gây thiệt hại thì phải bồi thường theo quy định của pháp luật.
```

Quyết định cần kiểm: đủ facet và quan hệ, local vs contextual validity, source relevance, negative additions, đủ sáu conclusion facets, dependency/temporal scope và reservation trước release.

Xem unsigned_review_checklist.md. Mọi reviewer/decision để trống. Không export training, không chuyển 6.29.
