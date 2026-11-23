"""Versioned metadata overlay contract; no implicit replacement of v1 consumers."""
from __future__ import annotations

from copy import deepcopy
from datetime import date
import hashlib
import json
import re

SCHEMA_VERSION = "2.0"
POLICY_VERSION = "task626-snapshot-identity-1"
REVIEW_SCOPE = "snapshot_document_identity_and_observed_corpus_only"
CATALOG = "data_pipeline/data/law_metadata.json"
ARTICLES = "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"
SUPPLEMENTS = "data_pipeline/data/02_cleaned/parsed_legal_supplements.jsonl"
BASELINE = "docs/task73_remediation/v1_baseline/baseline_manifest.json"
BASELINE_SHA256 = "7040934cd00eb92995be9695cb9349c028b851c1ca0ed3c4c3df04dd22c03c36"
OUTPUT_DIRECTORY = "data_pipeline/data/v2/metadata"
OUTPUT_NAMES = ("law_metadata_v2.json", "metadata_mapping_v1_v2.json",
                "metadata_validation_report.json", "metadata_review_queue.json")
TEMPORAL_FIELDS = ("issue_date", "effective_date", "valid_from", "valid_to",
                   "version_kind", "temporal_scope", "current_law_eligible")
PROVENANCE_FIELDS = ("source_url", "source_artifacts", "raw_sha256", "source_extraction_manifest")
STRING_FIELDS = ("catalog_id", "document_number", "document_type", "issuing_authority",
                 "official_title", "display_title", "collection_domain", "version_kind",
                 "temporal_scope", "source_url", "raw_sha256", "source_extraction_manifest",
                 "metadata_schema_version", "review_status", "review_scope", "legal_topics_status")
REQUIRED_FIELDS = set(STRING_FIELDS) | set(TEMPORAL_FIELDS) | set(PROVENANCE_FIELDS) | {
    "project_scope", "corpus_scope", "legal_topics", "metadata_source", "normalization_reason",
    "legacy_metadata", "confidence", "review_notes",
}
SCOPE_ANNOTATION = re.compile(r"\((?:Chương\s+Hợp đồng|Quy định giá điện cho người thuê trọ|Phạm vi\s+dự án)", re.I)


def canonical_bytes(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")


def fingerprint(value) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def document_errors(document) -> list[str]:
    """Structural checks only. Independent evidence validation lives elsewhere."""
    if not isinstance(document, dict):
        return ["document_not_object"]
    errors = ["missing_field:" + k for k in sorted(REQUIRED_FIELDS - document.keys())]
    errors.extend("unsupported_field:" + k for k in sorted(document.keys() - REQUIRED_FIELDS))
    for key in STRING_FIELDS:
        if not isinstance(document.get(key), str) or not document[key].strip():
            errors.append("invalid_string:" + key)
    for key in ("project_scope", "corpus_scope", "metadata_source", "legacy_metadata", "confidence"):
        if not isinstance(document.get(key), dict) or not document[key]:
            errors.append("invalid_object:" + key)
    for key in ("legal_topics", "normalization_reason", "review_notes"):
        value = document.get(key)
        if not isinstance(value, list) or any(not isinstance(s, str) or not s.strip() for s in value):
            errors.append("invalid_string_list:" + key)
    if not document.get("normalization_reason"):
        errors.append("normalization_reason_required")
    for key in ("issue_date", "effective_date", "valid_from", "valid_to"):
        value = document.get(key)
        if value is None and key == "valid_to":
            continue
        try:
            if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
                raise ValueError()
        except ValueError:
            errors.append("invalid_date:" + key)
    if document.get("metadata_schema_version") != SCHEMA_VERSION:
        errors.append("unsupported_schema_version")
    if document.get("review_status") not in {"APPROVED", "NEEDS_REVIEW", "BLOCKED"}:
        errors.append("invalid_review_status")
    if document.get("review_scope") != REVIEW_SCOPE:
        errors.append("invalid_review_scope")
    if document.get("current_law_eligible") is not False or document.get("temporal_scope") != "document_snapshot":
        errors.append("current_law_inference_forbidden")
    if document.get("collection_domain") not in {"labor", "education", "housing"}:
        errors.append("invalid_collection_domain")
    if document.get("legal_topics_status") != "UNASSIGNED_PENDING_TAXONOMY" or document.get("legal_topics") != []:
        errors.append("taxonomy_migration_not_authorized")
    for key in ("official_title", "display_title"):
        if isinstance(document.get(key), str) and SCOPE_ANNOTATION.search(document[key]):
            errors.append("project_scope_in_title:" + key)
    if not isinstance(document.get("raw_sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", document["raw_sha256"]):
        errors.append("invalid_raw_sha256")
    artifacts = document.get("source_artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        errors.append("source_artifacts_required")
    else:
        for artifact in artifacts:
            if (not isinstance(artifact, dict) or not isinstance(artifact.get("file"), str)
                    or not isinstance(artifact.get("sha256"), str)
                    or not re.fullmatch(r"[0-9a-f]{64}", artifact["sha256"])
                    or not isinstance(artifact.get("source_url"), str)):
                errors.append("invalid_source_artifact")
    return sorted(set(errors))


def envelope_errors(envelope) -> list[str]:
    if not isinstance(envelope, dict) or envelope.get("metadata_schema_version") != SCHEMA_VERSION:
        return ["invalid_envelope_version"]
    if not isinstance(envelope.get("documents"), list):
        return ["invalid_documents_list"]
    errors, ids, numbers = [], set(), set()
    if envelope.get("approval_scope") != REVIEW_SCOPE:
        errors.append("invalid_approval_scope")
    for index, document in enumerate(envelope["documents"]):
        errors.extend(f"document:{index}:{error}" for error in document_errors(document))
        if not isinstance(document, dict):
            continue
        for key, seen in (("catalog_id", ids), ("document_number", numbers)):
            value = document.get(key)
            if not isinstance(value, str):
                continue
            if value in seen:
                errors.append("duplicate_" + key + ":" + value)
            seen.add(value)
    return sorted(set(errors))


def approved_documents(envelope) -> list[dict]:
    """Opt-in access: never silently return a pending/blocked document as approved.

    Call the independent validator against source evidence before using this
    structural selection helper; this function does not certify evidence.
    """
    errors = envelope_errors(envelope)
    if errors:
        raise ValueError("invalid_metadata_v2:" + ",".join(errors))
    return deepcopy([d for d in envelope["documents"] if d["review_status"] == "APPROVED"])


def legacy_view(document) -> dict:
    """Exact v1 representation for explicit compatibility, including old labels."""
    if document_errors(document):
        raise ValueError("invalid_document")
    return deepcopy(document["legacy_metadata"])
