from pathlib import Path
from data_pipeline.experimental.task634.adjudication_v1.common import ROOT,ContractError,canonical,digest,sha,read,lines,inventory,safe
from data_pipeline.experimental.task634.common import load_contract,PACKAGE,MODEL,REVISION,WEIGHTS,HRDATA,FINAL
DOCS=ROOT/'docs/task73_remediation/v2/task634b';DATA=ROOT/'data_pipeline/data/v2/experiments/task634b';CODE=ROOT/'data_pipeline/experimental/task634b'
PARENT=ROOT/'docs/task73_remediation/v2/task634/adjudication_v1';PARENT_PIN='64fc6bddb4151f3febcd882b3e0b0150dbfdbf5564a4e9986da8b1047bf1b5e5'
def write(path,raw):
    path=Path(path)
    if '..' in path.parts or not any(path.is_relative_to(p) for p in (DOCS,DATA,CODE)) or any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('unsafe Task634B path')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=raw:raise ContractError('immutable artifact differs '+str(path))
    else:path.write_bytes(raw)
def publish(path,obj):write(path,canonical(obj)+b'\n')
def prior():
    m=read(PARENT/'extension_manifest.json')
    if digest(m)!=PARENT_PIN:raise ContractError('adjudication parent seal mismatch')
    before=read(DOCS/'pre_task_snapshot.json')['files']
    for p,h in {**before,**m['historical_files'],**m['extension_files']}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('historical drift '+p)
    from data_pipeline.experimental.task634.adjudication_v1.common import prior as older
    return {**older(),'task634b_prior_files_matched':len(before),'parent_adjudication_digest_match':True}
