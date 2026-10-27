"""Reproduce the per-question audit without assigning legal verification labels.

Run: python -m tests.benchmarks.audit_benchmark_150 [--check]
The frozen review contains the session-start dataset, so comparisons include
pre-existing uncommitted user changes rather than assuming git HEAD was input.
"""

import argparse
import json
from collections import Counter
from pathlib import Path

from data_pipeline.utils.benchmark_legal_audit import (
    ROOT, check_distribution, check_question_sources, check_review,
    check_temporal_language, corpus_fingerprints, fingerprint, load_corpus,
)
from data_pipeline.utils.benchmark_schema_validator import load_schema, validate_single_question
from tests.benchmarks.generate_benchmark_150 import check_near_duplicates

OUTPUT = ROOT / "docs/benchmark_150_legal_audit.json"
REVIEW = ROOT / "tests/benchmarks/legal_review.json"
DATASET = ROOT / "tests/benchmarks/benchmark_150_questions.json"


def audit_dataset(dataset_path=DATASET, review_path=REVIEW):
    questions = json.loads(Path(dataset_path).read_text())
    review = json.loads(Path(review_path).read_text())
    chunks, articles, metadata = load_corpus()
    _, validator = load_schema(ROOT / "tests/benchmarks/benchmark_question.schema.json")
    rows = []
    errors = check_distribution(questions)
    if review.get("corpus_sha256") != corpus_fingerprints():
        errors.append("stale_corpus_review")
    if set(review["questions"]) != {q["id"] for q in questions}:
        errors.append("review_id_set_mismatch")
    for question in questions:
        qid = question["id"]
        reviewed = review["questions"].get(qid, {})
        before = reviewed.get("before", {})
        _, schema_errors, _ = validate_single_question(question, validator, set(chunks))
        source_errors = check_question_sources(question, chunks, articles, metadata)
        temporal_errors = check_temporal_language(question)
        review_errors = check_review(question, reviewed, chunks)
        errors.extend(f"{qid}:{e}" for e in schema_errors + source_errors + temporal_errors + review_errors)
        changed_fields = [key for key in question if question[key] != before.get(key)]
        evidence = [{"chunk_id": cid, "law_id": chunks[cid]["law_id"],
                     "article_number": chunks[cid]["article_number"],
                     "clause_ids": chunks[cid]["clause_ids"],
                     "source_file": chunks[cid]["source_file"],
                     "source_hash": chunks[cid]["source_hash"],
                     "source_record_id": chunks[cid].get('source_record_id'),
                     "source_url": chunks[cid].get('source_url'),
                     "source_span": chunks[cid].get('source_span'),
                     "chunk_sha256": fingerprint(chunks[cid])}
                    for cid in question["relevant_chunk_ids"]]
        rows.append({
            "question_id": qid, "domain": question["domain"],
            "question_type": question["question_type"], "answerable": question["answerable"],
            "question": question["question"], "ground_truth_answer": question["ground_truth_answer"],
            "ground_truth_articles": question["ground_truth_articles"],
            "relevant_chunk_ids": question["relevant_chunk_ids"],
            "source_status": question["evaluation_metadata"]["source_status"],
            "temporal_scope": reviewed.get("temporal_scope"),
            "citation_support_status": reviewed.get("citation_support_status"),
            "legal_correctness_status": reviewed.get("legal_correctness_status"),
            "current_law_validity": reviewed.get("current_law_validity"),
            "issues": reviewed.get("issues", []), "recommended_fix": reviewed.get("recommended_fix"),
            "before_technical_issues": reviewed.get("before_technical_issues", []),
            "after_schema_errors": schema_errors, "after_source_errors": source_errors,
            "after_temporal_errors": temporal_errors, "after_review_errors": review_errors,
            "changed_fields": changed_fields,
            "question_or_answer_changed": any(f in changed_fields for f in ("question", "ground_truth_answer")),
            "evidence": evidence, "completeness_review": reviewed.get("completeness_review"),
            "refusal_reason": reviewed.get("refusal_reason"),
            "retrieval_exhaustiveness": reviewed.get("retrieval_exhaustiveness"),
        })
    summary = {
        "total_questions": len(rows),
        "domain_counts": dict(Counter(r["domain"] for r in rows)),
        "type_counts": dict(Counter(r["question_type"] for r in rows)),
        "source_status_counts": dict(Counter(r["source_status"] for r in rows)),
        "technical_pass": sum(not (r["after_schema_errors"] or r["after_source_errors"]) for r in rows),
        "technical_fail": sum(bool(r["after_schema_errors"] or r["after_source_errors"]) for r in rows),
        "temporal_language_pass": sum(not r["after_temporal_errors"] for r in rows),
        "temporal_legal_validity_verified": 0,
        "current_law_validity_verified": 0,
        "independently_legal_verified": sum(r["legal_correctness_status"] == "expert_verified" for r in rows),
        "before_with_technical_or_temporal_issues": sum(bool(r["before_technical_issues"]) for r in rows),
        "before_issue_counts": dict(Counter(e.split(":")[0] for r in rows for e in r["before_technical_issues"])),
        "changed_any_field": sum(bool(r["changed_fields"]) for r in rows),
        "question_or_answer_changed": sum(r["question_or_answer_changed"] for r in rows),
        "question_and_answer_unchanged": sum(not r["question_or_answer_changed"] for r in rows),
        "near_duplicates_at_0_85": check_near_duplicates(questions),
        "unresolved_independent_review_ids": [r["question_id"] for r in rows if r["legal_correctness_status"] != "expert_verified"],
    }
    return {"review_date": review["review_date"], "scope_law_count": len(metadata),
            "policy": review["policy"], "external_sources": review["external_sources"],
            "corpus_sha256": corpus_fingerprints(), "summary": summary, "questions": rows,
            "structural_success": not errors, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Reject stale checked-in audit; do not write")
    args = parser.parse_args()
    result = audit_dataset()
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != serialized:
            raise SystemExit("Audit artifact is missing/stale: run python -m tests.benchmarks.audit_benchmark_150")
    else:
        OUTPUT.write_text(serialized)
    print(json.dumps(result["summary"], ensure_ascii=False, indent=2))
    if not result["structural_success"]:
        raise SystemExit("\n".join(result["errors"]))


if __name__ == "__main__":
    main()
