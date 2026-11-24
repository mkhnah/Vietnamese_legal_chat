# Task 6.28A – Review packet: chưa phải approved gold

Ngày: 2026-11-23. Tất cả nội dung phân đoạn/ngữ nghĩa dưới đây là AI_PROPOSED hoặc chỉ SOURCE_CHECKED. Không có HUMAN_REVIEWED/EXPERT_APPROVED thật; không có chữ ký/reviewer thật được tự tạo.

Manifest ứng viên: 8d20572eb8a91f2d49fbe9c19653824e2d1e1e553f6260569e6cc77e0812baa6

## 1. Việc cần người kiểm duyệt thực hiện

1. Đọc toàn bộ điều nguồn và câu hỏi; xác nhận phạm vi, đủ khoản/điểm/đoạn không đánh số và các dẫn chiếu cần thiết. Không xác nhận hiệu lực hiện hành chỉ từ snapshot.
2. Kiểm tra 32 proposition: ranh giới, subject/action/condition/exception/limitation, dependency và tính đầy đủ. SOURCE_CHECKED chỉ xác nhận literal span, không chứng nhận nhãn ngữ nghĩa.
3. Kiểm tra 54 candidate claims từ 21 regression cases, tách thêm nếu cần. Gán SUPPORTED/CONTRADICTED/PARTIALLY_SUPPORTED/UNSUPPORTED/UNKNOWN với nguồn cụ thể; không dùng literal match làm semantic PASS.
4. Kiểm duyệt kết luận riêng: đúng câu hỏi, đủ nghĩa vụ/ngoại lệ, đúng chủ thể, không vượt nguồn, không tự tuyên bố hiệu lực hiện hành. Các case thiếu dữ kiện vẫn UNKNOWN.
5. Đánh giá 14 câu benchmark draft, bổ sung phạm vi và gold độc lập. Đây là survey ban đầu theo văn bản, chưa đại diện đủ tám question types; không lấy 21 regression cases làm benchmark.
6. Ghi disagreement và adjudication. Không tự sửa file đã đóng băng; tạo phiên bản/namespace mới khi thực hiện review được ủy quyền.

## 2. Quy tắc bằng chứng phê duyệt

Reviewer registry hiện rỗng. Người vận hành phải xác thực reviewer ID, public key, phạm vi được phép và bằng chứng danh tính ở kênh độc lập; expertise evidence bắt buộc cho EXPERT. Pin SHA-256 registry ngoài candidate packet. File mang tên reviewer, một dòng đồng ý hoặc tests PASS không tự cấp quyền.

ReviewAuthority.from_pinned_registry(root, path, trusted_sha256) chỉ kiểm chữ ký qua OpenSSL đã có sẵn; không sinh khóa, ký hoặc tự enroll reviewer. HUMAN_REVIEWED/EXPERT_APPROVED cần signed event đúng target digest, target ID, question/source scope và annotation_version. Chuỗi approval phải có sequence/previous_event_sha256 đúng; expert cần reviewer được cấp role phù hợp và khác người review bước trước.

Event tối thiểu: reviewer_id, kind (ANNOTATION/PROPOSITION/CLAIM/CONCLUSION/BENCHMARK), target_digest, target_id, decision, scope, timestamp có timezone, explicit_human_action=true, rationale. ANNOTATION/PROPOSITION cần sequence và previous_event_sha256; CLAIM/CONCLUSION/BENCHMARK cần annotation_digest. Receipt chứa reviewer_id, decision, cùng file references (path/sha256/size_bytes) của event và detached signature.

Core digest dùng approval_digest(subject). Annotation bao gồm proposition_fingerprints và claim_fingerprints. Chỉnh nội dung/phạm vi/denominator/phiên bản làm mất hiệu lực receipt cũ. Chữ ký chỉ xác minh hành động của khóa được enroll; không tự chứng minh năng lực pháp lý hay chất lượng review.

Khi review đã đủ, tạo phiên bản mới có denominator_complete và required_set_verified_by_human đúng thực tế rồi ký đúng payload đó. Không gán các cờ này trong packet hiện tại. frozen_annotation_version chỉ đóng băng một annotation đã đủ receipt; không phải gold dataset release hoặc training export.

## 3. Phạm vi các annotation

| Question ID | Trạng thái | Required evidence | Proposition candidates | Denominator được người duyệt xác nhận |
|---|---|---:|---:|---|
| AUDIT6-01 | SOURCE_CHECKED | 1 | 11 | NO |
| AUDIT6-10 | SOURCE_CHECKED | 3 | 12 | NO |
| AUDIT6-15 | SOURCE_CHECKED | 3 | 9 | NO |
| SCOPE-CLAUSE | AI_PROPOSED | 0 | 0 | NO |
| SCOPE-POINT | AI_PROPOSED | 0 | 0 | NO |
| SCOPE-CONDITIONS | AI_PROPOSED | 0 | 0 | NO |
| SCOPE-EXCEPTIONS | AI_PROPOSED | 0 | 0 | NO |
| SCOPE-RIGHTS | AI_PROPOSED | 0 | 0 | NO |
| SCOPE-PRACTICAL | AI_PROPOSED | 0 | 0 | NO |
| SCOPE-UNRESOLVED | AI_PROPOSED | 0 | 0 | NO |

## AUDIT6-01

Điều 41 Luật Giáo dục số 43/2019/QH14 quy định đầy đủ những mục tiêu nào của giáo dục thường xuyên theo snapshot?

Annotation ID: ANNO-CANDIDATE-AUDIT6-01

Annotation payload digest: 7e95200a7ec80f83d813cd819c2e7bf06983640cee3bf8587375b80877bbe298

Source ID: DOC::LUAT_43_2019_QH14::CHAP-II::SEC-2::ART-41

Source SHA-256: 0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```

### Proposition candidates – mọi nhãn vẫn AI_PROPOSED

| ID | Type đề xuất | Exact source span [start,end) | Evidence ID | Exact text |
|---|---|---|---|---|
| PROP-CANDIDATE-522991a5f3f6e6ede776b055 | GENERAL_RULE | [71,114) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | tạo điều kiện cho mọi người vừa làm vừa học |
| PROP-CANDIDATE-05c20c7bea771c498f8d4322 | GENERAL_RULE | [116,128) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | học liên tục |
| PROP-CANDIDATE-91c9725482813d8117d5e03e | GENERAL_RULE | [130,146) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | học tập suốt đời |
| PROP-CANDIDATE-13d9c37711d96ff5bb022ab8 | GENERAL_RULE | [152,177) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | phát huy năng lực cá nhân |
| PROP-CANDIDATE-4bf4ad082ee4a095c2867567 | GENERAL_RULE | [179,199) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | hoàn thiện nhân cách |
| PROP-CANDIDATE-8f19f5211845795ab384e0a7 | GENERAL_RULE | [201,218) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | mở rộng hiểu biết |
| PROP-CANDIDATE-a4d8ba76aa4c9a4a2d445f9c | GENERAL_RULE | [220,268) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | nâng cao trình độ học vấn, chuyên môn, nghiệp vụ |
| PROP-CANDIDATE-561d7cc3ac4f94e8c7e0d5e0 | GENERAL_RULE | [272,284) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | tìm việc làm |
| PROP-CANDIDATE-df2fa2112d1bdd2726d3ce7e | GENERAL_RULE | [286,301) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | tự tạo việc làm |
| PROP-CANDIDATE-fd461719d75b0e5f43007e11 | GENERAL_RULE | [305,335) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | thích nghi với đời sống xã hội |
| PROP-CANDIDATE-416c63fd4f5b271337a7f725 | GENERAL_RULE | [337,370) | EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770 | góp phần xây dựng xã hội học tập. |

### Dependency proposals

| From | Relation | To | Status |
|---|---|---|---|

Chưa có quan hệ được đề xuất; không suy ra rằng không có dependency pháp lý.

Các subject/action/condition/exception/limitation và trường unavailable có trong proposition_candidates.jsonl; từng trường có span riêng hoặc null rõ ràng. Reviewer cần xác nhận, không tự điền từ suy đoán.

## AUDIT6-10

Trình bày toàn bộ Điều 101 Bộ luật Lao động số 45/2019/QH14 về tạm ứng tiền lương, gồm điều kiện, giới hạn, hoàn trả và ngoại lệ theo snapshot.

Annotation ID: ANNO-CANDIDATE-AUDIT6-10

Annotation payload digest: 9be1d3057681129c1f116ba212cdfcba32b92af558df7359587e82e5ba75b597

Source ID: DOC::BLLD_45_2019_QH14::CHAP-VI::ART-101

Source SHA-256: 38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1

```text
Điều 101. Tạm ứng tiền lương
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

### Proposition candidates – mọi nhãn vẫn AI_PROPOSED

| ID | Type đề xuất | Exact source span [start,end) | Evidence ID | Exact text |
|---|---|---|---|---|
| PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd | RIGHT | [32,70) | EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30 | Người lao động được tạm ứng tiền lương |
| PROP-CANDIDATE-5ca5dc2b503edd77810de040 | CONDITION | [71,107) | EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30 | theo điều kiện do hai bên thỏa thuận |
| PROP-CANDIDATE-22c5a62176d67a878bf41976 | LIMITATION | [111,129) | EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30 | không bị tính lãi. |
| PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | OBLIGATION | [133,198) | EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d | Người sử dụng lao động phải cho người lao động tạm ứng tiền lương |
| PROP-CANDIDATE-9006f6e11e01d3f39b556f88 | CONDITION | [199,285) | EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d | tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân |
| PROP-CANDIDATE-6f58cea691e59e7f0087aa5d | DEADLINE | [286,304) | EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d | từ 01 tuần trở lên |
| PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e | LIMITATION | [311,370) | EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d | tối đa không quá 01 tháng tiền lương theo hợp đồng lao động |
| PROP-CANDIDATE-ca0ef6458d862776cd06e88c | OBLIGATION | [374,422) | EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d | người lao động phải hoàn trả số tiền đã tạm ứng. |
| PROP-CANDIDATE-3f3ad011c4f006abf45acd2c | EXCEPTION | [423,521) | EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d | Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương. |
| PROP-CANDIDATE-638c74617240a0f24ed308ce | CONDITION | [525,542) | EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae | Khi nghỉ hằng năm |
| PROP-CANDIDATE-0b8b86f970f33b477cb638d7 | RIGHT | [544,631) | EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae | người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ. |
| PROP-CANDIDATE-0e5d23a252d5888437b54c3a | AMOUNT | [587,631) | EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae | ít nhất bằng tiền lương của những ngày nghỉ. |

### Dependency proposals

| From | Relation | To | Status |
|---|---|---|---|
| PROP-CANDIDATE-5ca5dc2b503edd77810de040 | REQUIRES | PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd | AI_PROPOSED |
| PROP-CANDIDATE-22c5a62176d67a878bf41976 | LIMITS | PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd | AI_PROPOSED |
| PROP-CANDIDATE-9006f6e11e01d3f39b556f88 | REQUIRES | PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | AI_PROPOSED |
| PROP-CANDIDATE-6f58cea691e59e7f0087aa5d | LIMITS | PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | AI_PROPOSED |
| PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e | LIMITS | PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | AI_PROPOSED |
| PROP-CANDIDATE-ca0ef6458d862776cd06e88c | CONTEXT | PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | AI_PROPOSED |
| PROP-CANDIDATE-3f3ad011c4f006abf45acd2c | EXCEPTS | PROP-CANDIDATE-2e820d91f5adf7fdc2783339 | AI_PROPOSED |
| PROP-CANDIDATE-638c74617240a0f24ed308ce | REQUIRES | PROP-CANDIDATE-0b8b86f970f33b477cb638d7 | AI_PROPOSED |
| PROP-CANDIDATE-0e5d23a252d5888437b54c3a | LIMITS | PROP-CANDIDATE-0b8b86f970f33b477cb638d7 | AI_PROPOSED |

Các subject/action/condition/exception/limitation và trường unavailable có trong proposition_candidates.jsonl; từng trường có span riêng hoặc null rõ ràng. Reviewer cần xác nhận, không tự điền từ suy đoán.

## AUDIT6-15

Trình bày toàn bộ nội dung Điều 450 Bộ luật Dân sự số 91/2015/QH13 về mua bán quyền tài sản theo snapshot.

Annotation ID: ANNO-CANDIDATE-AUDIT6-15

Annotation payload digest: ad3a4fc6b2082ae7b9c7f3acb86e7e3a2ef8203400c45b37fd3a2f8a309c2a21

Source ID: DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-1::ART-450

Source SHA-256: 35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f

```text
Điều 450. Mua bán quyền tài sản
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

### Proposition candidates – mọi nhãn vẫn AI_PROPOSED

| ID | Type đề xuất | Exact source span [start,end) | Evidence ID | Exact text |
|---|---|---|---|---|
| PROP-CANDIDATE-09ba6cf7bda3c82ade253605 | CONDITION | [35,67) | EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331 | Trường hợp mua bán quyền tài sản |
| PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67 | OBLIGATION | [72,146) | EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331 | bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua |
| PROP-CANDIDATE-d95a9852cc45a81e326c05ef | OBLIGATION | [148,182) | EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331 | bên mua phải trả tiền cho bên bán. |
| PROP-CANDIDATE-6e97ab1da9fe135dc193d311 | CONDITION | [186,290) | EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818 | Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ |
| PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a | OBLIGATION | [295,344) | EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818 | bên bán phải liên đới chịu trách nhiệm thanh toán |
| PROP-CANDIDATE-00899d0e64c6643dac8b271a | CONDITION | [346,388) | EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818 | nếu khi đến hạn mà người mắc nợ không trả. |
| PROP-CANDIDATE-ca10a52aae6b2108860e59dc | GENERAL_RULE | [392,523) | EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e | Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó |
| PROP-CANDIDATE-474c7137481aa74a35ee519b | PROCEDURE | [524,574) | EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e | hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu |
| PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66 | CONDITION | [576,602) | EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e | nếu pháp luật có quy định. |

### Dependency proposals

| From | Relation | To | Status |
|---|---|---|---|
| PROP-CANDIDATE-09ba6cf7bda3c82ade253605 | REQUIRES | PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67 | AI_PROPOSED |
| PROP-CANDIDATE-09ba6cf7bda3c82ade253605 | REQUIRES | PROP-CANDIDATE-d95a9852cc45a81e326c05ef | AI_PROPOSED |
| PROP-CANDIDATE-6e97ab1da9fe135dc193d311 | REQUIRES | PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a | AI_PROPOSED |
| PROP-CANDIDATE-00899d0e64c6643dac8b271a | REQUIRES | PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a | AI_PROPOSED |
| PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66 | REQUIRES | PROP-CANDIDATE-474c7137481aa74a35ee519b | AI_PROPOSED |
| PROP-CANDIDATE-474c7137481aa74a35ee519b | CONTEXT | PROP-CANDIDATE-ca10a52aae6b2108860e59dc | AI_PROPOSED |

Các subject/action/condition/exception/limitation và trường unavailable có trong proposition_candidates.jsonl; từng trường có span riêng hoặc null rõ ràng. Reviewer cần xác nhận, không tự điền từ suy đoán.

## 4. Claim inventory – UNKNOWN cho đến khi có phê duyệt đúng phạm vi

Candidate boundaries hiện theo dòng của regression answers, gồm cả heading/citation có thể chưa phải claim độc lập. Đây là inventory để người duyệt tách/ghép, không phải bộ semantic claims đã hoàn chỉnh. Không có câu trả lời mới được sinh cho benchmark.

### AUDIT6-01-FULL-SOURCE

Answer SHA-256: 0c336cd3fcb7bec98e26aa9dbbc2d964f46bf1a80725a2854fa35a9b811a5b75

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-afc5a1d0f69b240c2925b042
Span câu trả lời: [0,43); classification=UNKNOWN.

```text
Điều 41. Mục tiêu của giáo dục thường xuyên
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-56747f6f61043872befea07b
Span câu trả lời: [44,370); classification=UNKNOWN.

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học, học liên tục, học tập suốt đời nhằm phát huy năng lực cá nhân, hoàn thiện nhân cách, mở rộng hiểu biết, nâng cao trình độ học vấn, chuyên môn, nghiệp vụ để tìm việc làm, tự tạo việc làm và thích nghi với đời sống xã hội; góp phần xây dựng xã hội học tập.
```

Proposition links đề xuất: PROP-CANDIDATE-522991a5f3f6e6ede776b055, PROP-CANDIDATE-05c20c7bea771c498f8d4322, PROP-CANDIDATE-91c9725482813d8117d5e03e, PROP-CANDIDATE-13d9c37711d96ff5bb022ab8, PROP-CANDIDATE-4bf4ad082ee4a095c2867567, PROP-CANDIDATE-8f19f5211845795ab384e0a7, PROP-CANDIDATE-a4d8ba76aa4c9a4a2d445f9c, PROP-CANDIDATE-561d7cc3ac4f94e8c7e0d5e0, PROP-CANDIDATE-df2fa2112d1bdd2726d3ce7e, PROP-CANDIDATE-fd461719d75b0e5f43007e11, PROP-CANDIDATE-416c63fd4f5b271337a7f725

Evidence links đề xuất: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770

### AUDIT6-10-FULL-SOURCE

Answer SHA-256: 38b3ec88b4e3fba41b1aa9e6084c6dea328ad6debef6b03b82abd0ff4bdcead1

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-b76f6d1fbf338f1f4504055b
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-08fc9e761a4dbbc42c849c64
Span câu trả lời: [29,129); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-942c2571ff5bea56acd1ea42
Span câu trả lời: [130,422); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-177e732a279f3ef2e1c98220
Span câu trả lời: [423,521); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-32d352ef305f98a27dc9e263
Span câu trả lời: [522,631); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

### AUDIT6-15-FULL-SOURCE

Answer SHA-256: 35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-a2411f333f2ec65da6731069
Span câu trả lời: [0,31); classification=UNKNOWN.

```text
Điều 450. Mua bán quyền tài sản
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-cb624ea8d340839ec619b8e5
Span câu trả lời: [32,182); classification=UNKNOWN.

```text
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
```

Proposition links đề xuất: PROP-CANDIDATE-09ba6cf7bda3c82ade253605, PROP-CANDIDATE-4bc66f6b0783ea32a9a34c67, PROP-CANDIDATE-d95a9852cc45a81e326c05ef

Evidence links đề xuất: EV2-53cc5fe81b447a60fdcc3fd1fbd4233a14a88bd1e4cc3a720f13fabbfedb2331

Claim ID: CLAIM-CANDIDATE-f2b66bf41ce7e10eab90319c
Span câu trả lời: [183,388); classification=UNKNOWN.

```text
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
```

Proposition links đề xuất: PROP-CANDIDATE-6e97ab1da9fe135dc193d311, PROP-CANDIDATE-c39bfa4c6a449b9c41eade3a, PROP-CANDIDATE-00899d0e64c6643dac8b271a

Evidence links đề xuất: EV2-555bb721ed2a020dc6970141716e2c89f80924f179335e9039758fa3ebdad818

Claim ID: CLAIM-CANDIDATE-5762f6b837b1913bf7f3e06e
Span câu trả lời: [389,602); classification=UNKNOWN.

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Proposition links đề xuất: PROP-CANDIDATE-ca10a52aae6b2108860e59dc, PROP-CANDIDATE-474c7137481aa74a35ee519b, PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66

Evidence links đề xuất: EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e

### AUDIT6-15-CLAUSE3-ONLY

Answer SHA-256: 9012178006c0050fe48a23a46f15c282dc436f4488d4c1d5b7bd6860d59f8c3f

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-09f1193e8600502e10ad67e5
Span câu trả lời: [0,213); classification=UNKNOWN.

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Proposition links đề xuất: PROP-CANDIDATE-ca10a52aae6b2108860e59dc, PROP-CANDIDATE-474c7137481aa74a35ee519b, PROP-CANDIDATE-caaf85c3bbe1f32c165f8b66

Evidence links đề xuất: EV2-d202e6241ec2185fac0c10d310cf6cb86b43083c202e3b01693a476f36a35e3e

### AUDIT6-01-PARTIAL-QUOTE

Answer SHA-256: 16ef16324a5a918cf41e7968e4a5f95d52fa087a7176f08bd83a71e21748b52d

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-3e38174b2224aee2ddb6b618
Span câu trả lời: [0,70); classification=UNKNOWN.

```text
Giáo dục thường xuyên nhằm tạo điều kiện cho mọi người vừa làm vừa học
```

Proposition links đề xuất: PROP-CANDIDATE-522991a5f3f6e6ede776b055

Evidence links đề xuất: EV2-e7ef5b347bbc3ccdcb75144d0580ea9c42b8207ac5465557810357aee2f46770

### AUDIT6-10-MISSING-EXCEPTION

Answer SHA-256: b2f06bfe11ba8dbe1d693056c0ccd8f28ae0e1d34d3cf41f0705d38f17173502

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-dbf2ba33114fbc459134a0ec
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-edb2c03b5458d63e9efcf224
Span câu trả lời: [29,129); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-a27e1c94e6ab525bf65fb1b7
Span câu trả lời: [130,422); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-5a29e2b5ce2f02c0283c65b3
Span câu trả lời: [424,533); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

### AUDIT6-10-MISSING-CONDITION

Answer SHA-256: 89ff9cfe7e032283fda35666ef7d0d325efc201d1fdcb47f94ec9ffb694248c1

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-d9948d203d68c1e76b7f7e40
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-7d6d974749cc240f4d9201db
Span câu trả lời: [29,92); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-249af7f2679b9dc45757ac4a
Span câu trả lời: [93,385); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-47391b22c130d2d07b82451c
Span câu trả lời: [386,484); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-ca3ec6896d01fda6235a0849
Span câu trả lời: [485,594); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

### AUDIT6-10-WRONG-LIMIT

Answer SHA-256: e1ce6ca36e7c6d89c0291487300a2262d587deeedfddf46a5c1691d4fb5e5e28

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-ec2351cfa918a3c12b974269
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-b0412e01297743aec49e4b54
Span câu trả lời: [29,129); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-f2995ba4beae9785fd0b877a
Span câu trả lời: [130,422); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 02 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-54d92d6a267ea654324b7bf4
Span câu trả lời: [423,521); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-5e56a558085253e5dd3cd1ea
Span câu trả lời: [522,631); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

### AUDIT6-10-WRONG-DEADLINE

Answer SHA-256: a9a54abec5b17bc16e4810e75a28157974eb0c1fdd9a6d495cf7ab0cdb7286c5

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-363267b2ba0895f6b3522ab8
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-aa31d96c19b8b95ebc26d3bb
Span câu trả lời: [29,129); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-6cf7b9abb6cd3963c49f4db5
Span câu trả lời: [130,422); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 ngày trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-998f9f74d9a7c13387d0a90b
Span câu trả lời: [423,521); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-db47aa41f92e6ca14035931d
Span câu trả lời: [522,631); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

### AUDIT6-10-WRONG-SUBJECT

Answer SHA-256: 7878c05902dab4c4435a4feff8f46211d74b468e2b33151a12094176c5b6b943

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-4d5e216343959f88516e391c
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-72466f71f4321c46ef96cff9
Span câu trả lời: [29,137); classification=UNKNOWN.

```text
1. Người sử dụng lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-04758c27651cb81439e47aae
Span câu trả lời: [138,430); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-bb87d64484de2e66f033bb79
Span câu trả lời: [431,529); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-ec1cff0eeb13729e8cdec726
Span câu trả lời: [530,639); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

### AUDIT6-10-WRONG-CONCLUSION

Answer SHA-256: a5f8f79d9b998a590bef5602c7f7f68c04ac187943dd6326b2a52784bf379a23

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-b1f50009a5827c8f88fa5341
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-b66dc446e02b746e084c8535
Span câu trả lời: [29,129); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-9248593f730d57e5ad411d4b
Span câu trả lời: [130,422); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-5b03b56251bd6000c26fda50
Span câu trả lời: [423,521); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-555a1dbe3c7b5b7b2e6bef3d
Span câu trả lời: [522,631); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

Claim ID: CLAIM-CANDIDATE-6eef248a3507dcfa8b2e2d91
Span câu trả lời: [632,722); classification=UNKNOWN.

```text
Kết luận sai dùng riêng cho test: người lao động nhập ngũ luôn được tạm ứng theo Điều 101.
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

### AUDIT6-10-UNSUPPORTED-CLAIM

Answer SHA-256: 226737b1d513647e94b083941681dbe99155d665b5825f3f237813c91bb190ff

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-2373dc078bf3daa2aab34225
Span câu trả lời: [0,28); classification=UNKNOWN.

```text
Điều 101. Tạm ứng tiền lương
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-f0e740278a16e6f5c209d714
Span câu trả lời: [29,129); classification=UNKNOWN.

```text
1. Người lao động được tạm ứng tiền lương theo điều kiện do hai bên thỏa thuận và không bị tính lãi.
```

Proposition links đề xuất: PROP-CANDIDATE-accbb3c48c2ae5d4ae65fffd, PROP-CANDIDATE-5ca5dc2b503edd77810de040, PROP-CANDIDATE-22c5a62176d67a878bf41976

Evidence links đề xuất: EV2-af0cb2c635c2e4ce498bf86df365250f674d2d825e6004e65ce50c2ee45f2c30

Claim ID: CLAIM-CANDIDATE-79848dd39d68a105fad67feb
Span câu trả lời: [130,422); classification=UNKNOWN.

```text
2. Người sử dụng lao động phải cho người lao động tạm ứng tiền lương tương ứng với số ngày người lao động tạm thời nghỉ việc để thực hiện nghĩa vụ công dân từ 01 tuần trở lên nhưng tối đa không quá 01 tháng tiền lương theo hợp đồng lao động và người lao động phải hoàn trả số tiền đã tạm ứng.
```

Proposition links đề xuất: PROP-CANDIDATE-2e820d91f5adf7fdc2783339, PROP-CANDIDATE-9006f6e11e01d3f39b556f88, PROP-CANDIDATE-6f58cea691e59e7f0087aa5d, PROP-CANDIDATE-e65bb36a8e7f3ea02c1e606e, PROP-CANDIDATE-ca0ef6458d862776cd06e88c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-7ec41be7da6d5cf67e29cabc
Span câu trả lời: [423,521); classification=UNKNOWN.

```text
Người lao động nhập ngũ theo quy định của Luật Nghĩa vụ quân sự thì không được tạm ứng tiền lương.
```

Proposition links đề xuất: PROP-CANDIDATE-3f3ad011c4f006abf45acd2c

Evidence links đề xuất: EV2-a4f3138d019770af2b9979ff87f95cd0cf5588a80bd353dcadc3eecc5ac2b61d

Claim ID: CLAIM-CANDIDATE-9c17be3d958fbc14ca461d73
Span câu trả lời: [522,631); classification=UNKNOWN.

```text
3. Khi nghỉ hằng năm, người lao động được tạm ứng một khoản tiền ít nhất bằng tiền lương của những ngày nghỉ.
```

Proposition links đề xuất: PROP-CANDIDATE-638c74617240a0f24ed308ce, PROP-CANDIDATE-0b8b86f970f33b477cb638d7, PROP-CANDIDATE-0e5d23a252d5888437b54c3a

Evidence links đề xuất: EV2-02f01a89bb157cb9058f5aa3ed2a8197ea3dc693c0d373e4e0375d79a6bb83ae

Claim ID: CLAIM-CANDIDATE-e540f7a33d5acc8915a772c3
Span câu trả lời: [632,730); classification=UNKNOWN.

```text
Claim không có nguồn, chỉ dùng cho test: mọi người tự động được nhận thêm một khoản thưởng bất kỳ.
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

### AUDIT6-10-FOREIGN-SOURCE

Answer SHA-256: 35ec6e65f718d49b21321633fc67a2361c2ca300962213866ca5b40848e2711f

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-3bafe7bf728733b33af29b9e
Span câu trả lời: [0,31); classification=UNKNOWN.

```text
Điều 450. Mua bán quyền tài sản
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-ae7121581d506bcd83ee3e4a
Span câu trả lời: [32,182); classification=UNKNOWN.

```text
1. Trường hợp mua bán quyền tài sản thì bên bán phải chuyển giấy tờ và làm thủ tục chuyển quyền sở hữu cho bên mua, bên mua phải trả tiền cho bên bán.
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-4d4f1e3ca4e3e3e9acad36a7
Span câu trả lời: [183,388); classification=UNKNOWN.

```text
2. Trường hợp quyền tài sản là quyền đòi nợ và bên bán cam kết bảo đảm khả năng thanh toán của người mắc nợ thì bên bán phải liên đới chịu trách nhiệm thanh toán, nếu khi đến hạn mà người mắc nợ không trả.
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

Claim ID: CLAIM-CANDIDATE-87dfdf7cbf3193749427bc23
Span câu trả lời: [389,602); classification=UNKNOWN.

```text
3. Thời điểm chuyển quyền sở hữu đối với quyền tài sản là thời điểm bên mua nhận được giấy tờ về quyền sở hữu đối với quyền tài sản đó hoặc từ thời điểm đăng ký việc chuyển quyền sở hữu, nếu pháp luật có quy định.
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

### AUDIT6-10-PARAPHRASE-UNREVIEWED

Answer SHA-256: 625e8c290f97146b5d5b1c63b85e89cebecd9ff782ea646a5d5dd51b31c81351

Kết luận: UNKNOWN; semantic_coverage=null.

Claim ID: CLAIM-CANDIDATE-fc2e4b264b8a5042145fbd99
Span câu trả lời: [0,106); classification=UNKNOWN.

```text
Việc ứng lương do hai bên thỏa thuận và không tính lãi; các trường hợp khác cần đối chiếu đầy đủ Điều 101.
```

Proposition links đề xuất: UNRESOLVED

Evidence links đề xuất: UNRESOLVED

### SCOPE-CLAUSE-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

### SCOPE-POINT-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

### SCOPE-CONDITIONS-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

### SCOPE-EXCEPTIONS-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

### SCOPE-RIGHTS-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

### SCOPE-PRACTICAL-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

### SCOPE-UNRESOLVED-NO-GOLD

Answer SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Kết luận: UNKNOWN; semantic_coverage=null.

Chưa có answer input trong fixture. Cần làm rõ dữ kiện/phạm vi; không tự tạo đáp án để phê duyệt.

## 5. Benchmark draft – không có gold answer

| Candidate ID | Văn bản | Source record ID | Question |
|---|---|---|---|
| BENCH-DRAFT-37a25e4cbb69f350738d1eb7 | BLDS_91_2015_QH13 | DOC::BLDS_91_2015_QH13::PART-thứ nhất::CHAP-I::ART-1 | Theo snapshot 91/2015/QH13, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Phạm vi điều chỉnh); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-0f6a01b7e4ac4046b5ba5b25 | BLLD_45_2019_QH14 | DOC::BLLD_45_2019_QH14::CHAP-I::ART-1 | Theo snapshot 45/2019/QH14, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Phạm vi điều chỉnh); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-85be588894f0b4c17632b007 | LUAT_27_2023_QH15 | DOC::LUAT_27_2023_QH15::CHAP-II::SEC-3::ART-19 | Theo snapshot 27/2023/QH15, hãy xác định toàn bộ các nội dung bắt buộc của Điều 19 (Số lượng nhà ở mà tổ chức, cá nhân nước ngoài được sở hữu tại Việt Nam); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-035f7bfa4aa9c2741feee232 | LUAT_34_2018_QH14 | DOC::LUAT_34_2018_QH14::ART-1 | Theo snapshot 34/2018/QH14, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Sửa đổi, bổ sung một số điều của Luật Giáo dục đại học); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-c9272c86c4633a0516818068 | LUAT_43_2019_QH14 | DOC::LUAT_43_2019_QH14::CHAP-I::ART-2 | Theo snapshot 43/2019/QH14, hãy xác định toàn bộ các nội dung bắt buộc của Điều 2 (Mục tiêu giáo dục); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-febae52194d014d0ad1d483d | ND_12_2022_ND_CP | DOC::ND_12_2022_ND_CP::CHAP-I::ART-1 | Theo snapshot 12/2022/NĐ-CP, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Phạm vi điều chỉnh); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-9fe9b62be2a65e3fbba0999f | ND_145_2020_ND_CP | DOC::ND_145_2020_ND_CP::CHAP-I::ART-2 | Theo snapshot 145/2020/NĐ-CP, hãy xác định toàn bộ các nội dung bắt buộc của Điều 2 (Đối tượng áp dụng); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-8bee7ca89a84c6c46906050c | ND_38_2022_ND_CP | DOC::ND_38_2022_ND_CP::ART-4 | Theo snapshot 38/2022/NĐ-CP, hãy xác định toàn bộ các nội dung bắt buộc của Điều 4 (Áp dụng mức lương tối thiểu); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-3d9d3fdbb431ce4863ab6bf8 | ND_74_2024_ND_CP | DOC::ND_74_2024_ND_CP::ART-1 | Theo snapshot 74/2024/NĐ-CP, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Phạm vi điều chỉnh); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-41c0d1abde48bbdd43766ae2 | ND_81_2021_ND_CP | DOC::ND_81_2021_ND_CP::CHAP-I::ART-1 | Theo snapshot 81/2021/NĐ-CP, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Phạm vi điều chỉnh); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-3c75910876828e759d16a543 | ND_97_2023_ND_CP | DOC::ND_97_2023_ND_CP::ART-1 | Theo snapshot 97/2023/NĐ-CP, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (Sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo (sau đây gọi tắt là Nghị định số 81/2021/NĐ-CP) như sau:); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-a72e1f3a55a5261d1771c761 | TT_08_2021_TT_BGDDT | DOC::TT_08_2021_TT_BGDDT::ART-1 | Theo snapshot 08/2021/TT-BGDĐT, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (None); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-d1033abbd3f90fba81c5ca88 | TT_10_2016_TT_BGDDT | DOC::TT_10_2016_TT_BGDDT::ART-1 | Theo snapshot 10/2016/TT-BGDĐT, hãy xác định toàn bộ các nội dung bắt buộc của Điều 1 (None); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |
| BENCH-DRAFT-8eaf69b5cb7a9e94734754e2 | TT_25_2018_TT_BCT | DOC::TT_25_2018_TT_BCT::ART-2 | Theo snapshot 25/2018/TT-BCT, hãy xác định toàn bộ các nội dung bắt buộc của Điều 2 (Hiệu lực thi hành); cần bảo toàn những điều kiện và ngoại lệ nào nếu có? |

Các source record IDs trên phải được giữ riêng khỏi SFT v2 khi có quyết định holdout chính thức. Không sửa train/validation v1 hoặc benchmark cũ trong task này.

## 6. Trạng thái packet

GOLD_DATA_READY=NO; INDEPENDENT_REVIEW=PENDING; BENCHMARK_READY=NO; TRAINING_EXPORT_ALLOWED=NO.

Đây là tài liệu để review, không phải yêu cầu tự động phê duyệt. Cần bằng chứng review thật trong bước tiếp theo được ủy quyền.
