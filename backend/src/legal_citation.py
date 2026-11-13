"""Conservative citation parsing and source-metadata diagnostics.

These are structural matches, never relevance labels or legal advice. References
are alternatives; fields from different references cannot form a false match.
"""

from dataclasses import asdict, dataclass
import re
import unicodedata


def normalize_text(value: str) -> str:
    return unicodedata.normalize("NFKC", value).casefold().translate(str.maketrans("–—−／", "---/"))


CODE = re.compile(r"(?<![\w/])\d{1,6}\s*[/\-]\s*(?:\d{4}\s*[/\-]\s*)?"
                  r"(?:qh\d{1,3}|[a-zđ]{1,8}(?:\s*-\s*[a-zđ]{1,12})+)(?![\w/])")
ARTICLE = re.compile(r"\bđiều\s+(\d+[a-zđ]?)(?!\w)")
CLAUSE = re.compile(r"\bkhoản\s+(\d+[a-zđ]?)(?!\w)")
POINT = re.compile(r"\bđiểm\s+([a-zđ])(?!\w)")
ANNEX = re.compile(r"\bphụ\s+lục(?:\s+([ivxlcdm]+|\d+))?(?!\w)")


def normalize_law_id(value: str) -> str | None:
    if not isinstance(value, str):
        return None
    compact = re.sub(r"\s+", "", normalize_text(value)).replace("đ", "d")
    match = re.fullmatch(r"(\d{1,6})[/\-](?:(\d{4})[/\-])?([a-z]+(?:\d+|(?:-[a-z]+)+))", compact)
    if not match:
        return None
    number, year, kind = match.groups()
    return "/".join([str(int(number)), *([year] if year else []), kind.upper()])


@dataclass(frozen=True)
class CitationReference:
    law_id: str | None = None
    article: str | None = None
    clause: str | None = None
    point: str | None = None
    component: str | None = None
    annex_label: str | None = None
    ambiguous_scope: bool = False
    explicit: bool = True


def parse_citations(query: str) -> list[CitationReference]:
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    references = []
    # Semicolons/newlines explicitly separate reference scopes. A sole code in
    # one scope applies to its articles; multiple codes require local binding.
    for segment in re.split(r"[;\n]", normalize_text(query)):
        codes = list(CODE.finditer(segment))
        unique_codes = {normalize_law_id(m.group()) for m in codes}
        articles = list(ARTICLE.finditer(segment))
        starts = []
        for i, article in enumerate(articles):
            lower = articles[i - 1].end() if i else 0
            prefixes = [m.start() + lower for p in (POINT, CLAUSE)
                        for m in p.finditer(segment[lower:article.start()])]
            prefixes.extend(m.start() for m in codes if lower <= m.start() < article.start()
                            and segment[m.end():article.start()].strip(" \t:,-") == "")
            starts.append(min(prefixes) if prefixes else article.start())
        for i, article in enumerate(articles):
            end = starts[i + 1] if i + 1 < len(starts) else len(segment)
            local = segment[starts[i]:end]
            laws = {normalize_law_id(m.group()) for m in CODE.finditer(local)}
            law = next(iter(unique_codes)) if len(unique_codes) == 1 else next(iter(laws)) if len(laws) == 1 else None
            before = segment[starts[i]:article.start()]
            clauses = CLAUSE.findall(before) or [None]
            points = POINT.findall(before) or [None]
            annexes = list(ANNEX.finditer(local))
            # An explicit annex/attached-regulation scope also applies when it
            # precedes the article ("Phụ lục IV, Điều 20 ...").
            scope_annexes = list(ANNEX.finditer(segment))
            if not annexes and len(articles) == 1:
                annexes = scope_annexes
            annex = annexes[0].group(1) if len(annexes) == 1 else None
            component = "annex" if annexes else "attached_regulation" if re.search(r"quy\s+chế|quy\s+định\s+ban\s+hành\s+kèm", segment) else "main"
            ambiguous = len(laws) > 1 or (len(unique_codes) > 1 and law is None) or len(clauses) > 1 or len(points) > 1 or len(annexes) > 1
            for clause in clauses:
                for point in points:
                    references.append(CitationReference(law, article.group(1), clause, point, component, annex, ambiguous))
        if not articles:
            clauses, points = CLAUSE.findall(segment) or [None], POINT.findall(segment) or [None]
            annexes = list(ANNEX.finditer(segment))
            for law in sorted(unique_codes) or [None]:
                for clause in clauses:
                    for point in points:
                        if law or clause or point or annexes:
                            references.append(CitationReference(law, None, clause, point,
                                "annex" if annexes else None, annexes[0].group(1) if len(annexes) == 1 else None,
                                len(clauses) > 1 or len(points) > 1 or len(annexes) > 1))
    return list(dict.fromkeys(references))


def component_kind(metadata: dict) -> tuple[str | None, list[str]]:
    annex = metadata.get("is_annex")
    component = metadata.get("document_component_id")
    if type(annex) is not bool or not isinstance(component, str) or not component:
        return None, ["missing_component_metadata"]
    suffix = normalize_text(component).split("::")[-1]
    attached = suffix in ("regulation", "attached-regulation")
    declares_annex = "annex" in suffix or attached
    if (declares_annex and not annex) or (suffix in ("main", "body") and annex):
        return None, ["conflicting_component_metadata"]
    if annex:
        return ("attached_regulation" if attached else "annex"), []
    return "main", []


def _label(value) -> str | None:
    if type(value) not in (str, int):
        return None
    value = normalize_text(str(value)).strip()
    return value if re.fullmatch(r"\d+[a-zđ]?|[a-zđ]", value) else None


def _body(metadata):
    text = metadata.get("chunk_text", "")
    if not isinstance(text, str):
        return ""
    header = metadata.get("chunk_header")
    return text[len(header):] if isinstance(header, str) and text.startswith(header) else text


def _hierarchy(metadata, clause, point):
    """Flattened point_ids cannot establish clause/point parentage."""
    current = None
    observed = set()
    for line in normalize_text(_body(metadata)).splitlines():
        c = re.match(r"\s*(\d+[a-zđ]?)[.)]\s+", line)
        if c:
            current = c.group(1)
        p = re.match(r"\s*([a-zđ])[.)]\s+", line)
        if p:
            observed.add((current, p.group(1)))
    if (clause, point) in observed:
        return True
    return False if any(p == point and c is not None for c, p in observed) else None


def validate_reference(reference: CitationReference, metadata: dict) -> dict:
    checks, issues = {}, []
    if reference.law_id:
        law = normalize_law_id(metadata.get("law_id"))
        checks["law_id"] = law == reference.law_id if law else None
    if reference.article:
        article = _label(metadata.get("article_number"))
        checks["article"] = article == reference.article if article else (False if metadata.get("article_number") else None)
        headings = re.findall(r"(?mi)^\s*điều\s+(\d+[a-zđ]?)(?=[\s.:])", normalize_text(_body(metadata)))
        if article and headings and article not in headings:
            checks["article_source_consistency"] = False
            issues.append("conflicting_article_metadata")
    header = metadata.get("chunk_header")
    if reference.law_id and isinstance(header, str):
        header_codes = {normalize_law_id(m.group()) for m in CODE.finditer(normalize_text(header))}
        if header_codes and normalize_law_id(metadata.get("law_id")) not in header_codes:
            checks["law_source_consistency"] = False
            issues.append("conflicting_law_metadata")
    for key, wanted, field in (("clause", reference.clause, "clause_ids"), ("point", reference.point, "point_ids")):
        if wanted:
            labels = metadata.get(field)
            checks[key] = wanted in {_label(n) for n in labels} if isinstance(labels, list) else None
    if reference.clause and reference.point and checks.get("point") is True and checks.get("clause") is True:
        checks["clause_point_parent"] = _hierarchy(metadata, reference.clause, reference.point)
        if checks["clause_point_parent"] is not True:
            issues.append("point_parent_not_verified" if checks["clause_point_parent"] is None else "point_belongs_to_other_clause")
    if reference.component:
        component, component_issues = component_kind(metadata)
        issues.extend(component_issues)
        # Attached regulations require an explicit scope, not an inferred main
        # article match or a blanket rejection of all normative attachments.
        checks["component"] = None if component is None or (component == "attached_regulation" and reference.component == "main") else component == reference.component
    if reference.annex_label:
        component_id = normalize_text(str(metadata.get("document_component_id", "")))
        title = normalize_text(str(metadata.get("annex_title", "")))
        markers = re.findall(r"(?:annex[-_: ]|phụ\s+lục\s+)([ivxlcdm]+|\d+)(?!\w)", component_id + " " + title)
        checks["annex_label"] = reference.annex_label in markers if markers else None
    if reference.ambiguous_scope:
        checks["reference_scope"] = None
        issues.append("ambiguous_reference_scope")
    if any(v is False for v in checks.values()):
        status = "MISMATCH"
    elif checks and all(v is True for v in checks.values()):
        status = "MATCH"
    else:
        status = "UNRESOLVED"
    priority = tuple(2 if checks.get(k) is True else 1 if checks.get(k) is None else 0
                     for k in ("law_id", "article", "clause", "point", "component", "clause_point_parent", "annex_label"))
    return {"reference": asdict(reference), "checks": checks, "status": status,
            "issues": issues, "priority": list(priority),
            "match_fraction": sum(v is True for v in checks.values()) / len(checks) if checks else None}


def validate_citations(references: list[CitationReference], metadata: dict) -> dict:
    if not references:
        return {"status": "NO_CITATION", "references": [], "best": None, "all_matched": False}
    validations = [validate_reference(reference, metadata) for reference in references]
    tiers = {"MATCH": 2, "UNRESOLVED": 1, "MISMATCH": 0}
    best = max(validations, key=lambda row: (tiers[row["status"]], row["priority"]))
    return {"status": best["status"], "references": validations, "best": best,
            "all_matched": all(row["status"] == "MATCH" for row in validations),
            "interpretation": "any_complete_reference_is_eligible; multi-reference_answer_completeness_not_certified"}


def citation_ranking_key(validation: dict, raw_score: float, rrf_rank: int, strategy: str) -> tuple:
    if validation["status"] == "NO_CITATION":
        return (raw_score, -rrf_rank)
    best = validation["best"]
    return ({"MATCH": 2, "UNRESOLVED": 1, "MISMATCH": 0}[best["status"]],
            *best["priority"], raw_score, -rrf_rank)
