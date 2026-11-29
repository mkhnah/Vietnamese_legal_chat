"""All nine live diagnostic cells, exact resume, equal BGE context budgets; no Gold scores."""
import argparse,resource,time
from data_pipeline.experimental.task631.runner import EXPERIMENTS,query_trace,validate_candidate
from data_pipeline.experimental.task631.chunking import validate_chunks
from .runtime import *
from .retrieval import BM25,Dense,EmbeddingCache,HybridAdapter

CONFIG={'mode':'diagnostic','top_k':[1,3,5,10,15],'budgets':[1024,2048,4096],'depth':100,'restore':True,'domain':None,'batch_size':2,'rrf_k':60,'seed':20261127,'generation_model':None,'query_embedding_cache':'cleared before each timed query; model stays loaded','score_policy':'unreviewed canonical evidence UNKNOWN; all Gold metrics null','context_tokenizer':'actual cached BGE-M3; generation budget not yet certified'}

def validate_saved_trace(trace,identity,question):
    if trace.get('run_identity')!=digest(identity) or trace.get('payload_digest')!=question['payload_digest'] or trace.get('question_id')!=question['question_id']:raise ContractError('stale trace identity')
    if trace.get('trace_integrity')!=digest({k:v for k,v in trace.items() if k!='trace_integrity'}):raise ContractError('resume trace tampered')
    if trace.get('status') not in ('OK','FAILED') or trace.get('scientific_result') is not False:raise ContractError('invalid trace status')

def run(name='diagnostic_v2',reproduce=False,device='cpu'):
    if not __import__('re').fullmatch('[a-z0-9_]+',name):raise ContractError('unsafe run name')
    from .preflight import check
    check()
    t=time.perf_counter();tok=Tokenizer();c=load_contract();qs=lines(ROOT/'data_pipeline/data/v2/experiments/task631/development/candidates.jsonl')
    for q in qs:validate_candidate(q,c)
    manifests={s:read(DATA/'chunks'/s/'manifest.json') for s in ('fixed','recursive','structure')}
    bindings={k:v['source_hash'] for k,v in c['sources'].items()}
    for s,m in manifests.items():
        if m['source_bindings']!=bindings or m['tokenizer']!=tok.identity:raise ContractError('unfair corpus/tokenizer')
    out=DATA/'runs'/name
    run_identity={'config':CONFIG,'candidate_hash':sha(ROOT/'data_pipeline/data/v2/experiments/task631/development/candidates.jsonl'),'manifest_hashes':{s:digest(m) for s,m in manifests.items()},'dependencies':versions(),'implementation_hashes':{str(p.relative_to(ROOT)):sha(p) for p in sorted(Path(__file__).parent.glob('*.py'))},'official_scientific_run':False,'device':device}
    publish(out/'run_manifest.json',run_identity);pool=ModelPool(device=device);cache=EmbeddingCache(device=device);summary={};reproduced=0
    try:
        # Warm model once, while every actual timed query still includes encoding.
        pool.get()
        for s,m in manifests.items():
            cp=DATA/'chunks'/s/'chunks.jsonl';docs={r['chunk_id']:r for r in lines(cp)};validate_chunks(list(docs.values()),c,tok,600)
            bm=BM25(cp,m);dense=Dense(cp,m,pool,cache);hy=HybridAdapter(dense,bm,docs,CONFIG['depth']);engines={'bm25':bm,'dense':dense,'hybrid':hy}
            try:
                for eid,(strategy,mode) in EXPERIMENTS.items():
                    if strategy!=s:continue
                    count={'OK':0,'FAILED':0,'RESUMED':0,'REPRODUCED':0};lat=[]
                    for q in qs:
                        target=out/eid/(q['question_id']+'.json')
                        if target.exists():
                            old=read(target)
                            validate_saved_trace(old,run_identity,q)
                            if not reproduce:count['RESUMED']+=1;count[old['status']]+=1;continue
                        pool.query_cache.clear()
                        try:trace=query_trace(q,engines[mode],docs,c,tok,CONFIG)
                        except (ContractError,RuntimeBlocked) as error:
                            trace={'status':'FAILED','question_id':q['question_id'],'payload_digest':q['payload_digest'],'scientific_result':False,'error_type':type(error).__name__,'error':str(error),'retrieval_seconds':None}
                            trace['deterministic_digest']=digest({k:v for k,v in trace.items() if k!='retrieval_seconds'})
                        trace.update(experiment=eid,run_identity=digest(run_identity),evidence_status=q['evidence_status'],query_embedding_in_latency=mode!='bm25',gold_metrics_eligible=False)
                        trace['trace_integrity']=digest(trace)
                        if any(v['assembly']['token_count']>int(b) for b,v in trace.get('contexts',{}).items()):raise ContractError('context budget violation')
                        if target.exists():
                            if old['deterministic_digest']!=trace['deterministic_digest']:raise ContractError('live reproduction mismatch '+eid+' '+q['question_id'])
                            count['REPRODUCED']+=1;reproduced+=1
                        else:publish(target,trace)
                        count[trace['status']]+=1
                        if trace['retrieval_seconds'] is not None:lat.append(trace['retrieval_seconds'])
                    summary[eid]={'counts':count,'latency_seconds':lat};print(eid,count,flush=True)
            finally:dense.close();bm.close()
    finally:cache.close()
    report={'summary':summary,'elapsed_seconds':time.perf_counter()-t,'peak_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'live_reproduced':reproduced,'scientific_results':False,'development_review':'HUMAN_REVIEW_PENDING'}
    # This is invocation output, not overwritten run data.
    print(json.dumps(report,ensure_ascii=False,indent=2));return report
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run-name',default='diagnostic_v2');p.add_argument('--reproduce',action='store_true');p.add_argument('--device',choices=['cpu','mps'],default='cpu');a=p.parse_args();run(a.run_name,a.reproduce,a.device)
