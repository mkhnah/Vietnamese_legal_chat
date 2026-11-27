# Dependency closure — Task 6.28D.2

**PARTIAL — scope decisions và human/expert review pending.** Không sửa official benchmark hoặc blocklist B.

## Điều 57 NĐ12/2022

Đọc toàn văn Điều 48–57 trong snapshot; `pilot_dependency_resolution.json` lưu full source, raw hash, sample IDs và scoped bindings. Khoản 1 Điều 57 dẫn Điều 48; **khoản 2,3 Điều 49**, Điều 50–56. Không đưa khoản 1 Điều 49 vào tập chủ thể được câu dẫn này yêu cầu. Các quy định xử phạt chi tiết bên trong nguồn không tự trở thành dependencies cho câu hỏi chỉ hỏi chức danh.

- A: Giữ who/office-holder question → 9 required reference records, tổng **38 train samples**, không có validation ở chín nguồn. Direct source chưa thấy theo declared IDs, dependency đã thấy train → mixed exposure. Reserve source-record level cho future v2 là conservative boundary, nội dung evidence scope vẫn giới hạn phần chức danh/khoản2,3 Điều49.
- B: Hỏi đúng danh sách dẫn chiếu literal trong khoản1 Điều57 → không suy tên chức danh, chỉ direct record; có giá trị kiểm citation/reading scope, ít tính compositional hơn A. Đề xuất B cho pilot source-only unseen-by-ID; A phù hợp compositional evaluation ở seen-dependency stratum. **Chưa chọn phương án cuối.**

Candidate reservation bảo toàn A trong lúc chờ lựa chọn, không khiến A unseen với Adapter v1. Sample-level source fingerprints kiểm bằng đúng SFT canonical JSON contract; evidence refs dùng raw UTF-8 contract.

## Điều 2 NĐ97/2023

Đã đọc cả ba Điều của snapshot. Điều1 nhận diện đầy đủ NĐ81/2021/NĐ-CP; Điều2 nguyên văn “Bãi bỏ khoản 3 Điều 31.”; Điều3 transition context tiếp tục dẫn NĐ81. Target candidate là `DOC::ND_81_2021_ND_CP::CHAP-VI::ART-31`, scope khoản3. Identity SOURCE_CONTEXT_ALIGNED nhưng **cần human confirmation**, không chứng thực văn bản hiện hành hoặc bản hợp nhất.

Câu hỏi chỉ nhận diện quy định bị bãi bỏ cần Điều2 + document identity context ở Điều1 (đã blocked), **không cần diễn giải nội dung target**. Target có **2 validation samples**, được ghi nguyên sample IDs/hash. Nếu mở scope sang giải thích nội dung bị bãi bỏ, phải reserve target, gắn seen-validation stratum và review amendment relationship. Candidate hiện tại không tự thêm target chỉ vì thấy cross-reference.

## Sáu pilot khác: minimal sufficient scope

| Pilot | Minimal source set | Không tự mở rộng |
|---|---|---|
| BLDS107 | Điểm a khoản1 + parent lead-in cùng source | Toàn bộ phân loại tài sản/luật khác |
| NĐ81 Điều5 | Cả hai khoản cho nguyên tắc và giới hạn được hỏi | Thủ tục giá/cơ chế tự chủ chi tiết |
| GD86 | Source trực tiếp: dịch vụ và thẩm quyền Chính phủ | Mức giảm/thủ tục cụ thể |
| NĐ74 Điều5 | Khoản3 rule/exception + prohibition; temporal context có trong record | Kết luận hiệu lực hiện hành hoặc toàn văn NĐ38 |
| BLLĐ132 | Các chủ thể nêu tại Điều132 | Mọi nội dung luật ATVSLĐ |
| Nhà ở195 | Tính chất/mức độ + thiệt hại ở mức nhận diện facts | Chế tài/mức bồi thường/quyết định vụ việc |

External và temporal dependencies vẫn được lưu. Chúng không required cho narrow literal scope nhưng sẽ required nếu hỏi rộng hơn. Chưa verified current law.

## Set reconciliation và exposure

**414 + 9 required option-A records + 0 newly discovered whole-source exact aliases = 423 unique candidate IDs.** Intersection required references với old blocked là 0. `reasons_by_source_id` ghi lý do từng ID. Original 414 tuyệt đối không bỏ ID nào. Kết quả tính bằng set union, không hardcode 424.

Exact normalized whole-source body alias scan: bỏ heading, NFC/casefold/whitespace, ≥20 words. Parent/child exact fragment scan riêng trên evidence ≥20 words tìm một cặp Điều48/49; cả hai đã reserve. Không xem một shared clause như full legal identity. Near-source/semantic aliases vẫn UNVERIFIED, nên không gọi closure COMPLETE.

`historical_exposure_report.json` ghi train/validation sample IDs từng nguồn, mixed direct/dependency exposure, unknown external/base exposure và future reservation riêng. Reservation mới không xóa quá khứ và overlap không chứng minh memorization.

Question leakage checks riêng: inventory 2.616 + supplement 10 regression scopes, word-3 Jaccard≥0.8; không exact/near matches. Lineage pre-rewrite được giữ trong `original_pilot`/`supersedes_candidate`, không được xem rewrite là benchmark độc lập mới. Amendment/ref scopes trong resolution artifact. **SEMANTIC LEAKAGE: UNVERIFIED.**

Official answers của cả tám pilot giữ null. Candidate blocklist chưa active cho training, A/B chưa approved, target identity và external law vẫn cần review.
