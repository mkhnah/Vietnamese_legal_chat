"""Exact append-only import seal; parent strict guards and training authority are unchanged."""
import re
from .common import *
MANIFEST=DOCS/'extension_manifest.json';SIDECAR=DOCS/'extension_manifest.sha256'
CONTROLS={str(p.relative_to(ROOT)) for p in (MANIFEST,SIDECAR)}
PREFIXES=tuple(str(p.relative_to(ROOT))+'/' for p in (DOCS,DATA,CODE))
def verify(expected):
    m=read(MANIFEST)
    if not isinstance(expected,str) or not re.fullmatch('[a-f0-9]{64}',expected) or digest(m)!=expected or m['version']!='task634-adjudication-extension-1' or m['parent_digest']!=PARENT_PIN or m['receipt_sha256']!=RECEIPT_PIN or m['training_export_eligible'] is not False or m['authenticated_approval'] is not False:raise ContractError('adjudication seal identity/authority')
    preservation=prior();old=read(DOCS/'pre_task_snapshot.json')['files'];new=m['extension_files']
    if m['historical_files']!=old or set(old)&set(new) or any(not p.startswith(PREFIXES) for p in new) or (set(old)|set(new))&CONTROLS:raise ContractError('adjudication exact registration scope')
    for p,h in {**old,**new}.items():
        if sha(safe(ROOT,p))!=h:raise ContractError('adjudication registered bytes changed '+p)
    if inventory(ROOT)!=set(old)|set(new)|CONTROLS:raise ContractError('adjudication unknown/missing path')
    return {'status':'PASS_EXACT_ADJUDICATION_IMPORT_CONSISTENCY','files':len(old)+len(new),'preservation':preservation,'authenticated_approval':False,'training_export_eligible':False}
def seal():
    prior();old=read(DOCS/'pre_task_snapshot.json')['files'];new=inventory(ROOT)-set(old)-CONTROLS
    if any(not p.startswith(PREFIXES) for p in new):raise ContractError('extension outside adjudication namespace')
    m={'version':'task634-adjudication-extension-1','parent_digest':PARENT_PIN,'receipt_sha256':RECEIPT_PIN,'historical_files':old,'extension_files':{p:sha(safe(ROOT,p)) for p in sorted(new)},'authenticated_approval':False,'training_export_eligible':False,'scope':'Byte-preserved actual receipt plus separate explicit user chat confirmation;8 rubric cells resolved in derived view; no automatic semantic resolution or training approval'}
    publish(MANIFEST,m);write(SIDECAR,(digest(m)+'\n').encode());return verify(digest(m))|{'digest':digest(m)}
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256');p.add_argument('--seal',action='store_true');a=p.parse_args();print(canonical(seal() if a.seal else verify(a.expected_sha256)).decode())
