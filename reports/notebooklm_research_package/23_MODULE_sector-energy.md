# Module: Energy (Sector) (`sector-energy`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Energy (Sector)** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 13 nodes.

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
| Build order | 14 of 15 |
| Status / visibility | mapped / active |
| Zones | Z1 Powering Everything, Pricing Nothing → Z2 Four Businesses Along One Barrel's Journey → Z3 The Price, the Cycle & the Cartel → Z4 Going Deeper: Analyzing One → Z5 The State, the Sunset & the New Map |
| Zone nodes | 13 |
| Shared concepts homed here | 10 (G304–G313) |
| Explainer bullets | 75 |
| Nodes with a real-world layer | 13/13 |
| Nodes citing a source inline | 1/13 |
| Nodes with recorded gaps | 3/13 |
| Original node map | none |
| Research dossier | `research_dossiers/sector-energy/` |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `sector-energy.z1.1` — **What the Energy Sector Sells: The Barrel's Journey from Rock to Road**:

> The energy sector finds hydrocarbons underground and moves them, step by step, to the point of use — a physical value chain with four links: upstream (find & produce the barrel), midstream (transport & store it), downstream (refine it into fuels & sell them), and oilfield services (the contractors who enable the other three).

### 2.2 Original design record — DOCUMENTED (dossier handoff note)

This sector module has no frozen node map; its design record is the dossier handoff note `research_dossiers/sector-energy/Handoff_Note.md`, reproduced verbatim.

##### 1. Module configuration
- **Title:** Energy (Sector)
- **Slug:** sector-energy
- **Kind:** sector-layer1
- **Expected build_order:** 14
- **Expected global start:** G304

##### 2. Sources processed
- **Oil 101** (primary) — poor (first pages mostly empty — likely image-only or broken OCR layer)
- **The New Map: Energy, Climate, and the Clash of Nations** (primary) — partial (chapter map reconstructed from headings; page references approximate)
- **The World for Sale** (primary) — partial (chapter map reconstructed from headings; page references approximate)
- **How the World Really Works** (primary) — partial (chapter map reconstructed from headings; page references approximate)
- **The Economics of Oil and Gas** (secondary) — partial (chapter map reconstructed from headings; page references approximate)
- **Oil: A Beginner's Guide** (secondary) — partial (chapter map reconstructed from headings; page references approximate)
- **Energy: A Beginner's Guide** (secondary) — partial (chapter map reconstructed from headings; page references approximate)
- **Energy (Vaclav Smil)** (secondary) — partial (chapter map reconstructed from headings; page references approximate)
- **Oil Company Crisis: Managing Structure, Profitability and Growth** (primary-adjacent) — partial (OIES monograph (not Valuing Oil and Gas Companies); TOC/structure from headings; Not the full book Valuing Oil and Gas Companies; this is the 2003 OIES monograph by the same authors. Flagged separately from the missing book.)
- **Valuation of International Oil Companies (Osmundsen et al. 2006)** (secondary) — partial (short academic article; section map from headings)
- **Exxon Mobil Corporation Form 10-K (FY2025)** (primary) — clean
- **ConocoPhillips Form 10-K (FY2025)** (primary) — clean
- **SLB N.V. (SLB Limited) Form 10-K (FY2025)** (primary) — clean
- **Enterprise Products Partners L.P. Form 10-K (FY2025)** (primary) — clean
- **Valero Energy Corporation Form 10-K (FY2024)** (primary) — clean
- **Valuing Oil and Gas Companies** (primary) — not provided (Listed in SOURCE_FOLDER_OR_FILES as a primary book; full book not present in Downloads. A related OIES monograph by the same authors (Oil Company Crisis, SP15, 2003) WAS present and was extracted separately. Do not treat the monograph as a substitute for the missing book.)
- **The Prize: The Epic Quest for Oil, Money & Power** (primary) — not provided (Listed in SOURCE_FOLDER_OR_FILES; PDF not present in the provided Downloads set. The New Map (also by Yergin) was present and extracted.)

##### 3. Sources needing human attention
- Oil 101: poor — first pages mostly empty — likely image-only or broken OCR layer
- The New Map: Energy, Climate, and the Clash of Nations: partial — chapter map reconstructed from headings; page references approximate
- The World for Sale: partial — chapter map reconstructed from headings; page references approximate
- How the World Really Works: partial — chapter map reconstructed from headings; page references approximate
- The Economics of Oil and Gas: partial — chapter map reconstructed from headings; page references approximate
- Oil: A Beginner's Guide: partial — chapter map reconstructed from headings; page references approximate
- Energy: A Beginner's Guide: partial — chapter map reconstructed from headings; page references approximate
- Energy (Vaclav Smil): partial — chapter map reconstructed from headings; page references approximate
- Oil Company Crisis: Managing Structure, Profitability and Growth: partial — OIES monograph (not Valuing Oil and Gas Companies); TOC/structure from headings; Not the full book Valuing Oil and Gas Companies; this is the 2003 OIES monograph by the same authors. Flagged separately from the missing book.
- Valuation of International Oil Companies (Osmundsen et al. 2006): partial — short academic article; section map from headings
- Valuing Oil and Gas Companies: not provided — Listed in SOURCE_FOLDER_OR_FILES as a primary book; full book not present in Downloads. A related OIES monograph by the same authors (Oil Company Crisis, SP15, 2003) WAS present and was extracted separately. Do not treat the monograph as a substitute for the missing book.
- The Prize: The Epic Quest for Oil, Money & Power: not provided — Listed in SOURCE_FOLDER_OR_FILES; PDF not present in the provided Downloads set. The New Map (also by Yergin) was present and extracted.

**Explicit flag:** *Valuing Oil and Gas Companies* (Nick Antill & Robert Arnott) was **not present**. A related OIES monograph by the same authors (*Oil Company Crisis*, SP15, 2003) was present and extracted separately — not treated as a substitute.
**Explicit flag:** *The Prize* (Daniel Yergin) was listed in the prompt source list but was **not present** in Downloads. *The New Map* (also Yergin) was extracted.

##### 4. Dossier files
- `Source_Manifest.md` — per-source metadata, extraction status, heading-level coverage
- `TOC_Index.md` — detected or reconstructed tables of contents / chapter maps
- `Chapter_Summaries.md` — chapter/section entries with named topics and nearby source text
- `Concept_Inventory.csv` — mechanical term inventory with corpus string matches only
- `Handoff_Note.md` — this file
- `raw_extractions/` — plain-text dumps (truncated) for architect reference

##### 5. Concept inventory row count
164

##### 6. Repo-state facts (read-only inspection)
- Active modules: 13
- Draft modules: 0
- Global count/range: 303 (G1–G303)
- Next available global ID: G304
- Module kinds in use: asset-class, core-concept, role, sector-layer1
- Five-zone convention: each module has zones z1–z5 with front-door nodes; node fields include id, title, tag, quick_definition, explainer_covers, connects_to, gaps
- Gap-metadata: structured `gaps` arrays on nodes (observed in existing sector modules)
- Cross-module reference/back-link conventions: `connects_to` with module.zone.node refs; `appears_in` / `home_of` on globals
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
| sector-information-technology | sector-layer1 | 13 |

##### 6b. Configuration notes recorded (factual flags only — not resolved)
- Tier A sector (D2 in docs/SECTOR_LAYER_DESIGN.md): full dossier expected.
- Compact module target per ADR-003 rule 6: 8–14 nodes (architect session decides final count).
- Dense upstream/valuation vocabulary flagged in prompt for capture: reserves (proved/probable), DD&A, successful-efforts vs full-cost, reserve replacement ratio, PV-10, netbacks, F&D cost, EV/boe, EV/production — string-matched into inventory only.
- Segment vocabulary flagged: upstream / midstream / downstream / oilfield services / integrated major; crack spread; MLP; OPEC/OPEC+; WTI/Brent; energy transition / decarbonization / stranded assets.
- Name-match note (mechanical): glossary partnership-family (G20 LPA, G216 venture partnership, G225 sponsor & JV) and cycle entries (G127, G232, G237, G255) — recorded in `also_appears_as_corpus_term` where string-matched; no reuse judgment.
- GICS Energy boundary (fossil-fuel-centric; renewables often elsewhere) — capture only if a source states it; no editorializing.
- Additional Downloads present beyond prompt list (Smil Energy titles, Mu textbook, Osmundsen article, Antill/Arnott OIES monograph) were extracted and labeled as not-in-config-list where applicable.
- Workspace note: Cursor workspace path was `finance-graph` (empty); dossier written to the live app repo at `OneDrive/finance-learning-app` where prior sector dossiers live.

##### 7. Architecture deferral
**No architecture decisions, zone spines, global-reuse calls, or disambiguation judgments have been made. All of that is deferred to the architecture session.**

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`sector-layer1` module: a compact sector depth layer (about 11–14 nodes) attached to the rest of the graph by edges, notably from Equity Research Z2.3 (ADR-003; `docs/SECTOR_LAYER_DESIGN.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — Powering Everything, Pricing Nothing** (front door `Z1.1`, 2 nodes): `Z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road; `Z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset
- **Zone 2 — Four Businesses Along One Barrel's Journey** (front door `Z2.1`, 4 nodes): `Z2.1` Upstream: The Treasure Hunt on a Treadmill; `Z2.2` Midstream: The Toll Road & the MLP; `Z2.3` Downstream: Refining & the Crack Spread; `Z2.4` Oilfield Services: Selling Picks & Shovels by the Rig
- **Zone 3 — The Price, the Cycle & the Cartel** (front door `Z3.1`, 3 nodes): `Z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel; `Z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know; `Z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer
- **Zone 4 — Going Deeper: Analyzing One** (front door `Z4.1`, 2 nodes): `Z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels; `Z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote
- **Zone 5 — The State, the Sunset & the New Map** (front door `Z5.1`, 2 nodes): `Z5.1` Oil & the State: NOCs, Petrostates & Energy Security; `Z5.2` The Energy Transition: The Sector Prices Its Own Sunset

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Investment Banking: 10 link(s) — `G87` The valuation toolkit / "the three methodologies"; `G88` Comparable companies analysis ("comps"); `G89` Precedent transactions analysis ("deal comps"); `G90` Discounted Cash Flow (DCF); `G91` WACC (Weighted Average Cost of Capital); `G92` Unlevered Free Cash Flow (UFCF)
- Macro & Economics: 9 link(s) — `macro-economics.z3.7` Stagflation & Supply Shocks; `G237` The business cycle (Z1.6); `G255` The credit cycle (Z4.1); `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts); `macro-economics.z5.4` Sovereign Debt & Sovereign Risk; `macro-economics.z5.5` Reserve Currencies & the Dollar System
- Private Equity: 8 link(s) — `private-equity.z2.27` Real Assets PE; `G20` LPA (Limited Partnership Agreement); `G24` EBITDA; `G25` Enterprise Value (EV); `G26` Equity Value; `G27` Valuation multiples
- Real Estate: 7 link(s) — `real-estate.z3.10` The Real Estate Tax Shield; `real-estate.z5.3` NAV & the Public-Private Valuation Gap; `real-estate.z5.6` The Real Estate Career & Where Real Estate Is Heading; `G223` The REIT (real estate investment trust); `G225` The sponsor & the joint venture (JV); `G232` The real estate cycle
- Asset Management: 5 link(s) — `asset-management.z2.5` Value Investing; `G137` Passive vs. active investing; `G138` The index fund; `G140` The benchmark; `G149` Style & the style box
- Hedge Funds: 5 link(s) — `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes; `G127` Market cycles & the pendulum; `hedge-funds.z2.4` Global Macro Defined
- Information Technology (Sector): 5 link(s) — `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40; `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle; `G293` Zero marginal cost & the economics of software (Z1.2)
- Equity Research: 4 link(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `G191` Critical factors (the stock's swing factors)
- Private Credit: 4 link(s) — `private-credit.z2.13` Infrastructure Debt; `G64` Business Development Company (BDC); `G70` Spread / Credit margin
- Fixed Income: 3 link(s) — `fixed-income.z3.7` Corporate Bonds; `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond; `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- Financials (Sector): 2 link(s) — `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks; `G286` Net interest margin (NIM) (Z1.1)
- Venture Capital: 2 link(s) — `G209` Pro-rata rights, reserves & follow-on strategy; `G216` The venture platform & the partnership

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Consumer Discretionary (Sector): 4 link(s) — `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1); `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset; `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Equity Research: 1 link(s) — `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road
- Private Credit: 1 link(s) — `sector-energy.z2.2` Midstream: The Toll Road & the MLP
- Information Technology (Sector): 1 link(s) — `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset

**Not linked in either direction:** Wealth Management.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G20` LPA (Limited Partnership Agreement) ↔ `G306` The master limited partnership (MLP) (Z2.2); `G70` Spread / Credit margin ↔ `G307` The crack spread (the refining margin) (Z2.3); `G209` Pro-rata rights, reserves & follow-on strategy ↔ `G305` Proved reserves & the depleting producing asset (Z2.1); `G216` The venture platform & the partnership ↔ `G306` The master limited partnership (MLP) (Z2.2); `G225` The sponsor & the joint venture (JV) ↔ `G306` The master limited partnership (MLP) (Z2.2); `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) ↔ `G307` The crack spread (the refining margin) (Z2.3); `G286` Net interest margin (NIM) (Z1.1) ↔ `G307` The crack spread (the refining margin) (Z2.3)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G304 | The petroleum value chain (upstream · midstream · downstream) (Z1.1) | The four-link physical chain — find, move, refine, service — that is the four ways to invest in energy. | sector-energy.z1.1 | 0 |
| G305 | Proved reserves & the depleting producing asset (Z2.1) | The volume of hydrocarbons a firm can profitably extract; a wasting asset it must continually replace. | sector-energy.z2.1 | 0 |
| G306 | The master limited partnership (MLP) (Z2.2) | A publicly traded pass-through partnership (units + K-1) built for stable, fee-based midstream cash flow. | sector-energy.z2.2 | 0 |
| G307 | The crack spread (the refining margin) (Z2.3) | The dollar margin between refined-product prices and the crude cracked into them — refining's signature number. | sector-energy.z2.3 | 0 |
| G308 | The oil price: benchmarks & how crude is priced (Z3.1) | How the price is made — WTI/Brent/Henry Hub, physical vs paper, and the cost curve where the marginal barrel sets it. | sector-energy.z3.1 | 0 |
| G309 | OPEC, spare capacity & the swing producer (Z3.3) | The producer cartel that steers supply, its spare-capacity shock absorber, and the swing producer who moves the marginal barrel. | sector-energy.z3.3 | 0 |
| G310 | Normalized (mid-cycle) earnings & cyclical valuation (Z4.1) | Valuing a cyclical on through-the-cycle prices, never the spot print. | sector-energy.z4.1 | 1 |
| G311 | Reserve-based valuation & the reserves disclosures (Z4.2) | The reserves-specific books — the tax-inclusive standardized measure (distinct from pre-tax PV-10), units-of-production DD&A, the replacement scoreboard — plus RBL credit. | sector-energy.z4.2 | 0 |
| G312 | The national oil company (NOC) & resource nationalism (Z5.1) | State-owned producers controlling a dominant share of global proved reserves and a substantial share of production; the petrostate whose budget and statecraft ride the barrel. | sector-energy.z5.1 | 0 |
| G313 | The energy transition & stranded assets (Z5.2) | Energy's unique demand-peak question and the reserves it may strand — taught as mechanism-and-tension, not forecast. | sector-energy.z5.2 | 0 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 Powering Everything, Pricing Nothing | 2 | 100% | 0% | 50% | 100% | 100% | 100% | 50% | 100% |
| Zone 2 Four Businesses Along One Barrel's Journey | 4 | 75% | 50% | 50% | 100% | 100% | 100% | 75% | 50% |
| Zone 3 The Price, the Cycle & the Cartel | 3 | 100% | 67% | 67% | 100% | 100% | 100% | 100% | 100% |
| Zone 4 Going Deeper: Analyzing One | 2 | 0% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Zone 5 The State, the Sunset & the New Map | 2 | 100% | 50% | 50% | 100% | 100% | 100% | 100% | 50% |
| **Module** | 13 | 77% | 54% | 62% | 100% | 100% | 100% | 85% | 77% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- **Yergin:** `Z5.2` (Yergin Ch. 41–45)

**Nodes with no inline attribution (MISSING):** 12/13: Z1.1, Z1.2, Z2.1, Z2.2, Z2.3, Z2.4, Z3.1, Z3.2, Z3.3, Z4.1, Z4.2, Z5.1.

**Dossier sources (DERIVED coverage class from dossier evidence; see `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`):**

| Source | Author | Type | Coverage | Evidence |
|---|---|---|---|---|
| ConocoPhillips Form 10-K (FY2025) | ConocoPhillips | regulatory filing (Form 10-K) | deep | Evidence score 5: extraction status ['clean'], 84 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Energy (Vaclav Smil) | Vaclav Smil | popular science / energy systems | deep | Evidence score 4: extraction status ['partial'], 40 concept-inventory row(s) citing this source, 34 chapter/section heading(s) recovered, no dedicated extract file. |
| Energy: A Beginner's Guide | Vaclav Smil | popular science / energy primer | deep | Evidence score 4: extraction status ['partial'], 44 concept-inventory row(s) citing this source, 31 chapter/section heading(s) recovered, no dedicated extract file. |
| Enterprise Products Partners L.P. Form 10-K (FY2025) | Enterprise Products Partners L.P. | regulatory filing (Form 10-K) | deep | Evidence score 5: extraction status ['clean'], 78 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Exxon Mobil Corporation Form 10-K (FY2025) | Exxon Mobil Corporation | regulatory filing (Form 10-K) | deep | Evidence score 5: extraction status ['clean'], 82 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| How the World Really Works | Vaclav Smil | popular science / energy systems | deep | Evidence score 4: extraction status ['partial'], 43 concept-inventory row(s) citing this source, 14 chapter/section heading(s) recovered, no dedicated extract file. |
| Oil 101 | Morgan Downey | practitioner guide / industry primer | unknown | Insufficient parseable evidence to classify coverage reliably. |
| Oil Company Crisis: Managing Structure, Profitability and Growth | Nick Antill and Robert Arnott | academic / practitioner monograph (OIES SP15) | deep | Evidence score 4: extraction status ['partial'], 53 concept-inventory row(s) citing this source, 6 chapter/section heading(s) recovered, no dedicated extract file. |
| Oil: A Beginner's Guide | Vaclav Smil | popular science / energy primer | deep | Evidence score 4: extraction status ['partial'], 70 concept-inventory row(s) citing this source, 27 chapter/section heading(s) recovered, no dedicated extract file. |
| SLB N.V. (SLB Limited) Form 10-K (FY2025) | SLB N.V. (SLB Limited) | regulatory filing (Form 10-K) | deep | Evidence score 5: extraction status ['clean'], 50 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| The Economics of Oil and Gas | Xiaoyi Mu | textbook | deep | Evidence score 4: extraction status ['partial'], 106 concept-inventory row(s) citing this source, 15 chapter/section heading(s) recovered, no dedicated extract file. |
| The New Map: Energy, Climate, and the Clash of Nations | Daniel Yergin | narrative / geopolitics of energy | deep | Evidence score 4: extraction status ['partial'], 63 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| The Prize: The Epic Quest for Oil, Money & Power | Daniel Yergin | narrative / industry history | metadata_only | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |
| The World for Sale | Javier Blas and Jack Farchy | narrative / commodity trading history | deep | Evidence score 4: extraction status ['partial'], 46 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Valero Energy Corporation Form 10-K (FY2024) | Valero Energy Corporation | regulatory filing (Form 10-K) | deep | Evidence score 5: extraction status ['clean'], 48 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Valuation of International Oil Companies (Osmundsen et al. 2006) | Petter Osmundsen, Frank Asche, Bård Misund, and Klaus Mohn | academic journal article | deep | Evidence score 4: extraction status ['partial'], 27 concept-inventory row(s) citing this source, 5 chapter/section heading(s) recovered, no dedicated extract file. |
| Valuing Oil and Gas Companies | Nick Antill and Robert Arnott | practitioner valuation handbook | metadata_only | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |

## 8. Known limitations and gaps — DOCUMENTED

- `Z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel — `source`: oil101-extraction-poor — Oil 101, the market-plumbing primer, came in with broken OCR; the benchmark/curve/trading-plumbing detail is drawn from Mu Ch. 7 and The World for Sale and is sound, but citation depth on the physical-trading mechanics is lighter than Tier A intends. Severity: low-medium. (needed source: Oil 101)
- `Z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote — `source`: reserves-valuation-source-absent — Antill & Arnott's Valuing Oil and Gas Companies (the reserves-accounting/valuation handbook) was never supplied; PV-10 mechanics, successful-efforts-vs-full-cost nuance, and RBL detail are drafted from the COP/XOM 10-K disclosures, Mu, Osmundsen, the OIES monograph, and architect knowledge. Severity: medium. (needed source: Valuing Oil and Gas Companies)
- `Z5.2` The Energy Transition: The Sector Prices Its Own Sunset — `recency`: transition-recency — the pace and the peak-demand date are genuinely contested and post-cutoff-sensitive; the mechanism is grounded (Yergin Ch. 41–45, Smil), but the verdict is deliberately untaught. Severity: medium.

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

**Related M11 seam (no PC edit):** Reserve-based lending (RBL) — borrowing-base revolvers sized to PV of proved reserves, redetermined ~semi-annually — is taught inside `sector-energy.z4.2` / ★G311. When Private Credit gets an energy/RBL depth pass, back-link ★G305/★G311 rather than re-defining them. Mirror of M10's ARR-lending flag.

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 2 Architecture (54%) and 3 Mechanics (62%). Which nodes most need that content, and which sources supply it?
2. 12 of 13 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Investment Banking, Macro & Economics, Private Equity. It has no links with: Wealth Management. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 3 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/sector-energy/zones/`.

### Zone 1 — Powering Everything, Pricing Nothing

#### `sector-energy.z1.1` — What the Energy Sector Sells: The Barrel's Journey from Rock to Road

- local ID `Z1.1` · tag `global` · home of `G304` The petroleum value chain (upstream · midstream · downstream) (Z1.1)
- **Quick definition (DOCUMENTED):** The energy sector finds hydrocarbons underground and moves them, step by step, to the point of use — a physical value chain with four links: upstream (find & produce the barrel), midstream (transport & store it), downstream (refine it into fuels & sell them), and oilfield services (the contractors who enable the other three).

**Explainer (DOCUMENTED):**

- The barrel's journey — a molecule of crude from a reservoir two miles down, up a well (upstream), through a pipeline (midstream), into a refinery and out as gasoline (downstream), with a service company having drilled the well. The four segments are the four ways to invest in energy (★G304).
- The integrated major (ExxonMobil, the exhibit) owns the whole chain under one roof; pure-plays own one link (ConocoPhillips = upstream only, Valero = refining only). "Integrated" is the answer to "why is Exxon in every segment?" — it's a diversification-across-the-chain bet.
- The GICS boundary — read this before you mis-shelve a company. GICS "Energy" is hydrocarbons only (oil & gas). Renewables mostly aren't here: solar/wind equipment sits in IT/Industrials, and the power utilities (including the biggest renewables operator, NextEra) sit in Utilities, a separate sector. "Energy the sector" ≠ "energy in everyday speech."
- Why the sector exists at all (Smil's frame): modern civilization runs on the energy density of hydrocarbons and on four material pillars downstream of them; this is the honest counterweight to "it's all going away tomorrow," and it seeds Z5.2.
- The full cast the rest of the module introduces: the majors, the E&P independents, the midstream operators, the service contractors, the national oil companies that actually hold most of the world's barrels (Z5.1), and the traders who move paper barrels (Z3.1).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — (no author note could be attributed to this link)
- → `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill — “equity-research.z2.3 (the door — ER's hub for a commodity/cyclical producer; this node points back for the research craft) · Z2.1–Z2.4 (the chain, link by link) · sector-information-technology.z1.1 (the sibling "the sector is a stack of businesses" overview).” [INFERRED type: contrast / boundary]
- → `sector-energy.z2.2` Midstream: The Toll Road & the MLP — (no author note could be attributed to this link)
- → `sector-energy.z2.3` Downstream: Refining & the Crack Spread — (no author note could be attributed to this link)
- → `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig — “equity-research.z2.3 (the door — ER's hub for a commodity/cyclical producer; this node points back for the research craft) · Z2.1–Z2.4 (the chain, link by link) · sector-information-technology.z1.1 (the sibling "the sector is a stack of businesses" overview).” [INFERRED type: contrast / boundary]
- → `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between *(module: Information Technology (Sector))* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 4 node(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `sector-energy.z2.2` Midstream: The Toll Road & the MLP; `sector-energy.z2.3` Downstream: Refining & the Crack Spread; `sector-energy.z5.1` Oil & the State: NOCs, Petrostates & Energy Security

**Real-world layer (DOCUMENTED):** ExxonMobil 10-K (integrated exhibit); Smil energy-density frame; GICS Energy boundary.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `sector-energy.z1.2` — The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset

- local ID `Z1.2` · tag `core`
- **Quick definition (DOCUMENTED):** Every energy producer sells a commodity it cannot price — a barrel is a barrel, so the market sets the price and the firm takes it — and it sells that barrel out of an asset that depletes as it produces. Those two facts, together, drive almost everything else in the sector.

**Explainer (DOCUMENTED):**

- Price-taker, defined by contrast. Hold this node next to sector-IT's ★G293: software's marginal cost is ~zero and the vendor sets price; a barrel's price is set by a global market and the producer accepts it. Comparable crude grades are priced relative to benchmarks (WTI, Brent), with realized prices adjusted for quality, location, transportation, and contract terms — so Exxon and a tiny independent do not pocket identical dollars per barrel, but neither can independently set the market price of commodity output. There is no pricing power to be had.
- The brutal consequence: the only durable competitive edge is cost position. If you can't set price, you win by being the lowest-cost barrel — the producer who still makes money when the price falls survives every cycle. This is why "where are you on the cost curve" (Z3.1) is the sector's master question, and why "moat" here means cheap, not differentiated.
- The depleting asset. A software company's product doesn't disappear when sold; an oil field does. Every producing well declines from its first day, so a producer must keep spending just to keep output flat — the treadmill made explicit in Z2.1 and scored in Z4.2. Value lives in a wasting resource, which is why energy valuation (Z4.1) can't assume a perpetuity.
- Capital intensity + long lead times. Megaprojects cost billions and take years from sanction to first oil; capital committed at a high price arrives into a market that may have turned — the seed of the supply-lag cycle (Z3.2).
- Put together — no pricing power, a wasting asset, huge slow capital — and you get a business whose fortunes are dominated by one exogenous variable, the price, which is why Zone 3 is about how that price is made and how it cycles.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `G293` Zero marginal cost & the economics of software (Z1.2) *(module: Information Technology (Sector))* — “sector-information-technology.z1.2 (★G293 — the deliberate economic opposite) · Z2.1 (the depleting-asset treadmill, shown) · Z3.1 (the cost curve — where "cost position" becomes a diagram) · Z3.2 (the cycle these economics generate) · equity-research.z2.3 (the commodity-producer lens).” [INFERRED type: causal]
- → `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill — “sector-information-technology.z1.2 (★G293 — the deliberate economic opposite) · Z2.1 (the depleting-asset treadmill, shown) · Z3.1 (the cost curve — where "cost position" becomes a diagram) · Z3.2 (the cycle these economics generate) · equity-research.z2.3 (the commodity-producer lens).” [INFERRED type: causal]
- → `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel — “sector-information-technology.z1.2 (★G293 — the deliberate economic opposite) · Z2.1 (the depleting-asset treadmill, shown) · Z3.1 (the cost curve — where "cost position" becomes a diagram) · Z3.2 (the cycle these economics generate) · equity-research.z2.3 (the commodity-producer lens).” [INFERRED type: causal]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “sector-information-technology.z1.2 (★G293 — the deliberate economic opposite) · Z2.1 (the depleting-asset treadmill, shown) · Z3.1 (the cost curve — where "cost position" becomes a diagram) · Z3.2 (the cycle these economics generate) · equity-research.z2.3 (the commodity-producer lens).” [INFERRED type: causal]
- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 3 node(s) — `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win; `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill; `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel

**Real-world layer (DOCUMENTED):** Price-taker vs. software pricing-power contrast; depleting-asset treadmill.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road (zone_order)

### Zone 2 — Four Businesses Along One Barrel's Journey

#### `sector-energy.z2.1` — Upstream: The Treasure Hunt on a Treadmill

- local ID `Z2.1` · tag `global` · home of `G305` Proved reserves & the depleting producing asset (Z2.1)
- **Quick definition (DOCUMENTED):** Upstream — exploration & production (E&P) — finds hydrocarbons and produces them. Its economic heart is its proved reserves: engineering and economic estimates of the oil & gas it can profitably extract — a depleting resource base that shrinks with every barrel produced and must be continually replaced.

**Explainer (DOCUMENTED):**

- Reserves, graded by certainty. Proved (1P) reserves are ~reasonably certain to be produced; add probable for 2P, possible for 3P. These are SEC-governed estimates disclosed in supplemental oil-and-gas information — not a standalone line item that books the barrels themselves onto the balance sheet. What appears on the balance sheet are capitalized oil-and-gas property costs; the reserve estimates drive depletion, impairment, valuation, and disclosures such as the standardized measure (Z4.2). Reserves are still the closest thing the sector has to invisible inventory (★G305).
- The treadmill (the sector's signature dynamic). Every well's output declines from day one (steeply for shale — often 60–70% in year one). So a producer must find or buy new reserves just to keep production flat — running to stand still. Whether it's winning is the reserve-replacement question, scored in Z4.2.
- Unit economics. Volumes are quoted in boe (barrels of oil equivalent; gas converted at ~6 mcf : 1 barrel). A producer's per-barrel profitability is its netback — realized price minus the lifting, transport & production costs to get that barrel sold (folded here; the number that makes cost position concrete).
- The shale revolution (Yergin). Horizontal drilling + hydraulic fracturing turned upstream from decade-long megaprojects into short-cycle manufacturing — wells drilled in weeks, output in months. This made US shale the world's fast-responding supplier and reshaped the whole cycle and OPEC's problem (Z3.2/Z3.3). Fracking is taught here as the technology and in Z3.2 as the consequence — no separate global.
- Who owns the barrel (fiscal-systems orbit). Under a concession/royalty regime the company owns the production and pays a royalty; under a production-sharing contract the state owns it and the company earns a share of output. This determines how much of the barrel the investor actually captures — deepened only as needed.
- Two one-liners. These E&P "independents" (pure upstream, no refining) are not ★G195's independent broker-dealers; the mineral "royalty" interest here rhymes with but isn't private-credit.z2.9's royalty/IP financing. And "reserves" here means hydrocarbons in the ground — not ★G209's VC follow-on dry powder set aside for later rounds.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G209` Pro-rata rights, reserves & follow-on strategy *(module: Venture Capital)* — “★G209 (disambiguation — the other "reserves") · Z1.2 (the depleting asset, now concrete) · Z4.2 (reserve disclosures, DD&A & the replacement scoreboard) · Z3.2 (shale as the cycle's new swing factor) · private-equity.z2.27 (Real-Assets PE — "natural resources" is upstream).” [INFERRED type: causal, contrast / boundary]
- → `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset — “★G209 (disambiguation — the other "reserves") · Z1.2 (the depleting asset, now concrete) · Z4.2 (reserve disclosures, DD&A & the replacement scoreboard) · Z3.2 (shale as the cycle's new swing factor) · private-equity.z2.27 (Real-Assets PE — "natural resources" is upstream).” [INFERRED type: causal, contrast / boundary]
- → `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote — “★G209 (disambiguation — the other "reserves") · Z1.2 (the depleting asset, now concrete) · Z4.2 (reserve disclosures, DD&A & the replacement scoreboard) · Z3.2 (shale as the cycle's new swing factor) · private-equity.z2.27 (Real-Assets PE — "natural resources" is upstream).” [INFERRED type: causal, contrast / boundary]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “★G209 (disambiguation — the other "reserves") · Z1.2 (the depleting asset, now concrete) · Z4.2 (reserve disclosures, DD&A & the replacement scoreboard) · Z3.2 (shale as the cycle's new swing factor) · private-equity.z2.27 (Real-Assets PE — "natural resources" is upstream).” [INFERRED type: causal, contrast / boundary]
- → `private-equity.z2.27` Real Assets PE *(module: Private Equity)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 5 node(s) — `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road; `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset; `sector-energy.z2.3` Downstream: Refining & the Crack Spread; `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig; `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote

**Real-world layer (DOCUMENTED):** ConocoPhillips 10-K (pure upstream); Mu Ch. 2–3; Yergin shale chapters.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset (zone_order)

#### `sector-energy.z2.2` — Midstream: The Toll Road & the MLP

- local ID `Z2.2` · tag `global` · home of `G306` The master limited partnership (MLP) (Z2.2)
- **Quick definition (DOCUMENTED):** Midstream moves and stores hydrocarbons — pipelines, storage, gathering & processing — and charges a fee for the service, not a bet on the commodity. Much of it was built inside a distinctive pass-through vehicle, the MLP.

**Explainer (DOCUMENTED):**

- The toll-road model. A pipeline earns a fee per barrel shipped, often under take-or-pay contracts (the shipper pays for reserved capacity whether it ships or not). So midstream cash flows track throughput and contracts, not the oil price — the least commodity-exposed link in the chain, and the reason it reads like infrastructure.
- The MLP, defined. A master limited partnership (★G306) is a publicly traded partnership: qualifying MLPs are generally treated as partnerships for U.S. federal income-tax purposes, so they normally avoid federal entity-level income tax and pass taxable income through to unitholders, who own units (not shares) and receive a K-1 (not a 1099). Built for stable, high-payout, fee-based cash — midstream's natural home.
- Why it's the fourth "partnership" (disambiguation). The MLP is public and pass-through — unlike the private LP/LPA fund world (★G7/★G20), the VC firm-partnership (★G216), and the RE JV (★G225). The K-1/units combination is the tell.
- The MLP's tradeoff and the de-MLPing wave. Tax efficiency comes with complexity (K-1s deter many investors; limited eligibility in many broad corporate equity indexes, even though dedicated MLP and energy-infrastructure indexes exist), so a wave of MLPs rolled up into C-corps for a broader investor base — a live structuring debate, not a settled fact.
- Coverage & distributions (orbit). The metric that matters is distribution coverage — cash flow relative to the payout — because the vehicle's promise is the distribution; thin coverage is the midstream warning light. Midstream sits beside the REIT (★G223) and the BDC (★G64) as the third pass-through vehicle.
- The credit kinship. Fee-based, contracted, asset-heavy cash flows are exactly what infrastructure debt lends against — midstream is private-credit.z2.13's live exhibit.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G20` LPA (Limited Partnership Agreement) *(module: Private Equity)* — “★G20 · ★G216 · ★G225 (disambiguation — the four-way "partnership" family) · ★G223 / ★G64 (the REIT & BDC — the other pass-through vehicles; midstream is the third) · private-credit.z2.13 (infrastructure debt — its natural lender) · Z1.1 (the chain's middle link).” [INFERRED type: causal, contrast / boundary]
- → `G216` The venture platform & the partnership *(module: Venture Capital)* — “★G20 · ★G216 · ★G225 (disambiguation — the four-way "partnership" family) · ★G223 / ★G64 (the REIT & BDC — the other pass-through vehicles; midstream is the third) · private-credit.z2.13 (infrastructure debt — its natural lender) · Z1.1 (the chain's middle link).” [INFERRED type: causal, contrast / boundary]
- → `G225` The sponsor & the joint venture (JV) *(module: Real Estate)* — “★G20 · ★G216 · ★G225 (disambiguation — the four-way "partnership" family) · ★G223 / ★G64 (the REIT & BDC — the other pass-through vehicles; midstream is the third) · private-credit.z2.13 (infrastructure debt — its natural lender) · Z1.1 (the chain's middle link).” [INFERRED type: causal, contrast / boundary]
- → `G223` The REIT (real estate investment trust) *(module: Real Estate)* — “★G20 · ★G216 · ★G225 (disambiguation — the four-way "partnership" family) · ★G223 / ★G64 (the REIT & BDC — the other pass-through vehicles; midstream is the third) · private-credit.z2.13 (infrastructure debt — its natural lender) · Z1.1 (the chain's middle link).” [INFERRED type: causal, contrast / boundary]
- → `G64` Business Development Company (BDC) *(module: Private Credit)* — “★G20 · ★G216 · ★G225 (disambiguation — the four-way "partnership" family) · ★G223 / ★G64 (the REIT & BDC — the other pass-through vehicles; midstream is the third) · private-credit.z2.13 (infrastructure debt — its natural lender) · Z1.1 (the chain's middle link).” [INFERRED type: causal, contrast / boundary]
- → `private-credit.z2.13` Infrastructure Debt *(module: Private Credit)* — (no author note could be attributed to this link)
- → `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road — “★G20 · ★G216 · ★G225 (disambiguation — the four-way "partnership" family) · ★G223 / ★G64 (the REIT & BDC — the other pass-through vehicles; midstream is the third) · private-credit.z2.13 (infrastructure debt — its natural lender) · Z1.1 (the chain's middle link).” [INFERRED type: causal, contrast / boundary]

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z2.13` Infrastructure Debt; `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road

**Real-world layer (DOCUMENTED):** Enterprise Products Partners 10-K (midstream MLP); Mu Ch. 4.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill (zone_order); `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road (connects_to_hint)

#### `sector-energy.z2.3` — Downstream: Refining & the Crack Spread

- local ID `Z2.3` · tag `global` · home of `G307` The crack spread (the refining margin) (Z2.3)
- **Quick definition (DOCUMENTED):** Downstream refines crude into finished products — gasoline, diesel, jet fuel — and sells them. Its signature economics are the crack spread: the margin between what the products fetch and what the crude costs.

**Explainer (DOCUMENTED):**

- The crack spread, defined. Refiners buy crude and sell products; their profit is the spread between the two (★G307). It's quoted as a benchmark 3:2:1 crack (3 barrels of crude → 2 of gasoline + 1 of distillate), with regional and product variants — the single number that tells you whether refining is minting money or bleeding.
- The counterintuitive exposure (why this segment is not upstream). Crude is the refiner's raw-material cost, so a refiner can make more money when oil falls — the opposite of a producer. Downstream is a partial natural hedge to upstream, which is one reason integrated majors (Z1.1) hold both.
- Throughput & utilization. A refinery is a high-fixed-cost plant; profitability turns on running it full (utilization %) and on throughput (barrels processed) — the operating KPIs Valero (the exhibit) reports.
- Complexity (the moat that exists here). A refinery's complexity (Nelson index) is its ability to crack cheap, heavy, sour crude into valuable light products; complex refiners earn a structural margin edge. This "complexity" is refining-specific — not the corpus's generic use of the word.
- The transition toehold. Refiners are converting some capacity to renewable diesel (Valero's pivot) — the downstream face of Z5.2.
- Disambiguation. The crack spread joins the credit-spread family (★G70/★G277/★G286) as a fourth, unrelated "spread" — a physical processing margin, not a yield gap; distinct again from the IB underwriting spread (★G103).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G70` Spread / Credit margin *(module: Private Credit)* — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).” [INFERRED type: contrast / boundary]
- → `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) *(module: Fixed Income)* — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).” [INFERRED type: contrast / boundary]
- → `G286` Net interest margin (NIM) (Z1.1) *(module: Financials (Sector))* — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).” [INFERRED type: contrast / boundary]
- → `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).” [INFERRED type: contrast / boundary]
- → `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).” [INFERRED type: contrast / boundary]
- → `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 1 node(s) — `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road

**Real-world layer (DOCUMENTED):** Valero 10-K (refining); Mu Ch. 5 (crack spread, complexity).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z2.2` Midstream: The Toll Road & the MLP (zone_order); `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road (connects_to_hint); `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill (connects_to_hint)

#### `sector-energy.z2.4` — Oilfield Services: Selling Picks & Shovels by the Rig

- local ID `Z2.4` · tag `core`
- **Quick definition (DOCUMENTED):** Oilfield-service companies don't own barrels — they drill the wells, frack the rock, and run the equipment for the producers who do. Their revenue is the producers' spending, which makes them the highest-torque way to play the cycle.

**Explainer (DOCUMENTED):**

- Derivative demand (the whole thesis). A service company (SLB, the exhibit) sells into E&P capital budgets — so its top line is literally the sum of everyone else's capex. It doesn't take price on oil directly; it takes price on activity.
- Why it feels the cycle first and worst. When oil drops, producers cut capex immediately — the cheapest, fastest lever — so service revenue falls further and faster than producer revenue (roughly 2× the amplitude). Services are the cycle's accelerator, which is exactly why the module puts them next to Zone 3.
- The dashboard KPI you've already met. The rig count — how many rigs are actively drilling — is the real-time gauge of service demand, and it's the KPI equity-research.z2.3 already names for this sector. Day rates and equipment utilization complete the read.
- The transition pivot. SLB rebranded from "Schlumberger" and pushed into new-energy services (carbon capture, geothermal, lithium) — the service model applied to the energy transition (Z5.2).
- Why this node mints nothing. Like sector-IT's IT-services node, oilfield services is a business model, not a term-of-art — its cyclicality is ★G127/★G237 with extra beta, its KPI is ER's, its demand is upstream's. Homing a global here would pad the count; the honest move is to teach it on inherited machinery.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill — “Z2.1 (its customers — the E&P capex it lives on) · Z3.2 (the cycle, amplified) · equity-research.z2.3 (the rig-count KPI) · ★G127 / ★G237 (the cycle it levers) · Z5.2 (the services pivot).” [INFERRED type: causal]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “Z2.1 (its customers — the E&P capex it lives on) · Z3.2 (the cycle, amplified) · equity-research.z2.3 (the rig-count KPI) · ★G127 / ★G237 (the cycle it levers) · Z5.2 (the services pivot).” [INFERRED type: causal]
- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — (no author note could be attributed to this link)
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “Z2.1 (its customers — the E&P capex it lives on) · Z3.2 (the cycle, amplified) · equity-research.z2.3 (the rig-count KPI) · ★G127 / ★G237 (the cycle it levers) · Z5.2 (the services pivot).” [INFERRED type: causal]
- → `G237` The business cycle (Z1.6) *(module: Macro & Economics)* — “Z2.1 (its customers — the E&P capex it lives on) · Z3.2 (the cycle, amplified) · equity-research.z2.3 (the rig-count KPI) · ★G127 / ★G237 (the cycle it levers) · Z5.2 (the services pivot).” [INFERRED type: causal]
- → `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset — “Z2.1 (its customers — the E&P capex it lives on) · Z3.2 (the cycle, amplified) · equity-research.z2.3 (the rig-count KPI) · ★G127 / ★G237 (the cycle it levers) · Z5.2 (the services pivot).” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road; `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know

**Real-world layer (DOCUMENTED):** SLB 10-K (oilfield services); ER Z2.3 rig-count KPI.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z2.3` Downstream: Refining & the Crack Spread (zone_order); `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill (connects_to_hint)

### Zone 3 — The Price, the Cycle & the Cartel

#### `sector-energy.z3.1` — How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel

- local ID `Z3.1` · tag `global` · home of `G308` The oil price: benchmarks & how crude is priced (Z3.1)
- **Quick definition (DOCUMENTED):** The oil price isn't one number handed down — it's made, in physical and paper markets, around a handful of benchmarks, and it gravitates to the cost of the marginal barrel: the most expensive barrel the world needs to pump to meet demand.

**Explainer (DOCUMENTED):**

- The benchmarks. WTI (US light crude, priced at Cushing, Oklahoma) and Brent (international waterborne crude) are the two oil references; Henry Hub is the US natural-gas benchmark (★G308). The load-bearing distinction: oil is a global price (it ships anywhere, so one world price rules), while gas is regional (hard to move without liquefaction, so US, European, and Asian gas prices diverge) — which is why LNG matters and why gas isn't just "cheap oil."
- Physical vs paper. The price you see is set as much in futures (NYMEX) as in physical cargoes — far more oil trades on paper than is ever delivered (Blas & Farchy's "paper barrels"). The futures curve can be contango (future price above spot — storage economics) or backwardation (spot above future — scarcity now). Contango/backwardation and the mechanics of the curve are named here but belong to a future derivatives module — not taught in depth.
- The cost curve (the sector's master diagram). Stack the world's supply from cheapest to dearest: Gulf/Saudi barrels at the bottom (single-digit-to-teens $/bbl lifting cost), then Russia and conventional fields, US shale in the middle, and deepwater, oil sands & Arctic at the top. Demand draws a vertical line; where it crosses the curve is the marginal barrel, and that barrel's cost anchors the price. This is Z1.2's "cost position" made visual — and it's why the low-cost producer is unkillable.
- Why the price is so violent. Short-run demand is inelastic (you can't stop commuting when gasoline spikes; you can't instantly electrify a truck fleet) and short-run supply is inelastic too (barrels take time). So a small supply-demand gap forces a large price move to clear the market — the mechanical root of the cycle in Z3.2.
- The gauges. Inventories (are stocks building or drawing?) and spare capacity (Z3.3) are the two dials analysts read to see which way the imbalance — and the price — is tilting.
- Priced in dollars. Crude is quoted and settled in USD, so the dollar's level is an input to the oil price — the seam into macro-economics.z5.5.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset — “Z1.2 (cost position → the cost curve) · Z3.2 (inelasticity → the cycle) · Z3.3 (spare capacity — the cartel's lever on this price) · macro-economics.z5.5 (the dollar that prices oil) · hedge-funds.z2.4 / z2.5 (macro desks trading the benchmark).” [INFERRED type: causal, application]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “Z1.2 (cost position → the cost curve) · Z3.2 (inelasticity → the cycle) · Z3.3 (spare capacity — the cartel's lever on this price) · macro-economics.z5.5 (the dollar that prices oil) · hedge-funds.z2.4 / z2.5 (macro desks trading the benchmark).” [INFERRED type: causal, application]
- → `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer — “Z1.2 (cost position → the cost curve) · Z3.2 (inelasticity → the cycle) · Z3.3 (spare capacity — the cartel's lever on this price) · macro-economics.z5.5 (the dollar that prices oil) · hedge-funds.z2.4 / z2.5 (macro desks trading the benchmark).” [INFERRED type: causal, application]
- → `macro-economics.z5.5` Reserve Currencies & the Dollar System *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `hedge-funds.z2.4` Global Macro Defined *(module: Hedge Funds)* — (no author note could be attributed to this link)
- → `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes *(module: Hedge Funds)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 2 node(s) — `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset; `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer

**Real-world layer (DOCUMENTED):** Mu Ch. 7; Blas & Farchy paper barrels; WTI/Brent/Henry Hub.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — oil101-extraction-poor — Oil 101, the market-plumbing primer, came in with broken OCR; the benchmark/curve/trading-plumbing detail is drawn from Mu Ch. 7 and The World for Sale and is sound, but citation depth on the physical-trading mechanics is lighter than Tier A intends. Severity: low-medium. (needed source: Oil 101)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig (zone_order); `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset (connects_to_hint)

#### `sector-energy.z3.2` — The Oil Cycle: Boom, Bust & the Machinery You Already Know

- local ID `Z3.2` · tag `core`
- **Quick definition (DOCUMENTED):** Energy is a cyclical sector, and its cycle is not a new object — it's the corpus's cycle machinery with a commodity accent: high prices summon capital, capital summons supply years too late, the glut breaks the price, and underinvestment sows the next shortage.

**Explainer (DOCUMENTED):**

- The loop, built on inherited parts. A high price → a capex boom → new supply that arrives years later (a deepwater project sanctioned today produces late this decade — this is ★G232's supply-lag structure, borrowed wholesale from real estate) → oversupply → price crash → capex slashed → underinvestment → eventual shortage → recovery. Same pendulum as ★G127, same lag as ★G232.
- Demand rides the business cycle. Oil demand tracks industrial activity and mobility, so recessions gut it — the demand side is ★G237, no new teaching required. The cycle is supply lag × demand swing.
- Credit is the amplifier. Cheap capital in the boom over-funds marginal (often shale) producers; when the price breaks, the leverage detonates — the 2015–16 E&P high-yield bust is ★G255 wearing a hard hat. The financeability of drilling is part of the cycle.
- Shale bent the cycle. Short-cycle shale (Z2.1) responds in months, not years, so US producers now act as a fast swing supply that caps price spikes and shortens cycles — a genuine structural change to the old megaproject rhythm, not just another turn.
- Capital discipline — the current regime. After destroying capital from 2014–2020, the majors and E&Ps switched from drill-for-growth to return-the-cash — dividends and buybacks (★G42), production held flat on purpose. Whether this "discipline" survives the next high price is the sector's live question (also Z4.1). Taught at node level; below the backlog bar to mint.
- The macro seam (never re-taught). The oil→inflation→rates transmission lives in Macro (z3.7 stagflation, z3.3 cost-push, z1.8 AS shift, ★G252/★G253/★G259). Z3.2 supplies the supply-side half — why the barrel got scarce — and back-links; it does not restate the canon.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).” [INFERRED type: causal]
- → `G237` The business cycle (Z1.6) *(module: Macro & Economics)* — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).” [INFERRED type: causal]
- → `G232` The real estate cycle *(module: Real Estate)* — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).” [INFERRED type: causal]
- → `G255` The credit cycle (Z4.1) *(module: Macro & Economics)* — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).” [INFERRED type: causal]
- → `macro-economics.z3.7` Stagflation & Supply Shocks *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `G42` Dilution *(module: Private Equity)* — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).” [INFERRED type: causal]
- → `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).” [INFERRED type: causal]
- → `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes *(module: Hedge Funds)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 8 node(s) — `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset; `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill; `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig; `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel; `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer; `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels; `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote; `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset

**Real-world layer (DOCUMENTED):** Yergin shale & 2020 demand collapse; 2015–16 E&P HY bust; capital-discipline regime.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel (zone_order); `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig (connects_to_hint)

#### `sector-energy.z3.3` — OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer

- local ID `Z3.3` · tag `global` · home of `G309` OPEC, spare capacity & the swing producer (Z3.3)
- **Quick definition (DOCUMENTED):** Oil is not a free market. A producer cartel — OPEC, now OPEC+ with Russia — coordinates output to steer the price, and its ability to do so rests on spare capacity: idle production it can switch on or off.

**Explainer (DOCUMENTED):**

- What OPEC is and does. A group of producing states (Saudi Arabia the anchor) that sets production quotas to manage supply, controlling a large share of world output and nearly all the world's usable spare capacity (★G309). OPEC+ extended the tent to Russia and others. This is the "visible hand" that makes energy unlike a textbook commodity market.
- Spare capacity — the shock absorber. The barrels a country could produce but isn't (overwhelmingly Saudi) are the global buffer: released, they cap a spike; withheld, they defend a price. Spare capacity is the single most-watched supply gauge (the other dial to Z3.1's inventories).
- The swing producer. Whoever holds spare capacity can move the marginal barrel and thus the price — historically Saudi Arabia, increasingly contested by US shale's short-cycle swing (Z3.2). Two swing forces now share the wheel.
- The cartel's inherent flaw. Quotas only work if members honor them, and the incentive is always to cheat (pump over quota while others restrain) — the classic cartel instability that periodically cracks OPEC discipline.
- Price war vs price defense (the strategic switch). OPEC oscillates between defending price (cut output) and defending market share (pump hard to drive high-cost rivals out) — the 1986, 2014 and 2020 episodes were partly aimed at bankrupting US shale. Yergin's oil-shock and price-war history is the narrative spine.
- Why an analyst tracks it. OPEC meeting outcomes are a standing critical factor (★G191) for any energy forecast — a scheduled, market-moving supply decision no other sector has an equivalent of.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel — “Z3.1 (spare capacity → the price it sets) · Z3.2 (OPEC vs shale — the two swing forces steering the cycle) · ★G191 (the critical-factor logic OPEC-watching plugs into) · Z5.1 (OPEC members are petrostates & NOCs — the geopolitical face) · macro-economics.z3.7 (OPEC supply cuts as the archetypal supply shock).” [INFERRED type: causal]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “Z3.1 (spare capacity → the price it sets) · Z3.2 (OPEC vs shale — the two swing forces steering the cycle) · ★G191 (the critical-factor logic OPEC-watching plugs into) · Z5.1 (OPEC members are petrostates & NOCs — the geopolitical face) · macro-economics.z3.7 (OPEC supply cuts as the archetypal supply shock).” [INFERRED type: causal]
- → `G191` Critical factors (the stock's swing factors) *(module: Equity Research)* — “Z3.1 (spare capacity → the price it sets) · Z3.2 (OPEC vs shale — the two swing forces steering the cycle) · ★G191 (the critical-factor logic OPEC-watching plugs into) · Z5.1 (OPEC members are petrostates & NOCs — the geopolitical face) · macro-economics.z3.7 (OPEC supply cuts as the archetypal supply shock).” [INFERRED type: causal]
- → `sector-energy.z5.1` Oil & the State: NOCs, Petrostates & Energy Security — “Z3.1 (spare capacity → the price it sets) · Z3.2 (OPEC vs shale — the two swing forces steering the cycle) · ★G191 (the critical-factor logic OPEC-watching plugs into) · Z5.1 (OPEC members are petrostates & NOCs — the geopolitical face) · macro-economics.z3.7 (OPEC supply cuts as the archetypal supply shock).” [INFERRED type: causal]
- → `macro-economics.z3.7` Stagflation & Supply Shocks *(module: Macro & Economics)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 2 node(s) — `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel; `sector-energy.z5.1` Oil & the State: NOCs, Petrostates & Energy Security

**Real-world layer (DOCUMENTED):** Mu Ch. 7 OPEC history; Yergin price-war episodes; Saudi spare capacity.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know (zone_order); `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel (connects_to_hint)

### Zone 4 — Going Deeper: Analyzing One

#### `sector-energy.z4.1` — Valuing an Energy Company: Normalize the Cycle, Value the Barrels

- local ID `Z4.1` · tag `global` · home of `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1)
- **Quick definition (DOCUMENTED):** Energy valuation is standard valuation with two non-negotiable bends: you must normalize cyclical earnings to a mid-cycle price (never capitalize the spot print), and you must value a depleting asset base (the barrels run out, so no clean perpetuity).

**Explainer (DOCUMENTED):**

- Duplication guard (what this node does not re-teach). The DCF/WACC/comps/multiples toolkit (★G87–★G95, ★G24–★G27) and ER's process (z3.7/z3.8) are assumed, not repeated. This node adds only the commodity overlay.
- The cardinal sin: capitalizing the cycle. Spot earnings at a peak or trough are meaningless for valuation — a cyclical trough EPS looks like distress, a peak EPS looks like a growth stock. You normalize to mid-cycle: run a through-the-cycle price deck (a long-run assumption, not today's tape). This is ★G310, and it's the home the corpus's seven orphaned uses of "normalized earnings" were pointing at.
- The depleting-base problem → NAV thinking. A standard DCF assumes a going concern into perpetuity; an oil field depletes. So energy leans on NAV (net asset value) — value the reserves and assets and run them to exhaustion — the direct cousin of ★G235's NAV machinery and real-estate.z5.3's asset-value approach. EV/boe (enterprise value per barrel of reserves) is the quick asset-value yardstick.
- The sector's own multiples (Osmundsen). EV/DACF (debt-adjusted cash flow) is the headline energy multiple — it neutralizes the leverage and DD&A-method differences that make P/E incomparable across producers — alongside RoACE (return on average capital employed), the sector's signature return metric.
- Growth vs. returns (Antill & Arnott / OIES). Energy's chronic valuation argument: the market rewards capital discipline and returns over production growth — a lesson the sector relearned the hard way after 2014–2020, and the analytical face of the "capital discipline" regime in Z3.2.
- Style & rates. Energy is the market's standing deep-value / cyclical exhibit (★G149 + asset-management.z2.5) — low multiples, unloved at the trough, a value-investor hunting ground; and the discount-rate channel (★G259) applies as everywhere.
- Three dialects. Hold this node against its two siblings: Financials Z4.1 (the tools partly break), sector-IT Z4.1 (the tools work but inputs mislead), here (the tools work but you normalize the cycle and deplete the base). The contrast is the lesson.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G87` The valuation toolkit / "the three methodologies" *(module: Investment Banking)* — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- → `G88` Comparable companies analysis ("comps") *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G89` Precedent transactions analysis ("deal comps") *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G90` Discounted Cash Flow (DCF) *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G91` WACC (Weighted Average Cost of Capital) *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G92` Unlevered Free Cash Flow (UFCF) *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G93` Terminal value *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G94` Valuation football field *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G95` Equity Value ↔ Enterprise Value bridge *(module: Investment Banking)* — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- → `G24` EBITDA *(module: Private Equity)* — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — (no author note could be attributed to this link)
- → `G26` Equity Value *(module: Private Equity)* — (no author note could be attributed to this link)
- → `G27` Valuation multiples *(module: Private Equity)* — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- → `G235` NAV & the public-private valuation gap *(module: Real Estate)* — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- → `real-estate.z5.3` NAV & the Public-Private Valuation Gap *(module: Real Estate)* — (no author note could be attributed to this link)
- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `G149` Style & the style box *(module: Asset Management)* — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- → `asset-management.z2.5` Value Investing *(module: Asset Management)* — (no author note could be attributed to this link)
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”

**Referenced by (DERIVED):** 2 node(s) — `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `sector-energy.z5.2` The Energy Transition: The Sector Prices Its Own Sunset

**Real-world layer (DOCUMENTED):** Osmundsen EV/DACF & RoACE; Antill & Arnott OIES growth-vs-returns; Damodaran cyclical case via ER.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer (zone_order); `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know (connects_to_hint)

#### `sector-energy.z4.2` — Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote

- local ID `Z4.2` · tag `global` · home of `G311` Reserve-based valuation & the reserves disclosures (Z4.2)
- **Quick definition (DOCUMENTED):** Energy's financial statements carry disclosures no other sector has — a standardized value of the reserves, depreciation tied to depletion, and accounting-method choices that break comparability — and its credit rests on those same reserves.

**Explainer (DOCUMENTED):**

- The reserves disclosure (the standardized measure & PV-10). SEC/FASB rules require producers to report a standardized measure of discounted future net cash flows from proved reserves — using prescribed average prices, year-end costs, legislated tax rates (so future income taxes are included), and a 10% discount rate. PV-10 is a closely related non-GAAP figure that starts from the same cash-flow stack but is commonly presented before income taxes. Neither is fair value (the fixed-price rule makes both crude), but the standardized measure is the comparable supplemental anchor analysts start from (COP/XOM, the exhibits) — the core of ★G311.
- DD&A on units-of-production. Producers depreciate capitalized oil-and-gas costs as they produce — units-of-production DD&A depends on the depletable cost base, the applicable reserve denominator (typically proved developed reserves), and production, and it moves when costs are added, reserves are revised, properties are acquired, or impairments are taken — the accounting mirror of Z2.1's treadmill.
- Successful-efforts vs. full-cost (the comparability trap). Two SEC-permitted methods for capitalizing exploration cost; two otherwise-identical companies can report different earnings and asset bases depending on which they use. The analyst normalizes across the method before comparing — and watches impairments, the write-downs that hit when prices fall.
- The upstream scoreboard (the treadmill's report card — folded, not minted). Reserve-replacement ratio (did you replace >100% of what you produced?), finding-&-development (F&D) cost (what a new barrel cost to add), and the recycle ratio (netback ÷ F&D — is finding barrels actually profitable?). Plus hedging disclosures — how much of next year's production is price-locked.
- The credit handshake — fixed-income.z4.8 (the third and final leg of FI's deferral). FI's four-part corporate frame was deferred to the sector modules for banks (M8) and for "energy vs. utilities" (named in both z4.8 and z3.7); this closes it. The template applies — but on cyclical inputs. Unlike a bank (where the frame breaks), an energy producer is an ordinary corporate issuer — leverage, coverage, liquidity read normally. The catch is the inputs: run the ratios on mid-cycle (★G310) numbers, because lenders stress a price deck — a credit that's investment-grade at $80 crude is distressed at $40. The 2015–16 and 2020 E&P default waves are ★G255/Z3.2 made real.
- One novel structure — reserve-based lending (RBL). Upstream revolvers are sized to a borrowing base = the lender's PV of the borrower's proved reserves (★G305/★G311), redetermined ~semi-annually. When prices crash the borrowing base is cut precisely when the borrower most needs liquidity — a pro-cyclical squeeze (the 2015–16/2020 redetermination crunches). Midstream credit is the opposite temperament — it rides contract quality (take-or-pay counterparties), the direct kinship to private-credit.z2.13.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `fixed-income.z3.7` Corporate Bonds *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill — “fixed-income.z4.8 (the mandatory handshake — FI's deferral completed) · fixed-income.z3.7 (which named "energy" in the market's geography) · Z2.1 / ★G305 (reserves — the asset the books and the loans both rest on) · ★G310 (mid-cycle inputs) · ★G255 / Z3.2 (the default canon) · private-credit.z2.13 (midstream's infrastructure-debt lender).” [INFERRED type: causal]
- → `G305` Proved reserves & the depleting producing asset (Z2.1) — “fixed-income.z4.8 (the mandatory handshake — FI's deferral completed) · fixed-income.z3.7 (which named "energy" in the market's geography) · Z2.1 / ★G305 (reserves — the asset the books and the loans both rest on) · ★G310 (mid-cycle inputs) · ★G255 / Z3.2 (the default canon) · private-credit.z2.13 (midstream's infrastructure-debt lender).” [INFERRED type: causal]
- → `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1) — “fixed-income.z4.8 (the mandatory handshake — FI's deferral completed) · fixed-income.z3.7 (which named "energy" in the market's geography) · Z2.1 / ★G305 (reserves — the asset the books and the loans both rest on) · ★G310 (mid-cycle inputs) · ★G255 / Z3.2 (the default canon) · private-credit.z2.13 (midstream's infrastructure-debt lender).” [INFERRED type: causal]
- → `G255` The credit cycle (Z4.1) *(module: Macro & Economics)* — “fixed-income.z4.8 (the mandatory handshake — FI's deferral completed) · fixed-income.z3.7 (which named "energy" in the market's geography) · Z2.1 / ★G305 (reserves — the asset the books and the loans both rest on) · ★G310 (mid-cycle inputs) · ★G255 / Z3.2 (the default canon) · private-credit.z2.13 (midstream's infrastructure-debt lender).” [INFERRED type: causal]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “fixed-income.z4.8 (the mandatory handshake — FI's deferral completed) · fixed-income.z3.7 (which named "energy" in the market's geography) · Z2.1 / ★G305 (reserves — the asset the books and the loans both rest on) · ★G310 (mid-cycle inputs) · ★G255 / Z3.2 (the default canon) · private-credit.z2.13 (midstream's infrastructure-debt lender).” [INFERRED type: causal]
- → `private-credit.z2.13` Infrastructure Debt *(module: Private Credit)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 1 node(s) — `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill

**Real-world layer (DOCUMENTED):** COP/XOM reserve disclosures; Mu; Osmundsen; OIES monograph; RBL borrowing-base mechanics.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — reserves-valuation-source-absent — Antill & Arnott's Valuing Oil and Gas Companies (the reserves-accounting/valuation handbook) was never supplied; PV-10 mechanics, successful-efforts-vs-full-cost nuance, and RBL detail are drafted from the COP/XOM 10-K disclosures, Mu, Osmundsen, the OIES monograph, and architect knowledge. Severity: medium. (needed source: Valuing Oil and Gas Companies)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels (zone_order); `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill (connects_to_hint); `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know (connects_to_hint)

### Zone 5 — The State, the Sunset & the New Map

#### `sector-energy.z5.1` — Oil & the State: NOCs, Petrostates & Energy Security

- local ID `Z5.1` · tag `global` · home of `G312` The national oil company (NOC) & resource nationalism (Z5.1)
- **Quick definition (DOCUMENTED):** The listed Western majors are a minority of world oil. Most of it belongs to national oil companies — state-owned producers — sitting inside petrostates whose budgets, and whose foreign policy, run on the barrel.

**Explainer (DOCUMENTED):**

- The ownership reality. NOCs — Saudi Aramco, ADNOC, Petrobras, PetroChina, and peers — control a dominant share of global proved reserves and a substantial share of production (★G312). The investable GICS sector floats on top of a state-dominated base, which is why the majors are price-takers: the marginal supply decision often sits with governments, not markets (the tie back to Z3.3 — OPEC is NOCs coordinating).
- The petrostate & the fiscal breakeven. In a petrostate (Saudi, Russia, Nigeria, Venezuela) oil is the fiscal core; each has a fiscal-breakeven oil price it needs to fund its budget — which drives its OPEC behavior. Petrostate budget math is upstream of the price the whole sector earns.
- Energy security (Yergin). Oil is strategic, not merely economic: sanctions, embargoes, and supply weaponization move it. The 2022 Russia–Ukraine rupture repriced European gas overnight and is the modern exhibit of oil-and-gas-as-statecraft.
- The resource curse & petrodollars. Oil wealth can hollow out institutions and other industries (the resource curse); and oil revenue recycled through global markets (petrodollars, The World for Sale) is a macro force in its own right.
- The Aramco footnote. Aramco's IPO valued the largest NOC near $2 trillion (★G53/★G102) — the biggest listing ever and a partial privatization that made the state-oil model briefly a public-market object.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer — “Z3.3 (OPEC — NOCs coordinating supply) · macro-economics.z5.3 (current accounts — petrostate external balances) · macro-economics.z5.4 (sovereign risk — the petrostate as issuer) · ★G53 / ★G102 (the Aramco valuation footnote) · Z1.1 (the cast — NOCs named up front).”
- → `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts) *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `macro-economics.z5.4` Sovereign Debt & Sovereign Risk *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `G53` IPO (as exit) *(module: Private Equity)* — “Z3.3 (OPEC — NOCs coordinating supply) · macro-economics.z5.3 (current accounts — petrostate external balances) · macro-economics.z5.4 (sovereign risk — the petrostate as issuer) · ★G53 / ★G102 (the Aramco valuation footnote) · Z1.1 (the cast — NOCs named up front).”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “Z3.3 (OPEC — NOCs coordinating supply) · macro-economics.z5.3 (current accounts — petrostate external balances) · macro-economics.z5.4 (sovereign risk — the petrostate as issuer) · ★G53 / ★G102 (the Aramco valuation footnote) · Z1.1 (the cast — NOCs named up front).”
- → `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road — “Z3.3 (OPEC — NOCs coordinating supply) · macro-economics.z5.3 (current accounts — petrostate external balances) · macro-economics.z5.4 (sovereign risk — the petrostate as issuer) · ★G53 / ★G102 (the Aramco valuation footnote) · Z1.1 (the cast — NOCs named up front).”

**Referenced by (DERIVED):** 1 node(s) — `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer

**Real-world layer (DOCUMENTED):** Yergin Oil and the State / sanctions chapters; Aramco IPO; petrostate fiscal breakevens.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote (zone_order); `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road (connects_to_hint); `sector-energy.z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer (connects_to_hint)

#### `sector-energy.z5.2` — The Energy Transition: The Sector Prices Its Own Sunset

- local ID `Z5.2` · tag `global` · home of `G313` The energy transition & stranded assets (Z5.2)
- **Quick definition (DOCUMENTED):** Energy is the one sector whose core product may peak and decline. The energy transition — the shift toward lower-carbon energy — poses a demand question no other sector faces, and turns some disclosed reserves into potentially stranded assets.

**Explainer (DOCUMENTED):**

- The transition, defined. The multi-decade shift from hydrocarbons toward electrification and lower-carbon sources, driven by EV adoption (eating gasoline demand), policy & carbon pricing, and falling renewables cost (Yergin, Ch. 41–45) — ★G313.
- Stranded assets — the balance-sheet contradiction. Capitalized oil-and-gas property costs sit on the balance sheet, and proved reserves are disclosed as the depleting resource base (Z2.1/★G305) — but if demand falls or policy tightens, some of those barrels may become unburnable or uneconomic, never produced. The sector's own books and disclosures carry a resource the transition says might not be realized: the direct internal tension with ★G305, and the supply-side answer to the demand-side repricing GAPs already flagged in real-estate.z5.6/z3.10.
- The sector's responses. Carbon capture (CCS), renewable diesel (Z2.3's Valero pivot), hydrogen, and the services pivot (Z2.4's SLB new-energy rebrand) — the incumbents trying to own a piece of their own disruption.
- The Smil counterweight (both sides, honestly). Energy transitions historically take decades, and fossil fuels still supply roughly four-fifths of global primary energy — so "the end of oil" is a direction, not a date. The node teaches the mechanism and the tension, and deliberately does not issue a peak-demand verdict.
- The AI cross-current (the live twist). Just as the transition points demand down, AI and data-center electricity demand is pushing power demand up, reviving gas and nuclear as bridge fuels — the thread that ties this node to sector-information-technology.z5.2 (the two reinvention nodes, now cross-linked both ways) and to that module's data-center power story.
- The market shadow. Energy's shrinking index weight (★G137/★G138/★G140) — from mid-teens percent of the S&P decades ago to low single digits — is the transition already partly priced into the sector's footprint (and the reason the "capital discipline" regime in Z3.2/Z4.1 exists: why drill for growth the market may not want?).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G305` Proved reserves & the depleting producing asset (Z2.1) — “★G305 (the stranded-asset tension — reserves as maybe-not-an-asset) · sector-information-technology.z5.2 (the reinvention sibling + the AI-power cross-current) · ★G137/★G138/★G140 (the shrinking index weight) · Z3.2 / Z4.1 (capital discipline as a transition response) · real-estate.z5.6 / z3.10 (the demand-side climate-repricing flags this supply-side node answers).” [INFERRED type: contrast / boundary]
- → `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `G137` Passive vs. active investing *(module: Asset Management)* — “★G305 (the stranded-asset tension — reserves as maybe-not-an-asset) · sector-information-technology.z5.2 (the reinvention sibling + the AI-power cross-current) · ★G137/★G138/★G140 (the shrinking index weight) · Z3.2 / Z4.1 (capital discipline as a transition response) · real-estate.z5.6 / z3.10 (the demand-side climate-repricing flags this supply-side node answers).” [INFERRED type: contrast / boundary]
- → `G138` The index fund *(module: Asset Management)* — “★G305 (the stranded-asset tension — reserves as maybe-not-an-asset) · sector-information-technology.z5.2 (the reinvention sibling + the AI-power cross-current) · ★G137/★G138/★G140 (the shrinking index weight) · Z3.2 / Z4.1 (capital discipline as a transition response) · real-estate.z5.6 / z3.10 (the demand-side climate-repricing flags this supply-side node answers).” [INFERRED type: contrast / boundary]
- → `G140` The benchmark *(module: Asset Management)* — “★G305 (the stranded-asset tension — reserves as maybe-not-an-asset) · sector-information-technology.z5.2 (the reinvention sibling + the AI-power cross-current) · ★G137/★G138/★G140 (the shrinking index weight) · Z3.2 / Z4.1 (capital discipline as a transition response) · real-estate.z5.6 / z3.10 (the demand-side climate-repricing flags this supply-side node answers).” [INFERRED type: contrast / boundary]
- → `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “★G305 (the stranded-asset tension — reserves as maybe-not-an-asset) · sector-information-technology.z5.2 (the reinvention sibling + the AI-power cross-current) · ★G137/★G138/★G140 (the shrinking index weight) · Z3.2 / Z4.1 (capital discipline as a transition response) · real-estate.z5.6 / z3.10 (the demand-side climate-repricing flags this supply-side node answers).” [INFERRED type: contrast / boundary]
- → `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels — “★G305 (the stranded-asset tension — reserves as maybe-not-an-asset) · sector-information-technology.z5.2 (the reinvention sibling + the AI-power cross-current) · ★G137/★G138/★G140 (the shrinking index weight) · Z3.2 / Z4.1 (capital discipline as a transition response) · real-estate.z5.6 / z3.10 (the demand-side climate-repricing flags this supply-side node answers).” [INFERRED type: contrast / boundary]
- → `real-estate.z5.6` The Real Estate Career & Where Real Estate Is Heading *(module: Real Estate)* — (no author note could be attributed to this link)
- → `real-estate.z3.10` The Real Estate Tax Shield *(module: Real Estate)* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 3 node(s) — `sector-energy.z2.3` Downstream: Refining & the Crack Spread; `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig; `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle

**Real-world layer (DOCUMENTED):** Yergin Ch. 41–45; Smil transition speed; index-weight de-rating; AI/data-center power cross-current.

**Inline source citations (DERIVED from the text):** Yergin Ch. 41–45

**Recorded gaps (DOCUMENTED):**

- `recency` — transition-recency — the pace and the peak-demand date are genuinely contested and post-cutoff-sensitive; the mechanism is grounded (Yergin Ch. 41–45, Smil), but the verdict is deliberately untaught. Severity: medium.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-energy.z5.1` Oil & the State: NOCs, Petrostates & Energy Security (zone_order); `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know (connects_to_hint); `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels (connects_to_hint)
