#!/usr/bin/env python3
"""Deterministic, read-only export of the finance knowledge graph into a
NotebookLM-ready research package (~30 self-contained markdown sources).

    python pipeline/export/export_notebooklm_research_package.py
    python pipeline/export/export_notebooklm_research_package.py --check
    python pipeline/export/export_notebooklm_research_package.py --source-root <repo checkout>

Reads content/, graph/, docs/, legacy/markdown/ and research_dossiers/
(metadata only; raw_extractions/ text is never read). Writes only under the
output directory (default: reports/notebooklm_research_package/).
No network calls. No LLM calls. Standard library only.

Every statement in the generated package carries an evidence label
(DOCUMENTED, DERIVED, OWNER ACCOUNT, INFERRED, INTERPRETATION, AMBITION,
MISSING) so researchers can tell existing knowledge from vision and from
heuristics. Heuristics live in notebooklm_heuristics.py and are disclosed
verbatim in the package.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from contextlib import contextmanager
from pathlib import Path

THIS_FILE = Path(__file__).resolve()
CODE_ROOT = THIS_FILE.parents[2]
sys.path.insert(0, str(THIS_FILE.parents[1]))  # pipeline/

from export import export_portable_finance_knowledge as pfk  # noqa: E402
from export import notebooklm_heuristics as nh  # noqa: E402

PACKAGE_VERSION = "1.0.0"
DEFAULT_OUTPUT_DIR = "reports/notebooklm_research_package"
TEMPLATE_DIR = THIS_FILE.parent / "notebooklm_templates"
NOTEBOOKLM_SOURCE_BUDGET = 50      # free-plan sources per notebook (Dec 2026)
MAX_WORDS_PER_SOURCE = 500_000     # NotebookLM per-source word cap

F00 = "00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md"
F01 = "01_KNOWLEDGE_GRAPH_ARCHITECTURE.md"
F02 = "02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md"
F30 = "30_GLOSSARY_SHARED_CONCEPTS.md"
F31 = "31_PERSPECTIVE_01_DOMAIN_HIERARCHY.md"
F32 = "32_PERSPECTIVE_02_CONCEPTUAL_DEPENDENCIES.md"
F33 = "33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md"
F34 = "34_PERSPECTIVE_03_09_CAUSAL_AND_TRANSMISSION.md"
F35 = "35_PERSPECTIVE_04_05_MECHANISMS_AND_MATHEMATICS.md"
F36 = "36_PERSPECTIVE_06_PROFESSIONAL_APPLICATIONS.md"
F37 = "37_PERSPECTIVE_07_LEARNING_PROGRESSION.md"
F38 = "38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md"
F39 = "39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md"
F40 = "40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md"
META_MANIFEST = "_meta/manifest.json"
META_GUIDE = "_meta/UPLOAD_GUIDE.md"

LABEL_LEGEND = """**Evidence labels used in this package**

| Label | Meaning |
|---|---|
| `DOCUMENTED` | Stated in the repository's canonical content or design documents (quoted, or field values). |
| `DERIVED` | Computed by the exporter from repository data (counts, tallies, link analysis). |
| `OWNER ACCOUNT` | The project owner's own assessment (Dec 2026); not yet backed by repository evidence. |
| `INFERRED` | Assigned by a disclosed keyword heuristic: a lead to verify, not a fact. |
| `INTERPRETATION` | Analytical reading written for this export. |
| `AMBITION` | The project's goals and vision; not implemented knowledge. |
| `MISSING` | Information the repository does not contain. |"""

# Legacy node maps (frozen, ADR-001) by module slug — explicit, not guessed.
LEGACY_MAPS = {
    "asset-management": "Asset_Management_Module_Node_Map.md",
    "equity-research": "Equity_Research_Module_Node_Map.md",
    "fixed-income": "Fixed_Income_Module_Node_Map.md",
    "hedge-funds": "Hedge_Fund_Module_Node_Map.md",
    "investment-banking": "Investment_Banking_Module_Node_Map.md",
    "macro-economics": "Macro_Economics_Module_Node_Map.md",
    "private-equity": "PE_Module_Node_Map.md",
    "private-credit": "Private_Credit_Module_Node_Map.md",
    "real-estate": "Real_Estate_Module_Node_Map.md",
    "venture-capital": "Venture_Capital_Module_Node_Map.md",
    "wealth-management": "Wealth_Management_Module_Node_Map.md",
}

# Section headings in the frozen node maps (verified against legacy/markdown/).
LEGACY_SOURCE_NOTES = r"^(sources mapped|a note on this module's sources)"
LEGACY_SOURCE_GAPS = r"^PART \d+ · source gaps"
LEGACY_DEPENDENCY = r"^PART \d+ · .*dependency order"
LEGACY_TISSUE = r"^PART \d+ · .*connective tissue"

KIND_MEANING = {
    "role": "a professional seat or industry. It uses the locked five-zone semantic spine "
            "Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).",
    "core-concept": "a body of concepts rather than an industry. It may use a concept-progression "
                    "zone spine; all structural invariants stay locked (ADR-002).",
    "asset-class": "a market or asset class. It uses a concept-progression spine authorized by "
                   "ADR-003 ruling 3, with the same structural invariants.",
    "sector-layer1": "a compact sector depth layer (about 11–14 nodes) attached to the rest of the "
                     "graph by edges, notably from Equity Research Z2.3 (ADR-003; "
                     "`docs/SECTOR_LAYER_DESIGN.md`).",
}

PERSPECTIVES = [
    ("1 Domain hierarchy", F31, "Strong: explicit module → zone → node structure"),
    ("2 Conceptual dependencies", F32, "Partial: zone order, back-links to homed concepts, and an "
     "experimental (non-canonical) prerequisite derivation; no typed prerequisite edges"),
    ("3 Causal relationships", F34, "Weak: no typed causal edges; candidates INFERRED from authored text"),
    ("4 Financial mechanisms", F35, "Weak: no typed edges; candidates INFERRED from authored text"),
    ("5 Mathematical relationships", F35, "Weak: no typed edges; formula sentences and quantitative "
     "vocabulary INFERRED from authored text"),
    ("6 Professional applications", F36, "Partial: nine role modules reference shared concepts; "
     "`real_world_layer` on a minority of nodes"),
    ("7 Learning progression", F37, "Partial: zone order within modules; one authored learning path "
     "(Fixed Income pilot)"),
    ("8 Source coverage", F38, "Partial: sector dossiers + inline citations + original node-map "
     "source notes; structured `source_refs` are empty"),
    ("9 Real-world transmission", F34, "Weak: assembled from cross-module links and INFERRED "
     "causal sentences"),
    ("10 Knowledge gaps", F39, "Partial: structured gaps on some nodes, defect register, and "
     "structural absence checks"),
]

# Ambition domains (00 §4) → keywords and the module(s) that plausibly own them.
# Both the keyword lists and the module mapping are INTERPRETATION.
AMBITION_DOMAINS = [
    ("Individual / household financial decisions", ["household", "retirement", "personal finance", "financial plan"], ["wealth-management"]),
    ("Corporate financial decisions & corporate finance", ["corporate finance", "capital budgeting", "cost of capital", "wacc", "capital structure", "dividend", "buyback"], []),
    ("Financial accounting", ["accounting", "gaap", "ifrs", "accrual", "depreciation"], []),
    ("Financial statement analysis", ["income statement", "balance sheet", "cash flow statement", "financial statement", "10-k"], []),
    ("Capital allocation", ["capital allocation", "reinvest"], []),
    ("Financial institutions & banking", ["commercial bank", "deposit", "insur", "bank run", "net interest margin", "bank capital", "lender of last resort", "regional bank"], ["sector-financials"]),
    ("Capital markets & origination", ["capital markets", "ipo$", "ipos$", "underwrit", "ecm$", "dcm$", "issuance"], ["investment-banking"]),
    ("Money markets", ["money market", "repo$", "repurchase", "commercial paper", "t-bill"], []),
    ("Central banking & monetary policy", ["federal reserve", "central bank", "monetary policy", "fed funds", "quantitative easing"], ["macro-economics"]),
    ("Fiscal policy", ["fiscal", "government spending", "deficit", "taxation"], []),
    ("Macroeconomics", ["gdp", "inflation", "unemployment", "business cycle", "recession"], ["macro-economics"]),
    ("International economics & foreign exchange", ["exchange rate", "currency", "currencies", "foreign exchange", "fx$", "balance of payments", "capital flow"], []),
    ("Global financial infrastructure", ["clearing", "settlement", "custody", "payment system", "central counterpart"], []),
    ("Market microstructure", ["order book", "bid-ask", "bid–ask", "market maker", "market-mak", "market making", "microstructure", "liquidity provision", "dealer desk", "otc$", "secondary market"], []),
    ("Fixed income", ["bond", "fixed income", "yield curve", "duration"], ["fixed-income"]),
    ("Public equities", ["public equit", "stock$", "stocks$", "equity research", "shareholder"], ["equity-research"]),
    ("Derivatives", ["derivative", "option$", "options$", "futures", "swap$", "swaps$", "forward contract"], []),
    ("Commodities", ["commodit", "oil$", "crude", "contango", "backwardation"], ["sector-energy"]),
    ("Private equity & venture capital", ["private equity", "buyout", "venture"], ["private-equity", "venture-capital"]),
    ("Private credit", ["private credit", "direct lending", "unitranche"], ["private-credit"]),
    ("Hedge funds & alternative strategies", ["hedge fund", "long/short", "global macro", "event-driven"], ["hedge-funds"]),
    ("Real estate", ["real estate", "cap rate", "reit", "property"], ["real-estate"]),
    ("Asset management & portfolio construction", ["asset allocation", "portfolio construction", "mandate", "benchmark"], ["asset-management"]),
    ("Risk management", ["risk management", "value at risk", "var$", "hedging", "hedge ratio", "hedged", "stress test", "risk budget"], []),
    ("Financial modeling", ["financial model", "three-statement", "lbo model", "the model$", "modeling", "modelling"], []),
    ("Valuation", ["valuation", "dcf", "multiple", "comparable"], []),
    ("Quantitative research", ["quant$", "quantitative", "factor investing", "factor model", "backtest", "systematic"], []),
    ("Econometrics, probability & statistics", ["regression", "econometric", "statistic", "probability", "standard deviation", "correlation"], []),
    ("Behavioral finance", ["behavioral", "bias", "psycholog", "sentiment", "herd"], []),
    ("Financial regulation", ["regulat", "basel", "dodd-frank", "capital requirement", "sec$"], []),
    ("Industry-specific (sector) analysis", ["sector", "industry"], ["sector-financials", "sector-information-technology", "sector-energy", "sector-consumer-discretionary"]),
    ("Investment research & decision-making", ["thesis", "investment committee", "research process", "due diligence"], ["equity-research", "hedge-funds"]),
]

# 02 §8: the surprise +50 bp hike, step by step. Keywords are INTERPRETATION.
FED_TRACE_STEPS = [
    ("Why the Federal Reserve made the decision", ["federal reserve", "dual mandate", "inflation target", "taylor rule", "central bank"]),
    ("How the policy decision is implemented", ["federal funds", "fed funds", "open market", "interest on reserve", "policy rate"]),
    ("What changes in overnight funding markets", ["overnight", "repo$", "repurchase", "sofr", "money market", "funding market"]),
    ("How expectations move the Treasury yield curve", ["yield curve", "term structure", "expectations", "treasury", "treasuries"]),
    ("Why maturities respond differently", ["term premium", "term structure", "steepen", "flatten", "curve shape"]),
    ("Effect on existing fixed-rate bonds", ["price–yield", "price-yield", "bond pricing", "duration", "convexity"]),
    ("Effect on floating-rate debt", ["floating", "floater", "sofr", "libor"]),
    ("Corporate interest expense", ["interest expense", "cost of debt"]),
    ("Interest coverage ratios", ["interest coverage", "coverage ratio", "dscr", "fixed-charge"]),
    ("Borrowing capacity", ["leverage", "debt capacity", "borrowing base", "covenant"]),
    ("Refinancing risk", ["refinanc", "maturity wall", "rollover"]),
    ("Credit spreads", ["credit spread", "bond spread", "spread cycle", "credit margin", "price of risk"]),
    ("Cost of capital", ["cost of capital", "wacc", "discount rate", "hurdle"]),
    ("DCF valuations", ["dcf", "discounted cash flow", "terminal value"]),
    ("Private-equity transaction economics", ["lbo$", "lbos$", "leveraged buyout", "entry multiple", "irr$"]),
    ("Bank profitability", ["net interest margin", "nim$", "deposit"]),
    ("Foreign-exchange response", ["exchange rate", "currency", "currencies", "fx$", "carry trade"]),
    ("Consumer behavior", ["consumer spending", "consumption", "household", "consumer credit", "consumer cycle", "residential mortgage", "home loan"]),
    ("Portfolio managers' risk adjustments", ["asset allocation", "rebalanc", "risk budget", "portfolio construction"]),
    ("Indicators that would confirm the developments", ["indicator", "breakeven", "implied", "futures"]),
    ("Assumptions that could make predictions fail", ["assumption", "regime", "pendulum", "second-level", "reflexiv"]),
]

RATE_FAMILY_KEYWORDS = ["rate$", "rates$", "yield", "spread", "curve", "coupon", "discount", "sofr", "libor",
                        "fed$", "federal funds", "monetary", "inflation", "duration", "convexity", "term premium"]


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def cell(text) -> str:
    return str(text if text is not None else "").replace("|", "\\|").replace("\n", " ").strip()


def table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


def pct(n: int, d: int) -> str:
    return f"{(100.0 * n / d):.0f}%" if d else "n/a"


def words(text: str) -> int:
    return len(text.split())


def quote_block(text: str) -> str:
    return "\n".join("> " + line if line.strip() else ">" for line in text.strip().splitlines())


def path_lessons(path: dict) -> list[tuple[str, list[str]]]:
    """A path's lessons as (lesson_id, required lesson_ids), accepting either
    {"lesson": id, "requires": [...]} entries or bare IDs."""
    out = []
    for e in path.get("lessons", []):
        if isinstance(e, dict):
            out.append((e.get("lesson"), list(e.get("requires") or [])))
        else:
            out.append((e, []))
    return out


def zone_num(node: dict) -> tuple[int, int]:
    return (int(node.get("zone", 0)), int(node.get("ordinal", 0)))


def gnum(gid: str) -> int:
    return int(gid[1:]) if gid[1:].isdigit() else 10 ** 9


def corpus_fingerprint(root: Path) -> str:
    """Hash of the canonical content and generated graph, independent of git
    history and line endings, so the package is stable across commits that do
    not change the knowledge itself."""
    h = hashlib.sha256()
    for sub in ("content", "graph"):
        base = root / sub
        if not base.exists():
            continue
        for p in sorted(base.rglob("*"), key=lambda q: q.relative_to(root).as_posix()):
            if p.is_file() and p.suffix in (".json", ".md"):
                h.update(p.relative_to(root).as_posix().encode("utf-8") + b"\0")
                h.update(p.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()


@contextmanager
def repo_root(root: Path):
    """The July exporter's path helper (`pfk.rp`) relativizes against its
    module-level REPO_ROOT; point it at the source checkout while loading."""
    old = pfk.REPO_ROOT
    pfk.REPO_ROOT = root
    try:
        yield
    finally:
        pfk.REPO_ROOT = old


# ---------------------------------------------------------------------------
# Analysis model
# ---------------------------------------------------------------------------

class Model:
    def __init__(self, source_root: Path):
        self.root = source_root
        with repo_root(source_root):
            self.c = pfk.Corpus(source_root)
        self.fingerprint = corpus_fingerprint(source_root)
        c = self.c

        self.slugs: list[str] = list(c.module_order)
        if len(self.slugs) > 20:
            raise SystemExit("more than 20 modules: module file numbering (10–29) would collide")
        self.titles = {s: c.modules[s]["title"] for s in self.slugs}
        self.module_file = {s: f"{10 + i:02d}_MODULE_{s}.md" for i, s in enumerate(self.slugs)}
        self.nodes = {s: sorted(c.nodes_by_module.get(s, []), key=zone_num) for s in self.slugs}
        self.all_nodes = [n for s in self.slugs for n in self.nodes[s]]
        self.node = c.nodes_by_id
        self.glob = c.globals_by_id

        # Home node of each global (home_of edges, either direction).
        self.home_node: dict[str, str] = {}
        for e in c.edges:
            if e.get("kind") == "home_of":
                a, b = e["from"], e["to"]
                gid, nid = (b, a) if b.startswith("G") else (a, b)
                self.home_node.setdefault(gid, nid)

        # Reference edges only, indexed both ways.
        self.refs_in: dict[str, list[str]] = defaultdict(list)
        self.refs_out: dict[str, list[str]] = defaultdict(list)
        for e in c.edges:
            if e.get("kind") == "references":
                self.refs_in[e["to"]].append(e["from"])
                self.refs_out[e["from"]].append(e["to"])
        for k in self.refs_in:
            self.refs_in[k] = sorted(set(self.refs_in[k]), key=self._ref_sort)
        self.disamb = sorted({tuple(sorted((e["from"], e["to"]), key=gnum))
                              for e in c.edges if e.get("kind") == "disambiguates"},
                             key=lambda p: (gnum(p[0]), gnum(p[1])))

        # Per-node analysis.
        self.rationale: dict[str, dict] = {}
        self.citations: dict[str, list[str]] = {}
        self.dims: dict[str, dict] = {}
        self.text: dict[str, str] = {}
        for n in self.all_nodes:
            nid = n["id"]
            targets = [x["ref"] for x in n.get("connects_to", [])]
            self.rationale[nid] = nh.parse_rationales(n.get("connects_to_raw", ""), targets,
                                                      n["module"], self.titles)
            body = " ".join([n.get("quick_definition", "")] + list(n.get("explainer_covers", []))
                            + [n.get("real_world_layer") or ""])
            self.text[nid] = body + " " + nh.clean_raw_connections(n.get("connects_to_raw", ""))
            self.citations[nid] = nh.extract_citations(body + " " + n.get("connects_to_raw", ""))
            explained = any(v["explained"] for v in self.rationale[nid].values())
            self.dims[nid] = nh.dimension_signals(self.text[nid], explained,
                                                  bool(n.get("real_world_layer")))

        # Legacy node maps and sector handoff notes (DOCUMENTED provenance).
        self.legacy: dict[str, str] = {}
        for slug, fname in LEGACY_MAPS.items():
            p = source_root / "legacy" / "markdown" / fname
            if slug in self.titles and p.exists():
                self.legacy[slug] = p.read_text(encoding="utf-8", errors="replace")
        self.handoff: dict[str, tuple[str, str]] = {}
        for slug, d in sorted(c.dossiers.items()):
            for p in sorted(d.path.glob("*")):
                if p.is_file() and "handoff" in p.name.lower() and p.suffix == ".md":
                    self.handoff[slug] = (f"research_dossiers/{slug}/{p.name}",
                                          p.read_text(encoding="utf-8", errors="replace"))
                    break
        self.raw_extraction_count = sum(len(d.raw_extraction_files) for d in c.dossiers.values())

    # -- lookups --------------------------------------------------------------

    def _ref_sort(self, ref: str):
        if ref.startswith("G"):
            return (1, "", gnum(ref), 0)
        n = self.node.get(ref)
        if n:
            return (0, n["module"], int(n["zone"]), int(n["ordinal"]))
        return (2, ref, 0, 0)

    def module_of(self, ref: str) -> str | None:
        if ref.startswith("G"):
            g = self.glob.get(ref)
            return g.get("home_module") if g else None
        n = self.node.get(ref)
        return n["module"] if n else ref.split(".")[0]

    def label(self, ref: str) -> str:
        if ref.startswith("G"):
            g = self.glob.get(ref)
            return f"`{ref}` {g['term']}" if g else f"`{ref}` (unknown global)"
        n = self.node.get(ref)
        return f"`{ref}` {n['title']}" if n else f"`{ref}` (unknown node)"

    def counts(self) -> dict:
        c = self.c
        return {
            "modules": len(self.slugs),
            "globals": len(c.globals),
            "nodes": len(self.all_nodes),
            "edges": len(c.edges),
            "lessons": len(c.lessons),
            "paths": len(c.paths),
            "assessment_items": sum(len(a.get("items", [])) for a in c.assessments.values()),
        }

    def stamp(self) -> str:
        k = self.counts()
        return (f"content fingerprint `{self.fingerprint[:12]}` · {k['modules']} modules · {k['globals']} shared "
                f"concepts (globals) · {k['nodes']} zone nodes · {k['edges']} graph edges · "
                f"exporter v{PACKAGE_VERSION}")

    def doc(self, key: str) -> str:
        return self.c.docs.get(key, "")

    # -- module-level aggregates ---------------------------------------------

    def module_links(self, slug: str):
        """Outbound: other modules this module's nodes reference (directly, or via
        globals homed there). Inbound: other modules referencing this module's
        nodes or the globals it homes."""
        out_ct, in_ct = Counter(), Counter()
        out_concepts, in_concepts = defaultdict(Counter), defaultdict(Counter)
        own_ids = {n["id"] for n in self.nodes[slug]}
        own_globals = {g["id"] for g in self.c.globals if g.get("home_module") == slug}
        for n in self.nodes[slug]:
            for t in self.refs_out.get(n["id"], []):
                m = self.module_of(t)
                if m and m != slug:
                    out_ct[m] += 1
                    out_concepts[m][t] += 1
        for t in sorted(own_ids | own_globals, key=self._ref_sort):
            for src in self.refs_in.get(t, []):
                m = self.module_of(src) if not src.startswith("G") else None
                if m and m != slug:
                    in_ct[m] += 1
                    in_concepts[m][t] += 1
        return out_ct, in_ct, out_concepts, in_concepts

    def dimension_table(self, nodes: list[dict]) -> list[str]:
        cells = []
        for d in nh.DIMENSION_NAMES:
            hit = sum(1 for n in nodes if self.dims[n["id"]][d])
            cells.append(pct(hit, len(nodes)))
        return cells


# ---------------------------------------------------------------------------
# Shared fragments
# ---------------------------------------------------------------------------

def package_header(m: Model, title: str, purpose: str) -> list[str]:
    return [
        f"# {title}",
        "",
        f"**Package:** finance-learning-app knowledge graph — NotebookLM research export  ",
        f"**Corpus snapshot:** {m.stamp()}",
        "",
        purpose,
        "",
        "Context for this file: the project's intent is in `" + F00 + "`, how the graph is built is in `"
        + F01 + "`, and the research agenda is in `" + F02 + "`. This file describes **existing "
        "repository knowledge** unless a section is labeled otherwise.",
        "",
        LABEL_LEGEND,
        "",
        "---",
        "",
    ]


def corpus_facts_table(m: Model) -> str:
    k = m.counts()
    kinds = Counter(m.c.modules[s]["kind"] for s in m.slugs)
    rows = [
        ["Active modules", k["modules"], ", ".join(f"{v} {kk}" for kk, v in sorted(kinds.items()))],
        ["Shared concepts (globals)", k["globals"], f"G1–G{max(gnum(g['id']) for g in m.c.globals)}, "
                                                    "append-only; each has exactly one home node"],
        ["Zone nodes (learning nodes)", k["nodes"], "five zones per module"],
        ["Graph edges", k["edges"], ", ".join(f"{v} {kk}" for kk, v in
                                             sorted(Counter(e['kind'] for e in m.c.edges).items()))],
        ["Authored lessons", k["lessons"], "Fixed Income pilot only"],
        ["Learning paths", k["paths"], ", ".join(p["id"] for p in m.c.paths)],
        ["Assessment items", k["assessment_items"], "attached to the pilot lessons"],
    ]
    return table(["Item", "Count", "Notes"], rows)


def module_table(m: Model) -> str:
    rows = []
    for s in m.slugs:
        mod = m.c.modules[s]
        homed = sorted((g["id"] for g in m.c.globals if g.get("home_module") == s), key=gnum)
        rng = f"{homed[0]}–{homed[-1]} ({len(homed)})" if homed else "none"
        rows.append([mod.get("build_order"), mod["title"], f"`{s}`", mod["kind"], len(m.nodes[s]), rng,
                     f"`{m.module_file[s]}`"])
    return table(["Build order", "Module", "Slug", "Kind", "Nodes", "Globals homed", "File"], rows)


def first_table_after(text: str, heading_regex: str) -> str:
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s+", line) and re.search(heading_regex, line, re.I):
            start = i
            break
    if start is None:
        start = -1
    out, seen = [], False
    for line in lines[start + 1:]:
        if line.strip().startswith("|"):
            out.append(line)
            seen = True
        elif seen:
            break
    return "\n".join(out)


def milestone_history(m: Model) -> str:
    proj = first_table_after(m.doc("project_status"), r"Milestones")
    prod = first_table_after(m.doc("product_status"), r"Product Status")
    status_line = next((l for l in m.doc("product_status").splitlines() if l.startswith("**Status")), "")
    parts = ["**Content (architecture) track** — from `PROJECT_STATUS.md`:", "", proj or "(table not found)", "",
             "**Product track** — from `PRODUCT_STATUS.md` " + (f"({status_line.strip('* ')})" if status_line else "")
             + ":", "", prod or "(table not found)"]
    return "\n".join(parts)


def pilot_stats(m: Model) -> dict:
    screens = Counter()
    for l in m.c.lessons:
        for s in l.get("screens", []):
            screens[s.get("type")] += 1
    items = [i for a in m.c.assessments.values() for i in a.get("items", [])]
    single = sum(1 for i in items if sum(1 for o in i.get("options", []) if o.get("correct")) == 1)
    opt_counts = Counter(len(i.get("options", [])) for i in items)
    types = Counter(i.get("type") for i in items)
    concepts = sorted({cid for i in items for cid in i.get("concept_ids", [])}, key=gnum)
    minutes = [l.get("estimated_minutes") for l in m.c.lessons if l.get("estimated_minutes")]
    return {"lessons": len(m.c.lessons), "screens": screens, "items": len(items), "single": single,
            "opt_counts": opt_counts, "types": types, "concepts": concepts, "minutes": minutes}


def pilot_facts(m: Model) -> str:
    p = pilot_stats(m)
    total_screens = sum(p["screens"].values())
    screen_mix = ", ".join(f"{v} {k}" for k, v in sorted(p["screens"].items(), key=lambda kv: (-kv[1], kv[0])))
    type_mix = ", ".join(f"{v} {k}" for k, v in sorted(p["types"].items(), key=lambda kv: (-kv[1], kv[0])))
    opts = ", ".join(f"{v} with {k} options" for k, v in sorted(p["opt_counts"].items()))
    return "\n".join([
        f"- {p['lessons']} lessons in one path, {total_screens} screens in total ({screen_mix}).",
        f"- Screen types form a closed set defined by the lesson-layer design; none of them lets the learner "
        f"manipulate a variable or enter a free response.",
        f"- {p['items']} assessment items, all multiple-choice ({opts}); {p['single']} of {p['items']} have exactly "
        f"one correct option. Item types as labeled by their authors: {type_mix}.",
        f"- Every wrong option carries an authored explanation, and {p['screens'].get('misconception', 0)} screens "
        f"are dedicated misconception screens (myth → reality → why it matters).",
        f"- The items assess {len(p['concepts'])} distinct concepts; estimated lesson time "
        f"{min(p['minutes'])}–{max(p['minutes'])} minutes." if p["minutes"] else "",
        "- No learner data: no pilot results or findings memo exist in the repository.",
    ]).replace("\n\n", "\n")


def provenance_facts(m: Model) -> str:
    n_nodes = len(m.all_nodes)
    srcref = sum(1 for n in m.all_nodes if n.get("source_refs"))
    mod_sources = sum(len(m.c.modules[s].get("sources") or []) for s in m.slugs)
    cited = [n for n in m.all_nodes if m.citations[n["id"]]]
    by_mod = Counter(n["module"] for n in cited)
    cov = Counter(s.coverage for s in m.c.sources.values())
    return "\n".join([
        f"- The structured `source_refs` field is populated on **{srcref} of {n_nodes}** nodes, and module-level "
        f"`sources` lists hold {mod_sources} entries. Structured, machine-readable attribution is therefore **MISSING**.",
        f"- **{len(cited)} of {n_nodes}** nodes cite a book inline in their text (e.g. \"Parameswaran Ch. 1\"), "
        "concentrated in: " + ", ".join(f"{m.titles[s]} {by_mod[s]}/{len(m.nodes[s])}"
                                         for s in m.slugs if by_mod[s]) + ".",
        f"- **{len(m.legacy)}** modules have an original node map (`legacy/markdown/`) whose introduction names "
        "the sources the module was built from (quoted in each module file).",
        f"- **{len(m.c.dossiers)}** sector modules have research dossiers cataloguing **{len(m.c.sources)}** "
        "sources, each rated by the evidence of extraction depth: "
        + ", ".join(f"{v} {k}" for k, v in sorted(cov.items(), key=lambda kv: (-kv[1], kv[0]))) + ".",
        "- No document records that any book was read in full, and no node records which passage of which "
        "source supports which claim.",
        "- Verbatim source extracts kept locally for copyright reasons (`raw_extractions/`) are **not** "
        "included in this package; only the fact that they exist is used.",
    ])


def file_map(m: Model) -> str:
    rows = [
        [f"`{F00}`", "Intent: vision, history, owner account of limitations, research context"],
        [f"`{F01}`", "What was built: data model, relationship types, design rules, validation, provenance"],
        [f"`{F02}`", "Research agenda: questions, dimensions, literature comparison, worked investigations"],
    ]
    for s in m.slugs:
        rows.append([f"`{m.module_file[s]}`", f"Module: {m.titles[s]} — self-contained context + every node"])
    rows += [
        [f"`{F30}`", "Glossary of all shared concepts (globals), grouped by home module"],
        [f"`{F31}`", "Perspective 1: domain hierarchy outline (best for mind maps)"],
        [f"`{F32}`", "Perspective 2: conceptual dependencies (module, concept and experimental node level)"],
        [f"`{F33}`", "Horizontal view: concepts shared across modules, rate concepts, disambiguation pairs"],
        [f"`{F34}`", "Perspectives 3 & 9: causal and transmission candidates (INFERRED)"],
        [f"`{F35}`", "Perspectives 4 & 5: mechanism and mathematics candidates (INFERRED)"],
        [f"`{F36}`", "Perspective 6: professional applications across role modules"],
        [f"`{F37}`", "Perspective 7: learning progression and the pilot path"],
        [f"`{F38}`", "Perspective 8: source coverage and provenance"],
        [f"`{F39}`", "Perspective 10: knowledge gaps register and dimension signals"],
        [f"`{F40}`", "The Fixed Income pilot: lesson design rules, all lessons, all assessment items"],
    ]
    return table(["File", "What it contains"], rows)


def perspective_support_table(m: Model) -> str:
    return table(["Perspective", "File", "Repository support"],
                 [[p, f"`{f}`", s] for p, f, s in PERSPECTIVES])


# ---------------------------------------------------------------------------
# 00 and 02 (templates)
# ---------------------------------------------------------------------------

def fill_template(name: str, values: dict[str, str]) -> str:
    text = (TEMPLATE_DIR / name).read_text(encoding="utf-8")
    for k, v in values.items():
        text = text.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", text)
    if left:
        raise ValueError(f"unfilled template placeholders in {name}: {sorted(set(left))}")
    return text.rstrip() + "\n"


def question_field_map(m: Model) -> str:
    N = len(m.all_nodes)
    rwl = sum(1 for n in m.all_nodes if n.get("real_world_layer"))
    gaps = sum(1 for n in m.all_nodes if n.get("gaps"))
    cited = sum(1 for n in m.all_nodes if m.citations[n["id"]])
    expl = sum(1 for n in m.all_nodes if any(v["explained"] for v in m.rationale[n["id"]].values()))
    p = pilot_stats(m)
    dis = sum(1 for g in m.c.globals if g.get("disambiguate_with"))
    process = sum(1 for n in m.all_nodes if n.get("tag") == "process")
    def dim(d):
        return pct(sum(1 for n in m.all_nodes if m.dims[n["id"]][d]), N)
    rows = [
        ["1", "What is it?", "`quick_definition` (globals and nodes)", f"{len(m.c.globals)}/{len(m.c.globals)} globals; {N}/{N} nodes"],
        ["2", "Why does it exist?", "Free text in `explainer_covers`; no field", f"Purpose vocabulary in {dim('1 Purpose')} of nodes (INFERRED)"],
        ["3", "What economic problem does it address?", "Free text only", "MISSING as a field"],
        ["4", "What underlying principles explain it?", "Free text only", "MISSING as a field"],
        ["5", "What prior knowledge is necessary?", "Zone order; back-links to homed globals; experimental `graph/prerequisites.json`", "No canonical prerequisite field (see `" + F32 + "`)"],
        ["6", "How does it work mechanically?", "Free text in `explainer_covers`", f"Mechanics vocabulary in {dim('3 Mechanics')} of nodes (INFERRED)"],
        ["7", "How can it be represented mathematically?", "Free text; `formula` on pilot key-point screens", "No field; see `" + F35 + "`"],
        ["8", "What assumptions does the math require?", "Free text only", "MISSING as a field"],
        ["9", "Who uses it?", "Which role modules reference it (graph edges)", "DERIVED for every global (see `" + F36 + "`)"],
        ["10", "What incentives influence those participants?", "Free text only", f"Architecture vocabulary in {dim('2 Architecture')} of nodes (INFERRED)"],
        ["11", "What determines its behavior?", "Free text only", "MISSING as a field"],
        ["12", "What other concepts does it influence?", "`connects_to` (outbound, untyped)", f"{expl}/{N} nodes have at least one connection with an explanatory note"],
        ["13", "What other concepts influence it?", "Inbound references (untyped)", "DERIVED for every node and global"],
        ["14", "How does it interact with other financial systems?", "Cross-module edges", "DERIVED (see `" + F33 + "`)"],
        ["15", "How can it be observed in the real world?", "`real_world_layer`", f"{rwl}/{N} nodes"],
        ["16", "What data is needed to investigate it?", "No field", "MISSING as a field (some `real_world_layer` notes cite filings)"],
        ["17", "How is it applied professionally?", "Role-module referencing nodes; `process`-tagged nodes", f"{process} process nodes"],
        ["18", "What decisions does it inform?", "Free text only", "MISSING as a field"],
        ["19", "What are its limitations?", "`gaps` records source/recency gaps, not conceptual limits", f"{gaps}/{N} nodes have recorded gaps"],
        ["20", "When does conventional reasoning break down?", "No field", "MISSING as a field"],
        ["21", "What misconceptions commonly arise?", "Pilot misconception screens; wrong-answer explanations; `disambiguate_with`",
         f"{p['screens'].get('misconception', 0)} misconception screens (pilot only); {dis} globals with disambiguation partners"],
        ["22", "How does it unlock more advanced knowledge?", "Outbound connections; zone order", "Untyped"],
        ["23", "How do different sources explain it?", "Inline citations; sector dossier concept inventories", f"{cited}/{N} nodes cite inline"],
        ["24", "Where do sources agree or disagree?", "No field", "MISSING"],
        ["25", "How could we tell whether someone understands it?", "Assessment items (pilot only)",
         f"{p['items']} items covering {len(p['concepts'])} concepts"],
    ]
    return table(["#", "Question", "Where the repository could hold an answer", "Population"], rows)


def field_fill_table(m: Model) -> str:
    N = len(m.all_nodes)
    fields = ["quick_definition", "explainer_covers", "connects_to", "connects_to_raw", "tag", "global_id",
              "hosts_globals", "real_world_layer", "gaps", "source_refs"]
    rows = [[f"node.`{f}`", f"{sum(1 for n in m.all_nodes if n.get(f))}/{N}"] for f in fields]
    G = len(m.c.globals)
    for f in ["aliases", "quick_definition", "category", "home_module", "appears_in", "disambiguate_with"]:
        rows.append([f"global.`{f}`", f"{sum(1 for g in m.c.globals if g.get(f))}/{G}"])
    return table(["Field", "Populated"], rows)


def dimension_summary(m: Model) -> str:
    rows = [[m.titles[s], len(m.nodes[s])] + m.dimension_table(m.nodes[s]) for s in m.slugs]
    rows.append(["**All modules**", len(m.all_nodes)] + m.dimension_table(m.all_nodes))
    return table(["Module", "Nodes"] + nh.DIMENSION_NAMES, rows)


def match_concepts(m: Model, keywords: list[str], limit: int = 4):
    gl = [g for g in m.c.globals
          if nh.keyword_hits(" ".join([g["term"]] + list(g.get("aliases") or [])), keywords)]
    gl.sort(key=lambda g: (-len(m.refs_in.get(g["id"], [])), gnum(g["id"])))
    nodes = [n for n in m.all_nodes if nh.keyword_hits(n["title"], keywords)]
    nodes.sort(key=lambda n: (-len(m.refs_in.get(n["id"], [])), m._ref_sort(n["id"])))
    return gl[:limit], nodes[:limit], len(gl), len(nodes)


def fed_trace(m: Model) -> str:
    out = []
    for i, (step, kws) in enumerate(FED_TRACE_STEPS, 1):
        gl, nodes, ng, nn = match_concepts(m, kws)
        status = "matched" if (ng or nn) else "**MISSING**"
        out.append(f"**{i}. {step}** — {status} (search words: {', '.join(f'`{k}`' for k in kws)})")
        if gl:
            out.append("  - Concepts: " + "; ".join(
                f"`{g['id']}` {g['term']} (home: {g.get('home_module')})" for g in gl)
                + (f"; +{ng - len(gl)} more" if ng > len(gl) else ""))
        if nodes:
            out.append("  - Nodes: " + "; ".join(f"`{n['id']}` {n['title']}" for n in nodes)
                       + (f"; +{nn - len(nodes)} more" if nn > len(nodes) else ""))
        out.append("")
    missing = sum(1 for _, kws in FED_TRACE_STEPS if not any(match_concepts(m, kws)[2:]))
    out.append(f"DERIVED: {len(FED_TRACE_STEPS) - missing} of {len(FED_TRACE_STEPS)} steps have at least one "
               f"keyword match; {missing} {'has' if missing == 1 else 'have'} none.")
    out += ["", "**Is the chain connected?** (DERIVED) A keyword match shows that a step's vocabulary exists, not "
            "that the graph carries the reasoning from one step to the next. For each consecutive pair of steps, the "
            "table shows whether any matched node (or the home node of a matched concept) links directly to any match "
            "of the other step.", ""]
    rows = []
    sets = [matched_ids(m, kws) for _, kws in FED_TRACE_STEPS]
    for i in range(len(FED_TRACE_STEPS) - 1):
        fwd = direct_links(m, sets[i], sets[i + 1])
        back = direct_links(m, sets[i + 1], sets[i])
        if not sets[i] or not sets[i + 1]:
            verdict = "MISSING (a step has no match)"
        elif fwd or back:
            verdict = "linked"
        else:
            verdict = "**no direct link**"
        example = (fwd or back)[:2]
        rows.append([f"{i + 1} → {i + 2}", verdict, len(fwd), len(back),
                     "; ".join(f"`{a}` → `{b}`" for a, b in example) or "—"])
    out.append(table(["Steps", "Reading", "Links forward", "Links backward", "Example links"], rows))
    unlinked = sum(1 for r in rows if r[1] != "linked")
    out += ["", f"DERIVED: {len(rows) - unlinked} of {len(rows)} consecutive step pairs are directly linked in the "
            f"graph; {unlinked} are not."]
    origin = sets[0] | sets[1] | sets[3]
    rows2 = []
    for i, (step, _) in enumerate(FED_TRACE_STEPS):
        if i in (0, 1, 3):
            continue
        if not sets[i]:
            rows2.append([f"{i + 1}. {step}", "MISSING (no match)", "—"])
            continue
        links = direct_links(m, sets[i], origin) + direct_links(m, origin, sets[i])
        rows2.append([f"{i + 1}. {step}", "linked" if links else "**no direct link**",
                      "; ".join(f"`{a}` → `{b}`" for a, b in links[:2]) or "—"])
    linked2 = sum(1 for r in rows2 if r[1] == "linked")
    out += ["", "INTERPRETATION: from step 8 onward the brief's steps are largely *parallel* consequences of the "
            "hike rather than one chain, so a missing link between two neighbours (e.g. bank profitability → "
            "foreign exchange) is expected. The stronger test is whether each consequence connects back to the rate "
            "shock itself: the Fed (step 1), the policy rate (step 2) or the Treasury curve (step 4).", "",
            table(["Step", "Linked to the rate shock?", "Example links"], rows2), "",
            f"DERIVED: {linked2} of {len(rows2)} later steps link directly to the rate-shock concepts. Steps with "
            "no direct link are where a learner following the graph would have to make the connection unaided."]
    return "\n".join(out)


def matched_ids(m: Model, keywords: list[str]) -> set[str]:
    """Every node whose title matches, plus every matching global and its home node."""
    ids = {n["id"] for n in m.all_nodes if nh.keyword_hits(n["title"], keywords)}
    for g in m.c.globals:
        if nh.keyword_hits(" ".join([g["term"]] + list(g.get("aliases") or [])), keywords):
            ids.add(g["id"])
            if g["id"] in m.home_node:
                ids.add(m.home_node[g["id"]])
    return ids


def direct_links(m: Model, src: set[str], dst: set[str]) -> list[tuple[str, str]]:
    out = []
    for s in sorted(src, key=m._ref_sort):
        if s.startswith("G"):
            continue
        for t in m.refs_out.get(s, []):
            if t in dst and t != s:
                out.append((s, t))
    return out


def render_00(m: Model) -> str:
    return fill_template(F00, {
        "EXPORT_STAMP": m.stamp(),
        "LABEL_LEGEND": LABEL_LEGEND,
        "CORPUS_FACTS_TABLE": corpus_facts_table(m),
        "MODULE_TABLE": module_table(m),
        "MILESTONE_HISTORY": milestone_history(m),
        "PILOT_FACTS": pilot_facts(m),
        "PROVENANCE_FACTS": provenance_facts(m),
        "PERSPECTIVE_SUPPORT_TABLE": perspective_support_table(m),
        "FILE_MAP": file_map(m),
    })


def render_02(m: Model) -> str:
    return fill_template(F02, {
        "EXPORT_STAMP": m.stamp(),
        "LABEL_LEGEND": LABEL_LEGEND,
        "QUESTION_FIELD_MAP": question_field_map(m),
        "FIELD_FILL_TABLE": field_fill_table(m),
        "DIMENSION_SIGNAL_SUMMARY": dimension_summary(m),
        "FED_TRACE": fed_trace(m),
        "PILOT_FACTS": pilot_facts(m),
    })


# ---------------------------------------------------------------------------
# 01 — architecture
# ---------------------------------------------------------------------------

def render_01(m: Model) -> str:
    c = m.c
    L = package_header(m, "01 — Knowledge Graph Architecture",
                       "How the existing knowledge system is actually constructed: its units, fields, relationship "
                       "types, design rules, validation and provenance. Use this file together with the module files "
                       "when you want a picture of **what exists**, without the vision documents.")
    L += ["## 1. At a glance — DERIVED", "", corpus_facts_table(m), "", module_table(m), ""]

    L += ["## 2. The one rule: canonical JSON is the source of truth — DOCUMENTED", "",
          "`content/` (JSON) is the single source of truth (ADR-001). The original markdown node maps are frozen in "
          "`legacy/markdown/` for provenance only. Everything in `graph/` (the edge list, indexes, health reports) is "
          "a build output regenerated by `pipeline/build/build_graph.py` and never edited by hand. A strict validator "
          "(`pipeline/validate/validate.py --strict`) must pass before any change is accepted. Full text: Appendix A–B.",
          ""]

    L += ["## 3. Units of knowledge — DOCUMENTED", "",
          "- **Module:** a domain of finance (`content/modules/<slug>/module.json`). Every module has exactly five "
          "zones.",
          "- **Zone:** one of five ordered sections of a module (`zones/z1.json` … `z5.json`). Each has a *front door* "
          "node (Zn.1) where a learner enters it.",
          "- **Zone node:** the learning unit, ID `<slug>.z<zone>.<ordinal>` (local ID `Z2.9`). Four required fields: "
          "`quick_definition`, `explainer_covers` (bullets, basic → technical), `connects_to` (graph edges) and `tag`.",
          "- **Global:** a shared concept in the glossary (`content/glossary/globals.json`), IDs `G1…` append-only. "
          "Each global has exactly one home node that explains it in depth; other modules reference it by ID rather "
          "than redefining it (\"back-link, don't re-home\").",
          "- **Lesson / path / assessment:** the separate presentation layer (ADR-004), described in §9.", ""]

    kinds = defaultdict(list)
    for s in m.slugs:
        kinds[c.modules[s]["kind"]].append(m.titles[s])
    L += ["### Module kinds", "", table(["Kind", "Modules", "Meaning (summary of the design documents)"],
                                       [[k, ", ".join(v), KIND_MEANING.get(k, "MISSING: no documented meaning")]
                                        for k, v in sorted(kinds.items())]), ""]
    L += ["### Node tags — DERIVED", "", table(["Tag", "Nodes"], [[t, v] for t, v in sorted(
        Counter(n["tag"] for n in m.all_nodes).items(), key=lambda kv: (-kv[1], kv[0]))]), "",
          "Tag meanings (five-zone template): `core` = a module's own teaching node; `process` = a step in the "
          "module's core workflow; `branch` = one strategy/style/product branch in Zone 2; `global` = the home node "
          "of a shared concept.", ""]

    L += ["## 4. Fields and how often they are populated — DERIVED", "", field_fill_table(m), "",
          "Field meanings (DOCUMENTED): `explainer_covers` holds the teaching content as bullets; `connects_to` holds "
          "structured edge targets; `connects_to_raw` keeps the author's original connection sentence, including the "
          "*reason* for each link; `real_world_layer` notes where the concept shows up in practice or in a named "
          "source; `gaps` holds structured gap records (`kind`, `note`, `needed_source`); `source_refs` is a reserved "
          "attribution field (empty everywhere).", ""]

    edge_kinds = Counter(e["kind"] for e in c.edges)
    L += ["## 5. Relationship types — DOCUMENTED / DERIVED", "",
          table(["Edge kind", "Count", "Meaning"], [
              ["references", edge_kinds.get("references", 0), "A node links to another node or a global it uses "
               "(from `connects_to`). Untyped: it does not say *how* the two relate."],
              ["home_of", edge_kinds.get("home_of", 0), "A node is the deep-explainer home of a global."],
              ["disambiguates", edge_kinds.get("disambiguates", 0), "Two globals that learners confuse are explicitly "
               "contrasted (`disambiguate_with`)."]]), "",
          "**MISSING:** there are no typed *causal*, *prerequisite*, *mathematical*, *mechanism* or *transmission* "
          "edges. The *why* of each link exists only as prose in `connects_to_raw`. This export attributes that prose "
          "to each link (parsed for "
          f"{sum(len(v) for v in m.rationale.values())} of {edge_kinds.get('references', 0)} reference links; "
          f"{sum(1 for v in m.rationale.values() for r in v.values() if r['explained'])} carry an explanatory note) "
          "and assigns candidate types by keyword (INFERRED; see `" + F34 + "` and `" + F35 + "`).", ""]

    L += ["## 6. Derived and experimental artifacts — DOCUMENTED", "",
          "The `graph/` directory is generated: `graph.json` (all edges), `inbound.json` / `outbound.json`, "
          "`by_module.json`, `cross_module_edges.json`, `module_dependencies.json`, `most_referenced_globals.json`, "
          "`orphan_low_reference.json`, `graph_health_report.md`, and **`prerequisites.json`, which is experimental "
          "and explicitly not canonical** (suggested learning order only). See Appendix G.", ""]

    L += ["## 7. Design invariants — DOCUMENTED", "",
          "1. `content/` JSON is the only editable source of truth; `legacy/markdown/` is frozen; `graph/` is generated.",
          "2. Global IDs are append-only: never renumbered or reused; a new module's globals start at the current "
          "maximum + 1.",
          "3. Exactly five zones per module; the `Zn.m` ID scheme; four required node fields.",
          "4. One home per global; other modules back-link rather than redefine.",
          "5. Confusable concepts get explicit disambiguation links.",
          "6. Gaps are structured records on the node, not prose tags.",
          "7. Ambiguous judgment calls are recorded in `docs/MIGRATION_DEFECTS.md` rather than silently decided.",
          ""]

    L += ["## 8. Validation — DOCUMENTED", "",
          "`python pipeline/validate/validate.py --strict` checks schemas, ID formats, reference integrity, zone "
          "structure, global contiguity and home uniqueness, and (since P0) the lesson-layer rules V-1…V-13. The "
          "status documents record strict validation at 0 errors, 0 warnings for the current corpus. This exporter "
          "does not run the validator; it reads the validated content.", ""]

    p = pilot_stats(m)
    L += ["## 9. The lesson layer and the app — DOCUMENTED / DERIVED", "",
          "ADR-004 separates **presentation content** (lessons, paths, assessments in `content/lessons/`, "
          "`content/paths/`, `content/assessments/`) from the graph: lessons reference graph IDs, and the graph never "
          "depends on lessons. A lesson declares what it `teaches` (globals), what it `draws_on` (zone nodes), and what "
          "it `connects` to, and is a sequence of typed screens. "
          f"Current layer: {p['lessons']} lessons, {len(c.paths)} path, {p['items']} assessment items — all Fixed "
          "Income. A minimal Next.js app reads the canonical JSON at build time (no database, no accounts) and was "
          "deployed for the pilot. Full design: `" + F40 + "`.", ""]

    cited = sum(1 for n in m.all_nodes if m.citations[n["id"]])
    L += ["## 10. Provenance infrastructure — DOCUMENTED / DERIVED", "",
          f"- **Original node maps** (`legacy/markdown/`): {len(m.legacy)} modules. Their introductions state what each "
          "module is for and which sources it was mapped from.",
          f"- **Research dossiers** (`research_dossiers/`): {len(c.dossiers)} sector modules, with source manifests, "
          "chapter summaries, concept inventories and handoff notes.",
          f"- **Inline citations** in node text: {cited} of {len(m.all_nodes)} nodes.",
          "- **Structured attribution** (`source_refs`): empty on every node — MISSING.",
          "Details: `" + F38 + "`.", ""]

    known = first_section(m.doc("project_status"), r"Known defects")
    L += ["## 11. Known structural defects — DOCUMENTED", "",
          known or "(section not found)", "", "The full defect register is reproduced in `" + F39 + "`.", ""]

    L += ["## 12. How this export was produced — DOCUMENTED", "",
          "Generated by `pipeline/export/export_notebooklm_research_package.py` (standard-library Python, no network, "
          "no language model). Output is deterministic: the same repository commit produces byte-identical files. "
          "Node text is reproduced verbatim from `content/`; counts are computed; heuristic labels use disclosed "
          "vocabularies (below). Excluded: verbatim book extracts kept local for copyright reasons, PDFs and other "
          "binary files, and the app's source code.", "", "### Disclosed heuristics (INFERRED labels)", "",
          nh.lexicon_disclosure_md(), ""]

    L += ["---", "", "## Appendices — verbatim design documents (DOCUMENTED)", "",
          "Reproduced unchanged except that headings are nested under each appendix.", ""]
    appendices = [
        ("A", "Architecture overview (`docs/architecture.md`)", "architecture"),
        ("B", "ADR-001 — JSON is canonical", "adr_001"),
        ("C", "The five-zone template (`docs/five_zone_template.md`)", "five_zone_template"),
        ("D", "ADR-002 — Core-concept zone semantics", "adr_002"),
        ("E", "ADR-003 — Sector topology", "adr_003"),
        ("F", "Sector layer design (`docs/SECTOR_LAYER_DESIGN.md`)", "sector_layer_design"),
        ("G", "Graph health and derived artifacts (`docs/GRAPH_HEALTH.md`)", "graph_health_doc"),
        ("H", "ADR-004 — Presentation-layer separation", "adr_004"),
    ]
    for letter, title, key in appendices:
        body = m.doc(key)
        L += [f"## Appendix {letter} — {title}", "",
              nh.demote_headings(strip_h1(body), 2) if body else "MISSING: document not found in the repository.", ""]
    return "\n".join(L).rstrip() + "\n"


def strip_h1(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    return "\n".join(lines).strip()


def first_section(text: str, heading_regex: str) -> str:
    secs = nh.extract_sections(text, heading_regex)
    return secs[0][1] if secs else ""


# ---------------------------------------------------------------------------
# Module files
# ---------------------------------------------------------------------------

def render_node(m: Model, n: dict, prereqs: dict[str, list]) -> list[str]:
    nid = n["id"]
    L = [f"#### `{nid}` — {n['title']}", ""]
    meta = [f"local ID `{n['local_id']}`", f"tag `{n['tag']}`"]
    if n.get("global_id"):
        g = m.glob.get(n["global_id"])
        meta.append(f"home of `{n['global_id']}` {g['term'] if g else ''}".rstrip())
    if n.get("hosts_globals"):
        meta.append("also hosts " + ", ".join(f"`{x}`" for x in n["hosts_globals"]))
    L += ["- " + " · ".join(meta), f"- **Quick definition (DOCUMENTED):** {n.get('quick_definition', '')}", ""]
    if n.get("explainer_covers"):
        L += ["**Explainer (DOCUMENTED):**", ""] + [f"- {b}" for b in n["explainer_covers"]] + [""]
    conns = n.get("connects_to", [])
    if conns:
        L += ["**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**", ""]
        rats = m.rationale[nid]
        for x in conns:
            ref = x["ref"]
            r = rats.get(ref)
            line = f"- → {m.label(ref)}"
            tm = m.module_of(ref)
            if tm and tm != n["module"]:
                line += f" *(module: {m.titles.get(tm, tm)})*"
            if r:
                line += f" — “{r['text']}”"
                types = nh.classify_rationale(r["text"])
                if types:
                    line += f" [INFERRED type: {', '.join(types)}]"
                if r["match"] == "ambiguous":
                    line += " [note attribution ambiguous]"
            else:
                line += " — (no author note could be attributed to this link)"
            L.append(line)
        L.append("")
    inbound = [s for s in m.refs_in.get(nid, []) if not s.startswith("G")]
    if inbound:
        shown = inbound[:15]
        L += [f"**Referenced by (DERIVED):** {len(inbound)} node(s) — " + "; ".join(m.label(s) for s in shown)
              + (f"; +{len(inbound) - len(shown)} more" if len(inbound) > len(shown) else ""), ""]
    if n.get("real_world_layer"):
        L += [f"**Real-world layer (DOCUMENTED):** {n['real_world_layer']}", ""]
    cites = m.citations[nid]
    L += ["**Inline source citations (DERIVED from the text):** " +
          ("; ".join(cites) if cites else "MISSING — this node's text names no source with a chapter/part reference."), ""]
    if n.get("gaps"):
        L += ["**Recorded gaps (DOCUMENTED):**", ""]
        for g in n["gaps"]:
            ns = g.get("needed_source")
            L.append(f"- `{g.get('kind')}` — {g.get('note')}" + (f" (needed source: {ns})" if ns else ""))
        L.append("")
    pr = prereqs.get(nid)
    if pr:
        L += ["**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** " +
              "; ".join(f"{m.label(p['prerequisite'])} ({p.get('reason')})" for p in pr), ""]
    return L


def prereq_index(m: Model) -> dict[str, list]:
    out = {}
    for slug, rows in (m.c.prerequisites.get("modules") or {}).items():
        for r in rows:
            out[r["node"]] = r.get("suggested_prerequisites", [])
    return out


def render_module(m: Model, slug: str, prereqs: dict[str, list]) -> str:
    c = m.c
    mod = c.modules[slug]
    nodes = m.nodes[slug]
    title = mod["title"]
    homed = sorted((g for g in c.globals if g.get("home_module") == slug), key=lambda g: gnum(g["id"]))
    L = package_header(m, f"Module: {title} (`{slug}`)",
                       f"A self-contained export of the **{title}** module: what it represents, where it sits in the "
                       f"financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what "
                       f"is missing, and the full text of all {len(nodes)} nodes.")

    # 1. At a glance
    cited = sum(1 for n in nodes if m.citations[n["id"]])
    rwl = sum(1 for n in nodes if n.get("real_world_layer"))
    gapn = sum(1 for n in nodes if n.get("gaps"))
    bullets = sum(len(n.get("explainer_covers", [])) for n in nodes)
    L += ["## 1. Module at a glance — DOCUMENTED / DERIVED", "", table(["Item", "Value"], [
        ["Kind", f"`{mod['kind']}` — {KIND_MEANING.get(mod['kind'], 'MISSING')}"],
        ["Build order", f"{mod.get('build_order')} of {len(m.slugs)}"],
        ["Status / visibility", f"{mod.get('status')} / {mod.get('visibility')}"],
        ["Zones", " → ".join(f"Z{z['zone']} {z['title']}" for z in mod.get("zones", []))],
        ["Zone nodes", len(nodes)],
        ["Shared concepts homed here", f"{len(homed)}" + (f" ({homed[0]['id']}–{homed[-1]['id']})" if homed else "")],
        ["Explainer bullets", bullets],
        ["Nodes with a real-world layer", f"{rwl}/{len(nodes)}"],
        ["Nodes citing a source inline", f"{cited}/{len(nodes)}"],
        ["Nodes with recorded gaps", f"{gapn}/{len(nodes)}"],
        ["Original node map", f"`legacy/markdown/{LEGACY_MAPS[slug]}`" if slug in m.legacy else "none"],
        ["Research dossier", f"`research_dossiers/{slug}/`" if slug in c.dossiers else "none"],
    ]), ""]

    # 2. What it represents
    front = next((n for n in nodes if n["local_id"] == "Z1.1"), nodes[0] if nodes else None)
    L += ["## 2. What this module represents and why it matters", "",
          "### 2.1 In the repository's own words — DOCUMENTED", ""]
    if front:
        L += [f"Front-door node `{front['id']}` — **{front['title']}**:", "", quote_block(front.get("quick_definition", "")), ""]
    if slug in m.legacy:
        pre = nh.split_preamble(m.legacy[slug])
        L += ["### 2.2 Original design intent — DOCUMENTED (frozen node map)", "",
              f"The introduction of the original node map `legacy/markdown/{LEGACY_MAPS[slug]}`, reproduced verbatim. "
              "It records the author's intent, scope and sources at design time; where it differs from the canonical "
              "JSON, the JSON wins (ADR-001).", "",
              nh.demote_headings(pre, 3), ""]
    elif slug in m.handoff:
        path, text = m.handoff[slug]
        L += ["### 2.2 Original design record — DOCUMENTED (dossier handoff note)", "",
              f"This sector module has no frozen node map; its design record is the dossier handoff note `{path}`, "
              "reproduced verbatim.", "", nh.demote_headings(strip_h1(text), 3), ""]
    else:
        L += ["### 2.2 Original design intent", "", "MISSING: no node map or handoff note found for this module.", ""]

    L += ["### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED", "",
          f"`{mod['kind']}` module: {KIND_MEANING.get(mod['kind'], 'MISSING')}", ""]

    # 3. Structure
    L += ["## 3. Internal structure — DOCUMENTED", ""]
    for z in mod.get("zones", []):
        zn = [n for n in nodes if int(n["zone"]) == int(z["zone"])]
        L.append(f"- **Zone {z['zone']} — {z['title']}** (front door `{z.get('front_door')}`, {len(zn)} nodes): "
                 + "; ".join(f"`{n['local_id']}` {n['title']}" for n in zn))
    L.append("")

    # 4. Relationships
    out_ct, in_ct, out_c, in_c = m.module_links(slug)
    L += ["## 4. Relationships with other modules — DERIVED", "",
          "**Foundational dependencies** — other modules whose nodes or homed concepts this module references:", ""]
    if out_ct:
        for om, v in sorted(out_ct.items(), key=lambda kv: (-kv[1], kv[0])):
            top = sorted(out_c[om].items(), key=lambda kv: (-kv[1], m._ref_sort(kv[0])))[:6]
            L.append(f"- {m.titles.get(om, om)}: {v} link(s) — " + "; ".join(m.label(r) for r, _ in top))
    else:
        L.append("- none")
    L += ["", "**Downstream use** — other modules that reference this module's nodes or the concepts it homes:", ""]
    if in_ct:
        for om, v in sorted(in_ct.items(), key=lambda kv: (-kv[1], kv[0])):
            top = sorted(in_c[om].items(), key=lambda kv: (-kv[1], m._ref_sort(kv[0])))[:6]
            L.append(f"- {m.titles.get(om, om)}: {v} link(s) — " + "; ".join(m.label(r) for r, _ in top))
    else:
        L.append("- none")
    unlinked = [m.titles[s] for s in m.slugs if s != slug and s not in out_ct and s not in in_ct]
    L += ["", f"**Not linked in either direction:** {', '.join(unlinked) if unlinked else 'none'}.", ""]
    dis = [(a, b) for a, b in m.disamb if any(m.glob.get(x, {}).get("home_module") == slug for x in (a, b))]
    if dis:
        L += ["**Disambiguation pairs involving concepts homed here (DOCUMENTED):** "
              + "; ".join(f"{m.label(a)} ↔ {m.label(b)}" for a, b in dis), ""]

    # 5. Concepts homed
    L += ["## 5. Shared concepts homed in this module — DOCUMENTED", ""]
    if homed:
        rows = []
        for g in homed:
            users = sorted({m.module_of(s) for s in m.refs_in.get(g["id"], []) if not s.startswith("G")} - {slug})
            rows.append([g["id"], g["term"], g.get("quick_definition", ""), m.home_node.get(g["id"], "—"),
                         len(users)])
        L += [table(["ID", "Term", "Definition", "Home node", "Other modules using it"], rows), ""]
    else:
        L += ["None: this module contributes no shared concepts.", ""]

    # 6. Depth & dimensions
    L += ["## 6. Depth and coverage signals", "",
          "Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `"
          + F01 + "` §12). A high share means the words appear, not that the dimension is well taught; a low share "
          "is a place to look.", "",
          table(["Scope", "Nodes"] + nh.DIMENSION_NAMES,
                [[f"Zone {z['zone']} {z['title']}", len([n for n in nodes if int(n['zone']) == int(z['zone'])])]
                 + m.dimension_table([n for n in nodes if int(n["zone"]) == int(z["zone"])])
                 for z in mod.get("zones", [])]
                + [["**Module**", len(nodes)] + m.dimension_table(nodes)]
                + [["*All modules*", len(m.all_nodes)] + m.dimension_table(m.all_nodes)]), ""]

    # 7. Provenance
    L += ["## 7. Source provenance", ""]
    by_author = defaultdict(list)
    for n in nodes:
        for cte in m.citations[n["id"]]:
            by_author[nh.citation_author(cte)].append(f"`{n['local_id']}` ({cte})")
    L += ["**Inline citations found in node text (DERIVED):**", ""]
    if by_author:
        for a in sorted(by_author):
            L.append(f"- **{a}:** " + "; ".join(by_author[a]))
    else:
        L.append("- none detected (citations without a chapter/part/page marker are not detected).")
    uncited = [n["local_id"] for n in nodes if not m.citations[n["id"]]]
    L += ["", f"**Nodes with no inline attribution (MISSING):** {len(uncited)}/{len(nodes)}"
          + (": " + ", ".join(uncited) if uncited else "") + ".", ""]
    srcs = sorted((s for s in c.sources.values() if slug in s.modules), key=lambda s: s.title.lower())
    if srcs:
        L += ["**Dossier sources (DERIVED coverage class from dossier evidence; see `" + F38 + "`):**", "",
              table(["Source", "Author", "Type", "Coverage", "Evidence"],
                    [[s.title, s.author or "—", s.source_type or "—", s.coverage, s.coverage_rationale] for s in srcs]), ""]
    if slug in m.legacy and nh.extract_sections(m.legacy[slug], LEGACY_SOURCE_NOTES):
        L += ["The original node map's own source notes are quoted in §2.2.", ""]

    # 8. Limitations
    L += ["## 8. Known limitations and gaps — DOCUMENTED", ""]
    gap_nodes = [n for n in nodes if n.get("gaps")]
    if gap_nodes:
        for n in gap_nodes:
            for g in n["gaps"]:
                ns = g.get("needed_source")
                L.append(f"- `{n['local_id']}` {n['title']} — `{g.get('kind')}`: {g.get('note')}"
                         + (f" (needed source: {ns})" if ns else ""))
    else:
        L.append("- No structured gaps are recorded on this module's nodes.")
    defect_lines = [l.strip() for l in m.doc("migration_defects").splitlines()
                    if (slug in l or title in l) and l.strip().startswith(("-", "|", "*"))]
    if defect_lines:
        L += ["", "Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):", ""] + defect_lines
    if slug in m.legacy:
        for head, body in nh.extract_sections(m.legacy[slug], LEGACY_SOURCE_GAPS):
            L += ["", f"From the original node map — *{head}*:", "", nh.demote_headings(body, 3)]
    L.append("")

    # 9. Research questions
    dims = dict(zip(nh.DIMENSION_NAMES, m.dimension_table(nodes)))
    weakest = sorted((d for d in nh.DIMENSION_NAMES if d != "5 Relationships"),
                     key=lambda d: (float(dims[d].rstrip('%')) if dims[d] != 'n/a' else 0, d))[:2]
    L += ["## 9. Open research questions for this module — INTERPRETATION", "",
          f"1. The weakest dimension signals here are {weakest[0]} ({dims[weakest[0]]}) and {weakest[1]} "
          f"({dims[weakest[1]]}). Which nodes most need that content, and which sources supply it?",
          f"2. {len(uncited)} of {len(nodes)} nodes carry no inline attribution. Which original sources support them, "
          "and do those sources agree with the node text?",
          "3. Which concepts that a professional in this area relies on have no node at all? Compare against the "
          "original literature (02 §6).",
          f"4. This module links most to: {', '.join(m.titles.get(k, k) for k, _ in sorted(out_ct.items(), key=lambda kv: (-kv[1], kv[0]))[:3]) or 'none'}. "
          f"It has no links with: {', '.join(unlinked[:5]) or 'none'}. Are those absences real, or missing connections?",
          "5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare "
          "references that a learner could not follow?"]
    if gap_nodes:
        L.append(f"6. {sum(len(n['gaps']) for n in gap_nodes)} recorded gaps (§8) name missing or thin sources. "
                 "Which can be closed with materials already in the Drive library?")
    L.append("")

    # 10. Full node content
    L += ["## 10. Full node content — DOCUMENTED", "",
          "Every node in zone order, reproduced from `content/modules/" + slug + "/zones/`.", ""]
    for z in mod.get("zones", []):
        L += [f"### Zone {z['zone']} — {z['title']}", ""]
        for n in [n for n in nodes if int(n["zone"]) == int(z["zone"])]:
            L += render_node(m, n, prereqs)

    if slug in m.legacy:
        tissue = nh.extract_sections(m.legacy[slug], LEGACY_TISSUE)
        if tissue:
            L += ["## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)", ""]
            for head, body in tissue:
                L += [f"### {head}", "", nh.demote_headings(body, 3), ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 30 — glossary
# ---------------------------------------------------------------------------

def render_30(m: Model) -> str:
    c = m.c
    L = package_header(m, "30 — Glossary of Shared Concepts (Globals)",
                       f"All {len(c.globals)} shared concepts, grouped by the module that homes them. A global is "
                       "explained in depth at exactly one home node; other modules reference it by ID.")
    cats = Counter(g.get("category") or "—" for g in c.globals)
    L += ["## Categories used — DERIVED", "", table(["Category", "Globals"],
                                                   [[k, v] for k, v in sorted(cats.items(), key=lambda kv: (-kv[1], kv[0]))]), ""]
    for s in m.slugs + sorted({g.get("home_module") for g in c.globals} - set(m.slugs) - {None}):
        gs = sorted((g for g in c.globals if g.get("home_module") == s), key=lambda g: gnum(g["id"]))
        if not gs:
            continue
        L += [f"## Homed in {m.titles.get(s, s)} (`{s}`)", ""]
        for g in gs:
            users = [x for x in m.refs_in.get(g["id"], []) if not x.startswith("G")]
            mods = Counter(m.module_of(x) for x in users)
            L += [f"### `{g['id']}` — {g['term']}", "",
                  f"- **Definition (DOCUMENTED):** {g.get('quick_definition', '')}",
                  f"- **Aliases:** {', '.join(g.get('aliases') or []) or '—'} · **Category:** {g.get('category') or '—'}",
                  f"- **Home:** {g.get('home_module')} {g.get('home_zone') or ''} → node "
                  f"{m.label(m.home_node[g['id']]) if g['id'] in m.home_node else 'MISSING'} · "
                  f"**Contributed by:** {g.get('contributed_by') or '—'} · **Status:** {g.get('status') or '—'}",
                  f"- **Referenced by (DERIVED):** {len(users)} node(s) in {len(mods)} module(s)"
                  + (": " + ", ".join(f"{m.titles.get(k, k)} {v}" for k, v in
                                     sorted(mods.items(), key=lambda kv: (-kv[1], kv[0]))) if mods else ""),
                  ]
            if g.get("disambiguate_with"):
                L.append("- **Do not confuse with (DOCUMENTED):** " + ", ".join(m.label(x) for x in g["disambiguate_with"]))
            L.append("")
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 31 — hierarchy
# ---------------------------------------------------------------------------

def render_31(m: Model) -> str:
    c = m.c
    L = package_header(m, "31 — Perspective 1: Domain Hierarchy",
                       "The graph's own hierarchy: kind of module → module → zone → node, with each node's one-line "
                       "definition. Designed as the cleanest input for a hierarchical mind map of **what exists**. "
                       "Cross-links are deliberately left out here; see `" + F33 + "`.")
    L += ["The grouping by module kind and the module → zone → node structure are DOCUMENTED. The single root "
          "\"Finance (as encoded in this graph)\" is DERIVED and does not imply complete coverage of finance.", ""]
    order = ["role", "core-concept", "asset-class", "sector-layer1"]
    kind_title = {"role": "Professional roles and industries", "core-concept": "Core economic concepts",
                  "asset-class": "Asset classes and markets", "sector-layer1": "Industry sectors"}
    kinds = sorted({c.modules[s]["kind"] for s in m.slugs}, key=lambda k: (order.index(k) if k in order else 99, k))
    L += ["# Finance (as encoded in this graph)", ""]
    for k in kinds:
        L += [f"## {kind_title.get(k, k)} (`{k}`)", ""]
        for s in [s for s in m.slugs if c.modules[s]["kind"] == k]:
            L += [f"### {m.titles[s]}", ""]
            for z in c.modules[s].get("zones", []):
                L += [f"#### Zone {z['zone']}: {z['title']}", ""]
                for n in [n for n in m.nodes[s] if int(n["zone"]) == int(z["zone"])]:
                    L.append(f"- **{n['title']}** (`{n['id']}`): {n.get('quick_definition', '')}")
                L.append("")
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 32 — dependencies
# ---------------------------------------------------------------------------

def render_32(m: Model, prereqs: dict[str, list]) -> str:
    c = m.c
    L = package_header(m, "32 — Perspective 2: Conceptual Dependencies",
                       "What must be understood before what. The repository has **no canonical prerequisite edges**; "
                       "this file assembles the three kinds of dependency evidence that do exist, each labeled.")
    L += ["## 1. Module-level dependencies — DERIVED (`graph/module_dependencies.json`, generated by the build)", "",
          "How many reference edges from each module point into each other module (`global` = into the shared glossary):", ""]
    for s in m.slugs:
        deps = c.module_dependencies.get(s, {})
        L.append(f"- **{m.titles[s]}** → " + (", ".join(f"{m.titles.get(k, k)} {v}" for k, v in
                                                       sorted(deps.items(), key=lambda kv: (-kv[1], kv[0]))) or "none"))
    L += ["", "## 2. Concept-level dependencies: concepts each module borrows rather than teaches — DERIVED", "",
          "Under the back-link rule, a module that references a global homed elsewhere depends on the home module "
          "for that concept. The most-borrowed concepts per module:", ""]
    for s in m.slugs:
        borrowed = Counter()
        for n in m.nodes[s]:
            for t in m.refs_out.get(n["id"], []):
                if t.startswith("G") and m.glob.get(t, {}).get("home_module") not in (s, None):
                    borrowed[t] += 1
        top = sorted(borrowed.items(), key=lambda kv: (-kv[1], gnum(kv[0])))[:12]
        L.append(f"- **{m.titles[s]}** borrows {len(borrowed)} concepts; most used: "
                 + ("; ".join(f"{m.label(g)} from {m.titles.get(m.glob[g].get('home_module'), '?')} ×{v}" for g, v in top)
                    or "none"))
    L.append("")
    legacy_dep = [(s, h, b) for s in m.slugs if s in m.legacy
                  for h, b in nh.extract_sections(m.legacy[s], LEGACY_DEPENDENCY)]
    if legacy_dep:
        L += ["## 3. Authored dependency orderings — DOCUMENTED (frozen node maps)", ""]
        for s, h, b in legacy_dep:
            L += [f"### {m.titles[s]} — {h}", "", nh.demote_headings(b, 3), ""]
    L += ["## 4. Node-level suggested prerequisites — EXPERIMENTAL (non-canonical)", "",
          quote_block(f"{c.prerequisites.get('warning', '')} Method: {c.prerequisites.get('method', '')}"), "",
          "These suggestions come mostly from zone order and are a starting point for research, not established "
          "prerequisites.", ""]
    for s in m.slugs:
        L += [f"### {m.titles[s]}", ""]
        for n in m.nodes[s]:
            pr = prereqs.get(n["id"])
            if pr:
                L.append(f"- `{n['local_id']}` {n['title']} ← " + "; ".join(
                    f"`{m.node[p['prerequisite']]['local_id'] if p['prerequisite'] in m.node else p['prerequisite']}` "
                    f"({p.get('reason')})" for p in pr))
        L.append("")
    L += ["## 5. The only authored prerequisites: lesson order in the pilot path — DOCUMENTED", ""]
    for p in c.paths:
        for lid, req in path_lessons(p):
            L.append(f"- `{lid}` requires " + (", ".join(f"`{r}`" for r in req) or "nothing"))
    L += ["", "## 6. What is missing — MISSING", "",
          "- No canonical prerequisite relationship between nodes or globals (only lesson-to-lesson order in the "
          "single pilot path).",
          "- No cross-module learning sequence: build order records when modules were authored, not the order a "
          "learner should study them.", "- No difficulty or level metadata on nodes.", ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 33 — cross-domain connections
# ---------------------------------------------------------------------------

def render_33(m: Model) -> str:
    c = m.c
    L = package_header(m, "33 — Cross-Domain Connections (Horizontal View)",
                       "How individual concepts cut across otherwise separate modules. Use this to see a concept's "
                       "role throughout the system rather than inside one chapter.")
    # Module-to-module adjacency
    L += ["## 1. Module-to-module link counts — DERIVED", "",
          "Reference links from nodes in the row module to nodes in, or concepts homed in, another module:", ""]
    for s in m.slugs:
        out_ct, _, _, _ = m.module_links(s)
        L.append(f"- **{m.titles[s]}** → " + (", ".join(f"{m.titles.get(k, k)} {v}" for k, v in
                                                       sorted(out_ct.items(), key=lambda kv: (-kv[1], kv[0]))) or "none"))
    L.append("")
    # Concepts shared across many modules
    spread = []
    for g in c.globals:
        users = [x for x in m.refs_in.get(g["id"], []) if not x.startswith("G")]
        mods = {m.module_of(x) for x in users}
        spread.append((g, users, mods))
    spread.sort(key=lambda t: (-len(t[2]), -len(t[1]), gnum(t[0]["id"])))
    L += ["## 2. Concepts used across the most modules — DERIVED", "",
          table(["Concept", "Home", "Modules using it", "Referencing nodes"],
                [[f"{g['id']} {g['term']}", g.get("home_module"), len(mods), len(users)]
                 for g, users, mods in spread if len(mods) >= 3]), ""]
    L += ["## 3. How each widely shared concept is used, module by module — DOCUMENTED quotes", "",
          "For the 40 most widely shared concepts: every referencing node and the author's note explaining the link.", ""]
    for g, users, mods in spread[:40]:
        L += [f"### `{g['id']}` {g['term']} — home: {m.titles.get(g.get('home_module'), g.get('home_module'))}", "",
              f"*{g.get('quick_definition', '')}*", ""]
        for u in users:
            r = m.rationale.get(u, {}).get(g["id"])
            L.append(f"- {m.titles.get(m.module_of(u), '?')} · {m.label(u)}" + (f" — “{r['text']}”" if r else ""))
        L.append("")
    # Rate family
    rate = [t for t in spread if nh.keyword_hits(" ".join([t[0]["term"]] + list(t[0].get("aliases") or [])),
                                                 RATE_FAMILY_KEYWORDS)]
    L += ["## 4. The interest-rate family across the system — INFERRED selection, DERIVED counts", "",
          "Concepts whose name contains rate-related vocabulary ("
          + ", ".join(f"`{k}`" for k in RATE_FAMILY_KEYWORDS) + "), with the modules that use them:", "",
          table(["Concept", "Home", "Used by modules"],
                [[f"{g['id']} {g['term']}", m.titles.get(g.get("home_module"), g.get("home_module")),
                  ", ".join(sorted(m.titles.get(x, x) for x in mods if x)) or "—"] for g, users, mods in rate]), "",
          "**Rate channels from the vision (00 §10) with no concept or node title match (MISSING):** "
          + (", ".join(ch for ch, kws in [
              ("bank funding", ["bank funding", "deposit"]), ("mortgage lending", ["mortgage"]),
              ("consumer spending", ["consumer spending", "consumption"]),
              ("government debt sustainability", ["debt sustainability", "sovereign debt", "fiscal"]),
              ("foreign exchange", ["exchange rate", "currency", "currencies", "fx$"]),
              ("derivatives", ["derivative", "swap$", "swaps$", "futures", "option$", "options$"]),
              ("financial stability", ["financial stability", "systemic"]),
          ] if not any(match_concepts(m, kws)[2:])) or "none"), ""]
    # Disambiguation pairs
    L += ["## 5. Disambiguation pairs — DOCUMENTED", "",
          "Concepts that learners confuse, explicitly contrasted in the graph:", ""]
    for a, b in m.disamb:
        L.append(f"- {m.label(a)} ↔ {m.label(b)}")
    L.append("")
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 34 / 35 — inferred causal, transmission, mechanism, math
# ---------------------------------------------------------------------------

INFERRED_BANNER = ("> **INFERRED — read before using.** The repository has no typed causal, transmission, mechanism "
                   "or mathematical edges. Every item below is a sentence or link note that the authors wrote, "
                   "selected because it contains vocabulary listed in `" + F01 + "` §12. Selection does not "
                   "establish that a relationship is correct, complete or conditional. Quotes are verbatim, with "
                   "node IDs so each can be checked.")


def sentences_by_node(m: Model, nodes: list[dict], fn) -> list[tuple[dict, list[tuple[str, list[str]]]]]:
    out = []
    for n in nodes:
        found = []
        for b in n.get("explainer_covers", []):
            for sent in nh.split_sentences(b):
                sig = fn(sent)
                if sig:
                    found.append((sent, sig))
        if found:
            out.append((n, found))
    return out


def render_34(m: Model) -> str:
    L = package_header(m, "34 — Perspectives 3 & 9: Causal Relationships and Real-World Transmission",
                       "Where the graph's authored text describes one thing changing another, and how links carry a "
                       "development across modules.")
    L += [INFERRED_BANNER, ""]
    # Link notes typed causal
    L += ["## 1. Links whose author note reads as causal — INFERRED", ""]
    for s in m.slugs:
        rows = []
        for n in m.nodes[s]:
            for tgt, r in m.rationale[n["id"]].items():
                if "causal" in nh.classify_rationale(r["text"]):
                    rows.append(f"- `{n['local_id']}` {n['title']} → {m.label(tgt)} — “{r['text']}”")
        if rows:
            L += [f"### {m.titles[s]}", ""] + rows + [""]
    # Causal sentences
    L += ["## 2. Causal and transmission statements in node text — INFERRED", "",
          "Sentences with a directional verb plus a second signal (another directional verb or a causal connector).", ""]
    total = 0
    for s in m.slugs:
        found = sentences_by_node(m, m.nodes[s], nh.causal_signals)
        if not found:
            continue
        L += [f"### {m.titles[s]}", ""]
        for n, sents in found:
            L.append(f"#### `{n['id']}` — {n['title']}")
            for sent, sig in sents:
                total += 1
                L.append(f"- “{sent}” *(signals: {', '.join(dict.fromkeys(sig))})*")
            L.append("")
    # Cross-module transmission paths
    L += ["## 3. Cross-module transmission paths — DERIVED structure, INFERRED reading", "",
          "Two-step paths through the macro and fixed-income modules: a node elsewhere references a macro or "
          "fixed-income concept, which is itself linked onward. These are the routes along which a rates or credit "
          "development *could* be traced; whether the text explains the transmission must be checked.", ""]
    hubs = [g for g in m.c.globals if g.get("home_module") in ("macro-economics", "fixed-income")]
    hubs.sort(key=lambda g: (-len(m.refs_in.get(g["id"], [])), gnum(g["id"])))
    for g in hubs[:15]:
        users = [x for x in m.refs_in.get(g["id"], []) if not x.startswith("G")]
        mods = sorted({m.module_of(x) for x in users} - {g.get("home_module")})
        home = m.home_node.get(g["id"])
        onward = sorted({t for t in m.refs_out.get(home, [])} if home else set(), key=m._ref_sort)[:8]
        L += [f"- **{m.label(g['id'])}** (home {m.titles.get(g.get('home_module'))}) — reached from "
              f"{len(mods)} other module(s): {', '.join(m.titles.get(x, x) for x in mods) or 'none'}; its home node "
              f"links onward to: {', '.join(m.label(t) for t in onward) or 'nothing'}."]
    L += ["", f"DERIVED: {total} candidate causal/transmission sentences across {len(m.all_nodes)} nodes.", ""]
    return "\n".join(L).rstrip() + "\n"


def render_35(m: Model) -> str:
    L = package_header(m, "35 — Perspectives 4 & 5: Financial Mechanisms and Mathematical Relationships",
                       "Where the authored text describes how money, collateral and obligations move, and where it "
                       "states formulas or uses quantitative tools.")
    L += [INFERRED_BANNER, ""]
    L += ["## 1. Formula statements — INFERRED (contain an operator such as `=`, `×`, `÷`, `≈`)", ""]
    nform = 0
    for s in m.slugs:
        found = sentences_by_node(m, m.nodes[s], nh.formula_signals)
        if found:
            L += [f"### {m.titles[s]}", ""]
            for n, sents in found:
                for sent, _ in sents:
                    nform += 1
                    L.append(f"- `{n['id']}` {n['title']}: “{sent}”")
            L.append("")
    formulas = [(l["id"], sc.get("heading", ""), sc.get("formula")) for l in m.c.lessons
                for sc in l.get("screens", []) if sc.get("formula")]
    if formulas:
        L += ["### Formulas on pilot lesson key-point screens — DOCUMENTED", ""] + \
             [f"- `{lid}` — {h}: `{f}`" for lid, h, f in formulas] + [""]
    L += ["## 2. Quantitative concepts by module — INFERRED (vocabulary index)", "",
          "Nodes whose text uses quantitative vocabulary, with the terms found. An empty module here means "
          "quantitative tools are absent or described without these words.", ""]
    for s in m.slugs:
        rows = [f"`{n['local_id']}` ({', '.join(nh.quant_signals(m.text[n['id']]))})" for n in m.nodes[s]
                if nh.quant_signals(m.text[n["id"]])]
        L.append(f"- **{m.titles[s]}** ({len(rows)}/{len(m.nodes[s])} nodes): " + ("; ".join(rows) or "none"))
    L += ["", "## 3. Links whose author note reads as mathematical — INFERRED", ""]
    for s in m.slugs:
        rows = [f"- `{n['local_id']}` → {m.label(t)} — “{r['text']}”" for n in m.nodes[s]
                for t, r in m.rationale[n["id"]].items() if "mathematical" in nh.classify_rationale(r["text"])]
        if rows:
            L += [f"### {m.titles[s]}", ""] + rows + [""]
    L += ["## 4. Mechanism statements — INFERRED (cash flows, collateral, balance sheets, settlement, funding)", ""]
    nmech = 0
    for s in m.slugs:
        found = sentences_by_node(m, m.nodes[s], nh.mechanism_signals)
        if found:
            L += [f"### {m.titles[s]}", ""]
            for n, sents in found:
                L.append(f"#### `{n['id']}` — {n['title']}")
                for sent, sig in sents:
                    nmech += 1
                    L.append(f"- “{sent}” *(terms: {', '.join(dict.fromkeys(sig))})*")
                L.append("")
    L += [f"DERIVED: {nform} formula sentences and {nmech} mechanism sentences across {len(m.all_nodes)} nodes.", "",
          "**MISSING:** no node states the assumptions behind its formulas as a separate field, and no derivation, "
          "worked numerical example or variable-sensitivity exercise is stored in the graph (pilot lessons hold a few "
          "examples; see `" + F40 + "`).", ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 36 — professional applications
# ---------------------------------------------------------------------------

def render_36(m: Model) -> str:
    c = m.c
    roles = [s for s in m.slugs if c.modules[s]["kind"] == "role"]
    L = package_header(m, "36 — Perspective 6: Professional Applications",
                       "How the same financial knowledge is used from different professional seats. The nine "
                       "`role` modules each describe one seat; a concept referenced from several role modules is "
                       "knowledge shared across professions.")
    L += ["## 1. The professional seats — DOCUMENTED", "",
          table(["Seat (role module)", "Nodes", "Zones"],
                [[m.titles[s], len(m.nodes[s]), " → ".join(z["title"] for z in c.modules[s].get("zones", []))]
                 for s in roles]), "",
          "Role modules share one zone meaning (five-zone template): Z1 ecosystem, Z2 types, Z3 process (the core "
          "workflow), Z4 managing (holding-period work), Z5 meta (the firm, economics, relationships, future).", ""]
    shared = []
    for g in c.globals:
        users = [x for x in m.refs_in.get(g["id"], []) if not x.startswith("G") and m.module_of(x) in roles]
        seats = {m.module_of(x) for x in users} | ({g.get("home_module")} if g.get("home_module") in roles else set())
        if len(seats) >= 3:
            shared.append((g, users, seats))
    shared.sort(key=lambda t: (-len(t[2]), gnum(t[0]["id"])))
    L += ["## 2. Concepts used from three or more seats — DERIVED", "",
          table(["Concept", "Seats using it (incl. home)", "Count"],
                [[f"{g['id']} {g['term']}", ", ".join(sorted(m.titles[x] for x in seats)), len(seats)]
                 for g, users, seats in shared]), ""]
    L += ["## 3. The same concept from different seats — DOCUMENTED quotes", "",
          "For the 25 most widely shared concepts, how each seat's node describes its use (the author's link note):", ""]
    for g, users, seats in shared[:25]:
        L += [f"### `{g['id']}` {g['term']}", ""]
        for u in users:
            r = m.rationale.get(u, {}).get(g["id"])
            L.append(f"- **{m.titles[m.module_of(u)]}** · {m.label(u)}" + (f" — “{r['text']}”" if r else ""))
        L.append("")
    L += ["## 4. Process nodes: the workflows — DOCUMENTED", "",
          "Nodes tagged `process`, the step-by-step professional workflows:", ""]
    for s in m.slugs:
        pn = [n for n in m.nodes[s] if n.get("tag") == "process"]
        if pn:
            L.append(f"- **{m.titles[s]}:** " + "; ".join(f"`{n['local_id']}` {n['title']}" for n in pn))
    L += ["", "## 5. Real-world layer notes — DOCUMENTED", "",
          f"The `real_world_layer` field, populated on {sum(1 for n in m.all_nodes if n.get('real_world_layer'))} "
          f"of {len(m.all_nodes)} nodes, notes where a concept is seen in practice or in a named source:", ""]
    for s in m.slugs:
        rw = [n for n in m.nodes[s] if n.get("real_world_layer")]
        if rw:
            L += [f"### {m.titles[s]} ({len(rw)}/{len(m.nodes[s])})", ""] + \
                 [f"- `{n['local_id']}` {n['title']}: {n['real_world_layer']}" for n in rw] + [""]
    L += ["**MISSING:** no field records which decisions a concept informs, which data a professional would pull, "
          "or how practice differs from the textbook.", ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 37 — learning progression
# ---------------------------------------------------------------------------

def render_37(m: Model) -> str:
    c = m.c
    L = package_header(m, "37 — Perspective 7: Learning Progression",
                       "How a learner could progress through the graph: the order inside modules, the zone semantics, "
                       "and the single authored learning path.")
    L += ["## 1. The five-zone template — DOCUMENTED (verbatim)", "",
          nh.demote_headings(strip_h1(m.doc("five_zone_template")), 2), ""]
    L += ["## 2. Progression inside each module — DOCUMENTED", "",
          "Zones are ordered; each starts at a front-door node; nodes are ordered within zones. Core-concept and "
          "asset-class modules use a concept-progression spine in which each zone builds on the previous one.", ""]
    for s in m.slugs:
        mod = c.modules[s]
        L.append(f"- **{m.titles[s]}** ({mod['kind']}): " + " → ".join(
            f"Z{z['zone']} {z['title']} ({len([n for n in m.nodes[s] if int(n['zone']) == int(z['zone'])])})"
            for z in mod.get("zones", [])))
    L += ["", "## 3. The only authored learning path — DOCUMENTED", ""]
    for p in c.paths:
        L += [f"### {p['title']} (`{p['id']}`)", "", f"*{p.get('tagline', '')}*", "",
              f"- **Description:** {p.get('description', '')}", f"- **Outcome:** {p.get('outcome', '')}",
              f"- **Audience:** {p.get('audience', '')}", "", "Lessons in order:", ""]
        taught_nodes = set()
        for i, (lid, req) in enumerate(path_lessons(p), 1):
            l = c.lessons_by_id.get(lid, {})
            taught_nodes |= set(l.get("draws_on", []))
            L.append(f"{i}. **{l.get('title', lid)}** (`{lid}`, ~{l.get('estimated_minutes', '?')} min) — teaches "
                     + ", ".join(m.label(g) for g in l.get("teaches", [])) + "; draws on "
                     + ", ".join(f"`{x}`" for x in l.get("draws_on", []))
                     + "; requires " + (", ".join(f"`{r}`" for r in req) or "nothing"))
        fi = [n for n in m.all_nodes if n["module"] == "fixed-income"]
        untaught = [n for n in fi if n["id"] not in taught_nodes]
        L += ["", f"DERIVED: the path draws on {len(taught_nodes & {n['id'] for n in fi})} of the {len(fi)} Fixed Income "
                  f"nodes. Not drawn on: " + ", ".join(f"`{n['local_id']}` {n['title']}" for n in untaught) + ".", ""]
    L += ["## 4. What is missing — MISSING", "",
          "- No path for any module other than Fixed Income, and no path that crosses modules.",
          "- No difficulty levels, entry assessments or adaptation to prior knowledge.",
          "- No mastery model: progress is stored only in the learner's browser, and the roadmap defers mastery "
          "tracking to a later stage.", "- No spaced review or retrieval schedule.", ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 38 — source coverage & provenance
# ---------------------------------------------------------------------------

def render_38(m: Model) -> str:
    c = m.c
    L = package_header(m, "38 — Perspective 8: Source Coverage and Provenance",
                       "Which sources support which parts of the graph, how strong that evidence is, and where "
                       "attribution is missing. Use this before comparing the graph with the original books.")
    L += ["## 1. Summary — DERIVED", "", provenance_facts(m), ""]
    rows = []
    for s in m.slugs:
        nodes = m.nodes[s]
        cited = sum(1 for n in nodes if m.citations[n["id"]])
        rows.append([m.titles[s], len(nodes), f"{cited}/{len(nodes)}",
                     "yes" if s in m.legacy else "—", "yes" if s in c.dossiers else "—",
                     len([x for x in c.sources.values() if s in x.modules]),
                     f"{sum(1 for n in nodes if n.get('source_refs'))}/{len(nodes)}"])
    L += [table(["Module", "Nodes", "Inline citations", "Node map w/ source notes", "Dossier",
                 "Catalogued sources", "Structured source_refs"], rows), ""]
    L += ["## 2. Catalogued sources (sector dossiers) — DERIVED classification", "",
          "Coverage classes are assigned from dossier evidence (extraction status, concept-inventory rows, recovered "
          "chapter headings, dedicated extract files): **deep** > **partial** > **citation_only** > **metadata_only** > "
          "**unknown**. No class asserts that a book was read in full; even **deep** means substantial extraction "
          "evidence, not a complete reading.", ""]
    for cov in pfk.COVERAGE_CATEGORIES:
        srcs = sorted((x for x in c.sources.values() if x.coverage == cov), key=lambda x: x.title.lower())
        if srcs:
            L += [f"### {cov} ({len(srcs)})", "",
                  table(["Source", "Author", "Type", "Modules", "Evidence"],
                        [[x.title, x.author or "—", x.source_type or "—", ", ".join(sorted(x.modules)),
                          x.coverage_rationale] for x in srcs]), ""]
    L += ["## 3. Inline citations by module — DERIVED from node text", ""]
    for s in m.slugs:
        by_author = defaultdict(list)
        for n in m.nodes[s]:
            for cte in m.citations[n["id"]]:
                by_author[nh.citation_author(cte)].append(f"`{n['local_id']}` {cte}")
        if by_author:
            L += [f"### {m.titles[s]}", ""] + [f"- **{a}** — " + "; ".join(v) for a, v in sorted(by_author.items())] + [""]
    L += ["## 4. Source notes from the original node maps — DOCUMENTED (verbatim)", ""]
    for s in m.slugs:
        if s not in m.legacy:
            continue
        secs = (nh.extract_sections(nh.split_preamble(m.legacy[s]), LEGACY_SOURCE_NOTES)
                + nh.extract_sections(m.legacy[s], LEGACY_SOURCE_GAPS))
        if secs:
            L += [f"### {m.titles[s]}", ""]
            for h, b in secs:
                L += [f"**{h}**", "", nh.demote_headings(b, 3), ""]
        else:
            L += [f"### {m.titles[s]}", "", "MISSING: the node map has no section headed as a source note; any "
                  "source discussion is inside its introduction (see the module file §2.2).", ""]
    L += ["## 5. Sources processed for the sector modules — DOCUMENTED (dossier handoff notes)", ""]
    for s, (path, text) in sorted(m.handoff.items()):
        secs = nh.extract_sections(text, r"sources processed")
        L += [f"### {m.titles.get(s, s)} — `{path}`", ""]
        L += [nh.demote_headings(secs[0][1], 3) if secs else "MISSING: no 'Sources processed' section.", ""]
    L += ["## 6. Nodes with no inline attribution — MISSING", "",
          "A node without an inline citation may still rest on the sources named in its module's node map or dossier; "
          "the repository just does not say which passage supports it.", ""]
    for s in m.slugs:
        un = [n["local_id"] for n in m.nodes[s] if not m.citations[n["id"]]]
        L.append(f"- **{m.titles[s]}** ({len(un)}/{len(m.nodes[s])}): " + (", ".join(un) or "none"))
    L.append("")
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 39 — gaps register
# ---------------------------------------------------------------------------

def render_39(m: Model) -> str:
    c = m.c
    L = package_header(m, "39 — Perspective 10: Knowledge Gaps Register",
                       "Everything the repository records as missing, everything visible as absent from its structure, "
                       "and heuristic signals of thin coverage. Use it to decide where research should look first.")
    N = len(m.all_nodes)
    L += ["## 1. Structural absences — DERIVED", "",
          f"- Typed causal / prerequisite / mathematical / transmission edges: **none** (edge kinds: "
          + ", ".join(sorted({e['kind'] for e in c.edges})) + ").",
          f"- Structured `source_refs`: {sum(1 for n in m.all_nodes if n.get('source_refs'))}/{N} nodes.",
          f"- `real_world_layer`: {sum(1 for n in m.all_nodes if n.get('real_world_layer'))}/{N} nodes.",
          f"- Recorded gaps: {sum(1 for n in m.all_nodes if n.get('gaps'))}/{N} nodes "
          f"({sum(len(n.get('gaps', [])) for n in m.all_nodes)} gap records).",
          f"- Connections with no attributable author note: "
          f"{sum(1 for n in m.all_nodes for x in n.get('connects_to', []) if x['ref'] not in m.rationale[n['id']])} "
          f"of {sum(len(n.get('connects_to', [])) for n in m.all_nodes)}.",
          f"- Lessons exist for 1 of {len(m.slugs)} modules; `content/activities/` is empty.", ""]
    low = c.orphan_low_reference
    L += ["## 2. Weakly connected nodes and concepts — DERIVED (`graph/orphan_low_reference.json`)", "",
          f"- Orphan nodes: {len(low.get('orphan_nodes', []))}",
          "- Low-reference nodes: " + ("; ".join(m.label(x['id']) for x in low.get("low_reference_nodes", [])) or "none"),
          "- Globals referenced fewer than twice: " + ("; ".join(
              m.label(x['id']) if isinstance(x, dict) else m.label(x) for x in low.get("low_reference_globals", [])) or "none"),
          ""]
    L += ["## 3. Recorded gaps on nodes — DOCUMENTED", ""]
    kinds = Counter(g.get("kind") for n in m.all_nodes for g in n.get("gaps", []))
    L += [table(["Gap kind", "Records"], [[k, v] for k, v in sorted(kinds.items(), key=lambda kv: (-kv[1], str(kv[0])))]), ""]
    for s in m.slugs:
        gn = [n for n in m.nodes[s] if n.get("gaps")]
        if gn:
            L += [f"### {m.titles[s]}", ""]
            for n in gn:
                for g in n["gaps"]:
                    ns = g.get("needed_source")
                    L.append(f"- `{n['local_id']}` {n['title']} — `{g.get('kind')}`: {g.get('note')}"
                             + (f" (needed source: {ns})" if ns else ""))
            L.append("")
    L += ["## 4. The eight-dimension signal — INFERRED", "",
          "Share of nodes whose text carries each dimension's vocabulary. Low values mark where to look first; high "
          "values do not establish quality.", "", dimension_summary(m), "", nh.lexicon_disclosure_md(), ""]
    L += ["## 5. Ambition domains against the graph — INTERPRETATION mapping, INFERRED matches", "",
          "Each subject from the project's ambition (00 §4), whether a module is dedicated to it, and how many node "
          "titles/definitions and concept names use its vocabulary. A dedicated module is a judgment written for this "
          "export; matches are keyword hits, not proof of coverage.", ""]
    rows = []
    for dom, kws, owners in AMBITION_DOMAINS:
        owners = [o for o in owners if o in m.titles]
        nn = sum(1 for n in m.all_nodes if nh.keyword_hits(n["title"] + " " + n.get("quick_definition", ""), kws))
        ng = sum(1 for g in c.globals if nh.keyword_hits(" ".join([g["term"]] + list(g.get("aliases") or [])), kws))
        status = "dedicated module" if owners else ("covered inside other modules" if nn >= 5 else
                                                    "thin" if nn else "MISSING")
        rows.append([dom, ", ".join(m.titles[o] for o in owners) or "—", nn, ng, status])
    L += [table(["Ambition domain", "Dedicated module", "Nodes matching", "Concepts matching", "Reading"], rows), "",
          "Search words per domain: " + "; ".join(f"*{d}*: " + ", ".join(f"`{k}`" for k in kws)
                                                 for d, kws, _ in AMBITION_DOMAINS), ""]
    L += ["## 6. Defect register — DOCUMENTED (`docs/MIGRATION_DEFECTS.md`, verbatim)", "",
          nh.demote_headings(strip_h1(m.doc("migration_defects")), 2), ""]
    L += ["## 7. Graph health report — DERIVED by the build (`graph/graph_health_report.md`, verbatim)", "",
          nh.demote_headings(strip_h1(m.doc("graph_health_report")), 2), ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# 40 — pilot lessons
# ---------------------------------------------------------------------------

def render_screen(sc: dict, items: dict) -> list[str]:
    t = sc.get("type")
    if t == "check":
        it = items.get(sc.get("item")) or {}
        L = [f"- **Check** `{sc.get('item')}` ({it.get('type', '?')}; concepts {', '.join(it.get('concept_ids', []))}): "
             f"{it.get('stem', 'MISSING item')}"]
        for o in it.get("options", []):
            L.append(f"    - ({o.get('id')}) {'✔ ' if o.get('correct') else ''}{o.get('text')} — *{o.get('explanation', '')}*")
        return L
    if t == "misconception":
        return [f"- **Misconception** — myth: {sc.get('myth')} · reality: {sc.get('reality')} · why it matters: "
                f"{sc.get('why_it_matters')}"]
    if t == "comparison":
        def side(x):
            return x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, sort_keys=True)
        return [f"- **Comparison: {sc.get('heading', '')}** — left: {side(sc.get('left'))} · right: "
                f"{side(sc.get('right'))} · verdict: {sc.get('verdict')}"]
    extra = f" · formula: `{sc['formula']}`" if sc.get("formula") else ""
    role = f" ({sc['role']})" if sc.get("role") else ""
    return [f"- **{t.replace('_', ' ').title()}{role}: {sc.get('heading', '')}** — {sc.get('body', '')}{extra}"]


def render_40(m: Model) -> str:
    c = m.c
    L = package_header(m, "40 — The Fixed Income Pilot: Lessons and Assessments",
                       "The only learner-facing content in the repository: the lesson-layer design rules and every "
                       "lesson, screen and assessment item of the ten-lesson Fixed Income path, reproduced verbatim. "
                       "Use it to evaluate the current teaching approach against the vision in `" + F00 + "`.")
    L += ["## 1. What the pilot looks like — DERIVED", "", pilot_facts(m), ""]
    items = {i["id"]: i for a in c.assessments.values() for i in a.get("items", [])}
    for p in c.paths:
        L += [f"## 2. Path: {p['title']} (`{p['id']}`)", "", f"- **Audience:** {p.get('audience', '')}",
              f"- **Outcome:** {p.get('outcome', '')}", ""]
        for i, (lid, req) in enumerate(path_lessons(p), 1):
            l = c.lessons_by_id.get(lid)
            if not l:
                L += [f"### Lesson {i}: `{lid}` — MISSING lesson file", ""]
                continue
            L += [f"### Lesson {i}: {l['title']} (`{lid}`)", "",
                  f"- **Teaches:** {', '.join(m.label(g) for g in l.get('teaches', []))}",
                  f"- **Draws on:** {', '.join(m.label(x) for x in l.get('draws_on', []))}",
                  f"- **Connects to:** {', '.join(m.label(x) for x in l.get('connects', []))}",
                  f"- **Requires (DOCUMENTED, path prerequisite):** {', '.join(f'`{r}`' for r in req) or 'nothing'}",
                  f"- **Estimated time:** {l.get('estimated_minutes')} min · **Status:** {l.get('status')}", "",
                  "Screens, in order:", ""]
            for sc in l.get("screens", []):
                L += render_screen(sc, items)
            L.append("")
    L += ["## 3. Lesson-layer design — DOCUMENTED (`docs/LESSON_LAYER_DESIGN.md`, verbatim)", "",
          nh.demote_headings(strip_h1(m.doc("lesson_layer_design")), 2), ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------
# _meta
# ---------------------------------------------------------------------------

def render_upload_guide(m: Model, sources: list[str]) -> str:
    L = ["# Upload guide (not a NotebookLM source)", "",
         f"Corpus snapshot: {m.stamp()}", "",
         f"Upload the **{len(sources)} markdown files at the top level of this folder** as NotebookLM sources. Do not "
         "upload the `_meta/` folder. NotebookLM's free plan allows 50 sources per notebook (paid plans allow more), "
         f"so this package leaves room for {NOTEBOOKLM_SOURCE_BUDGET - len(sources)} original books from Google Drive "
         "in the same notebook.", "",
         "Sources in this package:", ""]
    L += [f"- `{s}`" for s in sources]
    L += ["", "Suggested selections are listed in `" + F00 + "` §15.", "",
          "Regenerate with `python pipeline/export/export_notebooklm_research_package.py` and verify with `--check`. "
          "The coverage classes of some dossier sources depend on locally kept, gitignored source extracts "
          f"(`raw_extractions/`; {m.raw_extraction_count} files were present when this package was built). Run from a "
          "checkout that has them, or pass `--source-root <that checkout>`, to reproduce the package exactly.", ""]
    return "\n".join(L)


def build_files(m: Model) -> dict[str, bytes]:
    prereqs = prereq_index(m)
    docs: dict[str, str] = {F00: render_00(m), F01: render_01(m), F02: render_02(m)}
    for s in m.slugs:
        docs[m.module_file[s]] = render_module(m, s, prereqs)
    docs[F30] = render_30(m)
    docs[F31] = render_31(m)
    docs[F32] = render_32(m, prereqs)
    docs[F33] = render_33(m)
    docs[F34] = render_34(m)
    docs[F35] = render_35(m)
    docs[F36] = render_36(m)
    docs[F37] = render_37(m)
    docs[F38] = render_38(m)
    docs[F39] = render_39(m)
    docs[F40] = render_40(m)

    for name, text in docs.items():
        if words(text) > MAX_WORDS_PER_SOURCE:
            raise ValueError(f"{name} exceeds the NotebookLM per-source word cap ({words(text)} words)")
    if len(docs) > NOTEBOOKLM_SOURCE_BUDGET:
        raise ValueError(f"{len(docs)} sources exceed the NotebookLM budget of {NOTEBOOKLM_SOURCE_BUDGET}")

    files = {name: text.encode("utf-8") for name, text in sorted(docs.items())}
    sources = sorted(docs)
    files[META_GUIDE] = render_upload_guide(m, sources).encode("utf-8")
    manifest = {
        "package": "finance-learning-app NotebookLM research export",
        "exporter_version": PACKAGE_VERSION,
        "content_fingerprint": m.fingerprint,
        "content_fingerprint_scope": "sha256 over content/ and graph/ (.json, .md; LF-normalized)",
        "counts": m.counts(),
        "notebooklm_sources": len(sources),
        "local_raw_extraction_files_seen": m.raw_extraction_count,
        "files": [{"path": n, "words": words(docs[n]), "chars": len(docs[n]),
                   "sha256": hashlib.sha256(files[n]).hexdigest()} for n in sources],
    }
    files[META_MANIFEST] = (json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    return files


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def check_package(files: dict[str, bytes], output_dir: Path) -> int:
    if not output_dir.exists():
        print("STALE: output directory does not exist.")
        return 1
    # Compare with line endings normalized: git may check the package out with
    # CRLF on Windows (core.autocrlf), which does not change its content.
    existing = {str(p.relative_to(output_dir)).replace("\\", "/"): p.read_bytes().replace(b"\r\n", b"\n")
                for p in output_dir.rglob("*") if p.is_file()}
    files = {k: v.replace(b"\r\n", b"\n") for k, v in files.items()}
    missing = sorted(set(files) - set(existing))
    unexpected = sorted(set(existing) - set(files))
    changed = sorted(k for k in set(files) & set(existing) if files[k] != existing[k])
    if not (missing or unexpected or changed):
        print("OK: NotebookLM research package is up to date.")
        return 0
    print("STALE: NotebookLM research package does not match the current corpus.")
    for label, items in (("missing", missing), ("unexpected", unexpected), ("changed", changed)):
        if items:
            print(f"  {label} ({len(items)}): " + ", ".join(items[:30]))
    return 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--source-root", default=str(CODE_ROOT),
                    help="repository checkout to read (default: this repository)")
    ap.add_argument("--output-dir", default=None,
                    help=f"output directory (default: <this repo>/{DEFAULT_OUTPUT_DIR})")
    ap.add_argument("--check", action="store_true", help="verify the package is up to date; write nothing")
    args = ap.parse_args(argv)

    source_root = Path(args.source_root).resolve()
    out = Path(args.output_dir).resolve() if args.output_dir else (CODE_ROOT / DEFAULT_OUTPUT_DIR)
    for protected in ("content", "graph", "docs", "legacy", "research_dossiers", "schemas", "pipeline", "src", "app"):
        for root in {source_root, CODE_ROOT}:
            if pfk._is_within(out, root / protected):
                print(f"refusing to write inside a canonical/source tree: {protected}/")
                return 2
    m = Model(source_root)
    files = build_files(m)
    if args.check:
        return check_package(files, out)
    pfk.write_output(files, out)
    n_src = sum(1 for k in files if "/" not in k)
    print(f"notebooklm-research-export: fingerprint={m.fingerprint[:12]} sources={n_src} meta={len(files) - n_src} "
          f"words={sum(words(v.decode('utf-8')) for k, v in files.items() if '/' not in k)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
