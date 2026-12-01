"""Reproducible minimal ZIP; no model weights, BGE, retrieval indexes or reviewed answers."""
import zipfile
from .common import *
from .portable.inference import EXPECTED

def notebook():
    code=[]
    code.append(('Runtime verification', '''import sys,platform,importlib.metadata,subprocess,json
from pathlib import Path
assert platform.system()=="Linux" and Path("/content").is_dir(), "Chạy trên Colab, không cài trên MacBook"
print("Python",sys.version)
for name in ["torch","transformers","accelerate","bitsandbytes"]:
    try: print(name,importlib.metadata.version(name))
    except importlib.metadata.PackageNotFoundError: print(name,"MISSING")
import torch
print("CUDA",torch.cuda.is_available(),"torch CUDA",torch.version.cuda)
assert torch.cuda.is_available(), "Runtime > Change runtime type > T4 GPU"
print(torch.cuda.get_device_name(0),torch.cuda.get_device_properties(0).total_memory)
assert "T4" in torch.cuda.get_device_name(0), "Protocol T4; không silently đổi GPU"
'''))
    code.append(('Environment preparation — user-controlled Colab only', '''ALLOW_COLAB_PACKAGE_INSTALL=False  # chủ động bật chỉ trong Colab; không thay MacBook
import venv,os
PY=Path("/content/task633b_venv/bin/python")
PACKAGES=PACKAGES_JSON
if ALLOW_COLAB_PACKAGE_INSTALL:
    assert platform.system()=="Linux" and Path("/content").exists()
    if not PY.exists(): venv.EnvBuilder(with_pip=True).create(PY.parent.parent)
    subprocess.run([str(PY),"-m","pip","install","torch==2.9.1","--index-url","https://download.pytorch.org/whl/cu128"],check=True)
    subprocess.run([str(PY),"-m","pip","install",*[n+"=="+v for n,v in PACKAGES.items() if n!="torch"]],check=True)
assert PY.exists(), "Bật install flag hoặc chuẩn bị exact isolated Colab venv rồi chạy lại"
subprocess.run([str(PY),"-m","pip","check"],check=True)
os.environ.update(PYTHONDONTWRITEBYTECODE="1",TOKENIZERS_PARALLELISM="false",CUBLAS_WORKSPACE_CONFIG=":4096:8")
'''.replace('PACKAGES_JSON',repr(EXPECTED))))
    code.append(('Upload and verify before executing package code', '''# Copy hai giá trị từ START_HERE Task633B trên Mac; không lấy expected từ ZIP.
EXPECTED_ARCHIVE_SHA256="PASTE_FROM_MAC_REPORT"
EXPECTED_PACKAGE_MANIFEST="PASTE_FROM_MAC_REPORT"
from google.colab import files as colab_files
uploaded=colab_files.upload()
assert len(uploaded)==1
name,raw=next(iter(uploaded.items()))
import hashlib,zipfile,io,stat
assert hashlib.sha256(raw).hexdigest()==EXPECTED_ARCHIVE_SHA256,"Archive SHA256 sai"
def strict_json(raw):
    def pairs(items):
        d={}
        for k,v in items:
            if k in d: raise ValueError("duplicate JSON key")
            d[k]=v
        return d
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
ROOT=Path("/content/task633b_package")
assert not ROOT.exists(),"Fresh extraction; nếu resume hãy dùng lại verified ROOT, không ghi đè"
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    infos=z.infolist(); names=[i.filename for i in infos]
    assert len(names)==len(set(names)) and sum(i.file_size for i in infos)<=128*1024*1024
    for i in infos:
        assert not i.is_dir() and i.file_size<=64*1024*1024
        assert not i.filename.startswith("/") and not any(p in ("",".","..") for p in i.filename.split("/"))
        assert "\\\\" not in i.filename and ":" not in i.filename and "\\x00" not in i.filename
        assert stat.S_IFMT(i.external_attr>>16) in (0,stat.S_IFREG)
    manifest=strict_json(z.read("manifest.json"))
    canon=json.dumps(manifest,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    assert hashlib.sha256(canon).hexdigest()==EXPECTED_PACKAGE_MANIFEST
    assert set(names)==set(manifest["files"])|{"manifest.json"}
    for n,h in manifest["files"].items(): assert hashlib.sha256(z.read(n)).hexdigest()==h,n
    ROOT.mkdir()
    for n in names:
        p=ROOT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(n))
STATE=Path("/content/task633b_run_v1")
MODEL=Path("/content/task633b_exact_model")
def command(stage,*extra):
    return [str(PY),"-B","-m","portable.runner","--package",str(ROOT),"--expected-package",EXPECTED_PACKAGE_MANIFEST,"--state",str(STATE),"--model",str(MODEL),"--stage",stage,*extra]
def invoke(stage,*extra):
    return subprocess.run(command(stage,*extra),cwd=ROOT,check=True)
invoke("verify")
invoke("environment")  # exact versions, pip check, actual T4 CUDA FP16 matrix probe
'''))
    code.append(('Exact model cache / separately authorized download', '''ALLOW_EXACT_WEIGHT_DOWNLOAD=False  # chỉ bật nếu tự cấp quyền tải ~2,05GB trên Colab
extra=["--allow-weight-download"] if ALLOW_EXACT_WEIGHT_DOWNLOAD else []
# Có thể upload/copy regular exact model.safetensors vào MODEL trước; metadata lấy từ package.
# Mặc định chỉ dùng cache local. Không latest/model fallback/adapter. Verify pinned LFS SHA256.
invoke("model",*extra)
'''))
    code.append(('Load unadapted base and record actual GPU memory', '''# Worker load/unload riêng, không BGE/indexes. Load metrics được lưu trong state sessions.
invoke("load")
'''))
    code.append(('Actual smoke — six prespecified requests, unchanged protocol', '''# Một câu NĐ81, đủ G0–G5. Raw text, JSON/citations, EOS/512 cap/time/memory được checkpoint.
invoke("smoke")
for p in sorted((STATE/"records").glob("*.json")):
    t=strict_json(p.read_bytes()); print(t["request_id"],t["status"],t.get("inference"),t.get("error"))
# Parse/citation failures là findings, không sửa prompt/answer để làm đẹp scores.
'''))
    code.append(('Full144 with checkpoint/resume', '''# Giữ6 smoke outputs; chỉ chạy138 còn lại. Chạy lại cell sẽ kiểm/reuse successes.
invoke("full")
# Nếu interruption sau complete attempt nhưng trước checkpoint: invoke("recover") rồi full.
# *.partial: giữ bytes để điều tra, không tự promote/retry. OOM: dừng; không âm thầm giảm length/đổi model.
# Chỉ retry failed bằng invoke("full","--retry-failed") sau khi ghi rõ nguyên nhân, không thay protocol.
'''))
    code.append(('Resource report and partial/failure accounting', '''# Dùng tên export mới mỗi lần; không overwrite ZIP cũ. Các load stages là sessions riêng.
RESULT_ZIP=Path("/content/task633b_results_v1.zip")
invoke("export","--output",str(RESULT_ZIP))
with zipfile.ZipFile(RESULT_ZIP) as z:
    for n in ["request_coverage.json","resource_consumption.json"]: print(n,strict_json(z.read(n)))
print("RESULT_ZIP_SHA256",hashlib.sha256(RESULT_ZIP.read_bytes()).hexdigest())
# Nếu model loading chưa thành công: export primary không chạy; giữ toàn STATE/startup_failures để báo blocker.
'''))
    code.append(('Download result ZIP to MacBook', '''# Tải bằng browser; không upload Drive/external storage và không commit/push.
colab_files.download(str(RESULT_ZIP))
# Gửi result ZIP cùng RESULT_ZIP_SHA256 đã in ở Cell8 để importer đối chiếu.
'''))
    cells=[{'cell_type':'markdown','metadata':{},'id':'intro','source':['# Task6.33B — CUDA generation execution\n','Chưa thực thi. Chọn T4 GPU; chạy9 bước tuần tự. Không train, không tự cài MacBook hoặc tải weights. Installation/download chỉ khi chủ động bật flags trong Colab.\n','Package/protocol mới không thay frozen Task633 contexts. Partial/failed outputs không được bỏ khỏi denominator144.\n']}]
    for i,(title,source) in enumerate(code,1):
        cells.append({'cell_type':'markdown','metadata':{},'id':f'heading{i}','source':[f'## Cell{i} — {title}\n']})
        cells.append({'cell_type':'code','metadata':{},'id':f'code{i}','execution_count':None,'outputs':[],'source':source.splitlines(keepends=True)})
    return {'nbformat':4,'nbformat_minor':5,'metadata':{'kernelspec':{'display_name':'Python3','language':'python','name':'python3'},'colab':{'name':'Task633B_generation_T4.ipynb'},'accelerator':'GPU'},'cells':cells}

def build():
    prior();target=DATA/'package_v1';source_bindings={}
    def copy(portable,original):
        write(target/portable,(ROOT/original).read_bytes());source_bindings[portable]=original
    for name in ('requests.jsonl','generation_config.json','system_prompt.txt'):copy(name,str((OLD_DATA/name).relative_to(ROOT)))
    write(target/'task633_anchor_manifest.json',(ROOT/'docs/task73_remediation/v2/task633/extension_manifest.json').read_bytes())
    copy('context_budget_verification.json','docs/task73_remediation/v2/task633/context_budget_verification.json')
    for name in ('config.json','generation_config.json'):copy('model_metadata/'+name,str((OLD_DATA/'model_metadata'/name).relative_to(ROOT)))
    identity=read(ROOT/'docs/task73_remediation/v2/task633/context_budget_verification.json')['tokenizer_identity']
    for name in identity['files']:copy('tokenizer/'+name,str((OLD_DATA/'tokenizer'/name).relative_to(ROOT)))
    publish(target/'tokenizer_identity.json',identity)
    rows=lines(OLD_DATA/'requests.jsonl');publish(target/'context_manifest.json',{r['request_id']:digest(r['context']) for r in rows})
    qids=['DEV631-92ef92886e6d4647ce5c3288','DEV631-5bddadc6e34d39872ac8e583','DEV632-REV-20d2761f1af2982321ae4b6e','DEV631-1851f6becf7c3cb2eac35247']
    pilot={'version':'task633b-pilot-1','question_ids':qids,'request_ids':[r['request_id'] for r in rows if r['question_id'] in qids],
      'smoke_request_ids':[r['request_id'] for r in rows if r['question_id']==qids[0]],
      'selection':'frozen before outputs;2ANSWERABLE (clause-specific ND81 budget issue + multi-clause rental),1CLARIFICATION labor,1UNANSWERABLE education; diagnostic purposive strata, not representative',
      'rubric':['legal_correctness','answer_completeness','citation_correctness','evidence_faithfulness','unsupported_claims','contradictions','conditions','exceptions','numerical_accuracy','temporal_accuracy','clarification_appropriateness','abstention_appropriateness'],
      'actual_outputs_seen_at_selection':0,'training_export_eligible':False}
    assert len(pilot['request_ids'])==24 and len(pilot['smoke_request_ids'])==6
    publish(target/'pilot_selection.json',pilot);publish(DOCS/'pilot_selection.json',pilot)
    upstream=read(DOCS/'upstream_model_metadata.json')
    assert upstream['sha']=='2672b588848527e456d320c11926c794539f47d5'
    weights=[x for x in upstream['siblings'] if x['rfilename'].endswith('.safetensors')]
    assert len(weights)==1 and weights[0]['rfilename']=='model.safetensors'
    spec={'model':identity['model'],'revision':identity['revision'],'project_adapter':None,
          'weight_identity_origin':'Hugging Face exact commit API LFS SHA256; metadata retrieved, no weights downloaded by agent',
          'files':{'model.safetensors':{'bytes':weights[0]['lfs']['size'],'sha256':weights[0]['lfs']['sha256']}}}
    for name in ('config.json','generation_config.json'):
        p=target/'model_metadata'/name;spec['files'][name]={'bytes':p.stat().st_size,'sha256':sha(p)}
    publish(target/'model_artifacts.json',spec)
    requirements=''.join(n+'=='+v+'\n' for n,v in EXPECTED.items())
    write(target/'requirements.txt',requirements.encode())
    for p in (CODE/'portable').glob('*.py'):write(target/'portable'/p.name,p.read_bytes())
    nb=notebook();publish(target/'generation_T4.ipynb',nb);publish(DOCS/'generation_T4.ipynb',nb)
    write(target/'README.txt',b'Task633B portable generation only. Open generation_T4.ipynb; copy archive/package pins from Mac START_HERE. No reference answers, BGE/indexes, weights, secrets, adapters or training. Keep raw outputs and144 denominator. Save checkpoints manually on disconnect; no Drive mount. Resume must use exact same package/env/model/decoding.\n')
    filemap={str(p.relative_to(target)):sha(p) for p in target.rglob('*') if p.is_file() and p.name!='manifest.json'}
    manifest={'version':'task633b-portable-1','task633_researcher_supplied_pin':PRIOR_PIN,'files':filemap,'source_bindings':source_bindings,
      'model_artifact_digest':digest(spec),'pilot_selection_digest':digest(pilot),'request_count':144,
      'protocol':'task633b-cuda-generation-v1; explicit eager attention, unadapted NF4 FP16, common frozen Task633 prompt/decoding',
      'authentication_scope':'checksum chain to researcher Task633 literal; new package/model anchor must be inspected and pins copied before executing code; not signature or remote attestation',
      'training_export_eligible':False}
    publish(target/'manifest.json',manifest)
    archive=DATA/'task633b_colab_v1.zip'
    if archive.exists():raise ContractError('archive already published; verify/reuse, do not overwrite')
    archive.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(target.rglob('*')):
            if p.is_file():
                info=zipfile.ZipInfo(str(p.relative_to(target)),date_time=(2026,11,30,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
                z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    receipt={'archive':str(archive.relative_to(ROOT)),'archive_sha256':sha(archive),'bytes':archive.stat().st_size,
      'package_manifest_digest':digest(manifest),'package_files_including_manifest':len(filemap)+1,
      'model_artifact_digest':digest(spec),'expected_weight_sha256':spec['files']['model.safetensors']['sha256'],
      'notebook':str((DOCS/'generation_T4.ipynb').relative_to(ROOT)),'actual_generation':0,'weights_downloaded':False}
    publish(DOCS/'package_receipt.json',receipt);return receipt

if __name__=='__main__':print(canonical(build()).decode())
