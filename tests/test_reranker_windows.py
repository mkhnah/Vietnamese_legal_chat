"""Token-ID coverage proofs, legal structure hints and real-window integration."""

import copy
from dataclasses import asdict, replace
import json
import os
from pathlib import Path
import re
from types import SimpleNamespace

import numpy as np
import pytest
import torch

from backend.src.rerank import LegalReranker, RerankerError, RerankerInputError
from backend.src.rerank_windows import WindowPlanError, build_windows, coverage_audit
from backend.src.search import HybridSearchResult, _canonical
from tests.test_legal_reranker import Model, Tokenizer, candidate, ready


class IdTokenizer(Tokenizer):
    is_fast = True
    model_input_names = ["input_ids", "attention_mask"]

    def __init__(self):
        super().__init__()
        self.vocab = {}

    def __call__(self, text, text_pair=None, **options):
        if text_pair is not None:
            return super().__call__(text, text_pair, **options)
        if isinstance(text, list):
            return {"input_ids": [self(s, **options)["input_ids"] for s in text]}
        matches = list(re.finditer(r"\S+", text))
        ids = []
        for match in matches:
            ids.append(self.vocab.setdefault(match.group(), len(self.vocab) + 10))
        result = {"input_ids": ids}
        if options.get("return_offsets_mapping"):
            result["offset_mapping"] = [(m.start(), m.end()) for m in matches]
        return result

    def build_inputs_with_special_tokens(self, qids, dids):
        return [0] + qids + [2, 2] + dids + [2]


def text_of_tokens(n):
    return " ".join(f"w{i}" for i in range(n))


def plan(text, query="Điều 115", *, legal=False, overlap=64, max_length=512, metadata=None, tokenizer=None):
    tokenizer = tokenizer or IdTokenizer()
    qids = tokenizer(query, add_special_tokens=False)["input_ids"]
    result = build_windows(tokenizer, qids, text, metadata or {}, max_length=max_length,
                          overlap=overlap, legal_aware=legal)
    return tokenizer, qids, result


def assert_actual_encoded_ids_cover_all(tokenizer, qids, result):
    original = result.original_document_ids
    reconstructed = [None] * len(original)
    for i, ((start, end), feature) in enumerate(zip(result.ranges, result.features)):
        ids = feature["input_ids"]
        assert ids[:len(qids) + 3] == [0] + qids + [2, 2]
        assert ids[-1] == 2
        prefix_count = result.audit["added_header"]["per_window_token_counts"][i]
        doc_slice = ids[len(qids) + 3 + prefix_count:-1]
        assert doc_slice == original[start:end]
        reconstructed[start:end] = doc_slice
        assert len(ids) <= 512
    assert reconstructed == original
    assert result.audit["original_document_ids_sha256"] == result.audit["reconstructed_document_ids_sha256"]


@pytest.mark.parametrize("tokens,expected", [(20, 1), (506, 1), (507, 2), (792, 2), (3000, 7)])
@pytest.mark.parametrize("legal", [False, True])
def test_short_exact_limit_over_limit_798_pair_many_windows(tokens, expected, legal):
    tokenizer, qids, result = plan(text_of_tokens(tokens), legal=legal)
    assert result.original_pair_tokens == tokens + 6
    assert len(result.ranges) == expected
    assert result.audit["full_document_coverage"]
    assert result.audit["effective_token_count"] == tokens
    assert_actual_encoded_ids_cover_all(tokenizer, qids, result)


@pytest.mark.parametrize("query_length", [1, 10, 100, 500, 507])
def test_budget_dynamic_and_query_preserved(query_length):
    query = " ".join(f"q{i}" for i in range(query_length))
    tokenizer, qids, result = plan(text_of_tokens(800), query, overlap=64)
    assert result.audit["document_budget"] == 512 - query_length - 4
    assert all(len(feature["input_ids"]) <= 512 for feature in result.features)
    assert_actual_encoded_ids_cover_all(tokenizer, qids, result)


@pytest.mark.parametrize("query_length", [508, 509, 800])
def test_query_leaves_no_budget_is_error(query_length):
    with pytest.raises(WindowPlanError, match="Query leaves no"):
        plan("document", "q " * query_length)


def test_special_tokens_and_overlap_are_exact():
    tokenizer, qids, result = plan(text_of_tokens(798), overlap=64)
    assert result.audit["special_tokens"] == 4
    assert result.ranges == [[0, 506], [442, 798]]
    assert result.audit["overlap_effective_tokens"] == [64]
    assert_actual_encoded_ids_cover_all(tokenizer, qids, result)


@pytest.mark.parametrize("overlap", [0, 1, 64, 10000])
def test_overlap_clamped_progress_without_gaps(overlap):
    _, _, result = plan(text_of_tokens(40), overlap=overlap, max_length=20)
    assert result.ranges[-1][1] == 40
    assert all(b[0] > a[0] and b[0] <= a[1] for a, b in zip(result.ranges, result.ranges[1:]))


@pytest.mark.parametrize("fault", ["gap", "wrong_ids", "nonprogress", "bad_range"])
def test_independent_coverage_checker_detects_fault(fault):
    original = list(range(10))
    if fault == "gap":
        audit = coverage_audit(original, [[0, 4], [5, 10]], [original[:4], original[5:]])
        assert not audit["full_document_coverage"] and audit["uncovered_token_count"] == 1
    else:
        ranges = [[0, 5], [4, 10]]
        slices = [original[:5], original[4:]]
        if fault == "wrong_ids": slices[1][0] = 999
        elif fault == "nonprogress": ranges = [[0, 5], [0, 6]]
        else: ranges = [[-1, 5], [4, 10]]
        with pytest.raises(WindowPlanError): coverage_audit(original, ranges, slices)


def legal_text():
    header = "[VĂN BẢN: 45/2019/QH14 | ĐIỀU 20: Hợp đồng]"
    text = header + "\nĐiều 20. Loại hợp đồng\n1. " + text_of_tokens(260)
    text += "\n2. " + text_of_tokens(260) + "\na) " + text_of_tokens(100)
    text += "\nb) Trừ trường hợp không áp dụng, không được thu quá 500.000 đồng trong thời hạn 30 ngày."
    meta = {"chunk_header": header, "article_number": 20, "clause_ids": [1, 2], "point_ids": ["a", "b"]}
    return text, meta


def test_legal_clause_point_boundaries_and_exact_source_header():
    text, meta = legal_text()
    tokenizer, qids, result = plan(text, "Khoản 2 Điều 20 45/2019/QH14", legal=True, metadata=meta)
    assert {b["kind"] for b in result.audit["legal_boundaries"]} == {"article", "clause", "point"}
    assert all(b["label_in_source_metadata"] for b in result.audit["legal_boundaries"])
    assert any(w["end_kind"] == "legal_boundary" for w in result.audit["window_decisions"])
    assert result.audit["added_header"]["source_text"] == meta["chunk_header"]
    assert any(result.audit["added_header"]["per_window_token_counts"])
    assert_actual_encoded_ids_cover_all(tokenizer, qids, result)


@pytest.mark.parametrize("ending", ["trừ trường hợp đặc biệt", "không áp dụng", "phải và không được",
                                     "chỉ khi ít nhất 30 ngày", "tối đa 500.000 đồng"])
def test_long_clause_point_tail_exceptions_negation_money_time_retained(ending):
    text = "Điều 115. Quy định\n2. " + text_of_tokens(900) + "\na) " + text_of_tokens(900) + " " + ending
    tokenizer, qids, result = plan(text, legal=True, metadata={"article_number": 115, "clause_ids": [2], "point_ids": ["a"]})
    assert result.audit["full_document_coverage"]
    assert result.ranges[-1][1] == len(result.original_document_ids)
    assert any(w["end_kind"] == "token_fallback" for w in result.audit["window_decisions"])
    tail = tokenizer(ending)["input_ids"]
    assert result.features[-1]["input_ids"][-len(tail)-1:-1] == tail
    assert_actual_encoded_ids_cover_all(tokenizer, qids, result)


def test_annex_duplicate_article_label_does_not_invent_metadata():
    text = "Điều 20. Mẫu phụ lục\n1. " + text_of_tokens(900)
    meta = {"article_number": 20, "is_annex": True, "document_component_id": "annex-v", "clause_ids": [1]}
    before = copy.deepcopy(meta)
    _, _, result = plan(text, "Khoản 2 Điều 20", legal=True, metadata=meta)
    assert meta == before and meta["is_annex"] is True
    assert all(b["literal_label"] != "2" for b in result.audit["legal_boundaries"] if b["kind"] == "clause")
    assert result.audit["full_document_coverage"]


def test_wrong_or_too_long_header_not_synthesized():
    text, meta = legal_text()
    meta["chunk_header"] = "invented header"
    _, _, result = plan(text, legal=True, metadata=meta)
    assert result.audit["added_header"]["source_text"] is None
    header = text_of_tokens(300)
    _, _, result = plan(header + "\n" + text_of_tokens(700), legal=True, metadata={"chunk_header": header})
    assert result.audit["added_header"]["reason"] == "source_header_too_long_for_reserved_budget"


@pytest.mark.parametrize("unit_length", [350, 490, 506])
def test_fitting_clause_kept_whole_even_after_short_previous_unit(unit_length):
    first = "1. " + text_of_tokens(30)
    second = "2. " + text_of_tokens(unit_length - 1)
    text = first + "\n" + second + "\n3. " + text_of_tokens(600)
    tokenizer, qids, result = plan(text, legal=True, metadata={"clause_ids": [1, 2, 3]})
    clause_start = next(b["token"] for b in result.audit["legal_boundaries"] if b["literal_label"] == "2")
    clause_end = next(b["token"] for b in result.audit["legal_boundaries"] if b["literal_label"] == "3")
    assert any(start <= clause_start and end >= clause_end for start, end in result.ranges)
    assert_actual_encoded_ids_cover_all(tokenizer, qids, result)


def window_ready(scores, policy="sliding_window", **options):
    reranker = ready(scores, truncation_policy=policy, **options)
    reranker._tokenizer = IdTokenizer()
    return reranker


def long_candidate(index=1, tokens=798):
    row = candidate(index)
    row = replace(row, chunk_text=text_of_tokens(tokens))
    row.metadata["chunk_text"] = row.chunk_text
    return row


@pytest.mark.parametrize("policy", ["sliding_window", "legal_aware_window"])
def test_max_pool_once_per_chunk_rrf_metadata_unchanged(policy):
    a, b = long_candidate(1), long_candidate(2)
    before = _canonical([asdict(a), asdict(b)])
    reranker = window_ready([-2., 9., 3., 4.], policy=policy)
    rows = reranker.rerank("Điều 115", [a, b])
    assert [r.chunk_id for r in rows] == [a.chunk_id, b.chunk_id]
    assert rows[0].rerank_score == 9. and rows[0].window_scores == [-2., 9.]
    assert rows[0].selected_window_index == 1 and rows[0].window_count == 2
    assert rows[0].score == a.score and rows[0].rrf_rank == 1
    assert rows[0].metadata == a.metadata and rows[0].full_document_coverage
    assert rows[0].original_token_count == rows[0].effective_token_count == 798
    assert reranker.last_run["truncated_pairs"] == 0
    assert reranker.last_run["multi_window_pairs"] == 2
    assert reranker.last_run["total_windows"] == 4
    assert _canonical([asdict(a), asdict(b)]) == before


def test_selected_window_tie_and_ranking_stable():
    reranker = window_ready([2., 2., 2., 2.])
    rows = reranker.rerank("query", [long_candidate(2), long_candidate(1)])
    assert [r.rrf_rank for r in rows] == [1, 2]
    assert [r.selected_window_index for r in rows] == [0, 0]


def test_duplicate_scored_once_and_empty_inputs():
    a = long_candidate()
    reranker = window_ready([1., 2.])
    assert len(reranker.rerank("q", [a, a])) == 1
    assert reranker.last_run["duplicate_count"] == 1
    assert reranker.rerank("", [a]) == []
    assert reranker.rerank("q", []) == []
    assert reranker.rerank("q", [a], 0) == []


@pytest.mark.parametrize("score", [float("nan"), float("inf"), -float("inf")])
def test_invalid_window_logits_no_partial_result(score):
    with pytest.raises(RerankerError, match="Invalid window logits"):
        window_ready([1., score]).rerank("q", [long_candidate()])


def test_default_warn_truncate_alias_and_error_backward_compatibility():
    a = long_candidate()
    warn = ready([3.])
    truncate = ready([3.], truncation_policy="truncate")
    assert warn.truncation_policy == "warn"
    w, t = warn.rerank("q", [a])[0], truncate.rerank("q", [a])[0]
    assert w == t
    assert t.rerank_truncated and not t.full_document_coverage
    assert truncate.last_run["truncated_pairs"] == 1 and truncate.last_run["multi_window_pairs"] == 0
    with pytest.raises(RerankerInputError):
        ready([3.], truncation_policy="error").rerank("q", [a])


@pytest.mark.parametrize("overlap", [-1, True, 1.2])
def test_invalid_overlap(overlap):
    with pytest.raises(RerankerInputError): LegalReranker(device="cpu", window_overlap=overlap)


def test_preserved_candidates_restore_reproducibly_with_exact_source_identity():
    from backend.benchmark_reranker import restore_baseline_candidates, digest

    first = restore_baseline_candidates()
    assert first == restore_baseline_candidates()
    assert len(first["cases"]) == 9
    assert all(len(case["candidates"]) == 15 for case in first["cases"])
    assert digest(first["cases"]) == "f39ea75d4ea9766613bfe2b7ee12e3ce05af3d1480c1fc6fab436e00e8e528c2"


def test_comparison_refuses_different_candidates_before_model_load(tmp_path):
    from backend.benchmark_reranker import restore_baseline_candidates, compare_windows

    record = restore_baseline_candidates()
    record["cases"][0]["candidates"].reverse()
    path = tmp_path / "changed_candidates.json"
    path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="exactly the preserved"):
        compare_windows(SimpleNamespace(candidates=path))


@pytest.mark.parametrize("name", ["legal_reranker_report.md", "legal_reranker_verification.json"])
def test_benchmark_cannot_overwrite_preserved_reports(monkeypatch, name):
    from backend import benchmark_reranker

    target = Path("docs") / name
    before = target.read_bytes()
    monkeypatch.setattr("sys.argv", ["benchmark_reranker", "restore_candidates", "--output", str(target)])
    with pytest.raises(SystemExit) as exc:
        benchmark_reranker.main()
    assert exc.value.code == 2
    assert target.read_bytes() == before


@pytest.mark.skipif(os.getenv("RUN_WINDOW_INTEGRATION") != "1", reason="Requires pinned model and recorded real candidates")
def test_real_window_policies_all_candidates_and_cpu_mps():
    record = json.loads(Path(os.environ["RERANKER_CANDIDATES_PATH"]).read_text())
    reranker = LegalReranker(device=os.getenv("RERANKER_TEST_DEVICE", "cpu"), batch_size=1)
    previous = json.loads(Path("docs/legal_reranker_verification.json").read_text())
    compare_path = os.getenv("WINDOW_COMPARE_PATH")
    comparison = json.loads(Path(compare_path).read_text()) if compare_path else None
    for case, old in zip(record["cases"], previous["cpu"]["cases"]):
        rows = [HybridSearchResult(**r) for r in case["candidates"]]
        immutable = _canonical([asdict(row) for row in rows])
        reranker.truncation_policy = "truncate"
        baseline = reranker.rerank(case["query"], rows)
        assert [r.chunk_id for r in baseline] == [r["chunk_id"] for r in old["after_top5"]]
        for row, prior in zip(baseline, old["after_top5"]):
            assert row.rerank_score == pytest.approx(prior["rerank_score"], abs=1e-4)
        for policy in ("sliding_window", "legal_aware_window"):
            reranker.truncation_policy = policy
            results = reranker.rerank(case["query"], rows)
            assert len(results) == len({r.chunk_id for r in results}) == 5
            assert reranker.last_run["truncated_pairs"] == 0
            assert all(p["full_document_coverage"] and p["token_ids_verified"] for p in reranker.last_run["pairs"])
            assert all(max(p["window_pair_token_counts"]) <= 512 for p in reranker.last_run["pairs"])
            assert _canonical([asdict(row) for row in rows]) == immutable
            # Independently extract source token IDs from the actual pinned
            # tokenizer's encoded model inputs, including repeated headers.
            qids = reranker._tokenizer(case["query"], add_special_tokens=False)["input_ids"]
            for source in rows:
                actual = build_windows(reranker._tokenizer, qids, source.chunk_text, source.metadata,
                    max_length=512, overlap=64, legal_aware=policy == "legal_aware_window")
                assert_actual_encoded_ids_cover_all(reranker._tokenizer, qids, actual)
            for result in results:
                source = next(row for row in rows if row.chunk_id == result.chunk_id)
                assert result.rrf_score == source.rrf_score and result.metadata == source.metadata
            if comparison:
                cpu = next(c for c in comparison["cpu"]["policies"][policy]["cases"] if c["query"] == case["query"])
                mps = next(c for c in comparison["mps"]["policies"][policy]["cases"] if c["query"] == case["query"])
                assert [r["chunk_id"] for r in cpu["after_top5"]] == [r["chunk_id"] for r in mps["after_top5"]]
                for a, b in zip(cpu["run"]["pairs"], mps["run"]["pairs"]):
                    np.testing.assert_allclose(a["window_scores"], b["window_scores"], atol=1e-4, rtol=1e-4)
