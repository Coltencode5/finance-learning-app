# Module: Investment Banking (`investment-banking`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Investment Banking** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 53 nodes.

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
| Kind | `role` — a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`). |
| Build order | 3 of 15 |
| Status / visibility | mapped / None |
| Zones | Z1 The Investment Banking Ecosystem → Z2 The Product Groups (Types of Investment Banking Work) → Z3 Doing Deals: The Valuation Toolkit & Execution Process → Z4 Executing & Managing the Transaction → Z5 The Franchise, the Business & the Relationship |
| Zone nodes | 53 |
| Shared concepts homed here | 23 (G83–G105) |
| Explainer bullets | 231 |
| Nodes with a real-world layer | 0/53 |
| Nodes citing a source inline | 0/53 |
| Nodes with recorded gaps | 0/53 |
| Original node map | `legacy/markdown/Investment_Banking_Module_Node_Map.md` |
| Research dossier | none |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `investment-banking.z1.1` — **What Is Investment Banking?**:

> A financial intermediary that helps companies, governments, and investors raise capital, buy and sell businesses, and value assets — advising on and executing the largest financial transactions rather than lending its own balance sheet long-term.

### 2.2 Original design intent — DOCUMENTED (frozen node map)

The introduction of the original node map `legacy/markdown/Investment_Banking_Module_Node_Map.md`, reproduced verbatim. It records the author's intent, scope and sources at design time; where it differs from the canonical JSON, the JSON wins (ADR-001).

**The third structural blueprint for the finance learning app — built as an exact mirror of the PE and Private Credit modules.** This is the fully-mapped Investment Banking module: every learning node, organized into the same five zones, with quick definitions, layered explainer scopes, and knowledge-graph connections. It is deliberately the *same shape* as the PE and Credit maps so all three interlock into one graph rather than sitting as three separate courses. Investment banking is the **connective tissue of the other two modules**: the banker advises on the sale a PE fund makes (PE Zone 4 exit), arranges the debt a private-credit fund competes to provide (Credit Zone 2–3), and runs the valuation engine both disciplines rely on. A large fraction of this module's value is in the edges that cross back into PE and Credit.

**Sources mapped:** *Investment Banking: Valuation, LBOs, M&A, and IPOs* (Rosenbaum & Pearl, Wiley) — **primary spine** for the valuation toolkit, M&A processes, and capital-raising mechanics; the **Breaking Into Wall Street IB Interview Guide** module set found in the same Drive folder — *Accounting & the Three Statements*, *Equity Value, Enterprise Value & Multiples*, *Valuation & DCF Analysis*, and *M&A Deals & Merger Models* — which supply the worked, step-by-step technical layer (DCF/WACC mechanics, public comps, precedent transactions, the football field, accretion/dilution, and merger-model construction). Where these run thin or out of date, gaps are flagged in Part 9 exactly as the PE and Credit maps do.

> **Source-access note (build-time).** The Rosenbaum & Pearl PDF in the Drive folder is a scanned/image copy with no extractable text layer (and exceeds the connector's 10 MB download limit), so its chapter *structure* was used to frame the zones while the BIWS guides — which extract cleanly — supplied the authoritative node-level mechanics. Any node leaning primarily on the scanned book rather than the BIWS guides carries a `GAP:` flag so content isn't written from memory. A text-based copy of Rosenbaum & Pearl should be added to the Drive to retire those flags. *(This mirrors how the PE map flagged its thin spots — the graph grows at its seams.)*

---

##### How to read this map

Identical schema to the PE and Credit maps. Every entry is a **node** carrying four things:

| Field | What it is | Maps to app layer |
|---|---|---|
| **Quick definition** | One sentence, inline-able | Layer 1 — the hover/tap definition |
| **Explainer covers** | Bulleted scope, ordered basic → technical | Layers 2–4 — overview → mechanics → technical depth |
| **Connects to** | Every other node this links to | The graph edges |
| **Tag** | Node role (see legend) | Routing / page type |

**Legend**
- `★ GLOBAL` — a **canonical glossary node** with one standalone explainer page that everything links back to. Listed up front in the Global Glossary Layer; its deep explainer lives in a stated "home" zone.
- `[core]` — a foundational concept node within a zone.
- `[process]` — a step in a sequential workflow.
- `[branch]` — a sub-strategy or variant that opens its own sub-tree.

**Node IDs** use `Z{zone}.{n}`. Glossary nodes also get a `G{n}` index.

###### ⚠️ The shared-glossary rule (the most important thing about this map)

The app has **one global glossary**, not one per module. This module does **not** recreate primitives it shares with PE or Private Credit. Throughout the "Connects to" lines:

- **Globals `G1`–`G57` are the PE-map glossary nodes; `G58`–`G82` are the Private Credit-map glossary nodes.** This module *reuses* both sets by number. When IB puts a new spin on one — e.g., "EBITDA" seen through the lens of comparable-company screening, "enterprise value" as the output of a football field, or "leverage" as the constraint a LevFin desk solves for — that nuance is added as **new context on the existing node**, not as a new node. IRR in PE, IRR in private credit, and IRR in an IB LBO model are the *same node*.
- **Globals `G83`–`G105` are new, and this module contributes them to the app's global graph.** They are the concepts genuinely native to investment banking: the sell-side/buy-side mandate, the three core valuation methodologies and the football field that stacks them, the comparable-companies and precedent-transactions methods, WACC, accretion/dilution, synergies, the control premium, the sell-side M&A auction, the IPO and its mechanics, the underwriting spread, the league table, and the fairness opinion. Several will be *reused* by the future Equity Research module (the valuation stack, WACC, comps) and the Real Estate and Restructuring content — see Part 10.

**The bridge to Private Credit (LevFin).** Branch 2D (Leveraged Finance) is where this module fuses with the Private Credit map. A leveraged loan or high-yield bond arranged by a LevFin desk *is the same instrument* a direct lender holds — so LevFin **reuses the credit glossary wholesale** rather than rebuilding it: `★ G68` unitranche, `★ G69` floating rate/SOFR, `★ G70` spread, `★ G71` OID, `★ G72` call protection, `★ G73` PIK, `★ G78` security/lien priority, `★ G79` intercreditor, `★ G80` credit agreement, `★ G33` debt stack, `★ G34` covenant. The difference is vantage point: the banker *arranges and distributes* the paper; the credit fund *holds* it. The two modules meet on these shared nodes.

**Shared PE + Credit globals this module leans on most** (referenced, never rebuilt):
`★ G1` IRR · `★ G2` MOIC · `★ G24` EBITDA · `★ G25` EV · `★ G26` Equity value · `★ G27` Valuation multiples · `★ G28` Due diligence · `★ G29` Leverage · `★ G30` Net debt · `★ G31` Working capital · `★ G32` Sources & uses · `★ G33` Debt stack · `★ G34` Covenant · `★ G36` SPA · `★ G37` Preferred equity · `★ G40` Cap table · `★ G42` Dilution · `★ G52` Exit · `★ G53` IPO (as exit — the *investor's* view; this module owns the *issuer/process* view) · `★ G54` Trade sale · `★ G55` Secondary buyout · `★ G68` Unitranche · `★ G69` Floating rate/SOFR · `★ G70` Spread · `★ G71` OID · `★ G72` Call protection · `★ G73` PIK · `★ G78` Security/lien · `★ G79` Intercreditor · `★ G80` Credit agreement.

---

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`role` module: a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The Investment Banking Ecosystem** (front door `Z1.1`, 12 nodes): `Z1.1` What Is Investment Banking?; `Z1.2` What Banks Actually Do: The Three Franchises; `Z1.3` Sell-Side vs. Buy-Side; `Z1.4` Coverage Groups vs. Product Groups; `Z1.5` The Client: Who Hires a Bank, and Why; `Z1.6` The Financial Sponsors Coverage Relationship; `Z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads; `Z1.8` The Pitch and the Mandate; `Z1.9` The Deal Team & the Analyst's Role; `Z1.10` The Regulatory & Reputational Frame; `Z1.11` League Tables & the Franchise (intro); `Z1.12` How IB Connects to PE and Private Credit
- **Zone 2 — The Product Groups (Types of Investment Banking Work)** (front door `Z2.1`, 15 nodes): `Z2.1` The Investment Banking Product Spectrum; `Z2.2` M&A Advisory Defined; `Z2.3` Buy-Side vs. Sell-Side M&A Mandates; `Z2.4` Accretion / Dilution & the Merger Model; `Z2.5` Synergies, Premiums & Value Creation in M&A; `Z2.6` M&A Deal Structures & Consideration; `Z2.7` Equity Capital Markets Defined; `Z2.8` The IPO (Issuer & Process View); `Z2.9` Follow-Ons, Converts & Other Equity Products; `Z2.10` Debt Capital Markets Defined; `Z2.11` Leveraged Finance Defined; `Z2.12` The Leveraged Debt Toolkit; `Z2.13` Syndication, Covenants & Documentation in LevFin; `Z2.14` Restructuring Advisory Defined; `Z2.15` Restructuring Analytics & the Distressed Toolkit
- **Zone 3 — Doing Deals: The Valuation Toolkit & Execution Process** (front door `Z3.1`, 14 nodes): `Z3.1` Equity Value vs. Enterprise Value & the Bridge; `Z3.2` The Three Methodologies (overview); `Z3.3` Comparable Companies Analysis; `Z3.4` Precedent Transactions Analysis; `Z3.5` Discounted Cash Flow Analysis; `Z3.6` Unlevered Free Cash Flow; `Z3.7` WACC & Terminal Value; `Z3.8` Supplemental Valuation Methods; `Z3.9` The Valuation Football Field; `Z3.10` The Pitch & Winning the Mandate; `Z3.11` Due Diligence & the Data Room; `Z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach; `Z3.13` Negotiation, Documentation & the Fairness Opinion; `Z3.14` Signing, Closing & Announcement
- **Zone 4 — Executing & Managing the Transaction** (front door `Z4.1`, 6 nodes): `Z4.1` Managing a Live Transaction; `Z4.2` Building & Maintaining the Model Through the Deal; `Z4.3` Managing the Financing; `Z4.4` Coordinating Advisors & Workstreams; `Z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On; `Z4.6` When Deals Break or Restructure
- **Zone 5 — The Franchise, the Business & the Relationship** (front door `Z5.1`, 6 nodes): `Z5.1` The Franchise: What a Bank Is Really Selling; `Z5.2` League Tables & Competitive Position; `Z5.3` The Client Relationship as the Asset; `Z5.4` How Banks Compete: Scale vs. Boutique, and Regulation; `Z5.5` Talent, the Career & the Buy-Side Exit; `Z5.6` Where Investment Banking Is Heading

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Private Equity: 61 link(s) — `private-equity.z4.13` Exit Paths; `G33` Debt stack / Funding instruments; `G36` SPA (Sale & Purchase Agreement); `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z3.10` DCF & Cost of Capital; `G42` Dilution
- Private Credit: 34 link(s) — `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `private-credit.z1.1` What Is Private Credit?; `private-credit.z2.2` Direct Lending; `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management; `G61` Recovery rate / Loss Given Default (LGD); `G69` Floating rate / Reference rate (SOFR)

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Equity Research: 54 link(s) — `investment-banking.z1.10` The Regulatory & Reputational Frame; `investment-banking.z2.8` The IPO (Issuer & Process View); `G83` Sell-side vs. buy-side; `G88` Comparable companies analysis ("comps"); `G90` Discounted Cash Flow (DCF); `G94` Valuation football field
- Hedge Funds: 22 link(s) — `G99` Control premium; `investment-banking.z1.2` What Banks Actually Do: The Three Franchises; `G83` Sell-side vs. buy-side; `G87` The valuation toolkit / "the three methodologies"; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `investment-banking.z1.12` How IB Connects to PE and Private Credit
- Asset Management: 14 link(s) — `G90` Discounted Cash Flow (DCF); `G83` Sell-side vs. buy-side; `G87` The valuation toolkit / "the three methodologies"; `G88` Comparable companies analysis ("comps"); `investment-banking.z1.2` What Banks Actually Do: The Three Franchises; `investment-banking.z1.3` Sell-Side vs. Buy-Side
- Consumer Discretionary (Sector): 11 link(s) — `G88` Comparable companies analysis ("comps"); `G89` Precedent transactions analysis ("deal comps"); `G87` The valuation toolkit / "the three methodologies"; `G90` Discounted Cash Flow (DCF); `G91` WACC (Weighted Average Cost of Capital); `G92` Unlevered Free Cash Flow (UFCF)
- Energy (Sector): 10 link(s) — `G87` The valuation toolkit / "the three methodologies"; `G88` Comparable companies analysis ("comps"); `G89` Precedent transactions analysis ("deal comps"); `G90` Discounted Cash Flow (DCF); `G91` WACC (Weighted Average Cost of Capital); `G92` Unlevered Free Cash Flow (UFCF)
- Financials (Sector): 10 link(s) — `G101` Underwriting; `investment-banking.z1.1` What Is Investment Banking?; `G88` Comparable companies analysis ("comps"); `G91` WACC (Weighted Average Cost of Capital); `G92` Unlevered Free Cash Flow (UFCF); `G95` Equity Value ↔ Enterprise Value bridge
- Real Estate: 9 link(s) — `G90` Discounted Cash Flow (DCF); `investment-banking.z2.8` The IPO (Issuer & Process View); `G87` The valuation toolkit / "the three methodologies"; `G88` Comparable companies analysis ("comps"); `G93` Terminal value; `G94` Valuation football field
- Venture Capital: 9 link(s) — `G102` The IPO (issuer/process view); `investment-banking.z2.8` The IPO (Issuer & Process View); `G83` Sell-side vs. buy-side; `G97` Merger model
- Fixed Income: 4 link(s) — `G103` The underwriting spread / gross spread; `G90` Discounted Cash Flow (DCF); `G95` Equity Value ↔ Enterprise Value bridge
- Information Technology (Sector): 4 link(s) — `G88` Comparable companies analysis ("comps"); `G90` Discounted Cash Flow (DCF); `G92` Unlevered Free Cash Flow (UFCF); `G102` The IPO (issuer/process view)
- Wealth Management: 4 link(s) — `G102` The IPO (issuer/process view)
- Macro & Economics: 3 link(s) — `G91` WACC (Weighted Average Cost of Capital)

**Not linked in either direction:** none.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G53` IPO (as exit) ↔ `G102` The IPO (issuer/process view); `G88` Comparable companies analysis ("comps") ↔ `G318` Comparable store sales ("comps") (Z3.1); `G89` Precedent transactions analysis ("deal comps") ↔ `G318` Comparable store sales ("comps") (Z3.1)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G83 | Sell-side vs. buy-side | The two sides of every Wall Street transaction — the sell-side (banks, brokers) that advises, structures, and distributes, versus the buy-side (PE, hedge funds, asset managers) that invests; the line that defines a banking career. | equity-research.z1.3 | 4 |
| G84 | The advisory mandate / engagement | A bank's signed appointment to act for a client on a transaction, defining scope, the success fee, and exclusivity — the thing a pitch competes to win. | investment-banking.z1.8 | 0 |
| G85 | The pitch / pitchbook | The presentation a bank builds to win a mandate — market read, strategic options, a valuation view, and "why us." | investment-banking.z3.10 | 0 |
| G86 | Coverage vs. product groups | How a bank is organized — industry "coverage" bankers who own the client relationship versus "product" bankers (M&A, ECM, DCM, LevFin) who execute the deal type. | investment-banking.z1.4 | 0 |
| G87 | The valuation toolkit / "the three methodologies" | The banker's standard trio for valuing a company — comparable companies, precedent transactions, and DCF — run together because each checks the others. | hedge-funds.z3.2 | 6 |
| G88 | Comparable companies analysis ("comps") | Valuing a company off the trading multiples of similar public companies — a market-based, relative valuation. | investment-banking.z3.3 | 8 |
| G89 | Precedent transactions analysis ("deal comps") | Valuing a company off the multiples paid in prior M&A deals for similar companies — relative valuation that bakes in a control premium. | investment-banking.z3.4 | 4 |
| G90 | Discounted Cash Flow (DCF) | Valuing a company by projecting its unlevered free cash flow and discounting it to present value at WACC — the intrinsic, cash-flow-based method. | investment-banking.z3.5 | 8 |
| G91 | WACC (Weighted Average Cost of Capital) | The blended after-tax cost of a company's debt and equity, weighted by capital structure — the discount rate that pairs with unlevered free cash flow. | investment-banking.z3.7 | 6 |
| G92 | Unlevered Free Cash Flow (UFCF) | Cash flow from the core business available to all investors before financing — NOPAT + D&A ± change in working capital − CapEx; the numerator in a DCF. | investment-banking.z3.6 | 5 |
| G93 | Terminal value | The lump-sum value of a company's cash flows beyond the explicit forecast, via perpetuity-growth or an exit multiple — usually most of a DCF's value. | investment-banking.z3.7 | 5 |
| G94 | Valuation football field | The summary chart stacking the value range from each methodology side by side, framing where a company is "worth" — the banker's headline output. | investment-banking.z3.9 | 5 |
| G95 | Equity Value ↔ Enterprise Value bridge | The walk between what the whole business is worth (EV) and what the shareholders' stake is worth (equity value) — adding cash, subtracting debt and other claims. | investment-banking.z3.1 | 6 |
| G96 | Accretion / dilution analysis | The test of whether an acquisition raises (accretive) or lowers (dilutive) the buyer's earnings per share — M&A's first-pass scorecard. | investment-banking.z2.4 | 0 |
| G97 | Merger model | The integrated model combining buyer and target, the financing, and the synergies to project the combined company's EPS and returns. | investment-banking.z4.2 | 1 |
| G98 | Synergies | The added value from combining two companies — cost savings and revenue gains — that justifies paying a premium. | investment-banking.z2.5 | 0 |
| G99 | Control premium | The extra amount above a target's unaffected share price an acquirer must pay to take control — typically 10–30%, and the reason deal comps run rich. | investment-banking.z2.5 | 1 |
| G100 | Consideration mix (cash / stock / debt) | How a buyer funds a purchase — its blend of cash on hand, new debt, and its own stock — which drives accretion/dilution and risk. | investment-banking.z2.6 | 0 |
| G101 | Underwriting | A bank's commitment to raise capital for an issuer — buying the securities to resell, taking on placement risk for a fee. | investment-banking.z2.7 | 1 |
| G102 | The IPO (issuer/process view) | A company's first sale of shares to the public — the registration, pricing, and allocation process a bank runs (distinct from G53, the PE exit view of the same event). | investment-banking.z2.8 | 6 |
| G103 | The underwriting spread / gross spread | The discount underwriters take between the price paid to the issuer and the price sold to investors — the bank's fee on a securities offering. | investment-banking.z1.7 | 2 |
| G104 | League tables | The published rankings of banks by deal volume and fees — the scoreboard that drives the franchise, pitches, and banker prestige. | investment-banking.z1.11 | 1 |
| G105 | Fairness opinion | A bank's formal letter that a deal's price is fair to shareholders from a financial point of view — a board's due-diligence and litigation shield. | investment-banking.z3.13 | 0 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The Investment Banking Ecosystem | 12 | 75% | 75% | 50% | 67% | 100% | 17% | 25% | 58% |
| Zone 2 The Product Groups (Types of Investment Banking Work) | 15 | 40% | 80% | 47% | 87% | 93% | 0% | 27% | 33% |
| Zone 3 Doing Deals: The Valuation Toolkit & Execution Process | 14 | 79% | 57% | 57% | 93% | 100% | 29% | 57% | 64% |
| Zone 4 Executing & Managing the Transaction | 6 | 17% | 67% | 17% | 67% | 100% | 33% | 33% | 67% |
| Zone 5 The Franchise, the Business & the Relationship | 6 | 50% | 50% | 33% | 33% | 100% | 17% | 50% | 50% |
| **Module** | 53 | 57% | 68% | 45% | 75% | 98% | 17% | 38% | 53% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- none detected (citations without a chapter/part/page marker are not detected).

**Nodes with no inline attribution (MISSING):** 53/53: Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z1.11, Z1.12, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z2.13, Z2.14, Z2.15, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.10, Z3.11, Z3.12, Z3.13, Z3.14, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6.

## 8. Known limitations and gaps — DOCUMENTED

- No structured gaps are recorded on this module's nodes.

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| 6 | investment-banking.z3.13 | PE Z3.20 | PE Zone 3 ends at Z3.19 | PE Z3.17 (SPA) or Z3.19 (equity documentation) — "transaction documentation" | FIXED — `connects_to` → `private-equity.z3.16` (PE Transaction Documentation) |
| 7 | investment-banking.z3.14 | PE Z3.20 | same | same as #6 | FIXED — `connects_to` → `private-equity.z3.16` |

From the original node map — *PART 9 · Source gaps — material we need but don't have*:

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

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 6 Observation (17%) and 7 Transmission (38%). Which nodes most need that content, and which sources supply it?
2. 53 of 53 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Private Equity, Private Credit. It has no links with: none. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/investment-banking/zones/`.

### Zone 1 — The Investment Banking Ecosystem

#### `investment-banking.z1.1` — What Is Investment Banking?

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** A financial intermediary that helps companies, governments, and investors raise capital, buy and sell businesses, and value assets — advising on and executing the largest financial transactions rather than lending its own balance sheet long-term.

**Explainer (DOCUMENTED):**

- The simple model: a bank sells advice and access to capital markets, earning fees rather than holding assets to maturity.
- The three core franchises: advisory (M&A and restructuring), capital markets (raising equity and debt), and the supporting markets/sales & trading and research businesses.
- Investment banking (the advisory + capital-raising business) vs. the broader "investment bank" (which also houses trading, research, and asset management).
- Bulge-bracket vs. elite-boutique vs. middle-market banks — who competes for what.
- Why companies hire bankers at all: specialized expertise, market access, a credible third-party valuation, and bandwidth at a transaction's peak.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.1` What Is Private Equity? *(module: Private Equity)* — “and across the aisle: PE Z1.1 (the buy-side client) and Credit Z1.1 (the lender the LevFin desk syndicates to).” [INFERRED type: application]
- → `private-credit.z1.1` What Is Private Credit? *(module: Private Credit)* — “and across the aisle: PE Z1.1 (the buy-side client) and Credit Z1.1 (the lender the LevFin desk syndicates to).” [INFERRED type: application]
- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises — “Z1.2”
- → `investment-banking.z1.3` Sell-Side vs. Buy-Side — “Z1.3 (★ G83 sell-side/buy-side)”
- → `investment-banking.z2.1` The Investment Banking Product Spectrum — “Z2.1 (the product spectrum)”
- → `G83` Sell-side vs. buy-side — “Z1.3 (★ G83 sell-side/buy-side)”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit”

**Referenced by (DERIVED):** 8 node(s) — `investment-banking.z1.2` What Banks Actually Do: The Three Franchises; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `investment-banking.z1.11` League Tables & the Franchise (intro); `investment-banking.z2.1` The Investment Banking Product Spectrum; `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling; `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation; `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise; `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `investment-banking.z1.2` — What Banks Actually Do: The Three Franchises

- local ID `Z1.2` · tag `core`
- **Quick definition (DOCUMENTED):** The division of an investment bank into advisory, capital markets, and markets/research businesses — and how a "deal" flows across them.

**Explainer (DOCUMENTED):**

- Advisory: sell-side and buy-side M&A, restructuring, fairness opinions — paid on success.
- Capital markets: equity capital markets (ECM) and debt capital markets (DCM) — raising money by issuing securities, paid via the underwriting spread.
- Sales & trading and research: the secondary-market machine that prices, distributes, and supports the securities the bank underwrites (the bridge to the buy-side).
- How one client need (e.g., "we want to grow") can touch all three (buy a competitor via M&A, fund it via DCM, support the stock via research).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.1` What Is Investment Banking? — “Z1.1”
- → `investment-banking.z2.1` The Investment Banking Product Spectrum — “Z2.1”
- → `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads — “Z1.7 (the fee model)”
- → `G86` Coverage vs. product groups — “★ G86 coverage vs. product” [INFERRED type: contrast / boundary]
- → `G101` Underwriting — “★ G101 underwriting.” [INFERRED type: application]

**Referenced by (DERIVED):** 10 node(s) — `asset-management.z1.9` Where Asset Management Sits on the Buy-Side; `equity-research.z1.3` Sell-Side vs. Buy-Side vs. Independent Research; `equity-research.z2.4` Branch — Sell-Side Research; `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing; `hedge-funds.z3.1` Idea Generation & Sourcing; `investment-banking.z1.1` What Is Investment Banking?; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `investment-banking.z1.4` Coverage Groups vs. Product Groups; `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads; `investment-banking.z2.7` Equity Capital Markets Defined

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.1` What Is Investment Banking? (zone_order)

#### `investment-banking.z1.3` — Sell-Side vs. Buy-Side

- local ID `Z1.3` · tag `global` · home of `G83` Sell-side vs. buy-side
- **Quick definition (DOCUMENTED):** The defining split of the industry — the sell-side (banks and brokers) that advises, structures, and distributes securities, versus the buy-side (PE, hedge funds, asset managers, pensions) that invests capital.

**Explainer (DOCUMENTED):**

- Who sits on each side and what each is paid for (fees and spreads vs. investment returns and carry).
- Why the same person's skills transfer across the line — and why the classic career path runs sell-side analyst → buy-side associate.
- The information and incentive differences: the sell-side serves a transaction; the buy-side owns a position.
- How the two sides need each other: the sell-side originates and distributes what the buy-side buys.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.1` What Is Private Equity? *(module: Private Equity)* — “Z1.1” [note attribution ambiguous]
- → `private-credit.z1.1` What Is Private Credit? *(module: Private Credit)* — “Z1.1” [note attribution ambiguous]
- → `investment-banking.z1.1` What Is Investment Banking? — “Z1.1” [note attribution ambiguous]
- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises — “Z1.2”
- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1 (the franchise)”
- → `G84` The advisory mandate / engagement — “★ G84 mandate.”

**Referenced by (DERIVED):** 7 node(s) — `asset-management.z1.1` What Is Asset Management?; `hedge-funds.z1.1` What Is a Hedge Fund?; `investment-banking.z1.1` What Is Investment Banking?; `investment-banking.z1.5` The Client: Who Hires a Bank, and Why; `investment-banking.z1.9` The Deal Team & the Analyst's Role; `investment-banking.z1.12` How IB Connects to PE and Private Credit; `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.2` What Banks Actually Do: The Three Franchises (zone_order); `investment-banking.z1.1` What Is Investment Banking? (connects_to_hint)

#### `investment-banking.z1.4` — Coverage Groups vs. Product Groups

- local ID `Z1.4` · tag `global` · home of `G86` Coverage vs. product groups
- **Quick definition (DOCUMENTED):** The two-axis way a bank is organized — industry "coverage" bankers who own the client relationship, and "product" bankers (M&A, ECM, DCM, LevFin, Restructuring) who execute a given transaction type.

**Explainer (DOCUMENTED):**

- Coverage (a.k.a. industry groups): healthcare, TMT, industrials, FIG, etc. — relationship owners and sector experts.
- Product groups: M&A, ECM, DCM, Leveraged Finance, Restructuring — deep transactional specialists.
- How the two collaborate on a live deal (coverage brings the client and the strategic view; product brings the execution).
- Why this matters for a career: generalist relationship skills vs. specialist technical depth.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises — “Z1.2”
- → `investment-banking.z2.1` The Investment Banking Product Spectrum — “Z2.1 (the product groups *are* Zone 2's branches)”
- → `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “Z3.1 (the pitch)”
- → `G84` The advisory mandate / engagement — “★ G84 mandate.”

**Referenced by (DERIVED):** 3 node(s) — `equity-research.z1.6` The Research Team & the Analyst's Role; `investment-banking.z1.9` The Deal Team & the Analyst's Role; `investment-banking.z2.1` The Investment Banking Product Spectrum

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.3` Sell-Side vs. Buy-Side (zone_order); `investment-banking.z1.2` What Banks Actually Do: The Three Franchises (connects_to_hint)

#### `investment-banking.z1.5` — The Client: Who Hires a Bank, and Why

- local ID `Z1.5` · tag `core`
- **Quick definition (DOCUMENTED):** The range of entities that retain investment banks — public and private corporations, financial sponsors (PE), founders and families, governments, and other institutions — and the needs that bring them in.

**Explainer (DOCUMENTED):**

- Corporates: sell a division, buy a competitor, raise growth capital, defend against a raider.
- Financial sponsors (PE firms): a bank's most repeat-heavy client — buying platforms, financing buyouts, and selling portfolio companies. (The sponsor relationship is a franchise unto itself.)
- Founders/families: succession, liquidity, a first institutional raise.
- The trigger events: growth, succession, distress, opportunism, activist pressure, going public.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.13` Exit Paths *(module: Private Equity)* — “PE Z4.13 (the sponsor exit a banker runs)”
- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics *(module: Private Equity)* — “PE Z2.21 (the buyout a LevFin desk funds)” [INFERRED type: application]
- → `investment-banking.z1.3` Sell-Side vs. Buy-Side — “Z1.3”
- → `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “Z3.1 (winning the work)”
- → `G84` The advisory mandate / engagement — “★ G84 mandate.”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z1.6` The Financial Sponsors Coverage Relationship; `investment-banking.z1.8` The Pitch and the Mandate; `investment-banking.z5.3` The Client Relationship as the Asset

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.4` Coverage Groups vs. Product Groups (zone_order); `investment-banking.z1.3` Sell-Side vs. Buy-Side (connects_to_hint)

#### `investment-banking.z1.6` — The Financial Sponsors Coverage Relationship

- local ID `Z1.6` · tag `core`
- **Quick definition (DOCUMENTED):** The dedicated effort banks make to serve PE firms — the single most transaction-dense client type, generating M&A, financing, and exit mandates in a repeating cycle.

**Explainer (DOCUMENTED):**

- Why sponsors are prized clients: they transact constantly and predictably across the fund lifecycle.
- The full sponsor wallet: buy-side advisory on acquisitions, LevFin to fund them, sell-side advisory on exits, IPOs as an exit route, dividend-recap financings.
- The "sponsor coverage" group and how it sits across product teams.
- The flywheel: win the buy-side, then the financing, then the eventual sell-side or IPO.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.4` The PE Fund Lifecycle (10+2) *(module: Private Equity)* — “PE Z1.4 (the fund lifecycle that generates the deal flow)”
- → `private-equity.z4.17` Dividend Recapitalization *(module: Private Equity)* — “PE Z4.17 (dividend recaps)”
- → `investment-banking.z1.5` The Client: Who Hires a Bank, and Why — “Z1.5”
- → `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “Z2.4 (LevFin)”
- → `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A — “Z2.5 (Restructuring)”
- → `G55` Secondary buyout (SBO) *(module: Private Equity)* — “★ G55 secondary buyout.”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On; `investment-banking.z5.3` The Client Relationship as the Asset

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.5` The Client: Who Hires a Bank, and Why (zone_order)

#### `investment-banking.z1.7` — How Banks Make Money: Advisory Fees & Underwriting Spreads

- local ID `Z1.7` · tag `global` · home of `G103` The underwriting spread / gross spread
- **Quick definition (DOCUMENTED):** The two engines of investment-banking revenue — success-based advisory fees on M&A/restructuring, and the underwriting spread earned on capital raised.

**Explainer (DOCUMENTED):**

- Advisory (M&A) fees: success fees scaled to deal size (often with retainers and "Lehman formula"-style tiers); paid only if the deal closes.
- Underwriting spread (G103): the gross spread between what the bank pays the issuer and what it sells to investors — split into management fee, underwriting fee, and selling concession.
- Restructuring fees (monthly + completion); financing fees on arranged debt.
- Why advisory is capital-light and high-margin, and how league-table position drives pricing power.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises — “Z1.2”
- → `investment-banking.z2.10` Debt Capital Markets Defined — “★ G103 underwriting spread (deep in Z2.10)” [INFERRED type: application]
- → `investment-banking.z5.2` League Tables & Competitive Position — “Z5.2.”
- → `G101` Underwriting — “★ G101 underwriting” [INFERRED type: application]
- → `G103` The underwriting spread / gross spread — “★ G103 underwriting spread (deep in Z2.10)” [INFERRED type: application]
- → `G104` League tables — “★ G104 league tables”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z1.2` What Banks Actually Do: The Three Franchises; `investment-banking.z1.10` The Regulatory & Reputational Frame; `investment-banking.z1.11` League Tables & the Franchise (intro); `investment-banking.z5.2` League Tables & Competitive Position

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.6` The Financial Sponsors Coverage Relationship (zone_order); `investment-banking.z1.2` What Banks Actually Do: The Three Franchises (connects_to_hint)

#### `investment-banking.z1.8` — The Pitch and the Mandate

- local ID `Z1.8` · tag `global` · home of `G84` The advisory mandate / engagement
- **Quick definition (DOCUMENTED):** The competitive process by which a bank wins the right to advise — pitching its market read, strategic options, and valuation view to earn a signed engagement.

**Explainer (DOCUMENTED):**

- The pitchbook (G85): situation analysis, strategic alternatives, a preliminary valuation (the football field), and credentials.
- The "bake-off"/beauty parade where banks compete for the mandate.
- The engagement letter: scope, the success fee, exclusivity, indemnification, tail provisions.
- Why a pitch is mostly judgment and relationship wrapped around analysis.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.5` The Client: Who Hires a Bank, and Why — “Z1.5”
- → `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “Z3.1 (deep on the pitch)”
- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1.”
- → `G85` The pitch / pitchbook — “★ G85 pitchbook”
- → `G94` Valuation football field — “★ G94 football field”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z3.10` The Pitch & Winning the Mandate

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads (zone_order); `investment-banking.z1.5` The Client: Who Hires a Bank, and Why (connects_to_hint)

#### `investment-banking.z1.9` — The Deal Team & the Analyst's Role

- local ID `Z1.9` · tag `core`
- **Quick definition (DOCUMENTED):** The staffing pyramid of a live deal — analyst, associate, VP, director, MD — and who does what from model to close.

**Explainer (DOCUMENTED):**

- The hierarchy and the division of labor (analysts build, associates check, VPs manage, MDs originate).
- The analyst's core outputs: the model, the pitchbook, the comps, the data room, the buyer/lender outreach.
- The culture, hours, and the "two-year analyst program → buy-side or business school" path.
- How deal teams interface with coverage, product, legal, and the client.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.4` Coverage Groups vs. Product Groups — “Z1.4”
- → `investment-banking.z1.3` Sell-Side vs. Buy-Side — “Z1.3 (the exit to the buy-side)”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit.”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z4.1` Managing a Live Transaction; `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.8` The Pitch and the Mandate (zone_order); `investment-banking.z1.3` Sell-Side vs. Buy-Side (connects_to_hint); `investment-banking.z1.4` Coverage Groups vs. Product Groups (connects_to_hint)

#### `investment-banking.z1.10` — The Regulatory & Reputational Frame

- local ID `Z1.10` · tag `core`
- **Quick definition (DOCUMENTED):** The rules and conflicts that govern banking — securities-law underwriting liability, the research/banking "wall," conflict management, and the reputational capital a franchise runs on.

**Explainer (DOCUMENTED):**

- Underwriting due-diligence and liability under the securities laws (why the diligence is real).
- The information barrier ("Chinese wall") between banking and research/trading, post-Global-Settlement.
- Conflicts: stapled financing, advising both buyer relationships, fairness-opinion independence.
- Reputation as the asset — why league-table credibility and a clean record win mandates.
- (Recency/coverage flag: post-2008 structural reforms and the modern conflict regime are sketched in the source spine — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads — “Z1.7”
- → `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion — “Z3.13 (fairness opinions in process)”
- → `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation — “Z5.4 (the franchise & regulation)”
- → `G105` Fairness opinion — “★ G105 fairness opinion”
- → `G101` Underwriting — “★ G101 underwriting.” [INFERRED type: application]

**Referenced by (DERIVED):** 10 node(s) — `equity-research.z1.8` The Sales / Trading / Research Triangle; `equity-research.z1.9` The Regulatory & Conflict Frame; `equity-research.z4.6` Managing Company Relationships; `equity-research.z5.3` The Sales / Trading / Research Triangle, In Depth; `equity-research.z5.4` The Research/Banking Conflict & the Global Research Settlement; `equity-research.z5.5` Regulation AC, Reg FD & Compliance; `investment-banking.z3.11` Due Diligence & the Data Room; `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion; `investment-banking.z4.4` Coordinating Advisors & Workstreams; `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.9` The Deal Team & the Analyst's Role (zone_order); `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads (connects_to_hint)

#### `investment-banking.z1.11` — League Tables & the Franchise (intro)

- local ID `Z1.11` · tag `global` · home of `G104` League tables
- **Quick definition (DOCUMENTED):** The published rankings of banks by deal volume and fees — the industry scoreboard that shapes pitches, pay, prestige, and the pecking order.

**Explainer (DOCUMENTED):**

- How league tables are compiled (by value and by count; by product and region) and gamed.
- Why position matters: credibility in pitches, pricing power, talent attraction.
- The gap between "bulge-bracket scale" and "boutique advisory quality" league positions.
- Pointer to the deep franchise node in Zone 5.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads — “Z1.7”
- → `investment-banking.z5.2` League Tables & Competitive Position — “★ G104 (deep in Z5.2)”
- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1”
- → `investment-banking.z1.1` What Is Investment Banking? — “Z1.1.”
- → `G104` League tables — “★ G104 (deep in Z5.2)”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling; `investment-banking.z5.2` League Tables & Competitive Position

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.10` The Regulatory & Reputational Frame (zone_order); `investment-banking.z1.1` What Is Investment Banking? (connects_to_hint); `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads (connects_to_hint)

#### `investment-banking.z1.12` — How IB Connects to PE and Private Credit

- local ID `Z1.12` · tag `core`
- **Quick definition (DOCUMENTED):** The map of where investment banking touches the two sibling modules — as advisor, financier, and valuation engine to the buy-side.

**Explainer (DOCUMENTED):**

- IB → PE: sell-side advisor on the deals PE buys and sells; the IPO route for exits; the LBO/valuation toolkit PE borrows wholesale.
- IB → Private Credit: the LevFin desk originates and syndicates the very loans direct lenders compete to hold (and increasingly lose share to).
- The shared analytical spine: EBITDA, EV/equity value, the debt stack, comps, the LBO model — one glossary across all three modules.
- Why studying all three together reveals one deal seen from three seats (advisor, owner, lender).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics *(module: Private Equity)* — “PE Z2.21 (the LBO)”
- → `private-equity.z4.13` Exit Paths *(module: Private Equity)* — “PE Z4.13 (exits)”
- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market *(module: Private Credit)* — “Credit Z1.7 (private credit vs. the syndicated market IB runs)” [INFERRED type: contrast / boundary]
- → `investment-banking.z1.3` Sell-Side vs. Buy-Side — “Z1.3”
- → `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “Z2.4 (LevFin — the bridge)”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit.”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.11` League Tables & the Franchise (intro) (zone_order); `investment-banking.z1.3` Sell-Side vs. Buy-Side (connects_to_hint)

### Zone 2 — The Product Groups (Types of Investment Banking Work)

#### `investment-banking.z2.1` — The Investment Banking Product Spectrum

- local ID `Z2.1` · tag `core`
- **Quick definition (DOCUMENTED):** A map of the five core product lines by what they do — advise on ownership change (M&A, Restructuring) versus raise capital (ECM, DCM, LevFin) — and how risk, fees, and market cycle differ across them.

**Explainer (DOCUMENTED):**

- The two families: advisory (M&A, Restructuring — paid on success, capital-light) and capital markets (ECM, DCM, LevFin — paid on the spread, distribution-driven).
- The cyclicality split: M&A and ECM boom in good markets; Restructuring booms in bad ones; DCM is the steady base; LevFin tracks the credit cycle.
- How the required skillset differs across branches (negotiation/process vs. markets/distribution vs. structuring/credit).
- Which buy-side clients each branch serves (strategics, sponsors, institutional investors, creditors).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.4` Coverage Groups vs. Product Groups — “Z1.4 (product groups)”
- → `investment-banking.z1.1` What Is Investment Banking? — “Z1.1. ## Branch 2A — Mergers & Acquisitions (M&A) Advisory”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z1.1` What Is Investment Banking?; `investment-banking.z1.2` What Banks Actually Do: The Three Franchises; `investment-banking.z1.4` Coverage Groups vs. Product Groups; `investment-banking.z5.3` The Client Relationship as the Asset

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z1.12` How IB Connects to PE and Private Credit (zone_order); `investment-banking.z1.1` What Is Investment Banking? (connects_to_hint); `investment-banking.z1.4` Coverage Groups vs. Product Groups (connects_to_hint)

#### `investment-banking.z2.2` — M&A Advisory Defined

- local ID `Z2.2` · tag `branch`
- **Quick definition (DOCUMENTED):** Advising a company on buying, selling, or combining with another — the flagship advisory product, split into sell-side (representing a seller) and buy-side (representing an acquirer).

**Explainer (DOCUMENTED):**

- Sell-side vs. buy-side mandates (distinct from the industry-wide ★ G83 sell-side/buy-side split — here it means which party in the deal the bank represents).
- What the advisor delivers: valuation, positioning, process management, negotiation, and the path to close.
- Strategic acquirers vs. financial sponsors as buyers, and how that shapes price and process.
- The core analytics the branch runs: the valuation toolkit, accretion/dilution, and the merger model.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.13` Exit Paths *(module: Private Equity)* — “PE Z4.13 (the sponsor sale a banker runs).”
- → `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates — “Z2.3”
- → `investment-banking.z3.3` Comparable Companies Analysis — “Z3.3 (the sell-side process, deep)”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit”
- → `G96` Accretion / dilution analysis — “★ G96 accretion/dilution”
- → `G99` Control premium — “★ G99 control premium”

**Referenced by (DERIVED):** 3 node(s) — `hedge-funds.z2.6` Merger (Risk) Arbitrage; `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates; `investment-banking.z2.4` Accretion / Dilution & the Merger Model

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.1` The Investment Banking Product Spectrum (zone_order)

#### `investment-banking.z2.3` — Buy-Side vs. Sell-Side M&A Mandates

- local ID `Z2.3` · tag `core`
- **Quick definition (DOCUMENTED):** The two roles a bank can play in a deal — running a sale for an owner (sell-side) or hunting and negotiating a purchase for an acquirer (buy-side).

**Explainer (DOCUMENTED):**

- Sell-side: prepare the asset, run the auction, maximize price and certainty (the bulk of fee revenue).
- Buy-side: source targets, value them, structure the offer, negotiate, arrange financing.
- Why sell-side mandates are more common and more lucrative (a motivated seller and a defined timeline).
- How the same deal looks different from each chair.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.1` The PE Deal Funnel & Value Chain *(module: Private Equity)* — “PE Z3.1 (the sponsor's buy-side deal sourcing).”
- → `investment-banking.z2.2` M&A Advisory Defined — “Z2.2”
- → `investment-banking.z3.3` Comparable Companies Analysis — “Z3.3 (sell-side process)”
- → `investment-banking.z3.4` Precedent Transactions Analysis — “Z3.4 (buy-side process)”
- → `G84` The advisory mandate / engagement — “★ G84 mandate”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z2.2` M&A Advisory Defined; `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.2` M&A Advisory Defined (zone_order)

#### `investment-banking.z2.4` — Accretion / Dilution & the Merger Model

- local ID `Z2.4` · tag `global` · home of `G96` Accretion / dilution analysis
- **Quick definition (DOCUMENTED):** The first-pass test of whether an acquisition increases or decreases the buyer's earnings per share, built inside an integrated merger model.

**Explainer (DOCUMENTED):**

- The mechanics: combine the two companies' net income, add the new financing cost and forgone interest, divide by the new share count.
- The intuition: a deal is accretive if the target's earnings yield exceeds the after-tax cost of funding it (cheap debt = accretive; expensive stock = dilutive).
- The consideration mix (G100) as the driver — cash vs. stock vs. debt changes the answer.
- The full merger model (G97): purchase-price allocation, synergies, combined projections, pro-forma credit stats.
- (BIWS M&A guide: the 60-minute and 3-hour merger-model builds, the contribution analysis.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.2` M&A Advisory Defined — “Z2.2”
- → `investment-banking.z3.6` Unlevered Free Cash Flow — “Z3.6 (valuation feeds the model).” [INFERRED type: causal]
- → `G97` Merger model — “★ G97 merger model”
- → `G98` Synergies — “★ G98 synergies”
- → `G100` Consideration mix (cash / stock / debt) — “★ G100 consideration mix”
- → `G42` Dilution *(module: Private Equity)* — “★ G42 dilution”

**Referenced by (DERIVED):** 6 node(s) — `investment-banking.z1.6` The Financial Sponsors Coverage Relationship; `investment-banking.z1.12` How IB Connects to PE and Private Credit; `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A; `investment-banking.z2.6` M&A Deal Structures & Consideration; `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge; `investment-banking.z4.2` Building & Maintaining the Model Through the Deal

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates (zone_order); `investment-banking.z2.2` M&A Advisory Defined (connects_to_hint)

#### `investment-banking.z2.5` — Synergies, Premiums & Value Creation in M&A

- local ID `Z2.5` · tag `global` · home of `G98` Synergies · also hosts `G99`
- **Quick definition (DOCUMENTED):** The analysis of what combining two companies creates (synergies) against what the buyer pays away to get the deal done (the control premium) — the heart of whether a deal makes sense.

**Explainer (DOCUMENTED):**

- Cost synergies (headcount, facilities, procurement) vs. revenue synergies (cross-sell, pricing) — and why cost synergies are credited and revenue synergies discounted.
- The control premium (G99): why an acquirer must pay above the unaffected price, and the 10–30% norm.
- Value creation test: synergies (net of integration cost) must exceed the premium for the deal to add value.
- How synergies are modeled, phased, and (often) over-promised.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.23` Buyout Value Drivers & Returns *(module: Private Equity)* — “PE Z2.23 (a sponsor's value-creation logic)”
- → `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “Z2.4”
- → `G99` Control premium — “★ G99 control premium”
- → `G89` Precedent transactions analysis ("deal comps") — “★ G89 precedent transactions (premiums embedded)”
- → `G94` Valuation football field — “★ G94 football field.”

**Referenced by (DERIVED):** 4 node(s) — `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds; `investment-banking.z1.6` The Financial Sponsors Coverage Relationship; `investment-banking.z3.4` Precedent Transactions Analysis; `investment-banking.z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.4` Accretion / Dilution & the Merger Model (zone_order)

#### `investment-banking.z2.6` — M&A Deal Structures & Consideration

- local ID `Z2.6` · tag `global` · home of `G100` Consideration mix (cash / stock / debt)
- **Quick definition (DOCUMENTED):** The menu of ways a deal is legally and financially structured — stock vs. asset purchase, merger forms, and the cash/stock/debt funding mix.

**Explainer (DOCUMENTED):**

- Stock purchase vs. asset purchase vs. statutory merger — tax and liability consequences.
- Cash-free/debt-free deals and the role of net debt and working-capital pegs (ties to ★ G30, ★ G31).
- Consideration mix (G100): cash, acquirer stock, assumed/new debt — and the accretion/dilution and risk trade-offs.
- Earn-outs, escrows, and contingent value as bridges over valuation gaps.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “Z2.4”
- → `investment-banking.z3.9` The Valuation Football Field — “Z3.9 (documentation). ## Branch 2B — Equity Capital Markets (ECM)”
- → `G36` SPA (Sale & Purchase Agreement) *(module: Private Equity)* — “★ G36 SPA”
- → `G30` Net debt *(module: Private Equity)* — “★ G30 net debt”
- → `G31` Working capital *(module: Private Equity)* — “★ G31 working capital”
- → `G35` SPV (Special Purpose Vehicle) *(module: Private Equity)* — “★ G35 SPV”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A (zone_order); `investment-banking.z2.4` Accretion / Dilution & the Merger Model (connects_to_hint)

#### `investment-banking.z2.7` — Equity Capital Markets Defined

- local ID `Z2.7` · tag `branch` · also hosts `G101`
- **Quick definition (DOCUMENTED):** The product line that raises equity for companies — IPOs, follow-on offerings, and equity-linked securities — and advises on the timing, structure, and pricing of selling stock.

**Explainer (DOCUMENTED):**

- What ECM does: take companies public, raise more equity from public companies, and structure convertibles.
- The underwriting role (G101): committing to sell the shares and bearing placement risk for the gross spread.
- Where ECM sits between the issuer and the buy-side investors who buy the offering.
- The product menu: IPO, follow-on/secondary, block trade, rights issue, convertible.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.8` The IPO (Issuer & Process View) — “Z2.8”
- → `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products — “Z2.9”
- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises — “Z1.2.”
- → `G101` Underwriting — “★ G101 underwriting” [INFERRED type: application]
- → `G102` The IPO (issuer/process view) — “★ G102 IPO process”
- → `G103` The underwriting spread / gross spread — “★ G103 underwriting spread” [INFERRED type: application]

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z2.8` The IPO (Issuer & Process View); `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products; `investment-banking.z4.3` Managing the Financing

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.6` M&A Deal Structures & Consideration (zone_order); `investment-banking.z1.2` What Banks Actually Do: The Three Franchises (connects_to_hint)

#### `investment-banking.z2.8` — The IPO (Issuer & Process View)

- local ID `Z2.8` · tag `global` · home of `G102` The IPO (issuer/process view)
- **Quick definition (DOCUMENTED):** A company's first sale of shares to the public — and the registration, marketing, pricing, and allocation machine a bank runs to get there.

**Explainer (DOCUMENTED):**

- The process: organizational meeting → due diligence → registration statement (S-1) → SEC review → roadshow → pricing → allocation → first trade → stabilization.
- Bookbuilding: gauging demand, setting the range, and pricing (and why IPOs are often deliberately underpriced for a first-day "pop").
- The players: lead-left bookrunner, co-managers, underwriters' counsel, the syndicate.
- Lockups, the greenshoe (over-allotment), and aftermarket support.
- The disambiguation: this is the same event as PE's "IPO as exit" (★ G53), seen from the issuer/banker's chair rather than the selling shareholder's.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.14` IPO as an Exit *(module: Private Equity)* — “PE Z4.14 (the exit decision).”
- → `investment-banking.z2.7` Equity Capital Markets Defined — “Z2.7”
- → `G53` IPO (as exit) *(module: Private Equity)* — “★ G53 IPO as exit (cross-link)”
- → `G101` Underwriting — “★ G101 underwriting” [INFERRED type: application]
- → `G103` The underwriting spread / gross spread — “★ G103 spread”
- → `G105` Fairness opinion — “★ G105 fairness opinion (for related transactions)”

**Referenced by (DERIVED):** 14 node(s) — `equity-research.z1.9` The Regulatory & Conflict Frame; `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map; `equity-research.z3.12` Initiating Coverage — Publishing the Report; `equity-research.z5.2` How Research Makes Money; `equity-research.z5.4` The Research/Banking Conflict & the Global Research Settlement; `equity-research.z5.5` Regulation AC, Reg FD & Compliance; `investment-banking.z2.7` Equity Capital Markets Defined; `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products; `investment-banking.z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On; `real-estate.z1.2` The Four Quadrants; `real-estate.z1.10` Where Real Estate Sits — The Cross-Module Map; `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map; `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business; `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.7` Equity Capital Markets Defined (zone_order)

#### `investment-banking.z2.9` — Follow-Ons, Converts & Other Equity Products

- local ID `Z2.9` · tag `core`
- **Quick definition (DOCUMENTED):** The post-IPO equity toolkit — follow-on offerings, secondary block sales, rights issues, and convertible/equity-linked securities.

**Explainer (DOCUMENTED):**

- Follow-on (primary, raising new money) vs. secondary (existing holders selling) offerings.
- Block trades and accelerated bookbuilds (ABBs) — fast, large, often bought-deal placements.
- Convertibles and equity-linked notes: debt with an equity option, and why issuers use them.
- How sponsors use follow-ons and block trades to sell down post-IPO stakes (the staged exit).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.14` IPO as an Exit *(module: Private Equity)* — “PE Z4.14 (selling down after listing)”
- → `investment-banking.z2.7` Equity Capital Markets Defined — “Z2.7”
- → `investment-banking.z2.8` The IPO (Issuer & Process View) — “Z2.8”
- → `G37` Preferred equity *(module: Private Equity)* — “★ G37 preferred equity”
- → `G42` Dilution *(module: Private Equity)* — “★ G42 dilution”
- → `G101` Underwriting — “★ G101 underwriting. ## Branch 2C — Debt Capital Markets (DCM)” [INFERRED type: application]

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z2.7` Equity Capital Markets Defined

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.8` The IPO (Issuer & Process View) (zone_order); `investment-banking.z2.7` Equity Capital Markets Defined (connects_to_hint)

#### `investment-banking.z2.10` — Debt Capital Markets Defined

- local ID `Z2.10` · tag `global` · home of `G103` The underwriting spread / gross spread
- **Quick definition (DOCUMENTED):** The product line that raises debt for primarily investment-grade issuers in the public bond markets — advising on timing, structure, ratings, and pricing, and underwriting the issue.

**Explainer (DOCUMENTED):**

- What DCM does: investment-grade corporate bonds, and the steady "base-load" of capital-markets revenue.
- The underwriting spread (G103) on a bond deal and how it's split.
- Ratings advisory: positioning an issuer with the agencies to optimize cost of capital.
- The contrast with LevFin (Z2.11): DCM is investment-grade and rate-driven; LevFin is sub-investment-grade and credit-driven.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market *(module: Private Credit)* — “Credit Z1.7 (the public-market alternative to private credit). ## Branch 2D — Leveraged Finance (LevFin) — *the bridge to Private Credit*” [INFERRED type: causal]
- → `investment-banking.z2.11` Leveraged Finance Defined — “Z2.11 (LevFin — the high-yield sibling)” [INFERRED type: contrast / boundary]
- → `G101` Underwriting — “★ G101 underwriting” [INFERRED type: application]
- → `G103` The underwriting spread / gross spread — “★ G103 (deep here)”
- → `G69` Floating rate / Reference rate (SOFR) *(module: Private Credit)* — “★ G69 floating rate/SOFR”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products (zone_order)

#### `investment-banking.z2.11` — Leveraged Finance Defined

- local ID `Z2.11` · tag `branch`
- **Quick definition (DOCUMENTED):** The product line that arranges sub-investment-grade ("leveraged") debt — leveraged loans and high-yield bonds — most often to fund buyouts, recaps, and acquisitions for sponsor-owned and high-yield corporate borrowers.

**Explainer (DOCUMENTED):**

- What LevFin does: structure, underwrite, and syndicate leveraged loans (Term Loan B) and high-yield bonds.
- The buyout connection: LevFin is the desk that finances the LBO — the debt side of the PE deal.
- The bridge to Private Credit: the leveraged loan a LevFin desk syndicates to institutional investors is the same instrument a direct lender holds privately. The two markets now compete head-to-head (broadly syndicated vs. private/direct).
- The arranger's role and risk: commitment letters, the "flex," and syndication risk (getting stuck with un-sold paper).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics *(module: Private Equity)* — “PE Z2.21 (the LBO it funds)”
- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market *(module: Private Credit)* — “Credit Z1.7 (private credit vs. the BSL market)” [INFERRED type: contrast / boundary]
- → `private-credit.z2.2` Direct Lending *(module: Private Credit)* — “Credit Z2.2 (direct lending — the private-market mirror)” [INFERRED type: contrast / boundary]
- → `investment-banking.z2.12` The Leveraged Debt Toolkit — “Z2.12”
- → `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin — “Z2.13”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 debt stack”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 leverage.” [INFERRED type: causal]

**Referenced by (DERIVED):** 5 node(s) — `investment-banking.z2.10` Debt Capital Markets Defined; `investment-banking.z2.12` The Leveraged Debt Toolkit; `investment-banking.z3.14` Signing, Closing & Announcement; `investment-banking.z4.3` Managing the Financing; `investment-banking.z5.6` Where Investment Banking Is Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.10` Debt Capital Markets Defined (zone_order)

#### `investment-banking.z2.12` — The Leveraged Debt Toolkit

- local ID `Z2.12` · tag `core`
- **Quick definition (DOCUMENTED):** The instruments a LevFin desk arranges — leveraged loans (Term Loan B), high-yield bonds, bridge loans, and unitranche — ranked by seniority and tailored to the deal.

**Explainer (DOCUMENTED):**

- Leveraged loans / Term Loan B: senior secured, floating-rate (★ G69 SOFR + ★ G70 spread), the staple of buyout financing.
- High-yield bonds: junior, often fixed-rate, longer-dated, with incurrence covenants and call protection (★ G72).
- Bridge loans: short-term financing that "bridges" to a permanent bond/loan takeout — a classic underwriting commitment.
- Unitranche (★ G68): the single blended instrument — here arranged/distributed by the bank, vs. held by a direct lender in the Credit module.
- Pricing levers shared with private credit: spread (★ G70), OID (★ G71), call protection (★ G72), PIK (★ G73).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.3` Unitranche *(module: Private Credit)* — “Credit Z2.3 (unitranche held)”
- → `private-credit.z2.4` Second Lien Loans *(module: Private Credit)* — “Credit Z2.4 (second lien).”
- → `investment-banking.z2.11` Leveraged Finance Defined — “Z2.11”
- → `G68` Unitranche *(module: Private Credit)* — “★ G68 unitranche”
- → `G69` Floating rate / Reference rate (SOFR) *(module: Private Credit)* — “★ G69 SOFR”
- → `G70` Spread / Credit margin *(module: Private Credit)* — “★ G70 spread”
- → `G71` Original Issue Discount (OID) *(module: Private Credit)* — “★ G71 OID”
- → `G72` Call protection / Prepayment economics *(module: Private Credit)* — “★ G72 call protection”
- → `G73` PIK (Payment-in-Kind) *(module: Private Credit)* — “★ G73 PIK”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 debt stack”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z2.11` Leveraged Finance Defined; `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.11` Leveraged Finance Defined (zone_order)

#### `investment-banking.z2.13` — Syndication, Covenants & Documentation in LevFin

- local ID `Z2.13` · tag `core`
- **Quick definition (DOCUMENTED):** How arranged leveraged debt is sold down to investors, and the credit-agreement terms — covenants, security, and intercreditor ranking — that govern it.

**Explainer (DOCUMENTED):**

- The syndication process: underwrite/commit → launch → book the loan with institutional investors (CLOs, credit funds, BDCs) → allocate → close.
- Covenants: maintenance vs. incurrence, and the "cov-lite" drift in the syndicated market (ties to ★ G34).
- Security, lien priority, and intercreditor terms (★ G78, ★ G79) — the same documents the Credit module's lender side negotiates.
- The credit/facility agreement (★ G80) as the master contract — the debt analogue of the SPA.
- (Recency/coverage flag: modern liability-management — uptiers, drop-downs — and the post-2020 doc-protection arms race sit at the edge of the source spine; shared gap with the Credit map — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.16` Structured Credit & CLOs (as a strategy) *(module: Private Credit)* — “Credit Z2.16 (CLOs as the buyer base). ## Branch 2E — Restructuring (RX)”
- → `investment-banking.z2.12` The Leveraged Debt Toolkit — “Z2.12”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 covenant”
- → `G78` Security & collateral / Lien priority *(module: Private Credit)* — “★ G78 security/lien”
- → `G79` Intercreditor agreement *(module: Private Credit)* — “★ G79 intercreditor”
- → `G80` Credit / facility agreement *(module: Private Credit)* — “★ G80 credit agreement”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z2.11` Leveraged Finance Defined; `investment-banking.z4.3` Managing the Financing

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.12` The Leveraged Debt Toolkit (zone_order)

#### `investment-banking.z2.14` — Restructuring Advisory Defined

- local ID `Z2.14` · tag `branch`
- **Quick definition (DOCUMENTED):** Advising financially distressed companies — or their creditors — on fixing an unsustainable balance sheet, in or out of bankruptcy; the counter-cyclical advisory product that booms when M&A slows.

**Explainer (DOCUMENTED):**

- The two sides: company-side (debtor advisory) vs. creditor-side (representing lenders/bondholders).
- Out-of-court (amend-and-extend, exchanges, new money) vs. in-court (Chapter 11) restructuring.
- The toolkit: liability management, debt-for-equity swaps, distressed exchanges, 363 sales, DIP financing.
- Why RX is a specialist, valuation-intensive practice (recoveries hinge on enterprise value and seniority).
- The fee model: monthly retainers + a completion fee, regardless of market direction.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management *(module: Private Credit)* — “Credit Z4.7 (workouts — the lender's side of the same table)”
- → `private-credit.z2.5` Mezzanine Debt *(module: Private Credit)* — “Credit Z2.5 (distressed credit)”
- → `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “Z2.15”
- → `G61` Recovery rate / Loss Given Default (LGD) *(module: Private Credit)* — “★ G61 recovery/LGD (where the value lands)”
- → `G81` Workout / Out-of-court restructuring *(module: Private Credit)* — “★ G81 workout.”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit; `investment-banking.z4.6` When Deals Break or Restructure

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin (zone_order)

#### `investment-banking.z2.15` — Restructuring Analytics & the Distressed Toolkit

- local ID `Z2.15` · tag `core`
- **Quick definition (DOCUMENTED):** The analytical core of RX — valuing a distressed enterprise, mapping recoveries across the capital structure, and structuring the fix.

**Explainer (DOCUMENTED):**

- The valuation waterfall: enterprise value flows down the debt stack by seniority, determining who recovers and who's impaired (the "fulcrum security").
- Liquidation/NAV valuation as the floor (ties to the asset-based method in Z3.8).
- Modeling recoveries, the plan of reorganization, and new-money/DIP structures.
- How the same ★ G87 valuation toolkit is repurposed for distress (DCF and comps under going-concern doubt).
- (Recency/coverage flag: the modern creditor-on-creditor / LME era post-dates much of the standard source material — shared gap with the Credit map, item flagged in Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.8` Recovery Analysis & Loss Given Default *(module: Private Credit)* — “Credit Z4.8 (recovery analysis)”
- → `private-credit.z4.9` Default Rates & Probability of Default *(module: Private Credit)* — “Credit Z4.9 (bankruptcy/Chapter 11)”
- → `investment-banking.z2.14` Restructuring Advisory Defined — “Z2.14”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit”
- → `G61` Recovery rate / Loss Given Default (LGD) *(module: Private Credit)* — “★ G61 recovery/LGD”
- → `G62` Default rate / Probability of Default (PD) *(module: Private Credit)* — “★ G62 default/PD”
- → `G78` Security & collateral / Lien priority *(module: Private Credit)* — “★ G78 lien priority”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 debt stack.”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z2.14` Restructuring Advisory Defined; `investment-banking.z3.8` Supplemental Valuation Methods

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.14` Restructuring Advisory Defined (zone_order)

### Zone 3 — Doing Deals: The Valuation Toolkit & Execution Process

#### `investment-banking.z3.1` — Equity Value vs. Enterprise Value & the Bridge

- local ID `Z3.1` · tag `global` · home of `G95` Equity Value ↔ Enterprise Value bridge
- **Quick definition (DOCUMENTED):** The foundational distinction underneath all valuation — enterprise value (the worth of the operating business to all investors) versus equity value (what's left for shareholders) — and the bridge that walks between them.

**Explainer (DOCUMENTED):**

- The real definitions: enterprise value = value of core operations to all investors; equity value = value of the shareholders' residual.
- The bridge: equity value + net debt + preferred + noncontrolling interests − non-core assets = enterprise value (and back).
- Why multiples must match: EV multiples pair with pre-interest metrics (EBITDA, EBIT, revenue); equity multiples pair with post-interest metrics (net income, EPS) — never cross them.
- How events (raising debt, buying back stock, issuing shares) move each — the single most-tested mechanic in banking.
- (BIWS Equity/Enterprise Value guide: the 14 "key rules," the dilution and bridge mechanics.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z3.2` The Three Methodologies (overview) — “Z3.2 (all three methods rest on this)”
- → `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “Z2.4 (M&A uses the bridge).”
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — “★ G25 EV”
- → `G26` Equity Value *(module: Private Equity)* — “★ G26 equity value”
- → `G30` Net debt *(module: Private Equity)* — “★ G30 net debt”
- → `G27` Valuation multiples *(module: Private Equity)* — “★ G27 multiples”
- → `G42` Dilution *(module: Private Equity)* — “★ G42 dilution”

**Referenced by (DERIVED):** 6 node(s) — `equity-research.z3.7` Valuation — The Toolkit, Reused; `investment-banking.z1.4` Coverage Groups vs. Product Groups; `investment-banking.z1.5` The Client: Who Hires a Bank, and Why; `investment-banking.z1.8` The Pitch and the Mandate; `investment-banking.z3.3` Comparable Companies Analysis; `investment-banking.z3.5` Discounted Cash Flow Analysis

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit (zone_order); `investment-banking.z2.4` Accretion / Dilution & the Merger Model (connects_to_hint)

#### `investment-banking.z3.2` — The Three Methodologies (overview)

- local ID `Z3.2` · tag `global` · home of `G87` The valuation toolkit / "the three methodologies"
- **Quick definition (DOCUMENTED):** The banker's standard valuation trio — comparable companies, precedent transactions, and DCF — run together because relative and intrinsic methods cross-check each other.

**Explainer (DOCUMENTED):**

- Relative valuation (comps, precedents): value off the market's pricing of similar companies/deals — fast, market-grounded, but "the market can be wrong."
- Intrinsic valuation (DCF): value off the company's own projected cash flows — rigorous, but assumption-sensitive.
- Why you always triangulate: each method's weakness is another's strength.
- How the outputs converge into the football field (Z3.9).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit *(module: Private Equity)* — “PE Z3.6 (the sponsor's valuation)”
- → `investment-banking.z3.3` Comparable Companies Analysis — “Z3.3”
- → `investment-banking.z3.4` Precedent Transactions Analysis — “Z3.4”
- → `investment-banking.z3.5` Discounted Cash Flow Analysis — “Z3.5”
- → `G88` Comparable companies analysis ("comps") — “★ G88 comps”
- → `G89` Precedent transactions analysis ("deal comps") — “★ G89 precedents”
- → `G90` Discounted Cash Flow (DCF) — “★ G90 DCF”
- → `G94` Valuation football field — “★ G94 football field”

**Referenced by (DERIVED):** 6 node(s) — `equity-research.z3.4` Building the Earnings Model; `equity-research.z3.7` Valuation — The Toolkit, Reused; `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple; `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge; `investment-banking.z3.3` Comparable Companies Analysis; `investment-banking.z3.9` The Valuation Football Field

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge (zone_order)

#### `investment-banking.z3.3` — Comparable Companies Analysis

- local ID `Z3.3` · tag `global` · home of `G88` Comparable companies analysis ("comps")
- **Quick definition (DOCUMENTED):** Valuing a company off the trading multiples of similar public companies — selecting a peer set, calculating their multiples, and applying them to the target.

**Explainer (DOCUMENTED):**

- The four steps: select the peer set (industry, geography, size) → spread the financials → calculate multiples (EV/EBITDA, EV/Revenue, P/E) → apply the median/percentiles to the target.
- Screening discipline: 5–10 truly comparable companies with similar discount rates; avoid conflicting screens.
- LTM vs. forward metrics, calendarization, and non-recurring add-backs.
- Why comps reflect no control premium (they're un-acquired public companies) — the key contrast with precedents.
- (BIWS Valuation guide: the full Steel Dynamics worked comps set.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit *(module: Private Equity)* — “PE Z3.6.”
- → `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “Z3.1”
- → `investment-banking.z3.2` The Three Methodologies (overview) — “Z3.2”
- → `investment-banking.z3.4` Precedent Transactions Analysis — “Z3.4”
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA”
- → `G27` Valuation multiples *(module: Private Equity)* — “★ G27 multiples”
- → `G89` Precedent transactions analysis ("deal comps") — “★ G89 precedents (the contrast)” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 6 node(s) — `equity-research.z3.7` Valuation — The Toolkit, Reused; `investment-banking.z2.2` M&A Advisory Defined; `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates; `investment-banking.z3.2` The Three Methodologies (overview); `investment-banking.z3.4` Precedent Transactions Analysis; `investment-banking.z3.9` The Valuation Football Field

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.2` The Three Methodologies (overview) (zone_order); `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge (connects_to_hint)

#### `investment-banking.z3.4` — Precedent Transactions Analysis

- local ID `Z3.4` · tag `global` · home of `G89` Precedent transactions analysis ("deal comps")
- **Quick definition (DOCUMENTED):** Valuing a company off the multiples acquirers actually paid in prior M&A deals for similar companies — relative valuation that bakes in a control premium.

**Explainer (DOCUMENTED):**

- The method: screen comparable deals (by seller industry/size and time) → gather purchase multiples → apply to the target.
- Why it runs richer than comps: the control premium (G99) embedded in every acquisition price.
- Data challenges: historical-only metrics, deal-structure noise (earn-outs, stock vs. cash), finding the data (fairness opinions, filings).
- When it's most useful: thin comps, hard-to-forecast cash flows, M&A context.
- (BIWS Valuation guide: the precedents set and the control-premium discussion.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.11` Exit *(module: Private Equity)* — “PE Z4.11 (exit valuation).”
- → `investment-banking.z3.3` Comparable Companies Analysis — “Z3.3”
- → `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A — “Z2.5 (premiums in M&A)”
- → `G99` Control premium — “★ G99 control premium”
- → `G89` Precedent transactions analysis ("deal comps") — “★ G89”
- → `G105` Fairness opinion — “★ G105 fairness opinion (a common data source)”

**Referenced by (DERIVED):** 6 node(s) — `equity-research.z3.4` Building the Earnings Model; `equity-research.z3.7` Valuation — The Toolkit, Reused; `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates; `investment-banking.z3.2` The Three Methodologies (overview); `investment-banking.z3.3` Comparable Companies Analysis; `investment-banking.z3.9` The Valuation Football Field

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.3` Comparable Companies Analysis (zone_order); `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A (connects_to_hint)

#### `investment-banking.z3.5` — Discounted Cash Flow Analysis

- local ID `Z3.5` · tag `global` · home of `G90` Discounted Cash Flow (DCF)
- **Quick definition (DOCUMENTED):** Valuing a company intrinsically — projecting its unlevered free cash flow, discounting it at WACC, adding a terminal value, and bridging to equity value.

**Explainer (DOCUMENTED):**

- The build: project UFCF (G92) over an explicit 5–10 year horizon → estimate WACC (G91) → calculate terminal value (G93) → discount and sum → bridge EV to equity value and per-share.
- Unlevered FCF defined: NOPAT + D&A ± Δ working capital − CapEx; why SBC is not added back; why it's capital-structure-neutral.
- Sensitivities and scenarios (discount rate vs. terminal growth) — why a DCF is a range, not a point.
- Mid-year convention, stub periods, and the normalized terminal year (the refinements).
- (BIWS Valuation guide: the full Steel Dynamics UFCF → WACC → TV → football field build, plus APV and DDM variants.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.10` DCF & Cost of Capital *(module: Private Equity)* — “PE Z3.10 (the LBO/DCF the sponsor runs).”
- → `investment-banking.z3.6` Unlevered Free Cash Flow — “Z3.6”
- → `investment-banking.z3.7` WACC & Terminal Value — “Z3.7”
- → `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “Z3.1 (the bridge)”
- → `G92` Unlevered Free Cash Flow (UFCF) — “★ G92 UFCF”
- → `G91` WACC (Weighted Average Cost of Capital) — “★ G91 WACC”
- → `G93` Terminal value — “★ G93 terminal value”

**Referenced by (DERIVED):** 6 node(s) — `investment-banking.z3.2` The Three Methodologies (overview); `investment-banking.z3.6` Unlevered Free Cash Flow; `investment-banking.z3.7` WACC & Terminal Value; `investment-banking.z3.8` Supplemental Valuation Methods; `investment-banking.z3.9` The Valuation Football Field; `investment-banking.z4.2` Building & Maintaining the Model Through the Deal

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.4` Precedent Transactions Analysis (zone_order); `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge (connects_to_hint)

#### `investment-banking.z3.6` — Unlevered Free Cash Flow

- local ID `Z3.6` · tag `global` · home of `G92` Unlevered Free Cash Flow (UFCF)
- **Quick definition (DOCUMENTED):** The cash flow from the core business available to all investors before financing effects — the numerator a DCF discounts.

**Explainer (DOCUMENTED):**

- The line items: revenue → EBIT → NOPAT (taxes on EBIT, not pre-tax income) → + D&A → ± change in working capital → − CapEx.
- Why "unlevered": it ignores interest and the capital structure, so it's consistent regardless of how the company is financed.
- What's deliberately excluded (net interest, most non-cash items, financing flows) and why.
- Projecting the drivers (revenue build, margin assumptions, CapEx vs. D&A discipline).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z3.5` Discounted Cash Flow Analysis — “Z3.5”
- → `G91` WACC (Weighted Average Cost of Capital) — “★ G91 WACC (its partner)”
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA”
- → `G31` Working capital *(module: Private Equity)* — “★ G31 working capital”
- → `G92` Unlevered Free Cash Flow (UFCF) — “★ G92”

**Referenced by (DERIVED):** 5 node(s) — `equity-research.z1.2` The Research Product & the Five Outputs; `equity-research.z3.7` Valuation — The Toolkit, Reused; `investment-banking.z2.4` Accretion / Dilution & the Merger Model; `investment-banking.z3.5` Discounted Cash Flow Analysis; `investment-banking.z3.7` WACC & Terminal Value

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.5` Discounted Cash Flow Analysis (zone_order)

#### `investment-banking.z3.7` — WACC & Terminal Value

- local ID `Z3.7` · tag `global` · home of `G91` WACC (Weighted Average Cost of Capital) · also hosts `G93`
- **Quick definition (DOCUMENTED):** The two hardest inputs to a DCF — the blended discount rate (WACC) and the value of all cash flows beyond the forecast (terminal value).

**Explainer (DOCUMENTED):**

- WACC: cost of equity (CAPM: risk-free + β × equity risk premium) × %equity + after-tax cost of debt × %debt; un-levering and re-levering beta off the peer set.
- Terminal value (G93): perpetuity-growth (Gordon) method vs. exit-multiple method; cross-checking one against the other.
- Why terminal value is usually the majority of a DCF's value — and the discipline of keeping terminal growth below GDP.
- The sensitivity grid: WACC vs. terminal growth as the standard two-way table.
- (BIWS Valuation guide: the full WACC build, beta un-levering, and both terminal-value methods.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.11` LBO Analysis / Ability-to-Pay *(module: Private Equity)* — “PE Z3.11 (ability-to-pay analysis).”
- → `investment-banking.z3.5` Discounted Cash Flow Analysis — “Z3.5”
- → `investment-banking.z3.6` Unlevered Free Cash Flow — “Z3.6”
- → `G93` Terminal value — “★ G93 terminal value”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 leverage (capital-structure weights)” [INFERRED type: causal, mechanism]
- → `G91` WACC (Weighted Average Cost of Capital) — “★ G91”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z3.5` Discounted Cash Flow Analysis

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.6` Unlevered Free Cash Flow (zone_order); `investment-banking.z3.5` Discounted Cash Flow Analysis (connects_to_hint)

#### `investment-banking.z3.8` — Supplemental Valuation Methods

- local ID `Z3.8` · tag `core`
- **Quick definition (DOCUMENTED):** The valuations beyond the core three — the LBO/ability-to-pay analysis, asset-based/liquidation (NAV), the dividend discount model, and M&A premiums analysis.

**Explainer (DOCUMENTED):**

- LBO analysis as a valuation: what a financial sponsor could pay given a target IRR and available leverage — the floor under many M&A processes (ties directly to PE Z3.10–Z3.11).
- Liquidation / NAV: market-valuing assets minus liabilities — the floor for distressed companies and a key RX tool (ties to Z2.15).
- Dividend Discount Model: for banks, insurers, REITs — where FCF and EV multiples don't apply.
- M&A premiums analysis: valuing off premiums paid over unaffected share prices.
- (BIWS Valuation guide: liquidation, DDM, future-share-price, and premiums analyses.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.10` DCF & Cost of Capital *(module: Private Equity)* — “PE Z3.10 (the LBO model)”
- → `private-equity.z3.11` LBO Analysis / Ability-to-Pay *(module: Private Equity)* — “PE Z3.11 (ability to pay)”
- → `investment-banking.z3.5` Discounted Cash Flow Analysis — “Z3.5”
- → `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “Z2.15 (RX/liquidation)”
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G1 IRR” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z3.9` The Valuation Football Field

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.7` WACC & Terminal Value (zone_order); `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit (connects_to_hint); `investment-banking.z3.5` Discounted Cash Flow Analysis (connects_to_hint)

#### `investment-banking.z3.9` — The Valuation Football Field

- local ID `Z3.9` · tag `global` · home of `G94` Valuation football field
- **Quick definition (DOCUMENTED):** The summary chart that stacks the value range from each methodology side by side — the banker's headline output and the anchor of every pitch and fairness opinion.

**Explainer (DOCUMENTED):**

- Construction: plot the 25th–75th percentile range from comps, precedents, DCF, and LBO on one bar chart.
- How to read it: where the ranges overlap is the defensible value; outliers (precedents high on control premium) are explained, not hidden.
- How it frames the advice — "what's it worth," "is now a good time to sell," "what premium to expect."
- Why it's the single most-reproduced slide in banking.
- (BIWS Valuation guide: the Steel Dynamics football field and the board-advice framing.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.11` Exit *(module: Private Equity)* — “PE Z4.11 (exit valuation). ## Sub-zone 3B — The Execution Process”
- → `investment-banking.z3.2` The Three Methodologies (overview) — “Z3.2”
- → `investment-banking.z3.3` Comparable Companies Analysis — “Z3.3”
- → `investment-banking.z3.4` Precedent Transactions Analysis — “Z3.4”
- → `investment-banking.z3.5` Discounted Cash Flow Analysis — “Z3.5”
- → `investment-banking.z3.8` Supplemental Valuation Methods — “Z3.8”
- → `investment-banking.z3.10` The Pitch & Winning the Mandate — “Z3.10 (it anchors the pitch)”
- → `G94` Valuation football field — “★ G94”
- → `G105` Fairness opinion — “★ G105 fairness opinion”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z2.6` M&A Deal Structures & Consideration

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.8` Supplemental Valuation Methods (zone_order); `investment-banking.z3.2` The Three Methodologies (overview) (connects_to_hint); `investment-banking.z3.3` Comparable Companies Analysis (connects_to_hint); `investment-banking.z3.4` Precedent Transactions Analysis (connects_to_hint); `investment-banking.z3.5` Discounted Cash Flow Analysis (connects_to_hint)

#### `investment-banking.z3.10` — The Pitch & Winning the Mandate

- local ID `Z3.10` · tag `global` · home of `G85` The pitch / pitchbook
- **Quick definition (DOCUMENTED):** The competitive process of winning the right to advise — building the pitchbook, presenting the strategic and valuation view, and signing the engagement.

**Explainer (DOCUMENTED):**

- The pitchbook anatomy: situation analysis → strategic alternatives → valuation (the football field) → credentials/"why us."
- The bake-off and the relationship dimension (mandates are won on trust as much as analysis).
- The engagement letter: scope, success fee, exclusivity, tail.
- How the pitch sets up the entire execution that follows.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.8` The Pitch and the Mandate — “Z1.8”
- → `investment-banking.z3.11` Due Diligence & the Data Room — “Z3.11 (what comes after the win)”
- → `G85` The pitch / pitchbook — “★ G85”
- → `G84` The advisory mandate / engagement — “★ G84 mandate”
- → `G94` Valuation football field — “★ G94 football field”
- → `G87` The valuation toolkit / "the three methodologies" — “★ G87 valuation toolkit.”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z3.9` The Valuation Football Field

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.9` The Valuation Football Field (zone_order); `investment-banking.z1.8` The Pitch and the Mandate (connects_to_hint)

#### `investment-banking.z3.11` — Due Diligence & the Data Room

- local ID `Z3.11` · tag `global` · home of `G28` Due diligence
- **Quick definition (DOCUMENTED):** The systematic investigation of a target's business, financials, legal standing, and risk — organized through a (virtual) data room — that underpins valuation, the offering, and liability protection.

**Explainer (DOCUMENTED):**

- Buy-side/commercial, financial, legal, and tax diligence workstreams.
- The data room: how information is staged, controlled, and tracked between seller and bidders.
- Underwriting due diligence and securities-law liability (why diligence is legally load-bearing, not box-ticking).
- How diligence findings feed price, structure, and reps & warranties.
- (This is the same ★ G28 due-diligence node as PE Z3.4 and Credit Z3.5 — here seen from the advisor/underwriter's seat; cross-link all three.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.4` Due Diligence *(module: Private Equity)* — “PE Z3.4 (the sponsor's DD)”
- → `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) *(module: Private Credit)* — “Credit Z3.5 (the lender's credit DD)”
- → `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach — “Z3.12 (marketing)”
- → `investment-banking.z1.10` The Regulatory & Reputational Frame — “Z1.10 (underwriting liability)” [INFERRED type: application]
- → `G28` Due diligence *(module: Private Equity)* — “★ G28 due diligence (shared)”
- → `G36` SPA (Sale & Purchase Agreement) *(module: Private Equity)* — “★ G36 SPA.”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z3.10` The Pitch & Winning the Mandate; `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach; `investment-banking.z4.4` Coordinating Advisors & Workstreams

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.10` The Pitch & Winning the Mandate (zone_order); `investment-banking.z1.10` The Regulatory & Reputational Frame (connects_to_hint)

#### `investment-banking.z3.12` — Marketing the Deal: Auctions, CIMs & Buyer Outreach

- local ID `Z3.12` · tag `process`
- **Quick definition (DOCUMENTED):** How a sell-side advisor markets an asset to the right buyers — the teaser, the CIM, the auction structure, and managing competitive tension to maximize price and certainty.

**Explainer (DOCUMENTED):**

- The sell-side auction: broad vs. targeted vs. negotiated process; one-stage vs. two-stage.
- The marketing materials: the teaser (anonymous), the NDA, the Confidential Information Memorandum (CIM), the management presentation.
- The bid rounds: indicative bids → management meetings & data room → final binding bids.
- Creating and sustaining competitive tension — the core sell-side value-add.
- (This is the bank-run mirror of PE Z3.1 deal sourcing and PE Z4.13 exits — the sponsor is on the other side of this process.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.1` The PE Deal Funnel & Value Chain *(module: Private Equity)* — “PE Z3.1 (sponsor sourcing)”
- → `private-equity.z4.13` Exit Paths *(module: Private Equity)* — “PE Z4.13 (sponsor exit)”
- → `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates — “Z2.3 (sell-side mandate)”
- → `investment-banking.z3.11` Due Diligence & the Data Room — “Z3.11 (the data room)”
- → `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion — “Z3.13 (negotiation)”
- → `G84` The advisory mandate / engagement — “★ G84 mandate.”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z3.11` Due Diligence & the Data Room; `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion; `investment-banking.z4.1` Managing a Live Transaction

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.11` Due Diligence & the Data Room (zone_order); `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates (connects_to_hint)

#### `investment-banking.z3.13` — Negotiation, Documentation & the Fairness Opinion

- local ID `Z3.13` · tag `global` · home of `G105` Fairness opinion
- **Quick definition (DOCUMENTED):** The end-game of a deal — negotiating price and terms, papering the definitive agreement, and (for boards) delivering a fairness opinion that the price is fair from a financial point of view.

**Explainer (DOCUMENTED):**

- Negotiating price, structure, consideration mix, and risk allocation (reps, warranties, indemnities, MAC clauses).
- The definitive agreement (★ G36 SPA / merger agreement) and the path from signing to closing.
- The fairness opinion (G105): what it is, the analysis behind it (anchored on the football field), and why boards require it (fiduciary and litigation protection).
- Conflicts and independence in fairness opinions (ties to Z1.10).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.16` PE Transaction Documentation *(module: Private Equity)* — (no author note could be attributed to this link)
- → `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach — “Z3.12”
- → `investment-banking.z1.10` The Regulatory & Reputational Frame — “Z1.10 (conflicts/independence)”
- → `G105` Fairness opinion — “★ G105”
- → `G36` SPA (Sale & Purchase Agreement) *(module: Private Equity)* — “★ G36 SPA”
- → `G94` Valuation football field — “★ G94 football field”
- → `G99` Control premium — “★ G99 control premium”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z1.10` The Regulatory & Reputational Frame; `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach; `investment-banking.z3.14` Signing, Closing & Announcement; `investment-banking.z4.4` Coordinating Advisors & Workstreams

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach (zone_order); `investment-banking.z1.10` The Regulatory & Reputational Frame (connects_to_hint)

#### `investment-banking.z3.14` — Signing, Closing & Announcement

- local ID `Z3.14` · tag `process`
- **Quick definition (DOCUMENTED):** The mechanics that take a negotiated deal from signed agreement to completed transaction — conditions, approvals, financing, and the public announcement.

**Explainer (DOCUMENTED):**

- Signing vs. closing: the gap, and the conditions that must clear (regulatory/antitrust, shareholder vote, financing).
- Financing the close: how committed financing (a LevFin commitment letter) backstops a buyer's certainty of funds.
- Announcement, the stock reaction, and integration planning kickoff.
- Break fees, reverse break fees, and deal-protection devices.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.16` PE Transaction Documentation *(module: Private Equity)* — (no author note could be attributed to this link)
- → `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion — “Z3.13”
- → `investment-banking.z2.11` Leveraged Finance Defined — “Z2.11 (LevFin commitment financing)” [INFERRED type: mechanism]
- → `investment-banking.z4.1` Managing a Live Transaction — “Z4.1 (post-signing execution)”
- → `G100` Consideration mix (cash / stock / debt) — “★ G100 consideration mix”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z4.1` Managing a Live Transaction; `investment-banking.z4.3` Managing the Financing; `investment-banking.z4.6` When Deals Break or Restructure

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion (zone_order); `investment-banking.z2.11` Leveraged Finance Defined (connects_to_hint)

### Zone 4 — Executing & Managing the Transaction

#### `investment-banking.z4.1` — Managing a Live Transaction

- local ID `Z4.1` · tag `core`
- **Quick definition (DOCUMENTED):** The project-management spine of execution — running the workstreams, timeline, and stakeholders that take a deal from signed mandate to close.

**Explainer (DOCUMENTED):**

- The deal calendar and critical path; coordinating legal, accounting, tax, and financing advisors.
- Managing the client, the counterparty, and (in an auction) multiple bidders simultaneously.
- The analyst/associate workflow: keeping the model, the materials, and the data room current as facts change.
- Risk management: anticipating diligence findings, financing wobbles, and regulatory friction.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach — “Z3.12”
- → `investment-banking.z3.14` Signing, Closing & Announcement — “Z3.14”
- → `investment-banking.z1.9` The Deal Team & the Analyst's Role — “Z1.9 (the deal team)”
- → `investment-banking.z4.2` Building & Maintaining the Model Through the Deal — “Z4.2 (the model)”
- → `G84` The advisory mandate / engagement — “★ G84 mandate.”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z3.14` Signing, Closing & Announcement; `investment-banking.z4.4` Coordinating Advisors & Workstreams

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z3.14` Signing, Closing & Announcement (zone_order); `investment-banking.z1.9` The Deal Team & the Analyst's Role (connects_to_hint); `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach (connects_to_hint)

#### `investment-banking.z4.2` — Building & Maintaining the Model Through the Deal

- local ID `Z4.2` · tag `global` · home of `G97` Merger model
- **Quick definition (DOCUMENTED):** The living analytical model — valuation, merger/LBO, and financing — that's continuously updated as the transaction evolves.

**Explainer (DOCUMENTED):**

- The merger model (G97) end-to-end: purchase-price allocation, combined projections, synergies, accretion/dilution, pro-forma credit stats.
- Keeping valuation (the football field) and the model in sync as diligence and negotiation shift assumptions.
- Sensitivity and scenario updates for client and committee decisions.
- Hand-offs between the model and the financing/credit committee materials.
- (BIWS M&A guide: the full merger-model construction and the contribution analysis.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.10` DCF & Cost of Capital *(module: Private Equity)* — “PE Z3.10 (the LBO model variant).”
- → `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “Z2.4”
- → `investment-banking.z3.5` Discounted Cash Flow Analysis — “Z3.5 (the valuation feeding it)”
- → `G97` Merger model — “★ G97”
- → `G96` Accretion / dilution analysis — “★ G96 accretion/dilution”
- → `G98` Synergies — “★ G98 synergies”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z4.1` Managing a Live Transaction

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z4.1` Managing a Live Transaction (zone_order); `investment-banking.z2.4` Accretion / Dilution & the Merger Model (connects_to_hint); `investment-banking.z3.5` Discounted Cash Flow Analysis (connects_to_hint)

#### `investment-banking.z4.3` — Managing the Financing

- local ID `Z4.3` · tag `process`
- **Quick definition (DOCUMENTED):** Coordinating the debt and equity that funds a transaction — from commitment to syndication to funding at close — the seam where M&A meets LevFin/ECM/DCM.

**Explainer (DOCUMENTED):**

- Committed financing: the commitment letter, the "flex," and certainty of funds for an acquirer.
- Syndicating the debt (ties to Z2.13) and placing any equity (ties to Z2.7) to fund the deal.
- Managing financing risk: market windows, ratings, and the arranger's exposure to un-sold paper.
- The interplay with the merger model's pro-forma capital structure and credit stats.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.2` Direct Lending *(module: Private Credit)* — “Credit Z2.2 (private credit as the competing/complementary funding source)” [INFERRED type: mechanism]
- → `investment-banking.z2.11` Leveraged Finance Defined — “Z2.11 (LevFin)”
- → `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin — “Z2.13 (syndication)”
- → `investment-banking.z2.7` Equity Capital Markets Defined — “Z2.7 (ECM)”
- → `investment-banking.z3.14` Signing, Closing & Announcement — “Z3.14 (funding the close)” [INFERRED type: mechanism]
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 debt stack.”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z4.6` When Deals Break or Restructure

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z4.2` Building & Maintaining the Model Through the Deal (zone_order); `investment-banking.z2.11` Leveraged Finance Defined (connects_to_hint); `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin (connects_to_hint); `investment-banking.z2.7` Equity Capital Markets Defined (connects_to_hint); `investment-banking.z3.14` Signing, Closing & Announcement (connects_to_hint)

#### `investment-banking.z4.4` — Coordinating Advisors & Workstreams

- local ID `Z4.4` · tag `core`
- **Quick definition (DOCUMENTED):** The bank's role orchestrating the full advisor cast — legal, accounting, tax, consultants, and other banks — across a complex transaction.

**Explainer (DOCUMENTED):**

- Who does what: M&A counsel, financing counsel, auditors, tax structurers, commercial-diligence consultants.
- Managing co-advisors and the syndicate (multiple banks on one deal).
- Information flow, the data room, and keeping workstreams synchronized to the critical path.
- Where the lead bank adds value as conductor vs. where it executes directly.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z4.1` Managing a Live Transaction — “Z4.1”
- → `investment-banking.z3.11` Due Diligence & the Data Room — “Z3.11 (diligence)”
- → `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion — “Z3.13 (documentation)”
- → `investment-banking.z1.10` The Regulatory & Reputational Frame — “Z1.10 (conflicts across roles)”
- → `G36` SPA (Sale & Purchase Agreement) *(module: Private Equity)* — “★ G36 SPA.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z4.3` Managing the Financing (zone_order); `investment-banking.z1.10` The Regulatory & Reputational Frame (connects_to_hint); `investment-banking.z3.11` Due Diligence & the Data Room (connects_to_hint); `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion (connects_to_hint); `investment-banking.z4.1` Managing a Live Transaction (connects_to_hint)

#### `investment-banking.z4.5` — Post-Announcement: Integration Support, Stabilization & Follow-On

- local ID `Z4.5` · tag `core`
- **Quick definition (DOCUMENTED):** The bank's continuing role after a deal is announced or priced — supporting integration thinking, stabilizing a new issue, and lining up the next mandate.

**Explainer (DOCUMENTED):**

- M&A: high-level integration and synergy-tracking support; the (limited) banker role post-close.
- ECM: aftermarket stabilization, the greenshoe, research initiation, and follow-on planning.
- The franchise flywheel: a closed deal seeds the next one (refinancing, bolt-ons, the eventual sale).
- Why the relationship — not the single deal — is the real asset (ties to Zone 5).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.13` Exit Paths *(module: Private Equity)* — “PE Z4.13 (the next exit).”
- → `investment-banking.z2.8` The IPO (Issuer & Process View) — “Z2.8 (IPO stabilization)”
- → `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A — “Z2.5 (synergies realized)”
- → `investment-banking.z1.6` The Financial Sponsors Coverage Relationship — “Z1.6 (the sponsor relationship)”
- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1 (the franchise)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z4.4` Coordinating Advisors & Workstreams (zone_order); `investment-banking.z1.6` The Financial Sponsors Coverage Relationship (connects_to_hint); `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A (connects_to_hint); `investment-banking.z2.8` The IPO (Issuer & Process View) (connects_to_hint)

#### `investment-banking.z4.6` — When Deals Break or Restructure

- local ID `Z4.6` · tag `core`
- **Quick definition (DOCUMENTED):** What happens when a transaction fails, is renegotiated, or the underlying company later distresses — and how the bank's role shifts.

**Explainer (DOCUMENTED):**

- Deal breaks: failed conditions, financing falling through, regulatory blocks, walk-aways — and break/reverse-break fees.
- Renegotiation under a material adverse change or financing gap.
- The hand-off to Restructuring when a financed company later distresses (ties to Z2.14).
- Reputational and league-table consequences of broken deals.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management *(module: Private Credit)* — “Credit Z4.7 (the lender's workout side)”
- → `investment-banking.z3.14` Signing, Closing & Announcement — “Z3.14 (conditions/break fees)”
- → `investment-banking.z2.14` Restructuring Advisory Defined — “Z2.14 (Restructuring)”
- → `investment-banking.z4.3` Managing the Financing — “Z4.3 (financing risk)” [INFERRED type: mechanism]
- → `G81` Workout / Out-of-court restructuring *(module: Private Credit)* — “★ G81 workout.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On (zone_order); `investment-banking.z2.14` Restructuring Advisory Defined (connects_to_hint); `investment-banking.z3.14` Signing, Closing & Announcement (connects_to_hint); `investment-banking.z4.3` Managing the Financing (connects_to_hint)

### Zone 5 — The Franchise, the Business & the Relationship

#### `investment-banking.z5.1` — The Franchise: What a Bank Is Really Selling

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** The durable asset under a banking business — reputation, relationships, sector credibility, and distribution reach — that wins repeat mandates beyond any single deal.

**Explainer (DOCUMENTED):**

- Why the franchise (not the deal) is the asset: trust, track record, and the ability to execute at scale.
- The components: brand, league-table credibility, sector expertise, distribution to the buy-side, and balance sheet.
- How a franchise compounds — each deal builds the relationship that wins the next.
- Bulge-bracket franchise (scale, balance sheet, full product) vs. boutique franchise (independence, advice, no conflicts).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z5.2` League Tables & Competitive Position — “Z5.2”
- → `investment-banking.z5.3` The Client Relationship as the Asset — “Z5.3”
- → `investment-banking.z1.11` League Tables & the Franchise (intro) — “Z1.11 (league tables intro)”
- → `investment-banking.z1.1` What Is Investment Banking? — “Z1.1”
- → `G104` League tables — “★ G104 league tables.”

**Referenced by (DERIVED):** 8 node(s) — `asset-management.z5.1` The Asset Manager as a Business; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `investment-banking.z1.8` The Pitch and the Mandate; `investment-banking.z1.11` League Tables & the Franchise (intro); `investment-banking.z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On; `investment-banking.z5.2` League Tables & Competitive Position; `investment-banking.z5.3` The Client Relationship as the Asset; `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z4.6` When Deals Break or Restructure (zone_order); `investment-banking.z1.1` What Is Investment Banking? (connects_to_hint); `investment-banking.z1.11` League Tables & the Franchise (intro) (connects_to_hint)

#### `investment-banking.z5.2` — League Tables & Competitive Position

- local ID `Z5.2` · tag `global` · home of `G104` League tables
- **Quick definition (DOCUMENTED):** The published rankings of banks by deal volume and fees — the scoreboard that signals competitive position and feeds the franchise flywheel.

**Explainer (DOCUMENTED):**

- How tables are compiled and sliced (by value/count, product, region, sector) — and gamed (credit allocation on multi-bank deals).
- What position buys: pitch credibility, pricing power, and talent.
- The split between "volume" league position (balance-sheet-driven) and "advisory quality" reputation (boutiques punch above their volume).
- Reading league tables critically — what they reveal and conceal.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.11` League Tables & the Franchise (intro) — “Z1.11”
- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1”
- → `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads — “Z1.7 (fees)”
- → `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation — “Z5.4.”
- → `G104` League tables — “★ G104”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads; `investment-banking.z1.11` League Tables & the Franchise (intro); `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling; `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling (zone_order); `investment-banking.z1.11` League Tables & the Franchise (intro) (connects_to_hint); `investment-banking.z1.7` How Banks Make Money: Advisory Fees & Underwriting Spreads (connects_to_hint)

#### `investment-banking.z5.3` — The Client Relationship as the Asset

- local ID `Z5.3` · tag `core`
- **Quick definition (DOCUMENTED):** The long-horizon relationship between a bank and its recurring clients — especially corporates and financial sponsors — that turns one mandate into a decades-long revenue stream.

**Explainer (DOCUMENTED):**

- Relationship banking vs. transactional banking; the coverage banker's role as long-term steward.
- The sponsor relationship as the archetype (ties to Z1.6) — repeat M&A, financing, and exit mandates.
- Cross-selling across products (M&A → financing → ECM) over a client's lifecycle.
- Trust, continuity, and conflict management as relationship-preservers.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.20` The GP–LP Relationship (foundations) *(module: Private Equity)* — “PE Z1.20 (the GP–LP relationship — the analogous trust bond on the buy-side).”
- → `investment-banking.z1.5` The Client: Who Hires a Bank, and Why — “Z1.5”
- → `investment-banking.z1.6` The Financial Sponsors Coverage Relationship — “Z1.6”
- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1”
- → `investment-banking.z2.1` The Investment Banking Product Spectrum — “Z2.1 (the product cross-sell)”

**Referenced by (DERIVED):** 2 node(s) — `hedge-funds.z5.1` The Hedge Fund Firm as a Business; `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z5.2` League Tables & Competitive Position (zone_order); `investment-banking.z1.5` The Client: Who Hires a Bank, and Why (connects_to_hint); `investment-banking.z1.6` The Financial Sponsors Coverage Relationship (connects_to_hint); `investment-banking.z2.1` The Investment Banking Product Spectrum (connects_to_hint); `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling (connects_to_hint)

#### `investment-banking.z5.4` — How Banks Compete: Scale vs. Boutique, and Regulation

- local ID `Z5.4` · tag `core`
- **Quick definition (DOCUMENTED):** The structural divide in the industry — full-service bulge brackets versus independent advisory boutiques — and the regulation that shapes how each competes.

**Explainer (DOCUMENTED):**

- Bulge-bracket model: balance sheet, full product suite, financing power, global reach — and the conflicts that come with it.
- Elite-boutique model: conflict-free advice, senior attention, no lending — and why the model has gained share post-2008.
- The regulatory frame: capital rules, the research/banking wall, and conflict management (ties to Z1.10).
- How clients choose between scale and independence for a given mandate.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling — “Z5.1”
- → `investment-banking.z5.2` League Tables & Competitive Position — “Z5.2”
- → `investment-banking.z1.10` The Regulatory & Reputational Frame — “Z1.10 (regulation/conflicts)”
- → `investment-banking.z1.1` What Is Investment Banking? — “Z1.1 (bank types)”
- → `G105` Fairness opinion — “★ G105 fairness opinion (independence as a selling point).”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z1.10` The Regulatory & Reputational Frame; `investment-banking.z5.2` League Tables & Competitive Position; `investment-banking.z5.6` Where Investment Banking Is Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z5.3` The Client Relationship as the Asset (zone_order); `investment-banking.z1.1` What Is Investment Banking? (connects_to_hint); `investment-banking.z1.10` The Regulatory & Reputational Frame (connects_to_hint); `investment-banking.z5.1` The Franchise: What a Bank Is Really Selling (connects_to_hint); `investment-banking.z5.2` League Tables & Competitive Position (connects_to_hint)

#### `investment-banking.z5.5` — Talent, the Career & the Buy-Side Exit

- local ID `Z5.5` · tag `core`
- **Quick definition (DOCUMENTED):** The human-capital engine of banking — the analyst-to-MD pyramid, the brutal apprenticeship, and the well-worn path from the sell-side to the buy-side.

**Explainer (DOCUMENTED):**

- The career ladder and what changes at each rung (execution → management → origination).
- Recruiting and the two-year analyst program as a feeder to PE, hedge funds, and business school.
- Why banking is a training ground the whole buy-side recruits from (ties to ★ G83).
- Compensation structure and the economics of a people business.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — “Z1.3 (sell-side → buy-side)” [note attribution ambiguous]
- → `investment-banking.z1.9` The Deal Team & the Analyst's Role — “Z1.9 (the deal team)”
- → `investment-banking.z1.3` Sell-Side vs. Buy-Side — “Z1.3 (sell-side → buy-side)” [note attribution ambiguous]
- → `G83` Sell-side vs. buy-side — “★ G83 sell-side/buy-side.”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation (zone_order); `investment-banking.z1.3` Sell-Side vs. Buy-Side (connects_to_hint); `investment-banking.z1.9` The Deal Team & the Analyst's Role (connects_to_hint)

#### `investment-banking.z5.6` — Where Investment Banking Is Heading

- local ID `Z5.6` · tag `core`
- **Quick definition (DOCUMENTED):** The forces reshaping the industry — the rise of private capital, boutique share gains, technology/AI in deal work, and the blurring line between banks and the buy-side.

**Explainer (DOCUMENTED):**

- Private capital's rise: as sponsors and direct lenders grow, banks both serve them and compete with them (ties to the LevFin-vs-private-credit dynamic).
- Boutique advisory's structural share gains and the "independence" premium.
- Technology and AI in modeling, diligence, and origination.
- The blurring boundary: banks building private-capital arms; the buy-side disintermediating fees.
- (Recency/coverage flag: the 2021–2025 private-credit surge and its competition with bank-led LevFin is a live, fast-moving story under-covered by the source spine — shared gap with the Credit map; see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market *(module: Private Credit)* — “Credit Z1.7 (private credit vs. BSL)” [INFERRED type: contrast / boundary]
- → `private-credit.z5.14` The Evolution & Future of Private Credit *(module: Private Credit)* — “Credit Z5.14 (private credit's future)”
- → `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation — “Z5.4”
- → `investment-banking.z2.11` Leveraged Finance Defined — “Z2.11 (LevFin under pressure)”
- → `G104` League tables — “★ G104 league tables.”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z5.6` Where Hedge Funds Are Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit (zone_order); `investment-banking.z2.11` Leveraged Finance Defined (connects_to_hint); `investment-banking.z5.4` How Banks Compete: Scale vs. Boutique, and Regulation (connects_to_hint)

## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)

### PART 7 · Cross-zone & cross-module connective tissue

The graph's power is in the edges that **jump between zones and modules**. These are the highest-value links to build — they're what make IB feel like the connective hub of the whole app rather than a sixth silo. The strongest threads:

1. **The valuation toolkit (`G87`–`G95`) is the spine of the entire app's analytical layer.** It is introduced here (Z3.1–Z3.9), *reused by PE* (Z3.6 valuation, Z3.10–Z3.11 LBO/ability-to-pay), *reused by Private Credit* (credit underwriting and recovery valuation), and *becomes the core of the future Equity Research module*. EV/equity value, comps, the DCF, and WACC are one canonical set the whole product shares — build them deeply here.

2. **LevFin (Z2.11–Z2.13) is the literal bridge to Private Credit.** The leveraged loan a LevFin desk arranges *is* the instrument a direct lender holds: `★ G68` unitranche, `★ G69` SOFR, `★ G70` spread, `★ G71` OID, `★ G72` call protection, `★ G78` lien priority, `★ G79` intercreditor, `★ G80` credit agreement all live in *both* modules. Build the cross-link explicitly: "the bank arranges and distributes; the credit fund holds" — same paper, two seats.

3. **The IB ↔ PE deal loop.** A sell-side M&A process (Z3.12) *is* a sponsor's exit (PE Z4.13); a buy-side mandate (Z2.3) *is* a sponsor's acquisition (PE Z3.1); an IPO process (Z2.8) *is* a sponsor's IPO exit (PE Z4.14). The banker and the sponsor sit on opposite sides of the same table — cross-link each pair.

4. **The IPO double-node (`G53` ↔ `G102`).** PE owns "IPO as exit" (the selling shareholder's view); IB owns "IPO as issuance process" (the underwriter's view). Same event — explicitly link the two as the canonical example of one concept seen from two modules.

5. **Due diligence (`★ G28`) is a three-module shared node.** It appears as the sponsor's DD (PE Z3.4), the lender's credit DD (Credit Z3.5), and the advisor's/underwriter's DD (IB Z3.11) — same skill, three vantage points. One canonical node, three contextual entry points.

6. **Restructuring (Z2.14–Z2.15) meets Private Credit's workout side.** The RX banker advises the company or creditors; the credit fund *is* a creditor working out its loan (Credit Z4.7). The fulcrum-security/recovery analysis (`★ G61` LGD) is the shared analytical core — link the advisor's and the holder's views.

7. **EBITDA, EV, and the debt stack (`★ G24`, `★ G25`, `★ G33`)** thread through all three modules as the shared primitives: the unit of valuation (comps/DCF here), the thing a sponsor prices (PE Z3.6), and the thing a lender lends against (Credit Z3.x). One set, dozens of contextual uses.

8. **The franchise/relationship parallel.** The IB client relationship (Z5.3), the PE GP–LP relationship (PE Z1.20), and the credit-fund LP relationship (Credit Z5.x) are the same "trust is the durable asset" idea across the sell-side and buy-side — link them as a cross-module theme.

---
