"""Independent exact extension registration; never patches or disables the frozen guard."""
import importlib.util
from .core import ROOT,ContractError,read,file_hash,digest

BASELINE='docs/task73_remediation/v1_baseline/baseline_manifest.json'
GUARD='llm_finetuning_serving/tools/verify_v1_baseline.py'

def frozen_check(root=ROOT):
    spec=importlib.util.spec_from_file_location('task631_frozen_guard',root/GUARD)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module.verify_baseline(root,read(root/BASELINE))

def verify_extension(root,registration,expected_registration_hash):
    """Only the exact previously authorized research_alignment files may be classified as extensions.

    Returns both statuses: frozen CLI stays VIOLATIONS. This is not a changed baseline guard.
    """
    if digest(registration)!=expected_registration_hash:raise ContractError('untrusted registration digest')
    if registration['version']!='task631-exact-extension-1':raise ContractError('registration version')
    if file_hash(root/BASELINE)!=registration['baseline_manifest_sha256'] or file_hash(root/GUARD)!=registration['guard_sha256']:
        raise ContractError('historical guard/manifest changed')
    allowed=registration['exact_files']
    if not allowed or any(not p.startswith('docs/research_alignment/') or '*' in p or '..' in p.split('/') for p in allowed):
        raise ContractError('extension outside exact authorized namespace')
    for p,h in allowed.items():
        target=root/p
        if any(x.is_symlink() for x in [target,*target.parents]) or not target.is_file() or file_hash(target)!=h:
            raise ContractError('extension missing/changed/symlink: '+p)
    report=frozen_check(root)
    unexpected=[e for e in report['violations'] if not (e['code']=='unmanifested_protected_path' and e.get('path') in allowed)]
    return {'historical_byte_integrity':not any(e['code']!='unmanifested_protected_path' for e in report['violations']),
            'registered_extension_valid':not unexpected,'unexpected_violations':unexpected,
            'strict_original_status':report['status'],'strict_original_compatible':report['exit_code']==0,
            'original_guard_semantics_changed':False,'baseline_files_hashed':report['files_hashed']}
