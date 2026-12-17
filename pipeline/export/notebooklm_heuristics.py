"""Pure, disclosed heuristics used by the NotebookLM research export.

Everything here is deterministic text processing over repository content.
Nothing in this module decides what is *true* about finance: it only finds
where the repository's own text uses certain vocabulary, and the exporter
labels every result it produces from here as INFERRED.

The vocabularies are deliberately simple and are printed verbatim in the
exported package (see `lexicon_disclosure_md`) so researchers can judge them.
"""
from __future__ import annotations

import re
from functools import lru_cache

# ---------------------------------------------------------------------------
# Keyword matching
# ---------------------------------------------------------------------------


@lru_cache(maxsize=None)
def _kw_regex(keyword: str) -> re.Pattern:
    """Prefix word-boundary match: 'bank' matches 'banks', 'banking'; not 'embankment'.
    A trailing '$' requires a whole word: 'repo$' matches 'repo' but not 'report'.
    Keywords that start with a non-word character (e.g. '→', '=') match anywhere."""
    whole = keyword.endswith("$") and len(keyword) > 1
    core = keyword[:-1] if whole else keyword
    escaped = re.escape(core.lower())
    if whole:
        escaped += r"\b"
    if core[:1].isalnum():
        return re.compile(r"\b" + escaped)
    return re.compile(escaped)


def keyword_hits(text: str, keywords) -> list[str]:
    """Return the keywords (in the order given) that occur in `text`."""
    low = (text or "").lower()
    return [kw for kw in keywords if _kw_regex(kw).search(low)]


# ---------------------------------------------------------------------------
# Eight-dimension vocabulary signal
# ---------------------------------------------------------------------------

DIMENSIONS = [
    ("1 Purpose", ["why", "exists", "purpose", "the problem", "solves", "the point of",
                   "in order to", "the reason", "need for", "economic function", "role of",
                   "what it is for", "without it"]),
    ("2 Architecture", ["participant", "player", "investor", "issuer", "dealer", "lender",
                        "borrower", "sponsor", "limited partner", "general partner", "regulator",
                        "counterpart", "intermediar", "incentive", "stakeholder", "client",
                        "institution"]),
    ("3 Mechanics", ["cash flow", "pays", "paid", "payment", "collateral", "balance sheet",
                     "waterfall", "settle", "transfer", "borrow", "repay", "issuance", "funding",
                     "flows", "mechanic", "custody", "clearing", "step by step"]),
    ("4 Pricing & valuation", ["price", "pricing", "valuation", "value", "yield", "spread",
                               "discount", "multiple", "return", "cost of", "premium", "irr$",
                               "npv", "dcf", "cap rate"]),
    ("5 Relationships", []),  # structural signal, see dimension_signals()
    ("6 Observation", ["10-k", "filing", "data", "indicator", "disclos", "fred$", "bloomberg",
                       "published", "observable", "survey", "statistic", "report", "quoted",
                       "headline"]),
    ("7 Transmission", ["when", "rises", "rising", "falls", "falling", "widen", "tighten",
                        "shock", "transmi", "pass-through", "pass through", "feeds", "spill",
                        "contagion", "second-order", "knock-on", "ripple", "sensitiv",
                        "reprice", "→"]),
    ("8 Investigation", ["diligence", "analy", "question", "evidence", "test", "red flag",
                         "thesis", "falsif", "invalidat", "assumption", "scenario", "stress",
                         "investigat", "research", "what to look"]),
]
DIMENSION_NAMES = [d for d, _ in DIMENSIONS]


def dimension_signals(node_text: str, has_explained_connection: bool,
                      has_real_world_layer: bool) -> dict[str, list[str]]:
    """Per-dimension evidence for one node. Value = matched keywords (or a
    structural marker). Empty list = no signal."""
    out: dict[str, list[str]] = {}
    for name, kws in DIMENSIONS:
        if name == "5 Relationships":
            out[name] = ["<explained connection>"] if has_explained_connection else []
            continue
        hits = keyword_hits(node_text, kws)
        if name == "6 Observation" and has_real_world_layer:
            hits = ["<real_world_layer field>"] + hits
        out[name] = hits
    return out


# ---------------------------------------------------------------------------
# Relationship typing of connection rationales
# ---------------------------------------------------------------------------

RELATION_TYPES = [
    ("causal", ["drive", "driven", "cause", "because", "raises", "lowers", "pushes", "lifts",
                "feeds", "transmi", "effect", "impact", "sensitiv", "reprice", "moves",
                "determines", "sets the", "shock", "lever", "pass-through", "cycle"]),
    ("mechanism", ["mechanism", "mechanics", "how it works", "cash flow", "waterfall", "pays",
                   "payment", "collateral", "balance sheet", "settle", "funding", "financing",
                   "flows", "plumbing", "structure"]),
    ("mathematical", ["formula", "math", "equation", "compounding", "discount", "duration",
                      "convexity", "dv01", "irr$", "npv", "ratio", "regression", "beta",
                      "variance", "approximation", "=", "×", "÷"]),
    ("prerequisite / foundation", ["prerequisite", "builds on", "requires", "assumes",
                                   "foundation", "the home", "back-link", "specializ",
                                   "primitive", "underlies", "under all", "built on"]),
    ("contrast / boundary", ["vs.", "versus", "contrast", "confus", "distinct", "sibling",
                             "seam$", "seams$", "boundary", "not the same", "disambig", "mirror"]),
    ("application", ["applied", "application", "in practice", "desk", "underwrit", "analyst",
                     "real-world", "used by", "workflow", "case"]),
]


def classify_rationale(text: str) -> list[str]:
    """Relationship types whose vocabulary appears in a connection rationale."""
    return [name for name, kws in RELATION_TYPES if keyword_hits(text, kws)]


# ---------------------------------------------------------------------------
# Sentence-level candidates (perspectives 3, 4, 5, 9)
# ---------------------------------------------------------------------------

# Strong causal markers qualify a sentence on their own.
STRONG_CAUSAL = ["drive", "drives", "driving", "drove", "cause", "causes", "causing", "caused",
                 "transmi", "amplif", "leads to", "lead to", "led to", "results in", "because",
                 "therefore", "as a result", "→", "forcing", "forces", "feeds through", "feeds into",
                 "which means", "knock-on", "spill"]
# Weak directional verbs need a second distinct signal (another directional verb or a connector).
DIRECTIONAL = ["rise", "rises", "rising", "rose", "fall", "falls", "falling", "fell", "widen",
               "tighten", "increas", "decreas", "push", "lift", "cut", "hike", "squeez", "reprice",
               "repricing", "collaps", "surg", "declin", "expand", "contraction", "contracts$",
               "erod", "boost", "jump", "drop"]
CAUSAL_CONNECTORS = ["so ", "when", "if ", "until", "so that", "then"]
MECHANISM_TERMS = ["cash flow", "pays", "paid", "payment", "collateral", "balance sheet",
                   "waterfall", "settle", "transfer", "borrow", "lend", "repay", "funding",
                   "margin call", "custody", "clearing", "deposit", "reserves", "redemption",
                   "capital call", "distribution", "fee$", "fees$"]
FORMULA_TOKENS = ["=", "≈", "÷", "√", " × ", "^"]
QUANT_TERMS = ["duration", "convexity", "dv01", "irr$", "npv", "moic", "discount factor",
               "present value", "ratio", "multiple", "regression", "standard deviation",
               "variance", "beta", "sharpe", "compounding", "annualiz", "correlation",
               "probability", "expected value", "volatility", "yield to maturity"]

_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\"“'‘★`])")


def split_sentences(text: str) -> list[str]:
    parts = _SENTENCE_SPLIT.split((text or "").strip())
    return [p.strip() for p in parts if p.strip()]


def _word_hits(sentence: str, keywords) -> dict[int, str]:
    """Map the start position of each matched word to the first keyword that
    matched it, skipping hyphen compounds ('ESOP-driven' is not a causal claim)."""
    low = (sentence or "").lower()
    out: dict[int, str] = {}
    for kw in keywords:
        for mt in _kw_regex(kw).finditer(low):
            start = mt.start()
            if start > 0 and low[start - 1] == "-" and kw[:1].isalnum():
                continue
            out.setdefault(start, kw)
    return out


def causal_signals(sentence: str) -> list[str]:
    """Causal/transmission candidate when the sentence has a strong causal marker,
    or a directional verb plus a second distinct signal (another directional
    verb at a different position, or a connector). Returns the signals found."""
    strong = _word_hits(sentence, STRONG_CAUSAL)
    d = _word_hits(sentence, DIRECTIONAL)
    c = _word_hits(sentence, CAUSAL_CONNECTORS)
    if strong or (d and (len(d) >= 2 or c)):
        return _clean([kw for _, kw in sorted({**c, **d, **strong}.items())])
    return []


def _clean(kws: list[str]) -> list[str]:
    """Display form of matched keywords (drop the internal whole-word '$')."""
    return list(dict.fromkeys(k.rstrip("$").strip() for k in kws))


def mechanism_signals(sentence: str) -> list[str]:
    return _clean(keyword_hits(sentence, MECHANISM_TERMS))


def formula_signals(sentence: str) -> list[str]:
    """Operators that indicate an equation: '=', '≈', '÷', '√', a spaced ' × '
    (so '1× vs.' and '2× EBITDA' multiples are not formulas), and '^' between
    word characters."""
    hits = [t for t in FORMULA_TOKENS if t in sentence]
    if "^" in hits and not re.search(r"\w\^\w", sentence):
        hits.remove("^")
    if "=" in hits and not re.search(r"[^=<>!]=[^=>]", sentence):  # skip '=>' arrows
        hits.remove("=")
    return [h.strip() for h in hits]


def quant_signals(text: str) -> list[str]:
    return _clean(keyword_hits(text, QUANT_TERMS))


# ---------------------------------------------------------------------------
# Inline source citations, e.g. "(Parameswaran Ch. 1)" or "(Tuckman Ch. 14, Fabozzi Part 7)"
# ---------------------------------------------------------------------------

_CITATION_PAREN = re.compile(r"\(([^()]{2,160})\)")
_CITATION_ITEM = re.compile(
    # Author: capitalized words (first has a lowercase letter), optional '&' joins and 'et al.'
    r"([A-Z][a-z][A-Za-z.'’\-]*(?:\s+(?:&\s+)?[A-Z][A-Za-z.'’\-]*)*(?:\s+et al\.)?)"
    r"\s*,?\s+(Ch(?:apter|s)?\.?|ch\.|Part|pp?\.|§)\s*"
    # Location: '1', '14', 'IV', '1–3', '2, 5' — but never ', Fabozzi'
    r"([\dIVX][\w.]*(?:\s*[–\-]\s*[\dIVX][\w.]*)?(?:,\s*\d[\w.]*)*)"
)


def extract_citations(text: str) -> list[str]:
    """Inline book citations written as '(Author Ch. N ...)'. Returns normalized
    strings like 'Parameswaran Ch. 1', in order of appearance, de-duplicated.
    Citations without a chapter/part/page marker are not detected (disclosed)."""
    out: list[str] = []
    for paren in _CITATION_PAREN.findall(text or ""):
        for m in _CITATION_ITEM.finditer(paren):
            author = m.group(1).strip().rstrip(",")
            loc = m.group(3).strip().rstrip(",;–- ")
            marker = m.group(2)
            cite = f"{author} {marker} {loc}".strip()
            if cite not in out:
                out.append(cite)
    return out


def citation_author(citation: str) -> str:
    m = re.match(r"(.+?)\s+(?:Ch(?:apter|s)?\.?|ch\.|Part|pp?\.|§)\s", citation + " ")
    author = (m.group(1) if m else citation).strip()
    return re.sub(r"[’']s$", "", author)


# ---------------------------------------------------------------------------
# Connection rationale parsing (connects_to_raw → per-target quoted rationale)
# ---------------------------------------------------------------------------

_RWL_TAIL = re.compile(r"\*?\s*Real-world layer:.*$", re.S | re.I)
_GID = re.compile(r"\bG(\d+)\b")
_LOCAL = re.compile(r"\bZ(\d+)\.(\d+)\b")


def split_top_level(raw: str) -> list[str]:
    """Split on commas/semicolons that are not inside (), [] or quotes."""
    segs, buf, depth = [], [], 0
    for ch in raw:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth = max(0, depth - 1)
        if ch in ",;" and depth == 0:
            segs.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    segs.append("".join(buf))
    return [s.strip() for s in segs if s.strip()]


def clean_raw_connections(raw: str) -> str:
    text = _RWL_TAIL.sub("", raw or "")
    text = text.replace("`", "")
    text = re.sub(r"\s*-{3,}\s*$", "", text.strip())
    return text.strip()


def parse_rationales(raw: str, targets: list[str], node_module: str,
                     module_titles: dict[str, str]) -> dict[str, dict]:
    """Attribute each connects_to target to the author's raw connection segment.

    Returns {target: {"text": quoted segment, "explained": bool, "match": "exact"|"ambiguous"}}
    for every target that could be matched; unmatched targets are absent.
    `explained` is True when the segment carries a parenthetical note (the
    author's 'why' for the link), not just the target's name.
    """
    segments = split_top_level(clean_raw_connections(raw))
    out: dict[str, dict] = {}
    for tgt in targets:
        if tgt.startswith("G"):
            cands = [s for s in segments if re.search(r"\b" + re.escape(tgt) + r"\b", s)]
        else:
            mod, _, local = tgt.partition(".")
            zm = re.match(r"z(\d+)\.(\d+)$", local)
            if not zm:
                continue
            token = f"Z{zm.group(1)}.{zm.group(2)}"
            cands = [s for s in segments if re.search(r"\b" + re.escape(token) + r"\b", s)]
            if len(cands) > 1:
                title = module_titles.get(mod, "")
                first_word = title.split()[0].lower() if title else mod.split("-")[0]
                if mod != node_module:
                    pref = [s for s in cands if first_word in s.lower() or mod in s.lower()]
                else:
                    pref = [s for s in cands if not any(
                        (t.split()[0].lower() if t else m) in s.lower()
                        for m, t in module_titles.items() if m != node_module)]
                if pref:
                    cands = pref
        if not cands:
            continue
        seg = cands[0]
        out[tgt] = {
            "text": seg,
            "explained": "(" in seg and ")" in seg,
            "match": "exact" if len(cands) == 1 else "ambiguous",
        }
    return out


# ---------------------------------------------------------------------------
# Markdown helpers for verbatim inclusion
# ---------------------------------------------------------------------------

_FENCE = re.compile(r"^\s*(```|~~~)")


def demote_headings(text: str, by: int) -> str:
    """Push every markdown heading down `by` levels (capped at 6), outside code fences."""
    out, in_fence = [], False
    for line in (text or "").splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
        m = re.match(r"^(#{1,6})(\s+.*)$", line)
        if m and not in_fence:
            level = min(6, len(m.group(1)) + by)
            line = "#" * level + m.group(2)
        out.append(line)
    return "\n".join(out)


def split_preamble(text: str) -> str:
    """Legacy node-map preamble: everything after the H1 title and before the
    first '# PART' / '# ZONE' heading."""
    lines = (text or "").splitlines()
    body = []
    for i, line in enumerate(lines):
        if i == 0 and line.startswith("# "):
            continue
        if re.match(r"^#\s+(PART|ZONE)\b", line):
            break
        body.append(line)
    return "\n".join(body).strip()


def extract_sections(text: str, heading_pattern: str) -> list[tuple[str, str]]:
    """Sections whose heading matches `heading_pattern` (case-insensitive).
    A section runs until the next heading of the same or higher level."""
    lines = (text or "").splitlines()
    rx = re.compile(heading_pattern, re.I)
    out = []
    i = 0
    while i < len(lines):
        m = re.match(r"^(#{1,6})\s+(.*)$", lines[i])
        if m and rx.search(m.group(2)):
            level = len(m.group(1))
            j = i + 1
            while j < len(lines):
                mm = re.match(r"^(#{1,6})\s+", lines[j])
                if mm and len(mm.group(1)) <= level:
                    break
                j += 1
            out.append((m.group(2).strip(), "\n".join(lines[i + 1:j]).strip()))
            i = j
        else:
            i += 1
    return out


def lexicon_disclosure_md() -> str:
    """Markdown listing every vocabulary used, so researchers can judge them."""
    rows = []
    rows.append("**Eight-dimension vocabularies** (a node has a signal for a dimension when "
                "its text contains any listed word as a word-prefix; a trailing `$` marks a whole word):")
    rows.append("")
    for name, kws in DIMENSIONS:
        if name == "5 Relationships":
            rows.append(f"- **{name}:** structural — the node has at least one connection whose "
                        "author note includes an explanatory parenthetical (the *why* of the link).")
        elif name == "6 Observation":
            rows.append(f"- **{name}:** the node's `real_world_layer` field is populated, or: "
                        + ", ".join(f"`{k}`" for k in kws))
        else:
            rows.append(f"- **{name}:** " + ", ".join(f"`{k}`" for k in kws))
    rows.append("")
    rows.append("**Connection-rationale types** (assigned when the author's note for a link "
                "contains any listed word):")
    rows.append("")
    for name, kws in RELATION_TYPES:
        rows.append(f"- **{name}:** " + ", ".join(f"`{k}`" for k in kws))
    rows.append("")
    rows.append("**Sentence candidates:** causal/transmission = a strong causal marker ("
                + ", ".join(f"`{k}`" for k in STRONG_CAUSAL)
                + "), or a directional verb ("
                + ", ".join(f"`{k}`" for k in DIRECTIONAL)
                + ") plus a second directional verb or a connector ("
                + ", ".join(f"`{k.strip()}`" for k in CAUSAL_CONNECTORS)
                + "); hyphen compounds such as \"fee-driven\" are ignored; mechanism = any of " + ", ".join(f"`{k}`" for k in MECHANISM_TERMS)
                + "; formula = contains " + ", ".join(f"`{k.strip()}`" for k in FORMULA_TOKENS)
                + "; quantitative concept = any of " + ", ".join(f"`{k}`" for k in QUANT_TERMS) + ".")
    return "\n".join(rows)
