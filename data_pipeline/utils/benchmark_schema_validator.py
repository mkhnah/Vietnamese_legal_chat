"""
Benchmark Schema Validator for Legal RAG Chatbot Benchmark Dataset.
Validates benchmark question files against JSON Schema Draft 2020-12
and repository-specific legal constraints.
"""

import argparse
import json
import logging
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import jsonschema
from jsonschema import Draft202012Validator

if str(Path(__file__).resolve().parents[2]) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from data_pipeline.utils.benchmark_legal_audit import (
    load_corpus, check_question_sources, check_temporal_language,
)

logger = logging.getLogger(__name__)

# Constants
DEFAULT_SCHEMA_PATH = Path("tests/benchmarks/benchmark_question.schema.json")
DEFAULT_BENCHMARK_PATH = Path("tests/benchmarks/benchmark_150_questions.json")
DEFAULT_CHUNKS_PATH = Path("data_pipeline/data/03_chunks/legal_chunks.jsonl")

DOMAIN_PREFIX_MAP = {
    "LD": "lao_dong",
    "GD": "giao_duc",
    "TT": "thue_tro",
}


def load_schema(schema_path: Optional[Path] = None) -> Tuple[Dict[str, Any], Draft202012Validator]:
    """
    Load and validate the benchmark question JSON Schema.
    """
    path = schema_path or DEFAULT_SCHEMA_PATH
    if not path.exists():
        raise FileNotFoundError(f"Schema file not found at: {path}")

    with open(path, "r", encoding="utf-8") as f:
        schema = json.load(f)

    # Validate schema itself against Draft 2020-12
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    return schema, validator


def load_known_chunk_ids(chunks_path: Optional[Path] = None) -> Set[str]:
    """
    Load set of valid chunk_ids from legal_chunks.jsonl.
    """
    path = chunks_path or DEFAULT_CHUNKS_PATH
    if not path.exists():
        raise FileNotFoundError(f"Chunks file not found at: {path}")

    chunk_ids = set()
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            data = json.loads(line)
            cid = data.get("chunk_id")
            if cid:
                chunk_ids.add(cid)
    return chunk_ids


def validate_single_question(
    question: Dict[str, Any],
    validator: Draft202012Validator,
    known_chunk_ids: Optional[Set[str]] = None,
) -> Tuple[bool, List[str], List[str]]:
    """
    Validate a single benchmark question object.
    Returns: (is_valid, list_of_errors, list_of_warnings)
    """
    errors: List[str] = []
    warnings: List[str] = []

    # 1. JSON Schema validation
    schema_errors = sorted(validator.iter_errors(question), key=lambda e: list(e.path))
    for err in schema_errors:
        path_str = ".".join(str(p) for p in err.path) if err.path else "root"
        errors.append(f"Schema error at [{path_str}]: {err.message}")

    # Do not dereference ill-typed fields after schema rejection.
    if errors:
        return False, errors, warnings

    qid = question.get("id", "UNKNOWN")

    # 2. Domain prefix consistency check
    domain = question.get("domain")
    if isinstance(qid, str) and "_" in qid:
        prefix = qid.split("_")[0]
        expected_domain = DOMAIN_PREFIX_MAP.get(prefix)
        if expected_domain and domain and domain != expected_domain:
            errors.append(
                f"Prefix mismatch for {qid}: prefix '{prefix}' requires domain '{expected_domain}', got '{domain}'"
            )

    # 3. Question type vs Answerability & Negative type consistency
    q_type = question.get("question_type")
    answerable = question.get("answerable")
    eval_meta = question.get("evaluation_metadata", {})
    neg_type = eval_meta.get("negative_type") if isinstance(eval_meta, dict) else None

    if q_type == "negative":
        if answerable is not False:
            errors.append(
                f"Consistency error for {qid}: question_type is 'negative' but answerable is {answerable} (must be False)"
            )
        if neg_type not in ("out_of_scope", "insufficient_info"):
            errors.append(
                f"Negative type error for {qid}: negative questions must specify evaluation_metadata.negative_type as 'out_of_scope' or 'insufficient_info', got '{neg_type}'"
            )
        elif neg_type == "out_of_scope":
            chunk_ids = question.get("relevant_chunk_ids", [])
            if chunk_ids:
                errors.append(
                    f"Out-of-scope error for {qid}: out_of_scope question must have empty relevant_chunk_ids [], got {chunk_ids}"
                )
        elif neg_type == "insufficient_info":
            chunk_ids = question.get("relevant_chunk_ids", [])
            if not chunk_ids:
                warnings.append(
                    f"Notice for {qid}: insufficient_info question has empty relevant_chunk_ids. Ground-truth chunks for retrieval evaluation should be labeled."
                )
    elif q_type in ("direct", "scenario"):
        if answerable is not True:
            errors.append(
                f"Consistency error for {qid}: question_type is '{q_type}' but answerable is {answerable} (must be True)"
            )
        if neg_type is not None:
            errors.append(
                f"Type error for {qid}: {q_type} question must not specify negative_type (got '{neg_type}')"
            )
        chunk_ids = question.get("relevant_chunk_ids", [])
        if not chunk_ids:
            warnings.append(
                f"Warning for {qid}: relevant_chunk_ids is empty for answerable {q_type} question. Needs exhaustive chunk ground-truth labeling."
            )

    # 4. Check relevant_chunk_ids existence against legal corpus
    if known_chunk_ids is not None:
        chunk_ids = question.get("relevant_chunk_ids", [])
        for cid in chunk_ids:
            if cid not in known_chunk_ids:
                errors.append(
                    f"Corpus mismatch for {qid}: relevant_chunk_id '{cid}' not found in legal_chunks.jsonl"
                )

    # 5. Keywords and expected_answer_points non-emptiness
    keywords = question.get("keywords", [])
    if isinstance(keywords, list) and len(keywords) == 0:
        errors.append(f"Field error for {qid}: keywords array cannot be empty")

    expected_pts = question.get("expected_answer_points", [])
    if isinstance(expected_pts, list) and len(expected_pts) == 0:
        errors.append(f"Field error for {qid}: expected_answer_points array cannot be empty")

    is_valid = len(errors) == 0
    return is_valid, errors, warnings


def validate_benchmark_dataset(
    benchmark_path: Path,
    schema_path: Optional[Path] = None,
    chunks_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    Validate the entire benchmark JSON dataset file.
    Returns audit summary dictionary.
    """
    if not benchmark_path.exists():
        raise FileNotFoundError(f"Benchmark file not found at: {benchmark_path}")

    schema, validator = load_schema(schema_path)
    corpus_chunks, corpus_articles, corpus_metadata = load_corpus(chunks_path or DEFAULT_CHUNKS_PATH)
    known_chunk_ids = set(corpus_chunks)

    with open(benchmark_path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            return {
                "success": False,
                "error": f"Invalid JSON format in {benchmark_path}: {e}",
                "total_questions": 0,
            }

    if not isinstance(data, list):
        return {
            "success": False,
            "error": f"Root JSON must be a list of questions, got {type(data).__name__}",
            "total_questions": 0,
        }

    total_questions = len(data)
    seen_ids: Set[str] = set()
    duplicate_ids: List[str] = []

    domain_counts: Dict[str, int] = {}
    type_counts: Dict[str, int] = {}
    difficulty_counts: Dict[str, int] = {}
    status_counts: Dict[str, int] = {}
    negative_type_counts: Dict[str, int] = {}
    answerable_counts: Dict[str, int] = {"answerable": 0, "unanswerable": 0}

    all_errors: List[str] = []
    all_warnings: List[str] = []
    referenced_chunks: Set[str] = set()

    for idx, question in enumerate(data):
        qid = question.get("id") if isinstance(question, dict) else f"index_{idx}"

        # Duplicate ID check
        if isinstance(qid, str) and qid in seen_ids:
            duplicate_ids.append(qid)
            all_errors.append(f"Duplicate question ID found: {qid}")
        if isinstance(qid, str):
            seen_ids.add(qid)

        if not isinstance(question, dict):
            all_errors.append(f"Question at index {idx} is not a JSON object")
            continue

        # Single question validation
        is_valid, q_errors, q_warnings = validate_single_question(
            question, validator, known_chunk_ids
        )
        all_errors.extend(q_errors)
        all_warnings.extend(q_warnings)
        if not is_valid:
            continue
        all_errors.extend(f"{qid}: {issue}" for issue in check_question_sources(
            question, corpus_chunks, corpus_articles, corpus_metadata))
        all_errors.extend(f"{qid}: {issue}" for issue in check_temporal_language(question))

        # Statistics accumulation
        domain = question.get("domain", "missing")
        domain_counts[domain] = domain_counts.get(domain, 0) + 1

        qtype = question.get("question_type", "missing")
        type_counts[qtype] = type_counts.get(qtype, 0) + 1

        eval_meta = question.get("evaluation_metadata", {})
        diff = eval_meta.get("difficulty", "missing") if isinstance(eval_meta, dict) else "missing"
        difficulty_counts[diff] = difficulty_counts.get(diff, 0) + 1

        status = eval_meta.get("source_status", "missing") if isinstance(eval_meta, dict) else "missing"
        status_counts[status] = status_counts.get(status, 0) + 1

        if qtype == "negative":
            ntype = eval_meta.get("negative_type", "unspecified") if isinstance(eval_meta, dict) else "unspecified"
            negative_type_counts[ntype] = negative_type_counts.get(ntype, 0) + 1

        if question.get("answerable") is True:
            answerable_counts["answerable"] += 1
        elif question.get("answerable") is False:
            answerable_counts["unanswerable"] += 1

        for cid in question.get("relevant_chunk_ids", []):
            referenced_chunks.add(cid)

    success = len(all_errors) == 0

    return {
        "success": success,
        "total_questions": total_questions,
        "duplicate_ids": duplicate_ids,
        "domain_counts": domain_counts,
        "type_counts": type_counts,
        "negative_type_counts": negative_type_counts,
        "difficulty_counts": difficulty_counts,
        "status_counts": status_counts,
        "answerable_counts": answerable_counts,
        "total_unique_chunks_referenced": len(referenced_chunks),
        "errors": all_errors,
        "warnings": all_warnings,
    }


def format_summary_report(results: Dict[str, Any], file_path: Path) -> str:
    """
    Format validation results into a human-readable CLI report.
    """
    lines = [
        "=" * 70,
        f"BENCHMARK DATASET AUDIT REPORT: {file_path.name}",
        "=" * 70,
        f"Total Questions: {results.get('total_questions', 0)}",
        f"Validation Status: {'PASSED' if results.get('success') else 'FAILED'}",
        "-" * 70,
        "1. Domain Distribution:",
    ]
    for dom, cnt in sorted(results.get("domain_counts", {}).items()):
        lines.append(f"   - {dom:<15}: {cnt:>3} questions")

    lines.append("2. Question Type Distribution:")
    for qt, cnt in sorted(results.get("type_counts", {}).items()):
        lines.append(f"   - {qt:<15}: {cnt:>3} questions")

    neg_counts = results.get("negative_type_counts", {})
    if neg_counts:
        lines.append("   * Negative Question Subtypes:")
        for nt, cnt in sorted(neg_counts.items()):
            lines.append(f"     - {nt:<13}: {cnt:>3} questions")

    lines.append("3. Difficulty Distribution:")
    for diff, cnt in sorted(results.get("difficulty_counts", {}).items()):
        lines.append(f"   - {diff:<15}: {cnt:>3} questions")

    lines.append("4. Source Status Distribution:")
    for st, cnt in sorted(results.get("status_counts", {}).items()):
        lines.append(f"   - {st:<15}: {cnt:>3} questions")

    lines.append("5. Ground-Truth Answerability & Retrieval Indexing:")
    lines.append(f"   - Answerable    : {results.get('answerable_counts', {}).get('answerable', 0):>3} questions")
    lines.append(f"   - Unanswerable  : {results.get('answerable_counts', {}).get('unanswerable', 0):>3} questions")
    lines.append(f"   - Referenced Chunks: {results.get('total_unique_chunks_referenced', 0)} unique chunks")
    lines.append("-" * 70)

    errors = results.get("errors", [])
    if errors:
        lines.append(f"ERRORS ({len(errors)}):")
        for err in errors[:20]:
            lines.append(f" [!] {err}")
        if len(errors) > 20:
            lines.append(f" ... and {len(errors) - 20} more errors.")
    else:
        lines.append("NO ERRORS FOUND.")

    warnings = results.get("warnings", [])
    if warnings:
        lines.append(f"\nWARNINGS ({len(warnings)}):")
        for warn in warnings[:10]:
            lines.append(f" [*] {warn}")
        if len(warnings) > 10:
            lines.append(f" ... and {len(warnings) - 10} more warnings.")

    lines.append("=" * 70)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Validate Legal Benchmark JSON Dataset")
    parser.add_argument(
        "--benchmark",
        type=Path,
        default=DEFAULT_BENCHMARK_PATH,
        help="Path to benchmark JSON file",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=DEFAULT_SCHEMA_PATH,
        help="Path to benchmark JSON Schema file",
    )
    parser.add_argument(
        "--chunks",
        type=Path,
        default=DEFAULT_CHUNKS_PATH,
        help="Path to legal_chunks.jsonl for chunk ID cross-referencing",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as failures",
    )

    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    try:
        results = validate_benchmark_dataset(
            benchmark_path=args.benchmark,
            schema_path=args.schema,
            chunks_path=args.chunks,
        )
    except Exception as e:
        print(f"Audit execution error: {e}", file=sys.stderr)
        sys.exit(1)

    report = format_summary_report(results, args.benchmark)
    print(report)

    if not results.get("success"):
        sys.exit(1)
    if args.strict and results.get("warnings"):
        print("Failed due to warnings under --strict mode.", file=sys.stderr)
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
