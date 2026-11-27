"""Canonical source admission, exact spans, and explicit tokenization contracts."""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'data_pipeline/data/v2/experiments/task631'
DOCS = ROOT / 'docs/task73_remediation/v2/task631'
PROJECTION = 'data_pipeline/data/v2/corpus/task627/approved_only/approved_corpus_projection.jsonl'
EVIDENCE = 'data_pipeline/data/v2/evidence/task628/approved_only/evidence_units.jsonl'
MODEL = 'BAAI/bge-m3'
REVISION = '5617a9f61b028005a4858fdac845db406aefb181'

class ContractError(ValueError): pass
class RuntimeBlocked(RuntimeError): pass

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()

def digest(obj): return hashlib.sha256(canonical(obj)).hexdigest()
def text_hash(text): return hashlib.sha256(text.encode()).hexdigest()
def file_hash(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def read(path): return json.loads(Path(path).read_text())
def lines(path):
    with Path(path).open() as f:
        return [json.loads(line) for line in f if line.strip()]

def publish(path, obj, jsonl=False):
    """Immutable publication; repeat must be byte-identical. Reject symlink ancestors."""
    if '..' in Path(path).parts: raise ContractError('output path traversal')
    path = Path(path).absolute()
    if not any(path.is_relative_to(p) for p in (DATA, DOCS)):
        raise ContractError('outside experimental namespace')
    for p in [path, *path.parents]:
        if p.is_symlink(): raise ContractError('symlink output')
    raw = (b''.join(canonical(row)+b'\n' for row in obj) if jsonl else canonical(obj)+b'\n')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != raw: raise ContractError('refusing overwrite: '+str(path))
    else:
        with path.open('xb') as f: f.write(raw)
    return file_hash(path)

def union(intervals):
    out = []
    for a,b in sorted(intervals):
        if type(a) is not int or type(b) is not int or a < 0 or b <= a:
            raise ContractError('invalid interval')
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a,b])
    return out

def span(source, start, end):
    return {'source_id': source['source_id'], 'source_hash': source['source_hash'], 'start': start, 'end': end}

def validate_span(s, sources):
    r = sources.get(s.get('source_id'))
    if not r or s.get('source_hash') != r['source_hash']: raise ContractError('unknown source/hash')
    a,b=s.get('start'),s.get('end')
    if type(a) is not int or type(b) is not int or not 0 <= a < b <= len(r['text']):
        raise ContractError('span outside canonical text')
    return r['text'][a:b]

class DiagnosticTokenizer:
    """Unicode word/punctuation tokens for technical smoke ONLY, never BGE substitutes."""
    identity = {'kind':'unicode-diagnostic-v1', 'scientific_eligible':False}
    def offsets(self, text): return [(m.start(),m.end()) for m in re.finditer(r'\w+|[^\w\s]',text)]
    def count(self, text): return len(self.offsets(text))

class LocalTokenizer:
    def __init__(self, path=None):
        try:
            from transformers import AutoTokenizer
        except ImportError as e: raise RuntimeBlocked('transformers/tokenizers unavailable; no download attempted') from e
        path = Path(path or ROOT/'data_pipeline/data/tokenizer/BAAI_bge-m3')
        self.tokenizer=AutoTokenizer.from_pretrained(str(path), local_files_only=True, use_fast=True)
        if not self.tokenizer.is_fast: raise ContractError('offset-capable tokenizer required')
        self.identity={'kind':'hf-local-fast','model':MODEL,'files':{p.name:file_hash(p) for p in sorted(path.iterdir()) if p.is_file()},'scientific_eligible':True}
    def offsets(self,text):
        return [tuple(x) for x in self.tokenizer(text,add_special_tokens=False,return_offsets_mapping=True)['offset_mapping'] if x[1]>x[0]]
    def count(self,text): return len(self.tokenizer(text,add_special_tokens=True)['input_ids'])

def load_contract(root=ROOT):
    # Pins freeze the already admitted projection; callers cannot inject a different allowlist.
    pins=read(Path(__file__).with_name('input_pins.json'))
    for p,h in pins.items():
        if file_hash(root/p)!=h: raise ContractError('input hash mismatch: '+p)
    rows=lines(root/PROJECTION); units=lines(root/EVIDENCE)
    if len(rows)!=1540 or len(units)!=16009: raise ContractError('unexpected source/evidence counts')
    sources={}; evidence={}; by_source={}
    for r in rows:
        rid=r['source_record_id']
        if rid in sources or r['catalog_id']=='QD_2699_QD_BCT' or r['eligible_for_approved_consumers'] is not True or r['projection_mode']!='approved-only':
            raise ContractError('source admission rejected')
        if text_hash(r['full_content'])!=r['content_fingerprint']: raise ContractError('source content drift')
        refs=[{'literal':m.group(), 'start':m.start(),'end':m.end(),'resolution':'UNKNOWN','required_evidence':[]}
              for m in re.finditer(r'(?i)(?:khoản\s+\d+\s+)?điều\s+\d+[a-zđ]?',r['full_content']) if m.start()>40]
        sources[rid]={'source_id':rid,'document_id':r['catalog_id'],'document_number':r['document_number'],
            'text':r['full_content'],'source_hash':r['content_fingerprint'],'title':r['official_title'],
            'article_number':r['article_number'],'domain':r['collection_domain'],'hierarchy':r['hierarchy'],
            'source_provenance':r['source_provenance'],'snapshot_identity':pins[PROJECTION],
            'admission':'APPROVED_SNAPSHOT_IDENTITY_ONLY','current_law_verified':False,
            'dependencies':refs,'dependency_completeness':'UNKNOWN'}
        by_source[rid]=[]
    for u in units:
        rid=u['source_record_id'];s=span(sources[rid],u['evidence_span']['start'],u['evidence_span']['end'])
        if u['evidence_id'] in evidence or validate_span(s,sources)!=u['evidence_text'] or s['source_hash']!=u['source_content_sha256']:
            raise ContractError('evidence source mismatch')
        item={'id':u['evidence_id'],'span':s,'type':u['evidence_type'],'parent':u['parent_evidence_id'],
              'clause_id':u['clause_id'],'point_id':u['point_id'],'tags':u['evidence_tags'],'semantic_status':u['semantic_status']}
        evidence[item['id']]=item;by_source[rid].append(item)
    for u in evidence.values():
        if u['parent']:
            p=evidence.get(u['parent']);s=u['span']
            if not p or p['span']['source_id']!=s['source_id'] or not p['span']['start']<=s['start']<s['end']<=p['span']['end']:
                raise ContractError('orphan/invalid evidence parent')
    corpus_hash=digest([(s,sources[s]['source_hash']) for s in sorted(sources)])
    return {'sources':sources,'evidence':evidence,'by_source':by_source,'corpus_hash':corpus_hash,'input_hashes':pins}
