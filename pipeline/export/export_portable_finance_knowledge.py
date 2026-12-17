#!/usr/bin/env python3
"""Deterministic, read-only export of the finance knowledge corpus into a
portable, context-window-aware research package.

    python3 pipeline/export/export_portable_finance_knowledge.py
    python3 pipeline/export/export_portable_finance_knowledge.py --check
    python3 pipeline/export/export_portable_finance_knowledge.py \
        --modules macro-economics,fixed-income,sector-energy \
        --output-dir reports/portable_finance_knowledge/macro_markets_subset

This tool NEVER writes to content/, graph/, research_dossiers/, docs/, or any
other canonical/source location. It only reads those trees and writes new
files under an output directory (default: reports/portable_finance_knowledge/).

No network calls. No LLM calls. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

# ---------------------------------------------------------------------------
# Repo root / paths
# ---------------------------------------------------------------------------

THIS_FILE = Path(__file__).resolve()
REPO_ROOT = THIS_FILE.parents[2]  # pipeline/export/<this file> -> repo root

SCHEMA_VERSION = "1.0.0"
DEFAULT_OUTPUT_DIR = "reports/portable_finance_knowledge"


def rp(path: Path) -> str:
    """Repo-relative POSIX-style path string. Never emits an absolute path."""
    try:
        rel = path.resolve().relative_to(REPO_ROOT)
    except ValueError:
        # Should not happen for anything we read, but never leak an absolute
        # path into generated output if it does.
        return path.name
    return str(rel).replace("\\", "/")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def slugify(text: str, maxlen: int = 60) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    text = re.sub(r"-{2,}", "-", text)
    if len(text) > maxlen:
        text = text[:maxlen].rstrip("-")
    return text or "source"


def norm_title_key(title: str) -> str:
    """Normalized key used to merge the same source cited from multiple
    dossiers (e.g. a book referenced by both an IT and a Consumer
    Discretionary sector dossier)."""
    t = unicodedata.normalize("NFKD", title.lower())
    t = re.sub(r"[^a-z0-9]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def get_git_sha(root: Path) -> str:
    try:
        out = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(root),
            capture_output=True,
            text=True,
            timeout=10,
        )
        if out.returncode == 0:
            return out.stdout.strip()
    except Exception:
        pass
    return "unknown"


def approx_tokens(char_count: int) -> int:
    return max(0, char_count // 4)


# ---------------------------------------------------------------------------
# Canonical corpus loading (read-only)
# ---------------------------------------------------------------------------

class LoadError(Exception):
    """Raised when a required canonical input is missing or malformed."""


class Corpus:
    def __init__(self, root: Path):
        self.root = root
        self.warnings: list[str] = []
        self.errors: list[str] = []

        self.globals: list[dict] = []
        self.globals_by_id: dict[str, dict] = {}

        self.modules: dict[str, dict] = {}           # slug -> module.json
        self.module_order: list[str] = []             # sorted by build_order

        self.nodes: list[dict] = []
        self.nodes_by_id: dict[str, dict] = {}
        self.nodes_by_module: dict[str, list[dict]] = defaultdict(list)

        self.lessons: list[dict] = []
        self.lessons_by_id: dict[str, dict] = {}
        self.assessments: dict[str, dict] = {}         # lesson_id -> items doc
        self.paths: list[dict] = []

        self.edges: list[dict] = []
        self.inbound: dict[str, list[dict]] = {}
        self.outbound: dict[str, list[dict]] = {}
        self.by_module_edges: dict[str, list[dict]] = {}
        self.module_dependencies: dict = {}
        self.most_referenced_globals: dict = {}
        self.orphan_low_reference: dict = {}
        self.prerequisites: dict = {}
        self.cross_module_edges: dict = {}

        self.docs: dict[str, str] = {}                 # doc key -> raw text

        self.dossiers: dict[str, "Dossier"] = {}        # module slug -> Dossier
        self.sources: dict[str, "SourceRecord"] = {}     # source_id -> SourceRecord

        self.canonical_hashes: dict[str, str] = {}
        self.optional_hashes: dict[str, str] = {}

        self._load_globals()
        self._load_modules_and_nodes()
        self._load_lessons_paths_assessments()
        self._load_graph()
        self._load_docs()
        self._load_dossiers()
        self._build_source_catalog()

    # -- required canonical inputs -----------------------------------------

    def _load_globals(self):
        p = self.root / "content/glossary/globals.json"
        if not p.exists():
            raise LoadError(f"required canonical input missing: {rp(p)}")
        try:
            raw = p.read_text(encoding="utf-8")
            data = json.loads(raw)
        except Exception as e:
            raise LoadError(f"malformed canonical input {rp(p)}: {e}")
        if not isinstance(data, list):
            raise LoadError(f"malformed canonical input {rp(p)}: expected a list")
        for g in data:
            if "id" not in g or "term" not in g:
                raise LoadError(f"malformed global record in {rp(p)}: missing id/term")
        self.canonical_hashes[rp(p)] = sha256_text(raw)
        self.globals = sorted(data, key=lambda g: int(g["id"][1:]))
        self.globals_by_id = {g["id"]: g for g in self.globals}

    def _load_modules_and_nodes(self):
        mdir = self.root / "content/modules"
        if not mdir.is_dir():
            raise LoadError(f"required canonical directory missing: {rp(mdir)}")
        module_dirs = sorted(p for p in mdir.iterdir() if p.is_dir())
        if not module_dirs:
            raise LoadError(f"no modules found under {rp(mdir)}")
        for moddir in module_dirs:
            mpath = moddir / "module.json"
            if not mpath.exists():
                self.warnings.append(f"module directory {rp(moddir)} has no module.json — skipped")
                continue
            raw = mpath.read_text(encoding="utf-8")
            try:
                mod = json.loads(raw)
            except Exception as e:
                raise LoadError(f"malformed module.json at {rp(mpath)}: {e}")
            for f in ("slug", "title", "kind", "build_order", "zones"):
                if f not in mod:
                    raise LoadError(f"malformed module.json at {rp(mpath)}: missing '{f}'")
            self.canonical_hashes[rp(mpath)] = sha256_text(raw)
            slug = mod["slug"]
            self.modules[slug] = mod
            zdir = moddir / "zones"
            if zdir.is_dir():
                for zfile in sorted(zdir.glob("z*.json")):
                    zraw = zfile.read_text(encoding="utf-8")
                    try:
                        znodes = json.loads(zraw)
                    except Exception as e:
                        raise LoadError(f"malformed zone file {rp(zfile)}: {e}")
                    self.canonical_hashes[rp(zfile)] = sha256_text(zraw)
                    for n in znodes:
                        for f in ("id", "module", "zone", "ordinal", "title"):
                            if f not in n:
                                raise LoadError(f"malformed node in {rp(zfile)}: missing '{f}'")
                        self.nodes.append(n)
                        self.nodes_by_id[n["id"]] = n
                        self.nodes_by_module[n["module"]].append(n)
            else:
                self.warnings.append(f"module {slug} has no zones/ directory")
        self.module_order = sorted(self.modules, key=lambda s: self.modules[s].get("build_order", 10 ** 6))
        for slug in self.nodes_by_module:
            self.nodes_by_module[slug].sort(key=lambda n: (n.get("zone", 0), n.get("ordinal", 0)))

    def _load_lessons_paths_assessments(self):
        ldir = self.root / "content/lessons"
        if ldir.is_dir():
            for lf in sorted(ldir.glob("*.json")):
                raw = lf.read_text(encoding="utf-8")
                try:
                    lesson = json.loads(raw)
                except Exception as e:
                    raise LoadError(f"malformed lesson file {rp(lf)}: {e}")
                self.canonical_hashes[rp(lf)] = sha256_text(raw)
                self.lessons.append(lesson)
                self.lessons_by_id[lesson["id"]] = lesson
        else:
            self.warnings.append("content/lessons/ absent — no lesson layer present")

        adir = self.root / "content/assessments"
        if adir.is_dir():
            for af in sorted(adir.glob("*.items.json")):
                raw = af.read_text(encoding="utf-8")
                try:
                    doc = json.loads(raw)
                except Exception as e:
                    raise LoadError(f"malformed assessment file {rp(af)}: {e}")
                self.canonical_hashes[rp(af)] = sha256_text(raw)
                lid = doc.get("lesson")
                if lid:
                    self.assessments[lid] = doc
        else:
            self.warnings.append("content/assessments/ absent — no assessment layer present")

        pdir = self.root / "content/paths"
        if pdir.is_dir():
            for pf in sorted(pdir.glob("*.json")):
                raw = pf.read_text(encoding="utf-8")
                try:
                    path_doc = json.loads(raw)
                except Exception as e:
                    raise LoadError(f"malformed path file {rp(pf)}: {e}")
                self.canonical_hashes[rp(pf)] = sha256_text(raw)
                self.paths.append(path_doc)
        else:
            self.warnings.append("content/paths/ absent — no learning-path layer present")

    def _load_graph(self):
        gdir = self.root / "graph"
        if not gdir.is_dir():
            raise LoadError(f"required canonical directory missing: {rp(gdir)}")

        gpath = gdir / "graph.json"
        if not gpath.exists():
            raise LoadError(f"required canonical input missing: {rp(gpath)}")
        raw = gpath.read_text(encoding="utf-8")
        try:
            gdata = json.loads(raw)
        except Exception as e:
            raise LoadError(f"malformed {rp(gpath)}: {e}")
        self.canonical_hashes[rp(gpath)] = sha256_text(raw)
        self.edges = gdata.get("edges", [])

        def _load_optional_graph_json(name):
            p = gdir / name
            if not p.exists():
                self.warnings.append(f"optional graph index missing: {rp(p)}")
                return None
            raw = p.read_text(encoding="utf-8")
            self.canonical_hashes[rp(p)] = sha256_text(raw)
            return json.loads(raw)

        inbound_doc = _load_optional_graph_json("inbound.json")
        self.inbound = (inbound_doc or {}).get("index", {})
        outbound_doc = _load_optional_graph_json("outbound.json")
        self.outbound = (outbound_doc or {}).get("index", {})
        by_module_doc = _load_optional_graph_json("by_module.json")
        self.by_module_edges = (by_module_doc or {}).get("modules", {})
        deps_doc = _load_optional_graph_json("module_dependencies.json")
        self.module_dependencies = (deps_doc or {}).get("dependencies", {})
        mrg_doc = _load_optional_graph_json("most_referenced_globals.json")
        self.most_referenced_globals = mrg_doc or {}
        olr_doc = _load_optional_graph_json("orphan_low_reference.json")
        self.orphan_low_reference = olr_doc or {}
        prereq_doc = _load_optional_graph_json("prerequisites.json")
        self.prerequisites = prereq_doc or {}
        cme_doc = _load_optional_graph_json("cross_module_edges.json")
        self.cross_module_edges = cme_doc or {}

        health_path = gdir / "graph_health_report.md"
        if health_path.exists():
            raw = health_path.read_text(encoding="utf-8")
            self.canonical_hashes[rp(health_path)] = sha256_text(raw)
            self.docs["graph_health_report"] = raw
        else:
            self.warnings.append(f"optional graph health report missing: {rp(health_path)}")

    def _load_docs(self):
        doc_paths = {
            "architecture": "docs/architecture.md",
            "sector_layer_design": "docs/SECTOR_LAYER_DESIGN.md",
            "five_zone_template": "docs/five_zone_template.md",
            "lesson_layer_design": "docs/LESSON_LAYER_DESIGN.md",
            "migration_defects": "docs/MIGRATION_DEFECTS.md",
            "graph_health_doc": "docs/GRAPH_HEALTH.md",
            "project_status": "PROJECT_STATUS.md",
            "product_status": "PRODUCT_STATUS.md",
            "adr_001": "docs/decisions/ADR-001-json-canonical.md",
            "adr_002": "docs/decisions/ADR-002-core-concept-zone-semantics.md",
            "adr_003": "docs/decisions/ADR-003-sector-topology.md",
            "adr_004": "docs/decisions/ADR-004-presentation-layer-separation.md",
        }
        for key, relpath in doc_paths.items():
            p = self.root / relpath
            if p.exists():
                raw = p.read_text(encoding="utf-8", errors="replace")
                self.docs[key] = raw
                self.optional_hashes[relpath] = sha256_text(raw)
            else:
                self.warnings.append(f"optional project document missing: {relpath}")

    def _load_dossiers(self):
        ddir = self.root / "research_dossiers"
        if not ddir.is_dir():
            self.warnings.append("research_dossiers/ absent — no source-dossier material present")
            return
        for mdir in sorted(p for p in ddir.iterdir() if p.is_dir()):
            slug = mdir.name
            dossier = Dossier(slug, mdir, self)
            self.dossiers[slug] = dossier

    def _build_source_catalog(self):
        for slug, dossier in self.dossiers.items():
            for src in dossier.sources:
                key = norm_title_key(src["title"])
                existing = None
                for rec in self.sources.values():
                    if rec.title_key == key:
                        existing = rec
                        break
                if existing is None:
                    sid = unique_source_id(src["title"], self.sources)
                    existing = SourceRecord(sid, src["title"], key)
                    self.sources[sid] = existing
                existing.merge_from(slug, src, dossier)

        for sid in sorted(self.sources):
            self.sources[sid].finalize()


def unique_source_id(title: str, existing: dict) -> str:
    base = slugify(title)
    sid = base
    n = 2
    while sid in existing:
        sid = f"{base}-{n}"
        n += 1
    return sid


# ---------------------------------------------------------------------------
# Dossier parsing (best-effort, evidence-based, never invents content)
# ---------------------------------------------------------------------------

CONVENTION_A_FILES = {
    "source_manifest": "Source_Manifest.md",
    "concept_inventory": "Concept_Inventory.csv",
    "chapter_summaries": "Chapter_Summaries.md",
    "handoff_note": "Handoff_Note.md",
    "toc_index": "TOC_Index.md",
}

# Consumer-discretionary-style numbered dossier (convention B)
CONVENTION_B_FILES = [
    "00_SOURCE_MANIFEST.md",
    "02_KPI_LAYER.md",
    "03_CONCEPT_INVENTORY.md",
    "04_INHERITANCE_LEDGER.md",
    "05_COLLISION_MAP.md",
    "06_SEAM_MAP.md",
    "07_GICS_COVERAGE_MATRIX.md",
    "08_HONESTY_REGISTER.md",
]


class Dossier:
    """One research_dossiers/<module-slug>/ directory."""

    def __init__(self, module_slug: str, path: Path, corpus: Corpus):
        self.module_slug = module_slug
        self.path = path
        self.corpus = corpus
        self.artifact_files: list[str] = []   # repo-relative paths of substantive artifacts
        self.raw_extraction_files: list[str] = []  # repo-relative, existence-only
        self.excluded_binary_files: list[str] = []  # PDFs / HTML filings (never copied)
        self.sources: list[dict] = []          # parsed per-source manifest entries
        self.concept_rows: list[dict] = []      # concept inventory rows (csv or md)
        self.honesty_notes: list[str] = []
        self.handoff_text = ""
        self.convention = None

        self._inventory_files()
        a_manifest = path / CONVENTION_A_FILES["source_manifest"]
        b_manifest = path / "00_SOURCE_MANIFEST.md"
        if a_manifest.exists():
            self.convention = "A"
            self._load_convention_a()
        elif b_manifest.exists():
            self.convention = "B"
            self._load_convention_b()
        else:
            corpus.warnings.append(
                f"dossier {rp(path)} has no recognized Source Manifest file — "
                "indexed as artifacts-only, no per-source coverage classification"
            )

    def _inventory_files(self):
        for p in sorted(self.path.rglob("*")):
            if p.is_dir():
                continue
            rel = rp(p)
            name = p.name
            if name.startswith("__pycache__") or p.suffix == ".pyc":
                continue
            if p.suffix.lower() in (".pdf", ".htm", ".html"):
                self.excluded_binary_files.append(rel)
                continue
            if "raw_extractions" in p.parts or "_source_filings" in p.parts or "_source_pdfs" in p.parts:
                if p.suffix.lower() in (".pdf", ".htm", ".html"):
                    self.excluded_binary_files.append(rel)
                else:
                    self.raw_extraction_files.append(rel)
                continue
            if name.startswith("_") and p.suffix == ".py":
                continue  # working scripts, not knowledge artifacts
            if p.suffix.lower() in (".md", ".csv", ".json", ".txt") and not name.startswith("_"):
                self.artifact_files.append(rel)
                self.corpus.optional_hashes[rel] = sha256_text(read_text(p))

    # -- convention A: Source_Manifest.md / Chapter_Summaries.md / etc. ----

    def _load_convention_a(self):
        manifest_path = self.path / CONVENTION_A_FILES["source_manifest"]
        text = read_text(manifest_path)
        self.sources = parse_manifest_convention_a(text)

        ci_path = self.path / CONVENTION_A_FILES["concept_inventory"]
        if ci_path.exists():
            self.concept_rows = parse_concept_inventory_csv(ci_path)

        chap_path = self.path / CONVENTION_A_FILES["chapter_summaries"]
        chapter_headings = {}
        if chap_path.exists():
            chapter_headings = parse_chapter_summaries_headings(read_text(chap_path))
        for src in self.sources:
            src["chapter_heading_count"] = chapter_headings.get(src["title"], 0)

        handoff_path = self.path / CONVENTION_A_FILES["handoff_note"]
        if handoff_path.exists():
            self.handoff_text = read_text(handoff_path)
            self.honesty_notes = extract_bullet_lines_after(
                self.handoff_text, "## 3. Sources needing human attention"
            )

        for src in self.sources:
            src["has_extract_file"] = False  # convention A has no per-source extract md

    # -- convention B: 00_SOURCE_MANIFEST.md style (consumer-discretionary) --

    def _load_convention_b(self):
        manifest_path = self.path / "00_SOURCE_MANIFEST.md"
        text = read_text(manifest_path)
        self.sources = parse_manifest_convention_b(text)

        # The filings table's "Local" column is written inconsistently (only
        # some rows literally include the 'raw_extractions/' folder prefix
        # even though the .txt file exists for all of them) -- confirm
        # against the actual raw_extractions/ directory listing rather than
        # trusting the manifest's prose formatting.
        raw_stems = {Path(p).stem.lower() for p in self.raw_extraction_files}
        for src in self.sources:
            if src.get("extraction_status") != "clean" and (src.get("source_type") or "").startswith("regulatory filing"):
                company_tokens = [t for t in norm_title_key(src["title"]).split() if len(t) > 3]
                if any(any(tok in stem for tok in company_tokens) for stem in raw_stems):
                    src["extraction_status"] = "clean"

        ci_path = self.path / "03_CONCEPT_INVENTORY.md"
        if ci_path.exists():
            self.concept_rows = parse_concept_inventory_md_table(read_text(ci_path))

        honesty_path = self.path / "08_HONESTY_REGISTER.md"
        if honesty_path.exists():
            self.honesty_notes = extract_numbered_lines(read_text(honesty_path))

        extracts_dir = self.path / "01_EXTRACTS"
        extract_headings: dict[str, list[str]] = {}
        if extracts_dir.is_dir():
            for ef in sorted(extracts_dir.glob("*.md")):
                headings = [
                    line.strip("# ").strip()
                    for line in read_text(ef).splitlines()
                    if line.startswith("##")
                ]
                extract_headings[ef.stem] = headings

        for src in self.sources:
            stem_guess = slugify(src["title"]).replace("-", "_")
            match_file = None
            for ef_stem in extract_headings:
                if ef_stem in stem_guess or stem_guess in ef_stem or norm_title_key(src["title"]).split()[0] in ef_stem:
                    match_file = ef_stem
                    break
            src["has_extract_file"] = match_file is not None
            src["extract_headings"] = extract_headings.get(match_file, []) if match_file else []
            src["extract_path"] = rp(extracts_dir / f"{match_file}.md") if match_file else None
            src["chapter_heading_count"] = len(src.get("extract_headings", []))

        seam_path = self.path / "06_SEAM_MAP.md"
        self.seam_map_present = seam_path.exists()
        gics_path = self.path / "07_GICS_COVERAGE_MATRIX.md"
        self.gics_matrix_present = gics_path.exists()


def parse_manifest_convention_a(text: str) -> list[dict]:
    """Parse 'Source_Manifest.md' files shared by sector-energy /
    sector-financials / sector-information-technology dossiers.

    Format:  '## <Title>' header, followed by '- **Field:** value' lines.
    """
    sources = []
    blocks = re.split(r"\n(?=## )", text)
    for block in blocks:
        m = re.match(r"## (.+)", block)
        if not m:
            continue
        title = m.group(1).strip()
        fields = {}
        for line in block.splitlines()[1:]:
            fm = re.match(r"-\s+\*\*(.+?):\*\*\s*(.*)", line.strip())
            if fm:
                fields[fm.group(1).strip().lower()] = fm.group(2).strip()
        sources.append({
            "title": title,
            "author": fields.get("author/editor") or fields.get("company"),
            "source_type": fields.get("source type"),
            "tier": fields.get("source tier (config list)") or fields.get("segment role (config list)"),
            "extraction_status": fields.get("extraction status"),
            "status_detail": fields.get("status detail"),
            "page_count": fields.get("page count"),
            "filing_year": fields.get("filing/report year"),
        })
    return sources


def parse_manifest_convention_b(text: str) -> list[dict]:
    """Parse '00_SOURCE_MANIFEST.md' style (sector-consumer-discretionary).

    Format: '### <Title> — <Author>' header, followed by '- **Field:** value' lines.
    """
    sources = []
    blocks = re.split(r"\n(?=### )", text)
    for block in blocks:
        m = re.match(r"### (.+)", block)
        if not m:
            continue
        heading = m.group(1).strip()
        title = re.split(r"\s+—\s+|\s+-\s+(?=[A-Z])", heading)[0].strip()
        fields = {}
        load_bearing = None
        for line in block.splitlines()[1:]:
            fm = re.match(r"-\s+\*\*(.+?):\*\*\s*(.*)", line.strip())
            if fm:
                key = fm.group(1).strip().lower()
                val = fm.group(2).strip()
                fields[key] = val
                if key == "load-bearing for":
                    load_bearing = val
        text_layer_val = re.sub(r"[*_]", "", fields.get("text layer", "")).strip().upper()
        extraction_status = "clean" if text_layer_val.startswith("YES") else None
        sources.append({
            "title": title,
            "author": fields.get("author"),
            "source_type": "book",
            "tier": None,
            "extraction_status": extraction_status,
            "status_detail": fields.get("failed"),
            "page_count": fields.get("format"),
            "load_bearing_for": load_bearing,
            "extracted_scope": fields.get("extracted"),
        })
    sources.extend(parse_filings_table_convention_b(text))
    return sources


def parse_filings_table_convention_b(text: str) -> list[dict]:
    """Parse the '## Filings (SEC EDGAR ...)' markdown table used by the
    consumer-discretionary-style dossier for filings that are not given
    their own '### ' header block."""
    sources = []
    in_table = False
    for line in text.splitlines():
        if re.match(r"##\s+Filings", line):
            in_table = True
            continue
        if in_table and line.startswith("## "):
            break
        if not in_table or not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 4 or cells[0].lower() in ("company",) or set(cells[0]) <= {"-", " "}:
            continue
        company, role, form, report_date = cells[0], cells[1], cells[2], cells[3]
        has_raw_extraction = "raw_extractions" in (cells[6] if len(cells) > 6 else "")
        sources.append({
            "title": f"{company} Form {form} ({report_date})",
            "author": company,
            "source_type": f"regulatory filing (Form {form})",
            "tier": role,
            "extraction_status": "clean" if has_raw_extraction else "partial",
            "status_detail": None,
            "page_count": None,
            "load_bearing_for": role,
            "extracted_scope": None,
        })
    return sources


def parse_concept_inventory_csv(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            gids = [g.strip() for g in re.split(r"[;,]", row.get("also_appears_as_corpus_term", "") or "") if g.strip()]
            rows.append({
                "term": row.get("term", "").strip(),
                "definition": (row.get("short_definition") or "").strip(),
                "source_titles": [s.strip() for s in (row.get("source_titles") or "").split("|") if s.strip()],
                "confidence": (row.get("extraction_confidence") or "").strip(),
                "global_ids": gids,
                "notes": (row.get("notes") or "").strip(),
            })
    return rows


def parse_concept_inventory_md_table(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3:
            continue
        if cells[0].lower() in ("concept",):
            continue
        rows.append({
            "term": cells[0],
            "definition": cells[1] if len(cells) > 1 else "",
            "source_titles": [cells[2]] if len(cells) > 2 else [],
            "confidence": cells[3] if len(cells) > 3 else "",
            "global_ids": [g for g in re.findall(r"G[1-9][0-9]*", " ".join(cells))],
            "notes": "",
        })
    return rows


def parse_chapter_summaries_headings(text: str) -> dict[str, int]:
    counts = {}
    current = None
    for line in text.splitlines():
        m2 = re.match(r"## (.+)", line)
        if m2:
            current = m2.group(1).strip()
            counts.setdefault(current, 0)
            continue
        if current and line.startswith("### "):
            counts[current] += 1
    return counts


def extract_bullet_lines_after(text: str, header: str) -> list[str]:
    lines = text.splitlines()
    out = []
    capture = False
    for line in lines:
        if line.strip() == header.strip():
            capture = True
            continue
        if capture:
            if line.startswith("## "):
                break
            if line.strip().startswith("- "):
                out.append(line.strip()[2:])
    return out


def extract_numbered_lines(text: str) -> list[str]:
    out = []
    for line in text.splitlines():
        m = re.match(r"\d+\.\s+(.*)", line.strip())
        if m:
            out.append(m.group(1))
    return out


# ---------------------------------------------------------------------------
# Source coverage classification
# ---------------------------------------------------------------------------

COVERAGE_CATEGORIES = ("deep", "partial", "citation_only", "metadata_only", "unknown")


class SourceRecord:
    def __init__(self, source_id: str, title: str, title_key: str):
        self.source_id = source_id
        self.title = title
        self.title_key = title_key
        self.author = None
        self.source_type = None
        self.modules: set[str] = set()
        self.per_module_evidence: dict[str, dict] = {}
        self.evidence_paths: set[str] = set()
        self.concept_links: list[dict] = []  # {global_id, term, confidence, module}
        self.load_bearing_notes: list[str] = []
        self.honesty_notes: list[str] = []
        self.excluded_binaries: set[str] = set()
        self.extraction_statuses: set[str] = set()
        self.coverage = "unknown"
        self.coverage_rationale = ""

    def merge_from(self, module_slug: str, src: dict, dossier: Dossier):
        self.modules.add(module_slug)
        if src.get("author") and not self.author:
            self.author = src["author"]
        if src.get("source_type") and not self.source_type:
            self.source_type = src["source_type"]
        if src.get("extraction_status"):
            self.extraction_statuses.add(src["extraction_status"])
        if src.get("load_bearing_for"):
            self.load_bearing_notes.append(f"[{module_slug}] {src['load_bearing_for']}")

        manifest_rel = rp(dossier.path / (CONVENTION_A_FILES["source_manifest"]
                                           if dossier.convention == "A" else "00_SOURCE_MANIFEST.md"))
        self.evidence_paths.add(manifest_rel)

        concept_hits = 0
        for row in dossier.concept_rows:
            if any(norm_title_key(st) == self.title_key for st in row.get("source_titles", [])) or \
               (self.title_key in norm_title_key(" ".join(row.get("source_titles", [])))):
                concept_hits += 1
                for gid in row.get("global_ids", []):
                    self.concept_links.append({
                        "global_id": gid,
                        "term": row["term"],
                        "confidence": row.get("confidence", ""),
                        "module": module_slug,
                    })

        has_extract = bool(src.get("has_extract_file"))
        if has_extract and src.get("extract_path"):
            self.evidence_paths.add(src["extract_path"])
        chapter_headings = src.get("chapter_heading_count", 0)
        if dossier.convention == "A":
            chap_path = rp(dossier.path / CONVENTION_A_FILES["chapter_summaries"])
            ci_path = rp(dossier.path / CONVENTION_A_FILES["concept_inventory"])
            toc_path = rp(dossier.path / CONVENTION_A_FILES["toc_index"])
            if chapter_headings:
                self.evidence_paths.add(chap_path)
            if concept_hits:
                self.evidence_paths.add(ci_path)
            if (dossier.path / CONVENTION_A_FILES["toc_index"]).exists():
                self.evidence_paths.add(toc_path)

        title_tokens = [t for t in self.title_key.split() if len(t) > 3][:4]
        for note in dossier.honesty_notes:
            note_low = note.lower()
            if title_tokens and any(tok in note_low for tok in title_tokens):
                self.honesty_notes.append(f"[{module_slug}] {note}")

        for bf in dossier.excluded_binary_files:
            bf_low = bf.lower()
            if any(tok in bf_low for tok in title_tokens):
                self.excluded_binaries.add(bf)

        self.per_module_evidence[module_slug] = {
            "extraction_status": src.get("extraction_status"),
            "status_detail": src.get("status_detail"),
            "chapter_heading_count": chapter_headings,
            "concept_inventory_hits": concept_hits,
            "has_extract_file": has_extract,
        }

    def finalize(self):
        score = 0
        statuses = self.extraction_statuses
        if "clean" in statuses:
            score += 2
        if "partial" in statuses:
            score += 1
        total_concept_hits = sum(ev["concept_inventory_hits"] for ev in self.per_module_evidence.values())
        if total_concept_hits >= 5:
            score += 2
        elif total_concept_hits >= 1:
            score += 1
        total_chapters = sum(ev["chapter_heading_count"] for ev in self.per_module_evidence.values())
        if total_chapters >= 3:
            score += 1
        if any(ev["has_extract_file"] for ev in self.per_module_evidence.values()):
            score += 2
        not_provided = "not provided" in statuses or all(
            ev.get("extraction_status") in (None, "not provided") for ev in self.per_module_evidence.values()
        )

        if not_provided and score == 0:
            self.coverage = "metadata_only"
            self.coverage_rationale = (
                "Source is identified in a Source Manifest but the underlying file was not "
                "available for extraction ('not provided') and no chapter, concept-inventory, "
                "or extract evidence exists."
            )
        elif score >= 4:
            self.coverage = "deep"
            self.coverage_rationale = (
                f"Evidence score {score}: extraction status {sorted(statuses)}, "
                f"{total_concept_hits} concept-inventory row(s) citing this source, "
                f"{total_chapters} chapter/section heading(s) recovered, "
                f"{'a dedicated extract file exists' if any(ev['has_extract_file'] for ev in self.per_module_evidence.values()) else 'no dedicated extract file'}."
            )
        elif score >= 2:
            self.coverage = "partial"
            self.coverage_rationale = (
                f"Evidence score {score}: extraction status {sorted(statuses)}, "
                f"{total_concept_hits} concept-inventory row(s), {total_chapters} heading(s) recovered — "
                "meaningful but incomplete or uneven source-specific material."
            )
        elif score >= 1:
            self.coverage = "citation_only"
            self.coverage_rationale = (
                f"Evidence score {score}: the source is named and lightly referenced "
                f"({total_concept_hits} concept-inventory row(s)) but no substantial dossier notes were recovered."
            )
        else:
            self.coverage = "unknown"
            self.coverage_rationale = "Insufficient parseable evidence to classify coverage reliably."


# ---------------------------------------------------------------------------
# Module-relevance filtering
# ---------------------------------------------------------------------------

class FilteredView:
    def __init__(self, corpus: Corpus, selected: list[str] | None):
        self.corpus = corpus
        self.is_filtered = selected is not None
        if selected is None:
            self.modules = list(corpus.module_order)
        else:
            unknown = [s for s in selected if s not in corpus.modules]
            if unknown:
                raise LoadError(
                    f"--modules references unknown module slug(s): {unknown}. "
                    f"Known modules: {sorted(corpus.modules)}"
                )
            self.modules = [s for s in corpus.module_order if s in selected]
        self.module_set = set(self.modules)

        self.nodes = [n for n in corpus.nodes if n["module"] in self.module_set]
        self.node_ids = {n["id"] for n in self.nodes}

        materially_referenced_globals: set[str] = set()
        for n in self.nodes:
            if n.get("global_id"):
                materially_referenced_globals.add(n["global_id"])
            for gid in n.get("hosts_globals", []):
                materially_referenced_globals.add(gid)
            for c in n.get("connects_to", []):
                if c["ref"].startswith("G"):
                    materially_referenced_globals.add(c["ref"])
        for g in corpus.globals:
            if g.get("home_module") in self.module_set or g.get("contributed_by") in self.module_set:
                materially_referenced_globals.add(g["id"])
        self.global_ids = materially_referenced_globals
        self.globals = [corpus.globals_by_id[gid] for gid in sorted(materially_referenced_globals, key=lambda x: int(x[1:]))
                         if gid in corpus.globals_by_id]

        self.edges = [
            e for e in corpus.edges
            if _endpoint_in_scope(e["from"], self.node_ids, self.global_ids)
            or _endpoint_in_scope(e["to"], self.node_ids, self.global_ids)
        ]

        self.lessons = []
        for lesson in corpus.lessons:
            touches = set(lesson.get("draws_on", [])) | set(lesson.get("teaches", [])) | set(lesson.get("connects", []))
            if any(t in self.node_ids or t in self.global_ids for t in touches):
                self.lessons.append(lesson)
        self.lesson_ids = {l["id"] for l in self.lessons}
        self.assessments = {lid: corpus.assessments[lid] for lid in self.lesson_ids if lid in corpus.assessments}

        self.paths = []
        for path_doc in corpus.paths:
            plessons = {entry["lesson"] for entry in path_doc.get("lessons", [])}
            if plessons & self.lesson_ids:
                self.paths.append(path_doc)

        connected_external: set[str] = set()
        for m in self.modules:
            for target, count in corpus.module_dependencies.get(m, {}).items():
                if target != "global" and target not in self.module_set:
                    connected_external.add(target)
            for other_slug, deps in corpus.module_dependencies.items():
                if other_slug in self.module_set:
                    continue
                if m in deps:
                    connected_external.add(other_slug)
        self.connected_external_modules = sorted(connected_external)

        self.dossier_module_slugs = [m for m in self.modules if m in corpus.dossiers]
        self.source_ids = sorted(
            sid for sid, rec in corpus.sources.items() if rec.modules & self.module_set
        )

        self.gaps = []
        for n in self.nodes:
            for gap in n.get("gaps", []):
                self.gaps.append({"node_id": n["id"], "module": n["module"], **gap})


def _endpoint_in_scope(ref: str, node_ids: set, global_ids: set) -> bool:
    if ref.startswith("G"):
        return ref in global_ids
    return ref in node_ids


# ---------------------------------------------------------------------------
# Small text-formatting helpers
# ---------------------------------------------------------------------------

def md_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        cells = [str(c).replace("\n", " ").replace("|", "\\|") for c in row]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def h(level: int, text: str) -> str:
    return f"{'#' * level} {text}"


def node_ref_label(corpus: Corpus, ref: str) -> str:
    if ref.startswith("G"):
        g = corpus.globals_by_id.get(ref)
        return f"{ref} ({g['term']})" if g else ref
    n = corpus.nodes_by_id.get(ref)
    return f"{ref} ({n['title']})" if n else ref


def file_stats(text: str) -> dict:
    chars = len(text)
    words = len(text.split())
    return {"characters": chars, "words": words, "approximate_tokens": approx_tokens(chars)}


def counts_block(corpus: Corpus, filtered: FilteredView) -> dict:
    return {
        "modules": len(filtered.modules),
        "modules_total_repo": len(corpus.modules),
        "globals": len(filtered.globals),
        "globals_total_repo": len(corpus.globals),
        "zone_nodes": len(filtered.nodes),
        "zone_nodes_total_repo": len(corpus.nodes),
        "edges": len(filtered.edges),
        "edges_total_repo": len(corpus.edges),
        "lessons": len(filtered.lessons),
        "lessons_total_repo": len(corpus.lessons),
        "assessment_files": len(filtered.assessments),
        "assessment_files_total_repo": len(corpus.assessments),
        "paths": len(filtered.paths),
        "paths_total_repo": len(corpus.paths),
        "sources": len(filtered.source_ids),
        "sources_total_repo": len(corpus.sources),
        "gaps": len(filtered.gaps),
        "gaps_total_repo": sum(len(n.get("gaps", [])) for n in corpus.nodes),
    }


# ---------------------------------------------------------------------------
# 00 — READ ME FIRST
# ---------------------------------------------------------------------------

def render_readme_first(corpus: Corpus, filtered: FilteredView, git_sha: str) -> str:
    c = counts_block(corpus, filtered)
    scope_note = (
        f"This is a **filtered subset** covering modules: {', '.join(filtered.modules)}."
        if filtered.is_filtered else
        "This is the **full corpus** export (all active modules)."
    )
    return f"""# Portable Finance Knowledge Package — Read Me First

{scope_note}

Generated from commit `{git_sha}` of the `finance-learning-app` repository
(github: Coltencode5/finance-learning-app). This package is a **read-only,
generated export** — a snapshot for use outside the repository, not a copy
of the application and not a new source of truth.

## What this package is

- A portable research library distilled from the repository's canonical
  JSON knowledge graph (globals, module zone nodes, cross-module edges,
  lessons, paths, assessments) plus whatever source-derived material
  (research dossiers, source manifests, concept inventories, chapter
  extracts) already exists in the repository.
- Organized into orientation files, per-module files, per-source files,
  machine-readable records, and pre-assembled bundles so a future Claude or
  ChatGPT project can attach only what it needs.

## What this package is NOT

- **Not canonical.** `content/*.json` and `graph/*.json` in the repository
  remain the single source of truth. If this package and the repository
  ever disagree, the repository wins — regenerate this package.
- **Not a copy of any book, filing, or PDF.** No full source texts are
  reproduced anywhere in this package. Where the repository holds raw
  extraction dumps of copyrighted material, this package indexes their
  *existence and coverage status* only — see `06_SOURCE_COVERAGE_AND_GAPS.md`.
  Source coverage varies enormously by module: some sectors have detailed
  dossiers with concept inventories and chapter-level notes; most role and
  asset-class modules have **no source dossier in the repository at all**,
  only the canonical graph text itself.
  See `06_SOURCE_COVERAGE_AND_GAPS.md` before assuming a book was "read."
- **Not current market data.** Everything here reflects what was authored
  into the corpus as of the commit above. Rates, spreads, multiples, and
  company facts inside lesson/node text are illustrative or dated, not
  live figures.
- **Not a chatbot, RAG service, or database.** This is a static file
  export. No embeddings, no vector index, no network calls at generation
  or read time.

## Corpus scale in this package

| Metric | This package | Full repository |
|---|---|---|
| Modules | {c['modules']} | {c['modules_total_repo']} |
| Globals (shared concepts) | {c['globals']} | {c['globals_total_repo']} |
| Zone nodes (module-local) | {c['zone_nodes']} | {c['zone_nodes_total_repo']} |
| Graph edges | {c['edges']} | {c['edges_total_repo']} |
| Lessons | {c['lessons']} | {c['lessons_total_repo']} |
| Assessment files | {c['assessment_files']} | {c['assessment_files_total_repo']} |
| Learning paths | {c['paths']} | {c['paths_total_repo']} |
| Sources with any repository evidence | {c['sources']} | {c['sources_total_repo']} |
| Structured node-level gaps | {c['gaps']} | {c['gaps_total_repo']} |

## How to regenerate this package

```bash
python3 pipeline/export/export_portable_finance_knowledge.py
```

Regeneration is deterministic: unchanged inputs produce byte-identical
output. It reads `content/`, `graph/`, `research_dossiers/`, and `docs/`
and never modifies them.

## How to check staleness without regenerating in place

```bash
python3 pipeline/export/export_portable_finance_knowledge.py --check
```

Exits non-zero and prints which files are missing, changed, or unexpected
if the on-disk package no longer matches what the current corpus would
generate (new nodes authored, a global added, a dossier updated, etc.).

## How to generate a module-filtered subset

```bash
python3 pipeline/export/export_portable_finance_knowledge.py \\
  --modules macro-economics,fixed-income,sector-energy \\
  --output-dir reports/portable_finance_knowledge/macro_markets_subset
```

Filtering includes the selected modules' local nodes, globals they
materially reference, relevant lessons/assessments, cross-module edges
touching them, directly connected external modules (index-level only),
associated dossier sources, and gaps on their nodes. It intentionally does
**not** pull in every module that merely shares a generic global — see
`03_RESEARCH_MECHANICS_AND_CONNECTIONS.md` for the filtering rule in
detail.

## Attaching this package to a Claude or ChatGPT project

Pick the smallest set that answers your question — do not upload
everything by default; a future model's context window is the scarce
resource this package is designed to protect.

### Minimal orientation
Upload:
- `bundles/QUICK_START.md`
- `07_FUTURE_PROJECT_STARTER_PROMPT.md`

Use for: a first pass at a new idea, or when you just need the model to
know what exists before you decide what to attach next.

### Strong general research setup
Upload:
- `01_CORPUS_ORIENTATION.md`
- `02_MASTER_FINANCE_LIBRARY.md`
- `03_RESEARCH_MECHANICS_AND_CONNECTIONS.md`
- `04_SOURCE_KNOWLEDGE_OVERVIEW.md`
- `07_FUTURE_PROJECT_STARTER_PROMPT.md`

Use for: most thesis, industry, or market-structure research projects that
don't need every node's full text.

### Targeted deep-research setup
Upload:
- the orientation files above,
- the specific `modules/<slug>.md` files for the modules in scope,
- the specific `sources/<source-id>.md` files for sources in scope,
- `05_CONCEPT_SOURCE_CROSSWALK.md`,
- `06_SOURCE_COVERAGE_AND_GAPS.md`.

Use for: a deep dive on one or two modules/sectors where you need full
node-level text, not just the compact directory in `02`.

### Machine-oriented setup
Upload:
- `machine/corpus.json`
- `machine/knowledge_records.jsonl`
- `machine/relationships.jsonl`
- `machine/source_catalog.json`
- `07_FUTURE_PROJECT_STARTER_PROMPT.md`

Use for: building your own retrieval, tagging, or analysis tooling on top
of the corpus outside a chat context window.

Attaching the entire repository alongside this package is still useful for
authoritative lookup and to resolve any doubt about canonical content —
this package exists to make orientation and retrieval faster and more
reliable, not to replace the repository.

## Combining with new external research

See `08_EXTERNAL_RESEARCH_INTEGRATION_GUIDE.md` for the evidence-ledger
pattern used to keep repository knowledge, new external evidence, and
model inference clearly separated in downstream work.
"""


# ---------------------------------------------------------------------------
# 01 — CORPUS ORIENTATION
# ---------------------------------------------------------------------------

def render_orientation(corpus: Corpus, filtered: FilteredView, git_sha: str) -> str:
    c = counts_block(corpus, filtered)
    module_rows = []
    for slug in filtered.modules:
        m = corpus.modules[slug]
        n_nodes = len(corpus.nodes_by_module.get(slug, []))
        module_rows.append([
            m.get("build_order", ""), m["title"], slug, m.get("kind", ""),
            m.get("derived", {}).get("globals_contributed", ""),
            n_nodes,
        ])
    module_rows.sort(key=lambda r: r[0] if isinstance(r[0], int) else 999)

    defect_summary = ""
    if "migration_defects" in corpus.docs:
        defect_summary = (
            "See `docs/MIGRATION_DEFECTS.md` in the repository for the full defect register "
            "(broken-reference fixes, term-collision decisions, unhomed cross-module concepts, "
            "and per-milestone migration notes). Headline open items as of this export:\n\n"
            "- 26 pre-existing globals (G1–G263) have multiple `home_of` edges (logged, not worsened by later milestones).\n"
            "- Unhomed cross-module concepts remain OPEN: moat/durable competitive advantage, operating leverage, "
            "TAM/addressable market, commodities as an asset class (see MIGRATION_DEFECTS.md §G–§I).\n"
            "- `graph/prerequisites.json` is explicitly marked **experimental** by the repository's own build "
            "tooling — do not treat prerequisite suggestions as canonical course order."
        )

    gap_kind_counts = defaultdict(int)
    for n in corpus.nodes:
        for g in n.get("gaps", []):
            gap_kind_counts[g["kind"]] += 1

    return f"""# Corpus Orientation

Fast onboarding for a model that has never seen this repository. Read this
file once per session before doing deep work.

## Project purpose

A finance and business-literacy learning application ("Duolingo meets
Bloomberg"). Canonical JSON is the source of truth; generated Markdown,
this export, and the app's UI are all downstream of it. See
`docs/architecture.md` in the repository for the full product brief.

## Canonical architecture

- **Globals** (`content/glossary/globals.json`) — shared concepts with a
  single canonical home module/zone, referenced by ID (`G123`) from
  anywhere in the corpus. The shared glossary is the app's connective
  spine: one IRR explainer, referenced from private equity, real estate,
  venture capital, and wealth management alike, not five separate ones.
- **Module-local zone nodes** (`content/modules/<slug>/zones/z*.json`) —
  the module's own content, five zones per module (`Z1`–`Z5`), each node
  carrying `quick_definition`, `explainer_covers` (bulleted, basic→
  technical), `connects_to` (outbound edges to other nodes or globals),
  optional `gaps`, and a `tag` of `core` / `process` / `branch` / `global`.
  A node tagged `global` is the *home explainer* for one global concept.
- **Graph** (`graph/graph.json` + derived indexes) — edges are *derived*
  from every node's `connects_to` field, never hand-authored separately.
  Edge kinds: `references`, `home_of`, `disambiguates`.
- **Lessons / paths / assessments** (`content/lessons`, `content/paths`,
  `content/assessments`) — the teaching layer. Screens (`explanation`,
  `key_point`, `example`, `comparison`, `check`) reference the underlying
  globals/nodes via `draws_on`/`teaches`/`connects`; assessment items
  reference `concept_ids`.
- **Research dossiers** (`research_dossiers/<module-slug>/`) — source-
  derived depth for a *subset* of modules only (see below). Contains
  bibliographic manifests, concept inventories, chapter/TOC extraction
  notes, and (for one module) curated per-book extract files. Never
  referenced from canonical `module.json`/node `source_refs` fields today
  (those arrays are empty across the whole corpus) — the crosswalk in
  `05_CONCEPT_SOURCE_CROSSWALK.md` is assembled from dossier evidence, not
  from canonical source citations.

## Globals vs. module-local nodes

A **global** is minted once, in one module, and reused everywhere else by
reference — it is the unit of cross-module knowledge sharing. A **zone
node** is module-local narrative/structural content; some zone nodes exist
purely to host a global's deep explainer (`tag: "global"`), others are
`core`/`process`/`branch` scaffolding nodes that never get reused outside
their own module.

## Module kinds

- `role` — a finance career/seat (private equity, investment banking,
  hedge funds, asset management, wealth management, equity research,
  venture capital, private credit, real estate).
- `asset-class` — a concept-progression spine (fixed income).
- `core-concept` — foundational, cross-cutting material (macro-economics).
- `sector-layer1` — an industry deep dive, GICS-sector scoped (financials,
  information technology, energy, consumer discretionary).
- `sector-layer2` — analyst-mode overlay on a sector (not yet built in
  this corpus as of this export).

## The five-zone structure

Every module has exactly five zones (`Z1`–`Z5`), per `docs/five_zone_template.md`
and `docs/architecture.md`'s Learning Module Structure: roughly
Ecosystem/What-is-this → Mechanics/How-it-works → Instrument or Player
universe → Deeper/Managing analysis → Meta, firm, or career layer. Exact
zone titles are module-specific (see each module's `module.json` `zones`
array or `modules/<slug>.md` in this package).

## Relationship (edge) types

- `references` — a node points at another node or global it depends on or
  relates to ({[e for e in corpus.edges if e['kind']=='references'].__len__()} edges in the full graph).
- `home_of` — a node is the canonical home explainer for a global
  ({[e for e in corpus.edges if e['kind']=='home_of'].__len__()} edges).
- `disambiguates` — a pair of globals that are commonly confused and are
  explicitly cross-linked ({[e for e in corpus.edges if e['kind']=='disambiguates'].__len__()} edges,
  {sum(len(g.get('disambiguate_with', [])) for g in corpus.globals)} `disambiguate_with` entries across
  globals.json).

## Source-material architecture

Only **{len(corpus.dossiers)} of {len(corpus.modules)}** modules
({', '.join(sorted(corpus.dossiers))}) have a `research_dossiers/`
directory at all. Where one exists, it typically contains a source
manifest (bibliographic metadata + extraction status per book/filing), a
concept inventory (candidate terms with source citations and, sometimes, a
canonical global-ID crosswalk), and either auto-extracted chapter/TOC
heading maps or (for one module) curated per-chapter extract notes. See
`04_SOURCE_KNOWLEDGE_OVERVIEW.md` and `06_SOURCE_COVERAGE_AND_GAPS.md` for
what this does and does not establish. The remaining {len(corpus.modules) - len(corpus.dossiers)}
modules have **no dossier at all** in this repository — their canonical
node text is the only knowledge this package can draw on for them.

## Lesson and assessment layers

As of this export, the teaching layer exists for **one module only**:
{c['lessons_total_repo']} lessons, {c['paths_total_repo']} learning path, and
{c['assessment_files_total_repo']} assessment files, all under the `fixed-income`
module (path `p-fi-foundations`). The other {len(corpus.modules) - 1} modules have canonical
graph content but no authored lessons/assessments yet.

## Computed corpus counts (this package)

| Metric | Count |
|---|---|
| Active modules | {c['modules']} |
| Shared globals | {c['globals']} |
| Zone nodes | {c['zone_nodes']} |
| Graph edges | {c['edges']} |
| Lessons | {c['lessons']} |
| Assessment files | {c['assessment_files']} |
| Learning paths | {c['paths']} |
| Sources with repository evidence | {c['sources']} |
| Node-level structured gaps | {c['gaps']} (`source`: {gap_kind_counts.get('source', 0)}, `recency`: {gap_kind_counts.get('recency', 0)}) |

## Module directory

| Build order | Title | Slug | Kind | Globals contributed | Zone nodes |
|---|---|---|---|---|---|
{chr(10).join('| ' + ' | '.join(str(x) for x in row) + ' |' for row in module_rows)}

## Current known defects and unresolved gaps

{defect_summary}

Node-level gaps are the structured mechanism (`gaps: [{{kind, note,
needed_source}}]` on individual nodes) — see `indexes/gap_index.md` for
the full list and `06_SOURCE_COVERAGE_AND_GAPS.md` for the honesty
accounting of what they mean.

## How to cite IDs and repository paths

- Cite globals as `G<n>` (e.g. `G264`), nodes as `<module-slug>.z<zone>.<n>`
  (e.g. `fixed-income.z1.2`), lessons as their `id` (e.g.
  `l-fi-what-a-bond-is`), sources by the stable ID used in this package
  (`sources/<id>.md`), which is *not* a canonical repository ID (the
  repository does not assign source IDs today).
- Always give the repository-relative path alongside an ID when precision
  matters, e.g. `content/modules/fixed-income/zones/z1.json` or
  `research_dossiers/sector-energy/Concept_Inventory.csv`.
- This package's own generated paths are always relative to the package
  root (e.g. `modules/fixed-income.md`), never absolute filesystem paths.
"""


# ---------------------------------------------------------------------------
# 02 — MASTER FINANCE LIBRARY
# ---------------------------------------------------------------------------

def _module_source_summary(corpus: Corpus, slug: str) -> str:
    if slug not in corpus.dossiers:
        return "No source dossier present in this repository for this module — canonical graph text only."
    dossier = corpus.dossiers[slug]
    my_sources = [s for s in corpus.sources.values() if slug in s.modules]
    by_cov = defaultdict(list)
    for s in my_sources:
        by_cov[s.coverage].append(s.title)
    parts = []
    for cov in COVERAGE_CATEGORIES:
        if by_cov.get(cov):
            parts.append(f"{cov} ({len(by_cov[cov])})")
    return (
        f"Dossier present at `research_dossiers/{slug}/`. {len(my_sources)} source(s) with "
        f"evidence: {', '.join(parts) if parts else 'none classified'}. "
        f"See `sources/` files and `06_SOURCE_COVERAGE_AND_GAPS.md` for detail."
    )


def render_master_library(corpus: Corpus, filtered: FilteredView) -> str:
    out = ["# Master Finance Library",
           "",
           "The richest single-file overview of the finance corpus this package "
           "provides. Each module section is intentionally compact — full "
           "node-by-node depth lives in `modules/<slug>.md`. Each global gets a "
           "compact directory entry; where a global's canonical explainer is "
           "substantive, read the home node in `modules/<slug>.md` rather than "
           "expecting the full explanation to fit in this directory.",
           ""]

    out.append("## Module library")
    out.append("")
    for slug in filtered.modules:
        m = corpus.modules[slug]
        nodes = corpus.nodes_by_module.get(slug, [])
        d = m.get("derived", {})
        global_tagged = [n for n in nodes if n.get("tag") == "global"]
        front_door_id = None
        for z in m.get("zones", []):
            if z.get("zone") == 1 and z.get("front_door"):
                front_door_id = f"{slug}.{z['front_door'].lower()}"
                break
        front_door_node = corpus.nodes_by_id.get(front_door_id) if front_door_id else None

        out.append(f"### {m['title']} (`{slug}`)")
        out.append("")
        out.append(f"- **Kind:** {m.get('kind')} · **Build order:** {m.get('build_order')} · "
                    f"**Status:** {m.get('status', 'mapped')} · **Zone nodes:** {len(nodes)} · "
                    f"**Globals contributed:** {d.get('globals_contributed', 0)} "
                    f"({d.get('global_range', 'n/a')})")
        if front_door_node:
            out.append("")
            out.append(f"**Opening framing (Z1 front door, `{front_door_node['id']}`):** "
                        f"{front_door_node['quick_definition']}")
        out.append("")
        out.append("**Zone structure:**")
        for z in m.get("zones", []):
            zn = [n for n in nodes if n.get("zone") == z["zone"]]
            out.append(f"- Z{z['zone']}. {z['title']} — {len(zn)} node(s)")
        out.append("")
        if global_tagged:
            out.append("**Major concepts homed here (global-tagged nodes):**")
            for n in sorted(global_tagged, key=lambda x: (x["zone"], x["ordinal"]))[:20]:
                out.append(f"- `{n['global_id']}` **{corpus.globals_by_id.get(n['global_id'], {}).get('term', n['title'])}** "
                            f"— {n['quick_definition']}")
            if len(global_tagged) > 20:
                out.append(f"- … {len(global_tagged) - 20} more; see `modules/{slug}.md` for the full list.")
            out.append("")
        deps = corpus.module_dependencies.get(slug, {})
        dep_items = sorted(((k, v) for k, v in deps.items() if k != "global"), key=lambda kv: -kv[1])
        if dep_items:
            out.append("**Major cross-module dependencies (outbound reference counts):** " +
                        ", ".join(f"{k} ({v})" for k, v in dep_items))
            out.append("")
        gaps = [g for n in nodes for g in n.get("gaps", [])]
        if gaps:
            out.append(f"**Documented knowledge gaps:** {len(gaps)} "
                        f"(`source`: {sum(1 for g in gaps if g['kind']=='source')}, "
                        f"`recency`: {sum(1 for g in gaps if g['kind']=='recency')}). "
                        f"See `modules/{slug}.md` for the full list with node anchors.")
            out.append("")
        mod_lessons = [l for l in corpus.lessons if any(n.startswith(slug + ".") for n in l.get("draws_on", []))]
        if mod_lessons:
            out.append(f"**Related lessons:** {', '.join(l['id'] for l in mod_lessons)}")
            out.append("")
        out.append(f"**Source coverage summary:** {_module_source_summary(corpus, slug)}")
        out.append("")
        out.append(f"Full detail: `modules/{slug}.md` / `modules/{slug}.json`.")
        out.append("")

    out.append("## Global concept directory")
    out.append("")
    out.append("Compact entry per global. `home` = home module/zone. Full canonical "
                "explainer text lives on the home node in `modules/<slug>.md`.")
    out.append("")
    for g in filtered.globals:
        aliases = f" (aka {', '.join(g.get('aliases', []))})" if g.get("aliases") else ""
        disambig = g.get("disambiguate_with", [])
        disambig_s = f" · disambiguate from: {', '.join(disambig)}" if disambig else ""
        inbound = corpus.inbound.get(g["id"], [])
        using_modules = sorted({e["from"].split(".")[0] for e in inbound if "." in e["from"]} | {g.get("home_module", "")})
        using_modules = [m for m in using_modules if m]
        src_links = sorted({rec.source_id for rec in corpus.sources.values()
                             if any(link["global_id"] == g["id"] for link in rec.concept_links)})
        src_s = f" · source refs: {', '.join(src_links)}" if src_links else ""
        out.append(f"- **{g['id']} — {g['term']}**{aliases}: {g['quick_definition']} "
                    f"*(home: {g.get('home_module')}/{g.get('home_zone')}; category: {g.get('category')}; "
                    f"used by: {', '.join(using_modules) if using_modules else 'home module only'})*"
                    f"{disambig_s}{src_s}")
    out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# 03 — RESEARCH MECHANICS AND CONNECTIONS
# ---------------------------------------------------------------------------

TRANSMISSION_PATTERNS = [
    ("Macroeconomic transmission", ["fed funds", "monetary policy", "federal reserve", "central bank", "policy rate"]),
    ("Rates and yield-curve effects", ["yield curve", "duration", "term structure", "risk-free rate"]),
    ("Inflation transmission", ["inflation", "cpi", "real rate"]),
    ("Liquidity and financial conditions", ["liquidity", "financial conditions", "funding market", "repo"]),
    ("Credit-spread transmission", ["credit spread", "spread", "credit cycle", "default"]),
    ("Refinancing and capital-structure effects", ["refinanc", "leverage", "capital structure", "debt stack"]),
    ("Commodity and energy transmission", ["oil price", "commodit", "crack spread", "opec", "energy"]),
    ("Sector earnings effects", ["earnings", "margin", "same-store", "comparable", "revenue"]),
    ("Bank and financial-system effects", ["bank run", "deposit", "capital ratio", "basel", "bank"]),
    ("Real-estate effects", ["cap rate", "real estate", "revpar", "mortgage", "property"]),
    ("Private-market versus public-market distinctions", ["private credit", "public market", "illiquid", "mark-to-market", "nav"]),
    ("Asset-price and portfolio effects", ["asset allocation", "portfolio", "correlation", "risk premium"]),
]


def build_transmission_pattern(corpus: Corpus, filtered: FilteredView, title: str, keywords: list[str]) -> str | None:
    matched_globals = []
    for g in filtered.globals:
        hay = (g["term"] + " " + g.get("quick_definition", "")).lower()
        if any(kw in hay for kw in keywords):
            matched_globals.append(g)
    if not matched_globals:
        return None
    lines = [f"### {title}", "", "**Repository-supported synthesis** — assembled from existing globals, "
             "their home modules, and inbound references; not a hand-written causal narrative.", ""]
    for g in sorted(matched_globals, key=lambda x: -len(corpus.inbound.get(x["id"], [])))[:8]:
        inbound = corpus.inbound.get(g["id"], [])
        referencing_modules = sorted({e["from"].split(".")[0] for e in inbound if "." in e["from"]})
        referencing_modules = [m for m in referencing_modules if m in filtered.module_set or not filtered.is_filtered]
        lines.append(f"- `{g['id']}` **{g['term']}** (home: `{g.get('home_module')}`) — {g['quick_definition']} "
                     f"Referenced from: {', '.join(referencing_modules) if referencing_modules else '(no in-scope inbound refs)'}.")
    lines.append("")
    return "\n".join(lines)


def render_research_mechanics(corpus: Corpus, filtered: FilteredView) -> str:
    out = ["# Research Mechanics and Connections", "",
           "Cross-module relationship patterns useful for research and thesis work. "
           "Every chain below is either (a) a single canonical edge cited directly, "
           "or (b) a **Repository-supported synthesis** — multiple canonical edges "
           "assembled into a pattern, explicitly labeled as such. Nothing here "
           "invents a causal relationship the graph does not already encode.", ""]

    out.append("## Transmission and effect patterns")
    out.append("")
    for title, keywords in TRANSMISSION_PATTERNS:
        block = build_transmission_pattern(corpus, filtered, title, keywords)
        if block:
            out.append(block)
        else:
            out.append(f"### {title}\n\n_No globals in scope matched this pattern's keyword set "
                       f"({', '.join(keywords)}) — no synthesis attempted rather than inventing one.\n")

    out.append("## First-, second-, and third-order effects — how to trace them here")
    out.append("")
    out.append(
        "This corpus does not tag edges with an explicit causal order. To trace order of "
        "effects, follow `connects_to` chains manually and label your own inference "
        "explicitly:\n\n"
        "1. **First order** — a node/global directly referenced by the trigger concept "
        "(one edge away, e.g. `G247` the federal funds rate → `G248` the risk-free rate).\n"
        "2. **Second order** — a node reached via one intermediate node (two edges), "
        "e.g. the risk-free rate → duration/price-yield mechanics → bond-portfolio effects.\n"
        "3. **Third order** — reached via two intermediates, typically crossing a module "
        "boundary (e.g. rates → credit spreads → refinancing risk → private-credit "
        "underwriting posture). Cite every intermediate node/global ID; do not compress "
        "the chain into a single unsupported claim.\n\n"
        "Use `graph/outbound.json` / `graph/inbound.json` (mirrored in "
        "`machine/relationships.jsonl` in this package) to walk chains programmatically."
    )
    out.append("")

    out.append("## Prerequisite chains")
    out.append("")
    out.append("`graph/prerequisites.json` is marked **experimental** by the repository's own "
               "build tooling (`derive_prerequisites.py`): 'NOT canonical. Suggestions only.' "
               "Treated the same way here — illustrative, not authoritative.")
    out.append("")
    prereq_modules = corpus.prerequisites.get("modules", {})
    sample_count = 0
    for slug in filtered.modules:
        entries = prereq_modules.get(slug, [])
        if not entries:
            continue
        out.append(f"**{slug}** (sample, first 5 of {len(entries)}):")
        for entry in entries[:5]:
            prereqs = ", ".join(p["prerequisite"] for p in entry.get("suggested_prerequisites", []))
            out.append(f"- `{entry['node']}` ← {prereqs}")
        out.append("")
        sample_count += 1
        if sample_count >= 6:
            break

    out.append("## Disambiguation families")
    out.append("")
    out.append("Globals the repository explicitly flags as commonly confused "
               "(`disambiguate_with`, rendered as `disambiguates` edges):")
    out.append("")
    seen_pairs = set()
    families = []
    for g in filtered.globals:
        for other in g.get("disambiguate_with", []):
            pair = tuple(sorted([g["id"], other]))
            if pair in seen_pairs:
                continue
            seen_pairs.add(pair)
            other_g = corpus.globals_by_id.get(other, {})
            families.append(f"- `{g['id']}` **{g['term']}** vs. `{other}` **{other_g.get('term', '?')}**")
    out.extend(families if families else ["_No disambiguation pairs among globals in this filtered scope._"])
    out.append("")

    out.append("## High-centrality concepts")
    out.append("")
    out.append("Globals ranked by inbound reference count (`graph/most_referenced_globals.json`), "
               "filtered to this package's scope:")
    out.append("")
    top = [g for g in corpus.most_referenced_globals.get("globals", []) if g["id"] in filtered.global_ids][:15]
    for g in top:
        out.append(f"- `{g['id']}` **{g['term']}** — {g['total_inbound']} inbound edges")
    out.append("")

    out.append("## Cross-module seams (module-to-module reference density)")
    out.append("")
    dep_rows = []
    for slug in filtered.modules:
        for target, count in sorted(corpus.module_dependencies.get(slug, {}).items(), key=lambda kv: -kv[1]):
            if target == "global":
                continue
            dep_rows.append([slug, target, count])
    if dep_rows:
        out.append(md_table(["From module", "To module", "Outbound refs"], dep_rows))
    out.append("")

    if filtered.connected_external_modules:
        out.append("## Directly connected external modules (index-level only)")
        out.append("")
        out.append("Modules outside this package's selected set that share direct cross-module "
                   "edges with a selected module. Listed for orientation only — full node content "
                   "for these modules is not included in this filtered package.")
        out.append("")
        for m in filtered.connected_external_modules:
            out.append(f"- `{m}` — {corpus.modules.get(m, {}).get('title', m)}")
        out.append("")

    out.append("## Major analytical boundaries")
    out.append("")
    out.append(
        "- **Layer 1 vs. Layer 2 (sector modules):** industry deep-dive (no finance background "
        "assumed) vs. analyst-mode overlay (KPIs, valuation approach). Only Layer 1 sector modules "
        "exist in this corpus as of this export (`docs/architecture.md`, `docs/SECTOR_LAYER_DESIGN.md`).\n"
        "- **Public vs. private credit/markets:** kept as distinct globals/nodes throughout "
        "(e.g. private-credit's underwriting and NAV mechanics vs. fixed-income's public bond "
        "market mechanics) — never flattened into one generic 'credit' concept.\n"
        "- **Administrative (GICS) vs. economic boundaries:** e.g. Amazon is GICS Consumer "
        "Discretionary while its platform/AWS economics are taught in the Information Technology "
        "sector module; `sector-information-technology.z1.1` states this explicitly "
        "(repository-documented boundary, not this export's inference)."
    )
    out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# 04 -- SOURCE KNOWLEDGE OVERVIEW
# ---------------------------------------------------------------------------

def render_source_overview(corpus: Corpus, filtered: FilteredView) -> str:
    out = ["# Source Knowledge Overview", "",
           "Summary of the source-derived (dossier) knowledge actually present in the "
           "repository, organized by module then by source. This section only states "
           "what repository artifacts support. A source being named does not mean the "
           "underlying book was fully read or dissected -- see the per-source coverage "
           "classification and 06_SOURCE_COVERAGE_AND_GAPS.md.", ""]

    out.append("## What counts as which layer")
    out.append("")
    out.append(
        "- Canonical graph content -- content/modules/*/zones/*.json node text "
        "(quick_definition, explainer_covers). Authoritative regardless of source coverage.\n"
        "- Dossier content -- research_dossiers/<module>/ artifacts: source manifests, "
        "concept inventories, chapter/TOC extraction notes, honesty registers. Working "
        "material from the authoring process, not canonical, but repository-resident evidence.\n"
        "- Lesson content -- content/lessons/*.json. Teaching-layer text, exists only "
        "for the fixed-income module as of this export.\n"
        "- Architecture notes -- docs/*.md, docs/decisions/*.md. Process and design "
        "rationale, not finance content.\n"
        "- This export's synthesis -- anything in this package assembled from more than "
        "one of the above is labeled explicitly (e.g. 'Repository-supported synthesis')."
    )
    out.append("")

    if not filtered.dossier_module_slugs:
        out.append("No modules in this package's scope have a research_dossiers/ directory. "
                   "All knowledge in this package for these modules comes from canonical graph text.")
        out.append("")
        return "\n".join(out)

    modules_without_dossier = [m for m in filtered.modules if m not in corpus.dossiers]
    if modules_without_dossier:
        out.append(f"**Modules in this package with no dossier at all:** "
                   f"{', '.join(modules_without_dossier)} -- canonical graph text only.")
        out.append("")

    for slug in filtered.dossier_module_slugs:
        dossier = corpus.dossiers[slug]
        m = corpus.modules[slug]
        out.append(f"## {m['title']} (`{slug}`)")
        out.append("")
        out.append(f"Dossier: `research_dossiers/{slug}/` (convention {dossier.convention or 'unrecognized'}). "
                   f"{len(dossier.artifact_files)} substantive artifact file(s) indexed; "
                   f"{len(dossier.raw_extraction_files)} raw-extraction file(s) exist (indexed by "
                   f"existence only, never copied into this package); "
                   f"{len(dossier.excluded_binary_files)} binary source file(s) (PDF/HTML filings) "
                   f"present in the repository and deliberately excluded from this export.")
        out.append("")
        my_sources = sorted(
            (s for s in corpus.sources.values() if slug in s.modules),
            key=lambda s: (-{"deep": 4, "partial": 3, "citation_only": 2, "metadata_only": 1, "unknown": 0}[s.coverage], s.title),
        )
        rows = []
        for s in my_sources:
            ev = s.per_module_evidence.get(slug, {})
            rows.append([
                s.source_id, s.title, s.coverage,
                ev.get("extraction_status") or "n/a",
                ev.get("concept_inventory_hits", 0),
                ev.get("chapter_heading_count", 0),
            ])
        if rows:
            out.append(md_table(
                ["Source ID", "Title", "Coverage", "Extraction status", "Concept-inventory hits", "Chapter/section headings recovered"],
                rows,
            ))
            out.append("")
        for s in my_sources:
            ev = s.per_module_evidence.get(slug, {})
            lb = [n for n in s.load_bearing_notes if n.startswith(f"[{slug}]")]
            concepts_here = sorted({c["term"] for c in s.concept_links if c["module"] == slug})
            out.append(f"**{s.title}** (`sources/{s.source_id}.md`) -- coverage: **{s.coverage}**.")
            if lb:
                out.append(f"- Repository-authored scope note: {lb[0].split(']', 1)[1].strip()}")
            if concepts_here:
                out.append(f"- Concepts this source is cited for in the concept inventory: "
                           f"{', '.join(concepts_here[:15])}{' more' if len(concepts_here) > 15 else ''}")
            if ev.get("status_detail"):
                out.append(f"- Extraction note: {ev['status_detail']}")
            out.append("")
        out.append("")

    return "\n".join(out)


# ---------------------------------------------------------------------------
# 05 -- CONCEPT SOURCE CROSSWALK
# ---------------------------------------------------------------------------

def render_crosswalk(corpus: Corpus, filtered: FilteredView) -> str:
    out = ["# Concept to Source Crosswalk", "",
           "Navigable connections between global concepts, modules, sources, and "
           "lessons. Every connection states its provenance. Concept-to-source links "
           "come from research_dossiers/<module>/Concept_Inventory.csv "
           "(also_appears_as_corpus_term column) or, for the one dossier using the "
           "markdown-table convention, from grep-derived G-id mentions in "
           "04_INHERITANCE_LEDGER.md. These are evidence-based, not editorially "
           "curated -- a mapping means a dossier working file cited both the term and "
           "the global ID in the same context, not that an architect manually confirmed "
           "the match. Treat rows without a 'high' confidence as uncertain.", ""]

    out.append("## Globals with at least one source link")
    out.append("")
    rows = []
    for g in filtered.globals:
        links = sorted({(rec.source_id, rec.title, link["confidence"])
                         for rec in corpus.sources.values()
                         for link in rec.concept_links if link["global_id"] == g["id"]})
        if not links:
            continue
        link_s = "; ".join(f"{sid} ({conf or 'unrated'})" for sid, title, conf in links)
        rows.append([g["id"], g["term"], link_s])
    if rows:
        out.append(md_table(["Global", "Term", "Source links (confidence)"], rows))
    else:
        out.append("_No evidence-based global-to-source links found in this package's scope._")
    out.append("")

    out.append("## Modules to sources")
    out.append("")
    rows = []
    for slug in filtered.modules:
        srcs = sorted((s for s in corpus.sources.values() if slug in s.modules), key=lambda s: s.title)
        if srcs:
            rows.append([slug, ", ".join(f"{s.source_id} ({s.coverage})" for s in srcs)])
    if rows:
        out.append(md_table(["Module", "Sources (coverage)"], rows))
    else:
        out.append("_No modules in scope have an associated dossier._")
    out.append("")

    out.append("## Lessons to canonical concepts")
    out.append("")
    rows = []
    for lesson in filtered.lessons:
        concepts = sorted(set(lesson.get("teaches", [])) | set(lesson.get("connects", [])))
        rows.append([lesson["id"], lesson["title"], ", ".join(concepts)])
    if rows:
        out.append(md_table(["Lesson", "Title", "Concepts taught/connected"], rows))
    else:
        out.append("_No lessons in this package's scope._")
    out.append("")

    out.append("## Concepts to documented gaps")
    out.append("")
    rows = []
    for gap in filtered.gaps:
        node = corpus.nodes_by_id.get(gap["node_id"], {})
        related_globals = ", ".join(c["ref"] for c in node.get("connects_to", []) if c["ref"].startswith("G"))
        rows.append([gap["node_id"], gap["kind"], gap["note"][:140], gap.get("needed_source") or "", related_globals])
    if rows:
        out.append(md_table(["Node", "Gap kind", "Note", "Needed source", "Related globals (via connects_to)"], rows))
    else:
        out.append("_No gaps recorded in this package's scope._")
    out.append("")

    out.append("## Uncertain mappings (marked, not confirmed)")
    out.append("")
    out.append(
        "Any concept-to-source row above with confidence 'low' or blank is a string/context "
        "co-occurrence in a dossier working file, not a confirmed editorial decision. The "
        "sector-consumer-discretionary dossier's 04_INHERITANCE_LEDGER.md explicitly "
        "labels its own G-id hits as 'heuristic; often collisions' -- treat any crosswalk row "
        "sourced from that file the same way. Verify against the actual node text in "
        "modules/<slug>.md before relying on a crosswalk row for a specific claim."
    )
    out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# 06 -- SOURCE COVERAGE AND GAPS
# ---------------------------------------------------------------------------

def render_coverage_and_gaps(corpus: Corpus, filtered: FilteredView) -> str:
    out = ["# Source Coverage and Gaps", "",
           "The honesty document. Read this before assuming this package reflects "
           "someone who deeply read the underlying source corpus -- in most cases it "
           "does not, and this file says exactly where that is and is not true.", ""]

    out.append("## Coverage classification method")
    out.append("")
    out.append(
        "Each source is scored from repository evidence: extraction status recorded in "
        "the dossier's Source Manifest ('clean' / 'partial' / 'poor' / 'not provided'), "
        "the number of Concept_Inventory rows citing the source, the number of chapter/"
        "section headings recovered, and whether a dedicated curated extract file exists. "
        "See `classify_coverage()` / `SourceRecord.finalize()` in "
        "`pipeline/export/export_portable_finance_knowledge.py` for the exact scoring "
        "rule -- it is disclosed, not hidden. Categories, from strongest to weakest "
        "evidence:\n\n"
        "- **deep** -- substantial source-specific material (manifest + concept inventory "
        "+ chapter/TOC notes, or a dedicated extract file).\n"
        "- **partial** -- some meaningful material, incomplete or uneven.\n"
        "- **citation_only** -- named and lightly referenced, no substantial dossier notes.\n"
        "- **metadata_only** -- identified (title/author) but with little or no extracted "
        "knowledge (commonly: the source file was never available -- 'not provided').\n"
        "- **unknown** -- insufficient evidence to classify reliably.\n\n"
        "No source in this package is ever labeled 'complete,' 'fully absorbed,' or "
        "'entire book captured' -- the repository does not document that conclusion for "
        "any source, so this export does not claim it either."
    )
    out.append("")

    by_cov = defaultdict(list)
    for sid in filtered.source_ids:
        by_cov[corpus.sources[sid].coverage].append(corpus.sources[sid])
    out.append("## Sources by coverage category")
    out.append("")
    for cov in COVERAGE_CATEGORIES:
        srcs = sorted(by_cov.get(cov, []), key=lambda s: s.title)
        out.append(f"### {cov} ({len(srcs)})")
        out.append("")
        if not srcs:
            out.append("_None in this package's scope._")
            out.append("")
            continue
        for s in srcs:
            paths = ", ".join(f"`{p}`" for p in sorted(s.evidence_paths))
            out.append(f"- **{s.title}** (`{s.source_id}`, modules: {', '.join(sorted(s.modules))}) "
                       f"-- {s.coverage_rationale} Evidence paths: {paths if paths else '(manifest entry only)'}.")
        out.append("")

    out.append("## Modules with no source dossier at all")
    out.append("")
    no_dossier = [m for m in filtered.modules if m not in corpus.dossiers]
    if no_dossier:
        out.append(
            "These modules have canonical graph content only -- no `research_dossiers/` "
            "directory exists for them in the repository. Any book/author names that appear "
            "in `docs/architecture.md`'s planning notes (e.g. the 'Book Library' list) are "
            "**aspirational reading lists from early project planning, not evidence of "
            "extraction** -- they are not treated as sources with repository coverage in "
            "this package.\n"
        )
        for m in no_dossier:
            rwl_nodes = [n for n in corpus.nodes_by_module.get(m, []) if n.get("real_world_layer")]
            rwl_note = (
                f" -- {len(rwl_nodes)} node(s) carry an inline `real_world_layer` citation "
                f"(e.g. a textbook chapter reference in node prose) even without a formal "
                f"dossier; these are informal, per-node citations, not a systematic source "
                f"crosswalk, and are not classified with a coverage category in this package."
                if rwl_nodes else ""
            )
            out.append(f"- `{m}` -- {corpus.modules[m]['title']}{rwl_note}")
    else:
        out.append("_All modules in this package's scope have a dossier._")
    out.append("")

    out.append("## Known missing / unavailable sources")
    out.append("")
    missing_notes = []
    for s in corpus.sources.values():
        if s.coverage == "metadata_only" and s.modules & filtered.module_set:
            missing_notes.append(f"- **{s.title}** ({', '.join(sorted(s.modules & filtered.module_set))}) -- "
                                 f"{s.coverage_rationale}")
    out.extend(missing_notes if missing_notes else ["_None identified in this package's scope._"])
    out.append("")

    out.append("## Concepts with thin sourcing")
    out.append("")
    out.append("Globals in scope with zero evidence-based source links (see "
               "`05_CONCEPT_SOURCE_CROSSWALK.md`) -- canonically defined, but with no "
               "dossier-linked source backing found by this export:")
    out.append("")
    linked_gids = {link["global_id"] for rec in corpus.sources.values() for link in rec.concept_links}
    unlinked = [g for g in filtered.globals if g["id"] not in linked_gids]
    out.append(f"{len(unlinked)} of {len(filtered.globals)} globals in scope have no evidence-based "
               f"source link. This is expected and not itself a defect: most modules in this "
               f"corpus have no dossier at all, and even within dossiered modules the concept "
               f"inventory only captures a sample of terms that came up during source extraction, "
               f"not a systematic mapping of every global.")
    out.append("")

    out.append("## Source knowledge present in dossiers but not clearly represented canonically")
    out.append("")
    out.append(
        "Dossier concept inventories name many candidate terms (e.g. 'take rate,' "
        "'fulfillment network,' 'trading up / New Luxury,' 'reverse brand positioning' in "
        "the Consumer Discretionary dossier's `03_CONCEPT_INVENTORY.md`) that were surfaced "
        "during source extraction but have **no corresponding global or zone node** in the "
        "canonical graph -- the dossier itself calls this 'a menu for the architect, not mint "
        "decisions.' See each dossier's inheritance/inventory file for the full candidate "
        "list; this package does not re-list every candidate term to avoid implying they are "
        "canonical concepts when they are not."
    )
    out.append("")

    out.append("## Original-source material still needed for deeper future research")
    out.append("")
    binaries_by_module = defaultdict(int)
    for slug in filtered.dossier_module_slugs:
        binaries_by_module[slug] = len(corpus.dossiers[slug].excluded_binary_files)
    for slug, n in binaries_by_module.items():
        if n:
            out.append(f"- `{slug}`: {n} original PDF/HTML source file(s) exist in the repository "
                       f"under `research_dossiers/{slug}/_source_pdfs/` or `_source_filings/` "
                       f"(paths only -- never copied into this package). Full re-extraction would "
                       f"be needed for anything beyond what the dossier's concept inventory and "
                       f"chapter notes already capture.")
    out.append("")
    out.append(
        "For modules with **no dossier at all**, the only path to deeper source coverage is a "
        "new source-ingestion pass (out of scope for this export milestone) -- this package "
        "cannot manufacture source depth that was never authored into the repository."
    )
    out.append("")

    out.append("## Current structural and content gaps already documented by the repository")
    out.append("")
    out.append(f"{len(filtered.gaps)} node-level structured gap(s) in this package's scope "
               f"(kind `source` or `recency`, see `indexes/gap_index.md` for the full list). "
               f"Additionally, `docs/MIGRATION_DEFECTS.md` documents repository-level open "
               f"backlog items not tied to a single node -- unhomed cross-module concepts "
               f"(moat/durable competitive advantage, operating leverage, TAM, commodities as "
               f"an asset class) and known multi-`home_of` globals. These are process/backlog "
               f"items, not this export's invention -- see that file in the repository for the "
               f"authoritative, current list.")
    out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# 07 -- FUTURE PROJECT STARTER PROMPT
# ---------------------------------------------------------------------------

def render_starter_prompt(corpus: Corpus, filtered: FilteredView) -> str:
    module_list = ", ".join(filtered.modules)
    return f"""# Future Project Starter Prompt

Copy everything below the line into a new Claude or ChatGPT project, fill in
the fields, and attach the files this file's header recommends (see
`00_READ_ME_FIRST.md` for the exact upload sets).

---

You have been given a **generated finance knowledge library** exported from
a structured educational knowledge graph (modules: {module_list}). Treat it
as **background material, not the project itself, and not a boundary on
what you're allowed to think about.** Use it as a foundation to build on,
not a cage to stay inside.

Ground rules for this session:

1. **Identify what's relevant** before answering: which modules, globals
   (`G<n>`), zone nodes (`<module>.z<zone>.<n>`), lessons, sources, and
   documented relationships in the library actually bear on my question.
   Cite them by ID and repository path when you use them.
2. **Preserve the library's terminology and distinctions exactly** --
   do not flatten public credit vs. private credit, rates risk vs. credit
   risk, or any disambiguation family (`disambiguate_with` pairs) into
   generic language. If two concepts are kept separate in the library,
   keep them separate in your answer.
3. **Tag every substantive claim with its evidence category:**
   - `A. Attached-library knowledge` -- cite the ID/path.
   - `B. New external research or user-provided evidence` -- cite what I
     gave you or what you retrieved.
   - `C. Model inference or synthesis` -- your own reasoning, clearly
     flagged as such, especially multi-step causal chains.
4. **Never claim current facts from this library.** Everything in it is a
   snapshot as of a specific commit and may be dated, illustrative, or
   simplified for teaching purposes. If my project needs current market
   data, rates, prices, or filings, say so explicitly and tell me what to
   go get -- do not treat library content as current.
5. **Identify gaps honestly.** Call out missing current information,
   assumptions you're making, unresolved questions, datasets I'd need,
   and prerequisite concepts I should understand before going further.
6. **Trace effects explicitly.** Where relevant, distinguish first-order
   (directly connected), second-order (one hop away), and third-order
   (crosses a module boundary) effects, citing the intermediate IDs --
   don't compress a multi-step chain into an unsupported one-line claim.
7. **Challenge weak project ideas directly.** If my framing is generic,
   under-specified, or the library supports a sharper, more specific
   framework than the one I proposed, say so and propose the sharper one.
8. **Recommend external research where the library is thin or silent** --
   check `06_SOURCE_COVERAGE_AND_GAPS.md` logic (source coverage varies a
   lot by module; most modules have no source dossier at all).
9. **Ask only genuinely necessary questions** -- don't interrogate me for
   information you can reasonably infer or that doesn't change your first
   answer.

## Project intake

```
Project idea:
Core question:
Desired final deliverable:
Target audience:
Markets, companies, sectors, or countries:
Time horizon:
Available data:
External sources already collected:
Preferred tools:
Deadline:
Constraints:
What would make this project differentiated:
```

## Required shape of your first response

1. **Interpretation of the idea** -- restate it in your own words, flag
   ambiguity.
2. **Relevant attached-library knowledge** -- modules/globals/nodes/
   lessons/sources that bear on this, cited by ID.
3. **Missing knowledge and current-data needs** -- what the library can't
   give you and where to get it.
4. **Proposed project structure** -- the shape of the deliverable.
5. **Analytical framework** -- the specific framework this project should
   use, preferring library-supported specificity over generic frameworks
   when the library supports one.
6. **Research plan** -- concrete steps, in order.
7. **Modeling or data plan** -- what to build, what data feeds it.
8. **Key risks and failure modes** -- for the project and, where
   applicable, for the underlying thesis.
9. **Recommended immediate next action** -- the single next thing to do.

---

*(End of copyable prompt. Everything above this line is the package's own
documentation, not part of the prompt itself.)*
"""


# ---------------------------------------------------------------------------
# 08 -- EXTERNAL RESEARCH INTEGRATION GUIDE
# ---------------------------------------------------------------------------

def render_external_integration_guide(corpus: Corpus, filtered: FilteredView) -> str:
    return """# External Research Integration Guide

How to combine this package with new external research without letting the
two blur together.

## What "external" means here

Anything not generated from this repository at the commit recorded in
`manifest.json`: current market data, economic releases, central-bank
materials, company filings, earnings calls, industry reports, academic
research, geopolitical research, datasets, your own models, interview
notes, new hypotheses.

## The core rule

Keep four things separate in every downstream analysis:

1. **What the repository already establishes** -- cite `G<n>` / node IDs /
   repository paths.
2. **What new external evidence shows** -- cite the source and its date.
3. **What is inferred** -- your own synthesis connecting the two.
4. **What remains uncertain** -- explicitly unresolved.

This package's own generated files follow the same discipline (see the
"Repository-supported synthesis" labeling in
`03_RESEARCH_MECHANICS_AND_CONNECTIONS.md`) -- carry it forward into your
project work rather than letting library knowledge and fresh research
silently merge into one undifferentiated narrative.

## Evidence ledger template

Use one entry per claim or hypothesis your project depends on:

```
Claim or hypothesis:
Evidence source:
Evidence date:
Library concept IDs:
Relevant module or node:
Direct evidence or inference:
Confidence:
Contradictory evidence:
Research still needed:
```

## Practical integration patterns

- **Updating a dated mechanic with current data.** The library explains
  *how* a mechanism works (e.g. how duration relates price and yield,
  `G` IDs in `fixed-income`); external data supplies *current levels*
  (today's yield curve, today's spreads). Never let the library's
  illustrative numbers stand in for live data.
- **Extending sector coverage.** Where `06_SOURCE_COVERAGE_AND_GAPS.md`
  shows a module has thin or absent source coverage, external research is
  not optional -- it's the primary source, and the library is only
  vocabulary/structure.
- **Company- or filing-specific work.** The library's sector dossiers
  (where they exist) cite specific 10-Ks as of specific fiscal years --
  always re-pull the current filing rather than trusting a dossier's
  cited figures for anything time-sensitive.
- **Cross-checking terminology.** Before importing an external report's
  vocabulary into a project, check `02_MASTER_FINANCE_LIBRARY.md`'s
  global directory and `03_RESEARCH_MECHANICS_AND_CONNECTIONS.md`'s
  disambiguation families -- external sources often use looser or
  conflicting terminology than this corpus's deliberately disambiguated
  concepts.

## What this package cannot do

It cannot tell you what changed since its commit, cannot verify a current
figure, and cannot resolve a documented gap (`06_SOURCE_COVERAGE_AND_GAPS.md`)
by itself. Treat every "gap" or "metadata_only" / "citation_only" source
classification as a to-do list for external research, not as something
this package will eventually fill in on its own.
"""


# ---------------------------------------------------------------------------
# Indexes
# ---------------------------------------------------------------------------

def render_module_index(corpus: Corpus, filtered: FilteredView) -> str:
    rows = []
    for slug in filtered.modules:
        m = corpus.modules[slug]
        rows.append([m.get("build_order"), m["title"], slug, m.get("kind"),
                     len(corpus.nodes_by_module.get(slug, [])),
                     m.get("derived", {}).get("globals_contributed", 0),
                     "yes" if slug in corpus.dossiers else "no"])
    rows.sort(key=lambda r: r[0] if isinstance(r[0], int) else 999)
    out = ["# Module Index", "",
           md_table(["Build order", "Title", "Slug", "Kind", "Zone nodes", "Globals contributed", "Has dossier"], rows),
           ""]
    return "\n".join(out)


def render_concept_index(corpus: Corpus, filtered: FilteredView) -> str:
    rows = []
    for g in filtered.globals:
        rows.append([g["id"], g["term"], g.get("home_module"), g.get("category"),
                     len(corpus.inbound.get(g["id"], []))])
    out = ["# Concept (Global) Index", "",
           f"{len(rows)} globals in this package's scope, sorted by ID.", "",
           md_table(["ID", "Term", "Home module", "Category", "Inbound edges (full graph)"], rows),
           ""]
    return "\n".join(out)


def render_source_index(corpus: Corpus, filtered: FilteredView) -> str:
    rows = []
    for sid in filtered.source_ids:
        s = corpus.sources[sid]
        rows.append([sid, s.title, s.author or "", ", ".join(sorted(s.modules)), s.coverage])
    out = ["# Source Index", "",
           md_table(["Source ID", "Title", "Author", "Modules", "Coverage"], rows) if rows else
           "_No sources in this package's scope._",
           ""]
    return "\n".join(out)


def render_relationship_index(corpus: Corpus, filtered: FilteredView) -> str:
    kind_counts = defaultdict(int)
    for e in filtered.edges:
        kind_counts[e["kind"]] += 1
    out = ["# Relationship (Edge) Index", "",
           f"{len(filtered.edges)} edges in this package's scope.", "",
           md_table(["Kind", "Count"], sorted(kind_counts.items())), "",
           "Full machine-readable edge list: `machine/relationships.jsonl`.",
           ""]
    return "\n".join(out)


def render_lesson_index(corpus: Corpus, filtered: FilteredView) -> str:
    rows = []
    for l in filtered.lessons:
        rows.append([l["id"], l["title"], l.get("estimated_minutes", ""), len(l.get("checks", []))])
    out = ["# Lesson Index", "",
           md_table(["ID", "Title", "Estimated minutes", "Checks"], rows) if rows else
           "_No lessons in this package's scope._",
           ""]
    return "\n".join(out)


def render_gap_index(corpus: Corpus, filtered: FilteredView) -> str:
    rows = []
    for gap in sorted(filtered.gaps, key=lambda g: g["node_id"]):
        rows.append([gap["node_id"], gap["module"], gap["kind"], gap["note"][:160], gap.get("needed_source") or ""])
    out = ["# Gap Index", "",
           f"{len(rows)} node-level structured gap(s) in this package's scope.", "",
           md_table(["Node", "Module", "Kind", "Note", "Needed source"], rows) if rows else
           "_No gaps in this package's scope._",
           ""]
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Module files
# ---------------------------------------------------------------------------

def render_node_block(corpus: Corpus, n: dict) -> str:
    lines = [f"#### `{n['id']}` -- {n['title']}",
              f"*Zone {n['zone']}.{n['ordinal']} -- tag: `{n.get('tag')}`"
              + (f" -- global home: `{n['global_id']}`" if n.get("global_id") else "")
              + (f" -- hosts: {', '.join(n.get('hosts_globals', []))}" if n.get("hosts_globals") else "")
              + "*",
              "",
              f"**Quick definition:** {n['quick_definition']}",
              ""]
    if n.get("explainer_covers"):
        lines.append("**Explainer:**")
        for b in n["explainer_covers"]:
            lines.append(f"- {b}")
        lines.append("")
    if n.get("real_world_layer"):
        lines.append(f"**Real-world layer:** {n['real_world_layer']}")
        lines.append("")
    if n.get("connects_to"):
        refs = ", ".join(f"`{c['ref']}`" + (f" ({c['note']})" if c.get("note") else "") for c in n["connects_to"])
        lines.append(f"**Connects to:** {refs}")
        lines.append("")
    if n.get("gaps"):
        for g in n["gaps"]:
            lines.append(f"**GAP ({g['kind']}):** {g['note']}" + (f" (needed: {g['needed_source']})" if g.get("needed_source") else ""))
        lines.append("")
    return "\n".join(lines)


def render_module_md(corpus: Corpus, filtered: FilteredView, slug: str) -> str:
    m = corpus.modules[slug]
    nodes = corpus.nodes_by_module.get(slug, [])
    d = m.get("derived", {})
    out = [f"# {m['title']} (`{slug}`)", "",
           f"Kind: `{m.get('kind')}` -- Build order: {m.get('build_order')} -- "
           f"Status: {m.get('status', 'mapped')} -- Visibility: {m.get('visibility', 'active')} -- "
           f"Zone nodes: {len(nodes)} -- Globals contributed: {d.get('globals_contributed', 0)} "
           f"({d.get('global_range', 'n/a')})", ""]

    out.append("## Purpose and boundaries")
    out.append("")
    out.append(
        "This module's canonical scope is defined by its five zones below and the globals "
        "it contributes (see `content/modules/" + slug + "/module.json`). No purpose "
        "statement is invented here beyond the corpus's own zone titles and opening node text."
    )
    out.append("")

    out.append("## Zones and local nodes")
    out.append("")
    for z in m.get("zones", []):
        zn = [n for n in nodes if n.get("zone") == z["zone"]]
        out.append(f"### Zone {z['zone']} -- {z['title']}" + (f" (front door: `{z['front_door']}`)" if z.get("front_door") else ""))
        out.append("")
        for n in sorted(zn, key=lambda x: x["ordinal"]):
            out.append(render_node_block(corpus, n))

    globals_reused = d.get("globals_reused", [])
    if globals_reused:
        out.append("## Globals reused from other modules")
        out.append("")
        for gid in globals_reused:
            g = corpus.globals_by_id.get(gid)
            if g:
                out.append(f"- `{gid}` **{g['term']}** (home: `{g.get('home_module')}`) -- {g['quick_definition']}")
        out.append("")

    deps = corpus.module_dependencies.get(slug, {})
    if deps:
        out.append("## Outbound cross-module relationships")
        out.append("")
        for target, count in sorted(((k, v) for k, v in deps.items() if k != "global"), key=lambda kv: -kv[1]):
            out.append(f"- -> `{target}` ({count} reference edge(s))")
        out.append("")

    inbound_from_other = defaultdict(int)
    for n in nodes:
        for e in corpus.inbound.get(n.get("global_id") or "", []):
            src_mod = e["from"].split(".")[0]
            if src_mod != slug:
                inbound_from_other[src_mod] += 1
    if inbound_from_other:
        out.append("## Inbound cross-module relationships (into globals homed here)")
        out.append("")
        for src_mod, count in sorted(inbound_from_other.items(), key=lambda kv: -kv[1]):
            out.append(f"- <- `{src_mod}` ({count} reference edge(s) into this module's home globals)")
        out.append("")

    prereq_entries = corpus.prerequisites.get("modules", {}).get(slug, [])
    if prereq_entries:
        out.append("## Prerequisites (experimental, non-canonical)")
        out.append("")
        out.append("`graph/prerequisites.json` marks this data experimental -- suggestions "
                   "only, not enforced course order.")
        out.append("")
        for entry in prereq_entries[:15]:
            prereqs = ", ".join(p["prerequisite"] for p in entry.get("suggested_prerequisites", []))
            out.append(f"- `{entry['node']}` <- {prereqs}")
        if len(prereq_entries) > 15:
            out.append(f"- ... {len(prereq_entries) - 15} more (see `graph/prerequisites.json` in the repository)")
        out.append("")

    mod_lessons = [l for l in corpus.lessons if any(nid.startswith(slug + ".") for nid in l.get("draws_on", []))]
    if mod_lessons:
        out.append("## Related lessons and assessments")
        out.append("")
        for l in mod_lessons:
            has_assess = "yes" if l["id"] in corpus.assessments else "no"
            out.append(f"- `{l['id']}` -- {l['title']} (assessment items: {has_assess})")
        out.append("")

    out.append("## Source references and dossier summary")
    out.append("")
    out.append(_module_source_summary(corpus, slug))
    out.append("")

    gaps = [g for n in nodes for g in n.get("gaps", [])]
    out.append(f"## Structured gaps ({len(gaps)})")
    out.append("")
    if gaps:
        for n in nodes:
            for g in n.get("gaps", []):
                out.append(f"- `{n['id']}` ({g['kind']}): {g['note']}" +
                           (f" (needed: {g['needed_source']})" if g.get("needed_source") else ""))
    else:
        out.append("_None recorded on this module's nodes._")
    out.append("")

    out.append("## Related modules")
    out.append("")
    related = sorted(set(deps.keys()) - {"global"} | {
        src for src, tgts in corpus.module_dependencies.items() if slug in tgts and src != slug
    })
    out.append(", ".join(f"`{r}`" for r in related) if related else "_None recorded._")
    out.append("")
    return "\n".join(out)


def render_module_json(corpus: Corpus, slug: str) -> dict:
    m = corpus.modules[slug]
    nodes = corpus.nodes_by_module.get(slug, [])
    deps = corpus.module_dependencies.get(slug, {})
    mod_lessons = [l["id"] for l in corpus.lessons if any(nid.startswith(slug + ".") for nid in l.get("draws_on", []))]
    gaps = [{"node_id": n["id"], **g} for n in nodes for g in n.get("gaps", [])]
    my_sources = sorted((s.source_id for s in corpus.sources.values() if slug in s.modules))
    return {
        "slug": slug,
        "title": m["title"],
        "kind": m.get("kind"),
        "build_order": m.get("build_order"),
        "status": m.get("status", "mapped"),
        "visibility": m.get("visibility", "active"),
        "zones": m.get("zones", []),
        "derived": m.get("derived", {}),
        "nodes": nodes,
        "outbound_module_dependencies": {k: v for k, v in deps.items() if k != "global"},
        "related_lessons": mod_lessons,
        "has_dossier": slug in corpus.dossiers,
        "source_ids": my_sources,
        "gaps": gaps,
        "provenance_paths": sorted({rp(corpus.root / "content/modules" / slug / "module.json")} |
                                    {rp(corpus.root / "content/modules" / slug / "zones" / f"z{n['zone']}.json") for n in nodes}),
    }


# ---------------------------------------------------------------------------
# Source files
# ---------------------------------------------------------------------------

def render_source_md(corpus: Corpus, source_id: str) -> str:
    s = corpus.sources[source_id]
    out = [f"# {s.title}", "", f"Stable export ID: `{source_id}` (not a canonical repository ID -- "
           "the repository does not assign source IDs today).", ""]
    out.append(f"- **Author/institution:** {s.author or 'unknown'}")
    out.append(f"- **Source type:** {s.source_type or 'unknown'}")
    out.append(f"- **Associated modules:** {', '.join(sorted(s.modules))}")
    out.append(f"- **Coverage classification:** **{s.coverage}**")
    out.append("")
    out.append(f"**Rationale:** {s.coverage_rationale}")
    out.append("")

    out.append("## Available repository artifacts")
    out.append("")
    for p in sorted(s.evidence_paths):
        out.append(f"- `{p}`")
    if s.excluded_binaries:
        out.append("")
        out.append("Original binary source file(s) present but excluded from this package "
                   "(never copied -- path only):")
        for p in sorted(s.excluded_binaries):
            out.append(f"- `{p}`")
    out.append("")

    out.append("## Per-module extraction evidence")
    out.append("")
    rows = []
    for mod, ev in sorted(s.per_module_evidence.items()):
        rows.append([mod, ev.get("extraction_status") or "n/a", ev.get("chapter_heading_count", 0),
                     ev.get("concept_inventory_hits", 0), "yes" if ev.get("has_extract_file") else "no"])
    out.append(md_table(["Module", "Extraction status", "Chapter/section headings", "Concept-inventory hits", "Dedicated extract file"], rows))
    out.append("")

    if s.load_bearing_notes:
        out.append("## Repository-authored scope notes")
        out.append("")
        for n in s.load_bearing_notes:
            out.append(f"- {n}")
        out.append("")

    if s.concept_links:
        out.append("## Associated canonical concepts (evidence-based, see crosswalk for confidence)")
        out.append("")
        seen = set()
        for link in sorted(s.concept_links, key=lambda l: l["global_id"]):
            key = (link["global_id"], link["module"])
            if key in seen:
                continue
            seen.add(key)
            g = corpus.globals_by_id.get(link["global_id"])
            term = g["term"] if g else link["term"]
            out.append(f"- `{link['global_id']}` **{term}** (confidence: {link['confidence'] or 'unrated'}, "
                       f"via {link['module']} concept inventory)")
        out.append("")

    if s.honesty_notes:
        out.append("## Caveats and honesty-register notes")
        out.append("")
        for n in s.honesty_notes[:15]:
            out.append(f"- {n}")
        out.append("")

    out.append("## Unresolved extraction gaps")
    out.append("")
    if s.coverage in ("metadata_only", "citation_only", "unknown"):
        out.append(f"This source's coverage is **{s.coverage}** -- treat any claim requiring "
                   f"deep source knowledge of this title as unsupported by the repository. "
                   f"{s.coverage_rationale}")
    else:
        out.append("No additional unresolved gaps beyond what is listed above in caveats and "
                   "per-module evidence.")
    out.append("")
    return "\n".join(out)


def render_source_json(corpus: Corpus, source_id: str) -> dict:
    s = corpus.sources[source_id]
    return {
        "source_id": source_id,
        "title": s.title,
        "author": s.author,
        "source_type": s.source_type,
        "associated_modules": sorted(s.modules),
        "coverage": s.coverage,
        "coverage_rationale": s.coverage_rationale,
        "evidence_paths": sorted(s.evidence_paths),
        "excluded_binary_paths": sorted(s.excluded_binaries),
        "per_module_evidence": s.per_module_evidence,
        "load_bearing_notes": s.load_bearing_notes,
        "concept_links": s.concept_links,
        "honesty_notes": s.honesty_notes,
    }


# ---------------------------------------------------------------------------
# Machine-readable outputs
# ---------------------------------------------------------------------------

def build_corpus_json(corpus: Corpus, filtered: FilteredView, git_sha: str, module_filter: list[str] | None) -> dict:
    return {
        "metadata": {
            "schema_version": SCHEMA_VERSION,
            "repository_commit_sha": git_sha,
            "module_filter": module_filter,
            "generator": "pipeline/export/export_portable_finance_knowledge.py",
        },
        "counts": counts_block(corpus, filtered),
        "modules": [render_module_json(corpus, s) for s in filtered.modules],
        "globals": filtered.globals,
        "nodes": filtered.nodes,
        "lessons": filtered.lessons,
        "assessments": [filtered.assessments[lid] for lid in sorted(filtered.assessments)],
        "paths": filtered.paths,
        "sources": [render_source_json(corpus, sid) for sid in filtered.source_ids],
        "relationships": filtered.edges,
        "gaps": filtered.gaps,
        "known_defects": [
            "26 pre-existing globals (G1-G263) have multiple home_of edges (see docs/MIGRATION_DEFECTS.md).",
            "Unhomed cross-module concepts remain OPEN: moat/durable competitive advantage, "
            "operating leverage, TAM/addressable market, commodities as an asset class "
            "(docs/MIGRATION_DEFECTS.md sections G-I).",
            "graph/prerequisites.json is explicitly marked experimental by the repository's own tooling.",
        ],
    }


def build_knowledge_records(corpus: Corpus, filtered: FilteredView) -> list[dict]:
    records = []

    for g in filtered.globals:
        records.append({
            "record_id": f"global:{g['id']}",
            "record_type": "global",
            "title": g["term"],
            "module_slug": g.get("home_module"),
            "canonical_ids": [g["id"]],
            "summary": g["quick_definition"],
            "content": g["quick_definition"],
            "source_ids": sorted({rec.source_id for rec in corpus.sources.values()
                                   if any(l["global_id"] == g["id"] for l in rec.concept_links)}),
            "related_ids": g.get("disambiguate_with", []),
            "provenance_paths": [rp(corpus.root / "content/glossary/globals.json")],
            "coverage_status": "canonical",
            "tags": [g.get("category")] if g.get("category") else [],
        })

    for n in filtered.nodes:
        content = " ".join(n.get("explainer_covers", []))
        records.append({
            "record_id": f"node:{n['id']}",
            "record_type": "local_node",
            "title": n["title"],
            "module_slug": n["module"],
            "canonical_ids": [n["id"]] + ([n["global_id"]] if n.get("global_id") else []),
            "summary": n["quick_definition"],
            "content": content,
            "source_ids": [],
            "related_ids": [c["ref"] for c in n.get("connects_to", [])],
            "provenance_paths": [rp(corpus.root / "content/modules" / n["module"] / "zones" / f"z{n['zone']}.json")],
            "coverage_status": n.get("status", "mapped"),
            "tags": [n.get("tag")] if n.get("tag") else [],
        })

    for l in filtered.lessons:
        content = " ".join(scr.get("body", "") for scr in l.get("screens", []) if scr.get("body"))
        draws_on_nodes = [d for d in l.get("draws_on", []) if not d.startswith("G")]
        lesson_module = draws_on_nodes[0].split(".")[0] if draws_on_nodes else None
        records.append({
            "record_id": f"lesson:{l['id']}",
            "record_type": "lesson",
            "title": l["title"],
            "module_slug": lesson_module,
            "canonical_ids": [l["id"]] + l.get("teaches", []),
            "summary": (l.get("screens", [{}])[0] or {}).get("body", "")[:280],
            "content": content,
            "source_ids": [],
            "related_ids": l.get("draws_on", []) + l.get("connects", []),
            "provenance_paths": [rp(corpus.root / "content/lessons" / f"{l['id']}.json")],
            "coverage_status": l.get("status", "authored"),
            "tags": [],
        })

    for lid, doc in sorted(filtered.assessments.items()):
        for item in doc.get("items", []):
            explanations = " ".join(o.get("explanation", "") for o in item.get("options", []))
            records.append({
                "record_id": f"assessment_item:{item['id']}",
                "record_type": "assessment_explanation",
                "title": item.get("stem", "")[:120],
                "module_slug": None,
                "canonical_ids": [item["id"]] + item.get("concept_ids", []),
                "summary": item.get("stem", ""),
                "content": explanations,
                "source_ids": [],
                "related_ids": item.get("concept_ids", []),
                "provenance_paths": [rp(corpus.root / "content/assessments" / f"{lid}.items.json")],
                "coverage_status": "authored",
                "tags": [item.get("type")] if item.get("type") else [],
            })

    for slug in filtered.dossier_module_slugs:
        dossier = corpus.dossiers[slug]
        chap_path = dossier.path / CONVENTION_A_FILES["chapter_summaries"]
        if dossier.convention == "A" and chap_path.exists():
            current_title = None
            current_heading = None
            buf = []
            seen_record_ids: dict[str, int] = {}
            def flush():
                if current_title and current_heading and buf:
                    base_id = f"chapter_summary:{slug}:{slugify(current_title)}:{slugify(current_heading)}"
                    seen_record_ids[base_id] = seen_record_ids.get(base_id, 0) + 1
                    n = seen_record_ids[base_id]
                    record_id = base_id if n == 1 else f"{base_id}-{n}"
                    records.append({
                        "record_id": record_id,
                        "record_type": "source_chapter_summary",
                        "title": f"{current_title} -- {current_heading}",
                        "module_slug": slug,
                        "canonical_ids": [],
                        "summary": current_heading,
                        "content": " ".join(buf)[:600],
                        "source_ids": [],
                        "related_ids": [],
                        "provenance_paths": [rp(chap_path)],
                        "coverage_status": "raw_extraction_heading",
                        "tags": ["auto_extracted_heading"],
                    })
            for line in read_text(chap_path).splitlines():
                m1 = re.match(r"## (.+)", line)
                m2 = re.match(r"### (.+?)(?:\s*\(p\.\d+\))?$", line)
                if m1:
                    flush()
                    current_title, current_heading, buf = m1.group(1).strip(), None, []
                elif m2:
                    flush()
                    current_heading, buf = m2.group(1).strip(), []
                elif line.strip().startswith("- "):
                    buf.append(line.strip()[2:])
            flush()

        for i, row in enumerate(dossier.concept_rows):
            if not row.get("global_ids"):
                continue
            records.append({
                "record_id": f"concept_inventory:{slug}:{i}:{slugify(row['term'])}",
                "record_type": "concept_inventory_item",
                "title": row["term"],
                "module_slug": slug,
                "canonical_ids": row["global_ids"],
                "summary": row.get("definition", "")[:280],
                "content": row.get("definition", ""),
                "source_ids": [],
                "related_ids": row["global_ids"],
                "provenance_paths": [rp(dossier.path / (CONVENTION_A_FILES["concept_inventory"]
                                                          if dossier.convention == "A" else "03_CONCEPT_INVENTORY.md"))],
                "coverage_status": row.get("confidence", "unrated"),
                "tags": ["concept_inventory"],
            })

    for gap in filtered.gaps:
        records.append({
            "record_id": f"gap:{gap['node_id']}:{gap['kind']}",
            "record_type": "gap",
            "title": f"Gap on {gap['node_id']}",
            "module_slug": gap["module"],
            "canonical_ids": [gap["node_id"]],
            "summary": gap["note"][:280],
            "content": gap["note"],
            "source_ids": [],
            "related_ids": [gap["needed_source"]] if gap.get("needed_source") else [],
            "provenance_paths": [rp(corpus.root / "content/modules" / gap["module"] / "zones" /
                                     f"z{corpus.nodes_by_id.get(gap['node_id'], {}).get('zone', 0)}.json")],
            "coverage_status": gap["kind"],
            "tags": ["gap", gap["kind"]],
        })

    adr_map = {
        "adr_001": ("ADR-001", "JSON is canonical", "docs/decisions/ADR-001-json-canonical.md"),
        "adr_002": ("ADR-002", "Core-concept zone semantics", "docs/decisions/ADR-002-core-concept-zone-semantics.md"),
        "adr_003": ("ADR-003", "Sector topology", "docs/decisions/ADR-003-sector-topology.md"),
        "adr_004": ("ADR-004", "Presentation-layer separation", "docs/decisions/ADR-004-presentation-layer-separation.md"),
    }
    for key, (adr_id, title, relpath) in adr_map.items():
        if key in corpus.docs:
            first_lines = "\n".join(corpus.docs[key].splitlines()[:12])
            records.append({
                "record_id": f"adr:{adr_id}",
                "record_type": "architecture_decision",
                "title": title,
                "module_slug": None,
                "canonical_ids": [],
                "summary": title,
                "content": first_lines,
                "source_ids": [],
                "related_ids": [],
                "provenance_paths": [relpath],
                "coverage_status": "documented",
                "tags": ["adr"],
            })

    _dedupe_record_ids(records)
    records.sort(key=lambda r: r["record_id"])
    return records


def _dedupe_record_ids(records: list[dict]) -> None:
    """Defense in depth: guarantee record_id uniqueness even if a future
    record type's ID scheme collides. Mutates records in place."""
    seen: dict[str, int] = {}
    for r in records:
        base_id = r["record_id"]
        seen[base_id] = seen.get(base_id, 0) + 1
        if seen[base_id] > 1:
            r["record_id"] = f"{base_id}#{seen[base_id]}"


def build_relationships_jsonl(corpus: Corpus, filtered: FilteredView) -> list[dict]:
    out = []
    for e in filtered.edges:
        from_mod = e["from"].split(".")[0] if not e["from"].startswith("G") else None
        to_mod = e["to"].split(".")[0] if not e["to"].startswith("G") else None
        if e["from"].startswith("G"):
            from_mod = corpus.globals_by_id.get(e["from"], {}).get("home_module")
        if e["to"].startswith("G"):
            to_mod = corpus.globals_by_id.get(e["to"], {}).get("home_module")
        out.append({
            "source_id": e["from"],
            "target_id": e["to"],
            "relationship_type": e["kind"],
            "direction": "directed",
            "source_module": from_mod,
            "target_module": to_mod,
            "supporting_path": rp(corpus.root / "graph/graph.json"),
            "explanation": e.get("note"),
            "provenance": "canonical",
        })
    out.sort(key=lambda r: (r["source_id"], r["target_id"], r["relationship_type"]))
    return out


def build_source_catalog(corpus: Corpus, filtered: FilteredView) -> dict:
    return {
        "sources": [render_source_json(corpus, sid) for sid in filtered.source_ids],
        "coverage_summary": {
            cov: sorted(sid for sid in filtered.source_ids if corpus.sources[sid].coverage == cov)
            for cov in COVERAGE_CATEGORIES
        },
    }


def build_retrieval_index(corpus: Corpus, filtered: FilteredView) -> dict:
    entries = []

    def add(entry_id, kind, title, module_slug, keywords, paths):
        entries.append({
            "id": entry_id,
            "kind": kind,
            "title": title,
            "module_slug": module_slug,
            "keywords": sorted(set(k.lower() for k in keywords if k)),
            "provenance_paths": paths,
        })

    for g in filtered.globals:
        kws = [g["term"]] + g.get("aliases", []) + [g.get("category") or ""]
        add(g["id"], "global", g["term"], g.get("home_module"), kws,
            [rp(corpus.root / "content/glossary/globals.json")])

    for n in filtered.nodes:
        kws = [n["title"]] + [n["module"]]
        add(n["id"], "node", n["title"], n["module"], kws,
            [rp(corpus.root / "content/modules" / n["module"] / "zones" / f"z{n['zone']}.json")])

    for slug in filtered.modules:
        m = corpus.modules[slug]
        add(slug, "module", m["title"], slug, [m["title"], slug, m.get("kind", "")],
            [rp(corpus.root / "content/modules" / slug / "module.json")])

    for l in filtered.lessons:
        add(l["id"], "lesson", l["title"], None, [l["title"]],
            [rp(corpus.root / "content/lessons" / f"{l['id']}.json")])

    for sid in filtered.source_ids:
        s = corpus.sources[sid]
        kws = [s.title, s.author or ""] + sorted(s.modules)
        add(sid, "source", s.title, None, kws, sorted(s.evidence_paths))

    for e in filtered.edges:
        entries.append({
            "id": f"edge:{e['from']}->{e['to']}:{e['kind']}",
            "kind": "relationship_endpoint",
            "title": f"{e['from']} -> {e['to']} ({e['kind']})",
            "module_slug": None,
            "keywords": [e["from"].lower(), e["to"].lower(), e["kind"]],
            "provenance_paths": [rp(corpus.root / "graph/graph.json")],
        })

    entries.sort(key=lambda x: (x["kind"], x["id"]))
    return {"entries": entries}


# ---------------------------------------------------------------------------
# Bundles
# ---------------------------------------------------------------------------

def render_bundle_quick_start(corpus: Corpus, filtered: FilteredView, starter_prompt: str) -> str:
    c = counts_block(corpus, filtered)
    top_globals = [g for g in corpus.most_referenced_globals.get("globals", [])
                   if g["id"] in filtered.global_ids][:10]
    out = ["# Quick Start", "",
           "Compact orientation bundle. If you only attach one file to a new "
           "project, attach this one plus `07_FUTURE_PROJECT_STARTER_PROMPT.md`.",
           "", "## Corpus orientation", "",
           f"Finance/business-literacy knowledge graph. {c['modules']} modules, "
           f"{c['globals']} shared globals, {c['zone_nodes']} module-local zone nodes, "
           f"{c['edges']} graph edges. Canonical JSON in the source repository is the "
           f"source of truth; this package is a generated, read-only snapshot.",
           "", "## Module overview", ""]
    for slug in filtered.modules:
        m = corpus.modules[slug]
        out.append(f"- **{m['title']}** (`{slug}`, {m.get('kind')}) -- "
                   f"{len(corpus.nodes_by_module.get(slug, []))} nodes")
    out.append("")
    out.append("## Most important concept families (highest inbound-reference globals)")
    out.append("")
    for g in top_globals:
        out.append(f"- `{g['id']}` **{g['term']}** -- {g['total_inbound']} inbound edges")
    out.append("")
    out.append("## Major relationship patterns")
    out.append("")
    out.append("See `03_RESEARCH_MECHANICS_AND_CONNECTIONS.md` for the full set. Headline "
               "pattern: macro/rates concepts (home module `macro-economics`) are the most "
               "cross-referenced in the corpus -- most other modules' risk/pricing mechanics "
               "trace back to a small set of macro globals (policy rate, risk-free rate, "
               "credit cycle).")
    out.append("")
    out.append("## Source-coverage warning")
    out.append("")
    out.append(f"Only {len(corpus.dossiers)} of {len(corpus.modules)} modules have any source "
               f"dossier in the repository at all. Do not assume a book was 'read' just because "
               f"it is named somewhere -- check `06_SOURCE_COVERAGE_AND_GAPS.md` for the honest "
               f"per-source classification before relying on source-specific claims.")
    out.append("")
    out.append("## How to use this library")
    out.append("")
    out.append(
        "1. Treat it as background, not a boundary -- see the starter prompt below.\n"
        "2. Cite globals as `G<n>`, nodes as `<module>.z<zone>.<n>`, sources by their "
        "export ID -- always with the repository path.\n"
        "3. Distinguish attached-library knowledge (A), new external research (B), and "
        "model inference (C) in every substantive answer.\n"
        "4. For anything current (rates, prices, filings), go get current data -- this "
        "package is a snapshot, not a live feed."
    )
    out.append("")
    out.append("## Reusable starter prompt")
    out.append("")
    out.append(starter_prompt)
    return "\n".join(out)


def render_bundle_full_package_guide(corpus: Corpus, filtered: FilteredView) -> str:
    out = ["# Full Package Guide", "",
           "How to select targeted module and source files for a specific project "
           "instead of attaching everything.", ""]
    out.append("## General pattern")
    out.append("")
    out.append(
        "1. Read `01_CORPUS_ORIENTATION.md` once.\n"
        "2. Identify the 1-4 modules your project actually needs from `indexes/module_index.md`.\n"
        "3. Attach those `modules/<slug>.md` files plus any `sources/<id>.md` files "
        "`05_CONCEPT_SOURCE_CROSSWALK.md` links to them.\n"
        "4. Attach `03_RESEARCH_MECHANICS_AND_CONNECTIONS.md` if your project crosses "
        "module boundaries (most real projects do).\n"
        "5. Attach `06_SOURCE_COVERAGE_AND_GAPS.md` whenever the project leans on source "
        "depth, so the model knows what it can and cannot claim."
    )
    out.append("")
    out.append("## Worked examples (using this corpus's actual modules)")
    out.append("")
    examples = [
        ("Macro and geopolitical market transmission",
         ["macro-economics", "fixed-income", "sector-energy"],
         "rates, oil, and credit-spread transmission across markets"),
        ("Private-credit underwriting",
         ["private-credit", "private-equity", "fixed-income"],
         "direct-lending mechanics vs. public bond-market comparables"),
        ("Fixed-income relative value",
         ["fixed-income", "macro-economics"],
         "yield curve, duration/convexity, credit vs. rates risk"),
        ("Sector investment thesis (e.g. energy)",
         ["sector-energy", "equity-research", "macro-economics"],
         "industry mechanics + analyst framework + macro drivers"),
        ("Financial-system stress",
         ["sector-financials", "asset-management", "macro-economics"],
         "bank balance sheets, capital rules, systemic transmission"),
        ("Real estate and rates",
         ["real-estate", "fixed-income", "macro-economics"],
         "cap rates, financing costs, rate-sensitivity"),
        ("Technology and power demand",
         ["sector-information-technology", "sector-energy"],
         "AI/data-center demand seam explicitly noted in the sector-energy dossier"),
        ("Consumer-cycle research",
         ["sector-consumer-discretionary", "macro-economics", "equity-research"],
         "discretionary spend, retail KPIs, macro consumer-cycle seam"),
    ]
    for title, mods, note in examples:
        mods_in_scope = [m for m in mods if m in filtered.module_set]
        if not mods_in_scope:
            continue
        out.append(f"- **{title}** -- attach `modules/{'.md`, `modules/'.join(mods_in_scope)}.md` "
                   f"({note}).")
    out.append("")
    return "\n".join(out)


def render_bundle_deep_research_core(corpus: Corpus, filtered: FilteredView,
                                      master_library: str, mechanics: str,
                                      source_overview: str) -> list[tuple[str, str]]:
    header = ("# Deep Research Core", "",
              "Richer combined orientation bundle: corpus architecture, module "
              "summaries, global-concept directory, major mechanics, cross-module "
              "connections, source overview, coverage limitations, and external-"
              "research integration instructions -- assembled from this package's "
              "own orientation files so it can be attached alone if needed.", "")
    parts = [
        "\n".join(header),
        "## Corpus architecture\n\n" + _architecture_excerpt(corpus),
        master_library,
        mechanics,
        source_overview,
        "## Coverage limitations\n\nSee `06_SOURCE_COVERAGE_AND_GAPS.md` in the full "
        "package for the complete honesty accounting. Headline: most modules in this "
        "corpus have no source dossier at all; where dossiers exist, extraction status "
        "ranges from 'clean' (10-K filings) to 'poor' (some scanned/OCR-broken books).",
        "## External-research integration\n\nSee `08_EXTERNAL_RESEARCH_INTEGRATION_GUIDE.md` "
        "in the full package for the evidence-ledger template. Keep repository knowledge, "
        "new external evidence, and inference explicitly separated in downstream work.",
    ]
    combined = "\n\n---\n\n".join(parts)
    # Deterministic sharding: split into ~180k-char shards on section boundaries.
    shard_limit = 180_000
    if len(combined) <= shard_limit:
        return [("DEEP_RESEARCH_CORE.md", combined)]
    shards = []
    current = []
    current_len = 0
    for part in parts:
        if current_len + len(part) > shard_limit and current:
            shards.append("\n\n---\n\n".join(current))
            current, current_len = [], 0
        current.append(part)
        current_len += len(part)
    if current:
        shards.append("\n\n---\n\n".join(current))
    return [(f"DEEP_RESEARCH_CORE_{i+1:02d}.md", shard) for i, shard in enumerate(shards)]


def _architecture_excerpt(corpus: Corpus) -> str:
    arch = corpus.docs.get("architecture", "")
    lines = arch.splitlines()
    keep = []
    capture = True
    for line in lines:
        if line.startswith("## Current State"):
            capture = False
        if line.startswith("## What's Next") or line.startswith("## What We're NOT"):
            capture = False
        if capture:
            keep.append(line)
    return "\n".join(keep).strip() or "_docs/architecture.md not present in repository._"


# ---------------------------------------------------------------------------
# Output assembly
# ---------------------------------------------------------------------------

def json_bytes(obj) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def jsonl_bytes(records: list[dict]) -> bytes:
    lines = [json.dumps(r, sort_keys=True, ensure_ascii=False) for r in records]
    return ("\n".join(lines) + ("\n" if lines else "")).encode("utf-8")


def md_bytes(text: str) -> bytes:
    if not text.endswith("\n"):
        text += "\n"
    return text.encode("utf-8")


def generate_output_files(corpus: Corpus, filtered: FilteredView, git_sha: str,
                           module_filter: list[str] | None, generation_command: str) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    warnings = list(corpus.warnings)

    starter_prompt_text = render_starter_prompt(corpus, filtered)

    files["00_READ_ME_FIRST.md"] = md_bytes(render_readme_first(corpus, filtered, git_sha))
    files["01_CORPUS_ORIENTATION.md"] = md_bytes(render_orientation(corpus, filtered, git_sha))
    master_library_text = render_master_library(corpus, filtered)
    files["02_MASTER_FINANCE_LIBRARY.md"] = md_bytes(master_library_text)
    mechanics_text = render_research_mechanics(corpus, filtered)
    files["03_RESEARCH_MECHANICS_AND_CONNECTIONS.md"] = md_bytes(mechanics_text)
    source_overview_text = render_source_overview(corpus, filtered)
    files["04_SOURCE_KNOWLEDGE_OVERVIEW.md"] = md_bytes(source_overview_text)
    files["05_CONCEPT_SOURCE_CROSSWALK.md"] = md_bytes(render_crosswalk(corpus, filtered))
    files["06_SOURCE_COVERAGE_AND_GAPS.md"] = md_bytes(render_coverage_and_gaps(corpus, filtered))
    files["07_FUTURE_PROJECT_STARTER_PROMPT.md"] = md_bytes(starter_prompt_text)
    files["08_EXTERNAL_RESEARCH_INTEGRATION_GUIDE.md"] = md_bytes(render_external_integration_guide(corpus, filtered))

    files["indexes/module_index.md"] = md_bytes(render_module_index(corpus, filtered))
    files["indexes/concept_index.md"] = md_bytes(render_concept_index(corpus, filtered))
    files["indexes/source_index.md"] = md_bytes(render_source_index(corpus, filtered))
    files["indexes/relationship_index.md"] = md_bytes(render_relationship_index(corpus, filtered))
    files["indexes/lesson_index.md"] = md_bytes(render_lesson_index(corpus, filtered))
    files["indexes/gap_index.md"] = md_bytes(render_gap_index(corpus, filtered))

    for slug in filtered.modules:
        files[f"modules/{slug}.md"] = md_bytes(render_module_md(corpus, filtered, slug))
        files[f"modules/{slug}.json"] = json_bytes(render_module_json(corpus, slug))

    for sid in filtered.source_ids:
        files[f"sources/{sid}.md"] = md_bytes(render_source_md(corpus, sid))
        files[f"sources/{sid}.json"] = json_bytes(render_source_json(corpus, sid))
    if not filtered.source_ids:
        warnings.append("No sources with repository evidence in this package's scope — "
                        "sources/ directory omitted.")

    files["machine/corpus.json"] = json_bytes(build_corpus_json(corpus, filtered, git_sha, module_filter))
    files["machine/knowledge_records.jsonl"] = jsonl_bytes(build_knowledge_records(corpus, filtered))
    files["machine/relationships.jsonl"] = jsonl_bytes(build_relationships_jsonl(corpus, filtered))
    files["machine/source_catalog.json"] = json_bytes(build_source_catalog(corpus, filtered))
    files["machine/retrieval_index.json"] = json_bytes(build_retrieval_index(corpus, filtered))

    files["bundles/QUICK_START.md"] = md_bytes(render_bundle_quick_start(corpus, filtered, starter_prompt_text))
    for shard_name, shard_text in render_bundle_deep_research_core(
        corpus, filtered, master_library_text, mechanics_text, source_overview_text
    ):
        files[f"bundles/{shard_name}"] = md_bytes(shard_text)
    files["bundles/FULL_PACKAGE_GUIDE.md"] = md_bytes(render_bundle_full_package_guide(corpus, filtered))

    manifest = build_manifest(corpus, filtered, git_sha, module_filter, generation_command, files, warnings)
    files["manifest.json"] = json_bytes(manifest)

    return files


def build_manifest(corpus: Corpus, filtered: FilteredView, git_sha: str, module_filter: list[str] | None,
                    generation_command: str, files: dict[str, bytes], warnings: list[str]) -> dict:
    generated_file_hashes = {}
    file_sizes = {}
    approx_token_counts = {}
    for relpath, data in sorted(files.items()):
        generated_file_hashes[relpath] = sha256_bytes(data)
        file_sizes[relpath] = len(data)
        try:
            text = data.decode("utf-8")
            approx_token_counts[relpath] = approx_tokens(len(text))
        except UnicodeDecodeError:
            approx_token_counts[relpath] = None

    coverage_classifications = {sid: corpus.sources[sid].coverage for sid in filtered.source_ids}

    return {
        "schema_version": SCHEMA_VERSION,
        "repository_commit_sha": git_sha,
        "generation_command": generation_command,
        "selected_module_filters": module_filter,
        "canonical_input_hashes": dict(sorted(corpus.canonical_hashes.items())),
        "canonical_input_aggregate_hash": sha256_text(
            "\n".join(f"{k}:{v}" for k, v in sorted(corpus.canonical_hashes.items()))
        ),
        "optional_source_artifact_hashes": dict(sorted(corpus.optional_hashes.items())),
        "generated_file_hashes": generated_file_hashes,
        "counts": counts_block(corpus, filtered),
        "file_sizes_bytes": file_sizes,
        "approximate_token_counts": approx_token_counts,
        "token_estimate_method": "approximate_tokens = characters / 4 (transparent estimate, not exact)",
        "included_modules": filtered.modules,
        "included_sources": filtered.source_ids,
        "coverage_classifications": coverage_classifications,
        "warnings": sorted(set(warnings)),
        "generation_status": "ok" if not corpus.errors else "errors",
    }


# ---------------------------------------------------------------------------
# Writing / --check
# ---------------------------------------------------------------------------

def write_output(files: dict[str, bytes], output_dir: Path) -> None:
    """Atomically (per-file) sync output_dir to exactly match `files`.

    Deliberately does NOT rmtree the whole directory first: on Windows,
    cloud-sync clients (OneDrive) can transiently hold a lock on a
    just-deleted directory, turning a delete-then-recreate into a
    PermissionError. Instead we remove only files that are no longer
    expected, then write every expected file, then prune now-empty
    directories.
    """
    import tempfile
    import os

    output_dir.mkdir(parents=True, exist_ok=True)
    expected = set(files)

    if any(output_dir.iterdir()):
        for p in list(output_dir.rglob("*")):
            if p.is_file():
                relpath = str(p.relative_to(output_dir)).replace("\\", "/")
                if relpath not in expected:
                    _retry(lambda p=p: p.unlink())

    for relpath, data in files.items():
        dest = output_dir / relpath
        dest.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_path = tempfile.mkstemp(dir=str(dest.parent), prefix=".tmp_", suffix=dest.suffix)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(data)
            _retry(lambda tmp_path=tmp_path, dest=dest: os.replace(tmp_path, dest))
        except Exception:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise

    # Prune now-empty directories (deepest first).
    for p in sorted((d for d in output_dir.rglob("*") if d.is_dir()), key=lambda d: -len(d.parts)):
        try:
            if not any(p.iterdir()):
                p.rmdir()
        except OSError:
            pass


def _retry(fn, attempts: int = 6, delay: float = 0.25):
    """Retry a filesystem operation a few times to ride out transient
    Windows/cloud-sync file locks (e.g. OneDrive) instead of failing the
    whole export on a benign race."""
    import time
    last_exc = None
    for i in range(attempts):
        try:
            return fn()
        except (PermissionError, OSError) as e:
            last_exc = e
            time.sleep(delay * (i + 1))
    raise last_exc


def check_output(files: dict[str, bytes], output_dir: Path) -> int:
    if not output_dir.exists():
        print(f"STALE: output directory does not exist: {output_dir}")
        return 1

    existing: dict[str, bytes] = {}
    for p in output_dir.rglob("*"):
        if p.is_file():
            relpath = str(p.relative_to(output_dir)).replace("\\", "/")
            existing[relpath] = p.read_bytes()

    expected_paths = set(files)
    existing_paths = set(existing)

    missing = sorted(expected_paths - existing_paths)
    unexpected = sorted(existing_paths - expected_paths)
    changed = sorted(
        rp_ for rp_ in (expected_paths & existing_paths)
        if sha256_bytes(files[rp_]) != sha256_bytes(existing[rp_])
    )

    if not missing and not unexpected and not changed:
        print("OK: portable finance knowledge package is up to date.")
        return 0

    print("STALE: generated portable finance knowledge package does not match current corpus.")
    if missing:
        print(f"  missing ({len(missing)}):")
        for m in missing[:50]:
            print(f"    - {m}")
    if unexpected:
        print(f"  unexpected ({len(unexpected)}):")
        for u in unexpected[:50]:
            print(f"    - {u}")
    if changed:
        print(f"  changed ({len(changed)}):")
        for c in changed[:50]:
            print(f"    - {c}")
    return 1


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Export a portable, deterministic finance knowledge package from the corpus.",
    )
    ap.add_argument("--repo-root", default=str(REPO_ROOT))
    ap.add_argument("--output-dir", default=DEFAULT_OUTPUT_DIR,
                    help=f"Output directory, relative to repo root unless absolute. Default: {DEFAULT_OUTPUT_DIR}")
    ap.add_argument("--modules", default=None,
                    help="Comma-separated module slugs to filter the export to (e.g. "
                         "macro-economics,fixed-income,sector-energy). Default: all active modules.")
    ap.add_argument("--check", action="store_true",
                    help="Do not write output; exit non-zero if the on-disk package is stale.")
    args = ap.parse_args(argv)

    root = Path(args.repo_root).resolve()
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = root / output_dir

    module_filter = None
    if args.modules:
        module_filter = [m.strip() for m in args.modules.split(",") if m.strip()]

    try:
        corpus = Corpus(root)
    except LoadError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    try:
        filtered = FilteredView(corpus, module_filter)
    except LoadError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    git_sha = get_git_sha(root)
    generation_command = "python3 pipeline/export/export_portable_finance_knowledge.py" + (
        f" --modules {','.join(module_filter)}" if module_filter else ""
    )

    files = generate_output_files(corpus, filtered, git_sha, module_filter, generation_command)

    c = counts_block(corpus, filtered)
    print(f"portable-finance-knowledge-export: commit={git_sha[:12]} "
          f"modules={c['modules']}/{c['modules_total_repo']} globals={c['globals']}/{c['globals_total_repo']} "
          f"nodes={c['zone_nodes']}/{c['zone_nodes_total_repo']} edges={c['edges']}/{c['edges_total_repo']} "
          f"sources={c['sources']}/{c['sources_total_repo']} files={len(files)}")

    if args.check:
        return check_output(files, output_dir)

    write_output(files, output_dir)
    print(f"wrote {len(files)} files to {rp(output_dir) if _is_within(output_dir, root) else output_dir}")
    if corpus.warnings:
        print(f"({len(corpus.warnings)} warnings recorded in manifest.json)")
    return 0


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


if __name__ == "__main__":
    sys.exit(main())
