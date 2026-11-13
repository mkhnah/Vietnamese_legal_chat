from copy import deepcopy

import pytest

from backend.src.legal_citation import normalize_law_id, parse_citations, validate_citations


def metadata(**changes):
    return {"law_id": "45/2019/QH14", "article_number": 20, "clause_ids": [1, 2],
        "point_ids": ["a", "b"], "is_annex": False, "document_component_id": "DOC::main",
        "chunk_text": "Điều 20. Tiêu đề\n1. Nội dung\na) Điểm a của khoản 1\n2. Nội dung\nb) Điểm b của khoản 2", **changes}


@pytest.mark.parametrize("raw,expected", [("45 / 2019 / qh14", "45/2019/QH14"),
    ("145/2020/NĐ–CP", "145/2020/ND-CP"), ("145-2020-nd-cp", "145/2020/ND-CP"),
    ("2699/QĐ-BCT", "2699/QD-BCT"), ("không phải số hiệu", None), (None, None)])
def test_normalize_codes(raw, expected):
    assert normalize_law_id(raw) == expected


@pytest.mark.parametrize("query,law,article,clause,point", [
    ("Điều 20", None, "20", None, None), ("Khoản 2 Điều 20", None, "20", "2", None),
    ("Điều 20 45/2019/QH14", "45/2019/QH14", "20", None, None),
    ("Điểm b khoản 2 Điều 20 của 45 / 2019 / QH14", "45/2019/QH14", "20", "2", "b"),
    ("145-2020-nd-cp", "145/2020/ND-CP", None, None, None)])
def test_structured_references(query, law, article, clause, point):
    ref, = parse_citations(query)
    assert (ref.law_id, ref.article, ref.clause, ref.point) == (law, article, clause, point)


def test_ambiguous_query_does_not_infer_law_and_preserves_alternatives():
    refs = parse_citations("Khoản 2 Điều 20")
    assert refs[0].law_id is None
    assert all(validate_citations(refs, metadata(law_id=law))["status"] == "MATCH"
               for law in ("45/2019/QH14", "145/2020/NĐ-CP", "12/2022/NĐ-CP"))


@pytest.mark.parametrize("query", ["tiền đặt cọc", "học phí đại học", "", "Điều khoản chung"])
def test_no_citation(query):
    assert parse_citations(query) == []
    assert validate_citations([], {})["status"] == "NO_CITATION"


def test_article20_never_matches200():
    v = validate_citations(parse_citations("Điều 20"), metadata(article_number=200, chunk_text="Điều 200. Nội dung"))
    assert v["status"] == "MISMATCH"


@pytest.mark.parametrize("query", ["Điều 20 45/2019/QH14 và Điều 14 12/2022/NĐ-CP",
    "45/2019/QH14 Điều 20 và 12/2022/NĐ-CP Điều 14",
    "Điều 20 45/2019/QH14; Điều 14 12/2022/NĐ-CP"])
def test_multiple_references_do_not_cross_join_fields(query):
    refs = parse_citations(query)
    assert {(r.law_id, r.article) for r in refs} == {("45/2019/QH14", "20"), ("12/2022/ND-CP", "14")}
    assert validate_citations(refs, metadata(law_id="12/2022/NĐ-CP"))["status"] != "MATCH"
    assert validate_citations(refs, metadata())["status"] == "MATCH"


def test_multiple_clauses_mark_scope_uncertain_instead_of_inventing_parentage():
    refs = parse_citations("Khoản 1 và khoản 2 Điều 20")
    assert all(r.ambiguous_scope for r in refs)
    assert validate_citations(refs, metadata())["status"] == "UNRESOLVED"


@pytest.mark.parametrize("article", [20, "pl-iv"])
def test_annex_not_main_article_even_with_same_label(article):
    meta = metadata(article_number=article, is_annex=True, document_component_id="DOC::annex-IV")
    assert validate_citations(parse_citations("Điều 20"), meta)["status"] == "MISMATCH"


def test_explicit_annex_scope_and_label():
    meta = metadata(is_annex=True, document_component_id="DOC::annex-IV")
    assert validate_citations(parse_citations("Phụ lục IV, Điều 20"), meta)["status"] == "MATCH"
    assert validate_citations(parse_citations("Phụ lục V, Điều 20"), meta)["status"] == "MISMATCH"


def test_attached_regulation_requires_scope():
    meta = metadata(is_annex=True, document_component_id="DOC::regulation")
    assert validate_citations(parse_citations("Điều 20"), meta)["status"] == "UNRESOLVED"
    assert validate_citations(parse_citations("Điều 20 Quy chế"), meta)["status"] == "MATCH"


@pytest.mark.parametrize("missing", ["law_id", "article_number", "clause_ids", "document_component_id", "is_annex"])
def test_missing_metadata_is_unresolved(missing):
    meta = metadata()
    del meta[missing]
    assert validate_citations(parse_citations("Khoản 2 Điều 20 45/2019/QH14"), meta)["status"] == "UNRESOLVED"


@pytest.mark.parametrize("changes", [{"is_annex": False, "document_component_id": "DOC::annex-IV"},
    {"article_number": 20, "chunk_text": "Điều 200. Nội dung"},
    {"chunk_header": "Văn bản 12/2022/NĐ-CP"}])
def test_metadata_conflict_never_certifies_match(changes):
    result = validate_citations(parse_citations("Điều 20 45/2019/QH14"), metadata(**changes))
    assert result["status"] != "MATCH" and result["best"]["issues"]


def test_point_must_belong_to_the_requested_clause():
    assert validate_citations(parse_citations("Điểm a khoản 2 Điều 20"), metadata())["status"] == "MISMATCH"
    assert validate_citations(parse_citations("Điểm b khoản 2 Điều 20"), metadata())["status"] == "MATCH"


def test_nonexistent_reference_and_source_not_modified():
    meta = metadata()
    before = deepcopy(meta)
    assert validate_citations(parse_citations("Điều 999 999/2099/QH99"), meta)["status"] == "MISMATCH"
    assert meta == before


@pytest.mark.parametrize("query", ["Điều abc", "Khoản ? Điều ?", "45//2019/QH14", "45/2019/QH14abc"])
def test_malformed_reference_not_partially_certified(query):
    assert parse_citations(query) == []
