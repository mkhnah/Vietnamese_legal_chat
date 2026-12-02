"""Standalone code-package verifier; partial package never authorizes training."""
import json,hashlib,sys,platform,importlib.metadata
from pathlib import Path
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def file_sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def verify(root,expected):
    root=Path(root).resolve();m=json.loads((root/'package_manifest.json').read_text())
    if digest(m)!=expected or m.get('approved_training_payloads')!=0:raise ValueError('readiness package pin/authority')
    found=set()
    for p in root.rglob('*'):
        if p.is_symlink():raise ValueError('package symlink')
        if p.is_file():found.add(str(p.relative_to(root)))
    if found!=set(m['files'])|{'package_manifest.json'}:raise ValueError('exact readiness package inventory')
    for p,h in m['files'].items():
        pp=Path(p)
        if pp.is_absolute() or '..' in pp.parts or file_sha(root/p)!=h:raise ValueError('package path/hash')
    return {'status':'PASS_CODE_ONLY_PACKAGE_INTEGRITY','files':len(m['files']),'approved_training_payloads':0,'backward_status':'NOT_RUN','training_status':'BLOCKED'}
def runtime(model_path):
    expected='f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad'
    p=Path(model_path)/'model.safetensors'
    model={'exists':p.is_file(),'sha256':file_sha(p) if p.is_file() else None};model['exact_weights']=model['sha256']==expected
    pkgs={}
    for n in ['torch','transformers','accelerate','bitsandbytes','peft','datasets']:
        try:pkgs[n]=importlib.metadata.version(n)
        except importlib.metadata.PackageNotFoundError:pkgs[n]=None
    try:
        import torch
        gpu={'cuda_available':torch.cuda.is_available(),'device':torch.cuda.get_device_name(0) if torch.cuda.is_available() else None}
    except ImportError:gpu={'cuda_available':False,'device':None}
    return {'python':platform.python_version(),'packages':pkgs,'model':model,'gpu':gpu,'training_payloads':0,'backward_executed':False,'training_executed':False,'next':'Exact full repository plus signed migration approval, reviewed protection freeze, semantic Gold release and approved serialized splits are mandatory before notebook stage6/8.'}
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--package-root',required=True);p.add_argument('--expected-manifest',required=True);p.add_argument('--model-path',default='/content/task633b_exact_model');a=p.parse_args();print(json.dumps({'package':verify(a.package_root,a.expected_manifest),'runtime':runtime(a.model_path)},ensure_ascii=False,indent=2))
