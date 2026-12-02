"""Publish measured task reports, never human decisions or training releases."""
import collections,subprocess,sys,re,datetime
from .common import *
from .migration import PLAN
def markdown(name,text):write(DOCS/name,(text.strip()+'\n').encode())
def run():
    preservation=prior();q=lines(DATA/'active_benchmark_candidates_v3.jsonl');m=read(DOCS/'benchmark_candidate_manifest.json');a=read(DOCS/'BENCHMARK_LEAKAGE_AUDIT_ACTIVE.json');s=read(DOCS/'serialization_validation.json');pkg=read(DOCS/'portable_package_report_v2.json');plan=read(PLAN)
    for name,path in [('python_regressions.log','/tmp/task634b_python_release_final.log'),('node_regressions.log','/tmp/task634b_node_release_final.log'),('strict_training_gate.log','/tmp/task634b_strict_gate.log')]:write(DOCS/'logs'/name,Path(path).read_bytes())
    py=(DOCS/'logs/python_regressions.log').read_text();node=(DOCS/'logs/node_regressions.log').read_text()
    if not re.search(r'Ran 143 tests.*\n\nOK\s*$',py,re.S) or '# tests 42' not in node or '# pass 42' not in node or '# fail 0' not in node:raise ContractError('final named regressions not green')
    tests={'python':{'command':'.venv/task631b/bin/python -B -m unittest data_pipeline.experimental.task634b.tests data_pipeline.experimental.task634b.package_tests data_pipeline.experimental.task634.tests data_pipeline.experimental.task634.adjudication_v1.tests data_pipeline.experimental.task633b.human_review_v1.tests -v','methods':143,'pass':143,'fail':0,'error':0,'skip':0,'new_task634b':44,'rerun_prior':99,'log_sha256':sha(DOCS/'logs/python_regressions.log')},
           'node':{'command':'node --test data_pipeline/experimental/task634b/test_review.cjs data_pipeline/experimental/task634/test_adjudication.cjs data_pipeline/experimental/task633b/finalization_v1/test_review.cjs','tests':42,'pass':42,'fail':0,'skip':0,'new_task634b':18,'rerun_prior':24,'log_sha256':sha(DOCS/'logs/node_regressions.log')},
           'scope':'Real tokenizer/masks, all active180 hashes/spans, actual semantic vector cache, migration crypto and rejection tests, source/evidence/Gold validators under explicitly injected UNIT FIXTURE preflight, package corruption/unknown-file checks, standalone code verifier, DOM events/filter/revision/import/export. No actual researcher signature, CUDA backward or training inferred.',
           'historical_legacy_core':'NOT_RERUN; historical1FAIL/3ERROR remain historical, not green by implication',
           'attempt_history':[{'attempt':'initial Task634B Python','tests':33,'pass':26,'errors':7,'cause':'cryptography absent in existing isolated venv; replaced optional dependency with tested OpenSSL Ed25519 raw-input verification, no install'}, {'attempt':'initial combined Node command','exit':1,'cause':'nonexistent human_review_v1/test_review.cjs path; no tests ran; corrected to actual finalization_v1/test_review.cjs'},{'attempt':'intermediate successful invocations','scope':'33,135,141 Python and18,31,42 Node; not added to final distinct counts'}]}
    publish(DOCS/'test_execution.json',tests)
    from data_pipeline.experimental.task631.guard import frozen_check,BASELINE
    strict=frozen_check(ROOT)
    from data_pipeline.schemas.gold_annotation_v2 import load_context
    from .consumer_v1 import load_context as candidate_context
    def probe(fn):
        try:fn();raise ContractError('unexpected actual gate opening')
        except (ValueError,OSError) as e:return {'status':'BLOCKED','error_type':type(e).__name__,'error':str(e)}
    gate={'strict_legacy':strict,'actual_cli_exit':1,'actual_cli_log_sha256':sha(DOCS/'logs/strict_training_gate.log'),'old_semantic_loader':probe(load_context),'new_consumer_without_independent_approval':probe(lambda:candidate_context(ROOT,None)),
      'migration_plan_digest':digest(plan),'migration_plan':str(PLAN.relative_to(ROOT)),'activation':'NOT_APPROVED; independent signed exact plan+final seal and externally pinned public key required','semantic_gold':'NO_APPROVED_GOLD_RELEASE; original ReviewAuthority and require_training_export are unchanged','training_approved_samples':0,'actual_backward':'NOT_RUN_NO_CUDA_OR_APPROVED_DATA','actual_training':'NOT_RUN','external_groups':read(ROOT/BASELINE)['external_artifacts']}
    if strict['exit_code']!=1 or len(strict['violations'])!=16:raise ContractError('unexpected strict gate behavior')
    publish(DOCS/'training_gate_remediation.json',gate)
    protection=read(DATA/'active_benchmark_protection_manifest_v3.json');blocked=set(protection['sft_exclusion_ids']);previews=lines(DATA/'research_serialization_previews.jsonl');audits=lines(DOCS/'SFT_V2_CANDIDATE_AUDIT.jsonl');leakrows=lines(DATA/'active_leakage_rows_v3.jsonl')
    joined=[]
    for r,preview in zip(audits,previews):
        if r['selected_payload_id']!=preview['metadata']['original_selected_payload_id']:raise ContractError('SFT row order')
        hits=sorted(set(preview['metadata']['source_record_ids'])&blocked);sem=[x['question_id'] for x in leakrows if any(t['kind']=='SFT70' and t['id']==r['selected_payload_id'] for t in x['semantic_question_flags'])]
        joined.append({'selected_payload_id':r['selected_payload_id'],'active_reservation_overlap':hits,'semantic_question_flags':sem,'within2048':r['within2048'],'technical_without_authority':not hits and not sem and r['within2048'],'training_approved':False,'supervised_tokens':r['token_audit']['supervised_tokens']})
    scheck={'rows':joined,'active_dataset_sha256':m['dataset_sha256'],'active_protection_manifest_digest':digest(protection),'technical_without_authority':sum(r['technical_without_authority'] for r in joined),'reservation_conflicts':sum(bool(r['active_reservation_overlap']) for r in joined),'training_approved':0,'eligible_supervised_token_sum':sum(r['supervised_tokens'] for r in joined if r['technical_without_authority'])}
    publish(DOCS/'SFT_ACTIVE_BENCHMARK_CHECK.json',scheck)
    if scheck['technical_without_authority']!=60 or scheck['reservation_conflicts']!=10:raise ContractError('active SFT assessment changed')
    relevant=c=load_contract();unreserved=set(c['sources'])-blocked
    available=collections.Counter(c['sources'][sid]['domain'] for sid in unreserved)
    report={'version':'task634b-verification-1','observed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'observation_is_not_human_review_timestamp':True,'status':'PASS_COMPONENT_INTEGRITY_AND_LOCAL_REGRESSIONS; HUMAN_REVIEW_AND_TRAINING_RELEASE_PENDING',
      'preservation':preservation,'historical_files_matched':2461,'baseline_files_hashed':strict.get('files_hashed',673),'baseline_byte_integrity':'673/673; exact historical paths preserved; namespace strict CLI still fails',
      'corpus_sources':len(c['sources']),'evidence_units':len(c['evidence']),'benchmark_active':180,'benchmark_constructed':182,'quarantine':2,'structural_valid':180,'human_reviewed':0,'expert_or_qualified_scope_review_required':180,'is_gold':False,
      'active_candidate_manifest_digest':digest(m),'active_dataset_sha256':m['dataset_sha256'],'review_dataset_digest':read(DATA/'benchmark_review_dataset_v3.json')['dataset_digest'],'workspace_sha256':sha(DOCS/'BENCHMARK_REVIEW.html'),
      'exact_normalized_duplicates':0,'automated_cosine_threshold_flags':a['semantic_threshold_flags'],'manual_ai_near_topic_exclusions':2,'independence':'NOT_ESTABLISHED; AI_AUTHORED_REVIEW_REQUIRED; no family-unseen claim',
      'sft_research_previews':70,'real_qwen_mask_eos_pass':70,'sft_technical_without_authority':60,'reservation_conflicts':10,'sft_new_candidates':0,'sft_training_approved':0,'unreserved_source_upper_bound':len(unreserved),'unreserved_by_domain_upper_bound':dict(available),'unreserved_semantics_or_legal_eligibility':'NOT_ESTABLISHED; no SFT expansion before reviewed closure freeze',
      'old144_outputs_preserved':True,'new_llm_generated_answers':0,'adjudication':'8/8 resolved,0pending; original receipt/user confirmation unchanged; no rereview',
      'strict_gate_exit':1,'migration_actual_approval':False,'cuda_backward':'NOT_RUN','training':'NOT_RUN','portable_package':pkg,'tests':{'python_pass':143,'node_pass':42,'failed':0,'skipped':0},
      'final_seal':'Exact extension_manifest.json + sidecar published after these reports; no same-directory checksum is a signature or semantic authority.'}
    publish(DOCS/'verification.json',report)
    markdown('START_HERE.md',f'''# Task6.34B — actual benchmark construction và SFT readiness

**CONSTRUCTION: COMPLETED. HUMAN REVIEW / FREEZE: PENDING. TRAINING: BLOCKED.** Tên đề tài giữ nguyên: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Mở **[BENCHMARK_REVIEW.html](BENCHMARK_REVIEW.html)** để review180 câu hỏi mới trong cùng workspace. Export `task634b_benchmark_review.json`, có thể làm theo batch và resume bằng backup. Không cần review lại adjudication,24 references hoặc24 generation outputs.

-182 drafts đã soạn;2 câu gần development bị quarantine; **180 câu hoạt động**,60/lĩnh vực,164 ANSWERABLE +8 CLARIFICATION +8 UNANSWERABLE,8 multi-source.
-180/180 vượt kiểm cấu trúc/span/hash, **0 human-reviewed,0 Gold**. Cần đối chiếu relevance, facets, scope, alias/dependency closure; không dùng180 như independent final test đã phát hành.
-Actual semantic audit:5.800 unique texts +4 replacement encodings, BGE-M3 local/MPS; exact/normalized duplicates0, cosine flags0 ở ngưỡng đã ghi. AI đọc cặp gần nhất vẫn loại2 topical variants dưới ngưỡng. Không coi cosine thấp là chứng nhận độc lập.
-Exposure trực tiếp: **154 train-source,20 val-source,43 development-input-source,0 development-target-source,3 holdout-source**; các nhóm chồng lấp. Cộng dependency mới chỉ là khả năng thành165 train/11 holdout là upper bound bảo thủ, không phải links đã xác nhận.4 challenge proposals chỉ chưa thấy direct source trong lịch sử project đã audit; family và full closure không unseen.
-SFT70:70 serialized research previews,70/70 real Qwen template/mask/EOS PASS;281–1.076tokens,10.480 supervised tokens tổng.10 reservation conflicts; **60 đủ kỹ thuật sơ bộ,0 training-approved;0 new SFT**.
-Migration consumer v3 đã triển khai và kiểm thử, cần actual independent signed approval; old strict CLI vẫn exit1 cho16 alignment paths. Semantic Gold gate vẫn giữ nguyên.
-Final named regressions: **143 Python +42 Node PASS,0 FAIL/ERROR/SKIP**; không cộng các lần chạy lặp. Không rerun legacy core; lịch sử1FAIL/3ERROR không đổi thành xanh. CUDA backward/training chưa chạy.

[Báo cáo](TASK634B_REPORT.md), [active candidates](benchmark_candidates.jsonl), [manifest](benchmark_candidate_manifest.json), [active leakage audit](BENCHMARK_LEAKAGE_AUDIT_ACTIVE.json), [exposure](BENCHMARK_EXPOSURE_REPORT.md), [SFT readiness](SFT_V2_DATASET_READINESS.md), [gate remediation](TRAINING_GATE_REMEDIATION.md), [T4 readiness](QLORA_EXECUTION_READINESS.md), [verification](verification.json), [test execution](test_execution.json).

Archive **[execution code v2](../../../../data_pipeline/data/v2/experiments/task634b/task634b_execution_code_v2.zip)** chỉ chứa code/verified tokenizer metadata; không chứa benchmark authoring code, candidate data hoặc approved training payload. Notebook [13 stages v2](QLORA_V2_T4_v2.ipynb) chưa thực thi và cần full sealed repository cùng actual approval inputs; archive riêng không thay thế chúng. [Exact package hashes](portable_package_report_v2.json).

Giữ2461 pre-task files, baseline673/673,6 indexes/5570 persisted vectors theo prior byte seals,144 outputs/16 parsing failures/5 technical citation failures,70 research bindings,holdout414⊂423⊂437,pilot19 expert-pending và3 external groups EXTERNAL_UNVERIFIED. Không sửa corpus/index/TODO/roadmap/history, không training, Drive/Colab access, tải weights, global environment hoặc commit/push.

Các dataset construction_v1/v2, initial `BENCHMARK_LEAKAGE_AUDIT.json`, notebooks/package v1 và migration plans v1/v2 là lịch sử xây dựng. **Active: candidates v3 / review dataset v3 / migration plan v3 / execution package v2.** Không import backup của digest cũ sang payload mới. Chưa có human reviews nên không chuyển review cũ sang revisions.

Kiểm consistency bằng `python -B -m data_pipeline.experimental.task634b.guard --expected-sha256 DIGEST_ĐÃ_GIỮ_ĐỘC_LẬP`. Đọc sidecar chỉ chứng minh consistency, không reviewer authentication. Sau seal, không chạy builders vào namespace này; dữ liệu/review mới cần version đăng ký mới.
''')
    markdown('TASK634B_REPORT.md',f'''# Task6.34B — actual implementation report

Đã chuyển source-card preparation thành dataset thực: đọc180 cards và full admitted source texts; frame cũ có nhiều chủ đề ít phù hợp nên không ép một-card-một-question. Initial39 card sources được dùng trực tiếp; các cards còn lại được ghi disposition và thay bằng nguồn admitted có chủ đề cụ thể. Active180 dùng{m['direct_sources']} direct sources, ba lĩnh vực chia đều. Không tối ưu câu hỏi theo kết quả BM25/dense/hybrid hoặc variant chunking nào.

Canonical units được chọn ở cấp khoản hoặc article ngắn, giữ source hash/Unicode bounds/exact quotes, full source để review. Reference có authored summary và trích nguyên văn. Facets/conditions/actors/numerical fields là AI proposals cần kiểm nghĩa, không giả đầy đủ closure hoặc current-law. Alternate supporting sufficiency giữ UNKNOWN khi chưa có căn cứ review.182 drafts gồm2 topical variants đã loại trước human review; parent IDs/digests và quarantine ledger được giữ. Exposure-only revisions v3 tách membership trực tiếp khỏi dependency candidates chưa xác nhận; không đổi question/answer/evidence nên reuse actual semantic vectors đúng các text hashes.

Các acceptance thực tế:180 structural PASS;180 cần human/qualified scope review;0 đã review;0 benchmark frozen/Gold;70 existing SFT serialized previews;60 technical preliminaries sau10 reservation conflicts;0 new SFT;0 approved training samples; strict exit1; independent migration approval chưa có; CUDA backward0/training0. Mục tiêu180 đạt ở cấp AI draft, không ở cấp legally validated independent questions.

Audit actual history gồm7.404 SFT row observations từ raw/clean/train/val,70 selected research payloads,150 benchmark questions,24 development references,144 prepared requests và144 actual raw outputs. Dedup text để tiết kiệm encoding không làm mất occurrence/split IDs. Exact/normalized/Jaccard và all-pairs BGE CLS cosine được chạy thật; full source quotes trong references không dùng làm bằng chứng question leakage.5.800+4 vectors được lưu với hashes; ngưỡng là triage, không automatic approval. Highest development cosine~0,802 vẫn là một câu bị AI loại vì gần chủ đề, minh họa giới hạn ngưỡng0,90. Không có blinded independent authoring/semantic approval.

Một workspace gộp nguồn/evidence/relevance/answerability/conditions/exceptions/citations/exposure/closure. Có domain/type/risk filters, autosave/resume/import/export, version history, không chuyển ACCEPT cũ sang revision, blank reviewer/timestamp. Export chỉ là review tự khai và không nâng authenticated Gold. Structural edits giữ nguồn/evidence; nếu cần nguồn/evidence mới, ghi đề nghị trong rationale để tạo payload có binding mới.

Serializer dùng Qwen thật, không cắt/truncation; assistant content+EOS được supervise, system/user/role headers/padding=-100. New JSON wrappers có digest riêng và không kế thừa research acceptance làm training approval. Generator boundary đã triển khai nhưng từ chối policy chưa reviewed/frozen; không sinh new SFT từ benchmark hoặc generation outputs. Recipe/budget vẫn chưa approved.

Consumer migration là bản versioned của read/validate bodies, không monkeypatch original guards. Exact16 alignment paths, old baseline, historical chain và6 consumer code files được pin. Signature verifier fail-closed; signed test fixtures chỉ tồn tại trong temp/memory. Integration test tiêm UNIT FIXTURE vào boundary mới để kiểm các original source/evidence/Gold validators; đây không phải actual authorization hoặc cách vận hành. Actual invocation không approval vẫn dừng. Migration read-only approval không cấp semantic Gold/training authority.

Local regressions143 Python +42 Node thực chạy PASS. Initial33-test attempt có7 errors vì cryptography chưa cài; thay bằng OpenSSL sẵn có, không cài package. Initial Node combined command sai path trước khi chạy; corrected final invocation ghi trong test_execution. Initial semantic startup tìm sai safetensors filename, dừng trước embedding; actual successful run dùng cached pytorch_model.bin đúng SHA. Draft plans v1/v2 và notebook/package v1 giữ lịch sử; active versions có fixes và explicit semantic registry pin pathway. Không báo actual CUDA execution mới.

Prior2461 files khớp hashes; old strict namespaces vẫn FAIL. Three external groups không cần cho fresh-base weights/adapter initialization nhưng vẫn EXTERNAL_UNVERIFIED để tái lập historical v1; không được xóa checks hoặc nâng VERIFIED. Bước còn lại thật:review180 và closure/exposure strata, freeze được duyệt; duyệt exact serialized permitted-source SFT và independent consumer/Gold authority; sau đó mới T4 backward smoke và actual training.
''')
    markdown('BENCHMARK_EXPOSURE_REPORT.md',f'''# Active exposure — direct facts và unknown closure

Active180:154 có verified direct train-source membership;20 val-source;43 development-input-source;0 direct development-target-source;3 direct holdout437-source. Các nhóm chồng lấp. Exclusive strata: `{a['strata']}`. Tất cả7 source families của active dataset đã có project train-source exposure ở cấp family; không có family-unseen candidate.

4 source-only challenge proposals: `{a['source_unseen_challenge_proposals']}`. Chỉ được nói chưa thấy direct source trong named project SFT raw/clean/train/val và development-input inventory đã audit; chưa chứng minh dependency closure, aliases, external pretraining hay globally unseen. Không mặc định26 không-train-direct là unseen:17 thuộc val/raw stratum và5 dev-input stratum;4 chỉ đủ negative membership scoped.

165 train/11 holdout là conservative direct-or-possible-dependency upper bounds trong draft v1/v2. Literal Điều references chưa đủ để xác nhận cross-document target; active v3 giữ chúng trong `possible_dependency_exposure_overapproximation`, tách khỏi known direct facts. Full closure180/180 UNKNOWN, cần review cả dẫn chiếu, sửa đổi, supplements, aliases; current-law verification không thực hiện. Source-family aliases dùng canonical catalog IDs; legacy source-content hash là SHA256 JSON string, không trộn với raw UTF8 source_hash. Prior7404 legacy bindings được giữ và regression đã rerun.

Không xóa evidence khỏi1540-source RAG corpus. Active reservation bổ sung direct/possible closure IDs và giữ nguyên old437 holdouts/dev137/old180 reservations. Source overlap không tự là question leakage. Cả180 có actual text audits;0 exact/normalized matches và0 cosine flags ở ngưỡng ghi trước, nhưng2 topic-near drafts bị loại bằng AI screening.59 HIGH risks gồm exposure/possible-dependency risks,121 REVIEW; không phải59 proven question leaks.

Authoritative rows: [active_source_exposure](../../../../data_pipeline/data/v2/experiments/task634b/active_source_exposure.jsonl), [active audit](BENCHMARK_LEAKAGE_AUDIT_ACTIVE.json), [semantic base audit](BENCHMARK_LEAKAGE_AUDIT.json), [replacement audit](replacement_audit.json). Human-reviewed count0; chưa independent freeze/test release.
''')
    markdown('SFT_V2_DATASET_READINESS.md',f'''# SFT v2 — serialized research inventory, chưa release

70 exact selected payloads/binding digest đã audit lại;70 proposed chat serializations dùng tokenizer/template Qwen pinned thật. All70 encode/mask/EOS PASS, không truncate, tokens min281/p50489/p90773/max1076, tổng36665; supervised min77/p50139/p90232/max403, tổng10480.0 exact serialized duplicates.5 clarification proposals có enum CLARIFY; các reference wrappers là proposal mới, không chứng nhận citation sufficiency hoặc thông tin còn thiếu đã đầy đủ. Mask arrays thực lưu research_token_masks.jsonl, không nằm trong execution archive.

Active benchmark reservation làm10/70 xung đột;60 còn lại chỉ technical preliminary, với tổng{scheck['eligible_supervised_token_sum']} supervised tokens ở current preview.0 training-approved,0 new SFT, không tạo train/val/test split giả.60 còn cần reviewed semantic closure, source-component grouping, exact serialized payload approval và original semantic Gold authority. [Full70 audit](SFT_V2_CANDIDATE_AUDIT.jsonl), [active reservation join](SFT_ACTIVE_BENCHMARK_CHECK.json), [token measurements](serialization_validation.json).

Objectives có implementation/validation: strict JSON schema, valid enum, evidence grounding, citation labels, conditional clarification, actor/exception scope, concise practical reasoning.70 wrappers không thay cho các objectives đã human validated. Abstention chưa có trong70, phải tạo từ nguồn được phép sau benchmark freeze; không lấy8 benchmark negatives/corrections hay144 generated answers làm training. Generator chặn policy chưa frozen, source ngoài allowlist hoặc protected, missing/invalid exact quotes, known forbidden question/answer digests. Review/approval vẫn riêng với AI draft generation.

Upper bound ngoài conservative reservation là{len(unreserved)} sources, theo domain{dict(available)}; đây không phải số nguồn đã đủ relevance/closure/legal approval. Vì full closure chưa freeze, lượt này không được mở rộng SFT. Đề xuất có điều kiện: review pilot50 serialized samples trước, rồi hướng tới300–500 nếu đủ source components và reviewer capacity. Primary composition đề nghị40% grounding/citation,20% JSON/enum robustness,15% conditional clarification,10% abstention,15% actor/exception scope; concise reasoning là yêu cầu xuyên suốt. Đây là proposal, không samples đã tạo hay scientific optimality.

Median current139 supervised tokens chỉ giúp ước lượng:300–500 samples tương đương khoảng41.700–69.500 supervised tokens/epoch nếu phân bố tương tự; không lấy 2048×samples làm token budget. New objective lengths có thể khác, phải đo lại actual approved splits. Chưa pin max_steps/token budget vì approved data0. Split theo reviewed dependency components, train/validation không chồng component; final test đóng băng và không dùng chọn checkpoint. Final143 Python tests gồm exact real template, negative truncation/mask/padding cases và source/protection boundaries.
''')
    markdown('TRAINING_GATE_REMEDIATION.md',f'''# Strict consumer migration — approval package hoàn chỉnh

Actual old CLI exit1 vì16 unmanifested docs/research_alignment paths;673 baseline bytes và2461 pre-task files khớp. Không sửa allowlist, baseline hoặc frozen manifests. Actual old semantic loader dừng ở baseline. Xem [actual gate probe](training_gate_remediation.json), [active exact migration plan](consumer_migration_plan_v3.json), [implementation](../../../../data_pipeline/experimental/task634b/migration.py), [versioned consumer](../../../../data_pipeline/experimental/task634b/consumer_v1.py).

Plan v3 canonical digest: `{digest(plan)}`. Nó bind exact16 path/hash pairs, baseline manifest hash, intake digest, parent adjudication seal và6 new consumer files. Original projection/evidence/Gold read/validate bodies giữ nguyên theo AST regression, chỉ thêm explicit independently authorized versioned preflight và local loader chain. Old callers giữ nguyên. New preflight kiểm final exact extension seal, mọi historical/current path và fail khi unknown/missing/hash drift/symlink. No wildcard namespace approval.

Activation cần researcher kiểm plan/code và ký một event độc lập bằng enrolled Ed25519 key; bên chạy giữ SHA256 public raw32 key ngoài package. Không tự tạo researcher key, identity hoặc chữ ký thực. `verify_authorization` kiểm exact scope `{__import__('data_pipeline.experimental.task634b.migration',fromlist=['SCOPE']).SCOPE}`, plan digest, final extension seal digest, actual reviewer/timestamp và grants_training_authority=false. Signature64 bytes/base64; event dùng compact sorted UTF8 JSON. OpenSSL `pkeyutl -verify -rawin` theo [official documentation](https://docs.openssl.org/3.3/man1/openssl-pkeyutl/); không cài cryptography. Regression dùng keys tạm, không actual approval. Không gửi private key cho assistant.

Authorization envelope gồm researcher_public_key_hex và receipt{{body,signature_base64}}; body gồm scope,plan_digest,extension_seal_digest,reviewer,review_timestamp,grants_training_authority=false. Đây là schema hướng dẫn, không unsigned receipt được giả thành approval. Final extension digest ở extension_manifest.sha256; phải retain independently, không lấy sidecar làm trust root. `load_authorization(path, externally_pinned_key_sha, independently_retained_final_seal, semantic_registry_path=..., semantic_registry_sha256=...)` kiểm trước sử dụng. Approval file/key pin ngoài frozen package; import actual authorization cần fresh registered version.

Migration chỉ cho đọc/kiểm: `require_release` tiếp tục gọi nguyên require_training_export với actual ReviewAuthority từ independently pinned existing registry khi được cung cấp. Thiếu registry hoặc approval không biến thành Gold. Release còn phải bind reviewed protection path/digest, permitted approved payload digests, split files, disjoint components, exact model/recipe, positive steps/supervised budget và successful smoke receipt. Không tự bật consumer hoặc export/training.

Blocker→cách xử lý: (1)16-path consumer approval→review/sign exact plan+final seal bằng authority thật; (2)benchmark closure→review workspace180 rồi freeze actual accepted subset/components; (3)70 research accepts chưa training→approve exact permitted serialized payloads, giải quyết10 conflicts, tạo semantic Gold release ở version mới; (4)external groups→fresh-base v2 không dùng old adapter/checkpoints, còn historical replay cần supply/verify actual artifacts; tokenizer copy mới chỉ authenticate copy mới; (5)GPU/env→full sealed checkout + candidate PEFT/datasets environment/T4 smoke sau data gates.

Plans v1/v2 giữ lịch sử pre-publication; v3 bỏ optional cryptography dependency và hỗ trợ explicit semantic registry pin, không đổi source semantics. Original3 external groups vẫn EXTERNAL_UNVERIFIED. Không cung cấp actual signing key/approval hay Gold payload trong package này.
''')
    markdown('QLORA_EXECUTION_READINESS.md',f'''# Colab T4 — code-only execution readiness

Active [13-stage notebook v2](QLORA_V2_T4_v2.ipynb) chưa thực thi. Reuse `/content/task633b_venv` và `/content/task633b_exact_model/model.safetensors`; không tải weights lại hay restart. Default ALLOW_ENV_SETUP/ALLOW_WEIGHTS_DOWNLOAD/EXECUTE_SMOKE/EXECUTE_TRAINING=false. Nếu thiếu PEFT0.17.1/datasets4.3.0 thì báo runtime blocker; candidate additions chưa là CUDA-verified transitive lock. New venv khi được cho phép dùng with_pip=False và system pip --python, không ensurepip.

Exact base `{MODEL}`, revision `{REVISION}`, weights SHA256 `{WEIGHTS}`. Original prequantized AutoConfig được deep-copy và override duy nhất compute dtype FP16 trong memory, from_pretrained dùng dtype cho Transformers4.57.3. Không dequantize/requantize hoặc sửa original config/weights. Checks gồm loaded4bit,252 target modules, NF4/double, actual compute/floating dtype/device CUDA0, no PEFT trước adaptation; sau PEFT chỉ LoRA trainable, giữ FP16 quant compute và quan sát activations/finite nonzero backward gradients. Disk SHA kiểm lại trước/sau. No actual Task634B CUDA load/backward/training evidence.

Archive `{pkg['archive']}` SHA256 **`{pkg['archive_sha256']}`**. Canonical package manifest digest **`{pkg['package_manifest_digest']}`**; raw manifest-file SHA **`{pkg['package_manifest_file_sha256']}`**.78 entries; code-only static execution import closure + verified tokenizer/model metadata. Không có JSONL, SFT research previews, benchmark authoring code hoặc approved training payload. Package v1 giữ lịch sử nhưng không dùng; v2 loại các unrelated code chứa question drafts. [Package report](portable_package_report_v2.json).

Standalone `portable_readiness.py` chạy được từ archive đã verify, báo exact inventory/model SHA/env/CUDA availability. Nó không load LLM/backward và không chứng nhận FP16 runtime. Notebook execution cần full independently sealed repository; partial code package không thay data/manifests/semantic authority. Training gate giữ fail-closed. Stage6/7 validate approved release, protection và actual masks; stage8 backward8 microbatches/1optimizer step trên fresh adapter; stage9 reload fresh base/adapter cho training, không tiếp tục smoke adapter. Budget/checkpoint identities/token consumption được seal, resume chỉ exact recipe/release/model/env checkpoint; stage10 final validation; stage11 adapter-only export; stage12 zip full stdout/stderr/checkpoint state kể cả failure; stage13 matched evaluation preflight, không tự mở final test.

Code-package verification và corruption/unknown-file regressions chạy local thật. T4 GPU memory/latency/backward/optimizer result và actual approved training budget chưa có. Current blockers là human data/protection/authority và CUDA runtime, không phải thiếu notebook placeholder. Có [recovery cell](COLAB_CODE_READINESS.md) để kiểm code-only package trong session cũ mà không reinstall/download/restart; chưa nên bật training trước gates.
''')
    markdown('COLAB_CODE_READINESS.md',f'''# Optional code-only recovery check trên session cũ

Upload `task634b_execution_code_v2.zip` vào `/content` rồi chạy cell dưới. Chỉ kiểm package/runtime/assets, không inference/backward/train; không cần cài dependency, tải weights hoặc restart. Chưa có approved training payload nên không dùng archive này để thay full sealed repository ở notebook stage6.

```python
from pathlib import Path
import hashlib,zipfile,uuid,subprocess,json
archive=Path('/content/task634b_execution_code_v2.zip')
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='{pkg['archive_sha256']}'
root=Path('/content')/('task634b_code_'+uuid.uuid4().hex)
root.mkdir()
with zipfile.ZipFile(archive) as z:
    for n in z.namelist():
        assert not Path(n).is_absolute() and '..' not in Path(n).parts
    z.extractall(root)
state=Path('/content')/('task634b_readiness_'+uuid.uuid4().hex)
state.mkdir()
py=Path('/content/task633b_venv/bin/python')
assert py.is_file(), 'reuse exact existing venv; no install is attempted'
p=subprocess.run([str(py),'-B',str(root/'portable_readiness.py'),
    '--package-root',str(root),'--expected-manifest','{pkg['package_manifest_digest']}',
    '--model-path','/content/task633b_exact_model'],text=True,capture_output=True)
(state/'stdout.log').write_text(p.stdout)
(state/'stderr.log').write_text(p.stderr)
print(p.stdout);print(p.stderr);print('Full logs:',state)
assert p.returncode==0
# Preserve even failure logs before leaving the session.
logzip=state.with_suffix('.zip')
with zipfile.ZipFile(logzip,'x') as z:
    for f in state.iterdir():
        if f.is_file():z.write(f,f.name)
print('Export logs:',logzip)
```

Nếu assertion ở cuối cell dừng trước zip, có thể chạy riêng đoạn logzip để lưu logs; giữ nguyên notebook session output khi lỗi xảy ra trước subprocess. Cell12 của notebook13-stage export STATE độc lập sau failure. Không đụng previous Task633B startup logs, weights hoặc run-state namespaces.
''')
    return {'verification':report['status'],'python':143,'node':42,'package_sha256':pkg['archive_sha256'],'migration_plan_digest':digest(plan),'preserved_files':2461}
if __name__=='__main__':print(canonical(run()).decode())
