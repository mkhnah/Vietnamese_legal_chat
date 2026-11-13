"""Task 6.5: optional, query/document cross-encoder after unchanged Hybrid Search.

Raw logits are relevance scores, not calibrated probabilities. Model downloads
are opt-in; cached inference is local-only by default. No legal source, BM25
artifact or Qdrant data is written by this module.
"""

from __future__ import annotations

import argparse
import copy
from dataclasses import asdict, dataclass, field
from importlib.metadata import version
import json
import logging
import math
import re
import threading
import time
from typing import Any

from backend.src.search import HybridSearchResult, RetrievalError, _canonical
from backend.src.rerank_windows import WindowPlanError, build_windows, coverage_audit
from backend.src.legal_citation import parse_citations, validate_citations, citation_ranking_key

LOGGER = logging.getLogger(__name__)
MODEL_REVISIONS = {
    "BAAI/bge-reranker-base": "2cfc18c9415c912f9d8155881c133215df768a70",
    "BAAI/bge-reranker-large": "55611d7bca2a7133960a6d3b71e083071bbfc312",
}


class RerankerError(RuntimeError):
    """Actionable inference/load failure, with no silent model/device fallback."""


class RerankerInputError(ValueError):
    pass


@dataclass(frozen=True)
class RerankedSearchResult(HybridSearchResult):
    # Inherited score remains the original RRF score.
    source: str = "rerank"
    rerank_score: float = 0.0
    rerank_rank: int = 0
    rrf_rank: int = 0
    pair_tokens_original: int = 0
    pair_tokens_used: int = 0
    rerank_truncated: bool = False
    window_count: int = 1
    window_token_ranges: list[list[int]] = field(default_factory=list)
    window_scores: list[float] = field(default_factory=list)
    selected_window_index: int = 0
    original_token_count: int = 0
    effective_token_count: int = 0
    full_document_coverage: bool = False
    added_header: dict[str, Any] = field(default_factory=dict)
    ranking_strategy: str = "cross_encoder"
    citation_match_score: float | None = None
    final_ranking_score: float | None = None
    final_ranking_key: list = field(default_factory=list)
    citation_audit: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "rrf_score": self.rrf_score}


def select_device(requested: str | None, torch_module=None) -> str:
    if torch_module is None:
        import torch as torch_module
    if requested is None:
        if torch_module.cuda.is_available():
            return "cuda"
        if torch_module.backends.mps.is_available():
            return "mps"
        return "cpu"
    if not isinstance(requested, str) or not re.fullmatch(r"cpu|mps|cuda(?::\d+)?", requested):
        raise RerankerError("device must be cpu, mps, cuda or cuda:<index>")
    if requested.startswith("cuda"):
        if not torch_module.cuda.is_available():
            raise RerankerError("Requested CUDA is unavailable; choose an available device explicitly")
        index = int(requested.split(":")[1]) if ":" in requested else 0
        if index >= torch_module.cuda.device_count():
            raise RerankerError("Requested CUDA device index is unavailable")
    if requested == "mps" and not torch_module.backends.mps.is_available():
        raise RerankerError("Requested MPS is unavailable; choose cpu explicitly")
    return requested


class LegalReranker:
    def __init__(self, model_name: str = "BAAI/bge-reranker-base", device: str | None = None,
                 batch_size: int = 8, *, max_length: int = 512,
                 truncation_policy: str = "warn", local_files_only: bool = True,
                 revision: str | None = None, window_overlap: int = 64,
                 repeat_legal_header: bool = True, ranking_strategy: str = "cross_encoder",
                 inference_dtype: str = "float32"):
        if model_name not in MODEL_REVISIONS:
            raise RerankerError("Choose the explicit BAAI/bge-reranker-base or BAAI/bge-reranker-large model")
        if type(batch_size) is not int or batch_size <= 0:
            raise RerankerInputError("batch_size must be a positive integer")
        if type(max_length) is not int or not 8 <= max_length <= 512:
            raise RerankerInputError("max_length must be between 8 and the supported 512-token pair limit")
        if truncation_policy not in ("warn", "truncate", "error", "sliding_window", "legal_aware_window"):
            raise RerankerInputError("Unknown truncation policy")
        if type(window_overlap) is not int or window_overlap < 0:
            raise RerankerInputError("window_overlap must be a nonnegative integer")
        if type(repeat_legal_header) is not bool:
            raise RerankerInputError("repeat_legal_header must be boolean")
        if ranking_strategy not in ("cross_encoder", "citation_aware"):
            raise RerankerInputError("Unknown ranking strategy")
        if inference_dtype not in ("float32", "float16"):
            raise RerankerInputError("inference_dtype must be float32 or float16")
        revision = revision or MODEL_REVISIONS[model_name]
        if not re.fullmatch(r"[a-f0-9]{40}", revision):
            raise RerankerInputError("Use an immutable 40-character model revision")
        self.model_name, self.revision = model_name, revision
        self.device = select_device(device)
        if inference_dtype == "float16" and not self.device.startswith("cuda"):
            raise RerankerInputError("float16 experiments require an explicit available CUDA device")
        self.batch_size, self.max_length = batch_size, max_length
        self.truncation_policy, self.local_files_only = truncation_policy, local_files_only
        self.window_overlap, self.repeat_legal_header = window_overlap, repeat_legal_header
        self.ranking_strategy = ranking_strategy
        self.inference_dtype = inference_dtype
        self._last_batch_stats = {}
        self._tokenizer = self._model = None
        self._lock = threading.RLock()
        self.load_seconds: float | None = None
        self.last_run: dict[str, Any] | None = None

    def _sync(self) -> None:
        import torch
        if self.device.startswith("cuda"):
            torch.cuda.synchronize(self.device)
        elif self.device == "mps":
            torch.mps.synchronize()

    def load(self) -> LegalReranker:
        """Load once per instance; reuse installed transformers and HF cache."""
        with self._lock:
            if self._model is not None:
                return self
            started = time.perf_counter()
            try:
                import torch
                from transformers import AutoModelForSequenceClassification, AutoTokenizer

                options = {"revision": self.revision, "local_files_only": self.local_files_only,
                           "trust_remote_code": False}
                tokenizer = AutoTokenizer.from_pretrained(self.model_name, **options)
                model = AutoModelForSequenceClassification.from_pretrained(
                    self.model_name, **options, torch_dtype=getattr(torch, self.inference_dtype), use_safetensors=True)
                if model.config.num_labels != 1:
                    raise RerankerError("Reranker must return exactly one relevance logit per pair")
                actual = getattr(model.config, "_commit_hash", None)
                if actual is not None and actual != self.revision:
                    raise RerankerError("Loaded model revision differs from the requested immutable revision")
                tokenizer_limit = tokenizer.model_max_length
                position_limit = getattr(model.config, "max_position_embeddings", 514) - 2
                if self.max_length > min(tokenizer_limit, position_limit):
                    raise RerankerError("max_length exceeds the loaded model/tokenizer limit")
                model.to(self.device)
                model.eval()
                model.requires_grad_(False)
                self._sync()
                self._tokenizer, self._model = tokenizer, model
                self.load_seconds = time.perf_counter() - started
                LOGGER.info("Loaded reranker model=%s revision=%s device=%s dtype=%s seconds=%.3f",
                            self.model_name, self.revision, self.device, self.inference_dtype, self.load_seconds)
            except Exception as exc:
                LOGGER.error("Reranker load failed model=%s device=%s type=%s", self.model_name, self.device, type(exc).__name__)
                if isinstance(exc, RerankerError):
                    raise
                raise RerankerError(f"Cannot load reranker ({type(exc).__name__}); check the pinned model cache, memory and device. "
                                    "No other model/device was selected.") from None
        return self

    def info(self) -> dict[str, Any]:
        return {"model_name": self.model_name, "revision": self.revision, "device": self.device,
                "dtype": self.inference_dtype, "batch_size": self.batch_size, "max_length": self.max_length,
                "truncation_policy": self.truncation_policy, "score_kind": "raw_logit_not_probability",
                "window_overlap": self.window_overlap, "repeat_legal_header": self.repeat_legal_header,
                "window_aggregation": "max_raw_logit",
                "ranking_strategy": self.ranking_strategy,
                "load_seconds": self.load_seconds,
                "versions": {name: version(name) for name in ("torch", "transformers", "sentence-transformers")}}

    @staticmethod
    def _validate_candidates(candidates: list) -> tuple[list[HybridSearchResult], int]:
        if not isinstance(candidates, list):
            raise RerankerInputError("candidates must be a list of HybridSearchResult")
        if len(candidates) > 15:
            raise RerankerInputError("Expected at most 15 Hybrid Search candidates; refusing silent slicing")
        unique = {}
        duplicates = 0
        for row in candidates:
            if not isinstance(row, HybridSearchResult) or isinstance(row, RerankedSearchResult):
                raise RerankerInputError("Each candidate must be an original HybridSearchResult")
            if not isinstance(row.chunk_id, str) or not row.chunk_id.strip():
                raise RerankerInputError("Missing/empty chunk_id")
            if not isinstance(row.chunk_text, str) or not row.chunk_text.strip():
                raise RerankerInputError("Missing/empty chunk_text")
            if type(row.score) not in (int, float) or not math.isfinite(row.score):
                raise RerankerInputError("Invalid original RRF score")
            if (not isinstance(row.metadata, dict) or row.metadata.get("chunk_id") != row.chunk_id
                    or row.metadata.get("chunk_text") != row.chunk_text):
                raise RerankerInputError("Candidate identity/text disagrees with its original metadata")
            try:
                signature = _canonical(asdict(row))
            except (ValueError, TypeError):
                raise RerankerInputError("Candidate metadata/scores must be finite JSON data") from None
            if row.chunk_id in unique:
                if signature != unique[row.chunk_id][1]:
                    raise RerankerInputError("Duplicate chunk_id has conflicting metadata or retrieval information")
                duplicates += 1
                continue
            unique[row.chunk_id] = (row, signature)
        if duplicates:
            LOGGER.warning("Reranker duplicate IDs=%s; retained first candidate and scored once", duplicates)
        # Reconstruct the exact Task 6.4 tie policy even for an unsorted caller.
        return sorted([entry[0] for entry in unique.values()], key=lambda row: (-row.rrf_score, row.chunk_id)), duplicates

    def _score_features(self, features, *, window_mode=False):
        import torch

        order = list(range(len(features)))
        scores = [None] * len(features)
        padded_tokens = 0
        batch_lengths = []
        with torch.inference_mode():
            for start in range(0, len(order), self.batch_size):
                indices = order[start:start + self.batch_size]
                examples = [features[i] for i in indices]
                lengths = [len(row["input_ids"]) for row in examples]
                padded_tokens += max(lengths) * len(lengths)
                batch_lengths.append(lengths)
                inputs = self._tokenizer.pad(examples, padding=True, return_tensors="pt")
                inputs = {key: value.to(self.device) for key, value in inputs.items()}
                logits = self._model(**inputs, return_dict=True).logits
                if tuple(logits.shape) != (len(examples), 1):
                    raise RerankerError("Invalid window logits" if window_mode else "Expected one raw relevance logit per candidate")
                if not torch.isfinite(logits).all().item():
                    raise RerankerError("Invalid window logits; NaN/Inf" if window_mode else "Reranker returned NaN/Inf; no partial results returned")
                for index, score in zip(indices, logits.detach().float().cpu().flatten().tolist()):
                    scores[index] = score
        unpadded = sum(len(row["input_ids"]) for row in features)
        self._last_batch_stats = {"batch_count": len(batch_lengths), "batch_lengths": batch_lengths,
            "unpadded_tokens": unpadded, "padded_tokens": padded_tokens,
            "padding_tokens": padded_tokens - unpadded,
            "padding_fraction": (padded_tokens - unpadded) / padded_tokens if padded_tokens else 0,
            "feature_inference_order": order}
        return scores

    def rerank(self, query: str, candidates: list, top_k: int = 5) -> list[RerankedSearchResult]:
        with self._lock:
            if self.ranking_strategy == "cross_encoder":
                return self._rerank_base(query, candidates, top_k)
            return self._rerank_citation(query, candidates, top_k)

    def _rerank_citation(self, query, candidates, top_k):
        self.last_run = None
        if not isinstance(query, str) or type(top_k) is not int or not isinstance(candidates, list):
            return self._rerank_base(query, candidates, top_k)
        if not query.strip() or not candidates or top_k <= 0:
            return self._rerank_base(query, candidates, top_k)
        started = time.perf_counter()
        rows, duplicates = self._validate_candidates(candidates)
        references = parse_citations(query)
        validations = {row.chunk_id: validate_citations(references, row.metadata) for row in rows}
        original_ranks = {row.chunk_id: i for i, row in enumerate(rows, 1)}
        matching = [row for row in rows if validations[row.chunk_id]["status"] == "MATCH"]
        retained = rows
        audit = {"strategy": self.ranking_strategy, "hard_filter": False,
            "reference_count": len(references), "original_candidate_count": len(rows),
            "citation_explicit": bool(references),
            "law_unspecified": any(r.article and not r.law_id for r in references),
            "multiple_references": len(references) > 1,
            "retained_candidate_count": len(retained), "exact_match_count": len(matching),
            "excluded_ids": [row.chunk_id for row in rows if row not in retained],
            "candidates": [{"chunk_id": row.chunk_id, "rrf_rank": original_ranks[row.chunk_id],
                            **validations[row.chunk_id]} for row in rows],
            "fallback": "KEEP_ALL_WITH_UNVERIFIED_CITATION" if references and not matching else
                        "BASELINE_NO_CITATION" if not references else "NONE",
            "legal_correctness_certified": False,
            "ordering": "lexicographic: complete_match_tier, law/article/clause/point/component/parent/annex checks, raw_logit, -rrf_rank",
            "check_encoding": {"match": 2, "unknown_or_not_requested": 1, "mismatch": 0},
            "scalar_composite_score": None}
        before_seconds = time.perf_counter() - started
        # The baseline still scores every retained candidate. Reconstructing
        # from its complete audit allows promotion of a former rank 7/15;
        # reranking only its returned Top-5 would silently lose candidates.
        self._rerank_base(query, retained, 5)
        after_started = time.perf_counter()
        by_id = {row.chunk_id: row for row in rows}
        pairs = self.last_run["pairs"]
        for pair in pairs:
            pair["rrf_rank"] = original_ranks[pair["chunk_id"]]
            pair["citation_audit"] = validations[pair["chunk_id"]]
        ordered = sorted(pairs, key=lambda p: citation_ranking_key(validations[p["chunk_id"]],
            p["rerank_score"], p["rrf_rank"], self.ranking_strategy), reverse=True)
        results = []
        for rank, pair in enumerate(ordered, 1):
            pair["final_rank"] = rank
            if rank > min(top_k, 5):
                continue
            validation = validations[pair["chunk_id"]]
            values = asdict(by_id[pair["chunk_id"]])
            values.update(source="rerank", rerank_score=pair["rerank_score"], rerank_rank=rank,
                rrf_rank=pair["rrf_rank"], pair_tokens_original=pair["original_tokens"],
                pair_tokens_used=pair["used_tokens"], rerank_truncated=pair["truncated"],
                ranking_strategy=self.ranking_strategy,
                citation_match_score=validation["best"]["match_fraction"] if validation["best"] else None,
                final_ranking_score=None,
                final_ranking_key=list(citation_ranking_key(validation, pair["rerank_score"], pair["rrf_rank"], self.ranking_strategy)),
                citation_audit=validation)
            values.update({key: pair[key] for key in ("window_count", "window_token_ranges", "window_scores",
                "selected_window_index", "original_token_count", "effective_token_count", "full_document_coverage", "added_header")})
            results.append(RerankedSearchResult(**values))
        extra_seconds = before_seconds + time.perf_counter() - after_started
        self.last_run.update(citation=audit, duplicate_count=duplicates, returned_count=len(results),
                             citation_seconds=extra_seconds, ranking_strategy=self.ranking_strategy)
        self.last_run["timings_seconds"]["total_without_load"] += extra_seconds
        return results

    def _rerank_base(self, query: str, candidates: list, top_k: int = 5) -> list[RerankedSearchResult]:
        if not isinstance(query, str):
            raise RerankerInputError("query must be a string")
        if type(top_k) is not int:
            raise RerankerInputError("top_k must be an integer")
        if not isinstance(candidates, list):
            raise RerankerInputError("candidates must be a list")
        with self._lock:
            self.last_run = None
            if not query.strip() or not candidates or top_k <= 0:
                return []
            if self.truncation_policy in ("sliding_window", "legal_aware_window"):
                return self._rerank_windows(query, candidates, top_k)
            started = time.perf_counter()
            rows, duplicates = self._validate_candidates(candidates)
            validation_seconds = time.perf_counter() - started
            self.load()
            # Cold model load is recorded separately, never in warm rerank total.
            prepare_started = time.perf_counter()
            try:
                import torch

                query_ids = self._tokenizer(query, add_special_tokens=False, truncation=False)["input_ids"]
                special = self._tokenizer.num_special_tokens_to_add(pair=True)
                if len(query_ids) + special >= self.max_length:
                    raise RerankerInputError("Query leaves no document capacity; refusing to truncate the legal query")
                texts = [row.chunk_text for row in rows]
                text_ids = self._tokenizer(texts, add_special_tokens=False, truncation=False)["input_ids"]
                lengths = [len(query_ids) + len(ids) + special for ids in text_ids]
                truncated = [length > self.max_length for length in lengths]
                if any(truncated):
                    if self.truncation_policy == "error":
                        raise RerankerInputError("Pair exceeds max_length; explicit truncation_policy=warn is required to truncate")
                    LOGGER.warning("Reranker truncating document tail pairs=%s/%s max_length=%s; query preserved",
                                   sum(truncated), len(rows), self.max_length)
                encoded = self._tokenizer([query] * len(rows), texts, add_special_tokens=True,
                    truncation="only_second", max_length=self.max_length, padding=False)
                used = [len(ids) for ids in encoded["input_ids"]]
                if any(n > self.max_length or n != min(length, self.max_length) for n, length in zip(used, lengths)):
                    raise RerankerError("Tokenizer length/truncation contract mismatch")
                prepare_seconds = time.perf_counter() - prepare_started
                self._sync()
                inference_started = time.perf_counter()
                features = [{key: values[i] for key, values in encoded.items()} for i in range(len(rows))]
                scores = self._score_features(features)
                self._sync()
                inference_seconds = time.perf_counter() - inference_started
                sorting_started = time.perf_counter()
                audits = []
                for i, ids in enumerate(text_ids):
                    kept = used[i] - len(query_ids) - special
                    audit = coverage_audit(ids, [[0, kept]], [ids[:kept]])
                    audit.update(window_count=1, window_token_ranges=[[0, kept]], window_scores=[scores[i]],
                        selected_window_index=0, added_header={}, document_budget=self.max_length - len(query_ids) - special,
                        query_tokens=len(query_ids), special_tokens=special, window_pair_token_counts=[used[i]],
                        processed_pair_tokens=used[i], processed_document_tokens=kept)
                    audits.append(audit)
                order = sorted(range(len(rows)), key=lambda i: (-scores[i], i + 1, rows[i].chunk_id))
                results = []
                for rank, i in enumerate(order[:min(top_k, 5)], 1):
                    values = asdict(rows[i])
                    values.update(source="rerank", rerank_score=float(scores[i]), rerank_rank=rank, rrf_rank=i + 1,
                                  pair_tokens_original=lengths[i], pair_tokens_used=used[i], rerank_truncated=truncated[i])
                    values.update({key: audits[i][key] for key in (
                        "window_count", "window_token_ranges", "window_scores", "selected_window_index",
                        "original_token_count", "effective_token_count", "full_document_coverage", "added_header")})
                    results.append(RerankedSearchResult(**values))
                sort_seconds = time.perf_counter() - sorting_started
                self.last_run = {"candidate_count": len(rows), "duplicate_count": duplicates,
                    "returned_count": len(results), "truncated_count": sum(truncated),
                    "pairs": [{"chunk_id": row.chunk_id, "rrf_rank": i + 1, "rerank_score": scores[i],
                               "original_tokens": lengths[i], "used_tokens": used[i], "truncated": truncated[i]}
                               | audits[i]
                              for i, row in enumerate(rows)],
                    "timings_seconds": {"prepare": validation_seconds + prepare_seconds, "inference": inference_seconds,
                        "sort": sort_seconds, "total_without_load": validation_seconds + time.perf_counter() - prepare_started},
                    "score_kind": "raw_logit_not_probability"}
                self._window_run_totals(self.last_run)
                LOGGER.info("Reranked candidates=%s returned=%s truncated=%s device=%s total_seconds=%.4f",
                            len(rows), len(results), sum(truncated), self.device,
                            self.last_run["timings_seconds"]["total_without_load"])
                return results
            except Exception as exc:
                self.last_run = None
                LOGGER.error("Reranker inference failed type=%s device=%s", type(exc).__name__, self.device)
                if isinstance(exc, (RerankerError, RerankerInputError)):
                    raise
                raise RerankerError(f"Reranker inference failed ({type(exc).__name__}); check memory/device and inputs. "
                                    "No model/device fallback or partial result was used.") from None

    def _window_run_totals(self, run: dict) -> None:
        pairs = run["pairs"]
        windows = sum(pair["window_count"] for pair in pairs)
        run.update(truncation_policy=self.truncation_policy, truncated_pairs=run["truncated_count"],
            multi_window_pairs=sum(pair["window_count"] > 1 for pair in pairs), total_windows=windows,
            average_windows_per_candidate=windows / len(pairs),
            processed_pair_tokens=sum(pair["processed_pair_tokens"] for pair in pairs),
            processed_document_tokens=sum(pair["processed_document_tokens"] for pair in pairs),
            original_document_tokens=sum(pair["original_token_count"] for pair in pairs),
            effective_document_tokens=sum(pair["effective_token_count"] for pair in pairs),
            aggregation_seconds=run["timings_seconds"]["sort"], batch_statistics=copy.deepcopy(self._last_batch_stats))

    def _rerank_windows(self, query: str, candidates: list, top_k: int) -> list[RerankedSearchResult]:
        started = time.perf_counter()
        rows, duplicates = self._validate_candidates(candidates)
        validation_seconds = time.perf_counter() - started
        self.load()
        prepare_started = time.perf_counter()
        try:
            import torch
            query_ids = self._tokenizer(query, add_special_tokens=False, truncation=False)["input_ids"]
            plans = [build_windows(self._tokenizer, query_ids, row.chunk_text, row.metadata,
                max_length=self.max_length, overlap=self.window_overlap,
                legal_aware=self.truncation_policy == "legal_aware_window", repeat_header=self.repeat_legal_header)
                for row in rows]
            features = [feature for plan in plans for feature in plan.features]
            prepare_seconds = time.perf_counter() - prepare_started
            self._sync()
            inference_started = time.perf_counter()
            window_scores = self._score_features(features, window_mode=True)
            self._sync()
            inference_seconds = time.perf_counter() - inference_started
            aggregation_started = time.perf_counter()
            audits, scores = [], []
            offset = 0
            for plan in plans:
                n = len(plan.features)
                parts = window_scores[offset:offset + n]
                offset += n
                selected = max(range(n), key=lambda i: (parts[i], -i))
                scores.append(parts[selected])
                audit = dict(plan.audit)
                audit.update(window_scores=parts, selected_window_index=selected)
                audits.append(audit)
            order = sorted(range(len(rows)), key=lambda i: (-scores[i], i + 1, rows[i].chunk_id))
            results = []
            for rank, i in enumerate(order[:min(top_k, 5)], 1):
                values = asdict(rows[i])
                values.update(source="rerank", rerank_score=scores[i], rerank_rank=rank, rrf_rank=i + 1,
                    pair_tokens_original=plans[i].original_pair_tokens,
                    pair_tokens_used=plans[i].pair_lengths[audits[i]["selected_window_index"]], rerank_truncated=False)
                values.update({key: audits[i][key] for key in (
                    "window_count", "window_token_ranges", "window_scores", "selected_window_index",
                    "original_token_count", "effective_token_count", "full_document_coverage", "added_header")})
                results.append(RerankedSearchResult(**values))
            aggregation_seconds = time.perf_counter() - aggregation_started
            self.last_run = {"candidate_count": len(rows), "duplicate_count": duplicates, "returned_count": len(results),
                "truncated_count": 0, "score_kind": "max_pooled_raw_logit_not_probability",
                "pairs": [{"chunk_id": row.chunk_id, "rrf_rank": i + 1, "rerank_score": scores[i],
                    "original_tokens": plans[i].original_pair_tokens,
                    "used_tokens": plans[i].pair_lengths[audits[i]["selected_window_index"]], "truncated": False}
                    | audits[i] for i, row in enumerate(rows)],
                "timings_seconds": {"prepare": validation_seconds + prepare_seconds, "inference": inference_seconds,
                    "sort": aggregation_seconds, "total_without_load": validation_seconds + time.perf_counter() - prepare_started}}
            self._window_run_totals(self.last_run)
            self.last_run["truncation_policy"] = self.truncation_policy
            LOGGER.info("Reranked policy=%s candidates=%s windows=%s full_coverage=%s", self.truncation_policy,
                        len(rows), len(features), all(audit["full_document_coverage"] for audit in audits))
            return results
        except Exception as exc:
            self.last_run = None
            LOGGER.error("Window rerank failed policy=%s type=%s", self.truncation_policy, type(exc).__name__)
            if isinstance(exc, WindowPlanError):
                raise RerankerInputError(str(exc)) from None
            if isinstance(exc, (RerankerInputError, RerankerError)):
                raise
            raise RerankerError(f"Window inference failed ({type(exc).__name__}); no partial result or fallback") from None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--domain")
    parser.add_argument("--device", choices=("cpu", "cuda", "mps"))
    parser.add_argument("--model", choices=tuple(MODEL_REVISIONS), default="BAAI/bge-reranker-base")
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--max-length", type=int, default=512)
    parser.add_argument("--truncation-policy", choices=("warn", "truncate", "error", "sliding_window", "legal_aware_window"), default="warn")
    parser.add_argument("--window-overlap", type=int, default=64)
    parser.add_argument("--no-repeat-legal-header", action="store_true")
    parser.add_argument("--ranking-strategy", choices=("cross_encoder", "citation_aware"), default="cross_encoder")
    parser.add_argument("--inference-dtype", choices=("float32", "float16"), default="float32")
    parser.add_argument("--allow-download", action="store_true")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    try:
        from backend.src.search import hybrid_search
        candidates = hybrid_search(args.query, args.domain)
        reranker = LegalReranker(args.model, args.device, args.batch_size, max_length=args.max_length,
                                truncation_policy=args.truncation_policy, local_files_only=not args.allow_download,
                                window_overlap=args.window_overlap, repeat_legal_header=not args.no_repeat_legal_header,
                                ranking_strategy=args.ranking_strategy, inference_dtype=args.inference_dtype)
        results = reranker.rerank(args.query, candidates, args.top_k)
        print(json.dumps({"model": reranker.info(), "results": [row.to_dict() for row in results],
                          "run": reranker.last_run}, ensure_ascii=False, indent=2))
    except (RerankerError, RerankerInputError, RetrievalError) as exc:
        LOGGER.error("%s", exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
