# Task6.34B — actual benchmark construction và SFT readiness

**CONSTRUCTION: COMPLETED. HUMAN REVIEW / FREEZE: PENDING. TRAINING: BLOCKED.** Tên đề tài giữ nguyên: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Mở **[BENCHMARK_REVIEW.html](BENCHMARK_REVIEW.html)** để review180 câu hỏi mới trong cùng workspace. Export `task634b_benchmark_review.json`, có thể làm theo batch và resume bằng backup. Không cần review lại adjudication,24 references hoặc24 generation outputs.

- 182 drafts đã soạn;2 câu gần development bị quarantine; **180 câu hoạt động**,60/lĩnh vực,164 ANSWERABLE +8 CLARIFICATION +8 UNANSWERABLE,8 multi-source.
- 180/180 vượt kiểm cấu trúc/span/hash, **0 human-reviewed,0 Gold**. Cần đối chiếu relevance, facets, scope, alias/dependency closure; không dùng180 như independent final test đã phát hành.
- Actual semantic audit:5.800 unique texts +4 replacement encodings, BGE-M3 local/MPS; exact/normalized duplicates0, cosine flags0 ở ngưỡng đã ghi. AI đọc cặp gần nhất vẫn loại2 topical variants dưới ngưỡng. Không coi cosine thấp là chứng nhận độc lập.
- Exposure trực tiếp: **154 train-source,20 val-source,43 development-input-source,0 development-target-source,3 holdout-source**; các nhóm chồng lấp. Cộng dependency mới chỉ là khả năng thành165 train/11 holdout là upper bound bảo thủ, không phải links đã xác nhận.4 challenge proposals chỉ chưa thấy direct source trong lịch sử project đã audit; family và full closure không unseen.
- SFT70:70 serialized research previews,70/70 real Qwen template/mask/EOS PASS;281–1.076tokens,10.480 supervised tokens tổng.10 reservation conflicts; **60 đủ kỹ thuật sơ bộ,0 training-approved;0 new SFT**.
- Migration consumer v3 đã triển khai và kiểm thử, cần actual independent signed approval; old strict CLI vẫn exit1 cho16 alignment paths. Semantic Gold gate vẫn giữ nguyên.
- Final named regressions: **143 Python +42 Node PASS,0 FAIL/ERROR/SKIP**; không cộng các lần chạy lặp. Không rerun legacy core; lịch sử1FAIL/3ERROR không đổi thành xanh. CUDA backward/training chưa chạy.

[Báo cáo](TASK634B_REPORT.md), [active candidates](benchmark_candidates.jsonl), [manifest](benchmark_candidate_manifest.json), [active leakage audit](BENCHMARK_LEAKAGE_AUDIT_ACTIVE.json), [exposure](BENCHMARK_EXPOSURE_REPORT.md), [SFT readiness](SFT_V2_DATASET_READINESS.md), [gate remediation](TRAINING_GATE_REMEDIATION.md), [T4 readiness](QLORA_EXECUTION_READINESS.md), [verification](verification.json), [test execution](test_execution.json).

Archive **[execution code v2](../../../../data_pipeline/data/v2/experiments/task634b/task634b_execution_code_v2.zip)** chỉ chứa code/verified tokenizer metadata; không chứa benchmark authoring code, candidate data hoặc approved training payload. Notebook [13 stages v2](QLORA_V2_T4_v2.ipynb) chưa thực thi và cần full sealed repository cùng actual approval inputs; archive riêng không thay thế chúng. [Exact package hashes](portable_package_report_v2.json).

Giữ2461 pre-task files, baseline673/673,6 indexes/5570 persisted vectors theo prior byte seals,144 outputs/16 parsing failures/5 technical citation failures,70 research bindings,holdout414⊂423⊂437,pilot19 expert-pending và3 external groups EXTERNAL_UNVERIFIED. Không sửa corpus/index/TODO/roadmap/history, không training, Drive/Colab access, tải weights, global environment hoặc commit/push.

Các dataset construction_v1/v2, initial `BENCHMARK_LEAKAGE_AUDIT.json`, notebooks/package v1 và migration plans v1/v2 là lịch sử xây dựng. **Active: candidates v3 / review dataset v3 / migration plan v3 / execution package v2.** Không import backup của digest cũ sang payload mới. Chưa có human reviews nên không chuyển review cũ sang revisions.

Kiểm consistency bằng `python -B -m data_pipeline.experimental.task634b.guard --expected-sha256 DIGEST_ĐÃ_GIỮ_ĐỘC_LẬP`. Đọc sidecar chỉ chứng minh consistency, không reviewer authentication. Sau seal, không chạy builders vào namespace này; dữ liệu/review mới cần version đăng ký mới.
