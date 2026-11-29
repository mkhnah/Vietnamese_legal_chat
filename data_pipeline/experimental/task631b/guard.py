"""Explicit extended verification CLI; frozen legacy CLI and trust policy remain untouched.

The caller must supply the independently selected SHA256 of the extension manifest.
A co-located digest is a convenience, not an authenticated trust root.
"""
import argparse,os,re
from pathlib import Path,PurePosixPath
from data_pipeline.experimental.task631.guard import frozen_check,BASELINE,GUARD
from .runtime import ROOT,DOCS,ContractError,read,sha,digest
from .review_import import strict_load

CONTROL={'docs/task73_remediation/v2/task631b/extension_manifest.json','docs/task73_remediation/v2/task631b/extension_manifest.sha256'}

def safe(root,path):
    if not isinstance(path,str) or not path or '\\' in path or ':' in path or '\0' in path or any(x in ('','.','..') for x in path.split('/')) or PurePosixPath(path).is_absolute():raise ContractError('unsafe registered path')
    p=root
    for part in path.split('/'):
        p=p/part
        if p.is_symlink():raise ContractError('registered symlink')
    if not p.resolve().is_relative_to(root.resolve()) or not p.is_file():raise ContractError('missing/escaped registered file')
    return p

def inventory(root):
    found=set()
    for base,dirs,files in os.walk(root,followlinks=False):
        dirs[:]=[d for d in dirs if d not in ('.git','.venv','venv','node_modules','__pycache__','.pytest_cache','.agents','.codex','.aws')]
        for d in list(dirs):
            if (Path(base)/d).is_symlink():found.add(str((Path(base)/d).relative_to(root)));dirs.remove(d)
        for name in files:
            if name.startswith('.env') or name.endswith('.env') or name=='.DS_Store':continue
            found.add(str((Path(base)/name).relative_to(root)))
    return found

def verify(root,manifest,expected):
    if not re.fullmatch('[a-f0-9]{64}',expected) or digest(manifest)!=expected:raise ContractError('extension manifest tampered/untrusted digest')
    if manifest.get('version')!='task631b-extension-1':raise ContractError('extension version')
    if sha(safe(root,BASELINE))!=manifest['baseline_manifest_sha256'] or sha(safe(root,GUARD))!=manifest['legacy_guard_sha256']:raise ContractError('baseline/guard tampering')
    historical=manifest['historical_files'];new=manifest['new_files']
    if set(historical)&set(new) or set(new)&CONTROL:raise ContractError('ambiguous registration')
    prefixes=('docs/task73_remediation/v2/task631b/','data_pipeline/data/v2/experiments/task631b/','data_pipeline/experimental/task631b/')
    if any(not p.startswith(prefixes) and p!='tests/test_task631b.py' for p in new):raise ContractError('new registration outside Task631B authorization')
    for path,h in {**historical,**new}.items():
        if not re.fullmatch('[a-f0-9]{64}',h) or sha(safe(root,path))!=h:raise ContractError('registered file modified: '+path)
    unexpected=sorted(inventory(root)-set(historical)-set(new)-CONTROL)
    missing=sorted((set(historical)|set(new))-inventory(root))
    legacy=frozen_check(root)
    authorized=manifest['legacy_exact_extensions']
    if set(authorized)!={p for p in historical if p.startswith('docs/research_alignment/')} or any(historical[p]!=h for p,h in authorized.items()):raise ContractError('extension authorization differs')
    violations=[v for v in legacy['violations'] if not(v['code']=='unmanifested_protected_path' and v.get('path') in authorized)]
    passed=not unexpected and not missing and not violations
    return {'extended_status':'PASS' if passed else 'FAIL','strict_legacy_status':legacy['status'],'strict_legacy_exit_code':legacy['exit_code'],'historical_files_checked':len(historical),'new_files_checked':len(new),'baseline_files_hashed':legacy['files_hashed'],'unexpected_paths':unexpected,'missing_paths':missing,'unresolved_legacy_violations':violations,'original_guard_modified':False,'external_artifacts':'EXTERNAL_UNVERIFIED','training_export_eligible':False}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',type=Path,default=DOCS/'extension_manifest.json');p.add_argument('--expected-sha256',required=True);a=p.parse_args()
    try:
        safe(ROOT,str(a.manifest.absolute().relative_to(ROOT)))
        r=verify(ROOT,strict_load(a.manifest),a.expected_sha256)
    except (ContractError,OSError,KeyError,TypeError,ValueError) as e:r={'extended_status':'FAIL','error':str(e)}
    import json
    print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r['extended_status']=='PASS' else 1)
if __name__=='__main__':main()
