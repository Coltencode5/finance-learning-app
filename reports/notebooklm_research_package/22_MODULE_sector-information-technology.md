# Module: Information Technology (Sector) (`sector-information-technology`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Information Technology (Sector)** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 11 nodes.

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
| Build order | 13 of 15 |
| Status / visibility | mapped / active |
| Zones | Z1 Code Eats the World → Z2 Three Businesses, One Ticker Prefix → Z3 Networks, Lock-In & the Scoreboard → Z4 Going Deeper: Analyzing One → Z5 Gravity, Regulators & the Next Wave |
| Zone nodes | 11 |
| Shared concepts homed here | 11 (G293–G303) |
| Explainer bullets | 55 |
| Nodes with a real-world layer | 11/11 |
| Nodes citing a source inline | 3/11 |
| Nodes with recorded gaps | 2/11 |
| Original node map | none |
| Research dossier | `research_dossiers/sector-information-technology/` |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `sector-information-technology.z1.1` — **What the Tech Sector Sells: Code, Chips & the People In Between**:

> "Information Technology" is the market's biggest sector and its most misunderstood label: it isn't one business but a stack of three — semiconductors (the physical substrate), software (the products built on it), and IT services (the people who make it all work inside other companies) — bound together by one shared fact: what they sell gets more valuable, not used up, as more of the world runs on it.

### 2.2 Original design record — DOCUMENTED (dossier handoff note)

This sector module has no frozen node map; its design record is the dossier handoff note `research_dossiers/sector-information-technology/Handoff_Note.md`, reproduced verbatim.

##### 1. Module configuration
- **Title:** Information Technology (Sector)
- **Slug:** sector-information-technology
- **Kind:** sector-layer1
- **Expected build_order:** 13
- **Expected global start:** G293

##### 2. Sources processed
- **The Business of Platforms** (primary) — partial (OceanofPDF copy: Contents page detected but dot-leader page numbers absent; chapter headings reconstructed from inline text; figure/table caption lines mixed into heading map; page references approximate.)
- **Subscribed** (primary) — partial (OceanofPDF copy: no dot-leader TOC; chapter titles split across lines (e.g. 'CHAPTER 1' / 'THE END OF AN ERA'); front-matter headings duplicated; page references approximate.)
- **Chip War** (primary) — partial (OceanofPDF copy: chapter numbers extracted without chapter titles on same line; promotional 'CLICK HERE TO SIGN UP' debris in heading map; no reliable dot-leader TOC; page references approximate.)
- **Investment Valuation (University Edition)** (primary) — partial (OceanofPDF copy: Contents label detected but chapter list uses inline headings without dot leaders; very large page count increases offset-based page-reference uncertainty for concept locations.)
- **Platform Revolution** (secondary) — partial (OceanofPDF copy: cover/title-page text captured as headings; chapter takeaways and section labels duplicated; no dot-leader TOC; page references approximate.)
- **Lean Analytics** (secondary) — partial (OceanofPDF copy: spaced-letter chapter labels (e.g. 'C H A P T E R 1'); duplicate part/chapter headings from layout reflow; ISBN lines in heading map; no dot-leader TOC; page references approximate.)
- **Accenture plc Form 10-K (FY2025)** (add-on) — clean
- **Palo Alto Networks Form 10-K (FY2025)** (add-on) — clean
- **ServiceNow Form 10-K (FY2025)** (add-on) — clean
- **CrowdStrike Holdings Form 10-K (FY2025)** (add-on) — clean
- **The Software Paradox** (secondary) — not provided (file not in user-supplied folder)
- **Apple Inc. Form 10-K** (add-on) — not provided (file not in user-supplied folder)

##### 3. Sources needing human attention
- The Business of Platforms: partial — OceanofPDF copy: Contents page detected but dot-leader page numbers absent; chapter headings reconstructed from inline text; figure/table caption lines mixed into heading map; page references approximate.
- Subscribed: partial — OceanofPDF copy: no dot-leader TOC; chapter titles split across lines (e.g. 'CHAPTER 1' / 'THE END OF AN ERA'); front-matter headings duplicated; page references approximate.
- Chip War: partial — OceanofPDF copy: chapter numbers extracted without chapter titles on same line; promotional 'CLICK HERE TO SIGN UP' debris in heading map; no reliable dot-leader TOC; page references approximate.
- Investment Valuation (University Edition): partial — OceanofPDF copy: Contents label detected but chapter list uses inline headings without dot leaders; very large page count increases offset-based page-reference uncertainty for concept locations.
- Platform Revolution: partial — OceanofPDF copy: cover/title-page text captured as headings; chapter takeaways and section labels duplicated; no dot-leader TOC; page references approximate.
- Lean Analytics: partial — OceanofPDF copy: spaced-letter chapter labels (e.g. 'C H A P T E R 1'); duplicate part/chapter headings from layout reflow; ISBN lines in heading map; no dot-leader TOC; page references approximate.
- The Software Paradox: not provided — file not in user-supplied folder
- Apple Inc. Form 10-K: not provided — file not in user-supplied folder

##### 4. Dossier files
- `Source_Manifest.md` — per-source metadata, extraction status, heading-level coverage
- `TOC_Index.md` — detected or reconstructed tables of contents / chapter maps
- `Chapter_Summaries.md` — chapter/section entries with named topics and nearby source text
- `Concept_Inventory.csv` — mechanical term inventory with corpus string matches only
- `Handoff_Note.md` — this file
- `raw_extractions/` — plain-text dumps (truncated) for architect reference

##### 5. Concept inventory row count
72

##### 6. Repo-state facts (read-only inspection)
- Active modules: 12
- Draft modules: 0
- Global count/range: 292 (G1–G292)
- Next available global ID: G293
- Module kinds in use: asset-class, core-concept, role, sector-layer1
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
| sector-financials | sector-layer1 | 12 |

##### 6b. Configuration notes recorded (factual flags only — not resolved)
- Tier B / light source-grounding sector per extraction config — dossier supports architecture session, not a comprehensive tech industry textbook.
- Compact module target per ADR-003 rule 6: 8–14 nodes (architect session decides final count).
- Corpus overlap zones flagged for name-matching in `Concept_Inventory.csv` (no reuse/new-global judgment made): equity-research (sector analysis, valuation, multiples); fixed-income (credit spreads, capital structure); macro-economics (rates, inflation, business cycles, AI capex if source-grounded); venture-capital (burn, PMF, scaling); private-equity (buyouts, recurring revenue, leverage); asset-management (benchmark/exposure lens); investment-banking (M&A, issuance, capital markets).
- Known disambiguation/name-match risks flagged in config, not resolved: platform vs SaaS; software vs IT services; software vs semiconductors; semiconductors vs hardware/devices; ARR vs revenue; gross retention vs NRR; churn variants; gross margin vs contribution margin; usage-based vs seat-based pricing; capex-light software vs capex-heavy fabs; valuation multiple vs intrinsic value; AI hype vs durable economics.
- **The Software Paradox** (Stephen O'Grady) was in the secondary source list but was **not provided** in the user folder.
- **Apple Inc. Form 10-K** was in the expected add-on list but was **not provided** in the user folder.

##### 6c. Coverage_Limits
Mechanical hit/source coverage observations (not architecture judgments):

- **IT services:** covered by Accenture plc Form 10-K (FY2025) (49 hits), Palo Alto Networks Form 10-K (FY2025) (13 hits), ServiceNow Form 10-K (FY2025) (41 hits), CrowdStrike Holdings Form 10-K (FY2025) (66 hits); prior book-source mechanical hits: 64.
- **systems integration:** covered by Accenture plc Form 10-K (FY2025) (3 hits), Palo Alto Networks Form 10-K (FY2025) (1 hits), ServiceNow Form 10-K (FY2025) (5 hits), CrowdStrike Holdings Form 10-K (FY2025) (1 hits); prior book-source mechanical hits: 3.
- **managed services / outsourcing:** covered by Accenture plc Form 10-K (FY2025) (46 hits), ServiceNow Form 10-K (FY2025) (4 hits), CrowdStrike Holdings Form 10-K (FY2025) (3 hits); prior book-source mechanical hits: 21.
- **cybersecurity:** covered by Accenture plc Form 10-K (FY2025) (30 hits), Palo Alto Networks Form 10-K (FY2025) (129 hits), ServiceNow Form 10-K (FY2025) (39 hits), CrowdStrike Holdings Form 10-K (FY2025) (141 hits); prior book-source mechanical hits: 11.
- **enterprise software:** covered by Palo Alto Networks Form 10-K (FY2025) (2 hits), ServiceNow Form 10-K (FY2025) (8 hits), CrowdStrike Holdings Form 10-K (FY2025) (13 hits); prior book-source mechanical hits: 17.
- **hardware/devices:** Apple 10-K not in folder; incidental mentions in Accenture plc Form 10-K (FY2025) (9 incidental hits), Palo Alto Networks Form 10-K (FY2025) (61 incidental hits), ServiceNow Form 10-K (FY2025) (8 incidental hits), CrowdStrike Holdings Form 10-K (FY2025) (8 incidental hits); prior book-source mechanical hits: 377.
- **cloud infrastructure:** covered by Palo Alto Networks Form 10-K (FY2025) (14 hits), ServiceNow Form 10-K (FY2025) (24 hits), CrowdStrike Holdings Form 10-K (FY2025) (52 hits); prior book-source mechanical hits: 66.
- **semiconductors:** covered by Accenture plc Form 10-K (FY2025) (1 hits), CrowdStrike Holdings Form 10-K (FY2025) (2 hits); prior book-source mechanical hits: 1135.
- **SaaS/subscription:** covered by Palo Alto Networks Form 10-K (FY2025) (29 hits), ServiceNow Form 10-K (FY2025) (32 hits), CrowdStrike Holdings Form 10-K (FY2025) (59 hits); prior book-source mechanical hits: 250.
- **platform/ecosystem economics:** covered by CrowdStrike Holdings Form 10-K (FY2025) (3 hits); prior book-source mechanical hits: 616.
- **AI infrastructure:** covered by Accenture plc Form 10-K (FY2025) (81 hits), Palo Alto Networks Form 10-K (FY2025) (119 hits), ServiceNow Form 10-K (FY2025) (162 hits), CrowdStrike Holdings Form 10-K (FY2025) (131 hits); prior book-source mechanical hits: 210.

##### 6d. Cleanup pass (2026-07-07)
- Concept inventory audited: removed index/OCR false positives and snippet fragments; rewrote definitions as short paraphrases.
- Chapter_Summaries.md compacted; long copyrighted excerpts removed.
- Local Windows file paths replaced with neutral filenames in committed dossier files.
- Investment Valuation chapter list retained (clean inline headings from extraction).
- Source_Manifest.md partial-book "main areas covered" lists curated — split chapter labels merged, figure/caption/OCR debris removed; 10-K lists standardized to core Items.

##### 7. Architecture deferral
No architecture decisions, zone spines, global-reuse calls, or disambiguation judgments have been made. All of that is deferred to the architecture session.

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`sector-layer1` module: a compact sector depth layer (about 11–14 nodes) attached to the rest of the graph by edges, notably from Equity Research Z2.3 (ADR-003; `docs/SECTOR_LAYER_DESIGN.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — Code Eats the World** (front door `Z1.1`, 2 nodes): `Z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `Z1.2` The Economics That Make Tech Different: Zero Marginal Cost
- **Zone 2 — Three Businesses, One Ticker Prefix** (front door `Z2.1`, 3 nodes): `Z2.1` Software: From Licenses to Subscriptions; `Z2.2` Semiconductors: The $20 Billion Factory Under Everything; `Z2.3` IT Services: Selling Hours, Not Software
- **Zone 3 — Networks, Lock-In & the Scoreboard** (front door `Z3.1`, 2 nodes): `Z3.1` Platform Economics: Network Effects & Winner-Take-Most; `Z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base
- **Zone 4 — Going Deeper: Analyzing One** (front door `Z4.1`, 2 nodes): `Z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40; `Z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote
- **Zone 5 — Gravity, Regulators & the Next Wave** (front door `Z5.1`, 2 nodes): `Z5.1` Gravity & Antitrust: When Winner-Take-Most Wins; `Z5.2` The AI Buildout: The Sector's Own Supercycle

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Asset Management: 10 link(s) — `G137` Passive vs. active investing; `G138` The index fund; `asset-management.z2.6` Growth Investing; `asset-management.z2.7` Quality Investing; `asset-management.z3.3` Security Selection — The Active Thesis; `asset-management.z5.1` The Asset Manager as a Business
- Equity Research: 9 link(s) — `G183` The earnings model; `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `equity-research.z3.7` Valuation — The Toolkit, Reused; `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple; `equity-research.z5.7` Where Equity Research Is Heading; `G184` The estimate & the consensus
- Private Equity: 6 link(s) — `G27` Valuation multiples; `G28` Due diligence; `G29` Leverage; `G34` Covenant; `G42` Dilution; `G53` IPO (as exit)
- Venture Capital: 6 link(s) — `G215` Crossover & growth-stage investing; `venture-capital.z2.8` The Sector & Thesis Lens; `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction; `G201` The power law; `G216` The venture platform & the partnership
- Fixed Income: 5 link(s) — `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond; `G274` Corporate bonds (Z3.7); `G275` Investment grade vs. high yield (the ratings divide) (Z4.3); `G276` Credit ratings & the rating agencies (Z4.2); `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- Macro & Economics: 5 link(s) — `macro-economics.z1.12` Long-Run Growth & Productivity; `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts); `macro-economics.z5.5` Reserve Currencies & the Dollar System; `G237` The business cycle (Z1.6); `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7)
- Hedge Funds: 4 link(s) — `G127` Market cycles & the pendulum; `G132` Multi-strategy / the platform (pod) model
- Investment Banking: 4 link(s) — `G88` Comparable companies analysis ("comps"); `G90` Discounted Cash Flow (DCF); `G92` Unlevered Free Cash Flow (UFCF); `G102` The IPO (issuer/process view)
- Financials (Sector): 4 link(s) — `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials; `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks; `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower; `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does
- Real Estate: 3 link(s) — `real-estate.z2.3` Branch: Alternative & Specialty Sectors; `real-estate.z2.1` The Property Sectors
- Private Credit: 2 link(s) — `G67` Fund leverage & asset coverage; `G74` Coverage ratios
- Consumer Discretionary (Sector): 1 link(s) — `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics
- Energy (Sector): 1 link(s) — `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Consumer Discretionary (Sector): 13 link(s) — `G298` Network effects (Z3.1); `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `G297` The multi-sided platform (Z3.1); `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40
- Energy (Sector): 5 link(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40; `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle; `G293` Zero marginal cost & the economics of software (Z1.2)
- Equity Research: 1 link(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between
- Fixed Income: 1 link(s) — `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote
- Real Estate: 1 link(s) — `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle

**Not linked in either direction:** Wealth Management.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G67` Fund leverage & asset coverage ↔ `G294` SaaS & the subscription model (Z2.1); `G132` Multi-strategy / the platform (pod) model ↔ `G297` The multi-sided platform (Z3.1); `G216` The venture platform & the partnership ↔ `G297` The multi-sided platform (Z3.1)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G293 | Zero marginal cost & the economics of software (Z1.2) | Serving one more software customer costs ~nothing, so costs land upfront (R&D, S&M) and margins explode at scale — the property behind everything strange about this sector. | sector-information-technology.z1.2 | 2 |
| G294 | SaaS & the subscription model (Z2.1) | Software rented as a cloud-delivered service instead of sold as a license — converting the customer's capex into opex and the vendor's revenue from lumpy into recurring. | sector-information-technology.z2.1 | 1 |
| G295 | Cloud computing & the hyperscalers (Z2.1) | Computing sold as a utility — IaaS/PaaS/SaaS — from the handful of firms (AWS, Azure, Google Cloud) whose rented data centers now run most of the digital economy. | sector-information-technology.z2.1 | 1 |
| G296 | The fabless/foundry split & the semiconductor value chain (Z2.2) | Chip design (fabless — Nvidia) separated from chip making (foundries — TSMC), with equipment monopolies (ASML) beneath — the most concentrated manufacturing chain on earth. | sector-information-technology.z2.2 | 0 |
| G297 | The multi-sided platform (Z3.1) | A business whose product is the connection between user groups (developers↔users, merchants↔shoppers) — the economic sense of "platform," distinct from ★G132/★G216. | sector-information-technology.z3.1 | 1 |
| G298 | Network effects (Z3.1) | Value that grows with each additional participant — the force that makes tech markets tip and the microeconomic engine behind VC's power law (★G201). | sector-information-technology.z3.1 | 1 |
| G299 | Switching costs & lock-in (Z3.1) | What leaving would cost the customer — money, risk, retraining, data — the mechanism that converts a win into durable pricing power, and the source of NRR > 100%. | sector-information-technology.z3.1 | 0 |
| G300 | ARR (annual recurring revenue) (Z3.2) | The annualized value of active subscriptions — the size of the recurring base a subscription business owns; a run-rate, deliberately distinct from GAAP revenue. | sector-information-technology.z3.2 | 0 |
| G301 | NRR (net revenue retention) (Z3.2) | What last year's customers spend this year — expansion netted against churn; above 100% means the installed base compounds by itself. | sector-information-technology.z3.2 | 0 |
| G302 | The Rule of 40 (Z4.1) | Revenue growth % + margin % ≥ 40 — the sector's one-number price on the growth-vs-margin trade; a screen and a language, not a valuation. | sector-information-technology.z4.1 | 0 |
| G303 | Stock-based compensation (SBC) (Z4.2) | Pay in shares: a real expense, non-cash, added back to "adjusted" numbers and settled through dilution (★G42) — the sector's signature accounting adjustment. | sector-information-technology.z4.2 | 0 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 Code Eats the World | 2 | 100% | 0% | 50% | 50% | 100% | 100% | 50% | 50% |
| Zone 2 Three Businesses, One Ticker Prefix | 3 | 100% | 33% | 33% | 67% | 100% | 100% | 67% | 33% |
| Zone 3 Networks, Lock-In & the Scoreboard | 2 | 100% | 50% | 50% | 100% | 100% | 100% | 100% | 50% |
| Zone 4 Going Deeper: Analyzing One | 2 | 100% | 50% | 100% | 100% | 0% | 100% | 100% | 100% |
| Zone 5 Gravity, Regulators & the Next Wave | 2 | 50% | 50% | 50% | 50% | 0% | 100% | 100% | 100% |
| **Module** | 11 | 91% | 36% | 55% | 73% | 64% | 100% | 82% | 64% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- **Cusumano:** `Z3.1` (Cusumano Ch. 1); `Z3.1` (Cusumano Ch. 2); `Z5.1` (Cusumano Ch. 6)
- **Damodaran:** `Z4.1` (Damodaran Ch. 17–20)

**Nodes with no inline attribution (MISSING):** 8/11: Z1.1, Z1.2, Z2.1, Z2.2, Z2.3, Z3.2, Z4.2, Z5.2.

**Dossier sources (DERIVED coverage class from dossier evidence; see `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`):**

| Source | Author | Type | Coverage | Evidence |
|---|---|---|---|---|
| Accenture plc Form 10-K (FY2025) | Accenture plc | Form 10-K / annual report | deep | Evidence score 5: extraction status ['clean'], 21 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| Apple Inc. Form 10-K | Apple Inc. | Form 10-K / annual report | metadata_only | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |
| Chip War | Chris Miller | narrative / industry history | deep | Evidence score 4: extraction status ['partial'], 17 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| CrowdStrike Holdings Form 10-K (FY2025) | CrowdStrike Holdings, Inc. | Form 10-K / annual report | deep | Evidence score 5: extraction status ['clean'], 38 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Investment Valuation (University Edition) | Aswath Damodaran | book | deep | Evidence score 6: extraction status ['partial'], 18 concept-inventory row(s) citing this source, 9 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Lean Analytics | Alistair Croll and Benjamin Yoskovitz | practitioner guide | deep | Evidence score 4: extraction status ['partial'], 17 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Palo Alto Networks Form 10-K (FY2025) | Palo Alto Networks, Inc. | Form 10-K / annual report | deep | Evidence score 5: extraction status ['clean'], 40 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Platform Revolution | Geoffrey G. Parker, Marshall W. Van Alstyne, and Sangeet Paul Choudary | textbook / practitioner guide | partial | Evidence score 3: extraction status ['partial'], 19 concept-inventory row(s), 2 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| ServiceNow Form 10-K (FY2025) | ServiceNow, Inc. | Form 10-K / annual report | deep | Evidence score 5: extraction status ['clean'], 29 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Subscribed | Tien Tzuo and Gabe Weisert | practitioner guide | deep | Evidence score 4: extraction status ['partial'], 21 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| The Business of Platforms | Michael A. Cusumano, Annabelle Gawer, and David B. Yoffie | textbook / practitioner guide | deep | Evidence score 4: extraction status ['partial'], 13 concept-inventory row(s) citing this source, 7 chapter/section heading(s) recovered, no dedicated extract file. |
| The Software Paradox | Stephen O'Grady | practitioner guide | metadata_only | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |

## 8. Known limitations and gaps — DOCUMENTED

- `Z2.2` Semiconductors: The $20 Billion Factory Under Everything — `source`: software-paradox-absent — Apple's FY2025 10-K now grounds devices/OEM economics (Products vs. Services mix, margin split, ecosystem attach). *The Software Paradox* was configured but never supplied; revisit if a dedicated software-economics text is acquired. Severity: low. (needed source: The Software Paradox (or equivalent software-economics text))
- `Z5.2` The AI Buildout: The Sector's Own Supercycle — `recency`: ai-cycle-recency — Tier B, fast-moving subject: grounded in Cusumano Ch. 7's direction, Chip War's later chapters, and the four FY2025 10-Ks' AI disclosures, but the cycle's current state moves quarterly and any supercycle-vs-overbuild verdict is deliberately not taught. Mirrors the standing recency flags on the corpus's other AI nodes (ER z2.6/z5.7, VC z2.8, RE z2.3). Revisit each authoring-depth pass. Severity: medium.

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 2 Architecture (36%) and 3 Mechanics (55%). Which nodes most need that content, and which sources supply it?
2. 8 of 11 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Asset Management, Equity Research, Private Equity. It has no links with: Wealth Management. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 2 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/sector-information-technology/zones/`.

### Zone 1 — Code Eats the World

#### `sector-information-technology.z1.1` — What the Tech Sector Sells: Code, Chips & the People In Between

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** "Information Technology" is the market's biggest sector and its most misunderstood label: it isn't one business but a stack of three — semiconductors (the physical substrate), software (the products built on it), and IT services (the people who make it all work inside other companies) — bound together by one shared fact: what they sell gets more valuable, not used up, as more of the world runs on it.

**Explainer (DOCUMENTED):**

- The stack, walked bottom-up: chips (the manufactured physics — Nvidia, TSMC, ASML) → cloud infrastructure (the rented computers) → software (the products — Microsoft, ServiceNow, CrowdStrike) → IT services (the implementers — Accenture). Each layer is a customer of the one below, which is why demand ripples through the whole sector at once (the AI wave, Z5.2, is the current exhibit).
- Why this sector is a third of your index fund: software's economics (Z1.2) let winners grow to sizes no industrial company ever reached, and passive ownership (★G137/★G138) mechanically concentrates everyone's savings in them — the sector's sheer index weight is itself a defining fact (picked up in Z5.1).
- The label's honest borders: GICS puts Apple and Microsoft in "IT" but Google and Meta in Communication Services and Amazon in Consumer Discretionary — the sector boundary is administrative, not economic. This module teaches the economics (platforms, subscriptions, chips), which travel across those borders; the ticker-sorting is a classification detail.
- Where these companies come from: this is the only sector with a dedicated feeder industry — venture capital. The pipeline runs founder → rounds → crossover (★G215) → IPO (★G53/★G102) → constituent of this sector, which is why VC's vocabulary keeps reappearing here at industrial scale.
- The door onward: this is the sector framework Equity Research's Z2.3 points to — its software worked contrast (net revenue retention, bookings, the growth-vs-margin trade) is taught in full in Z3.2 and Z4. Someone who wants to analyze a tech company starts from exactly this understanding of what the sector sells.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — “Z2.1–Z2.3”
- → `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost — “Z1.2”
- → `sector-information-technology.z2.1` Software: From Licenses to Subscriptions — “Z2.1–Z2.3”
- → `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything — (no author note could be attributed to this link)
- → `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software — “Z2.1–Z2.3”
- → `G215` Crossover & growth-stage investing *(module: Venture Capital)* — “★G215/★G53/★G102 (the VC pipeline)”
- → `G53` IPO (as exit) *(module: Private Equity)* — “★G215/★G53/★G102 (the VC pipeline)”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★G215/★G53/★G102 (the VC pipeline)”
- → `G137` Passive vs. active investing *(module: Asset Management)* — “★G137/★G138 (why everyone owns it)”
- → `G138` The index fund *(module: Asset Management)* — “★G137/★G138 (why everyone owns it)”
- → `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins — “Z5.1”
- → `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics *(module: Consumer Discretionary (Sector))* — “Z2.1–Z2.3”

**Referenced by (DERIVED):** 5 node(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics; `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road; `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle

**Real-world layer (DOCUMENTED):** GICS IT classification; ER Z2.3 software contrast.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `sector-information-technology.z1.2` — The Economics That Make Tech Different: Zero Marginal Cost

- local ID `Z1.2` · tag `global` · home of `G293` Zero marginal cost & the economics of software (Z1.2)
- **Quick definition (DOCUMENTED):** Almost everything strange about this sector traces to one property: once software exists, serving one more customer costs almost nothing (★G293). The costs all come first — engineers, sales, data centers — so a software business runs high gross margins, loses money while small, and prints money at scale. Scale isn't just an advantage here; it's the business model.

**Explainer (DOCUMENTED):**

- The core idea, told plainly: a factory must build every additional car; a software company copies a file. Cost of goods for software is a sliver (hosting, support) — gross margins of 70–90% versus 20–40% for most of the economy (the dossier's clean 10-Ks show it live: subscription gross margins near 80%).
- Where the money actually goes: since making copies is free, the spending shifts to creating (R&D) and distributing (sales & marketing) — big, upfront, fixed-ish costs. Which produces the sector's signature income statement: enormous gross profit, thin or negative operating profit while growing — because today's S&M is buying next year's revenue (the accounting consequence lands in Z4.1).
- Operating leverage, the payoff: once revenue clears the fixed-cost base, each new dollar is nearly pure profit — the same math that makes asset managers scale businesses (AM z5.1's AUM economics), turned up to maximum. This is why growth is the sector's obsession: the prize for winning is structurally bigger here than anywhere else.
- The honest boundary — this is a software fact, not a sector fact: semiconductor fabs are the opposite (a leading-edge fab costs ~$20B before the first chip ships — Z2.2's world), and IT services scale one billable human at a time (Z2.3). The "capex-light vs. capex-heavy" split runs through the middle of this sector, not around it.
- Where this is heading: costless copies + upfront costs + scale rewards = markets that tip toward one or two winners. The mechanisms that do the tipping — network effects and switching costs — are Z3.1's subject; the political consequences are Z5.1's.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G296` The fabless/foundry split & the semiconductor value chain (Z2.2) — “★G296 (the capex-heavy other half)”
- → `sector-information-technology.z2.1` Software: From Licenses to Subscriptions — “Z2.1–Z2.3 (the three cost structures)” [INFERRED type: mechanism]
- → `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything — (no author note could be attributed to this link)
- → `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software — “Z2.1–Z2.3 (the three cost structures)” [INFERRED type: mechanism]
- → `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most — “Z3.1 (what tips the markets)”
- → `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “Z4.1 (the valuation consequence)”
- → `asset-management.z5.1` The Asset Manager as a Business *(module: Asset Management)* — (no author note could be attributed to this link)
- → `real-estate.z2.1` The Property Sectors *(module: Real Estate)* — “Z2.1–Z2.3 (the three cost structures)” [INFERRED type: mechanism]

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win; `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset; `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most

**Real-world layer (DOCUMENTED):** Tzuo; dossier 10-K subscription gross margins.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between (zone_order)

### Zone 2 — Three Businesses, One Ticker Prefix

#### `sector-information-technology.z2.1` — Software: From Licenses to Subscriptions

- local ID `Z2.1` · tag `global` · home of `G294` SaaS & the subscription model (Z2.1) · also hosts `G295`
- **Quick definition (DOCUMENTED):** Software's defining event of the last twenty years is a change in how it's sold: from a license you buy once and install, to SaaS (★G294) — software that lives in the cloud (★G295) and is rented by subscription. The product is the same idea; the business it creates is almost unrecognizably better.

**Explainer (DOCUMENTED):**

- The old model, so the new one makes sense: perpetual licenses meant lumpy, one-shot sales (win the deal, book the revenue, start over), an installed base running old versions, and a maintenance fee as the only recurring piece.
- ★G294 SaaS, assembled (Tzuo's arc): the vendor hosts the software and sells access — which converts the customer's big capex decision into a monthly opex line, keeps everyone on the current version, and converts the vendor's revenue from lumpy to recurring. The famous transition cost: a company switching models watches reported revenue dip before it compounds (Adobe's leap; Tzuo's "swallow the fish" curve) — the market has learned to reward the dip.
- ★G295 the cloud, explained: the actual computers moved too — from the customer's server room to rented capacity at the hyperscalers (AWS, Microsoft Azure, Google Cloud), the handful of firms operating computing as a utility. The layer cake worth knowing once: IaaS (raw computing) → PaaS (development platforms) → SaaS (finished applications). One honest note: the hyperscalers' parent companies straddle GICS borders (Z1.1) — "the cloud" is an economic structure, not a ticker list.
- The sub-industries inside software, sketched with the dossier's live exhibits: enterprise applications (ServiceNow — workflow software sold department by department), cybersecurity (Palo Alto, CrowdStrike — a permanent arms race, hence permanent demand; PANW's 10-K shows the hybrid reality: hardware "product revenue" still sold alongside the subscriptions), and consumer/OS software. Pricing variants inside the model — usage-based, freemium, seat-based (Tzuo) — are flavors of ★G294, not separate models.
- Why the shift matters beyond convenience: subscriptions turn the customer relationship itself into the asset — which is why the whole measurement system changes (ARR/NRR, Z3.2), why retention becomes the moat's report card (★G299 → Z3.1), and why the fund-finance reader must drop the other meaning of "subscription" at the door (★G67).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G293` Zero marginal cost & the economics of software (Z1.2) — “★G293”
- → `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base — “Z3.2”
- → `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most — “Z3.1”
- → `G67` Fund leverage & asset coverage *(module: Private Credit)* — “★G67 (disambiguate — the two subscriptions)” [INFERRED type: contrast / boundary]
- → `real-estate.z2.3` Branch: Alternative & Specialty Sectors *(module: Real Estate)* — (no author note could be attributed to this link)
- → `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle — “Z5.2.”

**Referenced by (DERIVED):** 5 node(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software; `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most; `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base

**Real-world layer (DOCUMENTED):** Tzuo, Subscribed; PANW/ServiceNow/CrowdStrike 10-Ks.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost (zone_order)

#### `sector-information-technology.z2.2` — Semiconductors: The $20 Billion Factory Under Everything

- local ID `Z2.2` · tag `global` · home of `G296` The fabless/foundry split & the semiconductor value chain (Z2.2)
- **Quick definition (DOCUMENTED):** Every line of software runs on a chip, and chips come from the most concentrated, capital-hungry, geopolitically loaded manufacturing chain on earth. Its organizing fact is the fabless/foundry split (★G296): most chip companies design silicon and outsource the making to a tiny number of foundries — above all TSMC — whose fabs cost tens of billions each.

**Explainer (DOCUMENTED):**

- The value chain in one pass (Chip War's map): designers (Nvidia, Qualcomm, Apple's chip team — "fabless"), foundries that manufacture for them (TSMC, the category's inventor), integrated firms that still do both (Intel, Samsung — "IDM"), the equipment makers who supply the fabs (ASML, whose EUV lithography machines are the only way to make leading-edge chips), and memory. Each layer is more concentrated than the last.
- Why the split happened: fabs became so expensive that only shared factories made economic sense — Moore's Law (the decades-long doubling of transistor density, the industry's metronome) kept raising the ante until a leading-edge fab crossed ~$20B. Design got the software-like economics; manufacturing got the opposite (★G293's boundary, made concrete).
- The semiconductor cycle, taught on the corpus's existing cycle machinery (★G127, ★G237): chips are a boom-bust industry by construction — demand swings, but capacity arrives in multi-year, multi-billion-dollar lumps, so shortage → over-order → glut → cut → shortage. Inventory corrections amplify it (customers double-order in shortages, vanish in gluts). Reading where the cycle stands is half of semiconductor analysis (the Z4 hinge).
- The geopolitics you now can't skip (Chip War's thesis): leading-edge manufacturing concentrated in Taiwan + one Dutch equipment monopoly + US export controls on China = the sector where industrial policy, national security, and stock prices share one story. CHIPS-Act-style subsidies are the state bidding fabs back onshore.
- Hardware and devices, grounded in Apple's FY2025 10-K: phone/PC/tablet makers assemble chips into products and live on hardware margins plus attached services and ecosystem lock-in (★G299). Apple's filing shows the split live — Products $307B at 36.8% gross margin vs. Services $109B at 75.4% — and the company designs nearly the entire stack (hardware, OS, apps, services). Product markets face aggressive price competition and downward margin pressure; the services attach (App Store, subscriptions, cloud, AppleCare, payments) is where software-like economics and switching costs live. The Apple model is the sector's clearest exhibit of devices as a platform wrapper, not a pure hardware business.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G293` Zero marginal cost & the economics of software (Z1.2) — “★G293 (the capex contrast)” [INFERRED type: contrast / boundary]
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★G127/★G237 (the cycle machinery)” [INFERRED type: causal]
- → `G237` The business cycle (Z1.6) *(module: Macro & Economics)* — “★G127/★G237 (the cycle machinery)” [INFERRED type: causal]
- → `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle — “Z5.2”
- → `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts) *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “Z4.1”
- → `G299` Switching costs & lock-in (Z3.1) — “★G299 (device ecosystem lock-in).”

**Referenced by (DERIVED):** 4 node(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40; `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle

**Real-world layer (DOCUMENTED):** Miller, Chip War; Apple Inc. FY2025 Form 10-K.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — software-paradox-absent — Apple's FY2025 10-K now grounds devices/OEM economics (Products vs. Services mix, margin split, ecosystem attach). *The Software Paradox* was configured but never supplied; revisit if a dedicated software-economics text is acquired. Severity: low. (needed source: The Software Paradox (or equivalent software-economics text))

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z2.1` Software: From Licenses to Subscriptions (zone_order)

#### `sector-information-technology.z2.3` — IT Services: Selling Hours, Not Software

- local ID `Z2.3` · tag `core`
- **Quick definition (DOCUMENTED):** The sector's third business doesn't sell a product at all — it sells people: consultants who advise, integrators who install and connect everyone else's technology, and outsourcers who run it for you year after year. Revenue scales with headcount, which makes this the sector's deliberate exception to everything Z1.2 said.

**Explainer (DOCUMENTED):**

- What the work actually is (Accenture's 10-K as the live map — $69.7B of it): consulting (advice and design), systems integration (making the software actually work inside a company — the unglamorous glue the whole sector depends on), and managed services / outsourcing (running a client's systems on multi-year contracts).
- The economics, contrasted honestly: a services firm's "factory" is billable humans — revenue ≈ headcount × utilization × rate — so gross margins sit far below software's and scale brings almost no operating leverage. What it gets instead: revenue visibility from multi-year managed-services contracts (Accenture's recurring backbone) and near-zero capex.
- Why it exists at all (the seam with Z2.1, stated plainly): every wave of new technology creates a matching wave of implementation pain — cloud migrations, ERP installs, now AI adoption (Accenture's 10-K leads with it). Services firms are the sector's complement: they monetize other companies' complexity. "Software" and "IT services" are adjacent tickers and opposite businesses.
- What to watch in one of these (business-first): bookings and backlog (contracted future work), utilization, attrition (the "inventory" walks out the door nightly), and the consulting-vs-outsourcing mix (cyclical vs. sticky). A services firm is closer kin to a staffing or professional-services business than to the SaaS vendor next door in the index.
- The hybrid blur worth naming: software vendors sell professional services around their products (ServiceNow's and CrowdStrike's 10-Ks both carry a low-margin services line), and services firms productize software — the boundary firms cross it, the economics never do.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G293` Zero marginal cost & the economics of software (Z1.2) — “★G293 (the exception that proves it)”
- → `sector-information-technology.z2.1` Software: From Licenses to Subscriptions — “Z2.1”
- → `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle — “Z5.2”
- → `G28` Due diligence *(module: Private Equity)* — “★G28”
- → `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “Z4.1.”

**Referenced by (DERIVED):** 3 node(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40

**Real-world layer (DOCUMENTED):** Accenture FY2025 10-K; ServiceNow/CrowdStrike services lines.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything (zone_order); `sector-information-technology.z2.1` Software: From Licenses to Subscriptions (connects_to_hint)

### Zone 3 — Networks, Lock-In & the Scoreboard

#### `sector-information-technology.z3.1` — Platform Economics: Network Effects & Winner-Take-Most

- local ID `Z3.1` · tag `global` · home of `G297` The multi-sided platform (Z3.1) · also hosts `G298`, `G299`
- **Quick definition (DOCUMENTED):** The sector's biggest businesses aren't just products — they're multi-sided platforms (★G297): businesses whose real product is the connection between groups (developers ↔ users, merchants ↔ shoppers, drivers ↔ riders). Platforms grow on network effects (★G298) — each new participant makes the thing more valuable for everyone else — and keep what they win through switching costs (★G299). Together, these are why tech markets so often tip to one or two winners.

**Explainer (DOCUMENTED):**

- The three-"platforms" callout, in-node: HF's ★G132 pod platform and VC's ★G216 platform team are organizational uses of the word; this is the economic one — Cusumano's subject. A reader arriving from either module should re-set the term before continuing.
- ★G297, assembled (Cusumano Ch. 1/3): the pipeline firm makes a thing and sells it downstream; the platform stands between groups and gets paid for the match. The two clean types — transaction platforms (marketplaces: app stores, ride-hailing, payments) and innovation platforms (foundations others build on: operating systems, cloud platforms, the "Falcon platform" sense in the dossier's 10-Ks) — plus the hybrids that run both. The launch problem every platform faces: chicken-and-egg (no users without developers, no developers without users).
- ★G298, built up gently: a phone is useless alone and priceless when everyone has one — value that comes from other users, not the product. Direct (same-side) vs. indirect (cross-side: more merchants → more shoppers → more merchants) effects; and the honest caveat that they run in reverse too (emptying networks collapse). This is the microeconomic engine behind VC's power law (★G201 — VC z1.2 names the mechanism; this is where it's actually taught) and behind the exchange moats sector-financials Z2.3 gestures at.
- ★G299, the keeper: what it would cost a customer — money, time, risk, retraining, data migration — to leave. Enterprise software's quiet superpower (ripping out a deployed system is a career risk; hence NRR > 100%, Z3.2), device ecosystems' visible one (the Apple model — App Store, OS lock-in, services attach), and the platform's compounding one (your data, your integrations, your habits). Lock-in is the mechanism that converts today's win into tomorrow's pricing power — the sector's native moat material, distinct from network effects and often mistaken for them.
- Winner-take-most, with conditions (Cusumano Ch. 2 — the discipline): markets tip when network effects are strong, multi-homing is hard (you can't cheaply use two), and differentiation/niches are scarce. When multi-homing is easy (food delivery on two apps), platforms compete forever at thin margins — "platform" is not a magic word, and most platform launches fail on pricing, trust, or timing. The tipped-market endgame — dominance, complements squeezed, regulators arriving — is Z5.1's story.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G132` Multi-strategy / the platform (pod) model *(module: Hedge Funds)* — “★G132/★G216 (disambiguate — the three platforms)” [INFERRED type: contrast / boundary]
- → `G216` The venture platform & the partnership *(module: Venture Capital)* — “★G132/★G216 (disambiguate — the three platforms)” [INFERRED type: contrast / boundary]
- → `G201` The power law *(module: Venture Capital)* — “★G201”
- → `sector-information-technology.z2.1` Software: From Licenses to Subscriptions — “Z2.1”
- → `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost — “Z1.2”
- → `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins — “Z5.1”
- → `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `macro-economics.z5.5` Reserve Currencies & the Dollar System *(module: Macro & Economics)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 5 node(s) — `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z2.1` Software: From Licenses to Subscriptions; `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base; `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins

**Real-world layer (DOCUMENTED):** Cusumano/Gawer/Yoffie, The Business of Platforms; Parker et al.

**Inline source citations (DERIVED from the text):** Cusumano Ch. 1; Cusumano Ch. 2

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software (zone_order); `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost (connects_to_hint); `sector-information-technology.z2.1` Software: From Licenses to Subscriptions (connects_to_hint)

#### `sector-information-technology.z3.2` — Keeping Score in Subscription Land: ARR, NRR & the Compounding Base

- local ID `Z3.2` · tag `global` · home of `G300` ARR (annual recurring revenue) (Z3.2) · also hosts `G301`
- **Quick definition (DOCUMENTED):** A subscription business doesn't think in "sales" — it thinks in a base of recurring revenue it owns and grows. ARR (★G300) is the size of that base: subscription revenue that recurs each year unless something changes. NRR (★G301) is what the base does on its own: what last year's customers spend this year, expansions netted against cancellations — the single number that says whether the machine compounds without any new customers at all.

**Explainer (DOCUMENTED):**

- Why the scoreboard changed (Tzuo — the operator's view, not the analyst's): when revenue recurs, the question stops being "what did we sell this quarter?" and becomes "how big is the base, and is it growing or leaking?" Subscription operators literally run the company on this dashboard — the analyst use comes later (Z4).
- ★G300 ARR, plainly: the annualized value of active subscriptions — a run-rate, not an accounting number. It deliberately differs from GAAP revenue, which recognizes subscriptions ratably over time (the deferred-revenue timing lag Z4.2 reads); ARR answers "how big is the machine now." Live exhibits from the dossier's clean filings: Palo Alto and CrowdStrike both lead their 10-Ks with ARR.
- ★G301 NRR, built up in layers: start with last year's customer cohort's revenue = 100. Some cancel or shrink — churn — leaving gross retention (CrowdStrike discloses this too, "dollar-based gross retention"). Some buy more seats and products — expansion. Net the two: NRR. Above 100% means the installed base grows by itself — the business compounds before the first new logo — which is the property that separates great software businesses from good ones, and it's earned by lock-in plus land-and-expand (★G299, Z3.1). Elite enterprise software prints 110–130%.
- The seam, stated in-node: VC z3.4 uses this same vocabulary as traction evidence for pre-scale startups (retention curves flattening = product-market fit; CAC/LTV as the unit-economics test — taught there, back-linked here). This node is the other end of the telescope: the same metrics as the reported operating model of public software companies. ★G215 is the bridge.
- The rest of the dashboard, in one honest pass: bookings (deals signed), billings (invoiced), RPO (contracted-but-not-yet-recognized — the filings' forward-revenue line, read in Z4.2), gross margin on the subscription line (★G293's fingerprint), and the growth-vs-profitability tension the whole dashboard feeds — which the analyst compresses into one number in Z4.1 (★G302). None of these mint globals; they live in ARR/NRR's orbit.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction *(module: Venture Capital)* — (no author note could be attributed to this link)
- → `G215` Crossover & growth-stage investing *(module: Venture Capital)* — “★G215”
- → `G294` SaaS & the subscription model (Z2.1) — “Z2.1 (★G294)”
- → `G299` Switching costs & lock-in (Z3.1) — “Z3.1 (★G299)”
- → `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “Z4.1”
- → `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “Z4.2”
- → `G183` The earnings model *(module: Equity Research)* — “★G183.”
- → `sector-information-technology.z2.1` Software: From Licenses to Subscriptions — “Z2.1 (★G294)”
- → `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most — “Z3.1 (★G299)”

**Referenced by (DERIVED):** 3 node(s) — `sector-information-technology.z2.1` Software: From Licenses to Subscriptions; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40; `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote

**Real-world layer (DOCUMENTED):** Tzuo; CrowdStrike/PANW 10-Ks (dollar-based retention, ARR).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most (zone_order); `sector-information-technology.z2.1` Software: From Licenses to Subscriptions (connects_to_hint)

### Zone 4 — Going Deeper: Analyzing One

#### `sector-information-technology.z4.1` — Valuing Tech: Growth, Revenue Multiples & the Rule of 40

- local ID `Z4.1` · tag `global` · home of `G302` The Rule of 40 (Z4.1)
- **Quick definition (DOCUMENTED):** The standard toolkit works on a tech company — the trouble is the inputs. High-growth software runs accounting losses by design (S&M expensed today buys ARR tomorrow), so earnings multiples fail young and the analysis moves up the income statement to revenue multiples read against growth, NRR, and gross margin — with the Rule of 40 (★G302) as the sector's one-number test of whether growth is worth what it costs.

**Explainer (DOCUMENTED):**

- Duplication guard (D4), honored first: DCF, multiples, comps, and Damodaran's companion-variable discipline are not re-taught — ER Z3.7–3.8 and ★G87–★G95 own them. This node adds only the sector bend, exactly as sector-financials Z4.1 added the bank bend (and note the symmetry: there the tools break; here the tools work but the inputs mislead).
- Why earnings multiples fail young software (Damodaran, Ch. 17–20 & the money-losing/young-company chapters): reported earnings are depressed by growth spending that accounting expenses immediately, so P/E is undefined or absurd right when the business is best. The analysis moves to EV/Revenue — legitimate only with its companion variables attached: revenue growth, gross margin (★G293 — a dollar of 85%-margin revenue is worth more than a dollar of 30%-margin revenue, which is also why services firms never get software multiples, Z2.3), and NRR (★G301 — the durability of the revenue). Damodaran's young-company frame gives the intrinsic anchor: value = revenue growth × target operating margin at maturity × probability of surviving to get there.
- ★G302, the shorthand the sector actually talks in: revenue growth % + FCF (or operating) margin % ≥ 40. It prices the growth-vs-margin trade ER Z2.3 names in its software contrast — a company can be great growing 40% at 0% margin or growing 10% at 30% margin; what it can't be is slow and unprofitable. A screen and a language, not a valuation — the DCF discipline still governs (★G90).
- The rates bend, back-linked not re-taught: ★G259 already teaches why multiples compress when rates rise; tech's twist is only that its cash flows are the market's most back-loaded, so it sits at the end of the whip — 2022 as the exhibit (growth software de-rated hardest as the risk-free rate repriced). This is also why tech is the growth style (★G149; AM z2.6's "growth dominates in low-rate, innovation-led regimes").
- The other two sub-sectors, each in a sentence: semiconductors are valued as cyclicals — normalized, cycle-aware earnings, never the spot number (Z2.2; the ER Z2.3 commodity rhyme; Damodaran's cyclical caveat) — and IT services as people businesses on ordinary earnings multiples with bookings/backlog as the leading KPI (Z2.3). One sector, three valuation dialects.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z3.7` Valuation — The Toolkit, Reused *(module: Equity Research)* — (no author note could be attributed to this link)
- → `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple *(module: Equity Research)* — (no author note could be attributed to this link)
- → `G88` Comparable companies analysis ("comps") *(module: Investment Banking)* — “★G88/★G90/★G27”
- → `G90` Discounted Cash Flow (DCF) *(module: Investment Banking)* — “★G88/★G90/★G27”
- → `G27` Valuation multiples *(module: Private Equity)* — “★G88/★G90/★G27”
- → `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) *(module: Macro & Economics)* — “★G259”
- → `G149` Style & the style box *(module: Asset Management)* — “★G149 + asset-management.z2.6”
- → `asset-management.z2.6` Growth Investing *(module: Asset Management)* — (no author note could be attributed to this link)
- → `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base — “Z3.2”
- → `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything — “Z2.2/Z2.3”
- → `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software — “Z2.2/Z2.3”
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `G293` Zero marginal cost & the economics of software (Z1.2) — (no author note could be attributed to this link)
- → `G301` NRR (net revenue retention) (Z3.2) — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 6 node(s) — `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything; `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software; `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base

**Real-world layer (DOCUMENTED):** Damodaran, Investment Valuation Ch. 17–25.

**Inline source citations (DERIVED from the text):** Damodaran Ch. 17–20

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base (zone_order); `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything (connects_to_hint); `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software (connects_to_hint)

#### `sector-information-technology.z4.2` — Reading a Tech 10-K: SBC, RPO & the Credit Footnote

- local ID `Z4.2` · tag `global` · home of `G303` Stock-based compensation (SBC) (Z4.2)
- **Quick definition (DOCUMENTED):** Tech financials come with sector-specific traps and sector-specific gifts. The trap: stock-based compensation (★G303) — a real cost paid in shares, added back in "adjusted" numbers and quietly settled in dilution. The gift: subscription accounting leaves a paper trail (deferred revenue, RPO) that lets you see contracted future revenue no other sector discloses. And the credit footnote: for once, the standard corporate template just works.

**Explainer (DOCUMENTED):**

- ★G303, the sector's signature adjustment: paying engineers in stock is a real expense — GAAP says so — but it's non-cash, so managements add it back to reach "adjusted" earnings and FCF. The analyst's discipline: SBC is a cost, paid by shareholders through dilution (★G42 — the concept's home; here is its industrial-scale exhibit) rather than through the cash-flow statement. Treat it as an expense (or model the share-count creep — buybacks that merely mop up SBC issuance return nothing); "FCF margin" quoted before SBC (★G92's UFCF logic, bent) flatters exactly the companies that lean on it most. At 10–25% of revenue for many software firms, this one line often decides whether a business is actually profitable.
- The gift — reading the subscription paper trail (the dossier's clean filings as the lab): cash is collected upfront, revenue recognized ratably, and the difference sits as deferred revenue; RPO (remaining performance obligations — ServiceNow's and CrowdStrike's headline disclosure) is all contracted, not-yet-recognized revenue. Together they're a forward X-ray: billings and RPO growth lead reported revenue (★G192/★G193 — the KPI-before-EPS edge ER teaches, in its purest sector form). Watch RPO decelerate before revenue ever does.
- The R&D question (Damodaran's adjustment, flagged not drilled): accounting expenses R&D, but it's really investment in intangible assets — so tech book values are meaningless (why P/B, the Financials chart, is a dead letter here) and reported margins understate the mature-state economics. Capitalizing R&D is the adjustment; the depth stays with Damodaran/ER.
- The credit footnote — the FI Z4.8 handshake, completed as a back-link: judging a tech company as a borrower uses the standard template FI already taught — coverage (★G74), leverage (★G29), covenants (★G34) all apply cleanly; recurring revenue actually makes the template work unusually well (predictable EBITDA is what lenders price — the reason software became modern private credit's and PE's favorite borrower, and lenders now underwrite pre-profit software on ARR itself). The sector wrinkles fit in two sentences: the IG end is the paradox of cash-rich mega-caps issuing bonds anyway (★G274–★G277 for the market's read — Apple's FY2025 10-K shows $91.3B of notes outstanding alongside $132.4B of cash and marketable securities), and the HY/leveraged end is the software LBO. That second phenomenon — ARR-based lending — has no home in the Private Credit map yet; seam flagged rather than taught out of place here.
- What the analyst's dashboard looks like assembled (the zone's send-off): growth + NRR + gross margin (Z3.2) → Rule of 40 (Z4.1) → SBC-honest FCF and RPO trajectory (this node) → a view. Then the door back out: the full research craft — models, estimates, the published call — is Equity Research's (★G183/★G184), reached through the Z1.1 door.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `G74` Coverage ratios *(module: Private Credit)* — “★G74/★G29/★G34”
- → `G29` Leverage *(module: Private Equity)* — “★G74/★G29/★G34”
- → `G34` Covenant *(module: Private Equity)* — “★G74/★G29/★G34”
- → `G274` Corporate bonds (Z3.7) *(module: Fixed Income)* — “★G274–★G277”
- → `G275` Investment grade vs. high yield (the ratings divide) (Z4.3) *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `G276` Credit ratings & the rating agencies (Z4.2) *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) *(module: Fixed Income)* — “★G274–★G277”
- → `G42` Dilution *(module: Private Equity)* — “★G42”
- → `G92` Unlevered Free Cash Flow (UFCF) *(module: Investment Banking)* — “★G92”
- → `G192` The quarterly earnings cycle (the print, the call, the update) *(module: Equity Research)* — “★G192/★G193”
- → `G193` The earnings surprise & company guidance *(module: Equity Research)* — “★G192/★G193”
- → `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base — “Z3.2”
- → `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `G183` The earnings model *(module: Equity Research)* — (no author note could be attributed to this link)
- → `G184` The estimate & the consensus *(module: Equity Research)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 2 node(s) — `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond; `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base

**Real-world layer (DOCUMENTED):** ServiceNow/CrowdStrike 10-Ks (RPO); Apple FY2025 10-K (IG issuer paradox).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 (zone_order); `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base (connects_to_hint)

### Zone 5 — Gravity, Regulators & the Next Wave

#### `sector-information-technology.z5.1` — Gravity & Antitrust: When Winner-Take-Most Wins

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** Follow Zone 3's logic to its end and you get this sector's meta-story: markets that tip produce companies of unprecedented size, those companies become the gravitational center of everyone's index fund, and the same dominance that investors prize pulls in the regulators — while, underneath it all, the technology treadmill keeps threatening to make today's winner tomorrow's case study.

**Explainer (DOCUMENTED):**

- The concentration fact, stated plainly: a handful of tech mega-caps now make up an unprecedented share of the U.S. market — which means "the market's" return, valuation, and risk are substantially this sector's (★G138/★G140 — cap-weighted indexing mechanically concentrates every saver in the winners; the index-fund reader has been long this story all along). Sector concentration is now a portfolio fact, not just an industry one.
- Why regulators arrive on schedule (Cusumano Ch. 6 — the platform's double edge): a tipped platform controls the market it intermediates — it can self-preference, squeeze complements, buy nascent rivals, and set the rules its own competitors play under. Antitrust in tech is mostly platform antitrust: app-store tolls, default-placement deals, bundling, killer acquisitions — with the EU's DMA-style regimes writing platform-specific rulebooks and U.S. cases testing the old tools on the new structure (Apple's FY2025 10-K discloses the DOJ smartphone suit, DMA compliance work, and App Store injunctions as live exhibits).
- The hard question underneath (kept honest, both sides): consumer-welfare antitrust struggles here because platform prices are often zero — the harms alleged run through choice, data, and innovation instead. The counterargument is real too: today's monopolist keeps getting displaced by the next wave without a breakup (IBM → Microsoft → Google → …). Teach the tension, not a verdict.
- The treadmill, the sector's own check on itself: moats made of code decay faster than moats made of rail track — paradigm shifts (mainframe → PC → web → mobile → cloud → AI) reset the leaderboard about once a decade, which is why "quality" investors flag technological disruption as the way a tech thesis dies (AM z2.7's pitfall list) and why R&D here is defense, not just offense.
- What this means for anyone holding the sector (the module's business-first send-off): owning tech is a joint bet on the moat mechanisms (Z3.1) outrunning both the regulators and the treadmill — the exact structure of the Financials send-off (a joint bet on management, cycle, and rules), with different antagonists.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most — “Z3.1”
- → `G137` Passive vs. active investing *(module: Asset Management)* — “★G137/★G138/★G140 + asset-management.z3.3”
- → `G138` The index fund *(module: Asset Management)* — “★G137/★G138/★G140 + asset-management.z3.3”
- → `G140` The benchmark *(module: Asset Management)* — “★G137/★G138/★G140 + asset-management.z3.3”
- → `asset-management.z3.3` Security Selection — The Active Thesis *(module: Asset Management)* — (no author note could be attributed to this link)
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★G127”
- → `asset-management.z2.7` Quality Investing *(module: Asset Management)* — (no author note could be attributed to this link)
- → `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle — “Z5.2”
- → `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does *(module: Financials (Sector))* — “Z5.2”

**Referenced by (DERIVED):** 3 node(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most; `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle

**Real-world layer (DOCUMENTED):** Cusumano Ch. 6; Apple FY2025 10-K (DMA, DOJ, Epic).

**Inline source citations (DERIVED from the text):** Cusumano Ch. 6

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote (zone_order); `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most (connects_to_hint)

#### `sector-information-technology.z5.2` — The AI Buildout: The Sector's Own Supercycle

- local ID `Z5.2` · tag `core`
- **Quick definition (DOCUMENTED):** The sector's current chapter is a demand shock it is selling to itself: the race to build and deploy AI has every layer of Z1.1's stack running hot at once — chips (accelerators), data centers (the physical footprint), cloud (the delivery layer), software (the products absorbing it), and services (the adoption work). Whether it's a durable platform shift or an over-build, the mechanism is worth understanding either way.

**Explainer (DOCUMENTED):**

- The stack, lit up end to end: AI models train on specialized accelerator chips (GPUs — Nvidia's franchise; Chip War's later chapters), housed in data centers whose buildout has become a real-estate and power story (the two-way seam with `real-estate.z2.3`, whose data-center node flagged exactly this wave as post-source), rented out through the hyperscalers (★G295), and surfaced as features in every software product (the dossier's four 10-Ks all lead with AI — Accenture sells the adoption, ServiceNow the platform, the security firms both the tooling and the new threat surface).
- The capex inversion worth naming: the software industry — famous for needing no factories (★G293) — is, through its hyperscaler arms, suddenly one of the economy's biggest capital spenders. The AI buildout re-runs Z2.2's economics at the sector's top: demand arriving faster than capacity, capacity arriving in multi-year lumps, and the same boom-bust physics (★G127) that has always governed semis.
- The macro claim being tested (back-link, not re-taught): the bull case is a productivity wave — `macro-economics.z1.12`'s total-factor-productivity lever, pulled by software. If real, it raises trend growth; if not, the spend is the story. This module teaches the mechanism and the stakes, not the verdict — the honest position for a fast-moving structural bet (and the same discipline the corpus's other AI nodes hold).
- The two historical rhymes to hold at once: railway/telecom manias (enormous, partly wasted booms that still left the infrastructure that powered the next era) and the platform shifts that created today's giants (Z5.1's treadmill turning). Both can be true — over-build and era-defining — which is exactly what makes this the live analytical question in every Z4 dashboard right now (semis on the cycle, software on whether AI features defend or erode NRR, services on the adoption wave).
- Where the corpus's AI threads converge: nearly every role module carries a flagged "AI disrupts this industry" node (ER z5.7, VC z2.8, and the ring across IB/HF/AM/WM/RE) — those are the demand-side views, each industry as AI's customer. This node is the supply side: the sector that builds and sells it. The graph finally has both ends of the wire.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G295` Cloud computing & the hyperscalers (Z2.1) — “★G295/★G296”
- → `G296` The fabless/foundry split & the semiconductor value chain (Z2.2) — “★G295/★G296”
- → `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything — “Z2.2”
- → `real-estate.z2.3` Branch: Alternative & Specialty Sectors *(module: Real Estate)* — (no author note could be attributed to this link)
- → `macro-economics.z1.12` Long-Run Growth & Productivity *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★G127”
- → `equity-research.z5.7` Where Equity Research Is Heading *(module: Equity Research)* — (no author note could be attributed to this link)
- → `venture-capital.z2.8` The Sector & Thesis Lens *(module: Venture Capital)* — (no author note could be attributed to this link)
- → `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins — “Z5.1”
- → `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between — (no author note could be attributed to this link)
- → `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset *(module: Energy (Sector))* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 6 node(s) — `real-estate.z2.3` Branch: Alternative & Specialty Sectors; `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset; `sector-information-technology.z2.1` Software: From Licenses to Subscriptions; `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything; `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software; `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins

**Real-world layer (DOCUMENTED):** Cusumano Ch. 7; Chip War; dossier FY2025 10-Ks.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — ai-cycle-recency — Tier B, fast-moving subject: grounded in Cusumano Ch. 7's direction, Chip War's later chapters, and the four FY2025 10-Ks' AI disclosures, but the cycle's current state moves quarterly and any supercycle-vs-overbuild verdict is deliberately not taught. Mirrors the standing recency flags on the corpus's other AI nodes (ER z2.6/z5.7, VC z2.8, RE z2.3). Revisit each authoring-depth pass. Severity: medium.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins (zone_order); `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between (connects_to_hint); `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything (connects_to_hint)
