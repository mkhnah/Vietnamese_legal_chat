import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile

import pytest
import torch

from backend import benchmark_reranker as bench


def test_gpu_matrix_without_cuda_never_loads_or_downloads_model(monkeypatch):
    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    monkeypatch.setattr(bench.LegalReranker, "load", lambda *a: pytest.fail("model loaded without CUDA"))
    result = bench.gpu_matrix(bench.restore_baseline_candidates())
    assert result["status"] == "PENDING_NO_CUDA" and result["configurations"] == []
    assert result["target100ms_met"] is None


def test_fixture_rejects_changed_text_order_and_metadata():
    record = bench.restore_baseline_candidates()
    bench.validate_fixture(record)
    record["cases"][0]["candidates"][0]["metadata"]["is_annex"] = True
    with pytest.raises(ValueError, match="preserved"):
        bench.validate_fixture(record)


def test_portable_bundle_contains_only_code_and_exact_fixture(tmp_path):
    path = tmp_path / "reviewed.zip"
    manifest = bench.portable_bundle(path)
    assert not manifest["upload_performed"] and not manifest["sharing_authorized"]
    with zipfile.ZipFile(path) as archive:
        assert set(archive.namelist()) == {"manifest.json", *manifest["files_sha256"]}
        for name, expected in manifest["files_sha256"].items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == expected
            assert not any(value in name for value in (".env", "legal_chunks", "bm25_index", "safetensors"))
        record = json.loads(archive.read("fixtures/task65_candidates.json"))
        bench.validate_fixture(record)
        assert sum(len(c["candidates"]) for c in record["cases"]) == 135
    with pytest.raises(FileExistsError):
        bench.portable_bundle(path)


def test_portable_runtime_imports_without_original_corpus_or_index(tmp_path):
    path = tmp_path / "reviewed.zip"
    bench.portable_bundle(path)
    runtime = tmp_path / "runtime"
    with zipfile.ZipFile(path) as archive:
        archive.extractall(runtime)
    assert not (runtime / "data_pipeline").exists()
    program = """import json, torch
torch.cuda.is_available = lambda: False
from backend.benchmark_reranker import gpu_matrix
from pathlib import Path
r = gpu_matrix(json.loads(Path('fixtures/task65_candidates.json').read_text()))
assert r['status'] == 'PENDING_NO_CUDA' and r['configurations'] == []
print('portable-runtime-smoke-pass')
"""
    result = subprocess.run([sys.executable, "-c", program], cwd=runtime, capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    assert "portable-runtime-smoke-pass" in result.stdout


@pytest.mark.parametrize("path", bench.PRESERVED_REPORTS)
def test_all_four_baseline_reports_are_protected_from_benchmark(monkeypatch, path):
    before = path.read_bytes()
    monkeypatch.setattr("sys.argv", ["benchmark", "portable_bundle", "--output", str(path)])
    with pytest.raises(SystemExit):
        bench.main()
    assert path.read_bytes() == before


def test_colab_notebook_cpu_smoke_does_not_install_upload_or_infer(monkeypatch):
    import subprocess

    notebook = json.loads(Path("notebooks/task65_reranker_gpu_benchmark.ipynb").read_text())
    assert notebook["nbformat"] == 4
    cells = [c for c in notebook["cells"] if c["cell_type"] == "code"]
    assert len(cells) == 7
    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    monkeypatch.setattr(subprocess, "check_call", lambda *a, **k: pytest.fail("dependency install in CPU smoke"))
    namespace = {"__name__": "task65_notebook_cpu_smoke"}
    for index, cell in enumerate(cells, 1):
        assert cell["outputs"] == [] and cell["execution_count"] is None
        exec(compile("".join(cell["source"]), f"colab_cell{index}", "exec"), namespace)
    assert namespace["GPU_REPORT"]["status"] == "PENDING_NO_CUDA"
    assert namespace["ENABLE_MANUAL_UPLOAD"] is False
    assert namespace["RERANKER"] is None
