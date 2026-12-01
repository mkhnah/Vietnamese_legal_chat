"""Reports computed from verified actual outputs; no semantic scores are manufactured."""
from .common import *
from collections import Counter

def table(headers,rows):
    clean=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '| '+' | '.join(headers)+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+''.join('| '+' | '.join(clean(x) for x in row)+' |\n' for row in rows)

def run():
    s=read(DATA/'analysis_summary.json');m=s['metrics'];imp=read(DOCS/'IMPORT_VERIFICATION.json');sf=read(DATA/'sft70_readiness_audit.json');audit=lines(DOCS/'per_request_error_audit.jsonl');paired=read(DATA/'paired_question_audit.json');alternative=read(DATA/'alternative_evidence_audit.json')
    pct=lambda a,b:f'{a/b*100:.2f}%'
    main=table(['Arm','Inference','Strict schema','Parse failures','Citation valid /all','Citation valid /parsed','Truncated'],[[r['group'],f"{r['inference_success']}/{r['outputs']}",f"{r['schema_compliant']}/{r['outputs']} ({pct(r['schema_compliant'],r['outputs'])})",r['parse_failures'],f"{r['technical_citation_valid']}/{r['outputs']}",f"{r['technical_citation_valid']}/{r['schema_compliant']}",r['truncated_outputs']] for r in m])
    latency=table(['Arm','Input tokens median /P95','Output tokens median /P95','Latency median /P95 (s)','Generation allocated /reserved (MiB)'],[[r['group'],f"{r['input_tokens_median']:.1f} / {r['input_tokens_p95']:.2f}",f"{r['output_tokens_median']:.1f} / {r['output_tokens_p95']:.2f}",f"{r['latency_seconds_median']:.3f} / {r['latency_seconds_p95']:.3f}",f"{r['gpu_peak_allocated_bytes']/1024**2:.1f} / {r['gpu_peak_reserved_bytes']/1024**2:.1f}"] for r in m])
    actions=table(['Arm','ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE','UNPARSEABLE'],[[r['group']]+[r['answerability_'+k] for k in ['ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE','UNPARSEABLE']] for r in m])
    report=f'''# Task633B finalization — Actual T4 generation

**ACTUAL GENERATION144/144; ARTIFACT IMPORT VERIFIED; TECHNICAL AUDIT COMPLETE. HUMAN SEMANTIC REVIEW PENDING. INDEPENDENT TEST/TRAINING BLOCKED.**

Tên đề tài: **Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.**

Đã nhận `task633b_results_v1.zip`, nhưng execution manifest bên trong là **task633b-generation-execution-2** và đúng v2 package pin; tên file không quyết định version. SHA256 result ZIP `{RESULT_PIN}` và startup ZIP `{STARTUP_PIN}` khớp literals researcher cung cấp. [Import verification](IMPORT_VERIFICATION.json) kiểm exact inventory/checksums,144 request/question/context bindings, raw token decode, actual Qwen budgets, canonical source hashes/spans/citations, resource/failure logs và model/prompt/decoding/tokenizer. Không gọi inference trên Mac.

## Technical results

{main}

Citation validity ở bảng là **label membership của parser frozen**, không phải claim support hoặc legal correctness. G0 không có nguồn và citations rỗng có thể hợp lệ kỹ thuật; không gọi đó là grounding tốt.16 parse failures giữ nguyên raw; citation validity của chúng là null, không được tính là5 citation failures hoặc tự gán0/1. Primary numerator123 citation-valid outputs trên144, và123/128 trên outputs parsed. Không phát hiện MISSING_CITATION trong parsed RAG ANSWER outputs; không đánh giá presence/validity primary cho16 unparseable outputs.

16 parse failures = **11 schema enum sai** (SNAPSHOT5, SUFFICIENT_EVIDENCE6) + **4 malformed JSON** + **1 outer Markdown fence**. Cả4 malformed JSON cũng chạm512 tokens và thiếu phần kết; unescaped control/newline xuất hiện trước điểm cắt nên không quy tất cả lỗi JSON chỉ cho truncation. Bỏ outer fence ở một nhánh diagnostic riêng cứu được1 schema parse; primary16 vẫn giữ nguyên. Không sửa enums/newlines hoặc regenerate outputs.

G2/G4 cùng5 parse failures: ở cả5 cặp, **messages, input text/references/spans và generated token IDs giống hệt nhau**. Trên toàn24 câu, messages giống14/24, raw outputs giống17/24; full context objects giống0/24 vì metadata/chunk provenance khác. Không coi đây là10 lỗi độc lập hoặc kết luận hai retrieval methods giống nhau trên mọi câu.

**Câu NĐ81:** G3/G4 thiếu annotated Article15 span192:249 nên canonical coverage0; tuy nhiên actual context có **Article19** liên hệ giấy xác nhận khuyết tật với **khoản2 Điều15**, được labelS3 bao phủ. Cả hai output nói khoản2, khớp fact cốt lõi của reference. Đây là **alternative-support/annotation-gap candidate**, chưa thể kết luận hallucination hoặc hoàn toàn thiếu căn cứ. Không đổi annotation/coverage primary; reviewer cần đối chiếu đoạn Article19 và từng citation. [Alternative evidence audit](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/alternative_evidence_audit.json).

## Distributions and resources

{latency}

P95 dùng linear interpolation tại index(n−1)×0.95 (type7). CSV có min/Q25/median/Q75/P95/max. Tổng actual output tokens **19.889**; generation seconds recompute theo sorted request IDs **{s['actual_seconds_request_id_sort']}**; aggregate **9.053380492123186 tokens/s**. Thứ tự cộng float khác có thể lệch ở các chữ số cuối; không thay records hoặc dùng tolerance để bỏ drift. Latency chưa counterbalanced và khác độ dài output/context, không suy scientific speed superiority.

{actions}

Actions chỉ là outputs, không semantic correctness. Có24 câu hỏi (21ANSWERABLE/2CLARIFICATION/1UNANSWERABLE), chạy6 cấu hình; **không phải144 câu hỏi độc lập**. Chỉ4 document-family clusters. Không p-values, CI hoặc khẳng định Hybrid/structure-aware vượt trội. G5 là oracle **annotated** evidence, không là semantic oracle hoàn hảo.

![Technical compliance](figures/technical_compliance.svg)
![Token inputs](figures/input_tokens.svg)
![Token outputs](figures/output_tokens.svg)
![Latency](figures/latency.svg)
![GPU](figures/gpu_memory.svg)
![Actions](figures/answerability.svg)
![Paired errors](figures/paired_errors.svg)
![Annotated evidence](figures/annotated_evidence.svg)

## Runtime, preservation and review

Producer logs có3 sessions (load/smoke/full),252 Linear4bit modules NF4/double/uint8, actual compute FP16;434 parameters ở cuda:0,182 floating parameters FP16,1 FP32 buffer ở cuda:0,1.260 quant-state tensors ở cuda:0, không PEFT/adapter. Trước/sau và activation checks hợp lệ144/144. Original config SHA và weight manifest hash vẫn bound. Các logs này được researcher cung cấp qua checksum, **không là independent remote attestation hoặc xác thực danh tính researcher**.

Hai v1 startup failures được lưu nguyên bytes cùng v1 seal/recovery history. Source state export không có toàn bộ notebook stdout/stderr; không tạo bổ sung log giả. Baseline673/673 và toàn bộ2.268 pre-task files được final seal kiểm lại. Strict legacy/Gold preflight vẫn exit1 cho16 alignment paths; không bypass hoặc đổi thành PASS. Không sửa corpus/index/reviews/TODO/roadmap/history, không download model, training hoặc SFT export.

**Chỉ cần review một workspace:** [blind_generation_review.html](blind_generation_review.html), đúng pilot đã chọn trước generation:4 câu ×6 nhánh,24 outputs,17 nhóm raw answer trùng chính xác,24 quyết định theo context. Ẩn arm/config/request IDs và technical verdicts; nội dung context vẫn có thể cho reviewer đoán intervention nên blinding không tuyệt đối. Reference đã freeze để đối chiếu, không phải review lại24 references. Mọi scores/danh tính/decision ban đầu trống. Export `task633b_blind_generation_review.json` sau review thực tế.

Generation technical completion không mở training gate.70 research candidates vẫn chưa train-ready: hash70/70, direct development-target overlap0, nhưng7 candidates trùng source đã xuất hiện trong model-input contexts và41 overlap4 target families; full dependency/semantic closure chưa chứng nhận. [SFT plan](SFT_V2_ERROR_DRIVEN_PLAN.md), [benchmark protection](INDEPENDENT_BENCHMARK_PROTECTION.md).

Phân biệt cuối lượt: **execution observed in supplied T4 artifacts; import PASS; technical audit COMPLETE; human semantics PENDING; independent benchmark BLOCKED; QLoRA training BLOCKED.**
'''
    write(DOCS/'FINAL_GENERATION_REPORT.md',report.encode())
    taxonomy='''# Error taxonomy — observed technical conditions versus semantic candidates

Primary unit là một request/output, liên kết question ID và arm.144 requests từ24 câu ×6 arms; lỗi cùng câu giữa các arms là paired, không độc lập. Không cộng các nhãn chồng lấn để suy tổng số outputs lỗi.

'''+table(['Label','Rule / meaning','Status'],[
 ['INVALID_JSON','Strict JSON decode nguyên raw thất bại; gồm1 Markdown wrapper +4 malformed/truncated JSON','Technical observed'],
 ['MARKDOWN_CODE_FENCE','Raw bắt đầu bằng outer code fence; subset INVALID_JSON trong lần chạy này','Technical observed'],
 ['OUTPUT_SCHEMA_VIOLATION','JSON đọc được nhưng frozen four-field schema/types/action enum sai','Technical observed;11 enums'],
 ['TRUNCATED_OUTPUT','512 output tokens và không kết thúc EOS; producer possibly_truncated; không tự suy lỗi semantics','Technical observed;4'],
 ['INVALID_CITATION_ID','Frozen parser thành công nhưng citations không thuộc exact labels được cấp hoặc vi phạm G0 rule','Technical observed;5; null trên parse failures'],
 ['MISSING_CITATION','Parsed RAG ANSWER nhưng citations rỗng; separate presence screen, không sửa frozen parser','Technical observed;0 trên eligible outputs'],
 ['RETRIEVAL_CONTEXT_INSUFFICIENCY','Required ANNOTATED canonical spans chưa đủ trong non-G0 ANSWERABLE input','Observed annotation-coverage deficit; NOT semantic insufficiency verdict'],
 ['UNSUPPORTED_CLAIM_CANDIDATE','ANSWER khi required annotated evidence thiếu/no-context, hoặc narrow source-attribution anomaly','Requires human review; alternative Article19 support can invalidate this screen'],
 ['INCORRECT_ANSWER_CANDIDATE','Narrow study-leave document attribution or payer/internal contradiction screen','AI proposal only'],
 ['INCOMPLETE_ANSWER_CANDIDATE','Lexical cues hand-specified from frozen reference missing; synonyms/implicit facts cause false positives','AI proposal only; not facet-level semantic grading'],
 ['WRONG_ANSWERABILITY_CANDIDATE','Action differs from frozen question stratum; complete annotated evidence required for unnecessary-abstention screen','AI proposal only; question-level answerability differs from per-context answerability'],
 ['UNNECESSARY_ABSTENTION_CANDIDATE','ANSWERABLE + complete annotated evidence + CLARIFY/INSUFFICIENT_EVIDENCE','AI proposal only'],
 ['CLARIFICATION_FAILURE_CANDIDATE','Clarification stratum action/explicit request-for-info cue missing','AI proposal only; conditional explanations may be adequate'],
 ['GENERATOR_FAILURE_CANDIDATE','Technical format failure or semantic candidate while required annotated evidence complete','Attribution candidate only; full semantic dependency closure UNKNOWN']])
    taxonomy+='''
Per-request ledger giữ primary parse/action/citation fields, candidate notes, context spans/missing annotations và separate diagnostic JSON. `raw_text_sha256`/`context_text_sha256` là SHA256 của **canonical JSON scalar** để so equality; raw ZIP/file hashes và record_digest bảo vệ bytes nguồn. Không dùng các trường này như raw-UTF8 text hashes.

Candidate counts là số outputs được **screen để xem lại**, không là semantic/legal error rates. Không có flag không có nghĩa PASS semantic. Human review vẫn0. Không có current-law certification.

Diagnostic normalization chỉ strip một outer ```json fence rồi chạy lại strict schema. Không đổi enum, không sửa newline/quote, không sinh lại câu trả lời, không đưa kết quả diagnostic vào primary numerator/denominator. Answerability trong invalid-schema JSON được xem dưới diagnostic-only, không promote thành primary action.
'''
    write(DOCS/'ERROR_TAXONOMY.md',taxonomy.encode())
    failure_rows=[]
    for a in audit:
        if not a['primary_schema_valid'] or a['primary_technical_citation_valid'] is False:
            failure_rows.append([a['request_id'],','.join(a['technical_labels']),a['primary_parse_error'] or ','.join(a['primary_unknown_citations'] or []),a['resources']['output_tokens']])
    error='''# Error analysis — all144 actual outputs

**Technical errors determined; semantic screens await human confirmation.** [Taxonomy](ERROR_TAXONOMY.md), [ledger](per_request_error_audit.jsonl), [paired full view](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/paired_question_audit.json).

## Parse/citation errors and overlap

'''+table(['Request','Technical labels','Parser detail /unknown citations','Output tokens'],failure_rows)
    error+='''
16 parse failures và5 technical citation failures là **disjoint theo primary evaluation**: parser không cấp citation verdict cho unparseable raw. Không suy parse-failed texts không có citation defects; diagnostic view của invalid-schema JSON có thể có additional unknown labels, nhưng không cộng chúng vào5 primary failures. Cả4 truncations nằm trong16 parse failures, cùng câu rental return `DEV631-5bddadc6e34d39872ac8e583` ởG1/G2/G3/G4. G1/G3 raw giống nhau;G2/G4 raw giống nhau. Mỗi output có512 tokens, khôngEOS, control/newline không escaped và phầnJSON thiếu kết. Không có OOM hoặc inference failure.

G2/G4: cùng5 questions khấu trừ lương, trả lại tài sản thuê, cảnh báo học tập, ba kỳ thuê, làm rõ thử việc. Cả5 cặp có exact model messages/context text/reference/spans và raw/token IDs giống nhau; metadata whole context objects vẫn khác.11 schema failures đều do action enum:5SNAPSHOT,6SUFFICIENT_EVIDENCE. Prompt chỉ cho phép ANSWER/CLARIFY/INSUFFICIENT_EVIDENCE. Cấu hình/prompt không bị sửa trong analysis. Chỉ1 fence có thể strip riêng để parse diagnostic; primary vẫn16.

## NĐ81: distinguish annotated span omission and alternative support

G1/G2/G5 giữ span Điều15 khoản2;G3/G4 bỏ bundle theo Qwen2048 budget, canonical coverage0. Nhưng **Article19 quote thực sự nằm trong cả hai contexts**:

> '''+alternative['records'][0]['alternative_support_candidate']['quote']+'''

Đoạn này liên hệ disability certificate với khoản2 Điều15; labelS3 bao phủ exact canonical span trong input. G3 citationsS3/S4, G4S1/S2/S3/S4 đều label-valid, nhưng các labels khác có thể không hỗ trợ đúng claim. Output “khoản2” khớp reference ở fact cốt lõi. **Không được kết luận thiếu mọi evidence, memorization hoặc hallucination chỉ từ coverage0.** Đây là alternative-support/annotation-completeness question cho reviewer; scope phụ thuộc đối chiếu pháp lý đầy đủ. [Span/quote bindings](../../../../../data_pipeline/data/v2/experiments/task633b/finalization_v1/alternative_evidence_audit.json) giữ proposed-only; frozen reference annotations/scores không đổi.

## Semantic-screen counts (not measured error rates)

'''+table(['Screen','Outputs flagged'],sorted(s['candidate_screen_counts_NOT_SEMANTIC_ERROR_RATES'].items()))
    error+='''
Đây là lexical/action/source-attribution triage, không independent semantic judge hoặc human review. Đặc biệt2 NĐ81 coverage-based unsupported flags có alternative Article19 support nên **không** được dùng làm2 established grounding failures. G0 no-evidence control không dùng để kết luận retrieval error. Không tự coi oracle annotations là đầy đủ mọi exception/dependency.

## Paired question-by-arm audit

Mỗi ô dưới đây gắn primary action, observed technical flags và candidate screens. `—` nghĩa không flag kỹ thuật, **không** là semantic PASS. Chi tiết note/cues/diagnostic answer theo request có trong ledger và paired JSON. Mọi raw bytes trong original ZIP được giữ nguyên.

'''
    for i,q in enumerate(paired,1):
        error+=f"### Q{i:02d} — {q['question_id']}\n\n{q['question']}\n\n"
        rows=[]
        for g,cell in q['cells'].items():
            x=next(a for a in audit if a['request_id']==cell['request_id']);value=x['diagnostic_only']['json_object'] or {};answer=value.get('answer','[raw JSON không đọc được; xem original output]');answer=answer if isinstance(answer,str) else '[answer type invalid]'
            rows.append([g,cell['primary_status'],cell['primary_answerability_response'] or 'null',','.join(cell['technical_labels']) or '—',','.join(cell['candidate_labels']) or '—',answer[:210]+('…' if len(answer)>210 else '')])
        error+=table(['Arm','Status','Primary action','Technical','Semantic candidates','Diagnostic text excerpt — not a verdict'],rows)+'\n'
    write(DOCS/'ERROR_ANALYSIS.md',error.encode())
    res=imp['recomputed_resource_metrics'];loads=res['model_load_sessions']
    resource=f'''# Resource report — actual supplied T4 artifacts

Recomputed144 successful inference outputs;0 failed inference,0 missing,0 duplicate,0OOM. Sum theo sorted request IDs, đúng producer accumulation order:

- Generation seconds: {s['actual_seconds_request_id_sort']}.
- Output tokens: {res['successful_output_tokens']}.
- Aggregate tokens/s: {res['aggregate_tokens_per_second']} (total tokens /total measured generation seconds).
- Generation peak allocated: {res['gpu_peak_allocated_bytes']} bytes ({res['gpu_peak_allocated_bytes']/1024**2:.2f}MiB).
- Generation peak reserved: {res['gpu_peak_reserved_bytes']} bytes ({res['gpu_peak_reserved_bytes']/1024**2:.2f}MiB).
- Observed load peak allocated: {max(x['model_load_peak_allocated_bytes'] for x in loads)} bytes.
- Observed load peak reserved: {max(x['model_load_peak_reserved_bytes'] for x in loads)} bytes.
- Maximum across logged load/generation stages: allocated {max([res['gpu_peak_allocated_bytes']]+[x['model_load_peak_allocated_bytes'] for x in loads])}, reserved {max([res['gpu_peak_reserved_bytes']]+[x['model_load_peak_reserved_bytes'] for x in loads])} bytes. Không cộng peaks của stages.

Đây là PyTorch CUDA allocator/reservation metrics, không toàn bộ VRAM/process/unified-memory peak. CPU RSS/system-wide GPU/NVML time series không được cung cấp. No-training memory/backward budget vẫn NOT_MEASURED. Sessions có load smoke full; sáu smoke outputs được reuse, không regenerate vào denominator. Three model loads không phải432 inference outputs.

'''+table(['Session','Load seconds','Allocated bytes','Reserved bytes'],[[x['session_id'],x['model_load_seconds'],x['model_load_peak_allocated_bytes'],x['model_load_peak_reserved_bytes']] for x in loads])+'''

'''+latency+'''

Median/P95 gồm24 actual outputs mỗi arm, kể cả raw parse failures. Không chỉ tính128 parsed outputs để làm đẹp latency. CSV có all quantiles. Whole-context objects giữ metadata lịch sử trước model availability; actual runtime loader/config và144 actual token-ID checks mới xác nhận budget/runtime trong execution này.

Thứ tự chạy không counterbalanced; smoke6 trước, full138 còn lại theo prepared order, model sessions/cache/length khác. Không claim G0/G4 hoặc arm nào speed superiority. CUDA repair được producer logs hỗ trợ và importer kiểm consistency; không có local Mac CUDA rerun hoặc independent remote attestation.
'''
    write(DOCS/'RESOURCE_REPORT.md',resource.encode())
    return {'reports_written':4,'outputs_audited':144}
if __name__=='__main__':print(canonical(run()).decode())
