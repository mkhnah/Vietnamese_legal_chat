"""CPU-importable QLoRA configuration and non-destructive path guards."""
from dataclasses import asdict, dataclass
from pathlib import Path
import json
import os
import math

ROOT = Path(__file__).resolve().parents[2]
MODEL = "unsloth/Qwen2.5-3B-Instruct-bnb-4bit"
REVISION = "2672b588848527e456d320c11926c794539f47d5"
TARGETS = ("q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj")


@dataclass(frozen=True)
class TrainingConfig:
    model: str = MODEL
    revision: str = REVISION
    max_seq_length: int = 2048
    r: int = 16
    lora_alpha: int = 32
    lora_dropout: float = 0.0
    bias: str = "none"
    learning_rate: float = 2e-4
    batch_size: int = 2
    gradient_accumulation_steps: int = 4
    epochs: int = 3
    seed: int = 42
    optimizer: str = "adamw_8bit"
    scheduler: str = "cosine"

    def validate(self):
        for key in ("max_seq_length", "r", "lora_alpha", "batch_size", "gradient_accumulation_steps", "epochs", "seed"):
            if type(getattr(self, key)) is not int or getattr(self, key) < (0 if key == "seed" else 1):
                raise ValueError("invalid_integer_config:" + key)
        if not math.isfinite(self.learning_rate) or not math.isfinite(self.lora_dropout):
            raise ValueError("nonfinite_training_config")
        if not isinstance(self.revision, str) or len(self.revision) != 40 or any(c not in "0123456789abcdef" for c in self.revision):
            raise ValueError("immutable_model_revision_required")
        if self.revision != REVISION:
            raise ValueError("model_revision_changed_requires_new_tokenizer_audit")
        if self.model != MODEL or (self.r, self.lora_alpha, self.lora_dropout, self.bias) != (16, 32, 0.0, "none"):
            raise ValueError("unexpected_model_or_lora_config")
        if self.max_seq_length != 2048 or self.epochs != 3:
            raise ValueError("task72_requires_2048_and_3_epochs")
        if self.batch_size < 1 or self.gradient_accumulation_steps < 1 or self.learning_rate <= 0:
            raise ValueError("invalid_training_config")
        if self.optimizer not in {"adamw_8bit", "adamw_torch"} or self.scheduler != "cosine":
            raise ValueError("unsupported_optimizer_or_scheduler")
        return self

    @classmethod
    def load(cls, path=None, **overrides):
        data = json.loads(Path(path).read_text()) if path else {}
        data.update({k: v for k, v in overrides.items() if v is not None})
        return cls(**data).validate()

    def dict(self):
        return asdict(self)


def precision(capability, bf16_supported):
    bf16 = capability[0] >= 8 and bf16_supported
    return {"bf16": bool(bf16), "fp16": not bf16}


def oom_advice(config):
    return {"failed": config.dict(), "suggested_batch_size": 1,
            "suggested_gradient_accumulation_steps": 8, "max_seq_length": config.max_seq_length,
            "automatically_applied": False}


def safe_output(path, protected=(), fresh=False):
    p = Path(path).absolute()
    for part in [p, *p.parents]:
        if part.is_symlink():
            raise ValueError("symlink_output_forbidden")
    p = p.resolve()
    protected = [Path(x).resolve() for x in protected]
    for src in protected:
        if p == src or p in src.parents or (src.is_dir() and src in p.parents):
            raise ValueError("output_aliases_or_contains_input")
        if p.exists() and src.exists() and os.path.samefile(p, src):
            raise ValueError("hardlink_output_forbidden")
    for folder in ("data_pipeline", "backend", "tests", "llm_finetuning_serving/data_processing"):
        src = ROOT/folder
        if p == src or src in p.parents or p in src.parents:
            raise ValueError("protected_repository_path")
    if fresh and p.exists() and (not p.is_dir() or any(p.iterdir())):
        raise ValueError("output_not_empty_use_new_directory_or_explicit_resume")
    return p
