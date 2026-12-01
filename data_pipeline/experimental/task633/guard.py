"""Read-only prior integrity plus versioned Task633 exact registration. No authentication inference."""
from .common import *
from data_pipeline.experimental.task631b.guard import inventory,safe
from data_pipeline.experimental.task631.guard import frozen_check
PRIOR='docs/task73_remediation/v2/task632/evaluation_v2/final_seal.json'
PRIOR_PIN='ce194e5adb9b9ef0de24588697495dc9274963fe236b58cb3bb4ff295f5d1318'
MANIFEST=DOCS/'extension_manifest.json'
CONTROLS={str((DOCS/n).relative_to(ROOT)) for n in ('extension_manifest.json','extension_manifest.sha256')}

def historical():
    prior=strict_load(safe(ROOT,PRIOR))
    if digest(prior)!=PRIOR_PIN:raise ContractError('prior final seal changed')
    for p,h in prior['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('prior hash changed: '+p)
    for p,h in read(DOCS/'pre_task_snapshot.json')['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('pre-task file changed: '+p)
    report=frozen_check(ROOT)
    allowed=read(ROOT/'docs/task73_remediation/v2/task631b/extension_manifest.json')['legacy_exact_extensions']
    if any(sha(safe(ROOT,p))!=h for p,h in allowed.items()):raise ContractError('alignment bytes changed')
    violations=[v for v in report['violations'] if not(v['code']=='unmanifested_protected_path' and v.get('path') in allowed)]
    if violations:raise ContractError('unresolved strict violation: '+str(violations))
    return {'byte_integrity':'PASS','historical_files':len(read(DOCS/'pre_task_snapshot.json')['files']),
            'baseline_files':report['files_hashed'],'strict_legacy_status':report['status'],'strict_legacy_exit_code':report['exit_code'],
            'strict_legacy_violations':report['violations'],'authentication':'NOT_COMPLETED_NO_RESEARCHER_INDEPENDENT_PIN',
            'scientific_validity':'NOT_IMPLIED_BY_HASH_CHECK','external_artifacts':'3 EXTERNAL_UNVERIFIED'}

def check(expected):
    m=strict_load(safe(ROOT,str(MANIFEST.relative_to(ROOT))))
    if digest(m)!=expected:raise ContractError('Task633 manifest mismatch')
    if m.get('version')!='task633-extension-1' or m.get('prior_seal_canonical_sha256')!=PRIOR_PIN:raise ContractError('extension identity/prior trust root')
    prior_files=set(read(DOCS/'pre_task_snapshot.json')['files'])
    new=set(m['files'])-prior_files
    prefixes=('docs/task73_remediation/v2/task633/','data_pipeline/experimental/task633/','data_pipeline/data/v2/experiments/task633/')
    if any(not p.startswith(prefixes) for p in new):raise ContractError('new file outside Task633 registration')
    if not prior_files<=set(m['files']):raise ContractError('missing historical registration')
    result=historical()
    for p,h in m['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('Task633 registered hash changed: '+p)
    if inventory(ROOT)!=set(m['files'])|CONTROLS:raise ContractError('exact inventory differs')
    result['manifest_consistency']='PASS';return result

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256',required=True);a=p.parse_args()
    print(canonical(check(a.expected_sha256)).decode())
