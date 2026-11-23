# Task 6.25 — Baseline freeze và safety guards

## Kết quả và phạm vi nghiệm thu

**PASS cho phạm vi local của Task 6.25.** Manifest bảo vệ **673 file / 374.300.511 bytes**, đã hash SHA-256 theo streaming 1 MiB. Toàn vẹn local được xác minh; không xác nhận đã bảo toàn Adapter/checkpoint hoặc tokenizer Qwen ở bên ngoài repository.

Snapshot trước task ghi nhận **772 file có sẵn** sau khi loại secrets, Git internals, virtual environments, dependency/bytecode/test caches và OS/IDE metadata. Đối soát cuối task phải khớp toàn bộ 772 file này; xem `verification.json`. Không sửa TODO hoặc file có sẵn nào.

Baseline là trạng thái byte hiện có với các lỗi chất lượng đã biết từ AUDIT 6.24C. Không đổi nhãn pháp luật, không chứng nhận hiệu lực hiện hành, không xác nhận điểm Base/Adapter là kết quả đánh giá đã tái lập.

## Git trước và sau

- Repository root được xác định bằng `git rev-parse --show-toplevel`.
- HEAD trước/sau: `1887754097a041b5755a90029dd6e86e242a5baf`.
- Working tree trước: **CLEAN**.
- Working tree sau: chỉ có **10 file mới chưa được Git theo dõi**, liệt kê bên dưới. Không có tracked diff hoặc staged diff.
- Không chạy `git add`, commit hay push; không tự thêm corpus, index, cache hoặc weights lớn vào Git.

## File mới

1. `docs/task73_remediation/v1_baseline/baseline_manifest.json`
2. `docs/task73_remediation/v1_baseline/baseline_inventory.md`
3. `docs/task73_remediation/v1_baseline/external_artifacts_pending.md`
4. `docs/task73_remediation/v1_baseline/pre_task_snapshot.json`
5. `docs/task73_remediation/v1_baseline/audit624c_reference.json`
6. `docs/task73_remediation/v1_baseline/test_results.txt`
7. `docs/task73_remediation/v1_baseline/verification.json`
8. `docs/task73_remediation/v1_baseline/task625_report.md`
9. `llm_finetuning_serving/tools/verify_v1_baseline.py`
10. `tests/test_v1_baseline.py`

## Kiểm kê và bằng chứng

Manifest ghi schema version, thời điểm UTC thực tế, Git HEAD/trạng thái ban đầu, loại artifact, đường dẫn tương đối, trạng thái tồn tại, kích thước và SHA-256 của từng file. Danh sách đầy đủ nằm trong `baseline_inventory.md`.

Phạm vi gồm catalog; raw/cleaned/parsed trees/JSONL/supplements/chunks; expected articles; SFT v1 và code/artefact trung gian; benchmark/legal review; bằng chứng nguồn và báo cáo; tokenizer BGE local và tokenizer manifests; finetuning config/notebook; Task 7.2 selection/preflight manifests; BM25 index; SQLite embedding cache và lock. Kiểm kê cả file bị Git ignore.

Sáu artifact tham chiếu quan trọng từ AUDIT 6.24C đều khớp trước khi freeze: catalog, parsed article JSONL, legal chunks, SFT train, SFT validation và BM25 index. Không có mismatch tại các anchor này. Không dùng snapshot Task 7.2 cũ hơn làm chuẩn để tự động phục hồi hoặc sửa file.

Không tìm thấy symlink trong kiểm kê trước task; không có đường dẫn protected resolve ra ngoài repository. Environment secrets không được đọc hoặc đưa vào manifest/report.

Manifest SHA-256:

```text
7040934cd00eb92995be9695cb9349c028b851c1ca0ed3c4c3df04dd22c03c36
```

## Checker và safety contract

Checker dùng Python standard library, chỉ đọc, không import generator/training/project services và không tạo file/report/directory, không mở SQLite để ghi, không tự khôi phục dữ liệu. SHA-256 được tính theo streaming và phát hiện các thay đổi file có thể quan sát trong lúc hash.

Checker phát hiện file mất, hash/size đổi, manifest chứa đường dẫn không an toàn/ngoài phạm vi, file mới trong vùng v1, symlink của file/ancestor và alias trong các namespace v2. Output phải mới, nằm trong allowlist v2; đường dẫn qua `..`, alias cú pháp, symlink, hardlink tới v1, chứa/trùng v1, ngoài repository hoặc đã tồn tại đều bị chặn. Kiểm tra output an toàn không tạo metadata v2.

Kiểm tra mặc định cho local trả exit 0 khi local nguyên vẹn; đồng thời trả `external_integrity_verified=false` và `overall_integrity_verified=false` khi còn external pending. `--require-external` trả exit 1 trong trạng thái này. Không được diễn giải exit 0 mặc định thành chứng nhận Adapter bên ngoài đã được bảo toàn.

Checker là preflight và hậu kiểm, chưa phải khóa ghi của hệ điều hành. Task này không sửa các writer v1 hiện hữu; các writer v2 tương lai phải tích hợp guard trước khi ghi, xử lý race/path replacement trong chính thao tác ghi, và hậu kiểm lại. Giữ manifest digest ở nơi tin cậy; không có chữ ký số, WORM storage hoặc bản sao nội dung backup trong task này.

## Tests và lần chạy thật

- Bộ mới: **35 tests PASS, 0 FAIL, 0 SKIP**. Log đầy đủ: `test_results.txt`.
- Các trường hợp sửa/xóa/symlink/hardlink chỉ dùng fixtures trong temporary directory, không tác động dữ liệu thật.
- Bao phủ manifest hợp lệ/sai, file nguyên vẹn/đổi hash/đổi size/mất, alias/symlink ở file và thư mục, hardlink, traversal, output ngoài phạm vi, file v1 mới ngoài manifest, external pending/khai báo VERIFIED sai, JSON key trùng/NaN, pin manifest và checker không ghi/khôi phục file.
- Integration chỉ đọc trên baseline thật: kiểm hai lần giống nhau, hash trước/sau khớp.
- Hai lần CLI pinned thực tế cho kết quả JSON giống nhau: **673/673 file hash thành công, 0 vi phạm local**, exit 0.
- CLI `--require-external`: exit **1 như mong đợi**, lý do 3 external bundles chưa xác minh; không phải test thất bại.
- CLI trỏ output vào `sft_train.jsonl`: exit **1 như mong đợi**, `output_overlaps_v1`; không ghi dataset.
- CLI/fixtures kiểm output v2 mới được chấp nhận mà không tạo file hoặc thư mục v2.
- Kiểm cú pháp AST và Git whitespace/diff checks cho code/test mới đạt yêu cầu. Không chạy test huấn luyện, model hoặc remote service ngoài phạm vi.

## Artifact bên ngoài còn chờ

| Nhóm | Vị trí được báo cáo/tham chiếu | Trạng thái |
|---|---|---|
| Adapter Task 7.3A | `/content/drive/MyDrive/Legal_Chat_Backup/task73_full/adapter` | EXTERNAL_UNVERIFIED |
| Checkpoint của run liên quan | Chưa biết đường dẫn chính xác; parent run chỉ là gợi ý từ đường dẫn Adapter | EXTERNAL_UNVERIFIED |
| Tokenizer Qwen actual files | `/tmp/task72_qwen_tokenizer` đã không còn; manifest lịch sử local được giữ | EXTERNAL_UNVERIFIED |

Adapter path do người dùng xác nhận là vị trí lịch sử, chưa tái kiểm tồn tại. Không truy cập/tải/sao chép/di chuyển/xóa/chỉnh sửa Adapter; không tạo checkpoint giả. Không suy ra Adapter đúng run chỉ từ tên thư mục. Số 3 là số nhóm artifact pending, không phải số lượng file/checkpoint bên ngoài đã đếm.

Qdrant live state không thuộc kiểm chứng file local này và không được kết nối/rebuild. Hiệu lực pháp luật, metadata semantics và chất lượng dữ liệu chưa được nâng trạng thái.

## Bước tiếp theo — chỉ đề xuất

Chờ người dùng duyệt. Sau đó mới triển khai metadata v2 vào namespace riêng và tích hợp guard vào writer mới. Xác minh Adapter/checkpoint/tokenizer ở Drive/Colab là bước riêng cần quyền truy cập và kiểm file thực tế; kết quả local không thay thế bước đó. Không tự chuyển Task 6.26 hoặc Fine-tuning.

`V1 BASELINE INTEGRITY: VERIFIED` dưới đây chỉ áp dụng **673 protected files local**. Tính toàn vẹn toàn bộ local + external vẫn chưa được xác minh.

```text
TASK 6.25 STATUS: PASS
V1 BASELINE INTEGRITY: VERIFIED
EXTERNAL ADAPTER: UNVERIFIED
V1 FILES MODIFIED: 0
TRAINING EXECUTED: NO
READY FOR METADATA V2: YES
```

READY nghĩa là đủ điều kiện kỹ thuật để xem xét bước metadata v2 sau phê duyệt; không phải quyền tự triển khai hoặc phê duyệt huấn luyện.
