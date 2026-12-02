"""Exact extension registration. This is consistency, never semantic/training authority."""
from .common import *
import re
MANIFEST=DOCS/'extension_manifest.json';SIDECAR=DOCS/'extension_manifest.sha256'
CONTROLS={str(p.relative_to(ROOT)) for p in (MANIFEST,SIDECAR)}
PREFIXES=tuple(str(p.relative_to(ROOT))+'/' for p in (DOCS,DATA,CODE))
def validate_registration(root,m,expected,observed):
    if not isinstance(expected,str) or not re.fullmatch('[a-f0-9]{64}',expected) or digest(m)!=expected:raise ContractError('independent expected manifest digest mismatch')
    if m.get('version')!='task634-extension-1' or m.get('parent_digest')!=PARENT_PIN or m.get('training_export_eligible') is not False or m.get('authenticated_approval') is not False:raise ContractError('registration authority/version mismatch')
    old=m['historical_files'];new=m['extension_files']
    if set(old)&set(new) or any(not p.startswith(PREFIXES) for p in new):raise ContractError('registration scope/overlap')
    allfiles={**old,**new}
    if set(allfiles)&CONTROLS or observed!=set(allfiles)|CONTROLS:raise ContractError('exact inventory differs')
    for p,h in allfiles.items():
        if not re.fullmatch('[a-f0-9]{64}',h) or sha(safe(root,p))!=h:raise ContractError('registered bytes changed '+p)
    return {'status':'PASS_EXACT_EXTENSION_CONSISTENCY','files':len(allfiles),'training_export_eligible':False,'authentication':'NOT_PROMOTED'}
def verify(expected):
    m=read(MANIFEST);r=validate_registration(ROOT,m,expected,inventory(ROOT));r['preservation']=prior()
    if m['historical_files']!=read(DOCS/'pre_task_snapshot.json')['files']:raise ContractError('historical snapshot replaced')
    return r
def seal():
    prior();old=read(DOCS/'pre_task_snapshot.json')['files'];new=inventory(ROOT)-set(old)-CONTROLS
    if any(not p.startswith(PREFIXES) for p in new):raise ContractError('unauthorized extension path')
    m={'version':'task634-extension-1','parent_digest':PARENT_PIN,'historical_files':old,'extension_files':{p:sha(safe(ROOT,p)) for p in sorted(new)},'authenticated_approval':False,'training_export_eligible':False,'scope':'Explicit versioned consistency registration; original strict training/Gold callers unchanged'}
    publish(MANIFEST,m);write(SIDECAR,(digest(m)+'\n').encode());return verify(digest(m))|{'digest':digest(m)}
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256');p.add_argument('--seal',action='store_true');a=p.parse_args();print(canonical(seal() if a.seal else verify(a.expected_sha256)).decode())
