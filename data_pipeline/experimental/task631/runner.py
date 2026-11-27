"""Unified E1-E9 diagnostic runner, immutable per-query resume, no official test release."""
import argparse
import json
import re
import time
from pathlib import Path
from .core import *
from .chunking import STRATEGIES,split_source,validate_chunks
from .context import assemble
from .metrics import evaluate,efficiency
from .retrieval import BM25Adapter,DenseAdapter,HybridAdapter,ModelPool,versions

EXPERIMENTS={f'E{i*3+j+1}':(strategy,mode) for i,strategy in enumerate(STRATEGIES) for j,mode in enumerate(('bm25','dense','hybrid'))}

def code_hash():
    return digest({p.name:file_hash(p) for p in sorted(Path(__file__).parent.glob('*.py'))})

def build_variants(tokenizer,size=600,overlap=60):
    c=load_contract();base=DATA/('diagnostic' if not tokenizer.identity['scientific_eligible'] else 'bge_m3')
    publish(base/'source_contract.jsonl',list(c['sources'].values()),jsonl=True)
    publish(base/'source_manifest.json',{'corpus_hash':c['corpus_hash'],'source_count':len(c['sources']),'evidence_count':len(c['evidence']),'input_hashes':c['input_hashes'],'current_law_verified':False})
    result={}
    for strategy in STRATEGIES:
        started=time.perf_counter();chunks=[]
        for s in c['sources'].values():chunks.extend(split_source(c,s,strategy,tokenizer,size,overlap))
        stats=validate_chunks(chunks,c,tokenizer,size);path=base/strategy/'chunks.jsonl'
        h=publish(path,chunks,jsonl=True)
        manifest={'version':'task631-chunks-1','strategy':strategy,'corpus_hash':c['corpus_hash'],
            'source_bindings':{s:r['source_hash'] for s,r in c['sources'].items()},'chunks_sha256':h,
            'config':{'size':size,'overlap':overlap},'tokenizer':tokenizer.identity,'statistics':stats,'code_hash':code_hash()}
        publish(path.with_name('manifest.json'),manifest)
        result[strategy]={'chunks':len(chunks),'seconds':time.perf_counter()-started,'bytes':path.stat().st_size,'source_coverage':stats['source_coverage']}
    return result

def query_trace(query,engine,documents,contract,tokenizer,config):
    start=time.perf_counter();rows=engine.search(query['question'],config['depth'],config.get('domain'));latency=time.perf_counter()-start
    seen=set();ranked=[]
    for r in rows:
        cid=r['chunk_id']
        if cid not in documents or r['metadata']!=documents[cid]:raise ContractError('retrieval mapping mismatch')
        if cid in seen:raise ContractError('duplicate retrieval ID')
        seen.add(cid);ranked.append(documents[cid])
    required=query['canonical_evidence'];status=query['evidence_status']
    for s in required:validate_span(s,contract['sources'])
    result={'status':'OK','diagnostic':True,'question_id':query['question_id'],'payload_digest':query['payload_digest'],
        'retrieved':[{'chunk_id':r['chunk_id'],'score':r['score']} for r in rows],
        'rank_metrics':{str(k):evaluate(ranked,required,k,list(documents.values()),status) for k in config['top_k']},
        'contexts':{},'retrieval_seconds':latency,'scientific_result':False}
    for budget in config['budgets']:
        context=assemble(ranked,contract,tokenizer,budget,config['restore'])
        pseudo=[{'chunk_id':'assembled','spans':context['spans']}] if context['spans'] else []
        metric=evaluate(pseudo,required,1,status=status)
        result['contexts'][str(budget)]={'assembly':context,'canonical_coverage':metric['canonical_coverage'],
            'complete_required_evidence':metric['complete_required_evidence'],
            'token_efficiency':efficiency(context,required,tokenizer,status)}
    result['deterministic_digest']=digest({k:v for k,v in result.items() if k!='retrieval_seconds'})
    return result

def validate_candidate(q,contract):
    if not isinstance(q.get('question_id'),str) or not re.fullmatch(r'DEV631-[a-f0-9]{24}',q['question_id']):raise ContractError('unsafe question ID')
    if q['payload_digest']!=digest({k:v for k,v in q.items() if k!='payload_digest'}):raise ContractError('candidate digest mismatch')
    if q['review_status']!='PENDING_HUMAN_REVIEW' or q.get('is_gold') is not False:raise ContractError('unexpected candidate status')
    if q['snapshot_version']!=contract['corpus_hash']:raise ContractError('candidate snapshot mismatch')
    for s in q['canonical_evidence']:validate_span(s,contract['sources'])

def run(base,candidate_path,run_name,config,tokenizer,build_indexes=False):
    if not re.fullmatch(r'[a-z0-9_]+',run_name):raise ContractError('unsafe run name')
    if config.get('mode')!='diagnostic':raise ContractError('official E1-E9 evaluation requires a separately reviewed/frozen benchmark; not enabled by this task')
    contract=load_contract();queries=lines(candidate_path)
    ids=set()
    for q in queries:
        validate_candidate(q,contract)
        if q['question_id'] in ids:raise ContractError('duplicate question')
        ids.add(q['question_id'])
    output=DATA/'runs'/run_name
    manifests={s:read(base/s/'manifest.json') for s in STRATEGIES}
    for s,m in manifests.items():
        if m['corpus_hash']!=contract['corpus_hash'] or m['source_bindings']!={sid:r['source_hash'] for sid,r in contract['sources'].items()}:raise ContractError('variant corpus mismatch')
        if m['tokenizer']!=tokenizer.identity:raise ContractError('runner tokenizer mismatch')
    identity={'config':config,'candidate_hash':file_hash(candidate_path),'chunk_manifests':{s:digest(m) for s,m in manifests.items()},'code_hash':code_hash(),'dependencies':versions(),'tokenizer':tokenizer.identity}
    publish(output/'run_manifest.json',identity)
    pool=ModelPool();summary={}
    for strategy in STRATEGIES:
        m=manifests[strategy];cp=base/strategy/'chunks.jsonl'
        if file_hash(cp)!=m['chunks_sha256']:raise ContractError('variant artifact modified')
        docs={c['chunk_id']:c for c in lines(cp)};engines={};errors={}
        try:
            for mode in ('bm25','dense'):
                try:engines[mode]=BM25Adapter(cp,m,build_indexes) if mode=='bm25' else DenseAdapter(cp,m,pool,build_indexes,config['batch_size'])
                except RuntimeBlocked as e:errors[mode]=str(e)
            if 'dense' in engines and 'bm25' in engines:engines['hybrid']=HybridAdapter(engines['dense'],engines['bm25'],docs,config['depth'])
            else:errors['hybrid']='required branch unavailable; no silent fallback'
            for eid,(st,mode) in EXPERIMENTS.items():
                if st!=strategy:continue
                counts={'OK':0,'BLOCKED':0,'FAILED':0,'RESUMED':0}
                for q in queries:
                    path=output/eid/(q['question_id']+'.json')
                    if path.exists():
                        old=read(path)
                        if old['run_identity']!=digest(identity) or old['payload_digest']!=q['payload_digest']:raise ContractError('stale resume trace')
                        counts[old['status']]+=1;counts['RESUMED']+=1;continue
                    if mode in errors:r={'status':'BLOCKED','reason':errors[mode]}
                    else:
                        try:r=query_trace(q,engines[mode],docs,contract,tokenizer,config)
                        except (ContractError,RuntimeBlocked) as e:r={'status':'FAILED','reason':str(e)}
                    r.update(run_identity=digest(identity),question_id=q['question_id'],payload_digest=q['payload_digest'],experiment=eid,scientific_result=False)
                    publish(path,r);counts[r['status']]+=1
                summary[eid]=counts
        finally:
            for e in engines.values():
                if hasattr(e,'close'):e.close()
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['build-chunks','run','check-runtime'])
    p.add_argument('--diagnostic-tokenizer',action='store_true');p.add_argument('--size',type=int,default=600);p.add_argument('--overlap',type=int,default=60)
    p.add_argument('--run-name',default='diagnostic_v1');p.add_argument('--build-indexes',action='store_true');p.add_argument('--candidates',type=Path,default=DATA/'development/candidates.jsonl')
    a=p.parse_args()
    if a.action=='check-runtime':print(json.dumps(versions(),indent=2));return
    tok=DiagnosticTokenizer() if a.diagnostic_tokenizer else LocalTokenizer()
    if a.action=='build-chunks':out=build_variants(tok,a.size,a.overlap)
    else:
        config=read(Path(__file__).with_name('experiments.json'))
        base=DATA/('diagnostic' if a.diagnostic_tokenizer else 'bge_m3')
        out=run(base,a.candidates,a.run_name,config,tok,a.build_indexes)
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
