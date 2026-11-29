"""Sequential isolated build; run offline with task-local Python."""
import time,resource
from .runtime import *
from .retrieval import BM25,Dense,EmbeddingCache

def build(device='cpu'):
    from .preflight import check
    check()
    pool=ModelPool(device=device);cache=EmbeddingCache(device=device);t=time.perf_counter();result={}
    try:
        for strategy in ('fixed','recursive','structure'):
            path=DATA/'chunks'/strategy/'chunks.jsonl';manifest=read(path.with_name('manifest.json'))
            bm=BM25(path,manifest,True);bm.close();dense=Dense(path,manifest,pool,cache,True);dense.close()
            result[strategy]={kind:read(DATA/'indexes'/strategy/kind/'manifest.json') for kind in ('bm25','dense')}
    finally:cache.close()
    report={'indexes':result,'total_seconds':time.perf_counter()-t,'peak_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'cache_hits':cache.hits,'cache_misses':cache.misses,'encoded':pool.embedded,'device':pool.device,'mps_available':__import__('torch').backends.mps.is_available()}
    if not (DOCS/'index_build_report.json').exists():publish(DOCS/'index_build_report.json',report)
    print(json.dumps(report,indent=2))
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--device',choices=['cpu','mps'],default='cpu');a=p.parse_args();build(a.device)
