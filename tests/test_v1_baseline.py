"""Task 6.25: destructive cases are confined to TemporaryDirectory fixtures."""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "llm_finetuning_serving/tools/verify_v1_baseline.py"
spec = importlib.util.spec_from_file_location("task625_checker", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class BaselineFixtures(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.source = self.root / "data_pipeline/data/law_metadata.json"
        self.source.parent.mkdir(parents=True)
        self.source.write_text('{"fixture": "original"}\n')
        digest, size = checker.sha256_file(self.source)
        self.manifest = {
            "schema_version": checker.SCHEMA_VERSION,
            "git_commit": "a" * 40, "inventoried_at_utc": "2026-11-23T00:00:00+00:00",
            "policy": {
                "protected_roots": list(checker.PROTECTED_ROOTS),
                "protected_files": list(checker.PROTECTED_FILES),
                "excluded_prefixes": list(checker.EXCLUDED_PREFIXES),
                "v2_output_roots": list(checker.V2_OUTPUT_ROOTS),
            },
            "artifacts": [{"path": self.source.relative_to(self.root).as_posix(),
                           "sha256": digest, "size_bytes": size, "existence": "PRESENT",
                           "kind": "regular_file", "artifact_type": "fixture"}],
            "external_artifacts": [],
        }

    def verify(self, **kwargs):
        return checker.verify_baseline(self.root, self.manifest, **kwargs)

    def codes(self, report):
        return {r["code"] for r in report["violations"]}

    def test_valid_manifest_and_intact_file(self):
        checker.validate_manifest(self.manifest)
        result = self.verify()
        self.assertEqual(result["exit_code"], 0)
        self.assertTrue(result["overall_integrity_verified"])
        self.assertEqual(result["files_hashed"], 1)

    def test_same_length_content_change_detected(self):
        self.source.write_text('{"fixture": "modified"}\n')
        result = self.verify()
        self.assertIn("hash_mismatch", self.codes(result))
        self.assertEqual(result["exit_code"], 1)

    def test_size_change_detected(self):
        self.source.write_text("changed")
        self.assertIn("size_mismatch", self.codes(self.verify()))

    def test_deleted_file_detected(self):
        self.source.unlink()
        self.assertIn("missing_file", self.codes(self.verify()))

    def test_protected_file_replaced_by_symlink(self):
        target = self.root / "same-bytes.json"
        target.write_bytes(self.source.read_bytes())
        self.source.unlink()
        self.source.symlink_to(target)
        self.assertIn("unsafe_or_unreadable_file", self.codes(self.verify()))

    def test_parent_directory_symlink_detected(self):
        original = self.source.parent
        moved = self.root / "moved"
        original.rename(moved)
        original.symlink_to(moved, target_is_directory=True)
        self.assertEqual(self.verify()["exit_code"], 1)

    def test_external_directory_symlink_is_not_traversed(self):
        with tempfile.TemporaryDirectory() as external:
            moved = self.source.parent
            self.source.unlink()
            moved.rmdir()
            Path(external, "law_metadata.json").write_text("outside")
            moved.symlink_to(external, target_is_directory=True)
            self.assertEqual(self.verify()["exit_code"], 1)

    def test_output_equal_to_v1_blocked(self):
        result = self.verify(outputs=[str(self.source)])
        self.assertIn("unsafe_v2_output", self.codes(result))

    def test_output_containing_v1_blocked(self):
        self.assertEqual(self.verify(outputs=["data_pipeline/data"])["exit_code"], 1)

    def test_fresh_v2_output_allowed_without_creation(self):
        destination = "data_pipeline/data/v2/catalog.json"
        result = self.verify(outputs=[destination])
        self.assertEqual(result["exit_code"], 0)
        self.assertFalse((self.root / "data_pipeline/data/v2").exists())

    def test_absolute_fresh_v2_output_allowed(self):
        destination = self.root / "data_pipeline/data/v2/catalog.json"
        self.assertEqual(self.verify(outputs=[str(destination)])["exit_code"], 0)

    def test_traversal_and_lexical_aliases_blocked(self):
        for path in ["data_pipeline/data/v2/../law_metadata.json",
                     "data_pipeline/data/v2/../v2/fresh.json",
                     "data_pipeline/data/v2/./fresh.json",
                     "data_pipeline//data/v2/fresh.json",
                     "data_pipeline\\data\\v2\\fresh.json"]:
            with self.subTest(path=path):
                self.assertEqual(self.verify(outputs=[path])["exit_code"], 1)

    def test_output_symlink_to_protected_file_blocked(self):
        link = self.root / "data_pipeline/data/v2/alias.json"
        link.parent.mkdir()
        link.symlink_to(self.source)
        result = self.verify(outputs=[str(link)])
        self.assertEqual(result["exit_code"], 1)
        output_error = next(x for x in result["violations"] if x["code"] == "unsafe_v2_output")
        self.assertEqual(output_error["detail"], "output_symlink")

    def test_v2_symlink_detected_without_output_argument(self):
        link = self.root / "data_pipeline/data/v2/alias.json"
        link.parent.mkdir()
        link.symlink_to(self.source)
        self.assertIn("v2_symlink_forbidden", self.codes(self.verify()))

    def test_v2_directory_symlink_detected_without_output_argument(self):
        (self.source.parent / "v2").symlink_to(self.source.parent, target_is_directory=True)
        self.assertIn("unsafe_v2_namespace", self.codes(self.verify()))

    def test_output_parent_symlink_blocked_even_for_missing_leaf(self):
        link = self.root / "data_pipeline/data/v2"
        link.symlink_to(self.source.parent, target_is_directory=True)
        result = self.verify(outputs=["data_pipeline/data/v2/missing.json"])
        self.assertEqual(result["exit_code"], 1)

    def test_output_hardlink_to_v1_blocked(self):
        alias = self.root / "data_pipeline/data/v2/hardlink.json"
        alias.parent.mkdir()
        os.link(self.source, alias)
        result = self.verify(outputs=[str(alias)])
        output_error = next(x for x in result["violations"] if x["code"] == "unsafe_v2_output")
        self.assertEqual(output_error["detail"], "output_hardlink_to_v1")

    def test_v2_hardlink_detected_without_output_argument(self):
        alias = self.root / "data_pipeline/data/v2/hardlink.json"
        alias.parent.mkdir()
        os.link(self.source, alias)
        self.assertIn("v2_hardlink_to_v1", self.codes(self.verify()))

    def test_existing_v2_file_and_directory_blocked(self):
        folder = self.root / "data_pipeline/data/v2"
        folder.mkdir()
        file = folder / "already.json"
        file.write_text("fixture")
        for output in [folder, file]:
            with self.subTest(output=output):
                self.assertEqual(self.verify(outputs=[str(output)])["exit_code"], 1)

    def test_out_of_repository_output_blocked(self):
        self.assertEqual(self.verify(outputs=[str(self.root.parent / "outside.json")])["exit_code"], 1)

    def test_non_v2_namespace_blocked(self):
        self.assertEqual(self.verify(outputs=["outputs/new.json"])["exit_code"], 1)

    def test_new_protected_file_detected(self):
        (self.source.parent / "unrecorded.json").write_text("fixture")
        self.assertIn("unmanifested_protected_path", self.codes(self.verify()))

    def test_new_protected_directory_symlink_detected(self):
        (self.source.parent / "alias").symlink_to(self.source.parent, target_is_directory=True)
        self.assertIn("unmanifested_protected_path", self.codes(self.verify()))

    def test_legitimate_v2_files_do_not_redefine_v1(self):
        v2 = self.source.parent / "v2"
        v2.mkdir()
        (v2 / "new.json").write_text("fixture")
        self.assertEqual(self.verify()["artifact_count"], 1)
        self.assertTrue(self.verify()["local_integrity_verified"])

    def test_out_of_scope_and_unsafe_manifest_paths_blocked(self):
        for path in ["README.md", "../outside", "/tmp/outside", "data_pipeline/data/./law_metadata.json"]:
            with self.subTest(path=path):
                self.manifest["artifacts"][0]["path"] = path
                self.assertIn("manifest_invalid", self.codes(self.verify()))

    def test_duplicate_artifact_blocked(self):
        self.manifest["artifacts"].append(copy.deepcopy(self.manifest["artifacts"][0]))
        self.assertEqual(self.verify()["exit_code"], 1)

    def test_invalid_digest_or_size_blocked(self):
        for key, value in [("sha256", "bad"), ("size_bytes", True), ("size_bytes", -1)]:
            with self.subTest(key=key, value=value):
                manifest = copy.deepcopy(self.manifest)
                manifest["artifacts"][0][key] = value
                self.assertFalse(checker.verify_baseline(self.root, manifest)["schema_valid"])

    def test_manifest_cannot_relax_protection_policy(self):
        self.manifest["policy"]["protected_roots"] = []
        self.assertFalse(self.verify()["schema_valid"])

    def test_external_pending_never_claimed_preserved(self):
        self.manifest["external_artifacts"] = [{"artifact_id": "adapter",
            "status": "EXTERNAL_UNVERIFIED", "verified": False, "sha256": None}]
        result = self.verify()
        self.assertTrue(result["local_integrity_verified"])
        self.assertFalse(result["external_integrity_verified"])
        self.assertFalse(result["overall_integrity_verified"])
        self.assertEqual(result["external_artifacts_pending"], 1)
        self.assertEqual(self.verify(require_external=True)["exit_code"], 1)

    def test_external_verified_claim_without_evidence_rejected(self):
        self.manifest["external_artifacts"] = [{"artifact_id": "adapter",
            "status": "VERIFIED", "verified": True, "sha256": "a" * 64}]
        self.assertFalse(self.verify()["schema_valid"])

    def test_duplicate_json_keys_and_nan_rejected(self):
        for text in ['{"a": 1, "a": 2}', '{"a": NaN}']:
            with self.subTest(text=text):
                with self.assertRaises(checker.BaselineError):
                    checker.strict_json(text)

    def write_fixture_manifest(self):
        path = self.root / checker.DEFAULT_MANIFEST
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(self.manifest))
        return path

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), "--repo-root", str(self.root), *args],
                              capture_output=True, text=True, check=False)

    def test_cli_trusted_manifest_pin(self):
        path = self.write_fixture_manifest()
        pin = hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(self.cli("--manifest-sha256", pin).returncode, 0)
        self.assertNotEqual(self.cli("--manifest-sha256", "0" * 64).returncode, 0)

    def test_cli_errors_are_nonzero_without_traceback(self):
        self.write_fixture_manifest().write_text("not JSON")
        result = self.cli()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertFalse(json.loads(result.stdout)["overall_integrity_verified"])

    def test_checker_does_not_write_or_repair(self):
        self.write_fixture_manifest()
        def snapshot():
            return {p.relative_to(self.root).as_posix():
                    (p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
                    for p in self.root.rglob("*")}
        before = snapshot()
        self.assertEqual(self.cli("--output", "data_pipeline/data/v2/fresh.json").returncode, 0)
        self.assertEqual(before, snapshot())
        self.source.write_text("deliberately damaged fixture")
        damaged = snapshot()
        self.assertNotEqual(self.cli().returncode, 0)
        self.assertEqual(damaged, snapshot())


class RealBaselineReadOnly(unittest.TestCase):
    def test_real_baseline_preserved_and_repeatable(self):
        manifest_path = ROOT / checker.DEFAULT_MANIFEST
        manifest = checker.strict_json(manifest_path.read_text())
        before = {r["path"]: checker.sha256_file(ROOT / r["path"])
                  for r in manifest["artifacts"]}
        first = checker.verify_baseline(ROOT, manifest)
        second = checker.verify_baseline(ROOT, manifest)
        after = {r["path"]: checker.sha256_file(ROOT / r["path"])
                 for r in manifest["artifacts"]}
        self.assertEqual(first, second)
        self.assertTrue(first["local_integrity_verified"], first["violations"])
        self.assertFalse(first["external_integrity_verified"])
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
