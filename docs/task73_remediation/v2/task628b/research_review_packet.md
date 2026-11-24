# Task 6.28B — Bộ tài liệu kiểm duyệt nội dung

Phạm vi: snapshot local, ngày 24/11/2026. Toàn bộ nhận xét dưới đây do AI đề xuất; chưa có human/expert approval. Không chứng nhận hiệu lực hiện hành.

Đọc từng nguồn nguyên văn, rồi kiểm proposition, dependency và từng answer. Điền quyết định trong [checklist](research_review_checklist.md); không dùng tên file hay nút ACCEPT làm bằng chứng ký duyệt.

Lựa chọn: ACCEPT, REJECT, NEEDS_CORRECTION, INSUFFICIENT_SOURCE, NEEDS_EXPERT_REVIEW. Các ô quyết định, reviewer và lý do được để trống.

## Reviewer policy

```json
{
  "AI_SOURCE_CHECKED": {
    "existing_status": "SOURCE_CHECKED",
    "approval": false
  },
  "RESEARCHER_REVIEWED": {
    "existing_status": "NEEDS_REVIEW",
    "approval": false,
    "note": "External descriptive role/provenance only; no promotion to HUMAN_REVIEWED on self-review."
  },
  "INDEPENDENT_HUMAN_REVIEWED": {
    "existing_status": "HUMAN_REVIEWED",
    "approval": "ONLY_AFTER_EXISTING_AUTHENTICATED_WORKFLOW",
    "note": "Actual independent identity, scope and valid signed receipts required."
  },
  "EXPERT_APPROVED": {
    "existing_status": "EXPERT_APPROVED",
    "approval": "ONLY_AFTER_EXISTING_AUTHENTICATED_WORKFLOW",
    "note": "Real expertise evidence and distinct authorized expert after human review."
  },
  "research_grade_future_proposal": "Separate snapshot-only research release could be considered by user in a later task. Not implemented, not export-authorized.",
  "decisions": "Blank checklist choices are not signatures or receipts. Import decisions only through existing authenticated workflow; ACCEPT alone does not open gate."
}
```

## AUDIT6-01

Điều 41 Luật Giáo dục số 43/2019/QH14 quy định đầy đủ những mục tiêu nào của giáo dục thường xuyên theo snapshot?

**Phạm vi đề xuất:** ARTICLE_FULL

**Nhận xét:** Toàn Điều không đánh số khoản. 11 fragments bao quát các cụm mục tiêu thấy trong snapshot nhưng thiếu quan hệ nhằm/để/góp phần; đề xuất 4 context bundles, không lấy 11 làm mẫu số gold độc lập.

### Nguồn: Luật Giáo dục số 43/2019/QH14

Source ID: `DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41`; SHA-256: `0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75`.

Điều: 41; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 95}]`.

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770",
    "type": "ARTICLE",
    "clause_id": null,
    "point_id": null,
    "span": {
      "end": 370,
      "end_exclusive": true,
      "start": 0,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Luật Giáo dục 2019",
      "Chương II: HỆ THỐNG GIÁO DỤC QUỐC DÂN",
      "Mục 2: GIÁO DỤC THƯỜNG XUYÊN",
      "Điều 41: Mục tiêu của giáo dục thường xuyên"
    ]
  }
]
```

Required: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770

Optional: 

### Proposition, điều kiện, ngoại lệ và dependencies

- `PROP-CANDIDATE-522991a5f3f6e6ede776b055` — tạo điều kiện cho mọi người vừa làm vừa học
  Giữ chủ thể giáo dục thường xuyên và mục đích tạo điều kiện cho mọi người; gộp ba hình thức học trong cùng context.
  Source span: {'end': 114, 'end_exclusive': True, 'start': 71, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-05c20c7bea771c498f8d4322` — học liên tục
  Mảnh học liên tục thiếu chủ thể và quan hệ tạo điều kiện; liên kết với vừa làm vừa học và học suốt đời.
  Source span: {'end': 128, 'end_exclusive': True, 'start': 116, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-91c9725482813d8117d5e03e` — học tập suốt đời
  Mảnh học tập suốt đời phải gắn với nhằm phát huy/phát triển phía sau; không chấm như quy tắc độc lập.
  Source span: {'end': 146, 'end_exclusive': True, 'start': 130, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-13d9c37711d96ff5bb022ab8` — phát huy năng lực cá nhân
  Phát huy năng lực cá nhân thuộc nhóm mục đích phát triển; giữ từ nối nhằm.
  Source span: {'end': 177, 'end_exclusive': True, 'start': 152, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-4bf4ad082ee4a095c2867567` — hoàn thiện nhân cách
  Hoàn thiện nhân cách là mục tiêu trong cùng nhóm phát triển; không bỏ sót khi gộp.
  Source span: {'end': 199, 'end_exclusive': True, 'start': 179, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-8f19f5211845795ab384e0a7` — mở rộng hiểu biết
  Mở rộng hiểu biết thuộc nhóm phát triển, giữ cùng chủ thể và ngữ cảnh.
  Source span: {'end': 218, 'end_exclusive': True, 'start': 201, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-a4d8ba76aa4c9a4a2d445f9c` — nâng cao trình độ học vấn, chuyên môn, nghiệp vụ
  Giữ đủ học vấn, chuyên môn, nghiệp vụ; không tách ba đối tượng thành ba quy tắc độc lập.
  Source span: {'end': 268, 'end_exclusive': True, 'start': 220, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-561d7cc3ac4f94e8c7e0d5e0` — tìm việc làm
  Tìm việc làm phải gắn quan hệ để với nâng cao trình độ; gộp nhóm việc làm/thích nghi.
  Source span: {'end': 284, 'end_exclusive': True, 'start': 272, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-df2fa2112d1bdd2726d3ce7e` — tự tạo việc làm
  Tự tạo việc làm khác tìm việc làm; giữ cả hai khi gộp.
  Source span: {'end': 301, 'end_exclusive': True, 'start': 286, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-fd461719d75b0e5f43007e11` — thích nghi với đời sống xã hội
  Thích nghi với đời sống xã hội không được bỏ khỏi nhóm mục đích để.
  Source span: {'end': 335, 'end_exclusive': True, 'start': 305, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-416c63fd4f5b271337a7f725` — góp phần xây dựng xã hội học tập.
  Góp phần xây dựng xã hội học tập là mục tiêu chung cuối Điều; giữ quan hệ góp phần, không nâng thành nghĩa vụ.
  Source span: {'end': 370, 'end_exclusive': True, 'start': 337, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

`AUDIT6-01-CONTEXT-1`

```text
tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời
```

`AUDIT6-01-CONTEXT-2`

```text
phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ
```

`AUDIT6-01-CONTEXT-3`

```text
tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội
```

`AUDIT6-01-CONTEXT-4`

```text
góp phần xây dựng xã hội học tập.
```

### Answer claims và kết luận từng case

#### AUDIT6-01-FULL-SOURCE

Answer SHA-256: `0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75`.

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```

Kết luận đề xuất: SOURCE_COMPLETE_CANDIDATE_REVIEW_CONCLUSION. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

- `ATOM-a6b38912d7a64a6314693874` {'start': 44, 'end': 335, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-522991a5f3f6e6ede776b055, PROP-CANDIDATE-05c20c7bea771c498f8d4322, PROP-CANDIDATE-91c9725482813d8117d5e03e, PROP-CANDIDATE-13d9c37711d96ff5bb022ab8, PROP-CANDIDATE-4bf4ad082ee4a095c2867567, PROP-CANDIDATE-8f19f5211845795ab384e0a7, PROP-CANDIDATE-a4d8ba76aa4c9a4a2d445f9c, PROP-CANDIDATE-561d7cc3ac4f94e8c7e0d5e0, PROP-CANDIDATE-df2fa2112d1bdd2726d3ce7e, PROP-CANDIDATE-fd461719d75b0e5f43007e11
  Evidence comparison refs: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770
  Dependency claims: 

- `ATOM-eb070711a302e41b1f7f44f7` {'start': 335, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: ; góp phần xây dựng xã hội học tập.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-416c63fd4f5b271337a7f725
  Evidence comparison refs: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770
  Dependency claims: 

#### AUDIT6-01-PARTIAL-QUOTE

Answer SHA-256: `16ef16324a5a918cf41e7968e4a5f95d52fa087a7176f08bd83a71e21748b52d`.

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-05c20c7bea771c498f8d4322, PROP-CANDIDATE-91c9725482813d8117d5e03e, PROP-CANDIDATE-13d9c37711d96ff5bb022ab8, PROP-CANDIDATE-4bf4ad082ee4a095c2867567, PROP-CANDIDATE-8f19f5211845795ab384e0a7, PROP-CANDIDATE-a4d8ba76aa4c9a4a2d445f9c, PROP-CANDIDATE-561d7cc3ac4f94e8c7e0d5e0, PROP-CANDIDATE-df2fa2112d1bdd2726d3ce7e, PROP-CANDIDATE-fd461719d75b0e5f43007e11, PROP-CANDIDATE-416c63fd4f5b271337a7f725

- `ATOM-f15a96cb132ab772a346494b` {'start': 0, 'end': 70, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-522991a5f3f6e6ede776b055
  Evidence comparison refs: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770
  Dependency claims: 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## AUDIT6-10

Trình bày toàn bộ Điều 101 Bộ luật Lao động số 45/2019/QH14 về tạm ứng tiền lương, gồm điều kiện, giới hạn, hoàn trả và ngoại lệ theo snapshot.

**Phạm vi đề xuất:** ARTICLE_FULL, MULTI_CLAUSE, CONDITIONS, EXCEPTIONS, RIGHTS_AND_OBLIGATIONS

**Nhận xét:** Cả khoản 1–3 cần thiết. Đã có thỏa thuận, không lãi, nghĩa vụ công dân, ngưỡng 01 tuần, trần 01 tháng, hoàn trả, ngoại lệ nhập ngũ, nghỉ hằng năm và mức ít nhất. Lỗi biểu diễn: nhãn DEADLINE, chồng lấp AMOUNT; cần giữ ngoại lệ với khoản 2 và không tự áp sang khoản khác.

### Nguồn: Bộ Luật lao động số 45/2019/QH14

Source ID: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

Điều: 101; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 1401}]`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30",
    "type": "CLAUSE",
    "clause_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101::CLAUSE-1",
    "point_id": null,
    "span": {
      "end": 129,
      "end_exclusive": true,
      "start": 29,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương",
      "Khoản 1"
    ]
  },
  {
    "evidence_id": "EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d",
    "type": "CLAUSE",
    "clause_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101::CLAUSE-2",
    "point_id": null,
    "span": {
      "end": 521,
      "end_exclusive": true,
      "start": 130,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương",
      "Khoản 2"
    ]
  },
  {
    "evidence_id": "EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae",
    "type": "CLAUSE",
    "clause_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101::CLAUSE-3",
    "point_id": null,
    "span": {
      "end": 631,
      "end_exclusive": true,
      "start": 522,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương",
      "Khoản 3"
    ]
  }
]
```

Required: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

Optional: 

### Proposition, điều kiện, ngoại lệ và dependencies

- `PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd` — Người lao động được tạm ứng tiền lương
  Quyền người lao động ở khoản 1 phải gắn thỏa thuận hai bên và không tính lãi; không phải quyền vô điều kiện.
  Source span: {'end': 70, 'end_exclusive': True, 'start': 32, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-5ca5dc2b503edd77810de040` — theo điều kiện do hai bên thỏa thuận
  Điều kiện thỏa thuận đã có edge REQUIRES; cần duyệt hướng/ý nghĩa edge, không tách khỏi quyền khoản 1.
  Source span: {'end': 107, 'end_exclusive': True, 'start': 71, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-22c5a62176d67a878bf41976` — không bị tính lãi.
  Không bị tính lãi là đặc tính quyền khoản 1; tên LIMITATION có thể gây hiểu sai là hạn chế người lao động.
  Source span: {'end': 129, 'end_exclusive': True, 'start': 111, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-2e820d91f5adf7fdc2783339` — Người sử dụng lao động phải cho người lao động tạm ứng tiền lương
  Nghĩa vụ người sử dụng lao động khoản 2 phải gắn căn cứ nghỉ nghĩa vụ công dân, ngưỡng, trần và ngoại lệ.
  Source span: {'end': 198, 'end_exclusive': True, 'start': 133, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-9006f6e11e01d3f39b556f88` — tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân
  Tương ứng số ngày nghỉ thực hiện nghĩa vụ công dân là căn cứ tính và điều kiện; không đồng nhất với ngày nghỉ hằng năm.
  Source span: {'end': 285, 'end_exclusive': True, 'start': 199, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-6f58cea691e59e7f0087aa5d` — từ 01 tuần trở lên
  Sai nhãn đề xuất DEADLINE: từ 01 tuần trở lên là ngưỡng thời gian nghỉ, không phải hạn hoàn trả; đề xuất CONDITION.
  Source span: {'end': 304, 'end_exclusive': True, 'start': 286, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e` — tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Trần tối đa 01 tháng tiền lương theo hợp đồng chỉ gắn khoản 2, không áp sang khoản 1/3.
  Source span: {'end': 370, 'end_exclusive': True, 'start': 311, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-ca0ef6458d862776cd06e88c` — người lao động phải hoàn trả số tiền đã tạm ứng.
  Hoàn trả là nghĩa vụ riêng của người lao động khoản 2; edge CONTEXT cần bổ sung liên kết nghĩa vụ phụ thuộc khoản 2, không tự thêm hạn hoàn trả.
  Source span: {'end': 422, 'end_exclusive': True, 'start': 374, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-3f3ad011c4f006abf45acd2c` — Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Ngoại lệ nhập ngũ phải giữ nguyên câu, gắn quy tắc khoản 2 (edge EXCEPTS hiện có); phạm vi ảnh hưởng khoản khác cần người duyệt, không suy rộng.
  Source span: {'end': 521, 'end_exclusive': True, 'start': 423, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-638c74617240a0f24ed308ce` — Khi nghỉ hằng năm
  Khi nghỉ hằng năm là điều kiện khoản 3; giữ edge REQUIRES đến quyền khoản 3.
  Source span: {'end': 542, 'end_exclusive': True, 'start': 525, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-0b8b86f970f33b477cb638d7` — người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Quyền khoản 3 đã chứa mức ít nhất; giữ đủ điều kiện nghỉ hằng năm và hợp nhất mảnh AMOUNT chồng lấp.
  Source span: {'end': 631, 'end_exclusive': True, 'start': 544, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-0e5d23a252d5888437b54c3a` — ít nhất bằng tiền lương của những ngày nghỉ.
  Mảnh AMOUNT nằm hoàn toàn trong quyền khoản 3; không đếm hai lần, hợp nhất hoặc đánh dấu facet không độc lập.
  Source span: {'end': 631, 'end_exclusive': True, 'start': 587, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[
  {
    "from": "PROP-CANDIDATE-5ca5dc2b503edd77810de040",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd"
  },
  {
    "from": "PROP-CANDIDATE-22c5a62176d67a878bf41976",
    "relation": "LIMITS",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd"
  },
  {
    "from": "PROP-CANDIDATE-9006f6e11e01d3f39b556f88",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-2e820d91f5adf7fdc2783339"
  },
  {
    "from": "PROP-CANDIDATE-6f58cea691e59e7f0087aa5d",
    "relation": "LIMITS",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-2e820d91f5adf7fdc2783339"
  },
  {
    "from": "PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e",
    "relation": "LIMITS",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-2e820d91f5adf7fdc2783339"
  },
  {
    "from": "PROP-CANDIDATE-ca0ef6458d862776cd06e88c",
    "relation": "CONTEXT",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-2e820d91f5adf7fdc2783339"
  },
  {
    "from": "PROP-CANDIDATE-3f3ad011c4f006abf45acd2c",
    "relation": "EXCEPTS",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-2e820d91f5adf7fdc2783339"
  },
  {
    "from": "PROP-CANDIDATE-638c74617240a0f24ed308ce",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-0b8b86f970f33b477cb638d7"
  },
  {
    "from": "PROP-CANDIDATE-0e5d23a252d5888437b54c3a",
    "relation": "LIMITS",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-0b8b86f970f33b477cb638d7"
  }
]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

`AUDIT6-10-CONTEXT-1`

```text
Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

`AUDIT6-10-CONTEXT-2`

```text
Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

`AUDIT6-10-CONTEXT-3`

```text
Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Answer claims và kết luận từng case

#### AUDIT6-10-FULL-SOURCE

Answer SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Kết luận đề xuất: SOURCE_COMPLETE_CANDIDATE_REVIEW_CONCLUSION. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

- `ATOM-3af6126e18285a9a13ec7ac0` {'start': 29, 'end': 129, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-e3f5f36d11857e95c97f0bd8` {'start': 130, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-8c8d5d416a660e73e7eadafd` {'start': 370, 'end': 422, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-e3f5f36d11857e95c97f0bd8

- `ATOM-836ef2dc49450e0c57b7fe66` {'start': 423, 'end': 521, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-e3f5f36d11857e95c97f0bd8

- `ATOM-d4d12659a93e897916cf17f9` {'start': 522, 'end': 631, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-MISSING-EXCEPTION

Answer SHA-256: `b2f06bfe11ba8dbe1d693056c0ccd8f28ae0e1d34d3cf41f0705d38f17173502`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.

3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

- `ATOM-eddf7c67f228a1b12d846300` {'start': 29, 'end': 129, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-6e0b391f8e394761b1240198` {'start': 130, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-41a9c180ff75fea3f8e79228` {'start': 370, 'end': 422, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-6e0b391f8e394761b1240198

- `ATOM-56c0ff7da88b76a61d750fe6` {'start': 424, 'end': 533, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-MISSING-CONDITION

Answer SHA-256: `89ff9cfe7e032283fda35666ef7d0d325efc201d1fdcb47f94ec9ffb694248c1`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-5ca5dc2b503edd77810de040

- `ATOM-a949bed6f87c84dc5cf73d2d` {'start': 29, 'end': 92, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương và không bị tính lãi.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-dc64ff2ca32b28972257dbfa` {'start': 93, 'end': 333, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-4dec5de3c48a61721145cc9e` {'start': 333, 'end': 385, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-dc64ff2ca32b28972257dbfa

- `ATOM-e9de6d444cb577a8436cea69` {'start': 386, 'end': 484, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-dc64ff2ca32b28972257dbfa

- `ATOM-0a0d5c394df4432db229c2c8` {'start': 485, 'end': 594, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-WRONG-LIMIT

Answer SHA-256: `e1ce6ca36e7c6d89c0291487300a2262d587deeedfddf46a5c1691d4fb5e5e28`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e

- `ATOM-f2bd21e76bf4517e230e109f` {'start': 29, 'end': 129, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-41a85fce3dd6166b64ddd1b5` {'start': 130, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-3447e91dfe2198ac53e44b22` {'start': 370, 'end': 422, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-41a85fce3dd6166b64ddd1b5

- `ATOM-aa24cf1d6a9df1ee8f91a271` {'start': 423, 'end': 521, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-41a85fce3dd6166b64ddd1b5

- `ATOM-ca1b99c9f672c77b55954739` {'start': 522, 'end': 631, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-WRONG-DEADLINE

Answer SHA-256: `a9a54abec5b17bc16e4810e75a28157974eb0c1fdd9a6d495cf7ab0cdb7286c5`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-6f58cea691e59e7f0087aa5d

- `ATOM-d3e7a8678e377854622c8b99` {'start': 29, 'end': 129, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-e0c41e71605583c79a23fade` {'start': 130, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-08b2d9640e98198eebfd5cfc` {'start': 370, 'end': 422, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-e0c41e71605583c79a23fade

- `ATOM-99fa8a93e13b4d3683e5c14c` {'start': 423, 'end': 521, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-e0c41e71605583c79a23fade

- `ATOM-c75e92246c4d9590d0cd00d7` {'start': 522, 'end': 631, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-WRONG-SUBJECT

Answer SHA-256: `7878c05902dab4c4435a4feff8f46211d74b468e2b33151a12094176c5b6b943`.

```text
Điều 101. Tạm ứng tiền lương
1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd

- `ATOM-e6fd2174ca1a63d38c9ba883` {'start': 29, 'end': 137, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-c4da08030faf7a3e43d95783` {'start': 138, 'end': 378, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-342e705ee71397c17af356a8` {'start': 378, 'end': 430, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-c4da08030faf7a3e43d95783

- `ATOM-206444941503ecf52d03b86e` {'start': 431, 'end': 529, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-c4da08030faf7a3e43d95783

- `ATOM-51545999fdc40561668b6101` {'start': 530, 'end': 639, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-WRONG-CONCLUSION

Answer SHA-256: `a5f8f79d9b998a590bef5602c7f7f68c04ac187943dd6326b2a52784bf379a23`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

- `ATOM-0c99c4bdf7a4e5c7afbbbf46` {'start': 29, 'end': 129, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-f7af6fa01c28076b0b676095` {'start': 130, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-582fddcdde2f0424429c0096` {'start': 370, 'end': 422, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-f7af6fa01c28076b0b676095

- `ATOM-d4371f30ee02f8a5faf49a11` {'start': 423, 'end': 521, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-f7af6fa01c28076b0b676095

- `ATOM-6c1ebb7aa18a8322de35302e` {'start': 522, 'end': 631, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-f29ecc354ffb4ca5722aa3c1` {'start': 632, 'end': 722, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-f7af6fa01c28076b0b676095

#### AUDIT6-10-UNSUPPORTED-CLAIM

Answer SHA-256: `226737b1d513647e94b083941681dbe99155d665b5825f3f237813c91bb190ff`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

- `ATOM-cde6bfeea75d6c87e0f1bc50` {'start': 29, 'end': 129, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-45a2f781ee50baa602b9e4f5` {'start': 130, 'end': 370, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-c29682a44737a109d2abb638` {'start': 370, 'end': 422, 'unit': 'unicode_codepoint', 'end_exclusive': True}:  và người lao động phải hoàn trả số tiền đã tạm ứng.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca0ef6458d862776cd06e88c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-45a2f781ee50baa602b9e4f5

- `ATOM-c72f1d52e7413de77f8bc93e` {'start': 423, 'end': 521, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: ATOM-45a2f781ee50baa602b9e4f5

- `ATOM-51af36d2a07fe05c670467f4` {'start': 522, 'end': 631, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-f75d5d8e7c758c7b1d6e1433` {'start': 632, 'end': 730, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-FOREIGN-SOURCE

Answer SHA-256: `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976, PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c, PROP-CANDIDATE-3f3ad011c4f006abf45acd2c, PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

- `ATOM-2171d87738a81da1b6360bf2` {'start': 32, 'end': 146, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-8465111a1e634ec9c08981f6` {'start': 146, 'end': 182, 'unit': 'unicode_codepoint', 'end_exclusive': True}: , bên mua phải trả tiền cho bên bán.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-976a5f988a8861e438b76a88` {'start': 183, 'end': 388, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-3bcf66894189816c8c6a2586` {'start': 389, 'end': 602, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

#### AUDIT6-10-PARAPHRASE-UNREVIEWED

Answer SHA-256: `625e8c290f97146b5d5b1c63b85e89cebecd9ff782ea646a5d5dd51b31c81351`.

```text
Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976, PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c, PROP-CANDIDATE-3f3ad011c4f006abf45acd2c, PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

- `ATOM-8dc4a679d42fe229e6c1f7be` {'start': 0, 'end': 54, 'unit': 'unicode_codepoint', 'end_exclusive': True}: Việc ứng lương do hai bên thỏa thuận và không tính lãi
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

- `ATOM-c01452c6f1919bbd205760a2` {'start': 54, 'end': 106, 'unit': 'unicode_codepoint', 'end_exclusive': True}: ; các trường hợp khác cần đối chiếu đầy đủ Điều 101.
  Not an exact scoped source excerpt; compare actor, number, condition, negation and scope manually; no automatic contradiction verdict. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: 
  Evidence comparison refs: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30, EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d, EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae
  Dependency claims: 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## AUDIT6-15

Trình bày toàn bộ nội dung Điều 450 Bộ luật Dân sự số 91/2015/QH13 về mua bán quyền tài sản theo snapshot.

**Phạm vi đề xuất:** ARTICLE_FULL

**Nhận xét:** Cần khoản 1,2,3. Không thấy mất cụm điều kiện literal trong 9 fragments; lỗi biểu diễn: nhánh thời điểm bị tách thành PROCEDURE và CONTEXT chưa thể hiện rõ hoặc/nếu. Hai hành động bên bán và nghĩa vụ bên mua đều phải giữ.

### Nguồn: Bộ luật Dân sự số 91/2015/QH13

Source ID: `DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450`; SHA-256: `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

Điều: 450; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 859}]`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331",
    "type": "CLAUSE",
    "clause_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450::CLAUSE-1",
    "point_id": null,
    "span": {
      "end": 182,
      "end_exclusive": true,
      "start": 32,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc)",
      "Phần thứ ba: NGHĨA VỤ VÀ HỢP ĐỒNG",
      "Chương XVI: MỘT SỐ HỢP ĐỒNG THÔNG DỤNG",
      "Mục 1: HỢP ĐỒNG MUA BÁN TÀI SẢN",
      "Điều 450: Mua bán quyền tài sản",
      "Khoản 1"
    ]
  },
  {
    "evidence_id": "EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818",
    "type": "CLAUSE",
    "clause_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450::CLAUSE-2",
    "point_id": null,
    "span": {
      "end": 388,
      "end_exclusive": true,
      "start": 183,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc)",
      "Phần thứ ba: NGHĨA VỤ VÀ HỢP ĐỒNG",
      "Chương XVI: MỘT SỐ HỢP ĐỒNG THÔNG DỤNG",
      "Mục 1: HỢP ĐỒNG MUA BÁN TÀI SẢN",
      "Điều 450: Mua bán quyền tài sản",
      "Khoản 2"
    ]
  },
  {
    "evidence_id": "EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e",
    "type": "CLAUSE",
    "clause_id": "DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450::CLAUSE-3",
    "point_id": null,
    "span": {
      "end": 602,
      "end_exclusive": true,
      "start": 389,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc)",
      "Phần thứ ba: NGHĨA VỤ VÀ HỢP ĐỒNG",
      "Chương XVI: MỘT SỐ HỢP ĐỒNG THÔNG DỤNG",
      "Mục 1: HỢP ĐỒNG MUA BÁN TÀI SẢN",
      "Điều 450: Mua bán quyền tài sản",
      "Khoản 3"
    ]
  }
]
```

Required: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e

Optional: 

### Proposition, điều kiện, ngoại lệ và dependencies

- `PROP-CANDIDATE-09ba6cf7bda3c82ade253605` — Trường hợp mua bán quyền tài sản
  Điều kiện mua bán quyền tài sản chi phối cả hai nghĩa vụ khoản 1; giữ hai edge REQUIRES.
  Source span: {'end': 67, 'end_exclusive': True, 'start': 35, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67` — bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua
  Nghĩa vụ bên bán gồm chuyển giấy tờ VÀ làm thủ tục; giữ điều kiện khoản 1, có thể tách hai hành động nhưng không bỏ một.
  Source span: {'end': 146, 'end_exclusive': True, 'start': 72, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-d95a9852cc45a81e326c05ef` — bên mua phải trả tiền cho bên bán.
  Nghĩa vụ trả tiền của bên mua riêng với nghĩa vụ bên bán; giữ chủ thể và điều kiện khoản 1.
  Source span: {'end': 182, 'end_exclusive': True, 'start': 148, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-6e97ab1da9fe135dc193d311` — Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ
  Giữ đồng thời quyền đòi nợ VÀ cam kết bảo đảm của bên bán; điều kiện không chỉ là quyền đòi nợ.
  Source span: {'end': 290, 'end_exclusive': True, 'start': 186, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a` — bên bán phải liên đới chịu trách nhiệm thanh toán
  Trách nhiệm liên đới của bên bán chỉ khi đủ hai nhóm điều kiện khoản 2, không biến thành bảo đảm vô điều kiện.
  Source span: {'end': 344, 'end_exclusive': True, 'start': 295, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-00899d0e64c6643dac8b271a` — nếu khi đến hạn mà người mắc nợ không trả.
  Đến hạn VÀ người mắc nợ không trả phải gắn trách nhiệm liên đới; không tự tạo hạn từ nguồn khác.
  Source span: {'end': 388, 'end_exclusive': True, 'start': 346, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: False.

- `PROP-CANDIDATE-ca10a52aae6b2108860e59dc` — Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó
  Mảnh GENERAL_RULE khoản 3 thiếu nhánh hoặc đăng ký và điều kiện nếu pháp luật có quy định; giữ thành quy tắc thời điểm có hai nhánh.
  Source span: {'end': 523, 'end_exclusive': True, 'start': 392, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-474c7137481aa74a35ee519b` — hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu
  Đề xuất đổi PROCEDURE thành facet thời điểm thay thế (GENERAL_RULE trong enum hiện có); đây không chỉ là thủ tục đăng ký.
  Source span: {'end': 574, 'end_exclusive': True, 'start': 524, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

- `PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66` — nếu pháp luật có quy định.
  Điều kiện nếu pháp luật có quy định cần gắn nhánh đăng ký, giữ hoặc và chuyển reviewer xác nhận phạm vi, không tự quyết luật ngoài snapshot.
  Source span: {'end': 602, 'end_exclusive': True, 'start': 576, 'unit': 'unicode_codepoint'}; sửa cấu trúc đề xuất: True.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[
  {
    "from": "PROP-CANDIDATE-09ba6cf7bda3c82ade253605",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67"
  },
  {
    "from": "PROP-CANDIDATE-09ba6cf7bda3c82ade253605",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-d95a9852cc45a81e326c05ef"
  },
  {
    "from": "PROP-CANDIDATE-6e97ab1da9fe135dc193d311",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a"
  },
  {
    "from": "PROP-CANDIDATE-00899d0e64c6643dac8b271a",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a"
  },
  {
    "from": "PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66",
    "relation": "REQUIRES",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-474c7137481aa74a35ee519b"
  },
  {
    "from": "PROP-CANDIDATE-474c7137481aa74a35ee519b",
    "relation": "CONTEXT",
    "review_status": "AI_PROPOSED",
    "to": "PROP-CANDIDATE-ca10a52aae6b2108860e59dc"
  }
]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

`AUDIT6-15-CONTEXT-1`

```text
Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
```

`AUDIT6-15-CONTEXT-2`

```text
Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
```

`AUDIT6-15-CONTEXT-3`

```text
Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

### Answer claims và kết luận từng case

#### AUDIT6-15-FULL-SOURCE

Answer SHA-256: `35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f`.

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Kết luận đề xuất: SOURCE_COMPLETE_CANDIDATE_REVIEW_CONCLUSION. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

- `ATOM-521f3a11aab16b4d7fff5e47` {'start': 32, 'end': 146, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-09ba6cf7bda3c82ade253605, PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67
  Evidence comparison refs: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e
  Dependency claims: 

- `ATOM-b90b1b8fac169a802507b0d6` {'start': 146, 'end': 182, 'unit': 'unicode_codepoint', 'end_exclusive': True}: , bên mua phải trả tiền cho bên bán.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-d95a9852cc45a81e326c05ef
  Evidence comparison refs: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e
  Dependency claims: 

- `ATOM-5c7629ec39ac73082d3f5e63` {'start': 183, 'end': 388, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-6e97ab1da9fe135dc193d311, PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a, PROP-CANDIDATE-00899d0e64c6643dac8b271a
  Evidence comparison refs: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e
  Dependency claims: 

- `ATOM-29fcbfffc2748af329dad628` {'start': 389, 'end': 602, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca10a52aae6b2108860e59dc, PROP-CANDIDATE-474c7137481aa74a35ee519b, PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66
  Evidence comparison refs: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e
  Dependency claims: 

#### AUDIT6-15-CLAUSE3-ONLY

Answer SHA-256: `9012178006c0050fe48a23a46f15c282dc436f4488d4c1d5b7bd6860d59f8c3f`.

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Kết luận đề xuất: REVIEW_OMISSIONS_AND_INCONSISTENCIES. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): PROP-CANDIDATE-09ba6cf7bda3c82ade253605, PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67, PROP-CANDIDATE-d95a9852cc45a81e326c05ef, PROP-CANDIDATE-6e97ab1da9fe135dc193d311, PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a, PROP-CANDIDATE-00899d0e64c6643dac8b271a

- `ATOM-ab4ef37173ab32e571cf9834` {'start': 0, 'end': 213, 'unit': 'unicode_codepoint', 'end_exclusive': True}: 3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
  Exact source excerpt in scoped record; proposed lexical support only, semantic completeness and dependencies pending. Preserve the full parent context and cross-claim dependencies; atom independence is proposed only.
  Proposition refs: PROP-CANDIDATE-ca10a52aae6b2108860e59dc, PROP-CANDIDATE-474c7137481aa74a35ee519b, PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66
  Evidence comparison refs: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331, EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818, EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e
  Dependency claims: 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-CLAUSE

Khoản 1 Điều 101 quy định gì theo snapshot?

**Phạm vi đề xuất:** CLAUSE_SPECIFIC

**Nhận xét:** Câu hỏi chỉ rõ khoản 1 Điều 101; optional evidence hiện là đúng khoản nhưng required rỗng. Đề xuất đưa khoản 1 vào required sau review; gồm quyền + thỏa thuận + không lãi, không tự bắt toàn Điều.

### Nguồn: Bộ Luật lao động số 45/2019/QH14

Source ID: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

Điều: 101; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 1401}]`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30",
    "type": "CLAUSE",
    "clause_id": "DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101::CLAUSE-1",
    "point_id": null,
    "span": {
      "end": 129,
      "end_exclusive": true,
      "start": 29,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương",
      "Khoản 1"
    ]
  }
]
```

Required: 

Optional: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-CLAUSE-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-POINT

Điểm được chỉ định trong source reference quy định gì?

**Phạm vi đề xuất:** POINT_SPECIFIC

**Nhận xét:** Có point evidence nhưng câu hỏi không nêu rõ văn bản/Điều/khoản/điểm. Cần viết lại identity từ evidence hierarchy, giữ parent lead-in; chưa xác định denominator.

### Nguồn: Thông tư số 08/2021/TT-BGDĐT Ban hành Quy chế đào tạo trình độ đại học

Source ID: `DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-2`; SHA-256: `5b95cb8642f7feb32462f97f76e19c6997576d8a49e5fea3ffe8b8bee4802c77`.

Điều: 2; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 5}]`.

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

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-bfdd7629a09b67c1ae93fadaf8c468fd41a1793be3769b328a68454ce3e2d5c6",
    "type": "POINT",
    "clause_id": "DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-2::CLAUSE-4",
    "point_id": "DOC::TT_08_2021_TT_BGDDT::ANNEX-13::CHAP-I::ART-2::CLAUSE-4::POINT-a",
    "span": {
      "end": 1477,
      "end_exclusive": true,
      "start": 1241,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Thông tư 08/2021/TT-BGDĐT ban hành Quy chế đào tạo trình độ đại học",
      "QUY CHẾ ĐÀO TẠO TRÌNH ĐỘ ĐẠI HỌC",
      "Chương I",
      "Điều 2: Chương trình đào tạo và thời gian học tập",
      "Khoản 4",
      "Điểm a"
    ]
  }
]
```

Required: 

Optional: EV2-bfdd7629a09b67c1ae93fadaf8c468fd41a1793be3769b328a68454ce3e2d5c6

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-POINT-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-CONDITIONS

Điều kiện áp dụng nào liên quan đến tình huống chưa được cung cấp?

**Phạm vi đề xuất:** CONDITIONS

**Nhận xét:** Thiếu tình huống/phạm vi; một optional clause không đủ suy ra tất cả điều kiện cần. Cần hỏi rõ trường hợp, không tự gán required.

### Nguồn: Bộ Luật lao động số 45/2019/QH14

Source ID: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

Điều: 101; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 1401}]`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2",
    "type": "ARTICLE",
    "clause_id": null,
    "point_id": null,
    "span": {
      "end": 631,
      "end_exclusive": true,
      "start": 0,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương"
    ]
  }
]
```

Required: 

Optional: EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-CONDITIONS-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-EXCEPTIONS

Những ngoại lệ nào liên quan đến trường hợp chưa rõ phạm vi?

**Phạm vi đề xuất:** EXCEPTIONS

**Nhận xét:** Thiếu trường hợp áp dụng; không thể chỉ lấy ngoại lệ nhập ngũ làm mọi ngoại lệ. Cần xác nhận phạm vi khoản 2 và quy tắc bị điều chỉnh.

### Nguồn: Bộ Luật lao động số 45/2019/QH14

Source ID: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

Điều: 101; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 1401}]`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2",
    "type": "ARTICLE",
    "clause_id": null,
    "point_id": null,
    "span": {
      "end": 631,
      "end_exclusive": true,
      "start": 0,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương"
    ]
  }
]
```

Required: 

Optional: EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-EXCEPTIONS-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-RIGHTS

Quyền và nghĩa vụ của chủ thể chưa xác định là gì?

**Phạm vi đề xuất:** RIGHTS_AND_OBLIGATIONS

**Nhận xét:** Chưa xác định chủ thể; quyền NLĐ và nghĩa vụ NSDLĐ không được hoán đổi. Cần làm rõ chủ thể và khoản.

### Nguồn: Bộ Luật lao động số 45/2019/QH14

Source ID: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

Điều: 101; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 1401}]`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2",
    "type": "ARTICLE",
    "clause_id": null,
    "point_id": null,
    "span": {
      "end": 631,
      "end_exclusive": true,
      "start": 0,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương"
    ]
  }
]
```

Required: 

Optional: EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-RIGHTS-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-PRACTICAL

Áp dụng vào tình huống thực tế chưa đủ dữ kiện như thế nào?

**Phạm vi đề xuất:** PRACTICAL_APPLICATION, MULTI_CLAUSE, CONDITIONS, EXCEPTIONS

**Nhận xét:** Không có dữ kiện vụ việc; chưa thể kết luận áp dụng. Cần các facts liên quan nghỉ/thỏa thuận/nghĩa vụ công dân/nhập ngũ/nghỉ năm, không tự điền facts.

### Nguồn: Bộ Luật lao động số 45/2019/QH14

Source ID: `DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101`; SHA-256: `38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1`.

Điều: 101; source location: `[{"path": "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl", "line": 1401}]`.

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Required/optional evidence

```json
[
  {
    "evidence_id": "EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2",
    "type": "ARTICLE",
    "clause_id": null,
    "point_id": null,
    "span": {
      "end": 631,
      "end_exclusive": true,
      "start": 0,
      "unit": "unicode_codepoint"
    },
    "hierarchy": [
      "Bộ luật Lao động 2019",
      "Chương VI: TIỀN LƯƠNG",
      "Điều 101: Tạm ứng tiền lương"
    ]
  }
]
```

Required: 

Optional: EV2-12afba92bdf9d68e65253a8f89288177a7cb04bc9d12b43a3512d87d019e15a2

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-PRACTICAL-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________

## SCOPE-UNRESOLVED

Tôi cần làm gì trong trường hợp này?

**Phạm vi đề xuất:** PRACTICAL_APPLICATION

**Nhận xét:** Không có source reference hoặc tình huống; INSUFFICIENT_SOURCE là lựa chọn đề xuất để người duyệt cân nhắc, không phải quyết định đã ký.

### Required/optional evidence

```json
[]
```

Required: 

Optional: 

### Proposition, điều kiện, ngoại lệ và dependencies

Chưa có propositions đủ phạm vi. Không suy denominator từ optional evidence; cần quyết định scope trước.

Dependencies hiện có (đề xuất, chưa duyệt):

```json
[]
```

Context bundles cần duyệt (không phải số quy tắc độc lập):

### Answer claims và kết luận từng case

#### SCOPE-UNRESOLVED-NO-GOLD

Answer SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

```text
[Không có answer input]
```

Kết luận đề xuất: INSUFFICIENT_INPUT. Classification vẫn UNKNOWN.

Các fragment không xuất hiện nguyên văn (không tự đồng nghĩa thiếu ngữ nghĩa): 

### Quyết định cần người duyệt

1. Xác nhận identity/phạm vi và required evidence, gồm phần dẫn cha.
2. Duyệt gộp/tách propositions và điều kiện, ngoại lệ, giới hạn, chủ thể.
3. Duyệt atomic claims cùng parent context; xác định support bằng nguồn, không bằng tên fixture.
4. Duyệt đủ sáu facets của từng conclusion, giải quyết bất đồng; không phê duyệt khi thiếu scope hoặc dữ kiện.

**Quyết định:** __________  **Reviewer thật:** __________  **Lý do:** __________
