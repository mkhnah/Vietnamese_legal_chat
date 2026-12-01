"""Prepare blind review data ONLY from actual generated traces. Private mapping stays outside UI."""
from .common import *
RUBRIC=['legal_correctness','answer_completeness','citation_correctness','evidence_faithfulness','unsupported_claims',
        'contradictions','conditions','exceptions','numerical_accuracy','temporal_accuracy','clarification_appropriateness','abstention_appropriateness']

def blind_dataset(traces,requests,queries,contract):
    if not traces:raise ContractError('no actual generated outputs; do not create a fake review workspace')
    lookup={r['request_id']:r for r in requests};questions={q['question_id']:q for q in queries};groups={};private={}
    for t in traces:
        if t.get('generation_called') is not True or t.get('status') not in ('GENERATED','GENERATED_PARSE_FAILURE'):
            raise ContractError('non-inference record cannot enter generation review')
        if t['trace_integrity']!=digest({k:v for k,v in t.items() if k!='trace_integrity'}):raise ContractError('generation trace tampered')
        r=lookup[t['request_id']]
        if r['request_digest']!=t['request_digest'] or r['question_id']!=t['question_id'] or r['group']!=t['group']:raise ContractError('generation request mismatch')
        q=questions[t['question_id']];raw=t['inference']['raw_text'];key=digest([q['question_id'],raw])
        if key not in groups:
            groups[key]={'blind_answer_id':'A-'+key[:20],'question':q['question'],'reference_answer':q['reference_answer_proposal'],
                         'required_legal_facets':q['required_legal_facets'],'generated_text':raw,
                         'canonical_sources':[contract['sources'][sid] for sid in sorted({s['source_id'] for s in q['canonical_evidence']})],
                         'context_variants':[]}
        ctxid='C-'+digest([key,r['context']])[:20]
        if ctxid not in private:
            groups[key]['context_variants'].append({'blind_context_id':ctxid,'input_evidence':r['context']['text'],
                 'evidence_references':r['context']['references'],'proposed_findings':{'status':'AI_TECHNICAL_PROPOSAL_ONLY','parse_error':t.get('parse_error'),
                 'technical_citation_valid':t.get('response',{}).get('technical_citation_valid'),'semantic_legal_correctness':'UNKNOWN'},
                 'human_review':{'reviewer':None,'timestamp':None,'scores':dict.fromkeys(RUBRIC),'decision':None,'rationale':None,'saved':False}})
        private.setdefault(ctxid,[]).append({'request_id':t['request_id'],'group':t['group'],'trace_digest':t['trace_integrity'],'answer_group':key})
    # Digest-sort is deterministic and hides config order. No model/group/request IDs enter blind UI.
    result={'version':'task633-blind-generation-review-1','groups':[groups[k] for k in sorted(groups)],'rubric':RUBRIC,
            'selection_policy':'all actual outputs in supplied run; exact same answer grouped per question, context-specific faithfulness decisions remain separate',
            'actual_trace_count':len(traces),'authenticated_approval':False,'training_export_eligible':False}
    result['dataset_digest']=digest(result)
    return result,private

def build_workspace(run_path):
    traces=[read(p) for p in Path(run_path).glob('G*.json')]
    manifest=read(Path(run_path)/'run_manifest.json')
    if manifest['requests_sha256']!=sha(DATA/'requests.jsonl'):raise ContractError('review run request inventory mismatch')
    if any(t.get('run_identity')!=digest(manifest) for t in traces):raise ContractError('review run identity mismatch')
    contract=load_contract()
    data,private=blind_dataset(traces,lines(DATA/'requests.jsonl'),lines(FREEZE/'approved_development.jsonl'),contract)
    target=DATA/'review'/digest(data)
    publish(target/'private_run_mapping.json',private)
    template=Path(__file__).with_name('review_template.html').read_text()
    write_bytes(DOCS/'review'/digest(data)/'generation_review.html',template.replace('DATA_JSON',canonical(data).decode().replace('<','\\u003c')).encode())
    return target
