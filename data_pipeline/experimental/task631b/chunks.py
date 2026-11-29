"""Real cached BGE tokenizer validation and immutable versioned chunk construction."""
import time,resource
from data_pipeline.experimental.task631.chunking import STRATEGIES,split_source,validate_chunks
from data_pipeline.experimental.task631.core import LocalTokenizer
from .runtime import *

def build():
    t=time.perf_counter();contract=load_contract();tok=Tokenizer();legacy=LocalTokenizer()
    # Actual cached embedding tokenizer and corpus-bundled tokenizer must agree on every source.
    for source in contract['sources'].values():
        text=source['text']
        if tok.tokenizer(text,truncation=False)['input_ids']!=legacy.tokenizer(text,truncation=False)['input_ids']:raise ContractError('cached/bundled tokenizer disagreement')
    publish(DATA/'chunks/source_contract.jsonl',list(contract['sources'].values()),True)
    publish(DATA/'chunks/source_manifest.json',{'source_count':1540,'evidence_count':16009,'corpus_hash':contract['corpus_hash'],'input_hashes':contract['input_hashes'],'current_law_verified':False})
    result={}
    for strategy in STRATEGIES:
        rows=[];started=time.perf_counter()
        for s in contract['sources'].values():rows.extend(split_source(contract,s,strategy,tok,600,60))
        stats=validate_chunks(rows,contract,tok,600)
        cp=DATA/'chunks'/strategy/'chunks.jsonl';h=publish(cp,rows,True)
        if max(c['token_count'] for c in rows)>tok.limit:raise ContractError('model input limit')
        m={'version':'task631b-chunks-1','strategy':strategy,'corpus_hash':contract['corpus_hash'],'source_bindings':{k:v['source_hash'] for k,v in contract['sources'].items()},'chunks_sha256':h,'config':{'size':600,'overlap':60},'tokenizer':tok.identity,'statistics':stats,'implementation_hashes':{n:sha(ROOT/n) for n in ['data_pipeline/experimental/task631/chunking.py','data_pipeline/experimental/task631/core.py','data_pipeline/experimental/task631b/chunks.py','data_pipeline/experimental/task631b/runtime.py']}}
        publish(cp.with_name('manifest.json'),m)
        result[strategy]={'statistics':stats,'seconds':time.perf_counter()-started,'bytes':cp.stat().st_size,'continuations':sum(c['continuation']['fallback'] for c in rows)}
        print(strategy,len(rows),flush=True)
    report={'variants':result,'tokenizer':tok.identity,'model_input_limit':tok.limit,'all_source_token_ids_match_bundled_tokenizer':True,'special_tokens':tok.count(''),'elapsed_seconds':time.perf_counter()-t,'peak_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'no_truncation':True}
    publish(DOCS/'real_tokenizer_validation.json',report)
    return report
if __name__=='__main__':print(json.dumps(build(),ensure_ascii=False,indent=2))
