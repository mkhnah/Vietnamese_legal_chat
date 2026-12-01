from pathlib import Path
from data_pipeline.experimental.task633b.finalization_v1.common import ROOT,BASE_DATA,BASE_DOCS,BASE_CODE,OLD_DATA,FREEZE,ContractError,canonical,digest,sha,read,lines,load_contract,inventory,safe
OLD_DOCS=BASE_DOCS/'finalization_v1';OLD_DATA=BASE_DATA/'finalization_v1'
DOCS=BASE_DOCS/'human_review_v1';DATA=BASE_DATA/'human_review_v1';CODE=BASE_CODE/'human_review_v1'
PARENT_PIN='99169519d4de09027acabad31c229654a55308a0d9560c45db8fcf26e776623b'
REVIEW_PIN='88d89607004cfe50844fc59fa5a5a1d73328815160c4af57862fbe81f2f8d56a'

def write(path,raw):
    path=Path(path)
    if not path.is_absolute() or '..' in path.parts or not any(path.is_relative_to(p) for p in (DOCS,DATA)):raise ContractError('outside human review namespace')
    if any(p.is_symlink() for p in [path,*path.parents]):raise ContractError('output symlink')
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=raw:raise ContractError('immutable output differs: '+str(path))
    else:
        with path.open('xb') as f:f.write(raw)
    return sha(path)

def publish(path,obj):return write(path,canonical(obj)+b'\n')

def prior():
    # Exact parent preflight was run before creating this namespace. Validate its immutable bytes,
    # then the new supplemental seal enforces the exact old+new inventory, without changing old guards.
    m=read(OLD_DOCS/'supplemental_manifest.json')
    if digest(m)!=PARENT_PIN:raise ContractError('finalization parent pin mismatch')
    before=read(DOCS/'pre_task_snapshot.json')['files']
    for p,h in {**m['files'],**before}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('historical byte drift: '+p)
    from data_pipeline.experimental.task633b.finalization_v1.common import prior as older
    return {**older(),'human_review_prior_files_matched':len(before),'finalization_parent_digest_match':True}
