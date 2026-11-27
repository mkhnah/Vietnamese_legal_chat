# SFT v2 readiness plan — không sinh dataset

## Source inventory có thể tính, và những gì chưa thể gọi eligible

Đã đối chiếu projection approved-only với nguồn có evidence: **1.540 distinct records**. Audit-all có1.545, chênh5 không tự đưa vào training. Candidate reservation423 IDs đều nằm trong approved source set, giữ nguyên414 IDs cũ và9 references của Điều57 phương ánA.

**1.540 − 423 = 1.117 records** là upper-bound candidate pool sau metadata identity policy và declared reservation, **không phải1.117 records đã đủ điều kiện huấn luyện**. Trong đó1.075 non-annex và42 annex records;162 records không có numbered clauses không tự là lỗi hay atomic rules. Metadata approved-only không chứng minh answer quality, current validity, semantic independence hoặc full dependency closure. Reference registry rỗng, approved training samples tại D.3: **0**.

Nếu EXPLAIN NĐ97 được chọn và target Điều31 NĐ81 được thêm (target hiện còn trongpool), upper bound xuống1.116 trước alias/dependency review bổ sung. Đề xuất hiện tại A+IDENTIFY giữ1.117. Không hardcode count sau bước chưa thực hiện; additional alias/parent-child/required-reference review và content quality có thể giảm pool, không có lower-bound yield đáng tin cậy.

| Văn bản | Candidate source records sau declared423 |
| --- | --- |
| 08/2021/TT-BGDĐT | 23 |
| 10/2016/TT-BGDĐT | 20 |
| 12/2022/NĐ-CP | 41 |
| 145/2020/NĐ-CP | 91 |
| 25/2018/TT-BCT | 1 |
| 27/2023/QH15 | 155 |
| 34/2018/QH14 | 1 |
| 38/2022/NĐ-CP | 3 |
| 43/2019/QH14 | 98 |
| 45/2019/QH14 | 173 |
| 74/2024/NĐ-CP | 2 |
| 81/2021/NĐ-CP | 23 |
| 91/2015/QH13 | 485 |
| 97/2023/NĐ-CP | 1 |

## Pilot curation wave và quy mô đề xuất

Đề xuất bắt đầu bằng **tối đa25 distinct source records**: tối đa2 mỗi văn bản còn pool, trong14 document strata hiện có, ba strata chỉ còn1record nên không thể giả25 source groups độc lập. Con số này là review-work budget có thể tính từ `sum(min(2, available_count))`, không25 approved sources hay số samples đã cam kết. Selection cần đọc actual source, grouping dependencies trước, bổ sung nguồn khác chỉ khi một question family/condition thiếu đại diện và có budget được researcher duyệt.

Chỉ viết candidate questions sau khi scope card/evidence coverage được chuẩn bị và được giao nhiệm vụ tạo dữ liệu. Một nguồn có thể chỉ hỗ trợ1question hoặc nhiều objectives khác nhau; không nhân lời hỏi theo template để đạt quota. Number of samples chỉ báo sau curation/review, không suy từ số source records. Pilot actual QA pairs100% reviewer-checked theo policy proposal, rồi đánh giá error modes và khả năng đo base/adapter độc lập trước mở rộng.

Full research training: mở rộng theo source groups thực sự pass metadata, grounding, scope, conditions/exceptions, alias/dependency and review requirements trongpool tối đa1.117. Chưa có cơ sở để hứa full sample count; chỉ giữ kế hoạch/upper bound. D.3 không chạy SFT generator, tạo samples hoặc đánh dấu pool thành dataset.

## Thành phần dữ liệu theo mục tiêu đo, không tỷ lệ template tùy tiện

| Question family | Yêu cầu evidence/review | Split/leakage control |
| --- | --- | --- |
| Single clause/point | Parent lead-in, đúng actor/action, đủ conditions/min/max; không bắt cả điều nếu hỏi hẹp | Point/parent/same source ở cùng partition |
| Full article/multi-clause | Khai báo tập khoản/điểm cần đủ; không chọn một quote đại diện toàn điều | Nhóm các khoản/derivatives cùng source |
| Conditions/exceptions | AND/OR, phạm vi điều kiện, ngoại lệ đúng governed rule; full review high-risk | Required-reference components không chia train/val/benchmark |
| Rights and obligations | Map đúng actor→action/duty/right, quantity/unit/contract basis | Question objectives khác nhau vẫn cùng source group |
| Practical application | Facts đầy đủ hoặc hỏi lại; snapshot-limited reasoning, không bịa chế tài | High-risk100% review, unknown necessary external dependencies defer |
| Negative/clarification | Gắn insufficiency rõ; không tạo false legal assertions như câu trả lời đúng; giả định tình huống phải nói rõ | Scenario/question lineage grouping; không tạo nhiều variants để inflate sample count |
| Nonlegal review advice | Tách notes cho reviewer khỏi legal factual output | Không làm denominator/gold propositions |
| Paraphrase/diversity | Chỉ khi objectives/style cần cho benchmark; preserve coverage, không tùy tiện đặt tỷ lệ | Near questions dùng review candidates, không xóa chỉ vì cùng luật |

Mỗi family cần coverage ở pilot nếu nguồn có nội dung thích hợp. Tỷ trọng full dataset phải dựa trên eligible source availability, intended benchmark strata và observed pilot errors; chưa gán phần trăm. Không ép cả14 văn bản phải có mọi family; làm rõ missing strata thay vì bịa mẫu.

## Source-level split và holdout

1. Freeze candidate/policy được người thật chấp nhận trước khi tạo mẫu. Original corpus/SFT/Adapter giữ nguyên, mọi version mới dùng namespace mới, không ghi đè sft_train/sft_val.
2. Tạo source group graph từ direct record, parent/child derivatives, exact/near alias candidates đã adjudicate, required references trong intended question scope, và amendment/context cần thiết. Không nối toàn bộ luật chỉ vì có một cross-reference; unresolved necessary identity/dependency → defer.
3. Loại holdout direct/required closure trước split; nếu một connected component chạm holdout thì reserve/defer cả component theo quyết địnhreview. Giữ metadata về historically seen v1 train/val; nguồn từng thấy không được gọi unseen đối với Adapterv1. Unknown semantic/base-model exposure vẫn unknown.
4. Split deterministic theo source-group IDs, seed/version và strata; đủ groups mới cân train/val. Không hứa một tỷ lệ80/20 hay counts trước khi biết group sizes. Strata chỉ1source/group không thể xuất hiện cảtrain/val độc lập; công bố thiếu đại diện hoặc leave-group/document-out theo thiết kế riêng.
5. Freeze validation để model selection; independent benchmark có reference/rubric reviewed riêng, source holdout, không lấy cùng model làm sole truth. Tám pilot và mục tiêu150 câu không phải samples được generator tạo trongD.3.
6. Kiểm exact/near question/text, lineage, parent-child, amendment/ref and alias exposure trước versioned release. Semantic leakage UNVERIFIED nếu không có reviewer/method đủ căn cứ; không dùng lexical clear để chứng nhận semantic independence.

## Review throughput và điều kiện sẵn sàng

Ghi số source/QA pairs đã duyệt, lỗi critical theofamily, thời gian review và subgroup sizes trong pilot; dùng chúng để chọn review budget/sampling/confidence mục tiêu cho full dataset. Nếu chưa có expertise reviewer, giới hạn hoặc loại legal interpretation phức tạp; không giả định người nghiên cứu là chuyên gia độc lập. Source snapshots có relationships/replacements chưa được xác minh hiện hành, nên snapshot-only scope phải đi theo mọi exported metadata/report sau này.

Hiện chỉ **PLAN READY**, không training-ready. Cần actual scope decisions, người review thực tế, closure freeze và approval/release path được chấp nhận. Không được sinh training dataset hoặc chuyển6.29 từ kế hoạch này khi chưa có lệnh tiếp theo.
