# E1–E9 reviewed development evaluation

**Hoàn tất scoring trên24 accepted development questions; denominator retrieval21 ANSWERABLE.** Hai CLARIFICATION và một UNANSWERABLE giữ metrics null, không zero-fill. Đây không phải independent final test hoặc chứng nhận current law.

Freeze24 =19 original accepted +5 revised accepted;5 original payloads NEEDS_CORRECTION giữ quarantine. Bản review mới raw SHA `b2b11e58a18eabac67be634726ab04b1103c6c5c2dd657d6d0f5d9ab52f8a953`, lưu byte-identical. Reviewer provenance tự khai, không tự cấp expert/authenticated approval; markdown/citation remnants được giữ như text.

## Hai regimes

Rank K1/3/5/10/15 và BGE context budgets1024/2048/4096. Bảng là means trên21 câu eligible mỗi cell. Complete là tỷ lệ câu đủ toàn bộ approved canonical required spans; Recall là tỷ lệ units được cover đầy đủ theo định nghĩa Task631, không phải chunk hit rate. Precision dùng chunk-any-overlap với actual-returned và padded denominators riêng; MRR là first-overlap rank truncated ở K. nDCG graded/ideal universe variant-specific, secondary diagnostic, không primary để khẳng định chunking tốt hơn. Facet coverage là approved-span proxy, không semantic entailment certification.

| ID | Cấu hình | Recall@5 | Complete@1024 | Complete@2048 | Complete@4096 | Efficiency@2048 |
|---|---|---:|---:|---:|---:|---:|
| E1 | Fixed / BM25 | 0.9524 | 0.8571 | 1.0000 | 1.0000 | 0.070868 |
| E2 | Fixed / Dense | 1.0000 | 0.8571 | 0.9524 | 1.0000 | 0.042541 |
| E3 | Fixed / Hybrid | 1.0000 | 0.9048 | 1.0000 | 1.0000 | 0.045172 |
| E4 | Recursive / BM25 | 0.9524 | 0.8571 | 1.0000 | 1.0000 | 0.070793 |
| E5 | Recursive / Dense | 1.0000 | 0.8571 | 0.9524 | 1.0000 | 0.042922 |
| E6 | Recursive / Hybrid | 1.0000 | 0.9048 | 1.0000 | 1.0000 | 0.045037 |
| E7 | Structure / BM25 | 0.9524 | 0.8571 | 1.0000 | 1.0000 | 0.070800 |
| E8 | Structure / Dense | 1.0000 | 0.8571 | 0.9524 | 1.0000 | 0.042885 |
| E9 | Structure / Hybrid | 1.0000 | 0.9048 | 1.0000 | 1.0000 | 0.044802 |

Tất cả BM25/Hybrid đạt21/21 complete ở2048; Dense20/21. Ở4096 cả9 configs đạt21/21. Ở1024 Hybrid19/21, single-branch18/21. Không có observed complete-evidence advantage của structure-aware so với fixed/recursive tại cùng retrieval trong ma trận này. Paired primary hybrid-minus-dense tại2048 =1/21, hybrid-minus-BM25 =0; không có CI/p-value vì chỉ4 document families.

E1 Recall@5=20/21 nhưng complete context@2048=21/21: context assembly xét depth100, không chỉ top5. Không suy ra BM25 top5 hoàn hảo. Precision@5 của E1/E4/E7 là0.273016; dense/hybrid0.2. Full K/regime values và denominators có ở [analysis](analysis.json), [metrics JSON](../../../../../data_pipeline/data/v2/experiments/task632/evaluation_v2/metrics.json), [CSV](../../../../../data_pipeline/data/v2/experiments/task632/evaluation_v2/metrics.csv).

## Replay và chi phí

216/216 traces cũ được tái chấm bằng annotations đã freeze;216 new derived traces lưu original trace path/SHA, query hash, parent/current payload digests và run identity. Không có live retrieval calls mới, không rebuild embeddings.648 context assemblies được chạy lại bằng tokenizer/policy cũ và khớp exact canonical JSON bytes. Scoring/reassembly mất 203.203s, không phải end-to-end RAG latency.

| ID | Retrieval mean cũ (s) | Retrieval median cũ (s) | Assembly mean mới @2048 (s) |
|---|---:|---:|---:|
| E1 | 0.018380 | 0.016046 | 0.187382 |
| E2 | 1.020309 | 0.966523 | 0.288965 |
| E3 | 0.507472 | 0.421986 | 0.284111 |
| E4 | 0.018502 | 0.015910 | 0.188647 |
| E5 | 0.631751 | 0.669279 | 0.296726 |
| E6 | 0.780989 | 0.766093 | 0.290488 |
| E7 | 0.018435 | 0.017350 | 0.185933 |
| E8 | 1.004071 | 0.918019 | 0.291327 |
| E9 | 0.981396 | 0.966158 | 0.288546 |

Latency retrieval là historical warm-model/query-encoding measurements reused; assembly là CPU replay mới trên cùng BGE tokenizer, chưa counterbalance/repeat. Không so hai cột như latency study đồng thời, không kết luận performance superiority. Execution E1→E9, frozen inventory order và1024→2048→4096 budgets; OS/model/tokenizer caches có thể ảnh hưởng.

Cùng1540 nguồn/16009 units, chunks1840/1863/1867, BGE-M3 pinned revision, PyVi BM25, filter=None, depth100/branch, RRF k60. Hybrid lấy tối đa200 candidates trước fusion rồi final pool100, khác single100; phải tính thêm computational cost. Raw rank evidence và raw selected spans được giữ riêng với restored context. Ở2048, canonical coverage raw-selected và restored khớp trên189 eligible query×config cells; không có bằng chứng metric này tăng do restoration, cũng không thay cho đầy đủ restoration-off budget ablation.

Actual context không vượt budget (0 violations). Overflow flag nghĩa là ít nhất một bundle trong pool100 bị skip; không đồng nghĩa answer thiếu evidence hoặc returned context vượt giới hạn. Post-context canonical-span redundancy0 là do interval union; chưa đo lặp ngữ nghĩa hoặc repeated synthetic headers. Raw overlap redundancy được báo riêng. WARN tokenization>8192 đến từ proposed oversized bundles khi đếm để skip; không đưa chúng vào encoder/generation, không truncation âm thầm.

Attempt evaluation_v1 dừng trước trace đầu vì Python tuple/list representation; run manifest và [investigation](failure_investigation.json) được giữ. Active evaluation_v2 so exact canonical bytes, regression kiểm thay span thực vẫn bị chặn. Current successful attempt0 failures. Input preflight1860 files PASS consistency, baseline673/673, strict legacy vẫn exit1 cho16 alignment paths. Không có independent researcher digest authentication; không tuyên bố chữ ký/trust migration.

[Error analysis](ERROR_ANALYSIS.md), [configuration selection](CONFIGURATION_SELECTION.md), [independent protocol](INDEPENDENT_BENCHMARK_PROTOCOL.md). Không có scientific superiority, statistical significance, generation scores hoặc independent test results. Training export BLOCKED; scientific novelty NOT_ESTABLISHED.
