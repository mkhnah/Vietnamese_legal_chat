# Benchmark scope proposals — quyết định chưa được người nghiên cứu chọn

**Đề xuất:** Điều57 NĐ12 chọn **A** cho mục tiêu multi-source reasoning; Điều2 NĐ97 chọn **IDENTIFY** ở pilot hiện tại. Đây là đề xuất D.3 theo mục tiêu nghiên cứu mới nêu, không sửa khuyến nghị B của báo cáo D.2 đã freeze. Mọi actual decision vẫn null. Không release benchmark hoặc tạo150 câu.

## Điều57 Nghị định12/2022

Nguồn literal khoản1: “Người có thẩm quyền xử phạt quy định tại Điều48; khoản2,3 Điều49; các điều50,51,52,53,54,55 và56 Nghị định này có thể giao cho cấp phó thực hiện thẩm quyền xử phạt vi phạm hành chính.” Xem nguyên văn đầy đủ trong final packet, không dùng đoạn rút gọn này như source fingerprint.

A giữ câu hỏi về người/chức danh. Evidence đủ để lập reference answer candidate nếu đọc chín nguồn bên dưới, nhưng reviewer phải xác nhận việc ánh xạ chức danh và scope, không bổ sung toàn bộ mức phạt/thẩm quyền xử lý trong mỗi điều. Riêng Điều49 chỉ khoản2/3, không đưa chức danh khoản1 vào đáp án.

| Required reference ID | Evidence scope | SFT v1 train samples |
| --- | --- | --- |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-48 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 1 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-49 | Khoản2/3; loại khoản1 | 12 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-50 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 2 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-51 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 3 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-52 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 3 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-53 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 7 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-54 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 7 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-55 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 2 |
| DOC::ND_12_2022_ND_CP::CHAP-V::SEC-1::ART-56 | Phần liệt kê chức danh/subject lead-ins; không suy toàn bộ chế tài | 1 |

Có9 distinct records, **38 train samples**; raw source hashes và sample IDs có trong `holdout_closure_proposal.json`/D.2 inventory. Đã đối chiếu lại fingerprint của cả38 theo SFT JSON-NFC.strip contract. Direct Điều57 unseen theo declared SFT IDs; dependencies seen train → **MIXED_DIRECT_UNSEEN_REFERENCE_SEEN_V1_TRAIN**. Đây là đánh giá tổng hợp nguồn với exposed dependencies, không independent unseen knowledge test. Reservation cho future v2 không thay đổi điều này, không chứng minh Adapter memorization.

B hỏi literal danh sách điều/khoản được dẫn chiếu, không yêu cầu chức danh. B có giá trị kiểm citation và source-scope reading, độ khó và số nguồn thấp hơn; direct source unseen-by-ID không chứng minh semantic/base-model unseen. B là phương án dự phòng nếu người nghiên cứu ưu tiên source-only scope hoặc không thể kiểm reference answer A.

Ưu tiên A vì mục tiêu multi-source reasoning và toàn bộ chín nguồn có trong snapshot. Trade-off: evidence rộng hơn, công review cao hơn, historical independence thấp hơn. Không cần chờ assessor hiểu free text tổng quát để người thật xác nhận reference answer A.

**Người nghiên cứu chọn A/B/đề nghị sửa:** ______. **Reviewer / thời điểm / scope / rationale:** ______.

## Điều2 Nghị định97/2023

Đã đối chiếu đầy đủ ba Điều trong snapshot, không gọi nguồn bên ngoài. Điều1 heading ghi NĐ81/2021/NĐ-CP và định nghĩa tên gọi tắt, Điều2 ghi “Bãi bỏ khoản3 Điều31.”, Điều3 tiếp tục có transition references tới NĐ81. Khoản3 Điều31 của NĐ81 tồn tại trong corpus và phù hợp target context. Kết luận kỹ thuật: **snapshot target identity aligned**, human confirmation PENDING; không xác thực pháp luật hiện hành hoặc tạo văn bản hợp nhất.

IDENTIFY được đề xuất vì câu hiện tại chỉ hỏi quy định nào bị bãi bỏ. Điều2 riêng lẻ không nêu số văn bản đích: cần document identity context từ Điều1 cùng văn bản. Cả hai source records đã trong414 IDs cũ; không cần đọc nội dung khoản bị bãi bỏ để chỉ nhận diện nó. Người nghiên cứu phải chọn liệu reference answer cần nói rõ số văn bản đích; scope này vẫn dùng identity context chứ không thêm nội dung target.

EXPLAIN nội dung khoản bị bãi bỏ cần source target `DOC::ND_81_2021_ND_CP::CHAP-VI::ART-31`, scope khoản3; target có **2 validation samples v1**, đã kiểm fingerprint/source IDs. Nếu hỏi hệ quả áp dụng hoặc hiệu lực hiện tại thì còn cần temporal/implementing dependencies chưa được giải quyết. Không lấy toàn bộ Điều31 hay mọi văn bản dẫn chiếu làm required máy móc.

Với A+IDENTIFY, closure candidate giữ **423**. Nếu chọn EXPLAIN nội dung và thêm đúng target đã xác định, union sẽ **424 trước alias/dependency review bổ sung**; đây là tính union của một phương án khác, không con số target để ép. Chưa áp dụng phương án EXPLAIN.

**Người nghiên cứu chọn IDENTIFY/EXPLAIN/đề nghị sửa:** ______. **Reviewer / thời điểm / scope / rationale:** ______.

## Readiness tám pilot

Không pilot nào là released evaluation gold. Tất cả official answers=null; không dùng câu trả lời của model đang đánh giá làm truth duy nhất. Source text trong final packet là evidence guide, không approved answer.

| Pilot | Quality/scope proposal | Required source records | Dependency/exposure stratum | Reference answer / reviews |
| --- | --- | --- | --- | --- |
| PILOT628C-ARTICLE_FULL | IDENTIFY; ARTICLE_FULL | 2 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-CLAUSE_SPECIFIC | A; CLAUSE_SPECIFIC | 10 | MIXED_DIRECT_UNSEEN_REFERENCE_SEEN_V1_TRAIN_MULTI_SOURCE | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-POINT_SPECIFIC | KEEP_NARROW_SNAPSHOT_SCOPE; POINT_SPECIFIC | 1 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-MULTI_CLAUSE | KEEP_NARROW_SNAPSHOT_SCOPE; MULTI_CLAUSE | 1 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-CONDITIONS | KEEP_NARROW_SNAPSHOT_SCOPE; CONDITIONS | 1 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-EXCEPTIONS | KEEP_NARROW_SNAPSHOT_SCOPE; EXCEPTIONS | 1 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-RIGHTS_AND_OBLIGATIONS | KEEP_NARROW_SNAPSHOT_SCOPE; RIGHTS_AND_OBLIGATIONS | 1 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_LITERAL | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |
| PILOT628C-PRACTICAL_APPLICATION | KEEP_NARROW_SNAPSHOT_SCOPE; PRACTICAL_APPLICATION | 1 | UNSEEN_BY_DECLARED_SFT_IDS_SNAPSHOT_FACT_IDENTIFICATION | EVIDENCE_GUIDE_READY_NOT_AUTHORED_OR_APPROVED; human/expert PENDING |

Các câu literal GD86, BLLĐ132 và BLDS107 hẹp, dễ hơn các câu multi-source/conditions; công bố strata, không báo một average score như mọi câu cùng độ khó. NĐ81 Điều5 cần giữ đủ cả hai khoản và trần; NĐ74 Điều5 cần phân biệt ngoại lệ thỏa thuận khác với điều cấm cắt giảm; Nhà ở195 chỉ hỏi facts cần biết, không kết luận chế tài cho vụ việc chưa có facts. External unresolved chỉ trở thành required khi mở rộng câu hỏi; không reserve cả văn bản dẫn chiếu nếu narrow scope không cần.

Chấp thuận scope, annotated required propositions, reference answer và scoring rubric là quyết định riêng.150 câu là mục tiêu mở rộng sau pilot, không acceptance condition mặc định. Không tự sinh thêm câu hoặc chuyển6.29.
