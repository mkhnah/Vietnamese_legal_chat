from pathlib import Path
from data_pipeline.experimental.task633b.recovery_v2.common import ROOT,BASE_DATA,BASE_DOCS,BASE_CODE,OLD_DATA,FREEZE,ContractError,canonical,digest,sha,read,lines,load_contract
from data_pipeline.experimental.task631b.guard import inventory,safe
DOCS=BASE_DOCS/'finalization_v1';DATA=BASE_DATA/'finalization_v1';CODE=BASE_CODE/'finalization_v1'
PARENT_PIN='37fb5c05bf5308bb6b25c37359c4afc60aa66b34f82ac0f7ee87b2a6686830ef'
PACKAGE_PIN='e1b502f95fd52b939ccd4368fb7b4b0a4d42b215e200c4edd1e5fc63fb6114ff'
RESULT_PIN='3bd291c9c468f22c875be326333f3d26c421b974fca1920264c9535c03bb65cc'
STARTUP_PIN='a210ae728619c90e609000a9f1c6ddfdaf74b2d8bf98012416d9f5870ca0ad97'
ARCHIVE_PIN='4401f57bfca73b58fca119ee22d074e3043ad7a09f5947cb90c9c99841d07d05'

def write(path,raw):
    path=Path(path)
    if not path.is_absolute() or '..' in path.parts or not any(path.is_relative_to(p) for p in (DOCS,DATA)):raise ContractError('outside finalization output namespace')
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('output symlink')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=raw:raise ContractError('immutable finalization output differs: '+str(path))
    else:
        with path.open('xb') as f:f.write(raw)
    return sha(path)

def publish(path,obj):return write(path,canonical(obj)+b'\n')

def prior():
    from data_pipeline.experimental.task633b.recovery_v2.guard import verify
    checked=verify(PARENT_PIN,exact=False)  # initial exact preflight passed before new namespace; new final seal enforces exact union
    before=read(DOCS/'pre_task_snapshot.json')['files']
    for p,h in before.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('pre-task drift: '+p)
    return {**checked,'finalization_prior_files_matched':len(before),'prior_manifest_authentication':'researcher-supplied literal checksum; not identity/signature or remote hardware attestation'}
