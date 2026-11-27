# Task 6.31 — Canonical-evidence RAG Experimental Harness

**TASK 6.31 IMPLEMENTATION: PARTIAL. SCIENTIFIC EVALUATION READINESS: BLOCKED.** Đã hoàn tất phần triển khai và kiểm chứng chạy được bằng môi trường hiện có. Chưa xây index thực, chưa chạy benchmark chính thức; 24 câu hỏi cần người review. Không suy diễn kết quả diagnostic thành kết quả nghiên cứu.

Tên đề tài: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

| Hạng mục | Kết quả thực tế |
|---|---|
| Canonical source contract | PASS: 1.540 admitted sources, cùng source IDs/hashes; 16.009 evidence units |
| Fixed-size chunking | IMPLEMENTED; diagnostic toàn corpus PASS, BGE tokenizer runtime BLOCKED |
| Recursive chunking | IMPLEMENTED; diagnostic toàn corpus PASS, BGE tokenizer runtime BLOCKED |
| Structure-aware chunking | IMPLEMENTED; hierarchy, overflow, continuation và mapping kiểm chứng; semantic dependency closure UNKNOWN |
| Source coverage | PASS: 100% canonical text ở cả ba variants |
| Canonical mapping | PASS: exact reconstruction, IDs, parent và Điều/Khoản/Điểm; không duplicate/orphan |
| Parent context restoration | PASS trên fixtures; budgeted, ablation có; legal completeness UNKNOWN |
| Index isolation | Namespace/identity checks PASS; 0 index được build thực |
| Dense retrieval runtime | BLOCKED: thiếu dependencies, cache model chưa xác minh |
| BM25 runtime | BLOCKED: thiếu dependencies; adapter tái sử dụng implementation cũ |
| Hybrid RRF runtime | Công thức regression PASS với hàm gốc; live branches BLOCKED |
| E1–E9 runner | IMPLEMENTED diagnostic, resume; 216/216 query traces BLOCKED do runtime |
| Metric validation | PASS trên hand-calculated và adversarial fixtures |
| Technical smoke tests | PASS synthetic injected retrieval → canonical context → metrics, digest tái lập |
| Development candidates | 24; PENDING_HUMAN_REVIEW, NOT_GOLD |
| Human review | PENDING; không có reviewer identity/approval được tạo |
| Scientific evaluation readiness | BLOCKED: runtime, human review, freeze và benchmark độc lập |
| Baseline guard compatibility | PARTIAL: exact registration kiểm chứng; strict CLI vẫn VIOLATIONS |
| Historical byte integrity | PASS: 1.185 pre-task files giữ nguyên; baseline 673/673 |
| Training export | BLOCKED; CLI hiện dừng ở baseline preflight |

## Implementation và artifacts

Code nằm tại [`data_pipeline/experimental/task631/`](../../../../data_pipeline/experimental/task631/): `core.py` (admission/source contract), `chunking.py` (ba strategies), `context.py` (restoration), `retrieval.py` (BM25/dense/RRF), `metrics.py`, `runner.py`, `experiments.json`, `guard.py`, `development.py`, `review.js`, `workspace.py`. Không thay implementation production.

Source contract và manifest: [`diagnostic/source_contract.jsonl`](../../../../data_pipeline/data/v2/experiments/task631/diagnostic/source_contract.jsonl), [`source_manifest.json`](../../../../data_pipeline/data/v2/experiments/task631/diagnostic/source_manifest.json). Mỗi thư mục `diagnostic/{fixed,recursive,structure}/` chứa `chunks.jsonl` và `manifest.json`, binding chính xác corpus/config/tokenizer/code. Loại 5 nguồn QĐ2699 và 7 legacy chunks khỏi projection thực nghiệm, giữ nguyên lịch sử.

Cấu hình diagnostic size 600, overlap 60; tokenizer Unicode word/punctuation **không phải tokenizer BGE-M3**. Chunk và context count bao gồm synthetic headers; spans chỉ tham chiếu canonical text. Bản BGE sử dụng local fast tokenizer; thiếu runtime nên chưa build. Không thể so sánh các con số dưới đây như hiệu quả nghiên cứu BGE.

| Variant | Chunks | JSONL bytes | Thời gian rebuild | Coverage |
|---|---:|---:|---:|---:|
| Fixed | 1.870 | 9.748.556 | 1,79 s | 100% |
| Recursive | 1.890 | 9.836.717 | 2,07 s | 100% |
| Structure | 1.898 | 9.887.957 | 2,11 s | 100% |

Rebuild đầy đủ mất 7,06 s; peak RSS 411.303.936 bytes (~392 MiB), đo trong Python process trên macOS, không phải tổng RAM hệ thống. Chunk/source bytes tái lập giống hệt. Ba manifest sơ bộ của chính task này được gắn lại final code hash trước khi freeze; chi tiết trong [chunk_reproduction.json](chunk_reproduction.json). Không cập nhật manifest lịch sử. Distribution/redundancy cụ thể nằm trong [verification.json](verification.json).

Index sẽ nằm riêng tại `data_pipeline/data/v2/experiments/task631/indexes/{fixed,recursive,structure}/{bm25,dense}`. Manifest implementation ghi corpus/chunks/config/model/tokenization/metric/time/dependencies. Dense dùng Qdrant local, pinned BGE-M3 revision, CLS float32 normalized, batch 2 và một model dùng lại; build tuần tự, resume missing points. BM25 reuse `BM25SearchEngine`, PyVi; hybrid k=60, original one-based ranks, stable ID tie-breaking. Không fallback im lặng khi branch lỗi. Chưa xác minh API/runtime các adapter thực vì không có dependencies; index size hiện N/A, không báo 0 như một index thành công. Xem [runtime_readiness.json](runtime_readiness.json).

Context khôi phục full clause trúng hit và introductory/unnumbered blocks, nhận explicit dependencies/siblings có provenance riêng. Bundle vượt ngân sách được ghi `SKIPPED_OVER_BUDGET`, không cắt âm thầm. Cross-references chỉ phát hiện sơ bộ, không chứng nhận đồ thị ngữ nghĩa đầy đủ. Restoration bật/tắt độc lập, cùng budgets 1.024/2.048/4.096 cho mọi variant. Chưa có generator, nên đây là budget theo tokenizer harness, chưa phải generation-token budget.

Metrics dùng union canonical spans để tránh overlap inflation. Recall là tỷ lệ required spans được phủ trọn; precision trên số hit thực, thêm padded precision; MRR là hit có overlap đầu tiên. nDCG dùng coverage gain và full variant universe cho IDCG, chỉ là chunk diagnostic, không phải thước đo độc lập để xếp hạng chunkers. Canonical coverage/complete coverage và budget là phép so sánh chính. UNKNOWN trả null; câu không có required evidence trả N/A. Token efficiency loại synthetic headers khỏi tử số. Không có kết luận thống kê từ smoke.

Kế hoạch paired analysis: sau freeze benchmark, tính chênh lệch metric theo cùng question cho từng cặp E1–E9, bootstrap các source-family clusters (kéo theo toàn bộ questions trong cluster), giữ seed và resample indices; báo effect size và 95% interval, số clusters và sensitivity khi cluster ít. Chốt primary contrasts/metric và multiplicity trước chạy. Chưa tính CI vì chưa có reviewed results. Xem thêm [protocol đã duyệt](../../../research_alignment/EXPERIMENTAL_PROTOCOL.md).

## Development review

Mở [development_review.html](development_review.html) trực tiếp trong trình duyệt hỗ trợ WebCrypto. Workspace tự chứa dữ liệu, không gọi mạng. Đọc question/answer proposal, nguồn và highlight, facets/điều kiện/ngoại lệ; điền danh tính, thời điểm và scope thực, chọn checks/decision, lưu rồi export JSON backup. Không có check approval mặc định. Autosave là draft, không phải approval; localStorage có thể bị browser hạn chế nên cần backup export. Import xác minh dataset/payload digests, IDs và schema. Correction là proposal, không tự sửa hoặc approve payload mới. Provenance tự khai chưa tương đương authenticated approval và không mở training export.

[Dataset](../../../../data_pipeline/data/v2/experiments/task631/development/candidates.jsonl) gồm 24 đề xuất nguồn snapshot: học phí, bảo lưu/nghỉ học, đi làm, thử việc, lương và thuê tài sản; direct/clause/multi-clause, điều kiện/ngoại lệ, numeric, practical, clarification và unanswerable. Không ép thêm đặt cọc từ nguồn trùng protected components. Không yêu cầu review lại 70 SFT candidates.

[Leakage screen](../../../../data_pipeline/data/v2/experiments/task631/development/leakage_screen.json): so với 10.443 question occurrences, không exact/near match (word 3-shingle Jaccard ≥0,8), không direct source overlap với protected 437 hoặc accepted 70. Có chung 4 document families với protected sources; semantic dependency closure UNKNOWN. Đây là development, **không phải independent test Gold**; lexical screen không chứng minh độc lập ngữ nghĩa.

JS validation và Unicode highlighting đã test. **Chưa visual/browser interaction QA**: browser host không khả dụng; thử local server bị sandbox từ chối bind. Không suy diễn các Node tests thành browser QA.

## Kiểm thử thực chạy

| Nhóm | Thực chạy | Kết quả |
|---|---:|---|
| Task631 Python | 60 | 58 PASS, 2 SKIP (BM25/dense dependency runtime) |
| Task631 Node | 16 | 16 PASS |
| Existing core modules | 90 test methods | 88 PASS, 1 FAIL, 1 test ERROR; thêm 2 setUpClass ERROR, tổng errors=3 |
| Existing finalization | 8 | 8 PASS |

Không cộng tests lịch sử vào các số này. [Logs](logs/) giữ cả lần test đầu (fixture token cap 55 chưa gây split; sửa fixture xuống 35), lần cuối, core failures và training gate. Core failures/errors đều phát sinh do strict baseline guard chặn 16 file alignment; không đổi guard để làm xanh tests. 2 class setup bị chặn nên các methods của chúng không được tính là đã chạy.

[technical_smoke.json](technical_smoke.json) là injected synthetic engine, không phải retrieval thật. [runner_execution.json](runner_execution.json) và [`runs/diagnostic_v1/`](../../../../data_pipeline/data/v2/experiments/task631/runs/diagnostic_v1/) có 9×24 trace BLOCKED, lần hai resume 216 trace không thay file. Không có scientific scores. Official mode cố ý từ chối cho tới khi có benchmark review/freeze riêng.

[Preflight](preflight.json) và [postflight](postflight.json) kiểm baseline, 1.161 manifest-bound paths, source/evidence hashes/spans, accepted payloads 70, holdout 414⊂423⊂437. Pilot sample 19 vẫn pending expert ngoài accepted inventory. Ba external groups giữ EXTERNAL_UNVERIFIED. Các checks không xác nhận current law hay human review.

[Guard proposal](guard_compatibility_proposal.md) trình bày cách tích hợp exact extension registration; chưa đổi semantics. [Guard verification](guard_verification.json) phân biệt byte integrity PASS với strict compatibility false. Training gate thực trả exit 1 tại baseline preflight, **chưa chạy đến kiểm Gold readiness**; accepted inventory vẫn training_export_eligible=false. Không tuyên bố gate semantic đã rerun PASS.

## Chạy lại

Từ repository root, không cài thêm package:

```sh
python3 -B -m unittest tests.test_task631_harness
node --test tests/test_task631_review.cjs
python3 -B -m data_pipeline.experimental.task631.runner check-runtime
python3 -B -m data_pipeline.experimental.task631.runner build-chunks --diagnostic-tokenizer
python3 -B -m data_pipeline.experimental.task631.runner run --diagnostic-tokenizer --run-name diagnostic_v1
PYTHONPATH=. python3 -B docs/task73_remediation/v2/task631/verify.py
python3 -B docs/research_alignment/verify_read_only.py
```

Artifact verification có manifest hash riêng, không tự ghi file hoặc sửa guard. Không redirect output vào frozen reports. Khi runtime/model local phù hợp đã được cấp, build BGE variants bằng `build-chunks` không có diagnostic flag; chạy diagnostic trên candidates bằng `run --build-indexes --run-name diagnostic_bge_v1`. Không dùng lại run name nếu code/config/dependencies thay đổi. Live execution vẫn cần kiểm chứng API và resource trước khi coi adapters operational.

Bước có giá trị tiếp theo: actual human review 24 development proposals song song với việc researcher duyệt phương án guard và môi trường dependencies/model local. Sau đó mới xây indexes, chạy diagnostic thực và chuẩn bị benchmark độc lập review/freeze. Dừng ở đây theo mục 5, 9, 14–16 và 22 của authorization: không tự cài/tải model, thay guard semantics hay giả lập human review. Không sửa TODO/roadmap gốc, corpus, reviews cũ; không training, commit hoặc push.
