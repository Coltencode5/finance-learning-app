# 02 — Research Questions and Investigation Framework

**Package:** finance-learning-app knowledge graph — NotebookLM research export
**Corpus snapshot:** {{EXPORT_STAMP}}

This document tells researchers (human, NotebookLM, Gemini or any other assistant) **what to investigate and how to record what they find**. It is a research instrument, not a description of the graph. For why the project exists, see `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md`. For how the graph is built, see `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md`.

{{LABEL_LEGEND}}

---

## 1. Purpose of this framework — AMBITION

The project is pausing major app development to evaluate the knowledge infrastructure itself: its strengths, weaknesses, assumptions, omissions and unrealized educational opportunities. The research should answer three things:

1. **What has been built?** An accurate, navigable picture of the existing graph (body A).
2. **How does it compare with the literature and with professional practice?** What the sources contain that the graph lacks, oversimplifies or misreads (body B against body A).
3. **What should change?** Evidence-backed proposals for the knowledge architecture and the teaching experience (body C).

---

## 2. The three bodies of knowledge — how to tag every finding

| Body | Meaning | Where it comes from | How to cite it |
|---|---|---|---|
| **A — Existing encoded knowledge** | What the repository explicitly contains | Files in this package labeled DOCUMENTED / DERIVED | Node ID (`fixed-income.z2.9`), global ID (`G267`), or file + section |
| **B — Original source knowledge** | What the original literature contains | Books, filings and papers added from Google Drive | Title, author, chapter/page as shown in the source |
| **C — Research and improvement opportunities** | What investigation discovers or proposes | The research itself | The finding record below, with its evidence |

**Never** record a B or C claim as if it were A. **Never** assert that a book was the source of a node unless the repository says so (see `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`).

---

## 3. Evidence standards

- Quote or cite the exact node/global ID for every claim about the graph.
- Treat INFERRED labels as leads. Open the quoted text and confirm before relying on them.
- Distinguish a **genuine disagreement** between sources from a **different convention, time period, definition or modeling assumption**.
- Prefer "the graph does not contain X" (checkable) over "the graph handles X poorly" (vague). When judging quality, name the dimension (§5) and the missing element.
- Mark anything time-sensitive (rates, market sizes, regulations, company facts) with the date of the evidence. The repository snapshot is not a live feed.
- If NotebookLM's answer cites a file in this package, check that the cited passage actually says what is claimed.

---

## 4. The 25 concept-level questions, and where the repository might answer them

For any concept, the project ultimately wants these 25 answers (AMBITION). The right-hand column shows **where in the repository an answer could live today** (INTERPRETATION, written for this export) and how often that field is populated (DERIVED). Where no field exists, the answer can only come from free text, or it is MISSING.

{{QUESTION_FIELD_MAP}}

Field population across all zone nodes (DERIVED):

{{FIELD_FILL_TABLE}}

**Research use:** pick a concept, collect what the graph says (glossary entry, home node, every node that references it), and score each of the 25 questions as *answered*, *partly answered*, *not answered*, or *wrong*. Then check the original sources for what they offer on the unanswered ones.

---

## 5. The eight dimensions — investigation questions

The eight dimensions of understanding (defined in 00 §9) are the main evaluation lens. For each dimension, ask of a module, a zone or a concept:

| # | Dimension | Core investigation questions |
|---|---|---|
| 1 | Purpose | Does the graph say *why* this exists and what problem it solves? What would happen without it? |
| 2 | Architecture | Are the participants, their incentives, constraints and relationships named? |
| 3 | Mechanics | Can a reader trace the transactions, cash flows, balance-sheet and ownership changes step by step? |
| 4 | Pricing & valuation | Is it clear what determines value, price, yield, spread, return or cost, and which assumptions drive it? |
| 5 | Relationships | Are links to other concepts explained (direct, indirect, conditional, reciprocal), or merely listed? |
| 6 | Observation | Does the graph say where to see it in real data: filings, indicators, prices, publications? |
| 7 | Transmission | Does the graph describe what happens when something changes, who wins and loses, and second-order effects? |
| 8 | Investigation | Does it equip someone to research an unfamiliar development: what to ask, what evidence, what would falsify the view? |

Heuristic signal per module (INFERRED — the share of nodes whose text contains each dimension's vocabulary; the vocabularies are listed in `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md`). A high share means the words appear, **not** that the dimension is taught well. A low share is a reason to look.

{{DIMENSION_SIGNAL_SUMMARY}}

---

## 6. Literature-comparison questions (body B against body A)

Use these once original sources are in the notebook alongside the relevant module file:

1. Which important concepts appear in the literature but are absent from the graph?
2. Which subjects are represented accurately but insufficiently?
3. Which concepts have been inadvertently oversimplified?
4. Which relationships are implied by the literature but missing from the graph?
5. Which concepts are represented more than once under different terminology?
6. Where do authors offer competing explanations, assumptions or frameworks?
7. Which apparent disagreements reflect different market conventions, time periods, definitions or modeling assumptions?
8. Where are mathematical foundations missing?
9. Where is institutional or operational knowledge missing?
10. Which subjects lack practical applications?
11. Which subjects rely on outdated information?
12. Which areas get disproportionately little attention relative to their importance?
13. What would an experienced professional consider essential that the graph does not contain?
14. Which additional textbooks, papers, regulatory publications, institutional resources, databases or websites would materially improve coverage?

---

## 7. Perspective-by-perspective agenda

| Perspective | Select these sources | Starter questions |
|---|---|---|
| 1 Domain hierarchy | `31`, `01`, module files | Does the module→zone→node tree form a sensible map of finance? What top-level domains are missing? Where would a subject sit better elsewhere? |
| 2 Conceptual dependencies | `32`, module files | Which prerequisites are explicit, which are only implied by zone order, and which are missing? Where does a node assume knowledge taught later or nowhere? |
| 3 Causal relationships | `34`, module files | Which causal statements does the graph make? Which are stated without conditions? Which obvious causal links are absent? |
| 4 Financial mechanisms | `35`, module files | Where can a reader follow money, collateral and obligations step by step? Where does the text jump from "what" to "so what" without the mechanism? |
| 5 Mathematical relationships | `35`, `30` | Which formulas appear, and are their assumptions stated? Which core quantitative tools are absent? |
| 6 Professional applications | `36`, role modules | How is the same concept used by different seats (PE, credit, IB, AM…)? Which applications are missing? |
| 7 Learning progression | `37`, `40` | Could a beginner progress through the graph? Where are the cliffs? How does the Fixed Income pilot path compare with the underlying module? |
| 8 Source coverage | `38`, original books | Which modules rest on deep source work, and which on thin or unattributed material? |
| 9 Real-world transmission | `34`, `33`, macro and fixed-income modules | Can the graph carry a shock from one market to others (see §8)? |
| 10 Knowledge gaps | `39`, all | Which gaps are recorded, which are visible from structure, and which only appear against the literature? |

---

## 8. Worked investigation: a surprise +50 bp Fed hike, traced through the existing graph

The 00 document lists the questions a learner should be able to investigate after a surprise 50 bp policy-rate increase (AMBITION). Below, each step is matched against the graph by keyword (INFERRED: a match means the vocabulary appears in a concept's name or a node's title, not that the step is taught). Steps with no match are marked **MISSING**: they show where the graph cannot yet carry the reasoning.

{{FED_TRACE}}

**Research use:** for each matched step, open the node and judge whether it explains the *transmission* (dimension 7) or only defines the concept. For each MISSING step, check whether the literature covers it and which module should own it.

---

## 9. Horizontal investigation: interest rates across the system

`33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md` lists every rate-related concept with the modules that reference it. Questions:

- Is each module's use of rates linked back to the same home concepts (policy rate, risk-free rate, term structure), or does it re-explain them locally?
- Which rate channels from 00 §10 (bank funding, mortgages, consumer spending, government debt sustainability, FX, derivatives) have no node at all?
- Where do two modules use the same word ("yield", "spread", "rate") for different things, and are those collisions disambiguated?

---

## 10. Educational-layer research questions

The only learner-facing material in the repository is the ten-lesson Fixed Income pilot. Its current shape (DERIVED):

{{PILOT_FACTS}}

Questions:

1. Which lessons could be rebuilt as **discovery sequences** (prediction → experiment → explanation) instead of explanation → example → check? Use the 00 §6 bond illustration as the model.
2. Where could the learner **manipulate a variable** (yield, coupon, maturity, spread) and observe the result?
3. Which misconceptions do the existing misconception screens and wrong-answer explanations capture? Which common misconceptions from the literature are missing?
4. Which checks test recognition, and which test application or transfer? How could each be converted?
5. Which visual explanations (curves, cash-flow timelines, balance sheets, see-saws) would carry the core intuition of each lesson?
6. How should the graph's cross-module links surface in lessons, so the learner sees *why* a concept matters elsewhere?
7. What evidence would show genuine understanding (dimension-based, transfer to unfamiliar cases) rather than recall?

---

## 11. Suggested NotebookLM prompts

- "Using only the module files, build a mind map of finance as this graph organizes it. Then list three top-level areas of finance that the map does not contain."
- "For concept G248, collect every node that references it and explain how each module uses it. Where do they explain it differently?"
- "Compare `10_MODULE_*` for Private Equity with the attached LBO textbook. List concepts in the book that have no node, and nodes that oversimplify the book."
- "Score the Fixed Income module against the eight dimensions in 02 §5, quoting node IDs as evidence. Which dimension is weakest?"
- "Trace a 50 bp Fed hike through the graph using 02 §8. For each MISSING step, propose which module should own it and what it should contain."
- "Rewrite pilot lesson l-fi-price-and-yield as a discovery sequence where the learner predicts before being told."

---

## 12. Recording a finding

Use one record per finding, so findings can be compared and prioritized:

```
Finding ID:        F-<area>-<number>
Body:              A (existing) | B (source) | C (proposal)
Scope:             module / zone / node / global IDs affected
Dimension(s):      1–8 from §5, if applicable
Observation:       what was found, quoting the evidence
Evidence:          node IDs and/or source title + chapter/page
Confidence:        high / medium / low, and why
Type:              missing concept | missing relationship | oversimplification |
                   duplication | outdated | inaccurate | pedagogy | provenance
Proposed change:   (body C only) what should change, and where
```
