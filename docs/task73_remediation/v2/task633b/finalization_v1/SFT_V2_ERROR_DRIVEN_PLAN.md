# SFT v2 — error-driven readiness, chưa training release

**DESIGN UPDATED FROM ACTUAL144 OUTPUTS; SEMANTIC OBJECTIVES PROVISIONAL. TRAINING/EXPORT BLOCKED.** Technical formatting/citation defects đã quan sát; human generation review vẫn0. Không tự dùng model outputs,24 development references hoặc corrections của chúng làm training examples.

## Lỗi nào thuộc thành phần nào

| Actual evidence | Proposed objective / intervention | Component / prerequisite |
|---|---|---|
|11 invalid action enums: SNAPSHOT5, SUFFICIENT_EVIDENCE6 | Học exactly ANSWER/CLARIFY/INSUFFICIENT_EVIDENCE và response schema; toàn dataset phải schema-valid | SFT formatting có thể giúp; so riêng constrained-output/prompt/validator experiment trước khi quy cần fine-tune |
|1 outer Markdown fence | Plain structured JSON, không code fence | Diagnostic parser strip cứu1; primary không đổi. Có thể xử lý parser hoặc explicit prompt, không nhất thiết SFT |
|4 malformed raw JSON, cả4 đạt512 tokens, cùng rental-return question | Ngắn, đầy đủ obligations/exception, escaping đúng; giữ đủ fields | Output-format/length planning. Prompt/decoding riêng với exact fresh plan; không tự tăng cap hoặc sửa actual outputs |
|5 invalid citation strings trên parsed outputs | Chọn exact S-label gắn input, không dùng tên luật/full source ID làm label | SFT citation selection + clearer prompt labels hoặc constrained decoder. Valid label vẫn cần claim grounding review |
|G2/G4 cùng5 lỗi, tất cả5 exact messages/token IDs giống nhau | Không nhân đôi chúng như independent training/error evidence | Dedup analytic phenomena theo question+actual text+context; không suy structure/Hybrid đều gây lỗi |
|G3/G4 NĐ81 thiếu primary span nhưng có Article19 alternative support | Review alternate evidence annotation và claim-citation support | Annotation/metric/context assembly issue trước; không ép abstain và không gán model hallucination từ coverage0 |
|Lexical/action candidates:32 incomplete,26 wrong-action,17 unnecessary-abstention,12 clarification screens; overlap | Conditional clarification, actors/AND-OR/exceptions, evidence-faithful response và appropriate abstention | **Chờ actual human adjudication**. Đây là screens/false positives có thể có, không là measured semantic error rates |
|Study-leave answer G4 gán ND81 và payer answers G1/G3 có câu tự mâu thuẫn | Source attribution và contradiction avoidance | AI candidate, chờ pilot/expanded controlled human audit trước khi chọn sample labels |

SFT không thể khôi phục nguồn cần thiết bị bỏ khỏi input. Với evidence thực sự thiếu sau review, học ask/abstain; với alternative evidence đủ, học synthesize và cite nguồn thay thế. Hai nhóm cần labels riêng, không dùng canonical-coverage flag thay semantic label. Không “học” từ answer đúng nhờ prior knowledge rồi gọi là grounding.

##70 candidates hiện có

Audit mới [sft70_readiness_audit.json](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/sft70_readiness_audit.json):70/70 selected payload hashes và binding digest khớp,27 pilot +43 batch1. Training-export flags false, authenticated approval NOT_PROVIDED. Pilot19 vẫn NEEDS_EXPERT_REVIEW ngoài70, expert PENDING. Holdout414⊂423⊂437 giữ nguyên,0 known direct/dependency overlap của70 với437.

Known direct/dependency overlap với21 frozen development target sources:0. Nhưng **7 candidates overlap với137 sources thực xuất hiện trong generation inputs**;41 candidates overlap4 target document families,70/70 overlap13 model-input document families. Đây là exposure inventory, không phải hoàn chỉnh alias/dependency/semantic closure;0 direct overlap không chứng minh independence. Không dùng những7 samples làm “unexposed” control; cần protected-component review trước bất kỳ release.

Các payload là research candidates, không phải ready-made approved grounded chat examples. Chưa approve message serialization, actual assistant supervision tokens/EOS/masks hoặc evidence completeness cho training. Không tạo samples/export trong task này.70 không được mặc định là train-ready dù byte hashes PASS.

Actual CLI `validate_gold_annotations_v2 --require-gold-ready` exit1 và semantic loader cũng dừng ở own strict preflight (16 alignment paths). [Log](logs/training_gate.log). Không gọi semantic validation PASS khi chưa tới được bước này, không bỏ guard để dùng candidate data.

## Composition proposal sau benchmark protection và human error review

Không cố đạt1.000 samples. Dùng primary objective để quota không double-count, secondary tags để theo dõi overlaps. Mọi sample đều phải đạt strict schema, citation labels và reviewed source grounding.

| Primary objective | Proposed share of approved pool |
|---|---|
|Source-grounded synthesis /multi-clause |35% |
|Actors, conditions, exceptions, numeric/time precision |20% |
|Conditional clarification |15% |
|Insufficient evidence /safe abstention with reviewed negatives |15% |
|Citation-to-claim alignment |10% |
|Concise, correctly escaped JSON robustness |5% |

Đây là design quota100%, không là actual dataset counts. Reweight sau adjudication; scope, source diversity, reviewer capacity và supervised-token budgets quyết định size. Có thể pilot60–120 reviewed, source-diverse samples nếu đủ nguồn ngoài protected closure; chưa chốt số này, chưa sinh sample. Không copy/paraphrase24 questions/references/144 outputs. Nếu protection làm pool không khả thi, dừng proposal và báo scope, không hạ protection để đủ quota.

Split train/validation theo **reviewed source/dependency components** trước sampling, target khoảng80/20 theo components nếu strata đủ; không random row split, không chia aliases/derivatives/parents/dependencies giữa splits. Benchmark final protected riêng, không dùng để chọn LR/checkpoint. Exact/near/semantic leakage audit phải so cả SFTv1,70 candidates, generator inputs và development/exposure inventory.

## Matched QLoRA v2 proposal

Tái sử dụng recipe thiết kế Task633, không tuyên bố đây là optimum:

| Setting | Proposed fixed recipe |
|---|---|
|Base/revision/weights |Exact unadapted Qwen đang verified trong execution v2; không continue external adapter v1 |
|Loading |Prequantized NF4/double/uint8, corrected in-memory FP16 AutoConfig, original weight/config bytes giữ nguyên |
|Adapter |Fresh LoRA r16,alpha32,dropout0,biasnone; q/k/v/o/gate/up/down projections |
|Sequence |2.048 actual Qwen tokens **training** gồm template+context+assistant; inference cap4.096 khác. Mọi overlength fail/reassemble whole evidence rồi review payload mới; không truncate âm thầm |
|Batch |1×gradient accumulation8, effective8; gradient checkpointing |
|Optimization |LR2e-4, paged_adamw_8bit, cosine,seed42; fixed matched recipe, chưa chạy |
|Supervision |System/user/context/header/padding=-100, assistant content+exact EOS supervised; verify actual masks and pad/EOS behavior |
|Budget |**max_steps/epochs/total supervised tokens: NOT_FIXED** trước approved data/token audit; không mặc định3epochs |
|Evaluation/checkpoint |Predeclare step/token-based validation and end-of-run validation; chọn bằng validation loss + blind development behavior, không bằng train loss hoặc final test |

Inference T4 thành công **không chứng minh backward/training fit**. Cần environment/package lock cho PEFT/datasets/Trainer và fresh isolated training attempt; không cài ở lượt này. Thực hiện được authorise riêng: reviewed data release → real-token/mask audit → T4 one-step backward smoke (trainable targets/gradients/NaN/peak/time/OOM) → predeclared supervised-token budget → actual training. Model guard v2 unadapted giữ nguyên; adapter-bearing inference phải có new exact protocol/manifest/adapter pin, không bypass NO_PEFT guard.

## Matched evaluation

Khóa base-noRAG/base-E1/base-E9 và fresh-adapter-noRAG/E1/E9 trên **cùng** queries, contexts, prompt, tokenizer,512-output cap và decoding. Model/adapter identity là intended factor; không đồng thời đổi parser/prompt/chunking/budget. Parser normalization, constrained decoding hoặc compact headers cần experiments riêng với primary và diagnostic outputs tách rõ. Counterbalance order hoặc predeclare paired resource design, tính cả training/inference costs.

Development có thể dùng để chọn config nhưng không gọi independent test. Blind human rubric giữ legal correctness/completeness/grounding/citation/answerability/unsupported claims/overall; technical schema/citation metrics vẫn riêng, failures giữ denominator. Phân tích theo question/dependency-component clusters và exposure strata; chỉ infer statistics nếu clusters/assumptions đủ và plan có trước results. So cùng supervised-token budget/source exposure nếu đánh giá dataset quality/volume; lưu actual consumed tokens/repeats, không suy từ max_steps×max_length. Final independent test chỉ chạy sau locks/freeze, không dùng labels để SFT tiếp trong cùng đánh giá.

**Current readiness:** format/citation training hypotheses có empirical support; semantic objectives pending human review; approved data/independent benchmark/strict migration/backward smoke/token budget chưa có. Training gate vẫn BLOCKED.
