# Khoảng trống cần khép lại

| Gap | Hiện có | Việc cần làm / nghiệm thu | Liên kết cũ |
|---|---|---|---|
| Corpus thí nghiệm khác corpus index cũ | 1.540 admitted vs 1.545 legacy | Manifest chung 1.540; không đưa 5 QĐ2699 vào index experimental; giữ index cũ | 6.26–6.28, 6.1–6.2 |
| Evidence không đồng nhất chunk | 16.009 evidence units; 1.815 legacy chunks | Canonical Unicode spans và source hash trên mọi variant; mapping theo interval | 4.1–4.4, 6.28 |
| Parent/exception/cross-reference context | Heading và source preservation | Dependency closure có nhãn required/contextual/unresolved, không truncate silently | 6.28D.1–D.3 |
| Thiếu đối chứng chunking | Chỉ production splitter và fallback | Fixed/recursive/structure adapters chung tokenizer/corpus/config | 4.x, 9.1/9.3 |
| Retrieval parameters cố định trong code | top20/15, collection cố định | Experiment adapter ghi effective config; không âm thầm dùng requested topK vượt cap | 6.1–6.5 |
| Benchmark chưa độc lập được duyệt | Legacy150, v2 drafts, holdouts | 150–200 mới theo nguồn/scope, review thật, source-family dev/test, contamination audit | 5.1–5.2, 6.28A–D |
| Thiếu paired evaluation runner | Validators/coverage local | E1–E9 + token budgets + per-query output + CI clustered | 9.1–9.4 |
| Thiếu generation QA | Retrieval/rerank có | Minimal grounded generation/citation contract; chưa cần ReAct/app đầy đủ | 8.1–8.4 |
| Strict guard chưa biết namespace mới | Hash bảo vệ v1 hoạt động | Ngoại lệ chỉ namespace alignment trong policy đã review; giữ bytes/gate | 6.25 |
| Novelty chưa xác lập | Engineering nhiều thành phần | Literature screening thực tế, so nearest methods; không claim novelty trước | 10.1 |

Không xây lại parser, evidence engine, BM25 hay RRF đã có. P0 là một gói experimental harness xuyên suốt source→chunk→retrieval→canonical evaluation, kèm benchmark development được review; không tiếp tục phân mảnh thành các vòng SFT paperwork.
