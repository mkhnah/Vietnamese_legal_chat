"""Generate a standalone, externally pinned recovery cell after publishing the ZIP."""
def source(archive_sha,package_pin):
    return '''# Existing Colab T4 session: upload ONLY task633b_colab_v2.zip. No pip/install/download/restart.
from pathlib import Path
import os,sys,json,hashlib,zipfile,io,stat,subprocess,uuid
from google.colab import files as colab_files
EXPECTED_ARCHIVE_SHA256="ARCHIVE_PIN"
EXPECTED_PACKAGE_MANIFEST="PACKAGE_PIN"
PY=Path("/content/task633b_venv/bin/python")
MODEL=Path("/content/task633b_exact_model")
V1_STATE=Path("/content/task633b_run_v1")
assert PY.is_file(), "Existing task633b_venv required; this recovery never installs packages"
uploaded=colab_files.upload()
assert len(uploaded)==1, "Upload only the v2 package ZIP"
_,raw=next(iter(uploaded.items()))
assert hashlib.sha256(raw).hexdigest()==EXPECTED_ARCHIVE_SHA256, "ZIP SHA256 mismatch"
def strict_json(raw):
    def pairs(items):
        d={}
        for k,v in items:
            if k in d: raise ValueError("duplicate JSON key")
            d[k]=v
        return d
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
tag=uuid.uuid4().hex[:12]
ROOT=Path("/content/task633b_package_v2_"+tag)
STATE=Path("/content/task633b_run_v2_"+tag)
assert not ROOT.exists() and not STATE.exists(), "Fresh package AND state required"
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    infos=z.infolist();names=[i.filename for i in infos]
    assert len(names)==len(set(names)) and sum(i.file_size for i in infos)<=128*1024*1024
    for i in infos:
        assert not i.is_dir() and i.file_size<=64*1024*1024
        assert not i.filename.startswith("/") and not any(p in ("",".","..") for p in i.filename.split("/"))
        assert "\\\\" not in i.filename and ":" not in i.filename and "\\x00" not in i.filename
        assert stat.S_IFMT(i.external_attr>>16) in (0,stat.S_IFREG)
    manifest=strict_json(z.read("manifest.json"))
    canon=json.dumps(manifest,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    assert hashlib.sha256(canon).hexdigest()==EXPECTED_PACKAGE_MANIFEST
    assert manifest["version"]=="task633b-portable-2"
    assert set(names)==set(manifest["files"])|{"manifest.json"}
    for n,h in manifest["files"].items(): assert hashlib.sha256(z.read(n)).hexdigest()==h,n
    ROOT.mkdir()
    for n in names:
        p=ROOT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(n))
os.environ.update(PYTHONDONTWRITEBYTECODE="1",HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",TOKENIZERS_PARALLELISM="false",CUBLAS_WORKSPACE_CONFIG=":4096:8")
def command(stage,*extra):
    return [str(PY),"-B","-m","portable.runner","--package",str(ROOT),"--expected-package",EXPECTED_PACKAGE_MANIFEST,"--state",str(STATE),"--model",str(MODEL),"--stage",stage,*extra]
def invoke(stage,*extra):
    logs=STATE/"console";logs.mkdir(parents=True,exist_ok=True)
    log=logs/(stage+"_"+uuid.uuid4().hex+".log")
    with log.open("x") as out:
        worker=subprocess.Popen(command(stage,*extra),cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
        for line in worker.stdout: print(line,end="");out.write(line);out.flush()
        result=worker.wait()
    print("SAVED_CONSOLE_LOG",log,"EXIT",result)
    if result: raise subprocess.CalledProcessError(result,command(stage,*extra))
V1_LOG_ZIP=Path("/content/task633b_v1_startup_logs_"+tag+".zip")
subprocess.run([str(PY),"-B","-m","portable.preserve_v1","--state",str(V1_STATE),"--output",str(V1_LOG_ZIP)],cwd=ROOT,check=True)
print("V1_LOG_ZIP",V1_LOG_ZIP,"SHA256",hashlib.sha256(V1_LOG_ZIP.read_bytes()).hexdigest())
colab_files.download(str(V1_LOG_ZIP))
invoke("verify")
invoke("environment")  # verifies reused versions/pip check/T4; no installation
invoke("model-verify")  # read-only exact config/generation_config + 2,054,625,552-byte weights SHA256
invoke("load")  # replacement Cell5; prints independent NF4/FP16/CUDA/unadapted diagnostics
print("Recovered Cell5. ROOT=",ROOT,"STATE=",STATE)
print("Next in this same notebook: invoke('smoke'), then invoke('full'). Keep ROOT/STATE unchanged.")
'''.replace('ARCHIVE_PIN',archive_sha).replace('PACKAGE_PIN',package_pin)
