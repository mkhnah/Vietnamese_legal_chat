"""Live isolated retrieval reusing legacy BM25/RRF, with content-addressed BGE cache."""
import hashlib,math,sqlite3,time
from datetime import datetime,timezone
from uuid import uuid5,NAMESPACE_URL
from data_pipeline.experimental.task631.retrieval import rrf,HybridAdapter as LegacyHybridAdapter
from .runtime import *

def location(strategy,kind):
    if strategy not in ('fixed','recursive','structure') or kind not in ('bm25','dense'):raise ContractError('unregistered index')
    path=DATA/'indexes'/strategy/kind
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('index symlink')
    return path

def identity(manifest,kind):
    return {'version':'task631b-index-1','strategy':manifest['strategy'],'kind':kind,'corpus_hash':manifest['corpus_hash'],'chunk_manifest_sha256':digest(manifest),'chunks_sha256':manifest['chunks_sha256'],'chunk_config':manifest['config'],'tokenizer':manifest['tokenizer'],'embedding':{'model':MODEL,'revision':REVISION,'dimension':1024,'metric':'Cosine','pooling':'CLS','dtype':'float32','normalized':True},'bm25':{'k1':1.5,'b':.75,'epsilon':.25,'tokenizer':'legal-pyvi-1'},'rrf_k':60,'dependencies':versions()}

def point_id(cid):return str(uuid5(NAMESPACE_URL,'vietnamese-legal-rag:chunk:'+cid))

def checked_documents(path,manifest):
    if sha(path)!=manifest['chunks_sha256']:raise ContractError('chunk artifact mismatch')
    docs={r['chunk_id']:r for r in lines(path)}
    if len(docs)!=manifest['statistics']['chunks']:raise ContractError('chunk inventory')
    return docs

class BM25:
    def __init__(self,path,manifest,build=False):
        from backend.src.search import BM25SearchEngine
        self.documents=checked_documents(path,manifest);self.path=location(manifest['strategy'],'bm25');self.identity=identity(manifest,'bm25')
        artifact=self.path/'index.json.gz';mp=self.path/'manifest.json';t=time.perf_counter()
        if mp.exists():
            m=read(mp)
            if m['identity']!=self.identity or sha(artifact)!=m['artifact_sha256']:raise ContractError('BM25 manifest/artifact mismatch')
            self.engine=BM25SearchEngine.load_index(artifact,source=path)
        elif build:
            if artifact.exists():raise ContractError('unmanifested BM25')
            self.engine=BM25SearchEngine.build(path,progress=False);self.engine.save_index(artifact)
            publish(mp,{'identity':self.identity,'count':len(self.documents),'artifact_sha256':sha(artifact),'bytes':artifact.stat().st_size,'built_at':datetime.now(timezone.utc).isoformat(),'build_seconds':time.perf_counter()-t,'pyvi_resources':self.engine.tokenizer.signature()})
        else:raise RuntimeBlocked('BM25 not built')
    def search(self,query,top_k,domain=None):
        if type(top_k) is not int:raise ContractError('invalid top_k')
        if not query.strip() or top_k<=0:return []
        rows=self.engine.search(query,top_k,domain=domain)
        return [{'chunk_id':r.chunk_id,'score':float(r.score),'metadata':r.metadata} for r in rows]
    def close(self):pass

class EmbeddingCache:
    def __init__(self,device='cpu'):
        if device not in ('cpu','mps'):raise ContractError('invalid cache backend')
        self.device=device;self.dependency_signature=versions()
        path=DATA/('cache/embeddings_'+device+'.sqlite');path.parent.mkdir(parents=True,exist_ok=True)
        if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('cache symlink')
        self.db=sqlite3.connect(path);self.db.execute('CREATE TABLE IF NOT EXISTS vectors (key TEXT PRIMARY KEY, vector BLOB NOT NULL, sha TEXT NOT NULL)');self.hits=0;self.misses=0
    def vectors(self,texts,pool):
        import numpy as np
        result=[None]*len(texts);missing=[]
        for i,text in enumerate(texts):
            key=digest({'text':text,'model':MODEL,'revision':REVISION,'dtype':'float32','pooling':'CLS','normalize':True,'dependencies':self.dependency_signature,'backend':self.device})
            row=self.db.execute('SELECT vector,sha FROM vectors WHERE key=?',(key,)).fetchone()
            if row:
                raw,h=row
                if hashlib.sha256(raw).hexdigest()!=h:raise ContractError('embedding cache corruption')
                vec=np.frombuffer(raw,dtype='<f4').copy()
                if vec.shape!=(1024,) or not np.isfinite(vec).all() or not np.isclose(np.linalg.norm(vec),1,atol=1e-4):raise ContractError('invalid cached vector')
                result[i]=vec;self.hits+=1
            else:missing.append((i,key,text))
        if missing:
            vectors=pool.encode([x[2] for x in missing]);self.misses+=len(missing)
            for (i,key,text),v in zip(missing,vectors):
                raw=v.astype('<f4').tobytes();self.db.execute('INSERT INTO vectors VALUES (?,?,?)',(key,raw,hashlib.sha256(raw).hexdigest()));result[i]=v
            self.db.commit()
        return result
    def close(self):self.db.close()

class Dense:
    def __init__(self,path,manifest,pool,cache,build=False):
        from qdrant_client import QdrantClient,models
        self.models=models;self.pool=pool;self.cache=cache;self.documents=checked_documents(path,manifest);self.path=location(manifest['strategy'],'dense');self.identity=identity(manifest,'dense');self.identity['embedding']['backend']=pool.device
        self.collection='task631b_'+manifest['strategy']+'_'+digest(self.identity)[:16];mp=self.path/'manifest.json';pending=self.path/'build_identity.json'
        if mp.exists() and read(mp)['identity']!=self.identity:raise ContractError('dense manifest contamination')
        if not mp.exists() and not build:raise RuntimeBlocked('dense not built')
        if pending.exists():
            if read(pending)['identity']!=self.identity:raise ContractError('dense resume contamination')
        elif build:publish(pending,{'identity':self.identity})
        self.client=QdrantClient(path=str(self.path/'qdrant'));t=time.perf_counter();start_hits=cache.hits;start_misses=cache.misses
        try:
            if not self.client.collection_exists(self.collection):
                if not build:raise RuntimeBlocked('dense missing collection')
                self.client.create_collection(self.collection,vectors_config=models.VectorParams(size=1024,distance=models.Distance.COSINE))
            self.verify_schema();existing=self.verify_points();missing=sorted(set(self.documents)-set(existing))
            if missing and not build:raise ContractError('dense incomplete')
            for start in range(0,len(missing),pool.batch_size):
                ids=missing[start:start+pool.batch_size];vectors=cache.vectors([self.documents[cid]['chunk_text'] for cid in ids],pool)
                self.client.upsert(self.collection,points=[models.PointStruct(id=point_id(cid),vector=v.tolist(),payload=self.documents[cid]) for cid,v in zip(ids,vectors)],wait=True)
                if start%100==0:print('DENSE',manifest['strategy'],start,'/',len(missing),'cache',cache.hits,'encoded',pool.embedded,flush=True)
            # Qdrant 1.11.3 normalizes in-memory upserts but persists the original input.
            # Reopen before sealing so the verified representation is the persisted one.
            self.client.close();self.client=QdrantClient(path=str(self.path/'qdrant'));self.verify_schema()
            final=self.verify_points()
            if set(final)!=set(self.documents):raise ContractError('dense count/universe mismatch')
            vector_digest=digest(final)
            v2=self.path/'roundtrip_manifest_v2.json'
            if v2.exists():
                seal=read(v2)
                if seal['identity']!=self.identity or seal['original_manifest_sha256']!=sha(mp) or seal['reopened_vector_digest']!=vector_digest:raise ContractError('dense persisted vector integrity mismatch')
            if not mp.exists():publish(mp,{'identity':self.identity,'collection':self.collection,'count':len(final),'vector_digest':vector_digest,'built_at':datetime.now(timezone.utc).isoformat(),'build_seconds':time.perf_counter()-t,'resume_points':len(existing),'cache_hits':cache.hits-start_hits,'encoded':cache.misses-start_misses,'device':pool.device})
            if not v2.exists():publish(v2,{'version':'task631b-dense-roundtrip-2','identity':self.identity,'original_manifest_sha256':sha(mp),'original_build_vector_digest':read(mp)['vector_digest'],'reopened_vector_digest':vector_digest,'reference':'exact float32 bytes of model embeddings in SHA-verified content-addressed cache','count':len(final),'comparison':'EXACT_NO_TOLERANCE','reason':'Qdrant local upsert normalizes in memory but persists original input; reopened representation must be sealed'})
        except Exception:self.client.close();raise
    def verify_schema(self):
        info=self.client.get_collection(self.collection);v=info.config.params.vectors
        if v.size!=1024 or v.distance!=self.models.Distance.COSINE:raise ContractError('dense vector schema')
    def verify_points(self):
        import numpy as np
        offset=None;found={}
        while True:
            rows,offset=self.client.scroll(self.collection,limit=64,offset=offset,with_payload=True,with_vectors=True)
            class ReferenceOnly:
                def encode(self,*args):raise ContractError('embedding verification reference missing; no silent regeneration')
            expected=self.cache.vectors([r.payload['chunk_text'] for r in rows],ReferenceOnly()) if rows else []
            for r,reference in zip(rows,expected):
                cid=r.payload.get('chunk_id')
                if cid not in self.documents or r.payload!=self.documents[cid] or str(r.id)!=point_id(cid) or cid in found:raise ContractError('dense point contamination')
                v=np.asarray(r.vector,dtype='<f4')
                if v.shape!=(1024,) or not np.isfinite(v).all() or not np.isclose(np.linalg.norm(v),1,atol=1e-4):raise ContractError('dense vector corruption')
                if not np.array_equal(v,reference):raise ContractError('dense vector differs from exact cached model embedding')
                found[cid]=hashlib.sha256(v.tobytes()).hexdigest()
            if offset is None:break
        return found
    def search(self,query,top_k,domain=None):
        if type(top_k) is not int or domain is not None and (not isinstance(domain,str) or not domain.strip()):raise ContractError('invalid query args')
        if not query.strip() or top_k<=0:return []
        v=self.pool.query(query)
        filt=None if domain is None else self.models.Filter(must=[self.models.FieldCondition(key='domain',match=self.models.MatchValue(value=domain))])
        raw=self.client.search(self.collection,query_vector=v.tolist(),query_filter=filt,limit=len(self.documents),search_params=self.models.SearchParams(exact=True),with_payload=True)
        rows=[];seen=set()
        for r in raw:
            cid=r.payload.get('chunk_id')
            if cid in seen or cid not in self.documents or r.payload!=self.documents[cid] or str(r.id)!=point_id(cid) or not math.isfinite(r.score) or domain is not None and r.payload['domain']!=domain:raise ContractError('dense query mapping/filter/score')
            seen.add(cid);rows.append({'chunk_id':cid,'score':float(r.score),'metadata':r.payload})
        return sorted(rows,key=lambda r:(-r['score'],r['chunk_id']))[:top_k]
    def close(self):self.client.close()


class HybridAdapter(LegacyHybridAdapter):
    def search(self,query,top_k,domain=None):
        if type(top_k) is not int:raise ContractError('invalid top_k')
        if not query.strip() or top_k<=0:return []
        if self.dense is None or self.bm25 is None:raise RuntimeBlocked('required live retrieval branch unavailable; no fallback')
        return super().search(query,top_k,domain)
