# Task6.29A — Candidate pilot ready for review

**IMPLEMENTATION PASS — CANDIDATE_ONLY / SNAPSHOT_ONLY.** Tất cả 30 actual QA pairs cần review100% ở6.29B; không có per-item approval.

1. [Pilot human review packet](pilot_human_review_packet.md): từng question, proposed answer, full source, span, scope, semantic-role proposals, risk/screening và ô quyết định trống.
2. [Review checklist CSV](pilot_review_checklist.csv): human_decision/correction/rationale/name/time đều trống.
3. [Generation report](pilot_candidate_generation_report.md), [selection](pilot_source_selection_report.md), [final report](sft_generator_v2_report.md), [tests](test_results.txt), [verification](verification.json).

Data: `data_pipeline/data/v2/sft/task629a/pilot_sft_candidates.jsonl`; quality: `candidate_quality_report.json`; authoritative final manifest: `task629a_manifest.json` trong cùng data namespace. Không dùng làm trainer input.

- 11 distinct used sources, dưới giới hạn25, required external/context extra sources0.
- Protection 437 IDs giữ original414 và accepted423, mở rộng do actual regression/alias/derivative guard.
- 30 technical-valid candidates; bounded screening SUPPORTED 20, UNKNOWN 10; không semantic Gold.
- 433 existing + 59 new = 492 unique tests thực sự chạy/PASS; không failed/skipped cuối cùng.
- Gate vẫn BLOCKED; actual human review/expert/independent benchmark review PENDING. Direction authorization có provenance từ prompt, không ký thay researcher hoặc approve219D3items.

Read-only commands:

```bash
python3 -B docs/task73_remediation/v2/task629a/build_sft_pilot_v2.py --reproduce
python3 -B docs/task73_remediation/v2/task629a/validate_sft_candidates_v2.py
python3 -B -m unittest discover -s docs/task73_remediation/v2/task629a -p test_sft_generator_v2.py -v
python3 -B data_pipeline/utils/validate_gold_annotations_v2.py --require-gold-ready
```

Lệnh cuối phải exit1 với TRAINING_EXPORT_BLOCKED. Default builder read-only; --write chỉ fresh-only, sẽ từ chối các destination đang tồn tại. Không overwrite artifact cũ hoặc tạo train/validation files.

Mục tiêu6.29B là đọc actual pairs, quyết định ACCEPT_AS_SCOPED/NEEDS_CORRECTION/DEFER/EXCLUDE/NEEDS_EXPERT_REVIEW theo intended use. Bất kỳ accept nào vẫn phải theo release policy/authenticated workflow phù hợp; không tự mở export. Đã dừng ở6.29A.
