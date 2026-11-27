# Task 6.28D.2 — Review entry point

**IMPLEMENTATION PARTIAL — TRAINING EXPORT BLOCKED.** Dừng ở research review, không chuyển 6.29.

1. Đọc [báo cáo remediation](semantic_remediation_and_closure_report.md).
2. Xem [finding resolution matrix](finding_resolution_matrix.json) và [adversarial report](adversarial_regression_report.md).
3. Review [dependency closure](dependency_closure_report.md), đặc biệt A/B Điều57 và identify-vs-explain Điều2 NĐ97.
4. Kiểm [test logs](test_results.txt), [execution](execution_results.json), [verification](verification.json).

Data namespace: `data_pipeline/data/v2/gold/task628d2/`. Manifest authoritative là `task628d2_release_manifest.json`; `task628d2_manifest.json` là publication record trước final QA, được giữ và superseded rõ ràng. 940 files trước D.2 không thay đổi.

Read-only commands (Python hiện có, không cài dependencies):

```bash
python3 -B -m unittest discover -s docs/task73_remediation/v2/task628d2 -p test_semantic_remediation.py -v
python3 -B docs/task73_remediation/v2/task628d2/validate_semantic.py
python3 -B docs/task73_remediation/v2/task628d2/build_remediation.py
python3 -B data_pipeline/utils/validate_gold_annotations_v2.py --require-gold-ready
```

Lệnh cuối **phải exit 1** với TRAINING_EXPORT_BLOCKED. Default builder không ghi; `--write` từ chối artifact đã tồn tại. Reproduction kiểm data artifacts; initial manifest không tái lập do final QA code/test hashes thay đổi, final release manifest pin trạng thái cuối.

Không có reviewer signature, approved Gold denominator hoặc current-law certification. Adapter/Drive/checkpoints vẫn EXTERNAL_UNVERIFIED. Chờ người nghiên cứu duyệt; không tự chạy training hoặc tiếp tục remediation.
