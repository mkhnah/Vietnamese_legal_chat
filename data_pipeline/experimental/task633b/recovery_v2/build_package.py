"""Versioned recovery payload; exact scientific inputs inherited byte-identically from v1."""
import zipfile,copy
from .common import *
from data_pipeline.experimental.task633b.build_package import notebook as original_notebook

def notebook():
    nb=copy.deepcopy(original_notebook())
    nb['metadata']['colab']['name']='Task633B_generation_T4_v2.ipynb'
    for c in nb['cells']:
        c['source']=[s.replace('/content/task633b_package"','/content/task633b_package_v2"').replace('/content/task633b_run_v1','/content/task633b_run_v2').replace('task633b_results_v1.zip','task633b_results_v2.zip') for s in c['source']]
    nb['cells'][0]['source']=['# Task633B — prequantized NF4 FP16 recovery v2\n','Unexecuted. Existing session: use the separately pinned RECOVER_COLAB.py from the Mac report, then continue Cell6–9 below. It verifies/reuses the venv and weights; no restart, dependency installation or weight download. Do not rerun Cell1–4 for recovery. Fresh package/state; preserve v1 startup logs. Actual T4 inference remains NOT_RUN for this version.\n']
    for c in nb['cells']:
        if c.get('id')=='code5':c['source']=['# FP16 in-memory pretrained AutoConfig; original model files unchanged.\n','invoke("load")\n']
    return nb

def build():
    prior();old=DATA/'package_v1';target=DATA/'package_v2';oldm=read(old/'manifest.json')
    unchanged=[]
    for p in sorted(old.rglob('*')):
        if not p.is_file():continue
        name=str(p.relative_to(old))
        if name.startswith('portable/') or name in ('manifest.json','generation_T4.ipynb','README.txt'):continue
        write(target/name,p.read_bytes());unchanged.append(name)
    for p in sorted((CODE/'portable').glob('*.py')):write(target/'portable'/p.name,p.read_bytes())
    nb=notebook();publish(target/'generation_T4.ipynb',nb);publish(DOCS/'generation_T4_v2.ipynb',nb)
    write(target/'README.txt',b'Task633B v2 fixes only prequantized loading/diagnostics. Existing Colab session: execute separately pinned RECOVER_COLAB.py from the Mac report; reuse exact venv and weights, no installation/download/restart. Then Cell6 smoke, Cell7 full, Cell8 export and Cell9 download in generation_T4_v2.ipynb. Keep v1 files/state. Result importer must be recovery_v2.import_results with the new repository seal. No training, no reference/prompt/context/decoding/pilot changes.\n')
    manifest={**oldm,'version':'task633b-portable-2','files':{str(p.relative_to(target)):sha(p) for p in sorted(target.rglob('*')) if p.is_file() and p.name!='manifest.json'},
       'protocol':'task633b-cuda-generation-v2; same generation protocol, corrected pretrained AutoConfig FP16 loader and independent runtime diagnostics',
       'parent_package_manifest_digest':digest(oldm),'parent_archive_sha256':sha(DATA/'task633b_colab_v1.zip'),
       'unchanged_v1_payload_files':{n:sha(old/n) for n in unchanged}}
    publish(target/'manifest.json',manifest)
    archive=DATA/'task633b_colab_v2.zip'
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(target.rglob('*')):
            if p.is_file():
                info=zipfile.ZipInfo(str(p.relative_to(target)),date_time=(2026,12,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
                z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    spec=read(target/'model_artifacts.json')
    receipt={'archive':str(archive.relative_to(ROOT)),'archive_sha256':sha(archive),'bytes':archive.stat().st_size,'package_manifest_digest':digest(manifest),
       'package_files_including_manifest':len(manifest['files'])+1,'unchanged_v1_payload_files':manifest['unchanged_v1_payload_files'],
       'model_artifact_digest':digest(spec),'expected_weight_sha256':spec['files']['model.safetensors']['sha256'],
       'parent_archive_sha256':manifest['parent_archive_sha256'],'parent_package_manifest_digest':digest(oldm),
       'actual_v2_generation':0,'actual_v2_cuda_inference':'NOT_RUN_LOCALLY_NO_T4','weights_downloaded':False}
    publish(DOCS/'package_receipt.json',receipt);return receipt

if __name__=='__main__':print(canonical(build()).decode())
