# 02 — Research Questions and Investigation Framework

**Package:** finance-learning-app knowledge graph — NotebookLM research export
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

This document tells researchers (human, NotebookLM, Gemini or any other assistant) **what to investigate and how to record what they find**. It is a research instrument, not a description of the graph. For why the project exists, see `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md`. For how the graph is built, see `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md`.

**Evidence labels used in this package**

| Label | Meaning |
|---|---|
| `DOCUMENTED` | Stated in the repository's canonical content or design documents (quoted, or field values). |
| `DERIVED` | Computed by the exporter from repository data (counts, tallies, link analysis). |
| `OWNER ACCOUNT` | The project owner's own assessment (Dec 2026); not yet backed by repository evidence. |
| `INFERRED` | Assigned by a disclosed keyword heuristic: a lead to verify, not a fact. |
| `INTERPRETATION` | Analytical reading written for this export. |
| `AMBITION` | The project's goals and vision; not implemented knowledge. |
| `MISSING` | Information the repository does not contain. |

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

| # | Question | Where the repository could hold an answer | Population |
|---|---|---|---|
| 1 | What is it? | `quick_definition` (globals and nodes) | 322/322 globals; 629/629 nodes |
| 2 | Why does it exist? | Free text in `explainer_covers`; no field | Purpose vocabulary in 55% of nodes (INFERRED) |
| 3 | What economic problem does it address? | Free text only | MISSING as a field |
| 4 | What underlying principles explain it? | Free text only | MISSING as a field |
| 5 | What prior knowledge is necessary? | Zone order; back-links to homed globals; experimental `graph/prerequisites.json` | No canonical prerequisite field (see `32_PERSPECTIVE_02_CONCEPTUAL_DEPENDENCIES.md`) |
| 6 | How does it work mechanically? | Free text in `explainer_covers` | Mechanics vocabulary in 50% of nodes (INFERRED) |
| 7 | How can it be represented mathematically? | Free text; `formula` on pilot key-point screens | No field; see `35_PERSPECTIVE_04_05_MECHANISMS_AND_MATHEMATICS.md` |
| 8 | What assumptions does the math require? | Free text only | MISSING as a field |
| 9 | Who uses it? | Which role modules reference it (graph edges) | DERIVED for every global (see `36_PERSPECTIVE_06_PROFESSIONAL_APPLICATIONS.md`) |
| 10 | What incentives influence those participants? | Free text only | Architecture vocabulary in 58% of nodes (INFERRED) |
| 11 | What determines its behavior? | Free text only | MISSING as a field |
| 12 | What other concepts does it influence? | `connects_to` (outbound, untyped) | 585/629 nodes have at least one connection with an explanatory note |
| 13 | What other concepts influence it? | Inbound references (untyped) | DERIVED for every node and global |
| 14 | How does it interact with other financial systems? | Cross-module edges | DERIVED (see `33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md`) |
| 15 | How can it be observed in the real world? | `real_world_layer` | 173/629 nodes |
| 16 | What data is needed to investigate it? | No field | MISSING as a field (some `real_world_layer` notes cite filings) |
| 17 | How is it applied professionally? | Role-module referencing nodes; `process`-tagged nodes | 29 process nodes |
| 18 | What decisions does it inform? | Free text only | MISSING as a field |
| 19 | What are its limitations? | `gaps` records source/recency gaps, not conceptual limits | 107/629 nodes have recorded gaps |
| 20 | When does conventional reasoning break down? | No field | MISSING as a field |
| 21 | What misconceptions commonly arise? | Pilot misconception screens; wrong-answer explanations; `disambiguate_with` | 4 misconception screens (pilot only); 27 globals with disambiguation partners |
| 22 | How does it unlock more advanced knowledge? | Outbound connections; zone order | Untyped |
| 23 | How do different sources explain it? | Inline citations; sector dossier concept inventories | 86/629 nodes cite inline |
| 24 | Where do sources agree or disagree? | No field | MISSING |
| 25 | How could we tell whether someone understands it? | Assessment items (pilot only) | 21 items covering 22 concepts |

Field population across all zone nodes (DERIVED):

| Field | Populated |
|---|---|
| node.`quick_definition` | 629/629 |
| node.`explainer_covers` | 629/629 |
| node.`connects_to` | 628/629 |
| node.`connects_to_raw` | 629/629 |
| node.`tag` | 629/629 |
| node.`global_id` | 303/629 |
| node.`hosts_globals` | 39/629 |
| node.`real_world_layer` | 173/629 |
| node.`gaps` | 107/629 |
| node.`source_refs` | 0/629 |
| global.`aliases` | 119/322 |
| global.`quick_definition` | 322/322 |
| global.`category` | 322/322 |
| global.`home_module` | 322/322 |
| global.`appears_in` | 322/322 |
| global.`disambiguate_with` | 27/322 |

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

| Module | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Private Equity | 105 | 27% | 18% | 31% | 69% | 70% | 10% | 20% | 17% |
| Private Credit | 78 | 50% | 62% | 49% | 65% | 96% | 14% | 24% | 29% |
| Investment Banking | 53 | 57% | 68% | 45% | 75% | 98% | 17% | 38% | 53% |
| Hedge Funds | 40 | 58% | 48% | 25% | 82% | 100% | 50% | 55% | 58% |
| Asset Management | 38 | 66% | 79% | 37% | 89% | 100% | 50% | 26% | 71% |
| Wealth Management | 35 | 60% | 94% | 77% | 80% | 100% | 51% | 54% | 46% |
| Equity Research | 43 | 81% | 72% | 49% | 84% | 100% | 77% | 58% | 100% |
| Venture Capital | 43 | 40% | 65% | 37% | 86% | 100% | 14% | 51% | 51% |
| Real Estate | 43 | 33% | 79% | 63% | 98% | 98% | 28% | 74% | 53% |
| Macro & Economics | 51 | 92% | 43% | 63% | 86% | 98% | 96% | 92% | 25% |
| Fixed Income | 51 | 67% | 73% | 84% | 98% | 100% | 88% | 63% | 31% |
| Financials (Sector) | 11 | 91% | 73% | 82% | 82% | 73% | 100% | 73% | 82% |
| Information Technology (Sector) | 11 | 91% | 36% | 55% | 73% | 64% | 100% | 82% | 64% |
| Energy (Sector) | 13 | 77% | 54% | 62% | 100% | 100% | 100% | 85% | 77% |
| Consumer Discretionary (Sector) | 14 | 36% | 50% | 57% | 86% | 100% | 100% | 57% | 71% |
| **All modules** | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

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

**1. Why the Federal Reserve made the decision** — matched (search words: `federal reserve`, `dual mandate`, `inflation target`, `taylor rule`, `central bank`)
  - Concepts: `G244` The central bank & the Federal Reserve (Z2.2) (home: macro-economics)
  - Nodes: `macro-economics.z2.2` The Central Bank & the Federal Reserve

**2. How the policy decision is implemented** — matched (search words: `federal funds`, `fed funds`, `open market`, `interest on reserve`, `policy rate`)
  - Concepts: `G247` The federal funds rate (the policy rate) (Z2.5) (home: macro-economics)
  - Nodes: `macro-economics.z2.5` The Federal Funds Rate (the Policy Rate)

**3. What changes in overnight funding markets** — matched (search words: `overnight`, `repo$`, `repurchase`, `sofr`, `money market`, `funding market`)
  - Concepts: `G69` Floating rate / Reference rate (SOFR) (home: private-credit); `G282` Repo & secured financing (Z5.3) (home: fixed-income); `G272` The money market (bills, CP, CDs) (Z3.5) (home: fixed-income)
  - Nodes: `fixed-income.z5.2` Reference Rates: SOFR & the Post-LIBOR World; `fixed-income.z3.5` The Money Market; `fixed-income.z5.3` Repo & Secured Financing

**4. How expectations move the Treasury yield curve** — matched (search words: `yield curve`, `term structure`, `expectations`, `treasury`, `treasuries`)
  - Concepts: `G248` The risk-free rate & the term structure of interest rates (Z2.6) (home: macro-economics); `G257` The yield curve & its shape (the inversion signal) (Z4.5) (home: macro-economics); `G270` The U.S. Treasury market (Z3.1) (home: fixed-income)
  - Nodes: `fixed-income.z3.1` The U.S. Treasury Market; `macro-economics.z3.5` Inflation Expectations & Anchoring; `macro-economics.z2.6` The Risk-Free Rate & the Term Structure of Interest Rates; `macro-economics.z4.5` The Yield Curve & Its Shape (the Inversion Signal)

**5. Why maturities respond differently** — matched (search words: `term premium`, `term structure`, `steepen`, `flatten`, `curve shape`)
  - Concepts: `G248` The risk-free rate & the term structure of interest rates (Z2.6) (home: macro-economics)
  - Nodes: `macro-economics.z2.6` The Risk-Free Rate & the Term Structure of Interest Rates

**6. Effect on existing fixed-rate bonds** — matched (search words: `price–yield`, `price-yield`, `bond pricing`, `duration`, `convexity`)
  - Concepts: `G267` Duration (& DV01) (Z2.9) (home: fixed-income); `G268` Convexity (Z2.10) (home: fixed-income); `G266` Bond pricing & the price–yield inversion (Z2.2) (home: fixed-income)
  - Nodes: `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion; `fixed-income.z2.9` Duration & DV01; `fixed-income.z2.10` Convexity

**7. Effect on floating-rate debt** — matched (search words: `floating`, `floater`, `sofr`, `libor`)
  - Concepts: `G69` Floating rate / Reference rate (SOFR) (home: private-credit)
  - Nodes: `fixed-income.z3.8` Floaters & Loans: the Floating-Rate Universe; `fixed-income.z5.2` Reference Rates: SOFR & the Post-LIBOR World; `private-credit.z1.14` Floating Rate & the Income Profile

**8. Corporate interest expense** — **MISSING** (search words: `interest expense`, `cost of debt`)

**9. Interest coverage ratios** — matched (search words: `interest coverage`, `coverage ratio`, `dscr`, `fixed-charge`)
  - Concepts: `G74` Coverage ratios (home: private-credit)
  - Nodes: `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited)

**10. Borrowing capacity** — matched (search words: `leverage`, `debt capacity`, `borrowing base`, `covenant`)
  - Concepts: `G29` Leverage (home: private-equity); `G34` Covenant (home: private-equity); `G76` Borrowing base (home: private-credit); `G67` Fund leverage & asset coverage (home: private-credit)
  - Nodes: `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `investment-banking.z2.11` Leveraged Finance Defined; `private-credit.z5.3` Fund-Level Leverage & Financing Lines; `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model; +11 more

**11. Refinancing risk** — matched (search words: `refinanc`, `maturity wall`, `rollover`)
  - Nodes: `real-estate.z4.6` Capital Events: Refinancing & Recapitalization

**12. Credit spreads** — matched (search words: `credit spread`, `bond spread`, `spread cycle`, `credit margin`, `price of risk`)
  - Concepts: `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) (home: fixed-income); `G70` Spread / Credit margin (home: private-credit)
  - Nodes: `macro-economics.z4.8` Credit Spreads & the Price of Risk; `fixed-income.z4.5` What Moves Spreads (the Spread Cycle); `fixed-income.z4.4` Bond Spreads: G, Z & OAS

**13. Cost of capital** — matched (search words: `cost of capital`, `wacc`, `discount rate`, `hurdle`)
  - Concepts: `G91` WACC (Weighted Average Cost of Capital) (home: investment-banking); `G12` Hurdle rate / Preferred return (home: private-equity)
  - Nodes: `private-equity.z3.10` DCF & Cost of Capital; `private-equity.z1.15` Hurdle Rate / Preferred Return; `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles; `investment-banking.z3.7` WACC & Terminal Value

**14. DCF valuations** — matched (search words: `dcf`, `discounted cash flow`, `terminal value`)
  - Concepts: `G90` Discounted Cash Flow (DCF) (home: investment-banking); `G93` Terminal value (home: investment-banking)
  - Nodes: `investment-banking.z3.5` Discounted Cash Flow Analysis; `private-equity.z3.10` DCF & Cost of Capital; `investment-banking.z3.7` WACC & Terminal Value

**15. Private-equity transaction economics** — matched (search words: `lbo$`, `lbos$`, `leveraged buyout`, `entry multiple`, `irr$`)
  - Concepts: `G1` IRR (Internal Rate of Return) (home: private-equity)
  - Nodes: `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z3.11` LBO Analysis / Ability-to-Pay; `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited); `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens); +3 more

**16. Bank profitability** — matched (search words: `net interest margin`, `nim$`, `deposit`)
  - Concepts: `G286` Net interest margin (NIM) (Z1.1) (home: sector-financials); `G292` The bank run & deposit insurance (Z5.2) (home: sector-financials)
  - Nodes: `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise

**17. Foreign-exchange response** — matched (search words: `exchange rate`, `currency`, `currencies`, `fx$`, `carry trade`)
  - Concepts: `G260` Exchange rates & currencies (Z5.1) (home: macro-economics); `G243` Money (and fiat currency) (Z2.1) (home: macro-economics)
  - Nodes: `macro-economics.z5.5` Reserve Currencies & the Dollar System; `macro-economics.z5.2` What Moves Exchange Rates; `macro-economics.z2.1` Money (and Fiat Currency); `macro-economics.z5.1` Exchange Rates & Currencies

**18. Consumer behavior** — matched (search words: `consumer spending`, `consumption`, `household`, `consumer credit`, `consumer cycle`, `residential mortgage`, `home loan`)
  - Nodes: `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring; `wealth-management.z3.3` Product & Manager Selection (for a Household); `wealth-management.z5.3` Distribution & Reaching Households

**19. Portfolio managers' risk adjustments** — matched (search words: `asset allocation`, `rebalanc`, `risk budget`, `portfolio construction`)
  - Concepts: `G143` Asset allocation (strategic vs. tactical) (home: asset-management); `G147` Rebalancing (home: asset-management); `G123` Position sizing & portfolio construction (home: hedge-funds); `G202` Power-law portfolio construction & the "return-the-fund" test (home: venture-capital)
  - Nodes: `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing; `asset-management.z2.10` Multi-Asset & Asset Allocation Strategies; `asset-management.z4.1` Rebalancing Discipline; `asset-management.z3.2` Asset Allocation — Strategic & Tactical; +7 more

**20. Indicators that would confirm the developments** — matched (search words: `indicator`, `breakeven`, `implied`, `futures`)
  - Concepts: `G241` Economic indicators (leading, coincident, lagging) (Z1.10) (home: macro-economics)
  - Nodes: `fixed-income.z5.4` Rates Derivatives at the Desk: Futures & Swaps (Usage Level); `macro-economics.z1.10` Economic Indicators (Leading, Coincident, Lagging)

**21. Assumptions that could make predictions fail** — matched (search words: `assumption`, `regime`, `pendulum`, `second-level`, `reflexiv`)
  - Concepts: `G127` Market cycles & the pendulum (home: hedge-funds); `G124` Second-level thinking (home: hedge-funds); `G200` Regulation AC & the disclosure regime (Reg AC + Reg FD + quiet periods) (home: equity-research)
  - Nodes: `macro-economics.z4.4` Reflexivity & the Credit–Collateral Loop (Soros)

DERIVED: 20 of 21 steps have at least one keyword match; 1 has none.

**Is the chain connected?** (DERIVED) A keyword match shows that a step's vocabulary exists, not that the graph carries the reasoning from one step to the next. For each consecutive pair of steps, the table shows whether any matched node (or the home node of a matched concept) links directly to any match of the other step.

| Steps | Reading | Links forward | Links backward | Example links |
|---|---|---|---|---|
| 1 → 2 | linked | 1 | 1 | `macro-economics.z2.2` → `G247` |
| 2 → 3 | linked | 1 | 3 | `macro-economics.z2.5` → `G69` |
| 3 → 4 | linked | 1 | 1 | `fixed-income.z5.3` → `fixed-income.z3.1` |
| 4 → 5 | linked | 2 | 1 | `fixed-income.z3.1` → `G248`; `macro-economics.z4.5` → `G248` |
| 5 → 6 | linked | 0 | 1 | `fixed-income.z2.2` → `G248` |
| 6 → 7 | linked | 1 | 1 | `fixed-income.z2.9` → `G69` |
| 7 → 8 | MISSING (a step has no match) | 0 | 0 | — |
| 8 → 9 | MISSING (a step has no match) | 0 | 0 | — |
| 9 → 10 | linked | 4 | 2 | `private-credit.z3.11` → `G29`; `private-credit.z3.11` → `G34` |
| 10 → 11 | linked | 1 | 1 | `real-estate.z4.7` → `real-estate.z4.6` |
| 11 → 12 | **no direct link** | 0 | 0 | — |
| 12 → 13 | **no direct link** | 0 | 0 | — |
| 13 → 14 | linked | 2 | 4 | `investment-banking.z3.7` → `G93`; `investment-banking.z3.7` → `investment-banking.z3.5` |
| 14 → 15 | linked | 2 | 0 | `investment-banking.z3.7` → `private-equity.z3.11`; `private-equity.z3.10` → `private-equity.z3.11` |
| 15 → 16 | **no direct link** | 0 | 0 | — |
| 16 → 17 | **no direct link** | 0 | 0 | — |
| 17 → 18 | **no direct link** | 0 | 0 | — |
| 18 → 19 | **no direct link** | 0 | 0 | — |
| 19 → 20 | **no direct link** | 0 | 0 | — |
| 20 → 21 | **no direct link** | 0 | 0 | — |

DERIVED: 10 of 20 consecutive step pairs are directly linked in the graph; 10 are not.

INTERPRETATION: from step 8 onward the brief's steps are largely *parallel* consequences of the hike rather than one chain, so a missing link between two neighbours (e.g. bank profitability → foreign exchange) is expected. The stronger test is whether each consequence connects back to the rate shock itself: the Fed (step 1), the policy rate (step 2) or the Treasury curve (step 4).

| Step | Linked to the rate shock? | Example links |
|---|---|---|
| 3. What changes in overnight funding markets | linked | `fixed-income.z3.5` → `G247`; `fixed-income.z5.2` → `G247` |
| 5. Why maturities respond differently | linked | `macro-economics.z2.6` → `G247`; `macro-economics.z2.6` → `G257` |
| 6. Effect on existing fixed-rate bonds | linked | `fixed-income.z2.2` → `G248` |
| 7. Effect on floating-rate debt | linked | `fixed-income.z5.2` → `G247`; `macro-economics.z2.5` → `G69` |
| 8. Corporate interest expense | MISSING (no match) | — |
| 9. Interest coverage ratios | **no direct link** | — |
| 10. Borrowing capacity | **no direct link** | — |
| 11. Refinancing risk | **no direct link** | — |
| 12. Credit spreads | linked | `macro-economics.z4.8` → `G248` |
| 13. Cost of capital | linked | `macro-economics.z2.6` → `G91` |
| 14. DCF valuations | **no direct link** | — |
| 15. Private-equity transaction economics | **no direct link** | — |
| 16. Bank profitability | linked | `sector-financials.z1.1` → `G244`; `sector-financials.z1.1` → `G257` |
| 17. Foreign-exchange response | linked | `macro-economics.z2.1` → `G244`; `macro-economics.z5.1` → `G247` |
| 18. Consumer behavior | **no direct link** | — |
| 19. Portfolio managers' risk adjustments | **no direct link** | — |
| 20. Indicators that would confirm the developments | linked | `macro-economics.z1.10` → `G257`; `macro-economics.z4.5` → `G241` |
| 21. Assumptions that could make predictions fail | **no direct link** | — |

DERIVED: 9 of 18 later steps link directly to the rate-shock concepts. Steps with no direct link are where a learner following the graph would have to make the connection unaided.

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

- 10 lessons in one path, 74 screens in total (22 explanation, 21 check, 14 key_point, 10 example, 4 misconception, 3 comparison).
- Screen types form a closed set defined by the lesson-layer design; none of them lets the learner manipulate a variable or enter a free response.
- 21 assessment items, all multiple-choice (21 with 4 options); 21 of 21 have exactly one correct option. Item types as labeled by their authors: 6 scenario, 5 cause-effect, 5 comparison, 3 directional-reasoning, 2 formula-interpretation.
- Every wrong option carries an authored explanation, and 4 screens are dedicated misconception screens (myth → reality → why it matters).
- The items assess 22 distinct concepts; estimated lesson time 5–7 minutes.
- No learner data: no pilot results or findings memo exist in the repository.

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
