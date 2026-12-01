"""Create unexecuted offline T4 notebooks. No installation, model download, Drive or training."""
from .common import *

def notebook(cells):
    return {'nbformat':4,'nbformat_minor':5,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'task633':'READINESS_ONLY_NOT_EXECUTED'},
            'cells':[{'id':'task633-'+str(i),'cell_type':kind,'metadata':{},'source':text.splitlines(keepends=True),
                      **({'outputs':[],'execution_count':None} if kind=='code' else {})} for i,(kind,text) in enumerate(cells)]}

COMMON=[('markdown', '''# Task6.33 — T4 offline readiness
Chưa chạy notebook này. Không mount Drive, không tải weights, không `%pip` và không train mặc định.
Chuyển checkout đã sealed, tokenizer và exact local model bằng thao tác riêng được cấp quyền. Model nằm ngoài repository để không làm thay đổi exact inventory. Cần CUDA/T4, dependencies đã cài trong môi trường riêng và manifest môi trường pin độc lập; chưa có CUDA smoke PASS. Transformer4.57.3 của package khác requirements-audit4.57.6 lịch sử; không tự nâng global environment.
'''),('code', '''from pathlib import Path
import os,sys,json,importlib.metadata
os.environ.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",TOKENIZERS_PARALLELISM="false",PYTHONDONTWRITEBYTECODE="1")
ROOT=Path("/content/Legal_Chat")  # chỉnh theo checkout đã được researcher chuyển vào
sys.path.insert(0,str(ROOT))
from data_pipeline.experimental.task633.common import digest,strict_load
from data_pipeline.experimental.task633.guard import check
REPOSITORY_PIN="RESEARCHER_INDEPENDENT_PIN_REQUIRED"
ENVIRONMENT_MANIFEST=Path("/content/environment_manifest.json")
ENVIRONMENT_PIN="RESEARCHER_INDEPENDENT_PIN_REQUIRED"
env=strict_load(ENVIRONMENT_MANIFEST)
assert digest(env)==ENVIRONMENT_PIN
for name,version in env["packages"].items():assert importlib.metadata.version(name)==version,(name,version)
assert env["packages"]["transformers"]=="4.57.3", "khác version cần attempt mới và regression"
print(check(REPOSITORY_PIN))  # consistency; authentication chỉ khi pin lấy độc lập
import torch
assert torch.cuda.is_available(), "Không fallback model/backend"
print(torch.cuda.get_device_name(0),torch.cuda.get_device_properties(0).total_memory)
MODEL_PATH=Path("/content/exact_qwen_2672b588")
MODEL_MANIFEST=Path("/content/model_artifacts.json")
MODEL_PIN="RESEARCHER_INDEPENDENT_PIN_REQUIRED"
from data_pipeline.experimental.task633.runtime import probe
print(probe(MODEL_PATH))
''')]

def build():
    generation=COMMON+[
      ('markdown', '''## 144 prepared requests, không phải144 câu trả lời
G0 noRAG; G1E1; G2E3; G3E7; G4E9; G5oracle. Prompt/decoding/context đã freeze. Model manifest: `model`, `revision`, `project_adapter:null`, `files:{relative_name:sha256}` phủ exact inventory, regular files; researcher pin canonical SHA256 độc lập. Metadata phải khớp revision lịch sử. Dùng output attempt mới; sau inference cần final seal mới trước lần chạy tiếp theo.
'''),
      ('code', '''RUN_GENERATION=False  # chỉ bật sau authorization riêng và actual runtime preflight
if RUN_GENERATION:
    from data_pipeline.experimental.task633.execute import run
    result=run(str(MODEL_PATH),str(MODEL_MANIFEST),MODEL_PIN,REPOSITORY_PIN,"cuda_generation_v1")
    print(result)
else:
    print("NOT_RUN: 144 requests prepared, 0 actual answers in this package")
'''),
      ('code', '''# Chỉ tạo UI từ output thật. Không tự chấm semantic/legal correctness.
if RUN_GENERATION:
    from data_pipeline.experimental.task633.review import build_workspace
    print(build_workspace(result))
''')]
    qlora=COMMON+[
      ('markdown', '''## Fresh-adapter QLoRA recipe, chưa được train
Reuses exact model/tokenizer, legacy response-only masking/EOS collator và LoRA targets. Proposed T4 batch1×GA8, NF4/double/FP16, r16/alpha32/dropout0, LR2e-4, seed42; không gọi đây là runtime-validated. Dataset manifest phải pin độc lập với scope APPROVED_TRAINING_RELEASE, actual reviewer authority, approved payload digests, hashes train/val, protected dependency components, leakage audit digest và fixed max_steps. Existing Gold gate và strict legacy preflight vẫn áp dụng; hiện tại chúng BLOCKED. Không sửa guard để chạy notebook.
'''),
      ('code', '''from data_pipeline.experimental.task633.finetuning import RECIPE,approved_data,build_reviewed_trainer
from data_pipeline.experimental.task633.pipeline import QwenTokenizer
print(RECIPE)
PREPARE_TRAINER=False
TRAIN=False  # task633 KHÔNG cấp quyền actual training; để False
assert not TRAIN, "Actual training cần task/authorization riêng, không thực hiện ở notebook readiness này"
DATASET_MANIFEST=Path("/content/approved_sft_v2/release.json")
DATASET_PIN="INDEPENDENT_APPROVED_RELEASE_PIN_REQUIRED"
if PREPARE_TRAINER:
    tok=QwenTokenizer()
    features,token_audit,release=approved_data(DATASET_MANIFEST,DATASET_PIN,tok.tokenizer)
    print(token_audit)  # không cắt text; overlength => fail và review reassembly riêng
    from data_pipeline.experimental.task633.runtime import LocalBaseModel
    local=LocalBaseModel(MODEL_PATH,MODEL_MANIFEST,MODEL_PIN)
    trainer=build_reviewed_trainer(local,features,tok.tokenizer,Path("/content/qlora_v2_fresh"),release["max_steps"])
    print("Trainer constructed only; backward smoke and training NOT_RUN")
'''),
      ('markdown', '''## Execution protocol cho task riêng
Sau approved data/gates, chạy riêng backward1-step smoke với bản sao không phát hành; đo peak allocated/reserved, step time, label/gradient checks, NaN/OOM. Freeze package versions và resource log. Nếu đổi batch/seq/optimizer/model cần attempt mới. Predeclare total supervised training tokens và exposures, early-stop/validation/checkpoint policy; theo dõi actual consumed tokens qua callback, không suy từ epochs. Không chọn adapter bằng training loss; đánh giá cùng G0/G1/G4 contexts và blind rubric. Independent frozen test chỉ mở sau selection. Không có `trainer.train()` trong notebook task633.
''')]
    publish(DOCS/'notebooks/generation_T4_readiness.ipynb',notebook(generation))
    publish(DOCS/'notebooks/qlora_v2_T4_readiness.ipynb',notebook(qlora))

if __name__=='__main__':build()
