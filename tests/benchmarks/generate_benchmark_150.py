"""
Script to assemble, audit, and generate the official benchmark dataset of 150 questions:
tests/benchmarks/benchmark_150_questions.json

Performs comprehensive audits:
- JSON Schema Draft 2020-12 compliance
- Exactly 150 questions (50 labor, 50 education, 50 housing)
- Distribution: 20 Direct, 20 Scenario, 10 Negative per domain
- ID regex and sequential prefix check (LD_001..LD_050, GD_001..GD_050, TT_001..TT_050)
- Exhaustive chunk existence verification against legal_chunks.jsonl
- Law ID verification against law_metadata.json
- Duplicate and near-duplicate question detection (Jaccard similarity)
- Generates summary statistics report
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path
import os
import tempfile

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from tests.benchmarks.data_labor import LABOR_QUESTIONS
from tests.benchmarks.data_education import EDUCATION_QUESTIONS
from tests.benchmarks.data_housing import HOUSING_QUESTIONS
from data_pipeline.utils.benchmark_schema_validator import (
    load_schema,
    load_known_chunk_ids,
    validate_single_question,
    validate_benchmark_dataset,
    format_summary_report,
    DEFAULT_SCHEMA_PATH,
    DEFAULT_BENCHMARK_PATH,
    DEFAULT_CHUNKS_PATH,
)
from data_pipeline.utils.benchmark_legal_audit import (
    check_distribution, check_question_sources, check_temporal_language,
    check_review, load_corpus, corpus_fingerprints,
)

LAW_METADATA_PATH = WORKSPACE_ROOT / "data_pipeline/data/law_metadata.json"


def tokenize_vietnamese(text: str) -> set:
    words = re.findall(r"\w+", text.lower())
    return set(words)


def jaccard_similarity(set_a: set, set_b: set) -> float:
    if not set_a or not set_b:
        return 0.0
    return len(set_a & set_b) / len(set_a | set_b)


def check_near_duplicates(questions: list, threshold: float = 0.85) -> list:
    warnings = []
    n = len(questions)
    for i in range(n):
        tokens_i = tokenize_vietnamese(questions[i]["question"])
        for j in range(i + 1, n):
            tokens_j = tokenize_vietnamese(questions[j]["question"])
            sim = jaccard_similarity(tokens_i, tokens_j)
            if sim >= threshold:
                warnings.append(
                    f"Near-duplicate detected (Jaccard={sim:.2f}): "
                    f"[{questions[i]['id']}] and [{questions[j]['id']}]"
                )
    return warnings


def verify_law_ids(questions: list, valid_law_ids: set) -> list:
    errors = []
    for q in questions:
        for article in q.get("ground_truth_articles", []):
            law_id = article.get("law_id")
            if law_id and law_id not in valid_law_ids:
                errors.append(
                    f"Unknown law_id '{law_id}' in question {q['id']} "
                    f"(expected one of: {sorted(list(valid_law_ids))})"
                )
    return errors


def main():
    # Make CLI execution independent of the caller's working directory.
    os.chdir(WORKSPACE_ROOT)
    print("=" * 70)
    print("ASSEMBLING BENCHMARK 150 QUESTIONS DATASET (TASK 5.2)")
    print("=" * 70)

    # 1. Combine datasets
    all_questions = []
    all_questions.extend(LABOR_QUESTIONS)
    all_questions.extend(EDUCATION_QUESTIONS)
    all_questions.extend(HOUSING_QUESTIONS)

    review = json.loads((WORKSPACE_ROOT / "tests/benchmarks/legal_review.json").read_text())
    corpus_chunks, corpus_articles, corpus_metadata = load_corpus()
    integrity_errors = check_distribution(all_questions)
    if review.get("corpus_sha256") != corpus_fingerprints():
        integrity_errors.append("Corpus or metadata changed; a new content review is required")
    if set(review["questions"]) != {q["id"] for q in all_questions}:
        integrity_errors.append("Review must cover exactly the 150 question IDs")
    for question in all_questions:
        integrity_errors.extend(f"{question['id']}: {error}" for error in (
            check_question_sources(question, corpus_chunks, corpus_articles, corpus_metadata)
            + check_temporal_language(question)
            + check_review(question, review["questions"].get(question["id"], {}), corpus_chunks)))
    if integrity_errors:
        print("Corpus/review checks failed:\n" + "\n".join(integrity_errors), file=sys.stderr)
        sys.exit(1)

    total_q = len(all_questions)
    print(f"Total questions assembled: {total_q}")
    if total_q != 150:
        print(f"ERROR: Expected exactly 150 questions, got {total_q}", file=sys.stderr)
        sys.exit(1)

    # 2. Check counts per domain and per type
    domain_counts = Counter(q["domain"] for q in all_questions)
    print("Domain counts:", dict(domain_counts))
    for dom in ["lao_dong", "giao_duc", "thue_tro"]:
        if domain_counts.get(dom) != 50:
            print(f"ERROR: Expected 50 questions for domain '{dom}', got {domain_counts.get(dom)}", file=sys.stderr)
            sys.exit(1)

    for dom in ["lao_dong", "giao_duc", "thue_tro"]:
        sub_qs = [q for q in all_questions if q["domain"] == dom]
        type_counts = Counter(q["question_type"] for q in sub_qs)
        print(f"Type counts for {dom}: {dict(type_counts)}")
        if type_counts.get("direct") != 20:
            print(f"ERROR: Expected 20 direct questions for {dom}, got {type_counts.get('direct')}", file=sys.stderr)
            sys.exit(1)
        if type_counts.get("scenario") != 20:
            print(f"ERROR: Expected 20 scenario questions for {dom}, got {type_counts.get('scenario')}", file=sys.stderr)
            sys.exit(1)
        if type_counts.get("negative") != 10:
            print(f"ERROR: Expected 10 negative questions for {dom}, got {type_counts.get('negative')}", file=sys.stderr)
            sys.exit(1)

    # 3. Check ID uniqueness and sequence
    seen_ids = set()
    for q in all_questions:
        qid = q["id"]
        if qid in seen_ids:
            print(f"ERROR: Duplicate question ID '{qid}'", file=sys.stderr)
            sys.exit(1)
        seen_ids.add(qid)

    # 4. Check law_ids against metadata
    with open(LAW_METADATA_PATH, "r", encoding="utf-8") as f:
        law_metadata = json.load(f)
    valid_law_ids = set(m["document_number"] for m in law_metadata)

    law_errors = verify_law_ids(all_questions, valid_law_ids)
    if law_errors:
        print(f"ERROR: {len(law_errors)} law_id verification errors found:")
        for err in law_errors:
            print(f"  [!] {err}")
        sys.exit(1)
    print(f"Law IDs verified: all cited laws match legal metadata ({len(valid_law_ids)} valid laws).")

    # 5. Check Near Duplicates
    near_dups = check_near_duplicates(all_questions, threshold=0.85)
    if near_dups:
        print(f"WARNING: {len(near_dups)} potential near-duplicates found:")
        for w in near_dups:
            print(f"  [*] {w}")
    else:
        print("Duplicate check: 0 exact duplicates and 0 near-duplicates detected.")

    # 6. Validate with JSON Schema and Chunk verification
    schema, validator = load_schema(DEFAULT_SCHEMA_PATH)
    known_chunks = load_known_chunk_ids(DEFAULT_CHUNKS_PATH)

    schema_errors = []
    for q in all_questions:
        is_valid, errors, _ = validate_single_question(q, validator, known_chunks)
        if not is_valid:
            schema_errors.extend([(q["id"], e) for e in errors])

    if schema_errors:
        print(f"ERROR: {len(schema_errors)} validation errors across questions:")
        for qid, err in schema_errors[:20]:
            print(f"  [{qid}] {err}")
        sys.exit(1)
    print("Schema & Chunk verification: 150/150 questions passed all checks.")

    # 7. Validate a temporary candidate before atomically replacing the artifact.
    output_path = DEFAULT_BENCHMARK_PATH
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".json",
                                     dir=output_path.parent, delete=False) as f:
        candidate = Path(f.name)
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        f.write("\n")
    try:
        candidate_audit = validate_benchmark_dataset(candidate, DEFAULT_SCHEMA_PATH, DEFAULT_CHUNKS_PATH)
        if not candidate_audit["success"]:
            raise ValueError(candidate_audit["errors"])
        candidate.replace(output_path)
    finally:
        candidate.unlink(missing_ok=True)
    print(f"SUCCESS: Successfully saved {len(all_questions)} questions to {output_path}")

    # 8. Re-validate the written JSON file with dataset auditor
    audit_results = validate_benchmark_dataset(output_path, DEFAULT_SCHEMA_PATH, DEFAULT_CHUNKS_PATH)
    report = format_summary_report(audit_results, output_path)
    print("\n" + report)

    if not audit_results.get("success"):
        print("Post-write audit failed!", file=sys.stderr)
        sys.exit(1)

    print("\nGeneration and structural corpus checks complete. Independent legal/current-law review remains pending.")


if __name__ == "__main__":
    main()
