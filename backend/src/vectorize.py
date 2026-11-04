"""Manage Task 6.1 collection schema without modifying any points.

Run from the repository root:
    python -m backend.src.vectorize --collection legal_scoped_collection
    python -m backend.src.vectorize --collection legal_scoped_collection --info
"""

import argparse
import json
import logging
import re
from typing import Any, Callable
from urllib.parse import urlsplit

import httpx
from pydantic import ValidationError
from qdrant_client import QdrantClient, models
from qdrant_client.http.exceptions import ResponseHandlingException, UnexpectedResponse

from backend.src.config import Settings, settings

logger = logging.getLogger(__name__)


class QdrantManagerError(RuntimeError):
    """Actionable, sanitized failure safe to display in the CLI."""


class QdrantConfigurationError(QdrantManagerError):
    pass


class QdrantConnectionError(QdrantManagerError):
    pass


class QdrantAuthenticationError(QdrantManagerError):
    pass


class QdrantCompatibilityError(QdrantManagerError):
    pass


class QdrantSchemaError(QdrantManagerError):
    pass


class QdrantOperationError(QdrantManagerError):
    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


def _value(value: Any) -> Any:
    return getattr(value, "value", value)


class QdrantVectorManager:
    """Synchronous REST client using the application's central Settings.

    Injected clients remain owned by the caller. Existing incompatible schemas
    require an explicit migration outside this module; no delete API is used.
    """

    VECTOR_SIZE = 1024
    DISTANCE = models.Distance.COSINE
    PAYLOAD_INDEXES = {
        "domain": models.PayloadSchemaType.KEYWORD,
        "law_id": models.PayloadSchemaType.KEYWORD,
        "article_number": models.PayloadSchemaType.INTEGER,
    }

    def __init__(
        self,
        client: QdrantClient | None = None,
        *,
        config: Settings | None = None,
        collection_name: str | None = None,
    ):
        config = config if config is not None else settings
        self.collection_name = (
            config.QDRANT_COLLECTION_NAME if collection_name is None else collection_name
        )
        if not re.fullmatch(r"[\w.-]+", self.collection_name, flags=re.ASCII):
            raise QdrantConfigurationError("Set a nonempty collection name using letters, digits, _, . or -.")
        self._owns_client = client is None
        if client is not None:
            self.client = client
            return
        connection = {"host": config.QDRANT_HOST, "port": config.QDRANT_PORT}
        if config.QDRANT_URL:
            try:
                url = urlsplit(config.QDRANT_URL)
                valid = (
                    url.scheme in ("http", "https") and url.hostname
                    and not url.username and not url.password
                    and not url.query and not url.fragment
                )
                port = url.port  # Also validates malformed/non-numeric ports.
                valid = valid and (port is None or 0 < port < 65536)
            except ValueError:
                valid = False
            if not valid:
                raise QdrantConfigurationError(
                    "Invalid QDRANT_URL: use http(s)://host:port without credentials, query or fragment."
                )
            # SDK 1.9 defaults to port 6333 even for HTTPS URLs without a port,
            # and needs an explicit prefix for reverse proxies with a path.
            connection = {
                "url": url._replace(path="").geturl(),
                "port": None,
                "prefix": url.path or None,
            }
        elif not config.QDRANT_HOST or not 0 < config.QDRANT_PORT < 65536:
            raise QdrantConfigurationError("Set QDRANT_HOST and a REST port between 1 and 65535.")
        self.client = self._call(
            "initialize client",
            lambda: QdrantClient(
                **connection,
                grpc_port=config.QDRANT_GRPC_PORT,
                prefer_grpc=False,
                api_key=config.QDRANT_API_KEY or None,
                timeout=config.QDRANT_TIMEOUT,
            ),
        )

    @staticmethod
    def _call(action: str, operation: Callable[[], Any]) -> Any:
        # Never echo response bodies, URL, API key or original exception strings.
        try:
            return operation()
        except UnexpectedResponse as exc:
            code = exc.status_code
            if code in (401, 403):
                raise QdrantAuthenticationError(
                    f"Cannot {action}: HTTP {code}. Check QDRANT_API_KEY and server access policy."
                ) from None
            if code in (405, 422):
                raise QdrantCompatibilityError(
                    f"Cannot {action}: HTTP {code}. Check qdrant-client/server API compatibility."
                ) from None
            raise QdrantOperationError(
                f"Cannot {action}: HTTP {code}. Check server availability, collection name and API compatibility.",
                status_code=code,
            ) from None
        except (ResponseHandlingException, httpx.HTTPError, ValidationError) as exc:
            source = exc.source if isinstance(exc, ResponseHandlingException) else exc
            if isinstance(source, httpx.TransportError):
                raise QdrantConnectionError(
                    f"Cannot {action}: transport failure. Start Qdrant; check URL, REST port, network and TLS."
                ) from None
            raise QdrantCompatibilityError(
                f"Cannot {action}: invalid API response. Check qdrant-client/server compatibility."
            ) from None
        except (TypeError, AttributeError, AssertionError) as exc:
            raise QdrantCompatibilityError(
                f"Cannot {action}: unsupported SDK interface ({type(exc).__name__}). Check qdrant-client version."
            ) from None
        except ValueError:
            raise QdrantConfigurationError(
                f"Cannot {action}: invalid configuration. Check Qdrant URL and connection settings."
            ) from None

    def check_connection(self) -> bool:
        response = self._call("connect to Qdrant", lambda: self.client.get_collections())
        if not isinstance(getattr(response, "collections", None), list):
            raise QdrantCompatibilityError("Invalid collections response; check SDK/server API compatibility.")
        return True

    def _read_collection(self) -> models.CollectionInfo:
        return self._call(
            "read collection", lambda: self.client.get_collection(collection_name=self.collection_name)
        )

    def _verify_vectors(self, info: models.CollectionInfo) -> None:
        params = info.config.params
        vectors = params.vectors
        problems = []
        if not isinstance(vectors, models.VectorParams):
            problems.append("expected a single unnamed dense vector")
        else:
            if vectors.size != self.VECTOR_SIZE:
                problems.append(f"vector size must be {self.VECTOR_SIZE}, got {vectors.size}")
            if vectors.distance != self.DISTANCE:
                problems.append("distance must be Cosine")
        if params.on_disk_payload is not True:
            problems.append("on_disk_payload must be true")
        if getattr(params, "sparse_vectors", None):
            problems.append("sparse vectors are outside the required schema")
        if getattr(info.config, "quantization_config", None) is not None:
            problems.append("quantization is outside the required schema")
        if problems:
            raise QdrantSchemaError(
                "Incompatible collection: " + "; ".join(problems)
                + ". Plan an explicit migration; this manager will not delete or recreate the collection."
            )

    def create_collection(self) -> bool:
        """Return True if created, False if an existing schema was verified."""
        exists = self._call(
            "check collection existence",
            lambda: self.client.collection_exists(collection_name=self.collection_name),
        )
        if not isinstance(exists, bool):
            raise QdrantCompatibilityError("Invalid collection existence response; check SDK/server API.")
        created = False
        if not exists:
            try:
                result = self._call(
                    "create collection",
                    lambda: self.client.create_collection(
                        collection_name=self.collection_name,
                        vectors_config=models.VectorParams(size=self.VECTOR_SIZE, distance=self.DISTANCE),
                        on_disk_payload=True,
                    ),
                )
                if result is not True:
                    raise QdrantOperationError("Collection creation was not acknowledged; inspect server state and retry.")
                created = True
            except QdrantOperationError as exc:
                # Another process may have created it after the existence check.
                if exc.status_code not in (400, 409) or not self._call(
                    "recheck collection existence",
                    lambda: self.client.collection_exists(collection_name=self.collection_name),
                ):
                    raise
        self._verify_vectors(self._read_collection())
        logger.info("Qdrant collection verified (created=%s)", created)
        return created

    def _verify_index_types(self, info: models.CollectionInfo, *, require_all: bool = False) -> None:
        for field, expected in self.PAYLOAD_INDEXES.items():
            actual = info.payload_schema.get(field)
            if actual is None:
                if require_all:
                    raise QdrantSchemaError(
                        f"Required payload index {field} is still missing. Inspect server index support and retry."
                    )
            elif actual.data_type != expected:
                raise QdrantSchemaError(
                    f"Payload index {field} must be {_value(expected)}. "
                    "Plan an explicit index migration; no existing index was deleted."
                )

    def create_payload_indexes(self) -> list[str]:
        """Preflight all types, then create only missing indexes, waiting for completion."""
        info = self._read_collection()
        self._verify_vectors(info)
        self._verify_index_types(info)
        created = []
        for field, schema in self.PAYLOAD_INDEXES.items():
            if field in info.payload_schema:
                continue
            result = self._call(
                f"create payload index {field}",
                lambda: self.client.create_payload_index(
                    collection_name=self.collection_name, field_name=field,
                    field_schema=schema, wait=True,
                ),
            )
            if getattr(result, "status", None) != models.UpdateStatus.COMPLETED:
                raise QdrantOperationError(f"Payload index {field} was not completed; inspect server state and retry.")
            created.append(field)
        self._verify_index_types(self._read_collection(), require_all=True)
        return created

    def get_collection_info(self) -> dict[str, Any]:
        """Read a JSON-safe snapshot; this method never changes schema or points."""
        return self._snapshot(self._read_collection())

    def _snapshot(self, info: models.CollectionInfo) -> dict[str, Any]:
        vectors = info.config.params.vectors
        unnamed = isinstance(vectors, models.VectorParams)
        return {
            "collection_name": self.collection_name,
            "vector_mode": "unnamed" if unnamed else "named_or_missing",
            "vector_size": vectors.size if unnamed else None,
            "distance": _value(vectors.distance) if unnamed else None,
            "on_disk_payload": info.config.params.on_disk_payload,
            "points_count": info.points_count,
            "indexed_vectors_count": getattr(info, "indexed_vectors_count", None),
            "payload_schema": {field: _value(index.data_type) for field, index in sorted(info.payload_schema.items())},
            "status": _value(info.status),
            "optimizer_ok": _value(info.optimizer_status) == "ok",
        }

    def ensure_collection(self) -> dict[str, Any]:
        self.check_connection()
        created = self.create_collection()
        indexes_created = self.create_payload_indexes()
        info = self._read_collection()
        self._verify_vectors(info)
        self._verify_index_types(info, require_all=True)
        snapshot = self._snapshot(info)
        if snapshot["status"] != "green" or not snapshot["optimizer_ok"]:
            raise QdrantOperationError(
                "Collection is not healthy (green with optimizer OK required). Inspect server status and retry."
            )
        return {"created": created, "indexes_created": indexes_created, **snapshot}

    def close(self) -> None:
        if self._owns_client:
            self._call("close client", lambda: self.client.close())

    def __enter__(self) -> "QdrantVectorManager":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create/verify Qdrant schema without modifying points.")
    parser.add_argument("--collection", help="Override the collection selected by central settings.")
    parser.add_argument("--info", action="store_true", help="Read collection information without creating anything.")
    args = parser.parse_args(argv)
    try:
        with QdrantVectorManager(collection_name=args.collection) as manager:
            result = manager.get_collection_info() if args.info else manager.ensure_collection()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except QdrantManagerError as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
