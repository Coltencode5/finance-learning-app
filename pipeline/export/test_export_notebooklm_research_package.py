#!/usr/bin/env python3
"""Tests for the NotebookLM research package exporter and its heuristics.

Run with:
    python -m unittest pipeline.export.test_export_notebooklm_research_package

Read-only against the real repository content; generated output goes to a
temporary directory.
"""
from __future__ import annotations

import builtins
import hashlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from export import notebooklm_heuristics as nh  # noqa: E402
from export import export_notebooklm_research_package as pkg  # noqa: E402


class TestHeuristics(unittest.TestCase):
    def test_keyword_prefix_and_whole_word(self):
        self.assertEqual(nh.keyword_hits("Banking and banks", ["bank"]), ["bank"])
        self.assertEqual(nh.keyword_hits("embankment", ["bank"]), [])
        self.assertEqual(nh.keyword_hits("the research report", ["repo$"]), [])
        self.assertEqual(nh.keyword_hits("repo financing", ["repo$"]), ["repo$"])

    def test_causal_signals(self):
        self.assertTrue(nh.causal_signals("When rates rise, bond prices fall."))
        self.assertTrue(nh.causal_signals("What drives the multiple (growth, margins)."))
        self.assertEqual(nh.causal_signals("Reputation-driven deal sourcing."), [])
        self.assertEqual(nh.causal_signals("Spreads widen in recessions."), [])

    def test_formula_signals(self):
        self.assertEqual(nh.formula_signals("EV = equity value + net debt"), ["="])
        self.assertEqual(nh.formula_signals("TopCo / MidCo / BidCo layering"), [])
        self.assertEqual(nh.formula_signals("Definition; 1× vs. multiple"), [])
        self.assertEqual(nh.formula_signals("Price × shares outstanding"), ["×"])

    def test_citations(self):
        text = "Bond math (Tuckman Ch. 14, Fabozzi Part 7) and REITs (Geltner et al. Ch. 5–7)."
        self.assertEqual(nh.extract_citations(text),
                         ["Tuckman Ch. 14", "Fabozzi Part 7", "Geltner et al. Ch. 5–7"])
        self.assertEqual(nh.citation_author("Geltner et al. Ch. 5–7"), "Geltner et al.")
        self.assertEqual(nh.extract_citations("Nothing cited (see Z2.3)."), [])

    def test_demote_headings_skips_code_fences(self):
        src = "# Title\ntext\n```\n# not a heading\n```\n## Sub"
        out = nh.demote_headings(src, 2)
        self.assertIn("### Title", out)
        self.assertIn("\n# not a heading\n", out)
        self.assertIn("#### Sub", out)

    def test_split_preamble_and_sections(self):
        doc = "# Map\nIntro line.\n## Sources mapped\n- Book A\n# PART 1 · Zone\n### Z1.1 · Node\nbody"
        pre = nh.split_preamble(doc)
        self.assertIn("Intro line.", pre)
        self.assertNotIn("PART 1", pre)
        secs = nh.extract_sections(pre, pkg.LEGACY_SOURCE_NOTES)
        self.assertEqual(secs, [("Sources mapped", "- Book A")])

    def test_parse_rationales_attributes_notes_to_targets(self):
        raw = "Z2.2 (pricing builds on discounting), ★ G90 DCF (the home — back-link)"
        out = nh.parse_rationales(raw, ["fixed-income.z2.2", "G90"], "fixed-income", {})
        self.assertIn("G90", out)
        self.assertTrue(out["G90"]["explained"])
        self.assertIn("prerequisite / foundation", nh.classify_rationale(out["G90"]["text"]))


class _OpenRecorder:
    def __init__(self):
        self.paths: list[str] = []

    def wrap(self, real):
        def opener(file, *args, **kwargs):
            self.paths.append(str(file))
            return real(file, *args, **kwargs)
        return opener


class TestPackage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rec = _OpenRecorder()
        with mock.patch.object(builtins, "open", cls.rec.wrap(builtins.open)), \
                mock.patch.object(io, "open", cls.rec.wrap(io.open)):
            cls.m = pkg.Model(ROOT)
            cls.files = pkg.build_files(cls.m)
        cls.sources = {k: v.decode("utf-8") for k, v in cls.files.items() if "/" not in k}

    def test_source_budget_and_required_files(self):
        self.assertLessEqual(len(self.sources), pkg.NOTEBOOKLM_SOURCE_BUDGET)
        for name in (pkg.F00, pkg.F01, pkg.F02, pkg.F30, pkg.F31, pkg.F38, pkg.F39, pkg.F40):
            self.assertIn(name, self.sources)
        self.assertTrue(all(k.endswith(".md") for k in self.sources))
        self.assertIn(pkg.META_MANIFEST, self.files)
        self.assertIn(pkg.META_GUIDE, self.files)

    def test_every_module_node_and_global_is_exported(self):
        for slug in self.m.slugs:
            body = self.sources[self.m.module_file[slug]]
            for n in self.m.nodes[slug]:
                self.assertIn(f"`{n['id']}` — ", body, n["id"])
        glossary = self.sources[pkg.F30]
        for g in self.m.c.globals:
            self.assertIn(f"### `{g['id']}` — ", glossary, g["id"])

    def test_node_text_is_verbatim(self):
        n = self.m.nodes["fixed-income"][0]
        body = self.sources[self.m.module_file["fixed-income"]]
        self.assertIn(n["quick_definition"], body)
        for bullet in n["explainer_covers"]:
            self.assertIn(bullet, body)

    def test_every_source_carries_the_label_legend(self):
        for name, text in self.sources.items():
            self.assertIn("Evidence labels used in this package", text, name)

    def test_inferred_files_carry_banner(self):
        for name in (pkg.F34, pkg.F35):
            self.assertIn("INFERRED — read before using", self.sources[name])

    def test_vision_and_absence_are_labeled(self):
        self.assertIn("AMBITION", self.sources[pkg.F00])
        self.assertIn("MISSING", self.sources[pkg.F39])
        self.assertIn("EXPERIMENTAL", self.sources[pkg.F32])

    def test_no_unfilled_placeholders(self):
        for name, text in self.sources.items():
            self.assertIsNone(re.search(r"\{\{[A-Z_]+\}\}", text), name)

    def test_no_absolute_paths_or_local_identifiers(self):
        for name, data in self.files.items():
            text = data.decode("utf-8")
            for bad in ("C:\\", "C:/", "/Users/", "/home/", "cfroo"):
                self.assertNotIn(bad, text, f"{bad!r} in {name}")

    def test_sources_within_notebooklm_word_cap(self):
        for name, text in self.sources.items():
            self.assertLess(len(text.split()), pkg.MAX_WORDS_PER_SOURCE, name)

    def test_never_opens_raw_extractions(self):
        leaked = [p for p in self.rec.paths if "raw_extractions" in p.replace("\\", "/")]
        self.assertEqual(leaked, [])

    def test_manifest_hashes_match(self):
        manifest = json.loads(self.files[pkg.META_MANIFEST])
        self.assertEqual(manifest["notebooklm_sources"], len(self.sources))
        for f in manifest["files"]:
            self.assertEqual(hashlib.sha256(self.files[f["path"]]).hexdigest(), f["sha256"])

    def test_generation_is_deterministic(self):
        again = pkg.build_files(pkg.Model(ROOT))
        self.assertEqual(sorted(again), sorted(self.files))
        for k in self.files:
            self.assertEqual(again[k], self.files[k], k)

    def test_check_detects_clean_and_stale(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "pkg"
            pkg.pfk.write_output(self.files, out)
            self.assertEqual(pkg.check_package(self.files, out), 0)
            target = out / pkg.F00
            target.write_bytes(self.files[pkg.F00].replace(b"\n", b"\r\n"))  # git autocrlf checkout
            self.assertEqual(pkg.check_package(self.files, out), 0)
            target.write_text(target.read_text(encoding="utf-8") + "\nedited\n", encoding="utf-8")
            self.assertEqual(pkg.check_package(self.files, out), 1)
            target.write_bytes(self.files[pkg.F00])
            (out / "stray.md").write_text("x", encoding="utf-8")
            self.assertEqual(pkg.check_package(self.files, out), 1)
        self.assertEqual(pkg.check_package(self.files, Path(tmp) / "absent"), 1)

    def test_refuses_to_write_into_canonical_trees(self):
        with mock.patch.object(pkg, "Model") as model:
            rc = pkg.main(["--output-dir", str(ROOT / "content" / "nlm")])
        self.assertEqual(rc, 2)
        model.assert_not_called()
        self.assertFalse((ROOT / "content" / "nlm").exists())


if __name__ == "__main__":
    unittest.main()
