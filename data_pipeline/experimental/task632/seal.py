"""Publish exact Task632 consistency seal; historical drift stays a failing binding."""
from .common import *
from .guard import PRIOR,PRIOR_PIN,MANIFEST,CONTROL,PREFIXES
from data_pipeline.experimental.task631b.guard import inventory


def seal():
    observed=read(DOCS/'pre_task_snapshot.json')['files']
    prior=strict_load(ROOT/PRIOR)
    if digest(prior)!=PRIOR_PIN:raise ContractError('prior manifest changed')
    historical={**observed,**prior['historical_files'],**prior['new_files']}
    current=inventory(ROOT);new=sorted(current-set(observed)-CONTROL)
    if any(not p.startswith(PREFIXES) and p not in ('tests/test_task632.py','tests/test_task632_review.cjs') for p in new):
        raise ContractError('unexpected new namespace cannot be sealed')
    manifest={'version':'task632-extension-1','prior_manifest_canonical_digest':PRIOR_PIN,
              'historical_files':historical,'new_files':{p:sha(ROOT/p) for p in new},
              'snapshot_sha256':sha(DOCS/'pre_task_snapshot.json'),
              'authentication':'CONSISTENCY_ONLY; researcher has not supplied independent expected digest',
              'policy':'prior historical expected bytes take precedence over observed checkout; no drift is authorized',
              'training_export_eligible':False}
    publish(ROOT/MANIFEST,manifest)
    write_bytes(DOCS/'extension_manifest.sha256',(digest(manifest)+'\n').encode())
    return digest(manifest)

if __name__=='__main__':print(seal())
