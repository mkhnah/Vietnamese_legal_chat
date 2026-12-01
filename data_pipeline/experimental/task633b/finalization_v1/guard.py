"""Exact appended finalization inventory; no changes to any prior guard or trust root."""
from .common import *
MANIFEST=DOCS/'supplemental_manifest.json';SIDECAR=DOCS/'supplemental_manifest.sha256'
CONTROLS={str(p.relative_to(ROOT)) for p in (MANIFEST,SIDECAR)}
PREFIXES=tuple(str(p.relative_to(ROOT))+'/' for p in (DOCS,DATA,CODE))

def verify(expected):
    m=read(MANIFEST)
    if digest(m)!=expected or m['version']!='task633b-finalization-1' or m['parent_recovery_seal']!=PARENT_PIN or m['researcher_result_archive_sha256']!=RESULT_PIN or m['researcher_startup_archive_sha256']!=STARTUP_PIN:raise ContractError('finalization manifest/pin mismatch')
    preservation=prior()
    for p,h in m['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('sealed file drift: '+p)
    if inventory(ROOT)!=set(m['files'])|CONTROLS:raise ContractError('unregistered path in finalization checkout')
    return {'status':'PASS_EXACT_FINALIZATION_CONSISTENCY','files':len(m['files']),'prior':preservation,
       'provenance':'researcher-provided archive/package/seal checksums verified; identity/signature and remote hardware attestation not inferred','training_export_eligible':False}

def seal():
    preservation=prior();before=set(read(DOCS/'pre_task_snapshot.json')['files']);paths=inventory(ROOT)-CONTROLS
    if any(not p.startswith(PREFIXES) for p in paths-before):raise ContractError('new paths outside authorized finalization namespace')
    m={'version':'task633b-finalization-1','parent_recovery_seal':PARENT_PIN,'researcher_result_archive_sha256':RESULT_PIN,'researcher_startup_archive_sha256':STARTUP_PIN,
      'package_manifest_digest':PACKAGE_PIN,'prior_files':len(before),'new_bound_files':len(paths-before),'files':{p:sha(safe(ROOT,p)) for p in sorted(paths)},
      'artifact_scope':'raw actual result/startup copies, verified derived technical audit, one pending blind pilot workspace, readiness plans, code/tests/logs',
      'training_export_eligible':False,'human_generation_reviews':0,'authentication_scope':'literal researcher checksum anchors, no identity/signature or independent hardware attestation'}
    publish(MANIFEST,m);write(SIDECAR,(digest(m)+'\n').encode());return {'digest':digest(m),'verification':verify(digest(m))}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256');p.add_argument('--seal',action='store_true');a=p.parse_args()
    print(canonical(seal() if a.seal else verify(a.expected_sha256)).decode())
