from pathlib import Path
from data_pipeline.experimental.task633b.human_review_v1.common import ROOT,canonical,digest,sha,read,lines,load_contract,ContractError,inventory,safe,REVIEW_PIN
DOCS=ROOT/'docs/task73_remediation/v2/task634';DATA=ROOT/'data_pipeline/data/v2/experiments/task634';CODE=ROOT/'data_pipeline/experimental/task634'
PARENT=ROOT/'docs/task73_remediation/v2/task633b/human_review_v1'
PARENT_PIN='9f745c5b5aac0abf897d4f39a529331740523012b605a946952c204d0f6ff529'
HRDATA=ROOT/'data_pipeline/data/v2/experiments/task633b/human_review_v1'
FINAL=ROOT/'data_pipeline/data/v2/experiments/task633b/finalization_v1'
PACKAGE=ROOT/'data_pipeline/data/v2/experiments/task633b/package_v2'
MODEL='unsloth/Qwen2.5-3B-Instruct-bnb-4bit';REVISION='2672b588848527e456d320c11926c794539f47d5'
WEIGHTS='f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad'
def write(path,raw):
    path=Path(path)
    if not any(path.is_relative_to(x) for x in (DOCS,DATA,CODE)) or '..' in path.parts or any(x.is_symlink() for x in [path,*path.parents]):raise ContractError('unsafe task634 output')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists() and path.read_bytes()!=raw:raise ContractError('immutable output differs '+str(path))
    if not path.exists():path.write_bytes(raw)
def publish(path,obj):write(path,canonical(obj)+b'\n')
def prior():
    m=read(PARENT/'supplemental_manifest.json')
    if digest(m)!=PARENT_PIN:raise ContractError('parent digest mismatch')
    before=read(DOCS/'pre_task_snapshot.json')['files']
    if not set(m['files'])<=set(before):raise ContractError('parent inventory omission')
    for p,h in {**before,**m['files']}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('historical drift '+p)
    from data_pipeline.experimental.task633b.human_review_v1.common import prior as older
    return {**older(),'task634_preexisting_files_matched':len(before),'parent_human_review_digest_match':True}
