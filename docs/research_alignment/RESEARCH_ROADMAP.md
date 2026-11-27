# Roadmap đề xuất — chờ duyệt

Không sửa TODO.md, implementation_plan.md hay task IDs đã hoàn tất. Bảng này là mapping tiến về nghiên cứu chính, không viết lại lịch sử.

| Thứ tự | Gói công việc / điểm nghiệm thu | Task cũ |
|---|---|---|
| 1 Research Alignment | Audit và protocol hiện tại; duyệt scope/status/gaps | 6.30C thay hướng expansion; kế thừa6.25–6.30B |
| 2–5 Chunking + hybrid verification + benchmark development | Một experimental harness: frozen source contract,3 chunkers,canonical mapping,isolated retrieval adapters,reviewed dev set | 4.1–4.4,6.1–6.5,5.1–5.2,6.28A–D |
| 6 Retrieval experiments | Freeze test sau review; E1–E9 rank+budget; paired cluster CI | 9.1,9.3,9.4 |
| 7 End-to-end RAG evaluation | Minimal grounded answer pipeline, cùng model/prompt, blind rubric | 8.1–8.4,9.2 |
| 8 Ablation | Parent/header/dependency/rerank contrasts và cost | 6.5,9.3 |
| 9 Fine-tuning optional | Chỉ nếu error evidence và release/data/model provenance cho phép; otherwise deferred | 5.3–5.5,6.29/6.30 expansion,7.x,9.5 |
| 10 Error analysis | Phân nhóm theo nguồn/type/condition/exception/reference/fragmentation; negative results và limits | 9.4 |
| 11 Product finalization | API/UI, citation display, snapshot disclosure, health/end-to-end smoke | 8.4–8.5,10.3 |
| 12 Scientific paper | Literature đã xác minh, method, results, reproducibility package | 10.1–10.2 |

**Một bước triển khai tổng thể tiếp theo có giá trị cao nhất:** xây “Canonical-evidence RAG experimental harness” dùng lại source/evidence engine và retrieval code. Gói bao gồm admitted-only source contract, fixed/recursive/structure adapters, source-span mapping, parent-context restoration có budget, BM25/dense/hybrid adapters theo namespace riêng, canonical metrics và per-query logs; chuẩn bị20–30 câu development do người thật review để kiểm pipeline. Những câu này thuộc dev, không nâng từ SFT accepted, không là test cuối. Chỉ chạy pilot/harness sau duyệt implementation; không cần app/adapter mới.

Definition of done của gói: cùng1.540 source hashes giữa3 variants; source coverage1, không mất legal text; no duplicate/orphan IDs; dependencies/overflow minh bạch; exact mapping/citation tests; RRF regressions giữ; test bundle kiểm known metric values; end-to-end dev trace tái lập; all UNKNOWN/failed runs accounted; training gate không thay. Index mới chỉ được tạo khi implementation scope được duyệt. Benchmark gold150–200 là công việc có reviewer, không tự sinh rồi approve.

Ước lượng lập kế hoạch, không cam kết: harness/chunking/retrieval verification8–12 ngày kỹ thuật; benchmark author/review/adjudication10–18 ngày người làm (có thể song hành; phụ thuộc reviewer); retrieval study/statistics3–5 ngày; grounded generation/evaluation5–8 ngày; ablation/error analysis3–5 ngày; product3–5 ngày; literature/paper5–8 ngày. Tổng37–61 person-days, thường8–13 tuần một người nếu review/compute sẵn; chưa gồm fine-tuning optional hoặc khôi phục external artifacts. Gói tiếp theo8–12 ngày kỹ thuật + thời gian review20–30 dev questions; sau pilot mới cập nhật ước lượng lớn.

Dừng tại báo cáo này để người nghiên cứu duyệt. Không tự bắt đầu harness, thay guard, index hoặc sửa roadmap gốc.
