#!/usr/bin/env python3
"""Read-only Task 6.25 baseline verifier and fresh-v2-output preflight.

No project imports, model loading, network calls, repairs, or file writes.
The guard is a preflight, not an OS write lock: a future writer must call it
immediately before writing and verify the baseline again afterwards.
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat

SCHEMA_VERSION = "legal-chat-v1-baseline-1"
DEFAULT_MANIFEST = "docs/task73_remediation/v1_baseline/baseline_manifest.json"
PROTECTED_ROOTS = (
    "data_pipeline/data", "llm_finetuning_serving/data_processing",
    "llm_finetuning_serving/finetune", "llm_finetuning_serving/serving",
    "tests/benchmarks", "docs", "notebooks", "outputs/task72",
    "backend/data", "backend/.import_cache",
)
PROTECTED_FILES = (
    "llm_finetuning_serving/requirements.txt", "backend/requirements.txt",
    "backend/import_data.py", "backend/import_data.sh", "backend/src/config.py",
    "backend/src/vectorize.py", "backend/src/search.py",
)
V2_OUTPUT_ROOTS = (
    "data_pipeline/data/v2", "llm_finetuning_serving/data_processing/v2",
    "tests/benchmarks/v2", "outputs/task73_remediation/v2",
    "docs/task73_remediation/v2",
)
EXCLUDED_PREFIXES = ("docs/task73_remediation", *V2_OUTPUT_ROOTS)
IGNORED_COMPONENTS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
HEX256 = re.compile(r"[0-9a-f]{64}\Z")


class BaselineError(ValueError):
    """An unsafe path, malformed manifest, or unstable read."""


def below(path: str, prefix: str) -> bool:
    return path == prefix or path.startswith(prefix + "/")


def safe_relative(value: str) -> str:
    if (not isinstance(value, str) or not value or "\\" in value
            or ":" in value or "\x00" in value):
        raise BaselineError("unsafe_relative_path")
    p = PurePosixPath(value)
    if (p.is_absolute() or any(x in {"", ".", ".."} for x in value.split("/"))
            or p.as_posix() != value):
        raise BaselineError("unsafe_relative_path")
    return value


def ignored(path: str) -> bool:
    p = PurePosixPath(path)
    return (any(x in IGNORED_COMPONENTS for x in p.parts)
            or p.name == ".DS_Store" or p.name.startswith(".env")
            or p.name.endswith(".env"))


def in_scope(path: str) -> bool:
    return (not ignored(path)
            and not any(below(path, p) for p in EXCLUDED_PREFIXES)
            and (path in PROTECTED_FILES or any(below(path, p) for p in PROTECTED_ROOTS)))


def checked_path(root: Path, relative: str) -> Path:
    """Reject symlink components *before* resolving or opening a protected file."""
    safe_relative(relative)
    current = root
    for part in PurePosixPath(relative).parts:
        current = current / part
        if current.is_symlink():
            raise BaselineError("protected_symlink")
    if not current.resolve().is_relative_to(root):
        raise BaselineError("protected_path_outside_repository")
    return current


def sha256_file(path: Path) -> tuple[str, int]:
    """Stream at 1 MiB; refuse symlinks/special files and detectable read races."""
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    descriptor = os.open(path, flags)
    with os.fdopen(descriptor, "rb") as stream:
        before = os.fstat(stream.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise BaselineError("not_regular_file")
        digest = hashlib.sha256()
        size = 0
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
            size += len(block)
        after = os.fstat(stream.fileno())
    current = path.lstat()
    signature = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
    if signature(before) != signature(after) or signature(after) != signature(current) or size != after.st_size:
        raise BaselineError("file_changed_during_hash")
    return digest.hexdigest(), size


def collect_paths(root: Path) -> list[str]:
    """Inventory ignored-by-Git files too; never traverse directory symlinks."""
    found = set()
    for prefix in PROTECTED_ROOTS:
        start = root / prefix
        # Checking ancestors avoids os.walk following a symlink supplied as top.
        try:
            checked_path(root, prefix)
        except BaselineError:
            found.add(prefix)
            continue
        if start.is_symlink() or (start.exists() and not start.is_dir()):
            found.add(prefix)
            continue
        if not start.exists():
            continue
        def walk_error(error):
            raise BaselineError("inventory_unreadable:" + prefix) from error
        for base, dirs, files in os.walk(start, followlinks=False, onerror=walk_error):
            keep = []
            for name in sorted(dirs):
                p = Path(base) / name
                relative = p.relative_to(root).as_posix()
                if not in_scope(relative):
                    continue
                if p.is_symlink():
                    found.add(relative)
                else:
                    keep.append(name)
            dirs[:] = keep
            for name in sorted(files):
                relative = (Path(base) / name).relative_to(root).as_posix()
                if in_scope(relative):
                    found.add(relative)
    for relative in PROTECTED_FILES:
        p = root / relative
        if p.exists() or p.is_symlink():
            found.add(relative)
    return sorted(found)


def strict_json(text: str):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise BaselineError("duplicate_json_key")
            result[key] = value
        return result
    def invalid_constant(value):
        raise BaselineError("nonfinite_json")
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid_constant)


def validate_manifest(manifest: dict) -> None:
    if not isinstance(manifest, dict) or manifest.get("schema_version") != SCHEMA_VERSION:
        raise BaselineError("invalid_manifest_schema")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", manifest.get("git_commit", "")):
        raise BaselineError("invalid_git_commit")
    if not isinstance(manifest.get("inventoried_at_utc"), str) or not manifest["inventoried_at_utc"]:
        raise BaselineError("missing_inventory_time")
    policy = manifest.get("policy", {})
    expected = {
        "protected_roots": list(PROTECTED_ROOTS), "protected_files": list(PROTECTED_FILES),
        "excluded_prefixes": list(EXCLUDED_PREFIXES), "v2_output_roots": list(V2_OUTPUT_ROOTS),
    }
    if policy != expected:
        raise BaselineError("manifest_policy_mismatch")
    rows = manifest.get("artifacts")
    if not isinstance(rows, list) or not rows:
        raise BaselineError("empty_or_invalid_artifacts")
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise BaselineError("invalid_artifact")
        relative = safe_relative(row.get("path"))
        if relative in seen or not in_scope(relative):
            raise BaselineError("duplicate_or_out_of_scope_artifact:" + relative)
        seen.add(relative)
        if (row.get("existence") != "PRESENT" or row.get("kind") != "regular_file"
                or not isinstance(row.get("artifact_type"), str) or not row["artifact_type"]
                or type(row.get("size_bytes")) is not int or row["size_bytes"] < 0
                or not isinstance(row.get("sha256"), str) or not HEX256.fullmatch(row["sha256"])):
            raise BaselineError("invalid_artifact_metadata:" + relative)
    external = manifest.get("external_artifacts")
    if not isinstance(external, list):
        raise BaselineError("invalid_external_artifacts")
    ids = set()
    for row in external:
        if (not isinstance(row, dict) or not isinstance(row.get("artifact_id"), str)
                or not row["artifact_id"] or row["artifact_id"] in ids
                or row.get("status") != "EXTERNAL_UNVERIFIED"
                or row.get("sha256") is not None or row.get("verified") is not False):
            raise BaselineError("unsupported_external_verification_claim")
        ids.add(row["artifact_id"])


def check_v2_output(root: Path, value: str, artifacts: list[dict]) -> str:
    """Allow fresh destinations only, under explicit v2 roots; perform no mkdir."""
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        raise BaselineError("unsafe_output_path")
    raw_parts = value.split("/")
    if any(x in {".", ".."} for x in raw_parts) or "" in raw_parts[1:]:
        raise BaselineError("output_traversal_or_alias")
    candidate = Path(value)
    if not candidate.is_absolute():
        safe_relative(value)
        candidate = root / candidate
    try:
        relative = candidate.relative_to(root).as_posix()
    except ValueError as exc:
        raise BaselineError("output_outside_repository") from exc
    safe_relative(relative)
    # Inspect every component even if the eventual resolved target is missing.
    current = root
    for part in PurePosixPath(relative).parts:
        current = current / part
        if current.is_symlink():
            raise BaselineError("output_symlink")
    resolved = candidate.resolve()
    if not resolved.is_relative_to(root):
        raise BaselineError("output_outside_repository")
    for row in artifacts:
        p = root / row["path"]
        if resolved == p or resolved in p.parents:
            raise BaselineError("output_overlaps_v1")
        if candidate.exists() and p.exists() and os.path.samefile(candidate, p):
            raise BaselineError("output_hardlink_to_v1")
    if not any(below(relative, prefix) for prefix in V2_OUTPUT_ROOTS):
        raise BaselineError("output_not_in_v2_namespace")
    # Reusing an existing directory can overwrite descendants: reject it too.
    if candidate.exists():
        raise BaselineError("output_already_exists")
    return relative


def v2_alias_violations(root: Path, rows: list[dict]) -> list[dict]:
    """Check existing v2 namespaces too, even when no --output was supplied.

    New v2 content is outside the frozen inventory, but must not alias v1.
    Inspect metadata only: never open an alias or traverse a symlink.
    """
    protected_inodes = set()
    for row in rows:
        try:
            info = checked_path(root, row["path"]).stat()
            if stat.S_ISREG(info.st_mode):
                protected_inodes.add((info.st_dev, info.st_ino))
        except (OSError, BaselineError, RuntimeError):
            continue  # The protected-file verification reports this violation.
    errors = []
    def inspect(path):
        relative = path.relative_to(root).as_posix()
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode):
            errors.append({"path": relative, "code": "v2_symlink_forbidden"})
        elif stat.S_ISREG(info.st_mode) and (info.st_dev, info.st_ino) in protected_inodes:
            errors.append({"path": relative, "code": "v2_hardlink_to_v1"})
    for prefix in V2_OUTPUT_ROOTS:
        start = root / prefix
        try:
            checked_path(root, prefix)
            if not start.exists():
                continue
            if not start.is_dir():
                errors.append({"path": prefix, "code": "v2_namespace_not_directory"})
                continue
            def walk_error(error):
                raise BaselineError("v2_inventory_unreadable:" + prefix) from error
            for base, dirs, files in os.walk(start, followlinks=False, onerror=walk_error):
                keep = []
                for name in sorted(dirs):
                    p = Path(base) / name
                    inspect(p)
                    if not p.is_symlink():
                        keep.append(name)
                dirs[:] = keep
                for name in sorted(files):
                    inspect(Path(base) / name)
        except (OSError, BaselineError, RuntimeError) as exc:
            errors.append({"path": prefix, "code": "unsafe_v2_namespace", "detail": str(exc)})
    return errors


def verify_baseline(root: Path, manifest: dict, outputs=(), require_external=False) -> dict:
    root = Path(root).resolve()
    errors = []
    try:
        validate_manifest(manifest)
    except (BaselineError, TypeError) as exc:
        return {"schema_valid": False, "local_integrity_verified": False,
                "external_integrity_verified": False, "overall_integrity_verified": False,
                "violations": [{"code": "manifest_invalid", "detail": str(exc)}], "exit_code": 1}
    rows = manifest["artifacts"]
    checked = 0
    for row in rows:
        relative = row["path"]
        try:
            path = checked_path(root, relative)
            digest, size = sha256_file(path)
            checked += 1
            if size != row["size_bytes"]:
                errors.append({"path": relative, "code": "size_mismatch"})
            if digest != row["sha256"]:
                errors.append({"path": relative, "code": "hash_mismatch"})
        except FileNotFoundError:
            errors.append({"path": relative, "code": "missing_file"})
        except (OSError, BaselineError, RuntimeError) as exc:
            errors.append({"path": relative, "code": "unsafe_or_unreadable_file", "detail": str(exc)})
    try:
        known = {row["path"] for row in rows}
        for extra in sorted(set(collect_paths(root)) - known):
            errors.append({"path": extra, "code": "unmanifested_protected_path"})
    except (OSError, BaselineError) as exc:
        errors.append({"code": "inventory_failed", "detail": str(exc)})
    errors.extend(v2_alias_violations(root, rows))
    output_results = []
    for value in outputs:
        try:
            output_results.append({"path": check_v2_output(root, value, rows), "safe": True})
        except (OSError, BaselineError, RuntimeError) as exc:
            errors.append({"path": value, "code": "unsafe_v2_output", "detail": str(exc)})
    local_ok = not errors
    pending = len(manifest["external_artifacts"])
    if require_external and pending:
        errors.append({"code": "external_artifacts_unverified", "count": pending})
    return {
        "schema_valid": True, "status": "VERIFIED" if local_ok and not pending else
        "LOCAL_VERIFIED_EXTERNAL_PENDING" if local_ok else "VIOLATIONS",
        "artifact_count": len(rows), "files_hashed": checked,
        "local_integrity_verified": local_ok, "external_integrity_verified": pending == 0,
        "overall_integrity_verified": local_ok and pending == 0,
        "external_artifacts_pending": pending, "checked_outputs": output_results,
        "violations": errors, "exit_code": 1 if errors else 0,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--manifest", default=DEFAULT_MANIFEST, help="Canonical repository-relative path")
    parser.add_argument("--manifest-sha256", help="Trusted, separately recorded manifest SHA-256")
    parser.add_argument("--output", action="append", default=[], help="Fresh v2 destination to preflight")
    parser.add_argument("--require-external", action="store_true", help="Fail while any external artifact is unverified")
    args = parser.parse_args(argv)
    try:
        root = args.repo_root.resolve(strict=True)
        path = checked_path(root, safe_relative(args.manifest))
        digest, _ = sha256_file(path)
        if args.manifest_sha256 is not None and digest != args.manifest_sha256:
            raise BaselineError("manifest_sha256_mismatch")
        manifest = strict_json(path.read_text(encoding="utf-8"))
        # Ensure the parsed bytes are still the independently pinned artifact.
        if sha256_file(path)[0] != digest:
            raise BaselineError("manifest_changed_during_read")
        report = verify_baseline(root, manifest, args.output, args.require_external)
        report["manifest_sha256"] = digest
    except (OSError, ValueError, TypeError, RuntimeError) as exc:
        report = {"local_integrity_verified": False, "overall_integrity_verified": False,
                  "violations": [{"code": "checker_error", "detail": str(exc)}], "exit_code": 1}
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))
    return report["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
