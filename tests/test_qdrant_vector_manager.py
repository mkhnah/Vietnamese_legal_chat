"""Exercise the real SDK against a stateful HTTP server double; no local indexes are faked as integration."""

import copy
import json
import os

import httpx
import pytest
from qdrant_client import QdrantClient

from backend.src import vectorize
from backend.src.config import Settings
from backend.src.vectorize import (
    QdrantAuthenticationError,
    QdrantCompatibilityError,
    QdrantConfigurationError,
    QdrantConnectionError,
    QdrantOperationError,
    QdrantSchemaError,
    QdrantVectorManager,
)

COLLECTION = "legal_scoped_collection"
INDEXES = {"domain": "keyword", "law_id": "keyword", "article_number": "integer"}


def collection_info():
    return {
        "status": "green", "optimizer_status": "ok", "points_count": 7,
        "indexed_vectors_count": 0, "segments_count": 1,
        "config": {
            "params": {"vectors": {"size": 1024, "distance": "Cosine"}, "on_disk_payload": True},
            "hnsw_config": {"m": 16, "ef_construct": 100, "full_scan_threshold": 10000},
            "optimizer_config": {"deleted_threshold": 0.2, "vacuum_min_vector_number": 1000,
                                 "default_segment_number": 1, "flush_interval_sec": 5},
            "wal_config": {"wal_capacity_mb": 32, "wal_segments_ahead": 0},
        },
        "payload_schema": {},
    }


class StatefulQdrantHTTP:
    """Persist schema/point sentinels and reject any unexpected REST operation."""

    def __init__(self):
        self.info = None
        self.points = [{"id": 1, "payload": {"law_id": "untouched"}, "vector": [0.1]}]
        self.requests = []
        self.failure = None
        self.ignore_index_write = False
        self.creation_ack = True
        self.index_status = "completed"
        self.race = False

    def __call__(self, request):
        self.requests.append((request.method, request.url.path, request.content))
        if self.failure:
            return self.failure(request)
        path = request.url.path
        if request.method == "GET" and path == "/collections":
            result = {"collections": [{"name": COLLECTION}] if self.info is not None else []}
        elif request.method == "GET" and path == f"/collections/{COLLECTION}/exists":
            result = {"exists": self.info is not None}
        elif request.method == "GET" and path == f"/collections/{COLLECTION}":
            assert self.info is not None, "Read before collection exists"
            result = self.info
        elif request.method == "PUT" and path == f"/collections/{COLLECTION}":
            assert self.info is None, "Duplicate collection creation"
            body = json.loads(request.content)
            assert set(body) == {"vectors", "on_disk_payload"}
            assert body == {"vectors": {"size": 1024, "distance": "Cosine"}, "on_disk_payload": True}
            self.info = collection_info()
            self.info["points_count"] = 0
            self.info["config"]["params"] = copy.deepcopy(body)
            if self.race:
                return httpx.Response(409, json={"status": {"error": "Already exists"}})
            result = self.creation_ack
        elif request.method == "PUT" and path == f"/collections/{COLLECTION}/index":
            assert request.url.params["wait"] == "true"
            body = json.loads(request.content)
            field = body["field_name"]
            assert field not in self.info["payload_schema"], "Duplicate index creation"
            assert body["field_schema"] == INDEXES[field]
            if not self.ignore_index_write:
                self.info["payload_schema"][field] = {"data_type": body["field_schema"], "points": 0}
            result = {"operation_id": 0, "status": self.index_status}
        else:
            raise AssertionError(f"Unexpected or destructive operation: {request.method} {path}")
        return httpx.Response(200, json={"status": "ok", "time": 0.001, "result": result})

    @property
    def writes(self):
        return [item for item in self.requests if item[0] != "GET"]


@pytest.fixture
def setup_manager():
    server = StatefulQdrantHTTP()
    client = QdrantClient(url="http://qdrant.test:6333", transport=httpx.MockTransport(server))
    manager = QdrantVectorManager(client=client, collection_name=COLLECTION)
    yield manager, server
    client.close()


@pytest.fixture
def clean_env(monkeypatch):
    for key in list(os.environ):
        if key.startswith("QDRANT_"):
            monkeypatch.delenv(key)


def test_initialization_reuses_settings_and_owns_only_created_client(monkeypatch, clean_env):
    captured = {}
    sentinel = object()

    def make_client(**kwargs):
        captured.update(kwargs)
        return sentinel

    monkeypatch.setattr(vectorize, "QdrantClient", make_client)
    manager = QdrantVectorManager(config=Settings(_env_file=None, QDRANT_API_KEY="secret"))
    assert manager.collection_name == COLLECTION
    assert manager.client is sentinel
    assert captured == {"host": "localhost", "port": 6333, "grpc_port": 6334,
                        "prefer_grpc": False, "api_key": "secret", "timeout": 10}


def test_url_takes_precedence(monkeypatch, clean_env):
    captured = {}
    monkeypatch.setattr(vectorize, "QdrantClient", lambda **kw: captured.update(kw))
    QdrantVectorManager(config=Settings(_env_file=None, QDRANT_URL="https://qdrant.test:7443"))
    assert captured["url"] == "https://qdrant.test:7443"
    assert "host" not in captured and captured["port"] is None


def test_https_default_port_and_proxy_path(monkeypatch, clean_env):
    real_client = QdrantClient
    requests = []

    def handle(request):
        requests.append(str(request.url))
        return httpx.Response(200, json={"result": {"collections": []}, "status": "ok", "time": 0})

    monkeypatch.setattr(vectorize, "QdrantClient", lambda **kw: real_client(
        **kw, transport=httpx.MockTransport(handle)
    ))
    with QdrantVectorManager(config=Settings(_env_file=None, QDRANT_URL="https://qdrant.test/proxy")) as manager:
        assert manager.check_connection()
    assert requests == ["https://qdrant.test/proxy/collections"]


@pytest.mark.parametrize("url", ["wrong", "ftp://host", "http://host:abc", "http://host:0",
                                 "http://user:secret@host", "http://host?api-key=secret", "http://host#secret"])
def test_invalid_url_rejected_without_secrets(url, clean_env):
    with pytest.raises(QdrantConfigurationError) as exc:
        QdrantVectorManager(config=Settings(_env_file=None, QDRANT_URL=url))
    assert "secret" not in str(exc.value)


def test_settings_aliases_and_environment_precedence(monkeypatch, clean_env):
    assert Settings(_env_file=None).QDRANT_COLLECTION_NAME == COLLECTION
    monkeypatch.setenv("QDRANT_COLLECTION_NAME", "legacy")
    assert Settings(_env_file=None).QDRANT_COLLECTION_NAME == "legacy"
    monkeypatch.setenv("QDRANT_COLLECTION", COLLECTION)
    assert Settings(_env_file=None).QDRANT_COLLECTION_NAME == COLLECTION


def test_connection_is_read_only(setup_manager):
    manager, server = setup_manager
    assert manager.check_connection() is True
    assert server.info is None
    assert not server.writes


def test_creation_configuration_indexes_and_idempotence(setup_manager):
    manager, server = setup_manager
    before_points = copy.deepcopy(server.points)
    first = manager.ensure_collection()
    assert first["created"] is True
    assert first["indexes_created"] == list(INDEXES)
    assert first["vector_size"] == 1024
    assert first["distance"] == "Cosine"
    assert first["on_disk_payload"] is True
    assert first["payload_schema"] == INDEXES
    assert first["status"] == "green" and first["optimizer_ok"] is True
    assert len(server.writes) == 4
    first_state = copy.deepcopy(server.info)
    second = manager.ensure_collection()
    assert second == {**first, "created": False, "indexes_created": []}
    assert server.info == first_state
    assert len(server.writes) == 4
    assert server.points == before_points


def test_existing_points_indexes_and_extra_fields_preserved(setup_manager):
    manager, server = setup_manager
    server.info = collection_info()
    server.info["payload_schema"] = {
        "domain": {"data_type": "keyword", "points": 7},
        "unrelated": {"data_type": "bool", "points": 7},
    }
    before_points = copy.deepcopy(server.points)
    result = manager.ensure_collection()
    assert result["created"] is False
    assert result["indexes_created"] == ["law_id", "article_number"]
    assert result["points_count"] == 7
    assert result["payload_schema"]["unrelated"] == "bool"
    assert server.points == before_points
    assert len(server.writes) == 2


@pytest.mark.parametrize("change,match", [
    ({"vectors": {"size": 768, "distance": "Cosine"}}, "vector size"),
    ({"vectors": {"size": 1024, "distance": "Dot"}}, "distance"),
    ({"vectors": {"dense": {"size": 1024, "distance": "Cosine"}}}, "unnamed"),
    ({"on_disk_payload": False}, "on_disk_payload"),
    ({"sparse_vectors": {"text": {}}}, "sparse"),
])
def test_incompatible_vectors_never_mutate_collection(setup_manager, change, match):
    manager, server = setup_manager
    server.info = collection_info()
    server.info["config"]["params"].update(change)
    before = copy.deepcopy(server.info)
    with pytest.raises(QdrantSchemaError, match=match):
        manager.ensure_collection()
    assert server.info == before
    assert not server.writes


@pytest.mark.parametrize("field", list(INDEXES))
def test_wrong_index_schema_preflight_prevents_all_writes(setup_manager, field):
    manager, server = setup_manager
    server.info = collection_info()
    server.info["payload_schema"][field] = {"data_type": "text", "points": 0}
    with pytest.raises(QdrantSchemaError, match=field):
        manager.ensure_collection()
    assert not server.writes


def test_readonly_info_and_optional_indexed_vectors(setup_manager):
    manager, server = setup_manager
    server.info = collection_info()
    server.info.pop("indexed_vectors_count")
    result = manager.get_collection_info()
    assert result["collection_name"] == COLLECTION
    assert result["points_count"] == 7
    assert result["indexed_vectors_count"] is None
    assert not server.writes


@pytest.mark.parametrize("code,expected", [(401, QdrantAuthenticationError), (403, QdrantAuthenticationError),
                                        (422, QdrantCompatibilityError), (405, QdrantCompatibilityError),
                                        (404, QdrantOperationError), (500, QdrantOperationError)])
def test_http_errors_are_actionable_and_sanitized(setup_manager, code, expected):
    manager, server = setup_manager
    server.failure = lambda req: httpx.Response(code, content=b"secret-api-key")
    with pytest.raises(expected) as exc:
        manager.ensure_collection()
    assert str(code) in str(exc.value)
    assert "secret-api-key" not in str(exc.value)
    assert not server.writes


@pytest.mark.parametrize("error", [httpx.ConnectError, httpx.ConnectTimeout, httpx.ReadTimeout])
def test_transport_failures(setup_manager, error):
    manager, server = setup_manager

    def fail(request):
        raise error("private-url-and-secret", request=request)

    server.failure = fail
    with pytest.raises(QdrantConnectionError, match="Start Qdrant") as exc:
        manager.ensure_collection()
    assert "private-url" not in str(exc.value)
    assert not server.writes


def test_incompatible_api_response(setup_manager):
    manager, server = setup_manager
    server.failure = lambda req: httpx.Response(200, json={"result": "not-qdrant"})
    with pytest.raises(QdrantCompatibilityError):
        manager.ensure_collection()


def test_unsupported_sdk_interface_has_actionable_error():
    manager = QdrantVectorManager(client=object(), collection_name=COLLECTION)
    with pytest.raises(QdrantCompatibilityError, match="SDK interface"):
        manager.check_connection()


def test_silent_index_noop_does_not_report_success(setup_manager):
    manager, server = setup_manager
    server.ignore_index_write = True
    with pytest.raises(QdrantSchemaError, match="still missing"):
        manager.ensure_collection()


def test_false_creation_ack_does_not_report_success(setup_manager):
    manager, server = setup_manager
    server.creation_ack = False
    with pytest.raises(QdrantOperationError, match="not acknowledged"):
        manager.ensure_collection()
    assert not server.info["payload_schema"]


def test_uncompleted_index_does_not_report_success(setup_manager):
    manager, server = setup_manager
    server.index_status = "acknowledged"
    with pytest.raises(QdrantOperationError, match="not completed"):
        manager.ensure_collection()


def test_concurrent_creation_rechecks_schema(setup_manager):
    manager, server = setup_manager
    server.race = True
    result = manager.ensure_collection()
    assert result["created"] is False
    assert result["payload_schema"] == INDEXES


@pytest.mark.parametrize("status,optimizer", [("yellow", "ok"), ("red", "ok"),
                                           ("green", {"error": "optimizer failed"})])
def test_unhealthy_collection_not_reported_success(setup_manager, status, optimizer):
    manager, server = setup_manager
    server.info = collection_info()
    server.info["status"] = status
    server.info["optimizer_status"] = optimizer
    with pytest.raises(QdrantOperationError, match="not healthy"):
        manager.ensure_collection()


def test_injected_client_is_not_closed_by_manager(setup_manager):
    manager, _ = setup_manager
    manager.close()
    assert manager.check_connection() is True


def test_cli_readonly_and_failure_exit_code(setup_manager, monkeypatch, capsys, caplog):
    manager, server = setup_manager
    server.info = collection_info()
    monkeypatch.setattr(vectorize, "QdrantVectorManager", lambda **kw: manager)
    assert vectorize.main(["--collection", COLLECTION, "--info"]) == 0
    assert json.loads(capsys.readouterr().out)["points_count"] == 7
    assert not server.writes
    server.failure = lambda req: httpx.Response(401, content=b"private-key")
    assert vectorize.main([]) == 1
    assert capsys.readouterr().out == ""
    assert "QDRANT_API_KEY" in caplog.text
    assert "private-key" not in caplog.text


@pytest.mark.skipif(os.getenv("RUN_QDRANT_INTEGRATION") != "1", reason="Opt-in real Qdrant server required")
def test_real_qdrant_collection_and_indexes():
    """No point writes or deletes; retain the requested collection after this test."""
    config = Settings(
        QDRANT_URL=os.getenv("QDRANT_INTEGRATION_URL", "http://localhost:6333"),
    )
    with QdrantVectorManager(config=config, collection_name=COLLECTION) as manager:
        existing = manager.client.collection_exists(COLLECTION)
        before = manager.get_collection_info() if existing else None
        first = manager.ensure_collection()
        second = manager.ensure_collection()
        assert first["vector_size"] == 1024
        assert first["distance"] == "Cosine"
        assert first["on_disk_payload"] is True
        assert all(first["payload_schema"].get(field) == schema for field, schema in INDEXES.items())
        assert second == {**first, "created": False, "indexes_created": []}
        if before:
            assert first["points_count"] == before["points_count"]
        else:
            assert first["points_count"] == 0
        print(json.dumps({"before": before, "first": first, "second": second}))
