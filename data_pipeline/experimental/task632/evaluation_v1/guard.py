"""Exact input and fresh-output plan, chained to the immutable Task632 A/B seal."""
from data_pipeline.experimental.task632.common import *
from data_pipeline.experimental.task631b.guard import safe,inventory
from data_pipeline.experimental.task631.guard import frozen_check

PRIOR='docs/task73_remediation/v2/task632/extension_manifest.json'
PIN='00beee97d3b86c9ef6256348849d60c31ecd65806e77bbddc23100f7b163e1e9'
PLAN=DOCS/'evaluation_v1/execution_plan.json'
CONTROLS={str(PLAN.relative_to(ROOT)),str(PLAN.with_suffix('.sha256').relative_to(ROOT))}


def verify(plan, expected, fresh=False):
    if digest(plan)!=expected:raise ContractError('execution plan tampered')
    prior=strict_load(safe(ROOT,PRIOR))
    if digest(prior)!=PIN:raise ContractError('prior Task632 seal changed')
    bound={**prior['historical_files'],**prior['new_files']}
    if not set(bound)<=set(plan['files']) or any(plan['files'][p]!=h for p,h in bound.items()):
        raise ContractError('prior binding removed/rebaselined')
    for p,h in plan['files'].items():
        if sha(safe(ROOT,p))!=h:raise ContractError('input changed: '+p)
    outputs=plan['planned_outputs']
    if len(outputs)!=len(set(outputs)) or set(outputs)&set(plan['files']):raise ContractError('ambiguous output plan')
    for p in outputs:
        if '..' in p.split('/') or p.startswith('/') or '\\' in p or not p.startswith(('docs/task73_remediation/v2/task632/evaluation_v1/','data_pipeline/data/v2/experiments/task632/evaluation_v1/')):
            raise ContractError('unsafe output plan')
        q=ROOT/p
        if any(x.is_symlink() for x in [q,*q.parents]):raise ContractError('output symlink')
        if fresh and q.exists():raise ContractError('planned output already exists')
    unexpected=inventory(ROOT)-set(plan['files'])-set(outputs)-CONTROLS
    if unexpected:raise ContractError('unregistered paths: '+str(sorted(unexpected)))
    # Reuse the unchanged legacy policy and exact alignment registration.
    old=read(ROOT/'docs/task73_remediation/v2/task631b/extension_manifest.json')
    legacy=frozen_check(ROOT);allowed=old['legacy_exact_extensions']
    other=[v for v in legacy['violations'] if not(v['code']=='unmanifested_protected_path' and v.get('path') in allowed)]
    if other:raise ContractError('unresolved legacy violations')
    if any(sha(safe(ROOT,p))!=h for p,h in allowed.items()):raise ContractError('alignment hash changed')
    return {'status':'PASS_CONSISTENCY','input_files_checked':len(plan['files']),'exact_planned_outputs':len(outputs),
            'strict_legacy_exit_code':legacy['exit_code'],'baseline_files_hashed':legacy['files_hashed'],
            'authentication':'NOT_INDEPENDENTLY_AUTHENTICATED; caller pin from prior session, not researcher-supplied trust anchor',
            'training_export_eligible':False}
