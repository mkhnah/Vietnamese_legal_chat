"""Task 6.2: import unchanged legal chunks with resumable BGE-M3 embeddings.

Run ``./backend/import_data.sh --help`` from any directory. The existing
collection schema is only inspected. Points are upserted and never deleted.
"""

from __future__ import annotations

import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import logging
from pathlib import Path
import random
import sqlite3
import sys
import time
from typing import Any
from uuid import NAMESPACE_URL, uuid5

import numpy as np
import portalocker
from qdrant_client import models
from tqdm import tqdm

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend.src.config import settings
from backend.src.vectorize import (
    QdrantConnectionError, QdrantManagerError, QdrantOperationError,
    QdrantVectorManager,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data_pipeline/data/03_chunks/legal_chunks.jsonl"
MODEL_NAME = "BAAI/bge-m3"
MODEL_REVISION = "5617a9f61b028005a4858fdac845db406aefb181"
COLLECTION = "legal_scoped_collection"
DIMENSION = 1024
logger = logging.getLogger(__name__)


class ImportDataError(RuntimeError):
    """Sanitized, actionable import failure."""


def canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def point_id(chunk_id: str) -> str:
    """Stable independently of source ordering, batches or machine."""
    return str(uuid5(NAMESPACE_URL, "vietnamese-legal-rag:chunk:" + chunk_id))


def chunk_text(chunk: dict) -> str:
    return chunk["chunk_text"] if "chunk_text" in chunk else chunk["text"]


def _unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate_json_key")
        result[key] = value
    return result


def _reject_constant(_):
    raise ValueError("nonfinite_json_number")


def load_chunks(path: Path) -> tuple[list[dict], dict]:
    """Validate every physical JSONL line; reject all occurrences of duplicate IDs."""
    data = path.read_bytes()
    try:
        lines = data.decode("utf-8").split("\n")
        if lines[-1] == "":
            lines.pop()  # A final LF terminates a record, rather than adding a blank one.
    except UnicodeDecodeError:
        raise ImportDataError("Source must be UTF-8 JSONL; no data was modified.") from None
    records = []
    id_counts = Counter()
    for line_number, line in enumerate(lines, 1):
        row, errors = None, []
        try:
            row = json.loads(line, object_pairs_hook=_unique_keys, parse_constant=_reject_constant)
        except ValueError:
            errors.append("invalid_json")
        if not errors and not isinstance(row, dict):
            errors.append("record_must_be_object")
        if isinstance(row, dict):
            try:
                canonical(row)
            except ValueError:
                errors.append("nonfinite_json_number")
            for field in ("chunk_id", "law_id", "law_name", "domain"):
                if not isinstance(row.get(field), str) or not row[field].strip():
                    errors.append("missing_or_invalid_" + field)
            if isinstance(row.get("chunk_id"), str) and row["chunk_id"].strip():
                id_counts[row["chunk_id"]] += 1
            article = row.get("article_number")
            if not ((type(article) is int and article > 0) or (isinstance(article, str) and article.strip())):
                errors.append("missing_or_invalid_article_number")
            text = row.get("chunk_text") if "chunk_text" in row else row.get("text")
            if not isinstance(text, str) or not text.strip():
                errors.append("missing_or_invalid_content")
            if "text" in row and "chunk_text" in row and row["text"] != row["chunk_text"]:
                errors.append("ambiguous_text_fields")
        records.append((line_number, row, errors))
    valid, invalid = [], []
    for number, row, errors in records:
        if isinstance(row, dict) and isinstance(row.get("chunk_id"), str) and id_counts[row["chunk_id"]] > 1:
            errors.append("duplicate_chunk_id")
        if errors:
            invalid.append({"line": number, "errors": errors})
        else:
            valid.append(row)
    return valid, {
        "source_sha256": hashlib.sha256(data).hexdigest(),
        "total_chunks": len(lines), "valid_chunks": len(valid), "invalid_chunks": len(invalid),
        "duplicate_chunk_ids": sum(count > 1 for count in id_counts.values()),
        "invalid_records": invalid,
        "string_article_numbers": sum(isinstance(row["article_number"], str) for row in valid),
    }


def validate_vectors(vectors: Any, count: int) -> np.ndarray:
    try:
        array = np.asarray(vectors, dtype=np.float32)
    except (TypeError, ValueError, OverflowError):
        raise ImportDataError("Embedding output is not a float32 array.") from None
    if array.shape != (count, DIMENSION):
        raise ImportDataError(f"Embedding dimension/count mismatch: expected ({count}, {DIMENSION}).")
    if not np.isfinite(array).all():
        raise ImportDataError("Embedding contains NaN or Inf.")
    if not np.allclose(np.linalg.norm(array, axis=1), 1.0, atol=1e-3, rtol=0):
        raise ImportDataError("Embedding must be a nonzero L2-normalized vector for COSINE.")
    return array


def normalized_vectors(vectors: Any, count: int) -> np.ndarray:
    """Canonical float32 norm avoids FP16 rounding differences on COSINE read-back."""
    array = validate_vectors(vectors, count)
    return array / np.linalg.norm(array, axis=1, keepdims=True)


def to_point(chunk: dict, vector: np.ndarray) -> models.PointStruct:
    array = validate_vectors([vector], 1)[0]
    # Preserve all original keys, nested metadata, nulls and source text exactly.
    return models.PointStruct(id=point_id(chunk["chunk_id"]), vector=array.tolist(), payload=chunk)


class EmbeddingCache:
    """SQLite transactions save embeddings before network upload; no pickle."""

    def __init__(self, path: Path, revision: str, inference_dtype: str = "float32"):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path)
        self.revision = revision
        self.inference_dtype = inference_dtype
        self.corrupt_entries = 0
        self.connection.executescript("""
            CREATE TABLE IF NOT EXISTS embeddings (
                cache_key TEXT PRIMARY KEY, vector BLOB NOT NULL, checksum TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS uploads (
                target TEXT NOT NULL, point_id TEXT NOT NULL, signature TEXT NOT NULL,
                state TEXT NOT NULL, PRIMARY KEY (target, point_id)
            );
        """)

    def key(self, chunk: dict) -> str:
        return digest({"model": MODEL_NAME, "revision": self.revision,
                       "text": chunk_text(chunk), "normalize": True, "dimension": DIMENSION,
                       "dtype": "float32", "inference_dtype": self.inference_dtype, "cache_version": 1})

    def get(self, key: str) -> np.ndarray | None:
        row = self.connection.execute("SELECT vector, checksum FROM embeddings WHERE cache_key=?", (key,)).fetchone()
        if row is None:
            return None
        try:
            blob, checksum = row
            if hashlib.sha256(blob).hexdigest() != checksum:
                raise ValueError("checksum mismatch")
            return normalized_vectors(np.frombuffer(blob, dtype="<f4").reshape(1, -1), 1)[0].copy()
        except (ValueError, ImportDataError):
            self.corrupt_entries += 1
            logger.warning("Invalid embedding cache entry; it will be encoded again.")
            return None

    def put(self, key: str, vector: np.ndarray) -> None:
        blob = normalized_vectors([vector], 1)[0].astype("<f4").tobytes()
        with self.connection:
            self.connection.execute("INSERT OR REPLACE INTO embeddings VALUES (?, ?, ?)",
                                    (key, blob, hashlib.sha256(blob).hexdigest()))

    def confirm(self, target: str, chunk: dict, key: str, state: str) -> None:
        with self.connection:
            self.connection.execute("INSERT OR REPLACE INTO uploads VALUES (?, ?, ?, ?)",
                                    (target, point_id(chunk["chunk_id"]), digest([chunk, key]), state))

    def close(self):
        self.connection.close()


def load_model(*, revision: str, device: str, model_cache: str | None, local_files_only: bool,
               inference_dtype: str):
    # Lazy import: a fully cached resume does not load Torch or model weights.
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(MODEL_NAME, revision=revision, device=device,
                                cache_folder=model_cache, local_files_only=local_files_only,
                                model_kwargs={"torch_dtype": inference_dtype},
                                trust_remote_code=False)
    if model.get_sentence_embedding_dimension() != DIMENSION:
        raise ImportDataError("BGE-M3 model does not report 1024 dimensions; import stopped.")
    return model


class LegalChunkImporter:
    def __init__(self, manager: QdrantVectorManager, cache: EmbeddingCache, *,
                 batch_size: int = 32, device: str = "cpu", model_cache: str | None = None,
                 local_files_only: bool = False, max_retries: int = 3, retry_delay: float = 1,
                 encoder_factory=None, sleep=time.sleep, progress: bool = True):
        if batch_size < 1 or max_retries < 0 or retry_delay < 0:
            raise ImportDataError("Batch size must be positive; retry counts/delays cannot be negative.")
        if manager.collection_name != COLLECTION:
            raise ImportDataError("Task 6.2 only imports into legal_scoped_collection.")
        self.manager, self.cache = manager, cache
        self.batch_size, self.device = batch_size, device
        self.model_cache, self.local_files_only = model_cache, local_files_only
        self.max_retries, self.retry_delay = max_retries, retry_delay
        self.encoder_factory = encoder_factory or load_model
        self.encoder = None
        self.sleep, self.progress = sleep, progress
        self.stats = self._initial_stats()

    @staticmethod
    def _initial_stats():
        return {"encoded_this_run": 0, "cache_hits": 0, "verified_points": 0,
                "total_vectors_ready": 0, "upserted_points": 0, "existing_input_points_before": 0,
                "skipped_existing_points": 0, "successful_batches": 0,
                "failed_batches": 0, "retry_attempts": 0, "upsert_batches": 0}

    def _call(self, action, operation):
        for attempt in range(self.max_retries + 1):
            try:
                return self.manager._call(action, operation)
            except (QdrantConnectionError, QdrantOperationError) as exc:
                transient = isinstance(exc, QdrantConnectionError) or exc.status_code in (408, 429, 500, 502, 503, 504)
                if not transient or attempt == self.max_retries:
                    raise
                self.stats["retry_attempts"] += 1
                logger.warning("Temporary Qdrant failure during %s; retry %d/%d.", action, attempt + 1, self.max_retries)
                self.sleep(min(self.retry_delay * 2 ** attempt, 10))

    def _read_points(self, ids):
        records = self._call("retrieve import points", lambda: self.manager.client.retrieve(
            collection_name=COLLECTION, ids=ids, with_payload=True, with_vectors=True))
        result = {str(record.id): record for record in records}
        if len(result) != len(records) or not set(result).issubset(ids):
            raise ImportDataError("Unexpected/duplicate point IDs in Qdrant retrieve response.")
        return result

    def _matches(self, record, chunk, vector):
        if record is None:
            return False
        if not isinstance(record.payload, dict) or record.payload.get("chunk_id") != chunk["chunk_id"]:
            raise ImportDataError("Stable point ID collides with unrelated existing data; no overwrite allowed.")
        if record.payload != chunk:
            return False
        try:
            actual = validate_vectors([record.vector], 1)[0]
        except ImportDataError:
            return False
        return bool(np.allclose(actual, vector, atol=2e-6, rtol=1e-5))

    def _vectors(self, chunks):
        keys = [self.cache.key(chunk) for chunk in chunks]
        vectors = [self.cache.get(key) for key in keys]
        missing = [i for i, value in enumerate(vectors) if value is None]
        self.stats["cache_hits"] += len(chunks) - len(missing)
        if missing:
            if self.encoder is None:
                self.encoder = self.encoder_factory(revision=self.cache.revision, device=self.device,
                    model_cache=self.model_cache, local_files_only=self.local_files_only,
                    inference_dtype=self.cache.inference_dtype)
            texts = [chunk_text(chunks[i]) for i in missing]
            lengths = self.encoder.tokenizer(texts, truncation=False, padding=False, return_length=True)["length"]
            if any(length > self.encoder.max_seq_length for length in lengths):
                raise ImportDataError("A chunk exceeds the model sequence limit; refusing silent truncation.")
            encoded = self.encoder.encode(texts, batch_size=self.batch_size,
                normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False,
                precision="float32", prompt="")
            if self.device.startswith("mps"):
                # Release unused variable-length attention buffers on small Macs.
                import torch
                torch.mps.empty_cache()
            encoded = normalized_vectors(encoded, len(missing))
            for i, vector in zip(missing, encoded):
                self.cache.put(keys[i], vector)
                vectors[i] = vector
            self.stats["encoded_this_run"] += len(missing)
        self.stats["total_vectors_ready"] += len(chunks)
        return keys, vectors

    def run(self, chunks: list[dict], *, source_sha256: str, source: Path | None = None) -> dict:
        self.stats = self._initial_stats()
        if not chunks:
            raise ImportDataError("No valid chunks to import.")
        # Batch similar lengths to reduce padding, without modifying input rows/list.
        chunks = sorted(chunks, key=lambda chunk: len(chunk_text(chunk)))
        ids = [point_id(chunk["chunk_id"]) for chunk in chunks]
        if len(set(ids)) != len(ids):
            raise ImportDataError("Duplicate chunk/point IDs; import stopped.")
        self._call("check initial connection", self.manager.check_connection)
        # Read-only verification of Task 6.1; do not call ensure/create APIs.
        info = self._call("inspect existing collection", self.manager._read_collection)
        self.manager._verify_vectors(info)
        self.manager._verify_index_types(info, require_all=True)
        if str(getattr(info.status, "value", info.status)) != "green":
            raise ImportDataError("Existing collection is not green; check Task 6.1/server health.")
        self.stats["points_before"] = self._call("count points before import", lambda: self.manager.client.count(
            collection_name=COLLECTION, exact=True)).count
        target = digest([settings.QDRANT_URL or [settings.QDRANT_HOST, settings.QDRANT_PORT], COLLECTION])
        samples = set(random.Random(42).sample(range(len(chunks)), min(8, len(chunks))))
        annex = next((i for i, chunk in enumerate(chunks) if isinstance(chunk["article_number"], str)), None)
        if annex is not None:
            samples.add(annex)
        self.stats["sample_checks"] = []
        for offset in tqdm(range(0, len(chunks), self.batch_size), desc="BGE-M3 / Qdrant", disable=not self.progress):
            batch = chunks[offset:offset + self.batch_size]
            batch_ids = ids[offset:offset + self.batch_size]
            try:
                existing = self._read_points(batch_ids)
                self.stats["existing_input_points_before"] += len(existing)
                # Detect ID conflicts before encoding or performing any batch write.
                for chunk, pid in zip(batch, batch_ids):
                    if pid in existing and (existing[pid].payload or {}).get("chunk_id") != chunk["chunk_id"]:
                        raise ImportDataError("Stable point ID collides with unrelated existing data.")
                keys, vectors = self._vectors(batch)
                pending = [to_point(chunk, vector) for chunk, vector, pid in zip(batch, vectors, batch_ids)
                           if not self._matches(existing.get(pid), chunk, vector)]
                self.stats["skipped_existing_points"] += len(batch) - len(pending)
                if source is not None and hashlib.sha256(source.read_bytes()).hexdigest() != source_sha256:
                    raise ImportDataError("Source file changed during import; stopping without modifying source.")
                if pending:
                    result = self._call("upsert import batch", lambda: self.manager.client.upsert(
                        collection_name=COLLECTION, points=pending, wait=True))
                    if result.status != models.UpdateStatus.COMPLETED:
                        raise ImportDataError("Qdrant has not acknowledged completed upsert; batch is not checkpointed.")
                    self.stats["upsert_batches"] += 1
                    self.stats["upserted_points"] += len(pending)
                    confirmed = self._read_points(batch_ids)
                else:
                    confirmed = existing
                for i, (chunk, vector, key, pid) in enumerate(zip(batch, vectors, keys, batch_ids)):
                    if not self._matches(confirmed.get(pid), chunk, vector):
                        raise ImportDataError("Read-back failed: point, full payload or vector does not match source/cache.")
                    self.cache.confirm(target, chunk, key, "completed" if pending else "verified_existing")
                    self.stats["verified_points"] += 1
                    if offset + i in samples:
                        self.stats["sample_checks"].append({
                            "point_id": pid, "chunk_id": chunk["chunk_id"], "law_id": chunk["law_id"],
                            "domain": chunk["domain"], "article_number": chunk["article_number"],
                            "vector_dimension": len(confirmed[pid].vector), "full_payload_matches": True,
                            "text_sha256": hashlib.sha256(chunk_text(chunk).encode()).hexdigest(),
                        })
                self.stats["successful_batches"] += 1
                logger.info("Batch %d verified: %d chunks, %d upserts, %d existing.",
                            offset // self.batch_size + 1, len(batch), len(pending), len(batch) - len(pending))
            except Exception:
                self.stats["failed_batches"] += 1
                logger.error("Batch %d failed; embeddings remain cached for resume.", offset // self.batch_size + 1)
                raise
        self.stats["points_after"] = self._call("count points after import", lambda: self.manager.client.count(
            collection_name=COLLECTION, exact=True)).count
        self.stats["expected_points_after"] = self.stats["points_before"] + len(chunks) - self.stats["existing_input_points_before"]
        if self.stats["points_after"] != self.stats["expected_points_after"]:
            raise ImportDataError("Point count reconciliation failed; check concurrent writes/server state. Nothing was deleted.")
        if self.stats["verified_points"] != len(chunks):
            raise ImportDataError("Not all input chunks were verified in Qdrant.")
        return self.stats


@contextmanager
def locked_cache(path: Path, revision: str, inference_dtype: str = "float32"):
    path.parent.mkdir(parents=True, exist_ok=True)
    with portalocker.Lock(str(path) + ".lock", timeout=0):
        cache = EmbeddingCache(path, revision, inference_dtype)
        try:
            yield cache
        finally:
            cache.close()


def write_report(path: Path, summary: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    machine_path = path.with_suffix(".json")
    machine_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fields = ["total_chunks", "valid_chunks", "invalid_chunks", "duplicate_chunk_ids",
              "total_vectors_ready", "encoded_this_run", "cache_hits", "verified_points", "upserted_points",
              "skipped_existing_points", "successful_batches", "failed_batches", "retry_attempts",
              "points_before", "existing_input_points_before", "expected_points_after", "points_after"]
    table = "\n".join(f"| `{field}` | {summary.get(field, 'NOT_VERIFIED')} |" for field in fields)
    path.write_text(f"""# Task 6.2 — BGE-M3 embedding & Qdrant import

Status: **{summary['status']}**. UTC: {summary['finished_at_utc']}. Runtime: {summary['elapsed_seconds']} seconds.

## Results

| Metric | Value |
|---|---|
{table}

Source: `{summary.get('source', '')}`; SHA-256: `{summary.get('source_sha256', '')}`.
Model: `{MODEL_NAME}`, revision `{summary['model_revision']}`. Dimension 1024, normalized float32, COSINE.
Device `{summary['device']}`, batch size `{summary['batch_size']}`. Collection `{COLLECTION}`.
Inference dtype `{summary.get('inference_dtype', 'float32')}`; cached/uploaded vectors are always float32.
All {summary.get('verified_points', 0)} confirmed points were read back with full payload and vectors; details and random samples are in [{machine_path.name}]({machine_path.name}).
Error (if any): `{summary.get('error', 'none')}`.

## Implementation and resume

- Reuses Task 6.1 `QdrantVectorManager` and Settings; verifies existing collection and three index types without creating or changing schema.
- Embeds original `chunk_text` (or `text` if that is the source field), without prefixes, rewriting or silent sequence truncation. All source keys/nested metadata are retained exactly; no invented `text` alias.
- Batches are ordered by content length to reduce padding; source rows and their contents are never reordered on disk or modified.
- Point ID: UUIDv5 with URL namespace and `vietnamese-legal-rag:chunk:<chunk_id>`. Ordering/batch size does not affect IDs. Unrelated point-ID collisions stop import.
- SQLite embedding cache commits before upsert and verifies SHA-256, dimension, finite values and L2 norm. Cache key includes exact text, model revision and normalization; metadata changes still refresh payload.
- Upsert uses `wait=True`; only COMPLETED plus successful full read-back checkpoints a written batch. Resume rechecks server state rather than trusting stale upload markers. Retries only temporary transport/HTTP failures with bounded exponential backoff.
- Exact point counts: expected final = before + valid input - input IDs already present. Unrelated existing points are retained. A mismatch fails acceptance instead of deleting data.
- String article numbers retained: {summary.get('string_article_numbers', 0)}. The unchanged Integer index from Task 6.1 cannot numerically filter these annex labels; no conversion or schema migration was performed.
- Source files are never written. No collection/index/point deletion, BM25, hybrid search or reranker.

## Run

```bash
./backend/import_data.sh --device {summary['device']} --dtype {summary.get('inference_dtype', 'float32')} --batch-size {summary['batch_size']}
# Resume safely with the same command/cache, optionally changing batch size.
./backend/import_data.sh --help
```

The interpreter must have backend dependencies installed; `PYTHON_BIN` can select an existing environment. Model/cache downloads require network access unless `--local-files-only` is used with a complete model cache.
The fixed revision and official dense usage are documented in the [BGE-M3 model repository](https://huggingface.co/BAAI/bge-m3/tree/{summary['model_revision']}).
""", encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--cache", type=Path, default=ROOT / "backend/.import_cache/bge_m3.sqlite3")
    parser.add_argument("--model-cache")
    parser.add_argument("--revision", default=MODEL_REVISION)
    parser.add_argument("--device", default=settings.EMBEDDING_DEVICE)
    parser.add_argument("--dtype", choices=("float32", "float16"), default="float32",
                        help="Model inference precision; float16 reduces accelerator memory usage.")
    parser.add_argument("--batch-size", type=int, default=settings.EMBEDDING_BATCH_SIZE)
    parser.add_argument("--max-retries", type=int, default=3)
    parser.add_argument("--retry-delay", type=float, default=1)
    parser.add_argument("--local-files-only", action="store_true")
    parser.add_argument("--no-progress", action="store_true")
    parser.add_argument("--validate-only", action="store_true", help="Validate all source rows without model/server access.")
    parser.add_argument("--report", type=Path, default=ROOT / "docs/qdrant_import_report.md")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    started = time.monotonic()
    summary = {"status": "FAILED", "source": str(args.source), "model_revision": args.revision,
               "device": args.device, "batch_size": args.batch_size, "inference_dtype": args.dtype}
    importer = None
    protected = {path.resolve() for path in (
        args.source, SOURCE, ROOT / "backend/src/vectorize.py", ROOT / "backend/src/config.py",
        ROOT / ".env", ROOT / "backend/.env", ROOT / "database/docker-compose.yml", ROOT / "TODO.md",
    )}
    outputs = [args.cache.resolve(), args.report.resolve(), args.report.with_suffix(".json").resolve()]
    safe_outputs = not any(path in protected for path in outputs) and len(set(outputs)) == len(outputs)
    try:
        # Prevent generated artifacts from overwriting source or Task 6.1 files.
        if not safe_outputs:
            raise ImportDataError("Cache/report paths overlap source, Task 6.1 code or each other.")
        if settings.EMBEDDING_MODEL_NAME != MODEL_NAME:
            raise ImportDataError("EMBEDDING_MODEL_NAME must be BAAI/bge-m3 for Task 6.2.")
        if len(args.revision) != 40 or any(c not in "0123456789abcdef" for c in args.revision):
            raise ImportDataError("Use an immutable 40-character BAAI/bge-m3 commit revision.")
        chunks, validation = load_chunks(args.source)
        summary.update(validation)
        logger.info("Source: %d total, %d valid, %d invalid.", validation['total_chunks'], len(chunks), validation['invalid_chunks'])
        if args.validate_only:
            print(json.dumps(validation, ensure_ascii=False, indent=2))
            return 0 if validation["invalid_chunks"] == 0 else 1
        with locked_cache(args.cache, args.revision, args.dtype) as cache:
            with QdrantVectorManager(collection_name=COLLECTION) as manager:
                importer = LegalChunkImporter(manager, cache, batch_size=args.batch_size,
                    device=args.device, model_cache=args.model_cache, local_files_only=args.local_files_only,
                    max_retries=args.max_retries, retry_delay=args.retry_delay, progress=not args.no_progress)
                summary.update(importer.run(chunks, source_sha256=validation["source_sha256"], source=args.source))
                summary["corrupt_cache_entries"] = cache.corrupt_entries
        summary["status"] = "PASS"
    except (Exception, KeyboardInterrupt) as exc:
        # Exception strings from model/network libraries can contain URLs/tokens.
        summary["error"] = str(exc) if isinstance(exc, (ImportDataError, QdrantManagerError)) else type(exc).__name__
        logger.error("Import stopped: %s", summary["error"])
    finally:
        if importer is not None:
            summary.update(importer.stats)
        summary["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        summary["elapsed_seconds"] = round(time.monotonic() - started, 3)
        # Do not write even a failure report to protected/overlapping paths.
        if not args.validate_only and safe_outputs:
            write_report(args.report, summary)
    if summary["status"] == "PASS":
        logger.info("Import accepted: %d source points verified, %d actual collection points.",
                    summary["verified_points"], summary["points_after"])
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
