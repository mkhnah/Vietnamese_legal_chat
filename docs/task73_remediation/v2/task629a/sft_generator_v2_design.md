# SFT Generator v2 — candidate-only design

Module mới nằm trong namespace remediation `docs/task73_remediation/v2/task629a/`: `sft_candidate_v2.py` (contracts/IO/protection/group primitives), `generate_sft_candidates_v2.py` (source eligibility/selection/evidence-first generation), `validate_sft_candidates_v2.py` (independent technical validator), `build_sft_pilot_v2.py` (orchestration/artifacts), `test_sft_generator_v2.py`. Baseline guard coi toàn bộ thư mục generator v1 là protected: không thêm module vào đó, không sửa guard hoặc baseline manifest.

## Pipeline

Question family/scope → authoritative approved-only projection → exact evidence units → required parent prefixes → scoped dependency/holdout check → extractive proposed answer + source citation → bounded screening → independent technical validation → full human review queue. Không sinh đáp án trước rồi tìm nguồn. Identity dùng official_title/document_number của projection, hierarchy tách riêng. Raw UTF8 content hash khác v1 JSON-NFC.strip hash; source_record_fingerprint còn pin record projection.

Candidate schema là object riêng; không đổi gold enum/workflow. ID = `SFTV2-` + fullSHA256 canonical JSON của IDENTITY_FIELDS (source fingerprint, legal identity, question/answer/scopes/units/context/config/strategy). CONFIG digest và generator version được pin. Review/technical status changes không biến một candidate thành approved data; mọi review decisions null, receipts[], eligibilityfalse/current-lawfalse.

ARTICLE_FULL giữ whole ARTICLE gồm unnumbered tails; CLAUSE giữ whole unit và article intro; POINT giữ article intro và clause lead-in đến first point, không lấy sibling làm lead-in. MULTI_CLAUSE chỉ trình bày các khoản cùng article với citation/scope explicit; không tự suy quan hệ nhân quả/nghĩa vụ giữa chúng. Conditions/exceptions/rights lấy nguyên provision để giữ scope, không bịa paraphrase kết luận. Required facets là enclosing scoped units, không atomic legal rules/approved denominator. Các role fields chỉ đánh dấu unit có lexical signals, không chứng minh đã tách đầy đủ actor/condition/exception.

## Dependencies, risk và selection

Để tránh missing dependencies, pilot defer nguồn có explicit law/article/clause/point references, amendment/temporal language hoặc external framework chưa resolve; annex/large articles được defer cho scope review, không sửa/truncate. Pattern triage cố ý thận trọng và có false deferrals; lexical reference absence không chứng minh semantic dependency closure tổng quát. Validator kiểm lại scoped reference signals, không chỉ tin generator metadata.

Protection giữ original414 và accepted423; thêm actual regression-only sources và conservative exact/near derivatives phát hiện, không đổi blocklist cũ hoặc RAG. Whole-source exact aliases được kiểm kể cả ngắn; clause/point derivatives≥20words; word5 Jaccard≥0.8 hoặc containment≥0.9 với≥10shared shingles. Đây là guard lexical, semantic aliases/leakage UNVERIFIED. Fixed-point protection không chứng nhận globally approved holdout closure.

Selection deterministic: eligibility trước, feature-gain (domain/document/length/hierarchy/clauses/points/conditions/exceptions/rights/numerics), tối đa2source/document, seed-bound SHA tie-break; tổng union≤25 gồm direct/context/dependency. Không chọn theo yield hoặc ép đủ25. Parent text cùngsource không làm tăng union. Source groups nối shared dependency/context IDs và selected-source exact/near derivative candidates; chỉ plan, assigned_split=null, không tạo train/val files.

## Screening và validator

Dùng nguyên assessor D.2 đã pin, body bỏ citation wrapper trước screening. Whole-source equality có thể SUPPORTED theo bounded restatement contract, nhưng question-level semantic completeness luôn HUMAN_REVIEW_REQUIRED. Không dùng keyword/length/similarity như bằng chứng duy nhất cho semantic approval. UNKNOWN không phải tự động sai; valid-source UNKNOWN → human review; missing required source → DEFER/EXCLUDE.

Independent validator không import generator/builder, không build lại để làm oracle. Nó đọc actual schema/units/projection, kiểm source title/article/clause/point, raw/projection hashes, exact spans/hierarchy, parent-prefix reconstruction, whole extractive answer contract, required dependency and holdout/alias guards, IDs/lineage/groups/risk/review/eligibility/limit. Low-level source/schema/hash/similarity/group primitives được dùng chung: đây là technical consistency/integrity, **không independent semantic verification**. Paraphrase annotation branch chỉ chấp nhận exact source-bound registry entry và vẫn review required; production registry rỗng, không generic paraphrase backend. Historical two-fact paraphrase chỉ positive control, không vào pilot.

Risk HIGH cho conditions/exceptions/numeric/complex parent/multi-clause, multi-source và practical nếu sau này có facts phù hợp; LOW chỉ bounded restatement hoặc nonlegal clarification rõ scope. 100% actual pilot QA cần người nghiên cứu duyệt6.29B, không sampling/batch approval. Legal practical application không tạo vì không có actual case facts/verified necessary dependencies. No legal LLM/API/model/embedding/inference used.

## Reproducibility / IO

Default builder read-only; --write chỉ fresh-only ở hai task629a prefixes. Refuse existing destination trước publication, O_EXCL/O_NOFOLLOW; no old namespace. --reproduce so byte data/review artifacts, không execution duration/runtime logs. Final authoritative manifest tạo sau final QA, pin source/input manifests, code/tests/config/schema/protection/candidates/counts/status. Không có initial stale publication manifest.
