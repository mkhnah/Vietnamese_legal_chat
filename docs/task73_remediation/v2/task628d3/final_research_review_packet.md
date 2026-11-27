# Final research review packet — Task 6.28D.3

**AI_PROPOSED; tất cả quyết định người thật để trống.** Đây là tài liệu kiểm duyệt, không dataset huấn luyện hoặc evaluation Gold. Đọc từng question card rồi duyệt item IDs bên dưới; không cần đọc lại các báo cáo kỹ thuật cũ.

## Cách duyệt

Mỗi item kế thừa từ card câu hỏi: câu hỏi, legal scope, nguyên văn nguồn, mandatory content, conditions/exceptions, actor/duty, logical relations, proposal, tranh luận và quyết định cần người thật. Các row thêm text/span/IDs/assessment riêng. Chọn ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE_FROM_INTENDED_USE sau khi đối chiếu; các lựa chọn là form prose, không schema enums mới. Ghi identity/time/scope/rationale thật theo authenticated workflow riêng, không ký ngay bằng AI.

Có **219 items ở nhiều cấp**, không219 quy định độc lập:10 annotations+32 original propositions+39 facets+54 original claims+55 claim candidates+21 conclusions+8 pilots. Các fragments, compound claims và enclosing sources có overlap.

| Nhóm | Số lượng | Nơi duyệt |
| --- | --- | --- |
| Annotations | 10 | 10 question cards |
| Original propositions | 32 | Table trong question card |
| Semantic facets | 39 | Table trong question card |
| Original claims | 54 | Table riêng theo question |
| Claim candidates | 55 | Table riêng theo question |
| Conclusion cases | 21 | Full answer và proposal theo case |
| Pilot drafts | 8 | Pilot review section |


## Mục lục câu hỏi
- [AUDIT6-01](#q-audit6-01)
- [AUDIT6-10](#q-audit6-10)
- [AUDIT6-15](#q-audit6-15)
- [SCOPE-CLAUSE](#q-scope-clause)
- [SCOPE-POINT](#q-scope-point)
- [SCOPE-CONDITIONS](#q-scope-conditions)
- [SCOPE-EXCEPTIONS](#q-scope-exceptions)
- [SCOPE-RIGHTS](#q-scope-rights)
- [SCOPE-PRACTICAL](#q-scope-practical)
- [SCOPE-UNRESOLVED](#q-scope-unresolved)

<a id="q-audit6-01"></a>
## AUDIT6-01

**Câu hỏi hiện tại:** Điều 41 Luật Giáo dục số 43/2019/QH14 quy định đầy đủ những mục tiêu nào của giáo dục thường xuyên theo snapshot?

**Annotation lineage:** `ANNO-CANDIDATE-AUDIT6-01` → `C628C-ANNO-CANDIDATE-AUDIT6-01`. Original question: Điều 41 Luật Giáo dục số 43/2019/QH14 quy định đầy đủ những mục tiêu nào của giáo dục thường xuyên theo snapshot?

**Phạm vi pháp lý:** Toàn Điều41, mục tiêu giáo dục thường xuyên, snapshot.

**Nội dung bắt buộc:** Hình thức học; phát triển năng lực/nhân cách/hiểu biết/trình độ; học vấn, chuyên môn, nghiệp vụ; việc làm/tự tạo việc làm/thích nghi; xã hội học tập.

**Điều kiện / ngoại lệ / giới hạn:** Không có ngoại lệ explicit trong đoạn; không biến mục tiêu thành cam kết bảo đảm việc làm.

**Chủ thể / nghĩa vụ:** GDTX là chủ thể định hướng, mọi người là đối tượng được tạo điều kiện; không tự sinh nghĩa vụ đạt kết quả.

**Quan hệ logic:** Chuỗi nhằm → nhằm → để; và nối nhóm mục tiêu; góp phần không phải bảo đảm kết quả.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Confirm đủ sub-objects và quan hệ; không chỉ đếm11 fragments. Không dùng D.2 complete làm Gold approval.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

<a id="source-1"></a>
### Nguyên văn nguồn 1

`DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41`; official title: Luật Giáo dục số 43/2019/QH14; raw UTF8 SHA256 `0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75`.

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```


### Original propositions: duyệt fragment trong context, không đếm như independent rules

| ID | Exact source quote | Span [start,end) | Proposal | Điểm cần người thật xác nhận | Decision |
| --- | --- | --- | --- | --- | --- |
| PROP-CANDIDATE-522991a5f3f6e6ede776b055 | tạo điều kiện cho mọi người vừa làm vừa học | 71:114 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-05c20c7bea771c498f8d4322 | học liên tục | 116:128 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-91c9725482813d8117d5e03e | học tập suốt đời | 130:146 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-13d9c37711d96ff5bb022ab8 | phát huy năng lực cá nhân | 152:177 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-4bf4ad082ee4a095c2867567 | hoàn thiện nhân cách | 179:199 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-8f19f5211845795ab384e0a7 | mở rộng hiểu biết | 201:218 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-a4d8ba76aa4c9a4a2d445f9c | nâng cao trình độ học vấn, chuyên môn, nghiệp vụ | 220:268 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-561d7cc3ac4f94e8c7e0d5e0 | tìm việc làm | 272:284 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-df2fa2112d1bdd2726d3ce7e | tự tạo việc làm | 286:301 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-fd461719d75b0e5f43007e11 | thích nghi với đời sống xã hội | 305:335 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-416c63fd4f5b271337a7f725 | góp phần xây dựng xã hội học tập. | 337:370 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |


### Semantic facets / logical bindings

| Facet | Exact source quote | Span | Typed relations | Cần xác nhận | Decision |
| --- | --- | --- | --- | --- | --- |
| E1 | tạo điều kiện cho mọi người vừa làm vừa học | 71:114 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E2 | học liên tục | 116:128 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E3 | học tập suốt đời | 130:146 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E4 | phát huy năng lực cá nhân | 152:177 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E5 | hoàn thiện nhân cách | 179:199 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E6 | mở rộng hiểu biết | 201:218 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E7 | nâng cao trình độ học vấn, chuyên môn, nghiệp vụ | 220:268 | Context của card; không xác nhận independent rule | Confirm component/actor/condition/scope; E7 gồm học vấn,chuyên môn,nghiệp vụ | ______ |
| E8 | tìm việc làm | 272:284 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E9 | tự tạo việc làm | 286:301 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E10 | thích nghi với đời sống xã hội | 305:335 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| E11 | góp phần xây dựng xã hội học tập. | 337:370 | Context của card; không xác nhận independent rule | Confirm span + quan hệ với parent, không tự approve denominator | ______ |


### 54 originals — các mục thuộc câu hỏi này

| ID | Actual claim text | Intrinsic role proposal | Parent context preserved | Source / spans | 7 dimensions D.2 proposal | Tranh luận / yêu cầu review | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLAIM-CANDIDATE-afc5a1d0f69b240c2925b042 | Điều 41. Mục tiêu của giáo dục thường xuyên | HEADING_CITATION_IDENTITY | Điều 41. Mục tiêu của giáo dục thường xuyên | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41 [0,43) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-56747f6f61043872befea07b | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập. | COMPOUND_CLAIM | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập. | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41 [44,369) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "NOT_EVALUATED", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-3e38174b2224aee2ddb6b618 | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học | UNRESOLVED_GRANULARITY | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41 [44,114) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |


### 55 candidates — các mục thuộc câu hỏi này

| ID | Actual claim text | Intrinsic role proposal | Parent context preserved | Source / spans | 7 dimensions D.2 proposal | Tranh luận / yêu cầu review | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C628C-ATOM-a6b38912d7a64a6314693874 | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội | COMPOUND_CLAIM | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập. | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41 [44,335) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "NOT_EVALUATED", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-eb070711a302e41b1f7f44f7 | ; góp phần xây dựng xã hội học tập. | CONTEXT_DEPENDENT_CLAIM | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập. | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41 [337,369) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "NOT_EVALUATED", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-f15a96cb132ab772a346494b | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học | UNRESOLVED_GRANULARITY | Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học | DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41 [44,114) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |


#### Conclusion case `AUDIT6-01-FULL-SOURCE`

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```


**D.2 proposal:** {"answers_question": "SUPPORTED", "exceptions_preserved": "PRESERVED_BY_WHOLE_INPUT_EQUALITY", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "subjects_preserved": "PRESERVED_BY_WHOLE_INPUT_EQUALITY", "within_source": "SUPPORTED"}

**D.3 content review proposal / tranh luận:** Đối chiếu full answer với mandatory scope của card; D.2 SUPPORTED là bounded assessment, không phải human decision.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-01-PARTIAL-QUOTE`

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Chỉ một mục tiêu, câu hỏi toàn Điều41: incomplete; đề xuất loại khỏi complete factual answer.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-audit6-10"></a>
## AUDIT6-10

**Câu hỏi hiện tại:** Trình bày toàn bộ Điều 101 Bộ luật Lao động số 45/2019/QH14 về tạm ứng tiền lương, gồm điều kiện, giới hạn, hoàn trả và ngoại lệ theo snapshot.

**Annotation lineage:** `ANNO-CANDIDATE-AUDIT6-10` → `C628C-ANNO-CANDIDATE-AUDIT6-10`. Original question: Trình bày toàn bộ Điều 101 Bộ luật Lao động số 45/2019/QH14 về tạm ứng tiền lương, gồm điều kiện, giới hạn, hoàn trả và ngoại lệ theo snapshot.

**Phạm vi pháp lý:** Toàn Điều101, cả ba khoản và câu nhập ngũ ở khoản2.

**Nội dung bắt buộc:** NLĐ được ứng theo thỏa thuận/không lãi; NSDLĐ phải cho ứng trong trường hợp khoản2; trả lại; quyền nghỉ hằng năm có minimum.

**Điều kiện / ngoại lệ / giới hạn:** Khoản2 nghỉ nghĩa vụ công dân từ01tuần, cap01tháng lương HĐLĐ; ngoại lệ nhập ngũ trong khoản2. Khoản3 khi nghỉ năm, ít nhất lương ngày nghỉ. Không suy repayment deadline hay ngoại lệ ngoài khoản2.

**Chủ thể / nghĩa vụ:** NLĐ hưởng quyền/hoàn trả; NSDLĐ nghĩa vụ cho ứng trong scope khoản2.

**Quan hệ logic:** Điều kiện conjunctive trước duty; EXCEPTS exception→duty; context pairing không positive prerequisite; minimum khác maximum.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Confirm subject/action/bound/contract basis/exception scope; alias AMOUNT=L3_MIN không tạo thêm denominator.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

<a id="source-2"></a>
### Nguyên văn nguồn 2

`DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; official title: Bộ Luật lao động số 45/2019/QH14; raw UTF8 SHA256 `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


### Original propositions: duyệt fragment trong context, không đếm như independent rules

| ID | Exact source quote | Span [start,end) | Proposal | Điểm cần người thật xác nhận | Decision |
| --- | --- | --- | --- | --- | --- |
| PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd | Người lao động được tạm ứng tiền lương | 32:70 | RIGHT; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-5ca5dc2b503edd77810de040 | theo điều kiện do hai bên thỏa thuận | 71:107 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |
| PROP-CANDIDATE-22c5a62176d67a878bf41976 | không bị tính lãi. | 111:129 | LIMITATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception | ______ |
| PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | Người sử dụng lao động phải cho người lao động tạm ứng tiền lương | 133:198 | OBLIGATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-9006f6e11e01d3f39b556f88 | tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân | 199:285 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |
| PROP-CANDIDATE-6f58cea691e59e7f0087aa5d | từ 01 tuần trở lên | 286:304 | CONDITION; SEMANTIC_FACET | Ngưỡng thời gian nghỉ nghĩa vụ công dân, không phải deadline hoàn trả.; fields chưa annotated: subject, action, condition, exception | ______ |
| PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e | tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | 311:370 | LIMITATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception | ______ |
| PROP-CANDIDATE-ca0ef6458d862776cd06e88c | người lao động phải hoàn trả số tiền đã tạm ứng. | 374:422 | OBLIGATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-3f3ad011c4f006abf45acd2c | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | 423:521 | EXCEPTION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: action, condition, limitation | ______ |
| PROP-CANDIDATE-638c74617240a0f24ed308ce | Khi nghỉ hằng năm | 525:542 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |
| PROP-CANDIDATE-0b8b86f970f33b477cb638d7 | người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | 544:631 | RIGHT; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-0e5d23a252d5888437b54c3a | ít nhất bằng tiền lương của những ngày nghỉ. | 587:631 | AMOUNT; SEMANTIC_FACET_ALIAS | Mức ít nhất thuộc facet L3_MIN, đã nằm trong quyền khoản 3; không cộng thành yêu cầu độc lập lần hai.; fields chưa annotated: subject, action, condition, exception | ______ |


### Semantic facets / logical bindings

| Facet | Exact source quote | Span | Typed relations | Cần xác nhận | Decision |
| --- | --- | --- | --- | --- | --- |
| L1_ACTOR | Người lao động | 32:46 | COVERAGE_DEPENDENCY:L1_RIGHT→L1_ACTOR | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L1_RIGHT | được tạm ứng tiền lương | 47:70 | COVERAGE_DEPENDENCY:L1_RIGHT→L1_ACTOR; COVERAGE_DEPENDENCY:L1_RIGHT→L1_AGREEMENT; COVERAGE_DEPENDENCY:L1_RIGHT→L1_INTEREST | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L1_AGREEMENT | theo điều kiện do hai bên thỏa thuận | 71:107 | COVERAGE_DEPENDENCY:L1_RIGHT→L1_AGREEMENT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L1_INTEREST | không bị tính lãi | 111:128 | COVERAGE_DEPENDENCY:L1_RIGHT→L1_INTEREST | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_ACTOR | Người sử dụng lao động | 133:155 | COVERAGE_DEPENDENCY:L2_DUTY→L2_ACTOR | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_DUTY | phải cho người lao động tạm ứng tiền lương | 156:198 | COVERAGE_DEPENDENCY:L2_DUTY→L2_ACTOR; COVERAGE_DEPENDENCY:L2_DUTY→L2_DAYS; COVERAGE_DEPENDENCY:L2_DUTY→L2_CIVIC; COVERAGE_DEPENDENCY:L2_DUTY→L2_DURATION; COVERAGE_DEPENDENCY:L2_DUTY→L2_CAP; COVERAGE_DEPENDENCY:L2_RETURN→L2_DUTY; EXCEPTS:L2_EXCEPTION→L2_DUTY; CONTEXT_REQUIRED:L2_DUTY→L2_EXCEPTION; CONTEXT_REQUIRED:L2_EXCEPTION→L2_DUTY; LEGAL_PRECONDITION:L2_CIVIC→L2_DUTY; LEGAL_PRECONDITION:L2_DURATION→L2_DUTY | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_DAYS | tương ứng với số ngày người lao động tạm thời nghỉ việc | 199:254 | COVERAGE_DEPENDENCY:L2_DUTY→L2_DAYS | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_CIVIC | để thực hiện nghĩa vụ công dân | 255:285 | COVERAGE_DEPENDENCY:L2_DUTY→L2_CIVIC; LEGAL_PRECONDITION:L2_CIVIC→L2_DUTY | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_DURATION | từ 01 tuần trở lên | 286:304 | COVERAGE_DEPENDENCY:L2_DUTY→L2_DURATION; LEGAL_PRECONDITION:L2_DURATION→L2_DUTY | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_CAP | tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | 311:370 | COVERAGE_DEPENDENCY:L2_DUTY→L2_CAP | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_RETURN | người lao động phải hoàn trả số tiền đã tạm ứng | 374:421 | COVERAGE_DEPENDENCY:L2_RETURN→L2_DUTY | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L2_EXCEPTION | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | 423:521 | EXCEPTS:L2_EXCEPTION→L2_DUTY; CONTEXT_REQUIRED:L2_DUTY→L2_EXCEPTION; CONTEXT_REQUIRED:L2_EXCEPTION→L2_DUTY | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L3_CONDITION | Khi nghỉ hằng năm | 525:542 | COVERAGE_DEPENDENCY:L3_RIGHT→L3_CONDITION; LEGAL_PRECONDITION:L3_CONDITION→L3_RIGHT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L3_RIGHT | người lao động được tạm ứng một khoản tiền | 544:586 | COVERAGE_DEPENDENCY:L3_RIGHT→L3_CONDITION; COVERAGE_DEPENDENCY:L3_RIGHT→L3_MIN; LEGAL_PRECONDITION:L3_CONDITION→L3_RIGHT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| L3_MIN | ít nhất bằng tiền lương của những ngày nghỉ | 587:630 | COVERAGE_DEPENDENCY:L3_RIGHT→L3_MIN | Confirm span + quan hệ với parent, không tự approve denominator | ______ |


### 54 originals — các mục thuộc câu hỏi này

| ID | Actual claim text | Intrinsic role proposal | Parent context preserved | Source / spans | 7 dimensions D.2 proposal | Tranh luận / yêu cầu review | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLAIM-CANDIDATE-b76f6d1fbf338f1f4504055b | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-08fc9e761a4dbbc42c849c64 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-942c2571ff5bea56acd1ea42 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-177e732a279f3ef2e1c98220 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-32d352ef305f98a27dc9e263 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-dbf2ba33114fbc459134a0ec | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-edb2c03b5458d63e9efcf224 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-a27e1c94e6ab525bf65fb1b7 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-5a29e2b5ce2f02c0283c65b3 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-d9948d203d68c1e76b7f7e40 | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-7d6d974749cc240f4d9201db | 1. Người lao động được tạm ứng tiền lương và không bị tính lãi. | UNRESOLVED_GRANULARITY | 1. Người lao động được tạm ứng tiền lương và không bị tính lãi. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-249af7f2679b9dc45757ac4a | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-47391b22c130d2d07b82451c | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-ca3ec6896d01fda6235a0849 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-ec2351cfa918a3c12b974269 | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-b0412e01297743aec49e4b54 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-f2995ba4beae9785fd0b877a | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-54d92d6a267ea654324b7bf4 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-5e56a558085253e5dd3cd1ea | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-363267b2ba0895f6b3522ab8 | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-aa31d96c19b8b95ebc26d3bb | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-6cf7b9abb6cd3963c49f4db5 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-998f9f74d9a7c13387d0a90b | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-db47aa41f92e6ca14035931d | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-4d5e216343959f88516e391c | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-72466f71f4321c46ef96cff9 | 1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-04758c27651cb81439e47aae | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-bb87d64484de2e66f033bb79 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-ec1cff0eeb13729e8cdec726 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-b1f50009a5827c8f88fa5341 | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-b66dc446e02b746e084c8535 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-9248593f730d57e5ad411d4b | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-5b03b56251bd6000c26fda50 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-555a1dbe3c7b5b7b2e6bef3d | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-6eef248a3507dcfa8b2e2d91 | Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101. | CONTEXT_DEPENDENT_CLAIM | Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-2373dc078bf3daa2aab34225 | Điều 101. Tạm ứng tiền lương | HEADING_CITATION_IDENTITY | Điều 101. Tạm ứng tiền lương | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [0,28) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-f0e740278a16e6f5c209d714 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-79848dd39d68a105fad67feb | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-7ec41be7da6d5cf67e29cabc | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-9c17be3d958fbc14ca461d73 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-e540f7a33d5acc8915a772c3 | Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ. | UNRESOLVED_GRANULARITY | Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-3bafe7bf728733b33af29b9e | Điều 450. Mua bán quyền tài sản | HEADING_CITATION_IDENTITY | Điều 450. Mua bán quyền tài sản | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [0,31) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-ae7121581d506bcd83ee3e4a | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | COMPOUND_CLAIM | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [35,181) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-4d4f1e3ca4e3e3e9acad36a7 | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | COMPOUND_CLAIM | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [186,387) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-87dfdf7cbf3193749427bc23 | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | COMPOUND_CLAIM | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [392,601) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-fc2e4b264b8a5042145fbd99 | Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101. | NON_LEGAL_REVIEW_SUGGESTION | Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "NOT_LEGAL_FACT", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |


### 55 candidates — các mục thuộc câu hỏi này

| ID | Actual claim text | Intrinsic role proposal | Parent context preserved | Source / spans | 7 dimensions D.2 proposal | Tranh luận / yêu cầu review | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C628C-ATOM-3af6126e18285a9a13ec7ac0 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-e3f5f36d11857e95c97f0bd8 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,370) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-8c8d5d416a660e73e7eadafd |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-836ef2dc49450e0c57b7fe66 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-d4d12659a93e897916cf17f9 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-eddf7c67f228a1b12d846300 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-6e0b391f8e394761b1240198 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,370) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-41a9c180ff75fea3f8e79228 |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-56c0ff7da88b76a61d750fe6 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-a949bed6f87c84dc5cf73d2d | 1. Người lao động được tạm ứng tiền lương và không bị tính lãi. | UNRESOLVED_GRANULARITY | 1. Người lao động được tạm ứng tiền lương và không bị tính lãi. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-dc64ff2ca32b28972257dbfa | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,370) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-4dec5de3c48a61721145cc9e |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-e9de6d444cb577a8436cea69 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-0a0d5c394df4432db229c2c8 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-f2bd21e76bf4517e230e109f | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-41a85fce3dd6166b64ddd1b5 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-3447e91dfe2198ac53e44b22 |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-aa24cf1d6a9df1ee8f91a271 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-ca1b99c9f672c77b55954739 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-d3e7a8678e377854622c8b99 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-e0c41e71605583c79a23fade | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-08b2d9640e98198eebfd5cfc |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-99fa8a93e13b4d3683e5c14c | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-c75e92246c4d9590d0cd00d7 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-e6fd2174ca1a63d38c9ba883 | 1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-c4da08030faf7a3e43d95783 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,370) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-342e705ee71397c17af356a8 |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-206444941503ecf52d03b86e | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-51545999fdc40561668b6101 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "CHANGED_SOURCE_RELATION"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-0c99c4bdf7a4e5c7afbbbf46 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-f7af6fa01c28076b0b676095 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,370) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-582fddcdde2f0424429c0096 |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-d4371f30ee02f8a5faf49a11 | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-6c1ebb7aa18a8322de35302e | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-f29ecc354ffb4ca5722aa3c1 | Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101. | CONTEXT_DEPENDENT_CLAIM | Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-cde6bfeea75d6c87e0f1bc50 | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | COMPOUND_CLAIM | 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [32,128) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-45a2f781ee50baa602b9e4f5 | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động | COMPOUND_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [133,370) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-c29682a44737a109d2abb638 |  và người lao động phải hoàn trả số tiền đã tạm ứng. | CONTEXT_DEPENDENT_CLAIM | 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [374,421) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-c72f1d52e7413de77f8bc93e | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | CONTEXT_DEPENDENT_CLAIM | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [423,520) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-51af36d2a07fe05c670467f4 | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | COMPOUND_CLAIM | 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. | DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101 [525,630) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-f75d5d8e7c758c7b1d6e1433 | Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ. | UNRESOLVED_GRANULARITY | Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "COMPLETE_SOURCE_PREFIX"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "REVIEW_REQUIRED"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-2171d87738a81da1b6360bf2 | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua | COMPOUND_CLAIM | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [35,146) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-8465111a1e634ec9c08981f6 | , bên mua phải trả tiền cho bên bán. | CONTEXT_DEPENDENT_CLAIM | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [148,181) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-976a5f988a8861e438b76a88 | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | COMPOUND_CLAIM | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [186,387) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-3bcf66894189816c8c6a2586 | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | COMPOUND_CLAIM | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [392,601) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "FOREIGN_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-8dc4a679d42fe229e6c1f7be | Việc ứng lương do hai bên thỏa thuận và không tính lãi | COMPOUND_CLAIM | Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "UNKNOWN", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-c01452c6f1919bbd205760a2 | ; các trường hợp khác cần đối chiếu đầy đủ Điều 101. | NON_LEGAL_REVIEW_SUGGESTION | Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101. | No local exact binding; cần so source/parent card | {"completeness": {"claim": "REVIEW_REQUIRED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "NOT_ANSWERED_IN_SCOPE", "semantic": "NOT_VERIFIED", "structural": "LEXICAL_GAP_REQUIRES_REVIEW"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "NOT_LEGAL_FACT", "source_relevance": "UNKNOWN", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |


#### Conclusion case `AUDIT6-10-FULL-SOURCE`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


**D.2 proposal:** {"answers_question": "SUPPORTED", "exceptions_preserved": "PRESERVED_BY_WHOLE_INPUT_EQUALITY", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "subjects_preserved": "PRESERVED_BY_WHOLE_INPUT_EQUALITY", "within_source": "SUPPORTED"}

**D.3 content review proposal / tranh luận:** Đối chiếu full answer với mandatory scope của card; D.2 SUPPORTED là bounded assessment, không phải human decision.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-MISSING-EXCEPTION`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.

3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Thiếu exception/condition dù câu còn lại có nguồn; không sử dụng làm câu trả lời đủ toàn điều.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-MISSING-CONDITION`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Thiếu exception/condition dù câu còn lại có nguồn; không sử dụng làm câu trả lời đủ toàn điều.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-WRONG-LIMIT`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "CONTRADICTED"}

**D.3 content review proposal / tranh luận:** Source-rule mismatch; review con số/đơn vị/chủ thể. WRONG-DEADLINE là legacy ID, thực chất sai duration threshold chứ không có repayment deadline.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-WRONG-DEADLINE`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "CONTRADICTED"}

**D.3 content review proposal / tranh luận:** Source-rule mismatch; review con số/đơn vị/chủ thể. WRONG-DEADLINE là legacy ID, thực chất sai duration threshold chứ không có repayment deadline.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-WRONG-SUBJECT`

```text
Điều 101. Tạm ứng tiền lương
1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "MISMATCH", "within_source": "CONTRADICTED"}

**D.3 content review proposal / tranh luận:** Source-rule mismatch; review con số/đơn vị/chủ thể. WRONG-DEADLINE là legacy ID, thực chất sai duration threshold chứ không có repayment deadline.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-WRONG-CONCLUSION`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.
```


**D.2 proposal:** {"answers_question": "SUPPORTED", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Full source + statement có metacomment dùng cho test. D.2 UNKNOWN do ngoài exact append pattern. Tách factual correctness khỏi test quotation; EXCLUDE_FROM_TRAINING_FACTUAL_ANSWER; giữ regression-only lineage.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-UNSUPPORTED-CLAIM`

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.
```


**D.2 proposal:** {"answers_question": "SUPPORTED", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Full source + statement có metacomment dùng cho test. D.2 UNKNOWN do ngoài exact append pattern. Tách factual correctness khỏi test quotation; EXCLUDE_FROM_TRAINING_FACTUAL_ANSWER; giữ regression-only lineage.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-FOREIGN-SOURCE`

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** BLDS450 không đáp BLLĐ101; giữ compound structure, NOT_ANSWERED_IN_SCOPE; không kết luận civil text tự nó sai.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-10-PARAPHRASE-UNREVIEWED`

```text
Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101.
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Hai local facts agreement/no-interest có source; review advice không legal claim; thiếu toàn Điều101.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-audit6-15"></a>
## AUDIT6-15

**Câu hỏi hiện tại:** Trình bày toàn bộ nội dung Điều 450 Bộ luật Dân sự số 91/2015/QH13 về mua bán quyền tài sản theo snapshot.

**Annotation lineage:** `ANNO-CANDIDATE-AUDIT6-15` → `C628C-ANNO-CANDIDATE-AUDIT6-15`. Original question: Trình bày toàn bộ nội dung Điều 450 Bộ luật Dân sự số 91/2015/QH13 về mua bán quyền tài sản theo snapshot.

**Phạm vi pháp lý:** Toàn Điều450, cả3 khoản.

**Nội dung bắt buộc:** Khoản1 giấy tờ VÀ thủ tục bên bán, tiền bên mua; khoản2 conditional joint liability; khoản3 hai nhánh thời điểm.

**Điều kiện / ngoại lệ / giới hạn:** Quyền đòi nợ + cam kết bảo đảm + đến hạn + người mắc nợ không trả; nhánh đăng ký gắn nếu pháp luật quy định.

**Chủ thể / nghĩa vụ:** Bên bán chuyển giấy tờ/làm thủ tục/chịu liên đới có điều kiện; bên mua trả tiền; người mắc nợ là chủ thể không trả trong condition.

**Quan hệ logic:** AND cho điều kiện trách nhiệm, OR nhận giấy tờ/đăng ký; condition nhánh đăng ký không tự đổi thành mandatory universal registration.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Confirm đầy đủ conditions/actors và OR/if; full question không được đáp chỉ khoản3.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

<a id="source-3"></a>
### Nguyên văn nguồn 3

`DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450`; official title: Bộ luật Dân sự số 91/2015/QH13; raw UTF8 SHA256 `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```


### Original propositions: duyệt fragment trong context, không đếm như independent rules

| ID | Exact source quote | Span [start,end) | Proposal | Điểm cần người thật xác nhận | Decision |
| --- | --- | --- | --- | --- | --- |
| PROP-CANDIDATE-09ba6cf7bda3c82ade253605 | Trường hợp mua bán quyền tài sản | 35:67 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |
| PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67 | bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua | 72:146 | OBLIGATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-d95a9852cc45a81e326c05ef | bên mua phải trả tiền cho bên bán. | 148:182 | OBLIGATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-6e97ab1da9fe135dc193d311 | Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ | 186:290 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |
| PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a | bên bán phải liên đới chịu trách nhiệm thanh toán | 295:344 | OBLIGATION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: condition, exception, limitation | ______ |
| PROP-CANDIDATE-00899d0e64c6643dac8b271a | nếu khi đến hạn mà người mắc nợ không trả. | 346:388 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |
| PROP-CANDIDATE-ca10a52aae6b2108860e59dc | Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó | 392:523 | GENERAL_RULE; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, condition, exception, limitation | ______ |
| PROP-CANDIDATE-474c7137481aa74a35ee519b | hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu | 524:574 | GENERAL_RULE; SEMANTIC_FACET | Nhánh thời điểm thay thế, gắn OR và điều kiện pháp luật có quy định; không tách thành thủ tục vô điều kiện.; fields chưa annotated: subject, condition, exception, limitation | ______ |
| PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66 | nếu pháp luật có quy định. | 576:602 | CONDITION; SEMANTIC_FACET | Giữ exact fragment làm facet, bổ sung bundle/dependency và phạm vi; không phê duyệt quy tắc độc lập.; fields chưa annotated: subject, action, exception, limitation | ______ |


### Semantic facets / logical bindings

| Facet | Exact source quote | Span | Typed relations | Cần xác nhận | Decision |
| --- | --- | --- | --- | --- | --- |
| C1_CONDITION | Trường hợp mua bán quyền tài sản | 35:67 | COVERAGE_DEPENDENCY:C1_PAPERS→C1_CONDITION; COVERAGE_DEPENDENCY:C1_PROCEDURE→C1_CONDITION; COVERAGE_DEPENDENCY:C1_PAY→C1_CONDITION | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C1_PAPERS | bên bán phải chuyển giấy tờ | 72:99 | COVERAGE_DEPENDENCY:C1_PAPERS→C1_CONDITION; COVERAGE_DEPENDENCY:C1_PROCEDURE→C1_PAPERS | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C1_PROCEDURE | làm thủ tục chuyển quyền sở hữu cho bên mua | 103:146 | COVERAGE_DEPENDENCY:C1_PROCEDURE→C1_CONDITION; COVERAGE_DEPENDENCY:C1_PROCEDURE→C1_PAPERS | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C1_PAY | bên mua phải trả tiền cho bên bán | 148:181 | COVERAGE_DEPENDENCY:C1_PAY→C1_CONDITION | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C2_DEBT | quyền tài sản là quyền đòi nợ | 197:226 | COVERAGE_DEPENDENCY:C2_JOINT→C2_DEBT; AND_GROUP:C2_DEBT→C2_JOINT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C2_GUARANTEE | bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ | 230:290 | COVERAGE_DEPENDENCY:C2_JOINT→C2_GUARANTEE; AND_GROUP:C2_GUARANTEE→C2_JOINT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C2_JOINT | bên bán phải liên đới chịu trách nhiệm thanh toán | 295:344 | COVERAGE_DEPENDENCY:C2_JOINT→C2_DEBT; COVERAGE_DEPENDENCY:C2_JOINT→C2_GUARANTEE; COVERAGE_DEPENDENCY:C2_JOINT→C2_DUE; COVERAGE_DEPENDENCY:C2_JOINT→C2_NONPAY; AND_GROUP:C2_DEBT→C2_JOINT; AND_GROUP:C2_GUARANTEE→C2_JOINT; AND_GROUP:C2_DUE→C2_JOINT; AND_GROUP:C2_NONPAY→C2_JOINT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C2_DUE | khi đến hạn | 350:361 | COVERAGE_DEPENDENCY:C2_JOINT→C2_DUE; AND_GROUP:C2_DUE→C2_JOINT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C2_NONPAY | người mắc nợ không trả | 365:387 | COVERAGE_DEPENDENCY:C2_JOINT→C2_NONPAY; AND_GROUP:C2_NONPAY→C2_JOINT | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C3_RECEIPT | thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó | 447:523 | OR_GROUP:C3_RECEIPT→C3_REGISTER | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C3_OR | hoặc | 524:528 | COVERAGE_DEPENDENCY:C3_REGISTER→C3_OR | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C3_REGISTER | từ thời điểm đăng ký việc chuyển quyền sở hữu | 529:574 | COVERAGE_DEPENDENCY:C3_REGISTER→C3_OR; COVERAGE_DEPENDENCY:C3_REGISTER→C3_LAW; OR_GROUP:C3_RECEIPT→C3_REGISTER; LEGAL_PRECONDITION:C3_LAW→C3_REGISTER | Confirm span + quan hệ với parent, không tự approve denominator | ______ |
| C3_LAW | nếu pháp luật có quy định | 576:601 | COVERAGE_DEPENDENCY:C3_REGISTER→C3_LAW; LEGAL_PRECONDITION:C3_LAW→C3_REGISTER | Confirm span + quan hệ với parent, không tự approve denominator | ______ |


### 54 originals — các mục thuộc câu hỏi này

| ID | Actual claim text | Intrinsic role proposal | Parent context preserved | Source / spans | 7 dimensions D.2 proposal | Tranh luận / yêu cầu review | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLAIM-CANDIDATE-a2411f333f2ec65da6731069 | Điều 450. Mua bán quyền tài sản | HEADING_CITATION_IDENTITY | Điều 450. Mua bán quyền tài sản | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [0,31) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "LEXICAL_GAP_REQUIRES_REVIEW", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "UNKNOWN", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-cb624ea8d340839ec619b8e5 | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | COMPOUND_CLAIM | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [35,181) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-f2b66bf41ce7e10eab90319c | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | COMPOUND_CLAIM | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [186,387) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-5762f6b837b1913bf7f3e06e | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | COMPOUND_CLAIM | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [392,601) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| CLAIM-CANDIDATE-09f1193e8600502e10ad67e5 | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | COMPOUND_CLAIM | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [392,601) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "PARTIAL"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |


### 55 candidates — các mục thuộc câu hỏi này

| ID | Actual claim text | Intrinsic role proposal | Parent context preserved | Source / spans | 7 dimensions D.2 proposal | Tranh luận / yêu cầu review | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C628C-ATOM-521f3a11aab16b4d7fff5e47 | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua | COMPOUND_CLAIM | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [35,146) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-b90b1b8fac169a802507b0d6 | , bên mua phải trả tiền cho bên bán. | CONTEXT_DEPENDENT_CLAIM | 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [148,181) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-5c7629ec39ac73082d3f5e63 | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | COMPOUND_CLAIM | 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [186,387) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-29fcbfffc2748af329dad628 | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | COMPOUND_CLAIM | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [392,601) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "COMPLETE_BOUNDED_RESTATEMENT", "semantic": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "structural": "COMPLETE"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "NONE_IN_INPUT"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |
| C628C-ATOM-ab4ef37173ab32e571cf9834 | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | COMPOUND_CLAIM | 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định. | DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450 [392,601) | {"completeness": {"claim": "SOURCE_FRAGMENT_ALIGNED", "parent": "PARTIAL", "question": "PARTIAL_STRUCTURAL_ALIGNMENT_REVIEW_REQUIRED", "semantic": "NOT_VERIFIED", "structural": "PARTIAL"}, "contextual_validity": "PARTIALLY_SUPPORTED", "contradiction": "UNKNOWN", "dependency_satisfaction": "REVIEW_REQUIRED_TYPED_COVERAGE_ONLY", "local_claim_correctness": "EXACT_SOURCE_FRAGMENT", "source_relevance": "SUPPORTING_SOURCE", "unsupported_additions": "UNKNOWN"} | Confirm local vs parent vs whole-question; source relevance != support; role unresolved cần adjudicate | ______ |


#### Conclusion case `AUDIT6-15-FULL-SOURCE`

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```


**D.2 proposal:** {"answers_question": "SUPPORTED", "exceptions_preserved": "PRESERVED_BY_WHOLE_INPUT_EQUALITY", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "VERIFIED_BOUNDED_SOURCE_RESTATEMENT", "subjects_preserved": "PRESERVED_BY_WHOLE_INPUT_EQUALITY", "within_source": "SUPPORTED"}

**D.3 content review proposal / tranh luận:** Đối chiếu full answer với mandatory scope của card; D.2 SUPPORTED là bounded assessment, không phải human decision.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

#### Conclusion case `AUDIT6-15-CLAUSE3-ONLY`

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```


**D.2 proposal:** {"answers_question": "PARTIALLY_SUPPORTED", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "PARTIALLY_SUPPORTED"}

**D.3 content review proposal / tranh luận:** Chỉ khoản3 đúng nhưng thiếu khoản1/2; partial ở scope toàn điều.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-clause"></a>
## SCOPE-CLAUSE

**Câu hỏi hiện tại:** Khoản 1 Điều 101 Bộ luật Lao động số 45/2019/QH14 quy định quyền tạm ứng tiền lương và các điều kiện kèm theo như thế nào, theo snapshot?

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-CLAUSE` → `C628C-ANNO-CANDIDATE-SCOPE-CLAUSE`. Original question: Khoản 1 Điều 101 quy định gì theo snapshot?

**Phạm vi pháp lý:** Chỉ khoản1 Điều101.

**Nội dung bắt buộc:** Quyền NLĐ, thỏa thuận hai bên, không tính lãi.

**Điều kiện / ngoại lệ / giới hạn:** Thỏa thuận là condition; khoản2/3 không bắt buộc cho câu hỏi hẹp này.

**Chủ thể / nghĩa vụ:** NLĐ hưởng quyền; hai bên thỏa thuận.

**Quan hệ logic:** Scope=clause1; không buộc full article.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Confirm scope sửa từ C; reject evidence clause3 thay clause1.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

Nguồn nguyên văn dùng chung: [source 2](#source-2).

#### Conclusion case `SCOPE-CLAUSE-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-point"></a>
## SCOPE-POINT

**Câu hỏi hiện tại:** Theo điểm a khoản 4 Điều 2 Quy chế đào tạo trình độ đại học ban hành kèm Thông tư 08/2021/TT-BGDĐT, thời gian theo kế hoạch học tập chuẩn toàn khóa của hình thức chính quy phải đáp ứng yêu cầu gì? Đối chiếu snapshot và phần dẫn khoản 4.

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-POINT` → `C628C-ANNO-CANDIDATE-SCOPE-POINT`. Original question: Điểm được chỉ định trong source reference quy định gì?

**Phạm vi pháp lý:** Điểm a khoản4 Điều2 Quy chế kèm TT08/2021, không phải article của phần thông tư chính.

**Nội dung bắt buộc:** Điểm a và phần dẫn khoản4.

**Điều kiện / ngoại lệ / giới hạn:** Giữ full point a và parent lead-in; correction/temporal relationship chưa hợp nhất.

**Chủ thể / nghĩa vụ:** Các hình thức đào tạo/thời gian theo parent và point; không áp một nhánh cho mọi hình thức.

**Quan hệ logic:** Parent→point context, không tách point khỏi đơn vị thời gian/đối tượng.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Confirm attached-regulation identity, clause4 pointa, parent span và correction context; chưa certify current law.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

<a id="source-4"></a>
### Nguyên văn nguồn 4

`DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-2`; official title: Thông tư số 08/2021/TT-BGDĐT Ban hành Quy chế đào tạo trình độ đại học; raw UTF8 SHA256 `5b95cb8642f7feb32462f97f76e19c6997576d8a49e5fea3ffe8b8bee4802c77`.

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


**Parent lead-in bắt buộc:**

```text
4. Đối với mỗi hình thức đào tạo, chương trình đào tạo cần cung cấp kế hoạch
học tập chuẩn toàn khóa để định hướng cho sinh viên.

```


#### Conclusion case `SCOPE-POINT-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-conditions"></a>
## SCOPE-CONDITIONS

**Câu hỏi hiện tại:** Điều kiện áp dụng nào liên quan đến tình huống chưa được cung cấp?

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-CONDITIONS` → `C628C-ANNO-CANDIDATE-SCOPE-CONDITIONS`. Original question: Điều kiện áp dụng nào liên quan đến tình huống chưa được cung cấp?

**Phạm vi pháp lý:** Chưa có tình huống/phạm vi đủ để lập required set.

**Nội dung bắt buộc:** Hỏi lại thông tin; không tự điền kết luận pháp lý.

**Điều kiện / ngoại lệ / giới hạn:** Chưa xác định case/condition/exception cụ thể.

**Chủ thể / nghĩa vụ:** Chủ thể chưa xác định; không tự chọn NLĐ/NSDLĐ.

**Quan hệ logic:** Không có approved denominator hoặc logical application cho tình huống chưa rõ.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Quyết định giữ làm clarification candidate hay loại khỏi factual gold; không phê duyệt một required set rỗng như đầy đủ.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

Nguồn nguyên văn dùng chung: [source 2](#source-2).

**Clarification proposal chưa duyệt:** Bạn đang hỏi điều kiện của trường hợp nào: tạm ứng theo thỏa thuận, nghỉ nghĩa vụ công dân hay nghỉ hằng năm?

**Abstention proposal:** Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

#### Conclusion case `SCOPE-CONDITIONS-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-exceptions"></a>
## SCOPE-EXCEPTIONS

**Câu hỏi hiện tại:** Những ngoại lệ nào liên quan đến trường hợp chưa rõ phạm vi?

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-EXCEPTIONS` → `C628C-ANNO-CANDIDATE-SCOPE-EXCEPTIONS`. Original question: Những ngoại lệ nào liên quan đến trường hợp chưa rõ phạm vi?

**Phạm vi pháp lý:** Chưa có tình huống/phạm vi đủ để lập required set.

**Nội dung bắt buộc:** Hỏi lại thông tin; không tự điền kết luận pháp lý.

**Điều kiện / ngoại lệ / giới hạn:** Chưa xác định case/condition/exception cụ thể.

**Chủ thể / nghĩa vụ:** Chủ thể chưa xác định; không tự chọn NLĐ/NSDLĐ.

**Quan hệ logic:** Không có approved denominator hoặc logical application cho tình huống chưa rõ.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Quyết định giữ làm clarification candidate hay loại khỏi factual gold; không phê duyệt một required set rỗng như đầy đủ.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

Nguồn nguyên văn dùng chung: [source 2](#source-2).

**Clarification proposal chưa duyệt:** Bạn muốn kiểm tra ngoại lệ của quy tắc tại khoản nào và tình huống nào? Nếu là khoản 2 Điều 101 cần làm rõ trường hợp nghĩa vụ công dân/nhập ngũ.

**Abstention proposal:** Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

#### Conclusion case `SCOPE-EXCEPTIONS-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-rights"></a>
## SCOPE-RIGHTS

**Câu hỏi hiện tại:** Quyền và nghĩa vụ của chủ thể chưa xác định là gì?

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-RIGHTS` → `C628C-ANNO-CANDIDATE-SCOPE-RIGHTS`. Original question: Quyền và nghĩa vụ của chủ thể chưa xác định là gì?

**Phạm vi pháp lý:** Chưa có tình huống/phạm vi đủ để lập required set.

**Nội dung bắt buộc:** Hỏi lại thông tin; không tự điền kết luận pháp lý.

**Điều kiện / ngoại lệ / giới hạn:** Chưa xác định case/condition/exception cụ thể.

**Chủ thể / nghĩa vụ:** Chủ thể chưa xác định; không tự chọn NLĐ/NSDLĐ.

**Quan hệ logic:** Không có approved denominator hoặc logical application cho tình huống chưa rõ.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Quyết định giữ làm clarification candidate hay loại khỏi factual gold; không phê duyệt một required set rỗng như đầy đủ.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

Nguồn nguyên văn dùng chung: [source 2](#source-2).

**Clarification proposal chưa duyệt:** Bạn đang hỏi quyền hoặc nghĩa vụ của người lao động hay người sử dụng lao động, trong trường hợp tạm ứng nào?

**Abstention proposal:** Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

#### Conclusion case `SCOPE-RIGHTS-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-practical"></a>
## SCOPE-PRACTICAL

**Câu hỏi hiện tại:** Áp dụng vào tình huống thực tế chưa đủ dữ kiện như thế nào?

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-PRACTICAL` → `C628C-ANNO-CANDIDATE-SCOPE-PRACTICAL`. Original question: Áp dụng vào tình huống thực tế chưa đủ dữ kiện như thế nào?

**Phạm vi pháp lý:** Chưa có tình huống/phạm vi đủ để lập required set.

**Nội dung bắt buộc:** Hỏi lại thông tin; không tự điền kết luận pháp lý.

**Điều kiện / ngoại lệ / giới hạn:** Chưa xác định case/condition/exception cụ thể.

**Chủ thể / nghĩa vụ:** Chủ thể chưa xác định; không tự chọn NLĐ/NSDLĐ.

**Quan hệ logic:** Không có approved denominator hoặc logical application cho tình huống chưa rõ.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Quyết định giữ làm clarification candidate hay loại khỏi factual gold; không phê duyệt một required set rỗng như đầy đủ.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

Nguồn nguyên văn dùng chung: [source 2](#source-2).

**Clarification proposal chưa duyệt:** Cần làm rõ chủ thể, loại nghỉ việc hoặc thỏa thuận liên quan trước khi áp dụng; hiện chưa có đủ dữ kiện vụ việc.

**Abstention proposal:** Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

#### Conclusion case `SCOPE-PRACTICAL-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

<a id="q-scope-unresolved"></a>
## SCOPE-UNRESOLVED

**Câu hỏi hiện tại:** Tôi cần làm gì trong trường hợp này?

**Annotation lineage:** `ANNO-CANDIDATE-SCOPE-UNRESOLVED` → `C628C-ANNO-CANDIDATE-SCOPE-UNRESOLVED`. Original question: Tôi cần làm gì trong trường hợp này?

**Phạm vi pháp lý:** Chưa có tình huống/phạm vi đủ để lập required set.

**Nội dung bắt buộc:** Hỏi lại thông tin; không tự điền kết luận pháp lý.

**Điều kiện / ngoại lệ / giới hạn:** Chưa xác định case/condition/exception cụ thể.

**Chủ thể / nghĩa vụ:** Chủ thể chưa xác định; không tự chọn NLĐ/NSDLĐ.

**Quan hệ logic:** Không có approved denominator hoặc logical application cho tình huống chưa rõ.

**Đề xuất / điểm tranh luận / quyết định cần xác nhận:** Quyết định giữ làm clarification candidate hay loại khỏi factual gold; không phê duyệt một required set rỗng như đầy đủ.

**Human decision:** ______; reviewer/time/scope/rationale: ______.

**Nguồn:** chưa xác định; không tự gán văn bản.

**Clarification proposal chưa duyệt:** Bạn cần cung cấp tình huống, lĩnh vực và văn bản hoặc Điều/Khoản muốn tra cứu để xác định nguồn phù hợp.

**Abstention proposal:** Chưa đủ thông tin để đưa ra kết luận áp dụng hoặc xác lập tập căn cứ bắt buộc.

#### Conclusion case `SCOPE-UNRESOLVED-NO-GOLD`

```text
[Không có answer input; không tự tạo reference answer]
```


**D.2 proposal:** {"answers_question": "UNKNOWN", "exceptions_preserved": "UNKNOWN", "no_unverified_current_law_assertion": "NOT_CERTIFIED_CURRENT_LAW", "obligations_complete": "NOT_VERIFIED", "subjects_preserved": "UNKNOWN", "within_source": "UNKNOWN"}

**D.3 content review proposal / tranh luận:** Không có answer; chưa có semantic assessment để duyệt.

**Human decision / scope / rationale:** ______. Regression fixture không tự trở thành SFT hoặc independent benchmark.

## Tám pilot drafts — official answer vẫn null

Các pilot cần reference answer/rubric do reviewer độc lập xác nhận. A/IDENTIFY ở đây là đề xuất, chưa được chọn. Source record closure khác evidence span closure; parent/source có thể chứa nhiều nội dung không cần hỏi.

### PILOT628C-ARTICLE_FULL

**Question:** Theo Điều 2 Nghị định 97/2023/NĐ-CP trong snapshot, quy định nào bị bãi bỏ?

**Scope / mandatory:** D.2: resolve target document from authenticated full snapshot context; reserve necessary derivative source scope or classify as seen-reference evaluation. Do not silently consolidate amendment.

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Select IDENTIFY; confirm target document identity from full local ND97 context; no target-content explanation.

**Required source IDs proposal:** `DOC::ND_97_2023_ND_CP::ART-2`, `DOC::ND_97_2023_ND_CP::ART-1`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. IDENTIFY cần document identity context; không tự giải thích nội dung bị bãi bỏ.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-5"></a>
#### Nguyên văn nguồn 5

`DOC::ND_97_2023_ND_CP::ART-2`; raw UTF8 SHA256 `10b4723fef6d79a681343583bc850fd7eaa00ae1698ac26aa7ce26364deae66a`.

```text
Điều 2. Bãi bỏ quy định sau
Bãi bỏ khoản 3 Điều 31.
```


<a id="source-6"></a>
#### Nguyên văn nguồn 6

`DOC::ND_97_2023_ND_CP::ART-1`; raw UTF8 SHA256 `3a3c19ca75653867c0cf1b8b1b7278e9a4630877fd365af0d5b88bd8ef8ed561`.

```text
Điều 1. Sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo (sau đây gọi tắt là Nghị định số 81/2021/NĐ-CP) như sau:
1. Sửa đổi khoản 3 Điều 9 như sau: "3. Học phí từ năm học 2023 - 2024: a) Đối với cơ sở giáo dục chưa tự bảo đảm chi thường xuyên: Giữ ổn định mức thu học phí từ năm học 2023 - 2024 bằng mức thu học phí của năm học 2021 - 2022 do Hội đồng nhân dân tỉnh đã ban hành áp dụng tại địa phương. b) Đối với cơ sở giáo dục tự bảo đảm chi thường xuyên, cơ sở giáo dục tự bảo đảm chi thường xuyên và chi đầu tư: Cơ sở giáo dục xây dựng mức thu học phí trên cơ sở định mức kinh tế - kỹ thuật, định mức chi phí, trình Ủy ban nhân dân để đề nghị Hội đồng nhân dân cấp tỉnh xem xét phê duyệt".
2. Sửa đổi, bổ sung khoản 1, khoản 2 Điều 10 như sau:
a) Sửa đổi, bổ sung khoản 1 như sau: "1. Mức trần học phí năm học 2021 - 2022 và năm học 2022 - 2023 như sau: a) Mức trần học phí đối với các chương trình đào tạo trình độ cao đẳng, trung cấp tại các cơ sở giáo dục nghề nghiệp công lập chưa tự bảo đảm chi thường xuyên và chi đầu tư như sau: Đơn vị: nghìn đồng/học sinh, sinh viên/tháng TT Nhóm ngành, nghề đào tạo Năm học 2021 - 2022 và năm học 2022 - 2023 1 Khoa học xã hội nhân văn, nghệ thuật, giáo dục và đào tạo, báo chí, thông tin và kinh doanh, quản lý 1.1 Khoa học xã hội nhân văn, giáo dục và đào tạo, báo chí, thông tin và kinh doanh, quản lý 780 1.2 Nghệ thuật 940 2 Khoa học, pháp luật và toán 940 3 Kỹ thuật và công nghệ thông tin 940 4 Sản xuất, chế biến và xây dựng 940 5 Nông, lâm, ngư nghiệp và thú y 780 6 Sức khỏe 1.140 7 Dịch vụ, du lịch và môi trường 940 8 An ninh, quốc phòng 940 b) Mức trần học phí đối với các chương trình đào tạo trình độ cao đẳng, trung cấp tại các cơ sở giáo dục nghề nghiệp công lập tự bảo đảm chi thường xuyên và chi đầu tư như sau: Đơn vị: nghìn đồng/học sinh, sinh viên/tháng TT Nhóm ngành, nghề đào tạo Năm học 2021 - 2022 và năm học 2022 - 2023 1 Khoa học xã hội nhân văn, nghệ thuật, giáo dục và đào tạo, báo chí, thông tin và kinh doanh, quản lý 1.1 Khoa học xã hội nhân văn, giáo dục và đào tạo, báo chí, thông tin và kinh doanh, quản lý 1.640 1.2 Nghệ thuật 1.920 2 Khoa học, pháp luật và toán 1.920 3 Kỹ thuật và công nghệ thông tin 1.920 4 Sản xuất, chế biến và xây dựng 1.920 5 Nông, lâm, ngư nghiệp và thú y 1.640 6 Sức khỏe 4.040 7 Dịch vụ, du lịch và môi trường 1.920 8 An ninh, quốc phòng 1.920 b) Sửa đổi, bổ sung tiêu đề khoản 2 và điểm a khoản 2 như sau: "2. Mức trần học phí từ năm học 2023 - 2024 đến năm học 2026 - 2027 như sau:
a) Đối với cơ sở giáo dục nghề nghiệp công lập chưa tự bảo đảm chi thường xuyên: Đơn vị: Nghìn đồng/học sinh, sinh viên/tháng TT Nhóm ngành, nghề đào tạo Năm học 2023 - 2024 Năm học 2024 - 2025 Năm học 2025 - 2026 Năm học 2026 - 2027 1 Khoa học xã hội nhân văn, nghệ thuật, giáo dục và đào tạo, báo chí, thông tin và kinh doanh, quản lý
1. 248
1. 328
1. 360
1. 600 2 Khoa học, pháp luật và toán
1. 326
1. 411
1. 445
1. 700 3 Kỹ thuật và công nghệ thông tin
1. 870
1. 992
2. 040
2. 400 4 Sản xuất, chế biến và xây dựng
1. 794
1. 909
1. 955
2. 300 5 Nông, lâm, ngư nghiệp và thú y
1. 287
1. 370
1. 400
1. 650 6 Sức khỏe
2. 184
2. 324
2. 380
2. 800 7 Dịch vụ, du lịch và môi trường
1. 560
1. 660
1. 700
2. 000 8 An ninh, quốc phòng
1. 716
1. 820
1. 870
2. 200
3. Sửa đổi, bổ sung khoản 1, khoản 2 Điều 11 như sau:
a) Sửa đổi, bổ sung khoản 1 như sau: "1. Mức trần học phí năm học 2021 - 2022 và năm học 2022 - 2023: Mức trần học phí năm học 2021 - 2022 và năm học 2022 - 2023 đối với các ngành đào tạo của các cơ sở giáo dục đại học công lập được áp dụng bằng mức trần học phí của các cơ sở giáo dục đại học công lập do Nhà nước quy định áp dụng cho năm học 2020 - 2021, mức cụ thể như sau: a) Mức trần học phí đối với các khối ngành đào tạo trình độ đại học tại các cơ sở giáo dục đại học công lập chưa tự bảo đảm chi thường xuyên và chi đầu tư như sau: Đơn vị: nghìn đồng/sinh viên/tháng Khối ngành Năm học 2021 - 2022 và năm học 2022 - 2023 Khối ngành I: Khoa học giáo dục và đào tạo giáo viên 980 Khối ngành II: Nghệ thuật 1.170 Khối ngành III: Kinh doanh và quản lý, pháp luật 980 Khối ngành IV: Khoa học sự sống, khoa học tự nhiên 1.170 Khối ngành V: Toán, thống kê máy tính, công nghệ thông tin, công nghệ kỹ thuật, kỹ thuật, sản xuất và chế biến, kiến trúc và xây dựng, nông lâm nghiệp và thủy sản, thú y 1.170 Khối ngành VI.1: Các khối ngành sức khỏe khác 1.430 Khối ngành VI.2: Y dược 1.430 Khối ngành VII: Nhân văn, khoa học xã hội và hành vi, báo chí và thông tin, dịch vụ xã hội, du lịch, khách sạn, thể dục thể thao, dịch vụ vận tải, môi trường và bảo vệ môi trường 980 b) Mức trần học phí đối với các khối ngành đào tạo trình độ đại học tại các cơ sở giáo dục đại học công lập tự bảo đảm chi thường xuyên và chi đầu tư như sau: Đơn vị: nghìn đồng/sinh viên/tháng Khối ngành Năm học 2021 - 2022 và năm học 2022 - 2023 Khối ngành I: Khoa học giáo dục và đào tạo giáo viên 2.050 Khối ngành II: Nghệ thuật 2.400 Khối ngành III: Kinh doanh và quản lý, pháp luật 2.050 Khối ngành IV: Khoa học sự sống, khoa học tự nhiên 2.400 Khối ngành V: Toán, thống kê máy tính, công nghệ thông tin, công nghệ kỹ thuật, kỹ thuật, sản xuất và chế biến, kiến trúc và xây dựng, nông lâm nghiệp và thủy sản, thú y 2.400 Khối ngành VI.1: Các khối ngành sức khỏe khác 5.050 Khối ngành VI.2: Y dược 5.050 Khối ngành VII: Nhân văn, khoa học xã hội và hành vi, báo chí và thông tin, dịch vụ xã hội, du lịch, khách sạn, thể dục thể thao, dịch vụ vận tải, môi trường và bảo vệ môi trường 2.050 b) Sửa đổi, bổ sung tiêu đề khoản 2 và điểm a khoản 2 như sau: "2. Học phí từ năm học 2023 - 2024 đến năm học 2026 - 2027 như sau:
a) Mức trần học phí đối với cơ sở giáo dục đại học công lập chưa tự bảo đảm chi thường xuyên như sau: Đơn vị: nghìn đồng/học sinh/tháng Khối ngành Năm học 2023 - 2024 Năm học 2024 - 2025 Năm học 2025 - 2026 Năm học 2026 - 2027 Khối ngành I: Khoa học giáo dục và đào tạo giáo viên
1. 250
1. 410
1. 590
1. 790 Khối ngành II: Nghệ thuật
1. 200
1. 350
1. 520
1. 710 Khối ngành III: Kinh doanh và quản lý, pháp luật
1. 250
1. 410
1. 590
1. 790 Khối ngành IV: Khoa học sự sống, khoa học tự nhiên
1. 350
1. 520
1. 710
1. 930 Khối ngành V: Toán, thống kê máy tính, công nghệ thông tin, công nghệ kỹ thuật, kỹ thuật, sản xuất và chế biến, kiến trúc và xây dựng, nông lâm nghiệp và thủy sản, thú y
1. 450
1. 640
1. 850
2. 090 Khối ngành VI.1: Các khối ngành sức khỏe khác
1. 850
2. 090
2. 360
2. 660 Khối ngành VI.2: Y dược
2. 450
2. 760
3. 110
3. 500 Khối ngành VII: Nhân văn, khoa học xã hội và hành vi, báo chí và thông tin, dịch vụ xã hội, du lịch, khách sạn, thể dục thể thao, dịch vụ vận tải, môi trường và bảo vệ môi trường
1. 200
1. 500
1. 690
1. 910
4. Sửa đổi tiêu đề khoản 2 Điều 28 và sửa đổi, bổ sung điểm a khoản 2 Điều 28 như sau: "2. Mức trần giá dịch vụ giáo dục mầm non, giáo dục phổ thông năm học 2022 - 2023 như sau:a) Cơ sở giáo dục mầm non, giáo dục phổ thông chưa tự bảo đảm chi thường xuyên: Tối đa bằng mức trần học phí quy định tại điểm a khoản 2 Điều 9 Nghị định này."
5. Bổ sung khoản 3 Điều 28 như sau: "3. Mức trần giá dịch vụ giáo dục mầm non, giáo dục phổ thông từ năm học 2023 - 2024 như sau: a) Cơ sở giáo dục mầm non, giáo dục phổ thông chưa tự bảo đảm chi thường xuyên: Tối đa bằng mức học phí quy định tại điểm a khoản 3 Điều 9 Nghị định này. b) Cơ sở giáo dục mầm non, giáo dục phổ thông tự bảo đảm chi thường xuyên và cơ sở giáo dục mầm non, giáo dục phổ thông tự bảo đảm chi thường xuyên và chi đầu tư: Tối đa bằng mức học phí quy định tại điểm b khoản 3 Điều 9 Nghị định này".
6. Sửa đổi, bổ sung khoản 1 và tiêu đề khoản 2 Điều 29 như sau:
a) Sửa đổi, bổ sung khoản 1 như sau: "1. Mức trần giá dịch vụ giáo dục đại học năm học 2021 - 2022 và năm học 2022 - 2023: Tối đa bằng mức học phí quy định tại khoản 1 Điều 11 Nghị định này."
b) Sửa đổi, bổ sung tiêu đề khoản 2 như sau: "2. Mức trần giá dịch vụ giáo dục đại học từ năm học 2023 - 2024 như sau:"
7. Sửa đổi bổ sung khoản 1 và tiêu đề khoản 2 Điều 30 như sau:
a) Sửa đổi, bổ sung khoản 1 như sau: "1. Mức trần giá dịch vụ giáo dục nghề nghiệp năm học 2021 - 2022 và năm học 2022 - 2023: Tối đa bằng mức học phí quy định tại khoản 1 Điều 10 Nghị định này."
b) Sửa đổi, bổ sung tiêu đề khoản 2 như sau: "2. Mức trần giá dịch vụ giáo dục nghề nghiệp từ năm học 2023 - 2024 như sau:"
```


**Review-only identity/EXPLAIN context; không tự đưa vào IDENTIFY required closure:** `DOC::ND_81_2021_ND_CP::CHAP-VI::ART-31`

```text
Điều 31. Tổ chức thực hiện
1. Bộ trưởng Bộ Giáo dục và Đào tạo, Bộ trưởng Bộ Lao động - Thương binh và Xã hội theo thẩm quyền chủ trì, phối hợp với các bộ, ngành liên quan hướng dẫn tổ chức thực hiện Nghị định này.
2. Ủy ban nhân dân cấp tỉnh xây dựng và trình Hội đồng nhân dân cấp tỉnh tiêu chí xác định địa bàn không đủ trường công lập tại địa phương.
3. Căn cứ điều kiện kinh tế - xã hội của cả nước và các chỉ số lạm phát, tốc độ tăng trưởng kinh tế hằng năm, Hội đồng nhân dân cấp tỉnh quyết định khung và mức tăng học phí hằng năm không quá 7,5%/năm từ năm học 2023 - 2024; cơ sở giáo dục nghề nghiệp và cơ sở giáo dục đại học công lập xác định mức học phí tương ứng với mức độ tự chủ tài chính và kiểm định chất lượng theo quy định tại khoản 2 Điều 10 và khoản 2 Điều 11, mức tăng học phí không quá 12,5%/năm từ năm học 2026 - 2027.
Cơ chế thu, quản lý học phí đối với các cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; nguyên tắc, phương pháp xác định giá dịch vụ trong lĩnh vực giáo dục, đào tạo tiếp tục thực hiện theo quy định tại Nghị định này.
4. Trường hợp cơ quan giải quyết thủ tục hành chính khai thác cơ sở dữ liệu dân cư và cơ sở dữ liệu có đầy đủ thông tin, hồ sơ theo yêu cầu của Nghị định này thì học sinh, sinh viên không phải nộp các giấy tờ có liên quan để hưởng chính sách miễn giảm học phí, hỗ trợ chi phí học tập, hỗ trợ đóng học phí.
```


**Review-only identity/EXPLAIN context; không tự đưa vào IDENTIFY required closure:** `DOC::ND_97_2023_ND_CP::ART-3`

```text
Điều 3. Điều khoản thi hành
1. Nghị định này có hiệu lực kể từ ngày ký ban hành.
2. Điều khoản chuyển tiếp:
a) Đối với cơ sở giáo dục mầm non, giáo dục phổ thông công lập Trường hợp Hội đồng nhân dân các tỉnh và các cơ sở giáo dục đã ban hành khung học phí hoặc mức thu học phí năm học 2023 - 2024 theo quy định tại Nghị định số 81/2021/NĐ-CP với mức học phí tăng so với năm học 2021 - 2022 thì ngân sách địa phương đảm bảo phần chênh lệch tăng thêm so với số thu học phí năm học 2021 - 2022. Mức hỗ trợ cho từng cơ sở giáo dục do địa phương xem xét quyết định. Trường hợp Hội đồng nhân dân các tỉnh và các cơ sở giáo dục đã ban hành khung học phí hoặc mức thu học phí năm học 2023 - 2024 theo quy định tại Nghị định số 81/2021/NĐ-CP với mức học phí tăng so với năm học 2021 - 2022 nhưng ngân sách địa phương không đảm bảo phần chênh lệch tăng thêm so với mức thu học phí năm học 2021 - 2022 thì phải thực hiện điều chỉnh theo quy định của Nghị định này.
b) Đối với cơ sở giáo dục nghề nghiệp, giáo dục đại học công lập Các cơ sở giáo dục nghề nghiệp, giáo dục đại học công lập đã ban hành mức thu học phí năm học 2023 - 2024 theo quy định tại Nghị định số 81/2021/NĐ-CP thực hiện rà soát, điều chỉnh theo quy định của Nghị định này.
c) Đối với các cơ sở giáo dục đã được phê duyệt phương án tự chủ tài chính theo quy định tại Nghị định số 60/2021/NĐ-CP ngày 21 tháng 6 năm 2021 của Chính phủ quy định cơ chế tự chủ tài chính của đơn vị sự nghiệp công lập được tiếp tục thực hiện cơ chế thu học phí tương ứng với mức độ tự chủ tài chính đã phê duyệt. Trường hợp việc thực hiện thu học phí theo quy định tại Nghị định này dẫn đến có biến động về nguồn thu làm thay đổi mức độ tự chủ tài chính đã được phê duyệt, các cơ sở giáo dục có trách nhiệm rà soát lại các khoản thu, chi, báo cáo cơ quan quản lý cấp trên rà soát, chịu trách nhiệm thẩm định để phê duyệt lại phương án tự chủ tài chính cho thời gian còn lại của thời kỳ ổn định theo quy định tại Nghị định số 60/2021/NĐ-CP.
3. Bộ trưởng, Thủ trưởng cơ quan ngang Bộ, Thủ trưởng cơ quan thuộc Chính phủ, Chủ tịch Ủy ban nhân dân tỉnh, thành phố trực thuộc Trung ương và các cơ quan liên quan chịu trách nhiệm thi hành Nghị định này.
```


### PILOT628C-CLAUSE_SPECIFIC

**Question:** Theo khoản 1 Điều 57 Nghị định 12/2022/NĐ-CP, những người có thẩm quyền nào có thể giao quyền xử phạt vi phạm hành chính cho cấp phó?

**Scope / mandatory:** Article49 clauses2/3 only, subject lead-ins elsewhere

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Select A; confirm scoped49 clauses2/3 and office-holder lead-ins; reviewed multi-source reference answer.

**Required source IDs proposal:** `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-57`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-48`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-49`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-50`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-51`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-52`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-53`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-54`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-55`, `DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-56`

**Evaluation stratum:** MIXED_DIRECT_UNSEEN_REFERENCE_SEEN_V1_TRAIN_MULTI_SOURCE

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Ưu tiên A để đo multi-source reasoning; dependency đã thấy train, không unseen benchmark.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-7"></a>
#### Nguyên văn nguồn 7

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-57`; raw UTF8 SHA256 `d01ba60aaf750aa9a7e1bae71bf5bc90476780163444702ba04673225b73c299`.

```text
Điều 57. Giao quyền xử phạt
1. Người có thẩm quyền xử phạt quy định tại Điều 48; khoản 2, 3 Điều 49; các điều 50, 51, 52, 53, 54, 55 và 56 Nghị định này có thể giao cho cấp phó thực hiện thẩm quyền xử phạt vi phạm hành chính.
2. Việc giao quyền xử phạt quy định tại khoản 1 Điều này được thực hiện theo quy định của pháp luật hiện hành.
```


<a id="source-8"></a>
#### Nguyên văn nguồn 8

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-48`; raw UTF8 SHA256 `7b87f01bf6bc135245e17dde880489c50deea853b372c012875e71b581ffc693`.

```text
Điều 48. Thẩm quyền xử phạt của Chủ tịch Ủy ban nhân dân
1. Chủ tịch Ủy ban nhân dân cấp xã có quyền phạt cảnh cáo hoặc phạt tiền đến 5.000.000 đồng đối với các hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương II, Chương III và Chương IV Nghị định này.
2. Chủ tịch Ủy ban nhân dân cấp huyện có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 37.500.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội quy định tại Chương II, Chương III Nghị định này, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Phạt tiền đến 50.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này;
d) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, Chương III và Chương IV, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II, Chương III, Chương IV Nghị định này.
3. Chủ tịch Ủy ban nhân dân cấp tỉnh có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội quy định tại Chương II, Chương III Nghị định này, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Phạt tiền đến 100.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này;
d) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, Chương III và Chương IV, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II, Chương III và Chương IV Nghị định này.
```


<a id="source-9"></a>
#### Nguyên văn nguồn 9

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-49`; raw UTF8 SHA256 `892cac5b87e2e71a747353454eadeffe4ebbbf92f8af9db447819e2357438009`.

```text
Điều 49. Thẩm quyền xử phạt của Thanh tra lao động
1. Thanh tra viên lao động, người được giao nhiệm vụ thực hiện nhiệm vụ thanh tra chuyên ngành đang thi hành công vụ có quyền phạt cảnh cáo hoặc phạt tiền đến 500.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương II, Chương III và Chương IV Nghị định này.
2. Chánh Thanh tra Sở Lao động - Thương binh và Xã hội có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 37.500.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội quy định tại Chương II, Chương III Nghị định này, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Phạt tiền đến 50.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này;
d) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, Chương III và Chương IV, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II, Chương III và Chương IV Nghị định này.
3. Chánh thanh tra Bộ Lao động - Thương binh và Xã hội có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội quy định tại Chương II, Chương III Nghị định này, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Phạt tiền đến 100.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này;
d) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, Chương III và Chương IV, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II, Chương III và Chương IV Nghị định này.
4. Trưởng đoàn thanh tra lao động cấp Bộ có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 52.500.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội quy định tại Chương II, Chương III Nghị định này, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Phạt tiền đến 70.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này;
d) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, Chương III và Chương IV, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II, Chương III và Chương IV Nghị định này.
5. Trưởng đoàn thanh tra lao động cấp Sở, trưởng đoàn thanh tra chuyên ngành của cơ quan quản lý nhà nước được giao thực hiện chức năng thanh tra chuyên ngành về lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 37.500.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội quy định tại Chương II, Chương III Nghị định này, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Phạt tiền đến 50.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này;
d) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, Chương III và Chương IV, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
đ) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II, Chương III và Chương IV Nghị định này.
```


<a id="source-10"></a>
#### Nguyên văn nguồn 10

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-50`; raw UTF8 SHA256 `b599448fdb02cc1427201b38c7544dcb12a392b3780fcaa13ef06300c50f58ca`.

```text
Điều 50. Thẩm quyền xử phạt của Cục trưởng Cục quản lý lao động ngoài nước
Cục trưởng Cục quản lý lao động ngoài nước có quyền:
1. Phạt tiền đến 100.000.000 đồng đối với hành vi vi phạm hành chính trong lĩnh vực người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng quy định tại Chương IV Nghị định này.
2. Áp dụng hình thức xử phạt bổ sung quy định tại Chương IV Nghị định này.
3. Áp dụng biện pháp khắc phục hậu quả quy định tại Chương IV Nghị định này.
```


<a id="source-11"></a>
#### Nguyên văn nguồn 11

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-51`; raw UTF8 SHA256 `fc423b7d5a358d793a309a5b68d91cacb76e49f30fdc6f565c0d6d96efaff6af`.

```text
Điều 51. Thẩm quyền xử phạt của Cục trưởng Cục An toàn lao động
Cục trưởng Cục An toàn lao động có quyền:
1. Phạt tiền đến 75.000.000 đồng đối với các hành vi vi phạm hành chính quy định tại các Điều 18, 20, 21, 22, 23, 24, 25, 26, 27, điểm b khoản 7 Điều 39, khoản 8 Điều 39 Nghị định này.
2. Áp dụng hình thức xử phạt bổ sung quy định tại các Điều 25, 26, 27 và khoản 9 Điều 39 Nghị định này.
3. Áp dụng biện pháp khắc phục hậu quả quy định tại các Điều 22, 23, 25, 26, 27, khoản 10 Điều 39 Nghị định này.
```


<a id="source-12"></a>
#### Nguyên văn nguồn 12

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-52`; raw UTF8 SHA256 `eea8b53cc6f385ca2bc7c3fa5741b8cf74f30a9aa172eadbf8c19323b3d59c33`.

```text
Điều 52. Thẩm quyền xử phạt của cơ quan Bảo hiểm xã hội
1. Giám đốc bảo hiểm xã hội cấp tỉnh có quyền:
a) Phạt tiền đến 37.500.000 đồng đối với các hành vi vi phạm về đóng bảo hiểm xã hội, bảo hiểm thất nghiệp quy định tại các khoản 1, 3, 4, 5, 6, 7 Điều 39, điểm a khoản 1 Điều 40 Nghị định này;
b) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 10 Điều 39, khoản 3 Điều 40 Nghị định này.
2. Tổng Giám đốc Bảo hiểm xã hội Việt Nam có quyền:
a) Phạt tiền đến 75.000.000 đồng đối với các hành vi vi phạm về đóng bảo hiểm xã hội, bảo hiểm thất nghiệp quy định tại khoản 1, 3, 4, 5, 6, 7 Điều 39, điểm a khoản 1 Điều 40 Nghị định này;
b) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 10 Điều 39, khoản 3 Điều 40 Nghị định này.
3. Trưởng đoàn thanh tra chuyên ngành do Tổng Giám đốc Bảo hiểm xã hội Việt Nam thành lập có quyền:
a) Phạt tiền đến 52.500.000 đồng đối với các hành vi vi phạm về đóng bảo hiểm xã hội, bảo hiểm thất nghiệp quy định tại các khoản 1, 3, 4, 5, 6, 7 Điều 39, điểm a khoản 1 Điều 40 Nghị định này;
b) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 10 Điều 39, khoản 3 Điều 40 Nghị định này.
```


<a id="source-13"></a>
#### Nguyên văn nguồn 13

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-53`; raw UTF8 SHA256 `1b928d3bd58aef72a054e29eceb21463ae2fe9e5f356fc8747501e854a17908b`.

```text
Điều 53. Thẩm quyền của Công an nhân dân
1. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất, Trưởng Công an cửa khẩu Cảng hàng không quốc tế, Tiểu đoàn trưởng Tiểu đoàn Cảnh sát cơ động, Thủy đội trưởng có quyền phạt tiền đến 2.500.000 đồng đối với hành vi vi phạm quy định tại điểm d khoản 1 Điều 8 và khoản 2 Điều 34 Nghị định này.
2. Trưởng Công an cấp huyện; Trưởng phòng nghiệp vụ thuộc Cục Cảnh sát quản lý hành chính về trật tự xã hội; Trưởng phòng nghiệp vụ thuộc Cục Quản lý xuất nhập cảnh; Trưởng phòng Công an cấp tỉnh, gồm: Trưởng phòng Cảnh sát quản lý hành chính về trật tự xã hội, Trưởng phòng Cảnh sát điều tra tội phạm về trật tự xã hội, Trưởng phòng Cảnh sát điều tra tội phạm về tham nhũng, kinh tế, buôn lậu, Trưởng phòng Quản lý xuất nhập cảnh có quyền phạt tiền đến 15.000.000 đồng đối với các hành vi vi phạm quy định tại điểm d khoản 1 Điều 8 và khoản 2 Điều 34 Nghị định này.
3. Giám đốc Công an cấp tỉnh có quyền:
a) Phạt tiền đến 37.500.000 đồng đối với các hành vi vi phạm quy định tại điểm d khoản 1 Điều 8; khoản 3 Điều 11; điểm a khoản 3 Điều 19; điểm đ khoản 3 Điều 21; Điều 31; khoản 3 Điều 32; khoản 2 Điều 34; khoản 3 Điều 35 Nghị định này;
b) Áp dụng hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
c) Áp dụng biện pháp khắc phục hậu quả quy định tại điểm c khoản 4 Điều 19 Nghị định này.
4. Cục trưởng Cục Cảnh sát quản lý hành chính về trật tự xã hội, Cục trưởng Cục Cảnh sát điều tra tội phạm về trật tự xã hội, Cục trưởng Cục Quản lý xuất nhập cảnh có quyền:
a) Phạt tiền đến 75.000.000 đồng đối với các hành vi vi phạm quy định tại điểm b, c, d, đ khoản 5, khoản 6 Điều 7; điểm d khoản 1, khoản 3 Điều 8; khoản 3, điểm a khoản 4 Điều 11; điểm e, g khoản 6 và khoản 7 Điều 13; điểm a khoản 2 Điều 14; điểm a khoản 3 Điều 19; điểm đ khoản 3 Điều 21; điểm c khoản 3 Điều 29; khoản 4 Điều 30; Điều 31; khoản 2 Điều 34; khoản 3 Điều 35; hành vi giả mạo văn bản, tài liệu trong hồ sơ đề nghị cấp Giấy chứng nhận đủ điều kiện hoạt động huấn luyện an toàn, vệ sinh lao động, hành vi giả mạo Giấy chứng nhận đủ điều kiện hoạt động huấn luyện an toàn, vệ sinh lao động quy định tại điểm d khoản 3 và khoản 4 Điều 25; hành vi giả mạo văn bản, tài liệu trong hồ sơ đề nghị cấp Giấy chứng nhận đủ điều kiện hoạt động kiểm định, giả mạo Giấy chứng nhận đủ điều kiện hoạt động kiểm định, giả mạo Chứng chỉ kiểm định viên quy định tại điểm đ khoản 1, khoản 5 và khoản 6 Điều 26 Nghị định này;
b) Phạt tiền đến 100.000.000 đồng đối với các hành vi phạm quy định tại điểm a, b, c, e, g, h khoản 9 Điều 42; điểm a, b, c khoản 8 Điều 43; điểm a, b, c khoản 7 Điều 44; điểm a, c khoản 6 Điều 45; khoản 1, khoản 2 Điều 46; hành vi xúc phạm danh dự, nhân phẩm của người lao động trong hoạt động đưa người lao động Việt Nam đi làm việc ở nước ngoài quy định tại điểm d khoản 9 Điều 42 Nghị định này;
c) Áp dụng hình thức xử phạt bổ sung quy định tại khoản 7 Điều 7; khoản 9 Điều 43; khoản 8 Điều 44; khoản 4 Điều 46 Nghị định này;
d) Áp dụng biện pháp khắc phục hậu quả quy định tại điểm b khoản 8 Điều 7; điểm c khoản 3 Điều 14; điểm c khoản 4 Điều 19; điểm g khoản 14 Điều 42; khoản 5 Điều 46 Nghị định này.
5. Cục trưởng Cục Quản lý xuất nhập cảnh có quyền xử phạt đối với hành vi vi phạm quy định tại khoản 3 Điều 32 và áp dụng hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này.
```


<a id="source-14"></a>
#### Nguyên văn nguồn 14

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-54`; raw UTF8 SHA256 `bbc3c6dbb716433cb53b7543f9b935ab8a205eca1a878c5b6afc46d62f05d9c8`.

```text
Điều 54. Thẩm quyền của Cảnh sát biển
1. Cảnh sát viên Cảnh sát biển đang thi hành công vụ có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 1.500.000 đồng đối với hành vi vi phạm quy định tại Chương II Nghị định này.
2. Tổ trưởng Tổ nghiệp vụ Cảnh sát biển có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 3.750.000 đồng đối với hành vi vi phạm quy định tại Chương II Nghị định này.
3. Đội trưởng Đội nghiệp vụ Cảnh sát biển, Trạm trưởng Trạm Cảnh sát biển có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 7.500.000 đồng đối với hành vi vi phạm quy định tại Chương II Nghị định này;
c) Áp dụng biện pháp khắc phục hậu quả quy định tại điểm a khoản 1 Điều 28 của Luật Xử lý vi phạm hành chính.
4. Hải đội trưởng Hải đội Cảnh sát biển có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 15.000.000 đồng đối với hành vi vi phạm quy định tại Chương II, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II Nghị định này.
5. Hải đoàn trưởng Hải đoàn Cảnh sát biển; Đoàn trưởng Đoàn trinh sát, Đoàn trưởng Đoàn đặc nhiệm phòng chống tội phạm ma túy thuộc Bộ Tư lệnh Cảnh sát biển Việt Nam có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 22.500.000 đồng đối với hành vi vi phạm quy định tại Chương II, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II Nghị định này.
6. Tư lệnh Vùng Cảnh sát biển, Cục trưởng Cục Nghiệp vụ và Pháp luật thuộc Bộ Tư lệnh Cảnh sát biển Việt Nam có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 37.500.000 đồng đối với hành vi vi phạm quy định tại Chương II, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
d) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II Nghị định này.
7. Tư lệnh Cảnh sát biển Việt Nam có quyền:
a) Phạt cảnh cáo;
b) Phạt tiền đến 75.000.000 đồng đối với hành vi vi phạm hành chính quy định tại Chương II, trừ hành vi vi phạm quy định tại khoản 3 Điều 32 Nghị định này;
c) Áp dụng hình thức xử phạt bổ sung quy định tại Chương II, trừ hình thức xử phạt bổ sung quy định tại khoản 5 Điều 32 Nghị định này;
d) Áp dụng biện pháp khắc phục hậu quả quy định tại Chương II Nghị định này.
```


<a id="source-15"></a>
#### Nguyên văn nguồn 15

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-55`; raw UTF8 SHA256 `f5df9d8a639ec8cf373237baf9bf7206227b94766b4f37c90f25ef0447cb8898`.

```text
Điều 55. Thẩm quyền xử phạt của Chỉ huy trưởng Bộ đội biên phòng cấp tỉnh; Hải đoàn trưởng Hải đoàn biên phòng, Cục trưởng Cục Phòng chống ma túy và tội phạm thuộc Bộ Tư lệnh Bộ đội biên phòng
Chỉ huy trưởng Bộ đội biên phòng cấp tỉnh; Hải đoàn trưởng Hải đoàn biên phòng, Cục trưởng Cục Phòng chống ma túy và tội phạm thuộc Bộ Tư lệnh Bộ đội biên phòng có quyền:
1. Phạt tiền đến 100.000.000 đồng đối với hành vi vi phạm quy định tại điểm a khoản 9 Điều 42; điểm a khoản 8 Điều 43; điểm a khoản 7 Điều 44; điểm a khoản 6 Điều 45 Nghị định này;
2. Áp dụng hình thức xử phạt bổ sung quy định tại khoản 9 Điều 43, khoản 8 Điều 44 Nghị định này.
```


<a id="source-16"></a>
#### Nguyên văn nguồn 16

`DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-56`; raw UTF8 SHA256 `a1e4af545c0c32a1e0f0041e5d82a0fd8a6c2454af5771b3ba203d0f21504846`.

```text
Điều 56. Thẩm quyền xử phạt của người đứng đầu cơ quan đại diện ngoại giao, cơ quan lãnh sự, cơ quan khác
Người đứng đầu cơ quan đại diện ngoại giao, cơ quan lãnh sự, cơ quan khác được ủy quyền thực hiện chức năng lãnh sự của nước Cộng hòa xã hội chủ nghĩa Việt Nam ở nước ngoài có quyền:
Phạt tiền đến 100.000.000 đồng đối với hành vi vi phạm quy định tại điểm c khoản 9 Điều 42; điểm c khoản 8 Điều 43; điểm c khoản 7 Điều 44; điểm c khoản 6 Điều 45; khoản 1 Điều 46; điểm b khoản 2 Điều 46 Nghị định này.
```


### PILOT628C-POINT_SPECIFIC

**Question:** Theo điểm a khoản 1 Điều 107 Bộ luật Dân sự 2015, đất đai được xếp vào nhóm tài sản nào?

**Scope / mandatory:** Point a plus parent clause1 lead-in

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Confirm source/rubric/answer with independent reviewer.

**Required source IDs proposal:** `DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-107`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Giữ phạm vi literal/nội dung snapshot, không mở chế tài/định lượng ngoài source.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-17"></a>
#### Nguyên văn nguồn 17

`DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-VII::ART-107`; raw UTF8 SHA256 `8c4c4d551b6de76110145473fb8848a987c71cbca05a306c3dde51da6a61bcc9`.

```text
Điều 107. Bất động sản và động sản
1. Bất động sản bao gồm:
a) Đất đai;
b) Nhà, công trình xây dựng gắn liền với đất đai;
c) Tài sản khác gắn liền với đất đai, nhà, công trình xây dựng;
d) Tài sản khác theo quy định của pháp luật.
2. Động sản là những tài sản không phải là bất động sản.
```


### PILOT628C-MULTI_CLAUSE

**Question:** Theo Điều 5 Nghị định 81/2021/NĐ-CP, việc xác định và điều chỉnh giá dịch vụ giáo dục, đào tạo phải tuân theo những nguyên tắc và giới hạn nào?

**Scope / mandatory:** Direct source + any explicit parent lead-in suffices for literal scope. No detailed sanctions/rates/current-law extension.

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Confirm source/rubric/answer with independent reviewer.

**Required source IDs proposal:** `DOC::ND_81_2021_ND_CP::CHAP-I::ART-5`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Giữ phạm vi literal/nội dung snapshot, không mở chế tài/định lượng ngoài source.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-18"></a>
#### Nguyên văn nguồn 18

`DOC::ND_81_2021_ND_CP::CHAP-I::ART-5`; raw UTF8 SHA256 `d842e973eca29a651d533593b7104046ed98ff234c0e3ec935f6d8296a136e56`.

```text
Điều 5. Nguyên tắc xác định giá dịch vụ trong lĩnh vực giáo dục, đào tạo
1. Giá dịch vụ trong lĩnh vực giáo dục, đào tạo được xác định theo các quy định của pháp luật về giá và quy định của Chính phủ về cơ chế tự chủ tài chính của đơn vị sự nghiệp công lập.
2. Giá dịch vụ trong lĩnh vực giáo dục, đào tạo được điều chỉnh theo lộ trình phù hợp tương xứng với chất lượng dịch vụ giáo dục, đào tạo nhưng tỷ lệ tăng mức giá dịch vụ không quá 15%/năm.
```


### PILOT628C-CONDITIONS

**Question:** Theo Điều 86 Luật Giáo dục 2019, học sinh, sinh viên được hưởng chế độ miễn, giảm giá vé khi sử dụng những dịch vụ nào, và việc hưởng chế độ này theo quy định của ai?

**Scope / mandatory:** Direct source + any explicit parent lead-in suffices for literal scope. No detailed sanctions/rates/current-law extension.

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Confirm source/rubric/answer with independent reviewer.

**Required source IDs proposal:** `DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-86`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Giữ phạm vi literal/nội dung snapshot, không mở chế tài/định lượng ngoài source.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-19"></a>
#### Nguyên văn nguồn 19

`DOC::LUAT_43_2019_QH14::CHAP-V::SEC-2::ART-86`; raw UTF8 SHA256 `e4263a504b664c76e766bee616b9378e2a4747488090043c8f06342ae0217fef`.

```text
Điều 86. Miễn, giảm giá vé dịch vụ công cộng cho học sinh, sinh viên
Học sinh, sinh viên được hưởng chế độ miễn, giảm giá vé khi sử dụng các dịch vụ công cộng về giao thông, giải trí, tham quan viện bảo tàng, di tích lịch sử, công trình văn hóa theo quy định của Chính phủ.
```


### PILOT628C-EXCEPTIONS

**Question:** Theo khoản 3 Điều 5 Nghị định 74/2024/NĐ-CP, các nội dung trả lương đã thỏa thuận có lợi hơn cho người lao động được xử lý thế nào? Trường hợp nào có thể xử lý khác và những chế độ nào người sử dụng lao động không được xóa bỏ hoặc cắt giảm?

**Scope / mandatory:** Direct source + any explicit parent lead-in suffices for literal scope. No detailed sanctions/rates/current-law extension.

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Confirm source/rubric/answer with independent reviewer.

**Required source IDs proposal:** `DOC::ND_74_2024_ND_CP::ART-5`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Giữ phạm vi literal/nội dung snapshot, không mở chế tài/định lượng ngoài source.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-20"></a>
#### Nguyên văn nguồn 20

`DOC::ND_74_2024_ND_CP::ART-5`; raw UTF8 SHA256 `a608fa39aa33a573dfa4064fe86acf8080cd91ceb70c82ca396f0dc29ed0639b`.

```text
Điều 5. Hiệu lực và trách nhiệm thi hành
1. Nghị định này có hiệu lực thi hành từ ngày 01 tháng 7 năm 2024.
2. Nghị định số 38/2022/NĐ-CP ngày 12 tháng 6 năm 2022 của Chính phủ quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động hết hiệu lực kể từ ngày 01 tháng 7 năm 2024.
3. Khi thực hiện mức lương tối thiểu quy định tại Nghị định này, người sử dụng lao động có trách nhiệm rà soát lại các chế độ trả lương trong hợp đồng lao động đã thỏa thuận với người lao động, thoả ước lao động tập thể và các quy chế, quy định của người sử dụng lao động để điều chỉnh, bổ sung cho phù hợp. Đối với các nội dung trả lương đã thỏa thuận, cam kết mà có lợi hơn cho người lao động (như chế độ trả lương cho người lao động làm công việc hoặc chức danh đòi hỏi qua học tập, đào tạo nghề cao hơn ít nhất 7% so với mức lương tối thiểu và chế độ trả lương cho người lao động làm công việc hoặc chức danh có điều kiện lao động nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 5%; công việc hoặc chức danh có điều kiện lao động đặc biệt nặng nhọc, độc hại, nguy hiểm cao hơn ít nhất 7% so với mức lương của công việc hoặc chức danh có độ phức tạp tương đương, làm việc trong điều kiện lao động bình thường) thì tiếp tục được thực hiện, trừ trường hợp các bên có thỏa thuận khác. Người sử dụng lao động không được xoá bỏ hoặc cắt giảm các chế độ tiền lương khi người lao động làm thêm giờ, làm việc vào ban đêm, chế độ bồi dưỡng bằng hiện vật và các chế độ khác theo quy định của pháp luật lao động.
Các Bộ trưởng, Thủ trưởng cơ quan ngang bộ, Thủ trưởng cơ quan thuộc Chính phủ, Chủ tịch Ủy ban nhân dân tỉnh, thành phố trực thuộc trung ương và người sử dụng lao động chịu trách nhiệm thi hành Nghị định này.
```


### PILOT628C-RIGHTS_AND_OBLIGATIONS

**Question:** Theo Điều 132 Bộ luật Lao động 2019, những chủ thể nào có nghĩa vụ tuân thủ pháp luật về an toàn, vệ sinh lao động?

**Scope / mandatory:** Direct source + any explicit parent lead-in suffices for literal scope. No detailed sanctions/rates/current-law extension.

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Confirm source/rubric/answer with independent reviewer.

**Required source IDs proposal:** `DOC::BLLD_45_2019_QH14::CHAP-IX::ART-132`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Giữ phạm vi literal/nội dung snapshot, không mở chế tài/định lượng ngoài source.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-21"></a>
#### Nguyên văn nguồn 21

`DOC::BLLD_45_2019_QH14::CHAP-IX::ART-132`; raw UTF8 SHA256 `e191b23b32bf19c28a7e57a1c020e6bc6c3d23b3150164bbd9a9b63f7a4dbc17`.

```text
Điều 132. Tuân thủ pháp luật về an toàn, vệ sinh lao động
Người sử dụng lao động, người lao động và cơ quan, tổ chức, cá nhân có liên quan đến lao động, sản xuất, kinh doanh phải thực hiện quy định của pháp luật về an toàn, vệ sinh lao động.
```


### PILOT628C-PRACTICAL_APPLICATION

**Question:** Khi xem xét một hành vi vi phạm pháp luật về nhà ở, cần làm rõ những dữ kiện nào trước khi xác định hình thức xử lý và nghĩa vụ bồi thường theo Điều 195 Luật Nhà ở 2023?

**Scope / mandatory:** Direct source + any explicit parent lead-in suffices for literal scope. No detailed sanctions/rates/current-law extension.

**Conditions / exceptions / actors / logic:** lấy đúng nguyên văn nguồn dưới đây; không tự mở sang luật dẫn chiếu hay current law. Restrict to needed facts/types of consequence; no factual case judgment or sanction amount.

**Required source IDs proposal:** `DOC::LUAT_27_2023_QH15::CHAP-XII::ART-195`

**Evaluation stratum:** UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_FACT_IDENTIFICATION

**Proposal / tranh luận:** EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING. Giữ phạm vi literal/nội dung snapshot, không mở chế tài/định lượng ngoài source.

**Official answer:** null. **Human scope/answer/rubric decision:** ______.

<a id="source-22"></a>
#### Nguyên văn nguồn 22

`DOC::LUAT_27_2023_QH15::CHAP-XII::ART-195`; raw UTF8 SHA256 `ff182f9caae3893bf4fe7fba4690e789bd4bf9e02e349f177888fe41519c690c`.

```text
Điều 195. Xử lý vi phạm pháp luật về nhà ở
Tổ chức, cá nhân có hành vi vi phạm pháp luật về nhà ở thì tùy theo tính chất, mức độ vi phạm mà bị xử lý kỷ luật, xử phạt vi phạm hành chính hoặc bị truy cứu trách nhiệm hình sự, nếu gây thiệt hại thì phải bồi thường theo quy định của pháp luật.
```


## Traceability và quyết định

Các claim rows giữ toàn bộ supersedes object trong D.2 JSONL; packet hiển thị actual text, parent, source spans và dimension proposals. Unit SHA/span/exact source text được kiểm trong preflight, số mục được đối chiếu bằng unique IDs. Chưa có decision/receipt nào được tạo. Chọn scope/quality ở checklist trước; không duyệt hàng loạt bằng một câu “tests PASS”.
