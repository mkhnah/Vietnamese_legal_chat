"""Lexical unit tests and read-only integration against the real legal corpus."""

from collections import Counter
import copy
import gzip
import hashlib
import json

import numpy as np
import pytest
from rank_bm25 import BM25Okapi

from backend.src import search as module
from backend.src.search import (
    BM25IndexError, BM25SearchEngine, CorpusValidationError, LegalTokenizer,
    SearchResult, StaleIndexError, read_corpus,
)


def document(chunk_id="a", text="Hợp đồng lao động không được trái pháp luật.", **changes):
    return {"chunk_id": chunk_id, "chunk_text": text, "law_id": "45/2019/QH14",
            "law_name": "Unit fixture", "domain": "labor", "article_number": 20,
            "clause_ids": [1, 2], "point_ids": ["a", "b"],
            "section": {"title": "Nested fixture", "extra": [1, None]},
            "status": "unit", **changes}


def write_source(path, documents):
    path.write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in documents), encoding="utf-8")
    return path


@pytest.fixture
def source(tmp_path):
    return write_source(tmp_path / "chunks.jsonl", [
        document("b"), document("a"),
        document("deposit", "Tiền đặt cọc bảo đảm giao kết hợp đồng.", law_id="91/2015/QH13", article_number=328),
        document("fee", "Học phí đại học và chi phí giáo dục.", law_id="81/2021/NĐ-CP", article_number=10),
        document("leave", "Điều 115. Nghỉ việc riêng không hưởng lương.", article_number=115),
    ])


@pytest.fixture
def engine(source):
    return BM25SearchEngine.build(source, progress=False)


@pytest.fixture(scope="module")
def tokenizer():
    return LegalTokenizer()


@pytest.mark.parametrize("phrase,expected", [
    ("học phí đại học", {"học_phí", "đại_học", "học", "phí", "đại"}),
    ("tiền đặt cọc", {"tiền", "đặt", "cọc"}),
    ("hợp đồng lao động", {"hợp_đồng", "lao_động", "hợp", "đồng", "lao", "động"}),
    ("quyền yêu cầu", {"quyền", "yêu_cầu", "yêu", "cầu"}),
    ("nghĩa vụ dân sự", {"nghĩa_vụ", "dân_sự", "nghĩa", "vụ", "dân", "sự"}),
    ("xử lý kỷ luật lao động", {"xử_lý", "kỷ_luật", "lao_động", "xử", "lý", "kỷ", "luật"}),
    ("không chưa trừ", {"không", "chưa", "trừ"}),
])
def test_vietnamese_terms(tokenizer, phrase, expected):
    assert expected <= set(tokenizer.tokenize(phrase))
    assert tokenizer.tokenize(phrase) == tokenizer.tokenize("  " + phrase.upper() + "\n ")


def test_compound_syllables_not_two_whole_streams(tokenizer):
    counts = Counter(tokenizer.tokenize("học phí đại học"))
    assert counts == {"học_phí": 1, "học": 2, "phí": 1, "đại_học": 1, "đại": 1}
    assert "hoc" not in counts


@pytest.mark.parametrize("code", ["45/2019/QH14", "145/2020/NĐ-CP", "91/2015/QH13", "2699/QĐ-BCT"])
def test_document_codes(tokenizer, code):
    tokens = tokenizer.tokenize(code)
    assert tokens.count(code.casefold()) == 1
    assert tokens == tokenizer.tokenize(code.replace("/", " / ").replace("-", " – "))
    for part in code.casefold().replace("-", "/").split("/"):
        assert part in tokens


def test_legal_structure_and_numeric_boundaries(tokenizer):
    tokens = tokenizer.tokenize("Khoản 2 Điều 20, điểm a; Điều 115")
    assert {"khoản:2", "điều:20", "điểm:a", "điều:115", "khoản:2@điều:20"} <= set(tokens)
    assert "điều:20" not in tokenizer.tokenize("Điều 200")
    assert "điều:115" not in tokenizer.tokenize("Số tiền 115 đồng")
    assert "1.000.000" in tokenizer.tokenize("1.000.000 đồng")


def test_metadata_anchors_supplement_without_repetition_or_invented_point_parent(tokenizer):
    row = document(text="Khoản 2 Điều 20. Quy định về hợp đồng.")
    tokens = tokenizer.document_tokens(row)
    assert tokens.count("điều:20") == 1
    assert tokens.count("khoản:2@điều:20") == 1
    assert "điểm:a" in tokens
    assert not any("điểm:a@khoản:" in token for token in tokens)


def test_read_all_rows_and_preserve_metadata(source):
    docs, fingerprint = read_corpus(source)
    assert len(docs) == 5
    assert docs[0] == json.loads(source.read_text().split("\n")[0])
    assert fingerprint == hashlib.sha256(source.read_bytes()).hexdigest()


def test_utf8_line_separator_is_content_not_new_jsonl_row(tmp_path):
    row = document(text="Giữ nguyên\u2028nội dung có dấu.")
    docs, _ = read_corpus(write_source(tmp_path / "chunks.jsonl", [row]))
    assert docs == [row]


@pytest.mark.parametrize("raw", ["", "\n", "{}\n", "[]\n", "not json\n", "{\"a\":1,\"a\":2}\n"])
def test_empty_or_malformed_corpus(tmp_path, raw):
    source = tmp_path / "bad.jsonl"
    source.write_text(raw)
    with pytest.raises(CorpusValidationError):
        read_corpus(source)


@pytest.mark.parametrize("field,value", [
    ("chunk_id", None), ("chunk_text", " "), ("law_id", ""), ("law_name", 3),
    ("domain", None), ("article_number", False), ("article_number", 0),
    ("clause_ids", "2"), ("point_ids", [None]),
])
def test_missing_or_wrong_field(tmp_path, field, value):
    row = document(**{field: value}) if field != "chunk_text" else document(text=value)
    with pytest.raises(CorpusValidationError, match=field):
        read_corpus(write_source(tmp_path / "bad.jsonl", [row]))


def test_duplicate_chunk_id_fails_whole_build(tmp_path):
    source = write_source(tmp_path / "duplicate.jsonl", [document(), document(text="Khác nội dung.")])
    with pytest.raises(CorpusValidationError, match="Duplicate chunk_id"):
        BM25SearchEngine.build(source, progress=False)


@pytest.mark.parametrize("number", ["NaN", "Infinity", "1e400"])
def test_nonfinite_extra_metadata_is_invalid(tmp_path, number):
    source = tmp_path / "nonfinite.jsonl"
    source.write_text(json.dumps(document())[:-1] + ', "extra": ' + number + '}\n')
    with pytest.raises(CorpusValidationError):
        read_corpus(source)


def test_annex_article_label_not_cast(tmp_path):
    row = document(article_number="PL-I")
    assert read_corpus(write_source(tmp_path / "annex.jsonl", [row]))[0][0] == row


def test_real_bm25_scores_and_stable_ties(engine):
    assert isinstance(engine._bm25, BM25Okapi)
    query = "hợp đồng lao động"
    reference = BM25Okapi([list(row) for row in engine.tokenized_corpus])
    tokens = list(dict.fromkeys(engine.tokenizer.tokenize(query)))
    scores = reference.get_scores(tokens)
    results = engine.search(query)
    assert results[0].chunk_id == "a"
    assert results[1].chunk_id == "b"
    docs = engine.documents
    for row in results:
        index = next(i for i, doc in enumerate(docs) if doc["chunk_id"] == row.chunk_id)
        assert row.score == pytest.approx(scores[index])
    assert [r.score for r in results] == sorted([r.score for r in results], reverse=True)
    assert results == engine.search(query)


def test_small_corpus_negative_bm25_match_not_hidden(tmp_path):
    engine = BM25SearchEngine.build(write_source(tmp_path / "one.jsonl", [document()]), progress=False)
    results = engine.search("hợp đồng")
    assert len(results) == 1 and results[0].score < 0
    assert engine.search("zzznomatchzzz") == []


@pytest.mark.parametrize("top_k", [0, -1, -10])
def test_nonpositive_top_k(engine, top_k):
    assert engine.search("hợp đồng", top_k) == []


@pytest.mark.parametrize("query", ["", " \n\t", "...,;!"])
def test_empty_query(engine, query):
    assert engine.search(query) == []


def test_top_k_types_and_nonfinite_scores(engine, monkeypatch):
    assert len(engine.search("hợp đồng", 1)) == 1
    assert len(engine.search("hợp đồng", 1000)) <= 5
    with pytest.raises(TypeError):
        engine.search(None)
    with pytest.raises(TypeError):
        engine.search("hợp đồng", 1.5)
    monkeypatch.setattr(engine._bm25, "get_scores", lambda query: np.array([np.nan, np.inf, -np.inf, 1., 0.]))
    assert all(np.isfinite(row.score) for row in engine.search("hợp đồng"))


def test_structured_references_filter_owners_and_code(engine):
    assert {r.chunk_id for r in engine.search("Khoản 2 Điều 20")} == {"a", "b"}
    assert [r.chunk_id for r in engine.search("Điều 115")] == ["leave"]
    assert engine.search("Điều 1150") == []
    assert {r.metadata["law_id"] for r in engine.search("45/2019/QH14")} == {"45/2019/QH14"}
    assert engine.search("45/9999/QH14") == []


def test_natural_language_query_can_match_cross_reference(tmp_path):
    source = write_source(tmp_path / "cross-reference.jsonl", [
        document("ref", "Chế độ nghỉ theo Điều 115 áp dụng khi kết hôn.", article_number=10),
        document("own", "Điều 115. Nghỉ việc riêng.", article_number=115),
    ])
    engine = BM25SearchEngine.build(source, progress=False)
    assert [r.chunk_id for r in engine.search("Điều 115")] == ["own"]
    assert "ref" in {r.chunk_id for r in engine.search("kết hôn Điều 115")}


def test_result_metadata_and_corpus_are_independent_copies(engine):
    before = copy.deepcopy(engine.documents)
    source_hash = hashlib.sha256(engine.source.read_bytes()).hexdigest()
    row = engine.search("hợp đồng", 1)[0]
    assert isinstance(row, SearchResult) and row.text == row.chunk_text
    assert row.metadata == next(d for d in before if d["chunk_id"] == row.chunk_id)
    row.metadata["section"]["extra"].append("mutation")
    docs = engine.documents
    docs[0]["chunk_text"] = "mutated"
    assert engine.documents == before
    assert hashlib.sha256(engine.source.read_bytes()).hexdigest() == source_hash


def test_save_load_complete_without_retokenize_or_refit(engine, tmp_path, monkeypatch):
    path = engine.save_index(tmp_path / "index.json.gz")
    expected = engine.search("học phí đại học")
    monkeypatch.setattr(LegalTokenizer, "document_tokens", lambda *args: pytest.fail("retokenized corpus"))
    monkeypatch.setattr(BM25Okapi, "__init__", lambda *args, **kwargs: pytest.fail("refitted BM25"))
    loaded = BM25SearchEngine.load_index(path, source=engine.source)
    assert loaded.tokenized_corpus == engine.tokenized_corpus
    assert loaded.documents == engine.documents
    assert loaded.search("học phí đại học") == expected
    assert loaded.built_at_utc == engine.built_at_utc


def test_source_changed_after_build_or_load(engine, tmp_path):
    path = engine.save_index(tmp_path / "index.json.gz")
    loaded = BM25SearchEngine.load_index(path, source=engine.source)
    engine.source.write_bytes(engine.source.read_bytes().rstrip(b"\n"))
    with pytest.raises(StaleIndexError):
        engine.search("hợp đồng")
    with pytest.raises(StaleIndexError):
        loaded.search("hợp đồng")
    # A valid formatting-only source change still invalidates the fingerprint.
    with pytest.raises(StaleIndexError):
        BM25SearchEngine.load_index(path, source=engine.source)


def test_missing_artifact_is_explicit_error(source, tmp_path):
    with pytest.raises(BM25IndexError, match="rebuild explicitly"):
        BM25SearchEngine.load_index(tmp_path / "missing.json.gz", source=source)


def rewrite_artifact(path, mutate, *, checksum=True):
    envelope = json.loads(gzip.decompress(path.read_bytes()))
    mutate(envelope["payload"])
    if checksum:
        envelope["sha256"] = hashlib.sha256(module._canonical(envelope["payload"])).hexdigest()
    path.write_bytes(gzip.compress(module._canonical(envelope)))


@pytest.mark.parametrize("damage", ["truncated", "notgzip", "checksum", "schema", "tokenizer", "dependency",
                                         "documents", "tokens", "frequencies", "count_type", "idf", "missing"])
def test_corrupt_or_incompatible_index_fails(engine, tmp_path, damage):
    path = engine.save_index(tmp_path / "index.json.gz")
    if damage == "truncated":
        path.write_bytes(path.read_bytes()[:30])
    elif damage == "notgzip":
        path.write_text("not an index")
    else:
        mutations = {
            "checksum": lambda p: p.update(built_at_utc="changed"),
            "schema": lambda p: p.update(schema_version=999),
            "tokenizer": lambda p: p["tokenizer"].update(version="unknown"),
            "dependency": lambda p: p.update(rank_bm25_version="unknown"),
            "documents": lambda p: p["documents"].reverse(),
            "tokens": lambda p: p["tokenized_corpus"].pop(),
            "frequencies": lambda p: p["bm25"]["doc_freqs"][0].clear(),
            "count_type": lambda p: p["bm25"].update(corpus_size=5.0),
            "idf": lambda p: p["bm25"]["idf"].update({next(iter(p["bm25"]["idf"])): 999.}),
            "missing": lambda p: p.pop("bm25"),
        }
        rewrite_artifact(path, mutations[damage], checksum=damage != "checksum")
    with pytest.raises(BM25IndexError):
        BM25SearchEngine.load_index(path, source=engine.source)


def test_atomic_save_failure_keeps_previous_and_source(engine, tmp_path, monkeypatch):
    path = engine.save_index(tmp_path / "index.json.gz")
    before, source_before = path.read_bytes(), engine.source.read_bytes()
    def fail_replace(*args):
        raise OSError("simulated interruption before replace")
    monkeypatch.setattr(module.os, "replace", fail_replace)
    with pytest.raises(OSError):
        engine.save_index(path)
    assert path.read_bytes() == before
    assert engine.source.read_bytes() == source_before
    assert not list(tmp_path.glob(".index.json.gz.*"))
    with pytest.raises(BM25IndexError, match="overwrite"):
        engine.save_index(engine.source)


@pytest.mark.parametrize("params", [{"k1": 0}, {"b": 2}, {"epsilon": -1}, {"k1": float("nan")}])
def test_invalid_parameters(source, params):
    with pytest.raises(BM25IndexError):
        BM25SearchEngine.build(source, progress=False, **params)


def test_custom_parameters_round_trip(source, tmp_path):
    engine = BM25SearchEngine.build(source, k1=1.2, b=0.6, epsilon=0.1, progress=False)
    path = engine.save_index(tmp_path / "custom.json.gz")
    loaded = BM25SearchEngine.load_index(path, source=source)
    assert loaded.search("hợp đồng") == engine.search("hợp đồng")
    assert (loaded._bm25.k1, loaded._bm25.b, loaded._bm25.epsilon) == (1.2, 0.6, 0.1)


def test_public_api_lazy_load_empty_and_stale(engine, monkeypatch):
    monkeypatch.setattr(module, "_default_engine", None)
    calls = []
    def load():
        calls.append(1)
        return engine
    monkeypatch.setattr(BM25SearchEngine, "load_index", load)
    assert module.bm25_search(" ") == []
    assert module.bm25_search("hợp đồng", 0) == []
    assert not calls
    assert module.bm25_search("hợp đồng", 1) == engine.search("hợp đồng", 1)
    module.bm25_search("học phí", 1)
    assert calls == [1]
    engine.source.write_text(engine.source.read_text() + " ")
    with pytest.raises(StaleIndexError):
        module.bm25_search("hợp đồng")


@pytest.fixture(scope="module")
def real_engine():
    if not module.DEFAULT_SOURCE.is_file():
        pytest.skip("Real legal corpus is not distributed in git; provide legal_chunks.jsonl")
    if module.DEFAULT_INDEX.is_file():
        return BM25SearchEngine.load_index()
    return BM25SearchEngine.build(progress=False)


@pytest.mark.parametrize("query", ["Điều 115", "Điều 20", "học phí đại học", "tiền đặt cọc",
                                         "hợp đồng lao động", "45/2019/QH14", "Khoản 2 Điều 20"])
def test_actual_legal_queries_content_and_metadata(real_engine, query):
    results = real_engine.search(query, 15)
    assert results
    source_by_id = {doc["chunk_id"]: doc for doc in real_engine.documents}
    assert len(source_by_id) == len(real_engine.tokenized_corpus)
    for result in results:
        assert result.metadata == source_by_id[result.chunk_id]
        assert result.chunk_text == source_by_id[result.chunk_id]["chunk_text"]
        assert np.isfinite(result.score)
    if query in ("Điều 115", "Điều 20", "Khoản 2 Điều 20"):
        article = 115 if query == "Điều 115" else 20
        assert all(result.metadata["article_number"] == article for result in results)
        assert len({result.metadata["law_id"] for result in results}) >= 2
        # Continuation chunks carry uppercase ĐIỀU in their source header.
        assert all(f"điều {article}" in result.chunk_text.casefold() for result in results)
        if query == "Khoản 2 Điều 20":
            assert all(2 in result.metadata["clause_ids"] for result in results)
    elif query == "45/2019/QH14":
        assert all(r.metadata["law_id"] == query and query in r.chunk_text for r in results)
    elif query == "học phí đại học":
        assert results[0].metadata["domain"] == "education"
        assert "học phí" in results[0].chunk_text.casefold()
        assert "đại học" in results[0].chunk_text.casefold()
    elif query == "tiền đặt cọc":
        assert any(r.metadata["law_id"] == "91/2015/QH13" and r.metadata["article_number"] == 328
                   and "đặt cọc" in r.chunk_text.casefold() for r in results[:5])
    elif query == "hợp đồng lao động":
        assert results[0].metadata["domain"] == "labor"
        assert "hợp đồng lao động" in results[0].chunk_text.casefold()
