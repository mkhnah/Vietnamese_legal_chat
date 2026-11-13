"""Lossless token-ID window planning; boundaries are hints, never legal labels.

All ranges are zero-based, half-open in the original complete chunk (including
its header). Repeated source headers are recorded separately from these ranges.
No decode/re-encode of document fragments is used.
"""

from bisect import bisect_right
from dataclasses import dataclass
import hashlib
import json
import re
from typing import Any


class WindowPlanError(ValueError):
    pass


@dataclass
class WindowPlan:
    features: list[dict[str, list[int]]]
    ranges: list[list[int]]
    pair_lengths: list[int]
    original_document_ids: list[int]
    original_pair_tokens: int
    audit: dict[str, Any]


def ids_digest(ids: list[int]) -> str:
    return hashlib.sha256(json.dumps(ids, separators=(",", ":")).encode()).hexdigest()


def coverage_audit(original: list[int], ranges: list[list[int]], slices: list[list[int]]) -> dict[str, Any]:
    if not original or len(ranges) != len(slices) or not ranges:
        raise WindowPlanError("Empty or inconsistent window coverage inputs")
    reconstructed: list[int | None] = [None] * len(original)
    previous_start = -1
    for (start, end), token_ids in zip(ranges, slices):
        if not (0 <= start < end <= len(original)) or start <= previous_start:
            raise WindowPlanError("Invalid/non-progressing document window ranges")
        if token_ids != original[start:end]:
            raise WindowPlanError("Window token IDs differ from their original source range")
        for index, token_id in enumerate(token_ids, start):
            if reconstructed[index] is not None and reconstructed[index] != token_id:
                raise WindowPlanError("Overlapping windows disagree on source token IDs")
            reconstructed[index] = token_id
        previous_start = start
    covered = sum(token_id is not None for token_id in reconstructed)
    full = covered == len(original)
    return {"original_token_count": len(original), "effective_token_count": covered,
            "full_document_coverage": full, "uncovered_token_count": len(original) - covered,
            "original_document_ids_sha256": ids_digest(original),
            "reconstructed_document_ids_sha256": ids_digest(reconstructed) if full else None,
            "token_ids_verified": True}


def legal_boundaries(text: str, offsets: list[tuple[int, int]], metadata: dict) -> list[dict[str, Any]]:
    """Literal line boundaries + existing labels; never infer point parentage.

    Annex identity remains in source metadata/header; no remapping to a matching
    numbered article of the main document. Clause/point lists only corroborate a
    literal marker, not supply missing legal text or parent introductions.
    """
    pattern = re.compile(r"(?mi)^[ \t]*(?:(điều)\s+(\d+[a-zđ]?)(?:[.:]|\s)|(?:(\d{1,3})[.)]|([a-zđ])[.)])\s+)")
    ends = [end for _, end in offsets]
    result = []
    for match in pattern.finditer(text):
        if match.group(1):
            kind, label = "article", match.group(2)
            labels = {str(metadata.get("article_number", "")).casefold()}
        elif match.group(3):
            kind, label = "clause", match.group(3)
            labels = {str(n) for n in metadata.get("clause_ids", [])}
        else:
            kind, label = "point", match.group(4)
            labels = {str(n).casefold() for n in metadata.get("point_ids", [])}
        char_start = match.start() + len(match.group(0)) - len(match.group(0).lstrip(" \t"))
        token = bisect_right(ends, char_start)
        if 0 < token < len(offsets):
            result.append({"token": token, "char": char_start, "kind": kind,
                           "literal_label": label, "label_in_source_metadata": label.casefold() in labels})
    return result


def build_windows(tokenizer, query_ids: list[int], text: str, metadata: dict, *, max_length: int,
                  overlap: int, legal_aware: bool, repeat_header: bool = True) -> WindowPlan:
    special = tokenizer.num_special_tokens_to_add(pair=True)
    budget = max_length - len(query_ids) - special
    if budget <= 0:
        raise WindowPlanError("Query leaves no document budget; query was not truncated")
    options = {"add_special_tokens": False, "truncation": False}
    if legal_aware:
        if not getattr(tokenizer, "is_fast", False):
            raise WindowPlanError("Legal-aware windowing requires the pinned fast tokenizer with offsets")
        options["return_offsets_mapping"] = True
    encoded = tokenizer(text, **options)
    original = encoded["input_ids"]
    if not original:
        raise WindowPlanError("Document contains no model tokens")
    offsets = encoded.get("offset_mapping", [])
    if legal_aware and (len(offsets) != len(original) or any(a > b for a, b in offsets)):
        raise WindowPlanError("Invalid source token offset mapping")
    boundaries = legal_boundaries(text, offsets, metadata) if legal_aware else []
    boundary_tokens = sorted({row["token"] for row in boundaries})
    header_ids: list[int] = []
    header_reason = "disabled"
    header = metadata.get("chunk_header")
    if legal_aware and repeat_header:
        header_reason = "missing_or_not_exact_source_prefix"
        if isinstance(header, str) and header and text.startswith(header):
            count = 0
            while count < len(offsets) and offsets[count][1] <= len(header):
                count += 1
            if 0 < count <= budget // 3:
                header_ids = original[:count]
                header_reason = "repeat_exact_source_prefix_when_not_already_in_range"
            else:
                header_reason = "source_header_too_long_for_reserved_budget"
    ranges, features, pair_lengths, header_counts, decisions = [], [], [], [], []
    start = 0
    while start < len(original):
        prefix = header_ids if start >= len(header_ids) and header_ids else []
        capacity = budget - len(prefix)
        header_omitted_for_unit = False
        if legal_aware and prefix:
            # Preserve an otherwise fitting unit ahead of repeating optional
            # context. Header tokens remain covered by the original first span.
            fitting = [p for p in [*boundary_tokens, len(original)] if start < p <= start + budget]
            if fitting and max(fitting) > start + capacity:
                prefix, capacity, header_omitted_for_unit = [], budget, True
        end = min(start + capacity, len(original))
        end_kind = "document_end" if end == len(original) else "token_fallback"
        if legal_aware and end < len(original):
            eligible = [p for p in boundary_tokens if start < p <= end]
            if eligible:
                end = max(eligible)
                end_kind = "legal_boundary"
        span = original[start:end]
        document_ids = prefix + span
        pair = tokenizer.build_inputs_with_special_tokens(query_ids, document_ids)
        if len(pair) != len(query_ids) + len(document_ids) + special or len(pair) > max_length:
            raise WindowPlanError("Window encoded pair exceeds the exact dynamic token budget")
        feature = {"input_ids": pair, "attention_mask": [1] * len(pair)}
        if "token_type_ids" in getattr(tokenizer, "model_input_names", []):
            feature["token_type_ids"] = tokenizer.create_token_type_ids_from_sequences(query_ids, document_ids)
        features.append(feature)
        ranges.append([start, end])
        pair_lengths.append(len(pair))
        header_counts.append(len(prefix))
        decisions.append({"start": start, "end": end, "end_kind": end_kind,
                          "repeated_source_header_tokens": len(prefix),
                          "header_omitted_to_preserve_unit": header_omitted_for_unit})
        if end == len(original):
            break
        effective_overlap = min(overlap, max(0, end - start - 1))
        next_start = end - effective_overlap
        if legal_aware:
            eligible = [p for p in boundary_tokens
                        if start + max(1, capacity // 4) <= p <= next_start]
            if eligible:
                next_start = max(eligible)
            if end in boundary_tokens:
                next_unit_end = min([p for p in boundary_tokens if p > end] + [len(original)])
                unit_length = next_unit_end - end
                if unit_length <= budget:
                    next_capacity = budget - len(header_ids)
                    if unit_length > next_capacity:
                        next_capacity = budget  # Optional header yields to a whole legal unit.
                    next_start = max(next_start, end - max(0, next_capacity - unit_length))
                elif end - start <= overlap:
                    next_start = end  # Avoid repeated tiny prefix windows before an oversized unit.
        if not start < next_start <= end:
            raise WindowPlanError("Window plan failed to make progress without a gap")
        start = next_start
    audit = coverage_audit(original, ranges, [original[a:b] for a, b in ranges])
    if not audit["full_document_coverage"]:
        raise WindowPlanError("Window plan does not cover all original document token IDs")
    audit.update(window_count=len(ranges), window_token_ranges=ranges, document_budget=budget,
        query_tokens=len(query_ids), special_tokens=special, window_pair_token_counts=pair_lengths,
        processed_pair_tokens=sum(pair_lengths), processed_document_tokens=sum(b - a for a, b in ranges) + sum(header_counts),
        overlap_requested_tokens=overlap, overlap_effective_tokens=[ranges[i - 1][1] - ranges[i][0] for i in range(1, len(ranges))],
        added_header={"reason": header_reason, "source_text": header if header_ids else None,
                      "token_count": len(header_ids), "per_window_token_counts": header_counts},
        legal_boundaries=boundaries, window_decisions=decisions)
    return WindowPlan(features, ranges, pair_lengths, original, len(query_ids) + len(original) + special, audit)
