import copy
from dataclasses import asdict, replace
import json
import os
from pathlib import Path

import numpy as np
import pytest

from backend.src.rerank import LegalReranker, RerankerInputError
from backend.src.search import HybridSearchResult, _canonical
from tests.test_legal_reranker import candidate, ready
from tests.test_reranker_windows import window_ready


def cited(index, article=20, law="45/2019/QH14", annex=False):
    row = candidate(index)
    text = f"Điều {article}. Tiêu đề\n1. Nội dung\n2. Nội dung khác."
    row = replace(row, chunk_text=text)
    row.metadata.update(chunk_text=text, law_id=law, article_number=article, clause_ids=[1, 2],
        point_ids=[], is_annex=annex, document_component_id="DOC::annex-IV" if annex else "DOC::main")
    return row


def test_promote_rank7_without_losing_any_of15_candidates_or_altering_scores():
    rows = [cited(i, article=20 if i == 7 else 200) for i in range(1, 16)]
    before = _canonical([asdict(r) for r in rows])
    logits = list(range(15, 0, -1))
    baseline = ready(logits).rerank("Khoản 2 Điều 20", rows)
    reranker = ready(logits, ranking_strategy="citation_aware")
    result = reranker.rerank("Khoản 2 Điều 20", rows)
    assert baseline[0].chunk_id == rows[0].chunk_id
    assert result[0].chunk_id == rows[6].chunk_id
    assert result[0].rrf_rank == 7 and result[0].rerank_score == logits[6]
    assert result[0].final_ranking_score is None and result[0].final_ranking_key
    assert result[0].citation_audit["status"] == "MATCH"
    assert reranker.last_run["candidate_count"] == len(reranker.last_run["pairs"]) == 15
    assert reranker.last_run["citation"]["excluded_ids"] == []
    assert [p["rerank_score"] for p in reranker.last_run["pairs"]] == logits
    assert all(p["rrf_rank"] == i for i, p in enumerate(reranker.last_run["pairs"], 1))
    assert _canonical([asdict(r) for r in rows]) == before


def test_numbered_annex_cannot_outrank_exact_main_citation_due_to_high_logit():
    rows = [cited(1, annex=True), cited(2)]
    r = ready([100., -2.], ranking_strategy="citation_aware")
    output = r.rerank("Khoản 2 Điều 20", rows)
    assert output[0].chunk_id == rows[1].chunk_id
    assert output[1].rerank_score == 100. and output[1].metadata["is_annex"] is True


def test_explicit_law_and_ambiguous_law_have_different_constraints():
    rows = [cited(1, law="12/2022/NĐ-CP"), cited(2)]
    ambiguous = ready([10., 2.], ranking_strategy="citation_aware")
    assert ambiguous.rerank("Khoản 2 Điều 20", rows)[0].chunk_id == rows[0].chunk_id
    assert ambiguous.last_run["citation"]["law_unspecified"] is True
    exact = ready([10., 2.], ranking_strategy="citation_aware")
    assert exact.rerank("Khoản 2 Điều 20 45/2019/QH14", rows)[0].chunk_id == rows[1].chunk_id


@pytest.mark.parametrize("query", ["tiền đặt cọc", "học phí đại học", "hợp đồng lao động", "quyền yêu cầu"])
def test_no_citation_has_same_raw_order(query):
    rows = [cited(1), cited(2, annex=True)]
    base = ready([-2., 3.]).rerank(query, rows)
    r = ready([-2., 3.], ranking_strategy="citation_aware")
    output = r.rerank(query, rows)
    assert [(v.chunk_id, v.rerank_score) for v in output] == [(v.chunk_id, v.rerank_score) for v in base]
    assert r.last_run["citation"]["fallback"] == "BASELINE_NO_CITATION"


def test_no_exact_match_keeps_candidates_and_discloses_unverified_fallback():
    rows = [cited(1), cited(2)]
    r = ready([2., 1.], ranking_strategy="citation_aware")
    output = r.rerank("Điều 999 999/2099/QH99", rows)
    assert len(output) == 2 and all(v.citation_audit["status"] != "MATCH" for v in output)
    assert r.last_run["citation"]["fallback"] == "KEEP_ALL_WITH_UNVERIFIED_CITATION"
    assert r.last_run["citation"]["legal_correctness_certified"] is False


def test_stable_tie_uses_original_rrf_and_preserves_input_metadata():
    a, b = cited(1), cited(2)
    before = copy.deepcopy([a, b])
    r = ready([1., 1.], ranking_strategy="citation_aware")
    output = r.rerank("Điều 20", [b, a])
    assert [v.chunk_id for v in output] == [a.chunk_id, b.chunk_id]
    assert all(v.score == source.score and v.metadata == source.metadata for v, source in zip(output, before))
    output[0].metadata["clause_ids"].append(999)
    assert [a, b] == before


def test_duplicate_ids_and_empty_input_contract():
    row = cited(1)
    r = ready([1.], ranking_strategy="citation_aware")
    assert len(r.rerank("Điều 20", [row, row])) == 1 and r.last_run["duplicate_count"] == 1
    assert r.rerank("", [row]) == [] and r.rerank("Điều 20", []) == []
    conflict = copy.deepcopy(row)
    conflict.metadata["law_id"] = "12/2022/NĐ-CP"
    with pytest.raises(RerankerInputError, match="conflicting"):
        r.rerank("Điều 20", [row, conflict])


def test_default_policies_and_precision_stay_backward_compatible():
    r = LegalReranker(device="cpu")
    assert (r.ranking_strategy, r.truncation_policy, r.inference_dtype) == ("cross_encoder", "warn", "float32")
    with pytest.raises(RerankerInputError): LegalReranker(device="cpu", ranking_strategy="hard_filter")
    with pytest.raises(RerankerInputError): LegalReranker(device="cpu", inference_dtype="float16")


def test_citation_strategy_with_windows_keeps_all_source_tokens():
    row = cited(1)
    text = row.chunk_text + "\n" + "tail " * 1000
    row = replace(row, chunk_text=text)
    row.metadata["chunk_text"] = text
    r = window_ready([1., 2., 3.], ranking_strategy="citation_aware")
    output = r.rerank("Khoản 2 Điều 20", [row])[0]
    assert output.full_document_coverage and output.original_token_count == output.effective_token_count
    assert r.last_run["truncated_pairs"] == 0 and output.rerank_score == max(output.window_scores)
    with pytest.raises(RerankerInputError, match="Query leaves no"):
        r.rerank("query " * 510, [row])


@pytest.mark.skipif(os.getenv("RUN_CITATION_INTEGRATION") != "1", reason="Requires real cached model and nine-query diagnostics")
def test_real_diagnostics_and_device_consistency():
    evidence = json.loads(Path(os.environ["CITATION_DIAGNOSTIC_PATH"]).read_text())
    for device in evidence["devices"].values():
        assert len(device["cases"]) == 9
        for case in device["cases"]:
            modes = case["modes"]
            a, b = modes["legal_aware_window"], modes["citation_aware"]
            raw = {p["chunk_id"]: p["rerank_score"] for p in a["run"]["pairs"]}
            assert raw == {p["chunk_id"]: p["rerank_score"] for p in b["run"]["pairs"]}
            assert len(a["run"]["pairs"]) == len(b["run"]["pairs"]) == 15
            assert all(p["full_document_coverage"] for p in b["run"]["pairs"])
            assert not b["run"]["citation"]["excluded_ids"]
            if not b["run"]["citation"]["reference_count"]:
                assert [r["chunk_id"] for r in a["top5"]] == [r["chunk_id"] for r in b["top5"]]
    if "cpu" in evidence["devices"] and "mps" in evidence["devices"]:
        for a, b in zip(evidence["devices"]["cpu"]["cases"], evidence["devices"]["mps"]["cases"]):
            for mode in a["modes"]:
                assert [r["chunk_id"] for r in a["modes"][mode]["top5"]] == [r["chunk_id"] for r in b["modes"][mode]["top5"]]
                np.testing.assert_allclose([p["rerank_score"] for p in a["modes"][mode]["run"]["pairs"]],
                    [p["rerank_score"] for p in b["modes"][mode]["run"]["pairs"]], atol=1e-4, rtol=1e-4)
