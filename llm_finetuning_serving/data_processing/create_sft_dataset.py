#!/usr/bin/env python3
"""Reproducible, extractive SFT generation from the Task 3.4 article schema.

No API, model, current-law verification or legal inference is performed. One
learning objective per source unit; parent context is retained in the input.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import random
import re
import sys
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from data_pipeline.utils.export_jsonl import tokenize_words
from data_pipeline.utils.clean_and_parse_laws import ARTICLE_PATTERN, CLAUSE_PATTERN

DEFAULT_INPUT = ROOT / "data_pipeline/data/02_cleaned/parsed_legal_articles.jsonl"
DEFAULT_METADATA = ROOT / "data_pipeline/data/law_metadata.json"
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "sft_dataset.jsonl"
DEFAULT_REPORT = Path(__file__).resolve().parent / "sft_dataset_report.md"
VERSION = "1.1-source-validated"
MAX_WORDS = 160
NEAR_THRESHOLD = 0.85
HEADINGS = ("**Kết luận:**", "**Căn cứ pháp lý:**", "**Lời khuyên thực tiễn:**")
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|FIXME|None|null|placeholder)\b|\{\{.*?\}\}", re.I)


def nfc(value):
    if isinstance(value, str):
        return unicodedata.normalize("NFC", value).strip()
    if isinstance(value, list):
        return [nfc(v) for v in value]
    if isinstance(value, dict):
        return {k: nfc(v) for k, v in value.items()}
    return value


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def flat(text):
    return " ".join(nfc(text).split())


def number(value):
    return not isinstance(value, bool) and isinstance(value, (str, int)) and bool(
        re.fullmatch(r"[1-9]\d*[a-zđ]?", str(value)))


class SourceError(ValueError):
    pass


def normalize_record(raw, strict=False):
    """Validate structured clauses against their labelled locations, never infer them."""
    if not isinstance(raw, dict):
        raise SourceError("not_object")
    r = nfc(raw)
    for field in ("law_id", "law_name"):
        if not isinstance(r.get(field), str) or not r[field]:
            raise SourceError("missing_legal_metadata")
    if not number(r.get("article_number")):
        raise SourceError("invalid_article_number")
    if not isinstance(r.get("full_content"), str) or not r["full_content"]:
        raise SourceError("missing_content")
    if PLACEHOLDER.search(r["full_content"]):
        raise SourceError("placeholder_in_source")
    lines = r["full_content"].splitlines()
    header = ARTICLE_PATTERN.match(lines[0])
    if not header or header[1] != str(r["article_number"]):
        raise SourceError("article_header_mismatch")
    if len(lines) == 1:
        # Several upstream records store the entire provision in article_title.
        # There is no reliable title/body boundary in that representation.
        raise SourceError("no_separate_article_body")
    if len(tokenize_words(" ".join(lines[1:]))) < 6:
        raise SourceError("insufficient_content")
    for field in ("domain", "article_title", "record_id", "status", "source_file", "source_hash", "annex_title"):
        if r.get(field) is not None and not isinstance(r[field], str):
            raise SourceError("invalid_optional_field_type")
    if not isinstance(r.get("is_annex", False), bool):
        raise SourceError("invalid_annex_type")
    if r.get("is_annex") and not r.get("annex_title"):
        raise SourceError("missing_annex_identity")
    # The exporter flattens AMENDING_ARTICLE descendants. Do not relabel their
    # clauses as clauses of the enclosing amending article.
    if any(ARTICLE_PATTERN.match(l.lstrip(' \"“')) for l in lines[1:]) or re.search(
        r"sửa đổi|bổ sung|bãi bỏ", r.get("article_title") or "", re.I
    ):
        raise SourceError("amendment_requires_review")
    clauses = r.get("clauses", [])
    if not isinstance(clauses, list):
        raise SourceError("invalid_clauses")
    seen = set()
    cursor = 0
    for c in clauses:
        if not isinstance(c, dict) or not number(c.get("clause_number")):
            raise SourceError("invalid_clause")
        cn = str(c["clause_number"])
        if cn in seen or not isinstance(c.get("content"), str) or not c["content"]:
            raise SourceError("invalid_clause")
        seen.add(cn)
        match = re.search(r"(?m)^" + re.escape(cn) + r"\.\s*", r["full_content"][cursor:])
        if not match:
            raise SourceError("clause_anchor_mismatch")
        start = cursor + match.end()
        if not r["full_content"].startswith(c["content"], start):
            raise SourceError("clause_content_mismatch")
        cursor = start + len(c["content"])
        points = c.get("points", [])
        if not isinstance(points, list):
            raise SourceError("invalid_points")
        point_seen = set()
        for p in points:
            if not isinstance(p, dict) or not isinstance(p.get("point_number"), str) or not re.fullmatch(
                r"[a-zđ][0-9]?", p["point_number"]
            ) or not isinstance(p.get("content"), str) or not p["content"]:
                raise SourceError("invalid_point")
            pn = p["point_number"]
            if pn in point_seen:
                raise SourceError("duplicate_point")
            point_seen.add(pn)
            if not re.search(r"(?m)^" + re.escape(pn) + r"\)\s*" + re.escape(p["content"]), c["content"]):
                raise SourceError("point_content_mismatch")
    if not clauses and any(CLAUSE_PATTERN.match(l) for l in lines[1:]):
        raise SourceError("unmapped_numbered_clauses")
    if strict and r.get("article_title") and flat(header[2]) != flat(r["article_title"]):
        raise SourceError("article_title_mismatch")
    supplied_id = bool(r.get("record_id"))
    r["record_id"] = r.get("record_id") or "synthetic:" + digest([
        r["law_id"], r["article_number"], r.get("annex_title"), r["full_content"]])
    r["record_id_origin"] = "source" if supplied_id else "pipeline_generated"
    return r


def load_sources(path, strict=False, domain=None):
    if Path(path).resolve()==DEFAULT_INPUT.resolve():
        from data_pipeline.utils.validate_official_corpus import read_jsonl,validate_source_records
        errors=validate_source_records(read_jsonl(path))
        if errors:
            raise SourceError('official_source_validation_failed: '+str(errors[:3]))
    records, rejected, seen, ids = [], Counter(), set(), set()
    lines_read = 0
    with Path(path).open(encoding="utf-8") as stream:
        for line in stream:
            lines_read += 1
            if not line.strip():
                rejected["blank_line"] += 1
                continue
            try:
                raw = json.loads(line)
            except (ValueError, RecursionError):
                rejected["invalid_json"] += 1
                continue
            try:
                if isinstance(raw,dict) and raw.get('law_id')=='145/2020/NĐ-CP' and raw.get('is_annex'):
                    raise SourceError('form_template_not_legal_rule')
                r = normalize_record(raw, strict)
            except SourceError as exc:
                rejected[str(exc)] += 1
                continue
            if domain and r.get("domain") != domain:
                rejected["domain_filter"] += 1
                continue
            key = (r["law_id"], str(r["article_number"]), r.get("annex_title"), flat(r["full_content"]))
            if key in seen:
                rejected["duplicate_record"] += 1
                continue
            if r["record_id"] in ids:
                rejected["conflicting_record_id"] += 1
                continue
            seen.add(key)
            ids.add(r["record_id"])
            records.append(r)
    return records, {"lines_read": lines_read, "valid_records": len(records), "rejected": dict(rejected)}


def load_metadata(path):
    if path is None:
        return {}
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError("Metadata phải là danh sách văn bản")
    result = {}
    for raw in rows:
        if not isinstance(raw, dict) or not isinstance(raw.get("document_number"), str):
            raise ValueError("Metadata thiếu document_number")
        row = nfc(raw)
        if row["document_number"] in result:
            raise ValueError("Metadata trùng document_number")
        result[row["document_number"]] = row
    return result


@dataclass(frozen=True)
class Unit:
    clause: object
    point: object
    quote: str
    context: str


def source_units(r):
    """Yield whole clauses; split long enumerations only at explicit source points.

    Never truncate a rule to a sentence or discard an exception. The entire
    article is supplied as input, including siblings, provisos and cross refs.
    """
    clauses = r.get("clauses", [])
    heading, body = r["full_content"].split("\n", 1)
    body = body.strip()
    if not clauses:
        yield Unit(None, None, body, heading)
        return
    first = re.search(r"(?m)^" + re.escape(str(clauses[0]["clause_number"])) + r"\.\s*", body)
    intro = "\n".join(x for x in (heading, body[:first.start()].strip() if first else "") if x)
    for c in clauses:
        if len(c["content"].split()) <= MAX_WORDS or not c.get("points"):
            yield Unit(c["clause_number"], None, c["content"], intro)
        else:
            # Keep the complete parent lead-in; never guess where it ends.
            first_point = c["points"][0]["point_number"]
            marker = re.search(r"(?m)^" + re.escape(first_point) + r"\)\s*", c["content"])
            lead = c["content"][:marker.start()].strip()
            for p in c["points"]:
                yield Unit(c["clause_number"], p["point_number"], p["content"], "\n".join(x for x in (intro, lead) if x))


def instruction_type(r, u):
    text = (u.context + " " + u.quote).lower()
    title = (r.get("article_title") or "").lower()
    if re.search(r"\btrừ trường hợp|ngoại lệ|không áp dụng", text):
        return "exceptions"
    if re.search(r"có (?:các )?(?:trách nhiệm|nghĩa vụ)", text):
        return "responsibilities"
    if re.search(r"(?<!không )(?<!chưa )\bcó (?:các )?quyền\b|\bđược quyền\b", text):
        return "rights"
    if re.search(r"\bnếu\b|\btrường hợp\b|(?:đáp ứng|có đủ|các|bảo đảm) (?:các )?điều kiện", text) or title.startswith("điều kiện"):
        return "conditions"
    if re.search(r"hồ sơ|chứng từ|tài liệu", text):
        return "practical_checklist"
    if re.match(r"(?:nghĩa vụ|trách nhiệm) của\b", title) and "quyền" not in title:
        return "responsibilities"
    if "quyền của" in title and "nghĩa vụ" not in title:
        return "rights"
    return "direct"


def citation(r, u):
    parts = [r["law_name"], f"số {r['law_id']}"]
    if r.get("is_annex"):
        parts.append(r["annex_title"])
    parts.append(f"Điều {r['article_number']}")
    if u.clause is not None:
        parts.append(f"khoản {u.clause}")
    if u.point is not None:
        parts.append(f"điểm {u.point}")
    return ", ".join(parts)


def generate_instruction(r, u, kind):
    location = citation(r, u)
    prompts = {
        "direct": f"{location} quy định nội dung gì? Trả lời trong phạm vi nguồn được cung cấp.",
        "rights": f"Nêu quyền được thể hiện tại {location}, giữ nguyên phạm vi và giới hạn của quyền.",
        "responsibilities": f"Nêu nghĩa vụ hoặc trách nhiệm tại {location}, giữ các điều kiện đi kèm.",
        "conditions": f"Khi đối chiếu {location}, cần chú ý điều kiện hoặc trường hợp áp dụng nào?",
        "exceptions": f"Nêu quy định có ngoại lệ hoặc giới hạn áp dụng tại {location}; giữ cả quy tắc và giới hạn trong đoạn nguồn.",
        "practical_checklist": f"Cần đối chiếu hồ sơ, tài liệu hoặc thỏa thuận với nội dung nào tại {location}?",
    }
    return prompts[kind]


def generate_input(r, u):
    return ("Bản chụp corpus để đọc quy định; chưa xác minh độc lập tính xác thực và hiệu lực áp dụng. "
            "Chưa có dữ kiện của một vụ việc cụ thể. Các dẫn chiếu trong nguồn chưa được giải quyết đầy đủ.\n"
            + citation(r, u) + "\n\n" + r["full_content"])


def generate_output(r, u, kind):
    lead = {
        "direct": "Nội dung quy định trong đoạn được hỏi là",
        "rights": "Phạm vi quyền cần đối chiếu được nguồn thể hiện như sau",
        "responsibilities": "Nghĩa vụ hoặc trách nhiệm cần đối chiếu được nguồn nêu như sau",
        "conditions": "Điều kiện hoặc trường hợp áp dụng cần đọc cùng quy định sau",
        "exceptions": "Cần giữ cả giới hạn áp dụng trong quy định sau",
        "practical_checklist": "Nội dung cần dùng để đối chiếu tài liệu hoặc thỏa thuận là",
    }[kind]
    evidence = "\n".join(x for x in (u.context, u.quote) if x)
    advice = {
        "direct": "Ghi lại nội dung cần áp dụng và đối chiếu với dữ kiện, tài liệu của vụ việc.",
        "rights": "Lưu giữ tài liệu thể hiện căn cứ phát sinh quyền và đối chiếu các giới hạn trong đoạn trích.",
        "responsibilities": "Đối chiếu chủ thể có trách nhiệm và lưu tài liệu thể hiện việc thực hiện nội dung trên.",
        "conditions": "Lập danh sách các điều kiện trong đoạn trích, đối chiếu từng điều kiện với dữ kiện và tài liệu thực tế.",
        "exceptions": "Kiểm tra cả quy tắc và trường hợp loại trừ trong đoạn trích trước khi áp dụng; lưu tài liệu về các dữ kiện đó.",
        "practical_checklist": "Tập hợp hồ sơ, tài liệu hoặc thỏa thuận liên quan, đánh dấu nội dung đáp ứng và nội dung cần làm rõ theo đoạn trích.",
    }[kind]
    return (f"{HEADINGS[0]} {lead}:\n«{evidence}»\n\n"
            f"{HEADINGS[1]} {citation(r, u)} (đối chiếu bản trong corpus).\n\n"
            f"{HEADINGS[2]} Đề xuất: {advice} "
            "Đây là gợi ý thực hành, không phải nghĩa vụ bổ sung do đoạn trích đặt ra. "
            "Cần đọc toàn Điều và văn bản được dẫn chiếu, kiểm tra phiên bản và hiệu lực trước khi áp dụng; "
            "chưa đủ dữ kiện để kết luận cho một vụ việc cụ thể.")


def make_sample(r, u, catalog=None):
    kind = instruction_type(r, u)
    meta = (catalog or {}).get(r["law_id"], {})
    identity = [VERSION, r["record_id"], digest(r["full_content"]), u.clause, u.point, kind]
    return {
        "instruction": generate_instruction(r, u, kind),
        "input": generate_input(r, u),
        "output": generate_output(r, u, kind),
        "metadata": {
            "sample_id": "sft_" + digest(identity)[:24],
            "domain": r.get("domain") or None,
            "law_id": r["law_id"], "law_name": r["law_name"], "law_number": r["law_id"],
            "catalog_id": meta.get("id"),
            "article_number": r["article_number"], "clause_number": u.clause, "point": u.point,
            "is_annex": r.get("is_annex", False), "annex_title": r.get("annex_title"),
            "source_record_id": r["record_id"], "source_record_id_origin": r["record_id_origin"],
            "source_content_sha256": digest(r["full_content"]),
            "source_file": r.get("source_file"), "source_hash": r.get("source_hash"),
            "source_url": r.get('source_url'), "source_artifacts": r.get('source_artifacts'),
            "source_span": r.get('source_span'), "temporal_scope": r.get('temporal_scope'),
            "document_component_id": r.get('document_component_id'),
            "valid_from": r.get('valid_from'), "valid_to": r.get('valid_to'),
            "version_kind": r.get('version_kind'), "current_law_eligible": False,
            "source_verification": r.get('source_verification'),
            "supporting_quote": u.quote, "parent_context": u.context,
            "generation_method": "template", "generator_version": VERSION, "instruction_type": kind,
            "source_status": {"corpus_presence": "present", "citation_match": "matches_corpus",
                              "legal_validity": "not_independently_verified"},
            "corpus_declared_status": r.get("status"), "catalog_declared_status": meta.get("status"),
            "issue_date": meta.get("issue_date"), "effective_date": meta.get("effective_date"),
        },
    }


class Deduplicator:
    """Compare source evidence, excluding common answer boilerplate and law labels.

    Exact token sequences and five-token shingle Jaccard >= .85 are rejected
    across all laws/objectives. An inverted index finds all possible overlaps.
    This is lexical similarity, not a semantic/legal equivalence assessment.
    """
    def __init__(self):
        self.exact = set()
        self.shingles = []
        self.postings = defaultdict(set)
        self.sample_ids = set()

    def check(self, sample):
        m = sample["metadata"]
        sid = m["sample_id"]
        tokens = tuple(tokenize_words(m["parent_context"] + " " + m["supporting_quote"]))
        if sid in self.sample_ids or tokens in self.exact:
            return "duplicate_exact"
        shingles = {tokens[i:i + 5] for i in range(max(1, len(tokens) - 4))}
        overlaps = Counter()
        for shingle in shingles:
            overlaps.update(self.postings.get(shingle, ()))
        for idx, intersection in overlaps.items():
            union = len(shingles) + len(self.shingles[idx]) - intersection
            if union and intersection / union >= NEAR_THRESHOLD:
                return "duplicate_near"
        idx = len(self.shingles)
        self.shingles.append(shingles)
        for shingle in shingles:
            self.postings[shingle].add(idx)
        self.exact.add(tokens)
        self.sample_ids.add(sid)
        return None


def validate_sample(sample, sources, catalog=None, strict=False):
    """Return errors; resolve citations through actual source records and units.

    This generator is deliberately a closed extractive system: altered model
    prose cannot pass simply by retaining a syntactically correct citation.
    """
    if not isinstance(sample, dict):
        return ["not_object"]
    for field in ("instruction", "input", "output"):
        if not isinstance(sample.get(field), str):
            return ["invalid_field_type:" + field]
        if field != "input" and not sample[field].strip():
            return ["empty_field:" + field]
    out = sample["output"]
    if any(out.count(h) != 1 for h in HEADINGS) or not (
        out.find(HEADINGS[0]) < out.find(HEADINGS[1]) < out.find(HEADINGS[2])
    ):
        return ["missing_or_unordered_sections"]
    if PLACEHOLDER.search(" ".join(sample[k] for k in ("instruction", "input", "output"))):
        return ["placeholder"]
    m = sample.get("metadata")
    if not isinstance(m, dict):
        return ["missing_metadata"]
    if not isinstance(m.get("source_record_id"), str):
        return ["invalid_source_record_id"]
    r = sources.get(m["source_record_id"])
    if r is None:
        return ["source_not_found"]
    units = [u for u in source_units(r) if (u.clause, u.point) == (m.get("clause_number"), m.get("point"))]
    if len(units) != 1:
        return ["citation_unit_not_found"]
    u = units[0]
    expected = make_sample(r, u, catalog)
    errors = []
    if digest(m) != digest(expected["metadata"]):
        errors.append("metadata_source_mismatch")
    if sample["instruction"] != expected["instruction"] or sample["input"] != expected["input"]:
        errors.append("instruction_or_context_mismatch")
    if out != expected["output"]:
        errors.append("unsupported_or_modified_answer")
    if strict and (nfc(sample) != sample or set(sample) != set(expected)):
        errors.append("noncanonical_schema_or_unicode")
    if len(u.quote.split()) < 6 or len((u.context + " " + u.quote).split()) > MAX_WORDS:
        errors.append("evidence_length")
    return errors


def validate_dataset(path, sources, catalog=None, strict=False):
    errors, dedup, count = [], Deduplicator(), 0
    with Path(path).open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            count += 1
            try:
                sample = json.loads(line)
            except ValueError:
                errors.append({"line": line_no, "errors": ["invalid_json"]})
                continue
            reasons = validate_sample(sample, sources, catalog, strict)
            if not reasons:
                duplicate = dedup.check(sample)
                if duplicate:
                    reasons.append(duplicate)
            if reasons:
                errors.append({"line": line_no, "errors": reasons})
    return {"total": count, "valid": count - len(errors), "errors": errors, "success": not errors}


def atomic_write(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
            temp_path = Path(stream.name)
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_path, path)
    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def report_text(stats, samples):
    lines = ["# Báo cáo sinh dữ liệu SFT — Task 5.3", "",
             "Sinh bằng template trích xuất xác định; không gọi LLM/API. Phạm vi là bản chụp corpus, chưa chứng nhận pháp luật hiện hành.", "",
             "## Kết quả chạy", "", "| Chỉ tiêu | Số lượng |", "|---|---:|"]
    values = {
        "Dòng nguồn đã đọc": stats["source"]["lines_read"],
        "Bản ghi nguồn hợp lệ, duy nhất": stats["source"]["valid_records"],
        "Bản ghi nguồn bị loại": sum(stats["source"]["rejected"].values()),
        "Đơn vị quy định đã xét": stats["units_considered"],
        "Đơn vị không đủ chất lượng/độ dài": sum(stats["unit_rejections"].values()),
        "Tổng mẫu đã sinh": stats["generated"],
        "Mẫu bị validator loại": sum(stats["sample_rejections"].values()),
        "Mẫu trùng bị loại": sum(stats["duplicates"].values()),
        "Mẫu hợp lệ duy nhất trước giới hạn mục tiêu": stats["eligible"],
        "Mẫu hợp lệ không chọn do giới hạn mục tiêu": stats["eligible"] - len(samples),
        "Mẫu được chọn": len(samples),
        "Thiếu hụt so với mục tiêu": max(0, stats["config"]["target_count"] - len(samples)),
        "Mẫu có căn cứ xác định": len(samples),
        "Mẫu xác minh độc lập hiệu lực pháp luật": 0,
    }
    lines += [f"| {k} | {v} |" for k, v in values.items()]
    ratio = f"{len(samples)}/{len(samples)} = 100%" if samples else "0/0 — không áp dụng"
    lines += ["", f"Tỷ lệ căn cứ xác định: {ratio}. Đây là đối chiếu corpus, không phải xác nhận tính xác thực nguồn hoặc hiệu lực.",
              "", "Kiểm định đọc lại JSONL: " + json.dumps(stats["validation"], ensure_ascii=False),
              "", "## Lý do loại", ""]
    for label, counts in (("Nguồn", stats["source"]["rejected"]), ("Đơn vị", stats["unit_rejections"]),
                          ("Mẫu", stats["sample_rejections"]), ("Trùng", stats["duplicates"])):
        lines.append(f"- {label}: `{json.dumps(counts, ensure_ascii=False, sort_keys=True)}`")
    for field, label in (("domain", "lĩnh vực"), ("law_id", "văn bản (số hiệu)"), ("instruction_type", "loại instruction")):
        counts = Counter(str(s["metadata"][field]) for s in samples)
        lines += ["", f"## Phân bố theo {label}", "", "| Nhóm | Số mẫu |", "|---|---:|"]
        lines += [f"| {k} | {v} |" for k, v in sorted(counts.items())]
    lines += ["", "## Cấu hình và truy vết", "", "```json", json.dumps(stats["config"], ensure_ascii=False, indent=2), "```",
              "", "## Thiết kế và giới hạn", "",
              "- Schema nguồn Task 3.4: law_id chính là số hiệu; nối law_metadata.document_number để lấy catalog_id/ngày. Không dùng title danh mục để ghi đè tên nguồn.",
              "- record_id được giữ; khi thiếu, sinh synthetic SHA-256 và ghi pipeline_generated. Thiếu lĩnh vực/ngày để null, không suy đoán. Thiếu tên/số hiệu/Điều/nội dung thì loại.",
              "- Mỗi đơn vị chỉ có một mục tiêu học tập. Khoản dài có điểm được tách theo điểm thật, giữ tiêu đề Điều và phần dẫn; không cắt câu để bỏ ngoại lệ. Toàn Điều nằm trong input.",
              "- Một số bản ghi upstream gộp cả nội dung vào article_title/full_content trên một dòng. Pipeline loại no_separate_article_body, không đoán ranh giới tiêu đề/nội dung. Tiêu đề Điều được giữ trong parent_context để bảo toàn phạm vi như danh sách hành vi bị cấm.",
              "- Không sinh tình huống cá nhân, không diễn giải tự do hoặc giải quyết dẫn chiếu. Bản sửa đổi có cấu trúc lồng Điều được loại để tránh nhầm khoản/điểm của văn bản được sửa.",
              "- Kết luận dùng nguyên văn quy định ngắn, không tự gán đúng/sai. Phần lời khuyên được ghi rõ là đề xuất. Đây là SFT đọc quy định có ngữ cảnh, chưa thay thế dữ liệu tư vấn đã được chuyên gia biên tập.",
              "- citation_match=matches_corpus và corpus_presence=present độc lập với legal_validity=not_independently_verified. corpus_declared_status/catalog_declared_status và ngày chỉ sao từ nguồn, không xác minh lại.",
              "- Validator giải tham chiếu tới bản ghi/khoản/điểm, đối chiếu quote, ngữ cảnh, metadata và toàn bộ câu trả lời với template cho phép. Không chỉ kiểm tra regex. Validator này không đánh giá được văn diễn giải LLM tùy ý.",
              "- Khử trùng nội dung căn cứ trên toàn corpus: token chính xác và Jaccard shingle 5 từ ≥ 0,85; bỏ boilerplate và tên văn bản khi so sánh. Không bảo đảm phát hiện mọi tương đương ngữ nghĩa.",
              "- Các loại instruction được bật theo dấu hiệu trong nội dung. Dấu hiệu từ vựng không thay thế phân tích ngữ nghĩa pháp lý; cần kiểm duyệt thủ công trước huấn luyện.",
              "- Không đọc đáp án/câu hỏi benchmark để sinh dữ liệu. Các điều luật có thể trùng nguồn benchmark; chưa tách train/validation/test theo văn bản và chưa đánh giá rò rỉ khi dùng làm benchmark truy hồi.",
              "- Corpus mặc định đã được trích xuất lại từ tệp trên cổng chính thức. load_sources bắt buộc kiểm hash artifact/raw và đoạn nguồn có thứ tự; lưu source_artifacts/source_url/source_span. Các biểu mẫu NĐ145 bị loại. Đây là kiểm tra nguồn kỹ thuật, chưa có thẩm định pháp lý độc lập.",
              "- strict bổ sung đối chiếu tiêu đề Điều và schema/NFC chuẩn. Các kiểm tra căn cứ/không thêm quy phạm áp dụng cả khi không bật strict.",
              "- Chọn ngẫu nhiên có seed trong các nhóm (lĩnh vực, loại instruction), lần lượt lấy mỗi nhóm để hạn chế một văn bản lớn lấn át. Không nhân bản để bù thiếu.",
              "- JSONL và báo cáo ghi nguyên tử từng file; dry-run chỉ ghi báo cáo. Không có xác minh chuyên gia hoặc hiệu lực bên ngoài trong pipeline này.", ""]
    return "\n".join(lines)


def run_pipeline(input_path=DEFAULT_INPUT, output_path=DEFAULT_OUTPUT, target_count=2500,
                 seed=42, report_path=DEFAULT_REPORT, strict=False, metadata_path=DEFAULT_METADATA,
                 domain=None, dry_run=False):
    if isinstance(target_count, bool) or target_count < 1:
        raise ValueError("target-count phải là số nguyên dương")
    paths = [Path(p).resolve() for p in (input_path, output_path, report_path)]
    input_path, output_path, report_path = paths
    protected = {input_path}
    if metadata_path is not None:
        protected.add(Path(metadata_path).resolve())
    if output_path == report_path or output_path in protected or report_path in protected:
        raise ValueError("Input, metadata, output và report không được ghi đè lẫn nhau")
    records, source_stats = load_sources(input_path, strict, domain)
    catalog = load_metadata(metadata_path)
    sources = {r["record_id"]: r for r in records}
    stats = {"source": source_stats, "generated": 0, "units_considered": 0,
             "unit_rejections": Counter(), "sample_rejections": Counter(), "duplicates": Counter()}
    candidates = []
    for r in sorted(records, key=lambda r: r["record_id"]):
        for u in source_units(r):
            stats["units_considered"] += 1
            if len(u.quote.split()) < 6 or len((u.context + " " + u.quote).split()) > MAX_WORDS:
                stats["unit_rejections"]["insufficient_or_long_evidence"] += 1
                continue
            s = make_sample(r, u, catalog)
            stats["generated"] += 1
            errors = validate_sample(s, sources, catalog, strict)
            if errors:
                stats["sample_rejections"][";".join(errors)] += 1
                continue
            candidates.append(s)
    rng = random.Random(seed)
    # Randomize before dedup so lexically similar records have no file-order bias.
    rng.shuffle(candidates)
    dedup, groups = Deduplicator(), defaultdict(list)
    for s in candidates:
        duplicate = dedup.check(s)
        if duplicate:
            stats["duplicates"][duplicate] += 1
        else:
            groups[(s["metadata"]["domain"] or "", s["metadata"]["instruction_type"])].append(s)
    stats["eligible"] = sum(map(len, groups.values()))
    selected = []
    keys = sorted(groups)
    while len(selected) < target_count and any(groups.values()):
        for key in keys:
            if groups[key] and len(selected) < target_count:
                selected.append(groups[key].pop())
    rng.shuffle(selected)
    payload = "".join(json.dumps(s, ensure_ascii=False, allow_nan=False) + "\n" for s in selected)
    # Validate serialized bytes before replacing any previously generated dataset.
    with tempfile.TemporaryDirectory() as temp:
        staged = Path(temp) / "sft.jsonl"
        staged.write_text(payload, encoding="utf-8")
        validation = validate_dataset(staged, sources, catalog, strict)
        if not validation["success"]:
            raise ValueError(f"Kiểm định JSONL thất bại: {validation['errors'][:3]}")
    stats["validation"] = validation
    stats["config"] = {
        "input": str(input_path), "output": str(output_path), "report": str(report_path),
        "metadata": str(Path(metadata_path).resolve()) if metadata_path is not None else None,
        "target_count": target_count, "seed": seed, "strict": strict, "domain": domain,
        "dry_run": dry_run, "generation_method": "template", "generator_version": VERSION,
        "max_evidence_words": MAX_WORDS, "near_duplicate_threshold": NEAR_THRESHOLD,
        "input_sha256": file_hash(input_path),
        "metadata_sha256": file_hash(metadata_path) if metadata_path is not None else None,
        "generator_sha256": file_hash(__file__),
        "dataset_sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
    }
    if not dry_run:
        atomic_write(output_path, payload)
    atomic_write(report_path, report_text(stats, selected))
    return stats


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--target-count", type=int, default=2500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--domain", help="Lọc theo domain nguồn, ví dụ labor/education/housing")
    parser.add_argument("--dry-run", action="store_true", help="Kiểm tra và ghi report; không ghi JSONL")
    args = parser.parse_args(argv)
    try:
        stats = run_pipeline(args.input, args.output, args.target_count, args.seed,
                             args.report, args.strict, args.metadata, args.domain, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Lỗi: {exc}\n")
    print(json.dumps({"eligible": stats["eligible"], "selected": stats["validation"]["total"],
                      "shortfall": max(0, args.target_count - stats["validation"]["total"]),
                      "dry_run": args.dry_run, "output": str(args.output), "report": str(args.report)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
