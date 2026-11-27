# Batch1 — review toàn bộ actual QA pairs

CANDIDATE_ONLY / SNAPSHOT_ONLY. Human content review PENDING cho mọi mẫu mới; không phải training input. Xem nguồn nguyên văn đầu nhóm, rồi từng Q/A đã chọn. Checklist: source scope, relevance/completeness, actor, conditions/exceptions, quantities/deadlines/units, AND-OR, unsupported additions, required dependencies. Không cần accept tất cả.

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-279

```text

Điều 279. Thực hiện nghĩa vụ giao vật
1. Bên có nghĩa vụ giao vật phải bảo quản, giữ gìn vật cho đến khi giao.
2. Khi vật phải giao là vật đặc định thì bên có nghĩa vụ phải giao đúng vật đó và đúng tình trạng như đã cam kết; nếu là vật cùng loại thì phải giao đúng số lượng và chất lượng như đã thoả thuận, nếu không có thoả thuận về chất lượng thì phải giao vật đó với chất lượng trung bình; nếu là vật đồng bộ thì phải giao đồng bộ.
3. Bên có nghĩa vụ phải chịu mọi chi phí về việc giao vật, trừ trường hợp có thoả thuận khác.

```

### SFTV2-7fbd7b6b59e8dbec257b61ab8be360075d7babfa24f97b3180a1583bd076ee49 — CONDITIONS

Payload SHA256: `bcd19cc0bcbe7c7e2f9bf45f2d99684c5c4722853d4e4d09e4f8f205b2a0cefc`

**Câu hỏi**

Khoản 2 Điều 279 Bộ luật Dân sự quy định giao vật đặc định, vật cùng loại và vật đồng bộ phải đáp ứng những yêu cầu nào?

**Câu trả lời**

Điều 279. Thực hiện nghĩa vụ giao vật

2. Khi vật phải giao là vật đặc định thì bên có nghĩa vụ phải giao đúng vật đó và đúng tình trạng như đã cam kết; nếu là vật cùng loại thì phải giao đúng số lượng và chất lượng như đã thoả thuận, nếu không có thoả thuận về chất lượng thì phải giao vật đó với chất lượng trung bình; nếu là vật đồng bộ thì phải giao đồng bộ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 279, khoản 2.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-279'], 'evidence_ids': ['EV2-9b08d2c704294432f2d3c119cbf9e8cb1cd8465ab731bb4cb6dffbc75c67e87c'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-279::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-1f2e71066c9ad287f61886f448c1561144dabda6df62d55eb4023c338ddcacfa — EXCEPTIONS

Payload SHA256: `af10470581068c7ff395b6e7308499a378bf00e72f6fb0e62701052ae672c7b1`

**Câu hỏi**

Ai chịu chi phí giao vật và trường hợp có thỏa thuận khác được nêu thế nào tại khoản 3 Điều 279 Bộ luật Dân sự?

**Câu trả lời**

Điều 279. Thực hiện nghĩa vụ giao vật

3. Bên có nghĩa vụ phải chịu mọi chi phí về việc giao vật, trừ trường hợp có thoả thuận khác.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 279, khoản 3.

**Scope/risk/limitations**

{'kind': 'EXCEPTIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-279'], 'evidence_ids': ['EV2-69488a963f828bbb0efe1198e943fdbd846b29a1e0c2299ef06c1b50fec72477'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-279::CLAUSE-3'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-283

```text

Điều 283. Thực hiện nghĩa vụ thông qua người thứ ba
Khi được bên có quyền đồng ý, bên có nghĩa vụ có thể uỷ quyền cho người thứ ba thay mình thực hiện nghĩa vụ nhưng vẫn phải chịu trách nhiệm với bên có quyền, nếu người thứ ba không thực hiện hoặc thực hiện không đúng nghĩa vụ.

```

### SFTV2-7507dd83c30ec1d5000b2dc8227b09f98bd5ff0f7bd6442298ca770dd7ddd3f5 — CONDITIONS

Payload SHA256: `85c835c56872412e90cc93a0919389eca6bb9390efd2fde0eac538f4ec533d45`

**Câu hỏi**

Theo Điều 283 Bộ luật Dân sự, thực hiện nghĩa vụ qua người thứ ba cần sự đồng ý của ai và bên có nghĩa vụ còn chịu trách nhiệm khi nào?

**Câu trả lời**

Điều 283. Thực hiện nghĩa vụ thông qua người thứ ba
Khi được bên có quyền đồng ý, bên có nghĩa vụ có thể uỷ quyền cho người thứ ba thay mình thực hiện nghĩa vụ nhưng vẫn phải chịu trách nhiệm với bên có quyền, nếu người thứ ba không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 283.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-2::ART-283'], 'evidence_ids': ['EV2-b58a982e0b844cdccfa2af079a02c8422486abbdaec7a90a1c431d9623b57176'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295

```text

Điều 295. Tài sản bảo đảm
1. Tài sản bảo đảm phải thuộc quyền sở hữu của bên bảo đảm, trừ trường hợp cầm giữ tài sản, bảo lưu quyền sở hữu.
2. Tài sản bảo đảm có thể được mô tả chung, nhưng phải xác định được.
3. Tài sản bảo đảm có thể là tài sản hiện có hoặc tài sản hình thành trong tương lai.
4. Giá trị của tài sản bảo đảm có thể lớn hơn, bằng hoặc nhỏ hơn giá trị nghĩa vụ được bảo đảm.

```

### SFTV2-f7fcb714c144b542caa464887d3c4e676ffc8b465e0c32b062236ab6246d76f8 — ARTICLE_FULL

Payload SHA256: `c5a354d2ed2eca38ec498f71bba631214d4d6829c20dbcbeb12484827743042f`

**Câu hỏi**

Điều 295 Bộ luật Dân sự quy định những yêu cầu và khả năng nào về quyền sở hữu, mô tả, thời điểm hình thành và giá trị tài sản bảo đảm?

**Câu trả lời**

Điều 295. Tài sản bảo đảm
1. Tài sản bảo đảm phải thuộc quyền sở hữu của bên bảo đảm, trừ trường hợp cầm giữ tài sản, bảo lưu quyền sở hữu.
2. Tài sản bảo đảm có thể được mô tả chung, nhưng phải xác định được.
3. Tài sản bảo đảm có thể là tài sản hiện có hoặc tài sản hình thành trong tương lai.
4. Giá trị của tài sản bảo đảm có thể lớn hơn, bằng hoặc nhỏ hơn giá trị nghĩa vụ được bảo đảm.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 295.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295'], 'evidence_ids': ['EV2-711ec756b5a50266dd2fa9f922517615c347a6eae4c474577a063809bea9314a'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-dffcbf4c163c7158bf9c51d1528c1c8093c060d924dc8e916f7a7fe204fdb5f9 — EXCEPTIONS

Payload SHA256: `0d5e74fb3ff3c466f2cdbe06bd70994784e64e12151646be07f1e42ac83b8ee3`

**Câu hỏi**

Khoản 1 Điều 295 Bộ luật Dân sự nêu nguyên tắc tài sản bảo đảm thuộc quyền sở hữu của bên bảo đảm và những trường hợp ngoại lệ nào?

**Câu trả lời**

Điều 295. Tài sản bảo đảm

1. Tài sản bảo đảm phải thuộc quyền sở hữu của bên bảo đảm, trừ trường hợp cầm giữ tài sản, bảo lưu quyền sở hữu.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 295, khoản 1.

**Scope/risk/limitations**

{'kind': 'EXCEPTIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295'], 'evidence_ids': ['EV2-8dbc50cfde525e10212360ed91ca7c6aedf6678c58bd87b4f90459c48888f0f6'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-1::ART-295::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-311

```text

Điều 311. Nghĩa vụ của bên cầm cố
1. Giao tài sản cầm cố cho bên nhận cầm cố theo đúng thoả thuận.
2. Báo cho bên nhận cầm cố về quyền của người thứ ba đối với tài sản cầm cố, nếu có; trường hợp không thông báo thì bên nhận cầm cố có quyền huỷ hợp đồng cầm cố tài sản và yêu cầu bồi thường thiệt hại hoặc duy trì hợp đồng và chấp nhận quyền của người thứ ba đối với tài sản cầm cố.
3. Thanh toán cho bên nhận cầm cố chi phí hợp lý để bảo quản tài sản cầm cố, trừ trường hợp có thoả thuận khác.

```

### SFTV2-56835baf68ff22dc180020e5d02958dc72757dda91f8c7cabded18893a575dbb — RIGHTS_AND_OBLIGATIONS

Payload SHA256: `83497db1713b400ae0cca2bcbcd369ac1c4d31a45f7e0ee34a6a8f89fe9e5c67`

**Câu hỏi**

Nếu bên cầm cố không thông báo quyền của người thứ ba đối với tài sản, bên nhận cầm cố có những lựa chọn nào theo khoản 2 Điều 311 Bộ luật Dân sự?

**Câu trả lời**

Điều 311. Nghĩa vụ của bên cầm cố

2. Báo cho bên nhận cầm cố về quyền của người thứ ba đối với tài sản cầm cố, nếu có; trường hợp không thông báo thì bên nhận cầm cố có quyền huỷ hợp đồng cầm cố tài sản và yêu cầu bồi thường thiệt hại hoặc duy trì hợp đồng và chấp nhận quyền của người thứ ba đối với tài sản cầm cố.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 311, khoản 2.

**Scope/risk/limitations**

{'kind': 'RIGHTS_AND_OBLIGATIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-311'], 'evidence_ids': ['EV2-d905359c85662ccf8b9d688b205c01c9531c3d2b49dc75703c0d9c1ae760ae5d'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-311::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-b3a4b8913f8d006016130afbec2cf6398fc1731048f78f86632a37f293a371e7 — EXCEPTIONS

Payload SHA256: `d666b34d846a24115de661d45043e1e331cd19ee36c5a27f69dfbc39668d43da`

**Câu hỏi**

Theo khoản 3 Điều 311 Bộ luật Dân sự, việc thanh toán chi phí bảo quản tài sản cầm cố được quy định ra sao và có ngoại lệ thỏa thuận khác không?

**Câu trả lời**

Điều 311. Nghĩa vụ của bên cầm cố

3. Thanh toán cho bên nhận cầm cố chi phí hợp lý để bảo quản tài sản cầm cố, trừ trường hợp có thoả thuận khác.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 311, khoản 3.

**Scope/risk/limitations**

{'kind': 'EXCEPTIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-311'], 'evidence_ids': ['EV2-b38a6b493692c92603d34cc28226006900c2c8086bb1b79b92cc5dd3dadf22cd'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-2::ART-311::CLAUSE-3'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328

```text

Điều 328. Đặt cọc
1. Đặt cọc là việc một bên (sau đây gọi là bên đặt cọc) giao cho bên kia (sau đây gọi là bên nhận đặt cọc) một khoản tiền hoặc kim khí quý, đá quý hoặc vật có giá trị khác (sau đây gọi chung là tài sản đặt cọc) trong một thời hạn để bảo đảm giao kết hoặc thực hiện hợp đồng.
2. Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thoả thuận khác.

```

### SFTV2-d97ac79e0ccf3310724f7c73de5002b7bd19638d07114cbd643957bf89cdbba9 — CONDITIONS

Payload SHA256: `38c19522eac9d21eafa3dd2c92f605b556d3cd1e3c3d7ed9659310f43a54b9ab`

**Câu hỏi**

Khoản 2 Điều 328 Bộ luật Dân sự quy định xử lý tài sản đặt cọc thế nào khi hợp đồng được thực hiện hoặc một bên từ chối giao kết, thực hiện, và có thể thỏa thuận khác không?

**Câu trả lời**

Điều 328. Đặt cọc

2. Trường hợp hợp đồng được giao kết, thực hiện thì tài sản đặt cọc được trả lại cho bên đặt cọc hoặc được trừ để thực hiện nghĩa vụ trả tiền; nếu bên đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì tài sản đặt cọc thuộc về bên nhận đặt cọc; nếu bên nhận đặt cọc từ chối việc giao kết, thực hiện hợp đồng thì phải trả cho bên đặt cọc tài sản đặt cọc và một khoản tiền tương đương giá trị tài sản đặt cọc, trừ trường hợp có thoả thuận khác.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 328, khoản 2.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'], 'evidence_ids': ['EV2-4472b305be8811068f66f3c87e195c1c264a826578d57fe3ea8dd35cabf883e5'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-a73ec428369222efacbda94c4474dcee5a2c7eb81f06a5e5294d668437a3d0dc — CLARIFICATION

Payload SHA256: `6a8b5e6f70e1891a2096af6c4cb69c989a3b0965e0ddbb25e9fb05c1b1c87e8c`

**Câu hỏi**

Tôi muốn hỏi về xử lý tài sản đặt cọc theo Điều 328 nhưng chưa nêu thỏa thuận và tình trạng hợp đồng. Cần làm rõ gì?

**Câu trả lời**

Bạn là bên đặt cọc hay bên nhận đặt cọc? Việc đặt cọc nhằm bảo đảm giao kết hay thực hiện hợp đồng? Hợp đồng đã được giao kết, thực hiện hay bên nào từ chối việc giao kết, thực hiện? Các bên có thỏa thuận khác về xử lý tài sản đặt cọc không; nếu có, nội dung đang có là gì? Không cần tên hoặc giấy tờ định danh. Chưa đủ dữ kiện để kết luận ai được giữ hoặc phải trả tài sản; chỉ làm rõ thông tin theo snapshot, không đánh giá hiệu lực thỏa thuận ngoài nguồn.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 328.

**Scope/risk/limitations**

{'kind': 'CLARIFICATION', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-4::ART-328'], 'evidence_ids': [], 'clause_ids': [], 'point_ids': [], 'information_gaps': ['subject', 'case_facts'], 'required_dependency_source_ids': [], 'legal_determination': False}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336

```text

Điều 336. Phạm vi bảo lãnh
1. Bên bảo lãnh có thể cam kết bảo lãnh một phần hoặc toàn bộ nghĩa vụ cho bên được bảo lãnh.
2. Nghĩa vụ bảo lãnh bao gồm cả tiền lãi trên nợ gốc, tiền phạt, tiền bồi thường thiệt hại, lãi trên số tiền chậm trả, trừ trường hợp có thoả thuận khác.
3. Các bên có thể thỏa thuận sử dụng biện pháp bảo đảm bằng tài sản để bảo đảm thực hiện nghĩa vụ bảo lãnh.
4. Trường hợp nghĩa vụ được bảo lãnh là nghĩa vụ phát sinh trong tương lai thì phạm vi bảo lãnh không bao gồm nghĩa vụ phát sinh sau khi người bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại.

```

### SFTV2-6ccfeee1be969123f76f8c71ee1be06377e7fd619ec5eb831d66aa9036b2e3a2 — MULTI_CLAUSE

Payload SHA256: `fc9d8ca51fdf86b82d2620fab518a751762c68121cb8d1c4135266aa4e4b5ebf`

**Câu hỏi**

Theo khoản 1 và khoản 2 Điều 336 Bộ luật Dân sự, bên bảo lãnh có thể cam kết bao nhiêu phần nghĩa vụ và phạm vi bảo lãnh bao gồm những khoản nào?

**Câu trả lời**

Điều 336. Phạm vi bảo lãnh

1. Bên bảo lãnh có thể cam kết bảo lãnh một phần hoặc toàn bộ nghĩa vụ cho bên được bảo lãnh.

2. Nghĩa vụ bảo lãnh bao gồm cả tiền lãi trên nợ gốc, tiền phạt, tiền bồi thường thiệt hại, lãi trên số tiền chậm trả, trừ trường hợp có thoả thuận khác.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 336, khoản 1, 2.

**Scope/risk/limitations**

{'kind': 'MULTI_CLAUSE', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336'], 'evidence_ids': ['EV2-25895d67cecb4bdb4855a5de44502a91d8bcb19067d70051eb2bf883874d5f59', 'EV2-d3420639faaa9098691a78e42c103b56f0ed528900df17b5036ef5c2f9499058'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336::CLAUSE-1', 'DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-7470c751a11f1206d91af9344661cf79014593ae889a4d70398784b0142625c1 — CONDITIONS

Payload SHA256: `53531a5da1c7c4a5f8a7bdee6fd1aae716c913580ec48678e5939d821c056814`

**Câu hỏi**

Bảo lãnh đối với nghĩa vụ phát sinh trong tương lai có giới hạn nào khi bên bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại theo khoản 4 Điều 336 Bộ luật Dân sự?

**Câu trả lời**

Điều 336. Phạm vi bảo lãnh

4. Trường hợp nghĩa vụ được bảo lãnh là nghĩa vụ phát sinh trong tương lai thì phạm vi bảo lãnh không bao gồm nghĩa vụ phát sinh sau khi người bảo lãnh chết hoặc pháp nhân bảo lãnh chấm dứt tồn tại.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 336, khoản 4.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336'], 'evidence_ids': ['EV2-ac3dfcc599989cbf3dfc46034fb49cd05ab7a8090957fbfd59dba949044dcacd'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-6::ART-336::CLAUSE-4'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348

```text

Điều 348. Quyền của bên cầm giữ
1. Yêu cầu bên có nghĩa vụ phải thực hiện đầy đủ nghĩa vụ phát sinh từ hợp đồng song vụ.
2. Yêu cầu bên có nghĩa vụ phải thanh toán chi phí cần thiết cho việc bảo quản, giữ gìn tài sản cầm giữ.
3. Được khai thác tài sản cầm giữ để thu hoa lợi, lợi tức nếu được bên có nghĩa vụ đồng ý. Giá trị của việc khai thác tài sản cầm giữ được bù trừ vào giá trị nghĩa vụ của bên có nghĩa vụ.

```

### SFTV2-6d4cc6fad3ec2661c728cf7af7eef208470eda827d9fe4547f3ea2ded6cc1769 — RIGHTS_AND_OBLIGATIONS

Payload SHA256: `5bd80ea92b0b5434588fbaf883aeec7d28abd5ce59e8fadd2f821458a9dfeee9`

**Câu hỏi**

Điều 348 Bộ luật Dân sự nêu những quyền nào của bên cầm giữ, kể cả điều kiện khai thác tài sản và việc bù trừ giá trị?

**Câu trả lời**

Điều 348. Quyền của bên cầm giữ

1. Yêu cầu bên có nghĩa vụ phải thực hiện đầy đủ nghĩa vụ phát sinh từ hợp đồng song vụ.

2. Yêu cầu bên có nghĩa vụ phải thanh toán chi phí cần thiết cho việc bảo quản, giữ gìn tài sản cầm giữ.

3. Được khai thác tài sản cầm giữ để thu hoa lợi, lợi tức nếu được bên có nghĩa vụ đồng ý. Giá trị của việc khai thác tài sản cầm giữ được bù trừ vào giá trị nghĩa vụ của bên có nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 348, khoản 1, 2, 3.

**Scope/risk/limitations**

{'kind': 'RIGHTS_AND_OBLIGATIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348'], 'evidence_ids': ['EV2-de60f9388153c8a5dd496bdd44fca9c8872d77ac40dcb8f328ba0799752e5f62', 'EV2-67cc2b9a5ecfa271a2bd3bf9dce79cc42a1989e473003d0e01e2cebe0b927b1b', 'EV2-f6e94413d49e7bca066b5a1062c7fba7f45653065b7e8f3289a944c906184dad'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348::CLAUSE-1', 'DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348::CLAUSE-2', 'DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348::CLAUSE-3'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-ea8f3c2166b01ee18fb1667bbe41ff214ad2d6e608c7cd81da3504d9b2369f4d — CONDITIONS

Payload SHA256: `7e60560c93e84a8d64dfb5635f47ca520ac557e6f89d765066bd544d165279c6`

**Câu hỏi**

Theo khoản 3 Điều 348 Bộ luật Dân sự, bên cầm giữ được khai thác tài sản khi có sự đồng ý của ai và giá trị khai thác được bù trừ thế nào?

**Câu trả lời**

Điều 348. Quyền của bên cầm giữ

3. Được khai thác tài sản cầm giữ để thu hoa lợi, lợi tức nếu được bên có nghĩa vụ đồng ý. Giá trị của việc khai thác tài sản cầm giữ được bù trừ vào giá trị nghĩa vụ của bên có nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 348, khoản 3.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348'], 'evidence_ids': ['EV2-f6e94413d49e7bca066b5a1062c7fba7f45653065b7e8f3289a944c906184dad'], 'clause_ids': ['DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-348::CLAUSE-3'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-II::ART-11

```text

Điều 11. Tuyển dụng lao động
1. Người sử dụng lao động có quyền trực tiếp hoặc thông qua tổ chức dịch vụ việc làm, doanh nghiệp hoạt động cho thuê lại lao động để tuyển dụng lao động theo nhu cầu của người sử dụng lao động.
2. Người lao động không phải trả chi phí cho việc tuyển dụng lao động.

```

### SFTV2-7034e0ee46371f488b5cf1ffc81753ef7f7eb6beea4c758446375610107fcc2d — RIGHTS_AND_OBLIGATIONS

Payload SHA256: `a59dca99e212bea8321b20393dd8a866c3b721d73783aa29dd790005461f6413`

**Câu hỏi**

Người sử dụng lao động có thể tuyển dụng trực tiếp hay thông qua những tổ chức nào theo Điều 11 Bộ luật Lao động?

**Câu trả lời**

Điều 11. Tuyển dụng lao động

1. Người sử dụng lao động có quyền trực tiếp hoặc thông qua tổ chức dịch vụ việc làm, doanh nghiệp hoạt động cho thuê lại lao động để tuyển dụng lao động theo nhu cầu của người sử dụng lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 11, khoản 1.

**Scope/risk/limitations**

{'kind': 'RIGHTS_AND_OBLIGATIONS', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-II::ART-11'], 'evidence_ids': ['EV2-bb010a79c4eda2a49f739fd2138c54e1934c1021d8d506d43f58aee817355226'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-II::ART-11::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-c865d54ce7789be331c201626bdd90daf5847031f7df7d8b62381ab91346f118 — CLAUSE_SPECIFIC

Payload SHA256: `6ea1e6092bca41aee9dcf1263effd7aaea5ab79638a054943e32723216db30ae`

**Câu hỏi**

Người lao động có phải trả chi phí tuyển dụng theo khoản 2 Điều 11 Bộ luật Lao động không?

**Câu trả lời**

Điều 11. Tuyển dụng lao động

2. Người lao động không phải trả chi phí cho việc tuyển dụng lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 11, khoản 2.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-II::ART-11'], 'evidence_ids': ['EV2-b333ee3ce5d2176394d04edbc48842eeab641528c40ec2c0d8623654ab1cb8cc'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-II::ART-11::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13

```text

Điều 13. Hợp đồng lao động
1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên trong quan hệ lao động.
Trường hợp hai bên thỏa thuận bằng tên gọi khác nhưng có nội dung thể hiện về việc làm có trả công, tiền lương và sự quản lý, điều hành, giám sát của một bên thì được coi là hợp đồng lao động.
2. Trước khi nhận người lao động vào làm việc thì người sử dụng lao động phải giao kết hợp đồng lao động với người lao động.

```

### SFTV2-ebda87de51423d3f69e71eba194e248b0b6fb02eac66082170921bab03f5f8f9 — CONDITIONS

Payload SHA256: `ec6c67b014fba7fd4206313926c235b98b8757253ba7641db2f42c41db6934f1`

**Câu hỏi**

Theo khoản 1 Điều 13 Bộ luật Lao động, thỏa thuận mang tên gọi khác được coi là hợp đồng lao động khi có nội dung gì?

**Câu trả lời**

Điều 13. Hợp đồng lao động

1. Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên trong quan hệ lao động.
Trường hợp hai bên thỏa thuận bằng tên gọi khác nhưng có nội dung thể hiện về việc làm có trả công, tiền lương và sự quản lý, điều hành, giám sát của một bên thì được coi là hợp đồng lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 13, khoản 1.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13'], 'evidence_ids': ['EV2-62d02d78acd00348d07b2c8429e0991e8038cc549fb820add0852215234c7db3'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-7ebc42f7d094303cb095cc01e4a2b9dcb26b28113dba3acf40d2504947813cfd — RIGHTS_AND_OBLIGATIONS

Payload SHA256: `2f2e0d502f2908dd2ad83d1bacf56882fc72c46b0c44072ba2aef8af8f2ab1c7`

**Câu hỏi**

Người sử dụng lao động phải giao kết hợp đồng lao động trước hay sau khi nhận người lao động vào làm việc theo khoản 2 Điều 13?

**Câu trả lời**

Điều 13. Hợp đồng lao động

2. Trước khi nhận người lao động vào làm việc thì người sử dụng lao động phải giao kết hợp đồng lao động với người lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 13, khoản 2.

**Scope/risk/limitations**

{'kind': 'RIGHTS_AND_OBLIGATIONS', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13'], 'evidence_ids': ['EV2-fc457020ae99d96a379d9b2b22cad5957405a143589ec02acd120b1e6aaddde1'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-13::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17

```text

Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động
1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động.
2. Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động.
3. Buộc người lao động thực hiện hợp đồng lao động để trả nợ cho người sử dụng lao động.

```

### SFTV2-b5d20bdc7faab5dc4aaca9dc478661c34c6d799dda6830834017414e62b44b25 — ARTICLE_FULL

Payload SHA256: `283effbe2a70797a43ea795a7de223872a72e729ac4e99f14afc6c06177f13f9`

**Câu hỏi**

Điều 17 Bộ luật Lao động nghiêm cấm người sử dụng lao động làm những gì khi giao kết, thực hiện hợp đồng lao động?

**Câu trả lời**

Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động
1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động.
2. Yêu cầu người lao động phải thực hiện biện pháp bảo đảm bằng tiền hoặc tài sản khác cho việc thực hiện hợp đồng lao động.
3. Buộc người lao động thực hiện hợp đồng lao động để trả nợ cho người sử dụng lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 17.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17'], 'evidence_ids': ['EV2-45f44ed33b1653e0294d3f6d91c0c655abcfe94186bf8e330302dac21833d6db'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-18e9a586abf22c7e395c1137f6f98d9f2dcb3460c4162ab4b62a737f2389d81a — CLAUSE_SPECIFIC

Payload SHA256: `338e64a960f5d332a72ddb21cf34b01d172fd827cc26091bef9fb32510956954`

**Câu hỏi**

Khoản 1 Điều 17 Bộ luật Lao động nêu hành vi giữ những giấy tờ bản chính nào là hành vi người sử dụng lao động không được làm?

**Câu trả lời**

Điều 17. Hành vi người sử dụng lao động không được làm khi giao kết, thực hiện hợp đồng lao động

1. Giữ bản chính giấy tờ tùy thân, văn bằng, chứng chỉ của người lao động.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 17, khoản 1.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17'], 'evidence_ids': ['EV2-91a6c1db10b8cf1bd78571f7d73d3a2e4c0bb527138cc041f4df1c13377a797b'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-17::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26

```text

Điều 26. Tiền lương thử việc
Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó.

```

### SFTV2-0f683ae4b22137cb2032a8a8ec7138d4c472b35f3e925227f33fe44ef14c18a9 — RIGHTS_AND_OBLIGATIONS

Payload SHA256: `6d1c8c14d9122253ee79e51b8c6cf73b480c00d9e80dcd07344be026c56678b3`

**Câu hỏi**

Tiền lương thử việc do ai thỏa thuận và ít nhất bằng bao nhiêu phần trăm mức lương của công việc theo Điều 26 Bộ luật Lao động?

**Câu trả lời**

Điều 26. Tiền lương thử việc
Tiền lương của người lao động trong thời gian thử việc do hai bên thỏa thuận nhưng ít nhất phải bằng 85% mức lương của công việc đó.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 26.

**Scope/risk/limitations**

{'kind': 'RIGHTS_AND_OBLIGATIONS', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-26'], 'evidence_ids': ['EV2-9c4a5e1c8b71546c425f86e677af7dbd7b7e8c3a49bafa2c51ea3b7fbdf3abbc'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27

```text

Điều 27. Kết thúc thời gian thử việc
1. Khi kết thúc thời gian thử việc, người sử dụng lao động phải thông báo kết quả thử việc cho người lao động.
Trường hợp thử việc đạt yêu cầu thì người sử dụng lao động tiếp tục thực hiện hợp đồng lao động đã giao kết đối với trường hợp thỏa thuận thử việc trong hợp đồng lao động hoặc phải giao kết hợp đồng lao động đối với trường hợp giao kết hợp đồng thử việc.
Trường hợp thử việc không đạt yêu cầu thì chấm dứt hợp đồng lao động đã giao kết hoặc hợp đồng thử việc.
2. Trong thời gian thử việc, mỗi bên có quyền hủy bỏ hợp đồng thử việc hoặc hợp đồng lao động đã giao kết mà không cần báo trước và không phải bồi thường.

```

### SFTV2-7eb45b8be171b14a008b23091ff329f1f2224a73ddb1a85be85f6efa905daf6a — CONDITIONS

Payload SHA256: `dd9f8adbebfae892ae8cc2fb76a73ae3709bae11e36a97789742fe3ddc330529`

**Câu hỏi**

Khi kết thúc thử việc, người sử dụng lao động phải thông báo và xử lý hợp đồng thế nào nếu thử việc đạt hoặc không đạt yêu cầu theo khoản 1 Điều 27?

**Câu trả lời**

Điều 27. Kết thúc thời gian thử việc

1. Khi kết thúc thời gian thử việc, người sử dụng lao động phải thông báo kết quả thử việc cho người lao động.
Trường hợp thử việc đạt yêu cầu thì người sử dụng lao động tiếp tục thực hiện hợp đồng lao động đã giao kết đối với trường hợp thỏa thuận thử việc trong hợp đồng lao động hoặc phải giao kết hợp đồng lao động đối với trường hợp giao kết hợp đồng thử việc.
Trường hợp thử việc không đạt yêu cầu thì chấm dứt hợp đồng lao động đã giao kết hoặc hợp đồng thử việc.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 27, khoản 1.

**Scope/risk/limitations**

{'kind': 'CONDITIONS', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27'], 'evidence_ids': ['EV2-8bb08726f3cdf46dc5eefa85c5ac76de6a61eacf9ebbc1b772ca9cab0cad4179'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-3d3682fae22a5d2666cb3b0e4b1d408241d005ed1af71197a6feac7f4beadaec — RIGHTS_AND_OBLIGATIONS

Payload SHA256: `af747468066c39fedd1cd05ff894ef0d3424c2add7a4fad96e8f7ba69ef8fc40`

**Câu hỏi**

Trong thời gian thử việc, quyền hủy bỏ hợp đồng của mỗi bên gắn với yêu cầu báo trước và bồi thường như thế nào theo khoản 2 Điều 27?

**Câu trả lời**

Điều 27. Kết thúc thời gian thử việc

2. Trong thời gian thử việc, mỗi bên có quyền hủy bỏ hợp đồng thử việc hoặc hợp đồng lao động đã giao kết mà không cần báo trước và không phải bồi thường.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 27, khoản 2.

**Scope/risk/limitations**

{'kind': 'RIGHTS_AND_OBLIGATIONS', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27'], 'evidence_ids': ['EV2-81c70504132dcf0920c0b03d4d019c391b55d878ec868629f0a18b38954c5e21'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-III::SEC-1::ART-27::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60

```text

Điều 60. Trách nhiệm của người sử dụng lao động về đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề
1. Người sử dụng lao động xây dựng kế hoạch hằng năm và dành kinh phí cho việc đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề, phát triển kỹ năng nghề cho người lao động đang làm việc cho mình; đào tạo cho người lao động trước khi chuyển làm nghề khác cho mình.
2. Hằng năm, người sử dụng lao động thông báo kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh.

```

### SFTV2-ac9ebe692d1d88ea3363789790d5f7cc6e024c926876befa30144030bc402605 — MULTI_CLAUSE

Payload SHA256: `08f36ee779ce45c781cb559939deff08e907819fecfec6d1675a4f7f560fd42a`

**Câu hỏi**

Theo hai khoản của Điều 60 Bộ luật Lao động, người sử dụng lao động có trách nhiệm gì về kế hoạch, kinh phí đào tạo và thông báo kết quả hằng năm?

**Câu trả lời**

Điều 60. Trách nhiệm của người sử dụng lao động về đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề

1. Người sử dụng lao động xây dựng kế hoạch hằng năm và dành kinh phí cho việc đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề, phát triển kỹ năng nghề cho người lao động đang làm việc cho mình; đào tạo cho người lao động trước khi chuyển làm nghề khác cho mình.

2. Hằng năm, người sử dụng lao động thông báo kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 60, khoản 1, 2.

**Scope/risk/limitations**

{'kind': 'MULTI_CLAUSE', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60'], 'evidence_ids': ['EV2-725084b6dc347ac41b085ca3332b60af4c8a438b732d365c1c93d817c52eaee2', 'EV2-8496cdca35efe414c2b822e77431aec6738fc3194aeab480bab123105d0302f2'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60::CLAUSE-1', 'DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-d06000a4579719002b326db50d9537a01ad0b135ee10bb4052c70207eed3b903 — CLAUSE_SPECIFIC

Payload SHA256: `6265464f733501db2a211d0139625bbba0a0d677d1e0baf467275923a05f773e`

**Câu hỏi**

Hằng năm người sử dụng lao động phải thông báo kết quả đào tạo, bồi dưỡng, nâng cao kỹ năng nghề cho cơ quan nào theo khoản 2 Điều 60?

**Câu trả lời**

Điều 60. Trách nhiệm của người sử dụng lao động về đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề

2. Hằng năm, người sử dụng lao động thông báo kết quả đào tạo, bồi dưỡng, nâng cao trình độ, kỹ năng nghề cho cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 60, khoản 2.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60'], 'evidence_ids': ['EV2-8496cdca35efe414c2b822e77431aec6738fc3194aeab480bab123105d0302f2'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-IV::ART-60::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-155

```text

Điều 155. Thời hạn của giấy phép lao động
Thời hạn của giấy phép lao động tối đa là 02 năm, trường hợp gia hạn thì chỉ được gia hạn một lần với thời hạn tối đa là 02 năm.

```

### SFTV2-eb6b527b7551cf7a685686ae83cb4d3b8a116f16413cb12a53112fed7a97132b — ARTICLE_FULL

Payload SHA256: `e6909b44bb1ef8d141dd22bbf1abb0fa62f509225d8da398cef9ccbf7b558d94`

**Câu hỏi**

Theo Điều 155 Bộ luật Lao động, giấy phép lao động có thời hạn tối đa bao lâu, được gia hạn mấy lần và mỗi lần tối đa bao lâu?

**Câu trả lời**

Điều 155. Thời hạn của giấy phép lao động
Thời hạn của giấy phép lao động tối đa là 02 năm, trường hợp gia hạn thì chỉ được gia hạn một lần với thời hạn tối đa là 02 năm.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 155.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-155'], 'evidence_ids': ['EV2-0e7f304ca093fa6386efbcbfab64bc11529dc052376e1ca79c3f5810dc4ec6a6'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-5c58d2352ead4c2e40b1d3255b2665fbb0552237626ec71e5d7267ce92e18ba6 — CLARIFICATION

Payload SHA256: `08081e016fd21426c8d2874ba2ca90bf2e5fb3eff2bb971e1a899cd6fc1fcef0`

**Câu hỏi**

Tôi muốn đối chiếu thời hạn giấy phép lao động và việc gia hạn theo Điều 155 nhưng chưa nêu trường hợp cụ thể. Cần làm rõ gì?

**Câu trả lời**

Bạn đang hỏi về lần cấp giấy phép hay việc gia hạn? Giấy phép và hồ sơ hiện có ghi ngày cấp, ngày hết hạn hoặc thời hạn nào? Giấy phép đã được gia hạn lần nào chưa; nếu có, thời hạn ghi cho lần gia hạn là gì? Chỉ cần thông tin đang có, không cần tên, số hộ chiếu hoặc mã giấy phép. Chưa đủ dữ kiện để kết luận thời hạn của trường hợp cụ thể; chỉ đối chiếu nguồn snapshot.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 155.

**Scope/risk/limitations**

{'kind': 'CLARIFICATION', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-XI::SEC-3::ART-155'], 'evidence_ids': [], 'clause_ids': [], 'point_ids': [], 'information_gaps': ['subject', 'case_facts'], 'required_dependency_source_ids': [], 'legal_determination': False}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194

```text

Điều 194. Thời hiệu yêu cầu giải quyết tranh chấp lao động tập thể về quyền
1. Thời hiệu yêu cầu hòa giải viên lao động thực hiện hòa giải tranh chấp lao động tập thể về quyền là 06 tháng kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.
2. Thời hiệu yêu cầu Hội đồng trọng tài lao động giải quyết tranh chấp lao động tập thể về quyền là 09 tháng kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.
3. Thời hiệu yêu cầu Tòa án giải quyết tranh chấp lao động tập thể về quyền là 01 năm kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.

```

### SFTV2-2bc4c5e0630819c8ce1b3aabb1521d98765f91bcd05b770d9856f815f6a58119 — MULTI_CLAUSE

Payload SHA256: `8f81cad60d374a9940cda605af2a8bc77dc58849831de9d62b5e8a0dbb6dfed3`

**Câu hỏi**

Điều 194 Bộ luật Lao động quy định thời hiệu yêu cầu hòa giải viên, Hội đồng trọng tài và Tòa án giải quyết tranh chấp lao động tập thể về quyền như thế nào, tính từ mốc nào?

**Câu trả lời**

Điều 194. Thời hiệu yêu cầu giải quyết tranh chấp lao động tập thể về quyền

1. Thời hiệu yêu cầu hòa giải viên lao động thực hiện hòa giải tranh chấp lao động tập thể về quyền là 06 tháng kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.

2. Thời hiệu yêu cầu Hội đồng trọng tài lao động giải quyết tranh chấp lao động tập thể về quyền là 09 tháng kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.

3. Thời hiệu yêu cầu Tòa án giải quyết tranh chấp lao động tập thể về quyền là 01 năm kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 194, khoản 1, 2, 3.

**Scope/risk/limitations**

{'kind': 'MULTI_CLAUSE', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194'], 'evidence_ids': ['EV2-d40167ac78810b5e58b2ed5b2fa9d797c9dcc58294aa8715eff356ce924719ef', 'EV2-ede00fec7773c97e3d9457250fbef18392f4ba5e170fb6beb5ced7512c45c0f0', 'EV2-8165c50ca06ae180cd276b564f1473c1be42189001d37ba3f62a29568b42e7e0'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194::CLAUSE-1', 'DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194::CLAUSE-2', 'DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194::CLAUSE-3'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-7dcaa05cc1927ffefadc7c4828607c2f930620223b3c6c602090baa6af063d57 — CLAUSE_SPECIFIC

Payload SHA256: `84ed5ad1518fcc3224cbe3b6e0ed5b3f29ca82b60db202f702215b3ca376531a`

**Câu hỏi**

Thời hiệu yêu cầu Tòa án giải quyết tranh chấp lao động tập thể về quyền là bao lâu và tính từ khi nào theo khoản 3 Điều 194?

**Câu trả lời**

Điều 194. Thời hiệu yêu cầu giải quyết tranh chấp lao động tập thể về quyền

3. Thời hiệu yêu cầu Tòa án giải quyết tranh chấp lao động tập thể về quyền là 01 năm kể từ ngày phát hiện ra hành vi mà bên tranh chấp cho rằng quyền hợp pháp của mình bị vi phạm.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 194, khoản 3.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194'], 'evidence_ids': ['EV2-8165c50ca06ae180cd276b564f1473c1be42189001d37ba3f62a29568b42e7e0'], 'clause_ids': ['DOC::BLLD_45_2019_QH14::CHAP-XIV::SEC-3::ART-194::CLAUSE-3'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_27_2023_QH15::CHAP-III::SEC-1::ART-23

```text

Điều 23. Căn cứ xây dựng Chiến lược phát triển nhà ở quốc gia
1. Chiến lược phát triển kinh tế - xã hội của đất nước; quy hoạch tổng thể quốc gia.
2. Điều kiện phát triển kinh tế - xã hội của đất nước.
3. Kết quả thực hiện Chiến lược phát triển nhà ở quốc gia kỳ trước; hiện trạng nhà ở.
4. Yêu cầu về phát triển nhà ở cho các đối tượng trong giai đoạn xây dựng Chiến lược phát triển nhà ở quốc gia.

```

### SFTV2-c637ccb84db0d293170e27fabcd565ee567cebfe48557e6e1949d21a5c327591 — ARTICLE_FULL

Payload SHA256: `7c962b78321e01dcfb69d3797bc30db7d6dffe226c3c54222b2303fce810c438`

**Câu hỏi**

Theo Điều 23 Luật Nhà ở, Chiến lược phát triển nhà ở quốc gia được xây dựng trên những căn cứ nào?

**Câu trả lời**

Điều 23. Căn cứ xây dựng Chiến lược phát triển nhà ở quốc gia
1. Chiến lược phát triển kinh tế - xã hội của đất nước; quy hoạch tổng thể quốc gia.
2. Điều kiện phát triển kinh tế - xã hội của đất nước.
3. Kết quả thực hiện Chiến lược phát triển nhà ở quốc gia kỳ trước; hiện trạng nhà ở.
4. Yêu cầu về phát triển nhà ở cho các đối tượng trong giai đoạn xây dựng Chiến lược phát triển nhà ở quốc gia.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 23.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::LUAT_27_2023_QH15::CHAP-III::SEC-1::ART-23'], 'evidence_ids': ['EV2-6709e19ba5cf230812088b60b1caf0d51aa0e19da298c0f23347ea6526806ae3'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-I::ART-14

```text

Điều 14. Phổ cập giáo dục và giáo dục bắt buộc
1. Giáo dục tiểu học là giáo dục bắt buộc. Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em 05 tuổi và phổ cập giáo dục trung học cơ sở.
2. Nhà nước chịu trách nhiệm thực hiện giáo dục bắt buộc trong cả nước; quyết định kế hoạch, bảo đảm các điều kiện để thực hiện phổ cập giáo dục.
3. Mọi công dân trong độ tuổi quy định có nghĩa vụ học tập để thực hiện phổ cập giáo dục và hoàn thành giáo dục bắt buộc.
4. Gia đình, người giám hộ có trách nhiệm tạo điều kiện cho các thành viên của gia đình trong độ tuổi quy định được học tập để thực hiện phổ cập giáo dục và hoàn thành giáo dục bắt buộc.

```

### SFTV2-ec582940b6b4177ea2598e6ddfa2e7fd48c5c6183508973a0cd747dbb23e4fba — CLAUSE_SPECIFIC

Payload SHA256: `07987a0fc3169614d0f44da9ab7d2938d56e838c2cfb1178c6dc9edda3a5efa7`

**Câu hỏi**

Khoản 1 Điều 14 Luật Giáo dục xác định cấp học nào là giáo dục bắt buộc và Nhà nước thực hiện phổ cập những cấp học nào?

**Câu trả lời**

Điều 14. Phổ cập giáo dục và giáo dục bắt buộc

1. Giáo dục tiểu học là giáo dục bắt buộc. Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em 05 tuổi và phổ cập giáo dục trung học cơ sở.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 14, khoản 1.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-14'], 'evidence_ids': ['EV2-2cdb74ebb9d6fda7bb698d3f141b22820636b53bddaeb325ceb8378e5f5fd3a7'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-14::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-1e8975b6e7dab20ec17770c496342fcb4cd9718a543c3d9b77ce1f0d80ed517c — MULTI_CLAUSE

Payload SHA256: `5c287cf800c5a4e6b41657b4111a4b7afb7b066be519b3eb78c335c69e4d201f`

**Câu hỏi**

Theo khoản 2 và khoản 4 Điều 14 Luật Giáo dục, Nhà nước và gia đình hoặc người giám hộ có trách nhiệm gì trong thực hiện phổ cập, giáo dục bắt buộc?

**Câu trả lời**

Điều 14. Phổ cập giáo dục và giáo dục bắt buộc

2. Nhà nước chịu trách nhiệm thực hiện giáo dục bắt buộc trong cả nước; quyết định kế hoạch, bảo đảm các điều kiện để thực hiện phổ cập giáo dục.

4. Gia đình, người giám hộ có trách nhiệm tạo điều kiện cho các thành viên của gia đình trong độ tuổi quy định được học tập để thực hiện phổ cập giáo dục và hoàn thành giáo dục bắt buộc.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 14, khoản 2, 4.

**Scope/risk/limitations**

{'kind': 'MULTI_CLAUSE', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-14'], 'evidence_ids': ['EV2-a63f14c71cb76db59ac061fdb90a8487712583dc4a345ad0e037bc5a9ea2cce0', 'EV2-746dc2ab6fa07da89c69d297b73ddd7f60a4cf9a3cc47ae7a9c7b2ebd1d54f1e'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-14::CLAUSE-2', 'DOC::LUAT_43_2019_QH14::CHAP-I::ART-14::CLAUSE-4'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-I::ART-22

```text

Điều 22. Các hành vi bị nghiêm cấm trong cơ sở giáo dục
1. Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo, cán bộ, người lao động của cơ sở giáo dục và người học.
2. Xuyên tạc nội dung giáo dục.
3. Gian lận trong học tập, kiểm tra, thi, tuyển sinh.
4. Hút thuốc; uống rượu, bia; gây rối an ninh, trật tự.
5. Ép buộc học sinh học thêm để thu tiền.
6. Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng góp tiền hoặc hiện vật.

```

### SFTV2-bea2c749201b21d33439d30b13478134cc971578beaa607a4d6ba743dcfadcf4 — ARTICLE_FULL

Payload SHA256: `4add5f9ee02bf05beab39e32d61db5b155b29ba8d2d80ab8f3ad320977a9d0e0`

**Câu hỏi**

Những hành vi nào bị nghiêm cấm trong cơ sở giáo dục theo đầy đủ Điều 22 Luật Giáo dục?

**Câu trả lời**

Điều 22. Các hành vi bị nghiêm cấm trong cơ sở giáo dục
1. Xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo, cán bộ, người lao động của cơ sở giáo dục và người học.
2. Xuyên tạc nội dung giáo dục.
3. Gian lận trong học tập, kiểm tra, thi, tuyển sinh.
4. Hút thuốc; uống rượu, bia; gây rối an ninh, trật tự.
5. Ép buộc học sinh học thêm để thu tiền.
6. Lợi dụng việc tài trợ, ủng hộ giáo dục để ép buộc đóng góp tiền hoặc hiện vật.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 22.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-22'], 'evidence_ids': ['EV2-60cb4df77880c6be6009f9272961d00d4e2e44c529a39a91aaff8f8caa5c97ac'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-d84a27909013034f7fae022002c62820f79eab59b4750d3dadae8fcdbca8f086 — CLAUSE_SPECIFIC

Payload SHA256: `e377a09aa06ec69fbe01a3cd02d49d99979826e19db60223c1d9648af2e606a1`

**Câu hỏi**

Điều 22 Luật Giáo dục quy định thế nào về hành vi ép buộc học sinh học thêm để thu tiền tại khoản 5?

**Câu trả lời**

Điều 22. Các hành vi bị nghiêm cấm trong cơ sở giáo dục

5. Ép buộc học sinh học thêm để thu tiền.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 22, khoản 5.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-22'], 'evidence_ids': ['EV2-b6f5111d103acc186ffe1317eac2f9c7af33bd2b3de41a2c85e29b59f82474c0'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-I::ART-22::CLAUSE-5'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-23

```text

Điều 23. Vị trí, vai trò và mục tiêu của giáo dục mầm non
1. Giáo dục mầm non là cấp học đầu tiên trong hệ thống giáo dục quốc dân, đặt nền móng cho sự phát triển toàn diện con người Việt Nam, thực hiện việc nuôi dưỡng, chăm sóc, giáo dục trẻ em từ 03 tháng tuổi đến 06 tuổi.
2. Giáo dục mầm non nhằm phát triển toàn diện trẻ em về thể chất, tình cảm, trí tuệ, thẩm mỹ, hình thành yếu tố đầu tiên của nhân cách, chuẩn bị cho trẻ em vào học lớp một.

```

### SFTV2-7bb2f3b3ffb3b965a03c6e6a9a30b76cc9b76d8c6029444ebb6eb0c05c7fb1c4 — CLAUSE_SPECIFIC

Payload SHA256: `509742f01eea2f313e42b8df02e4f30a5481df04a600256538d8ef86121496bf`

**Câu hỏi**

Theo khoản 1 Điều 23 Luật Giáo dục, giáo dục mầm non có vị trí nào và thực hiện nuôi dưỡng, chăm sóc, giáo dục trẻ trong khoảng tuổi nào?

**Câu trả lời**

Điều 23. Vị trí, vai trò và mục tiêu của giáo dục mầm non

1. Giáo dục mầm non là cấp học đầu tiên trong hệ thống giáo dục quốc dân, đặt nền móng cho sự phát triển toàn diện con người Việt Nam, thực hiện việc nuôi dưỡng, chăm sóc, giáo dục trẻ em từ 03 tháng tuổi đến 06 tuổi.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 23, khoản 1.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-23'], 'evidence_ids': ['EV2-3e00ec343754ba7618545cf0cf3f2c6c908c8782cffcdd8c38a7a1dc2aaf2f1c'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-23::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-05e63388013fadb7737cc31a69c4bc148ef70b3acc549f3f6b0eabf6c57f53eb — CLAUSE_SPECIFIC

Payload SHA256: `fe09693b548fd2cdb32086b0beb5dc198f59c661f5eeefb3c35118941a63d15d`

**Câu hỏi**

Khoản 2 Điều 23 Luật Giáo dục nêu những mục tiêu phát triển và chuẩn bị gì cho trẻ em ở giáo dục mầm non?

**Câu trả lời**

Điều 23. Vị trí, vai trò và mục tiêu của giáo dục mầm non

2. Giáo dục mầm non nhằm phát triển toàn diện trẻ em về thể chất, tình cảm, trí tuệ, thẩm mỹ, hình thành yếu tố đầu tiên của nhân cách, chuẩn bị cho trẻ em vào học lớp một.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 23, khoản 2.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-23'], 'evidence_ids': ['EV2-07495896b799b0bf5698a11faf6f125b0cf4ca02cd2f290376b8922b2daaab23'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-23::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24

```text

Điều 24. Yêu cầu về nội dung, phương pháp giáo dục mầm non
1. Nội dung giáo dục mầm non phải bảo đảm phù hợp với sự phát triển tâm sinh lý của trẻ em; hài hòa giữa bảo vệ, chăm sóc, nuôi dưỡng với giáo dục trẻ em; phát triển toàn diện về thể chất, tình cảm, kỹ năng xã hội, trí tuệ, thẩm mỹ; tôn trọng sự khác biệt; phù hợp với các độ tuổi và liên thông với giáo dục tiểu học.
2. Phương pháp giáo dục mầm non được quy định như sau:
a) Giáo dục nhà trẻ phải tạo điều kiện thuận lợi cho trẻ em được tích cực hoạt động, vui chơi, tạo sự gắn bó giữa người lớn với trẻ em; kích thích sự phát triển các giác quan, cảm xúc và các chức năng tâm sinh lý;
b) Giáo dục mẫu giáo phải tạo điều kiện cho trẻ em được vui chơi, trải nghiệm, tìm tòi, khám phá môi trường xung quanh bằng nhiều hình thức, đáp ứng nhu cầu, hứng thú của trẻ em.

```

### SFTV2-f773bad0eb23b4d617ba46c5e538bb74f8da2e625ab8c611013769fd1e0e5926 — POINT_SPECIFIC

Payload SHA256: `21da47f10cd5533e4e0fa5816119b68a0b8326ea9e5d8c913e57add71c1d8053`

**Câu hỏi**

Điểm a khoản 2 Điều 24 Luật Giáo dục yêu cầu phương pháp giáo dục nhà trẻ tạo điều kiện cho trẻ hoạt động và phát triển như thế nào?

**Câu trả lời**

Điều 24. Yêu cầu về nội dung, phương pháp giáo dục mầm non

2. Phương pháp giáo dục mầm non được quy định như sau:

a) Giáo dục nhà trẻ phải tạo điều kiện thuận lợi cho trẻ em được tích cực hoạt động, vui chơi, tạo sự gắn bó giữa người lớn với trẻ em; kích thích sự phát triển các giác quan, cảm xúc và các chức năng tâm sinh lý;

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 24, khoản 2, điểm a.

**Scope/risk/limitations**

{'kind': 'POINT_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24'], 'evidence_ids': ['EV2-84ae164b7ac2f07425d35a860a8823c46dee0d11855caa61384c97f822b621af'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24::CLAUSE-2'], 'point_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24::CLAUSE-2::POINT-a'], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-a866bfb5d9dd11dda3b6b467a0d6aa2bed4a1fa862c80d4a60d97ee6753ef96b — POINT_SPECIFIC

Payload SHA256: `4a77b55bac77c384aa8e0872e7e187635831e71f7800d406e5b6780585325521`

**Câu hỏi**

Phương pháp giáo dục mẫu giáo tại điểm b khoản 2 Điều 24 Luật Giáo dục phải tạo điều kiện vui chơi, trải nghiệm, khám phá ra sao?

**Câu trả lời**

Điều 24. Yêu cầu về nội dung, phương pháp giáo dục mầm non

2. Phương pháp giáo dục mầm non được quy định như sau:

b) Giáo dục mẫu giáo phải tạo điều kiện cho trẻ em được vui chơi, trải nghiệm, tìm tòi, khám phá môi trường xung quanh bằng nhiều hình thức, đáp ứng nhu cầu, hứng thú của trẻ em.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 24, khoản 2, điểm b.

**Scope/risk/limitations**

{'kind': 'POINT_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24'], 'evidence_ids': ['EV2-a64242ba8c04696b19324d5f117b06c55f4a99866eb4c4a32f2047f2488ad9bb'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24::CLAUSE-2'], 'point_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-24::CLAUSE-2::POINT-b'], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-26

```text

Điều 26. Cơ sở giáo dục mầm non
Cơ sở giáo dục mầm non bao gồm:
1. Nhà trẻ, nhóm trẻ độc lập nhận trẻ em từ 03 tháng tuổi đến 03 tuổi;
2. Trường mẫu giáo, lớp mẫu giáo độc lập nhận trẻ em từ 03 tuổi đến 06 tuổi;
3. Trường mầm non, lớp mầm non độc lập là cơ sở giáo dục kết hợp nhà trẻ và mẫu giáo, nhận trẻ em từ 03 tháng tuổi đến 06 tuổi.

```

### SFTV2-4a05b0066abd88a3d7101a78f329d4f7c279006eebeb292b3e309b5de42265f1 — ARTICLE_FULL

Payload SHA256: `ec9adf631fdc6fdfc314946150fac8f38db16737bf19082922ecb4575a513745`

**Câu hỏi**

Điều 26 Luật Giáo dục liệt kê những loại cơ sở giáo dục mầm non nào và khoảng tuổi trẻ em mà từng loại tiếp nhận?

**Câu trả lời**

Điều 26. Cơ sở giáo dục mầm non
Cơ sở giáo dục mầm non bao gồm:
1. Nhà trẻ, nhóm trẻ độc lập nhận trẻ em từ 03 tháng tuổi đến 03 tuổi;
2. Trường mẫu giáo, lớp mẫu giáo độc lập nhận trẻ em từ 03 tuổi đến 06 tuổi;
3. Trường mầm non, lớp mầm non độc lập là cơ sở giáo dục kết hợp nhà trẻ và mẫu giáo, nhận trẻ em từ 03 tháng tuổi đến 06 tuổi.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 26.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-26'], 'evidence_ids': ['EV2-08243d7cefc06b3039b071230c30d6345faa3766363d7b5ebc088e42473837b7'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-93608a2813d09e5c061c2e61279c890d3a50ebbad3966ea283639bbf2fbab2bb — CLARIFICATION

Payload SHA256: `5ee166ef159654145ad867a29602b4380357f9706e577285bdd89524b6c72b59`

**Câu hỏi**

Tôi muốn tìm hiểu loại cơ sở giáo dục mầm non theo Điều 26 Luật Giáo dục nhưng chưa nêu độ tuổi hoặc loại cơ sở. Cần cho biết thêm gì?

**Câu trả lời**

Bạn đang hỏi về nhà trẻ/nhóm trẻ độc lập, trường mẫu giáo/lớp mẫu giáo độc lập hay trường mầm non/lớp mầm non độc lập? Trẻ ở độ tuổi bao nhiêu, tính theo tháng hay năm? Bạn muốn tra cứu khoảng tuổi chung hay đối chiếu một loại cơ sở cụ thể? Không cần họ tên, ngày sinh đầy đủ hoặc thông tin định danh của trẻ. Chưa kết luận trường hợp cụ thể được tiếp nhận; chỉ làm rõ dữ kiện để đối chiếu snapshot.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 26.

**Scope/risk/limitations**

{'kind': 'CLARIFICATION', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-1::ART-26'], 'evidence_ids': [], 'clause_ids': [], 'point_ids': [], 'information_gaps': ['subject', 'case_facts'], 'required_dependency_source_ids': [], 'legal_determination': False}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-33

```text

Điều 33. Cơ sở giáo dục phổ thông
Cơ sở giáo dục phổ thông bao gồm:
1. Trường tiểu học;
2. Trường trung học cơ sở;
3. Trường trung học phổ thông;
4. Trường phổ thông có nhiều cấp học.

```

### SFTV2-fde31f2de89d6b487fe20421896b85adf078830a4b896ab0fd1180cbe56b3642 — ARTICLE_FULL

Payload SHA256: `d46140af03581e8d7f994db8602b3ee97ec7d18fe21063334c94cff37ae8205a`

**Câu hỏi**

Những loại trường nào là cơ sở giáo dục phổ thông theo Điều 33 Luật Giáo dục?

**Câu trả lời**

Điều 33. Cơ sở giáo dục phổ thông
Cơ sở giáo dục phổ thông bao gồm:
1. Trường tiểu học;
2. Trường trung học cơ sở;
3. Trường trung học phổ thông;
4. Trường phổ thông có nhiều cấp học.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 33.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-2::ART-33'], 'evidence_ids': ['EV2-ee702cfafba6f91f6cf5e441dd98ee581b40fa53f333cce2f56ecd2ee2ef076b'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-4::ART-38

```text

Điều 38. Các trình độ đào tạo giáo dục đại học
Giáo dục đại học đào tạo trình độ đại học, trình độ thạc sĩ, trình độ tiến sĩ.

```

### SFTV2-e6c52efe3c82bb686e9de3e6a04dddd67fed96700e79a0b0efc7c2db4df9bd0c — ARTICLE_FULL

Payload SHA256: `1a1289e0dfba0ffdcff48543f25afd2fba1f4e6e41139ade3bcae9173ad6f482`

**Câu hỏi**

Giáo dục đại học gồm những trình độ đào tạo nào theo Điều 38 Luật Giáo dục?

**Câu trả lời**

Điều 38. Các trình độ đào tạo giáo dục đại học
Giáo dục đại học đào tạo trình độ đại học, trình độ thạc sĩ, trình độ tiến sĩ.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 38.

**Scope/risk/limitations**

{'kind': 'ARTICLE_FULL', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-II::SEC-1::SUBSEC-4::ART-38'], 'evidence_ids': ['EV2-eaa3397ade96916a3a0e97d9da5ad663681465b39fbc86e0562f00a85227e2cb'], 'clause_ids': [], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

## DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90

```text

Điều 90. Trách nhiệm của gia đình
1. Cha mẹ hoặc người giám hộ có trách nhiệm nuôi dưỡng, giáo dục và chăm sóc, tạo điều kiện cho con hoặc người được giám hộ được học tập, thực hiện phổ cập giáo dục, hoàn thành giáo dục bắt buộc, rèn luyện, tham gia các hoạt động của nhà trường; tôn trọng nhà giáo, không được xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo.
2. Các thành viên trong gia đình có trách nhiệm xây dựng gia đình văn hóa, tạo môi trường thuận lợi cho việc phát triển toàn diện về đức, trí, thể, mỹ của con em; người lớn tuổi có trách nhiệm giáo dục, làm gương cho con em, cùng nhà trường nâng cao chất lượng, hiệu quả giáo dục.

```

### SFTV2-8bbc3d774bb4c3a5c0d75c8a39493fbb662ac50d901eaa25372bde41c2fcbc0a — MULTI_CLAUSE

Payload SHA256: `5e2b1e6fecaf5716afd94f37dbc442f0b24f322a00fb516eb5e1b1de2ec2c0e8`

**Câu hỏi**

Theo cả hai khoản Điều 90 Luật Giáo dục, cha mẹ, người giám hộ và các thành viên gia đình có những trách nhiệm giáo dục nào?

**Câu trả lời**

Điều 90. Trách nhiệm của gia đình

1. Cha mẹ hoặc người giám hộ có trách nhiệm nuôi dưỡng, giáo dục và chăm sóc, tạo điều kiện cho con hoặc người được giám hộ được học tập, thực hiện phổ cập giáo dục, hoàn thành giáo dục bắt buộc, rèn luyện, tham gia các hoạt động của nhà trường; tôn trọng nhà giáo, không được xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo.

2. Các thành viên trong gia đình có trách nhiệm xây dựng gia đình văn hóa, tạo môi trường thuận lợi cho việc phát triển toàn diện về đức, trí, thể, mỹ của con em; người lớn tuổi có trách nhiệm giáo dục, làm gương cho con em, cùng nhà trường nâng cao chất lượng, hiệu quả giáo dục.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 90, khoản 1, 2.

**Scope/risk/limitations**

{'kind': 'MULTI_CLAUSE', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90'], 'evidence_ids': ['EV2-21f8d58c86a370cb5b58c1bb5298ebbba893cee7ad5ec9f4b7251888ae957c9b', 'EV2-9161f04e2c47931db95789be2d6f670e0412f90956cfc37bbd5103b71070a17e'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90::CLAUSE-1', 'DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90::CLAUSE-2'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______

### SFTV2-90ffb3b5d16c5d171bca2098b082f4d8ee2ba35805dccdc6cf31ecc8e17a4b95 — CLAUSE_SPECIFIC

Payload SHA256: `c64ee3e5229c227d644d0c80fce74a1b65052e0b03d700529e8c149cf394b1e7`

**Câu hỏi**

Cha mẹ hoặc người giám hộ có trách nhiệm gì với việc học tập, rèn luyện và việc tôn trọng nhà giáo theo khoản 1 Điều 90 Luật Giáo dục?

**Câu trả lời**

Điều 90. Trách nhiệm của gia đình

1. Cha mẹ hoặc người giám hộ có trách nhiệm nuôi dưỡng, giáo dục và chăm sóc, tạo điều kiện cho con hoặc người được giám hộ được học tập, thực hiện phổ cập giáo dục, hoàn thành giáo dục bắt buộc, rèn luyện, tham gia các hoạt động của nhà trường; tôn trọng nhà giáo, không được xúc phạm nhân phẩm, danh dự, xâm phạm thân thể nhà giáo.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 90, khoản 1.

**Scope/risk/limitations**

{'kind': 'CLAUSE_SPECIFIC', 'source_record_ids': ['DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90'], 'evidence_ids': ['EV2-21f8d58c86a370cb5b58c1bb5298ebbba893cee7ad5ec9f4b7251888ae957c9b'], 'clause_ids': ['DOC::LUAT_43_2019_QH14::CHAP-VI::ART-90::CLAUSE-1'], 'point_ids': [], 'information_gaps': [], 'required_dependency_source_ids': [], 'legal_determination': True}; HIGH; source span alignment không là semantic Gold. Historical exposure xemJSONL.

**Người nghiên cứu điền sau khi đọc nguồn**

Decision: ______ (ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW)

Reviewer: ______

Timestamp có timezone: ______

Review scope: ______

Rationale: ______

Remaining limitations: ______
