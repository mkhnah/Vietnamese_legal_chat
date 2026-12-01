"""No repository, BGE, index, secrets or Gold dependency."""
import hashlib,json,math,os,re,stat,zipfile
from pathlib import Path,PurePosixPath
PRIOR_PIN='e1eec3dbf76ce4c71ebfffd4ea9f228dc4373c5d50471a4899b3c6e982e262e4'
MODEL='unsloth/Qwen2.5-3B-Instruct-bnb-4bit'
REVISION='2672b588848527e456d320c11926c794539f47d5'
class IntegrityError(ValueError):pass
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf8')
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def pairs(items):
    d={}
    for k,v in items:
        if k in d:raise IntegrityError('duplicate JSON key')
        d[k]=v
    return d
def decode(raw):return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(IntegrityError('nonfinite JSON')))
def read(path):return decode(Path(path).read_bytes())
def lines(path):return [decode(x) for x in Path(path).read_bytes().splitlines() if x.strip()]
def safe_name(name):
    if not isinstance(name,str) or not name or '\\' in name or ':' in name or '\0' in name or PurePosixPath(name).is_absolute() or any(p in ('','.','..') for p in name.split('/')):raise IntegrityError('unsafe archive/file path')
    return name
def files(root):
    result=set()
    for base,dirs,names in os.walk(root,followlinks=False):
        for name in dirs+names:
            p=Path(base)/name
            if p.is_symlink():raise IntegrityError('symlink not allowed')
        result.update(str((Path(base)/n).relative_to(root)) for n in names)
    return result
def archive_read(path,expected_sha,max_bytes=128*1024*1024):
    if not re.fullmatch('[a-f0-9]{64}',expected_sha or '') or sha(path)!=expected_sha:raise IntegrityError('archive checksum mismatch')
    with zipfile.ZipFile(path) as z:
        infos=z.infolist();names=[safe_name(i.filename) for i in infos]
        if len(names)!=len(set(names)):raise IntegrityError('duplicate archive member')
        if sum(i.file_size for i in infos)>max_bytes or any(i.file_size>64*1024*1024 for i in infos):raise IntegrityError('archive size limit')
        if any(i.is_dir() or (i.external_attr>>16 and stat.S_IFMT(i.external_attr>>16) not in (0,stat.S_IFREG)) for i in infos):raise IntegrityError('nonregular archive member')
        return {i.filename:z.read(i) for i in infos}
def extract_package(path,target,expected_sha,expected_manifest):
    blobs=archive_read(path,expected_sha);m=decode(blobs['manifest.json'])
    if digest(m)!=expected_manifest or set(blobs)!=set(m['files'])|{'manifest.json'}:raise IntegrityError('package manifest/inventory mismatch')
    for n,h in m['files'].items():
        if hashlib.sha256(blobs[n]).hexdigest()!=h:raise IntegrityError('package hash mismatch: '+n)
    target=Path(target)
    if target.exists():raise IntegrityError('fresh extraction target required')
    target.mkdir(parents=True)
    for n,raw in blobs.items():
        p=target/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
    return m
def verify_package(root,expected):
    root=Path(root);m=read(root/'manifest.json')
    if digest(m)!=expected or m.get('version')!='task633b-portable-1':raise IntegrityError('package pin/version mismatch')
    if files(root)!=set(m['files'])|{'manifest.json'}:raise IntegrityError('exact package inventory mismatch')
    for n,h in m['files'].items():
        safe_name(n)
        if sha(root/n)!=h:raise IntegrityError('package file changed: '+n)
    anchor=read(root/'task633_anchor_manifest.json')
    if digest(anchor)!=PRIOR_PIN or m['task633_researcher_supplied_pin']!=PRIOR_PIN:raise IntegrityError('Task633 literal anchor mismatch')
    for portable,original in m['source_bindings'].items():
        if m['files'][portable]!=anchor['files'].get(original):raise IntegrityError('frozen source binding mismatch')
    cfg=read(root/'generation_config.json');prompt=(root/'system_prompt.txt').read_text()
    if cfg['model']!=MODEL or cfg['revision']!=REVISION or cfg['project_adapter'] is not None or cfg['do_sample'] is not False or cfg['max_new_tokens']!=512 or cfg['context_tokens']!=2048 or cfg['max_total_tokens']!=4096 or cfg['num_beams']!=1 or cfg['seed']!=42:raise IntegrityError('frozen model/decoding mismatch')
    if hashlib.sha256(prompt.encode()).hexdigest()!=cfg['system_prompt_sha256']:raise IntegrityError('system prompt mismatch')
    rows=lines(root/'requests.jsonl');contexts=read(root/'context_manifest.json');ids=set();groups={}
    if len(rows)!=144:raise IntegrityError('expected144 requests')
    for r in rows:
        if r['request_id'] in ids or r['request_digest']!=digest({k:v for k,v in r.items() if k!='request_digest'}):raise IntegrityError('request duplicate/digest')
        ids.add(r['request_id']);groups.setdefault(r['group'],set()).add(r['question_id'])
        if r['request_id']!=r['group']+'-'+r['question_id'] or r['config_digest']!=digest(cfg):raise IntegrityError('request/config identity')
        if contexts.get(r['request_id'])!=digest(r['context']):raise IntegrityError('context binding')
        if r['messages'][0]!={'role':'system','content':prompt} or len(r['messages'])!=2 or r['messages'][1]['role']!='user':raise IntegrityError('prompt family changed')
        if any(k in canonical(r['messages']).decode() for k in ('reference_answer_proposal','required_legal_facets')):raise IntegrityError('unexpected evaluation fields')
    if set(groups)!=set('G'+str(i) for i in range(6)) or any(len(v)!=24 or v!=groups['G0'] for v in groups.values()) or set(contexts)!=ids:raise IntegrityError('matrix inventory')
    return m,rows,cfg
def parse_response(raw,references,no_rag=False):
    value=decode(raw)
    if not isinstance(value,dict) or set(value)!={'answer','citations','answerability_response','missing_information'}:raise IntegrityError('generated JSON schema')
    if not isinstance(value['answer'],str) or not value['answer'].strip() or not isinstance(value['citations'],list) or any(not isinstance(x,str) for x in value['citations']):raise IntegrityError('answer/citations type')
    if value['answerability_response'] not in ('ANSWER','CLARIFY','INSUFFICIENT_EVIDENCE') or not isinstance(value['missing_information'],list) or any(not isinstance(x,str) for x in value['missing_information']):raise IntegrityError('answerability/missing information type')
    mapping={r['label']:r for r in references};unknown=[x for x in value['citations'] if x not in mapping]
    return {**value,'evidence_references':[mapping[x] for x in dict.fromkeys(value['citations']) if x in mapping],
      'technical_citation_valid':not unknown and not(no_rag and value['citations']),'unknown_citation_labels':unknown,
      'source_span_binding_valid':True,'source_span_semantic_support':'UNKNOWN_REQUIRES_REVIEW','legal_correctness':'UNKNOWN_REQUIRES_REVIEW',
      'snapshot_disclosure':'Research snapshot only; current-law validity not verified. No retrieved source supplied.' if no_rag else 'Research snapshot only; current-law validity not verified.'}
def atomic(path,obj):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True);raw=canonical(obj)+b'\n'
    if path.exists():
        if path.read_bytes()!=raw:raise IntegrityError('immutable record differs: '+str(path))
        return
    temp=path.with_name(path.name+'.partial')
    with temp.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    os.replace(temp,path)
