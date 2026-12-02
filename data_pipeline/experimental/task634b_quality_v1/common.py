from data_pipeline.experimental.task634b.common import ROOT, canonical, digest, sha, read, lines, inventory, safe, ContractError, load_contract, PACKAGE, FINAL, MODEL, REVISION, WEIGHTS
from pathlib import Path
NAME='task634b_quality_v1'
DOCS=ROOT/'docs/task73_remediation/v2'/NAME
DATA=ROOT/'data_pipeline/data/v2/experiments'/NAME
CODE=ROOT/'data_pipeline/experimental'/NAME
OLD=ROOT/'data_pipeline/data/v2/experiments/task634b'
PARENT=ROOT/'docs/task73_remediation/v2/task634b'
PIN='c8e32f416d081d1066f64cdd6fbe906235a2d1cad0d825f1cd821b15128607bf'
def write(path, value):
    path=Path(path)
    if not any(path.is_relative_to(p) for p in (DOCS,DATA,CODE)) or '..' in path.parts or any(p.is_symlink() for p in [path,*path.parents]): raise ContractError('unsafe path')
    raw=value if isinstance(value,bytes) else canonical(value)+b'\n'
    if path.exists() and path.read_bytes()!=raw: raise ContractError('immutable output differs '+str(path))
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():path.write_bytes(raw)
def jsonl(path,rows):write(path,b''.join(canonical(r)+b'\n' for r in rows))
def prior():
    m=read(PARENT/'extension_manifest.json')
    if digest(m)!=PIN:raise ContractError('parent seal mismatch')
    fs=read(DOCS/'pre_task_snapshot.json')['files']
    if len(fs)!=2633:raise ContractError('parent inventory')
    expected={**m['historical_files'],**m['extension_files']}
    expected.update({str((PARENT/n).relative_to(ROOT)):sha(PARENT/n) for n in ['extension_manifest.json','extension_manifest.sha256']})
    if fs!=expected:raise ContractError('snapshot does not match exact parent')
    for p,h in fs.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('historical drift '+p)
    return {'historical_files_matched':len(fs),'parent_digest':PIN}

PARENT_PIN=PIN
def publish(path,obj):write(path,obj)
