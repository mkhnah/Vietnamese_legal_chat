"""Task633B adds exact new registration; never changes strict legacy policy."""
from .common import *
from data_pipeline.experimental.task631b.guard import inventory,safe
CONTROLS={str((DOCS/name).relative_to(ROOT)) for name in ('extension_manifest.json','extension_manifest.sha256')}
PREFIXES=('docs/task73_remediation/v2/task633b/recovery_v2/','data_pipeline/data/v2/experiments/task633b/package_v2/','data_pipeline/experimental/task633b/recovery_v2/'); NEW_ARCHIVE='data_pipeline/data/v2/experiments/task633b/task633b_colab_v2.zip'

def verify(expected,exact=True):
    m=read(DOCS/'extension_manifest.json')
    if digest(m)!=expected or m['task633_researcher_pin']!=PRIOR_PIN or m['version']!='task633b-recovery-v2-extension-1' or m.get('parent_task633b_seal')!=PARENT_PIN:raise ContractError('Task633B manifest/pin mismatch')
    result=prior()
    for p,h in m['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('Task633B file drift: '+p)
    if exact and inventory(ROOT)!=set(m['files'])|CONTROLS:raise ContractError('unregistered path in checkout')
    result['task633b_manifest_consistency']='PASS';return result

def seal():
    result=prior();before=set(read(DOCS/'pre_task_snapshot.json')['files']);paths=inventory(ROOT)-CONTROLS
    if any(not p.startswith(PREFIXES) and p!=NEW_ARCHIVE for p in paths-before):raise ContractError('new path outside Task633B')
    m={'version':'task633b-recovery-v2-extension-1','task633_researcher_pin':PRIOR_PIN,'parent_task633b_seal':PARENT_PIN,'files':{p:sha(safe(ROOT,p)) for p in sorted(paths)},
       'prior_files':len(before),'new_bound_files':len(paths-before),'training_export_eligible':False,
       'authentication_scope':'Task633 literal researcher checksum verified; Task633B seal consistency is not independent signature/identity approval'}
    publish(DOCS/'extension_manifest.json',m);pin=digest(m);write(DOCS/'extension_manifest.sha256',(pin+'\n').encode())
    return {'digest':pin,'files':len(paths),'new_bound_files':m['new_bound_files'],'verification':verify(pin)}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256');p.add_argument('--seal',action='store_true');a=p.parse_args()
    print(canonical(seal() if a.seal else verify(a.expected_sha256)).decode())
