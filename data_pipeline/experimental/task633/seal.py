"""Final Task633 exact inventory; consistency only, never researcher authentication."""
from .common import *
from .guard import historical,inventory,safe,CONTROLS,MANIFEST,PRIOR_PIN,check

def seal():
    historical()
    paths=inventory(ROOT)-CONTROLS
    before=read(DOCS/'pre_task_snapshot.json')['files']
    prefixes=('docs/task73_remediation/v2/task633/','data_pipeline/experimental/task633/','data_pipeline/data/v2/experiments/task633/')
    if any(not p.startswith(prefixes) for p in paths-set(before)):raise ContractError('out-of-scope new path')
    m={'version':'task633-extension-1','prior_seal_canonical_sha256':PRIOR_PIN,'files':{p:sha(safe(ROOT,p)) for p in sorted(paths)},
       'pre_task_files':len(before),'new_bound_files':len(paths-set(before)),
       'authentication':'NOT_COMPLETED_INDEPENDENT_RESEARCHER_PIN_REQUIRED','training_export_eligible':False}
    publish(MANIFEST,m);pin=digest(m);write_bytes(DOCS/'extension_manifest.sha256',(pin+'\n').encode())
    result=check(pin)
    return {'canonical_manifest_sha256':pin,'registered_files':len(paths),'new_bound_files':m['new_bound_files'],
            'control_files':2,'manifest_consistency':result['manifest_consistency'],'historical_integrity':result['byte_integrity'],
            'strict_legacy_status':result['strict_legacy_status'],'strict_legacy_exit_code':result['strict_legacy_exit_code'],
            'authentication':result['authentication']}

if __name__=='__main__':print(canonical(seal()).decode())
