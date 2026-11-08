"""Independent Vietnamese legal BM25 search.

Build: python -m backend.src.search build
Query: python -m backend.src.search query 'Khoản 2 Điều 20' --top-k 5

The generated gzip/JSON artifact contains the complete BM25 state, not executable
pickle. Loading never runs PyVi over the corpus. Source changes require an
explicit rebuild; neither this module nor its CLI accesses Qdrant.
"""

from __future__ import annotations

import argparse
from collections import Counter
import copy
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import gzip
import hashlib
from importlib.metadata import version
import json
import logging
import math
import os
from pathlib import Path
import re
import tempfile
import time
from typing import Any
import unicodedata
import zlib

from pyvi import ViTokenizer
from rank_bm25 import BM25Okapi
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = ROOT / "data_pipeline/data/03_chunks/legal_chunks.jsonl"
DEFAULT_INDEX = ROOT / "backend/data/bm25_index.json.gz"
SCHEMA_VERSION = 1
LOGGER = logging.getLogger(__name__)


class BM25IndexError(ValueError):
    """Invalid corpus or incompatible/incomplete artifact; explicit rebuild needed."""


class CorpusValidationError(BM25IndexError):
    pass


class StaleIndexError(BM25IndexError):
    pass


@dataclass(frozen=True)
class SearchResult:
    """Shared retrieval contract: raw score plus a copy of the complete source row."""

    chunk_id: str
    chunk_text: str
    score: float
    metadata: dict[str, Any]
    source: str = "bm25"

    @property
    def text(self) -> str:
        return self.chunk_text

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _normalize(text: str) -> str:
    text = unicodedata.normalize("NFC", text).casefold()
    text = text.translate(str.maketrans({"–": "-", "—": "-", "‑": "-"}))
    text = re.sub(r"\s*([/-])\s*", r"\1", text)
    return " ".join(text.split())


LAW_CODE = re.compile(r"(?<!\w)\d{1,6}/(?:\d{4}/)?[^\W\d_][\w]*(?:-[^\W\d_][\w]*)*", re.UNICODE)
ARTICLE = re.compile(r"\bđiều\s+(\d+[a-zđ]?)\b")
CLAUSE = re.compile(r"\bkhoản\s+(\d+[a-zđ]?)\b")
POINT = re.compile(r"\bđiểm\s+([a-zđ])\b")
LINK = re.compile(r"\bkhoản\s+(\d+[a-zđ]?)\s+(?:của\s+)?điều\s+(\d+[a-zđ]?)\b")
WORD = re.compile(r"\d+(?:[.,]\d+)*|[^\W_]+(?:_[^\W_]+)*", re.UNICODE)


def _references(text: str) -> set[str]:
    result = {f"điều:{n}" for n in ARTICLE.findall(text)}
    result.update(f"khoản:{n}" for n in CLAUSE.findall(text))
    result.update(f"điểm:{n}" for n in POINT.findall(text))
    result.update(f"khoản:{c}@điều:{a}" for c, a in LINK.findall(text))
    return result


class LegalTokenizer:
    VERSION = "legal-pyvi-1"

    def signature(self) -> dict[str, Any]:
        package = Path(ViTokenizer.__file__).parent
        # PyVi's installed CRF/lexicon and implementation affect segmentation.
        resources = {}
        for name in ("ViTokenizer.py", "models/pyvi3.pkl", "models/words.txt"):
            path = package / name
            if not path.is_file():
                raise BM25IndexError(f"Missing PyVi resource: {name}")
            resources[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        return {"version": self.VERSION, "pyvi": version("pyvi"), "resources": resources}

    def tokenize(self, text: str) -> list[str]:
        """One PyVi stream, compound + constituent tokens, no stopword deletion.

        A compound contributes itself and each syllable once per occurrence.
        Full document codes are protected before PyVi and emitted with their
        components once. Structural features are binary, not repeated TF boosts.
        """
        normalized = _normalize(text)
        if not normalized:
            return []
        codes = LAW_CODE.findall(normalized)
        prose = LAW_CODE.sub(" ", normalized)
        tokens = []
        if prose.strip():
            for token in WORD.findall(ViTokenizer.tokenize(prose)):
                tokens.append(token)
                if "_" in token:
                    tokens.extend(token.split("_"))
        for code in codes:
            tokens.append(code)
            tokens.extend(re.split(r"[/-]", code))
        tokens.extend(sorted(_references(normalized)))
        return tokens

    def document_tokens(self, document: dict[str, Any]) -> list[str]:
        tokens = self.tokenize(document["chunk_text"])
        features = set()
        article = str(document["article_number"]).casefold()
        if re.fullmatch(r"\d+[a-zđ]?", article):
            features.add(f"điều:{article}")
            for clause in document.get("clause_ids", []):
                features.update((f"khoản:{clause}", f"khoản:{clause}@điều:{article}"))
        features.update(f"điểm:{str(p).casefold()}" for p in document.get("point_ids", []))
        code = _normalize(document["law_id"])
        if LAW_CODE.fullmatch(code):
            features.add(code)
        # Metadata supplements missing anchors; never duplicates existing TF.
        tokens.extend(sorted(features.difference(tokens)))
        return tokens


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def _invalid_constant(value: str) -> None:
    raise ValueError(f"Non-finite JSON number: {value}")


def _json_loads(raw: str | bytes) -> Any:
    return json.loads(raw, object_pairs_hook=_unique_object, parse_constant=_invalid_constant)


def _canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def _source_hash(source: Path) -> str:
    return hashlib.sha256(source.read_bytes()).hexdigest()


def read_corpus(source: Path | str = DEFAULT_SOURCE) -> tuple[list[dict[str, Any]], str]:
    """Validate every row; reject the build rather than silently omit bad chunks."""
    raw = Path(source).read_bytes()
    try:
        lines = raw.decode("utf-8").split("\n")
    except UnicodeDecodeError as exc:
        raise CorpusValidationError("Source is not UTF-8") from exc
    if lines and not lines[-1]:
        lines.pop()
    documents, seen, errors = [], set(), []
    for line_number, line in enumerate(lines, 1):
        try:
            doc = _json_loads(line)
            if not isinstance(doc, dict):
                raise ValueError("Row must be a JSON object")
            _canonical(doc)  # Reject overflowed floats (e.g. 1e400), including extras.
            for field in ("chunk_id", "chunk_text", "law_id", "law_name", "domain"):
                if not isinstance(doc.get(field), str) or not doc[field].strip():
                    raise ValueError(f"Missing/empty string: {field}")
            article = doc.get("article_number")
            if not ((type(article) is int and article > 0) or (isinstance(article, str) and article.strip())):
                raise ValueError("Invalid article_number")
            for field in ("clause_ids", "point_ids"):
                values = doc.get(field, [])
                if not isinstance(values, list) or any(
                    not ((type(v) is int and v > 0) or (isinstance(v, str) and v.strip())) for v in values
                ):
                    raise ValueError(f"Invalid {field}")
            if doc["chunk_id"] in seen:
                raise ValueError(f"Duplicate chunk_id: {doc['chunk_id']}")
            seen.add(doc["chunk_id"])
            documents.append(doc)
        except (ValueError, TypeError) as exc:
            errors.append(f"line {line_number}: {exc}")
    if errors:
        raise CorpusValidationError(f"Invalid corpus ({len(errors)} rows): " + "; ".join(errors))
    if not documents:
        raise CorpusValidationError("Empty corpus")
    return documents, hashlib.sha256(raw).hexdigest()


def _params(k1: float, b: float, epsilon: float) -> dict[str, float]:
    if not all(type(v) in (int, float) and math.isfinite(v) for v in (k1, b, epsilon)):
        raise BM25IndexError("BM25 parameters must be finite numbers")
    if k1 <= 0 or not 0 <= b <= 1 or epsilon < 0:
        raise BM25IndexError("Require k1 > 0, 0 <= b <= 1, epsilon >= 0")
    return {"k1": float(k1), "b": float(b), "epsilon": float(epsilon)}


STATE_FIELDS = ("corpus_size", "avgdl", "doc_freqs", "idf", "doc_len", "average_idf", "k1", "b", "epsilon")


class BM25SearchEngine:
    def __init__(self, source: Path, documents: list[dict[str, Any]], tokens: list[list[str]],
                 bm25: BM25Okapi, fingerprint: str, tokenizer: LegalTokenizer,
                 tokenizer_signature: dict[str, Any], built_at: str):
        self.source = source.resolve()
        self._documents = copy.deepcopy(documents)
        self.tokenized_corpus = tuple(tuple(row) for row in tokens)
        self._bm25 = bm25
        self.source_sha256 = fingerprint
        self.tokenizer = tokenizer
        self.tokenizer_signature = tokenizer_signature
        self.built_at_utc = built_at

    @property
    def documents(self) -> list[dict[str, Any]]:
        return copy.deepcopy(self._documents)

    @classmethod
    def build(cls, source: Path | str = DEFAULT_SOURCE, *, k1: float = 1.5,
              b: float = 0.75, epsilon: float = 0.25, progress: bool = True) -> BM25SearchEngine:
        source = Path(source).resolve()
        params = _params(k1, b, epsilon)
        documents, fingerprint = read_corpus(source)
        tokenizer = LegalTokenizer()
        signature = tokenizer.signature()
        tokens = [tokenizer.document_tokens(doc) for doc in tqdm(documents, desc="BM25 tokenize", disable=not progress)]
        if any(not row for row in tokens):
            raise CorpusValidationError("A chunk has no searchable tokens")
        bm25 = BM25Okapi(tokens, **params)
        if _source_hash(source) != fingerprint:
            raise StaleIndexError("Source changed during build; rebuild explicitly")
        LOGGER.info("Indexed %s chunks; source SHA-256 %s", len(documents), fingerprint)
        return cls(source, documents, tokens, bm25, fingerprint, tokenizer, signature,
                   datetime.now(timezone.utc).isoformat())

    def assert_current(self) -> None:
        if _source_hash(self.source) != self.source_sha256:
            raise StaleIndexError("Source fingerprint changed; run an explicit BM25 build")

    def search(self, query: str, top_k: int = 15) -> list[SearchResult]:
        if not isinstance(query, str):
            raise TypeError("query must be a string")
        if type(top_k) is not int:
            raise TypeError("top_k must be an integer")
        if not query.strip() or top_k <= 0:
            return []
        self.assert_current()
        normalized = _normalize(query)
        tokens = list(dict.fromkeys(self.tokenizer.tokenize(query)))
        if not tokens:
            return []
        refs = _references(normalized)
        codes = set(LAW_CODE.findall(normalized))
        # Pure citation queries seek the provision itself, not another article
        # that happens to mention it. Natural-language queries allow references.
        residue = LAW_CODE.sub(" ", normalized)
        for pattern in (ARTICLE, CLAUSE, POINT):
            residue = pattern.sub(" ", residue)
        pure_reference = bool(refs or codes) and not re.search(r"\w", residue)
        scores = self._bm25.get_scores(tokens)
        candidates = []
        for index, (doc, frequencies) in enumerate(zip(self._documents, self._bm25.doc_freqs)):
            if not any(token in frequencies for token in tokens):
                continue
            if codes and not codes.intersection(frequencies):
                continue
            # OR within a citation type, AND across types. The linked clause/
            # article feature prevents combining anchors from unrelated refs.
            if any(group and not group.intersection(frequencies) for group in (
                {r for r in refs if r.startswith("điều:")},
                {r for r in refs if r.startswith("khoản:") and "@" not in r},
                {r for r in refs if r.startswith("điểm:")},
                {r for r in refs if "@" in r},
            )):
                continue
            if pure_reference:
                articles = ARTICLE.findall(normalized)
                if articles and str(doc["article_number"]).casefold() not in articles:
                    continue
                if codes and _normalize(doc["law_id"]) not in codes:
                    continue
                clauses = CLAUSE.findall(normalized)
                if clauses and not set(clauses).intersection(str(v) for v in doc.get("clause_ids", [])):
                    continue
                points = POINT.findall(normalized)
                if points and not set(points).intersection(str(v).casefold() for v in doc.get("point_ids", [])):
                    continue
            score = float(scores[index])
            if math.isfinite(score):
                candidates.append((score, doc["chunk_id"], index))
        # Raw BM25 can be zero/negative in tiny corpora; keep lexical matches.
        candidates.sort(key=lambda row: (-row[0], row[1]))
        return [SearchResult(doc["chunk_id"], doc["chunk_text"], score, copy.deepcopy(doc))
                for score, _, index in candidates[:top_k] for doc in (self._documents[index],)]

    def save_index(self, path: Path | str = DEFAULT_INDEX) -> Path:
        self.assert_current()
        path = Path(path).resolve()
        if path == self.source or path == DEFAULT_SOURCE.resolve():
            raise BM25IndexError("Index path must not overwrite the source corpus")
        payload = {
            "schema_version": SCHEMA_VERSION, "source_sha256": self.source_sha256,
            "built_at_utc": self.built_at_utc, "tokenizer": self.tokenizer_signature,
            "rank_bm25_version": version("rank-bm25"),
            "parameters": {key: getattr(self._bm25, key) for key in ("k1", "b", "epsilon")},
            "documents": self._documents, "tokenized_corpus": self.tokenized_corpus,
            "bm25": {key: getattr(self._bm25, key) for key in STATE_FIELDS},
        }
        envelope = {"sha256": hashlib.sha256(_canonical(payload)).hexdigest(), "payload": payload}
        encoded = gzip.compress(_canonical(envelope), mtime=0)
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as handle:
                temporary = Path(handle.name)
                handle.write(encoded)
                handle.flush()
                os.fsync(handle.fileno())
            self.assert_current()
            os.replace(temporary, path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
        LOGGER.info("Saved BM25 index: %s (%s bytes)", path, path.stat().st_size)
        return path

    @classmethod
    def load_index(cls, path: Path | str = DEFAULT_INDEX, *, source: Path | str = DEFAULT_SOURCE) -> BM25SearchEngine:
        path, source = Path(path), Path(source).resolve()
        try:
            with gzip.open(path, "rb") as handle:
                raw = handle.read(256 * 1024 * 1024 + 1)
            if len(raw) > 256 * 1024 * 1024:
                raise BM25IndexError("Index exceeds the 256 MiB decoded limit")
            envelope = _json_loads(raw)
            payload = envelope["payload"]
            if envelope["sha256"] != hashlib.sha256(_canonical(payload)).hexdigest():
                raise BM25IndexError("Index checksum mismatch")
            if payload["schema_version"] != SCHEMA_VERSION:
                raise BM25IndexError("Unsupported index schema")
            tokenizer = LegalTokenizer()
            if payload["tokenizer"] != tokenizer.signature():
                raise BM25IndexError("Tokenizer incompatible; rebuild explicitly")
            if payload["rank_bm25_version"] != version("rank-bm25"):
                raise BM25IndexError("rank-bm25 version incompatible; rebuild explicitly")
            documents, fingerprint = read_corpus(source)
            if payload["source_sha256"] != fingerprint:
                raise StaleIndexError("Source fingerprint changed; rebuild explicitly")
            if payload["documents"] != documents:
                raise BM25IndexError("Index documents do not match the source mapping")
            params = _params(**payload["parameters"])
            tokens, state = payload["tokenized_corpus"], payload["bm25"]
            _validate_state(tokens, state, len(documents), params)
            datetime.fromisoformat(payload["built_at_utc"])
            bm25 = BM25Okapi.__new__(BM25Okapi)
            for key in STATE_FIELDS:
                setattr(bm25, key, state[key])
            bm25.tokenizer = None
            LOGGER.info("Loaded BM25 index: %s (%s chunks)", path, len(documents))
            return cls(source, documents, tokens, bm25, fingerprint, tokenizer,
                       payload["tokenizer"], payload["built_at_utc"])
        except BM25IndexError:
            raise
        except (OSError, EOFError, ValueError, KeyError, TypeError, AttributeError, OverflowError, zlib.error) as exc:
            raise BM25IndexError(f"Cannot load complete BM25 index at {path}; rebuild explicitly: {exc}") from exc


def _validate_state(tokens: Any, state: dict[str, Any], count: int, params: dict[str, float]) -> None:
    """Check restored dimensions, frequencies and IDF without retokenizing/refitting."""
    if not isinstance(tokens, list) or len(tokens) != count or any(
        not isinstance(row, list) or not row or any(not isinstance(t, str) or not t for t in row) for row in tokens
    ):
        raise BM25IndexError("Invalid token/document mapping")
    if (type(state["corpus_size"]) is not int
            or not isinstance(state["doc_len"], list)
            or any(type(n) is not int or n <= 0 for n in state["doc_len"])
            or not isinstance(state["doc_freqs"], list)
            or any(not isinstance(row, dict) or any(type(n) is not int or n <= 0 for n in row.values())
                   for row in state["doc_freqs"])):
        raise BM25IndexError("Invalid BM25 count types")
    frequencies = [dict(Counter(row)) for row in tokens]
    lengths = [len(row) for row in tokens]
    avgdl = sum(lengths) / count
    if (state["corpus_size"] != count or state["doc_freqs"] != frequencies
            or state["doc_len"] != lengths or state["avgdl"] != avgdl
            or any(state[key] != value for key, value in params.items())):
        raise BM25IndexError("Inconsistent BM25 corpus state")
    document_frequencies = Counter(token for row in frequencies for token in row)
    raw_idf = {token: math.log(count - n + 0.5) - math.log(n + 0.5) for token, n in document_frequencies.items()}
    average = sum(raw_idf.values()) / len(raw_idf)
    expected = {token: value if value >= 0 else params["epsilon"] * average for token, value in raw_idf.items()}
    if (set(state["idf"]) != set(expected)
            or not math.isclose(state["average_idf"], average, rel_tol=1e-12, abs_tol=1e-12)
            or any(not math.isfinite(state["idf"][t]) or not math.isclose(
                state["idf"][t], v, rel_tol=1e-12, abs_tol=1e-12) for t, v in expected.items())):
        raise BM25IndexError("Invalid BM25 IDF state")


_default_engine: BM25SearchEngine | None = None


def bm25_search(query: str, top_k: int = 15) -> list[SearchResult]:
    """Load the default artifact lazily; errors never trigger a silent rebuild."""
    global _default_engine
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    if type(top_k) is not int:
        raise TypeError("top_k must be an integer")
    if not query.strip() or top_k <= 0:
        return []
    if _default_engine is None:
        _default_engine = BM25SearchEngine.load_index()
    return _default_engine.search(query, top_k)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("build", "query"):
        subparser = commands.add_parser(command)
        subparser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
        subparser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
        if command == "build":
            subparser.add_argument("--k1", type=float, default=1.5)
            subparser.add_argument("--b", type=float, default=0.75)
            subparser.add_argument("--epsilon", type=float, default=0.25)
            subparser.add_argument("--no-progress", action="store_true")
        else:
            subparser.add_argument("query")
            subparser.add_argument("--top-k", type=int, default=15)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    started = time.perf_counter()
    try:
        if args.command == "build":
            engine = BM25SearchEngine.build(args.source, k1=args.k1, b=args.b, epsilon=args.epsilon,
                                            progress=not args.no_progress)
            engine.save_index(args.index)
            print(json.dumps({"chunks": len(engine.tokenized_corpus), "source_sha256": engine.source_sha256,
                              "index": str(args.index), "bytes": args.index.stat().st_size,
                              "build_and_save_seconds": time.perf_counter() - started}, ensure_ascii=False))
        else:
            engine = BM25SearchEngine.load_index(args.index, source=args.source)
            print(json.dumps([row.to_dict() for row in engine.search(args.query, args.top_k)], ensure_ascii=False, indent=2))
    except (BM25IndexError, OSError) as exc:
        LOGGER.error("%s", exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
