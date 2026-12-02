"""Validate8 arms paired by question/context. No final-test inference launched in Task634."""
from .common import ContractError,digest,MODEL,REVISION,WEIGHTS
ARMS={m+'_'+c for m in ('BASE','ADAPTED') for c in ('NO_RAG','BASELINE','PROPOSED','ORACLE')}
CONFIG={'BASELINE':'E1_FIXED_BM25_QWEN2048','PROPOSED':'E9_STRUCTURE_HYBRID_RRF60_QWEN2048','NO_RAG':'EMPTY','ORACLE':'REVIEWED_CANONICAL_WITH_ROLE'}
def validate_matched_plan(plan):
    if plan.get('version')!='task634-matched-eval-1' or plan.get('benchmark_status')!='REVIEWED_FROZEN' or not plan.get('benchmark_manifest_digest') or not plan.get('adapter_manifest_digest'):raise ContractError('missing reviewed benchmark/adapter pins')
    if (plan.get('model'),plan.get('revision'),plan.get('weights_sha256'))!=(MODEL,REVISION,WEIGHTS):raise ContractError('exact base model provenance required')
    rows=plan['requests'];by={}
    for r in rows:
        if r['arm'] not in ARMS or (r['question_id'],r['arm']) in by:raise ContractError('duplicate/unknown evaluation arm')
        if r['configuration']!=CONFIG[r['arm'].split('_',1)[1]]:raise ContractError('baseline/proposed configuration switched')
        context=r['context'];regime=r['arm'].split('_',1)[1]
        if not isinstance(context,dict) or not isinstance(context.get('text'),str) or not isinstance(context.get('references'),list):raise ContractError('context binding schema')
        if regime=='NO_RAG' and (context['text'] or context['references']):raise ContractError('noRAG cannot contain evidence')
        if regime=='ORACLE' and context.get('evidence_role') not in ('SUPPORT','CLARIFICATION_OR_ABSTENTION_RATIONALE'):raise ContractError('oracle evidence role required')
        by[r['question_id'],r['arm']]=r
    qs={k[0] for k in by}
    if not qs or len(by)!=len(qs)*8:raise ContractError('missing matched cells')
    for q in qs:
        for c in CONFIG:
            a=by[q,'BASE_'+c];b=by[q,'ADAPTED_'+c]
            for k in ('messages','context','tokenizer_digest','decoding','prompt_version','snapshot_identity'):
                if a[k]!=b[k]:raise ContractError('base/adapter confound '+k)
            if a['decoding']!={'do_sample':False,'num_beams':1,'max_new_tokens':512,'seed':42}:raise ContractError('fixed greedy cap/seed')
    return {'status':'PASS_MATCHED_PLAN_ONLY','questions':len(qs),'requests':len(rows),'digest':digest(plan),'actual_inference':False}
