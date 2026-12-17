# Module: Private Credit (`private-credit`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Private Credit** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 78 nodes.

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
| Build order | 2 of 15 |
| Status / visibility | mapped / None |
| Zones | Z1 The Private Credit Ecosystem → Z2 Types of Private Credit → Z3 Originating & Structuring Deals → Z4 Portfolio Management, Monitoring, Workouts & Recovery → Z5 Fund Management & the LP Relationship |
| Zone nodes | 78 |
| Shared concepts homed here | 25 (G58–G82) |
| Explainer bullets | 276 |
| Nodes with a real-world layer | 0/78 |
| Nodes citing a source inline | 0/78 |
| Nodes with recorded gaps | 0/78 |
| Original node map | `legacy/markdown/Private_Credit_Module_Node_Map.md` |
| Research dossier | none |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `private-credit.z1.1` — **What Is Private Credit?**:

> Privately negotiated, non-publicly-traded debt extended directly to companies by asset managers rather than banks or bond markets, generally held to maturity (or through a workout) for its contractual income.

### 2.2 Original design intent — DOCUMENTED (frozen node map)

The introduction of the original node map `legacy/markdown/Private_Credit_Module_Node_Map.md`, reproduced verbatim. It records the author's intent, scope and sources at design time; where it differs from the canonical JSON, the JSON wins (ADR-001).

**The second structural blueprint for the finance learning app — built as an exact mirror of the PE module.** This is the fully-mapped Private Credit module: every learning node, organized into the same five zones, with quick definitions, layered explainer scopes, and knowledge-graph connections. It is deliberately the *same shape* as the PE map so the two modules interlock into one graph rather than sitting as two separate courses. Private credit and private equity are two sides of the same deal — the sponsor's equity and the lender's debt — so a huge fraction of this module's value is in the edges that cross back into PE.

**Sources mapped:** *Private Debt* (Stephen Nesbitt, Wiley) — **primary spine** for the asset class, the fund business, BDCs, and the Cliffwater Direct Lending Index; *Private Capital Investing* (Roberto Ippolito, Wiley) — debt products, credit structuring, and distress (the deal-mechanics layer); *Distressed Debt Analysis* (Stephen Moyer) — the distressed, workout, and recovery spine for Zone 4. Where these run thin or out of date, gaps are flagged in Part 9 exactly as the PE map does.

---

##### How to read this map

Identical schema to the PE map. Every entry is a **node** carrying four things:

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

The app has **one global glossary**, not one per module. This module does **not** recreate primitives it shares with PE. Throughout the "Connects to" lines:

- **Globals `G1`–`G57` are the existing PE-map glossary nodes.** This module *reuses* them by number. When private credit puts a new spin on one (e.g., "leverage" seen from the lender's risk side instead of the sponsor's return side, or "EBITDA" seen through add-back scrutiny), that nuance is added as **new context on the existing node** — flagged below — not as a new node. IRR in PE and IRR in private credit are the *same node*.
- **Globals `G58`–`G82` are new, and this module contributes them to the app's global graph.** They are the concepts genuinely unique to credit (yield, the CDLI, recovery/LGD, BDCs, unitranche, OID, call protection, the borrowing base, intercreditor agreements, workouts, etc.). Several of these will be *reused* by the future Investment Banking (LevFin/restructuring), Equity Research (credit), and Real Estate modules — see Part 10.

**Shared PE globals this module leans on most** (referenced, never rebuilt):
`★ G1` IRR · `★ G2` MOIC · `★ G4` J-curve · `★ G6` GP · `★ G7` LP · `★ G8` Management fee · `★ G9` "2 and 20" · `★ G10` Carried interest · `★ G11` Distribution waterfall · `★ G12` Hurdle rate · `★ G15` Capital call · `★ G16` Committed/contributed capital · `★ G17` Dry powder · `★ G18` Vintage year · `★ G20` LPA · `★ G24` EBITDA · `★ G25` EV · `★ G26` Equity value · `★ G27` Valuation multiples · `★ G28` Due diligence · `★ G29` Leverage · `★ G30` Net debt · `★ G33` Debt stack · `★ G34` Covenant · `★ G35` SPV · `★ G52` Exit.

---

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`role` module: a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The Private Credit Ecosystem** (front door `Z1.1`, 18 nodes): `Z1.1` What Is Private Credit?; `Z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation; `Z1.3` The Private Credit Asset Class & Its Growth; `Z1.4` The Lender Ecosystem & Capital Sources; `Z1.5` The Middle Market; `Z1.6` Why Borrowers Choose Private Credit; `Z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `Z1.8` Fund Vehicles & Structures in Private Credit; `Z1.9` Business Development Companies (BDCs); `Z1.10` BDC Regulation, Leverage & Asset Coverage; `Z1.11` Sponsored vs. Non-Sponsored Lending; `Z1.12` How Private Lenders Make Money; `Z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78); `Z1.14` Floating Rate & the Income Profile; `Z1.15` Risk & Return Positioning of Private Credit; `Z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4); `Z1.17` Key Players & Roles Inside a Credit Fund; `Z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7)
- **Zone 2 — Types of Private Credit** (front door `Z2.1`, 16 nodes): `Z2.1` The Private Credit Strategy Spectrum; `Z2.2` Direct Lending; `Z2.3` Unitranche; `Z2.4` Second Lien Loans; `Z2.5` Mezzanine Debt; `Z2.6` Distressed Debt & Special Situations; `Z2.7` Loan-to-Own / Distressed-for-Control; `Z2.8` The Fulcrum Security; `Z2.9` Specialty Finance; `Z2.10` Asset-Based Lending (ABL); `Z2.11` Venture Debt; `Z2.12` Real Estate Debt / CRE Lending; `Z2.13` Infrastructure Debt; `Z2.14` NAV Lending & Fund Finance; `Z2.15` Opportunistic & Capital-Solutions Credit; `Z2.16` Structured Credit & CLOs (as a strategy)
- **Zone 3 — Originating & Structuring Deals** (front door `Z3.1`, 18 nodes): `Z3.1` The Credit Origination Funnel & Value Chain; `Z3.2` Deal Sourcing & Origination Channels; `Z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28); `Z3.4` Credit Analysis: Cash Flow, Leverage & Coverage; `Z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24); `Z3.6` Structuring the Facility; `Z3.7` Loan Pricing & Economics; `Z3.8` Original Issue Discount (OID); `Z3.9` Call Protection & Prepayment Economics; `Z3.10` Spread, Reference Rates & Floors; `Z3.11` Financial Covenants  (deepens ★ G34); `Z3.12` Security, Collateral & Lien Priority; `Z3.13` The Borrowing Base (ABL structuring); `Z3.14` Loan-to-Value & Asset Coverage in Structuring; `Z3.15` The Credit / Facility Agreement; `Z3.16` The Intercreditor Agreement; `Z3.17` Internal Credit Rating & Risk Assessment; `Z3.18` Sponsor Dynamics & Documentation Leverage
- **Zone 4 — Portfolio Management, Monitoring, Workouts & Recovery** (front door `Z4.1`, 12 nodes): `Z4.1` Portfolio Monitoring & Credit Surveillance; `Z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34); `Z4.3` Risk-Rating Migration & the Watch-List; `Z4.4` Default & Events of Default; `Z4.5` Workouts & Out-of-Court Restructuring; `Z4.6` In-Court Restructuring & Bankruptcy (Chapter 11); `Z4.7` The Modern Restructuring Toolkit & Liability Management; `Z4.8` Recovery Analysis & Loss Given Default; `Z4.9` Default Rates & Probability of Default; `Z4.10` Credit Loss Rates & Loss Experience; `Z4.11` Valuation & Fair Value of Private Credit Assets; `Z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73)
- **Zone 5 — Fund Management & the LP Relationship** (front door `Z5.1`, 14 nodes): `Z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20); `Z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10); `Z5.3` Fund-Level Leverage & Financing Lines; `Z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4); `Z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2); `Z5.6` Yield & Income Metrics; `Z5.7` The Cliffwater Direct Lending Index (CDLI); `Z5.8` Benchmarking & Index Comparisons; `Z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8); `Z5.10` LP Allocation to Private Credit  (deepens PE Z5.6); `Z5.11` Portfolio Construction & Diversification (Lender Side); `Z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64); `Z5.13` Private Credit Risk Management  (deepens PE Z5.21); `Z5.14` The Evolution & Future of Private Credit

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Private Equity: 97 link(s) — `G29` Leverage; `G33` Debt stack / Funding instruments; `G34` Covenant; `G7` LP (Limited Partner); `G1` IRR (Internal Rate of Return); `G24` EBITDA
- Energy (Sector): 1 link(s) — `sector-energy.z2.2` Midstream: The Toll Road & the MLP

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Fixed Income: 34 link(s) — `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `G69` Floating rate / Reference rate (SOFR); `G61` Recovery rate / Loss Given Default (LGD); `G62` Default rate / Probability of Default (PD); `G70` Spread / Credit margin; `G58` Yield
- Investment Banking: 34 link(s) — `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `private-credit.z1.1` What Is Private Credit?; `private-credit.z2.2` Direct Lending; `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management; `G61` Recovery rate / Loss Given Default (LGD); `G69` Floating rate / Reference rate (SOFR)
- Real Estate: 14 link(s) — `G75` Loan-to-Value (LTV); `G69` Floating rate / Reference rate (SOFR); `G78` Security & collateral / Lien priority; `private-credit.z1.1` What Is Private Credit?; `G58` Yield; `G61` Recovery rate / Loss Given Default (LGD)
- Hedge Funds: 9 link(s) — `G62` Default rate / Probability of Default (PD); `private-credit.z1.1` What Is Private Credit?; `private-credit.z5.14` The Evolution & Future of Private Credit; `G61` Recovery rate / Loss Given Default (LGD); `G78` Security & collateral / Lien priority; `G79` Intercreditor agreement
- Macro & Economics: 9 link(s) — `G70` Spread / Credit margin; `G77` Internal credit rating / Risk rating; `G69` Floating rate / Reference rate (SOFR); `G58` Yield
- Asset Management: 7 link(s) — `private-credit.z1.9` Business Development Companies (BDCs); `private-credit.z5.14` The Evolution & Future of Private Credit; `G58` Yield; `G61` Recovery rate / Loss Given Default (LGD); `G62` Default rate / Probability of Default (PD); `G69` Floating rate / Reference rate (SOFR)
- Energy (Sector): 4 link(s) — `private-credit.z2.13` Infrastructure Debt; `G64` Business Development Company (BDC); `G70` Spread / Credit margin
- Consumer Discretionary (Sector): 3 link(s) — `G76` Borrowing base; `G74` Coverage ratios
- Financials (Sector): 3 link(s) — `G63` Non-bank lending / Disintermediation; `G69` Floating rate / Reference rate (SOFR); `G74` Coverage ratios
- Information Technology (Sector): 2 link(s) — `G67` Fund leverage & asset coverage; `G74` Coverage ratios
- Wealth Management: 1 link(s) — `private-credit.z5.14` The Evolution & Future of Private Credit

**Not linked in either direction:** Equity Research, Venture Capital.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G58` Yield ↔ `G265` Yield to maturity (& the meanings of yield) (Z2.5); `G67` Fund leverage & asset coverage ↔ `G294` SaaS & the subscription model (Z2.1); `G69` Floating rate / Reference rate (SOFR) ↔ `G288` Insurance float (Z2.2); `G70` Spread / Credit margin ↔ `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4); `G70` Spread / Credit margin ↔ `G286` Net interest margin (NIM) (Z1.1); `G70` Spread / Credit margin ↔ `G307` The crack spread (the refining margin) (Z2.3); `G72` Call protection / Prepayment economics ↔ `G285` Callable bonds & embedded options (Z3.9); `G77` Internal credit rating / Risk rating ↔ `G276` Credit ratings & the rating agencies (Z4.2)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G58 | Yield | A loan's income return — cash coupon plus fees, expressed as cash yield, yield-to-maturity, or yield-to-3-year (assuming early take-out); credit's headline number, the way IRR is PE's. | private-credit.z5.6 | 4 |
| G59 | Cliffwater Direct Lending Index (CDLI) | The benchmark tracking the total return of U.S. middle-market directly-originated loans (BDC-sourced) — the asset class's published track record. | private-credit.z5.7 | 0 |
| G60 | Credit loss rate | Annualized losses on a portfolio = default rate × loss-given-default; the drag that turns gross yield into net return. | private-credit.z4.10 | 1 |
| G61 | Recovery rate / Loss Given Default (LGD) | How many cents on the dollar a lender recovers when a borrower defaults — driven by seniority, security, and enterprise value. | private-credit.z4.8 | 5 |
| G62 | Default rate / Probability of Default (PD) | The share of borrowers that breach or fail to pay over a period — distinct from loss, since a default with full recovery costs nothing. | private-credit.z4.9 | 4 |
| G63 | Non-bank lending / Disintermediation | The structural shift of corporate lending from regulated banks to asset managers — the force that created the asset class. | private-credit.z1.2 | 2 |
| G64 | Business Development Company (BDC) | A U.S.-regulated, tax-pass-through (RIC) vehicle built to lend to private middle-market companies — the dominant access point for direct lending. | private-credit.z1.9 | 2 |
| G65 | Middle market | The band of companies (segmented lower / core / upper by EBITDA) that private credit principally serves — too big for bank relationships, too small for the bond market. | private-credit.z1.5 | 0 |
| G66 | Sponsored vs. non-sponsored lending | Whether a loan backs a PE-owned ("sponsored") company or is made direct to an independent borrower — the split that shapes sourcing, diligence, and pricing. | private-credit.z1.11 | 0 |
| G67 | Fund leverage & asset coverage | Borrowing at the fund level (subscription lines, asset facilities, BDC debt) to lift a low-single-digit asset yield into a double-digit equity return — governed by asset-coverage limits. | private-credit.z1.10 | 1 |
| G68 | Unitranche | A single blended loan that fuses senior and subordinated debt into one instrument at one blended rate — private credit's signature product, often split first-out/last-out behind the scenes. | private-credit.z2.3 | 1 |
| G69 | Floating rate / Reference rate (SOFR) | The base rate (SOFR, post-LIBOR) over which a loan's spread is set, usually with a floor — why private credit income rises with interest rates. | private-credit.z1.14 | 6 |
| G70 | Spread / Credit margin | The fixed premium over the reference rate that compensates the lender for credit risk and illiquidity (e.g., SOFR + 550 bps). | private-credit.z3.10 | 5 |
| G71 | Original Issue Discount (OID) | Funding a loan below par (e.g., at 98) so the lender earns the gap to par as extra yield — a routine pricing lever. | private-credit.z3.8 | 2 |
| G72 | Call protection / Prepayment economics | Terms (non-call periods, make-wholes, soft-call 101, prepayment fees) that protect a lender's yield if the borrower repays early. | private-credit.z3.9 | 3 |
| G73 | PIK (Payment-in-Kind) | Interest paid by adding to the loan balance instead of in cash — an upside feature in mezzanine, a stress signal when a healthy loan flips to PIK. | private-credit.z2.5 | 1 |
| G74 | Coverage ratios | Tests of a borrower's ability to service debt from cash flow — interest coverage, fixed-charge coverage (FCCR), debt-service coverage (DSCR). | private-credit.z3.11 | 5 |
| G75 | Loan-to-Value (LTV) | A loan sized as a percentage of an asset's value — the core risk gauge for asset-based and real-estate credit, where the asset, not cash flow, is the source of repayment. | private-credit.z3.14 | 1 |
| G76 | Borrowing base | The dynamically-sized pool of eligible collateral (receivables, inventory, equipment) against which an asset-based revolver may draw, set by advance rates. | private-credit.z3.13 | 1 |
| G77 | Internal credit rating / Risk rating | A lender's own scorecard grading each loan's risk — the engine behind watch-lists, pricing, reserves, and (mapped to agency scales) BDC/insurance reporting. | private-credit.z3.17 | 3 |
| G78 | Security & collateral / Lien priority | The assets pledged to a lender and the rank of its claim — first lien, second lien, unsecured — which sets who gets paid first in a default. | private-credit.z3.12 | 4 |
| G79 | Intercreditor agreement | The contract ranking different lenders against each other — payment and lien subordination, standstills, and the Agreement Among Lenders that splits a unitranche. | private-credit.z3.16 | 2 |
| G80 | Credit / facility agreement | The master loan contract — the credit analogue of the SPA — setting drawdown terms, covenants, representations, and events of default. | private-credit.z3.15 | 1 |
| G81 | Workout / Out-of-court restructuring | The negotiated repair of a troubled loan outside bankruptcy — forbearance, amend-and-extend, new money, or debt-for-equity. | private-credit.z4.5 | 4 |
| G82 | Non-accrual & Watch-list | The downgrade machinery for deteriorating credits — moving a loan onto a watch-list and stopping income recognition when repayment is in doubt. | private-credit.z4.3 | 2 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The Private Credit Ecosystem | 18 | 61% | 72% | 56% | 67% | 100% | 11% | 33% | 28% |
| Zone 2 Types of Private Credit | 16 | 62% | 56% | 38% | 62% | 94% | 6% | 25% | 12% |
| Zone 3 Originating & Structuring Deals | 18 | 44% | 67% | 67% | 56% | 89% | 6% | 17% | 33% |
| Zone 4 Portfolio Management, Monitoring, Workouts & Recovery | 12 | 42% | 58% | 42% | 67% | 100% | 33% | 33% | 42% |
| Zone 5 Fund Management & the LP Relationship | 14 | 36% | 50% | 36% | 79% | 100% | 21% | 14% | 36% |
| **Module** | 78 | 50% | 62% | 49% | 65% | 96% | 14% | 24% | 29% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- none detected (citations without a chapter/part/page marker are not detected).

**Nodes with no inline attribution (MISSING):** 78/78: Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z1.11, Z1.12, Z1.13, Z1.14, Z1.15, Z1.16, Z1.17, Z1.18, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z2.13, Z2.14, Z2.15, Z2.16, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.10, Z3.11, Z3.12, Z3.13, Z3.14, Z3.15, Z3.16, Z3.17, Z3.18, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z4.8, Z4.9, Z4.10, Z4.11, Z4.12, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6, Z5.7, Z5.8, Z5.9, Z5.10, Z5.11, Z5.12, Z5.13, Z5.14.

## 8. Known limitations and gaps — DOCUMENTED

- No structured gaps are recorded on this module's nodes.

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| G73 PIK | `private-credit.z2.5` Mezzanine Debt | `home_zone` is Z3 but no Z3 node owns PIK; mezzanine (Z2) is the upside explainer; `private-credit.z4.11` deepens stress-signal nuance |
**Related M10 seam (no PC edit):** ARR-based lending (underwriting pre-EBITDA software on recurring revenue) has no home in the Private Credit map. When PC's authoring-depth layer covers it, back-link ★G300/★G294 rather than re-defining them.
**Related M11 seam (no PC edit):** Reserve-based lending (RBL) — borrowing-base revolvers sized to PV of proved reserves, redetermined ~semi-annually — is taught inside `sector-energy.z4.2` / ★G311. When Private Credit gets an energy/RBL depth pass, back-link ★G305/★G311 rather than re-defining them. Mirror of M10's ARR-lending flag.

From the original node map — *PART 9 · Source gaps — material we need but don't have*:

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

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 6 Observation (14%) and 7 Transmission (24%). Which nodes most need that content, and which sources supply it?
2. 78 of 78 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Private Equity, Energy (Sector). It has no links with: Equity Research, Venture Capital. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/private-credit/zones/`.

### Zone 1 — The Private Credit Ecosystem

#### `private-credit.z1.1` — What Is Private Credit?

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** Privately negotiated, non-publicly-traded debt extended directly to companies by asset managers rather than banks or bond markets, generally held to maturity (or through a workout) for its contractual income.

**Explainer (DOCUMENTED):**

- The simple model: originate a loan, earn the coupon and fees, get repaid (or restructure) — return is contractual income, not capital appreciation.
- Private credit vs. private equity: a lender's fixed, senior, downside-protected claim vs. an owner's residual, unlimited-upside stake — two sides of the same deal.
- Private credit vs. public credit (broadly syndicated loans, high-yield bonds): bilateral and illiquid vs. rated, traded, and liquid.
- The umbrella of strategies (direct lending → mezzanine → distressed → specialty) as one spectrum by seniority and risk.
- Why the asset class exists at all: a structural lending gap left by banks (Z1.2).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.1` What Is Private Equity? *(module: Private Equity)* — “and across the aisle: PE Z1.1 (*the equity counterpart*)”
- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics *(module: Private Equity)* — “PE Z2.21 (LBO — the deal private credit most often funds).”
- → `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation — “Z1.2”
- → `private-credit.z2.1` The Private Credit Strategy Spectrum — “Z2.1 (the strategy spectrum)”
- → `private-credit.z5.14` The Evolution & Future of Private Credit — “Z5.14 (evolution)”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G6` GP (General Partner) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP”

**Referenced by (DERIVED):** 7 node(s) — `hedge-funds.z1.1` What Is a Hedge Fund?; `investment-banking.z1.1` What Is Investment Banking?; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation; `private-credit.z1.5` The Middle Market; `private-credit.z2.1` The Private Credit Strategy Spectrum; `real-estate.z1.1` What Is (Commercial) Real Estate Investing?

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `private-credit.z1.2` — Why Private Credit Exists: Bank Retrenchment & Disintermediation

- local ID `Z1.2` · tag `global` · home of `G63` Non-bank lending / Disintermediation
- **Quick definition (DOCUMENTED):** The post-2008 regulatory and structural retreat of banks from middle-market and leveraged lending, which handed that lending to non-bank asset managers.

**Explainer (DOCUMENTED):**

- The drivers: Basel III capital rules, Dodd-Frank, the Leveraged Lending Guidance, and post-crisis bank risk aversion.
- Disintermediation: lending moving from regulated deposit-funded balance sheets to fund-funded asset managers.
- Why this is structural, not cyclical — and the systemic-risk debate it raises (regulators now watching).
- The supply/demand fit: borrowers needing capital, institutions needing yield.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.1` What Is Private Credit? — “Z1.1”
- → `private-credit.z1.3` The Private Credit Asset Class & Its Growth — “Z1.3”
- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “Z1.7 (the market it took share from)”
- → `private-credit.z5.14` The Evolution & Future of Private Credit — “Z5.14 (where it's heading)”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G7 LP (the yield-seeking capital).”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z1.1` What Is Private Credit?; `private-credit.z1.3` The Private Credit Asset Class & Its Growth; `private-credit.z5.14` The Evolution & Future of Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.1` What Is Private Credit? (zone_order)

#### `private-credit.z1.3` — The Private Credit Asset Class & Its Growth

- local ID `Z1.3` · tag `core`
- **Quick definition (DOCUMENTED):** The scale, shape, and rapid rise of private credit from a post-GFC niche into a multi-trillion-dollar pillar of institutional portfolios.

**Explainer (DOCUMENTED):**

- Where it sits among alternatives (alongside PE, real assets, hedge funds).
- The growth story: AUM expansion since 2010 and the move from "alternative" to "core fixed-income substitute."
- The capital flywheel: strong relative returns → more LP allocation → more dry powder → competition.
- (Recency flag: the books predate the 2021–2025 surge, the insurance-capital wave, and the "wall of money"/spread-compression debate — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation — “Z1.2”
- → `private-credit.z1.4` The Lender Ecosystem & Capital Sources — “Z1.4”
- → `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “Z5.7 (the CDLI track record)”
- → `private-credit.z5.14` The Evolution & Future of Private Credit — “Z5.14.”
- → `G17` Dry powder *(module: Private Equity)* — “★ G17 Dry powder”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation; `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation (zone_order)

#### `private-credit.z1.4` — The Lender Ecosystem & Capital Sources

- local ID `Z1.4` · tag `core`
- **Quick definition (DOCUMENTED):** The range of who actually lends — credit-focused asset managers, BDCs, insurance/annuity capital, separately managed accounts, and the institutions behind them.

**Explainer (DOCUMENTED):**

- The manager landscape: standalone credit shops and the credit arms of mega-managers.
- Capital sources: pensions, endowments, sovereign wealth, and especially insurers/annuity writers (the defining modern source).
- Access vehicles: commingled funds, BDCs, SMAs, rated-note feeders, CLO financing.
- The convergence of "private credit" and "asset management" into one industry.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.8` Fund Vehicles & Structures in Private Credit — “Z1.8 (the vehicles)”
- → `private-credit.z1.9` Business Development Companies (BDCs) — “Z1.9 (BDCs)”
- → `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) — “Z5.4 (fundraising)”
- → `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64) — “Z5.12.”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G7 LP”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.3` The Private Credit Asset Class & Its Growth; `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.3` The Private Credit Asset Class & Its Growth (zone_order)

#### `private-credit.z1.5` — The Middle Market

- local ID `Z1.5` · tag `global` · home of `G65` Middle market
- **Quick definition (DOCUMENTED):** The segment of companies — typically split lower, core, and upper by EBITDA — that private credit principally finances.

**Explainer (DOCUMENTED):**

- Segmentation: lower MM (≈ <$25M EBITDA), core MM (≈ $25–75M), upper MM (≈ $75–100M+); definitions vary by lender.
- Why the middle market is structurally underserved (too big for bank relationship lending, too small for the bond/BSL market).
- How segment choice drives everything: deal size, pricing, leverage, competition, and lender scale.
- The move up-market over time as funds got bigger (and the convergence with syndicated lending at the top).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.1` What Is Private Credit? — “Z1.1”
- → `private-credit.z2.2` Direct Lending — “Z2.2 (direct lending lives here)”
- → `private-credit.z3.2` Deal Sourcing & Origination Channels — “Z3.2 (sourcing by segment)”
- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “Z1.7.”
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA (the unit of measure)”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z1.6` Why Borrowers Choose Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.4` The Lender Ecosystem & Capital Sources (zone_order); `private-credit.z1.1` What Is Private Credit? (connects_to_hint)

#### `private-credit.z1.6` — Why Borrowers Choose Private Credit

- local ID `Z1.6` · tag `core`
- **Quick definition (DOCUMENTED):** The reasons a company takes a private loan over a bank facility or a bond — speed, certainty, confidentiality, flexibility, and a single relationship — and the price it pays for them.

**Explainer (DOCUMENTED):**

- Speed and certainty of execution (one lender, no syndication/ratings process).
- Confidentiality, structuring flexibility, and a hold-to-maturity relationship partner.
- Certainty in volatile markets (private credit stays open when public markets shut).
- The trade-off: a higher coupon and tighter covenants than a syndicated loan.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “Z1.7 (the alternative)”
- → `private-credit.z1.5` The Middle Market — “Z1.5”
- → `private-credit.z3.2` Deal Sourcing & Origination Channels — “Z3.2 (origination)”
- → `private-credit.z2.2` Direct Lending — “Z2.2.”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant (the strings attached)”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `private-credit.z3.2` Deal Sourcing & Origination Channels

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.5` The Middle Market (zone_order)

#### `private-credit.z1.7` — Private Credit vs. the Broadly Syndicated Loan (BSL) Market

- local ID `Z1.7` · tag `core`
- **Quick definition (DOCUMENTED):** How a privately-held, bilateral, covenanted loan differs from a rated, widely-distributed, tradable syndicated loan (the Term Loan B market).

**Explainer (DOCUMENTED):**

- BSL mechanics: arranger banks, credit ratings, hundreds of holders, secondary-market liquidity, mostly cov-lite.
- Private credit's contrast: bilateral or small-club, illiquid, hold-to-maturity, historically tighter covenants.
- Where they compete and converge (jumbo unitranche deals now rival BSL on size; covenant erosion at the top).
- How a borrower (and its sponsor) chooses between them.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.6` Why Borrowers Choose Private Credit — “Z1.6”
- → `private-credit.z2.2` Direct Lending — “Z2.2”
- → `private-credit.z2.16` Structured Credit & CLOs (as a strategy) — “Z2.16 (structured credit / CLOs sit in the BSL plumbing)” [INFERRED type: mechanism]
- → `private-credit.z5.8` Benchmarking & Index Comparisons — “Z5.8 (benchmarking against loan indices).”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”

**Referenced by (DERIVED):** 15 node(s) — `fixed-income.z1.7` The Secondary Market: OTC Dealer Trading; `fixed-income.z1.8` Public/Traded Credit vs. Private Credit (the Seam); `fixed-income.z3.7` Corporate Bonds; `fixed-income.z3.8` Floaters & Loans: the Floating-Rate Universe; `fixed-income.z5.6` Active Bond Management; `investment-banking.z1.12` How IB Connects to PE and Private Credit; `investment-banking.z2.10` Debt Capital Markets Defined; `investment-banking.z2.11` Leveraged Finance Defined; `investment-banking.z5.6` Where Investment Banking Is Heading; `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation; `private-credit.z1.5` The Middle Market; `private-credit.z1.6` Why Borrowers Choose Private Credit; `private-credit.z2.3` Unitranche; `private-credit.z2.16` Structured Credit & CLOs (as a strategy); `private-credit.z5.8` Benchmarking & Index Comparisons

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.6` Why Borrowers Choose Private Credit (zone_order)

#### `private-credit.z1.8` — Fund Vehicles & Structures in Private Credit

- local ID `Z1.8` · tag `core`
- **Quick definition (DOCUMENTED):** The legal wrappers used to hold private loans — closed-end drawdown funds, evergreen/perpetual funds, BDCs, SMAs, and rated structures.

**Explainer (DOCUMENTED):**

- Closed-end drawdown funds (the PE-style 10-year vehicle) vs. open-end/evergreen perpetual funds.
- BDCs (Z1.9) and SMAs (large-LP custom mandates).
- Rated-note feeders and insurance-dedicated vehicles; CLOs as a financing technology for a loan book.
- Why the perpetual/evergreen structure fits an income product better than PE's finite life — and powers the private-wealth channel.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.1` Fund Formation & Vehicles *(module: Private Equity)* — “Z5.1 (formation)” [note attribution ambiguous]
- → `private-credit.z1.9` Business Development Companies (BDCs) — “Z1.9”
- → `private-credit.z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20) — “Z5.1 (formation)” [note attribution ambiguous]
- → `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64) — “Z5.12 (BDC structure)” [INFERRED type: mechanism]
- → `G20` LPA (Limited Partnership Agreement) *(module: Private Equity)* — “★ G20 LPA”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z1.4` The Lender Ecosystem & Capital Sources; `private-credit.z1.9` Business Development Companies (BDCs); `private-credit.z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market (zone_order)

#### `private-credit.z1.9` — Business Development Companies (BDCs)

- local ID `Z1.9` · tag `global` · home of `G64` Business Development Company (BDC)
- **Quick definition (DOCUMENTED):** A U.S.-regulated, tax-advantaged vehicle purpose-built to lend to private middle-market companies and pass its income through to shareholders.

**Explainer (DOCUMENTED):**

- The legal basis (Investment Company Act of 1940, as amended) and RIC tax pass-through (distribute ≥90% of income, avoid entity tax).
- The ≥70% "qualifying assets" rule (private/thinly-traded U.S. companies).
- The three flavors: publicly-traded BDCs, non-traded (perpetual) BDCs, and private BDCs.
- Externally managed (most) vs. internally managed; the wealth-channel role of non-traded BDCs.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage — “Z1.10 (its rules)”
- → `private-credit.z1.8` Fund Vehicles & Structures in Private Credit — “Z1.8”
- → `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets — “Z4.11 (its fair-value duty)”
- → `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64) — “Z5.12 (its economics)”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G7 LP / retail access.”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z1.5` Fund & Firm Structures; `private-credit.z1.4` The Lender Ecosystem & Capital Sources; `private-credit.z1.8` Fund Vehicles & Structures in Private Credit; `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.8` Fund Vehicles & Structures in Private Credit (zone_order)

#### `private-credit.z1.10` — BDC Regulation, Leverage & Asset Coverage

- local ID `Z1.10` · tag `global` · home of `G67` Fund leverage & asset coverage
- **Quick definition (DOCUMENTED):** The regulatory frame governing a BDC's borrowing, distributions, and valuation — most importantly the asset-coverage (leverage) limit.

**Explainer (DOCUMENTED):**

- Asset coverage: the move from 200% (1:1 debt/equity) to 150% (2:1) under the Small Business Credit Availability Act (2018), and what doubling allowable leverage did to returns and risk.
- The RIC distribution mandate and its cash-flow implications.
- Mandatory quarterly fair-value reporting and board valuation duties.
- How fund-level leverage (subscription lines, asset facilities) lifts a single-digit asset yield to a double-digit equity return.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.9` Business Development Companies (BDCs) — “Z1.9”
- → `private-credit.z5.3` Fund-Level Leverage & Financing Lines — “Z5.3 (fund leverage deep)” [INFERRED type: causal]
- → `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets — “Z4.11 (valuation)”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13 (risk).”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.9` Business Development Companies (BDCs); `private-credit.z5.3` Fund-Level Leverage & Financing Lines

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.9` Business Development Companies (BDCs) (zone_order)

#### `private-credit.z1.11` — Sponsored vs. Non-Sponsored Lending

- local ID `Z1.11` · tag `global` · home of `G66` Sponsored vs. non-sponsored lending
- **Quick definition (DOCUMENTED):** Whether a loan backs a private-equity-owned company ("sponsored") or is made directly to an independently-owned business ("non-sponsored").

**Explainer (DOCUMENTED):**

- Sponsored: relationship-driven repeat deal flow, a professional equity owner beneath the debt, an equity cushion, and reliance on the sponsor's diligence.
- Non-sponsored (direct-to-borrower): higher origination cost, more diligence to do yourself, often higher pricing and stronger terms, but harder to source at scale.
- How the split shapes sourcing, underwriting depth, pricing, and the lender–owner relationship.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — “PE Z1.3 (the sponsor is a PE GP)”
- → `private-credit.z3.2` Deal Sourcing & Origination Channels — “Z3.2 (sourcing channels)”
- → `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “Z3.3 (diligence reliance)”
- → `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage — “Z3.18 (sponsor doc leverage)” [INFERRED type: causal]
- → `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8) — “Z5.9 (a manager's origination edge).”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage (zone_order)

#### `private-credit.z1.12` — How Private Lenders Make Money

- local ID `Z1.12` · tag `core`
- **Quick definition (DOCUMENTED):** The components of a private-credit return — interest spread, upfront/OID, call protection, amendment fees — amplified by fund-level leverage.

**Explainer (DOCUMENTED):**

- The income stack: spread over the reference rate, OID, arrangement/upfront fees, and ongoing amendment/consent fees.
- Call protection capturing yield when loans repay early.
- The leverage multiplier (fund-level borrowing on top of a senior loan book).
- Why this is a yield business, not a capital-gains business — and what that does to the return profile.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.14` Floating Rate & the Income Profile — “Z1.14”
- → `private-credit.z5.6` Yield & Income Metrics — “Z5.6 (yield metrics).”
- → `G70` Spread / Credit margin — “★ G70 Spread”
- → `G71` Original Issue Discount (OID) — “★ G71 OID”
- → `G72` Call protection / Prepayment economics — “★ G72 Call protection”
- → `G67` Fund leverage & asset coverage — “★ G67 Fund leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z3.8` Original Issue Discount (OID); `private-credit.z3.9` Call Protection & Prepayment Economics

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.11` Sponsored vs. Non-Sponsored Lending (zone_order)

#### `private-credit.z1.13` — Seniority, Security & the Capital Structure ★ GLOBAL (part of G78)

- local ID `Z1.13` · tag `core`
- **Quick definition (DOCUMENTED):** Where private credit sits in a borrower's capital stack — usually at the top, first-lien and secured — and why that position is the heart of its downside protection.

**Explainer (DOCUMENTED):**

- The capital structure from senior secured down to common equity; private credit's first-lien dominance.
- Security and collateral as downside protection; the equity cushion beneath the loan.
- How seniority maps directly to recovery in a default (the lender's safety net).
- The contrast with the sponsor's residual equity at the bottom of the stack.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.4` Second Lien Loans — “Z2.4 (second lien)”
- → `private-credit.z4.8` Recovery Analysis & Loss Given Default — “Z4.8 (recovery)”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack (the PE-map node it deepens from the lender's side)”
- → `G78` Security & collateral / Lien priority — “★ G78 Security/lien priority”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage.” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z2.1` The Private Credit Strategy Spectrum; `private-credit.z3.12` Security, Collateral & Lien Priority

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.12` How Private Lenders Make Money (zone_order)

#### `private-credit.z1.14` — Floating Rate & the Income Profile

- local ID `Z1.14` · tag `global` · home of `G69` Floating rate / Reference rate (SOFR)
- **Quick definition (DOCUMENTED):** Private credit's predominantly floating-rate structure — a spread over a base rate (SOFR) with a floor — which makes its income rise as interest rates rise.

**Explainer (DOCUMENTED):**

- The mechanic: reference rate + fixed spread, often with a base-rate floor.
- The LIBOR→SOFR transition and what changed.
- Why floating rate protects lenders (and stresses borrowers) when rates climb — the 2022–2024 rate cycle as the live case.
- The income-led, current-pay return profile this creates.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.10` Spread, Reference Rates & Floors — “Z3.10 (rates & floors)”
- → `private-credit.z1.15` Risk & Return Positioning of Private Credit — “Z1.15”
- → `private-credit.z5.6` Yield & Income Metrics — “Z5.6 (yield)”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13 (rate risk)”
- → `G70` Spread / Credit margin — “★ G70 Spread”
- → `G58` Yield — “★ G58 Yield.”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.12` How Private Lenders Make Money; `private-credit.z3.10` Spread, Reference Rates & Floors

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) (zone_order)

#### `private-credit.z1.15` — Risk & Return Positioning of Private Credit

- local ID `Z1.15` · tag `core`
- **Quick definition (DOCUMENTED):** Where private credit sits on the risk/return map — higher yield than public credit for bearing illiquidity and complexity, with historically low losses thanks to seniority.

**Explainer (DOCUMENTED):**

- The illiquidity premium and complexity premium over public credit.
- Historically low realized loss rates in senior direct lending (seniority + security + covenants + workout effort).
- The position relative to high-yield bonds, leveraged loans, and equity.
- Where the real risk hides: leverage-on-leverage, vintage/cycle timing, and spread compression.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4) — “Z1.16”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13 (risk)”
- → `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “Z5.7 (the CDLI evidence).”
- → `G58` Yield — “★ G58 Yield”
- → `G60` Credit loss rate — “★ G60 Loss rate”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.14` Floating Rate & the Income Profile; `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.14` Floating Rate & the Income Profile (zone_order)

#### `private-credit.z1.16` — The Private Credit J-curve (or the lack of one)  (deepens ★ G4)

- local ID `Z1.16` · tag `core`
- **Quick definition (DOCUMENTED):** Private credit's near-absent J-curve — because loans pay current income from day one, an LP's cash flow turns positive far faster than in PE.

**Explainer (DOCUMENTED):**

- Why the PE J-curve (★ G4) is deep and slow but the credit one is shallow and short: income arrives immediately, there's no multi-year "blind period" of fees-only.
- Current yield vs. capital appreciation as the source of return.
- How this changes LP cash-flow planning, pacing, and the appeal to income-seeking investors.
- This is one of the highest-value cross-links in the app: same J-curve node, opposite shape, told from the credit side.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.18` The J-curve *(module: Private Equity)* — “PE Z1.18 (the equity-side J-curve).”
- → `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “Z5.5 (performance)”
- → `G4` J-curve *(module: Private Equity)* — “★ G4 J-curve (*the canonical node — credit adds the "flat J-curve" contrast*)” [INFERRED type: contrast / boundary]
- → `G15` Capital call / Drawdown *(module: Private Equity)* — “★ G15 Capital call”
- → `G58` Yield — “★ G58 Yield”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z1.15` Risk & Return Positioning of Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.15` Risk & Return Positioning of Private Credit (zone_order)

#### `private-credit.z1.17` — Key Players & Roles Inside a Credit Fund

- local ID `Z1.17` · tag `core`
- **Quick definition (DOCUMENTED):** The functional teams that run a private-credit platform — origination, underwriting/credit, portfolio management, capital markets, and workout — coordinated by a credit committee.

**Explainer (DOCUMENTED):**

- Origination/coverage (sourcing), credit/underwriting (analysis and the credit memo), portfolio management (monitoring), capital markets (syndication/financing), and the workout team.
- The investment/credit committee as the decision body (the credit analogue of PE's IC).
- Why workout capability is a distinguishing competence, not an afterthought.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — “PE Z1.3 (the structural parallel)”
- → `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “Z3.3 (underwriting)” [INFERRED type: application]
- → `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance — “Z4.1 (monitoring)”
- → `private-credit.z4.5` Workouts & Out-of-Court Restructuring — “Z4.5 (workouts)”
- → `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8) — “Z5.9 (what LPs diligence).”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4) (zone_order)

#### `private-credit.z1.18` — The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7)

- local ID `Z1.18` · tag `core`
- **Quick definition (DOCUMENTED):** The manager–investor bond in credit — structurally like PE's, but reshaped by current income, lower fees, fund leverage, and a heavy insurance-capital presence.

**Explainer (DOCUMENTED):**

- The fiduciary and reporting relationship (shared with PE) but with income distributions rather than back-ended carry.
- Lower fee load, incentive fees on income, and the alignment questions fund-level leverage raises.
- SMAs and the rise of the insurer-as-anchor-LP (and even owner-of-the-manager) model.
- Transparency expectations on marks, loss rates, and leverage.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.20` The GP–LP Relationship (foundations) *(module: Private Equity)* — “PE Z1.20 (the equity-side relationship).”
- → `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “Z5.2 (fund economics)”
- → `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) — “Z5.4 (the insurance LP)”
- → `G6` GP (General Partner) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”
- → `G20` LPA (Limited Partnership Agreement) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.17` Key Players & Roles Inside a Credit Fund (zone_order)

### Zone 2 — Types of Private Credit

#### `private-credit.z2.1` — The Private Credit Strategy Spectrum

- local ID `Z2.1` · tag `core`
- **Quick definition (DOCUMENTED):** A map of credit strategies by seniority, security, and target return — from senior secured direct lending (≈8–12%) through mezzanine (≈12–18%) to distressed/opportunistic (≈15–25%+).

**Explainer (DOCUMENTED):**

- The axes: position in the capital structure · secured vs. unsecured · cash-flow vs. asset-based · sponsored vs. non-sponsored.
- How risk, return, and required skillset rise together down the stack (underwriting → structuring → restructuring).
- Where each strategy's capital comes from and who plays in it.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “Z1.13”
- → `private-credit.z1.1` What Is Private Credit? — “Z1.1. ## Branch 2A — Senior & Core Strategies”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G78` Security & collateral / Lien priority — “★ G78 Seniority”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.1` What Is Private Credit?; `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7) (zone_order); `private-credit.z1.1` What Is Private Credit? (connects_to_hint); `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) (connects_to_hint)

#### `private-credit.z2.2` — Direct Lending

- local ID `Z2.2` · tag `branch`
- **Quick definition (DOCUMENTED):** The core strategy: senior secured, first-lien, floating-rate term loans made directly to middle-market companies (mostly PE-sponsored) and held to maturity.

**Explainer (DOCUMENTED):**

- Defining characteristics: first-lien senior secured, floating rate, 5–7-year tenor, bilateral or small-club.
- The sponsored bias and the relationship/origination flywheel.
- Typical economics (spread + OID + fees + call protection) and the low historical loss rate.
- Why this is the strategy the CDLI measures and the asset class is built on.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics *(module: Private Equity)* — “PE Z2.21 (the LBOs it funds).”
- → `private-credit.z2.3` Unitranche — “Z2.3”
- → `G65` Middle market — “★ G65 Middle market”
- → `G66` Sponsored vs. non-sponsored lending — “★ G66 Sponsored lending”
- → `G69` Floating rate / Reference rate (SOFR) — “★ G69 Floating rate”
- → `G78` Security & collateral / Lien priority — “★ G78 Seniority”
- → `G59` Cliffwater Direct Lending Index (CDLI) — “★ G59 CDLI”

**Referenced by (DERIVED):** 7 node(s) — `investment-banking.z2.11` Leveraged Finance Defined; `investment-banking.z4.3` Managing the Financing; `private-credit.z1.5` The Middle Market; `private-credit.z1.6` Why Borrowers Choose Private Credit; `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `private-credit.z2.3` Unitranche; `private-credit.z3.6` Structuring the Facility

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.1` The Private Credit Strategy Spectrum (zone_order)

#### `private-credit.z2.3` — Unitranche

- local ID `Z2.3` · tag `global` · home of `G68` Unitranche
- **Quick definition (DOCUMENTED):** A single blended loan that fuses first-lien and subordinated debt into one instrument at one blended rate, frequently split first-out/last-out among lenders behind the scenes.

**Explainer (DOCUMENTED):**

- The concept: one facility, one rate, one lender relationship — replacing a senior+sub structure.
- The hidden plumbing: first-out/last-out (FOLO) tranching via an Agreement Among Lenders (AAL).
- The borrower appeal (speed, certainty, simplicity) and why it took share from both syndicated senior and mezzanine.
- Jumbo unitranche and the convergence with the BSL market at the large end.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.2` Direct Lending — “Z2.2”
- → `private-credit.z2.5` Mezzanine Debt — “Z2.5 (the mezzanine it displaced)”
- → `private-credit.z3.6` Structuring the Facility — “Z3.6 (structuring)”
- → `private-credit.z3.16` The Intercreditor Agreement — “Z3.16”
- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “Z1.7.”
- → `G79` Intercreditor agreement — “★ G79 Intercreditor (the AAL)”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z2.12` The Leveraged Debt Toolkit; `private-credit.z2.2` Direct Lending; `private-credit.z2.4` Second Lien Loans; `private-credit.z2.5` Mezzanine Debt

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.2` Direct Lending (zone_order); `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market (connects_to_hint)

#### `private-credit.z2.4` — Second Lien Loans

- local ID `Z2.4` · tag `core`
- **Quick definition (DOCUMENTED):** Junior secured debt that ranks behind a first lien on the same collateral but ahead of unsecured and equity.

**Explainer (DOCUMENTED):**

- Where it sits: secured but subordinated; higher spread than first lien.
- The intercreditor relationship with the first lien (payment vs. lien subordination, standstills).
- When a borrower uses a 1L/2L structure vs. a unitranche.
- Recovery implications of being second in line on the collateral.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.3` Unitranche — “Z2.3 (the alternative)”
- → `private-credit.z4.8` Recovery Analysis & Loss Given Default — “Z4.8 (recovery). ## Branch 2B — Junior & Subordinated”
- → `G78` Security & collateral / Lien priority — “★ G78 Lien priority”
- → `G79` Intercreditor agreement — “★ G79 Intercreditor”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z2.12` The Leveraged Debt Toolkit; `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78); `private-credit.z3.12` Security, Collateral & Lien Priority; `private-credit.z3.16` The Intercreditor Agreement

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.3` Unitranche (zone_order)

#### `private-credit.z2.5` — Mezzanine Debt

- local ID `Z2.5` · tag `branch` · also hosts `G73`
- **Quick definition (DOCUMENTED):** Subordinated debt — often unsecured — carrying a cash coupon plus PIK and sometimes warrants, sitting between senior debt and equity in both risk and return.

**Explainer (DOCUMENTED):**

- The classic structure: cash interest + PIK + an equity kicker (warrants); 12–18% blended target.
- Its role bridging the gap between senior debt and the sponsor's equity cheque.
- Why mezzanine shrank as unitranche absorbed the junior-capital role — and where it persists.
- Subordination, intercreditor terms, and downside in a restructuring.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.3` Unitranche — “Z2.3 (its replacement)”
- → `private-credit.z2.15` Opportunistic & Capital-Solutions Credit — “Z2.15”
- → `G72` Call protection / Prepayment economics — “★ G72 PIK”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G79` Intercreditor agreement — “★ G79 Intercreditor”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage. ## Branch 2C — Distressed & Special Situations *(Moyer spine)*” [INFERRED type: causal]

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z2.14` Restructuring Advisory Defined; `private-credit.z2.3` Unitranche; `private-credit.z2.11` Venture Debt; `private-credit.z2.15` Opportunistic & Capital-Solutions Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.4` Second Lien Loans (zone_order); `private-credit.z2.3` Unitranche (connects_to_hint)

#### `private-credit.z2.6` — Distressed Debt & Special Situations

- local ID `Z2.6` · tag `branch`
- **Quick definition (DOCUMENTED):** Investing in the debt of stressed or distressed companies — buying at a discount to par to earn a high return on recovery, a restructuring, or a control outcome.

**Explainer (DOCUMENTED):**

- The spectrum: stressed/performing-distressed (mispriced but paying) vs. deep distressed (default likely or underway).
- Trading distressed paper vs. originating rescue capital.
- The Moyer analytical frame: value the enterprise, find where value "breaks," and price the security accordingly.
- Why Europe and the U.S. differ (insolvency regimes) and why this is a specialist skillset.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.26` Distressed Private Equity *(module: Private Equity)* — “PE Z2.26 (*distressed PE — the equity-control cousin*).”
- → `private-credit.z2.7` Loan-to-Own / Distressed-for-Control — “Z2.7”
- → `private-credit.z2.8` The Fulcrum Security — “Z2.8”
- → `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “Z4.6 (Chapter 11)”
- → `G81` Workout / Out-of-court restructuring — “★ G81 Workout”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z2.15` Opportunistic & Capital-Solutions Credit; `private-credit.z4.5` Workouts & Out-of-Court Restructuring

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.5` Mezzanine Debt (zone_order)

#### `private-credit.z2.7` — Loan-to-Own / Distressed-for-Control

- local ID `Z2.7` · tag `core`
- **Quick definition (DOCUMENTED):** Using a distressed debt position to take equity control of a company through a restructuring, by holding the security that converts to ownership.

**Explainer (DOCUMENTED):**

- The strategy: buy the fulcrum debt, drive the restructuring, convert to controlling equity.
- Why it blurs the credit/PE line (a lender becomes an owner).
- Execution risk: the restructuring process, creditor classes, and contested control.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.26` Distressed Private Equity *(module: Private Equity)* — “PE Z2.26 (the equity outcome)”
- → `private-credit.z2.8` The Fulcrum Security — “Z2.8 (the fulcrum)”
- → `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “Z4.6 (in-court process)”
- → `G82` Non-accrual & Watch-list — “★ G82 Watch-list”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery.”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z2.6` Distressed Debt & Special Situations; `private-credit.z2.8` The Fulcrum Security; `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.6` Distressed Debt & Special Situations (zone_order)

#### `private-credit.z2.8` — The Fulcrum Security

- local ID `Z2.8` · tag `core`
- **Quick definition (DOCUMENTED):** The layer of the capital structure where enterprise value runs out — the security that absorbs losses and typically converts to equity in a restructuring.

**Explainer (DOCUMENTED):**

- How to identify it: estimate enterprise value, walk down the stack, find where value "breaks."
- Why owning the fulcrum is the key to a loan-to-own play.
- How valuation uncertainty makes fulcrum identification the central analytical bet (the core Moyer skill).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.7` Loan-to-Own / Distressed-for-Control — “Z2.7”
- → `private-credit.z4.8` Recovery Analysis & Loss Given Default — “Z4.8. ## Branch 2D — Asset-Based & Specialty”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery / LGD”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — “★ G25 Enterprise Value (*shared PE node — the valuation it rests on*)”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z2.6` Distressed Debt & Special Situations; `private-credit.z2.7` Loan-to-Own / Distressed-for-Control; `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11); `private-credit.z4.8` Recovery Analysis & Loss Given Default

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.7` Loan-to-Own / Distressed-for-Control (zone_order)

#### `private-credit.z2.9` — Specialty Finance

- local ID `Z2.9` · tag `branch`
- **Quick definition (DOCUMENTED):** Niche, often non-corporate lending against specific cash-flowing assets — equipment, receivables, royalties, consumer loans, litigation claims, trade finance, and more.

**Explainer (DOCUMENTED):**

- The breadth: equipment finance, factoring/receivables, royalty/IP finance, consumer/point-of-sale, litigation finance, trade finance.
- The common thread: lend against a defined asset or cash-flow stream, not a corporate balance sheet.
- Mostly non-sponsored, structurally complex, and the frontier of "asset-based finance" (ABF).
- (Source thin — see Part 9; the ABF boom largely post-dates the books.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.10` Asset-Based Lending (ABL) — “Z2.10 (ABL is its corporate sibling)” [INFERRED type: contrast / boundary]
- → `private-credit.z5.14` The Evolution & Future of Private Credit — “Z5.14 (the ABF frontier)”
- → `G75` Loan-to-Value (LTV) — “★ G75 LTV”
- → `G76` Borrowing base — “★ G76 Borrowing base”
- → `G78` Security & collateral / Lien priority — “★ G78 Security.”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z2.10` Asset-Based Lending (ABL); `private-credit.z2.11` Venture Debt; `private-credit.z5.14` The Evolution & Future of Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.8` The Fulcrum Security (zone_order)

#### `private-credit.z2.10` — Asset-Based Lending (ABL)

- local ID `Z2.10` · tag `branch`
- **Quick definition (DOCUMENTED):** Revolving credit secured by and sized to specific working-capital assets — receivables, inventory, equipment — via a dynamically-measured borrowing base.

**Explainer (DOCUMENTED):**

- The mechanic: a borrowing base = eligible collateral × advance rates (e.g., 85% of receivables, 50% of inventory).
- Why ABL is lower-risk/lower-yield than cash-flow lending (repayment comes from the assets).
- Monitoring via borrowing-base certificates and field exams.
- When a borrower is an ABL candidate vs. a cash-flow candidate.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.13` The Borrowing Base (ABL structuring) — “Z3.13 (ABL structuring)”
- → `private-credit.z2.9` Specialty Finance — “Z2.9”
- → `G76` Borrowing base — “★ G76 Borrowing base”
- → `G75` Loan-to-Value (LTV) — “★ G75 LTV”
- → `G78` Security & collateral / Lien priority — “★ G78 Security. ## Branch 2E — Sector & Specialist Credit”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z2.9` Specialty Finance; `private-credit.z3.13` The Borrowing Base (ABL structuring); `private-credit.z3.14` Loan-to-Value & Asset Coverage in Structuring

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.9` Specialty Finance (zone_order)

#### `private-credit.z2.11` — Venture Debt

- local ID `Z2.11` · tag `branch`
- **Quick definition (DOCUMENTED):** Debt extended to venture-backed, often pre-profit start-ups — typically alongside equity, with warrants — to extend runway without further dilution.

**Explainer (DOCUMENTED):**

- The model: lend against the backing of strong VC investors and growth, not current cash flow.
- Warrants and the equity kicker; runway extension between equity rounds.
- The risk profile (binary, sponsor-of-record-dependent) and why it's a distinct discipline.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.2` Venture Capital Defined *(module: Private Equity)* — “PE Z2.2 / Z2.5 (*the VC equity it complements*)”
- → `private-credit.z2.5` Mezzanine Debt — “PE Z2.2 / Z2.5 (*the VC equity it complements*)”
- → `private-credit.z2.9` Specialty Finance — “Z2.9.”
- → `G72` Call protection / Prepayment economics — “★ G72 PIK”
- → `G40` Cap table *(module: Private Equity)* — “★ G40 Cap table (shared)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.10` Asset-Based Lending (ABL) (zone_order); `private-credit.z2.5` Mezzanine Debt (connects_to_hint); `private-credit.z2.9` Specialty Finance (connects_to_hint)

#### `private-credit.z2.12` — Real Estate Debt / CRE Lending

- local ID `Z2.12` · tag `branch`
- **Quick definition (DOCUMENTED):** Property-secured lending across the capital stack — senior mortgages, mezzanine, bridge, and construction loans — sized on loan-to-value.

**Explainer (DOCUMENTED):**

- The property capital stack: senior mortgage → mezz → preferred → equity.
- Bridge, transitional, and construction lending; LTV as the master risk gauge.
- How the cycle, rates, and asset type drive credit risk.
- (Needs a dedicated real-estate-credit source — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.27` Real Assets PE *(module: Private Equity)* — “PE Z2.27 (*real assets — the equity side*)”
- → `private-credit.z2.13` Infrastructure Debt — “Z2.13.”
- → `G75` Loan-to-Value (LTV) — “★ G75 LTV”
- → `G78` Security & collateral / Lien priority — “★ G78 Security”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z2.13` Infrastructure Debt; `private-credit.z3.14` Loan-to-Value & Asset Coverage in Structuring

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.11` Venture Debt (zone_order)

#### `private-credit.z2.13` — Infrastructure Debt

- local ID `Z2.13` · tag `branch`
- **Quick definition (DOCUMENTED):** Long-dated lending to infrastructure and project-finance assets, prized for stable, often investment-grade-like, yield.

**Explainer (DOCUMENTED):**

- Project-finance structures and long tenors; greenfield vs. brownfield vs. operating risk.
- The yield/duration appeal to insurers and long-horizon LPs.
- How the return and risk profile differs from corporate direct lending.
- (Needs a dedicated infrastructure-finance source — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.27` Real Assets PE *(module: Private Equity)* — “PE Z2.27 (real assets)”
- → `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) — “Z5.4 (insurance capital)”
- → `private-credit.z2.12` Real Estate Debt / CRE Lending — “Z2.12”
- → `G69` Floating rate / Reference rate (SOFR) — “★ G69 Floating vs. fixed” [INFERRED type: contrast / boundary]
- → `sector-energy.z2.2` Midstream: The Toll Road & the MLP *(module: Energy (Sector))* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z2.12` Real Estate Debt / CRE Lending; `sector-energy.z2.2` Midstream: The Toll Road & the MLP; `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.12` Real Estate Debt / CRE Lending (zone_order)

#### `private-credit.z2.14` — NAV Lending & Fund Finance

- local ID `Z2.14` · tag `branch`
- **Quick definition (DOCUMENTED):** Lending against the assets or uncalled commitments of investment funds themselves — subscription (capital-call) lines, NAV facilities, and GP financings.

**Explainer (DOCUMENTED):**

- Subscription lines (secured on LP commitments) vs. NAV facilities (secured on portfolio value) vs. GP/management-company loans.
- Why this market exploded — and how subscription lines flatter reported IRRs by deferring capital calls.
- The risk debate (leverage on leverage at the fund level).
- This node directly fills PE-map gap #10 (fund finance / NAV lending).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing *(module: Private Equity)* — “PE Z5.7 (LP pacing).”
- → `G15` Capital call / Drawdown *(module: Private Equity)* — “★ G15 Capital call (*the commitments it lends against*)”
- → `G4` J-curve *(module: Private Equity)* — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)” [INFERRED type: mathematical]
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)” [INFERRED type: mathematical]
- → `G67` Fund leverage & asset coverage — “★ G67 Fund leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z5.3` Fund-Level Leverage & Financing Lines

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.13` Infrastructure Debt (zone_order)

#### `private-credit.z2.15` — Opportunistic & Capital-Solutions Credit

- local ID `Z2.15` · tag `branch`
- **Quick definition (DOCUMENTED):** Flexible, all-weather mandates that provide bespoke capital — rescue financing, structured equity, preferred, and hybrid solutions — across the cycle.

**Explainer (DOCUMENTED):**

- Capital-solutions / "rescue" financing for companies shut out of normal markets.
- Hybrid instruments (structured preferred, PIK toggles, warrants) blending debt and equity features.
- Why these mandates flex toward distress in downturns and growth-financing in upturns.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.6` Distressed Debt & Special Situations — “Z2.6 (distressed overlap)”
- → `private-credit.z2.5` Mezzanine Debt — “Z2.5.”
- → `G72` Call protection / Prepayment economics — “★ G72 PIK”
- → `G81` Workout / Out-of-court restructuring — “★ G81 Workout”
- → `G37` Preferred equity *(module: Private Equity)* — “★ G37 Preferred equity (shared)”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z2.5` Mezzanine Debt

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.14` NAV Lending & Fund Finance (zone_order); `private-credit.z2.5` Mezzanine Debt (connects_to_hint); `private-credit.z2.6` Distressed Debt & Special Situations (connects_to_hint)

#### `private-credit.z2.16` — Structured Credit & CLOs (as a strategy)

- local ID `Z2.16` · tag `branch`
- **Quick definition (DOCUMENTED):** Investing in — or issuing — collateralized loan obligations and other structured credit, including the equity and mezzanine tranches, and using CLOs to finance a loan book.

**Explainer (DOCUMENTED):**

- CLO mechanics in brief: a pool of loans tranched into rated debt and an equity residual.
- Investing across the tranches (CLO equity/mezz) vs. issuing a CLO to finance direct lending.
- How structured credit connects private origination to the public/BSL plumbing.
- (Light coverage — a dedicated structured-credit source is flagged in Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “Z1.7 (the BSL world)”
- → `private-credit.z5.3` Fund-Level Leverage & Financing Lines — “Z5.3 (CLO as fund financing)” [INFERRED type: mechanism]
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G77` Internal credit rating / Risk rating — “★ G77 Credit ratings.”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin; `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.15` Opportunistic & Capital-Solutions Credit (zone_order); `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market (connects_to_hint)

### Zone 3 — Originating & Structuring Deals

#### `private-credit.z3.1` — The Credit Origination Funnel & Value Chain

- local ID `Z3.1` · tag `core`
- **Quick definition (DOCUMENTED):** The funnel narrowing many sourced lending opportunities down to the few loans actually closed — and the end-to-end value chain of a private-credit transaction.

**Explainer (DOCUMENTED):**

- The stages: source → screen → indicative term sheet → credit committee → diligence → documentation → close → fund.
- Sponsored vs. direct channels feeding the top of the funnel.
- Conversion economics and why origination volume and selectivity both matter.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.1` The PE Deal Funnel & Value Chain *(module: Private Equity)* — “PE Z3.1 (*the equity-side funnel*).”
- → `private-credit.z3.2` Deal Sourcing & Origination Channels — “Z3.2”
- → `G28` Due diligence *(module: Private Equity)* — “★ G28 Due diligence”
- → `G66` Sponsored vs. non-sponsored lending — “★ G66 Sponsored lending”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z3.2` Deal Sourcing & Origination Channels

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z2.16` Structured Credit & CLOs (as a strategy) (zone_order)

#### `private-credit.z3.2` — Deal Sourcing & Origination Channels

- local ID `Z3.2` · tag `process`
- **Quick definition (DOCUMENTED):** How private lenders originate loans — through sponsor coverage, agented/club deals, proprietary direct relationships, and incumbency in existing portfolios.

**Explainer (DOCUMENTED):**

- Channels: sponsor coverage (the dominant one), agented/club deals, proprietary/direct, and add-ons to existing borrowers (incumbency).
- Why relationships and scale are the real origination edge.
- Sourcing differences between sponsored and non-sponsored markets.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow *(module: Private Equity)* — “PE Z3.2 (the sponsor's own sourcing)”
- → `private-credit.z3.1` The Credit Origination Funnel & Value Chain — “Z3.1”
- → `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “Z3.3 (what comes next)”
- → `private-credit.z1.6` Why Borrowers Choose Private Credit — “Z1.6.”
- → `G66` Sponsored vs. non-sponsored lending — “★ G66 Sponsored lending”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z1.5` The Middle Market; `private-credit.z1.6` Why Borrowers Choose Private Credit; `private-credit.z1.11` Sponsored vs. Non-Sponsored Lending; `private-credit.z3.1` The Credit Origination Funnel & Value Chain

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.1` The Credit Origination Funnel & Value Chain (zone_order); `private-credit.z1.6` Why Borrowers Choose Private Credit (connects_to_hint)

#### `private-credit.z3.3` — Credit Due Diligence & Underwriting  (deepens ★ G28)

- local ID `Z3.3` · tag `process`
- **Quick definition (DOCUMENTED):** The lender's systematic investigation of a borrower — focused on ability to repay and downside recovery rather than upside — culminating in a credit memo and committee decision.

**Explainer (DOCUMENTED):**

- The domains: business/market, financial (quality of earnings), legal, and sponsor diligence.
- The lender's distinct lens vs. PE's: can they service and repay the debt, and what do we recover if not?
- The credit memo, the downside/recovery case, and the role of third-party advisors.
- How diligence findings drive structure, covenants, and pricing.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.4` Due Diligence *(module: Private Equity)* — “Z3.4” [note attribution ambiguous]
- → `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “Z3.4”
- → `G28` Due diligence *(module: Private Equity)* — “★ G28 Due diligence (*shared node — credit-underwriting nuance added here*)” [INFERRED type: application]
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z1.11` Sponsored vs. Non-Sponsored Lending; `private-credit.z1.17` Key Players & Roles Inside a Credit Fund; `private-credit.z3.2` Deal Sourcing & Origination Channels

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.2` Deal Sourcing & Origination Channels (zone_order)

#### `private-credit.z3.4` — Credit Analysis: Cash Flow, Leverage & Coverage

- local ID `Z3.4` · tag `core`
- **Quick definition (DOCUMENTED):** The analytical core of underwriting — testing whether a borrower can pay interest, repay principal, and what a lender recovers if it can't.

**Explainer (DOCUMENTED):**

- The three questions: interest serviceability (coverage), principal repayment (deleveraging / free cash flow), and downside (recovery).
- Key metrics: Debt/EBITDA, FCCR, DSCR, and free-cash-flow conversion.
- Building the base, downside, and recovery cases.
- Leverage seen as the lender's risk gauge, not the sponsor's return amplifier.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “Z3.5”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (*shared node — the credit-metric lens*)” [INFERRED type: causal]
- → `G74` Coverage ratios — “★ G74 Coverage ratios” [INFERRED type: mathematical]
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery.”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) (zone_order)

#### `private-credit.z3.5` — EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24)

- local ID `Z3.5` · tag `core`
- **Quick definition (DOCUMENTED):** The contested practice of "adjusting" a borrower's EBITDA upward — through add-backs and pro-forma synergies — which directly inflates how much debt a deal can carry.

**Explainer (DOCUMENTED):**

- Why EBITDA is the denominator of every leverage and coverage test, so its definition is a battleground.
- Add-back types: run-rate, pro-forma, synergy, "one-time" costs — and the erosion of standards in hot markets.
- How aggressive add-backs understate true leverage and overstate covenant headroom.
- The lender's discipline: haircutting management's adjusted EBITDA.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “Z3.11”
- → `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage — “Z3.18 (doc leverage)” [INFERRED type: causal]
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA (*shared node — the add-back controversy is the credit nuance*)”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage.” [INFERRED type: causal]

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z3.11` Due Diligence & the Data Room; `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage; `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage (zone_order)

#### `private-credit.z3.6` — Structuring the Facility

- local ID `Z3.6` · tag `process`
- **Quick definition (DOCUMENTED):** Assembling the loan itself — facility types, tranching, amortization, tenor, and the leverage decision — to balance return against risk.

**Explainer (DOCUMENTED):**

- Facility types: Term Loan A/B, revolving credit, delayed-draw term loans, accordion/incremental.
- Tranching (1L/2L vs. unitranche), amortization profiles, and tenor.
- Setting leverage and the size of the equity cushion required beneath.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.7` Loan Pricing & Economics — “Z3.7 (pricing it)”
- → `private-credit.z2.2` Direct Lending — “Z2.2.”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G68` Unitranche — “★ G68 Unitranche”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z2.3` Unitranche

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) (zone_order); `private-credit.z2.2` Direct Lending (connects_to_hint)

#### `private-credit.z3.7` — Loan Pricing & Economics

- local ID `Z3.7` · tag `core`
- **Quick definition (DOCUMENTED):** How a loan's all-in return is built — spread over the reference rate, plus OID, upfront fees, and call protection — and the yield/IRR math that results.

**Explainer (DOCUMENTED):**

- The components: spread (G70), base rate + floor (G69), OID (G71), arrangement/upfront fees, and call protection (G72).
- Translating those into cash yield, yield-to-maturity, and yield-to-3-year.
- How competition compresses spreads and erodes OID and call protection.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z5.6` Yield & Income Metrics — “Z5.6.”
- → `G58` Yield — “★ G58 Yield”
- → `G70` Spread / Credit margin — “★ G70 Spread”
- → `G71` Original Issue Discount (OID) — “★ G71 OID”
- → `G72` Call protection / Prepayment economics — “★ G72 Call protection”
- → `G69` Floating rate / Reference rate (SOFR) — “★ G69 Floating rate”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z3.6` Structuring the Facility; `private-credit.z3.8` Original Issue Discount (OID); `private-credit.z3.9` Call Protection & Prepayment Economics; `private-credit.z3.10` Spread, Reference Rates & Floors

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.6` Structuring the Facility (zone_order)

#### `private-credit.z3.8` — Original Issue Discount (OID)

- local ID `Z3.8` · tag `global` · home of `G71` Original Issue Discount (OID)
- **Quick definition (DOCUMENTED):** Funding a loan below par (e.g., at 98) so the lender earns the difference to par as additional yield on top of the coupon.

**Explainer (DOCUMENTED):**

- The mechanic and how OID converts into incremental yield over the loan's life.
- Why lenders use it (yield enhancement, downside buffer) and borrowers accept it.
- How OID widens or compresses with market conditions.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.7` Loan Pricing & Economics — “Z3.7”
- → `private-credit.z1.12` How Private Lenders Make Money — “Z1.12.”
- → `G58` Yield — “★ G58 Yield”
- → `G70` Spread / Credit margin — “★ G70 Spread”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.7` Loan Pricing & Economics (zone_order); `private-credit.z1.12` How Private Lenders Make Money (connects_to_hint)

#### `private-credit.z3.9` — Call Protection & Prepayment Economics

- local ID `Z3.9` · tag `global` · home of `G72` Call protection / Prepayment economics
- **Quick definition (DOCUMENTED):** Terms that protect a lender's expected yield if a borrower repays early — non-call periods, make-wholes, soft-call (101), and prepayment fees.

**Explainer (DOCUMENTED):**

- The toolkit: hard non-call periods, make-whole premiums, soft-call step-downs (e.g., 101 in year one), and prepayment penalties.
- Why early repayment is the lender's enemy (loans rarely run to maturity — hence yield-to-3-year).
- How call protection erodes in competitive markets.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.7` Loan Pricing & Economics — “Z3.7”
- → `private-credit.z5.6` Yield & Income Metrics — “Z5.6 (yield-to-3-year)”
- → `private-credit.z1.12` How Private Lenders Make Money — “Z1.12.”
- → `G58` Yield — “★ G58 Yield”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.8` Original Issue Discount (OID) (zone_order); `private-credit.z1.12` How Private Lenders Make Money (connects_to_hint); `private-credit.z3.7` Loan Pricing & Economics (connects_to_hint)

#### `private-credit.z3.10` — Spread, Reference Rates & Floors

- local ID `Z3.10` · tag `global` · home of `G70` Spread / Credit margin
- **Quick definition (DOCUMENTED):** The pricing engine of a floating-rate loan — a credit spread set over a base rate (SOFR), usually with a floor that protects income when rates fall.

**Explainer (DOCUMENTED):**

- The build: reference rate + credit spread; the role and level of base-rate floors.
- The LIBOR→SOFR transition and its mechanics.
- What drives the spread (credit quality, leverage, seniority, market supply/demand).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.14` Floating Rate & the Income Profile — “Z1.14”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13 (rate risk)”
- → `private-credit.z3.7` Loan Pricing & Economics — “Z3.7.”
- → `G69` Floating rate / Reference rate (SOFR) — “★ G69 Floating rate”
- → `G58` Yield — “★ G58 Yield”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z1.14` Floating Rate & the Income Profile

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.9` Call Protection & Prepayment Economics (zone_order); `private-credit.z1.14` Floating Rate & the Income Profile (connects_to_hint); `private-credit.z3.7` Loan Pricing & Economics (connects_to_hint)

#### `private-credit.z3.11` — Financial Covenants  (deepens ★ G34)

- local ID `Z3.11` · tag `core` · also hosts `G74`
- **Quick definition (DOCUMENTED):** The contractual financial tests — leverage, coverage, FCCR, capex limits — that act as the lender's early-warning and control system, distinguishing covenanted private loans from cov-lite syndicated debt.

**Explainer (DOCUMENTED):**

- Maintenance covenants (tested every period) vs. incurrence covenants (tested only on actions).
- Setting covenant levels and headroom/cushion against the base case.
- The cov-lite debate: private credit's tighter-covenant advantage vs. the erosion of that edge in large deals.
- How a covenant breach hands the lender a seat at the table early.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34) — “Z4.2 (compliance)”
- → `private-credit.z3.15` The Credit / Facility Agreement — “Z3.15.”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant (*shared node — financial-covenant detail and the cov-lite debate are the credit nuance*)”
- → `G74` Coverage ratios — “★ G74 Coverage ratios” [INFERRED type: mathematical]
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24); `private-credit.z3.15` The Credit / Facility Agreement

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.10` Spread, Reference Rates & Floors (zone_order)

#### `private-credit.z3.12` — Security, Collateral & Lien Priority

- local ID `Z3.12` · tag `global` · home of `G78` Security & collateral / Lien priority
- **Quick definition (DOCUMENTED):** The package of assets pledged to a lender and the rank of its claim — first lien, second lien, or unsecured — which determines who gets paid first if the borrower fails.

**Explainer (DOCUMENTED):**

- The security package: all-asset pledges, guarantees from group companies, and perfection.
- Lien ranking (first vs. second vs. unsecured) and structural subordination.
- Why security and seniority are the foundation of recovery.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “Z1.13”
- → `private-credit.z4.8` Recovery Analysis & Loss Given Default — “Z4.8 (recovery)”
- → `private-credit.z2.4` Second Lien Loans — “Z2.4.”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G79` Intercreditor agreement — “★ G79 Intercreditor”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.11` Financial Covenants  (deepens ★ G34) (zone_order); `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) (connects_to_hint); `private-credit.z2.4` Second Lien Loans (connects_to_hint)

#### `private-credit.z3.13` — The Borrowing Base (ABL structuring)

- local ID `Z3.13` · tag `global` · home of `G76` Borrowing base
- **Quick definition (DOCUMENTED):** The dynamically-sized pool of eligible collateral against which an asset-based revolver may draw, set by advance rates on each asset class.

**Explainer (DOCUMENTED):**

- Eligible collateral and advance rates (e.g., 85% of eligible receivables, 50% of inventory).
- The borrowing-base certificate and how availability flexes with the assets.
- Reserves, ineligibles, and field exams.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.10` Asset-Based Lending (ABL) — “Z2.10 (ABL)”
- → `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance — “Z4.1 (monitoring).”
- → `G75` Loan-to-Value (LTV) — “★ G75 LTV”
- → `G78` Security & collateral / Lien priority — “★ G78 Security”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z2.10` Asset-Based Lending (ABL); `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.12` Security, Collateral & Lien Priority (zone_order); `private-credit.z2.10` Asset-Based Lending (ABL) (connects_to_hint)

#### `private-credit.z3.14` — Loan-to-Value & Asset Coverage in Structuring

- local ID `Z3.14` · tag `global` · home of `G75` Loan-to-Value (LTV)
- **Quick definition (DOCUMENTED):** Sizing a loan as a percentage of an underlying asset's value — the master risk lever for asset-based and real-estate credit, where the asset is the source of repayment.

**Explainer (DOCUMENTED):**

- LTV mechanics and the equity cushion it implies.
- How LTV (asset value) differs from leverage (cash flow) as a sizing tool.
- LTV in real estate, infrastructure, and asset-based deals.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.12` Real Estate Debt / CRE Lending — “Z2.12 (RE debt)”
- → `private-credit.z2.10` Asset-Based Lending (ABL) — “Z2.10 (ABL)”
- → `G76` Borrowing base — “★ G76 Borrowing base”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (the cash-flow alternative).” [INFERRED type: causal]

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.13` The Borrowing Base (ABL structuring) (zone_order); `private-credit.z2.10` Asset-Based Lending (ABL) (connects_to_hint); `private-credit.z2.12` Real Estate Debt / CRE Lending (connects_to_hint)

#### `private-credit.z3.15` — The Credit / Facility Agreement

- local ID `Z3.15` · tag `global` · home of `G80` Credit / facility agreement
- **Quick definition (DOCUMENTED):** The master loan contract — private credit's analogue of the SPA — setting drawdown terms, covenants, representations, and the events of default.

**Explainer (DOCUMENTED):**

- Structure: conditions precedent, representations, affirmative/negative/financial covenants, baskets, and events of default.
- How diligence findings and structuring decisions become contractual terms.
- Negotiation flashpoints: EBITDA definitions, baskets, MFN, and portability.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.18` Buyout Debt Documentation & Covenants *(module: Private Equity)* — “PE Z3.18 (*the buyout debt-doc node it parallels*).”
- → `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “Z3.11”
- → `private-credit.z3.16` The Intercreditor Agreement — “Z3.16”
- → `private-credit.z4.4` Default & Events of Default — “Z4.4 (events of default)”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z3.11` Financial Covenants  (deepens ★ G34); `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.14` Loan-to-Value & Asset Coverage in Structuring (zone_order); `private-credit.z3.11` Financial Covenants  (deepens ★ G34) (connects_to_hint)

#### `private-credit.z3.16` — The Intercreditor Agreement

- local ID `Z3.16` · tag `global` · home of `G79` Intercreditor agreement
- **Quick definition (DOCUMENTED):** The contract that ranks different lenders against one another — payment and lien subordination, standstills, and the Agreement Among Lenders that internally splits a unitranche.

**Explainer (DOCUMENTED):**

- Ranking first vs. second lien; payment vs. lien subordination; standstill periods.
- The Agreement Among Lenders (AAL) and first-out/last-out mechanics inside a unitranche.
- Why intercreditor terms decide outcomes in a restructuring.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.4` Second Lien Loans — “Z2.4 (second lien)”
- → `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management — “Z4.7 (LME exploits these).”
- → `G68` Unitranche — “★ G68 Unitranche”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G78` Security & collateral / Lien priority — “★ G78 Security”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z2.3` Unitranche; `private-credit.z3.15` The Credit / Facility Agreement

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.15` The Credit / Facility Agreement (zone_order); `private-credit.z2.4` Second Lien Loans (connects_to_hint)

#### `private-credit.z3.17` — Internal Credit Rating & Risk Assessment

- local ID `Z3.17` · tag `global` · home of `G77` Internal credit rating / Risk rating
- **Quick definition (DOCUMENTED):** A lender's own scorecard grading each loan's risk — the engine behind pricing, reserves, watch-lists, and (mapped to agency scales) BDC and insurance reporting.

**Explainer (DOCUMENTED):**

- Internal scorecards and rating scales; the inputs (leverage, coverage, sector, sponsor).
- Estimating probability of default and loss-given-default per credit.
- Private ratings from agencies for BDC/insurance capital; mapping internal to external scales.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.3` Risk-Rating Migration & the Watch-List — “Z4.3 (rating migration)”
- → `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets — “Z4.11 (valuation)”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13 (risk).”
- → `G62` Default rate / Probability of Default (PD) — “★ G62 Default/PD”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery/LGD”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.16` The Intercreditor Agreement (zone_order)

#### `private-credit.z3.18` — Sponsor Dynamics & Documentation Leverage

- local ID `Z3.18` · tag `core`
- **Quick definition (DOCUMENTED):** How a borrower's PE sponsor — and competition among lenders — shapes loan terms, pushing toward looser documentation in hot markets.

**Explainer (DOCUMENTED):**

- Sponsor-driven doc trends: generous EBITDA definitions, large baskets, portability, MFN sunsets.
- The negotiation balance of power and how it shifts with the cycle.
- The erosion of lender protections in competitive, capital-flooded markets.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — “PE Z1.3 (the sponsor is a PE GP).”
- → `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “Z3.5 (EBITDA add-backs)”
- → `private-credit.z3.15` The Credit / Facility Agreement — “Z3.15”
- → `G66` Sponsored vs. non-sponsored lending — “★ G66 Sponsored lending”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z1.11` Sponsored vs. Non-Sponsored Lending; `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24); `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.17` Internal Credit Rating & Risk Assessment (zone_order); `private-credit.z3.15` The Credit / Facility Agreement (connects_to_hint); `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) (connects_to_hint)

### Zone 4 — Portfolio Management, Monitoring, Workouts & Recovery

#### `private-credit.z4.1` — Portfolio Monitoring & Credit Surveillance

- local ID `Z4.1` · tag `core`
- **Quick definition (DOCUMENTED):** The ongoing work of tracking a loan after funding — financial reporting, covenant testing, KPI triggers, and the relationship with the borrower and its sponsor.

**Explainer (DOCUMENTED):**

- The reporting cadence (monthly/quarterly financials, compliance certificates).
- Tracking covenants, KPIs, and early-warning triggers.
- The information edge of a private, relationship lender vs. a public bondholder.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34) — “Z4.2”
- → `private-credit.z4.3` Risk-Rating Migration & the Watch-List — “Z4.3”
- → `private-credit.z3.13` The Borrowing Base (ABL structuring) — “Z3.13 (borrowing-base monitoring).”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”
- → `G77` Internal credit rating / Risk rating — “★ G77 Internal rating”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z1.17` Key Players & Roles Inside a Credit Fund; `private-credit.z3.13` The Borrowing Base (ABL structuring); `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage (zone_order); `private-credit.z3.13` The Borrowing Base (ABL structuring) (connects_to_hint)

#### `private-credit.z4.2` — Covenant Compliance, Headroom & Amendments  (deepens ★ G34)

- local ID `Z4.2` · tag `core`
- **Quick definition (DOCUMENTED):** Testing a borrower against its covenants, tracking headroom, and managing the requests for waivers and amendments that breaches trigger.

**Explainer (DOCUMENTED):**

- Covenant testing and the difference between a technical (covenant) and a payment breach.
- Amendment and waiver requests; amend-and-extend; the fees lenders charge for consent.
- How shrinking headroom is an early-warning signal, not just a paperwork event.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance — “Z4.1”
- → `private-credit.z4.4` Default & Events of Default — “Z4.4 (when amendments fail)”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”
- → `G80` Credit / facility agreement — “★ G80 Credit agreement”
- → `G73` PIK (Payment-in-Kind) — “★ G73 PIK (amendments often add it).”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z3.11` Financial Covenants  (deepens ★ G34); `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance (zone_order)

#### `private-credit.z4.3` — Risk-Rating Migration & the Watch-List

- local ID `Z4.3` · tag `global` · home of `G82` Non-accrual & Watch-list
- **Quick definition (DOCUMENTED):** The downgrade machinery for deteriorating credits — moving a loan to a watch-list, escalating monitoring, and ultimately stopping income recognition.

**Explainer (DOCUMENTED):**

- Internal rating downgrades and the watch-list process.
- Early-warning indicators (covenant erosion, liquidity stress, missed plan).
- The non-accrual decision and its income/NAV impact (links to Z4.12).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.4` Default & Events of Default — “Z4.4”
- → `private-credit.z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73) — “Z4.12 (non-accrual)”
- → `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets — “Z4.11 (valuation).”
- → `G77` Internal credit rating / Risk rating — “★ G77 Internal rating”
- → `G62` Default rate / Probability of Default (PD) — “★ G62 Default/PD”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z3.17` Internal Credit Rating & Risk Assessment; `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance; `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets; `private-credit.z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34) (zone_order)

#### `private-credit.z4.4` — Default & Events of Default

- local ID `Z4.4` · tag `core`
- **Quick definition (DOCUMENTED):** The triggers that put a loan formally in default — missed payments, covenant breaches, cross-defaults — and the decision tree that follows.

**Explainer (DOCUMENTED):**

- Payment default vs. covenant default vs. cross-default; acceleration rights.
- The lender's options at default: waive, amend, forbear, restructure, or enforce.
- How the decision depends on recovery prospects and the borrower's viability.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.5` Workouts & Out-of-Court Restructuring — “Z4.5 (workout)”
- → `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “Z4.6 (in-court)”
- → `G80` Credit / facility agreement — “★ G80 Credit agreement”
- → `G34` Covenant *(module: Private Equity)* — “★ G34 Covenant”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery.”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z3.15` The Credit / Facility Agreement; `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34); `private-credit.z4.3` Risk-Rating Migration & the Watch-List; `private-credit.z4.9` Default Rates & Probability of Default

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.3` Risk-Rating Migration & the Watch-List (zone_order)

#### `private-credit.z4.5` — Workouts & Out-of-Court Restructuring

- local ID `Z4.5` · tag `global` · home of `G81` Workout / Out-of-court restructuring
- **Quick definition (DOCUMENTED):** The negotiated repair of a troubled loan outside bankruptcy — forbearance, amend-and-extend, new money, or a debt-for-equity swap.

**Explainer (DOCUMENTED):**

- The workout process and the goals (preserve value, avoid costly bankruptcy).
- Tools: forbearance, maturity extensions, covenant resets, rescue/new-money financing, debt-for-equity.
- The "amend-extend-and-pretend" critique and when forbearance just defers a loss.
- Why workout capability is a core competitive edge for a lender (Z1.17).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.26` Distressed Private Equity *(module: Private Equity)* — “PE Z2.26 (distressed PE).”
- → `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “Z4.6 (the in-court alternative)”
- → `private-credit.z2.6` Distressed Debt & Special Situations — “Z2.6 (distressed)”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”
- → `G82` Non-accrual & Watch-list — “★ G82 Watch-list”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z1.17` Key Players & Roles Inside a Credit Fund; `private-credit.z4.4` Default & Events of Default; `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11); `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.4` Default & Events of Default (zone_order); `private-credit.z2.6` Distressed Debt & Special Situations (connects_to_hint)

#### `private-credit.z4.6` — In-Court Restructuring & Bankruptcy (Chapter 11)

- local ID `Z4.6` · tag `process`
- **Quick definition (DOCUMENTED):** The formal court-supervised restructuring of a defaulted company — DIP financing, asset sales, and a plan of reorganization that re-cuts the capital structure.

**Explainer (DOCUMENTED):**

- The Chapter 11 frame (U.S.): the automatic stay, DIP financing, the 363 sale, the plan of reorganization.
- Cramdown, the absolute priority rule, and creditor-class voting.
- How the fulcrum security (Z2.8) converts to equity through the plan.
- (The Moyer spine; note insolvency regimes differ by country.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.8` The Fulcrum Security — “Z2.8 (fulcrum)”
- → `private-credit.z4.5` Workouts & Out-of-Court Restructuring — “Z4.5”
- → `private-credit.z2.7` Loan-to-Own / Distressed-for-Control — “Z2.7 (loan-to-own).”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — “★ G25 Enterprise Value (the valuation fight)”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z2.6` Distressed Debt & Special Situations; `private-credit.z2.7` Loan-to-Own / Distressed-for-Control; `private-credit.z4.4` Default & Events of Default; `private-credit.z4.5` Workouts & Out-of-Court Restructuring

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.5` Workouts & Out-of-Court Restructuring (zone_order); `private-credit.z2.7` Loan-to-Own / Distressed-for-Control (connects_to_hint); `private-credit.z2.8` The Fulcrum Security (connects_to_hint)

#### `private-credit.z4.7` — The Modern Restructuring Toolkit & Liability Management

- local ID `Z4.7` · tag `core`
- **Quick definition (DOCUMENTED):** The aggressive, post-2020 playbook of liability-management exercises (LMEs) — uptier/priming exchanges and drop-down financings — that pit creditors against each other.

**Explainer (DOCUMENTED):**

- Uptier (priming) transactions and non-pro-rata drop-down financings.
- "Creditor-on-creditor violence" and how loose documentation (Z3.18) enables it.
- Landmark precedents (e.g., J.Crew, Serta, TriMark, Envision) and the doc-protection arms race.
- (Major recency gap: Moyer (2005) predates the entire LME era — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage — “Z3.18 (doc leverage)” [INFERRED type: causal]
- → `private-credit.z4.5` Workouts & Out-of-Court Restructuring — “Z4.5”
- → `private-credit.z4.8` Recovery Analysis & Loss Given Default — “Z4.8.”
- → `G79` Intercreditor agreement — “★ G79 Intercreditor (what LMEs exploit)”
- → `G80` Credit / facility agreement — “★ G80 Credit agreement”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z2.14` Restructuring Advisory Defined; `investment-banking.z4.6` When Deals Break or Restructure; `private-credit.z3.16` The Intercreditor Agreement

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) (zone_order); `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage (connects_to_hint); `private-credit.z4.5` Workouts & Out-of-Court Restructuring (connects_to_hint)

#### `private-credit.z4.8` — Recovery Analysis & Loss Given Default

- local ID `Z4.8` · tag `global` · home of `G61` Recovery rate / Loss Given Default (LGD)
- **Quick definition (DOCUMENTED):** Estimating how many cents on the dollar a lender recovers in a default — driven by seniority, security, and enterprise value.

**Explainer (DOCUMENTED):**

- The enterprise-valuation approach to recovery; walking value down the capital stack to the fulcrum.
- Recovery by seniority and security (first lien vs. second lien vs. unsecured).
- Historical recovery rates by instrument and why senior secured fares best.
- LGD = 1 − recovery, and how it feeds loss-rate math.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z2.8` The Fulcrum Security — “Z2.8 (fulcrum)”
- → `G62` Default rate / Probability of Default (PD) — “★ G62 Default/PD”
- → `G60` Credit loss rate — “★ G60 Loss rate”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★ G33 Debt stack”
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — “★ G25 Enterprise Value.”

**Referenced by (DERIVED):** 6 node(s) — `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit; `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78); `private-credit.z2.4` Second Lien Loans; `private-credit.z2.8` The Fulcrum Security; `private-credit.z3.12` Security, Collateral & Lien Priority; `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.7` The Modern Restructuring Toolkit & Liability Management (zone_order); `private-credit.z2.8` The Fulcrum Security (connects_to_hint)

#### `private-credit.z4.9` — Default Rates & Probability of Default

- local ID `Z4.9` · tag `global` · home of `G62` Default rate / Probability of Default (PD)
- **Quick definition (DOCUMENTED):** The frequency with which borrowers breach or fail to pay over a period — and crucially, why a high default rate need not mean high losses.

**Explainer (DOCUMENTED):**

- Measuring default rates; sponsored vs. non-sponsored and by vintage/sector.
- Probability of default in internal ratings and pricing.
- The default-vs-loss distinction: a default with strong recovery (G61) costs little.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.4` Default & Events of Default — “Z4.4”
- → `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “Z5.7 (the historical record).”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”
- → `G60` Credit loss rate — “★ G60 Loss rate”
- → `G77` Internal credit rating / Risk rating — “★ G77 Internal rating”

**Referenced by (DERIVED):** 1 node(s) — `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.8` Recovery Analysis & Loss Given Default (zone_order); `private-credit.z4.4` Default & Events of Default (connects_to_hint)

#### `private-credit.z4.10` — Credit Loss Rates & Loss Experience

- local ID `Z4.10` · tag `global` · home of `G60` Credit loss rate
- **Quick definition (DOCUMENTED):** The annualized losses on a loan portfolio — default rate × loss-given-default — the figure that turns gross yield into the net return LPs actually earn.

**Explainer (DOCUMENTED):**

- The arithmetic: loss rate = PD × LGD; gross yield − loss rate − fees = net return.
- The historically low loss experience of senior direct lending across cycles.
- Realized vs. unrealized losses and why marks lag reality.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “Z5.5 (net performance)”
- → `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “Z5.7 (CDLI loss data).”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”
- → `G62` Default rate / Probability of Default (PD) — “★ G62 Default”
- → `G58` Yield — “★ G58 Yield”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.9` Default Rates & Probability of Default (zone_order)

#### `private-credit.z4.11` — Valuation & Fair Value of Private Credit Assets

- local ID `Z4.11` · tag `core`
- **Quick definition (DOCUMENTED):** The quarterly marking of illiquid private loans to fair value — a board-level obligation for BDCs and the source of the "are the marks real?" debate.

**Explainer (DOCUMENTED):**

- Fair-value measurement (ASC 820) and the valuation-committee process.
- Why private-credit marks are smoother (and slower) than public prices — and the credibility questions that raises.
- The link from internal ratings and non-accruals to carrying value.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.3` Risk-Rating Migration & the Watch-List — “Z4.3”
- → `private-credit.z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73) — “Z4.12”
- → `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “Z5.5.”
- → `G64` Business Development Company (BDC) — “★ G64 BDC (its fair-value duty)”
- → `G77` Internal credit rating / Risk rating — “★ G77 Internal rating”

**Referenced by (DERIVED):** 6 node(s) — `private-credit.z1.9` Business Development Companies (BDCs); `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage; `private-credit.z3.17` Internal Credit Rating & Risk Assessment; `private-credit.z4.3` Risk-Rating Migration & the Watch-List; `private-credit.z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73); `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.10` Credit Loss Rates & Loss Experience (zone_order); `private-credit.z4.3` Risk-Rating Migration & the Watch-List (connects_to_hint)

#### `private-credit.z4.12` — Non-Accrual Loans & PIK in Stress  (deepens ★ G73)

- local ID `Z4.12` · tag `core`
- **Quick definition (DOCUMENTED):** Two stress signals on a lender's books — moving a loan to non-accrual (stopping income recognition) and a healthy loan flipping to PIK (paying interest in kind rather than cash).

**Explainer (DOCUMENTED):**

- Non-accrual: when repayment is doubtful, income stops being recognized — hitting reported yield and NAV.
- PIK as upside (mezzanine) vs. PIK as a red flag (a struggling borrower conserving cash).
- The portfolio-level warning when PIK income rises as a share of total income.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z4.3` Risk-Rating Migration & the Watch-List — “Z4.3”
- → `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets — “Z4.11”
- → `private-credit.z4.10` Credit Loss Rates & Loss Experience — “Z4.10.”
- → `G73` PIK (Payment-in-Kind) — “★ G73 PIK (*shared node — the stress-signal nuance lives here*)”
- → `G82` Non-accrual & Watch-list — “★ G82 Watch-list”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z4.3` Risk-Rating Migration & the Watch-List; `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets (zone_order); `private-credit.z4.10` Credit Loss Rates & Loss Experience (connects_to_hint); `private-credit.z4.3` Risk-Rating Migration & the Watch-List (connects_to_hint)

### Zone 5 — Fund Management & the LP Relationship

#### `private-credit.z5.1` — Private Credit Fund Formation & Vehicles  (deepens ★ G20)

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** How a credit fund is assembled — the drawdown or evergreen vehicle, BDCs, SMAs, and rated structures, all governed by an LPA tuned for an income product.

**Explainer (DOCUMENTED):**

- Drawdown LP funds vs. evergreen/perpetual funds vs. BDCs vs. SMAs.
- Rated-note feeders and insurance-dedicated vehicles; CLOs as fund financing.
- How the LPA differs from a PE LPA (distribution mechanics, leverage provisions, redemption in evergreens).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.1` Fund Formation & Vehicles *(module: Private Equity)* — “PE Z5.1.”
- → `private-credit.z1.8` Fund Vehicles & Structures in Private Credit — “Z1.8”
- → `private-credit.z5.3` Fund-Level Leverage & Financing Lines — “Z5.3 (leverage)” [INFERRED type: causal]
- → `G20` LPA (Limited Partnership Agreement) *(module: Private Equity)* — “★ G20 LPA (*shared — credit-fund nuance added*)”
- → `G19` Blind pool *(module: Private Equity)* — “★ G19 Blind pool (shared)”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z1.8` Fund Vehicles & Structures in Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z4.12` Non-Accrual Loans & PIK in Stress  (deepens ★ G73) (zone_order); `private-credit.z1.8` Fund Vehicles & Structures in Private Credit (connects_to_hint)

#### `private-credit.z5.2` — Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10)

- local ID `Z5.2` · tag `core`
- **Quick definition (DOCUMENTED):** The fee model of a credit fund — lighter than PE's "2 and 20," with management fees often on invested or gross assets and an incentive fee on income above a hurdle.

**Explainer (DOCUMENTED):**

- The lower load: ~1% management fee, incentive ~10–15% — often on income (not just gains) above a hurdle (≈6–7%).
- The BDC twist: management fee on gross assets (including leverage) — and the misalignment critique that it rewards levering up.
- Why a yield product carries different economics than a capital-gains product.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z5.3` Fund-Level Leverage & Financing Lines — “Z5.3”
- → `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64) — “Z5.12.”
- → `G8` Management fee *(module: Private Equity)* — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- → `G10` Carried interest ("carry") *(module: Private Equity)* — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- → `G12` Hurdle rate / Preferred return *(module: Private Equity)* — “★ G12 Hurdle”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7); `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20) (zone_order)

#### `private-credit.z5.3` — Fund-Level Leverage & Financing Lines

- local ID `Z5.3` · tag `global` · home of `G67` Fund leverage & asset coverage
- **Quick definition (DOCUMENTED):** The borrowing a fund does on top of its loan book — subscription lines, asset facilities, and BDC debt — that converts a single-digit asset yield into a double-digit equity return.

**Explainer (DOCUMENTED):**

- The leverage layers: subscription/capital-call lines, asset-level facilities, CLO financing, BDC debt.
- The return mechanic: ~6–9% asset yield + modest-cost leverage → ~10–12% equity return.
- The risk it adds (and the asset-coverage limits that cap it).
- This is the credit-side counterpart to PE's use of deal leverage — same idea, fund level.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage — “Z1.10 (BDC asset coverage)”
- → `private-credit.z2.14` NAV Lending & Fund Finance — “Z2.14 (NAV/fund finance)”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13 (leverage risk)” [INFERRED type: causal]
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G16` Committed / Contributed / Invested capital *(module: Private Equity)* — “★ G16 Committed capital (sub lines).”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage; `private-credit.z2.16` Structured Credit & CLOs (as a strategy); `private-credit.z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20); `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) (zone_order); `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage (connects_to_hint); `private-credit.z2.14` NAV Lending & Fund Finance (connects_to_hint)

#### `private-credit.z5.4` — Fundraising & the LP Base in Private Credit  (deepens PE Z5.4)

- local ID `Z5.4` · tag `process`
- **Quick definition (DOCUMENTED):** How credit managers raise capital — and why the insurance/annuity investor has become the defining LP of the modern asset class.

**Explainer (DOCUMENTED):**

- The investor mix: pensions, endowments, sovereigns, insurers, and (increasingly) private wealth.
- Perpetual-capital fundraising and the always-open evergreen model.
- The insurance tie-up (the asset-manager-owns-an-insurer model) as a permanent capital engine.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process *(module: Private Equity)* — “PE Z5.4 (the fundraising template)”
- → `private-credit.z1.4` The Lender Ecosystem & Capital Sources — “Z1.4 (the ecosystem)”
- → `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64) — “Z5.12 (the wealth channel)”
- → `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6) — “Z5.10.”
- → `G18` Vintage year *(module: Private Equity)* — “★ G18 Vintage year”

**Referenced by (DERIVED):** 5 node(s) — `private-credit.z1.4` The Lender Ecosystem & Capital Sources; `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7); `private-credit.z2.13` Infrastructure Debt; `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6); `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.3` Fund-Level Leverage & Financing Lines (zone_order); `private-credit.z1.4` The Lender Ecosystem & Capital Sources (connects_to_hint)

#### `private-credit.z5.5` — Performance Measurement in Private Credit  (deepens ★ G1/★ G2)

- local ID `Z5.5` · tag `core`
- **Quick definition (DOCUMENTED):** How credit-fund performance is measured — yield, IRR, and MOIC all appear, but loss-adjusted net return is the number that matters most for an income product.

**Explainer (DOCUMENTED):**

- Cash yield and total yield; gross vs. net IRR; MOIC/multiple.
- Why net-of-losses return (gross yield − loss rate − fees) is the truest measure.
- Income vs. realized/unrealized appreciation in the total-return split.
- The role of marks (Z4.11) in interim performance.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z5.6` Yield & Income Metrics — “Z5.6”
- → `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “Z5.7.”
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)” [INFERRED type: mathematical]
- → `G2` MOIC / Multiple of Money *(module: Private Equity)* — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)” [INFERRED type: mathematical]
- → `G58` Yield — “★ G58 Yield”
- → `G60` Credit loss rate — “★ G60 Loss rate”

**Referenced by (DERIVED):** 5 node(s) — `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4); `private-credit.z4.10` Credit Loss Rates & Loss Experience; `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets; `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI); `private-credit.z5.8` Benchmarking & Index Comparisons

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) (zone_order)

#### `private-credit.z5.6` — Yield & Income Metrics

- local ID `Z5.6` · tag `global` · home of `G58` Yield
- **Quick definition (DOCUMENTED):** The family of income-return measures that headline a credit investment — cash yield, yield-to-maturity, and yield-to-3-year (assuming early take-out).

**Explainer (DOCUMENTED):**

- Cash yield (current income) vs. yield-to-maturity (income to full term) vs. yield-to-3-year (the realistic average-life assumption).
- How OID and fees lift yield above the coupon; how call protection defends it.
- Why yield is to credit what IRR is to PE — the headline, with the same need for a "net of losses" caveat.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G69` Floating rate / Reference rate (SOFR) — “★ G69 Floating rate”
- → `G70` Spread / Credit margin — “★ G70 Spread”
- → `G71` Original Issue Discount (OID) — “★ G71 OID”
- → `G72` Call protection / Prepayment economics — “★ G72 Call protection”
- → `G60` Credit loss rate — “★ G60 Loss rate (the offset)”
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G1 IRR (the cousin metric).” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 5 node(s) — `private-credit.z1.12` How Private Lenders Make Money; `private-credit.z1.14` Floating Rate & the Income Profile; `private-credit.z3.7` Loan Pricing & Economics; `private-credit.z3.9` Call Protection & Prepayment Economics; `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) (zone_order)

#### `private-credit.z5.7` — The Cliffwater Direct Lending Index (CDLI)

- local ID `Z5.7` · tag `global` · home of `G59` Cliffwater Direct Lending Index (CDLI)
- **Quick definition (DOCUMENTED):** The benchmark — built by Cliffwater (Stephen Nesbitt's firm) — tracking the total return of U.S. middle-market directly-originated loans held by BDCs, serving as the asset class's published track record.

**Explainer (DOCUMENTED):**

- What it measures: a large universe of U.S. MM direct loans sourced from BDC holdings.
- Total-return decomposition: income vs. realized vs. unrealized gains/losses.
- How it's used to evidence the asset class's yield and (low) loss experience over time.
- Its limits: BDC-sourced (a survivorship/selection question), U.S.-only, direct-lending-only.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z5.8` Benchmarking & Index Comparisons — “Z5.8 (comparisons)”
- → `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “Z5.5”
- → `private-credit.z1.3` The Private Credit Asset Class & Its Growth — “Z1.3 (the growth story it documents).”
- → `G58` Yield — “★ G58 Yield”
- → `G60` Credit loss rate — “★ G60 Loss rate”

**Referenced by (DERIVED):** 6 node(s) — `private-credit.z1.3` The Private Credit Asset Class & Its Growth; `private-credit.z1.15` Risk & Return Positioning of Private Credit; `private-credit.z4.9` Default Rates & Probability of Default; `private-credit.z4.10` Credit Loss Rates & Loss Experience; `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2); `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.6` Yield & Income Metrics (zone_order); `private-credit.z1.3` The Private Credit Asset Class & Its Growth (connects_to_hint); `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) (connects_to_hint)

#### `private-credit.z5.8` — Benchmarking & Index Comparisons

- local ID `Z5.8` · tag `core`
- **Quick definition (DOCUMENTED):** Placing private-credit returns against public alternatives — leveraged loans, high-yield bonds, and the BSL market — including public-market-equivalent-style comparisons.

**Explainer (DOCUMENTED):**

- The CDLI vs. leveraged-loan indices (Morningstar/LSTA) vs. high-yield.
- PME-style comparison: what the same cash flows would have earned in public credit.
- Reading the illiquidity/complexity premium out of the spread.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “Z1.7 (the BSL comparator)”
- → `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “Z5.5.”
- → `G59` Cliffwater Direct Lending Index (CDLI) — “★ G59 CDLI”
- → `G5` PME (Public Market Equivalent) *(module: Private Equity)* — “★ G5 PME (*shared PE node — applied to credit here*)” [INFERRED type: application]
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G1 IRR” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market; `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) (zone_order); `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market (connects_to_hint); `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) (connects_to_hint)

#### `private-credit.z5.9` — Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8)

- local ID `Z5.9` · tag `core`
- **Quick definition (DOCUMENTED):** How LPs evaluate credit managers — judging them on loss experience through a cycle and workout capability, not just headline yield.

**Explainer (DOCUMENTED):**

- The diligence focus: track record through a downturn, realized loss rates, origination edge, and restructuring capability.
- Why a high yield with hidden losses is worse than a modest yield with none.
- Platform scale, sourcing reach, and the persistence-of-returns debate.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) *(module: Private Equity)* — “PE Z5.8 (the GP-DD template)”
- → `private-credit.z1.17` Key Players & Roles Inside a Credit Fund — “Z1.17 (workout capability)”
- → `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “Z5.7.”
- → `G60` Credit loss rate — “★ G60 Loss rate”
- → `G61` Recovery rate / Loss Given Default (LGD) — “★ G61 Recovery”

**Referenced by (DERIVED):** 2 node(s) — `private-credit.z1.11` Sponsored vs. Non-Sponsored Lending; `private-credit.z1.17` Key Players & Roles Inside a Credit Fund

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.8` Benchmarking & Index Comparisons (zone_order); `private-credit.z1.17` Key Players & Roles Inside a Credit Fund (connects_to_hint); `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) (connects_to_hint)

#### `private-credit.z5.10` — LP Allocation to Private Credit  (deepens PE Z5.6)

- local ID `Z5.10` · tag `core`
- **Quick definition (DOCUMENTED):** How institutions decide how much to allocate to private credit — and whether it belongs in the fixed-income bucket, the alternatives sleeve, or its own category.

**Explainer (DOCUMENTED):**

- The rationale: yield premium over public credit, floating-rate protection, diversification.
- Fixed-income substitution vs. an alternatives allocation; the illiquidity budget.
- The natural fit for insurance and long-horizon capital.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.6` LP Allocation to PE *(module: Private Equity)* — “PE Z5.6 (the allocation template)”
- → `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) — “Z5.4”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13.”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G7 LP (shared)”
- → `G58` Yield — “★ G58 Yield”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8) (zone_order); `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) (connects_to_hint)

#### `private-credit.z5.11` — Portfolio Construction & Diversification (Lender Side)

- local ID `Z5.11` · tag `core`
- **Quick definition (DOCUMENTED):** How a credit fund builds a granular portfolio — many small loans diversified across borrowers, sectors, sponsors, and vintages — the opposite of PE's few concentrated bets.

**Explainer (DOCUMENTED):**

- Diversification by borrower, sector, sponsor, geography, and vintage; concentration limits.
- Granularity as the core risk-management tool (no single loss sinks the fund).
- The contrast with PE's high-conviction, concentrated portfolio.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing *(module: Private Equity)* — “PE Z5.7 (the LP portfolio-construction parallel)”
- → `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “Z5.13”
- → `private-credit.z2.1` The Private Credit Strategy Spectrum — “Z2.1 (strategy mix).”
- → `G62` Default rate / Probability of Default (PD) — “★ G62 Default (diversifying it away)”

**Referenced by (DERIVED):** 1 node(s) — `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6) (zone_order); `private-credit.z2.1` The Private Credit Strategy Spectrum (connects_to_hint)

#### `private-credit.z5.12` — BDC Structure, Economics & the Public Market  (deepens ★ G64)

- local ID `Z5.12` · tag `core`
- **Quick definition (DOCUMENTED):** How a BDC works as an investment — its price-to-NAV behavior, fee model, dividend coverage, and the non-traded/perpetual variant powering the private-wealth channel.

**Explainer (DOCUMENTED):**

- Traded BDC valuation: price-to-NAV premiums/discounts and what drives them.
- The BDC fee model (gross-asset fees + income/gains incentive) and dividend coverage.
- Non-traded/perpetual BDCs and the retail/wealth distribution wave.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “Z5.2 (fees)”
- → `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) — “Z5.4 (the wealth channel)”
- → `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets — “Z4.11 (NAV).”
- → `G64` Business Development Company (BDC) — “★ G64 BDC (*shared node — the investor's-eye view*)”
- → `G67` Fund leverage & asset coverage — “★ G67 Fund leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 5 node(s) — `private-credit.z1.4` The Lender Ecosystem & Capital Sources; `private-credit.z1.8` Fund Vehicles & Structures in Private Credit; `private-credit.z1.9` Business Development Companies (BDCs); `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10); `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side) (zone_order); `private-credit.z4.11` Valuation & Fair Value of Private Credit Assets (connects_to_hint); `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) (connects_to_hint); `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) (connects_to_hint)

#### `private-credit.z5.13` — Private Credit Risk Management  (deepens PE Z5.21)

- local ID `Z5.13` · tag `core`
- **Quick definition (DOCUMENTED):** Identifying and managing the distinct risks of private credit — credit/default, leverage (both borrower and fund), liquidity/redemption, rate, and concentration.

**Explainer (DOCUMENTED):**

- Credit/default risk (mitigated by diligence, seniority, covenants, diversification).
- Leverage risk on two levels — the borrower's and the fund's (G67).
- Liquidity/redemption risk in evergreen vehicles; rate risk (floating-rate mitigates); concentration risk.
- The cycle risk that matters most now: spread compression in a capital-flooded market.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.21` PE Risk Management *(module: Private Equity)* — “PE Z5.21 (the risk-framework parallel)”
- → `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side) — “Z5.11”
- → `private-credit.z1.15` Risk & Return Positioning of Private Credit — “Z1.15.”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G60` Credit loss rate — “★ G60 Loss rate”
- → `G69` Floating rate / Reference rate (SOFR) — “★ G69 Floating rate”

**Referenced by (DERIVED):** 9 node(s) — `fixed-income.z4.5` What Moves Spreads (the Spread Cycle); `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage; `private-credit.z1.14` Floating Rate & the Income Profile; `private-credit.z1.15` Risk & Return Positioning of Private Credit; `private-credit.z3.10` Spread, Reference Rates & Floors; `private-credit.z3.17` Internal Credit Rating & Risk Assessment; `private-credit.z5.3` Fund-Level Leverage & Financing Lines; `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6); `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.12` BDC Structure, Economics & the Public Market  (deepens ★ G64) (zone_order); `private-credit.z1.15` Risk & Return Positioning of Private Credit (connects_to_hint); `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side) (connects_to_hint)

#### `private-credit.z5.14` — The Evolution & Future of Private Credit

- local ID `Z5.14` · tag `core`
- **Quick definition (DOCUMENTED):** Where private credit came from and the forces shaping where it's going — scale, the move up-market, insurance capital, retail democratization, asset-based finance, and the first real cycle test.

**Explainer (DOCUMENTED):**

- The arc: post-GFC niche → mainstream pillar; the move up-market and convergence with the BSL market.
- The insurance-capital engine and the asset-based-finance (ABF) frontier.
- Democratization through evergreen/perpetual vehicles and the private-wealth channel.
- The open questions: can returns persist as the industry scales, is there systemic risk, and how does it hold up through a full default cycle? — the capstone debate.
- (Recency-heavy: much of this post-dates the source books — see Part 9.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.22` The Evolution & Future of PE *(module: Private Equity)* — “PE Z5.22 (the equity-side "future of" node).”
- → `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation — “Z1.2 (where it began)”
- → `private-credit.z2.9` Specialty Finance — “Z2.9 (ABF)”
- → `G64` Business Development Company (BDC) — “★ G64 BDC”
- → `G59` Cliffwater Direct Lending Index (CDLI) — “★ G59 CDLI”

**Referenced by (DERIVED):** 8 node(s) — `asset-management.z5.6` Where Asset Management Is Heading; `hedge-funds.z5.6` Where Hedge Funds Are Heading; `investment-banking.z5.6` Where Investment Banking Is Heading; `private-credit.z1.1` What Is Private Credit?; `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation; `private-credit.z1.3` The Private Credit Asset Class & Its Growth; `private-credit.z2.9` Specialty Finance; `wealth-management.z5.5` Where Wealth Management Is Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) (zone_order); `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation (connects_to_hint); `private-credit.z2.9` Specialty Finance (connects_to_hint)

## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)

### PART 7 · Cross-zone connective tissue

The graph's power is in the edges that jump between zones — and, uniquely for this module, the edges that jump *into the PE module*. These are the highest-value links to build.

**Within private credit:**
1. **Yield (G58)** threads through every zone: how lenders make money (Z1.12) → pricing a deal (Z3.7) → loss-adjusted net return (Z5.5) → the CDLI (Z5.7). One canonical metric, dozens of contextual entry points — the credit analogue of how IRR threads through PE.
2. **The default → recovery → loss chain (G62 → G61 → G60)** is the spine of Zones 4 and 5: a default (Z4.9) is only a loss (Z4.10) net of recovery (Z4.8), and the *loss rate* is what turns gross yield into the net return LPs earn (Z5.5). Build the three as an explicit linked sequence.
3. **Leverage appears three times, meaning three different things** — the *borrower's* leverage as the lender's risk gauge (Z3.4), the *deal's* leverage in structuring (Z3.6), and the *fund's* leverage as the return engine (Z5.3). Cross-link all three to the shared `★ G29` node with the vantage-point distinction made explicit.
4. **The covenant cluster (`★ G34` + financial covenants Z3.11)** is set at structuring (Z3.11), tested in monitoring (Z4.2), and exploited in liability management (Z4.7) — the through-line of "the lender's control system, from drafting to default."
5. **Seniority & security (G78)** connects the capital-structure position (Z1.13) → the security package (Z3.12) → recovery (Z4.8): *where you sit in the stack is the single biggest driver of what you get back.*
6. **The unitranche / intercreditor pairing (G68 + G79)** links a product (Z2.3) to the agreement that makes it work (Z3.16) to the LME battles that test it (Z4.7).

**Across the aisle into PE (the most important edges in the whole app):**
7. **The same deal, two sides.** A leveraged buyout is a PE equity investment (PE Z2.21) *and* a private-credit loan (Z2.2) — built on the same EBITDA (`★ G24`), the same sources & uses (`★ G32`), and the same debt stack (`★ G33`). Link the buyout from both modules so a user can flip between the sponsor's and the lender's view of one transaction.
8. **The J-curve, inverted.** PE's deep, slow J-curve (`★ G4`, PE Z1.18) vs. private credit's flat, fast one (Z1.16) — the single clearest illustration of how an income product differs from a capital-gains product. Same node, opposite shape.
9. **Distressed, from both ends.** Distressed PE (PE Z2.26) seeks *control*; distressed credit (Z2.6) and loan-to-own (Z2.7) often *become* that control by owning the fulcrum (Z2.8). This module supplies the restructuring/recovery depth (Z4.5–Z4.8) that the PE map explicitly flagged as a gap.
10. **The sponsor *is* the GP.** Sponsored lending (Z1.11/Z3.18) means the borrower's owner is a PE GP (`★ G6`, PE Z1.3) — the lender is underwriting the sponsor as much as the company. Link the two modules at the sponsor relationship.
11. **Sweet equity meets the debt stack.** Management's sweet equity (`★ G45`, PE Z4.5) sits at the bottom of the very capital structure the lender sits atop (Z1.13) — link them to show the full stack from first-lien loan to management's last-money equity.

---
