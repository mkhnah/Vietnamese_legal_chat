"""Reproduce Task 6.5 with real candidates, then benchmark one model per process.

python -m backend.benchmark_reranker capture --output /tmp/legal_candidates.json
python -m backend.benchmark_reranker measure --candidates /tmp/legal_candidates.json \
    --output /tmp/reranker_cpu.json --device cpu

No source/index/collection writes. Reports must be outside source/index paths.
"""

from __future__ import annotations

import argparse
import copy
import csv
from datetime import datetime, timezone
import gc
import hashlib
import json
import logging
from pathlib import Path
import platform
import resource
import sys
import zipfile
from unittest.mock import patch

import httpx
import numpy as np

from backend.src import search
from backend.src.rerank import LegalReranker, MODEL_REVISIONS
from backend.src.legal_citation import parse_citations, validate_citations

BASELINE_CASES_SHA256 = "f39ea75d4ea9766613bfe2b7ee12e3ce05af3d1480c1fc6fab436e00e8e528c2"
PRESERVED_REPORTS = tuple(search.ROOT / "docs" / name for name in (
    "legal_reranker_report.md", "legal_reranker_verification.json",
    "legal_reranker_truncation_fix_report.md", "legal_reranker_truncation_fix_verification.json"))

CASES = [
    ("Điều 115", "labor"), ("Khoản 2 Điều 20", "labor"),
    ("tiền đặt cọc", "housing"), ("học phí đại học", "education"),
    ("hợp đồng lao động", "labor"), ("quyền yêu cầu", "housing"),
    ("45/2019/QH14", "labor"),
    ("Điều 115 45/2019/QH14", "labor"),
    ("Khoản 2 Điều 20 45/2019/QH14", "labor"),
]


def digest(value):
    return hashlib.sha256(search._canonical(value)).hexdigest()


def collection_snapshot(manager, canonical):
    from backend.import_data import point_id
    fingerprints, offset = {}, None
    while True:
        rows, offset = manager.client.scroll(collection_name=manager.collection_name,
            limit=128, offset=offset, with_payload=True, with_vectors=True)
        for row in rows:
            chunk_id = row.payload["chunk_id"]
            assert search._canonical(row.payload) == search._canonical(canonical[chunk_id])
            assert str(row.id) == point_id(chunk_id) and str(row.id) not in fingerprints
            assert np.asarray(row.vector).shape == (1024,) and np.isfinite(row.vector).all()
            fingerprints[str(row.id)] = digest({"payload": row.payload, "vector": row.vector})
        if offset is None:
            break
    count = manager.client.count(collection_name=manager.collection_name, exact=True).count
    assert count == len(fingerprints) == len(canonical)
    return {"schema": manager.get_collection_info(), "count": count, "points_sha256": digest(fingerprints)}


def capture():
    from backend.src.vectorize import QdrantVectorManager
    from backend.import_data import COLLECTION
    source_before = search.DEFAULT_SOURCE.read_bytes()
    index_before = search.DEFAULT_INDEX.read_bytes()
    bm25 = search.BM25SearchEngine.load_index()
    canonical = {row["chunk_id"]: row for row in bm25.documents}
    requests = []
    original_send = httpx.Client.send
    def observe(client, request, *args, **kwargs):
        assert request.method == "GET" or (request.method == "POST" and request.url.path.endswith(
            ("/points/search", "/points/scroll", "/points/count")))
        requests.append({"method": request.method, "path": request.url.path})
        return original_send(client, request, *args, **kwargs)
    def forbidden(*args, **kwargs):
        raise AssertionError("Corpus/index rebuilding is forbidden during reranker verification")
    cases = []
    with patch.object(httpx.Client, "send", observe), patch.object(search.BM25SearchEngine, "build", forbidden):
        with QdrantVectorManager(collection_name=COLLECTION) as manager:
            before = collection_snapshot(manager, canonical)
            dense = search.DenseSearchEngine(manager)
            engine = search.HybridSearchEngine(bm25, dense)
            for query, domain in CASES:
                rows = engine.search(query, domain)
                assert len(rows) == 15
                assert all(search._canonical(row.metadata) == search._canonical(canonical[row.chunk_id]) for row in rows)
                assert all(row.metadata["domain"] == domain for row in rows)
                cases.append({"query": query, "domain": domain, "candidates": [as_hybrid_dict(row) for row in rows]})
            after = collection_snapshot(manager, canonical)
            assert before == after
    assert search.DEFAULT_SOURCE.read_bytes() == source_before
    assert search.DEFAULT_INDEX.read_bytes() == index_before
    return {"source_sha256": hashlib.sha256(source_before).hexdigest(),
            "bm25_index_sha256": hashlib.sha256(index_before).hexdigest(),
            "collection_before": before, "collection_after": after, "http_requests": requests, "cases": cases}


def as_hybrid_dict(row):
    from dataclasses import asdict
    return asdict(row)


def summarize(row):
    fields = ("chunk_id", "score", "dense_rank", "bm25_rank", "dense_score", "bm25_score")
    result = {key: getattr(row, key) for key in fields}
    result.update(rrf_score=row.rrf_score, law_id=row.metadata["law_id"], domain=row.metadata["domain"],
        article_number=row.metadata["article_number"], article_title=row.metadata["article_title"],
        clause_ids=row.metadata.get("clause_ids"), point_ids=row.metadata.get("point_ids"),
        metadata_sha256=digest(row.metadata), chunk_text_sha256=hashlib.sha256(row.chunk_text.encode()).hexdigest())
    for field in ("rerank_score", "rerank_rank", "rrf_rank", "rerank_truncated", "pair_tokens_original", "pair_tokens_used"):
        if hasattr(row, field): result[field] = getattr(row, field)
    for field in ("window_count", "window_token_ranges", "window_scores", "selected_window_index",
                  "original_token_count", "effective_token_count", "full_document_coverage", "added_header"):
        if hasattr(row, field): result[field] = getattr(row, field)
    return result


def reference_check(query, row):
    """Mechanical citation checks, never a legal correctness judgment or score boost."""
    normalized = search._normalize(query)
    articles, clauses, codes = search.ARTICLE.findall(normalized), search.CLAUSE.findall(normalized), search.LAW_CODE.findall(normalized)
    checks = {}
    if articles: checks["article_matches"] = str(row.metadata["article_number"]) in articles
    if clauses: checks["clause_present_in_metadata"] = bool(set(clauses) & {str(n) for n in row.metadata.get("clause_ids", [])})
    if codes: checks["law_id_matches"] = search._normalize(row.metadata["law_id"]) in codes
    return {**checks, "all_requested_metadata_anchors_match": all(checks.values()) if checks else None,
            "legal_correctness_certified": False}


def stats(values):
    array = np.asarray(values, dtype=float) * 1000
    return {"mean_ms": float(array.mean()), "p50_ms": float(np.percentile(array, 50)),
            "p95_ms": float(np.percentile(array, 95)), "min_ms": float(array.min()), "max_ms": float(array.max())}


def measure(args):
    raw = args.candidates.read_bytes()
    record = json.loads(raw)
    reranker = LegalReranker(args.model, args.device, 8, max_length=args.max_length)
    reranker.load()
    outputs = []
    for case in record["cases"]:
        rows = [search.HybridSearchResult(**row) for row in case["candidates"]]
        unchanged = digest([row.to_dict() for row in rows])
        results = reranker.rerank(case["query"], rows)
        assert len(results) == 5 and len({row.chunk_id for row in results}) == 5
        originals = {row.chunk_id: row for row in rows}
        for row in results:
            original = originals[row.chunk_id]
            assert digest(row.metadata) == digest(original.metadata)
            assert row.chunk_text == original.chunk_text and row.rrf_score == original.rrf_score
            for key in ("dense_rank", "bm25_rank", "dense_score", "bm25_score"):
                assert getattr(row, key) == getattr(original, key)
        assert digest([row.to_dict() for row in rows]) == unchanged
        before_check = reference_check(case["query"], rows[0])
        after_check = reference_check(case["query"], results[0])
        exact_available = [r.chunk_id for r in rows if reference_check(case["query"], r)["all_requested_metadata_anchors_match"] is True]
        outputs.append({"query": case["query"], "domain": case["domain"], "candidate_count": len(rows),
            "before_top5": [summarize(row) for row in rows[:5]], "after_top5": [summarize(row) for row in results],
            "before_top1_reference_check": before_check, "after_top1_reference_check": after_check,
            "matching_reference_candidates": exact_available,
            "matching_reference_dropped_from_top1": bool(exact_available) and after_check["all_requested_metadata_anchors_match"] is False,
            "top1_changed": rows[0].chunk_id != results[0].chunk_id,
            "top1_excerpt_before": rows[0].chunk_text[:900], "top1_excerpt_after": results[0].chunk_text[:900],
            "run": copy.deepcopy(reranker.last_run)})
    benchmark_case = next(case for case in record["cases"] if case["query"] == "hợp đồng lao động")
    rows = [search.HybridSearchResult(**row) for row in benchmark_case["candidates"]]
    assert len(rows) == 15
    batches = []
    for batch_size in args.batches:
        reranker.batch_size = batch_size
        for _ in range(args.warmup): reranker.rerank(benchmark_case["query"], rows)
        runs = []
        for _ in range(args.runs):
            reranker.rerank(benchmark_case["query"], rows)
            runs.append(copy.deepcopy(reranker.last_run["timings_seconds"]))
        summary = {key: stats([run[key] for run in runs]) for key in runs[0]}
        batches.append({"batch_size": batch_size, "warmup_runs": args.warmup, "measured_runs": args.runs,
            "candidate_count": 15, "query": benchmark_case["query"], "samples_seconds": runs, "statistics": summary,
            "p95_le_100ms": summary["total_without_load"]["p95_ms"] <= 100,
            "truncated_pairs": copy.deepcopy(reranker.last_run["pairs"])})
        print(json.dumps({"device": reranker.device, "batch_size": batch_size, "total_ms": summary["total_without_load"]}), flush=True)
    return {"model": reranker.info(), "platform": platform.platform(), "machine": platform.machine(),
        "candidate_file_sha256": hashlib.sha256(raw).hexdigest(), "cases": outputs, "benchmark": batches,
        "source_sha256": record["source_sha256"], "bm25_index_sha256": record["bm25_index_sha256"]}


def restore_baseline_candidates():
    """Rehydrate original recorded ranks/scores with unchanged, hash-checked rows.

    Enables reproduction after /tmp files disappear. No retrieval, synthetic
    metadata or relevance labels are created; missing/mismatched source fails.
    """
    baseline = json.loads((search.ROOT / "docs/legal_reranker_verification.json").read_text())
    documents, fingerprint = search.read_corpus()
    if fingerprint != baseline["source"]["sha256"]:
        raise ValueError("Source differs from the preserved Task 6.5 baseline")
    by_id = {row["chunk_id"]: row for row in documents}
    cases = []
    for case in baseline["cpu"]["cases"]:
        ordered = sorted(case["all15_reranked_for_audit"], key=lambda row: row["rrf_rank"])
        candidates = []
        for row in ordered:
            doc = by_id[row["chunk_id"]]
            if digest(doc) != row["metadata_sha256"]:
                raise ValueError("Baseline metadata no longer matches source")
            candidate = search.HybridSearchResult(row["chunk_id"], doc["chunk_text"], row["score"], doc,
                dense_rank=row["dense_rank"], bm25_rank=row["bm25_rank"],
                dense_score=row["dense_score"], bm25_score=row["bm25_score"])
            candidates.append(as_hybrid_dict(candidate))
        if len(candidates) != 15:
            raise ValueError("Incomplete baseline candidate mapping")
        cases.append({"query": case["query"], "domain": case["domain"], "candidates": candidates})
    return {"source_sha256": fingerprint, "bm25_index_sha256": baseline["source"]["bm25_index_sha256"],
            "cases": cases, "restored_from_preserved_baseline": True}


def memory_snapshot(device):
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result = {"process_lifetime_peak_rss_bytes": rss if sys.platform == "darwin" else rss * 1024}
    if device == "mps":
        import torch
        result.update(mps_current_allocated_bytes=torch.mps.current_allocated_memory(),
                      mps_driver_allocated_bytes=torch.mps.driver_allocated_memory())
    if device.startswith("cuda"):
        import torch
        free, total = torch.cuda.mem_get_info(device)
        result.update(cuda_peak_allocated_bytes=torch.cuda.max_memory_allocated(device),
                      cuda_peak_reserved_bytes=torch.cuda.max_memory_reserved(device),
                      cuda_free_bytes=free, cuda_total_bytes=total)
    return result


def validate_fixture(record):
    if digest(record.get("cases")) != BASELINE_CASES_SHA256:
        raise ValueError("Fixture must contain exactly the preserved nine queries and 135 ordered candidates")
    return record


def _diagnostic_rows(rows, run):
    by_id = {row.chunk_id: row for row in rows}
    pairs = sorted(run["pairs"], key=lambda p: (p.get("final_rank", 0), -p["rerank_score"], p["rrf_rank"]))
    result = []
    for rank, pair in enumerate(pairs, 1):
        original = by_id[pair["chunk_id"]]
        result.append(summarize(original) | {"rrf_rank": pair["rrf_rank"], "rerank_rank": rank,
            "rerank_score": pair["rerank_score"], "citation_match_status": pair["citation_audit"]["status"]
            if "citation_audit" in pair else None, "is_annex": original.metadata.get("is_annex"),
            "document_component_id": original.metadata.get("document_component_id")})
    return result


def diagnose_citations(args):
    """Nine-query diagnostic only. No relevance labels or system IR metrics."""
    record = validate_fixture(json.loads(args.candidates.read_text()))
    if digest(record["cases"]) != digest(restore_baseline_candidates()["cases"]):
        raise ValueError("Source/candidates no longer match the preserved baseline")
    reranker = LegalReranker(device=args.device, batch_size=1)
    reranker.load()
    cases = []
    for case in record["cases"]:
        rows = [search.HybridSearchResult(**row) for row in case["candidates"]]
        before = digest([as_hybrid_dict(row) for row in rows])
        modes = {}
        for name, policy, strategy in (("warn", "warn", "cross_encoder"),
                ("sliding_window", "sliding_window", "cross_encoder"),
                ("legal_aware_window", "legal_aware_window", "cross_encoder"),
                ("citation_aware", "legal_aware_window", "citation_aware")):
            reranker.truncation_policy, reranker.ranking_strategy = policy, strategy
            results = reranker.rerank(case["query"], rows)
            run = copy.deepcopy(reranker.last_run)
            assert len(run["pairs"]) == 15 and len({r.chunk_id for r in results}) == 5
            for result in results:
                source = next(row for row in rows if row.chunk_id == result.chunk_id)
                assert digest(result.metadata) == digest(source.metadata) and result.rrf_score == source.rrf_score
            for pair in run["pairs"]:
                if "citation_audit" not in pair:
                    pair["citation_audit"] = validate_citations(parse_citations(case["query"]),
                        next(row.metadata for row in rows if row.chunk_id == pair["chunk_id"]))
            modes[name] = {"top5": [summarize(r) for r in results], "run": run,
                           "all15": _diagnostic_rows(rows, run)}
        assert before == digest([as_hybrid_dict(row) for row in rows])
        assert {p["chunk_id"]: p["rerank_score"] for p in modes["legal_aware_window"]["run"]["pairs"]} == {
            p["chunk_id"]: p["rerank_score"] for p in modes["citation_aware"]["run"]["pairs"]}
        cases.append({"query": case["query"], "domain": case["domain"],
            "hybrid_top5": [summarize(r) for r in rows[:5]], "modes": modes})
        print(json.dumps({"diagnostic_query": case["query"], "device": reranker.device,
                          "citation_top1": modes["citation_aware"]["top5"][0]["chunk_id"]}), flush=True)
    return {"measured_at_utc": datetime.now(timezone.utc).isoformat(), "model": reranker.info(),
        "cases": cases, "input_canonical_sha256": digest(record["cases"]),
        "candidate_file_sha256": hashlib.sha256(args.candidates.read_bytes()).hexdigest(),
        "latency_note": "One diagnostic inference/query/mode; includes cold shapes. Not a latency benchmark or SLA.",
        "scientific_relevance_metrics": None, "optimization_status": "PENDING_CUDA_EVIDENCE"}


def portable_bundle(output):
    """Build locally; never upload, attach credentials or include the corpus."""
    if output.exists():
        raise FileExistsError("Choose a fresh bundle path")
    record = validate_fixture(restore_baseline_candidates())
    names = ["backend/benchmark_reranker.py", *["backend/src/" + name for name in (
        "__init__.py", "search.py", "config.py", "vectorize.py", "rerank.py", "rerank_windows.py", "legal_citation.py")]]
    payload = {name: (search.ROOT / name).read_bytes() for name in names}
    payload["fixtures/task65_candidates.json"] = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
    manifest = {"model": "BAAI/bge-reranker-base", "revision": MODEL_REVISIONS["BAAI/bge-reranker-base"],
        "input_canonical_sha256": digest(record["cases"]), "queries": 9, "pairs": 135,
        "files_sha256": {name: hashlib.sha256(raw).hexdigest() for name, raw in payload.items()},
        "sharing_authorized": False, "upload_performed": False,
        "scope": "Code and exact legal diagnostic fixture only; no full corpus/index/vectors/credentials/weights"}
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for name, raw in payload.items():
            bundle.writestr(name, raw)
        bundle.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return manifest


def gpu_environment():
    import torch
    from importlib.metadata import PackageNotFoundError, version
    versions = {}
    for name in ("torch", "transformers", "tokenizers", "sentence-transformers"):
        try:
            versions[name] = version(name)
        except PackageNotFoundError:
            versions[name] = None
    result = {"python": sys.version, "platform": platform.platform(), "versions": versions,
              "cuda_available": torch.cuda.is_available(), "cuda_version": torch.version.cuda,
              "mps_available": torch.backends.mps.is_available(), "cpu_threads": torch.get_num_threads()}
    if result["cuda_available"]:
        prop = torch.cuda.get_device_properties(0)
        free, total = torch.cuda.mem_get_info(0)
        result.update(gpu_name=prop.name, compute_capability=[prop.major, prop.minor],
            vram_total_bytes=total, vram_free_bytes=free,
            tf32_matmul=torch.backends.cuda.matmul.allow_tf32, tf32_cudnn=torch.backends.cudnn.allow_tf32)
    return result


def gpu_matrix(record, *, runs=3, warmup=1, preloaded=None):
    """CUDA-only matrix: FP32/FP16 x batch 1/4/8 x three policies.

    Takes only the hash-checked fixture, so it runs without corpus or Qdrant.
    Dynamic padding is the existing behavior. No new optimization is enabled.
    """
    import torch
    validate_fixture(record)
    environment = gpu_environment()
    if not environment["cuda_available"]:
        return {"status": "PENDING_NO_CUDA", "environment": environment, "configurations": [],
                "input_canonical_sha256": digest(record["cases"]), "target100ms_met": None}
    if runs < 3 or warmup < 1:
        raise ValueError("Use at least three measured runs and one warmup")
    old_tf32 = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
    torch.backends.cuda.matmul.allow_tf32 = torch.backends.cudnn.allow_tf32 = False
    environment.update(tf32_matmul=False, tf32_cudnn=False)
    configurations, references = [], {}
    try:
        for dtype in ("float32", "float16"):
            if dtype == "float16" and torch.cuda.get_device_capability(0) < (5, 3):
                configurations.append({"dtype": dtype, "status": "UNSUPPORTED_GPU"})
                continue
            reranker = preloaded if dtype == "float32" and preloaded is not None else LegalReranker(
                device="cuda", batch_size=1, inference_dtype=dtype, local_files_only=False)
            if reranker.model_name != "BAAI/bge-reranker-base" or reranker.revision != MODEL_REVISIONS["BAAI/bge-reranker-base"]:
                raise ValueError("GPU matrix requires the pinned base model")
            if (not reranker.device.startswith("cuda") or reranker.inference_dtype != dtype
                    or reranker.max_length != 512 or reranker.window_overlap != 64 or not reranker.repeat_legal_header):
                raise ValueError("Preloaded model device/precision differs from matrix")
            reranker.load()
            for batch_size in (1, 4, 8):
                reranker.batch_size = batch_size
                for policy in ("truncate", "sliding_window", "legal_aware_window"):
                    reranker.truncation_policy = policy
                    reranker.ranking_strategy = "cross_encoder"
                    cases, samples, memory = [], [], []
                    for case in record["cases"]:
                        rows = [search.HybridSearchResult(**r) for r in case["candidates"]]
                        for _ in range(warmup):
                            reranker.rerank(case["query"], rows)
                        measured, first = [], None
                        for _ in range(runs):
                            torch.cuda.synchronize()
                            torch.cuda.reset_peak_memory_stats()
                            results = reranker.rerank(case["query"], rows)
                            torch.cuda.synchronize()
                            sample = copy.deepcopy(reranker.last_run["timings_seconds"])
                            measured.append(sample)
                            memory.append(memory_snapshot("cuda"))
                            if first is None:
                                first = {"top5": [summarize(r) for r in results], "run": copy.deepcopy(reranker.last_run)}
                        if policy != "truncate" and any(not p["full_document_coverage"] for p in first["run"]["pairs"]):
                            raise ValueError("GPU run failed full token coverage")
                        original = {r.chunk_id: r for r in rows}
                        for result in results:
                            assert digest(result.metadata) == digest(original[result.chunk_id].metadata)
                            assert result.rrf_score == original[result.chunk_id].rrf_score
                        if len(results) != len({r.chunk_id for r in results}) or len(first["run"]["pairs"]) != 15:
                            raise ValueError("GPU run lost/duplicated candidates")
                        cases.append({"query": case["query"], "domain": case["domain"], **first,
                                      "samples_seconds": measured})
                        samples.extend(measured)
                    reference = references.setdefault(policy, cases)
                    differences = []
                    top5_equal, top1_changes = 0, []
                    for current, previous in zip(cases, reference):
                        top5_equal += [r["chunk_id"] for r in current["top5"]] == [r["chunk_id"] for r in previous["top5"]]
                        if current["top5"][0]["chunk_id"] != previous["top5"][0]["chunk_id"]:
                            top1_changes.append(current["query"])
                        for a, b in zip(current["run"]["pairs"], previous["run"]["pairs"]):
                            assert a["chunk_id"] == b["chunk_id"] and a["window_token_ranges"] == b["window_token_ranges"]
                            differences.extend(abs(x - y) for x, y in zip(a["window_scores"], b["window_scores"]))
                    statistics = {key: stats([s[key] for s in samples]) for key in samples[0]}
                    pairs = [p for c in cases for p in c["run"]["pairs"]]
                    configurations.append({"status": "BENCHMARKED", "model": reranker.info(), "dtype": dtype,
                        "batch_size": batch_size, "policy": policy, "warmup_per_query": warmup, "runs_per_query": runs,
                        "query_count": 9, "candidates_per_query": 15, "cases": cases, "statistics": statistics,
                        "peak_vram_allocated_bytes": max(m["cuda_peak_allocated_bytes"] for m in memory),
                        "peak_vram_reserved_bytes": max(m["cuda_peak_reserved_bytes"] for m in memory),
                        "memory_samples": memory, "total_windows": sum(p["window_count"] for p in pairs),
                        "uncovered_document_tokens": sum(p["uncovered_token_count"] for p in pairs),
                        "candidate_throughput_per_second": 15000 / statistics["total_without_load"]["mean_ms"],
                        "agreement_vs_fp32_batch1": {"same_top5_queries": top5_equal,
                            "top1_changed_queries": top1_changes, "max_absolute_window_logit_difference": max(differences)},
                        "p95_le100ms": statistics["total_without_load"]["p95_ms"] <= 100})
                    print(json.dumps({"gpu": environment["gpu_name"], "dtype": dtype, "batch": batch_size,
                        "policy": policy, "total_ms": statistics["total_without_load"]}), flush=True)
            # Release FP32 from VRAM before loading FP16, including a caller's
            # preloaded model. Memory comparisons count one resident model.
            reranker._model.to("cpu")
            del reranker
            gc.collect()
            torch.cuda.empty_cache()
    finally:
        torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = old_tf32
        if preloaded is not None and preloaded._model is not None:
            # The notebook may rerun Cell 5 with this caller-owned instance.
            # Restore its advertised device after retiring FP32 for FP16.
            preloaded._model.to(preloaded.device)
            preloaded._sync()
    return {"status": "BENCHMARKED", "measured_at_utc": datetime.now(timezone.utc).isoformat(),
        "environment": environment, "input_canonical_sha256": digest(record["cases"]),
        "model_revision": MODEL_REVISIONS["BAAI/bge-reranker-base"], "configurations": configurations,
        "target100ms_met": any(c.get("p95_le100ms", False) for c in configurations),
        "latency_unit": "one complete 15-candidate rerank; load excluded; 9 queries x measured runs",
        "scientific_relevance_metrics": None, "optimization_status": "PENDING_REVIEW_OF_CUDA_RESULTS"}


def export_gpu_csv(report, path):
    if path.exists():
        raise FileExistsError("Choose a fresh CSV path")
    fields = ["gpu", "dtype", "batch_size", "policy", "mean_ms", "p50_ms", "p95_ms", "prepare_mean_ms",
        "inference_mean_ms", "aggregation_mean_ms", "peak_vram_bytes", "windows", "uncovered_tokens", "same_top5_queries"]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for c in report["configurations"]:
            if c["status"] != "BENCHMARKED":
                continue
            s = c["statistics"]
            writer.writerow(dict(zip(fields, [report["environment"]["gpu_name"], c["dtype"], c["batch_size"], c["policy"],
                s["total_without_load"]["mean_ms"], s["total_without_load"]["p50_ms"], s["total_without_load"]["p95_ms"],
                s["prepare"]["mean_ms"], s["inference"]["mean_ms"], s["sort"]["mean_ms"], c["peak_vram_allocated_bytes"],
                c["total_windows"], c["uncovered_document_tokens"], c["agreement_vs_fp32_batch1"]["same_top5_queries"]])))


def compare_windows(args):
    raw = args.candidates.read_bytes()
    record = json.loads(raw)
    baseline = restore_baseline_candidates()
    if digest(record["cases"]) != digest(baseline["cases"]):
        raise ValueError("Comparison requires exactly the preserved nine query/candidate lists, order and scores")
    if hashlib.sha256(search.DEFAULT_INDEX.read_bytes()).hexdigest() != baseline["bm25_index_sha256"]:
        raise ValueError("BM25 artifact differs from the preserved baseline")
    reranker = LegalReranker(args.model, args.device, args.window_batch_size, max_length=args.max_length,
                            window_overlap=args.window_overlap)
    reranker.load()
    policies = {}
    for policy in ("truncate", "sliding_window", "legal_aware_window"):
        reranker.truncation_policy = policy
        cases = []
        for case in record["cases"]:
            rows = [search.HybridSearchResult(**row) for row in case["candidates"]]
            before = digest([as_hybrid_dict(row) for row in rows])
            # Warm-up is performed for each actual input/shape before timed runs.
            for _ in range(args.warmup): reranker.rerank(case["query"], rows)
            samples, memories = [], []
            first = None
            for _ in range(args.runs):
                results = reranker.rerank(case["query"], rows)
                samples.append(copy.deepcopy(reranker.last_run["timings_seconds"]))
                memories.append(memory_snapshot(reranker.device))
                if first is None:
                    first = ([summarize(row) for row in results], copy.deepcopy(reranker.last_run))
                elif [r["chunk_id"] for r in first[0]] != [r.chunk_id for r in results]:
                    raise ValueError("Nondeterministic ranking during repeated measurements")
                for result in results:
                    original = next(row for row in rows if row.chunk_id == result.chunk_id)
                    if digest(result.metadata) != digest(original.metadata) or result.rrf_score != original.rrf_score:
                        raise ValueError("Window result changed original metadata/RRF")
            if before != digest([as_hybrid_dict(row) for row in rows]):
                raise ValueError("Candidate data changed during window comparison")
            pairs = first[1]["pairs"]
            if policy != "truncate" and any(not pair["full_document_coverage"] or pair["uncovered_token_count"] for pair in pairs):
                raise ValueError("Window comparison encountered incomplete coverage")
            details = {"query": case["query"], "domain": case["domain"], "candidate_count": len(rows),
                "hybrid_top5": [summarize(row) for row in rows[:5]], "after_top5": first[0], "run": first[1],
                "samples_seconds": samples, "memory_samples": memories,
                "statistics": {key: stats([sample[key] for sample in samples]) for key in samples[0]}}
            # Record all 15 ranks for diagnostics, never feed anchor heuristics to scores.
            scores = {pair["chunk_id"]: pair["rerank_score"] for pair in pairs}
            ordered = sorted(enumerate(rows, 1), key=lambda item: (-scores[item[1].chunk_id], item[0], item[1].chunk_id))
            details["all15_ranked"] = [summarize(row) | {"rerank_rank": rank, "rrf_rank": old_rank,
                "rerank_score": scores[row.chunk_id], "mechanical_reference_check": reference_check(case["query"], row)}
                for rank, (old_rank, row) in enumerate(ordered, 1)]
            cases.append(details)
            print(json.dumps({"policy": policy, "query": case["query"], "windows": first[1]["total_windows"],
                "lost_pairs": first[1]["truncated_pairs"], "total_ms": details["statistics"]["total_without_load"]}), flush=True)
        samples = [sample for case in cases for sample in case["samples_seconds"]]
        pairs = [pair for case in cases for pair in case["run"]["pairs"]]
        policies[policy] = {"cases": cases, "warmup_runs_per_query": args.warmup, "measured_runs_per_query": args.runs,
            "pair_count": len(pairs), "truncated_pairs": sum(pair["uncovered_token_count"] > 0 for pair in pairs),
            "multi_window_pairs": sum(pair["window_count"] > 1 for pair in pairs),
            "total_windows": sum(pair["window_count"] for pair in pairs),
            "average_windows_per_candidate": sum(pair["window_count"] for pair in pairs) / len(pairs),
            "processed_pair_tokens": sum(pair["processed_pair_tokens"] for pair in pairs),
            "original_document_tokens": sum(pair["original_token_count"] for pair in pairs),
            "effective_document_tokens": sum(pair["effective_token_count"] for pair in pairs),
            "statistics": {key: stats([sample[key] for sample in samples]) for key in samples[0]}}
    return {"model": reranker.info(), "policies": policies, "platform": platform.platform(),
        "candidate_file_sha256": hashlib.sha256(raw).hexdigest(), "candidate_lists_canonical_sha256": digest(record["cases"]),
        "baseline_candidate_lists_canonical_sha256": digest(baseline["cases"]), "candidate_order_scores_metadata_match_baseline": True,
        "source_sha256": record["source_sha256"], "bm25_index_sha256": record["bm25_index_sha256"],
        "memory_note": "ru_maxrss is process lifetime peak including load; MPS values are current snapshots, not true peak or system total",
        "scientific_relevance_labels_available": False, "MRR_nDCG_Hit_accuracy": None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("capture", "measure", "restore_candidates", "compare_windows",
                                          "diagnose_citations", "portable_bundle", "gpu_matrix"))
    parser.add_argument("--candidates", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--device", choices=("cpu", "mps", "cuda"), default="cpu")
    parser.add_argument("--model", choices=tuple(MODEL_REVISIONS), default="BAAI/bge-reranker-base")
    parser.add_argument("--batches", nargs="+", type=int, default=[1, 4, 8])
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--warmup", type=int, default=1)
    parser.add_argument("--max-length", type=int, default=512)
    parser.add_argument("--window-batch-size", type=int, default=1)
    parser.add_argument("--window-overlap", type=int, default=64)
    args = parser.parse_args()
    if args.runs < 3 or args.warmup < 1 or any(n < 1 for n in args.batches):
        parser.error("Use at least 3 measured runs, 1 warmup and positive batch sizes")
    if args.output.resolve() in {search.DEFAULT_SOURCE.resolve(), search.DEFAULT_INDEX.resolve(), *PRESERVED_REPORTS}:
        parser.error("Report must not overwrite source, BM25 index or preserved baseline reports")
    if args.action in ("measure", "compare_windows", "diagnose_citations", "gpu_matrix") and (args.candidates is None or args.output.resolve() == args.candidates.resolve()):
        parser.error("Provide a candidates file and a different output path")
    if args.action in ("diagnose_citations", "portable_bundle", "gpu_matrix") and args.output.exists():
        parser.error("Choose a fresh output path to preserve recorded evidence")
    if args.action == "gpu_matrix" and (args.device != "cuda" or args.output.with_suffix(".csv").exists()):
        parser.error("GPU matrix requires --device cuda and fresh JSON/CSV paths")
    if args.action in ("diagnose_citations", "portable_bundle", "gpu_matrix") and args.model != "BAAI/bge-reranker-base":
        parser.error("Final Task 6.5 verification uses the pinned base model")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    if args.action == "portable_bundle":
        manifest = portable_bundle(args.output)
        print(json.dumps({"bundle": str(args.output), "input_sha256": manifest["input_canonical_sha256"], "upload_performed": False}))
        return
    actions = {"capture": capture, "restore_candidates": restore_baseline_candidates,
               "measure": lambda: measure(args), "compare_windows": lambda: compare_windows(args),
               "diagnose_citations": lambda: diagnose_citations(args),
               "gpu_matrix": lambda: gpu_matrix(json.loads(args.candidates.read_text()), runs=args.runs, warmup=args.warmup)}
    report = actions[args.action]()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    if args.action == "gpu_matrix":
        export_gpu_csv(report, args.output.with_suffix(".csv"))
    print("VERIFICATION_SAVED", args.output)


if __name__ == "__main__":
    main()
