"""Exact append seal; no wildcard allowlist extension or semantic approval."""
import re
from .common import *
MANIFEST=DOCS/'extension_manifest.json';SIDECAR=DOCS/'extension_manifest.sha256'
CONTROLS={str(p.relative_to(ROOT)) for p in (MANIFEST,SIDECAR)}
PREFIXES=tuple(str(p.relative_to(ROOT))+'/' for p in (DOCS,DATA,CODE))
def verify(expected):
    m=read(MANIFEST)
    if not isinstance(expected,str) or not re.fullmatch('[a-f0-9]{64}',expected) or digest(m)!=expected or m['version']!='task634b-quality-extension-1' or m['parent_digest']!=PARENT_PIN or m['training_export_eligible'] is not False or m['authenticated_approval'] is not False:raise ContractError('Task634B quality seal identity/authority')
    preserved=prior();old=read(DOCS/'pre_task_snapshot.json')['files'];new=m['extension_files']
    if m['historical_files']!=old or set(old)&set(new) or any(not p.startswith(PREFIXES) for p in new) or (set(old)|set(new))&CONTROLS:raise ContractError('Task634B quality exact registration scope')
    for p,h in {**old,**new}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('registered bytes changed '+p)
    if inventory(ROOT)!=set(old)|set(new)|CONTROLS:raise ContractError('unknown/missing protected path')
    return {'status':'PASS_EXACT_TASK634B_CONSISTENCY','files':len(old)+len(new),'preservation':preserved,'authenticated_approval':False,'training_export_eligible':False}
def seal():
    prior();old=read(DOCS/'pre_task_snapshot.json')['files'];new=inventory(ROOT)-set(old)-CONTROLS
    if any(not p.startswith(PREFIXES) for p in new):raise ContractError('outside Task634B quality namespace')
    m={'version':'task634b-quality-extension-1','parent_digest':PARENT_PIN,'historical_files':old,'extension_files':{p:sha(safe(ROOT,p)) for p in sorted(new)},'authenticated_approval':False,'training_export_eligible':False,
       'scope':'Per-item AI semantic audit and optional registered proposals; no actual benchmark review/freeze, Gold release, GPU backward or training approval'}
    publish(MANIFEST,m);write(SIDECAR,(digest(m)+'\n').encode());return verify(digest(m))|{'digest':digest(m)}
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256');p.add_argument('--seal',action='store_true');a=p.parse_args();print(canonical(seal() if a.seal else verify(a.expected_sha256)).decode())
