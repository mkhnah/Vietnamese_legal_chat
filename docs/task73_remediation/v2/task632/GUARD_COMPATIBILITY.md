# Guard compatibility — trạng thái thực tế

**Strict legacy: FAIL exit1 vì 16 alignment paths. Task632 extended consistency: có thể PASS sau khi TODO.md trở về đúng hash lịch sử trong lượt làm việc.** Giữ riêng pre-task mismatch và kết quả final verification; không bỏ kiểm tra để đổi trạng thái.

[Investigation](guard_investigation.json) ghi nguyên strict violations. [Core rerun](legacy_core_results.json), [log](logs/legacy_core.log) xác nhận lại 90 methods: 88 PASS, 1 FAIL, 1 method ERROR; thêm 2 setUpClass ERROR (3 errors tổng). Các methods còn lại trong hai classes không được chạy.

| Điểm bị chặn | Call chain |
|---|---|
| `test_v1_baseline.RealBaselineReadOnly.test_real_baseline_preserved_and_repeatable` — FAIL | gọi nguyên `verify_baseline`, kỳ vọng local_integrity_verified |
| `test_legal_metadata_v2.ReadOnlyV1Regression.test_frozen_baseline_still_passes` — ERROR | `validate_metadata_v2.baseline_preflight` raise baseline_failed |
| `test_corpus_projection_v2.ProjectionFixtures.setUpClass` — ERROR | `corpus_projection_v2.load_inputs` → baseline_preflight |
| `test_legal_evidence_v2.EvidenceTests.setUpClass` — ERROR | `legal_evidence_v2.load_context` → load_inputs → baseline_preflight |

Baseline 673/673 bytes khớp. Các lỗi trên là namespace alignment, độc lập với TODO: TODO không thuộc baseline673 nhưng có trong seal lịch sử Task631B. Exact 16 alignment paths/hashes lấy từ `legacy_exact_extensions` của manifest cũ, không wildcard; danh sách chi tiết có trong investigation. Direct consumers còn gồm builders/validators metadata, corpus projection, evidence, Gold và Task631B build/runner/import preflight. Chúng giữ nguyên code và semantics. Không monkeypatch production consumers hoặc thay schema policy.

Giải pháp mới ở `data_pipeline.experimental.task632.guard`: nhận expected canonical manifest digest explicit, kiểm cả prior seal, mọi historical/new file, inventory ngoài đăng ký, paths/symlinks, baseline manifest/verifier và gọi verifier legacy nguyên bản. Chỉ phân loại đúng 16 alignment violations khi tính extended status. Prior expectations luôn thắng observed checkout snapshot: không hợp thức hóa TODO mới bằng snapshot Task632. Freeze là consumer mới gọi `require_integrity`; guard FAIL dừng trước mọi publication freeze. Chưa thay các consumer lịch sử.

Tampering regression kiểm file cũ, file mới, manifest, xóa registration, symlink/traversal, unknown file trong namespace mới và unknown legacy violations. Fixture cho phép extended PASS trong khi strict remains FAIL được kiểm lại bằng suite guard Task631B. Task632 kiểm thêm trường hợp đổi expected checkout hash vẫn không vượt được prior seal. Fixtures SYNTHETIC trong thư mục tạm; không cấp approval cho dữ liệu thật.

Seal Task632 là exact registration mới, giữ nguyên manifests cũ và expected TODO cũ. TODO ban đầu lệch hash nhưng đã được thay đổi từ bên ngoài các thao tác của assistant để khớp lịch sử; giữ [diff ban đầu](TODO_preexisting.diff) và [checkout transition](checkout_transition.json). Không sửa historical file hoặc nới policy bằng code Task632. Sidecar chỉ kiểm consistency; **chưa có researcher-supplied independent expected digest**, không tuyên bố authentication hoàn tất. Prior digest được giữ theo giá trị đã báo cáo ở Task631B, không giả thành trust anchor do researcher cung cấp.

```sh
.venv/task631b/bin/python -B -m data_pipeline.experimental.task632.guard --expected-sha256 "$(cat docs/task73_remediation/v2/task632/extension_manifest.sha256)"
```

Ở checkout cuối, lệnh trên kiểm consistency theo sidecar; nếu TODO hoặc bất kỳ file bound nào lại khác hash, nó phải exit1. Không dùng consistency để giả authentication hoặc bỏ human-review checkpoint. Integrity authentication vẫn cần pin ngoài sidecar theo trust policy hiện hành. Output mới sau seal cần manifest version mới; không overwrite seal để nhận thêm files.
