# 6.29B — Phiếu đọc và quyết định

AI hỗ trợ; SNAPSHOT_ONLY / CANDIDATE_ONLY. Chưa có mẫu được duyệt. Không dùng làm training input.

Đọc nguồn nguyên văn đầu mỗi nhóm trước từng Q/A; đề xuất sửa là lựa chọn thay thế, không cộng thêm mẫu. Các spans/lineage nằm trong JSONL; người nghiên cứu ghi quyết định thật ở CSV, không suy AI ACCEPT là đã duyệt.

Quyết định: ACCEPT_AS_SCOPED / NEEDS_CORRECTION / DEFER / EXCLUDE / NEEDS_EXPERT_REVIEW. Mọi quyết định cần lý do, danh tính, thời gian thực tế theo workflow.

<a id="source-1"></a>

## Nguồn 1: DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XV::SEC-3::SUBSEC-8::ART-346

```text

Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

```

### Mẫu 07 — SFTV2-42bafb34a5cf778fbf9a4a615a78dfd33b79b6c67f950102ea0bb220508ad57d

Nguồn nguyên văn: [nhóm 1](#source-1).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Bộ luật Dân sự số 91/2015/QH13, Điều 346 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Nắm giữ hợp pháp tài sản là đối tượng hợp đồng song vụ; không thực hiện HOẶC thực hiện không đúng nghĩa vụ. Các yếu tố về tài sản/chủ thể là đồng thời.

**Giới hạn:** Không suy quyền/nghĩa vụ khác hoặc thủ tục từ Điều 346.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 10 — SFTV2-4d32278b6ea0c041e048be7978ae4d53efc6232ffae58c0d0c153b8ef69945b1

Nguồn nguyên văn: [nhóm 1](#source-1).

**Câu hỏi gốc**

Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Bộ luật Dân sự số 91/2015/QH13, Điều 346 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Câu trả lời gốc**

Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.

**Đánh giá AI — NEEDS_CORRECTION**

Có quyền chiếm giữ có điều kiện, nhưng không có danh sách mọi nghĩa vụ. Câu hỏi mới xác định đúng chủ thể và quyền giới hạn.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo Điều 346 Bộ luật Dân sự số 91/2015/QH13 trong snapshot, bên nào được chiếm giữ tài sản và quyền đó gắn với những điều kiện gì?

**Đề xuất câu trả lời**

Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.

Type đề xuất: RIGHTS_AND_OBLIGATIONS. Revision: SFTV2-REV-1339486452a60edf4cda5f77a85db7c3a90fb5eb394083c344517e1acc722027. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Nắm giữ hợp pháp tài sản là đối tượng hợp đồng song vụ; không thực hiện HOẶC thực hiện không đúng nghĩa vụ. Các yếu tố về tài sản/chủ thể là đồng thời.

**Giới hạn:** Không suy quyền/nghĩa vụ khác hoặc thủ tục từ Điều 346.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 15 — SFTV2-73e8ce7ab76a3130c0a41cd98da3303ccecab75ebe23b4b30b2435eb77917206

Nguồn nguyên văn: [nhóm 1](#source-1).

**Câu hỏi gốc**

Ở Bộ luật Dân sự số 91/2015/QH13, Điều 346, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Câu trả lời gốc**

Điều 346. Cầm giữ tài sản
Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.

**Đánh giá AI — NEEDS_CORRECTION**

Giữ enum CONDITIONS; tách mục tiêu điều kiện khỏi câu quyền của cùng nguồn. Nguồn ngắn nên cùng đáp án đầy đủ có thể hợp lý, cần researcher quyết định giữ cả hai.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo Điều 346 Bộ luật Dân sự số 91/2015/QH13 trong snapshot, việc cầm giữ tài sản gắn với những điều kiện nào về việc nắm giữ tài sản, hợp đồng và việc thực hiện nghĩa vụ?

**Đề xuất câu trả lời**

Cầm giữ tài sản là việc bên có quyền (sau đây gọi là bên cầm giữ) đang nắm giữ hợp pháp tài sản là đối tượng của hợp đồng song vụ được chiếm giữ tài sản trong trường hợp bên có nghĩa vụ không thực hiện hoặc thực hiện không đúng nghĩa vụ.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 346.

Type đề xuất: CONDITIONS. Revision: SFTV2-REV-916a09dcc2ec20cada8bc0488678703cc7fa136d1d1348f85d8bfbe0e6f07e4a. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Nắm giữ hợp pháp tài sản là đối tượng hợp đồng song vụ; không thực hiện HOẶC thực hiện không đúng nghĩa vụ. Các yếu tố về tài sản/chủ thể là đồng thời.

**Giới hạn:** Không suy quyền/nghĩa vụ khác hoặc thủ tục từ Điều 346.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-2"></a>

## Nguồn 2: DOC::BLDS_91_2015_QH13::PART-thứ ba::CHAP-XVI::SEC-13::ART-564

```text

Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.

```

### Mẫu 03 — SFTV2-28bea2d40ec6bc064b7ce5446a505d8989d4192458dc0773f8dc48b398c48c00

Nguồn nguyên văn: [nhóm 2](#source-2).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Bộ luật Dân sự số 91/2015/QH13, Điều 564 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Khoản 1: đồng ý HOẶC bất khả kháng kèm điều kiện mục đích giao dịch vì lợi ích người ủy quyền không thể thực hiện nếu không ủy quyền lại; khoản 2 giới hạn phạm vi; khoản 3 hình thức phù hợp.

**Giới hạn:** Trích điểm a chỉ là tra cứu điểm; không phải toàn bộ điều kiện đủ cho giao dịch thực tế.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 04 — SFTV2-28d7619dc770aab3661f86b418ca472b78c5713244f05bea123d5ad75ef8bf87

Nguồn nguyên văn: [nhóm 2](#source-2).

**Câu hỏi gốc**

Đọc Bộ luật Dân sự số 91/2015/QH13, Điều 564, cần giữ cả quy tắc và trường hợp loại trừ nào? Trích nguyên văn quy định có ngoại lệ.

**Câu trả lời gốc**

Điều 564. Ủy quyền lại
1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:
a) Có sự đồng ý của bên ủy quyền;
b) Do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
2. Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
3. Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564.

**Đánh giá AI — NEEDS_CORRECTION**

Nguồn nêu trường hợp được phép và giới hạn; “trừ” trong “trường hợp” kích hoạt EXCEPTIONS sai. Không đặt tiền đề có ngoại lệ.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo Điều 564 Bộ luật Dân sự số 91/2015/QH13 trong snapshot, bên được ủy quyền được ủy quyền lại khi nào, và phải giữ giới hạn phạm vi, hình thức nào?

**Đề xuất câu trả lời**

Bên được ủy quyền được ủy quyền lại khi có sự đồng ý của bên ủy quyền; hoặc do sự kiện bất khả kháng nếu không áp dụng ủy quyền lại thì mục đích xác lập, thực hiện giao dịch dân sự vì lợi ích của người ủy quyền không thể thực hiện được.
Việc ủy quyền lại không được vượt quá phạm vi ủy quyền ban đầu.
Hình thức hợp đồng ủy quyền lại phải phù hợp với hình thức ủy quyền ban đầu.

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564.

Type đề xuất: CONDITIONS. Revision: SFTV2-REV-fdaa89ef21cebdce367ba8d9f72a19567a054165bdc6108fec7738561cbbfaf0. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Khoản 1: đồng ý HOẶC bất khả kháng kèm điều kiện mục đích giao dịch vì lợi ích người ủy quyền không thể thực hiện nếu không ủy quyền lại; khoản 2 giới hạn phạm vi; khoản 3 hình thức phù hợp.

**Giới hạn:** Trích điểm a chỉ là tra cứu điểm; không phải toàn bộ điều kiện đủ cho giao dịch thực tế.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 13 — SFTV2-6ac3bd64b61f90ecb7526a44fbf646a03f319e3ad51fe9fd3867f4fc78f518bd

Nguồn nguyên văn: [nhóm 2](#source-2).

**Câu hỏi gốc**

Hãy trích Bộ luật Dân sự số 91/2015/QH13, Điều 564, khoản 1, điểm a và giữ nguyên phần dẫn làm rõ chủ thể, điều kiện của điểm.

**Câu trả lời gốc**

Điều 564. Ủy quyền lại

1. Bên được ủy quyền được ủy quyền lại cho người khác trong trường hợp sau đây:

a) Có sự đồng ý của bên ủy quyền;

Nguồn (snapshot): Bộ luật Dân sự số 91/2015/QH13, Điều 564, khoản 1, điểm a.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Chỉ điểm a: giữ tiêu đề Điều và phần dẫn khoản 1 (bên được ủy quyền); không coi điểm a là điều kiện đủ cho toàn giao dịch, khoản 2,3 không thuộc yêu cầu trích điểm.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Khoản 1: đồng ý HOẶC bất khả kháng kèm điều kiện mục đích giao dịch vì lợi ích người ủy quyền không thể thực hiện nếu không ủy quyền lại; khoản 2 giới hạn phạm vi; khoản 3 hình thức phù hợp.

**Giới hạn:** Trích điểm a chỉ là tra cứu điểm; không phải toàn bộ điều kiện đủ cho giao dịch thực tế.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-3"></a>

## Nguồn 3: DOC::BLLD_45_2019_QH14::CHAP-IV::ART-62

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

### Mẫu 08 — SFTV2-4a3ab842dbfacfb91afe036c6d8fa89df89e1405a01fae24674d80fdd25eaa66

Nguồn nguyên văn: [nhóm 3](#source-3).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Bộ Luật lao động số 45/2019/QH14, Điều 62 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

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

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Khoản 1 có điều kiện đào tạo/nguồn kinh phí, 02 bản/mỗi bên 01; khoản 2 có sáu điểm a,b,c,d,đ,e; khoản 3 có chứng từ và bổ sung chi phí khi đào tạo nước ngoài.

**Giới hạn:** Không suy nghĩa vụ hoàn trả cụ thể hoặc mức tiền khi chưa có dữ kiện/hợp đồng.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 21 — SFTV2-88ae2eb848cbe4ea43c859d9e26a0df5f2c69b30d7ffb3fdc295263d401385df

Nguồn nguyên văn: [nhóm 3](#source-3).

**Câu hỏi gốc**

Hãy trình bày chung các khoản được chỉ rõ tại Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 1, 2, giữ nguyên điều kiện và phạm vi của từng khoản.

**Câu trả lời gốc**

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

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Khoản 1 và 2: có cả điều kiện đào tạo, 02/01 bản và đủ sáu điểm a,b,c,d,đ,e; khoản 3 về chi phí không thuộc yêu cầu.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Khoản 1 có điều kiện đào tạo/nguồn kinh phí, 02 bản/mỗi bên 01; khoản 2 có sáu điểm a,b,c,d,đ,e; khoản 3 có chứng từ và bổ sung chi phí khi đào tạo nước ngoài.

**Giới hạn:** Không suy nghĩa vụ hoàn trả cụ thể hoặc mức tiền khi chưa có dữ kiện/hợp đồng.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 23 — SFTV2-9d4074b9114037b6b1e52669a5b6e4152e3c9fd3d56a437daaa01c5991e418a5

Nguồn nguyên văn: [nhóm 3](#source-3).

**Câu hỏi gốc**

Hãy trích Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 2, điểm a và giữ nguyên phần dẫn làm rõ chủ thể, điều kiện của điểm.

**Câu trả lời gốc**

Điều 62. Hợp đồng đào tạo nghề giữa người sử dụng lao động, người lao động và chi phí đào tạo nghề

2. Hợp đồng đào tạo nghề phải có các nội dung chủ yếu sau đây:

a) Nghề đào tạo;

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 62, khoản 2, điểm a.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Chỉ điểm a: giữ tiêu đề Điều và phần dẫn khoản 2 (nội dung chủ yếu hợp đồng); không nói đây là toàn bộ sáu nội dung, khoản 1,3 ngoài scope.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Khoản 1 có điều kiện đào tạo/nguồn kinh phí, 02 bản/mỗi bên 01; khoản 2 có sáu điểm a,b,c,d,đ,e; khoản 3 có chứng từ và bổ sung chi phí khi đào tạo nước ngoài.

**Giới hạn:** Không suy nghĩa vụ hoàn trả cụ thể hoặc mức tiền khi chưa có dữ kiện/hợp đồng.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-4"></a>

## Nguồn 4: DOC::BLLD_45_2019_QH14::CHAP-V::SEC-3::ART-77

```text

Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.

```

### Mẫu 01 — SFTV2-14a01ee70aec7bb97785ec97f49f76c657f57ae9e47027c4640b707412d74550

Nguồn nguyên văn: [nhóm 4](#source-4).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Bộ Luật lao động số 45/2019/QH14, Điều 77 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 77.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** 10 ngày KỂ TỪ ngày ký; gửi 01 bản đến cơ quan chuyên môn về lao động thuộc UBND cấp tỉnh nơi đặt trụ sở chính.

**Giới hạn:** Không kết luận quá hạn khi chưa biết ngày ký/ngày gửi; không suy chế tài.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 16 — SFTV2-77bda4d363d1c184e82dbdbf02693b2fe4e2b0d8194dc9aef3d3d1435dedb3d0

Nguồn nguyên văn: [nhóm 4](#source-4).

**Câu hỏi gốc**

Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Bộ Luật lao động số 45/2019/QH14, Điều 77 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Câu trả lời gốc**

Điều 77. Gửi thỏa ước lao động tập thể
Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 77.

**Đánh giá AI — NEEDS_CORRECTION**

Enum phù hợp nghĩa vụ nhưng câu gốc gom quyền/được phép quá rộng; hỏi trực tiếp số bản, mốc thời hạn, cơ quan nhận.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Sau khi ký thỏa ước lao động tập thể, theo Điều 77 Bộ luật Lao động số 45/2019/QH14 trong snapshot, người sử dụng lao động tham gia thỏa ước phải gửi bao nhiêu bản, trong thời hạn bao lâu và đến cơ quan nào?

**Đề xuất câu trả lời**

Trong thời hạn 10 ngày kể từ ngày thỏa ước lao động tập thể được ký kết, người sử dụng lao động tham gia thỏa ước phải gửi 01 bản thỏa ước lao động tập thể đến cơ quan chuyên môn về lao động thuộc Ủy ban nhân dân cấp tỉnh nơi đặt trụ sở chính.

Nguồn (snapshot): Bộ Luật lao động số 45/2019/QH14, Điều 77.

Type đề xuất: RIGHTS_AND_OBLIGATIONS. Revision: SFTV2-REV-d7446b8cde9e32c7a31b3e837374baf4fedfce0ae1618c6634e4e06e75db1e29. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** 10 ngày KỂ TỪ ngày ký; gửi 01 bản đến cơ quan chuyên môn về lao động thuộc UBND cấp tỉnh nơi đặt trụ sở chính.

**Giới hạn:** Không kết luận quá hạn khi chưa biết ngày ký/ngày gửi; không suy chế tài.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 19 — SFTV2-7b672f12a1a92fbc1691ad0cda07718c017ea07dfe188c248450e4b8c7956265

Nguồn nguyên văn: [nhóm 4](#source-4).

**Câu hỏi gốc**

Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về Bộ Luật lao động số 45/2019/QH14, Điều 77. Có thể kết luận áp dụng cho tôi ngay không?

**Câu trả lời gốc**

Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.

**Đánh giá AI — NEEDS_CORRECTION**

Hỏi vai trò, đã ký hay chưa, ngày ký/ngày gửi hoặc thời điểm đang hỏi; không tự kết luận trễ hạn.

Không có kết luận pháp lý nên không gán factual coverage; thiếu câu hỏi làm rõ riêng theo nguồn.

**Đề xuất câu hỏi**

Tôi muốn hỏi về việc gửi thỏa ước lao động tập thể theo Điều 77 Bộ luật Lao động số 45/2019/QH14 trong snapshot nhưng chưa nói rõ vai trò và việc ký kết. Bạn cần thông tin gì trước khi đối chiếu?

**Đề xuất câu trả lời**

Bạn đang hỏi với vai trò người sử dụng lao động tham gia thỏa ước, người lao động hay người tra cứu? Thỏa ước đã được ký kết chưa? Nếu đã ký, ngày ký là khi nào, đã gửi hay chưa và bạn đang hỏi tại thời điểm nào? Nếu đã gửi, ngày gửi và nơi nhận là gì? Chưa đủ dữ kiện để kết luận việc gửi của một trường hợp cụ thể đúng hay quá hạn. Không cần cung cấp thông tin định danh cá nhân.

Type đề xuất: CLARIFICATION. Revision: SFTV2-REV-375d278ee764308bd2df54df9c91503fdfd9821339a87872ed0725cbed830a06. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** 10 ngày KỂ TỪ ngày ký; gửi 01 bản đến cơ quan chuyên môn về lao động thuộc UBND cấp tỉnh nơi đặt trụ sở chính.

**Giới hạn:** Không kết luận quá hạn khi chưa biết ngày ký/ngày gửi; không suy chế tài.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-5"></a>

## Nguồn 5: DOC::LUAT_27_2023_QH15::CHAP-VIII::SEC-1::ART-118

```text

Điều 118. Nội dung quản lý, sử dụng nhà ở
1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.
2. Quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử.
3. Quản lý, sử dụng nhà ở thuộc tài sản công.
4. Bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở.

```

### Mẫu 22 — SFTV2-9d3f6074952cf7a86ab945aa601f2223b58add3e7a0c6b07da47d1a7ed70aaaf

Nguồn nguyên văn: [nhóm 5](#source-5).

**Câu hỏi gốc**

Tôi muốn đọc nội dung của Luật Nhà ở số 27/2023/QH15, Điều 118, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Câu trả lời gốc**

Điều 118. Nội dung quản lý, sử dụng nhà ở

1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 118, khoản 1.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Chỉ khoản 1: đủ bốn hành vi lập, lưu trữ, bàn giao, quản lý hồ sơ; không hỏi ba nhóm khác.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Bốn nhóm: hồ sơ; nhà có giá trị nghệ thuật/kiến trúc/văn hóa/lịch sử; tài sản công; bảo hiểm/bảo hành/bảo trì/cải tạo/phá dỡ.

**Giới hạn:** Clarification hỏi nội dung cần tra cứu; không lấy thông tin định danh hay kết luận quyền sử dụng.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 24 — SFTV2-ac5a7d61e7ef75d508c714f081d7caa8cb6c040d88f25b8b28844d3c3008ad46

Nguồn nguyên văn: [nhóm 5](#source-5).

**Câu hỏi gốc**

Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về Luật Nhà ở số 27/2023/QH15, Điều 118. Có thể kết luận áp dụng cho tôi ngay không?

**Câu trả lời gốc**

Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.

**Đánh giá AI — NEEDS_CORRECTION**

Hỏi nhóm nội dung quản lý/sử dụng thay cho chủ thể/thời điểm chung chung không cần thiết.

Không có kết luận pháp lý nên không gán factual coverage; thiếu câu hỏi làm rõ riêng theo nguồn.

**Đề xuất câu hỏi**

Tôi muốn tìm hiểu việc quản lý, sử dụng nhà ở theo Điều 118 Luật Nhà ở số 27/2023/QH15 trong snapshot nhưng chưa nói rõ nội dung. Cần làm rõ vấn đề nào trước?

**Đề xuất câu trả lời**

Bạn muốn hỏi về hồ sơ nhà ở; quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử; nhà ở thuộc tài sản công; hay bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở? Bạn muốn tra cứu nội dung chung hay đang muốn xác định vấn đề quản lý, sử dụng cụ thể nào? Chưa đưa ra kết luận pháp lý cho trường hợp cụ thể; không cần cung cấp tên hoặc địa chỉ nhà.

Type đề xuất: CLARIFICATION. Revision: SFTV2-REV-7b9522b9388b7e282cb0955065865a44ebe201f6523eeff0be07fd285287421c. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Bốn nhóm: hồ sơ; nhà có giá trị nghệ thuật/kiến trúc/văn hóa/lịch sử; tài sản công; bảo hiểm/bảo hành/bảo trì/cải tạo/phá dỡ.

**Giới hạn:** Clarification hỏi nội dung cần tra cứu; không lấy thông tin định danh hay kết luận quyền sử dụng.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 25 — SFTV2-b7c0ca3d932df5e2abc488f4e0b558f3c9bbf73cc9942f6a0952753935f3f073

Nguồn nguyên văn: [nhóm 5](#source-5).

**Câu hỏi gốc**

Nội dung trọn vẹn được ghi tại Luật Nhà ở số 27/2023/QH15, Điều 118 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Câu trả lời gốc**

Điều 118. Nội dung quản lý, sử dụng nhà ở
1. Lập, lưu trữ, bàn giao và quản lý hồ sơ nhà ở.
2. Quản lý, sử dụng nhà ở có giá trị nghệ thuật, kiến trúc, văn hóa, lịch sử.
3. Quản lý, sử dụng nhà ở thuộc tài sản công.
4. Bảo hiểm, bảo hành, bảo trì, cải tạo, phá dỡ nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 118.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Bốn nhóm: hồ sơ; nhà có giá trị nghệ thuật/kiến trúc/văn hóa/lịch sử; tài sản công; bảo hiểm/bảo hành/bảo trì/cải tạo/phá dỡ.

**Giới hạn:** Clarification hỏi nội dung cần tra cứu; không lấy thông tin định danh hay kết luận quyền sử dụng.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-6"></a>

## Nguồn 6: DOC::LUAT_27_2023_QH15::CHAP-X::SEC-7::ART-187

```text

Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.

```

### Mẫu 18 — SFTV2-7a86eb8daf827a91fe95aa3b728e5cadebe10e0f4b57fc7876988efd5d724b8d

Nguồn nguyên văn: [nhóm 6](#source-6).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Luật Nhà ở số 27/2023/QH15, Điều 187 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Phân biệt hợp nhất và theo phần. Theo phần: chỉ phần sở hữu mình, không ảnh hưởng quyền lợi chủ khác VÀ thông báo việc ủy quyền.

**Giới hạn:** Không suy tất cả đồng sở hữu phải đồng ý cho trường hợp theo phần.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 20 — SFTV2-7c8feb20686128b3a45063e46295f9ff8a0cab163644f1d77fc1ed259e460961

Nguồn nguyên văn: [nhóm 6](#source-6).

**Câu hỏi gốc**

Tôi muốn đọc nội dung của Luật Nhà ở số 27/2023/QH15, Điều 187, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Câu trả lời gốc**

Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung

1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187, khoản 1.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Chỉ khoản 1: nhà ở chung hợp nhất và đồng ý của các chủ sở hữu; không chuyển điều kiện sang chung theo phần.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Phân biệt hợp nhất và theo phần. Theo phần: chỉ phần sở hữu mình, không ảnh hưởng quyền lợi chủ khác VÀ thông báo việc ủy quyền.

**Giới hạn:** Không suy tất cả đồng sở hữu phải đồng ý cho trường hợp theo phần.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 27 — SFTV2-cc7caaaddb3b50e05dd7fe62140a6c5f2f66568a6338e2cdd6de09ec33631131

Nguồn nguyên văn: [nhóm 6](#source-6).

**Câu hỏi gốc**

Ở Luật Nhà ở số 27/2023/QH15, Điều 187, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Câu trả lời gốc**

Điều 187. Ủy quyền quản lý nhà ở thuộc sở hữu chung
1. Việc ủy quyền quản lý nhà ở thuộc sở hữu chung hợp nhất phải được các chủ sở hữu nhà ở thuộc sở hữu chung đồng ý.
2. Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187.

**Đánh giá AI — NEEDS_CORRECTION**

Nhắm vào theo phần và giữ cả giới hạn quyền lợi lẫn nghĩa vụ thông báo; không lặp toàn bộ khoản 1 đã có mẫu tra cứu riêng.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo khoản 2 Điều 187 Luật Nhà ở số 27/2023/QH15 trong snapshot, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có thể ủy quyền quản lý phần nhà của mình với những giới hạn và trách nhiệm thông báo nào?

**Đề xuất câu trả lời**

Trường hợp nhà ở thuộc sở hữu chung theo phần, chủ sở hữu nhà ở thuộc sở hữu chung theo phần có quyền ủy quyền cho tổ chức, cá nhân khác quản lý phần nhà ở thuộc quyền sở hữu của mình nhưng không được làm ảnh hưởng đến quyền lợi của chủ sở hữu chung khác; có trách nhiệm thông báo cho chủ sở hữu khác biết việc ủy quyền quản lý nhà ở.

Nguồn (snapshot): Luật Nhà ở số 27/2023/QH15, Điều 187, khoản 2.

Type đề xuất: CONDITIONS. Revision: SFTV2-REV-a344c26fd7a6609c075101dfd3e4b6a0d2182042e3c5b2549918d09c9f42ecae. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Phân biệt hợp nhất và theo phần. Theo phần: chỉ phần sở hữu mình, không ảnh hưởng quyền lợi chủ khác VÀ thông báo việc ủy quyền.

**Giới hạn:** Không suy tất cả đồng sở hữu phải đồng ý cho trường hợp theo phần.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-7"></a>

## Nguồn 7: DOC::LUAT_43_2019_QH14::CHAP-III::SEC-1::ART-57

```text

Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.

```

### Mẫu 02 — SFTV2-289da7695df3c09fb343776b4b894a739fc2779897734144db45bb6e02c66f41

Nguồn nguyên văn: [nhóm 7](#source-7).

**Câu hỏi gốc**

Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Luật Giáo dục số 43/2019/QH14, Điều 57 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Câu trả lời gốc**

Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57.

**Đánh giá AI — NEEDS_CORRECTION**

Nhãn quyền/nghĩa vụ không mô tả đúng vai trò; thu hẹp vào chủ thể thành lập và chức năng tư vấn, bỏ phần tổ chức/hoạt động ngoài câu hỏi.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo khoản 1 Điều 57 Luật Giáo dục số 43/2019/QH14 trong snapshot, ai thành lập hội đồng tư vấn trong nhà trường và hội đồng này giúp hiệu trưởng làm gì?

**Đề xuất câu trả lời**

Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57, khoản 1.

Type đề xuất: CLAUSE_SPECIFIC. Revision: SFTV2-REV-1f99ab375faa2ef2771c39612694dc2a158700355a842695cf57defdb397599a. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Hiệu trưởng thành lập hội đồng để tư vấn giúp thực hiện nhiệm vụ/quyền hạn; khoản 2 dẫn tổ chức/hoạt động theo điều lệ.

**Giới hạn:** Chỉ trả lời nơi quy định tại khoản 2; không mô tả nội dung điều lệ chưa có trong nguồn.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 14 — SFTV2-6c4f750d7b60c33a4aa0083322585d7b049cd0062396f5c0b58febeba69a1266

Nguồn nguyên văn: [nhóm 7](#source-7).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Luật Giáo dục số 43/2019/QH14, Điều 57 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

Điều 57. Hội đồng tư vấn trong nhà trường
1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.
2. Tổ chức và hoạt động của hội đồng tư vấn được quy định trong điều lệ nhà trường.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Hiệu trưởng thành lập hội đồng để tư vấn giúp thực hiện nhiệm vụ/quyền hạn; khoản 2 dẫn tổ chức/hoạt động theo điều lệ.

**Giới hạn:** Chỉ trả lời nơi quy định tại khoản 2; không mô tả nội dung điều lệ chưa có trong nguồn.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 17 — SFTV2-79fa02434d17c943abde2be239741fdf6eb57d06e9cb1565bf961545510ff643

Nguồn nguyên văn: [nhóm 7](#source-7).

**Câu hỏi gốc**

Tôi muốn đọc nội dung của Luật Giáo dục số 43/2019/QH14, Điều 57, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Câu trả lời gốc**

Điều 57. Hội đồng tư vấn trong nhà trường

1. Hội đồng tư vấn trong nhà trường do hiệu trưởng thành lập để tư vấn giúp hiệu trưởng thực hiện nhiệm vụ, quyền hạn của mình.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 57, khoản 1.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Chỉ khoản 1: giữ chủ thể hiệu trưởng, mục đích tư vấn; không hỏi nội dung điều lệ tại khoản 2.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Hiệu trưởng thành lập hội đồng để tư vấn giúp thực hiện nhiệm vụ/quyền hạn; khoản 2 dẫn tổ chức/hoạt động theo điều lệ.

**Giới hạn:** Chỉ trả lời nơi quy định tại khoản 2; không mô tả nội dung điều lệ chưa có trong nguồn.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-8"></a>

## Nguồn 8: DOC::LUAT_43_2019_QH14::CHAP-VIII::SEC-2::ART-106

```text

Điều 106. Nguyên tắc hợp tác quốc tế về giáo dục
Nhà nước mở rộng, phát triển hợp tác quốc tế về giáo dục theo nguyên tắc tôn trọng độc lập, chủ quyền quốc gia, bình đẳng và các bên cùng có lợi.

```

### Mẫu 05 — SFTV2-2a2eb654e5385177ef2b610d8edd8ca1514fde42a34b2aada5709ad3be187882

Nguồn nguyên văn: [nhóm 8](#source-8).

**Câu hỏi gốc**

Hãy trình bày đầy đủ nội dung của Luật Giáo dục số 43/2019/QH14, Điều 106 theo snapshot, gồm cả các đoạn không đánh số.

**Câu trả lời gốc**

Điều 106. Nguyên tắc hợp tác quốc tế về giáo dục
Nhà nước mở rộng, phát triển hợp tác quốc tế về giáo dục theo nguyên tắc tôn trọng độc lập, chủ quyền quốc gia, bình đẳng và các bên cùng có lợi.

Nguồn (snapshot): Luật Giáo dục số 43/2019/QH14, Điều 106.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Tôn trọng độc lập VÀ chủ quyền quốc gia, bình đẳng VÀ các bên cùng có lợi.

**Giới hạn:** Không xác minh hoạt động hợp tác cụ thể.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-9"></a>

## Nguồn 9: DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-74

```text

Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.

```

### Mẫu 09 — SFTV2-4bbdc8fa21542a40cdd6064d6ea39abb8f500e7e611ee389cee51918b5b747ba

Nguồn nguyên văn: [nhóm 9](#source-9).

**Câu hỏi gốc**

Tôi muốn đọc nội dung của Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74, khoản 1, cùng ngữ cảnh bắt buộc của khoản này.

**Câu trả lời gốc**

Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:

1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74, khoản 1.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Chỉ khoản 1: giữ phần dẫn “một trong”, khoảng [10,100) và >=50%; không cần khoản 2,3 cho câu hỏi tra cứu này.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Một trong BA trường hợp (OR). K1: [10,100) VÀ >=50%; K2: [100,1000) VÀ >=30%; K3: >=1000, không tự thêm tỷ lệ.

**Giới hạn:** Trích khoản 1 không được biến thành toàn bộ định nghĩa hoặc kết luận doanh nghiệp cụ thể.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 28 — SFTV2-f0a100a028e904c550f1856ae15025d144aea30db110d2414af4ede1e7ffa72c

Nguồn nguyên văn: [nhóm 9](#source-9).

**Câu hỏi gốc**

Ở Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Câu trả lời gốc**

Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74.

**Đánh giá AI — NEEDS_CORRECTION**

Câu hỏi mới có mục tiêu ngưỡng cụ thể. Giữ toàn bộ ba trường hợp và phần dẫn vì tất cả đều cần cho câu hỏi này; trùng đáp án với ARTICLE_FULL không tự động là lỗi.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo Điều 74 Nghị định số 145/2020/NĐ-CP trong snapshot, những trường hợp nào được coi là người sử dụng lao động có sử dụng nhiều lao động nữ? Nêu đủ ngưỡng số lượng và tỷ lệ tương ứng.

**Đề xuất câu trả lời**

Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74.

Type đề xuất: CONDITIONS. Revision: SFTV2-REV-9e3011d3be1c644e0890747d8fd497647b48d8feab57700d8426773077565252. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Một trong BA trường hợp (OR). K1: [10,100) VÀ >=50%; K2: [100,1000) VÀ >=30%; K3: >=1000, không tự thêm tỷ lệ.

**Giới hạn:** Trích khoản 1 không được biến thành toàn bộ định nghĩa hoặc kết luận doanh nghiệp cụ thể.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 30 — SFTV2-fa5efafc9a962c40c114e4860fd156f8dcda0cbcb77892e332de170d0ffdf5f4

Nguồn nguyên văn: [nhóm 9](#source-9).

**Câu hỏi gốc**

Nội dung trọn vẹn được ghi tại Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Câu trả lời gốc**

Điều 74. Người sử dụng lao động có sử dụng nhiều lao động nữ
Người sử dụng lao động có sử dụng nhiều lao động nữ là người sử dụng lao động thuộc một trong các trường hợp sau đây:
1. Sử dụng từ 10 lao động nữ đến dưới 100 lao động nữ, trong đó số lao động nữ chiếm 50% trở lên so với tổng số lao động.
2. Sử dụng từ 100 lao động nữ đến dưới 1.000 lao động nữ, trong đó số lao động nữ chiếm 30% trở lên so với tổng số lao động.
3. Sử dụng từ 1.000 lao động nữ trở lên.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 74.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Một trong BA trường hợp (OR). K1: [10,100) VÀ >=50%; K2: [100,1000) VÀ >=30%; K3: >=1000, không tự thêm tỷ lệ.

**Giới hạn:** Trích khoản 1 không được biến thành toàn bộ định nghĩa hoặc kết luận doanh nghiệp cụ thể.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-10"></a>

## Nguồn 10: DOC::ND_145_2020_ND_CP::CHAP-IX::SEC-1::ART-76

```text

Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.

```

### Mẫu 06 — SFTV2-2e0a5bafd97f7b38d0f6407dd1625e7c48d65d71aaefb0f6aa901d5c95ee6f5f

Nguồn nguyên văn: [nhóm 10](#source-10).

**Câu hỏi gốc**

Nội dung trọn vẹn được ghi tại Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Câu trả lời gốc**

Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Không phải buồng tắm HAY vệ sinh; các trang bị được liệt kê, quạt HOẶC điều hòa; thuận tiện VÀ che chắn xâm phạm/tầm nhìn, mục đích cho con bú/vắt,trữ sữa.

**Giới hạn:** Không suy mọi doanh nghiệp bắt buộc bố trí phòng hoặc ngưỡng lao động từ Điều 76.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 29 — SFTV2-f9bba0f04f3b2fdda50965d4806905faa8694a8211a757441aed99fc71b7fe13

Nguồn nguyên văn: [nhóm 10](#source-10).

**Câu hỏi gốc**

Các quyền, nghĩa vụ hoặc hành vi được phép, bắt buộc tại Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76 được nguồn trình bày ra sao? Giữ đầy đủ chủ thể và giới hạn.

**Câu trả lời gốc**

Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76.

**Đánh giá AI — NEEDS_CORRECTION**

Reclassify sang tra cứu định nghĩa, không suy nghĩa vụ xây phòng. Nội dung đầy đủ cần thiết nhưng trùng ARTICLE_FULL cùng nguồn: researcher cân nhắc chọn một cách hỏi.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo Điều 76 Nghị định số 145/2020/NĐ-CP trong snapshot, phòng vắt, trữ sữa mẹ được mô tả thế nào về không gian, trang bị, vị trí và sự riêng tư?

**Đề xuất câu trả lời**

Điều 76. Phòng vắt, trữ sữa mẹ
Phòng vắt, trữ sữa mẹ là một không gian riêng tư, không phải buồng tắm hay buồng vệ sinh; có nguồn điện, nước, bàn, ghế, tủ lạnh bảo đảm vệ sinh, quạt hoặc điều hòa; bố trí ở vị trí thuận tiện sử dụng, được che chắn khỏi sự xâm phạm, tầm nhìn của đồng nghiệp và công cộng để lao động nữ có thể cho con bú hoặc vắt, trữ sữa.

Nguồn (snapshot): Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động, Điều 76.

Type đề xuất: ARTICLE_FULL. Revision: SFTV2-REV-533ddd1f984d489f376a05bbf6ea8f698e8d99c377e949be59562c23fbde5aa7. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Không phải buồng tắm HAY vệ sinh; các trang bị được liệt kê, quạt HOẶC điều hòa; thuận tiện VÀ che chắn xâm phạm/tầm nhìn, mục đích cho con bú/vắt,trữ sữa.

**Giới hạn:** Không suy mọi doanh nghiệp bắt buộc bố trí phòng hoặc ngưỡng lao động từ Điều 76.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

<a id="source-11"></a>

## Nguồn 11: DOC::ND_81_2021_ND_CP::CHAP-IV::SEC-1::ART-17

```text

Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.

```

### Mẫu 11 — SFTV2-504ea1568d97c1170796c73d4d8f58749bbc19d7d80fd25c907e55661a4bb21b

Nguồn nguyên văn: [nhóm 11](#source-11).

**Câu hỏi gốc**

Ở Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17, trường hợp và điều kiện áp dụng được nêu trong quy định đầy đủ ra sao? Trích cả quy định để giữ phạm vi điều kiện.

**Câu trả lời gốc**

Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.

Nguồn (snapshot): Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17.

**Đánh giá AI — NEEDS_CORRECTION**

Thay lời dẫn chung bằng cơ chế, nhóm người học và thẩm quyền; giữ yêu cầu công bố sự kiện và mức độ/phạm vi thiệt hại.

Trích đủ raw source nhưng relevance/type cần sửa theo nhận xét và revision, không suy đáp ứng intent từ extractive alignment.

**Đề xuất câu hỏi**

Theo Điều 17 Nghị định số 81/2021/NĐ-CP trong snapshot, việc không thu học phí có thời hạn gắn với sự kiện nào, nhóm người học nào và quyết định của cấp nào?

**Đề xuất câu trả lời**

Điều 17 nêu trường hợp xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố.
Tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định.
Nhóm người học được nêu là trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.

Nguồn (snapshot): Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17.

Type đề xuất: CONDITIONS. Revision: SFTV2-REV-a63fd9d181adf9482ed033ae7108923c6c483d479de0f5c050ad3139dffda0a1. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Sự kiện do cơ quan có thẩm quyền công bố; tùy mức độ/phạm vi thiệt hại; HĐND xem xét quyết định có thời hạn. Không thu không tự động.

**Giới hạn:** Chưa có quyết định địa phương/thời gian cụ thể; chỉ nêu cơ chế snapshot, không kết luận cá nhân được miễn.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 12 — SFTV2-6716ba61d1bc7af0156743a771050f08dbfa94b48dd57e99ad088770500ee8f1

Nguồn nguyên văn: [nhóm 11](#source-11).

**Câu hỏi gốc**

Tôi chưa cung cấp chủ thể và tình huống cụ thể khi hỏi về Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17. Có thể kết luận áp dụng cho tôi ngay không?

**Câu trả lời gốc**

Chưa đủ dữ kiện để kết luận áp dụng cho trường hợp của bạn. Bạn vui lòng cho biết chủ thể liên quan, tình huống cụ thể và điều kiện hoặc thời điểm cần đối chiếu. Câu trả lời này chỉ yêu cầu làm rõ thông tin, chưa đưa ra kết luận pháp lý.

**Đánh giá AI — NEEDS_CORRECTION**

Bổ sung các khoảng trống riêng của nguồn, không dùng cùng một đáp án làm rõ cho mọi điều luật.

Không có kết luận pháp lý nên không gán factual coverage; thiếu câu hỏi làm rõ riêng theo nguồn.

**Đề xuất câu hỏi**

Tôi muốn biết trường hợp của mình có thuộc diện không thu học phí có thời hạn theo Điều 17 Nghị định số 81/2021/NĐ-CP trong snapshot hay không, nhưng chưa nêu thông tin cụ thể. Cần làm rõ những gì?

**Đề xuất câu trả lời**

Bạn thuộc nhóm người học nào: mẫu giáo, phổ thông công lập hay học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông? Bạn đang hỏi về khu vực và khoảng thời gian nào, sự kiện thiên tai, dịch bệnh hoặc bất khả kháng nào? Đã có công bố của cơ quan có thẩm quyền và quyết định không thu học phí của Hội đồng nhân dân cấp tỉnh liên quan chưa; nếu có, bạn có thể cung cấp tên hoặc nội dung quyết định? Chưa đủ dữ kiện để kết luận áp dụng cho bạn. Không cần cung cấp tên, mã học sinh hay thông tin định danh cá nhân.

Type đề xuất: CLARIFICATION. Revision: SFTV2-REV-2f2b3840ac45b3793eeaf5b1a6120393f0b826a58bdb37907f6f8d79f33010de. AI_PROPOSED; HUMAN_REVIEW_REQUIRED. Free-text semantic capability NOT_VERIFIED; không phải Gold, không xác minh hiệu lực hiện hành.

**Điểm cần giữ:** Sự kiện do cơ quan có thẩm quyền công bố; tùy mức độ/phạm vi thiệt hại; HĐND xem xét quyết định có thời hạn. Không thu không tự động.

**Giới hạn:** Chưa có quyết định địa phương/thời gian cụ thể; chỉ nêu cơ chế snapshot, không kết luận cá nhân được miễn.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______

### Mẫu 26 — SFTV2-c4fa74a20487c075f6807e2d1aaefec4e553b292091274ef3574115dc984a02e

Nguồn nguyên văn: [nhóm 11](#source-11).

**Câu hỏi gốc**

Nội dung trọn vẹn được ghi tại Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17 là gì? Giữ cả điều kiện và giới hạn trong nguồn.

**Câu trả lời gốc**

Điều 17. Không thu học phí có thời hạn
Khi xảy ra thiên tai, dịch bệnh, các sự kiện bất khả kháng do cơ quan có thẩm quyền công bố; tùy theo mức độ và phạm vi thiệt hại, Ủy ban nhân dân cấp tỉnh trình Hội đồng nhân dân cấp tỉnh xem xét, quyết định không thu học phí trong thời hạn nhất định đối với trẻ em học mẫu giáo và học sinh phổ thông công lập, học viên học tại cơ sở giáo dục thường xuyên theo chương trình giáo dục phổ thông thuộc vùng bị thiên tai, dịch bệnh, vùng xảy ra các sự kiện bất khả kháng.

Nguồn (snapshot): Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo, Điều 17.

**Đánh giá AI — ACCEPT_AS_SCOPED**

Giữ theo mục tiêu tra cứu có phạm vi rõ; đáp án đủ phần được hỏi và ngữ cảnh cha. Đây là đề xuất AI, chưa phê duyệt.

Yêu cầu toàn Điều: đã đối chiếu phần dẫn, toàn bộ các khoản/điểm và đoạn cuối với raw source; không chỉ suy từ exact match.

**Đề xuất sửa:** Không; giữ mục tiêu tra cứu giới hạn này để người nghiên cứu xem xét.

**Điểm cần giữ:** Sự kiện do cơ quan có thẩm quyền công bố; tùy mức độ/phạm vi thiệt hại; HĐND xem xét quyết định có thời hạn. Không thu không tự động.

**Giới hạn:** Chưa có quyết định địa phương/thời gian cụ thể; chỉ nêu cơ chế snapshot, không kết luận cá nhân được miễn.

**Quyết định người nghiên cứu:** ______

**Lý do / sửa thêm:** ______

**Người duyệt / thời gian:** ______
