# Fresh QLoRA v2 protocol — T4 readiness, NOT_RUN

[Notebook chưa thực thi](notebooks/qlora_v2_T4_readiness.ipynb) và [primitives](../../../../data_pipeline/experimental/task633/finetuning.py) tái sử dụng exact Qwen tokenizer/chat template, legacy response-only masking/EOS/AssistantCollator và LoRA targets; không sửa notebook/config/history cũ. Không mount Drive, không tải weights/cài phần mềm, không actual backward/train/adapter export. Notebook có flags False và không chứa `trainer.train()`; actual training cần task riêng sau gates. Không claim T4 smoke PASS.

| Setting | Proposed controlled recipe |
|---|---|
| Base | unsloth/Qwen2.5-3B-Instruct-bnb-4bit @2672b588848527e456d320c11926c794539f47d5 |
| Adapter | Fresh, không continue Adapter v1 |
| Quantization | NF4/double quant, FP16 compute trên T4, actual Linear4bit kiểm trước load use |
| Sequence |2.048 actual Qwen tokens gồm template+evidence+assistant; inference cap4.096 là cấu hình riêng |
| LoRA |r16,alpha32,dropout0,biasnone; q/k/v/o/gate/up/down projections |
| Optimizer |paged_adamw_8bit/cosine; đây là proposed optimizer change từ legacy adamw_8bit, không so quality khi khác recipe |
| LR/seed |2e-4/42 |
| Effective batch |1×GA8=8, khác legacy2×GA4; phải ghi delta resource, giữ recipe giống giữa arms |
| Training budget |Chưa đặt max_steps/total supervised tokens trước khi có approved dataset; không mặc định3epochs |

Manifest future phải chứa exact train/val files/hashes, approved message-payload digests, reviewer authority/receipts, leakage audit digest, protected source/dependency components, exposure/split policy và independently pinned release digest. Primitives yêu cầu existing Gold training gate/strict preflight; hiện tại không pass. Muốn migration guard phải task riêng được duyệt, không override loader hoặc sửa trust root để chạy.

Source/dependency-component split trước sampling; train/val không chia cùng aliases/derivatives/parent/dependency component. Block final-test và development questions/answers/evidence components khỏi SFT. Text equality không đủ. SFT training grounding format nhất quán với deployment, context perturbation có review riêng. Không xóa holdout evidence khỏi retrieval corpus.

Audit thực bằng Qwen template: prompt labels=-100; assistant content và đúng một EOS supervised; right padding=-100 kể cả pad/eos sharing; template prefix round-trip proof. Overlength => fail, reassemble whole evidence rồi review payload mới; không truncate câu trả lời hoặc silently drop condition. Các contract tests hiện chỉ synthetic in-memory fixtures, không SFT data. Future training manifest phải ghi exact tokens/supervised tokens và excluded/reviewed overlength inventory.

T4 trước training: pin dependencies/package versions, model file hashes, template và data manifest; load local exact four-bit model; kiểm actual device/compute dtype/trainable targets. Backward1-step smoke riêng, gradient/label/NaN checks, peak allocated/reserved, RSS, step time và OOM; fail thì dừng, thay batch/seq cần new attempt + token audit. Thêm GPU monitor callback/NVML sampling trong task thực thi; notebook hiện chưa đo GPU. Checkpoint mỗi50 steps là proposed cadence, validation cũng50; nếu pilot dưới50 steps phải bổ sung validation cuối và ghi cadence trước chạy. Validation loss chỉ chọn cùng với blind development behavior, không chọn bằng train loss. Không báo v2 tốt hơn từ loss.

Learning curves theo approved source-diverse subsets và fixed supervised-token budgets, chẳng hạn25/50/100% của pool đã duyệt nếu đủ capacity; cố định budget schedule trước xem scores. Để tách ảnh hưởng quality, matched arms phải dùng cùng base/revision/recipe/training tokens/source exposure; nếu không match được thì kết luận association và ghi confounding. Theo dõi actual consumed tokens/repeats qua callback, không suy từ epochs hoặc max_steps×max_length. Dataset size/steps/early-stop rule chưa freeze khi chưa biết approved pool.

Đánh giá cùng base-noRAG, base-E1/E9 và fresh-adapter-noRAG/E1/E9 trên contexts/prompt cố định; human blind rubric và claim-level rates. Phân tích source exposure và retrieval vs generation errors, không bắt adapter thắng. Chọn checkpoint/config trước independent frozen test. **QLoRA v2 readiness PARTIAL; data release, authentication, CUDA smoke và training budget còn thiếu.**
