# Task 7.3A – Remediation 6.27: Corpus resolver & projection v2

Ngày nghiệm thu: 2026-11-23 (Asia/Ho_Chi_Minh). Kết quả: **PASS trong phạm vi kỹ thuật của Task 6.27**.

## 1. Kết quả và phạm vi

Resolver nối được **1.545/1.545 source records** của 15 văn bản: 1.525 article records và 20 supplements. Approved-only có **1.540** records (1.521 articles + 19 supplements); audit-all có **1.545** records. Năm records của QĐ 2699/QĐ-BCT (4 articles + 1 supplement) được loại có giải trình khỏi approved-only; audit-all giữ nguyên NEEDS_REVIEW.

Không có missing metadata, duplicate source ID, orphan record, hierarchy mismatch hoặc content fingerprint mismatch trong snapshot được kiểm tra. Validator độc lập đã đọc lại artifact thật trên đĩa và PASS cả hai mode. **119 tests PASS, 0 FAIL, 0 SKIP**. SHA-256 của cả 14 artifact giống nhau khi dựng lại bằng --check-only sau publication.

APPROVED chỉ nói về danh tính văn bản trong snapshot. Không chứng nhận hiệu lực pháp luật hiện hành, tính đầy đủ của toàn bộ quy phạm, hoặc điều kiện đưa thẳng vào huấn luyện. Tất cả current_law_eligible giữ false; toàn bộ audit-all có eligible_for_approved_consumers=false.

## 2. Preflight, baseline và Git

- Repository: /Users/minhkhanhnguyen/Downloads/Legal_Chat.
- HEAD trước/sau: b0fea0f4a6311e771cd330a7a824aab7e736afaf.
- Git trước task sạch. HEAD này đã chứa Task 6.26; không đưa HEAD về commit tại thời điểm đóng băng Task 6.25.
- Baseline manifest: docs/task73_remediation/v1_baseline/baseline_manifest.json.
- Trusted manifest SHA-256: 7040934cd00eb92995be9695cb9349c028b851c1ca0ed3c4c3df04dd22c03c36.
- Baseline checker trước/sau PASS đối với **673/673 file local**; violations=[].
- Metadata v2 validator trước task PASS: 15 documents, 14 APPROVED và 1 NEEDS_REVIEW; mapping, review queue và saved validation report khớp.
- Snapshot trước mọi lần ghi của task có **795 file có trước** (không gồm Git internals, môi trường, caches, secret env files). Hash/size sau task khớp 795/795; không có file có trước bị sửa hoặc xóa. Snapshot này bổ sung cho baseline 673 file, không thay thế hay tái định nghĩa baseline.
- Preflight cả 14 output artifact và 5 đường dẫn báo cáo: fresh-only, canonical path, không alias/traversal, không symlink/hardlink đến v1. Writer mở từng directory bằng O_DIRECTORY|O_NOFOLLOW và file bằng O_EXCL|O_NOFOLLOW.
- Git diff đối với tracked files rỗng; 24 file mới, chưa stage/commit/push. Không sửa todo.md vì yêu cầu task chỉ cho phép bổ sung module/tests và namespace artifact/báo cáo v2.
- Kiểm tra cú pháp 5 file Python mới và kiểm tra whitespace tất cả file mới PASS. Git diff thông thường không hiển thị nội dung untracked; danh sách và hash các file mới nằm trong verification.json.

Bằng chứng gốc: pre_task_snapshot.json, execution_results.json, test_results.txt và verification.json trong cùng thư mục báo cáo.

## 3. Kiến trúc opt-in

Immutable source JSONL + AST v1
→ validated metadata v2 + checked identity mapping
→ read-only resolver theo ID
→ projection theo policy từng mode
→ independent validator
→ fresh-only publication vào namespace riêng.

Consumer RAG/SFT v1 không được đổi import hay đường dẫn. Việc dùng projection v2 phải được bật rõ ràng ở task sau.

Input chính:
- data_pipeline/data/law_metadata.json.
- Parsed legal articles và supplements được xác định qua constants ARTICLES/SUPPLEMENTS của Task 6.26; có 1.525 và 20 records.
- 15 parsed AST trong data_pipeline/data/02_cleaned/parsed_trees/.
- Bốn artifact metadata v2 tại data_pipeline/data/v2/metadata/.
- data_pipeline/data/validation/expected_articles.json.
- Cleaned source files và baseline manifest đã pin.

Input references trong manifest lưu đường dẫn, size và SHA-256 của catalog, JSONL nguồn, metadata v2, AST, expected articles, cleaned files và baseline manifest. Baseline bảo vệ thêm evidence closure v1. Không tải nguồn luật bên ngoài.

Resolver liên kết law_id (số hiệu nguồn) với document_number đã kiểm chứng; catalog_id v1/v2 và danh sách source_record_ids phải nhất quán và duy nhất. document_component_id và root AST DOC::<catalog_id> phải khớp. record_id của article nối đúng node_id của AST. Tên văn bản và tên file không là khóa xác định danh tính; legacy file path chỉ dùng để đọc artifact đã được hash.

Source order giữ nguyên thứ tự dòng của articles JSONL rồi supplements JSONL, cùng thứ tự children trong AST. Thiếu metadata/parent, mapping mâu thuẫn, ID trùng hoặc fingerprint sai gây FAIL; không tạo nội dung để lấp chỗ thiếu.

## 4. Mapping schema có bằng chứng

| Trường projection | Nguồn / hợp đồng |
|---|---|
| source_record_id | record_id nguyên bản; không đổi ID |
| catalog_id, document_number | Metadata v2 + mapping v1/v2 + ownership source_record_ids |
| official_title, display_title | Metadata v2 đã validate; không dùng law_name legacy để suy ra phạm vi |
| collection_domain, legal_topics | Metadata v2; không tự phân loại lại |
| article_number | article_number nguồn, kể cả giá trị null thực tế của supplement nếu có |
| full_content | full_content nguồn, không strip/normalize/sửa dấu câu/Unicode |
| content_fingerprint | SHA-256 của UTF-8 full_content, phải bằng source_content_sha256 |
| hierarchy.source_fields | Các trường cấu trúc có thật trong JSONL: record_type, article_title, part, chapter, section, is_annex, annex_title, context_path, clauses, unit_number, content_kind, template_id nếu tồn tại |
| hierarchy.ancestor_nodes / source_node | Article: ancestor path thực tế và toàn bộ subtree AST của article, giữ Phần/Chương/Mục/Tiểu mục/Điều/Khoản/Điểm và nested nodes |
| hierarchy.document_node / supplement_anchor | Supplement: root document có thật + cleaned source path/span/title có thật; không tạo Điều hoặc parent giả |
| source_provenance | Các trường nguồn ngoài identity/display/body/structural fields; giữ nguyên source spans, file references, fingerprints và field bổ sung |
| source_record_snapshot | Deep copy toàn bộ record nguồn để giữ cả legacy fields và phát hiện mất trường |
| source_record_fingerprint | Fingerprint canonical JSON của toàn bộ snapshot; không thay thế hash nội dung quy phạm |
| source_location | JSONL path và dòng nguồn chính xác |
| metadata_schema_version | metadata_schema_version của metadata v2 |
| source_schema_version | legacy-parsed-legal-jsonl-unversioned; manifest ghi rõ JSONL nguồn không công bố schema version |
| review_status, current_law_eligible | Giữ từ metadata v2; không nâng approval/hiệu lực |
| projection_mode, eligible_for_approved_consumers | Cờ policy rõ ràng; audit-all luôn không đủ điều kiện approved consumer |

JSONL nguồn không có trường Tiểu mục riêng: **223 articles** có ancestor SUBSECTION trong AST và được giữ nguyên qua hierarchy. Các parent field null có thật trong nguồn được giữ nguyên; trường không tồn tại không được bổ sung bằng giá trị rỗng giả.

Supplements là block nguồn gắn với văn bản và source span, không có ARTICLE node tương ứng trong AST. Giữ đủ 20 supplements (19 trong approved-only), với binding DOCUMENT_AND_LITERAL_SOURCE_SPAN; không ép thành article. Thứ tự clause labels được đối chiếu với CLAUSE children của AST; nội dung clause/point được kiểm tra là literal anchor trong nguồn và toàn bộ subtree được validator đối chiếu.

## 5. Coverage theo 15 văn bản

Cột nguồn/resolve/audit-all tính tất cả articles + supplements. Expected articles là kiểm tra article key theo body/annex/template scope, không phải phép cộng chỉ dựa trên số Điều khai báo trong catalog.

| catalog_id | Nguồn | Resolve | Approved-only | Audit-all | Loại vì review | Supplements nguồn | Article keys khớp expected |
|---|---:|---:|---:|---:|---:|---:|---:|
| BLDS_91_2015_QH13 | 689 | 689 | 689 | 689 | 0 | 0 | 689/689 |
| BLLD_45_2019_QH14 | 220 | 220 | 220 | 220 | 0 | 0 | 220/220 |
| LUAT_27_2023_QH15 | 198 | 198 | 198 | 198 | 0 | 0 | 198/198 |
| LUAT_34_2018_QH14 | 3 | 3 | 3 | 3 | 0 | 0 | 3/3 |
| LUAT_43_2019_QH14 | 115 | 115 | 115 | 115 | 0 | 0 | 115/115 |
| ND_12_2022_ND_CP | 64 | 64 | 64 | 64 | 0 | 0 | 64/64 |
| ND_145_2020_ND_CP | 139 | 139 | 139 | 139 | 0 | 6 | 133/133 |
| ND_38_2022_ND_CP | 6 | 6 | 6 | 6 | 0 | 1 | 5/5 |
| ND_74_2024_ND_CP | 6 | 6 | 6 | 6 | 0 | 1 | 5/5 |
| ND_81_2021_ND_CP | 43 | 43 | 43 | 43 | 0 | 10 | 33/33 |
| ND_97_2023_ND_CP | 3 | 3 | 3 | 3 | 0 | 0 | 3/3 |
| QD_2699_QD_BCT | 5 | 5 | 0 | 5 | 5 | 1 | 4/4 |
| TT_08_2021_TT_BGDDT | 25 | 25 | 25 | 25 | 0 | 0 | 25/25 |
| TT_10_2016_TT_BGDDT | 27 | 27 | 27 | 27 | 0 | 1 | 26/26 |
| TT_25_2018_TT_BCT | 2 | 2 | 2 | 2 | 0 | 0 | 2/2 |
| **Tổng** | **1545** | **1545** | **1540** | **1545** | **5** | **20** | **1525/1525** |

Mỗi văn bản có missing_metadata=0, duplicate_source_ids=0, hierarchy_mismatches=0, content_fingerprint_mismatches=0, orphan_records=0 trong artifact đã validate.

- Snapshot resolution coverage: 100% (1545/1545).
- Snapshot projection coverage: approved-only 99,6764% (1540/1545); audit-all 100%.
- Policy coverage: 100% ở cả hai mode. Riêng QĐ2699 trong approved-only có mẫu số policy=0 nên policy_coverage=null, không tự gán 100%.
- Coverage nguồn so với expected articles: 1525/1525; approved-only giữ 1521 article keys vì loại đúng 4 articles review.
- Coverage pháp luật thực tế: NOT_INDEPENDENTLY_VERIFIED. Khớp expected articles và snapshot không chứng minh toàn bộ luật hiện hành đã được thu thập đầy đủ.

## 6. Namespace, manifest và exclusions

Approved-only nằm tại data_pipeline/data/v2/corpus/task627/approved_only/. Audit-all nằm tại data_pipeline/data/v2/corpus/task627/audit_all/. Mỗi thư mục có projection, source_mapping, coverage, manifest, exclusions, review queue và validation report riêng.

Mapping của mỗi mode vẫn liệt kê đủ 1545 nguồn, kể cả nguồn bị loại. approved-only/excluded_records.json ghi cả 5 ID QĐ2699, vị trí dòng, hash và lý do metadata_status_NEEDS_REVIEW. Review queue có đủ 5 ID trong cả hai mode. Audit-all/excluded_records.json rỗng là đúng policy, không có nghĩa 5 ID đã được duyệt.

Manifest từng mode hash projection và mọi sidecar, input snapshot, source sequence, version và usage policy. File validation_report.json được bổ sung để lưu kết quả validator độc lập từng mode. Không dùng chung manifest hoặc review queue khiến mode bị trộn.

Writer từ chối destination đã tồn tại. Chạy lại bằng --check-only tái dựng và kiểm chứng hash mà không ghi artifact. Publication theo từng file dùng exclusive creation; không phải giao dịch atomic cho toàn bộ 14 file. Nếu bị gián đoạn ở lần chạy khác, không tự overwrite/repair: phải kiểm toán phần đã ghi và phê duyệt namespace/version mới.

## 7. Independent validation và kiểm thử

Validator không import hoặc gọi resolver/projector. Nó đọc lại nguồn và metadata v2, tự đi cây AST, xác định policy sets, order, hierarchy, source snapshot/provenance, source ID, content SHA, mapping, exclusions, review queue, expected articles và coverage. Hash raw files phải khớp manifest; validation_report đã lưu phải bằng kết quả tái tính. Shared module chỉ cung cấp hợp đồng, IO/preflight và phép chọn trường literal, không cung cấp kết quả resolver.

Kết quả CLI trên file thật: approved-only PASS 1540 records, audit-all PASS 1545 records, errors=[], content/ID integrity true. Mọi input được đối chiếu hash và baseline trước/sau. Tái lập byte giống nhau là bằng chứng tái lập kỹ thuật, không là chứng nhận pháp lý.

| Bộ test | Số test | Kết quả |
|---|---:|---|
| test_corpus_projection_v2.py | 40 | PASS |
| test_legal_metadata_v2.py | 44 | PASS |
| test_v1_baseline.py | 35 | PASS |
| **Tổng** | **119** | **0 fail, 0 skip** |

Bao phủ 20 tình huống user yêu cầu và thêm: Tiểu mục, anchors supplement, mode isolation, order, provenance, metadata status, literal snapshots, expected coverage gap, independent-call isolation. Test can thiệp projection cả khi đã ký lại checksum manifest vẫn bị validator phát hiện. Test phá hoại chỉ chạy trên fixtures/deep copies/temp directories.

Lệnh đã chạy (Python standard unittest, không cài dependencies):
~~~sh
python3 -B data_pipeline/utils/resolve_corpus_v2.py
python3 -B data_pipeline/utils/project_corpus_v2.py --mode both --check-only
python3 -B -m unittest discover -s tests -p 'test_corpus_projection_v2.py' -v
python3 -B data_pipeline/utils/project_corpus_v2.py --mode both
python3 -B data_pipeline/utils/validate_corpus_projection_v2.py --mode both
python3 -B -m unittest discover -s tests -p 'test_legal_metadata_v2.py' -v
python3 -B -m unittest discover -s tests -p 'test_v1_baseline.py' -v
python3 -B data_pipeline/utils/project_corpus_v2.py --mode both --check-only
~~~

Baseline checker được chạy với manifest SHA-256 pin ở preflight; helpers của metadata v2 cũng pin manifest trước/sau các bước trên. Log CLI và kết quả đầy đủ lưu trong execution_results.json, test_results.txt. Không tuyên bố toàn bộ project test suite đã chạy; pytest không có trong môi trường được kiểm tra. Không gọi legacy coverage runner có chế độ ghi vào v1.

## 8. Danh sách toàn bộ 24 file mới

Code/tests (5):
- data_pipeline/schemas/corpus_projection_v2.py
- data_pipeline/utils/resolve_corpus_v2.py
- data_pipeline/utils/project_corpus_v2.py
- data_pipeline/utils/validate_corpus_projection_v2.py
- tests/test_corpus_projection_v2.py

Approved-only artifacts (7), dưới data_pipeline/data/v2/corpus/task627/approved_only/:
- approved_corpus_projection.jsonl
- source_mapping.json
- coverage_reconciliation.json
- projection_manifest.json
- excluded_records.json
- review_queue.json
- validation_report.json

Audit-all artifacts (7), dưới data_pipeline/data/v2/corpus/task627/audit_all/:
- audit_all_corpus_projection.jsonl
- source_mapping.json
- coverage_reconciliation.json
- projection_manifest.json
- excluded_records.json
- review_queue.json
- validation_report.json

Báo cáo/bằng chứng (5), dưới docs/task73_remediation/v2/task627/:
- pre_task_snapshot.json
- execution_results.json
- test_results.txt
- corpus_projection_v2_report.md
- verification.json

Code hợp đồng tách riêng giúp resolver/projector/validator dùng cùng schema và IO an toàn; không chia sẻ thuật toán resolution. Hai validation_report.json là bổ sung để giữ bằng chứng độc lập theo mode. Năm file báo cáo lưu đầy đủ audit trail, không thay đổi báo cáo cũ.

## 9. Rủi ro và tương thích

- Corpus snapshot vẫn có thể thiếu điều kiện, ngoại lệ hoặc bị cắt trong dữ liệu nguồn; task này bảo toàn nguồn, không chữa hoặc chứng nhận các lỗi nội dung đã nêu trong audit trước.
- Tên/chương legacy trong source snapshot/ancestor labels được giữ để truy vết; official_title/display_title chuẩn hóa ở cấp projection. Consumer v2 phải chọn trường đúng, không tái dùng nhãn legacy để suy ra phạm vi.
- Form templates/annexes giữ nguyên content_kind, template_id và cấu trúc. APPROVED identity không tự làm chúng đủ điều kiện SFT.
- Cần policy consumer riêng để audit-all không trở thành training data. Projection mới chưa được tự động tích hợp vào consumer nào.
- Baseline local VERIFIED; **3 nhóm external artifacts vẫn pending**. Adapter lịch sử tại /content/drive/MyDrive/Legal_Chat_Backup/task73_full/adapter giữ EXTERNAL_UNVERIFIED; exact checkpoints và model/tokenizer cache bên ngoài chưa kiểm tra. Không tải, di chuyển, sửa hay tạo artifact giả.
- Safety guards kiểm tra hash/path, không phải khóa filesystem chống mọi tiến trình khác. Các writer tương lai vẫn cần pre/postflight và fresh namespace.
- Không rebuild BM25/embeddings, upsert Qdrant, refresh benchmark, sinh SFT, sửa Adapter/checkpoints, train, cài dependencies hoặc commit/push.

## 10. Đề xuất Task 6.28 – Evidence & Coverage Engine

Chỉ triển khai sau khi user duyệt. Thứ tự đề xuất:
1. Chốt evidence contract trên source_record_id + source fingerprint + span + hierarchy path; phân biệt article và supplement.
2. Xây coverage checks cho điều kiện, ngoại lệ, giới hạn, nghĩa vụ, khoản/điểm và multi-clause questions; đối chiếu nguyên văn, không tự bù luật.
3. Giữ policy approved-only làm cổng đầu vào; audit-all chỉ kiểm toán; NEEDS_REVIEW không tự nâng trạng thái.
4. Tạo evidence/review artifacts trong namespace task mới, độc lập với v1 và các file Task 6.27 đã đóng.
5. Test missing-parent, missing-condition, quoted-clause-vs-whole-article, conflicting spans, source leakage và adversarial tampering.
6. Chạy validator độc lập/baseline/regressions và xây benchmark độc lập trước SFT v2. Chưa sinh SFT hoặc fine-tune ở Task 6.27.

## 11. Trạng thái nghiệm thu

~~~text
TASK 6.27 STATUS: PASS
SOURCE RECORDS RESOLVED: 1545/1545
APPROVED-ONLY RECORDS: 1540
AUDIT-ALL RECORDS: 1545
SOURCE CONTENT INTEGRITY: VERIFIED
SOURCE ID INTEGRITY: VERIFIED
V1 BASELINE INTEGRITY: VERIFIED
V1 FILES MODIFIED: 0
RAG INDEX MODIFIED: NO
SFT DATASET MODIFIED: NO
ADAPTER MODIFIED: NO
TRAINING EXECUTED: NO
READY FOR TASK 6.28: YES
~~~

READY FOR TASK 6.28 nghĩa là đủ điều kiện bắt đầu thiết kế/triển khai task tiếp theo khi được duyệt; không chứng nhận corpus có hiệu lực hiện hành hoặc SFT/training đã sẵn sàng. Dừng sau Task 6.27.
