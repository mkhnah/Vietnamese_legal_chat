from .common import *
MANIFEST=DOCS/'supplemental_manifest.json';SIDECAR=DOCS/'supplemental_manifest.sha256'
CONTROLS={str(p.relative_to(ROOT)) for p in (MANIFEST,SIDECAR)}
PREFIXES=tuple(str(p.relative_to(ROOT))+'/' for p in (DOCS,DATA,CODE))

def verify(expected):
    m=read(MANIFEST)
    if digest(m)!=expected or m['version']!='task633b-human-review-1' or m['parent_finalization_seal']!=PARENT_PIN or m['review_source_sha256_observed_at_intake']!=REVIEW_PIN:raise ContractError('human review seal mismatch')
    preservation=prior()
    for p,h in m['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('sealed file drift: '+p)
    if inventory(ROOT)!=set(m['files'])|CONTROLS:raise ContractError('unregistered path in human review checkout')
    return {'status':'PASS_EXACT_HUMAN_REVIEW_CONSISTENCY','files':len(m['files']),'preservation':preservation,'training_export_eligible':False,'authentication':'NOT_PROMOTED'}

def seal():
    preservation=prior();before=set(read(DOCS/'pre_task_snapshot.json')['files']);paths=inventory(ROOT)-CONTROLS
    if any(not p.startswith(PREFIXES) for p in paths-before):raise ContractError('new paths outside human review namespace')
    m={'version':'task633b-human-review-1','parent_finalization_seal':PARENT_PIN,'review_source_sha256_observed_at_intake':REVIEW_PIN,
       'files':{p:sha(safe(ROOT,p)) for p in sorted(paths)},'prior_files':len(before),'new_bound_files':len(paths-before),
       'submitted_saved_context_reviews':24,'decisions':{'ACCEPT':4,'NEEDS_CORRECTION':20},'unadjudicated_identical_content_rating_groups':2,
       'training_export_eligible':False,'authenticated_approval':False,'scope':'preserved raw review, exact output/context binding, descriptive submitted scores and unadjudicated discrepancy notes; not Gold/training release'}
    publish(MANIFEST,m);write(SIDECAR,(digest(m)+'\n').encode());return {'digest':digest(m),'verification':verify(digest(m))}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--expected-sha256');p.add_argument('--seal',action='store_true');a=p.parse_args()
    print(canonical(seal() if a.seal else verify(a.expected_sha256)).decode())
