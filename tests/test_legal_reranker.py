"""Mocked scoring tests; opt-in real pipeline/model/benchmark kept separate."""

import copy
from dataclasses import asdict, replace
import json
import logging
import os
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
import torch

from backend.src import rerank as module
from backend.src.rerank import (
    LegalReranker, MODEL_REVISIONS, RerankedSearchResult, RerankerError,
    RerankerInputError, select_device,
)
from backend.src.search import HybridSearchResult, _canonical
from tests.test_bm25_search import document


def candidate(index=1, **changes):
    doc = document(f"chunk-{index}")
    return HybridSearchResult(doc["chunk_id"], doc["chunk_text"], 1 / (60 + index),
                              copy.deepcopy(doc), dense_rank=index, bm25_rank=None,
                              dense_score=.8, **changes)


class Tokenizer:
    model_max_length = 512

    def __init__(self):
        self.pairs = []
        self.options = []

    def num_special_tokens_to_add(self, pair):
        assert pair
        return 4

    def __call__(self, text, text_pair=None, **options):
        self.options.append(options)
        if text_pair is None:
            if isinstance(text, str): return {"input_ids": list(range(len(text.split())))}
            return {"input_ids": [list(range(len(s.split()))) for s in text]}
        self.pairs.extend(zip(text, text_pair))
        assert options["truncation"] == "only_second"
        lengths = [min(len(q.split()) + len(t.split()) + 4, options["max_length"]) for q, t in zip(text, text_pair)]
        return {"input_ids": [list(range(n)) for n in lengths], "attention_mask": [[1] * n for n in lengths]}

    def pad(self, examples, padding, return_tensors):
        assert padding and return_tensors == "pt"
        n = max(len(example["input_ids"]) for example in examples)
        return {key: torch.tensor([row[key] + [0] * (n - len(row[key])) for row in examples]) for key in examples[0]}


class Model:
    def __init__(self, scores):
        self.scores, self.offset, self.batches = scores, 0, []
        self.config = SimpleNamespace(num_labels=1, max_position_embeddings=514, _commit_hash=MODEL_REVISIONS["BAAI/bge-reranker-base"])
        self.eval_called = self.grad_disabled = False

    def to(self, device):
        self.device = device
        return self

    def eval(self):
        self.eval_called = True
        return self

    def requires_grad_(self, enabled):
        self.grad_disabled = not enabled
        return self

    def __call__(self, **inputs):
        assert torch.is_inference_mode_enabled()
        assert inputs.pop("return_dict") is True
        n = len(inputs["input_ids"])
        self.batches.append(n)
        selected = self.scores[self.offset:self.offset + n]
        self.offset += n
        return SimpleNamespace(logits=torch.tensor(selected, dtype=torch.float32).reshape(n, 1))


def ready(scores, **options):
    reranker = LegalReranker(device="cpu", **options)
    reranker._tokenizer, reranker._model = Tokenizer(), Model(scores)
    return reranker


def fake_torch(cuda=False, mps=False, count=1):
    return SimpleNamespace(cuda=SimpleNamespace(is_available=lambda: cuda, device_count=lambda: count),
                           backends=SimpleNamespace(mps=SimpleNamespace(is_available=lambda: mps)))


@pytest.mark.parametrize("cuda,mps,expected", [(False, False, "cpu"), (False, True, "mps"), (True, True, "cuda")])
def test_device_auto_selection(cuda, mps, expected):
    assert select_device(None, fake_torch(cuda, mps)) == expected


@pytest.mark.parametrize("device", ["cuda", "cuda:2", "mps", "invalid", 1])
def test_unavailable_or_invalid_device_errors(device):
    with pytest.raises(RerankerError): select_device(device, fake_torch())


def test_specific_cuda_index():
    assert select_device("cuda:1", fake_torch(cuda=True, count=2)) == "cuda:1"
    with pytest.raises(RerankerError): select_device("cuda:2", fake_torch(cuda=True, count=2))


def test_no_silent_model_substitution():
    with pytest.raises(RerankerError, match="explicit"):
        LegalReranker("another-model", device="cpu")


@pytest.mark.parametrize("options", [{"batch_size": 0}, {"batch_size": True}, {"max_length": 513},
                                     {"max_length": 0}, {"revision": "main"}, {"truncation_policy": "silent"}])
def test_invalid_configuration(options):
    with pytest.raises(RerankerInputError): LegalReranker(device="cpu", **options)


def test_load_once_pinned_no_remote_code_no_grad(monkeypatch):
    import transformers
    tokenizer, model = Tokenizer(), Model([1., 2.])
    calls = []
    def load_tokenizer(name, **kwargs):
        calls.append(("tokenizer", name, kwargs))
        return tokenizer
    def load_model(name, **kwargs):
        calls.append(("model", name, kwargs))
        return model
    monkeypatch.setattr(transformers.AutoTokenizer, "from_pretrained", load_tokenizer)
    monkeypatch.setattr(transformers.AutoModelForSequenceClassification, "from_pretrained", load_model)
    reranker = LegalReranker(device="cpu")
    reranker.rerank("query", [candidate()])
    reranker.rerank("query again", [candidate()])
    assert len(calls) == 2
    assert model.eval_called and model.grad_disabled
    assert model.device == "cpu"
    for _, name, kwargs in calls:
        assert name == "BAAI/bge-reranker-base"
        assert kwargs["revision"] == MODEL_REVISIONS[name]
        assert kwargs["local_files_only"] and kwargs["trust_remote_code"] is False
    assert calls[1][2]["use_safetensors"] is True
    assert reranker.info()["load_seconds"] >= 0


def test_load_failure_sanitized_no_fallback(monkeypatch, caplog):
    import transformers
    def fail(*args, **kwargs): raise OSError("private-token")
    monkeypatch.setattr(transformers.AutoTokenizer, "from_pretrained", fail)
    with caplog.at_level(logging.ERROR), pytest.raises(RerankerError, match="cache") as exc:
        LegalReranker(device="cpu").load()
    assert "private-token" not in str(exc.value) + caplog.text


@pytest.mark.parametrize("fault", ["labels", "revision", "max_length"])
def test_loaded_model_contract_rejected(monkeypatch, fault):
    import transformers
    tokenizer, model = Tokenizer(), Model([1.])
    if fault == "labels": model.config.num_labels = 2
    elif fault == "revision": model.config._commit_hash = "a" * 40
    else: tokenizer.model_max_length = 128
    monkeypatch.setattr(transformers.AutoTokenizer, "from_pretrained", lambda *a, **kw: tokenizer)
    monkeypatch.setattr(transformers.AutoModelForSequenceClassification, "from_pretrained", lambda *a, **kw: model)
    with pytest.raises(RerankerError): LegalReranker(device="cpu").load()


def test_batch_scoring_and_exact_query_text_pairs():
    rows = [candidate(i) for i in range(1, 16)]
    reranker = ready(list(range(15)), batch_size=8)
    results = reranker.rerank("  query gốc  ", rows)
    assert reranker._model.batches == [8, 7]
    assert reranker._tokenizer.pairs == [("  query gốc  ", r.chunk_text) for r in rows]
    assert [r.chunk_id for r in results] == [r.chunk_id for r in rows[-5:][::-1]]
    assert [r.rerank_rank for r in results] == [1, 2, 3, 4, 5]
    assert [r.rerank_score for r in results] == [14, 13, 12, 11, 10]
    assert results[0].score == rows[-1].score
    assert results[0].rrf_score == rows[-1].rrf_score
    assert results[0].rrf_rank == 15
    assert reranker.last_run["candidate_count"] == 15


@pytest.mark.parametrize("top_k,expected", [(3, 3), (5, 5), (100, 5), (0, 0), (-1, 0)])
def test_top_k(top_k, expected):
    assert len(ready([1.] * 6).rerank("q", [candidate(i) for i in range(1, 7)], top_k)) == expected


def test_top_k_greater_than_small_candidate_count():
    assert len(ready([1., 2.]).rerank("q", [candidate(1), candidate(2)], 5)) == 2


@pytest.mark.parametrize("query,rows", [("", [candidate()]), (" \t", [candidate()]), ("query", [])])
def test_empty_inputs_do_not_load(query, rows, monkeypatch):
    reranker = LegalReranker(device="cpu")
    monkeypatch.setattr(reranker, "load", lambda: pytest.fail("loaded"))
    assert reranker.rerank(query, rows) == []
    assert reranker.last_run is None


@pytest.mark.parametrize("query,rows,top_k", [(None, [], 5), ("q", None, 5), ("q", [], True)])
def test_invalid_input_types(query, rows, top_k):
    with pytest.raises(RerankerInputError): ready([]).rerank(query, rows, top_k)


def test_oversized_candidate_list_not_silently_cut():
    with pytest.raises(RerankerInputError, match="at most 15"):
        ready([]).rerank("q", [candidate(i) for i in range(16)])


@pytest.mark.parametrize("fault", ["missing_text", "blank_text", "missing_id", "nan_rrf", "wrong_metadata", "wrong_type"])
def test_invalid_candidates(fault):
    row = candidate()
    if fault == "missing_text": row = replace(row, chunk_text=None)
    elif fault == "blank_text": row = replace(row, chunk_text=" ")
    elif fault == "missing_id": row = replace(row, chunk_id="")
    elif fault == "nan_rrf": row = replace(row, score=float("nan"))
    elif fault == "wrong_metadata": row.metadata["chunk_id"] = "other"
    else: row = asdict(row)
    with pytest.raises(RerankerInputError): ready([]).rerank("q", [row])


def test_duplicate_ids_score_once_warn_and_conflict_rejected(caplog):
    a, b = candidate(1), candidate(2)
    reranker = ready([1., 2.])
    with caplog.at_level(logging.WARNING): results = reranker.rerank("q", [a, a, b])
    assert len(results) == 2 and len(reranker._tokenizer.pairs) == 2
    assert reranker.last_run["duplicate_count"] == 1 and "retained first" in caplog.text
    bad = copy.deepcopy(a)
    bad.metadata["status"] = "changed"
    with pytest.raises(RerankerInputError, match="conflicting"):
        reranker.rerank("q", [a, bad])


@pytest.mark.parametrize("score", [float("nan"), float("inf"), -float("inf")])
def test_invalid_model_scores_fail_without_partial_results(score):
    reranker = ready([score])
    with pytest.raises(RerankerError, match="NaN/Inf"): reranker.rerank("q", [candidate()])
    assert reranker.last_run is None


def test_invalid_logit_shape_rejected():
    reranker = ready([1.])
    class WrongShape:
        def __call__(self, **kwargs):
            return SimpleNamespace(logits=torch.zeros((1, 2)))
    reranker._model = WrongShape()
    with pytest.raises(RerankerError, match="one raw relevance logit"):
        reranker.rerank("q", [candidate()])


def test_metadata_rrf_and_input_unchanged():
    row = candidate()
    before = copy.deepcopy(row)
    output = ready([-3.]).rerank("q", [row])[0]
    assert isinstance(output, HybridSearchResult) and isinstance(output, RerankedSearchResult)
    assert output.metadata == before.metadata and output.chunk_text == before.chunk_text
    for field in ["score", "dense_rank", "bm25_rank", "dense_score", "bm25_score"]:
        assert getattr(output, field) == getattr(before, field)
    assert output.rerank_score == -3.  # Negative raw logit is valid, no softmax/sigmoid.
    assert output.to_dict()["rrf_score"] == before.rrf_score
    output.metadata["section"]["extra"].append("changed")
    assert row == before


def test_stable_ties_rrf_order_then_chunk_id_and_deterministic():
    a, b = candidate(1), candidate(2)
    c = replace(candidate(3), score=b.score)
    rows = [c, b, a]
    first = ready([2., 2., 2.]).rerank("q", rows)
    second = ready([2., 2., 2.]).rerank("q", rows)
    assert first == second
    assert [r.chunk_id for r in first] == [a.chunk_id, b.chunk_id, c.chunk_id]


def test_logits_do_not_depend_on_other_candidate_scores():
    row = candidate()
    first = ready([2.]).rerank("q", [row])[0]
    second = ready([2., 100.]).rerank("q", [row, candidate(2)])
    assert next(r for r in second if r.chunk_id == row.chunk_id).rerank_score == first.rerank_score


def test_inference_failure_clear_no_fallback_or_secret(caplog):
    reranker = ready([1.])
    class Broken:
        def __call__(self, **kwargs): raise RuntimeError("secret-user-content")
    reranker._model = Broken()
    with caplog.at_level(logging.ERROR), pytest.raises(RerankerError, match="RuntimeError") as exc:
        reranker.rerank("private-query", [candidate()])
    assert "secret-user-content" not in str(exc.value) + caplog.text
    assert "private-query" not in caplog.text
    assert reranker.last_run is None


def test_truncation_logged_recorded_and_original_preserved(caplog):
    row = candidate()
    row = replace(row, chunk_text="word " * 100)
    row.metadata["chunk_text"] = row.chunk_text
    reranker = ready([1.], max_length=32)
    with caplog.at_level(logging.WARNING): output = reranker.rerank("short query", [row])[0]
    assert output.rerank_truncated and output.pair_tokens_used == 32
    assert output.pair_tokens_original == 106
    assert output.chunk_text == row.chunk_text
    assert "query preserved" in caplog.text
    assert reranker.last_run["truncated_count"] == 1


def test_strict_truncation_and_too_long_query_rejected():
    row = candidate()
    row = replace(row, chunk_text="word " * 100)
    row.metadata["chunk_text"] = row.chunk_text
    with pytest.raises(RerankerInputError, match="exceeds max_length"):
        ready([1.], max_length=32, truncation_policy="error").rerank("query", [row])
    with pytest.raises(RerankerInputError, match="Query leaves no"):
        ready([1.], max_length=32).rerank("query " * 30, [candidate()])


def test_timing_breakdown_excludes_model_load():
    reranker = ready([1.])
    reranker.load_seconds = 100
    reranker.rerank("query", [candidate()])
    timings = reranker.last_run["timings_seconds"]
    assert set(timings) == {"prepare", "inference", "sort", "total_without_load"}
    assert 0 <= sum(timings[k] for k in ("prepare", "inference", "sort")) <= timings["total_without_load"] < 10


@pytest.mark.skipif(os.getenv("RUN_RERANKER_INTEGRATION") != "1", reason="Requires real cached BGE reranker")
def test_real_model_with_saved_hybrid_candidates():
    """Fixtures are real read-only Hybrid results captured by the verification run."""
    path = Path(os.environ["RERANKER_CANDIDATES_PATH"])
    record = json.loads(path.read_text())
    reranker = LegalReranker(device=os.getenv("RERANKER_TEST_DEVICE", "cpu"))
    for case in record["cases"]:
        rows = [HybridSearchResult(**row) for row in case["candidates"]]
        before = _canonical([row.to_dict() for row in rows])
        results = reranker.rerank(case["query"], rows)
        assert len(results) == min(5, len(rows))
        source = {row.chunk_id: row for row in rows}
        assert len({r.chunk_id for r in results}) == len(results)
        for row in results:
            original = source[row.chunk_id]
            assert _canonical(row.metadata) == _canonical(original.metadata)
            assert row.chunk_text == original.chunk_text
            assert row.rrf_score == original.rrf_score
            assert np.isfinite(row.rerank_score)
        assert [r.rerank_score for r in results] == sorted([r.rerank_score for r in results], reverse=True)
        assert _canonical([row.to_dict() for row in rows]) == before
