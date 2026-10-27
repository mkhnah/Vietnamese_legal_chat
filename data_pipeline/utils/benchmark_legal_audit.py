"""Traceable corpus checks. Passing these checks is NOT legal certification.

Clause/point evidence is read from the parsed text, since article-level chunks
can have empty point_ids even though their body contains points.
"""

import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = ROOT / "data_pipeline/data/03_chunks/legal_chunks.jsonl"
ARTICLES = ROOT / "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"
METADATA = ROOT / "data_pipeline/data/law_metadata.json"


def normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def corpus_fingerprints():
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (CHUNKS, ARTICLES, ARTICLES.with_name('parsed_legal_supplements.jsonl'), METADATA)}


def load_corpus(chunks_path=CHUNKS, articles_path=ARTICLES, metadata_path=METADATA):
    # Missing inputs must fail closed; never silently skip corpus validation.
    chunks = [json.loads(line) for line in Path(chunks_path).read_text().splitlines() if line.strip()]
    articles = [json.loads(line) for line in Path(articles_path).read_text().splitlines() if line.strip()]
    if Path(articles_path).resolve()==ARTICLES.resolve():
        articles.extend(json.loads(line) for line in ARTICLES.with_name('parsed_legal_supplements.jsonl').read_text().splitlines() if line.strip())
    metadata = json.loads(Path(metadata_path).read_text())
    if len({c["chunk_id"] for c in chunks}) != len(chunks):
        raise ValueError("Duplicate corpus chunk IDs")
    return {c["chunk_id"]: c for c in chunks}, articles, {m["document_number"]: m for m in metadata}


def article_matches(record, ref):
    return (record["law_id"] == ref["law_id"]
            and (not ref.get('source_record_id') or ref['source_record_id']==record.get('record_id',record.get('source_record_id')))
            and str(record["article_number"]) == str(ref["article_number"])
            and bool(record.get("is_annex")) == bool(ref.get("annex")))


def reference_texts(ref, articles):
    """Return actual text at the requested article/clause/point, never a guess."""
    texts = []
    for article in articles:
        if not article_matches(article, ref):
            continue
        if ref.get("clause") is None:
            if ref.get("point") is None:
                texts.append(article["full_content"])
            continue
        for clause in article["clauses"]:
            if str(clause["clause_number"]) != str(ref["clause"]):
                continue
            if ref.get("point") is None:
                texts.append(clause["content"])
            else:
                texts.extend(p["content"] for p in clause["points"]
                             if p["point_number"] == ref["point"])
    return texts


def check_question_sources(question, chunks, articles, metadata):
    """Structural evidence only; does not infer semantic entailment."""
    issues = []
    refs = question.get("ground_truth_articles", [])
    selected = []
    for cid in question.get("relevant_chunk_ids", []):
        if cid not in chunks:
            issues.append(f"unknown_chunk:{cid}")
        else:
            selected.append(chunks[cid])
    for ref in refs:
        label = f"{ref['law_id']}:art{ref['article_number']}:c{ref.get('clause')}:p{ref.get('point')}"
        if ref["law_id"] not in metadata:
            issues.append(f"unknown_law:{label}")
        if ref.get("annex") and not any(article_matches(a, ref) and
                normalize(a.get("annex_title") or "") == normalize(ref["annex"]) for a in articles):
            issues.append(f"annex_label_mismatch:{label}")
        matching = [c for c in selected if article_matches(c, ref)]
        if not matching:
            issues.append(f"reference_without_chunk:{label}")
        if ref.get("clause") is not None:
            matching = [c for c in matching if ref["clause"] in c.get("clause_ids", [])]
            if not matching:
                issues.append(f"clause_without_chunk:{label}")
        texts = reference_texts(ref, articles)
        if not texts:
            issues.append(f"missing_provision:{label}")
        quote = ref.get("supporting_quote")
        if quote:
            if not any(normalize(quote) in normalize(t) for t in texts):
                issues.append(f"quote_not_in_provision:{label}")
            if not any(normalize(quote) in normalize(c["chunk_text"]) for c in matching):
                issues.append(f"quote_not_in_selected_chunk:{label}")
    for c in selected:
        if not any(article_matches(c, r) and
                   (r.get("clause") is None or r["clause"] in c.get("clause_ids", [])) for r in refs):
            issues.append(f"chunk_without_reference:{c['chunk_id']}")
    if question.get("answerable") and (not refs or not selected or not question.get("ground_truth_answer")):
        issues.append("answerable_without_evidence")
    meta = question.get("evaluation_metadata", {})
    if meta.get("negative_type") == "out_of_scope" and (refs or selected):
        issues.append("out_of_scope_with_citations")
    return issues


def check_distribution(questions):
    issues = []
    for prefix, domain in [("LD", "lao_dong"), ("GD", "giao_duc"), ("TT", "thue_tro")]:
        subset = [q for q in questions if q["domain"] == domain]
        if {q["id"] for q in subset} != {f"{prefix}_{i:03}" for i in range(1, 51)} or len(subset) != 50:
            issues.append(f"id_sequence_or_count:{domain}")
        if Counter(q["question_type"] for q in subset) != Counter(direct=20, scenario=20, negative=10):
            issues.append(f"type_distribution:{domain}")
    if len(questions) != 150:
        issues.append("total_count")
    return issues


def check_temporal_language(question):
    text = question["question"] + " " + (question.get("ground_truth_answer") or "")
    # A blanket snapshot in notes does not excuse a current-law claim in Q/A.
    if re.search(r"hiện hành|hiện nay|quy định hiện tại", text, re.I):
        return ["unverified_current_law_language"]
    return []


def check_review(question, review, chunks):
    """A curated review becomes stale whenever Q/A, citations or evidence change."""
    issues = []
    if review.get("question_sha256") != fingerprint(question):
        issues.append("stale_question_review")
    expected = {cid: fingerprint(chunks[cid]) for cid in question["relevant_chunk_ids"] if cid in chunks}
    if review.get("evidence_sha256") != expected:
        issues.append("stale_evidence_review")
    if question["evaluation_metadata"]["source_status"] == "verified":
        if review.get("legal_correctness_status") != "expert_verified" or not review.get("reviewer"):
            issues.append("verified_without_expert_review")
    if question["question_type"] == "negative" and not review.get("refusal_reason"):
        issues.append("negative_without_refusal_reason")
    if not review.get("completeness_review"):
        issues.append("missing_completeness_review")
    elif review["completeness_review"].get("answer_points_reviewed") != question["expected_answer_points"]:
        issues.append("stale_completeness_review")
    scope = review.get("temporal_scope", {})
    if scope.get("mode") != "document_snapshot":
        issues.append("missing_document_snapshot_scope")
    return issues
