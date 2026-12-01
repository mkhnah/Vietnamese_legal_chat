"""Deterministic technical screens; candidate semantic flags are never human verdicts."""
import re,math,csv,io,unicodedata
from collections import Counter,defaultdict
from .common import *
from data_pipeline.experimental.task633b.recovery_v2.portable.core import decode,parse_response,IntegrityError
from data_pipeline.experimental.task631.metrics import full,length,intersection_size

TECH=['INVALID_JSON','MARKDOWN_CODE_FENCE','OUTPUT_SCHEMA_VIOLATION','TRUNCATED_OUTPUT','INVALID_CITATION_ID','MISSING_CITATION','RETRIEVAL_CONTEXT_INSUFFICIENCY']
CANDIDATES=['UNSUPPORTED_CLAIM_CANDIDATE','INCORRECT_ANSWER_CANDIDATE','INCOMPLETE_ANSWER_CANDIDATE','WRONG_ANSWERABILITY_CANDIDATE','UNNECESSARY_ABSTENTION_CANDIDATE','CLARIFICATION_FAILURE_CANDIDATE','GENERATOR_FAILURE_CANDIDATE']

def quantile(values,p):
    values=sorted(values)
    if not values:return None
    i=(len(values)-1)*p;lo=math.floor(i);hi=math.ceil(i)
    return values[lo]+(values[hi]-values[lo])*(i-lo)

def normalized(s):return ' '.join(unicodedata.normalize('NFC',s).lower().split())

def technical(raw,references,no_rag,truncated):
    labels=[];value=None;error=None;strict=None
    if re.search(r'^\s*```',raw):labels.append('MARKDOWN_CODE_FENCE')
    try:value=decode(raw)
    except (ValueError,TypeError) as e:labels.append('INVALID_JSON');error=str(e)
    else:
        try:strict=parse_response(raw,references,no_rag)
        except (ValueError,TypeError,KeyError) as e:labels.append('OUTPUT_SCHEMA_VIOLATION');error=str(e)
    if truncated:labels.append('TRUNCATED_OUTPUT')
    if strict is not None and not strict['technical_citation_valid']:labels.append('INVALID_CITATION_ID')
    # Presence is a separate reportable condition, not a modification of the frozen parser.
    if strict is not None and not no_rag and strict['answerability_response']=='ANSWER' and not strict['citations']:labels.append('MISSING_CITATION')
    return labels,value,strict,error

def diagnostic(raw,references,no_rag):
    """Only strip a single outer Markdown fence. Never repair JSON, enums, quotes or truncation."""
    match=re.fullmatch(r'\s*```(?:json)?\s*\n([\s\S]*?)\n```\s*',raw)
    transformed=match[1] if match else raw
    try:value=decode(transformed)
    except (ValueError,TypeError):return {'transformation':'STRIP_OUTER_FENCE' if match else 'NONE','json_object':None,'schema_valid':False,'unknown_citations':None}
    try:parsed=parse_response(transformed,references,no_rag)
    except (ValueError,TypeError,KeyError):parsed=None
    labels={r['label'] for r in references}
    unknown=[c for c in value.get('citations',[]) if c not in labels] if isinstance(value,dict) and isinstance(value.get('citations'),list) else None
    return {'transformation':'STRIP_OUTER_FENCE' if match else 'NONE','json_object':value if isinstance(value,dict) else None,'schema_valid':parsed is not None,'unknown_citations':unknown,'parsed_answer':parsed}

# Explicit lexical cues from the frozen references; absence is only an incomplete-answer screen.
CUES={
 'DEV631-e4d23da547539b49d2e717bd':[['học phần mới'],['học lại','chưa đạt'],['cải thiện'],['được mở'],['điều kiện đăng ký']],
 'DEV631-7892e0a59e5a6fbfcca59943':[['một học kỳ','01 học kỳ','1 học kỳ'],['kỷ luật'],['buộc thôi học']],
 'DEV631-5dac66cc8afca8da47b9dcb5':[['học kỳ tiếp theo'],['loại khỏi']],
 'DEV631-92ef92886e6d4647ce5c3288':[['khoản 2']],
 'DEV631-b91a6dc916fc637865fe109b':[['không áp dụng thử việc','không được thử việc','không cần thử việc'],['dưới 01 tháng','dưới một tháng','20 ngày','dưới 1 tháng']],
 'DEV631-0f2cb3978a00d19f7fc1f335':[['60 ngày'],['một lần','1 lần','01 lần']],
 'DEV631-58aa1413b1ea7ed4f640d4ac':[['ủy quyền hợp pháp']],
 'DEV631-0937cd86a1f71269ae18cd03':[['người sử dụng lao động'],['mở tài khoản'],['chuyển']],
 'DEV631-976d63f6a9eaa3b40c0fda28':[['15 ngày'],['thỏa thuận']],
 'DEV631-27ee5e1fb0544e614830f492':[['200%'],['ít nhất'],['công việc','đơn giá']],
 'DEV631-8b811cfb485fdb54f4279023':[['đủ','đầy đủ'],['không được trả lương','không trả lương'],['tối thiểu']],
 'DEV631-e59a2f451f6d4f79a3c7dd98':[['30%'],['bảo hiểm'],['thuế'],['lý do']],
 'DEV631-d556f36b5435337ef155d9a9':[['giá thị trường'],['địa điểm'],['thời điểm'],['luật có quy định khác','pháp luật có quy định khác']],
 'DEV631-9211c8c77dab04fd03418ca2':[['mục đích'],['báo trước','thông báo'],['hợp lý']],
 'DEV631-3e17503235a1607740ca92e5':[['đồng ý']],
 'DEV631-07573eb946ee7aaee6693a23':[['tập quán'],['hợp lý'],['thông báo','báo'],['thanh toán']],
 'DEV631-19dd394a99044a1735bc3aeb':[['hao mòn tự nhiên'],['không chịu trách nhiệm','không phải chịu trách nhiệm','không phải bồi thường']],
 'DEV631-5bddadc6e34d39872ac8e583':[['thời gian chậm trả'],['thỏa thuận'],['rủi ro']],
 'DEV632-REV-d92880ff6abe0dc72e0059fd':[['học kỳ chính'],['vượt quá 24'],['lựa chọn'],['liên tiếp']],
 'DEV632-REV-afb07fc01d54783b7bf7dc08':[['người sử dụng lao động'],['trọn thời gian'],['an toàn']],
 'DEV632-REV-af420090308ce8d88d3d5277':[['ba kỳ liên tiếp','3 kỳ liên tiếp'],['bên thuê'],['thỏa thuận khác'],['pháp luật có quy định khác']],
}

def candidate_notes(q,request,value,strict,complete):
    labels=[];notes=[]
    answer=value.get('answer','') if isinstance(value,dict) else ''
    action=value.get('answerability_response') if isinstance(value,dict) else None
    answer=answer if isinstance(answer,str) else '';text=normalized(answer)
    expected=q['answerability'];rag=request['group']!='G0'
    if isinstance(value,dict) and action in ('ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE'):
        if expected=='ANSWERABLE' and complete and action!='ANSWER':
            labels+=['WRONG_ANSWERABILITY_CANDIDATE','UNNECESSARY_ABSTENTION_CANDIDATE'];notes.append('Frozen answerable question + complete annotated input evidence, but action is '+action+'; semantics not adjudicated.')
        if expected=='CLARIFICATION' and action!='CLARIFY':labels+=['WRONG_ANSWERABILITY_CANDIDATE','CLARIFICATION_FAILURE_CANDIDATE'];notes.append('Action does not match frozen clarification stratum; compare actual wording and missing data.')
        if expected=='UNANSWERABLE' and action=='ANSWER':labels+=['WRONG_ANSWERABILITY_CANDIDATE'];notes.append('ANSWER on frozen unanswerable question; confirm whether text actually invents a deadline.')
        if expected=='ANSWERABLE' and action=='ANSWER' and not complete:
            labels.append('UNSUPPORTED_CLAIM_CANDIDATE');notes.append('Answer supplied while required canonical evidence is absent/incomplete in actual context. Correct-looking text is not grounded correctness.')
    missing=[]
    if answer and expected=='ANSWERABLE' and (action=='ANSWER' or action not in ('CLARIFY','INSUFFICIENT_EVIDENCE')):
        missing=[alts for alts in CUES.get(q['question_id'],[]) if not any(normalized(c) in text for c in alts)]
        if missing:labels.append('INCOMPLETE_ANSWER_CANDIDATE');notes.append('Lexical cue screen misses '+repr(missing)+'. Synonyms/implicit content may make this a false positive.')
    if expected=='CLARIFICATION' and answer and not any(k in text for k in ['?', 'cho biết','cần biết','cần xác định','cần cung cấp','cần thêm','làm rõ']):
        labels.append('CLARIFICATION_FAILURE_CANDIDATE');notes.append('No explicit clarification cue in extracted answer; conditional explanation may still be adequate.')
    # Narrow, auditable source-attribution anomaly for the actual study-leave clarification.
    if q['question_id']=='DEV632-REV-9cf15bffa983b285def53ca2' and '81/2021' in text:
        labels+=['INCORRECT_ANSWER_CANDIDATE','UNSUPPORTED_CLAIM_CANDIDATE'];notes.append('Study-leave answer attributes rules to ND81/2021 while frozen supporting evidence is TT08/2021 Article15. AI source-attribution anomaly, not human legal verdict.')
    if q['question_id']=='DEV631-0937cd86a1f71269ae18cd03' and 'người sử dụng lao động' in text and 'không có thông tin' in text:
        labels.append('INCORRECT_ANSWER_CANDIDATE');notes.append('Answer names employer fee obligation and then says payer information is unavailable; potential internal contradiction.')
    if labels and complete:labels.append('GENERATOR_FAILURE_CANDIDATE');notes.append('Annotated evidence present, so these candidates cannot be explained solely by missing annotated context; annotation completeness remains limited.')
    return sorted(set(labels)),notes,missing

def audit_one(t,r,q):
    inf=t['inference'];raw=inf['raw_text'];labels,value,parsed,error=technical(raw,r['context']['references'],r['group']=='G0',inf['possibly_truncated'])
    diag=diagnostic(raw,r['context']['references'],r['group']=='G0');view=diag['json_object']
    req=q['canonical_evidence'];got=r['context']['spans'];coverage=intersection_size(req,got)/length(req) if req else None;complete=full(req,got) if req else None
    if q['answerability']=='ANSWERABLE' and not complete and r['group']!='G0':labels.append('RETRIEVAL_CONTEXT_INSUFFICIENCY')
    candidates,notes,missing=candidate_notes(q,r,view,parsed,complete)
    if error and complete:candidates=sorted(set(candidates+['GENERATOR_FAILURE_CANDIDATE']));notes.append('Strict format failure despite complete annotated evidence; technical format failure is observed, broader semantics need review.')
    expected_context_role='NO_RETRIEVED_EVIDENCE_CONTROL' if r['group']=='G0' else 'ORACLE_ANNOTATED_EVIDENCE' if r['group']=='G5' else 'RETRIEVED_CONTEXT'
    return {'request_id':t['request_id'],'question_id':q['question_id'],'group':r['group'],'question':q['question'],'expected_answerability':q['answerability'],
       'original_record_digest':t['record_digest'],'raw_text_sha256':digest(raw),'context_digest':digest(r['context']),
       'context_text_sha256':digest(r['context']['text']),'model_messages_digest':digest(r['messages']),
       'primary_status':t['status'],'primary_schema_valid':parsed is not None,'primary_answerability_response':parsed['answerability_response'] if parsed else None,
       'primary_technical_citation_valid':parsed['technical_citation_valid'] if parsed else None,'primary_parse_error':t.get('parse_error'),
       'primary_unknown_citations':parsed['unknown_citation_labels'] if parsed else None,'technical_labels':sorted(set(labels)),
       'candidate_labels':candidates,'candidate_notes':notes,'missing_lexical_cues':missing,
       'context':{'role':expected_context_role,'required_span_count':len(req),'annotated_canonical_coverage':coverage,'complete_annotated_evidence':complete,
        'coverage_is_semantic_completeness':False,'missing_required_spans':[s for s in req if not full([s],got)],
        'included_source_ids':sorted({s['source_id'] for s in got}), 'whole_bundle_skips':sum(e['status']=='SKIPPED_WHOLE_BUNDLE_OVER_BUDGET' for e in r['context']['events'])},
       'diagnostic_only':diag,'semantic_verdict':'UNKNOWN_PENDING_HUMAN_REVIEW','human_review_present':False,
       'resources':{k:inf[k] for k in ('input_tokens','output_tokens','seconds','tokens_per_second','possibly_truncated','hit_max_output_tokens','gpu_peak_allocated_bytes','gpu_peak_reserved_bytes')}}

def analyze():
    outputs=lines(DATA/'raw/results/generation_outputs.jsonl');requests=lines(OLD_DATA/'requests.jsonl');qs=lines(FREEZE/'approved_development.jsonl')
    lookup={r['request_id']:r for r in requests};questions={q['question_id']:q for q in qs}
    audit=[audit_one(t,lookup[t['request_id']],questions[t['question_id']]) for t in outputs]
    if len(audit)!=144 or len({x['request_id'] for x in audit})!=144:raise ContractError('actual audit inventory')
    metrics=[]
    for g in ['G'+str(i) for i in range(6)]+['ALL']:
        selected=[x for x in audit if g=='ALL' or x['group']==g];n=len(selected);parsed=[x for x in selected if x['primary_schema_valid']]
        count=lambda label:sum(label in x['technical_labels'] for x in selected)
        row={'group':g,'questions':24,'outputs':n,'inference_success':n,'generation_success_rate':1.0,'schema_compliant':len(parsed),'parse_failures':n-len(parsed),
          'schema_compliance_rate':len(parsed)/n,'technical_citation_valid':sum(x['primary_technical_citation_valid'] is True for x in parsed),
          'technical_citation_invalid':sum(x['primary_technical_citation_valid'] is False for x in parsed),'citation_unassessable_due_parse_failure':n-len(parsed),
          'citation_valid_rate_all_outputs':sum(x['primary_technical_citation_valid'] is True for x in parsed)/n,
          'citation_valid_rate_parsed':sum(x['primary_technical_citation_valid'] is True for x in parsed)/len(parsed) if parsed else None,
          'truncated_outputs':count('TRUNCATED_OUTPUT'),'truncation_rate':count('TRUNCATED_OUTPUT')/n,'markdown_fences':count('MARKDOWN_CODE_FENCE'),
          'invalid_json':count('INVALID_JSON'),'schema_violation':count('OUTPUT_SCHEMA_VIOLATION'),'missing_citation':count('MISSING_CITATION'),
          'answerability_ANSWER':sum(x['primary_answerability_response']=='ANSWER' for x in selected),'answerability_CLARIFY':sum(x['primary_answerability_response']=='CLARIFY' for x in selected),
          'answerability_INSUFFICIENT_EVIDENCE':sum(x['primary_answerability_response']=='INSUFFICIENT_EVIDENCE' for x in selected),'answerability_UNPARSEABLE':n-len(parsed)}
        for name,key in [('input_tokens','input_tokens'),('output_tokens','output_tokens'),('latency_seconds','seconds')]:
            vals=[x['resources'][key] for x in selected]
            for suffix,p in [('min',0),('q25',.25),('median',.5),('q75',.75),('p95',.95),('max',1)]:row[name+'_'+suffix]=quantile(vals,p)
        row.update(output_tokens_total=sum(x['resources']['output_tokens'] for x in selected),generation_seconds_total=sum(x['resources']['seconds'] for x in selected),
          gpu_peak_allocated_bytes=max(x['resources']['gpu_peak_allocated_bytes'] for x in selected),gpu_peak_reserved_bytes=max(x['resources']['gpu_peak_reserved_bytes'] for x in selected))
        metrics.append(row)
    buf=io.StringIO(newline='');writer=csv.DictWriter(buf,fieldnames=list(metrics[0]));writer.writeheader();writer.writerows(metrics)
    write(DOCS/'generation_metrics.csv',buf.getvalue().encode());publish(DATA/'generation_metrics.json',metrics)
    write(DOCS/'per_request_error_audit.jsonl',b''.join(canonical(x)+b'\n' for x in audit))
    paired=[]
    for q in qs:
        cells={x['group']:x for x in audit if x['question_id']==q['question_id']}
        paired.append({'question_id':q['question_id'],'question':q['question'],'reference_answer':q['reference_answer_proposal'],'cells':{g:{k:x[k] for k in ('request_id','primary_status','primary_answerability_response','technical_labels','candidate_labels','candidate_notes','context','diagnostic_only')} for g,x in sorted(cells.items())}})
    publish(DATA/'paired_question_audit.json',paired)
    comparisons=[]
    for left,right in [('G1','G3'),('G2','G4')]:
        rows=[]
        for q in qs:
            a=lookup[left+'-'+q['question_id']];b=lookup[right+'-'+q['question_id']];oa=next(t for t in outputs if t['request_id']==a['request_id']);ob=next(t for t in outputs if t['request_id']==b['request_id'])
            rows.append({'question_id':q['question_id'],'context_text_equal':a['context']['text']==b['context']['text'],'canonical_spans_equal':a['context']['spans']==b['context']['spans'],
              'references_equal':a['context']['references']==b['context']['references'],'context_objects_equal':a['context']==b['context'],'messages_equal':a['messages']==b['messages'],
              'raw_outputs_equal':oa['inference']['raw_text']==ob['inference']['raw_text'],'token_ids_equal':oa['inference']['generated_token_ids']==ob['inference']['generated_token_ids'],
              'left_parse_failure':oa['status']=='GENERATED_PARSE_FAILURE','right_parse_failure':ob['status']=='GENERATED_PARSE_FAILURE'})
        comparisons.append({'arms':[left,right],'counts':{k:sum(r[k] for r in rows) for k in rows[0] if k!='question_id'},'per_question':rows})
    publish(DATA/'paired_context_comparison.json',comparisons)
    totals=metrics[-1];declared=read(DATA/'raw/results/resource_consumption.json')
    if totals['parse_failures']!=declared['parsing_failures'] or totals['technical_citation_invalid']!=declared['technical_citation_failures'] or totals['truncated_outputs']!=declared['truncated_outputs'] or totals['output_tokens_total']!=declared['successful_output_tokens']:raise ContractError('recomputed metrics mismatch')
    # Aggregate timing follows producer's explicit request-ID sort, avoiding a different float summation order.
    actual_seconds=sum(t['inference']['seconds'] for t in sorted(outputs,key=lambda t:t['request_id']))
    if actual_seconds!=declared['successful_generation_seconds']:raise ContractError('recomputed seconds mismatch')
    summary={'outputs':144,'unique_questions':24,'families':len({q['source_family'] for q in qs}),'metrics':metrics,'comparisons':comparisons,
       'technical_counts':dict(Counter(label for x in audit for label in x['technical_labels'])),
       'candidate_screen_counts_NOT_SEMANTIC_ERROR_RATES':dict(Counter(label for x in audit for label in x['candidate_labels'])),
       'parse_failure_causes':dict(Counter('MARKDOWN_FENCE' if 'MARKDOWN_CODE_FENCE' in x['technical_labels'] else 'MALFORMED_JSON' if 'INVALID_JSON' in x['technical_labels'] else 'SCHEMA' for x in audit if not x['primary_schema_valid'])),
       'schema_bad_enum_distribution':dict(Counter(str(x['diagnostic_only']['json_object'].get('answerability_response')) for x in audit if 'OUTPUT_SCHEMA_VIOLATION' in x['technical_labels'] and x['diagnostic_only']['json_object'])),
       'primary_parse_failures_with_truncation':sum(not x['primary_schema_valid'] and 'TRUNCATED_OUTPUT' in x['technical_labels'] for x in audit),
       'primary_parse_failures_with_invalid_primary_citation':sum(not x['primary_schema_valid'] and x['primary_technical_citation_valid'] is False for x in audit),
       'diagnostic_fence_strip_rescued_schema':sum(not x['primary_schema_valid'] and x['diagnostic_only']['schema_valid'] for x in audit),
       'raw_output_unique_count':len({x['raw_text_sha256'] for x in audit}),
       'actual_seconds_request_id_sort':actual_seconds,'seconds_float_sum_order_policy':'producer sorted request_id; other aggregation may differ by floating-point rounding only; no timing tolerance or records changed',
       'semantic_review':'PENDING; no semantic scores or legal accuracy rates','p95_method':'linear interpolation at index (n-1)*0.95 (type7); all24 inference latencies per arm',
       'unit_of_analysis':'24 paired questions across6 arms; not144 independent questions;4 document families; no inferential significance or counterbalanced latency claim'}
    publish(DATA/'analysis_summary.json',summary)
    return summary

if __name__=='__main__':
    s=analyze();print(canonical({k:v for k,v in s.items() if k not in ('metrics','comparisons')}).decode())
