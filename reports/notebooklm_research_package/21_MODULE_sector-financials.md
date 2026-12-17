# Module: Financials (Sector) (`sector-financials`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Financials (Sector)** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 11 nodes.

Context for this file: the project's intent is in `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md`, how the graph is built is in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md`, and the research agenda is in `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md`. This file describes **existing repository knowledge** unless a section is labeled otherwise.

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

## 1. Module at a glance — DOCUMENTED / DERIVED

| Item | Value |
|---|---|
| Kind | `sector-layer1` — a compact sector depth layer (about 11–14 nodes) attached to the rest of the graph by edges, notably from Equity Research Z2.3 (ADR-003; `docs/SECTOR_LAYER_DESIGN.md`). |
| Build order | 12 of 15 |
| Status / visibility | mapped / active |
| Zones | Z1 The Spread Business → Z2 Three Businesses, One Sector → Z3 What Drives the Firms → Z4 Going Deeper: Analyzing One → Z5 The Rules & the Fragility |
| Zone nodes | 11 |
| Shared concepts homed here | 7 (G286–G292) |
| Explainer bullets | 56 |
| Nodes with a real-world layer | 10/11 |
| Nodes citing a source inline | 8/11 |
| Nodes with recorded gaps | 2/11 |
| Original node map | none |
| Research dossier | `research_dossiers/sector-financials/` |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `sector-financials.z1.1` — **How Banks Make Money: Intermediation & the Margin**:

> A bank makes money on other people's money: it takes deposits (cheap, short-term) and makes loans (dearer, longer-term), earning the gap between the two — the net interest margin — and layers fee income on top.

### 2.2 Original design record — DOCUMENTED (dossier handoff note)

This sector module has no frozen node map; its design record is the dossier handoff note `research_dossiers/sector-financials/Handoff_Note.md`, reproduced verbatim.

##### 1. Module configuration
- **Title:** Financials (Sector)
- **Slug:** sector-financials
- **Kind:** sector-layer1
- **Expected build_order:** 12
- **Expected global start:** G286

##### 2. Sources processed
- **The Bankers' New Clothes** — partial (TOC reconstructed from headings)
- **Handbook of Basel III Capital** — partial (TOC reconstructed from headings)
- **The Dark Side of Valuation** — partial (TOC reconstructed from headings)
- **Competition Demystified** — partial (TOC reconstructed from headings)
- **Expectations Investing** — partial (TOC reconstructed from headings)
- **Common Stocks and Uncommon Profits and Other Writings** — partial (TOC reconstructed from headings)
- **Common Stocks and Uncommon Profits and Other Writings (alt file)** — partial (TOC reconstructed from headings)
- **Paths to Wealth Through Common Stocks** — partial (TOC reconstructed from headings)
- **The Bank Credit Analysis Handbook (Golin & Delhaise)** — **partial** (Chapters 3, 4, 9 extracted from user-exported non-DRM PDFs; remaining chapters not read)

##### 3. Sources needing human attention
- The Bankers' New Clothes: partial — TOC not cleanly detected; chapter map reconstructed from headings
- Handbook of Basel III Capital: partial — TOC not cleanly detected; chapter map reconstructed from headings
- The Dark Side of Valuation: partial — TOC not cleanly detected; chapter map reconstructed from headings
- Competition Demystified: partial — TOC not cleanly detected; chapter map reconstructed from headings
- Expectations Investing: partial — TOC not cleanly detected; chapter map reconstructed from headings
- Common Stocks and Uncommon Profits and Other Writings: partial — TOC not cleanly detected; chapter map reconstructed from headings
- Common Stocks and Uncommon Profits and Other Writings (alt file): partial — TOC not cleanly detected; chapter map reconstructed from headings
- Paths to Wealth Through Common Stocks: partial — TOC not cleanly detected; chapter map reconstructed from headings
- **Golin & Delhaise — partial only:** Chapters 5–8 (balance sheet, earnings, asset quality, governance), 10 (liquidity), 11–15 not in dossier. Insurance KPIs (combined ratio) still thin across all sources.

##### 4. Dossier files
- `Source_Manifest.md` — per-source metadata, extraction status, heading-level coverage
- `TOC_Index.md` — detected or reconstructed tables of contents / chapter maps
- `Chapter_Summaries.md` — chapter/section entries with named topics and nearby source text
- `Concept_Inventory.csv` — mechanical term inventory with corpus string matches only
- `Handoff_Note.md` — this file
- `raw_extractions/` — plain-text dumps (includes `golin_ch3.txt`, `golin_ch4.txt`, `golin_ch9.txt`)

##### 5. Concept inventory row count
106

##### 6. Repo-state facts (read-only inspection)
- Active modules: 11
- Draft modules: 0
- Global count/range: 285 (G1–G285)
- Next available global ID: G286
- Module kinds in use: asset-class, core-concept, role (sector-layer1/2 not yet built)
- Five-zone convention: each module has zones z1–z5 with front-door nodes; node fields include id, title, tag, quick_definition, explainer_covers, connects_to, gaps
- ADRs flagged by title only (relevant to sector-layer1): ADR-001-json-canonical.md; ADR-003-sector-topology.md

###### Active module list (slug | kind | build_order)
| slug | kind | build_order |
|---|---|---|
| private-equity | role | 1 |
| private-credit | role | 2 |
| investment-banking | role | 3 |
| hedge-funds | role | 4 |
| asset-management | role | 5 |
| wealth-management | role | 6 |
| equity-research | role | 7 |
| venture-capital | role | 8 |
| real-estate | role | 9 |
| macro-economics | core-concept | 10 |
| fixed-income | asset-class | 11 |

##### 6b. Configuration notes recorded (factual flags only — not resolved)
- Compact module target per ADR-003 rule 6: 8–14 nodes (architect session decides final count).
- Corpus overlap zones flagged for name-matching in `Concept_Inventory.csv` (no reuse/new-global judgment made): FI credit vocabulary G264–G285 (esp. G275, G276, G277); macro rate/Fed globals G236–G263; ER bank worked-contrast at `equity-research.z2.3` (NIM, credit losses, capital ratios).
- GICS capital-markets industries overlap existing role modules (`investment-banking`, `asset-management`, `wealth-management`) — inventory includes string matches; seam ownership deferred.
- Insurance coverage remains thinner than banking across all sources.
- Duplicate Fisher file pair in dossier; architect may dedupe.
- Golin extracts cover sector economics (Ch3), income-statement/NIM (Ch4), and capital (Ch9) — aligned with ER Z2.3 bank contrast; Ch7 asset quality not extracted.
- **Rose & Hudgins (*Bank Management and Financial Services*) was never in the Tier A acquisition list for this extraction pass** — not a deliberate mid-pass drop. Z1 sector-economics ground is sourced from Golin Ch.3 instead. Architect may supplement from practitioner knowledge or a future acquisition if needed.

##### 7. Architecture deferral
**No architecture decisions, zone spines, global-reuse calls, or disambiguation judgments have been made. All of that is deferred to the architecture session.**

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`sector-layer1` module: a compact sector depth layer (about 11–14 nodes) attached to the rest of the graph by edges, notably from Equity Research Z2.3 (ADR-003; `docs/SECTOR_LAYER_DESIGN.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The Spread Business** (front door `Z1.1`, 2 nodes): `Z1.1` How Banks Make Money: Intermediation & the Margin; `Z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model
- **Zone 2 — Three Businesses, One Sector** (front door `Z2.1`, 3 nodes): `Z2.1` Banks: Commercial, Universal & the Deposit Franchise; `Z2.2` Insurance: The Business That Gets Paid Before It Pays; `Z2.3` The Fee Machines: Capital Markets & Asset-Light Financials
- **Zone 3 — What Drives the Firms** (front door `Z3.1`, 2 nodes): `Z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides; `Z3.2` Asset Quality: Are the Loans Actually Good?
- **Zone 4 — Going Deeper: Analyzing One** (front door `Z4.1`, 2 nodes): `Z4.1` Valuing a Financial: Why the Normal Toolkit Breaks; `Z4.2` The Credit Lens: Sizing Up a Bank as a Borrower
- **Zone 5 — The Rules & the Fragility** (front door `Z5.1`, 2 nodes): `Z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets; `Z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Investment Banking: 10 link(s) — `G101` Underwriting; `investment-banking.z1.1` What Is Investment Banking?; `G88` Comparable companies analysis ("comps"); `G91` WACC (Weighted Average Cost of Capital); `G92` Unlevered Free Cash Flow (UFCF); `G95` Equity Value ↔ Enterprise Value bridge
- Macro & Economics: 9 link(s) — `G244` The central bank & the Federal Reserve (Z2.2); `G255` The credit cycle (Z4.1); `macro-economics.z1.1` What Macroeconomics Is; `macro-economics.z5.9` The Historical Episodes (the Crisis Canon); `G238` Recession & depression (Z1.7); `G257` The yield curve & its shape (the inversion signal) (Z4.5)
- Fixed Income: 8 link(s) — `G279` Securitization (Z3.10); `fixed-income.z1.1` What Fixed Income Is (the Asset Class); `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond; `G275` Investment grade vs. high yield (the ratings divide) (Z4.3); `G276` Credit ratings & the rating agencies (Z4.2); `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- Private Equity: 5 link(s) — `G29` Leverage; `G25` Enterprise Value (EV); `G27` Valuation multiples; `G34` Covenant
- Asset Management: 3 link(s) — `asset-management.z1.1` What Is Asset Management?; `G150` The cost/fee drag (Bogle's arithmetic); `G151` AUM-based fee economics & scale
- Equity Research: 3 link(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `equity-research.z3.7` Valuation — The Toolkit, Reused; `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple
- Private Credit: 3 link(s) — `G63` Non-bank lending / Disintermediation; `G69` Floating rate / Reference rate (SOFR); `G74` Coverage ratios
- Wealth Management: 3 link(s) — `wealth-management.z1.1` What Is Wealth Management?; `G180` Wealth-management fee models
- Hedge Funds: 2 link(s) — `hedge-funds.z1.1` What Is a Hedge Fund?; `G117` Prime brokerage
- Real Estate: 1 link(s) — `real-estate.z5.3` NAV & the Public-Private Valuation Gap

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Information Technology (Sector): 4 link(s) — `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials; `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks; `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower; `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does
- Consumer Discretionary (Sector): 3 link(s) — `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials; `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good?; `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks
- Energy (Sector): 2 link(s) — `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks; `G286` Net interest margin (NIM) (Z1.1)
- Equity Research: 1 link(s) — `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin
- Fixed Income: 1 link(s) — `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower

**Not linked in either direction:** Venture Capital.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G69` Floating rate / Reference rate (SOFR) ↔ `G288` Insurance float (Z2.2); `G70` Spread / Credit margin ↔ `G286` Net interest margin (NIM) (Z1.1); `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) ↔ `G286` Net interest margin (NIM) (Z1.1); `G286` Net interest margin (NIM) (Z1.1) ↔ `G307` The crack spread (the refining margin) (Z2.3)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G286 | Net interest margin (NIM) (Z1.1) | Net interest income divided by average earning assets — how a bank makes money on the gap between what it lends at and pays for. | sector-financials.z1.1 | 1 |
| G287 | Regulatory capital: CET1, RWAs & the Basel ratios (Z5.1) | The equity cushion a bank must hold — common-equity Tier 1 as a share of risk-weighted assets, plus buffers — the sector binding rule. | sector-financials.z5.1 | 0 |
| G288 | Insurance float (Z2.2) | Policyholder money held between premium and claim — an investable pool whose cost is the underwriting result. | sector-financials.z2.2 | 0 |
| G289 | The combined ratio (Z2.2) | Claims plus expenses as a share of premiums; under 100% means the insurer was paid to hold the float. | sector-financials.z2.2 | 0 |
| G290 | Provision for loan losses & the allowance (Z3.1) | The estimated charge for loans expected to go bad (provision) and the reserve it feeds (allowance) — where bank earnings become a judgment. | sector-financials.z3.1 | 0 |
| G291 | Non-performing loans & asset quality (Z3.2) | Loans no longer paying as agreed, and the ratios (NPLs, charge-offs, coverage) that test whether the loan book is as healthy as claimed. | sector-financials.z3.2 | 0 |
| G292 | The bank run & deposit insurance (Z5.2) | The self-fulfilling withdrawal stampede that is banking signature failure, and the government guarantee that stops it — at the cost of moral hazard. | sector-financials.z5.2 | 0 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The Spread Business | 2 | 100% | 100% | 100% | 100% | 50% | 100% | 50% | 100% |
| Zone 2 Three Businesses, One Sector | 3 | 100% | 67% | 67% | 67% | 67% | 100% | 67% | 67% |
| Zone 3 What Drives the Firms | 2 | 100% | 0% | 100% | 100% | 100% | 100% | 100% | 100% |
| Zone 4 Going Deeper: Analyzing One | 2 | 50% | 100% | 100% | 100% | 50% | 100% | 50% | 100% |
| Zone 5 The Rules & the Fragility | 2 | 100% | 100% | 50% | 50% | 100% | 100% | 100% | 50% |
| **Module** | 11 | 91% | 73% | 82% | 82% | 73% | 100% | 73% | 82% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- **Damodaran:** `Z4.1` (Damodaran Ch. 14)
- **Golin:** `Z1.1` (Golin Ch. 3); `Z1.2` (Golin Ch. 9); `Z2.1` (Golin Ch. 3); `Z3.1` (Golin Ch. 4); `Z5.1` (Golin Ch. 9)
- **Ramirez:** `Z2.2` (Ramirez Ch. 11); `Z4.2` (Ramirez Ch. 6)

**Nodes with no inline attribution (MISSING):** 3/11: Z2.3, Z3.2, Z5.2.

**Dossier sources (DERIVED coverage class from dossier evidence; see `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`):**

| Source | Author | Type | Coverage | Evidence |
|---|---|---|---|---|
| Common Stocks and Uncommon Profits and Other Writings | Philip A. Fisher | practitioner guide | deep | Evidence score 4: extraction status ['partial'], 12 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Common Stocks and Uncommon Profits and Other Writings (alt file) | Philip A. Fisher | practitioner guide | deep | Evidence score 4: extraction status ['partial'], 12 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Competition Demystified | Bruce C. Greenwald and Judd Kahn | textbook | deep | Evidence score 4: extraction status ['partial'], 24 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Expectations Investing | Alfred Rappaport and Michael J. Mauboussin | practitioner guide | deep | Evidence score 4: extraction status ['partial'], 23 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Handbook of Basel III Capital | Juan Ramirez | regulatory handbook | deep | Evidence score 4: extraction status ['partial'], 50 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Paths to Wealth Through Common Stocks | Philip A. Fisher | practitioner guide | deep | Evidence score 4: extraction status ['partial'], 5 concept-inventory row(s) citing this source, 7 chapter/section heading(s) recovered, no dedicated extract file. |
| The Bank Credit Analysis Handbook (Golin & Delhaise) — licensed chapter extracts | Jonathan Golin and Philippe Delhaise | practitioner handbook (bank credit analysis) | citation_only | Evidence score 1: the source is named and lightly referenced (0 concept-inventory row(s)) but no substantial dossier notes were recovered. |
| The Bankers' New Clothes | Anat Admati and Martin Hellwig | academic / practitioner critique | deep | Evidence score 4: extraction status ['partial'], 44 concept-inventory row(s) citing this source, 31 chapter/section heading(s) recovered, no dedicated extract file. |
| The Dark Side of Valuation | Aswath Damodaran | textbook / practitioner guide | deep | Evidence score 4: extraction status ['partial'], 37 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |

## 8. Known limitations and gaps — DOCUMENTED

- `Z2.2` Insurance: The Business That Gets Paid Before It Pays — `source`: insurance-source-depth — thin insurance coverage dossier-wide; drafted from standard material + Ramirez Ch. 11. Revisit on insurance-text acquisition.
- `Z3.2` Asset Quality: Are the Loans Actually Good? — `source`: golin-ch7-not-extracted — Golin's dedicated asset-quality chapter (Ch. 7) isn't in the licensed extracts; built from Ch. 4's provisioning material plus standard classification conventions. Verify if Ch. 7 exported.

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| 16 | Moat / durable competitive advantage | VC z1.8, ER z2.7, AM z2.7/z3.3, WM z5.1, sector-financials z2.1/z2.3 (7 nodes, 5 modules) | AM Z2.7 (quality) or ER competitive-analysis territory | OPEN |

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 2 Architecture (73%) and 7 Transmission (73%). Which nodes most need that content, and which sources supply it?
2. 3 of 11 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Investment Banking, Macro & Economics, Fixed Income. It has no links with: Venture Capital. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 2 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/sector-financials/zones/`.

### Zone 1 — The Spread Business

#### `sector-financials.z1.1` — How Banks Make Money: Intermediation & the Margin

- local ID `Z1.1` · tag `global` · home of `G286` Net interest margin (NIM) (Z1.1)
- **Quick definition (DOCUMENTED):** A bank makes money on other people's money: it takes deposits (cheap, short-term) and makes loans (dearer, longer-term), earning the gap between the two — the net interest margin — and layers fee income on top.

**Explainer (DOCUMENTED):**

- The core idea, told plainly (Golin Ch. 3): a bank sits between savers who want their money safe and available, and borrowers who need funds, and gets paid the rate gap for standing in the middle. Why that's genuinely useful work — pooling many small deposits, transforming short savings into long loans, and knowing who's creditworthy.
- What a bank is actually made of: the deposit types that fund it (checking/demand, savings, time deposits) and why cheap, sticky deposits are the sector's crown jewel — the thing that separates a great bank from an ordinary one (picked up in Z2.1).
- ★G286 NIM, built up gently: it's just net interest income divided by the assets that earn it — the bank's core profit margin. What pushes it around: what loans yield, what deposits cost, and the interest-rate weather set by the Fed and the yield curve (★G244, ★G257 — this sector lives and dies by rates).
- The second engine: fee income — wealth management, dealmaking, cards, moving money around (Golin's four) — and why it grew as the plain lending margin got squeezed (★G63 — the flip side of money leaving banks for private lenders).
- The door onward: this is the sector framework that Equity Research's Z2.3 points to — someone who wants to analyze banks starts from exactly this understanding of how they make money.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — (no author note could be attributed to this link)
- → `G244` The central bank & the Federal Reserve (Z2.2) *(module: Macro & Economics)* — “★G244”
- → `G257` The yield curve & its shape (the inversion signal) (Z4.5) *(module: Macro & Economics)* — “★G257”
- → `G63` Non-bank lending / Disintermediation *(module: Private Credit)* — “★G63”
- → `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise — “Z2.1”
- → `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides — “Z3.1”
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “Z4.1.”

**Referenced by (DERIVED):** 2 node(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise

**Real-world layer (DOCUMENTED):** Golin & Delhaise Ch. 3.

**Inline source citations (DERIVED from the text):** Golin Ch. 3

#### `sector-financials.z1.2` — Why Banks Run on Borrowed Money — Leverage as the Business Model

- local ID `Z1.2` · tag `core`
- **Quick definition (DOCUMENTED):** Banks operate at a level of borrowing no ordinary company could survive — often ten dollars of other people's money for every dollar of their own — because for a bank, debt (deposits) isn't a financing choice, it's the raw material. A thin sliver of equity absorbs losses, and the whole system runs on confidence in that sliver.

**Explainer (DOCUMENTED):**

- Why it's built-in, not a choice (Golin Ch. 9): a bank deals in cash itself, and borrowing is the business — this is fundamentally unlike a factory choosing how much debt to take on (★G29, corporate leverage as an elective decision).
- What that thin layer of capital is for (Golin's canon): it funds growth, absorbs surprise losses, keeps creditors confident, satisfies regulators, and gives management a yardstick — and it matters most precisely when there's least of it.
- The vocabulary trap worth clearing early (Golin's "capital confusion"): "capital" means five different things in banking (total funding / owners' stake / the regulator's definition / the analyst's / the bank's internal one). Flagging it now so later zones can use the word precisely.
- The ROE illusion, in plain terms (Admati & Hellwig): heavy borrowing makes returns on equity look spectacular in good years and turns modest losses into wipeouts in bad ones — so a bank's headline profitability never means much until you know how much leverage produced it.
- Where this is heading: a business funded by money people can demand back at any moment, invested in loans you can't quickly sell, is fragile by design — the full story of how that turns into a crisis is Z5.2.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G29` Leverage *(module: Private Equity)* — “★G29 (elective vs. structural leverage)” [INFERRED type: causal, contrast / boundary]
- → `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides — “Z3.1 (ROE decomposed)”
- → `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets — “Z5.1 (capital's regulatory meaning)”
- → `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does — “Z5.2 (fragility)”
- → `fixed-income.z1.1` What Fixed Income Is (the Asset Class) *(module: Fixed Income)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 4 node(s) — `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides; `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good?; `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets; `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does

**Real-world layer (DOCUMENTED):** Golin Ch. 9; Admati & Hellwig.

**Inline source citations (DERIVED from the text):** Golin Ch. 9

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin (zone_order)

### Zone 2 — Three Businesses, One Sector

#### `sector-financials.z2.1` — Banks: Commercial, Universal & the Deposit Franchise

- local ID `Z2.1` · tag `core`
- **Quick definition (DOCUMENTED):** Banks covers a range — the retail/commercial bank (deposits and loans on Main Street), the universal bank (that plus a Wall Street dealmaking arm under one roof), and pure wholesale institutions — and the durable advantage running through all of them is a cheap, loyal deposit base.

**Explainer (DOCUMENTED):**

- What's inside a bank (Golin Ch. 3): the four working parts — commercial/wholesale banking, retail/consumer banking, treasury, and asset management — and roughly what each contributes.
- The one-roof question: universal banking vs. the split model — Glass-Steagall's rise and repeal as the industry's structural fault line, and why one bank's stock can contain a lender, a trading desk, and an advisor all at once (the IB module's world, seen here as a segment of the sector).
- Why the deposit base is the real moat (Greenwald's lens): customers who don't switch + rules that keep new banks out = one of the most durable advantages in the whole economy — which is why deposit cost and stickiness separate banks more than loan growth does.
- What banks lend on (Golin): loans sorted by term, security, and purpose — and why a bank's loan mix (consumer vs. business vs. commercial real estate) is a big part of its identity and its risk.
- Where the loans go when banks sell them: securitization (★G63/★G279) as the bridge from the loan book into the bond market.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G279` Securitization (Z3.10) *(module: Fixed Income)* — “★G279”
- → `G101` Underwriting *(module: Investment Banking)* — “★G101 (universal banks as underwriters — the IB seam)” [INFERRED type: contrast / boundary, application]
- → `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin — “Z1.1”
- → `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good? — “Z3.2 (loan mix meets asset quality)”
- → `investment-banking.z1.1` What Is Investment Banking? *(module: Investment Banking)* — “Z1.1”

**Referenced by (DERIVED):** 2 node(s) — `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin; `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good?

**Real-world layer (DOCUMENTED):** Golin Ch. 3; Greenwald & Kahn.

**Inline source citations (DERIVED from the text):** Golin Ch. 3

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model (zone_order); `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin (connects_to_hint)

#### `sector-financials.z2.2` — Insurance: The Business That Gets Paid Before It Pays

- local ID `Z2.2` · tag `global` · home of `G288` Insurance float (Z2.2) · also hosts `G289`
- **Quick definition (DOCUMENTED):** Insurance runs a business almost every other industry runs backwards: customers pay premiums now for claims paid later, so the insurer holds a pool of money in between — float — that it gets to invest, while the insurance itself is scored by the combined ratio: if claims and expenses come to less than premiums, the insurer was effectively paid to hold that float.

**Explainer (DOCUMENTED):**

- The inversion that defines the business: revenue arrives before costs, which means an insurer's profit is partly an estimate — reserving for claims that haven't happened yet — and why that makes the numbers judgment-laden.
- ★G288 float, explained: the pile of policyholder money sitting between premium and claim; it behaves like borrowing without a lender, and the famous insight (Buffett's) is that its "cost" is just the underwriting result — so an insurer that breaks even on underwriting gets to invest a large pool for free.
- ★G289 the combined ratio: claims plus expenses as a share of premiums — under 100% means an underwriting profit; and why the disciplined insurers happily write less business when prices are soft (the underwriting cycle).
- What "underwriting" means here vs. on Wall Street — disambiguate_with ★G101 (see Part 1): same word, opposite job.
- Life vs. property-casualty in one contrast: how long the promises last (decades vs. a year), and what actually drives the profit (investment spread vs. underwriting result).
- One footnote from the dossier: when banks own insurers, regulators treat it harshly (Ramirez Ch. 11 — "double leverage"), which is why the giant bank-insurance conglomerates mostly unwound after 2008.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G101` Underwriting *(module: Investment Banking)* — “★G101 (the two-underwritings seam)” [INFERRED type: contrast / boundary, application]
- → `G69` Floating rate / Reference rate (SOFR) *(module: Private Credit)* — “★G69 (the float / floating near-miss)”
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “Z4.1 (why insurers, like banks, are valued on the equity side)”
- → `wealth-management.z1.1` What Is Wealth Management? *(module: Wealth Management)* — (no author note could be attributed to this link)

**Real-world layer (DOCUMENTED):** Buffett letters (float); Ramirez Ch. 11.

**Inline source citations (DERIVED from the text):** Ramirez Ch. 11

**Recorded gaps (DOCUMENTED):**

- `source` — insurance-source-depth — thin insurance coverage dossier-wide; drafted from standard material + Ramirez Ch. 11. Revisit on insurance-text acquisition.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise (zone_order)

#### `sector-financials.z2.3` — The Fee Machines: Capital Markets & Asset-Light Financials

- local ID `Z2.3` · tag `core`
- **Quick definition (DOCUMENTED):** The sector's third leg doesn't earn a spread at all — it earns fees: brokers and investment banks (deal and trading fees), asset and wealth managers (a cut of the money they manage), and exchanges and market infrastructure (a toll on every trade). These are capital-light businesses whose fortunes rise and fall on completely different things than a bank's.

**Explainer (DOCUMENTED):**

- The map and how each one earns: advisory and underwriting fees (★G101, ★G103), trading and prime brokerage (★G117), fees on assets under management (★G151, ★G180), and exchange/data tolls — each of which is a whole role module viewed here as one segment.
- The seam, stated in-node (Part 1's first callout): those modules teach the jobs; this node teaches the businesses as an industry. What actually moves them: fee compression as a slow tide against traditional asset managers (★G150 — Bogle's arithmetic), how much of a firm's revenue simply rides the market, deal-cycle swings for the advisory names, and the near-unbeatable network-effect moat of a dominant exchange.
- Why these decouple from banks: barely any balance sheet, no NIM, no loan-loss cycle in the earnings — but a strong pull from the market cycle. The "Financials" label hides three genuinely different businesses.
- Consumer finance in a paragraph: card and consumer-credit firms as hybrids — a spread business (Z1.1) with bank-like credit costs (Z3.2) but often funded outside the deposit system.
- Why the sub-industries matter to anyone comparing these firms: putting a bank and an exchange in the same bucket is a category error — a point that becomes an analyst's problem the moment they build a comparison (the door to Z4/ER).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G101` Underwriting *(module: Investment Banking)* — “★G101”
- → `G103` The underwriting spread / gross spread *(module: Investment Banking)* — “★G103”
- → `G117` Prime brokerage *(module: Hedge Funds)* — “★G117”
- → `G151` AUM-based fee economics & scale *(module: Asset Management)* — “★G151”
- → `G180` Wealth-management fee models *(module: Wealth Management)* — “★G180”
- → `G150` The cost/fee drag (Bogle's arithmetic) *(module: Asset Management)* — “★G150”
- → `investment-banking.z1.1` What Is Investment Banking? *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `asset-management.z1.1` What Is Asset Management? *(module: Asset Management)* — (no author note could be attributed to this link)
- → `wealth-management.z1.1` What Is Wealth Management? *(module: Wealth Management)* — (no author note could be attributed to this link)
- → `hedge-funds.z1.1` What Is a Hedge Fund? *(module: Hedge Funds)* — (no author note could be attributed to this link)
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “Z4.1.”

**Referenced by (DERIVED):** 2 node(s) — `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine; `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z2.2` Insurance: The Business That Gets Paid Before It Pays (zone_order)

### Zone 3 — What Drives the Firms

#### `sector-financials.z3.1` — How a Bank's Earnings Actually Work — and Where the Risk Hides

- local ID `Z3.1` · tag `global` · home of `G290` Provision for loan losses & the allowance (Z3.1)
- **Quick definition (DOCUMENTED):** A bank's profit-and-loss has its own shape: interest income minus interest cost (the margin), plus fees, minus running costs, minus one crucial line — the provision for loan losses, a management estimate of loans that will go bad — which is exactly where a bank's earnings become a judgment call rather than a fact.

**Explainer (DOCUMENTED):**

- The anatomy, walked through (Golin Ch. 4): net interest income, plus fee and trading income (the swingy part), minus operating costs, minus provisions, equals profit — and which of those lines are steady versus cyclical.
- ★G290, the line that matters most: the provision is this period's charge for loans expected to sour; the allowance is the reserve on the balance sheet it feeds; write-offs draw that reserve down. The same idea hides under five names (Golin's list) — worth naming once so it stops being confusing.
- Why this makes bank earnings managed earnings: the provision is a guess about the future, so under-reserving flatters today at tomorrow's expense — the single biggest "do I trust these numbers?" question in the sector.
- The dashboard, as a way to size up any bank: the margin (★G286), the efficiency ratio (costs vs. income — how tightly it's run), how much comes from fees, and how heavy the loan-loss charge is. Four dials that tell you most of the story.
- The ROE stack, tied back to Z1.2: return on equity = return on assets × leverage — so two banks with the same ROE but different leverage are not equally good businesses. (For someone going on to Z4, this is where valuation starts.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G286` Net interest margin (NIM) (Z1.1) — “★G286”
- → `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model — “Z1.2 (the leverage half)” [INFERRED type: causal]
- → `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good? — “Z3.2 (provisions meet the actual bad loans)”
- → `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets — “Z5.1 (retained profit as capital)”
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “Z4.1 (the door to valuing it).”

**Referenced by (DERIVED):** 2 node(s) — `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin; `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model

**Real-world layer (DOCUMENTED):** Golin Ch. 4.

**Inline source citations (DERIVED from the text):** Golin Ch. 4

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials (zone_order); `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model (connects_to_hint)

#### `sector-financials.z3.2` — Asset Quality: Are the Loans Actually Good?

- local ID `Z3.2` · tag `global` · home of `G291` Non-performing loans & asset quality (Z3.2)
- **Quick definition (DOCUMENTED):** Everything about a bank ultimately rests on whether its loans get paid back. The health of the loan book is read through non-performing loans — loans that have stopped paying as agreed — and whether the bank has set aside enough to cover them.

**Explainer (DOCUMENTED):**

- ★G291, from the ground up: the slide from healthy loan → past due → non-performing → written off (with some recovered along the way); and why the exact cut-offs vary by country, so like-for-like comparison takes care.
- The three numbers that tell the story: what share of loans are bad (the trouble that exists), how fast losses are being realized (the flow), and whether the reserve is big enough to cover the known trouble (coverage).
- The reflexive link to Z3.1: reserves should be built up ahead of the losses; when bad loans climb faster than the reserving does, the bank is quietly borrowing from its own cushion — a classic late-in-the-cycle warning sign.
- Loan mix as fate (back to Z2.1): consumer loans go bad fast and visibly; commercial and real-estate loans go bad slowly and in lumps — so concentration is the question before a downturn and coverage is the question during one.
- Why this is the whole game: since the bank's thin equity is the first thing wiped out if loans fail (Z1.2), the stated book value is only as real as the loan marks — which is the hinge into how these firms get valued (Z4).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G290` Provision for loan losses & the allowance (Z3.1) — “★G290 (the charge that feeds the reserve)” [INFERRED type: causal]
- → `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise — “Z2.1”
- → `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model — “Z1.2”
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “Z4.1”
- → `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “Z4.2”
- → `G255` The credit cycle (Z4.1) *(module: Macro & Economics)* — “★G255 (the credit cycle — where the losses come from).” [INFERRED type: causal]

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring; `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise; `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides; `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks

**Real-world layer (DOCUMENTED):** Golin Ch. 4.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — golin-ch7-not-extracted — Golin's dedicated asset-quality chapter (Ch. 7) isn't in the licensed extracts; built from Ch. 4's provisioning material plus standard classification conventions. Verify if Ch. 7 exported.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides (zone_order); `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model (connects_to_hint); `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise (connects_to_hint)

### Zone 4 — Going Deeper: Analyzing One

#### `sector-financials.z4.1` — Valuing a Financial: Why the Normal Toolkit Breaks

- local ID `Z4.1` · tag `core`
- **Quick definition (DOCUMENTED):** If you try to value a bank or insurer the way you'd value a normal company, the tools fall apart — because debt is the raw material, not a financing choice, so enterprise value and free cash flow stop meaning anything. Valuation is forced to the equity side: dividends, and price-to-book read against the returns that book earns.

**Explainer (DOCUMENTED):**

- The two breakages, plainly (Damodaran Ch. 14): (1) you can't separate a bank's operations from its financing — deposits and debt are the product — so enterprise value (★G25) and the EV↔equity bridge (★G95) are undefined; (2) there's no meaningful capex or working capital, so free cash flow (★G92) can't be computed — regulatory capital plays the role reinvestment plays elsewhere.
- What still works: value the equity directly — the dividend (plus buybacks) is the stream you can actually take out, and it's capped by the capital rules (Z5.1); and you use the cost of equity only, never a blended WACC (★G91, with the exception noted).
- The sector's signature chart: price-to-book against ROE — a bank worth more than its book equity is one earning good returns on that equity; price-to-tangible-book is the honesty-adjusted version. (The comps machinery itself is ★G27/★G88's — this node adds only the bank-specific twist.)
- The catch that ties it to Z3.2: a bank trading below book is either a bargain or the market's honest verdict that the loan marks are too optimistic — so the valuation question collapses back into the asset-quality question.
- Duplication guard (D4), honored: DCF, multiples, and comps process are not re-taught here — Equity Research (Z3.7–3.8) and ★G88/★G90/★G27 own them; this node adds only the bend. Insurers get book/embedded-value logic with the same equity-side constraint; asset managers are the exception where the ordinary toolkit mostly works (Z2.3).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z3.7` Valuation — The Toolkit, Reused *(module: Equity Research)* — (no author note could be attributed to this link)
- → `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple *(module: Equity Research)* — (no author note could be attributed to this link)
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — “★G25”
- → `G95` Equity Value ↔ Enterprise Value bridge *(module: Investment Banking)* — “★G95”
- → `G92` Unlevered Free Cash Flow (UFCF) *(module: Investment Banking)* — “★G92”
- → `G91` WACC (Weighted Average Cost of Capital) *(module: Investment Banking)* — “★G91”
- → `G27` Valuation multiples *(module: Private Equity)* — “★G27”
- → `G88` Comparable companies analysis ("comps") *(module: Investment Banking)* — “★G88”
- → `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets — “Z5.1”
- → `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good? — “Z3.2”
- → `real-estate.z5.3` NAV & the Public-Private Valuation Gap *(module: Real Estate)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 9 node(s) — `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels; `sector-financials.z1.1` How Banks Make Money: Intermediation & the Margin; `sector-financials.z2.2` Insurance: The Business That Gets Paid Before It Pays; `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials; `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides; `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good?; `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40

**Real-world layer (DOCUMENTED):** Damodaran, The Dark Side of Valuation, Ch. 14.

**Inline source citations (DERIVED from the text):** Damodaran Ch. 14

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good? (zone_order)

#### `sector-financials.z4.2` — The Credit Lens: Sizing Up a Bank as a Borrower

- local ID `Z4.2` · tag `core`
- **Quick definition (DOCUMENTED):** Judging whether a bank can repay its own debt is a different craft from judging a normal company: the usual corporate credit tools don't apply, so the analysis runs on capital, asset quality, and funding stability — plus the modern wrinkle that a bank's own debt now includes instruments designed to take losses in a crisis.

**Explainer (DOCUMENTED):**

- The Fixed Income handshake, completed: FI taught the corporate credit template and openly deferred the industry cases — this is that leg for the sector where the template breaks hardest.
- The negative seam first (Part 1's callout): the corporate workhorses — EBITDA-to-interest, leverage multiples (★G74, ★G29) — are undefined for a bank. What replaces them is the classic bank checklist: capital (★G287), asset quality (★G291), management, earnings (Z3.1), and liquidity/funding — captured by the old "CAMELS" shorthand.
- Funding as the bank-specific art: sticky insured deposits versus flighty wholesale money — two banks with equal capital but different funding are genuinely different credit risks (this is the run exposure, Z5.2).
- The capital stack a lender faces after 2008: senior vs. subordinated vs. the newer AT1/CoCo instruments built to convert to equity or get written off when a bank gets into trouble (Ramirez Ch. 6) — "bail-in" as the deliberate replacement for taxpayer "bail-out," and why a bank's junior debt is closer to equity risk than its name suggests (★G275/★G276/★G277 for the market's read; ★G278 CDS as the hedge and the signal).
- Why covenants barely feature (★G34 contrast): a bank's creditors lean on the regulator, not on loan covenants — the supervisor is the covenant package.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `G74` Coverage ratios *(module: Private Credit)* — “★G74/★G29 (the negative seam)” [INFERRED type: contrast / boundary]
- → `G29` Leverage *(module: Private Equity)* — “★G74/★G29 (the negative seam)” [INFERRED type: contrast / boundary]
- → `G287` Regulatory capital: CET1, RWAs & the Basel ratios (Z5.1) — “★G287”
- → `G291` Non-performing loans & asset quality (Z3.2) — “★G291”
- → `G275` Investment grade vs. high yield (the ratings divide) (Z4.3) *(module: Fixed Income)* — “★G275”
- → `G276` Credit ratings & the rating agencies (Z4.2) *(module: Fixed Income)* — “★G276”
- → `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) *(module: Fixed Income)* — “★G277”
- → `G278` The credit default swap (CDS) (Z4.7) *(module: Fixed Income)* — “★G278”
- → `G34` Covenant *(module: Private Equity)* — “★G34”
- → `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets — “Z5.1”
- → `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does — “Z5.2.”

**Referenced by (DERIVED):** 5 node(s) — `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond; `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good?; `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets; `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does; `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote

**Real-world layer (DOCUMENTED):** Ramirez Ch. 6; Fabozzi (via FI Z4.8).

**Inline source citations (DERIVED from the text):** Ramirez Ch. 6

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks (zone_order)

### Zone 5 — The Rules & the Fragility

#### `sector-financials.z5.1` — The Capital Rules: Basel, CET1 & Risk-Weighted Assets

- local ID `Z5.1` · tag `global` · home of `G287` Regulatory capital: CET1, RWAs & the Basel ratios (Z5.1)
- **Quick definition (DOCUMENTED):** Because banks are fragile and backed by the public, they're required to hold a minimum cushion of equity — set by the international Basel rules as a percentage of risk-weighted assets. The hardest, most loss-absorbing layer is CET1 — common equity, at least 4.5% of risk-weighted assets plus buffers — topped up by weaker layers and policed by stress tests.

**Explainer (DOCUMENTED):**

- Why regulate this at all (Golin Ch. 9 → Admati): left alone, a subsidized, run-prone industry will hold too little cushion — so capital rules are the system's shock absorber.
- ★G287, assembled: the three layers (CET1 = common equity and retained earnings, minus deductions like goodwill and deferred-tax assets; AT1 = perpetual convertibles/CoCos; Tier 2 = subordinated debt); risk-weighted assets as the denominator — assets scaled by how risky they are, the cleverest and most game-able idea in the whole framework; and the headline: CET1 has to clear 4.5% plus buffers, which in practice binds the big banks around 10–13%.
- The three pillars in one pass (Ramirez): minimum requirements, supervisory review, public disclosure — and where the U.S. stress tests (CCAR/DFAST) fit as often the real binding constraint for large banks, tighter than the ratio itself.
- The critique to hold alongside the rules (Admati): risk-weights invite gaming, which is exactly why a plain leverage ratio (equity over total assets, unweighted) exists as a backstop — Basel III as an improvement, not a cure.
- Why this matters even if you never analyze a bank: it's why banks can only pay out dividends and buybacks their capital position permits — the rules quietly govern what shareholders get (the hinge to Z4.1).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model — “Z1.2 (capital's five meanings, regulatory one selected)”
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “Z4.1”
- → `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “Z4.2”
- → `G279` Securitization (Z3.10) *(module: Fixed Income)* — “★G279 (securitization's original capital-arbitrage role)”
- → `macro-economics.z1.1` What Macroeconomics Is *(module: Macro & Economics)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 5 node(s) — `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model; `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides; `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks; `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower; `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does

**Real-world layer (DOCUMENTED):** Golin Ch. 9; Ramirez; Admati & Hellwig.

**Inline source citations (DERIVED from the text):** Golin Ch. 9

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower (zone_order); `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model (connects_to_hint); `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks (connects_to_hint)

#### `sector-financials.z5.2` — Runs, Panics & the Cycle: Why Finance Fails the Way It Does

- local ID `Z5.2` · tag `global` · home of `G292` The bank run & deposit insurance (Z5.2)
- **Quick definition (DOCUMENTED):** A bank that funds itself with money people can demand back at any moment, while holding loans it can't quickly sell, is fragile by construction — and the bank run is the result: a self-fulfilling stampede for the exits. Deposit insurance is the cure, moral hazard is the cure's side effect, and too big to fail is the part no one has fully solved.

**Explainer (DOCUMENTED):**

- ★G292, mechanically: because a bank turns short-term deposits into long-term loans, no bank — even a healthy one — can survive everyone withdrawing at once; runs feed on themselves (the It's a Wonderful Life logic); and why a liquidity panic and genuine insolvency blur together in the moment.
- Deposit insurance as the circuit-breaker (FDIC, $250k): why it stops runs, and what it costs — insured depositors stop watching risk, so regulators and capital rules (Z5.1) have to watch instead; the post-2008 liquidity rules (LCR, NSFR) as the admission that capital alone doesn't stop a run.
- Too big to fail: the implicit government backstop, the cheaper funding it hands the giants, and the surcharges and resolution/bail-in regimes (Z4.2) built to defuse it — with Admati's skepticism as the honest counterweight.
- The sector and the economic cycle: bank losses cluster (★G255 — the credit cycle); banks lend freely at the top and slam the brakes at the bottom, amplifying downturns (★G238) — which is why financials are both the transmitter and the casualty of most crises (★G263's crisis canon lives in Macro; this node explains the sector's role in it).
- The takeaway that ties the module together: markets permanently discount this fragility (that persistent below-book valuation), so any investment case in the sector is a joint bet on management, where we are in the cycle, and the rules holding.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G255` The credit cycle (Z4.1) *(module: Macro & Economics)* — “★G255”
- → `G238` Recession & depression (Z1.7) *(module: Macro & Economics)* — “★G238”
- → `G263` Financial crises (the taxonomy & contagion) (Z5.6) *(module: Macro & Economics)* — “★G263”
- → `G244` The central bank & the Federal Reserve (Z2.2) *(module: Macro & Economics)* — “★G244 (the Fed as lender of last resort)”
- → `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model — “Z1.2 (the leverage that makes runs lethal)” [INFERRED type: causal]
- → `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets — “Z5.1”
- → `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “Z4.2”
- → `macro-economics.z5.9` The Historical Episodes (the Crisis Canon) *(module: Macro & Economics)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 3 node(s) — `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model; `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower; `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins

**Real-world layer (DOCUMENTED):** Admati & Hellwig.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets (zone_order); `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model (connects_to_hint); `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower (connects_to_hint)
