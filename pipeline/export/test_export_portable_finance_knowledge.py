#!/usr/bin/env python3
"""Tests for the portable finance knowledge exporter.

Run with:
    python -m unittest pipeline.export.test_export_portable_finance_knowledge

These tests are read-only against the real repository content (they never
write into content/, graph/, research_dossiers/, or docs/) except where a
test explicitly builds an isolated synthetic repo under a tempdir to probe
malformed/missing-input handling.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from export.export_portable_finance_knowledge import (  # noqa: E402
    Corpus,
    FilteredView,
    LoadError,
    build_manifest,
    check_output,
    generate_output_files,
    get_git_sha,
    sha256_bytes,
    COVERAGE_CATEGORIES,
)


def _make_minimal_repo(base: Path, *, valid: bool = True) -> Path:
    """Build a tiny synthetic repo tree with just enough structure to
    exercise the loader in isolation from the real corpus."""
    root = base / "repo"
    (root / "content/glossary").mkdir(parents=True)
    (root / "content/modules/test-module/zones").mkdir(parents=True)
    (root / "content/lessons").mkdir(parents=True)
    (root / "content/assessments").mkdir(parents=True)
    (root / "content/paths").mkdir(parents=True)
    (root / "graph").mkdir(parents=True)
    (root / "docs/decisions").mkdir(parents=True)

    globals_doc = [{
        "id": "G1", "term": "Test Concept", "aliases": [], "quick_definition": "A test concept.",
        "home_module": "test-module", "home_zone": "Z1.1", "contributed_by": "test-module",
        "category": "Test", "appears_in": ["Z1"], "disambiguate_with": [], "status": "mapped",
    }]
    if not valid:
        # Malformed: missing required 'term' field.
        globals_doc = [{"id": "G1"}]
    (root / "content/glossary/globals.json").write_text(json.dumps(globals_doc), encoding="utf-8")

    module_doc = {
        "slug": "test-module", "title": "Test Module", "kind": "role", "build_order": 1,
        "zones": [{"zone": z, "title": f"Zone {z}"} for z in range(1, 6)],
        "sources": [], "derived": {"globals_contributed": 1, "global_range": "G1-G1",
                                    "zone_node_count": 1, "globals_reused": [], "gap_count": 0},
        "status": "mapped", "visibility": "active",
    }
    (root / "content/modules/test-module/module.json").write_text(json.dumps(module_doc), encoding="utf-8")

    node_doc = [{
        "id": "test-module.z1.1", "local_id": "Z1.1", "module": "test-module", "zone": 1, "ordinal": 1,
        "title": "Test Node", "tag": "global", "global_id": "G1", "quick_definition": "A test node.",
        "explainer_covers": ["Covers one thing."], "connects_to": [], "gaps": [], "source_refs": [],
        "status": "mapped",
    }]
    (root / "content/modules/test-module/zones/z1.json").write_text(json.dumps(node_doc), encoding="utf-8")

    (root / "graph/graph.json").write_text(json.dumps({"generated_by": "test", "edge_count": 0, "edges": []}), encoding="utf-8")

    return root


class TestCorpusLoading(unittest.TestCase):
    def test_malformed_required_canonical_input_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = _make_minimal_repo(Path(tmp), valid=False)
            with self.assertRaises(LoadError):
                Corpus(root)

    def test_missing_optional_source_artifacts_is_a_warning_not_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = _make_minimal_repo(Path(tmp), valid=True)
            corpus = Corpus(root)  # no research_dossiers/ dir at all
            self.assertEqual(len(corpus.dossiers), 0)
            self.assertEqual(len(corpus.sources), 0)
            self.assertTrue(any("research_dossiers" in w for w in corpus.warnings))

    def test_minimal_repo_loads_expected_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = _make_minimal_repo(Path(tmp), valid=True)
            corpus = Corpus(root)
            self.assertEqual(len(corpus.globals), 1)
            self.assertEqual(len(corpus.nodes), 1)
            self.assertEqual(len(corpus.modules), 1)


class TestRealCorpus(unittest.TestCase):
    """Exercised against the actual repository content (read-only)."""

    @classmethod
    def setUpClass(cls):
        cls.corpus = Corpus(ROOT)

    def test_source_coverage_values_are_valid_categories(self):
        for sid, rec in self.corpus.sources.items():
            self.assertIn(rec.coverage, COVERAGE_CATEGORIES, f"{sid} has invalid coverage {rec.coverage!r}")

    def test_reference_resolution_globals_and_nodes(self):
        gid_set = {g["id"] for g in self.corpus.globals}
        nid_set = {n["id"] for n in self.corpus.nodes}
        dangling = []
        for n in self.corpus.nodes:
            for c in n.get("connects_to", []):
                ref = c["ref"]
                if ref.startswith("G"):
                    if ref not in gid_set:
                        dangling.append((n["id"], ref))
                elif ref not in nid_set:
                    dangling.append((n["id"], ref))
        self.assertEqual(dangling, [], f"dangling references found: {dangling[:10]}")

    def test_module_filtering_excludes_unrelated_modules(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        self.assertEqual(filtered.modules, ["fixed-income"])
        for n in filtered.nodes:
            self.assertEqual(n["module"], "fixed-income")
        # A module with no direct relationship to fixed-income's node set should
        # not have its full node set silently included.
        self.assertNotIn("private-equity", filtered.module_set)

    def test_unknown_module_filter_raises(self):
        with self.assertRaises(LoadError):
            FilteredView(self.corpus, ["not-a-real-module"])

    def test_knowledge_records_have_unique_ids(self):
        from export.export_portable_finance_knowledge import build_knowledge_records
        filtered = FilteredView(self.corpus, None)
        records = build_knowledge_records(self.corpus, filtered)
        ids = [r["record_id"] for r in records]
        self.assertEqual(len(ids), len(set(ids)), "duplicate record_id values found")

    def test_deterministic_generation_is_byte_identical(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        sha = get_git_sha(ROOT)
        files_a = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        files_b = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        self.assertEqual(set(files_a), set(files_b))
        for relpath in files_a:
            self.assertEqual(files_a[relpath], files_b[relpath], f"non-deterministic output for {relpath}")

    def test_no_absolute_paths_in_generated_output(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        sha = get_git_sha(ROOT)
        files = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        root_str = str(ROOT)
        needle_variants = [root_str, root_str.replace("\\", "/"), str(ROOT.drive) + "\\Users"]
        offenders = []
        for relpath, data in files.items():
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                continue
            for needle in needle_variants:
                if needle and needle in text:
                    offenders.append(relpath)
                    break
        self.assertEqual(offenders, [], f"absolute paths leaked into: {offenders}")

    def test_generated_json_and_jsonl_are_valid(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        sha = get_git_sha(ROOT)
        files = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        for relpath, data in files.items():
            if relpath.endswith(".json"):
                json.loads(data.decode("utf-8"))
            elif relpath.endswith(".jsonl"):
                for line in data.decode("utf-8").splitlines():
                    if line.strip():
                        json.loads(line)

    def test_manifest_hash_integrity(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        sha = get_git_sha(ROOT)
        files = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        manifest = json.loads(files["manifest.json"].decode("utf-8"))
        for relpath, expected_hash in manifest["generated_file_hashes"].items():
            self.assertIn(relpath, files)
            self.assertEqual(sha256_bytes(files[relpath]), expected_hash, f"hash mismatch for {relpath}")

    def test_check_output_detects_staleness_and_clean_state(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        sha = get_git_sha(ROOT)
        files = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "pkg"
            out_dir.mkdir()
            for relpath, data in files.items():
                dest = out_dir / relpath
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)

            self.assertEqual(check_output(files, out_dir), 0)

            # Mutate one file -> should be detected as stale.
            any_relpath = next(iter(files))
            (out_dir / any_relpath).write_bytes(b"tampered")
            self.assertEqual(check_output(files, out_dir), 1)

    def test_check_output_missing_directory_is_stale(self):
        filtered = FilteredView(self.corpus, ["fixed-income"])
        sha = get_git_sha(ROOT)
        files = generate_output_files(self.corpus, filtered, sha, ["fixed-income"], "test-command")
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "does-not-exist"
            self.assertEqual(check_output(files, out_dir), 1)


if __name__ == "__main__":
    unittest.main()
