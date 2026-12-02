"""Deterministic readiness documents/UI/schema/notebook. No generated legal benchmark/SFT samples."""
from .common import *
from .adjudication import build as adjudication_build
from .benchmark import FIELDS,TYPES
import json,csv,io
TITLE='Nghiên cứu phương pháp hỏi đáp pháp luật đời sống sinh viên tiếng Việt ứng dụng Hybrid RAG kết hợp phân đoạn có cấu trúc.'
def md(name,text):write(DOCS/name,(text.strip()+'\n').encode())
def notebook():
    cells=[]
    def cell(kind,text):
        d={'id':'task634-cell-'+str(len(cells)),'cell_type':kind,'metadata':{},'source':text.strip().splitlines(keepends=True)}
        if kind=='code':d.update(execution_count=None,outputs=[])
        cells.append(d)
    cell('markdown','# Task634 — QLoRA v2 T4 readiness\nUnexecuted. 13 stages; no approval/data/GPU results supplied. Stage6 must stop on unchanged strict/Gold gate today. Never use legacy v1 train_llama.py to bypass it. Upload a read-only exact repository separately; this notebook is not a standalone approved training package. All execution state goes outside the repository. No Drive access required.')
    cell('code',r'''# 1. GPU/runtime inventory, no inference or training
import os,sys,subprocess,json,uuid,hashlib,venv
from pathlib import Path
REPO=Path('/content/Legal_Chat'); VENV=Path('/content/task634_venv'); PY=VENV/'bin/python'
RESUME_STATE=None # for resume, set the existing exact attempt directory; default is a fresh attempt
STATE=Path(RESUME_STATE) if RESUME_STATE else Path('/content')/('task634_attempt_'+uuid.uuid4().hex)
if RESUME_STATE:assert STATE.is_dir(), 'resume state missing'
else:STATE.mkdir()
TASK634_PIN='' # independently retained exact Task634 seal; never auto-read a sidecar as authority
RELEASE_PATH='/content/approved_training_release.json'; RELEASE_PIN=''
ALLOW_ENV_SETUP=False; ALLOW_WEIGHTS_DOWNLOAD=False; EXECUTE_SMOKE=False; EXECUTE_TRAINING=False
assert REPO.is_dir(), 'stage an exact read-only repository checkout; do not point to a partial portable package'
print(subprocess.run(['nvidia-smi'],text=True,capture_output=True,check=True).stdout)
def run(stage,source):
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1','TOKENIZERS_PARALLELISM':'false','CUBLAS_WORKSPACE_CONFIG':':4096:8'}
    p=subprocess.run([str(PY),'-B','-c',source],cwd=REPO,env=env,text=True,capture_output=True)
    log=STATE/'invocations'/(stage+'_'+uuid.uuid4().hex);log.mkdir(parents=True)
    (log/'stdout.log').write_text(p.stdout);(log/'stderr.log').write_text(p.stderr)
    print(p.stdout); print(p.stderr[-4000:]); assert p.returncode==0,(stage,p.returncode,'logs preserved',STATE)
''')
    cell('code',r'''# 2. New isolated venv; bootstrap uses system pip --python, never ensurepip.
# Existing Task633B venv remains unchanged. Candidate additions PEFT0.17.1/datasets4.3.0 need T4 verification.
if not PY.exists():
    assert ALLOW_ENV_SETUP, 'environment setup is disabled by default; no local setup was executed'
    venv.EnvBuilder(with_pip=False,system_site_packages=False).create(VENV)
if ALLOW_ENV_SETUP:
    subprocess.run([sys.executable,'-m','pip','--python',str(PY),'install','pip==25.2'],check=True)
    subprocess.run([sys.executable,'-m','pip','--python',str(PY),'install','torch==2.9.1','--index-url','https://download.pytorch.org/whl/cu128'],check=True)
    pins=['transformers==4.57.3','accelerate==1.11.0','bitsandbytes==0.48.2','tokenizers==0.22.1','huggingface-hub==0.36.0','safetensors==0.6.2','numpy==2.2.6','packaging==25.0','peft==0.17.1','datasets==4.3.0']
    subprocess.run([sys.executable,'-m','pip','--python',str(PY),'install',*pins],check=True)
run('02_environment',"from data_pipeline.experimental.task633b.recovery_v2.portable.inference import environment\nimport importlib.metadata,json,torch\ne=environment(); assert not e['compatibility_errors'],e\nassert importlib.metadata.version('peft')=='0.17.1' and importlib.metadata.version('datasets')=='4.3.0'\nassert torch.version.cuda=='12.8',torch.version.cuda\nprint(json.dumps(e,default=str))\n")
# Capture full transitive pip freeze; candidate pins are not an executed CUDA lock until this succeeds.
''')
    cell('code',r'''# 3. Exact repository seal and unchanged portable scientific/model assets
assert len(TASK634_PIN)==64, 'independently provide Task634 digest'
run('03_exact_package',f"from data_pipeline.experimental.task634.guard import verify\nfrom data_pipeline.experimental.task633b.recovery_v2.portable.core import verify_package\nfrom data_pipeline.experimental.task634.common import PACKAGE\nprint(verify({TASK634_PIN!r}))\nverify_package(PACKAGE,'e1b502f95fd52b939ccd4368fb7b4b0a4d42b215e200c4edd1e5fc63fb6114ff')\n")
''')
    cell('code',r'''# 4. Exact weights preparation. Reuse existing files; no download unless explicitly enabled.
MODEL_PATH='/content/task633b_exact_model'
run('04_weights',f"from data_pipeline.experimental.task634.common import PACKAGE\nfrom data_pipeline.experimental.task633b.recovery_v2.portable.inference import prepare_model\nprint(prepare_model(PACKAGE,{MODEL_PATH!r},allow_download={ALLOW_WEIGHTS_DOWNLOAD!r}))\n")
''')
    cell('code',r'''# 5. Correct prequantized AutoConfig, FP16 CUDA placement and actual target diagnostics.
# A subprocess exits after load diagnostics so BGE/LLM or smoke/training models never coexist.
run('05_load',f"from data_pipeline.experimental.task634.training import load_base\nfrom data_pipeline.experimental.task634.common import PACKAGE,canonical\nm,t,r=load_base(PACKAGE,{MODEL_PATH!r})\nprint(canonical(r).decode())\n")
''')
    cell('code',r'''# 6. Original strict/semantic training gates plus independently pinned reviewed data release.
assert len(RELEASE_PIN)==64, 'no approved training release is supplied in Task634'
run('06_approved_data',f"from data_pipeline.experimental.task634.training import approved\nfrom data_pipeline.experimental.task634.common import PACKAGE,canonical\nfrom data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer\nf,c,m=approved({RELEASE_PATH!r},{RELEASE_PIN!r},tokenizer(PACKAGE))\nprint(canonical(c).decode())\n")
# Current checkout: strict baseline fails for16 alignment paths; this is expected BLOCKED, never waive it.
''')
    cell('code',r'''# 7. Actual tokenizer/template masks, EOS/padding, overlength and supervised-token budget.
run('07_label_audit',f"from data_pipeline.experimental.task634.training import approved\nfrom data_pipeline.experimental.task634.common import PACKAGE,canonical\nfrom data_pipeline.experimental.task633b.recovery_v2.portable.inference import tokenizer\nf,c,m=approved({RELEASE_PATH!r},{RELEASE_PIN!r},tokenizer(PACKAGE))\nassert all(all(z==-100 or z==i for z,i in zip(x['labels'],x['input_ids'])) for split in f.values() for x in split)\nassert all(len(x['input_ids'])<=2048 for split in f.values() for x in split)\nprint(canonical({{**c,'supervised_token_budget':m['supervised_token_budget'],'max_steps':m['max_steps']}}).decode())\n")
''')
    cell('code',r'''# 8. Real forward/backward one optimizer step, eight microbatches, finite nonzero gradients.
assert EXECUTE_SMOKE, 'disabled; approved data/protection/strict gate must pass first'
run('08_backward_smoke',f"from data_pipeline.experimental.task634.training import execute\nfrom data_pipeline.experimental.task634.common import PACKAGE,canonical\nr=execute(PACKAGE,{MODEL_PATH!r},{RELEASE_PATH!r},{RELEASE_PIN!r},{str(STATE/'smoke')!r},mode='smoke')\nprint(canonical(r).decode())\n")
''')
    cell('code',r'''# 9. Fresh adapter/full training, never continue smoke adapter. Release binds the successful smoke receipt path.
assert EXECUTE_TRAINING and EXECUTE_SMOKE, 'training disabled by default'
RESUME_CHECKPOINT=None # only own sealed checkpoint, same release/recipe/environment identity
run('09_training',f"from data_pipeline.experimental.task634.training import execute\nfrom data_pipeline.experimental.task634.common import PACKAGE,canonical\nr=execute(PACKAGE,{MODEL_PATH!r},{RELEASE_PATH!r},{RELEASE_PIN!r},{str(STATE/'train')!r},mode='train',resume={RESUME_CHECKPOINT!r})\nprint(canonical(r).decode())\n")
''')
    cell('code',r'''# 10. Validation, including final evaluation for runs shorter than eval_steps50.
p=STATE/'train/execution.json'; report=json.loads(p.read_text())
assert report['status']=='TRAINING_COMPLETED' and report['validation']
assert report['supervised_tokens_consumed']<=report['run_identity']['supervised_token_budget']
print(report['validation'])
''')
    cell('code',r'''# 11. Adapter-only export integrity; never merge/save over base directory.
adapter=STATE/'train/adapter'
assert (adapter/'adapter_model.safetensors').is_file() and (adapter/'adapter_config.json').is_file()
assert not (adapter/'model.safetensors').exists()
files={str(p.relative_to(adapter)):hashlib.sha256(p.read_bytes()).hexdigest() for p in adapter.rglob('*') if p.is_file()}
(STATE/'adapter_export_manifest.json').write_text(json.dumps({'base_weights_sha256':'f49f0825fce862ef2ee0d336751273b3c849b82a1854530c9399ff4e3df8abad','files':files,'execution_sha256':hashlib.sha256((STATE/'train/execution.json').read_bytes()).hexdigest()},sort_keys=True))
''')
    cell('code',r'''# 12. Preserve logs/checkpoints, including failed startup/backward logs. This cell may run independently after failure.
import zipfile
archive=STATE.with_suffix('.zip')
assert not archive.exists()
files={str(p.relative_to(STATE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in STATE.rglob('*') if p.is_file()}
(STATE/'export_checksums.json').write_text(json.dumps(files,sort_keys=True))
with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED) as z:
    for p in STATE.rglob('*'):
        if p.is_file():z.write(p,str(p.relative_to(STATE)))
print(archive,hashlib.sha256(archive.read_bytes()).hexdigest())
from google.colab import files as colab_files
colab_files.download(str(archive))
''')
    cell('code',r'''# 13. Base vs fine-tuned matched evaluation preflight, NOT an automatic final-test launch.
# Required next input: independently reviewed/frozen benchmark + sealed8-arm requests and adapter export digest.
# Actual generation execution remains blocked until those artifacts exist; no test tuning in this notebook.
MATCHED_REQUESTS='/content/matched_frozen_requests.json'; MATCHED_REQUESTS_PIN=''
assert len(MATCHED_REQUESTS_PIN)==64, 'independent evaluation bundle not yet supplied'
run('13_matched_evaluation',f"from data_pipeline.experimental.task634.evaluation import validate_matched_plan\nfrom pathlib import Path\nimport json,hashlib\np=Path({MATCHED_REQUESTS!r}); assert hashlib.sha256(p.read_bytes()).hexdigest()=={MATCHED_REQUESTS_PIN!r}\nprint(validate_matched_plan(json.loads(p.read_text())))\n")
# Run inference under a separately sealed evaluation attempt following SCIENTIFIC_EVALUATION_PROTOCOL.md.
''')
    return {'nbformat':4,'nbformat_minor':5,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'colab':{'name':'Task634_QLoRA_V2_T4.ipynb'},'task634':{'executed':False,'actual_backward':False,'actual_training':False,'stage_count':13}},'cells':cells}

def build():
    data=adjudication_build();script=(CODE/'adjudication.js').read_text()
    html='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Task634 · Adjudication</title><style>body{margin:0;background:#f3f1eb;color:#20302d;font:16px/1.6 system-ui}header,main{max-width:1220px;margin:auto;padding:24px}header{border-bottom:3px solid #236654}h1{font-size:27px}section{background:white;padding:18px;margin:16px 0;border:1px solid #d5d8d0;border-radius:8px}.columns{display:grid;grid-template-columns:1fr 1fr;gap:24px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}details pre{max-height:560px;overflow:auto}button,input,textarea,select{font:inherit;padding:8px;border:1px solid #a3b3ac;border-radius:5px}button{background:#e0ece6;cursor:pointer}label{display:block;margin:10px 0}label select,textarea,input{display:block;width:100%;box-sizing:border-box}textarea{min-height:90px}button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible{outline:3px solid #238e71}#status{white-space:pre-wrap;font-weight:600}@media(max-width:850px){.columns{grid-template-columns:1fr}header,main{padding:14px}}</style><header><small>LEGAL_CHAT / SNAPSHOT ONLY / NEW ADJUDICATION RECEIPT</small><h1>Đối chiếu đúng 8 ô lệch điểm</h1><p>Giữ điểm cũ với rationale hoặc điều chỉnh theo đối chiếu thực tế. Không yêu cầu review lại24 references/outputs. Điểm không được chọn sẵn. Raw reviews giữ nguyên.</p><p id="progress"></p><p id="storage"></p><button id="prev">← Trước</button> <b id="group"></b> <button id="next">Sau →</button> <button id="export">Export receipt / backup JSON</button><label>Import backup<input id="import" type="file" accept="application/json"></label></header><main class="columns"><div><section><h2 id="question"></h2><h3>Original raw model answer</h3><pre id="answer"></pre></section><section><details open><summary>Exact evidence thực đưa vào model — giống trong cả hai context</summary><pre id="evidence"></pre></details><details><summary>Nguồn canonical snapshot để đối chiếu</summary><pre id="sources"></pre></details><details><summary>Parent SHA, context/request/run bindings và original reviews</summary><pre id="bindings"></pre></details></section></div><div><section><h2>Quyết định researcher</h2><label>Reviewer thực<input id="reviewer" autocomplete="off"></label><label>Thời điểm thực, ISO8601 có timezone<input id="timestamp"></label><button id="now">Tôi chọn thời điểm hiện tại</button><div id="cells"></div><button id="save">Lưu group đã đối chiếu</button><p id="status" aria-live="polite">Đang kiểm digest…</p></section></div></main><script type="application/json" id="dataset">'''+canonical(data).decode().replace('<','\\u003c')+'</script><script>'+script+'</script></html>'
    write(DOCS/'REVIEW_ADJUDICATION.html',html.encode())
    score={'enum':[0,1,2,'NA']};cell={'type':'object','additionalProperties':False,'required':['action','scores','rationale'],'properties':{'action':{'enum':['KEEP_DISTINCT','REVISE']},'scores':{'type':'object','minProperties':2,'maxProperties':2,'additionalProperties':score},'rationale':{'type':'string','minLength':1}}}
    publish(DOCS/'REVIEW_ADJUDICATION_SCHEMA.json',{'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Completed Task634 receipt; executable validator also checks exact rubric/context inventory and keep-score semantics','type':'object','additionalProperties':False,'required':['version','dataset_digest','parent_review_sha256','authenticated_approval','training_export_eligible','records'],'properties':{'version':{'const':data['version']},'dataset_digest':{'const':data['dataset_digest']},'parent_review_sha256':{'const':REVIEW_PIN},'authenticated_approval':{'const':False},'training_export_eligible':{'const':False},'records':{'type':'object','required':[g['group_id'] for g in data['groups']],'additionalProperties':False,'properties':{g['group_id']:{'type':'object','additionalProperties':False,'required':['context_binding_digest','reviewer','timestamp','cells','saved'],'properties':{'context_binding_digest':{'const':g['context_binding_digest']},'reviewer':{'type':'string','minLength':1},'timestamp':{'type':'string','format':'date-time'},'saved':{'const':True},'cells':{'type':'object','required':g['rubrics'],'additionalProperties':False,'properties':{k:cell for k in g['rubrics']}}}} for g in data['groups']}}}})
    props={k:{'type':'array'} for k in ['canonical_evidence_ids','required_facets','actors','conditions','exceptions','numerical_temporal_constraints','dependencies','source_ids']};props.update({k:{'type':'string','minLength':1} for k in ['question_id','question','reference_answer','snapshot_identity']});props.update(domain={'enum':['labor','education','housing']},question_type={'enum':sorted(TYPES)},answerability={'enum':['ANSWERABLE','CLARIFICATION','UNANSWERABLE']},review_status={'enum':['AI_DRAFT','RESEARCHER_REVIEWED','INDEPENDENT_REVIEWED','EXPERT_REVIEWED']},provenance={'type':'object'},leakage_status={'type':'object'},is_gold={'const':False},training_export_eligible={'const':False})
    publish(DOCS/'BENCHMARK_SCHEMA.json',{'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Snapshot benchmark annotation lifecycle; reviewed statuses require separately validated actual receipt, never generator metadata','type':'object','required':sorted(FIELDS),'additionalProperties':False,'properties':props})
    config={'version':'task634-qlora-candidate-1','model':MODEL,'revision':REVISION,'weights_sha256':WEIGHTS,'quantization':'prequantized_NF4','double_quant':True,'compute_dtype':'float16','floating_base_dtype_before_peft':'float16','peft_upcast_policy':'FP32 nonquantized stability tensors; no base training; FP16 autocast and Linear4bit compute','dtype_argument':'dtype','transformers':'4.57.3','loader':'pretrained_AutoConfig_only_compute_dtype_override_in_memory','max_sequence_length':2048,'target_modules':['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'],'rank':16,'alpha':32,'dropout':0.0,'bias':'none','gradient_checkpointing':True,'microbatch_size':1,'gradient_accumulation_steps':8,'effective_batch_size':8,'optimizer':'paged_adamw_8bit','learning_rate':2e-4,'scheduler':'cosine','seed':42,'max_steps':None,'supervised_token_budget':None,'evaluation_steps':50,'always_final_validation':True,'supervision':'assistant content+EOS only; system/user/role headers/padding -100','overlength_policy':'FAIL_REASSEMBLE_AND_REVIEW_NEVER_TRUNCATE','candidate_additions':{'peft':'0.17.1','datasets':'4.3.0'},'environment_status':'CANDIDATE_ADDITIONS_NOT_CUDA_VERIFIED_FULL_TRANSITIVE_LOCK_PENDING','actual_training':False,'optimality':'NOT_ESTABLISHED'}
    publish(DOCS/'QLORA_V2_CONFIG.json',config);publish(DOCS/'QLORA_V2_T4.ipynb',notebook())
    # Reconcile historical pseudo-family identifiers without changing old reports.
    c=load_contract();ex=read(FINAL/'protected_exposure_inventory.json');mapping={s:c['sources'][s]['document_id'] for s in ex['development_model_input_source_ids']}
    publish(DOCS/'family_alias_reconciliation.json',{'historical_exposure_identifiers':ex['development_model_input_document_families'],'historical_identifier_count':13,'canonical_catalog_family_count':len(set(mapping.values())),'source_to_catalog_family':mapping,'reason':'Four ND145 SUPPLEMENT source IDs were counted as separate historical identifiers; actual catalog_id assigns them to ND145. This appends a definition reconciliation, not a rewrite of past counts.','unexposed_catalog_families':read(DOCS/'LEAKAGE_AUDIT.json')['unexposed_document_families'],'unexposed_catalog_source_count':sum(s['document_id'] not in set(mapping.values()) for s in c['sources'].values()),'family_unseen_180_feasible':False})
    return {'adjudication_groups':2,'rubric_discrepancies':8,'receipt_received':False,'benchmark_questions_generated':0,'new_sft_candidates':0,'notebook_cells':13}
if __name__=='__main__':print(canonical(build()).decode())
