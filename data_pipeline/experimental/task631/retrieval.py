"""Isolated index backends. No automatic installs, remote endpoints, or legacy writes."""
import importlib.metadata
import math
import time
from datetime import datetime,timezone
from pathlib import Path
from .core import DATA,MODEL,REVISION,ContractError,RuntimeBlocked,read,lines,digest,file_hash,publish


def versions():
    out={}
    for p in ('pyvi','rank-bm25','qdrant-client','transformers','sentence-transformers','torch','numpy'):
        try:out[p]=importlib.metadata.version(p)
        except importlib.metadata.PackageNotFoundError:out[p]=None
    return out

def location(variant,kind):
    if variant not in ('fixed','recursive','structure') or kind not in ('bm25','dense'):
        raise ContractError('index identity not registered')
    path=DATA/'indexes'/variant/kind
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('index symlink')
    return path

def index_identity(chunk_manifest,kind):
    return {'version':'task631-index-1','kind':kind,'strategy':chunk_manifest['strategy'],
            'corpus_hash':chunk_manifest['corpus_hash'],'chunk_manifest_hash':digest(chunk_manifest),
            'chunk_config':chunk_manifest['config'],'source_hash':chunk_manifest['chunks_sha256'],
            'embedding':{'model':MODEL,'revision':REVISION,'dimension':1024,'metric':'Cosine','normalize':True,'dtype':'float32','pooling':'CLS'},
            'tokenization':chunk_manifest['tokenizer'],'bm25':{'k1':1.5,'b':.75,'epsilon':.25,'tokenizer':'existing LegalTokenizer/PyVi'},
            'rrf_k':60,'dependencies':versions()}

def check_identity(actual,expected):
    if actual.get('identity')!=expected:raise ContractError('cross-index/stale manifest')

class BM25Adapter:
    def __init__(self,chunk_path,manifest,build=False):
        self.path=location(manifest['strategy'],'bm25');self.identity=index_identity(manifest,'bm25')
        if file_hash(chunk_path)!=manifest['chunks_sha256']:raise ContractError('chunk source hash mismatch')
        try:from backend.src.search import BM25SearchEngine
        except ImportError as e:raise RuntimeBlocked('BM25/PyVi dependencies unavailable; unchanged legacy implementation required') from e
        if manifest['tokenizer']['scientific_eligible'] is not True:
            raise RuntimeBlocked('scientific BM25 index refuses diagnostic-tokenizer variants')
        artifact=self.path/'index.json.gz';mp=self.path/'manifest.json'
        started=time.perf_counter()
        if mp.exists():
            m=read(mp);check_identity(m,self.identity)
            if file_hash(artifact)!=m['artifact_sha256']:raise ContractError('BM25 artifact altered')
            self.engine=BM25SearchEngine.load_index(artifact,source=chunk_path)
        elif build:
            if artifact.exists():raise ContractError('unmanifested index artifact; use a new explicit run namespace')
            self.engine=BM25SearchEngine.build(chunk_path,progress=False)
            self.engine.save_index(artifact)
            publish(mp,{'identity':self.identity,'artifact_sha256':file_hash(artifact),'built_at':datetime.now(timezone.utc).isoformat(),'build_seconds':time.perf_counter()-started,'bytes':artifact.stat().st_size})
        else:raise RuntimeBlocked('isolated BM25 index not built')
    def search(self,query,top_k,domain=None):
        if type(top_k) is not int:raise ContractError('invalid top_k')
        if not query.strip() or top_k<=0:return []
        return [{'chunk_id':r.chunk_id,'score':r.score,'metadata':r.metadata} for r in self.engine.search(query,top_k,domain=domain)]
    def close(self):pass

class ModelPool:
    """One local-only BGE-M3 encoder shared across sequential variant builds/queries."""
    def __init__(self):self.encoder=None
    def get(self):
        if self.encoder is None:
            try:
                from backend.import_data import load_model
                encoder=load_model(revision=REVISION,device='cpu',model_cache=None,local_files_only=True,inference_dtype='float32')
            except (ImportError,OSError) as e:raise RuntimeBlocked('local BGE-M3 runtime/cache unavailable; no download attempted') from e
            pools=[p for p in encoder._modules.values() if hasattr(p,'pooling_mode_cls_token')]
            if len(pools)!=1 or not pools[0].pooling_mode_cls_token or any(v for k,v in vars(pools[0]).items() if k.startswith('pooling_mode_') and k!='pooling_mode_cls_token'):
                raise ContractError('BGE-M3 CLS pooling mismatch')
            self.encoder=encoder
        return self.encoder

class DenseAdapter:
    def __init__(self,chunk_path,manifest,pool,build=False,batch_size=2):
        self.path=location(manifest['strategy'],'dense');self.identity=index_identity(manifest,'dense');self.pool=pool
        if type(batch_size) is not int or batch_size<1:raise ContractError('invalid batch_size')
        if file_hash(chunk_path)!=manifest['chunks_sha256']:raise ContractError('chunk source hash mismatch')
        if not manifest['tokenizer']['scientific_eligible']:raise RuntimeBlocked('dense refuses diagnostic tokenizer variants')
        try:
            from qdrant_client import QdrantClient,models
            from backend.import_data import point_id,normalized_vectors
        except ImportError as e:raise RuntimeBlocked('dense dependencies unavailable; no index opened') from e
        self.models=models;self.point_id=point_id;self.normalize=normalized_vectors
        self.documents={r['chunk_id']:r for r in lines(chunk_path)}
        self.collection='task631_'+manifest['strategy']+'_'+digest(self.identity)[:16]
        mp=self.path/'manifest.json';pending=self.path/'build_identity.json'
        if mp.exists():check_identity(read(mp),self.identity)
        elif not build:raise RuntimeBlocked('isolated dense index not built')
        if pending.exists():check_identity(read(pending),self.identity)
        elif build:publish(pending,{'identity':self.identity})
        # Explicit local on-disk Qdrant, never user .env or production URL.
        self.client=QdrantClient(path=str(self.path/'qdrant'))
        try:
            exists=self.client.collection_exists(self.collection)
            if not exists:
                if not build:raise RuntimeBlocked('dense collection missing')
                self.client.create_collection(self.collection,vectors_config=models.VectorParams(size=1024,distance=models.Distance.COSINE))
            info=self.client.get_collection(self.collection)
            if info.config.params.vectors.size!=1024 or info.config.params.vectors.distance!=models.Distance.COSINE:raise ContractError('dense schema mismatch')
            present=set();offset=None
            while True:
                pts,offset=self.client.scroll(self.collection,limit=128,offset=offset,with_payload=True,with_vectors=False)
                for p in pts:
                    cid=p.payload.get('chunk_id')
                    if cid not in self.documents or p.payload!=self.documents[cid] or str(p.id)!=point_id(cid):raise ContractError('dense cross-index payload contamination')
                    present.add(cid)
                if offset is None:break
            missing=sorted(set(self.documents)-present)
            if missing and not build:raise ContractError('incomplete dense index')
            started=time.perf_counter()
            if missing:
                encoder=pool.get()
                for start in range(0,len(missing),batch_size):
                    ids=missing[start:start+batch_size];texts=[self.documents[i]['chunk_text'] for i in ids]
                    lengths=encoder.tokenizer(texts,truncation=False,return_length=True)['length']
                    if max(lengths)>encoder.max_seq_length:raise ContractError('refusing silent embedding truncation')
                    vectors=normalized_vectors(encoder.encode(texts,batch_size=batch_size,normalize_embeddings=True,convert_to_numpy=True,show_progress_bar=False,precision='float32',prompt=''),len(ids))
                    self.client.upsert(self.collection,points=[models.PointStruct(id=point_id(cid),vector=v.tolist(),payload=self.documents[cid]) for cid,v in zip(ids,vectors)],wait=True)
            if not mp.exists():publish(mp,{'identity':self.identity,'index_identity':self.collection,'count':len(self.documents),'built_at':datetime.now(timezone.utc).isoformat(),'build_seconds':time.perf_counter()-started,'resume_existing_points':len(present)})
        except Exception:
            self.client.close();raise
    def search(self,query,top_k,domain=None):
        if type(top_k) is not int:raise ContractError('invalid top_k')
        if not query.strip() or top_k<=0:return []
        encoder=self.pool.get()
        if encoder.tokenizer(query,truncation=False,return_length=True)['length'][0]>encoder.max_seq_length:raise ContractError('query truncation forbidden')
        vector=self.normalize(encoder.encode([query],normalize_embeddings=True,convert_to_numpy=True,show_progress_bar=False,precision='float32',prompt=''),1)[0]
        filt=None if domain is None else self.models.Filter(must=[self.models.FieldCondition(key='domain',match=self.models.MatchValue(value=domain))])
        # Full small-snapshot search gives deterministic tie handling even at cutoff.
        results=self.client.search(self.collection,query_vector=vector.tolist(),query_filter=filt,limit=len(self.documents),search_params=self.models.SearchParams(exact=True),with_payload=True)
        rows=[]
        for r in results:
            cid=r.payload.get('chunk_id')
            if cid not in self.documents or r.payload!=self.documents[cid] or str(r.id)!=self.point_id(cid):raise ContractError('dense result contamination')
            if domain is not None and r.payload['domain']!=domain:raise ContractError('domain violation')
            if not math.isfinite(r.score):raise ContractError('nonfinite score')
            rows.append({'chunk_id':cid,'score':float(r.score),'metadata':r.payload})
        return sorted(rows,key=lambda r:(-r['score'],r['chunk_id']))[:top_k]
    def close(self):self.client.close()

def rrf(dense,bm25,documents,top_k,k=60):
    """Faithful generalized port of legacy RRF, without its hard final-15 cap.

    Rank is original one-based position; duplicates contribute once. Regression
    tests compare the actual frozen function, including duplicates/empty branches.
    """
    if type(top_k) is not int or k!=60:raise ContractError('RRF contract requires integer top_k and k=60')
    if top_k<=0:return []
    merged={}
    for name,rows in [('dense',dense),('bm25',bm25)]:
        seen=set()
        for rank,r in enumerate(rows,1):
            cid=r['chunk_id']
            if cid not in documents or r['metadata']!=documents[cid] or digest(r['metadata'])!=digest(documents[cid]):raise ContractError('RRF metadata conflict')
            if isinstance(r['score'],bool) or not isinstance(r['score'],(int,float)) or not math.isfinite(r['score']):raise ContractError('invalid score')
            if cid in seen:continue
            seen.add(cid);entry=merged.setdefault(cid,{'chunk_id':cid,'score':0.,'metadata':documents[cid]})
            entry['score']+=1/(k+rank);entry[name+'_rank']=rank
    return sorted(merged.values(),key=lambda r:(-r['score'],r['chunk_id']))[:top_k]

class HybridAdapter:
    def __init__(self,dense,bm25,documents,depth=100):
        if type(depth) is not int or depth<1:raise ContractError('invalid depth')
        self.dense,self.bm25,self.documents,self.depth=dense,bm25,documents,depth
    def search(self,query,top_k,domain=None):
        if not query.strip() or top_k<=0:return []
        branches=[]
        for engine in [self.dense,self.bm25]:
            rows=engine.search(query,self.depth,domain)
            if len(rows)>self.depth or any(domain is not None and r['metadata']['domain']!=domain for r in rows):raise ContractError('branch scope/depth violation')
            branches.append(rows)
        # Exceptions propagate; empty branch is allowed, failed branch is never disguised.
        return rrf(*branches,self.documents,top_k)
