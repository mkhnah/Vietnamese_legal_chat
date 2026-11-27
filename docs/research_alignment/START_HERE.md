# Task 6.30C — Research Alignment and RAG Experimental Readiness

**RESEARCH ALIGNMENT: PASS trong phạm vi audit và thiết kế. EXPERIMENTAL READINESS: PARTIAL; chưa đủ điều kiện chạy nghiên cứu chính thức.** Roadmap mới đang chờ duyệt, không thay TODO/roadmap gốc.

Tên đề tài giữ nguyên: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Kết luận quan trọng: tái sử dụng corpus/evidence/retrieval đã có; ưu tiên canonical-evidence experimental harness và benchmark độc lập. Ngừng mở rộng SFT1.000. Legacy retrieval có1.815 chunks từ1.545 nguồn, gồm7 chunks của5 nguồn QĐ2699 chưa admitted; projection nghiên cứu chỉ1.540 nguồn. Evidence units v2 không tự động là retrieval chunks.

| Hạng mục báo cáo | Actual status |
|---|---|
| Structure-aware chunking | PARTIALLY_IMPLEMENTED — spans/headers có; thiếu full parent/dependency restoration và mapping experimental |
| Fixed-size baseline | NOT_IMPLEMENTED như baseline độc lập |
| Recursive baseline | NOT_IMPLEMENTED như baseline độc lập |
| Dense retrieval | IMPLEMENTED_AND_VERIFIED lịch sử; live runtime hiện tại NOT_VERIFIED |
| BM25 retrieval | IMPLEMENTED_AND_VERIFIED — artifact hash/mapping mới kiểm, runtime lịch sử |
| Hybrid RRF | IMPLEMENTED_AND_VERIFIED lịch sử + code audit; chưa rerun dependency suite |
| RAG pipeline | NOT_IMPLEMENTED đầu cuối; retrieval/reranker components đã có |
| Independent benchmark | BLOCKED phát hành; schema/candidates/leakage audit đã có |
| Evaluation pipeline | PARTIALLY_IMPLEMENTED — validators/coverage có, E1–E9 runner chưa có |
| Experimental readiness | PARTIAL — dependency environment, baselines, reviewed test, runner và generation còn thiếu |
| Scientific novelty | NOT_ESTABLISHED |
| SFT expansion | DEFERRED |
| Fine-tuning | OPTIONAL / DEFERRED |
| Previous research artifacts | LOCAL BYTE INTEGRITY VERIFIED;3 external groups EXTERNAL_UNVERIFIED |
| Training export | BLOCKED — gate thực tế exit1 đúng lý do chưa approved Gold |

Kiểm tra mới: baseline673/673 hashes trước/sau;1.161 manifest-bound paths khớp;1.540 source fingerprints;16.009 evidence spans/hashes/parent bounds;70 accepted payload hashes;holdout414⊂423⊂437. Accepted analyzer tái lập byte-identical.176 core tests +8 finalization tests PASS; không cộng tests lịch sử vào184 này. Mẫu pilot số19 vẫn pending expert, ngoài70 accepted. Các checks kỹ thuật không chứng nhận semantics/current-law/reviewer authentication.

**Guard compatibility cần xử lý:** strict baseline CLI PASS trước khi tạo tài liệu, nhưng sau đó báo `unmanifested_protected_path` cho namespace mới do người dùng yêu cầu. Đây là giới hạn allowlist cũ, không phải file cũ bị sửa. Giữ nguyên guard và manifests; verification phân biệt strict CLI status với byte integrity. Không tuyên bố strict final gate PASS.

Đọc theo thứ tự:

1. [Audit implementation](PROJECT_IMPLEMENTATION_AUDIT.md), [gap matrix](RESEARCH_GAP_MATRIX.md).
2. [Phạm vi](RESEARCH_SCOPE.md), [research questions](RESEARCH_QUESTIONS.md).
3. [Chunking](CHUNKING_METHOD_COMPARISON.md), [hybrid retrieval](HYBRID_RETRIEVAL_AUDIT.md).
4. [Benchmark](BENCHMARK_DESIGN.md), [experimental protocol](EXPERIMENTAL_PROTOCOL.md), [metrics](EVALUATION_METRICS.md).
5. [Roadmap và ước lượng](RESEARCH_ROADMAP.md), [literature search plan](RELATED_WORK_SEARCH_PLAN.md), [paper outline](PAPER_OUTLINE.md).
6. [Verification thực tế](verification.json), [log checks](checks.log), [read-only audit script](verify_read_only.py).

Bước triển khai tổng thể đề nghị: **Canonical-evidence RAG experimental harness** nối1.540 nguồn admitted→3 chunkers→BM25/dense/hybrid→canonical metrics/context budgets, kèm20–30 development questions review thật. Tận dụng source/evidence/BM25/RRF, không dựng lại từ đầu. Ước lượng8–12 ngày kỹ thuật cộng thời gian review; toàn nghiên cứu37–61 person-days, phụ thuộc reviewer/compute, chưa gồm SFT optional.

Không thay implementation chính, index, data, review, TODO hoặc roadmap gốc; không thực hiện benchmark chính thức, cài phần mềm, truy cập Drive/Colab, training, commit/push. Dừng sau báo cáo này để duyệt roadmap.
