from data_pipeline.experimental.task632.common import (
    ROOT,ContractError,canonical,digest,read,lines,load_contract,validate_span,text_hash,sha,strict_load,
)
from pathlib import Path
DATA=ROOT/'data_pipeline/data/v2/experiments/task633'
DOCS=ROOT/'docs/task73_remediation/v2/task633'
MODEL='unsloth/Qwen2.5-3B-Instruct-bnb-4bit'
REVISION='2672b588848527e456d320c11926c794539f47d5'
TOKENIZER=DATA/'tokenizer'
FREEZE=ROOT/'data_pipeline/data/v2/experiments/task632/freeze/e858f5685f54fa3e4af52b2f2064dce0550c760199694ce1b7f748a6c749475a'

def write_bytes(path,raw):
    path=Path(path)
    if not path.is_absolute() or '..' in path.parts or not any(path.is_relative_to(x) for x in (DATA,DOCS)):
        raise ContractError('outside Task633 publication')
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('output symlink')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=raw:raise ContractError('immutable output differs: '+str(path))
    else:
        with path.open('xb') as f:f.write(raw)
    return sha(path)

def publish(path,obj,jsonl=False):
    return write_bytes(path,b''.join(canonical(x)+b'\n' for x in obj) if jsonl else canonical(obj)+b'\n')
