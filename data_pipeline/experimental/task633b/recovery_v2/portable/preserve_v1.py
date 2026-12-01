"""Read-only forensic copy of original startup/state files; never invent missing logs."""
import argparse,datetime,zipfile,hashlib,json
from pathlib import Path
from .core import canonical,sha,IntegrityError

def preserve(state,destination):
    state=Path(state);destination=Path(destination)
    if destination.exists():raise IntegrityError('fresh log export filename required')
    if state.is_symlink():raise IntegrityError('symlink state forbidden')
    blobs={}
    if state.exists():
        for p in sorted(state.rglob('*')):
            if p.is_symlink():raise IntegrityError('symlink in original state')
            if p.is_file():blobs['original_state/'+str(p.relative_to(state))]=p.read_bytes()
    manifest={'version':'task633b-v1-startup-preservation-1','source_state':str(state),'source_exists':state.exists(),
       'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
       'files':{n:hashlib.sha256(raw).hexdigest() for n,raw in blobs.items()},
       'startup_failure_files':sum(n.startswith('original_state/startup_failures/') for n in blobs),
       'scope':'Exact existing bytes only. Past notebook stdout/stderr not written to state cannot be recovered here; download original notebook with outputs separately. No generation or approval inferred.'}
    blobs['preservation_manifest.json']=canonical(manifest)+b'\n'
    blobs['checksums.sha256']=''.join(hashlib.sha256(v).hexdigest()+'  '+n+'\n' for n,v in sorted(blobs.items())).encode()
    destination.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(destination,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for n,raw in blobs.items():z.writestr(n,raw)
    return {'archive':str(destination),'sha256':sha(destination),'preserved_files':len(manifest['files']),
       'startup_failure_files':manifest['startup_failure_files'],'source_exists':state.exists()}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--state',required=True);p.add_argument('--output',required=True);a=p.parse_args()
    print(canonical(preserve(a.state,a.output)).decode())
