"""Versioned read-only compatibility. Never repairs or rebaselines historical mismatches."""
import argparse
import json
import re
from .common import *
from data_pipeline.experimental.task631b.guard import inventory, safe
from data_pipeline.experimental.task631.guard import frozen_check, BASELINE, GUARD

PRIOR = 'docs/task73_remediation/v2/task631b/extension_manifest.json'
PRIOR_PIN = '1be8d5af03eb26f2ad35a7cddd02f6be0ee71e165784b6cc6425e37a1c6a7669'
MANIFEST = 'docs/task73_remediation/v2/task632/extension_manifest.json'
CONTROL = {MANIFEST, 'docs/task73_remediation/v2/task632/extension_manifest.sha256'}
PREFIXES = ('docs/task73_remediation/v2/task632/', 'data_pipeline/data/v2/experiments/task632/',
            'data_pipeline/experimental/task632/')


def verify(root, manifest, expected, prior_pin=PRIOR_PIN):
    root = Path(root)
    if not re.fullmatch('[a-f0-9]{64}', expected or '') or digest(manifest) != expected:
        raise ContractError('Task632 manifest digest mismatch')
    if manifest.get('version') != 'task632-extension-1':
        raise ContractError('manifest version')
    old = manifest['historical_files']; new = manifest['new_files']
    if set(old) & set(new) or (set(old) | set(new)) & CONTROL:
        raise ContractError('ambiguous registration')
    if any(not p.startswith(PREFIXES) and p not in ('tests/test_task632.py','tests/test_task632_review.cjs') for p in new):
        raise ContractError('new path outside Task632 authorization')
    prior = strict_load(safe(root, PRIOR))
    if digest(prior) != prior_pin or manifest['prior_manifest_canonical_digest'] != prior_pin:
        raise ContractError('prior manifest tampered')
    if sha(safe(root, BASELINE)) != prior['baseline_manifest_sha256'] or sha(safe(root, GUARD)) != prior['legacy_guard_sha256']:
        raise ContractError('baseline manifest/guard tampered')
    prior_files = {**prior['historical_files'], **prior['new_files']}
    if not set(prior_files) <= set(old) or PRIOR not in old:
        raise ContractError('historical registration removed')
    errors = []
    for p,h in {**old, **new}.items():
        if not re.fullmatch('[a-f0-9]{64}', h):
            raise ContractError('invalid registered hash')
        actual = sha(safe(root,p))
        if actual != h:
            errors.append({'path':p,'code':'registered_hash_mismatch','expected':h,'actual':actual})
    # Observed pre-task checkout bytes are additional bindings, NOT a new historical truth.
    for p,h in prior_files.items():
        actual = sha(safe(root,p))
        if actual != h:
            errors.append({'path':p,'code':'prior_seal_hash_mismatch','expected':h,'actual':actual})
    paths = inventory(root)
    unknown = sorted(paths-set(old)-set(new)-CONTROL)
    missing = sorted((set(old)|set(new))-paths)
    legacy = frozen_check(root)
    allowed = prior['legacy_exact_extensions']
    if set(allowed) != {p for p in prior['historical_files'] if p.startswith('docs/research_alignment/')} or any(prior_files[p] != h for p,h in allowed.items()):
        raise ContractError('legacy extension authorization differs')
    unresolved = [v for v in legacy['violations'] if not (v['code']=='unmanifested_protected_path' and v.get('path') in allowed)]
    # Explicitly recompute baseline byte verification independently of namespace compatibility.
    baseline = strict_load(safe(root, BASELINE))
    byte_ok = sum(sha(safe(root,r['path'])) == r['sha256'] and (root/r['path']).stat().st_size == r['size_bytes'] for r in baseline['artifacts'])
    ok = not errors and not unknown and not missing and not unresolved
    return {'extended_status':'PASS' if ok else 'FAIL', 'hash_mismatches':errors,
            'historical_files_checked':len(old), 'new_files_checked':len(new),
            'baseline_matches':byte_ok,'baseline_expected':len(baseline['artifacts']),
            'strict_legacy_status':legacy['status'],'strict_legacy_exit_code':legacy['exit_code'],
            'strict_legacy_violations':legacy['violations'],'unresolved_legacy_violations':unresolved,
            'unexpected_paths':unknown,'missing_paths':missing,'legacy_exact_extension_count':len(allowed),
            'external_artifacts':'EXTERNAL_UNVERIFIED','training_export_eligible':False,
            'expected_digest_authentication':'CALLER_PIN_REQUIRED_SEPARATELY; no authentication inferred from sidecar'}


def require_integrity(expected):
    result = verify(ROOT, strict_load(safe(ROOT,MANIFEST)), expected)
    if result['extended_status'] != 'PASS':
        raise ContractError('integrity preflight blocked: '+json.dumps(result,ensure_ascii=False))
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--expected-sha256',required=True)
    a=p.parse_args()
    try:
        result=verify(ROOT,strict_load(safe(ROOT,MANIFEST)),a.expected_sha256)
    except (OSError,ValueError,KeyError,TypeError) as e:
        result={'extended_status':'FAIL','error':str(e)}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result['extended_status']=='PASS' else 1)

if __name__=='__main__':main()
