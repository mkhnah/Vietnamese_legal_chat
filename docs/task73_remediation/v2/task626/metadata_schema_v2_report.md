# Task 6.26 — Metadata schema v2 và danh tính văn bản

Ngày báo cáo: 23/11/2026 (Asia/Saigon). **PASS cho phạm vi metadata overlay**; không chứng nhận toàn bộ 15 văn bản đã được phê duyệt pháp lý.

## Kết quả

- Metadata schema v2: VALID; đủ 15 bản ghi và mapping 15/15.
- 14 APPROVED về danh tính snapshot và corpus quan sát; 1 NEEDS_REVIEW (QĐ 2699); 0 BLOCKED.
- APPROVED chỉ có nghĩa số hiệu/tên/loại/cơ quan được đối chiếu với metadata portal lưu trữ và provenance local truy xuất/hash được. Không đồng nghĩa chuyên gia xác nhận pháp luật hiện hành, taxonomy hoặc toàn bộ nội dung luật.
- Baseline v1: 673/673 file local khớp SHA-256 trước/sau. Snapshot rộng hơn đầu task có 782 file, gồm 10 file Task 6.25 đang untracked; đối soát cuối task nằm trong verification.json.
- Không sửa file có sẵn, ID, nguồn luật, corpus, SFT, benchmark, index/cache, Adapter hoặc training configuration.

## Root cause và cách xử lý

Catalog v1 dùng một trường title vừa làm tên văn bản vừa chứa nhãn phạm vi dự án. Parser/export/SFT trước đây truyền nhãn đó thành tên pháp luật. Overlay v2 tách official_title/display_title khỏi project_scope; corpus_scope được tính từ parsed records thực tế, không từ tên file hay nhãn dự án.

BLDS giữ catalog_id BLDS_91_2015_QH13 và document_number 91/2015/QH13; official_title/display_title là “Bộ luật Dân sự số 91/2015/QH13”. Nhãn “Chương Hợp đồng thuê tài sản & Đặt cọc” chỉ nằm ở project_scope và legacy_metadata. Corpus_scope phản ánh 689 Điều, 6 Phần; không sửa bất cứ Điều nào.
Luật Nhà ở giữ LUAT_27_2023_QH15 và 27/2023/QH15; nhãn “Chương Hợp đồng thuê nhà ở” được tách khỏi tên chính thức, trong khi corpus có 198 Điều. Thông tư 25 cũng tách nhãn người thuê trọ; 12 văn bản còn lại được đối chiếu riêng, không mặc định đúng từ sự nhất quán của tên v1.

## Kiến trúc và compatibility

1. schemas/legal_metadata_v2.py: contract version 2.0, kiểu/trường bắt buộc, scope approval, serialization/fingerprint xác định, helper chọn APPROVED và legacy_view sao chép đúng toàn bộ bản ghi v1.
2. utils/build_metadata_v2.py: builder metadata-only, opt-in; đọc evidence local, không sửa pipeline v1; ghi mới có O_EXCL/O_NOFOLLOW và directory file descriptors. Không ghi đè output v2 đã có. --check-only không ghi và trả hashes để tái lập.
3. utils/validate_metadata_v2.py: validator độc lập, không import/call builder; đọc lại nguồn, kiểm identity, schema, metadata kế thừa, evidence file/hash, corpus coverage quan sát, source IDs/content fingerprints, mapping và review queue.
4. Artifact mới nằm ở data_pipeline/data/v2/metadata; báo cáo/bằng chứng task nằm trong docs/task73_remediation/v2/task626. Đây là các namespace v2 đã được Task 6.25 cho phép. Không thay đổi tên file kiến trúc đề xuất.
5. legal_topics=[] và UNASSIGNED_PENDING_TAXONOMY trên cả 15 văn bản. collection_domain giữ nguyên labor/education/housing, không được coi là legal topic của mọi Điều. project_scope chỉ là nhãn kế thừa, chưa xác định phạm vi Điều được phép chọn cho SFT.
6. issue_date/effective_date/valid_from/valid_to/version_kind/temporal_scope/current_law_eligible và provenance được copy kiểm soát từ v1; current_law_eligible=false. Toàn bộ unknown/legacy fields, gồm status, relationship và temporal review notes, được giữ nguyên trong legacy_metadata.
7. display_title dùng nguyên official_title đã có bằng chứng, không tự rút gọn hay sửa cách viết từ portal. Giữ tên v1 trong legacy_metadata để round-trip, không để consumer v2 dùng nhầm làm tên chính thức.
8. Fingerprint của catalog record/source identities là hash mới tính trên canonical JSON thực tế, được phân biệt với SHA-256 bytes file và raw_sha256. Không tạo nguồn hoặc hash giả.

## Đối chiếu đủ 15 văn bản

M/A/S: số Điều thân văn bản / bản ghi Điều trong phần đính kèm / bản ghi supplement. Đây là thống kê hiện có, chưa phải chứng nhận đủ toàn bộ lịch sử sửa đổi hoặc phụ lục. Xem observed_parts/observed_chapters/source_record_ids đầy đủ trong JSON.

| Số hiệu | Tên v1 | Tên chính thức / display_title v2 | Phạm vi dự án kế thừa | Corpus thực tế M/A/S | Chuẩn hóa | Tin cậy / trạng thái |
|---|---|---|---|---|---|---|
| 91/2015/QH13 | Bộ luật Dân sự 2015 (Chương Hợp đồng thuê tài sản & Đặt cọc) | Bộ luật Dân sự số 91/2015/QH13 | Chương Hợp đồng thuê tài sản & Đặt cọc; collection=housing | 689/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 45/2019/QH14 | Bộ luật Lao động 2019 | Bộ Luật lao động số 45/2019/QH14 | Không có nhãn hẹp riêng; collection=labor | 220/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 27/2023/QH15 | Luật Nhà ở 2023 (Chương Hợp đồng thuê nhà ở) | Luật Nhà ở số 27/2023/QH15 | Chương Hợp đồng thuê nhà ở; collection=housing | 198/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 34/2018/QH14 | Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học | Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học số 34/2018/QH14 | Không có nhãn hẹp riêng; collection=education | 3/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 43/2019/QH14 | Luật Giáo dục 2019 | Luật Giáo dục số 43/2019/QH14 | Không có nhãn hẹp riêng; collection=education | 115/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 12/2022/NĐ-CP | Nghị định 12/2022/NĐ-CP quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng | Nghị định số 12/2022/NĐ-CP Quy định xử phạt vi phạm hành chính trong lĩnh vực lao động, bảo hiểm xã hội, người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng | Không có nhãn hẹp riêng; collection=labor | 64/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 145/2020/NĐ-CP | Nghị định 145/2020/NĐ-CP quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động | Nghị định số 145/2020/NĐ-CP Quy định chi tiết và hướng dẫn thi hành một số điều của Bộ luật Lao động về điều kiện lao động và quan hệ lao động | Không có nhãn hẹp riêng; collection=labor | 115/18/6 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 38/2022/NĐ-CP | Nghị định 38/2022/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | Nghị định số 38/2022/NĐ-CP Quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | Không có nhãn hẹp riêng; collection=labor | 5/0/1 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 74/2024/NĐ-CP | Nghị định 74/2024/NĐ-CP quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động | Nghị định số 74/2024/NĐ-CP Quy định mức lương tối thiểu đối với người lao động làm việc theo hợp đồng lao động. | Không có nhãn hẹp riêng; collection=labor | 5/0/1 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 81/2021/NĐ-CP | Nghị định 81/2021/NĐ-CP quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | Nghị định số 81/2021/NĐ-CP Quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | Không có nhãn hẹp riêng; collection=education | 33/0/10 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 97/2023/NĐ-CP | Nghị định 97/2023/NĐ-CP sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí... | Nghị định số 97/2023/NĐ-CP Sửa đổi, bổ sung một số điều của Nghị định số 81/2021/NĐ-CP ngày 27 tháng 8 năm 2021 của Chính phủ quy định về cơ chế thu, quản lý học phí đối với cơ sở giáo dục thuộc hệ thống giáo dục quốc dân và chính sách miễn, giảm học phí, hỗ trợ chi phí học tập; giá dịch vụ trong lĩnh vực giáo dục, đào tạo | Không có nhãn hẹp riêng; collection=education | 3/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 2699/QĐ-BCT | Quyết định 2699/QĐ-BCT quy định về giá bán điện | Quyết định quy định về giá bán điện | Không có nhãn hẹp riêng; collection=housing | 4/0/1 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | LIMITED_IDENTITY_EVIDENCE / NEEDS_REVIEW |
| 08/2021/TT-BGDĐT | Thông tư 08/2021/TT-BGDĐT ban hành Quy chế đào tạo trình độ đại học | Thông tư số 08/2021/TT-BGDĐT Ban hành Quy chế đào tạo trình độ đại học | Không có nhãn hẹp riêng; collection=education | 3/22/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 10/2016/TT-BGDĐT | Thông tư 10/2016/TT-BGDĐT ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy | Thông tư số 10/2016/TT-BGDĐT ban hành Quy chế công tác sinh viên đối với chương trình đào tạo đại học hệ chính quy. | Không có nhãn hẹp riêng; collection=education | 3/23/1 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |
| 25/2018/TT-BCT | Thông tư 25/2018/TT-BCT sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT quy định về thực hiện giá bán điện (Quy định giá điện cho người thuê trọ) | Thông tư số 25/2018/TT-BCT Sửa đổi, bổ sung một số điều của Thông tư số 16/2014/TT-BCT ngày 29 tháng 5 năm 2014 của Bộ trưởng Bộ Công Thương quy định về thực hiện giá bán điện | Quy định giá điện cho người thuê trọ; collection=housing | 2/0/0 | title→display_title; scope tách riêng; giữ identity/temporal/provenance | HIGH_SNAPSHOT_IDENTITY / APPROVED |

## Review queue và giới hạn phê duyệt

QD_2699_QD_BCT: giữ official_title kế thừa “Quyết định quy định về giá bán điện”, không bịa tên mới hay số hiệu. Có raw/source artifact và extraction provenance, nhưng thiếu archived detail.json tương đương 14 văn bản còn lại để đối chiếu độc lập các trường danh tính; metadata title trước đây có nhánh fallback. Giữ NEEDS_REVIEW, confidence LIMITED_IDENTITY_EVIDENCE và eligible_for_approved_consumers=false. Cần bước được duyệt riêng để kiểm chứng tên/cơ quan/số hiệu từ artifact gốc hoặc metadata chính thức; không tự nâng APPROVED.
Các review chung cho cả 15 văn bản: hiệu lực hiện hành chưa xác minh độc lập; legal topics chưa có taxonomy; project scope kế thừa chưa có danh sách Điều áp dụng; Adapter/checkpoint/tokenizer Qwen bên ngoài chưa xác minh. Những giới hạn này không bị xóa bởi nhãn APPROVED về danh tính snapshot.
Adapter lịch sử: /content/drive/MyDrive/Legal_Chat_Backup/task73_full/adapter; EXTERNAL_UNVERIFIED. Không truy cập, tải, sao chép hoặc chỉnh sửa.

## Kiểm thử và nghiệm thu thực tế

- 44 tests mới PASS, 0 FAIL/SKIP. Bao phủ schema, từng trường thiếu, sai kiểu, duplicate IDs, sai số hiệu, nhãn phạm vi lọt vào tên, provenance/hash thiếu/sai, cấm suy diễn hiệu lực, taxonomy, source identity/content fingerprints, mapping, legacy round-trip, review promotion/queue, writer fresh-only/symlink/hardlink/traversal và tính tái lập.
- 35 tests Task 6.25 PASS, 0 FAIL/SKIP.
- Existing tests/test_law_metadata.py exit 0; chỉ dùng kết quả như kiểm tra hợp đồng kỹ thuật v1. Các từ “thẩm định” trong output script cũ không được dùng làm chứng nhận pháp lý.
- Read-only regression trên validators production hiện có: validate_source_records cho 1.525 articles + 20 supplements, validate_chunks cho 1.815 chunks và critical_checks đều PASS. Context header v1 vẫn dùng nguyên nhãn v1 và không mutate source; không chạy chunking hoặc embedding.
- Không cài pytest/dependencies. pytest không có trong các Python local đã kiểm tra; không chạy suite pytest cũ và không tính nó là PASS. Không chạy coverage runner cũ vì nó ghi báo cáo v1.
- Builder thật đã tạo đúng bốn artifact. Validator CLI độc lập exit 0; không có lỗi, 14 PASS + 1 REVIEW.
- Validator --require-approved exit 1 đúng như mong đợi vì 1 NEEDS_REVIEW. Không có ý nghĩa toàn bộ 15 đã nghiệm thu.
- Builder --check-only tạo lại cả bốn payload cho cùng SHA-256 với file đã ghi; không ghi file. Chạy lại writer mặc định bị chặn output_already_exists (exit 1 đúng như mong đợi), không overwrite.
- Baseline checker pinned PASS trước/sau; kiểm symlink/hardlink/traversal/resolved path và output namespace trước khi viết code. Git/whitespace/AST và before/after verification được lưu kèm.

## Danh sách file mới

- `data_pipeline/schemas/legal_metadata_v2.py`
- `data_pipeline/utils/build_metadata_v2.py`
- `data_pipeline/utils/validate_metadata_v2.py`
- `tests/test_legal_metadata_v2.py`
- `data_pipeline/data/v2/metadata/law_metadata_v2.json`
- `data_pipeline/data/v2/metadata/metadata_mapping_v1_v2.json`
- `data_pipeline/data/v2/metadata/metadata_validation_report.json`
- `data_pipeline/data/v2/metadata/metadata_review_queue.json`
- `docs/task73_remediation/v2/task626/pre_task_snapshot.json`
- `docs/task73_remediation/v2/task626/test_results.txt`
- `docs/task73_remediation/v2/task626/execution_results.json`
- `docs/task73_remediation/v2/task626/metadata_schema_v2_report.md`
- `docs/task73_remediation/v2/task626/verification.json`

File có sẵn đã sửa: **không có**. Các file Task 6.25 cũ được giữ nguyên.

## Git và rủi ro còn lại

Git HEAD trước/sau: 1887754097a041b5755a90029dd6e86e242a5baf. Trước task có 10 untracked files của Task 6.25; task này thêm 13 file, tổng sau là 23 untracked files. Không có tracked/staged diff; không git add/commit/push.
RAG/BM25/Qdrant/benchmark/SFT v1 vẫn sử dụng metadata v1; overlay chưa được kích hoạt tự động. Task này xử lý root cause trong lớp metadata mới, chưa sửa nhãn đã học trong Adapter hoặc đánh giá lại chất lượng chatbot.
Writer từ chối overwrite và chặn symlink/hardlink, nhưng bốn artifact không phải một giao dịch atomic liên file. Nếu gián đoạn, không sửa/ghi đè để che lỗi; dùng run directory mới và kiểm validator/hash. Baseline guard là preflight/hậu kiểm, không phải OS write lock.

## Đề xuất Task 6.27 — chưa triển khai

Sau phê duyệt: xây resolver opt-in và projection corpus v2 dùng overlay đã được validate, giữ mapping/source IDs và nguyên nội dung quy phạm; chỉ cấp bản ghi APPROVED cho luồng được duyệt, giữ QĐ2699 trong review cho đến khi có evidence. Kiểm parent hierarchy, source-level coverage và content hashes trước khi bàn tới SFT v2. Không tự refresh benchmark, rebuild index hoặc đổi pipeline RAG.

```text
TASK 6.26 STATUS: PASS
METADATA V2 SCHEMA: VALID
DOCUMENTS REVIEWED: 15/15
DOCUMENTS APPROVED: 14/15
V1 BASELINE INTEGRITY: VERIFIED
V1 FILES MODIFIED: 0
SFT DATASET MODIFIED: NO
ADAPTER MODIFIED: NO
TRAINING EXECUTED: NO
READY FOR TASK 6.27: YES
```

READY chỉ nói về điều kiện kỹ thuật để trình duyệt Task 6.27. Dừng sau Task 6.26; không phải quyền tự triển khai hoặc chứng nhận pháp luật hiện hành.
