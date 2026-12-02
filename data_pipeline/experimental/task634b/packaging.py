"""Deterministic code-only portable recovery package, no candidate training payload."""
import json,zipfile,io,hashlib,ast,importlib.util
from .common import *
def build_notebook():
    n=read(ROOT/'docs/task73_remediation/v2/task634/QLORA_V2_T4.ipynb')
    n['cells'][0]['source']=['# Task634B — QLoRA v2, 13 stages\n','Unexecuted; no training payload is supplied. This code-only package is not a full approved repository. Reuse the verified Task633B venv/model; stage6 requires independent migration authorization AND unchanged semantic Gold approval AND reviewed benchmark protection. No original guard is waived.\n']
    auth="from data_pipeline.experimental.task634b.migration import load_authorization\na=load_authorization({AUTH_PATH!r},{RESEARCHER_KEY_PIN!r},{TASK634B_PIN!r},semantic_registry_path={SEMANTIC_REGISTRY_PATH!r},semantic_registry_sha256={SEMANTIC_REGISTRY_PIN!r})\n".replace('\n','\\n')
    for i,cell in enumerate(n['cells'][1:],1):
        s=''.join(cell['source']).replace('task634.training','task634b.training_v1').replace('task634.common','task634b.common').replace("VENV=Path('/content/task634_venv')","VENV=Path('/content/task633b_venv')").replace('task634_attempt_','task634b_attempt_')
        s=s.replace("TASK634_PIN=''", "TASK634B_PIN=''")
        if i==1:s += "\nAUTH_PATH='/content/task634b_migration_authorization.json'; RESEARCHER_KEY_PIN='' # independently retained Ed25519 key SHA256; no private key is requested\nSEMANTIC_REGISTRY_PATH=None; SEMANTIC_REGISTRY_PIN=None # existing ReviewAuthority registry pin; migration approval alone never approves Gold\n"
        if i==3:s=s.replace('TASK634_PIN','TASK634B_PIN').replace('task634.guard','task634b.guard')
        if i in [6,7,8,9]:
            s=s.replace('from data_pipeline.experimental.task634b.training_v1 import',auth+'from data_pipeline.experimental.task634b.training_v1 import')
            s=s.replace('tokenizer(PACKAGE))','tokenizer(PACKAGE),migration_approval=a)').replace("mode='smoke')","mode='smoke',migration_approval=a)").replace('resume={RESUME_CHECKPOINT!r})','resume={RESUME_CHECKPOINT!r},migration_approval=a)')
        if i==6:s=s.replace('# Current checkout: strict baseline fails for16 alignment paths; this is expected BLOCKED, never waive it.','# Old strict CLI still rejects16 paths. New consumer needs independently signed exact migration authorization; semantic approval is a separate gate.')
        if i==2:s=s.replace('Existing Task633B venv remains unchanged.','Reuse existing Task633B venv without reinstall when pins already match. ALLOW_ENV_SETUP is false; missing PEFT/datasets is a real runtime blocker.')
        cell.update(source=s.splitlines(keepends=True),execution_count=None,outputs=[])
        compile(s,f'QLORA_V2_T4.ipynb:cell{i}','exec')
    write(DOCS/'QLORA_V2_T4_v2.ipynb',(json.dumps(n,ensure_ascii=False,indent=1)+'\n').encode())
def package():
    build_notebook();files={}
    # Static import closure of execution/validation only. Never ship authoring code
    # containing benchmark questions, review fixtures or research serialization data.
    queue=['data_pipeline.experimental.task634b.training_v1','data_pipeline.experimental.task634b.guard','data_pipeline.experimental.task634b.release','data_pipeline.experimental.task634b.migration','data_pipeline.experimental.task634.evaluation'];seen=set()
    while queue:
        module=queue.pop()
        if module in seen:continue
        seen.add(module);base=ROOT.joinpath(*module.split('.'));p=base.with_suffix('.py')
        if not p.is_file():p=base/'__init__.py'
        if not p.is_file():continue
        if p.is_symlink():raise ContractError('code dependency symlink')
        files['repository_code/'+str(p.relative_to(ROOT))]=p.read_bytes();tree=ast.parse(p.read_text());package_name=module if p.name=='__init__.py' else module.rsplit('.',1)[0]
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):queue += [a.name for a in node.names if a.name.startswith(('data_pipeline','llm_finetuning_serving'))]
            if isinstance(node,ast.ImportFrom):
                name=importlib.util.resolve_name('.'*node.level+(node.module or ''),package_name) if node.level else node.module
                if name and name.startswith(('data_pipeline','llm_finetuning_serving')):queue.append(name);queue += [name+'.'+a.name for a in node.names if a.name!='*']
        for parent in p.relative_to(ROOT).parents:
            init=ROOT/parent/'__init__.py'
            if init.is_file():files['repository_code/'+str(init.relative_to(ROOT))]=init.read_bytes()
    if any(x in n for n in files for x in ['authoring.py','development.py','/tests.py','/benchmark.py']):raise ContractError('unnecessary benchmark-authoring code in execution package')
    for p in sorted(PACKAGE.rglob('*')):
        if p.is_file() and (p.is_relative_to(PACKAGE/'tokenizer') or str(p.relative_to(PACKAGE)) in ['tokenizer_identity.json','model_artifacts.json'] or p.is_relative_to(PACKAGE/'model_metadata')):
            files['exact_model_assets/'+str(p.relative_to(PACKAGE))]=p.read_bytes()
    files['portable_readiness.py']=(CODE/'portable_readiness.py').read_bytes();files['QLORA_V2_T4.ipynb']=(DOCS/'QLORA_V2_T4_v2.ipynb').read_bytes()
    files['QLORA_V2_CONFIG.json']=(DOCS/'QLORA_V2_CONFIG.json').read_bytes();files['consumer_migration_plan_v3.json']=(DOCS/'consumer_migration_plan_v3.json').read_bytes()
    files['README.txt']=b'CODE-ONLY READINESS PACKAGE. No approved train/val/test or research-preview payload is included. Verify exact manifest before use. Run portable_readiness.py against existing model/venv; no install/download/restart required. Notebook needs the full independently sealed repository and actual approval inputs; this archive alone must fail closed before training. All13 cells are unexecuted. Preserve STATE/invocations stderr/stdout and export stage12 after any failure.\n'
    m={'version':'task634b-code-readiness-package-1','files':{p:hashlib.sha256(b).hexdigest() for p,b in sorted(files.items())},'approved_training_payloads':0,'model':MODEL,'revision':REVISION,'weights_sha256':WEIGHTS,'notebook_stages':13,'runtime_verified_on_t4':False,'training_authorized':False}
    files['package_manifest.json']=canonical(m)+b'\n';buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p,b in sorted(files.items()):
            i=zipfile.ZipInfo(p,date_time=(2026,12,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16;z.writestr(i,b)
    archive=DATA/'task634b_execution_code_v2.zip';write(archive,buf.getvalue())
    publish(DATA/'portable_package_manifest_v2.json',m)
    report={'archive':str(archive.relative_to(ROOT)),'archive_sha256':sha(archive),'package_manifest_digest':digest(m),'package_manifest_file_sha256':hashlib.sha256(files['package_manifest.json']).hexdigest(),'files':len(m['files']),'bytes':len(buf.getvalue()),'approved_training_payloads':0,'backward_status':'NOT_RUN_NO_CUDA_OR_APPROVED_DATA','training_status':'BLOCKED','standalone_readiness':'EXECUTABLE; exact package/model/env audit','standalone_training':'NOT_RELEASED; requires full sealed checkout and real approval inputs; no fallback to previews'}
    publish(DOCS/'portable_package_report_v2.json',report);return report
if __name__=='__main__':print(canonical(package()).decode())
