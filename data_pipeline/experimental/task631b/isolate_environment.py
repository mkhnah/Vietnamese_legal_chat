"""Expose only the dependency closure of cached packages in a task-local venv.

Run once using the original Anaconda interpreter; does not modify cached packages.
"""
import importlib.metadata as md,json,sys
from pathlib import Path
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name
ROOT=Path(__file__).resolve().parents[3]
VENV=ROOT/'.venv/task631b'
SITE=VENV/'lib/python3.13/site-packages'
BASE=Path('/opt/anaconda3/lib/python3.13/site-packages')

def isolate():
    import subprocess
    # Collect metadata as visible in the combined env before disabling inheritance.
    program='''import importlib.metadata as m,json;print(json.dumps({d.metadata['Name']:{'version':d.version,'path':str(d._path),'requirements':d.requires or [],'files':[str(f) for f in (d.files or [])]} for d in m.distributions()}))'''
    # The global view is enough for cached dependencies; task-local installed packages take precedence.
    env={canonicalize_name(n):v for n,v in json.loads(subprocess.check_output([str(VENV/'bin/python'),'-c',program],text=True)).items()}
    for p in SITE.glob('*.dist-info'):
        d=md.PathDistribution(p);env[canonicalize_name(d.metadata['Name'])]={'version':d.version,'path':str(p),'requirements':d.requires or [],'files':[str(f) for f in d.files or []]}
    roots=['torch','transformers','sentence-transformers','pyvi','numpy','qdrant-client','rank-bm25','portalocker','pytest','pydantic-settings','python-dotenv']
    seen=set();todo=[(n,set()) for n in roots];selected={}
    while todo:
        n,extras=todo.pop();n=canonicalize_name(n);key=(n,tuple(sorted(extras)))
        if key in seen:continue
        seen.add(key)
        if n not in env:raise RuntimeError('missing cached dependency '+n)
        d=env[n];selected[n]=d
        for raw in d['requirements']:
            r=Requirement(raw)
            if r.marker and not any(r.marker.evaluate({'extra':x}) for x in extras|{''}):continue
            todo.append((r.name,set(r.extras)))
    linked=[]
    for n,d in selected.items():
        metadata=Path(d['path'])
        if metadata.parent!=BASE:continue
        names={metadata.name}
        for f in d['files']:
            part=Path(f).parts[0]
            if part not in ('.','..') and (BASE/part).exists():names.add(part)
        for part in names:
            dest=SITE/part;src=BASE/part
            if not dest.exists():dest.symlink_to(src,target_is_directory=src.is_dir());linked.append(part)
    cfg=VENV/'pyvenv.cfg';cfg.write_text(cfg.read_text().replace('include-system-site-packages = true','include-system-site-packages = false'))
    report={'method':'task-local venv with selective read-only symlinks to cached dependency closure; system-site-packages disabled','base_python':sys.executable,'packages':{n:{'version':d['version'],'cached_metadata':d['path']} for n,d in sorted(selected.items())},'linked_entries':sorted(linked),'global_environment_modified':False}
    (ROOT/'docs/task73_remediation/v2/task631b/environment_reuse.json').write_text(json.dumps(report,indent=2)+'\n')
    print('selected',len(selected),'linked',len(linked))
if __name__=='__main__':isolate()
