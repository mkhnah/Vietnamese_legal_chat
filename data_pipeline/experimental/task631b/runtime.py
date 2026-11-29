"""Local-only BGE runtime and versioned outputs; no production configuration imports."""
import hashlib,importlib.metadata,json,os,platform,resource,time
from pathlib import Path
from data_pipeline.experimental.task631.core import (ROOT,MODEL,REVISION,ContractError,RuntimeBlocked,canonical,digest,read,lines,load_contract)
DATA=ROOT/'data_pipeline/data/v2/experiments/task631b'
DOCS=ROOT/'docs/task73_remediation/v2/task631b'
CACHE=Path('/Users/minhkhanhnguyen/.cache/huggingface/hub/models--BAAI--bge-m3/snapshots')/REVISION

def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()

def publish(path,obj,jsonl=False):
    path=Path(path)
    if '..' in path.parts or not path.is_absolute() or not any(path.is_relative_to(r) for r in (DATA,DOCS)):raise ContractError('unsafe output')
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('output symlink')
    raw=b''.join(canonical(x)+b'\n' for x in obj) if jsonl else canonical(obj)+b'\n'
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=raw:raise ContractError('immutable output differs: '+str(path))
    else:
        with path.open('xb') as f:f.write(raw)
    return sha(path)

def versions():
    out={}
    for n in ['torch','transformers','sentence-transformers','tokenizers','qdrant-client','rank-bm25','pyvi','numpy','portalocker','scikit-learn','scipy','huggingface-hub']:
        try:out[n]=importlib.metadata.version(n)
        except importlib.metadata.PackageNotFoundError:out[n]=None
    return out

class Tokenizer:
    def __init__(self):
        from transformers import AutoTokenizer
        self.tokenizer=AutoTokenizer.from_pretrained(str(CACHE),local_files_only=True,use_fast=True,trust_remote_code=False)
        if not self.tokenizer.is_fast:raise ContractError('offset tokenizer required')
        names=['config.json','tokenizer.json','tokenizer_config.json','special_tokens_map.json','sentence_bert_config.json']
        self.identity={'kind':'bge-m3-cached-fast','model':MODEL,'revision':REVISION,'files':{n:sha(CACHE/n) for n in names},'scientific_eligible':True,'add_special_tokens':True}
        self.limit=int(read(CACHE/'sentence_bert_config.json')['max_seq_length'])
    def offsets(self,text):
        return [tuple(x) for x in self.tokenizer(text,add_special_tokens=False,return_offsets_mapping=True,truncation=False)['offset_mapping'] if x[1]>x[0]]
    def count(self,text):return len(self.tokenizer(text,add_special_tokens=True,truncation=False)['input_ids'])

class ModelPool:
    def __init__(self,device='cpu',batch_size=2):self.encoder=None;self.device=device;self.batch_size=batch_size;self.embedded=0;self.query_cache={}
    def get(self):
        if self.encoder is None:
            import torch
            from sentence_transformers import SentenceTransformer
            if self.device=='mps' and not torch.backends.mps.is_available():raise RuntimeBlocked('MPS unavailable; choose explicit CPU fallback')
            torch.set_num_threads(4);torch.manual_seed(20261127)
            self.encoder=SentenceTransformer(str(CACHE),device=self.device,local_files_only=True,trust_remote_code=False,model_kwargs={'torch_dtype':torch.float32})
            if self.encoder.get_sentence_embedding_dimension()!=1024:raise ContractError('dimension mismatch')
            pools=[v for v in self.encoder._modules.values() if hasattr(v,'pooling_mode_cls_token')]
            if len(pools)!=1 or not pools[0].pooling_mode_cls_token or any(v for k,v in vars(pools[0]).items() if k.startswith('pooling_mode_') and k!='pooling_mode_cls_token'):raise ContractError('CLS pooling mismatch')
            self.encoder.eval()
        return self.encoder
    def encode(self,texts):
        import numpy as np
        model=self.get()
        lengths=model.tokenizer(texts,truncation=False,return_length=True)['length']
        if max(lengths)>model.max_seq_length:raise ContractError('silent truncation forbidden')
        vectors=model.encode(texts,batch_size=self.batch_size,normalize_embeddings=True,convert_to_numpy=True,show_progress_bar=False,precision='float32',prompt='')
        if vectors.shape!=(len(texts),1024) or not np.isfinite(vectors).all() or not np.allclose(np.linalg.norm(vectors,axis=1),1,atol=1e-4):raise ContractError('invalid normalized vectors')
        self.embedded+=len(texts)
        return vectors.astype('float32')
    def query(self,text):
        if text not in self.query_cache:self.query_cache[text]=self.encode([text])[0]
        return self.query_cache[text]
