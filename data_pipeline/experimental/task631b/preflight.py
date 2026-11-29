"""Fail closed on historical byte changes and unknown legacy guard violations."""
from .runtime import *
from data_pipeline.experimental.task631.guard import frozen_check,BASELINE,GUARD

def check():
    before=read(DOCS/'pre_task_snapshot.json')['files']
    for p,h in before.items():
        path=ROOT/p
        if any(x.is_symlink() for x in [path,*path.parents]) or not path.is_file() or sha(path)!=h:raise ContractError('pre-task historical file changed: '+p)
    legacy=frozen_check(ROOT)
    allowed={p:h for p,h in before.items() if p.startswith('docs/research_alignment/')}
    other=[v for v in legacy['violations'] if not(v['code']=='unmanifested_protected_path' and v.get('path') in allowed)]
    if other:raise ContractError('unresolved baseline violations: '+str(other))
    return {'historical_files_checked':len(before),'historical_byte_integrity':True,'strict_legacy_status':legacy['status'],'strict_legacy_exit_code':legacy['exit_code'],'registered_alignment_paths':len(allowed),'baseline_files_hashed':legacy['files_hashed'],'external_artifacts':'EXTERNAL_UNVERIFIED'}
