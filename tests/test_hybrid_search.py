"""RRF units and opt-in read-only integration with actual BGE-M3/Qdrant data."""

import copy
import hashlib
import json
import logging
import os
from pathlib import Path
from types import SimpleNamespace

import httpx
import numpy as np
import pytest
from qdrant_client import models

from backend import import_data
from backend.src import search as module
from backend.src.search import (
    BM25SearchEngine, DenseSearchEngine, HybridSearchEngine, HybridSearchResult,
    LegalTokenizer, MetadataConflictError, RetrievalError, SearchResult,
    reciprocal_rank_fusion,
)
from backend.src.vectorize import QdrantVectorManager
from tests.test_bm25_search import document, write_source


def result(doc, score=0.5, source="dense"):
    return SearchResult(doc["chunk_id"], doc["chunk_text"], score, copy.deepcopy(doc), source=source)


def fusion(dense, bm25, documents, **kwargs):
    return reciprocal_rank_fusion(dense, bm25,
        canonical_documents={doc["chunk_id"]: doc for doc in documents}, **kwargs)


def test_exact_rrf_formula_ranks_two_and_five():
    docs = [document(str(i)) for i in range(7)]
    dense = [result(docs[0]), result(docs[6])]
    lexical = [result(docs[i]) for i in (1, 2, 3, 4, 6)]
    rows = fusion(dense, lexical, docs)
    shared = next(row for row in rows if row.chunk_id == "6")
    assert shared.dense_rank == 2 and shared.bm25_rank == 5
    assert shared.rrf_score == pytest.approx(1 / 62 + 1 / 65, rel=1e-15)
    assert shared.score == shared.rrf_score


def test_one_based_ranks_and_single_branch_members_retained():
    a, b, c = [document(k) for k in "abc"]
    rows = fusion([result(a), result(b)], [result(a), result(c)], [a, b, c])
    assert [r.chunk_id for r in rows] == ["a", "b", "c"]
    assert rows[0].score == pytest.approx(2 / 61)
    assert rows[1].score == pytest.approx(1 / 62)
    assert rows[1].dense_rank == 2 and rows[1].bm25_rank is None
    assert rows[2].dense_rank is None and rows[2].bm25_rank == 2


def test_fusion_does_not_add_or_normalize_raw_scores():
    a, b = [document(k) for k in "ab"]
    rows = fusion([result(a, 9999), result(b, 9998)], [result(b, -10000)], [a, b])
    assert rows[0].chunk_id == "b"
    assert rows[0].score == pytest.approx(1 / 62 + 1 / 61)
    assert rows[0].dense_score == 9998 and rows[0].bm25_score == -10000


def test_merge_only_by_chunk_id_not_text_article_or_law():
    a, b = document("a"), document("b")
    assert a["chunk_text"] == b["chunk_text"]
    rows = fusion([result(a)], [result(b)], [a, b])
    assert {r.chunk_id for r in rows} == {"a", "b"}
    assert len(rows) == 2


def test_duplicate_ids_contribute_once_at_first_original_rank(caplog):
    a, b = document("a"), document("b")
    with caplog.at_level(logging.WARNING):
        rows = fusion([result(a), result(a), result(b)], [result(a), result(a)], [a, b])
    assert len(rows) == 2
    assert rows[0].chunk_id == "a" and rows[0].score == pytest.approx(2 / 61)
    assert rows[1].dense_rank == 3 and rows[1].score == pytest.approx(1 / 63)
    assert "retained first original rank" in caplog.text


@pytest.mark.parametrize("branch", ["dense", "bm25", "duplicate"])
def test_metadata_conflicts_fail_instead_of_overwriting(branch):
    a = document("a")
    bad = result(a)
    bad.metadata["section"]["extra"].append("conflict")
    dense, lexical = [result(a)], [result(a)]
    if branch == "dense": dense = [bad]
    elif branch == "bm25": lexical = [bad]
    else: dense.append(bad)
    with pytest.raises(MetadataConflictError, match="metadata conflict"):
        fusion(dense, lexical, [a])


def test_unknown_chunk_or_mismatched_text_fails():
    a = document("a")
    with pytest.raises(MetadataConflictError, match="Unknown"):
        fusion([result(document("unknown"))], [], [a])
    bad = SearchResult("a", "Changed text", 1, copy.deepcopy(a))
    with pytest.raises(MetadataConflictError):
        fusion([bad], [], [a])


def test_metadata_comparison_distinguishes_booleans_and_numbers():
    a = document("a")
    bad = result(a)
    bad.metadata["section"]["extra"][0] = True
    assert bad.metadata == a  # Python equality alone would miss this conflict.
    with pytest.raises(MetadataConflictError):
        fusion([bad], [], [a])


def test_metadata_preservation_and_no_input_mutation():
    a = document("a", document_number="UNIT", clause_number=2, point="đ", content="extra field",
                 provenance={"nested": [1, 2]})
    before = copy.deepcopy(a)
    dense = [result(a)]
    lexical = [result(a)]
    rows = fusion(dense, lexical, [a])
    assert rows[0].metadata == a
    assert isinstance(rows[0], SearchResult) and isinstance(rows[0], HybridSearchResult)
    assert rows[0].to_dict()["rrf_score"] == pytest.approx(2 / 61)
    rows[0].metadata["provenance"]["nested"].append(3)
    assert a == dense[0].metadata == lexical[0].metadata == before


@pytest.mark.parametrize("top_k,expected", [(15, 15), (100, 15), (3, 3), (0, 0), (-1, 0)])
def test_final_maximum_15(top_k, expected):
    docs = [document(f"{i:02}") for i in range(40)]
    rows = fusion([result(d) for d in docs[:20]], [result(d) for d in docs[20:]], docs, top_k=top_k)
    assert len(rows) == expected
    assert len({r.chunk_id for r in rows}) == len(rows)


@pytest.mark.parametrize("have_dense,have_bm25", [(True, False), (False, True), (False, False)])
def test_empty_branch_lists(have_dense, have_bm25):
    a = document("a")
    rows = fusion([result(a)] if have_dense else [], [result(a)] if have_bm25 else [], [a])
    assert len(rows) == int(have_dense or have_bm25)


def test_repeatable_ties():
    a, b = document("a"), document("b")
    rows = fusion([result(b)], [result(a)], [a, b])
    assert [r.chunk_id for r in rows] == ["a", "b"]
    assert rows == fusion([result(b)], [result(a)], [a, b])


@pytest.mark.parametrize("score", [float("nan"), float("inf"), -float("inf"), True])
def test_invalid_branch_scores_rejected(score):
    a = document("a")
    with pytest.raises(RetrievalError, match="score"):
        fusion([result(a, score)], [], [a])


@pytest.fixture
def bm25(tmp_path):
    rows = [document(f"other-{i}", "Hợp đồng lao động hợp đồng lao động.", domain="outside") for i in range(25)]
    rows.extend([document("within", "Hợp đồng lao động.", domain="custom_domain"),
                 document("fee", "Học phí đại học.", domain="another_domain")])
    rows.extend(document(f"unrelated-{i}", "Quyền tài sản dân sự.", domain="outside") for i in range(50))
    return BM25SearchEngine.build(write_source(tmp_path / "chunks.jsonl", rows), progress=False)


def test_bm25_scope_before_topk_without_reindexing(bm25, monkeypatch):
    docs_before, tokens_before = bm25.documents, bm25.tokenized_corpus
    assert bm25.search("hợp đồng lao động", 1)[0].metadata["domain"] == "outside"
    assert "within" not in {r.chunk_id for r in bm25.search("hợp đồng lao động", 20)}
    monkeypatch.setattr(bm25._bm25, "get_scores", lambda *args: pytest.fail("scored global candidates"))
    rows = bm25.search("hợp đồng lao động", 1, domain="custom_domain")
    assert [r.chunk_id for r in rows] == ["within"]
    assert bm25.search("hợp đồng lao động", 20, domain="unknown") == []
    assert bm25.documents == docs_before and bm25.tokenized_corpus == tokens_before


class FakeEncoder:
    max_seq_length = 8192

    def __init__(self):
        self.inputs = []
        self.options = []
        self.length = 10
        self.vector = np.eye(1, 1024, dtype=np.float32)
        self._modules = {"pooling": SimpleNamespace(pooling_mode_cls_token=True, pooling_mode_mean_tokens=False)}

    def tokenizer(self, texts, **kwargs):
        assert kwargs == {"truncation": False, "padding": False, "return_length": True}
        return {"length": [self.length]}

    def encode(self, texts, **kwargs):
        self.inputs.extend(texts)
        self.options.append(kwargs)
        return self.vector


class ReadOnlyClient:
    def __init__(self, rows):
        self.rows = rows
        self.calls = []
        self.failure = None

    def search(self, **kwargs):
        self.calls.append(kwargs)
        if self.failure:
            raise self.failure
        return [models.ScoredPoint(id=import_data.point_id(row["chunk_id"]), score=0.9 - i / 100,
                                   version=1, payload=copy.deepcopy(row)) for i, row in enumerate(self.rows)]


class FakeManager:
    collection_name = import_data.COLLECTION
    _call = staticmethod(QdrantVectorManager._call)

    def __init__(self, rows):
        self.client = ReadOnlyClient(rows)
        self.info = {"vector_size": 1024, "distance": "Cosine", "payload_schema": {"domain": "keyword"}}
        self.closed = False

    def get_collection_info(self):
        return copy.deepcopy(self.info)

    def close(self):
        self.closed = True


@pytest.mark.parametrize("domain", [None, "custom_domain"])
def test_dense_qdrant_query_filter_and_only_query_encoded(domain):
    row = document("a", domain="custom_domain")
    manager, encoder = FakeManager([row]), FakeEncoder()
    dense = DenseSearchEngine(manager, encoder)
    query = "  Hợp đồng gốc, không thêm prompt  "
    rows = dense.search(query, 20, domain=domain)
    call = manager.client.calls[0]
    assert call["collection_name"] == import_data.COLLECTION
    assert call["limit"] == 20 and call["with_payload"] and not call["with_vectors"]
    assert call["search_params"].exact is True
    if domain is None: assert call["query_filter"] is None
    else:
        assert call["query_filter"].must[0].key == "domain"
        assert call["query_filter"].must[0].match.value == domain
    assert len(call["query_vector"]) == 1024
    assert encoder.inputs == [query]
    assert encoder.options[0]["normalize_embeddings"] is True
    assert encoder.options[0]["precision"] == "float32" and encoder.options[0]["prompt"] == ""
    assert rows[0].metadata == row and rows[0].source == "dense"
    dense.close()
    assert not manager.closed  # Injected connection is caller-owned.


def test_dense_uses_import_collection_and_pinned_local_model(monkeypatch):
    manager, encoder = FakeManager([]), FakeEncoder()
    options, connections = [], []
    def manager_factory(**kwargs):
        connections.append(kwargs)
        return manager
    def model_factory(**kwargs):
        options.append(kwargs)
        return encoder
    from backend.src import vectorize
    monkeypatch.setattr(vectorize, "QdrantVectorManager", manager_factory)
    monkeypatch.setattr(import_data, "load_model", model_factory)
    with DenseSearchEngine() as dense:
        dense.search("query")
        dense.search("query again")
    assert connections == [{"collection_name": import_data.COLLECTION}]
    assert options == [{"revision": import_data.MODEL_REVISION, "device": module_settings_device(),
                        "model_cache": None, "local_files_only": True, "inference_dtype": "float32"}]
    assert manager.closed


def module_settings_device():
    from backend.src.config import settings
    return settings.EMBEDDING_DEVICE


def test_missing_pooling_config_never_silently_uses_mean_pooling(monkeypatch):
    from backend.src import vectorize
    manager, encoder = FakeManager([]), FakeEncoder()
    encoder._modules["pooling"].pooling_mode_cls_token = False
    encoder._modules["pooling"].pooling_mode_mean_tokens = True
    monkeypatch.setattr(vectorize, "QdrantVectorManager", lambda **kw: manager)
    monkeypatch.setattr(import_data, "load_model", lambda **kw: encoder)
    dense = DenseSearchEngine()
    for _ in range(2):
        with pytest.raises(RetrievalError, match="pooling configuration"):
            dense.search("query")
    assert encoder.inputs == []
    assert manager.client.calls == []


@pytest.mark.parametrize("fault", ["wrong_domain", "dimension", "nan", "zero", "long_query", "transport", "schema", "collection"])
def test_dense_failure_is_logged_and_explicit(fault, caplog):
    manager, encoder = FakeManager([document("a", domain="custom_domain")]), FakeEncoder()
    if fault == "wrong_domain": manager.client.rows[0]["domain"] = "outside"
    elif fault == "dimension": encoder.vector = np.eye(1, 10, dtype=np.float32)
    elif fault == "nan": encoder.vector[0, 0] = np.nan
    elif fault == "zero": encoder.vector[:] = 0
    elif fault == "long_query": encoder.length = 9000
    elif fault == "transport": manager.client.failure = httpx.ConnectError("private-key-in-exception")
    elif fault == "schema": manager.info["vector_size"] = 12
    elif fault == "collection": manager.collection_name = "wrong"
    with caplog.at_level(logging.ERROR), pytest.raises(RetrievalError):
        DenseSearchEngine(manager, encoder).search("private-query", domain="custom_domain")
    assert "Dense retrieval failed" in caplog.text
    assert "private-key-in-exception" not in caplog.text and "private-query" not in caplog.text


class StubBranch:
    def __init__(self, rows):
        self.rows = rows
        self.calls = []

    def search(self, query, top_k, *, domain=None):
        self.calls.append((query, top_k, domain))
        return copy.deepcopy(self.rows)


@pytest.mark.parametrize("domain", [None, "custom_domain", "another_domain", "unknown"])
def test_hybrid_consistent_domain_and_both_top20(bm25, domain, caplog):
    dense_rows = [result(doc) for doc in bm25.documents if domain is None or doc["domain"] == domain][:20]
    dense = StubBranch(dense_rows)
    engine = HybridSearchEngine(bm25, dense)
    with caplog.at_level(logging.DEBUG):
        rows = engine.search("hợp đồng lao động", domain)
    assert dense.calls == [("hợp đồng lao động", 20, domain)]
    assert len(rows) <= 15
    assert all(domain is None or row.metadata["domain"] == domain for row in rows)
    assert "query_sha256=" in caplog.text and "merged=" in caplog.text
    assert "dense_only=" in caplog.text and "bm25_only=" in caplog.text and "both=" in caplog.text
    assert "hợp đồng lao động" not in caplog.text


@pytest.mark.parametrize("name", ["dense", "bm25"])
def test_hybrid_branch_failure_does_not_return_partial_data(bm25, name, monkeypatch, caplog):
    dense = StubBranch([result(bm25.documents[0])])
    engine = HybridSearchEngine(bm25, dense)
    def fail(*args, **kwargs):
        raise RuntimeError("sensitive-server-info")
    monkeypatch.setattr(dense if name == "dense" else bm25, "search", fail)
    with caplog.at_level(logging.ERROR), pytest.raises(RetrievalError, match=name):
        engine.search("query")
    assert f"branch={name} failed" in caplog.text and "sensitive-server-info" not in caplog.text


def test_hybrid_rejects_branch_domain_violation_and_stale_source(bm25):
    dense = StubBranch([result(bm25.documents[0])])
    engine = HybridSearchEngine(bm25, dense)
    with pytest.raises(MetadataConflictError, match="different domain"):
        engine.search("hợp đồng", "custom_domain")
    bm25.source.write_bytes(bm25.source.read_bytes() + b" ")
    with pytest.raises(RetrievalError, match="source validation failed"):
        engine.search("hợp đồng")


def test_hybrid_rejects_oversized_branch(bm25):
    dense = StubBranch([result(doc) for doc in bm25.documents[:21]])
    with pytest.raises(RetrievalError, match="top-20 contract"):
        HybridSearchEngine(bm25, dense).search("hợp đồng")


@pytest.mark.parametrize("query,top_k", [("", 15), (" \t", 15), ("q", 0), ("q", -1)])
def test_empty_inputs_do_not_load_or_call_retrievers(query, top_k, monkeypatch):
    monkeypatch.setattr(module, "_get_dense_engine", lambda: pytest.fail("loaded Dense"))
    monkeypatch.setattr(module, "_get_bm25_engine", lambda: pytest.fail("loaded BM25"))
    assert module.hybrid_search(query, top_k=top_k) == []
    assert module.dense_search(query, top_k=top_k) == []
    assert module.bm25_search(query, top_k=top_k) == []


@pytest.mark.parametrize("domain", ["", " ", 1, False])
def test_invalid_domain_rejected(domain):
    with pytest.raises(ValueError, match="domain"):
        module.hybrid_search("q", domain=domain)


def test_public_apis_delegate_to_existing_engines(bm25, monkeypatch):
    dense = StubBranch([])
    monkeypatch.setattr(module, "_default_engine", bm25)
    monkeypatch.setattr(module, "_default_dense_engine", dense)
    monkeypatch.setattr(module, "_default_hybrid_engine", None)
    assert module.bm25_search("hợp đồng", domain="custom_domain")[0].chunk_id == "within"
    rows = module.hybrid_search("hợp đồng", "custom_domain")
    assert [r.chunk_id for r in rows] == ["within"]
    assert module.dense_search("q", domain="custom_domain") == []


def snapshot_collection(manager, canonical=None):
    """All point IDs/payloads/vectors; sorted fingerprints verify no writes."""
    fingerprints = {}
    offset = None
    while True:
        records, offset = manager.client.scroll(collection_name=manager.collection_name,
            limit=128, offset=offset, with_payload=True, with_vectors=True)
        for record in records:
            key = str(record.id)
            assert key not in fingerprints
            if canonical is not None:
                chunk_id = record.payload["chunk_id"]
                assert key == import_data.point_id(chunk_id)
                assert module._canonical(record.payload) == module._canonical(canonical[chunk_id])
                assert np.asarray(record.vector).shape == (1024,)
                assert np.isfinite(record.vector).all()
            fingerprints[key] = hashlib.sha256(module._canonical(
                {"payload": record.payload, "vector": record.vector})).hexdigest()
        if offset is None:
            break
    count = manager.client.count(collection_name=manager.collection_name, exact=True).count
    assert count == len(fingerprints)
    return {"schema": manager.get_collection_info(), "count": count, "points": fingerprints}


@pytest.mark.skipif(os.getenv("RUN_HYBRID_INTEGRATION") != "1", reason="Opt-in: real Qdrant and cached pinned BGE-M3 model")
def test_live_hybrid_source_metadata_domain_and_rrf(monkeypatch, tmp_path):
    """Never create/write any collection, point, corpus vector or BM25 artifact."""
    from unittest.mock import patch
    source_before = module.DEFAULT_SOURCE.read_bytes()
    artifact_before = module.DEFAULT_INDEX.read_bytes()
    bm25 = BM25SearchEngine.load_index()
    canonical = {doc["chunk_id"]: doc for doc in bm25.documents}
    request_log = []
    query_records = []
    with QdrantVectorManager(collection_name=import_data.COLLECTION) as manager:
        before = snapshot_collection(manager, canonical)
        assert before["count"] == len(canonical)
        # Observe the real HTTP transport; permit read/search POST endpoints only.
        original_send = httpx.Client.send
        def observe(client, request, *args, **kwargs):
            request_log.append({"method": request.method, "path": request.url.path})
            assert request.method == "GET" or (
                request.method == "POST" and request.url.path.endswith(("/points/search", "/points/scroll", "/points/count")))
            return original_send(client, request, *args, **kwargs)
        monkeypatch.setattr(BM25SearchEngine, "build", lambda *a, **k: pytest.fail("BM25 rebuild forbidden"))
        monkeypatch.setattr(LegalTokenizer, "document_tokens", lambda *a, **k: pytest.fail("corpus retokenization forbidden"))
        with patch.object(httpx.Client, "send", observe):
            dense = DenseSearchEngine(manager)
            monkeypatch.setattr(module, "_default_engine", bm25)
            monkeypatch.setattr(module, "_default_dense_engine", dense)
            monkeypatch.setattr(module, "_default_hybrid_engine", None)
            for query, domain in [("hợp đồng lao động", None), ("hợp đồng lao động", "labor"),
                                  ("học phí đại học", "education"), ("tiền đặt cọc", "housing"),
                                  ("Điều 115", None), ("Khoản 2 Điều 20", "labor"),
                                  ("hợp đồng lao động", "domain_not_in_source")]:
                d = dense.search(query, 20, domain=domain)
                b = bm25.search(query, 20, domain=domain)
                expected = fusion(d, b, list(canonical.values()))
                actual = module.hybrid_search(query, domain)
                assert actual == expected
                assert len(d) <= 20 and len(b) <= 20 and len(actual) <= 15
                assert len({r.chunk_id for r in actual}) == len(actual)
                for row in [*d, *b, *actual]:
                    assert module._canonical(row.metadata) == module._canonical(canonical[row.chunk_id])
                    assert row.chunk_text == canonical[row.chunk_id]["chunk_text"]
                    assert domain is None or row.metadata["domain"] == domain
                for row in actual:
                    score = (1 / (60 + row.dense_rank) if row.dense_rank else 0)
                    score += (1 / (60 + row.bm25_rank) if row.bm25_rank else 0)
                    assert row.score == pytest.approx(score, rel=1e-15)
                if domain != "domain_not_in_source": assert actual
                else: assert d == b == actual == []
                if query == "hợp đồng lao động" and domain in (None, "labor"):
                    assert len(d) == len(b) == 20 and len(actual) == 15
                query_records.append({"query": query, "domain": domain, "dense_count": len(d),
                    "bm25_count": len(b), "final_count": len(actual),
                    "both": len({r.chunk_id for r in d} & {r.chunk_id for r in b}),
                    "dense_ids": [r.chunk_id for r in d], "bm25_ids": [r.chunk_id for r in b],
                    "results": [r.to_dict() for r in actual]})
            after = snapshot_collection(manager, canonical)
        assert before == after
    assert module.DEFAULT_SOURCE.read_bytes() == source_before
    assert module.DEFAULT_INDEX.read_bytes() == artifact_before
    record = {"source_sha256": hashlib.sha256(source_before).hexdigest(),
              "bm25_artifact_sha256": hashlib.sha256(artifact_before).hexdigest(),
              "collection_before": before, "collection_after": after,
              "queries": query_records, "http_requests": request_log}
    path = Path(os.getenv("HYBRID_VERIFICATION_PATH", str(tmp_path / "hybrid_verification.json")))
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
