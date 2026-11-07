"""Unit fixtures stay in memory; opt-in integration uses only real source/cache."""

import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import httpx
import numpy as np
import pytest
from qdrant_client import models
from qdrant_client.http.exceptions import UnexpectedResponse

from backend import import_data as module
from backend.import_data import (
    COLLECTION, DIMENSION, MODEL_REVISION, EmbeddingCache, ImportDataError,
    LegalChunkImporter, chunk_text, load_chunks, point_id, to_point, validate_vectors,
)
from backend.src.vectorize import QdrantVectorManager, QdrantConnectionError, QdrantAuthenticationError
from tests.test_qdrant_vector_manager import collection_info


def chunk(index=1, **changes):
    return {"chunk_id": f"unit-chunk-{index}", "law_id": "UNIT-LAW", "law_name": "Unit fixture",
            "domain": "unit", "article_number": index, "chunk_text": f"Original text {index}",
            "chapter": None, "section": {"id": "I", "title": "Nested fixture"},
            "clause_number": 2, "point_label": "a", "status": "fixture", **changes}


def vector(text="fixture"):
    raw = np.zeros(DIMENSION, dtype=np.float32)
    raw[0] = 1
    raw[1 + int(hashlib.sha256(text.encode()).hexdigest()[:4], 16) % 1023] = 0.5
    return raw / np.linalg.norm(raw)


class Encoder:
    max_seq_length = 8192

    def __init__(self):
        self.inputs = []
        self.options = []

    def tokenizer(self, texts, **kwargs):
        return {"length": [len(text.split()) + 2 for text in texts]}

    def encode(self, texts, **kwargs):
        self.inputs.extend(texts)
        self.options.append(kwargs)
        return np.stack([vector(text) for text in texts])


class MemoryClient:
    def __init__(self):
        self.points = {}
        self.calls = 0
        self.failure_on_calls = set()
        self.failure = httpx.ConnectError("secret connection detail")
        self.ack = models.UpdateStatus.COMPLETED
        self.drop_write = False
        self.wrong_final_count = False
        self.count_calls = 0

    def get_collections(self):
        return models.CollectionsResponse(collections=[models.CollectionDescription(name=COLLECTION)])

    def get_collection(self, collection_name):
        assert collection_name == COLLECTION
        info = collection_info()
        info["points_count"] = len(self.points)
        info["payload_schema"] = {field: {"data_type": kind.value, "points": 0}
                                  for field, kind in QdrantVectorManager.PAYLOAD_INDEXES.items()}
        return models.CollectionInfo(**info)

    def retrieve(self, collection_name, ids, with_payload, with_vectors):
        assert collection_name == COLLECTION and with_payload and with_vectors
        return [models.Record(id=pid, **copy.deepcopy(self.points[pid])) for pid in ids if pid in self.points]

    def count(self, collection_name, exact):
        assert collection_name == COLLECTION and exact
        self.count_calls += 1
        return SimpleNamespace(count=len(self.points) + (10 if self.wrong_final_count and self.count_calls == 2 else 0))

    def upsert(self, collection_name, points, wait):
        assert collection_name == COLLECTION and wait is True
        self.calls += 1
        if self.calls in self.failure_on_calls:
            raise self.failure
        if not self.drop_write:
            for point in points:
                values = np.asarray(point.vector, dtype=np.float32)
                self.points[str(point.id)] = {"vector": (values / np.linalg.norm(values)).tolist(),
                                             "payload": copy.deepcopy(point.payload)}
        return models.UpdateResult(operation_id=self.calls, status=self.ack)


@pytest.fixture
def setup_importer(tmp_path):
    client, encoder = MemoryClient(), Encoder()
    cache = EmbeddingCache(tmp_path / "cache.sqlite3", MODEL_REVISION)
    manager = QdrantVectorManager(client=client, collection_name=COLLECTION)
    importer = LegalChunkImporter(manager, cache, batch_size=2, encoder_factory=lambda **kw: encoder,
                                 sleep=lambda _: None, progress=False)
    yield importer, client, encoder, cache
    cache.close()


def write_jsonl(path, rows):
    path.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n")
    return path


def test_load_valid_jsonl_without_changes(tmp_path):
    original = chunk(chunk_text="  Keep whitespace.\nOriginal legal text.  ")
    path = write_jsonl(tmp_path / "data.jsonl", [original, chunk(2, article_number="PL-I")])
    before = path.read_bytes()
    rows, stats = load_chunks(path)
    assert rows[0] == original and stats["valid_chunks"] == 2 and stats["invalid_chunks"] == 0
    assert stats["string_article_numbers"] == 1
    assert before == path.read_bytes()


def test_unicode_line_separator_inside_text_is_not_a_jsonl_record_boundary(tmp_path):
    row = chunk(chunk_text="Legal text\u2028same JSONL record")
    rows, stats = load_chunks(write_jsonl(tmp_path / "data.jsonl", [row]))
    assert rows == [row] and stats["total_chunks"] == stats["valid_chunks"] == 1


@pytest.mark.parametrize("field", ["chunk_id", "law_id", "law_name", "domain", "article_number", "chunk_text"])
def test_missing_fields(tmp_path, field):
    row = chunk()
    del row[field]
    rows, stats = load_chunks(write_jsonl(tmp_path / "data.jsonl", [row]))
    assert rows == [] and stats["invalid_chunks"] == 1


@pytest.mark.parametrize("text", ['broken', '[]', '', '{"chunk_id":"a","chunk_id":"b"}',
                                 '{"x":NaN}', '{"x":1e999}'])
def test_invalid_json_records(tmp_path, text):
    path = tmp_path / "data.jsonl"
    path.write_text(text + "\n")
    assert load_chunks(path)[1]["invalid_chunks"] == 1


def test_duplicate_ids_reject_every_occurrence(tmp_path):
    rows, stats = load_chunks(write_jsonl(tmp_path / "data.jsonl", [chunk(), chunk(), chunk(2)]))
    assert rows == [chunk(2)]
    assert stats["duplicate_chunk_ids"] == 1 and stats["invalid_chunks"] == 2


def test_text_alternative_and_ambiguous_content(tmp_path):
    row = chunk()
    row["text"] = row.pop("chunk_text")
    rows, _ = load_chunks(write_jsonl(tmp_path / "data.jsonl", [row]))
    assert chunk_text(rows[0]) == row["text"]
    assert load_chunks(write_jsonl(tmp_path / "bad.jsonl", [chunk(text="different")]))[1]["invalid_chunks"] == 1


@pytest.mark.parametrize("shape", [(1, 768), (2, 1024), (1024,)])
def test_embedding_dimensions(shape):
    with pytest.raises(ImportDataError, match="dimension"):
        validate_vectors(np.zeros(shape), 1)


@pytest.mark.parametrize("bad", [float('nan'), float('inf'), -float('inf')])
def test_embedding_nan_inf(bad):
    array = vector().reshape(1, -1)
    array[0, 1] = bad
    with pytest.raises(ImportDataError, match="NaN or Inf"):
        validate_vectors(array, 1)


def test_zero_and_non_normalized_vectors():
    for values in (np.zeros((1, 1024)), np.ones((1, 1024))):
        with pytest.raises(ImportDataError, match="L2"):
            validate_vectors(values, 1)


def test_point_stable_id_and_complete_payload():
    row = chunk(article_number="PL-III", extra={"hierarchy": [1, None, {"point": "đ"}]})
    point = to_point(row, vector())
    assert point.id == point_id(row["chunk_id"])
    assert point.id != point_id("other")
    assert point.payload == row
    assert len(point.vector) == 1024


def test_batch_upload_full_payload_reconciliation_and_rerun(setup_importer):
    importer, client, encoder, cache = setup_importer
    unrelated_id = point_id("unrelated")
    client.points[unrelated_id] = {"vector": vector().tolist(), "payload": {"chunk_id": "unrelated"}}
    sentinel = copy.deepcopy(client.points[unrelated_id])
    rows = [chunk(i) for i in range(1, 6)]
    result = importer.run(rows, source_sha256="fixture")
    assert result["encoded_this_run"] == result["verified_points"] == result["upserted_points"] == 5
    assert result["successful_batches"] == 3 and result["failed_batches"] == 0
    assert result["points_before"] == 1 and result["points_after"] == result["expected_points_after"] == 6
    assert encoder.inputs == [row["chunk_text"] for row in rows]
    assert all(option["normalize_embeddings"] and option["prompt"] == "" for option in encoder.options)
    assert client.points[unrelated_id] == sentinel
    repeated = LegalChunkImporter(importer.manager, cache, batch_size=3, progress=False,
                                  encoder_factory=lambda **kw: pytest.fail("Must reuse cache"))
    second = repeated.run(rows, source_sha256="fixture")
    assert second["encoded_this_run"] == second["upserted_points"] == 0
    assert second["cache_hits"] == second["skipped_existing_points"] == second["verified_points"] == 5
    assert second["points_after"] == 6 and client.calls == 3


def test_same_importer_instance_can_run_twice(setup_importer):
    importer, client, encoder, _ = setup_importer
    first = importer.run([chunk()], source_sha256="fixture")
    second = importer.run([chunk()], source_sha256="fixture")
    assert first["encoded_this_run"] == first["upserted_points"] == 1
    assert second["encoded_this_run"] == second["upserted_points"] == 0
    assert second["cache_hits"] == second["verified_points"] == 1
    assert len(encoder.inputs) == client.calls == 1


def test_cache_lock_prevents_concurrent_imports(tmp_path):
    path = tmp_path / "exclusive.sqlite3"
    with module.locked_cache(path, MODEL_REVISION):
        with pytest.raises(module.portalocker.LockException):
            with module.locked_cache(path, MODEL_REVISION):
                pytest.fail("Concurrent cache lock must not succeed")


def test_transient_retry(setup_importer):
    importer, client, _, _ = setup_importer
    client.failure_on_calls = {1}
    result = importer.run([chunk()], source_sha256="fixture")
    assert client.calls == 2 and result["retry_attempts"] == 1
    assert result["successful_batches"] == 1 and result["failed_batches"] == 0


def test_fp16_roundoff_normalized_before_cosine_upload(setup_importer):
    importer, client, encoder, cache = setup_importer
    original_encode = encoder.encode
    encoder.encode = lambda texts, **kw: original_encode(texts, **kw).astype(np.float16)
    result = importer.run([chunk()], source_sha256="fixture")
    assert result["verified_points"] == 1
    assert abs(float(np.linalg.norm(cache.get(cache.key(chunk())))) - 1) < 1e-6


def test_auth_failure_is_not_retried_or_checkpointed(setup_importer):
    importer, client, _, cache = setup_importer
    client.failure_on_calls = {1}
    client.failure = UnexpectedResponse(401, "Unauthorized", b"secret", httpx.Headers())
    with pytest.raises(QdrantAuthenticationError):
        importer.run([chunk()], source_sha256="fixture")
    assert client.calls == 1
    assert cache.connection.execute("SELECT count(*) FROM uploads").fetchone()[0] == 0


def test_resume_after_interrupted_upload_uses_saved_embeddings(setup_importer):
    importer, client, _, cache = setup_importer
    importer.max_retries = 0
    client.failure_on_calls = {2}
    rows = [chunk(i) for i in range(1, 5)]
    with pytest.raises(QdrantConnectionError):
        importer.run(rows, source_sha256="fixture")
    assert importer.stats["successful_batches"] == 1 and importer.stats["failed_batches"] == 1
    assert cache.connection.execute("SELECT count(*) FROM embeddings").fetchone()[0] == 4
    assert cache.connection.execute("SELECT count(*) FROM uploads").fetchone()[0] == 2
    client.failure_on_calls.clear()
    resumed = LegalChunkImporter(importer.manager, cache, batch_size=2, progress=False,
                                encoder_factory=lambda **kw: pytest.fail("No re-encoding on resume"))
    result = resumed.run(rows, source_sha256="fixture")
    assert result["encoded_this_run"] == 0 and result["cache_hits"] == 4
    assert result["upserted_points"] == 2 and result["points_after"] == result["verified_points"] == 4


def test_stale_checkpoint_does_not_hide_missing_server_points(setup_importer):
    importer, client, _, cache = setup_importer
    importer.run([chunk()], source_sha256="fixture")
    client.points.clear()  # In-memory test double only; no real delete endpoint.
    resumed = LegalChunkImporter(importer.manager, cache, progress=False,
                                encoder_factory=lambda **kw: pytest.fail("Must use saved embedding"))
    result = resumed.run([chunk()], source_sha256="fixture")
    assert result["upserted_points"] == result["verified_points"] == 1
    assert result["encoded_this_run"] == 0


def test_timeout_after_server_applies_upsert_remains_idempotent(setup_importer):
    importer, client, _, _ = setup_importer
    original_upsert = client.upsert
    attempts = []

    def ambiguous_upsert(**kwargs):
        result = original_upsert(**kwargs)
        attempts.append(1)
        if len(attempts) == 1:
            raise httpx.ReadTimeout("Unknown acknowledgement state")
        return result

    client.upsert = ambiguous_upsert
    result = importer.run([chunk()], source_sha256="fixture")
    assert len(client.points) == result["points_after"] == 1
    assert len(attempts) == 2 and result["retry_attempts"] == 1


@pytest.mark.parametrize("code", [429, 500, 502, 503, 504])
def test_temporary_http_failures_are_retried(setup_importer, code):
    importer, client, _, _ = setup_importer
    client.failure_on_calls = {1}
    client.failure = UnexpectedResponse(code, "Temporary failure", b"secret", httpx.Headers())
    result = importer.run([chunk()], source_sha256="fixture")
    assert result["retry_attempts"] == 1 and result["verified_points"] == 1


def test_unacknowledged_upsert_never_checkpointed(setup_importer):
    importer, client, _, cache = setup_importer
    client.ack = models.UpdateStatus.ACKNOWLEDGED
    with pytest.raises(ImportDataError, match="not acknowledged"):
        importer.run([chunk()], source_sha256="fixture")
    assert cache.connection.execute("SELECT count(*) FROM uploads").fetchone()[0] == 0
    assert importer.stats["successful_batches"] == 0


def test_readback_failure_never_checkpointed(setup_importer):
    importer, client, _, cache = setup_importer
    client.drop_write = True
    with pytest.raises(ImportDataError, match="Read-back"):
        importer.run([chunk()], source_sha256="fixture")
    assert cache.connection.execute("SELECT count(*) FROM uploads").fetchone()[0] == 0


def test_existing_id_collision_never_overwritten(setup_importer):
    importer, client, encoder, _ = setup_importer
    client.points[point_id(chunk()["chunk_id"])] = {"vector": vector().tolist(), "payload": {"chunk_id": "unrelated"}}
    before = copy.deepcopy(client.points)
    with pytest.raises(ImportDataError, match="collides"):
        importer.run([chunk()], source_sha256="fixture")
    assert before == client.points and client.calls == 0 and not encoder.inputs


def test_cache_corruption_is_detected_and_reencoded(setup_importer):
    importer, _, encoder, cache = setup_importer
    key = cache.key(chunk())
    cache.put(key, vector())
    with cache.connection:
        cache.connection.execute("UPDATE embeddings SET checksum='wrong' WHERE cache_key=?", (key,))
    result = importer.run([chunk()], source_sha256="fixture")
    assert cache.corrupt_entries == 1 and result["encoded_this_run"] == 1 and len(encoder.inputs) == 1


def test_metadata_change_reuses_embedding_but_updates_payload(setup_importer):
    importer, client, _, cache = setup_importer
    importer.run([chunk()], source_sha256="fixture")
    changed = chunk(chapter="Updated metadata")
    rerun = LegalChunkImporter(importer.manager, cache, progress=False,
                              encoder_factory=lambda **kw: pytest.fail("Text unchanged"))
    result = rerun.run([changed], source_sha256="fixture")
    assert result["encoded_this_run"] == 0 and result["upserted_points"] == 1
    assert client.points[point_id(changed["chunk_id"])]["payload"] == changed


def test_cache_key_depends_on_exact_text_and_revision(tmp_path):
    first = EmbeddingCache(tmp_path / "cache.sqlite3", MODEL_REVISION)
    second = EmbeddingCache(tmp_path / "cache.sqlite3", "f" * 40)
    try:
        assert first.key(chunk()) != first.key(chunk(chunk_text="Changed text"))
        assert first.key(chunk()) != second.key(chunk())
    finally:
        first.close()
        second.close()


def test_truncation_is_not_silent(setup_importer):
    importer, client, encoder, _ = setup_importer
    encoder.max_seq_length = 1
    with pytest.raises(ImportDataError, match="truncation"):
        importer.run([chunk()], source_sha256="fixture")
    assert client.calls == 0


def test_count_reconciliation_failure_is_visible(setup_importer):
    importer, client, _, _ = setup_importer
    client.wrong_final_count = True
    with pytest.raises(ImportDataError, match="reconciliation"):
        importer.run([chunk()], source_sha256="fixture")


def test_changed_source_stops_before_upload(setup_importer, tmp_path):
    importer, client, _, _ = setup_importer
    path = write_jsonl(tmp_path / "source.jsonl", [chunk()])
    with pytest.raises(ImportDataError, match="Source file changed"):
        importer.run([chunk()], source_sha256="wrong hash", source=path)
    assert client.calls == 0


def test_report_cannot_overwrite_source(tmp_path):
    path = write_jsonl(tmp_path / "source.jsonl", [chunk()])
    before = path.read_bytes()
    assert module.main(["--source", str(path), "--report", str(path), "--cache", str(tmp_path / "cache.sqlite3")]) == 1
    assert path.read_bytes() == before


def test_alternative_input_cannot_overwrite_default_source(tmp_path, monkeypatch):
    original = write_jsonl(tmp_path / "original.jsonl", [chunk()])
    alternative = write_jsonl(tmp_path / "alternative.jsonl", [chunk(2)])
    monkeypatch.setattr(module, "SOURCE", original)
    before = original.read_bytes()
    assert module.main(["--source", str(alternative), "--report", str(original)]) == 1
    assert original.read_bytes() == before


def test_shell_wrapper_runs_from_another_directory(tmp_path):
    path = write_jsonl(tmp_path / "source.jsonl", [chunk()])
    result = subprocess.run([str(module.ROOT / "backend/import_data.sh"),
                             "--source", str(path), "--validate-only"],
                            cwd=tmp_path, env={**os.environ, "PYTHON_BIN": sys.executable},
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["valid_chunks"] == 1


def test_python_script_runs_directly_from_another_directory(tmp_path):
    path = write_jsonl(tmp_path / "source.jsonl", [chunk()])
    result = subprocess.run([sys.executable, str(module.ROOT / "backend/import_data.py"),
                             "--source", str(path), "--validate-only"],
                            cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["valid_chunks"] == 1


@pytest.mark.skipif(os.getenv("RUN_QDRANT_IMPORT_INTEGRATION") != "1", reason="Requires completed real BGE-M3 import/cache")
def test_real_import_idempotent_full_source_roundtrip():
    rows, validation = load_chunks(module.SOURCE)
    assert validation["invalid_chunks"] == 0
    with module.locked_cache(module.ROOT / "backend/.import_cache/bge_m3.sqlite3", MODEL_REVISION,
                             os.getenv("QDRANT_IMPORT_DTYPE", "float32")) as cache:
        with QdrantVectorManager(collection_name=COLLECTION) as manager:
            importer = LegalChunkImporter(manager, cache, progress=False,
                encoder_factory=lambda **kw: pytest.fail("Real embeddings must already be cached"))
            result = importer.run(rows, source_sha256=validation["source_sha256"], source=module.SOURCE)
            assert result["encoded_this_run"] == result["upserted_points"] == result["failed_batches"] == 0
            assert result["verified_points"] == len(rows)
            assert result["points_after"] == result["points_before"] == result["expected_points_after"]
