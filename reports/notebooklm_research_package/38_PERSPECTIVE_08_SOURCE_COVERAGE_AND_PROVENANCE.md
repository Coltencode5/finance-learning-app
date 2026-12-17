# 38 — Perspective 8: Source Coverage and Provenance

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

Which sources support which parts of the graph, how strong that evidence is, and where attribution is missing. Use this before comparing the graph with the original books.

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

## 1. Summary — DERIVED

- The structured `source_refs` field is populated on **0 of 629** nodes, and module-level `sources` lists hold 0 entries. Structured, machine-readable attribution is therefore **MISSING**.
- **86 of 629** nodes cite a book inline in their text (e.g. "Parameswaran Ch. 1"), concentrated in: Private Equity 2/105, Asset Management 6/38, Equity Research 13/43, Venture Capital 2/43, Real Estate 1/43, Macro & Economics 3/51, Fixed Income 45/51, Financials (Sector) 8/11, Information Technology (Sector) 3/11, Energy (Sector) 1/13, Consumer Discretionary (Sector) 2/14.
- **11** modules have an original node map (`legacy/markdown/`) whose introduction names the sources the module was built from (quoted in each module file).
- **4** sector modules have research dossiers cataloguing **47** sources, each rated by the evidence of extraction depth: 34 deep, 7 partial, 4 metadata_only, 1 citation_only, 1 unknown.
- No document records that any book was read in full, and no node records which passage of which source supports which claim.
- Verbatim source extracts kept locally for copyright reasons (`raw_extractions/`) are **not** included in this package; only the fact that they exist is used.

| Module | Nodes | Inline citations | Node map w/ source notes | Dossier | Catalogued sources | Structured source_refs |
|---|---|---|---|---|---|---|
| Private Equity | 105 | 2/105 | yes | — | 0 | 0/105 |
| Private Credit | 78 | 0/78 | yes | — | 0 | 0/78 |
| Investment Banking | 53 | 0/53 | yes | — | 0 | 0/53 |
| Hedge Funds | 40 | 0/40 | yes | — | 0 | 0/40 |
| Asset Management | 38 | 6/38 | yes | — | 0 | 0/38 |
| Wealth Management | 35 | 0/35 | yes | — | 0 | 0/35 |
| Equity Research | 43 | 13/43 | yes | — | 0 | 0/43 |
| Venture Capital | 43 | 2/43 | yes | — | 0 | 0/43 |
| Real Estate | 43 | 1/43 | yes | — | 0 | 0/43 |
| Macro & Economics | 51 | 3/51 | yes | — | 0 | 0/51 |
| Fixed Income | 51 | 45/51 | yes | — | 0 | 0/51 |
| Financials (Sector) | 11 | 8/11 | — | yes | 9 | 0/11 |
| Information Technology (Sector) | 11 | 3/11 | — | yes | 12 | 0/11 |
| Energy (Sector) | 13 | 1/13 | — | yes | 17 | 0/13 |
| Consumer Discretionary (Sector) | 14 | 2/14 | — | yes | 10 | 0/14 |

## 2. Catalogued sources (sector dossiers) — DERIVED classification

Coverage classes are assigned from dossier evidence (extraction status, concept-inventory rows, recovered chapter headings, dedicated extract files): **deep** > **partial** > **citation_only** > **metadata_only** > **unknown**. No class asserts that a book was read in full; even **deep** means substantial extraction evidence, not a complete reading.

### deep (34)

| Source | Author | Type | Modules | Evidence |
|---|---|---|---|---|
| Accenture plc Form 10-K (FY2025) | Accenture plc | Form 10-K / annual report | sector-information-technology | Evidence score 5: extraction status ['clean'], 21 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| Chip War | Chris Miller | narrative / industry history | sector-information-technology | Evidence score 4: extraction status ['partial'], 17 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Common Stocks and Uncommon Profits and Other Writings | Philip A. Fisher | practitioner guide | sector-financials | Evidence score 4: extraction status ['partial'], 12 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Common Stocks and Uncommon Profits and Other Writings (alt file) | Philip A. Fisher | practitioner guide | sector-financials | Evidence score 4: extraction status ['partial'], 12 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Competition Demystified | Bruce C. Greenwald and Judd Kahn | textbook | sector-financials | Evidence score 4: extraction status ['partial'], 24 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| ConocoPhillips Form 10-K (FY2025) | ConocoPhillips | regulatory filing (Form 10-K) | sector-energy | Evidence score 5: extraction status ['clean'], 84 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| CrowdStrike Holdings Form 10-K (FY2025) | CrowdStrike Holdings, Inc. | Form 10-K / annual report | sector-information-technology | Evidence score 5: extraction status ['clean'], 38 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Energy (Vaclav Smil) | Vaclav Smil | popular science / energy systems | sector-energy | Evidence score 4: extraction status ['partial'], 40 concept-inventory row(s) citing this source, 34 chapter/section heading(s) recovered, no dedicated extract file. |
| Energy: A Beginner's Guide | Vaclav Smil | popular science / energy primer | sector-energy | Evidence score 4: extraction status ['partial'], 44 concept-inventory row(s) citing this source, 31 chapter/section heading(s) recovered, no dedicated extract file. |
| Enterprise Products Partners L.P. Form 10-K (FY2025) | Enterprise Products Partners L.P. | regulatory filing (Form 10-K) | sector-energy | Evidence score 5: extraction status ['clean'], 78 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Expectations Investing | Alfred Rappaport and Michael J. Mauboussin | practitioner guide | sector-financials | Evidence score 4: extraction status ['partial'], 23 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Exxon Mobil Corporation Form 10-K (FY2025) | Exxon Mobil Corporation | regulatory filing (Form 10-K) | sector-energy | Evidence score 5: extraction status ['clean'], 82 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| Handbook of Basel III Capital | Juan Ramirez | regulatory handbook | sector-financials | Evidence score 4: extraction status ['partial'], 50 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| How the World Really Works | Vaclav Smil | popular science / energy systems | sector-energy | Evidence score 4: extraction status ['partial'], 43 concept-inventory row(s) citing this source, 14 chapter/section heading(s) recovered, no dedicated extract file. |
| Investment Valuation (University Edition) | Aswath Damodaran | book | sector-consumer-discretionary, sector-information-technology | Evidence score 6: extraction status ['partial'], 18 concept-inventory row(s) citing this source, 9 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Lean Analytics | Alistair Croll and Benjamin Yoskovitz | practitioner guide | sector-information-technology | Evidence score 4: extraction status ['partial'], 17 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Ludicrous | — | book | sector-consumer-discretionary | Evidence score 5: extraction status [], 8 concept-inventory row(s) citing this source, 21 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Oil Company Crisis: Managing Structure, Profitability and Growth | Nick Antill and Robert Arnott | academic / practitioner monograph (OIES SP15) | sector-energy | Evidence score 4: extraction status ['partial'], 53 concept-inventory row(s) citing this source, 6 chapter/section heading(s) recovered, no dedicated extract file. |
| Oil: A Beginner's Guide | Vaclav Smil | popular science / energy primer | sector-energy | Evidence score 4: extraction status ['partial'], 70 concept-inventory row(s) citing this source, 27 chapter/section heading(s) recovered, no dedicated extract file. |
| Palo Alto Networks Form 10-K (FY2025) | Palo Alto Networks, Inc. | Form 10-K / annual report | sector-information-technology | Evidence score 5: extraction status ['clean'], 40 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Paths to Wealth Through Common Stocks | Philip A. Fisher | practitioner guide | sector-financials | Evidence score 4: extraction status ['partial'], 5 concept-inventory row(s) citing this source, 7 chapter/section heading(s) recovered, no dedicated extract file. |
| ServiceNow Form 10-K (FY2025) | ServiceNow, Inc. | Form 10-K / annual report | sector-information-technology | Evidence score 5: extraction status ['clean'], 29 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| SLB N.V. (SLB Limited) Form 10-K (FY2025) | SLB N.V. (SLB Limited) | regulatory filing (Form 10-K) | sector-energy | Evidence score 5: extraction status ['clean'], 50 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| Subscribed | Tien Tzuo and Gabe Weisert | practitioner guide | sector-information-technology | Evidence score 4: extraction status ['partial'], 21 concept-inventory row(s) citing this source, 4 chapter/section heading(s) recovered, no dedicated extract file. |
| The Bankers' New Clothes | Anat Admati and Martin Hellwig | academic / practitioner critique | sector-financials | Evidence score 4: extraction status ['partial'], 44 concept-inventory row(s) citing this source, 31 chapter/section heading(s) recovered, no dedicated extract file. |
| The Business of Platforms | Michael A. Cusumano, Annabelle Gawer, and David B. Yoffie | textbook / practitioner guide | sector-information-technology | Evidence score 4: extraction status ['partial'], 13 concept-inventory row(s) citing this source, 7 chapter/section heading(s) recovered, no dedicated extract file. |
| The Dark Side of Valuation | Aswath Damodaran | textbook / practitioner guide | sector-financials | Evidence score 4: extraction status ['partial'], 37 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| The Economics of Oil and Gas | Xiaoyi Mu | textbook | sector-energy | Evidence score 4: extraction status ['partial'], 106 concept-inventory row(s) citing this source, 15 chapter/section heading(s) recovered, no dedicated extract file. |
| The Everything Store | Brad Stone | book | sector-consumer-discretionary | Evidence score 5: extraction status ['clean'], 0 concept-inventory row(s) citing this source, 13 chapter/section heading(s) recovered, a dedicated extract file exists. |
| The New Map: Energy, Climate, and the Clash of Nations | Daniel Yergin | narrative / geopolitics of energy | sector-energy | Evidence score 4: extraction status ['partial'], 63 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| The World for Sale | Javier Blas and Jack Farchy | narrative / commodity trading history | sector-energy | Evidence score 4: extraction status ['partial'], 46 concept-inventory row(s) citing this source, 35 chapter/section heading(s) recovered, no dedicated extract file. |
| Trading Up | — | book | sector-consumer-discretionary | Evidence score 5: extraction status [], 8 concept-inventory row(s) citing this source, 17 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Valero Energy Corporation Form 10-K (FY2024) | Valero Energy Corporation | regulatory filing (Form 10-K) | sector-energy | Evidence score 5: extraction status ['clean'], 48 concept-inventory row(s) citing this source, 3 chapter/section heading(s) recovered, no dedicated extract file. |
| Valuation of International Oil Companies (Osmundsen et al. 2006) | Petter Osmundsen, Frank Asche, Bård Misund, and Klaus Mohn | academic journal article | sector-energy | Evidence score 4: extraction status ['partial'], 27 concept-inventory row(s) citing this source, 5 chapter/section heading(s) recovered, no dedicated extract file. |

### partial (7)

| Source | Author | Type | Modules | Evidence |
|---|---|---|---|---|
| Amazon.com, Inc. (AMZN) Form 10-K (2025-12-31) | Amazon.com, Inc. (AMZN) | regulatory filing (Form 10-K) | sector-consumer-discretionary | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Different | — | book | sector-consumer-discretionary | Evidence score 3: extraction status [], 0 concept-inventory row(s), 15 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Marriott International, Inc. (MAR) Form 10-K (2025-12-31) | Marriott International, Inc. (MAR) | regulatory filing (Form 10-K) | sector-consumer-discretionary | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| NIKE, Inc. (NKE) Form 10-K (2025-05-31) | NIKE, Inc. (NKE) | regulatory filing (Form 10-K) | sector-consumer-discretionary | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Platform Revolution | Geoffrey G. Parker, Marshall W. Van Alstyne, and Sangeet Paul Choudary | textbook / practitioner guide | sector-information-technology | Evidence score 3: extraction status ['partial'], 19 concept-inventory row(s), 2 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Resurrecting Retail | — | book | sector-consumer-discretionary | Evidence score 3: extraction status [], 0 concept-inventory row(s), 12 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Starbucks Corporation (SBUX) Form 10-K (2025-09-28) | Starbucks Corporation (SBUX) | regulatory filing (Form 10-K) | sector-consumer-discretionary | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |

### citation_only (1)

| Source | Author | Type | Modules | Evidence |
|---|---|---|---|---|
| The Bank Credit Analysis Handbook (Golin & Delhaise) — licensed chapter extracts | Jonathan Golin and Philippe Delhaise | practitioner handbook (bank credit analysis) | sector-financials | Evidence score 1: the source is named and lightly referenced (0 concept-inventory row(s)) but no substantial dossier notes were recovered. |

### metadata_only (4)

| Source | Author | Type | Modules | Evidence |
|---|---|---|---|---|
| Apple Inc. Form 10-K | Apple Inc. | Form 10-K / annual report | sector-information-technology | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |
| The Prize: The Epic Quest for Oil, Money & Power | Daniel Yergin | narrative / industry history | sector-energy | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |
| The Software Paradox | Stephen O'Grady | practitioner guide | sector-information-technology | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |
| Valuing Oil and Gas Companies | Nick Antill and Robert Arnott | practitioner valuation handbook | sector-energy | Source is identified in a Source Manifest but the underlying file was not available for extraction ('not provided') and no chapter, concept-inventory, or extract evidence exists. |

### unknown (1)

| Source | Author | Type | Modules | Evidence |
|---|---|---|---|---|
| Oil 101 | Morgan Downey | practitioner guide / industry primer | sector-energy | Insufficient parseable evidence to classify coverage reliably. |

## 3. Inline citations by module — DERIVED from node text

### Private Equity

- **Ippolito** — `Z3.10` Ippolito Ch. 7; `Z3.14` Ippolito Ch. 2

### Asset Management

- **Graham** — `Z4.5` Graham Ch. 8
- **Malkiel** — `Z1.8` Malkiel Ch. 10; `Z2.10` Malkiel Ch. 14; `Z4.5` Malkiel Ch. 10; `Z4.5` Malkiel Ch. 2–4
- **Swensen** — `Z2.11` Swensen Ch. 2–3; `Z2.11` Swensen Ch. 4; `Z3.2` Swensen Ch. 7–8; `Z5.5` Swensen Ch. 10

### Equity Research

- **Valentine** — `Z1.4` Valentine Ch 6; `Z1.9` Valentine Ch 9; `Z2.1` Valentine Ch 2; `Z2.3` Valentine Ch 7; `Z3.2` Valentine Ch 7–8; `Z3.4` Valentine Ch 15–18; `Z3.5` Valentine Ch 11; `Z3.6` Valentine Ch 18; `Z3.11` Valentine Ch 20; `Z3.12` Valentine Ch 23–26; `Z4.6` Valentine Ch 9; `Z4.7` Valentine Ch 6; `Z5.5` Valentine Ch 27

### Venture Capital

- **Feld & Mendelson** — `Z3.10` Feld & Mendelson Chapter 5
- **Kupor** — `Z4.2` Kupor Chapter 13

### Real Estate

- **Geltner et al.** — `Z3.8` Geltner et al. Ch. 20

### Macro & Economics

- **Blinder** — `Z1.11` Blinder Ch. 8
- **Wheelan** — `Z1.12` Wheelan Ch. 13; `Z2.2` Wheelan Ch. 10

### Fixed Income

- **Fabozzi** — `Z1.6` Fabozzi Ch. 14; `Z2.5` Fabozzi Ch. 5; `Z2.6` Fabozzi Ch. 5; `Z2.8` Fabozzi Ch. 8; `Z2.10` Fabozzi Ch. 9; `Z3.3` Fabozzi Ch. 15; `Z3.4` Fabozzi Ch. 10; `Z3.5` Fabozzi Ch. 12; `Z3.6` Fabozzi Ch. 11, 34; `Z3.7` Fabozzi Ch. 13; `Z3.9` Fabozzi Ch. 37; `Z3.9` Fabozzi Part 8; `Z3.10` Fabozzi Ch. 22, 26; `Z3.12` Fabozzi Ch. 20; `Z4.2` Fabozzi Ch. 13; `Z4.2` Fabozzi Ch. 35; `Z4.3` Fabozzi Ch. 13; `Z4.8` Fabozzi Ch. 32; `Z4.8` Fabozzi Ch. 33; `Z4.9` Fabozzi Ch. 46; `Z5.5` Fabozzi Ch. 4; `Z5.6` Fabozzi Ch. 44; `Z5.6` Fabozzi Ch. 43; `Z5.8` Fabozzi Ch. 47
- **Huggins** — `Z1.5` Huggins Ch. 18; `Z2.7` Huggins Ch. 5; `Z2.7` Huggins Ch. 8; `Z2.10` Huggins Ch. 5; `Z2.11` Huggins Ch. 3; `Z4.4` Huggins Chs. 12, 17; `Z4.5` Huggins Ch. 18; `Z4.7` Huggins Ch. 13; `Z4.7` Huggins Ch. 16; `Z4.9` Huggins Ch. 16; `Z5.1` Huggins Ch. 18; `Z5.2` Huggins Ch. 11; `Z5.3` Huggins Ch. 18; `Z5.4` Huggins Ch. 12; `Z5.9` Huggins Ch. 9; `Z5.9` Huggins Ch. 12; `Z5.9` Huggins Ch. 1
- **Parameswaran** — `Z1.2` Parameswaran Ch. 2; `Z1.6` Parameswaran Ch. 2; `Z2.1` Parameswaran Ch. 1; `Z2.2` Parameswaran Ch. 2; `Z2.3` Parameswaran Ch. 2; `Z2.4` Parameswaran Ch. 3; `Z2.7` Parameswaran Ch. 4; `Z2.8` Parameswaran Ch. 4; `Z2.10` Parameswaran Ch. 5; `Z2.11` Parameswaran Ch. 5; `Z3.1` Parameswaran Ch. 2; `Z3.2` Parameswaran Ch. 2; `Z3.5` Parameswaran Ch. 6; `Z3.8` Parameswaran Ch. 7; `Z3.11` Parameswaran Ch. 8–9; `Z4.2` Parameswaran Ch. 2
- **Thau** — `Z1.7` Thau's Part 1; `Z2.5` Thau Ch. 4; `Z3.1` Thau Ch. 6; `Z3.3` Thau Ch. 6; `Z3.6` Thau Ch. 7; `Z3.11` Thau Ch. 9; `Z5.7` Thau Part 4
- **Tuckman** — `Z2.1` Tuckman Ch. 1; `Z2.2` Tuckman Ch. 3; `Z2.6` Tuckman Ch. 3; `Z2.7` Tuckman Ch. 1–2; `Z2.8` Tuckman Ch. 8; `Z2.9` Tuckman Ch. 4; `Z2.9` Tuckman Ch. 5; `Z2.11` Tuckman Ch. 5–6; `Z4.7` Tuckman Ch. 14; `Z5.3` Tuckman Ch. 10; `Z5.4` Tuckman Ch. 11; `Z5.6` Tuckman Ch. 3
- **Willer** — `Z3.3` Willer Ch. 7; `Z3.12` Willer Ch. 1; `Z3.12` Willer Ch. 2; `Z4.2` Willer Ch. 9; `Z4.6` Willer Ch. 9; `Z4.9` Willer Ch. 9; `Z5.5` Willer Ch. 8; `Z5.10` Willer Ch. 10

### Financials (Sector)

- **Damodaran** — `Z4.1` Damodaran Ch. 14
- **Golin** — `Z1.1` Golin Ch. 3; `Z1.2` Golin Ch. 9; `Z2.1` Golin Ch. 3; `Z3.1` Golin Ch. 4; `Z5.1` Golin Ch. 9
- **Ramirez** — `Z2.2` Ramirez Ch. 11; `Z4.2` Ramirez Ch. 6

### Information Technology (Sector)

- **Cusumano** — `Z3.1` Cusumano Ch. 1; `Z3.1` Cusumano Ch. 2; `Z5.1` Cusumano Ch. 6
- **Damodaran** — `Z4.1` Damodaran Ch. 17–20

### Energy (Sector)

- **Yergin** — `Z5.2` Yergin Ch. 41–45

### Consumer Discretionary (Sector)

- **Ludicrous** — `Z2.4` Ludicrous Ch. 3–5, 14
- **Stone** — `Z3.2` Stone Ch. 2

## 4. Source notes from the original node maps — DOCUMENTED (verbatim)

### Private Equity

**PART 9 · Source gaps — material we need but don't have**

Concepts the books *reference or assume* but don't cover deeply enough to build authoritative nodes from. Flagged by priority.

**High priority (blocks whole node clusters):**
1. **Private credit / direct lending (fund-level).** Mastering PE covers mezzanine and distressed debt only as buyout inputs. → *Partially solved:* **Ippolito's *Private Capital Investing* is now in the Drive** and covers debt products (Ch. 2), private debt structuring (Ch. 11), and distress (Ch. 13). Still ideal: **Nesbitt, *Private Debt***, for the direct-lending *fund* business (BDCs, fund economics, the asset class). Needed for Z2.26, Z3.14, Z3.18 and the future Private Credit module.
2. **LBO / DCF / comps modeling mechanics.** Z3.10 and Z3.11 are survey-level in Mastering PE. → **Rosenbaum & Pearl, *Investment Banking*** (already flagged in the project; needs a text-based PDF) is the canonical source; Ippolito Ch. 6–9 helps in the interim.
3. **Macroeconomics, interest rates & credit cycles.** The engine behind leverage availability, entry multiples, and exit windows — assumed throughout, taught nowhere. Needed for Core Concepts and to give Z2.21/Z3.12/Z5.21 their "why now" context. → need a dedicated macro/credit-cycle text.

**Medium priority (deepens existing nodes):**
4. **Dedicated venture capital text.** Mastering PE's VC chapter is a strong survey but predates modern instruments (SAFEs, convertible notes, valuation caps, pro-rata rights, modern seed mechanics, startup-secondary markets). → **Feld & Mendelson, *Venture Deals*** is the standard — and Brad Feld is already a guest author in Mastering PE. Needed to flesh out Z2.7–Z2.15 and the future VC module.
5. **Restructuring / distressed depth.** Turnaround and loan-to-own (Z2.26) need real mechanics. → **Moyer, *Distressed Debt Analysis***.
6. **Real estate & infrastructure.** Z2.27 (real assets) is thin; each vertical needs its own source for the sector modules. → real-estate (e.g., Linneman/Geltner) and an infrastructure-investing text.
7. **Tax structuring.** SPV/jurisdiction choices (Z3.15) are sketched, not explained. → a cross-border PE tax-structuring source.

**Recency gaps (both core books are 2017 — flag for every node touched):**
8. **ESG / impact frameworks** (Z4.10): the field has standardized since 2017 (PRI evolution, SFDR, the ISSB/SASB consolidation, the SDR regime). The book's "emerging frameworks" framing is now dated.
9. **Secondaries & continuation funds** (Z5.19, Z5.15): the GP-led / continuation-vehicle market barely existed in 2017 and is now a dominant exit and liquidity route. Needs a current source.
10. **Fund finance & NAV lending** (touches Z1.5, Z5.21): subscription lines and NAV facilities now materially shape reported IRRs and LP cash flows — absent from the 2017 text. Needs a current source.
11. **Retail / democratization** (Z5.22): evergreen, interval, and semi-liquid vehicles and the private-wealth distribution channel have moved fast since 2017. Needs a current source.
12. **Fund accounting & ILPA reporting standards** (Z1.12, Z5.5, Z5.10): referenced (ILPA, "Performance Reporting 2.0") but the operational detail needs a dedicated fund-accounting source.

**Build note:** every node with a `GAP:` tag in the map above should carry a visible "source needed" flag in the CMS so content isn't written from memory where the books are thin. When a gap-filling book is added to the Drive, its concepts become new nodes that attach at the flagged connection points — the graph grows at its seams, exactly as the architecture intends.

---

### Private Credit

**PART 9 · Source gaps — material we need but don't have**

Flagged exactly as the PE map does. Every node carrying a `GAP:` concern should show a "source needed" flag in the CMS so content isn't written from memory where the books are thin or dated.

**High priority (blocks or weakens whole node clusters):**
1. **Modern liability management (LME) / creditor-on-creditor mechanics (Z4.7).** Moyer (2005) is the recovery spine but *predates the entire LME era* — uptier/priming exchanges, drop-down financings, and the doc-protection arms race are all post-2015 (and mostly post-2020). → Needs current sources: leading restructuring law-firm primers, recent case write-ups (J.Crew, Serta, TriMark, Envision, At Home), and updated distressed texts. No single canonical book yet exists — flag as a living gap.
2. **The LIBOR→SOFR transition & modern loan pricing (Z3.7–Z3.10, Z1.14).** The books predate the completed SOFR transition. → Needs a current rates/loan-market source (e.g., LSTA materials) so pricing nodes reflect SOFR conventions, credit-spread adjustments, and current floor practice.
3. **Asset-based finance & specialty finance depth (Z2.9, Z5.14).** The ABF "frontier" (lending against pools of consumer, equipment, royalty, and receivable assets) barely existed at the books' scale. → Needs a dedicated ABF/structured-finance source; currently the largest white space in Zone 2.
4. **The insurance-capital convergence (Z1.4, Z5.4, Z5.12).** The asset-manager-owns-an-insurer model (annuity liabilities funding investment-grade private credit) is *the* defining modern development and is under-covered. → Needs current industry/insurance-investment sources.

**Medium priority (deepens existing nodes):**
5. **Real estate debt (Z2.12).** Thin — each property-lending vertical needs its own source. → a dedicated CRE-debt text (e.g., real-estate-finance reference).
6. **Infrastructure debt (Z2.13).** Sketched only. → a dedicated infrastructure-/project-finance source.
7. **Venture debt (Z2.11).** A genuine sub-discipline treated briefly. → a dedicated venture-debt source (ties to the future VC module and PE Z2.2–Z2.15).
8. **Structured credit & CLOs (Z2.16).** Light. → a dedicated CLO/structured-credit text covering tranching, the equity residual, and CLO-as-financing.
9. **BDC & RIC operational/regulatory detail (Z1.9, Z1.10, Z5.12).** The 1940-Act/RIC/asset-coverage machinery needs a dedicated regulatory source for authoritative depth.
10. **NAV lending / fund finance (Z2.14, Z5.3).** A fast-moving market under-covered by all three books (and a *shared* gap with the PE map, item 10 there). → a dedicated fund-finance source.

**Recency gaps (Nesbitt ~2019, Ippolito ~2020, Moyer 2005 — flag for every node touched):**
11. **The 2022–2024 rate cycle and its stress test (Z1.14, Z4.x, Z5.13).** The first real test of floating-rate private credit under sharply higher base rates — rising interest burdens, PIK usage, and defaults — post-dates the sources.
12. **Private-credit "mainstreaming" and the wall-of-money / spread-compression debate (Z1.3, Z5.13, Z5.14).** The scale, competition, and return-sustainability questions of 2021–2025 are live and unaddressed.
13. **Retail democratization via evergreen/non-traded BDCs (Z5.12, Z5.14).** The private-wealth distribution channel and perpetual vehicles have moved fast since the books.
14. **Systemic-risk scrutiny (Z1.2, Z5.13).** Regulators (FSB, IMF, central banks) now examine private credit's financial-stability footprint — a debate that did not exist in the source texts.
15. **Convergence with the BSL market (Z1.7, Z2.3).** Jumbo unitranche deals now compete head-to-head with syndicated loans — a recent structural shift.

**Build note:** as with the PE map, every `GAP:`/recency-flagged node should attach to its future source at the flagged connection point — when an ABF text, a current LME primer, or a fund-finance source enters the Drive, its concepts become new nodes that clip onto these seams. The graph grows where it's marked to grow.

---

### Investment Banking

**PART 9 · Source gaps — material we need but don't have**

Flagged exactly as the PE and Credit maps do. Every node carrying a `GAP:` concern should show a "source needed" flag in the CMS so content isn't written from memory where the books are thin, dated, or unreadable.

**High priority (blocks or weakens whole node clusters):**
1. **A text-based Rosenbaum & Pearl (the primary spine itself).** The copy in the Drive is a scanned/image PDF with no extractable text and is over the connector's download limit, so its *mechanics* couldn't be read directly — only its structure inferred. The BIWS guides carried the technical load, but the canonical M&A-process and capital-markets narrative (Ch. 6–7) is under-sourced as a result. → **Add a text-based PDF of Rosenbaum & Pearl** to retire the `GAP:` flags on the execution-process nodes (Z3.10–Z3.14, Z4.x) and the capital-markets branches.
2. **Capital-markets (ECM/DCM) depth.** The BIWS guides are valuation- and M&A-centric; the equity- and debt-issuance branches (Z2.7–Z2.10) lean on the scanned book and general knowledge. → Needs a dedicated capital-markets/securities-issuance source (e.g., an ECM/DCM practitioner text or current LSTA/ICMA materials).
3. **Restructuring depth (Z2.14–Z2.15).** Treated here at survey level; the distressed/RX analytics deserve a real spine. → **Moyer, *Distressed Debt Analysis*** (already in the Drive for the Credit module) is the natural shared source — wire RX here to the same nodes as Credit Zone 4. Still needs a *modern* LME/creditor-on-creditor supplement (see recency gaps).
4. **The financial sponsors / LevFin commitment mechanics (Z4.3, Z2.13).** Committed-financing structures, the "flex," and certainty-of-funds are sketched. → A dedicated leveraged-finance practitioner source.

**Medium priority (deepens existing nodes):**
5. **Merger-model and LBO-model mechanics at full depth (Z2.4, Z4.2, Z3.8).** The BIWS M&A guide gives the build, but a full case-driven LBO/merger modeling source would deepen it. → Ties to PE Z3.10 — a shared modeling-mechanics gap with the PE map (PE Part 9, item 2).
6. **Fairness opinions & deal-litigation context (Z3.13, Z1.10).** The fiduciary/legal frame around fairness opinions and deal protection is thin. → A deal-law/M&A-legal source.
7. **Sector-specific banking nuance (FIG, real estate, energy).** Valuation and deal conventions differ sharply by sector (banks use DDM/P-BV; real estate uses NAV/FFO). → Sector-specific sources (ties to the future Real Estate and sector modules).
8. **ECM/IPO market structure post-2020 (Z2.8–Z2.9).** Direct listings, SPACs, and modern bookbuilding have shifted the IPO landscape. → A current ECM-markets source.

**Recency gaps (the BIWS guides and the standard Rosenbaum & Pearl editions trail the market — flag for every node touched):**
9. **Private credit's competition with bank-led LevFin (Z2.11, Z5.6).** The 2021–2025 surge of direct lending taking share from (and converging with) broadly syndicated LevFin is the defining current shift and post-dates the spine. *Shared, live gap with the Credit map (Credit Part 9, items 12 & 15).*
10. **Modern liability management (LME) in Restructuring (Z2.13, Z2.15).** Uptier/priming exchanges, drop-down financings, and the doc-protection arms race are post-2020 and absent from the standard sources. *Shared living gap with the Credit map (Credit Part 9, item 1).*
11. **Boutique advisory's structural rise & the post-2008 industry restructuring (Z5.4, Z5.6).** The independent-advisory share gain and the modern conflict regime need a current industry source.
12. **AI/technology in deal execution (Z5.6, Z1.9).** The automation of modeling, diligence, and origination is moving fast and is unaddressed by the source texts.
13. **SPACs, direct listings & alternative IPO routes (Z2.8).** The 2020–2022 SPAC cycle and direct-listing precedents reshaped going-public options — a debate the standard editions predate.

**Build note:** as with the PE and Credit maps, every `GAP:`/recency-flagged node should attach to its future source at the flagged connection point — when a text-based Rosenbaum & Pearl, a capital-markets source, or a current LME primer enters the Drive, its concepts become new nodes that clip onto these seams. The graph grows where it's marked to grow.

---

### Hedge Funds

**PART 9 · Source gaps — material we need but don't have**

Concepts the books *reference or assume* but don't cover deeply enough to build authoritative nodes from — plus the structural gap that four of five sources are narrative rather than technical. Flagged by priority.

**High priority (blocks whole node clusters or rests on thin mechanics):**
1. **Hedge-fund strategy and operations mechanics at depth.** The narrative sources (Mallaby, Schwager, Drobny) are superb on *what each strategy is and who pioneered it* but light on *step-by-step mechanics* — borrow and securities-lending mechanics, merger-spread arithmetic, convertible/capital-structure arb math, the operational guts of a fund. → Needs a practitioner/textbook spine such as **Lhabitant, *Handbook of Hedge Funds*** or **Anson, *Handbook of Alternative Assets***. Needed for Z2.2–2.8, Z3.4–3.6, and the short-selling node (`★ G109`).
2. **Merger arbitrage & event-driven analytics.** Z2.6 is framed narratively (Farallon) but the *deal-handicapping* mechanics (spread math, probability-of-close estimation, deal-break scenarios) need a real source. → A dedicated **merger-arbitrage / event-driven** text or the relevant chapters of an alternatives handbook.
3. **Derivatives & instruments.** Options, futures, swaps, and CDS are *used* throughout (macro expression in Z2.5, hedging in Z3.5–4.1, capital-structure arb in Z2.8) but never *explained* — the map assumes the reader knows them. → A derivatives primer is needed for Core Concepts and to give these nodes their mechanics. *(Shared gap with the broader app's Core Concepts layer.)*

**Medium priority (deepens existing nodes):**
4. **Short-selling mechanics and the borrow market.** `★ G109` is central and the asymmetry is well-described, but the *mechanics* (locating borrow, rebate rates, recalls, squeezes, regulation) need a dedicated source. → A securities-lending / short-selling reference.
5. **Quant depth beyond active management.** Grinold & Kahn is the gold standard for the *active-management framework* (IR, IC, breadth, TC) but predates the modern ML/alt-data toolkit and doesn't cover market microstructure or HFT. → A modern quant/ML-in-finance source for Z2.10 and Z3.6.
6. **The platform/multi-strategy model.** Z2.11 describes the dominant modern structure, but the narrative sources predate its rise — the pod economics, risk architecture, and talent-war dynamics need a current source. → Current industry research / reporting on the platform era (Citadel, Millennium, Point72).
7. **Fund structuring, tax & regulation.** Master-feeder structures (Z1.4), the regulatory perimeter (Z5.1), and the tax treatment of carry and trading are sketched, not explained. → A hedge-fund legal/tax-structuring source (some overlap with the PE structuring gap).

**Recency gaps (the narrative sources run to 2006–2012; flag for every node touched):**
8. **The platform/multi-strategy era (Z2.11, Z5.6).** The rise of the pass-through multi-manager platforms to industry dominance is a *post-2015* phenomenon largely absent from sources written 2006–2012. The single most important current structural shift.
9. **AI / machine learning & alternative data in investing (Z2.10, Z3.6, Z5.6).** Alt-data, NLP on filings, and ML signal-generation post-date even the 2020 Grinold & Kahn edition and are reshaping the quant frontier. *Shared, live gap with the IB map (IB Part 9, item 12).*
10. **Hedge funds' convergence with private capital (Z5.6).** HFs moving into private credit and equity (and the reverse) is a 2018–2025 development the sources predate. *Shared living gap with the Credit map (Credit Part 9) and IB map (IB Part 9, item 9).*
11. **Crowding, deleveraging & systemic risk in the platform era (Z4.4–4.5).** Episodes like the 2020 dash-for-cash, the 2021 meme-stock short squeezes, and Archegos (2021) are post-source and illustrate the modern versions of the crowding/leverage killers. → Current market-structure and systemic-risk sources.
12. **Modern short-selling dynamics (Z3.8, `★ G109`).** Retail-driven short squeezes (GameStop, 2021) and the social-media dimension of crowded shorts are a new phenomenon absent from the sources. → A current source.

**Build note:** as with the PE, Credit, and IB maps, every `GAP:`/recency-flagged node should attach to its future source at the flagged connection point — when a hedge-fund operations handbook, a derivatives primer, a merger-arb text, or current platform-era reporting enters the Drive, its concepts become new nodes that clip onto these seams. The graph grows where it's marked to grow. Notably, this module's *narrative-source character* means the **mechanics** gaps are broader than in the IB map (which had a technical spine in Rosenbaum & Pearl / BIWS) — the strategy and history are richly sourced, but the step-by-step "how" awaits a practitioner text.

---

### Asset Management

**PART 9 · Source gaps — material we need but don't have**

Concepts the books *reference or assume* but don't cover deeply enough to build authoritative nodes from — plus the structural fact that this module's center of gravity (passive, scale, fee compression) post-dates most of its sources. Flagged by priority. **This module has more recency gaps than any prior one**, because the passive/ETF/fee-compression revolution is largely a post-2015 phenomenon.

**High priority (blocks whole node clusters or rests on a missing spine):**
1. **The canonical indexing text is absent.** The brief expected **Bogle, *The Little Book of Common Sense Investing*** — the cost-arithmetic spine of the whole passive case — and it is **not in the Drive**. The cost/fee-drag node (`★ G150`, Z5.2) currently leans on Malkiel (the index-fund case) and Rappaport & Mauboussin (the cost critique), which carry it well, but Bogle's *compounding-of-costs arithmetic* deserves its own source. → Add Bogle.
2. **A dedicated asset-allocation text.** Asset allocation (`★ G143`, Z3.2) is the single most consequential decision in the module, and Swensen covers it from the *institutional/endowment* seat — but a dedicated allocation source (e.g., **Ferri, *All About Asset Allocation***, or **Ang, *Asset Management: A Systematic Approach to Factor Investing***) would give the strategic-vs-tactical and factor-allocation nodes a proper spine. → Needed for Z3.2, Z2.9, Z2.10.
3. **Fixed-income portfolio management at depth.** Active fixed income (Z2.8) is half the active industry, but none of the five sources covers bond-portfolio mechanics (duration/convexity, curve positioning, the debt-weighted-benchmark problem). The Private Credit map supplies the credit-instrument toolkit, but not the *public-bond-portfolio* discipline. → Needs a dedicated fixed-income-management source (e.g., Fabozzi).

**Medium priority (deepens existing nodes):**
4. **ETF and index-fund mechanics.** The creation/redemption / authorized-participant mechanism (`★ G139`, Z2.3) and index-replication craft are described from general knowledge; none of the five sources covers ETF microstructure, bond-ETF liquidity, or the AP ecosystem in depth. → Needs a current ETF/index-construction source.
5. **Fund structuring, vehicles & regulation.** The mutual fund, SMA, CIT, and UCITS wrappers (`★ G152`/`★ G153`, Z1.5) and the 40-Act / UCITS / ERISA regulatory frame are sketched, not explained. → A fund-structuring and investment-regulation source (some overlap with the PE/HF structuring gaps).
6. **Distribution, retirement plans & the consultant ecosystem.** The 401(k)/DC channel, model portfolios, and the investment-consultant gatekeepers (Z5.3) are central to how assets are actually gathered but thinly sourced. → Current industry/distribution material.
7. **Performance attribution & GIPS.** Attribution mechanics (allocation/selection/interaction) and the GIPS reporting standards (Z3.7) are referenced, not detailed. → A performance-measurement source.

**Recency gaps (the sources run to ~2009–2016; flag for every node touched — this module's defining weakness):**
8. **Passive's tipping point and the rise of the giants (Z1.1, Z2.2, Z5.6).** Index funds passing active in market share, and the Big Three (BlackRock, Vanguard, State Street) becoming the largest owners of most public companies, are *post-2015* developments largely absent from the sources. The single most important current structural shift in the module.
9. **Fee compression to zero (Z1.6, Z5.2).** Free ETFs, basis-point index funds, and the collapse of active fees post-date even Malkiel's 11th edition. → Current pricing/industry data.
10. **The stewardship-power question (Z4.4).** The concentration of proxy-voting and stewardship power in a few index giants, and the ESG/anti-ESG politicization, are a 2018–2025 phenomenon. *Shared live gap with the PE map's flagged ESG node (PE Z4.10).* → Current corporate-governance and stewardship sources.
11. **Direct indexing, model portfolios & the wealth channel (Z5.3, Z5.6).** Personalized direct indexing, the model-portfolio boom, and the semi-liquid/evergreen private vehicles pushing into the wealth channel are post-source. *Shared gap with PE Z5.22 (retail democratization).* → Current product/distribution sources.
12. **AI / machine learning & alternative data in asset management (Z2.9, Z3.5, Z5.6).** Alt-data, ML-driven research, and AI in distribution post-date the sources. *Shared live gap with the HF map (HF Part 9, item 9) and the IB map (IB Part 9, item 12).*
13. **The convergence of public and private asset management (Z5.6).** The giant managers building and buying private-markets businesses (and the reverse) is a 2018–2025 development the sources predate. *Shared living gap with PE Z5.22, HF Z5.6, and Credit Z5.14.*

**Build note:** as with the prior four maps, every `GAP:`/recency-flagged node should attach to its future source at the flagged connection point — when Bogle, an asset-allocation text, a fixed-income-management source, or current passive-era reporting enters the Drive, its concepts become new nodes that clip onto these seams. The graph grows where it's marked to grow. Notably, this module's *source-vs-subject mismatch* (active-investing classics anchoring a passive-centric discipline) means the recency gaps are broader than in any prior module — the active-equity craft is richly sourced, but the passive/scale/fee-compression story that *is* modern asset management awaits current material.

---

### Wealth Management

**PART 9 · Source gaps — material we need but don't have**

Concepts the books *reference or assume* but don't cover deeply enough to build authoritative nodes from — plus the structural fact that this module's most modern territory (digital advice, direct indexing, the alternatives-in-wealth convergence) post-dates or sits outside its sources. Flagged by priority. **As the brief predicted, this module's defining source weakness is the digital-advice / direct-indexing / personalization story**, and a secondary one is that its estate/tax spine rests on a *popular trade book* rather than a professional standard.

**High priority (blocks whole node clusters or rests on a thin/popular spine):**
1. **A financial-planning professional standard is absent.** The integrated planning process (`★ G159`, Z1.3, Z3.1) — the CFP-curriculum loop of establish → gather → analyze → recommend → implement → monitor, with the full scope of insurance, cash-flow, tax, retirement, and estate planning — is built from Berns (risk/allocation), Swensen (investing), and Monroe (estate/tax) *in pieces*, not from a unified planning text. → Add a CFP-curriculum or comprehensive financial-planning source (e.g., the CFP Board curriculum, or a Kitces-style planning reference).
2. **The safe-withdrawal-rate and sequence-of-returns-risk academic spine is missing.** Decumulation (`★ G169`, Z2.4, Z4.2) and the 4% rule / sequence risk (`★ G170`/`★ G171`) are built on best knowledge: Monroe covers retirement income only at a popular how-to level, and Berns and Swensen don't address spend-down mechanics. → Add the decumulation research: Bengen's original work, the Trinity study, Milevsky on longevity and annuitization, and the dynamic-spending/guardrails literature (Guyton-Klinger).
3. **The estate, trust, and transfer spine rests on a popular trade book.** The estate/trust/transfer cluster (`★ G173`/`★ G174`/`★ G175`, Z2.5, Z2.6, Z4.4) leans on Monroe (2025), which is practically comprehensive but is a consumer how-to guide, not a trusts-and-estates treatise or tax-code reference — and estate law, exemption amounts, and GST rules are jurisdiction-specific and change with legislation. → Add a trusts-and-estates professional source and a current transfer-tax reference.

**Medium priority (deepens existing nodes):**
4. **A dedicated digital-advice / robo-advisor source.** The robo-advisor and hybrid-advice nodes (`★ G178`, Z2.9, Z5.5) are built from general knowledge — Berns mentions robo-advisors only in passing, and the field's economics, scale, and product evolution are post-source. → Add a current fintech/digital-advice source. **(Brief explicitly predicted this gap.)**
5. **A direct-indexing / personalized-portfolio source.** Direct indexing (`★ G179`, Z2.10, Z3.4) — its tax-alpha mechanics, capacity limits, and the technology enabling it for non-UHNW investors — appears in *none* of the Drive sources and is built entirely on current knowledge. → Add a current direct-indexing/tax-management source. **(Brief explicitly predicted this gap.)**
6. **A private-banking and UHNW/family-office source.** Private banking (`★ G176`, Z2.7) and the family office (`★ G177`, Z2.8, Z5.4) are touched only lightly by Monroe; their structures, economics, lending and direct-investing practices, and governance need a dedicated source. → Add a private-banking and/or family-office reference.
7. **A tax-code / account-rules reference.** The tax-advantaged-account rules, contribution limits, RMD rules, and tax-rate/bracket details (`★ G168`, Z1.7, Z4.3) are US-centric and change yearly — described here at a stable conceptual level but needing a current, jurisdiction-aware reference. → Add a current tax reference.

**Recency gaps (the sources run to ~2005–2025; flag for every node touched — this module's other defining weakness):**
8. **Digital advice, direct indexing, and personalization at scale (Z2.9, Z2.10, Z5.5).** Robo-advisors, hybrid models, single-stock tax-loss harvesting for the masses, and AI in advice are largely *post-2015* and outside the sources — the single most important current structural shift in the module, and the one the brief flagged in advance.
9. **The alternatives-in-the-wealth-channel convergence (Z2.8, Z5.3, Z5.4, Z5.5).** Evergreen/interval/semi-liquid PE, private-credit, and hedge-fund vehicles pushing into private (and even mass-affluent) wealth portfolios is a 2018–2025 phenomenon. *Shared living gap with PE Z5.22, AM Z5.6, HF Z5.6, and Credit Z5.14.* → Current product/distribution sources.
10. **The fiduciary-standard regulatory saga (Z1.9, Z5.2).** Reg BI, the on-again/off-again DOL fiduciary rules for retirement advice, and the state-by-state and global patchwork are a live, shifting 2016–2025 story. → Current advice-regulation sources.
11. **The great wealth transfer demographics (Z2.6, Z5.5).** The scale of the intergenerational transfer now underway, and its reshaping of the client base toward heirs with different values and lower advisor loyalty, is a current strategic story the sources predate. → Current industry/demographic material.
12. **AI and the advisor's role (Z4.1, Z5.5).** AI augmenting (or threatening) planning, coaching, and advice delivery post-dates the sources. *Shared live gap with the AM map (AM Part 9, item 12), the HF map, and the IB map.*

**Build note:** as with the prior five maps, every `GAP:`/recency-flagged node should attach to its future source at the flagged connection point — when a CFP-curriculum text, a decumulation-research source, a trusts-and-estates treatise, a digital-advice/direct-indexing source, or a family-office reference enters the Drive, its concepts become new nodes that clip onto these seams. The graph grows where it's marked to grow. Notably, this module inverts the prior module's source problem: where Asset Management had *active-investing classics anchoring a passive subject*, Wealth Management has a *modern, well-sourced investing-and-risk spine* (Berns, Swensen) but a *popular-trade-book estate/tax spine* and *no source at all* for its most modern territory (digital advice, direct indexing) — so its gaps cluster at the two ends (the professional-standards end and the bleeding-edge-technology end) rather than in the middle.

---

### Equity Research

**A note on this module's sources and their character**

This map is grounded in four books, each carrying a different load:

- **Valentine, *Best Practices for Equity Research Analysts* (McGraw-Hill, 2011)** — the **workflow, franchise, sector, coverage, communication, and ethics spine.** Nearly every process node, every "what the analyst actually does all day" detail, and the franchise/rankings material traces here. Valentine organizes the job around **five primary analyst tasks**: identify and monitor the critical factors that move a stock, build and update the financial forecast, use valuation to set a price target, make the stock call, and communicate the idea. That five-task spine structures Zones 1, 3, and 4. **Recency caveat:** the book predates MiFID II (2018), the research-unbundling era, and the alt-data/AI disruption of the research product — so wherever the *business model* or the *toolkit* of modern research is at issue, the book is a period source, and the map flags the gap at the node.
- **Damodaran, *The Little Book of Valuation* (Wiley, 2024 update)** — the **intrinsic-versus-relative ("pricing") backbone** of the valuation zone. The four keys to a multiple, the **companion-variable** discipline (every multiple has a fundamental it should be read against), the narrative-and-numbers / three-P test, and — bluntly stated — the structural **buy-rating bias** in sell-side recommendations all come from here.
- **Koller, Goedhart & Wessels (McKinsey), *Valuation*, 7th ed. (Wiley, 2020)** — the **value-creation and market-efficiency depth.** ROIC × growth → cash flow → value (and the hard rule that growth only creates value when ROIC exceeds the cost of capital); the **expectations treadmill** — returns are driven by performance *relative to expectations*, not in absolute terms — which grounds the entire consensus/estimate/surprise/revision cluster; the "markets price public information well but cannot price information they do not have" framing that grounds channel-checks and the mosaic; and **conservation of value**, which grounds the earnings-quality and forensic nodes. Koller also supplies the candid observation that a leading sell-side analyst *values* in DCF but *communicates* in implied multiples — the hinge of the intrinsic-vs-pricing node.
- **Penman, *Financial Statement Analysis and Security Valuation*, 5th ed. (McGraw-Hill, 2013)** — the **financial-statement-analysis and quality-of-earnings** spine behind the modeling and forensic nodes: reading the accounting, separating operating from financing, and accrual-based earnings-quality diagnostics.

Three **recency / source gaps** are flagged at the node level rather than papered over:
1. **The modern research business model** (post-MiFID-II unbundling, the collapse in research budgets, the survival economics of the franchise) — *no source covers it; Valentine predates it.* Flagged on G197 and Z5.2.
2. **AI and alternative data as a disruption of the research product itself** (not just an input) — *Koller (2020) is the most recent source and does not reach it.* Flagged on G195 and Z5.7.
3. **The securities-regulation frame** (Regulation AC, the post-Spitzer Global Research Settlement, MiFID II's conflict provisions) — *Valentine covers Reg FD and the Spitzer settlement; the IB module frames the information wall; no securities-law source sits in the folder.* Grounded on Valentine's ethics chapter plus the IB frame plus general knowledge, and flagged on G199, G200, and Z5.4–Z5.5.

---

**PART 9 · Source Gaps (Consolidated)**

*Every gap flagged at the node level, gathered here so the module's known blind spots are explicit rather than hidden. These are deliberate seams, to be addressed when the depth layer is authored.*

1. **The modern research business model (post-MiFID-II economics).** *Flagged at: Z1.7, Z5.2, Z5.7, ★G197.* No source in the folder covers research economics after the 2018 unbundling — Valentine (2011) predates it entirely. The *direction* (unbundling → budget collapse → consolidation → coverage shrinkage) is well-established general knowledge, but the *current quantitative state* of the research business (budgets, headcount, pricing models, survival economics) is the module's largest gap. **Highest-leverage fill:** a current source on the post-MiFID-II research industry.

2. **AI and alternative data as a disruption of the research product.** *Flagged at: Z2.6, Z5.7, ★G195.* Koller (2020) is the most recent source and does not reach the AI/alt-data reshaping of research; it is treated as an input (alt-data as productized channel checks) and a frontier (AI commoditizing the mechanical work), grounded in general knowledge. The forward-looking content is framed from first principles, not from a dedicated source.

3. **The securities-regulation frame.** *Flagged at: Z1.9, Z5.4, Z5.5, ★G199, ★G200.* No securities-law source sits in the folder. Reg AC, Reg FD, the Global Research Settlement, and MiFID II's conflict provisions are grounded in Valentine's ethics chapter (which covers Reg FD and the Spitzer settlement), the IB module's information wall, and general knowledge. The rules are stated at the level a learner needs, not at the level of legal practice.

4. **Sector-specific valuation depth (a deferred breadth item, not a true gap).** *Touched at: Z2.3, Z3.8.* Damodaran's special cases (banks → DDM, cyclicals/commodities → normalized earnings, young/high-growth → non-multiple methods) are flagged but not built out per sector; the sector frameworks node (Z2.3) maps the *principle* that methods differ by sector without authoring a node per sector. This is a depth-layer item, consistent with the breadth-before-depth strategy.

---

### Venture Capital

**A note on this module's sources and their character**

This map is grounded in three canonical books, with a fourth as supplementary reference:

- **Feld & Mendelson, *Venture Deals*, 4th ed. (Wiley, 2019)** — THE term-sheet and cap-table mechanics spine. Every economic and control term in Zone 3 traces here: pre/post-money valuation and the founder arithmetic trap, the option pool and the pre-money shuffle, liquidation preferences (the two-component structure: the preference itself and participation), pay-to-play, anti-dilution (weighted average vs. full ratchet), board composition, protective provisions, and the convertible note. The book's organizing insight — that the term sheet has only two things that matter, **economics and control** — structures the entire Zone 3 treatment.
- **Kupor, *Secrets of Sand Hill Road* (Portfolio/Penguin, 2019)** — the LP/GP/fund and portfolio mechanics from the VC's chair, with the founder's perspective always in frame. Grounds: how LPs construct their allocations and why VC is the power-law asset class in those portfolios; how early-stage VCs evaluate (people → product → market); reserves and follow-on strategy; board governance and the board's legal duties; the mechanics of difficult financings (down rounds, recaps); and exits. The Yale endowment example — 77% annualized VC returns over twenty years, 16% allocation — is the sharpest illustration of why manager selection (★G156) matters above all else in this asset class.
- **Mallaby, *The Power Law* (Penguin Press, 2022)** — the conceptual organizing principle of the entire module. Grounds: the power-law return distribution (G201) as the empirical fact that dictates how venture is practiced; why the power law requires VCs to make non-obvious bets on what looks like bad ideas; the history of the asset class from ARD through Sequoia and a16z. The Kupor/Mallaby pairing is important — Kupor explains the mechanics, Mallaby explains why those mechanics exist.
- **Ramsinghani, *The Business of Venture Capital*, 3rd ed. (Wiley, 2021)** — comprehensive supplementary reference covering the art of raising a fund, structuring investments, portfolio management, and exits; provides additional context on deal flow, portfolio construction, and the LP relationship.

**Recency note / source gaps**: All three primary sources predate the 2021–22 venture boom and subsequent 2022–24 reset. The current cycle — the crossover retreat, the exit/liquidity drought, the AI-investment wave — is not covered. Flagged explicitly in Part 9 and at the relevant nodes.

---

**PART 9 · Source Gaps (Consolidated)**

Four categories of deliberate gap, flagged at node level and consolidated here for the depth layer:

**Gap 1: The 2021 boom and the 2022–24 reset (the module's largest gap).**
The three primary sources were published in 2019 (Feld/Mendelson, 4th ed.), 2019 (Kupor), and 2022 (Mallaby, but covering events only through ~2020). None covers the 2021 venture boom (record capital deployment, unicorn proliferation, crossover surge), the 2022–24 reset (interest rate shock, compressed multiples, IPO market closure, crossover retreat), or the resulting exit drought and down-round wave. Flagged at: Z2.3, Z2.4, Z2.7, Z4.7, Z5.2, Z5.4, Z5.5, Z5.6. The 2022–24 reset is the most important near-term context for any practitioner-level understanding of the current VC landscape. This gap should be the first depth-layer addition when this module is updated.

**Gap 2: AI's dual role in venture.**
AI is simultaneously the dominant venture investment thesis (virtually all early-stage capital as of 2023–24 flows toward AI applications and infrastructure) and a tool reshaping how venture firms operate (AI-assisted sourcing, diligence, portfolio monitoring) and how startups are built (smaller teams, faster iteration, lower infrastructure cost). Neither dimension appears in any primary source. Flagged at: Z2.8, Z5.6. This gap will require sources published in 2023 or later and practitioner interviews or firm publications.

**Gap 3: The venture secondary market's growth.**
The secondary market for venture stakes (fund stakes and direct company stakes) has grown substantially since 2015 and accelerated in 2022–24 as the primary exit market closed. Kupor mentions reserves and fund-transfer dynamics briefly; no source addresses the dedicated venture secondary market (Lexington Partners, Greenhill Cogent, Forge, Carta's secondary market) as an asset class. Flagged at: Z5.2. This gap is meaningful because the secondary market now provides a material liquidity option that sits between the primary investment and a traditional exit.

**Gap 4: Regulatory and legal depth.**
The venture deal has regulatory dimensions that none of the primary sources addresses comprehensively: Section 409A of the IRS code (covered at a practical level but not with regulatory depth), securities law exemptions that allow startups to raise capital from accredited investors without full registration, CFIUS review for foreign VC investors in US technology companies, and the evolving regulation of crypto/token-based financing. Kupor's Chapter 6 discusses accredited investor definitions and the JOBS Act crowdfunding provisions, which provides some grounding; everything else is thin. Flagged at: Z3.12.

**Note on book availability:** All three canonical sources (*Venture Deals*, *Secrets of Sand Hill Road*, *The Power Law*) were present in the Google Drive folder. No missing-book gap. The Ramsinghani *Business of Venture Capital* (3rd ed., 2021) was also present and served as supplementary reference. This is a stronger source base than several prior modules.

---

### Real Estate

**A note on this module's sources and their character**

This map is grounded in the following in-Drive materials:

- **Geltner, Miller, Clayton & Eichholtz, *Commercial Real Estate Analysis and Investments*, 2nd ed. (South-Western, 2007)** — the academic spine, accessible from the canonical `Books For App → Real Estate` folder. Covers the DiPasquale-Wheaton four-quadrant model (the "4Q graph"), the capitalization rate and its determinants, the income approach, DCF and pro forma construction, mortgage underwriting, CMBS structure and tranching, development economics, leasing strategy, REITs, portfolio theory for real estate, and the smoothing/appraisal-lag problem in private RE indices. Chapters 1–2 ground the asset/space market distinction; Chapters 10–15 ground valuation and leverage; Chapters 16–20 ground the mortgage and CMBS; Chapter 23 grounds REITs; Chapters 27–30 ground development and leasing. **Primary source for Zone 1 (ecosystem), Zone 3 (valuation/financing), and Zone 5 (REITs/public market).**

- **"Real Estate Terms & Technical Topics" PDF** (from "03. Real Estate Finance → 2.0 Technical Topics") — a practitioner interview-prep document covering NOI, cap rates, DSCR, LTV, cash-on-cash, equity multiple, levered/unlevered IRR, debt yield, the three valuation approaches, the JV and waterfall structure, sector demand drivers, and the pro forma. **Primary grounding layer for technical definitions and the sector-demand-driver table in Zone 2.**

- **Interview prep guides from "03. Real Estate Finance → 1.0 Interview Questions"** — "Ben's Guide to Real Estate Interview Prep" and the WUREC guide, covering deal economics, valuation, and the comparative return arithmetic. Supplementary.

- **Canonical books not accessible**: The Linneman book (*Real Estate Finance and Investments: Risks and Opportunities*) in the canonical folder returned no readable content (scanned PDF). Ralph Block's *Investing in REITs* is not present in the folder. These are flagged in Part 9.

**Recency note / source gaps**: All in-Drive sources predate 2023. The post-2022 interest-rate shock, CRE value reset, office distress, the refinancing wall, AI/data-center demand, proptech, and climate-risk repricing are not covered. Flagged in Part 9 and at the relevant nodes.

---

**PART 9 · Source Gaps (Consolidated)**

All gaps listed were flagged at the node level; they are collected here for the depth-layer planning queue. This Part 9 is deliberately **larger than the prior modules'** — the Real Estate module's source base, while now confirmed canonical (Geltner et al. is accessible), covers only through the mid-2000s for the academic text and pre-2023 for the practitioner materials, leaving the current cycle almost entirely uncharted.

**1. The post-2022 interest-rate shock and CRE value reset (the module's largest gap).** The rapid rise in US interest rates beginning in 2022 drove the most significant cap-rate expansion in commercial real estate in decades, compressing property values across most sectors. None of the in-Drive sources cover this cycle. The mechanisms are described at Z4.6 (refinancing wall) and Z4.7 (distress), but the empirical detail — magnitude of value declines by sector, regional bank CRE exposure, transaction volume collapse, the emergence of distressed opportunities — must come from post-source general knowledge, flagged at each node.

**2. Office-sector distress and the work-from-home structural shift (Z2.2, Z5.6).** The structural decline in office demand post-2020, the resulting occupancy and rent declines, the value resets (40–60%+ in some CBD markets), and the regulatory and conversion landscape are post-source. The academic sources cover office as a normal cyclical sector; the current dislocation is qualitatively different and is flagged at Z2.2 and Z5.6.

**3. The data-center and AI demand wave (Z2.3, Z5.6).** The explosion in demand for data-center space driven by hyperscale cloud computing and, since 2023, AI model training is post-source in almost every dimension — the scale, the power-constraint bottleneck, the hyperscale lease structures, the geographic clustering, and the emergence of data centers as a core institutional property type. Flagged at Z2.3 and Z5.6.

**4. Proptech and AI in real-estate operations (Z5.6).** The application of machine learning to rent-comp analysis, underwriting, property management, predictive maintenance, and leasing automation is a genuine shift in practice post-source. Flagged at Z5.6 as a career-trajectory and operational-change gap.

**5. Climate-risk repricing of insurance, values, and capex obligations (Z5.6, Z3.10).** Rising property-insurance costs in coastal, wildfire, and flood-prone markets; building-decarbonization mandates and their capex implications; the ESG integration into institutional RE mandates — all post-source. Flagged at Z5.6 and tangentially at Z3.10.

**6. The post-2022 CMBS dislocation (Z3.8, Z4.6).** Disruption to the CMBS new-issue market, spreads widening on CMBS tranches, special-servicer volumes increasing on existing CMBS pools, and office-backed CMBS tranche distress — all post-source. Flagged at Z3.8.

**7. The canonical-book and source-quality note.** Unlike the prior eight modules, the canonical "Books For App → Real Estate" folder was newly created (confirmed as of the build date); Geltner et al. (*Commercial Real Estate Analysis and Investments*, 2nd ed.) is accessible and forms the academic spine. However: (a) Linneman's *Real Estate Finance and Investments* is a scanned PDF with no readable content — flagged as a file-access gap; (b) Ralph Block's *Investing in REITs* is not present in the folder; (c) Geltner (2nd ed., 2007) does not cover the post-2007 period, including the GFC's impact on CMBS and private RE, the REIT post-GFC recovery, or any of the post-2020 dynamics. The "03. Real Estate Finance" practitioner materials (Technical Topics PDF, interview guides) provide a useful second layer but are explicitly pre-2023 and interview-prep in focus. The build is grounded in what is accessible; the above gaps are deliberate seams for the depth layer.

---

### Macro & Economics

**Sources mapped**

This module is built on the **Macro** folder of the Drive library (Books For App → Macro → Macro and Market History Books, with subfolders Macro Investments and Market History). Read in depth:

- **Charles Wheelan, *Naked Economics* (Norton, rev. 2010)** — the **plain-English framework spine** for Zone 1–3: markets and prices, the circular flow and GDP ("Keeping Score"), the Federal Reserve ("why that dollar is more than paper"), inflation, international economics, trade. The primer voice the foundation layer needs.
- **Tim Harford, *The Undercover Economist Strikes Back* (Riverhead, 2014)** — the **macro-mechanics spine** for Zone 1: the *Capitol Hill Babysitting Co-op* recession (a recession as a demand shortfall — "one couple's income is another couple's spending"), output gaps, the invention of unemployment, the Phillips Machine, stimulus, and the "Cult of GNP." The clearest available treatment of *why* economies fall below potential.
- **Alan S. Blinder, *A Monetary and Fiscal History of the United States, 1961–2021* (Princeton, 2022)** — the **Fed-in-practice and inflation spine** for Zones 2–3: the rise of monetarism, "The Phillips Curve Becomes Vertical" (Friedman 1968 + Phelps; the natural rate; adaptive vs. rational expectations), stagflation and supply shocks, "Carter, Volcker, and the Conquest of Inflation," the political business cycle and central-bank independence, the GFC, Fed–Treasury coordination, and the pandemic response.
- **Milton Friedman & Anna Schwartz, *A Monetary History of the United States, 1867–1960* (NBER/Princeton, 1963)** — the **money-and-the-Great-Contraction spine**: money's role in nominal income and the thesis that the Fed turned a recession into the Great Depression by letting the money supply collapse. (Drawn on for Z2/Z3/Z5; see source-gaps note on read depth.)
- **Charles Kindleberger & Robert Aliber, *Manias, Panics, and Crashes*, 5th ed. (Wiley, 2005)** — the **credit-cycle spine** for Zone 4: the *Minsky model* (displacement → credit-fuelled boom → euphoria/overtrading → distress → revulsion/panic → crash), the pro-cyclical supply of credit, and the lender of last resort.
- **George Soros, *The Alchemy of Finance* (Wiley)** — the **reflexivity spine** for Zone 4–5: the two-way feedback between biased perceptions and fundamentals; the boom-bust pattern (self-reinforcing then self-defeating); the **credit↔collateral loop** (credit expansion inflates collateral values, which supports more credit); the regulatory cycle; currency reflexivity and the "Imperial Circle."
- **Carmen Reinhart & Kenneth Rogoff, *This Time Is Different* (Princeton, 2009)** — the **crisis-taxonomy spine** for Zone 5: the varieties of crises (inflation, currency crash, debasement, banking, external & domestic sovereign default), debt intolerance and serial default, the fragility of confidence, contagion, and the *this-time-is-different* syndrome through eight centuries.

Drawn on more selectively (read via tables of contents and targeted passages; flagged where leaned on):

- **Ray Dalio, *How Countries Go Broke: The Big Cycle* (2025)** and **Dalio, *Principles for Dealing with the Changing World Order* (2021)** — the **Big Debt Cycle** machinery (the six monetary-policy phases MP0→MP6; "beautiful deleveraging"; the four levers to reduce debt burdens; the reserve-currency cycle and the rise/fall of powers). *Dalio's dedicated **Principles for Navigating Big Debt Crises** is in the folder but is an image-only scan with no extractable text — the debt-cycle nodes are grounded in the two readable Dalio books instead; see Source Gaps.*
- **Steven Drobny, *Inside the House of Money* (2006)** and **Sebastian Mallaby, *More Money Than God* (2010)** — the global-macro **process and pioneers** (already the spine of the Hedge Fund module's macro branch; reused here for Z5.7).
- **Niall Ferguson, *The Ascent of Money* (2008)** — financial history and "what money is" (Z2.1, Z5).
- **Market-history set:** *The Great Crash 1929* (Galbraith), *Devil Take the Hindmost* (Chancellor), *Lords of Finance* (Ahamed — gold standard & the central bankers, **EPUB**), *Reminiscences of a Stock Operator* (Lefèvre) — the **historical-episode** layer for Z5.9–Z5.10.

> **Source-character note (build-time).** This module's sources split cleanly into three registers: **pedagogical primers** (Wheelan, Harford) that give the foundation layer its plain-English definitions; **policy/analytic histories** (Blinder, Friedman-Schwartz, Reinhart-Rogoff) that supply the rigorous mechanics of the Fed, inflation, and crises; and **practitioner-philosophy** (Dalio, Soros, Kindleberger, Drobny, Mallaby) that supply the cycle frameworks finance actually runs on. The map leans on the primers for Zone 1–3 definitions, on the histories for the Zone 2–3 and Zone 5 analytic nodes, and on the practitioners for the Zone 4 cycle machinery — and **flags every node whose currency or mechanics outrun its source** with a `GAP:` tag, exactly as the prior nine maps do. Two structural features recur: (1) the most recent dedicated US monetary-policy source (Blinder) runs to **2021/22**, so the post-2022 tightening cycle, the 2022–24 inflation spike and its retreat, and the current rate regime are **recency-flagged** throughout; and (2) the canonical Dalio debt-cycle text is unreadable in the folder, so those nodes lean on his two adjacent books. The graph grows at its seams.

---

**PART 4 · Source gaps & attachment points**

*Where the sources are thin, dated, silent, or unextractable — flagged as future authoring/attachment points rather than papered over. Consistent with the project's seam-flagging-over-retrofitting principle: these are honest seams, not defects.*

**1. Dalio's canonical debt-crisis text is unextractable (the largest flagged gap).** *Principles for Navigating Big Debt Crises* — Dalio's definitive, most rigorous treatment of the debt cycle, the archetypal deleveraging, and the four levers — is present in the Drive source folder as an **image-only scan with no extractable text layer**. The debt-cycle nodes (`★ G256`, and the deleveraging mechanics in Z4.2, Z5.5, Z5.8) are therefore grounded in Dalio's **two readable books** — *How Countries Go Broke* (the Big Debt Cycle, MP0→MP3, the four levers verbatim) and the *Changing World Order* material (reserve-currency succession, the Big Cycle). The frameworks are faithfully captured, but when depth layers are authored, the canonical *Principles* text should be OCR'd or re-sourced to enrich the archetypal-deleveraging templates and the historical case studies (1930s, 2008) with Dalio's fuller quantitative treatment.

**2. Recency limit — the 2022–24 tightening cycle and the current regime.** The sources' inflation and policy coverage is strongest through the 2010s and the onset of the 2021 inflation surge; Blinder's monetary history and the crisis canon do not fully cover the **2022–24 hiking cycle, the subsequent disinflation, QT, and the current rate regime** at book depth. Nodes that lean on "the modern case" — Z2.10 (political pressure on the Fed), Z3.1/Z3.4/Z3.8 (the 2021–23 surge and disinflation), Z4.5 (the 2022–23 deep inversion), Z4.6 (the 2021-loose vs. 2022-tight swing), Z5.9 (the COVID aftermath) — carry a **recency GAP**. When authored to depth, these should be refreshed against current data; the *frameworks* are stable, but the *latest levels and the resolution of the current cycle* post-date the source spine (and my knowledge cutoff).

**3. Partial extraction depth on two long sources.** Blinder (*Monetary and Fiscal History 1961–2021*) was extracted partially (~156k characters) — the early-to-mid narrative (the monetarist debate, the Phillips curve's verticalization, the 1970s, the Volcker setup) is captured in depth; the **later chapters (the GFC and COVID specifics, and the fullest post-2015 detail) were extracted only in outline**. Similarly, several canon sources (Ferguson's *Ascent of Money*, Galbraith's *Great Crash*, Chancellor's *Devil Take the Hindmost*, Ahamed's *Lords of Finance* as an EPUB) were read as **TOC + targeted snippets**, not cover-to-cover. The Z5.9 historical-episode node is accurate at the framework level but is the natural place to deepen with fuller readings when authoring the episode case studies.

**4. Contested/forward-looking theses flagged as interpretive, not settled.** Two nodes rest on *big, contested* frameworks: Z5.8 (Dalio's **Big Cycle** / the dollar's future) and parts of Z5.5 (**de-dollarization**). These are taught explicitly as **interpretive lenses and historical rhymes, not predictions** — the map flags them as Dalio's thesis about *where the world is heading*, inherently speculative, and presents opposing views (the dollar's resilience, network effects, the absence of a credible reserve alternative) rather than endorsing a forecast. This is a *deliberate* framing seam, not a source gap.

**5. Out of scope by design — the derivatives primer.** Instruments repeatedly referenced across the role modules — **futures, options, and swaps** (the tools global macro and hedge funds trade, and the mechanics behind hedging and duration) — are **not taught here**. This module homes the *macro variables* (rates, FX, credit, the cycle); the *instruments* remain a separate planned **Core Concepts: Derivatives** module (consistent with the HF and Private-Credit gap-flags). Z5.7 (global macro investing) references the instruments as *how* views are expressed but points to that future module for their mechanics — an intentional inter-module seam, not an omission.

**6. Minor definitional seams for depth-layer resolution.** A few technical objects are introduced by name and role but not fully unpacked (they are branch/leaf attachment points): the **Taylor rule** (named in Z2.3/Z2.12), **NAIRU vs. the natural rate vs. r\*** as a family (introduced across Z2.12/Z3.4 but deserving a consolidated treatment), **covered vs. uncovered interest parity** (named in Z5.2), and the **savings-investment identity** (Z5.3). These are correctly *placed* in the map but are natural spots to add leaf nodes when the module is authored to full depth.

---

### Fixed Income

**Sources mapped**

This module is built on the **Fixed Income** folder of the Drive library (parented under the Macro folder — a known layout asymmetry, flagged, not blocking). Read in depth:

- **Sunil Parameswaran, *Fixed Income Securities: Concepts and Applications* (De Gruyter, 2020)** — the **pedagogical math spine** for Zones 1–2: TVM from first principles, bond anatomy and valuation, par/premium/discount and the pull to par, day counts and accrued interest, the full yield-measure family, bootstrapping and term-structure theories, duration/convexity/immunization — plus Treasury auctions, STRIPS, and when-issued trading for Z3.1, and money-market instruments, floaters, and linkers for Z3.
- **Annette Thau, *The Bond Book*, 3rd ed. (McGraw-Hill, 2011)** — the **investor-lens spine**: "the many meanings of yield" (the Z2.5 disambiguation is hers), the life of a bond, why bond prices go up and down, Treasuries/TreasuryDirect/savings bonds, munis and taxable-equivalent yield, GNMAs and the vocabulary of prepayment, bond funds vs. individual bonds, ladders and portfolio structures (Z5.7).
- **Frank Fabozzi & Steven Mann (eds.), *The Handbook of Fixed Income Securities*, 7th ed. (McGraw-Hill)** — the **encyclopedic reference** underwriting the whole map: the risk taxonomy (Ch. 2), primary/secondary market structure (Ch. 3), bond indexes (Ch. 4), yield measures and total return (Ch. 5), the structure of interest rates (Ch. 7), duration/convexity/PVBP (Ch. 9), and the deepest instrument coverage in print — Treasuries/agencies, munis, money-market instruments, corporates and high yield with default/recovery data, MTNs, linkers, floaters, international/Eurobond, EM debt and Bradys, mortgages, agency and non-agency MBS, CMOs, ABS (cards/autos/residential), CDOs — plus corporate credit analysis (Part 4), OAS and lattice valuation (Part 5), portfolio management, financing positions, and immunization (Part 6), and credit derivatives (Part 7).
- **Bruce Tuckman & Angel Serrat, *Fixed Income Securities: Tools for Today's Markets*, 4th ed. (Wiley, 2022)** — the **modern quantitative spine**, deliberately post-LIBOR (the preface frames the edition around the SOFR transition): discount factors and arbitrage, swap/spot/forward rates, returns/spreads/P&L attribution, DV01/duration/convexity and key-rate '01s, term-structure models, **repo and financing** (Ch. 10), note/bond futures, short-term rates and their derivatives (SOFR/fed-funds futures), swaps, **corporate debt & CDS** (Ch. 14), and MBS.
- **Doug Huggins & Christian Schaller, *Fixed Income Relative Value Analysis*, 2nd ed. (Wiley, 2024)** — the **practitioner RV spine** for Z4.9/Z5: reference rates and the repo market in institutional detail (SOFR construction, the secured–unsecured basis, the September 2019 repo spike, balance-sheet shadow costs post-Basel III), asset swaps and swap-spread drivers, CDS structure and the bond–CDS basis, intra- and cross-currency basis swaps, fitted bond curves, and the analytic process for government bond markets.
- **Dirk Willer, Ram Bala Chandran & Kenneth Lam, *Trading Fixed Income and FX in Emerging Markets* (Wiley, 2020)** — the **EM spine** for Z3.12/Z5.10: the local-vs-external debt universe (GBI-EM/EMBI/CEMBI), the 65%-global/35%-local rule, the Fed and DXY as EM drivers, the EM rates cycle and central-bank reaction functions, linkers, EM credit (the 3–5yr BB sweet spot, defaults and recovery), and portfolio construction.

> **Source-character note (build-time).** The six sources split into three registers: **pedagogy** (Parameswaran, Thau) supplies the Zone 1–2 definitions and the investor lens; the **reference** (Fabozzi) underwrites the Zone 3 instrument tour and the Zone 4 credit machinery; **practitioner-quant** (Tuckman, Huggins, Willer) supplies Zones 2, 4, and 5's modern mechanics — crucially *post-SOFR*, which matters because two of the six sources (Thau 2011, Fabozzi 7th ed.) predate the LIBOR transition and several market-structure shifts (electronic trading, ETF-driven liquidity, post-Basel III dealer balance sheets). Every node whose currency outruns its source carries a `GAP:` tag, exactly as the prior ten maps do. The graph grows at its seams.

---

**PART 4 · Source gaps & attachment points**

*Where the sources are thin, dated, silent, or deliberately deferred — flagged as future authoring/attachment points rather than papered over. Consistent with the seam-flagging-over-retrofitting principle: honest seams, not defects.*

**1. The rates-derivatives mechanics layer is a designed gap (the module's largest seam).** Treasury futures, interest-rate swaps, swaptions, caps/floors, and lattice/OAS *machinery* are referenced at usage level only (Z5.4, Z3.9, Z5.9) with mechanics explicitly deferred to the planned **Derivatives** module — consistent with the standing build sequence (FI → Sectors → Derivatives) and with the identical seam the Macro map flagged (its Source Gap #5). The one deliberate exception is the **CDS (`★ G278`)**, homed here because Tuckman (Ch. 14), Fabozzi (Part 7), and Huggins (Ch. 13) treat it as constitutive of the traded-credit market; the Derivatives module should back-link G278 (and Z5.4) rather than re-home them, and Tuckman Chs. 11–13 are pre-identified as its depth sources. **The Derivatives module's FI attachment points, enumerated:** Z5.4 (futures/swaps usage), Z3.9 (option valuation & converts), `★ G277` (OAS machinery), `★ G278` (CDS mechanics/clearing), Z5.9 (swap spreads & ASW), `★ G269` (forwards as its native language).

**2. Two of six sources predate the SOFR transition and modern market structure.** Thau (2011) and Fabozzi 7e were written in the LIBOR era, before post-Basel III dealer balance-sheet constraints, before bond-ETF scale, and before electronification/portfolio trading reshaped corporate-bond liquidity. The map compensates by leaning on Tuckman 4e (2022, deliberately post-LIBOR) and Huggins 2e (2024) for everything rates-plumbing (Z5.1–Z5.3) — but retail-facing nodes grounded in Thau (Z5.7) and market-structure passages grounded in Fabozzi (Z1.7) carry explicit recency flags. When authored to depth, refresh against current market-structure data (all-to-all share, ETF create/redeem scale, TRACE evolution).

**3. The post-2019 episode file post-dates the source base almost entirely.** The map's framework nodes fully *explain* these episodes, but the episodes themselves need current-data authoring: the **September 2019 repo spike** (Huggins covers it — the one exception), **March 2020** (the Treasury seizure, the dash-for-cash, the Fed's corporate-credit facilities — Z5.1, Z4.5), the **2022 rate shock** (the worst bond-market year in modern history; the price–yield inversion made visceral — Z2.2, Z5.7; TIPS falling amid inflation — Z3.3), the **2022 UK gilt/LDI spiral** (Z5.8), and the **2023 regional-bank duration losses** (Z3.4's FHLB backstop; duration risk held-to-maturity — a `★ G267` case study). Each is pre-wired to its framework node; none requires structural change.

**4. Sector-level credit analysis is deferred by design.** Z4.8 names the industry leg of credit work and points at the planned **sector modules** (compact depth-layer clusters off ER Z2.3, per the ratified sequencing). Bank capital securities, utility regulation, energy credit — Fabozzi Part 4's specialized chapters — are that build's raw material, not this one's.

**5. Quantitative credit and RV statistics are placed, not unpacked.** Structural/reduced-form default models (Z4.8; Fabozzi Ch. 33), and Huggins's statistical engine (OU mean reversion, PCA factor mathematics — Z5.9) are named with their homes identified but deferred to depth authoring; the PCA material additionally serves the future Derivatives module's curve machinery. Willer's backtest tables (Z5.10's playbook) similarly compress to rules at map level with the full evidence layer deferred.

**6. Willer's EM data horizon (~2019) and index drift.** The EM playbook's *rules* are stable, but the 2020 EM crisis, the 2021–23 EM-hiked-first cycle, China's index weight evolution, and Russia's 2022 index ejection post-date the source — Z3.12/Z5.10 carry the recency flag.

---

## 5. Sources processed for the sector modules — DOCUMENTED (dossier handoff notes)

### Energy (Sector) — `research_dossiers/sector-energy/Handoff_Note.md`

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

### Financials (Sector) — `research_dossiers/sector-financials/Handoff_Note.md`

- **The Bankers' New Clothes** — partial (TOC reconstructed from headings)
- **Handbook of Basel III Capital** — partial (TOC reconstructed from headings)
- **The Dark Side of Valuation** — partial (TOC reconstructed from headings)
- **Competition Demystified** — partial (TOC reconstructed from headings)
- **Expectations Investing** — partial (TOC reconstructed from headings)
- **Common Stocks and Uncommon Profits and Other Writings** — partial (TOC reconstructed from headings)
- **Common Stocks and Uncommon Profits and Other Writings (alt file)** — partial (TOC reconstructed from headings)
- **Paths to Wealth Through Common Stocks** — partial (TOC reconstructed from headings)
- **The Bank Credit Analysis Handbook (Golin & Delhaise)** — **partial** (Chapters 3, 4, 9 extracted from user-exported non-DRM PDFs; remaining chapters not read)

### Information Technology (Sector) — `research_dossiers/sector-information-technology/Handoff_Note.md`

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

## 6. Nodes with no inline attribution — MISSING

A node without an inline citation may still rest on the sources named in its module's node map or dossier; the repository just does not say which passage supports it.

- **Private Equity** (103/105): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z1.11, Z1.12, Z1.13, Z1.14, Z1.15, Z1.16, Z1.17, Z1.18, Z1.19, Z1.20, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z2.13, Z2.14, Z2.15, Z2.16, Z2.17, Z2.18, Z2.19, Z2.20, Z2.21, Z2.22, Z2.23, Z2.24, Z2.25, Z2.26, Z2.27, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.11, Z3.12, Z3.13, Z3.15, Z3.16, Z3.17, Z3.18, Z3.19, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z4.8, Z4.9, Z4.10, Z4.11, Z4.12, Z4.13, Z4.14, Z4.15, Z4.16, Z4.17, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6, Z5.7, Z5.8, Z5.9, Z5.10, Z5.11, Z5.12, Z5.13, Z5.14, Z5.15, Z5.16, Z5.17, Z5.18, Z5.19, Z5.20, Z5.21, Z5.22
- **Private Credit** (78/78): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z1.11, Z1.12, Z1.13, Z1.14, Z1.15, Z1.16, Z1.17, Z1.18, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z2.13, Z2.14, Z2.15, Z2.16, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.10, Z3.11, Z3.12, Z3.13, Z3.14, Z3.15, Z3.16, Z3.17, Z3.18, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z4.8, Z4.9, Z4.10, Z4.11, Z4.12, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6, Z5.7, Z5.8, Z5.9, Z5.10, Z5.11, Z5.12, Z5.13, Z5.14
- **Investment Banking** (53/53): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z1.11, Z1.12, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z2.13, Z2.14, Z2.15, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.10, Z3.11, Z3.12, Z3.13, Z3.14, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6
- **Hedge Funds** (40/40): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6
- **Asset Management** (32/38): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.9, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z3.1, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z4.1, Z4.2, Z4.3, Z4.4, Z5.1, Z5.2, Z5.3, Z5.4, Z5.6
- **Wealth Management** (35/35): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z4.1, Z4.2, Z4.3, Z4.4, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5
- **Equity Research** (30/43): Z1.1, Z1.2, Z1.3, Z1.5, Z1.6, Z1.7, Z1.8, Z1.10, Z2.2, Z2.4, Z2.5, Z2.6, Z2.7, Z3.1, Z3.3, Z3.7, Z3.8, Z3.9, Z3.10, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z5.1, Z5.2, Z5.3, Z5.4, Z5.6, Z5.7
- **Venture Capital** (41/43): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.11, Z3.12, Z4.1, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6
- **Real Estate** (42/43): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.9, Z3.10, Z3.11, Z3.12, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6
- **Macro & Economics** (48/51): Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z4.8, Z4.9, Z4.10, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6, Z5.7, Z5.8, Z5.9
- **Fixed Income** (6/51): Z1.1, Z1.3, Z1.4, Z1.8, Z1.9, Z4.1
- **Financials (Sector)** (3/11): Z2.3, Z3.2, Z5.2
- **Information Technology (Sector)** (8/11): Z1.1, Z1.2, Z2.1, Z2.2, Z2.3, Z3.2, Z4.2, Z5.2
- **Energy (Sector)** (12/13): Z1.1, Z1.2, Z2.1, Z2.2, Z2.3, Z2.4, Z3.1, Z3.2, Z3.3, Z4.1, Z4.2, Z5.1
- **Consumer Discretionary (Sector)** (12/14): Z1.1, Z1.2, Z2.1, Z2.2, Z2.3, Z3.1, Z3.3, Z3.4, Z4.1, Z4.2, Z5.1, Z5.2
