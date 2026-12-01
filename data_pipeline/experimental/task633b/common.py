from data_pipeline.experimental.task633.common import ROOT,ContractError,canonical,digest,read,lines,sha,strict_load,load_contract,FREEZE
from pathlib import Path
DATA=ROOT/'data_pipeline/data/v2/experiments/task633b'
DOCS=ROOT/'docs/task73_remediation/v2/task633b'
CODE=ROOT/'data_pipeline/experimental/task633b'
PRIOR_PIN='e1eec3dbf76ce4c71ebfffd4ea9f228dc4373c5d50471a4899b3c6e982e262e4'
OLD_DATA=ROOT/'data_pipeline/data/v2/experiments/task633'

def write(path,raw):
    path=Path(path)
    if not path.is_absolute() or '..' in path.parts or not any(path.is_relative_to(p) for p in (DATA,DOCS)):raise ContractError('outside Task633B outputs')
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('output symlink')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=raw:raise ContractError('immutable output differs: '+str(path))
    else:
        with path.open('xb') as f:f.write(raw)
    return sha(path)

def publish(path,obj):return write(path,canonical(obj)+b'\n')

def prior():
    from data_pipeline.experimental.task631b.guard import safe
    m=read(ROOT/'docs/task73_remediation/v2/task633/extension_manifest.json')
    if digest(m)!=PRIOR_PIN:raise ContractError('researcher literal Task633 pin mismatch')
    snapshot=read(DOCS/'pre_task_snapshot.json')['files']
    for p,h in {**m['files'],**snapshot}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('historical drift: '+p)
    from data_pipeline.experimental.task633.guard import historical
    h=historical()
    return {'prior_files_matched':len(snapshot),'task633_researcher_literal_digest_match':True,
            'digest_authentication_scope':'researcher supplied checksum; not signature/reviewer identity',
            'baseline_matched':h['baseline_files'],'strict_legacy_status':h['strict_legacy_status'],'strict_legacy_exit_code':h['strict_legacy_exit_code']}
