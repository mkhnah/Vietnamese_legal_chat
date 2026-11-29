"""Read-only audit of frozen corpus, actual indexes, traces, budgets and pre-task bytes.

Run after building indexes and executing diagnostics; does not load an embedding model.
"""
import json,sqlite3
from .runtime import *
from .retrieval import BM25,Dense,EmbeddingCache
from .guard import verify as extended_verify
from data_pipeline.experimental.task631.chunking import validate_chunks
from data_pipeline.experimental.task631.context import render
from data_pipeline.experimental.task631.runner import validate_candidate
from .runner import validate_saved_trace

def audit():
    before=read(DOCS/'pre_task_snapshot.json')['files'];changed=[p for p,h in before.items() if not (ROOT/p).is_file() or sha(ROOT/p)!=h]
    old=read(ROOT/'docs/task73_remediation/v2/task631/pre_task_snapshot.json')['files'];old_changes=[p for p,h in old.items() if sha(ROOT/p)!=h]
    assert not changed and not old_changes
    c=load_contract();tok=Tokenizer();bindings={k:v['source_hash'] for k,v in c['sources'].items()};variants={};cache=EmbeddingCache(device='mps');pool=ModelPool(device='mps')
    try:
        for s in ('fixed','recursive','structure'):
            cp=DATA/'chunks'/s/'chunks.jsonl';m=read(cp.with_name('manifest.json'));rows=lines(cp)
            assert m['source_bindings']==bindings and m['tokenizer']==tok.identity
            assert m['chunks_sha256']==sha(cp)
            assert all(sha(ROOT/p)==h for p,h in m['implementation_hashes'].items())
            stats=validate_chunks(rows,c,tok,600);bm=BM25(cp,m);dense=Dense(cp,m,pool,cache)
            try:
                # Assert exact logical index universe, vectors, schema and payloads at reopen.
                assert set(bm.documents)==set(dense.documents)=={r['chunk_id'] for r in rows}
                stats['bm25_bytes']=(DATA/'indexes'/s/'bm25/index.json.gz').stat().st_size
                stats['dense_disk_bytes']=sum(p.stat().st_size for p in (DATA/'indexes'/s/'dense').rglob('*') if p.is_file())
                stats['dense_count']=len(dense.verify_points());stats['active_dense_roundtrip_manifest_sha256']=sha(DATA/'indexes'/s/'dense/roundtrip_manifest_v2.json');stats['vectors_exact_match_model_cache']=True;variants[s]=stats
            finally:dense.close()
    finally:cache.close()
    qs=lines(ROOT/'data_pipeline/data/v2/experiments/task631/development/candidates.jsonl');lookup={q['question_id']:q for q in qs}
    for q in qs:validate_candidate(q,c)
    run=DATA/'runs/diagnostic_v2';identity=read(run/'run_manifest.json');counts={};unknown=0;contexts=0;overflows=0;latencies={}
    assert identity['candidate_hash']==sha(ROOT/'data_pipeline/data/v2/experiments/task631/development/candidates.jsonl')
    for path,h in identity['implementation_hashes'].items():assert sha(ROOT/path)==h
    for eid in ['E'+str(i) for i in range(1,10)]:
        traces=list((run/eid).glob('*.json'));assert len(traces)==24
        latencies[eid]=[]
        for p in traces:
            r=read(p);q=lookup[r['question_id']]
            validate_saved_trace(r,identity,q)
            assert r['payload_digest']==q['payload_digest'] and r['run_identity']==digest(identity)
            assert r['status']=='OK' and r['scientific_result'] is False and r['gold_metrics_eligible'] is False
            assert all(v['canonical_coverage'] is None for v in r['rank_metrics'].values());unknown+=1;latencies[eid].append(r['retrieval_seconds'])
            assert set(r['contexts'])=={'1024','2048','4096'}
            for budget,v in r['contexts'].items():
                a=v['assembly'];text,segs=render(a['spans'],c['sources']);assert text==a['text'] and segs==a['segments']
                assert a['token_count']==(tok.count(text) if text else 0)<=int(budget)
                assert v['canonical_coverage'] is None and a['legal_completeness']=='UNKNOWN'
                contexts+=1;overflows+=int(a['overflow'])
        counts[eid]=len(traces)
    return {'historical_files':len(before),'historical_changes':changed,'previous_1185_checked':len(old),'previous_1185_changes':old_changes,'baseline_files':673,'source_count':len(c['sources']),'evidence_count':len(c['evidence']),'variants':variants,'traces':counts,'unknown_review_traces':unknown,'contexts_checked':contexts,'overflow_contexts':overflows,'latencies_seconds':latencies,'development_candidates':len(qs),'development_review':'HUMAN_REVIEW_PENDING','training_export':'BLOCKED','independent_test_gold':False}

if __name__=='__main__':print(json.dumps(audit(),ensure_ascii=False,indent=2))
