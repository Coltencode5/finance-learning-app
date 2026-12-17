# Module: Consumer Discretionary (Sector) (`sector-consumer-discretionary`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Consumer Discretionary (Sector)** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 14 nodes.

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
| Build order | 15 of 15 |
| Status / visibility | mapped / active |
| Zones | Z1 Selling What Nobody Needs → Z2 Four Ways to Sell a Want → Z3 The Scoreboard & the Consumer's Head → Z4 The Analyst's Layer → Z5 The Cycle & the Store's Next Life |
| Zone nodes | 14 |
| Shared concepts homed here | 9 (G314–G322) |
| Explainer bullets | 78 |
| Nodes with a real-world layer | 14/14 |
| Nodes citing a source inline | 2/14 |
| Nodes with recorded gaps | 4/14 |
| Original node map | none |
| Research dossier | `research_dossiers/sector-consumer-discretionary/` |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `sector-consumer-discretionary.z1.1` — **What Consumer Discretionary Sells: The Want, Not the Need**:

> Consumer Discretionary is the sector of the optional purchase — the goods and services a household buys with the money left after necessities: retail and e-commerce, apparel and home durables, restaurants and hotels, and cars. One label, four very different businesses, united by a customer who can always say "not this year."

### 2.2 Original design intent

MISSING: no node map or handoff note found for this module.

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`sector-layer1` module: a compact sector depth layer (about 11–14 nodes) attached to the rest of the graph by edges, notably from Equity Research Z2.3 (ADR-003; `docs/SECTOR_LAYER_DESIGN.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — Selling What Nobody Needs** (front door `Z1.1`, 2 nodes): `Z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `Z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win
- **Zone 2 — Four Ways to Sell a Want** (front door `Z2.1`, 4 nodes): `Z2.1` Retail & E-commerce: The Everything Store's Economics; `Z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing; `Z2.3` Restaurants & Hotels: The Franchise Machine; `Z2.4` Automobiles: The Hardest Business in the Sector
- **Zone 3 — The Scoreboard & the Consumer's Head** (front door `Z3.1`, 4 nodes): `Z3.1` Comps: The Sector's Heartbeat Metric; `Z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points; `Z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle; `Z3.4` Brand: The Asset You Build in the Customer's Head
- **Zone 4 — The Analyst's Layer** (front door `Z4.1`, 2 nodes): `Z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `Z4.2` Reading the Books: Leases, Franchises & the Credit Footnote
- **Zone 5 — The Cycle & the Store's Next Life** (front door `Z5.1`, 2 nodes): `Z5.1` The Consumer Cycle: The Economy's Mood Ring; `Z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Information Technology (Sector): 13 link(s) — `G298` Network effects (Z3.1); `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between; `G297` The multi-sided platform (Z3.1); `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost; `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most; `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40
- Investment Banking: 11 link(s) — `G88` Comparable companies analysis ("comps"); `G89` Precedent transactions analysis ("deal comps"); `G87` The valuation toolkit / "the three methodologies"; `G90` Discounted Cash Flow (DCF); `G91` WACC (Weighted Average Cost of Capital); `G92` Unlevered Free Cash Flow (UFCF)
- Equity Research: 8 link(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ; `equity-research.z3.7` Valuation — The Toolkit, Reused; `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple; `G191` Critical factors (the stock's swing factors); `G192` The quarterly earnings cycle (the print, the call, the update); `G193` The earnings surprise & company guidance
- Macro & Economics: 7 link(s) — `G237` The business cycle (Z1.6); `macro-economics.z1.6` The Business Cycle; `macro-economics.z1.10` Economic Indicators (Leading, Coincident, Lagging); `G255` The credit cycle (Z4.1)
- Private Equity: 6 link(s) — `G24` EBITDA; `G25` Enterprise Value (EV); `G26` Equity Value; `G27` Valuation multiples; `G31` Working capital; `G34` Covenant
- Fixed Income: 4 link(s) — `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond; `G275` Investment grade vs. high yield (the ratings divide) (Z4.3); `G276` Credit ratings & the rating agencies (Z4.2); `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- Real Estate: 4 link(s) — `real-estate.z2.2` Branch: The Traditional Sectors; `G230` Leasing & occupancy
- Energy (Sector): 4 link(s) — `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1); `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset; `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Private Credit: 3 link(s) — `G76` Borrowing base; `G74` Coverage ratios
- Financials (Sector): 3 link(s) — `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials; `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good?; `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks
- Hedge Funds: 1 link(s) — `G127` Market cycles & the pendulum
- Venture Capital: 1 link(s) — `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Equity Research: 1 link(s) — `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need
- Real Estate: 1 link(s) — `sector-consumer-discretionary.z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators
- Information Technology (Sector): 1 link(s) — `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics

**Not linked in either direction:** Asset Management, Wealth Management.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G88` Comparable companies analysis ("comps") ↔ `G318` Comparable store sales ("comps") (Z3.1); `G89` Precedent transactions analysis ("deal comps") ↔ `G318` Comparable store sales ("comps") (Z3.1); `G196` The research franchise & analyst rankings (the II survey) ↔ `G317` The franchise model (Z2.3)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G314 | Discretionary demand (wants vs. needs) (Z1.2) | Demand the customer can defer, downgrade, or skip — the deferral option that makes the sector cyclical, competitive, and brand-obsessed. | sector-consumer-discretionary.z1.2 | 0 |
| G315 | The retail flywheel (Z2.1) | Selection → traffic → sellers → lower cost → lower prices → traffic: the specifically defined self-reinforcing scale loop of modern retail. | sector-consumer-discretionary.z2.1 | 0 |
| G316 | Direct-to-consumer (DTC) & channel mix (Z2.2) | Selling through your own stores/digital vs through wholesale — the margin-vs-reach choice that defines a brand manufacturer. | sector-consumer-discretionary.z2.2 | 0 |
| G317 | The franchise model (Z2.3) | Licensing your format to operators who supply the capital, and collecting recurring royalty/fee streams off their revenue. | sector-consumer-discretionary.z2.3 | 0 |
| G318 | Comparable store sales ("comps") (Z3.1) | Growth at stores open past a threshold, decomposed into traffic × ticket — the retailer's heartbeat demand metric. | sector-consumer-discretionary.z3.1 | 0 |
| G319 | Retail inventory & the cash cycle (Z3.2) | Turns, markdowns, obsolescence and the cash conversion cycle — including scale retail's negative operating cycle. | sector-consumer-discretionary.z3.2 | 0 |
| G320 | Trading up, trading down & death in the middle (Z3.3) | Consumers pay premiums in chosen categories and trade down elsewhere; the poles grow and the middle dies. | sector-consumer-discretionary.z3.3 | 0 |
| G321 | Brand equity & differentiation (Z3.4) | The economic asset built in customers' heads, and the craft of escaping the competitive herd that erodes it. | sector-consumer-discretionary.z3.4 | 0 |
| G322 | Omnichannel & the post-digital store (Z5.2) | One customer relationship across store, web and phone — and the store's shift from distribution point to experience/media/fulfillment node. | sector-consumer-discretionary.z5.2 | 0 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 Selling What Nobody Needs | 2 | 50% | 0% | 50% | 50% | 100% | 100% | 50% | 50% |
| Zone 2 Four Ways to Sell a Want | 4 | 25% | 100% | 50% | 75% | 100% | 100% | 50% | 75% |
| Zone 3 The Scoreboard & the Consumer's Head | 4 | 75% | 25% | 50% | 100% | 100% | 100% | 50% | 75% |
| Zone 4 The Analyst's Layer | 2 | 0% | 50% | 100% | 100% | 100% | 100% | 100% | 100% |
| Zone 5 The Cycle & the Store's Next Life | 2 | 0% | 50% | 50% | 100% | 100% | 100% | 50% | 50% |
| **Module** | 14 | 36% | 50% | 57% | 86% | 100% | 100% | 57% | 71% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- **Ludicrous:** `Z2.4` (Ludicrous Ch. 3–5, 14)
- **Stone:** `Z3.2` (Stone Ch. 2)

**Nodes with no inline attribution (MISSING):** 12/14: Z1.1, Z1.2, Z2.1, Z2.2, Z2.3, Z3.1, Z3.3, Z3.4, Z4.1, Z4.2, Z5.1, Z5.2.

**Dossier sources (DERIVED coverage class from dossier evidence; see `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`):**

| Source | Author | Type | Coverage | Evidence |
|---|---|---|---|---|
| Amazon.com, Inc. (AMZN) Form 10-K (2025-12-31) | Amazon.com, Inc. (AMZN) | regulatory filing (Form 10-K) | partial | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Different | — | book | partial | Evidence score 3: extraction status [], 0 concept-inventory row(s), 15 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Investment Valuation (University Edition) | Aswath Damodaran | book | deep | Evidence score 6: extraction status ['partial'], 18 concept-inventory row(s) citing this source, 9 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Ludicrous | — | book | deep | Evidence score 5: extraction status [], 8 concept-inventory row(s) citing this source, 21 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Marriott International, Inc. (MAR) Form 10-K (2025-12-31) | Marriott International, Inc. (MAR) | regulatory filing (Form 10-K) | partial | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| NIKE, Inc. (NKE) Form 10-K (2025-05-31) | NIKE, Inc. (NKE) | regulatory filing (Form 10-K) | partial | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Resurrecting Retail | — | book | partial | Evidence score 3: extraction status [], 0 concept-inventory row(s), 12 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| Starbucks Corporation (SBUX) Form 10-K (2025-09-28) | Starbucks Corporation (SBUX) | regulatory filing (Form 10-K) | partial | Evidence score 2: extraction status ['clean'], 0 concept-inventory row(s), 0 heading(s) recovered — meaningful but incomplete or uneven source-specific material. |
| The Everything Store | Brad Stone | book | deep | Evidence score 5: extraction status ['clean'], 0 concept-inventory row(s) citing this source, 13 chapter/section heading(s) recovered, a dedicated extract file exists. |
| Trading Up | — | book | deep | Evidence score 5: extraction status [], 8 concept-inventory row(s) citing this source, 17 chapter/section heading(s) recovered, a dedicated extract file exists. |

## 8. Known limitations and gaps — DOCUMENTED

- `Z2.3` Restaurants & Hotels: The Franchise Machine — `source`: OTA gross bookings/take rates thin; Starbucks system-wide-sales/restaurant KPI depth thin. (needed source: Booking Holdings filing and/or stronger restaurant-franchise disclosure)
- `Z2.4` Automobiles: The Hardest Business in the Sector — `source`: ICE OEM, scaled dealer, captive finance, post-2019 thin. (needed source: GM or Ford 10-K plus current industry/OEM material)
- `Z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — `recency`: Trading Up mechanisms retained, quantitative evidence primarily 2003-08. (needed source: contemporary premiumization/trade-down/polarization evidence)
- `Z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators — `recency`: durable omnichannel mechanisms vs contested pandemic forecasts. (needed source: current post-pandemic retail channel/store evidence)

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| 20 | Consumer ABS (card / auto receivables) | `sector-consumer-discretionary.z4.2` (named, not built) | Fixed Income depth (ABS / consumer credit securities) | OPEN |
| 21 | Consumer LBO (brand + cash flow + leverage) | `sector-consumer-discretionary.z4.2` (named, not built) | Private Equity depth (sector LBO application) | OPEN |
| 22 | Deeper automobiles coverage (ICE OEM / dealer P&L / captive finance / post-2019) | `sector-consumer-discretionary.z2.4` GAP `auto-economics-source-thin` | Possible `sector-automobiles` sector-layer2 escalation (ADR-003 rule 6) if needed | OPEN |

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 1 Purpose (36%) and 2 Architecture (50%). Which nodes most need that content, and which sources supply it?
2. 12 of 14 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Information Technology (Sector), Investment Banking, Equity Research. It has no links with: Asset Management, Wealth Management. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 4 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/sector-consumer-discretionary/zones/`.

### Zone 1 — Selling What Nobody Needs

#### `sector-consumer-discretionary.z1.1` — What Consumer Discretionary Sells: The Want, Not the Need

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** Consumer Discretionary is the sector of the optional purchase — the goods and services a household buys with the money left after necessities: retail and e-commerce, apparel and home durables, restaurants and hotels, and cars. One label, four very different businesses, united by a customer who can always say "not this year."

**Explainer (DOCUMENTED):**

- The everyday tour: this is the sector the learner already shops in — the sneaker (Nike), the latte (Starbucks), the cart (Amazon), the room (Marriott), the car (Tesla) — which makes it the easiest sector to recognize and one of the trickiest to analyze, because familiarity masquerades as insight.
- The four industry groups, walked as four business models: Distribution & Retail (move other people's goods — thin margins, huge volumes, Z2.1) · Consumer Durables & Apparel (make and brand your own goods — the margin lives in the label, Z2.2) · Consumer Services (sell an experience, often through franchisees — restaurants, hotels, leisure, Z2.3) · Automobiles & Components (the sector's heavy industry, Z2.4). Four models, one wallet.
- The GICS boundary — read this before you mis-shelve a company. Amazon sits here while its profit engine is platform economics taught in sector-IT; Tesla sits here while trading like a tech stock; Google/Meta/Netflix are in Communication Services; and the sector's twin, Consumer Staples (the non-deferrable purchase — toothpaste, groceries), is a separate, not-yet-built module. The label is administrative; this module teaches the economics, which travel.
- What binds the four: the discretionary customer — the demand behavior Z1.2 defines, the cycle exposure Z5.1 traces, and the war for preference Z3.3/Z3.4 fight.
- The door onward: this is the sector framework Equity Research's Z2.3 points to — its retailer worked contrast ("same-store sales, traffic, and margin") is taught in full in Zone 3. Someone who wants to analyze a consumer company starts from exactly this understanding of what the sector sells.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win — “equity-research.z2.3 (the door — ER's hub for a retailer on same-store sales, traffic, and margin; this node points back for the research craft) · Z1.2 (the defining economics) · Z2.1–Z2.4 (the four groups, model by model) · sector-information-technology.z1.1 (the sibling front door — and the other half of the Amazon boundary).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics — “equity-research.z2.3 (the door — ER's hub for a retailer on same-store sales, traffic, and margin; this node points back for the research craft) · Z1.2 (the defining economics) · Z2.1–Z2.4 (the four groups, model by model) · sector-information-technology.z1.1 (the sibling front door — and the other half of the Amazon boundary).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector — “equity-research.z2.3 (the door — ER's hub for a retailer on same-store sales, traffic, and margin; this node points back for the research craft) · Z1.2 (the defining economics) · Z2.1–Z2.4 (the four groups, model by model) · sector-information-technology.z1.1 (the sibling front door — and the other half of the Amazon boundary).” [INFERRED type: contrast / boundary]
- → `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between *(module: Information Technology (Sector))* — (no author note could be attributed to this link)

**Referenced by (DERIVED):** 1 node(s) — `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ

**Real-world layer (DOCUMENTED):** GICS Consumer Discretionary industry groups; Nike / Starbucks / Amazon / Marriott / Tesla as everyday exhibits; ER Z2.3 retailer contrast.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `sector-consumer-discretionary.z1.2` — The Economics of the Deferrable Purchase: Demand You Have to Win

- local ID `Z1.2` · tag `global` · home of `G314` Discretionary demand (wants vs. needs) (Z1.2)
- **Quick definition (DOCUMENTED):** Discretionary demand is demand the customer can defer, downgrade, or skip — the opposite of a staple. That single fact makes the sector cyclical (the wallet shrinks first here), competitive (every want has a near-substitute), and brand-obsessed (preference must be manufactured, because necessity won't do the selling for you).

**Explainer (DOCUMENTED):**

- Wants vs. needs, made precise. A staple gets bought in a recession; a want waits. Discretionary purchases are funded by the residual wallet — income after necessities — so the sector's demand is a leveraged claim on household confidence: when incomes wobble, discretionary spending falls by more (the amplification Z5.1 walks through the cycle). ★G314 is that deferral option.
- The deferral option is the customer's power. "Not this year" disciplines every business in the sector — and the bigger the ticket (cars, furniture, vacations), the stronger the option, which is why durables and autos are the sector's highest-beta corners.
- The third pricing regime (the wave-one trilogy completes). Energy's producer cannot set price (a barrel is a barrel — `sector-energy.z1.2`); software sets price on zero marginal cost and lock-in (★G293); the consumer company sits between: it earns pricing power only if it wins the customer's head. Nike charges what Nike charges because it's Nike — the pricing power is real, manufactured, and perishable. This is why brand (Z3.4) is this sector's core productive asset.
- Where the wallet flows when it's squeezed — the teaser. Discretionary customers don't cut evenly: they rocket in categories they love and trade down everywhere else — the polarization Z3.3 teaches as the sector's demand-structure law.
- A word with two lives. "Discretionary" here means the customer can defer the purchase — not the fund world's "discretionary" (human-judgment) investing (★G131) or the advisor's discretionary mandate. Same word, unrelated axis.
- The staples seam (stated, not built). The mirror sector — non-deferrable demand, defensive in downturns — is a wave-two module; when it's built, it back-links this global for the boundary rather than re-homing it.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-energy.z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset *(module: Energy (Sector))* — (no author note could be attributed to this link)
- → `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `G293` Zero marginal cost & the economics of software (Z1.2) *(module: Information Technology (Sector))* — “sector-energy.z1.2 · sector-information-technology.z1.2 / ★G293 (the pricing-regime trilogy) · ★G237 / macro-economics.z1.6 (the cycle this demand amplifies) · Z3.3 (where the squeezed wallet flows) · Z3.4 (how preference gets manufactured) · Z5.1 (the cycle exposure, in full). Prose only: ★G131 (discretionary investing — same word, unrelated axis).” [INFERRED type: causal, mechanism]
- → `G237` The business cycle (Z1.6) *(module: Macro & Economics)* — “sector-energy.z1.2 · sector-information-technology.z1.2 / ★G293 (the pricing-regime trilogy) · ★G237 / macro-economics.z1.6 (the cycle this demand amplifies) · Z3.3 (where the squeezed wallet flows) · Z3.4 (how preference gets manufactured) · Z5.1 (the cycle exposure, in full). Prose only: ★G131 (discretionary investing — same word, unrelated axis).” [INFERRED type: causal, mechanism]
- → `macro-economics.z1.6` The Business Cycle *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — “sector-energy.z1.2 · sector-information-technology.z1.2 / ★G293 (the pricing-regime trilogy) · ★G237 / macro-economics.z1.6 (the cycle this demand amplifies) · Z3.3 (where the squeezed wallet flows) · Z3.4 (how preference gets manufactured) · Z5.1 (the cycle exposure, in full). Prose only: ★G131 (discretionary investing — same word, unrelated axis).” [INFERRED type: causal, mechanism]
- → `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head — “sector-energy.z1.2 · sector-information-technology.z1.2 / ★G293 (the pricing-regime trilogy) · ★G237 / macro-economics.z1.6 (the cycle this demand amplifies) · Z3.3 (where the squeezed wallet flows) · Z3.4 (how preference gets manufactured) · Z5.1 (the cycle exposure, in full). Prose only: ★G131 (discretionary investing — same word, unrelated axis).” [INFERRED type: causal, mechanism]
- → `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “sector-energy.z1.2 · sector-information-technology.z1.2 / ★G293 (the pricing-regime trilogy) · ★G237 / macro-economics.z1.6 (the cycle this demand amplifies) · Z3.3 (where the squeezed wallet flows) · Z3.4 (how preference gets manufactured) · Z5.1 (the cycle exposure, in full). Prose only: ★G131 (discretionary investing — same word, unrelated axis).” [INFERRED type: causal, mechanism]

**Referenced by (DERIVED):** 3 node(s) — `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle; `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring

**Real-world layer (DOCUMENTED):** Wants-vs-needs residual-wallet frame; pricing-regime contrast vs Energy and IT; staples seam stated only.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need (zone_order)

### Zone 2 — Four Ways to Sell a Want

#### `sector-consumer-discretionary.z2.1` — Retail & E-commerce: The Everything Store's Economics

- local ID `Z2.1` · tag `global` · home of `G315` The retail flywheel (Z2.1)
- **Quick definition (DOCUMENTED):** Distribution & Retail moves other people's goods to the customer — broadline, specialty, and e-commerce. Its master logic is the flywheel: more selection draws more traffic, which draws more sellers, which lowers costs, which lowers prices, which draws more traffic — the self-reinforcing scale loop Amazon made the sector's operating system.

**Explainer (DOCUMENTED):**

- The flywheel, defined (Stone). Traffic → sellers → selection → customer experience → traffic, with lower cost structure ↔ lower prices spinning the hub (★G315). It is scale economics, not magic: each turn makes the next turn cheaper. The word flywheel also appears elsewhere in the corpus for other self-reinforcing loops. ★G315 homes only the specifically defined retail flywheel taught here; the sponsor, banking-franchise, lending-origination, capital-allocation, and VC-reputation uses remain separate generic applications and are not retrofitted to this global.
- 1P vs 3P — the retailer and the marketplace under one roof. First-party retail buys inventory and resells it (fat revenue, thin margin, inventory risk); the third-party marketplace lets others sell on your pages while you earn seller-services fees whose structure varies by category and service (thin revenue recognition relative to GMV, attractive economics when inventory risk sits with the seller). Amazon runs both, and the marketplace insight — win with the definitive product page, offers beside retail — is Stone's pivotal chapter. The marketplace is a multi-sided platform: the theory (★G297) and its winner-take-most gravity (★G298) are homed in IT and back-linked, not re-taught.
- Fulfillment — the moat you can touch. Amazon spent $109.1B on fulfillment in FY2025 (~15.2% of net sales); FBA attaches third-party inventory to that network, deepening both the flywheel and seller-services economics. Logistics is the e-commerce cost line the way COGS is the store's.
- The price posture: EDLP and Get Big Fast (orbit, Stone). Everyday-low-prices (the Costco lesson: cut ads, fund price) versus promo-driven retail; and the scale-first land-grab that trades near-term profit for the flywheel's mass.
- Prime and the membership model (orbit). Membership (Prime, Costco, RH) buys perks and lock-in that feed the flywheel — not ★G294's SaaS subscription, where the subscription is the product itself. Amazon's FY2025 $68.6B advertising-services revenue is a high-margin line that rides the same traffic machine — platform economics back-linked to IT, not re-taught here as a separate retail-media KPI.
- The honest Amazon ledger (the boundary, quantified). FY2025: $716.9B net sales, of which AWS is $128.7B of revenue but $45.6B of the $80.0B operating income — the retail flywheel builds the empire, the platform half funds it. AWS is one sentence here (★G295); the split is the GICS-boundary lesson.
- Where the physical store fits — broadline and specialty retail still dominate volume; their reinvention under e-commerce pressure is Z5.2's story, and the apex predators frame (Stephens: Amazon/Alibaba/JD/Walmart) previews there.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G297` The multi-sided platform (Z3.1) *(module: Information Technology (Sector))* — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]
- → `G298` Network effects (Z3.1) *(module: Information Technology (Sector))* — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]
- → `G295` Cloud computing & the hyperscalers (Z2.1) *(module: Information Technology (Sector))* — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]
- → `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `G294` SaaS & the subscription model (Z2.1) *(module: Information Technology (Sector))* — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]
- → `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]
- → `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]
- → `sector-consumer-discretionary.z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators — “★G297 / ★G298 / ★G295 (the platform half — homed in IT, back-linked) · sector-information-technology.z1.1 (the Amazon boundary) · ★G294 (the subscription one-liner) · Z3.2 (the negative operating cycle & inventory) · Z3.1 (how store-retail keeps score) · Z5.2 (the store's next life).” [INFERRED type: causal, prerequisite / foundation, contrast / boundary]

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points; `sector-consumer-discretionary.z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators; `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between

**Real-world layer (DOCUMENTED):** Amazon FY2025 10-K (net sales by activity, fulfillment, AWS mix); Stone Everything Store flywheel / 1P–3P / FBA.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win (zone_order)

#### `sector-consumer-discretionary.z2.2` — Brands, Apparel & Durables: Selling the Label, Not Just the Thing

- local ID `Z2.2` · tag `global` · home of `G316` Direct-to-consumer (DTC) & channel mix (Z2.2)
- **Quick definition (DOCUMENTED):** Consumer Durables & Apparel companies make and brand their own goods — sneakers, handbags, appliances, furniture. Their defining choice is channel mix: sell wholesale (through retailers, for reach) or direct-to-consumer (own stores + digital, for margin, data, and control of the brand experience).

**Explainer (DOCUMENTED):**

- The business model in one line: manufacture (usually outsourced), brand (the actual asset — Z3.4), distribute (the choice this node teaches). The margin lives in the label: the product costs dollars, the meaning commands the price (Trading Up's Belvedere-vs-Absolut arithmetic).
- DTC, defined (★G316). Selling through your own channels — branded stores and e-commerce — instead of (or alongside) wholesale. The trade: DTC captures the retail markup and the customer relationship, but takes on the retailer's burdens — stores, inventory risk, traffic generation. Wholesale rents someone else's traffic at the cost of the margin and the shelf.
- The exhibit (Nike, FY2025). NIKE Direct $18.8B (~42% of brand revenue) vs wholesale $25.9B — and the year shows the model's risk: Direct fell 13% (digital −20%), gross margin compressed 190 bps on discounts, channel mix, and obsolescence reserves. Channel mix is a lever, not a free lunch; the DTC pivot is a strategy debate, not a settled law.
- Durables — the trade-up exhibit (orbit, Trading Up). The home chapters (Whirlpool's Duet shattering the $1,000 appliance ceiling; Williams-Sonoma) show premiumization working in the sector's biggest-ticket goods — the demand structure Z3.3 formalizes. Era flag: book-era numbers; the mechanism, not the data, is the cargo (GAP registered at Z3.3).
- Two boundary clauses. This DTC is the product channel — not wealth-management.z5.3's direct-to-consumer advice channel. And the auto industry's "direct sales" fight (Z2.4) is this same channel question wearing dealer-franchise law — a legally distinct cousin.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head — “Z3.4 / ★G321 (the brand — the asset this model monetizes) · Z3.3 / ★G320 (premiumization — durables as the exhibit) · Z3.2 (channel mix is a first-order margin driver, and inventory risk follows the channel) · Z2.4 (the dealer-franchise cousin of the channel question).” [INFERRED type: causal]
- → `G321` Brand equity & differentiation (Z3.4) — “Z3.4 / ★G321 (the brand — the asset this model monetizes) · Z3.3 / ★G320 (premiumization — durables as the exhibit) · Z3.2 (channel mix is a first-order margin driver, and inventory risk follows the channel) · Z2.4 (the dealer-franchise cousin of the channel question).” [INFERRED type: causal]
- → `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — “Z3.4 / ★G321 (the brand — the asset this model monetizes) · Z3.3 / ★G320 (premiumization — durables as the exhibit) · Z3.2 (channel mix is a first-order margin driver, and inventory risk follows the channel) · Z2.4 (the dealer-franchise cousin of the channel question).” [INFERRED type: causal]
- → `G320` Trading up, trading down & death in the middle (Z3.3) — “Z3.4 / ★G321 (the brand — the asset this model monetizes) · Z3.3 / ★G320 (premiumization — durables as the exhibit) · Z3.2 (channel mix is a first-order margin driver, and inventory risk follows the channel) · Z2.4 (the dealer-franchise cousin of the channel question).” [INFERRED type: causal]
- → `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points — “Z3.4 / ★G321 (the brand — the asset this model monetizes) · Z3.3 / ★G320 (premiumization — durables as the exhibit) · Z3.2 (channel mix is a first-order margin driver, and inventory risk follows the channel) · Z2.4 (the dealer-franchise cousin of the channel question).” [INFERRED type: causal]
- → `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector — “Z3.4 / ★G321 (the brand — the asset this model monetizes) · Z3.3 / ★G320 (premiumization — durables as the exhibit) · Z3.2 (channel mix is a first-order margin driver, and inventory risk follows the channel) · Z2.4 (the dealer-franchise cousin of the channel question).” [INFERRED type: causal]

**Referenced by (DERIVED):** 5 node(s) — `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector; `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points; `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle; `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head

**Real-world layer (DOCUMENTED):** Nike FY2025 10-K (NIKE Direct vs wholesale, gross margin bridge); Trading Up durables chapters (era-stamped).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics (zone_order)

#### `sector-consumer-discretionary.z2.3` — Restaurants & Hotels: The Franchise Machine

- local ID `Z2.3` · tag `global` · home of `G317` The franchise model (Z2.3)
- **Quick definition (DOCUMENTED):** Consumer Services sells experiences — meals, rooms, leisure — and its signature structure is the franchise model: the brand owner licenses its format to operators who put up the capital, and collects royalties and fees off their revenue. One brand, two businesses: operating units (own the sales and the costs) and franchising them (own a fee stream).

**Explainer (DOCUMENTED):**

- The model, defined (★G317). Company-operated units book full revenue and full costs; franchised/licensed units book only the royalty and fees — lower revenue, higher margin, substantially less capital than company-operated units. Franchising converts a restaurant or hotel company toward recurring, capital-light royalty and fee streams — still exposed to franchisee sales, closures, contract terms, and brand health.
- The exhibit pair. Starbucks (FY2025): 21,514 company-operated (52%) vs 19,476 licensed (48%) stores — yet company-operated stores are 83% of revenue and licensed only 12%, the accounting asymmetry that makes mix-reading essential (licensed: lower gross-margin line, higher operating-margin economics). Marriott (2025): the full asset-light endgame — franchise fees $3.3B + base $1.3B + incentive $0.8B = gross fees $5.4B, against a $26.2B top line of which $19.2B is cost-reimbursement pass-through (huge revenue, thin economics — the optics trap Z4.2 deepens). "System-wide sales" as a single QSR KPI is thin in the Starbucks pull — flagged, not faked (GAP).
- Hotels keep their own score (orbit, back-linked). RevPAR = occupancy × ADR (Marriott systemwide US/Canada 2025: $132.35 = 69.5% × $190.33) — the lodging cousin of retail's traffic and ticket (Z3.1). The property-side machinery — occupancy as a leasing concept, hotels as an asset class — is Real Estate's territory (★G230, `real-estate.z2.2`); this node reads the KPIs, RE owns the real estate. The OTA layer (Booking-style gross bookings and take rates) is a named absence (GAP).
- The fee-machine kinship. Asset-light fee streams on other people's assets is a pattern the corpus already teaches in finance form — `sector-financials.z2.3`'s fee machines — pointed at, not re-derived.
- The homonym. This franchise — the licensed store, and Z2.4's franchised dealer — is not ★G196's research franchise (an analyst's reputation asset), nor the deposit franchise in `sector-financials.z2.1`'s title (a bank's sticky funding base). Formal pair with G196; prose clauses for the rest.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G196` The research franchise & analyst rankings (the II survey) *(module: Equity Research)* — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).” [INFERRED type: causal, mathematical, prerequisite / foundation, contrast / boundary]
- → `real-estate.z2.2` Branch: The Traditional Sectors *(module: Real Estate)* — (no author note could be attributed to this link)
- → `G230` Leasing & occupancy *(module: Real Estate)* — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).” [INFERRED type: causal, mathematical, prerequisite / foundation, contrast / boundary]
- → `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).” [INFERRED type: causal, mathematical, prerequisite / foundation, contrast / boundary]
- → `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).” [INFERRED type: causal, mathematical, prerequisite / foundation, contrast / boundary]

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric; `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote

**Real-world layer (DOCUMENTED):** Starbucks FY2025 10-K (company-operated vs licensed mix); Marriott FY2025 10-K (fee stack, cost reimbursement, systemwide RevPAR).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — OTA gross bookings/take rates thin; Starbucks system-wide-sales/restaurant KPI depth thin. (needed source: Booking Holdings filing and/or stronger restaurant-franchise disclosure)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing (zone_order)

#### `sector-consumer-discretionary.z2.4` — Automobiles: The Hardest Business in the Sector

- local ID `Z2.4` · tag `core`
- **Quick definition (DOCUMENTED):** Automobiles & Components is the sector's heavy industry: capital-intensive, low-margin, brutally cyclical manufacturing with a century-long graveyard of failed entrants — currently being torn open by the EV transition and by one company (Tesla) that trades like it belongs in a different sector.

**Explainer (DOCUMENTED):**

- Why making cars is hard (Ludicrous, Ch. 3–5, 14). Billions in plant before the first sale; single-digit-ppm quality norms colliding with tolerance stack-ups; demand that evaporates in recessions while the fixed costs stay (the big-ticket deferral of Z1.2 at maximum strength). Over a thousand defunct US automakers is the base rate a new entrant faces.
- The EV disruption, honestly scoped. Tesla's arc — the Master-Plan product ladder (sports car funds the affordable car), production hell (automation and new-factory learning curves increasing chaos before reducing cost), Gigafactory vertical integration (insourcing the battery), and the Autopilot/software narrative that overlays a tech valuation on a manufacturer (the Z4.1 exhibit). Charging networks and swap experiments as product adjuncts.
- Distribution is a legal battlefield (orbit, episodic in-source). Factory direct sales vs the franchised-dealer system — state dealer-franchise laws vs the DTC logic of Z2.2, the same channel question wearing statute. The dealer franchise is the third live sense of "franchise."
- The cyclical-valuation hook. Autos are the sector's clearest case for mid-cycle discipline — never capitalize peak SAAR earnings — which is ★G310's machinery, applied in Z4.1, not re-taught here.
- One acronym clause. In this node "EV" is the electric vehicle; in Z4.1 it's ★G25 enterprise value. Both appear in one analysis of Tesla, deliberately.
- What this node refuses to fake. ICE OEM cost curves, dealer-network P&L at scale, captive-finance arms, and post-2019 industry depth are not taught from general knowledge — the source set doesn't cover them (the GAP below), and the honest node teaches what's grounded and names what isn't.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1) *(module: Energy (Sector))* — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).” [INFERRED type: causal, mathematical]
- → `G237` The business cycle (Z1.6) *(module: Macro & Economics)* — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).” [INFERRED type: causal, mathematical]
- → `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).” [INFERRED type: causal, mathematical]
- → `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).” [INFERRED type: causal, mathematical]
- → `G317` The franchise model (Z2.3) — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).” [INFERRED type: causal, mathematical]
- → `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).” [INFERRED type: causal, mathematical]

**Referenced by (DERIVED):** 3 node(s) — `sector-consumer-discretionary.z1.1` What Consumer Discretionary Sells: The Want, Not the Need; `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing; `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring

**Real-world layer (DOCUMENTED):** Niedermeyer Ludicrous (Tesla/EV, production hell, VI, direct-sales conflict, software overlay); auto GAP explicit.

**Inline source citations (DERIVED from the text):** Ludicrous Ch. 3–5, 14

**Recorded gaps (DOCUMENTED):**

- `source` — ICE OEM, scaled dealer, captive finance, post-2019 thin. (needed source: GM or Ford 10-K plus current industry/OEM material)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine (zone_order); `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing (connects_to_hint)

### Zone 3 — The Scoreboard & the Consumer's Head

#### `sector-consumer-discretionary.z3.1` — Comps: The Sector's Heartbeat Metric

- local ID `Z3.1` · tag `global` · home of `G318` Comparable store sales ("comps") (Z3.1)
- **Quick definition (DOCUMENTED):** Comparable store sales ("comps," same-store sales) measure growth at stores open past a threshold (commonly ~13 months) — stripping out new-store openings to reveal whether the existing business is actually growing. It is the retailer's heartbeat, and it decomposes into traffic and ticket: how many customers came, and what each spent.

**Explainer (DOCUMENTED):**

- Why comps exists (★G318). A retailer can grow revenue forever by opening stores while every existing store quietly shrinks — comps is the metric that catches it. It separates demand growth from footprint growth, which is why it anchors the growth algorithm in Z4.1.
- The decomposition is the diagnosis. Starbucks FY2025: North America comparable-store sales were down 2%, driven by transactions down 4% and average ticket up 2% — fewer customers, paying more. The two components tell different stories (traffic is demand/brand health; ticket is pricing/mix), and the same print with reversed components would mean the opposite thesis. This is ★G192/★G193's KPI-before-EPS discipline with the sector's own instrument.
- Every filer defines its own comp base — inclusion thresholds, FX treatment, remodels, digital attribution all vary (Nike's Direct-store comps −1% under its definition) — so the footnote is part of the metric (deepened in Z4.2).
- The metric travels. Restaurants and retail use comps directly; lodging runs the same logic as comparable-property RevPAR = occupancy × ADR (Z2.3) — occupancy is lodging's traffic, ADR its ticket. One decomposition family, three industries.
- The collision, defused. These comps are a demand metric. ★G88's "comps" (comparable-companies analysis) and ★G89's "deal comps" are valuation methods — peer multiples and precedent transactions. A retail analyst genuinely uses both in one sentence ("run comps on the comps"); the formal disambiguation family lands here.
- ER's contrast, fulfilled: this node plus Z3.2 is exactly the "same-store sales, traffic, and margin" the hub has named since M8.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G88` Comparable companies analysis ("comps") *(module: Investment Banking)* — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `G89` Precedent transactions analysis ("deal comps") *(module: Investment Banking)* — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `G191` Critical factors (the stock's swing factors) *(module: Equity Research)* — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `G192` The quarterly earnings cycle (the print, the call, the update) *(module: Equity Research)* — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `G193` The earnings surprise & company guidance *(module: Equity Research)* — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ *(module: Equity Research)* — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 3 node(s) — `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics; `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine; `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap

**Real-world layer (DOCUMENTED):** Starbucks FY2025 NA comps −2% (transactions −4%, ticket +2%); Nike Direct-store comps −1%; lodging RevPAR analogy.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector (zone_order); `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine (connects_to_hint)

#### `sector-consumer-discretionary.z3.2` — Margin & Inventory: The Retail P&L's Two Pressure Points

- local ID `Z3.2` · tag `global` · home of `G319` Retail inventory & the cash cycle (Z3.2)
- **Quick definition (DOCUMENTED):** A consumer company's health reads through two linked gauges: gross margin (what survives after the cost of the goods — the report card of brand strength, channel mix, and discipline) and inventory (the stock of goods whose turns, markdowns, and obsolescence drive that margin — and whose management is the sector's classic failure mode).

**Explainer (DOCUMENTED):**

- Margin as a verdict, not a line. Nike FY2025: gross margin 42.7%, down 190 bps — the filing's own causes: discounts, channel mix, obsolescence reserves. Every driver is a decision or a demand fact; margin is where brand power (Z3.4), channel choice (Z2.2), and inventory discipline all get graded at once. Operating margin adds the cost of running the fleet (Starbucks: 7.9%, down 710 bps — the fixed-cost store base amplifying a comp decline). Amazon's honest footnote: it tells you itself that segment operating income is its meaningful lens, not gross margin — read companies in their own accounting dialect. (Gross margin is deliberately not minted — it's corpus-generic accounting; the retail inventory discipline is the sector's own science, and that's the global ★G319.)
- Inventory — the sector's inventory science. Turns (how fast stock converts to sales), markdowns (the price you pay to move a buying mistake), obsolescence reserves (fashion ages; Nike holds $7.5B of inventory against exactly that clock), shrink. Stone's early-Amazon toy write-offs are the canonical cautionary tale: in retail, being wrong about demand doesn't just miss revenue — it sits in a warehouse depreciating.
- The cash cycle — and the negative operating cycle. Cash conversion = days of inventory + receivables − payables. Scale retail's superpower (Stone, Ch. 2): turn inventory before paying suppliers and customers' cash funds the growth — the negative operating cycle that let Amazon expand on its vendors' float. The flywheel's balance-sheet trick.
- Inventory as collateral (the credit hook). Retail's asset-based lending borrows against the inventory itself — ★G76's borrowing base with merchandise in the box; deepened with the credit reading in Z4.2.
- Working-capital kinship. ★G31 is the deal-closing working-capital peg in PE; this node is the sector application of those same working-capital mechanics to retail inventory and the cash cycle — operating turns, markdowns, and float — not a separate concept family.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G31` Working capital *(module: Private Equity)* — “★G31 (retail inventory/cash cycle is sector application of WC mechanics) · ★G76 (inventory as a borrowing base — retail ABL) · Z2.2 (channel mix and DTC's inventory risk) · Z2.1 (the negative operating cycle at flywheel scale) · Z3.4 (margin as brand power's paper trail) · Z4.2 (reserves, markdown timing & the footnotes).” [INFERRED type: causal, mechanism, application]
- → `G76` Borrowing base *(module: Private Credit)* — “★G31 (retail inventory/cash cycle is sector application of WC mechanics) · ★G76 (inventory as a borrowing base — retail ABL) · Z2.2 (channel mix and DTC's inventory risk) · Z2.1 (the negative operating cycle at flywheel scale) · Z3.4 (margin as brand power's paper trail) · Z4.2 (reserves, markdown timing & the footnotes).” [INFERRED type: causal, mechanism, application]
- → `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing — “★G31 (retail inventory/cash cycle is sector application of WC mechanics) · ★G76 (inventory as a borrowing base — retail ABL) · Z2.2 (channel mix and DTC's inventory risk) · Z2.1 (the negative operating cycle at flywheel scale) · Z3.4 (margin as brand power's paper trail) · Z4.2 (reserves, markdown timing & the footnotes).” [INFERRED type: causal, mechanism, application]
- → `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics — “★G31 (retail inventory/cash cycle is sector application of WC mechanics) · ★G76 (inventory as a borrowing base — retail ABL) · Z2.2 (channel mix and DTC's inventory risk) · Z2.1 (the negative operating cycle at flywheel scale) · Z3.4 (margin as brand power's paper trail) · Z4.2 (reserves, markdown timing & the footnotes).” [INFERRED type: causal, mechanism, application]
- → `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head — “★G31 (retail inventory/cash cycle is sector application of WC mechanics) · ★G76 (inventory as a borrowing base — retail ABL) · Z2.2 (channel mix and DTC's inventory risk) · Z2.1 (the negative operating cycle at flywheel scale) · Z3.4 (margin as brand power's paper trail) · Z4.2 (reserves, markdown timing & the footnotes).” [INFERRED type: causal, mechanism, application]
- → `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote — “★G31 (retail inventory/cash cycle is sector application of WC mechanics) · ★G76 (inventory as a borrowing base — retail ABL) · Z2.2 (channel mix and DTC's inventory risk) · Z2.1 (the negative operating cycle at flywheel scale) · Z3.4 (margin as brand power's paper trail) · Z4.2 (reserves, markdown timing & the footnotes).” [INFERRED type: causal, mechanism, application]

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics; `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing; `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head; `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote

**Real-world layer (DOCUMENTED):** Nike FY2025 gross margin 42.7% (−190 bps), inventories $7.5B; Starbucks operating margin 7.9%; Stone negative operating cycle.

**Inline source citations (DERIVED from the text):** Stone Ch. 2

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric (zone_order); `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics (connects_to_hint); `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing (connects_to_hint)

#### `sector-consumer-discretionary.z3.3` — The Polarized Consumer: Trading Up, Trading Down & the Dying Middle

- local ID `Z3.3` · tag `global` · home of `G320` Trading up, trading down & death in the middle (Z3.3)
- **Quick definition (DOCUMENTED):** Discretionary spending doesn't cut evenly — consumers trade up in the few categories they care about (paying real premiums for "New Luxury" goods within middle-class reach) while trading down everywhere else to fund it. The result is the sector's demand-structure law: the premium and value poles grow, and the middle dies.

**Explainer (DOCUMENTED):**

- Trading up (Silverstein & Fiske) — ★G320. Middle-market consumers pay 20–200% premiums in chosen categories — breaking the classical price-volume curve (high price and high volume). "New Luxury" comes in three types, folded here as orbit vocabulary: accessible superpremium (the $28 vodka), Old-Luxury brand extensions (the entry Mercedes), and masstige (prestige at a mass price point).
- Rocketing and the funded trade-down. The same household buys the $3,000 golf clubs and shops at the discounter — selective intensity in 2–3 categories, ruthless value elsewhere. The trade-down is not weakness; it's the funding mechanism of the trade-up.
- The benefit ladder (orbit). Winners ladder technical → functional → emotional benefits — the product has to actually be better and mean something. Emotional-only Old Luxury gets dethroned when the technical rungs rot (the book's Cadillac autopsy — a Z2.4 rhyme).
- Death in the middle — the strategic law. Positioned between the poles = squeezed by both. This is the sector's map of who dies: the mid-tier department store, the unremarkable mid-price brand. For an investor, where a company sits on the polarization is often the thesis itself — premium and discount can both work; the middle is where retailers go to die.
- The cycle interaction. Downturns accelerate polarization — the wallet shrinks, the rocketing gets more selective, the trade-down deepens (Z5.1's mood-ring read; Stephens's crisis-shopping psychology as the pandemic-era echo).
- Why this global and not five. Masstige, rocketing, the benefit ladder, apostles — all real vocabulary, all folded into this one home rather than minted.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win — “Z1.2 / ★G314 (the discretionary wallet doing the rocketing) · Z3.4 / ★G321 (the brand is how you trade someone up) · Z2.2 (durables & apparel — the exhibit categories) · Z5.1 (downturns sharpen the poles).”
- → `G314` Discretionary demand (wants vs. needs) (Z1.2) — “Z1.2 / ★G314 (the discretionary wallet doing the rocketing) · Z3.4 / ★G321 (the brand is how you trade someone up) · Z2.2 (durables & apparel — the exhibit categories) · Z5.1 (downturns sharpen the poles).”
- → `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head — “Z1.2 / ★G314 (the discretionary wallet doing the rocketing) · Z3.4 / ★G321 (the brand is how you trade someone up) · Z2.2 (durables & apparel — the exhibit categories) · Z5.1 (downturns sharpen the poles).”
- → `G321` Brand equity & differentiation (Z3.4) — “Z1.2 / ★G314 (the discretionary wallet doing the rocketing) · Z3.4 / ★G321 (the brand is how you trade someone up) · Z2.2 (durables & apparel — the exhibit categories) · Z5.1 (downturns sharpen the poles).”
- → `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing — “Z1.2 / ★G314 (the discretionary wallet doing the rocketing) · Z3.4 / ★G321 (the brand is how you trade someone up) · Z2.2 (durables & apparel — the exhibit categories) · Z5.1 (downturns sharpen the poles).”
- → `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “Z1.2 / ★G314 (the discretionary wallet doing the rocketing) · Z3.4 / ★G321 (the brand is how you trade someone up) · Z2.2 (durables & apparel — the exhibit categories) · Z5.1 (downturns sharpen the poles).”

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win; `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing; `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head; `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring

**Real-world layer (DOCUMENTED):** Trading Up (Silverstein & Fiske) — mechanisms durable, numbers era-stamped 2003–08.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — Trading Up mechanisms retained, quantitative evidence primarily 2003-08. (needed source: contemporary premiumization/trade-down/polarization evidence)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points (zone_order); `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win (connects_to_hint); `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing (connects_to_hint)

#### `sector-consumer-discretionary.z3.4` — Brand: The Asset You Build in the Customer's Head

- local ID `Z3.4` · tag `global` · home of `G321` Brand equity & differentiation (Z3.4)
- **Quick definition (DOCUMENTED):** Brand equity is the economic asset a company builds in customers' heads — the accumulated meaning that lets a product command a premium, hold traffic, and survive a bad season. In a sector where the customer can always defer or substitute, brand is a core productive asset, and differentiation is the craft of building one that the competitive herd can't copy.

**Explainer (DOCUMENTED):**

- Brand as an asset, not an ad (★G321). The sneaker costs dollars to make; the swoosh commands the price. Brand power's paper trail runs through the module's own gauges: pricing power → gross margin (Z3.2); loyalty → traffic (Z3.1); premium positioning → the trade-up (Z3.3). An intangible with a P&L signature.
- Why differentiation decays (Moon's diagnosis). The herd instinct: shared metrics and positioning maps make competitors converge; the augmentation treadmill adds features until every offering blurs (heterogeneous homogeneity — dozens of SKUs, no real choice); customers respond with category blur — loyalty erodes to the category level. Being "better" on the shared scorecard is how brands become invisible.
- The escape typology (Moon). Reverse brands subtract what the category over-added (Google's empty page, IKEA's absent services); breakaway brands reclassify the offering so the evaluation criteria change (Swatch: watch → fashion accessory; Cirque: circus → theater); hostile brands draw a line some customers won't cross and gain identity heat from the refusal (Red Bull, MINI). Difference, not incremental betterness, is what re-earns attention.
- Brand and durable advantage — the line held. Brand can be one source of durable competitive advantage in consumer businesses — but ★G321 claims the asset (brand equity and differentiation), not the corpus-wide "moat" concept, which remains deliberately unhomed (`MIGRATION_DEFECTS` §G #16, OPEN). Tech's version of a related advantage question is often answered by network effects (★G298) — a cross-sector contrast worth one bullet, not a family that resolves moat.
- Purpose, archetypes & apostles (orbit). Stephens's ten retail archetypes and purpose-as-positioning; Silverstein's apostles (the passionate few who seed demand) — the practitioner layer folded here.
- The staples seam (stated). Brand arguably matters even more where purchases repeat weekly — when the Consumer Staples module is built, it back-links this global rather than re-homing it.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — “Z3.3 (polarization — brand is the trade-up's engine) · Z3.2 (margin — brand power's report card) · Z2.2 (the brand-manufacturer model) · ★G298 / sector-information-technology.z3.1 (the other sector's durable-advantage machinery — contrast, not family) · Z4.1 (what you're often actually valuing).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points — “Z3.3 (polarization — brand is the trade-up's engine) · Z3.2 (margin — brand power's report card) · Z2.2 (the brand-manufacturer model) · ★G298 / sector-information-technology.z3.1 (the other sector's durable-advantage machinery — contrast, not family) · Z4.1 (what you're often actually valuing).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing — “Z3.3 (polarization — brand is the trade-up's engine) · Z3.2 (margin — brand power's report card) · Z2.2 (the brand-manufacturer model) · ★G298 / sector-information-technology.z3.1 (the other sector's durable-advantage machinery — contrast, not family) · Z4.1 (what you're often actually valuing).” [INFERRED type: contrast / boundary]
- → `G298` Network effects (Z3.1) *(module: Information Technology (Sector))* — “Z3.3 (polarization — brand is the trade-up's engine) · Z3.2 (margin — brand power's report card) · Z2.2 (the brand-manufacturer model) · ★G298 / sector-information-technology.z3.1 (the other sector's durable-advantage machinery — contrast, not family) · Z4.1 (what you're often actually valuing).” [INFERRED type: contrast / boundary]
- → `sector-information-technology.z3.1` Platform Economics: Network Effects & Winner-Take-Most *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “Z3.3 (polarization — brand is the trade-up's engine) · Z3.2 (margin — brand power's report card) · Z2.2 (the brand-manufacturer model) · ★G298 / sector-information-technology.z3.1 (the other sector's durable-advantage machinery — contrast, not family) · Z4.1 (what you're often actually valuing).” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 6 node(s) — `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win; `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing; `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points; `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle; `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `sector-consumer-discretionary.z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators

**Real-world layer (DOCUMENTED):** Moon Different (herd, augmentation treadmill, reverse/breakaway/hostile); brand as P&L-visible asset — moat concept left OPEN.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle (zone_order); `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing (connects_to_hint); `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points (connects_to_hint)

### Zone 4 — The Analyst's Layer

#### `sector-consumer-discretionary.z4.1` — Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap

- local ID `Z4.1` · tag `core`
- **Quick definition (DOCUMENTED):** The standard toolkit works here — but the sector's valuation discipline is decomposition: growth must be split into new units and comps (because they carry opposite information about durability), cyclical earnings must be normalized (never capitalize the peak), and much of the enterprise value is often the brand or a fee stream rather than the operations in front of you.

**Explainer (DOCUMENTED):**

- The fourth dialect. Financials: the tools break. IT: the inputs mislead. Energy: normalize the cycle. Consumer: the tools work, but the growth lies unless decomposed — a 20%-growth retailer whose comps are negative is a shrinking business wearing an expansion.
- The growth algorithm. Approximately, (1 + revenue growth) ≈ (1 + unit/footprint growth) × (1 + comparable-sales growth) — unit/footprint growth plus comps plus their interaction; closures, partial-year openings, mix, acquisitions, and FX can make reported growth differ from that sketch, so it is not an exact identity. Unit growth is bought (capex + a saturation ceiling); comps are earned (demand). The analyst's real object is the incremental unit's economics — the cash-on-cash return of the next store/restaurant (build cost vs mature unit volumes: the fast-casual arithmetic of an $800k build-out against $1.75M store sales) — and the honest terminal value rests on comps, because unit growth always ends. (The vocabulary rhymes with `venture-capital.z3.4`'s unit economics — back-linked, not re-derived.)
- The cyclical trap (★G310, applied). Consumer cyclicals — autos and durables loudest — look cheapest at the peak: record earnings compress the multiple exactly when they're least sustainable. Mid-cycle earnings discipline is Energy's mint doing cross-sector work; this is the module's Z4 duplication guard in action (the machinery lives at ★G310 and ER Z3.7–3.8; only the consumer application is taught here).
- Valuing the fee stream and the brand. Franchise royalties (Z2.3) are recurring, capital-light fee streams that often command richer multiples than owned-unit earnings — still exposed to franchisee sales, closures, contract terms, and brand health — and for brand companies, enterprise value (★G25) is substantially ★G321. Internally generated brand erosion normally shows up through weaker demand, pricing, margins, and cash flows; acquired brands, goodwill, and identifiable intangibles may require impairment testing under the applicable accounting rules — not every brand stumble auto-impairs on the books.
- The Tesla problem (the boundary case as a valuation lesson). A capital-intensive manufacturer (Z2.4) priced on a software/autonomy narrative — the story-vs-numbers tension Damodaran's young/money-losing-firm lanes formalize. Not resolved here; taught as the sector's standing exhibit of GICS-label vs economics inside a valuation. (EV here = ★G25 enterprise value; in Z2.4 "EV" also means electric vehicle.)
- The toolkit itself — ★G87–★G95, ★G24–★G27, multiples craft at `equity-research.z3.7–3.8` — back-linked wholesale, per the guard.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 *(module: Information Technology (Sector))* — (no author note could be attributed to this link)
- → `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels *(module: Energy (Sector))* — (no author note could be attributed to this link)
- → `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1) *(module: Energy (Sector))* — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `G87` The valuation toolkit / "the three methodologies" *(module: Investment Banking)* — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `G88` Comparable companies analysis ("comps") *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G89` Precedent transactions analysis ("deal comps") *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G90` Discounted Cash Flow (DCF) *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G91` WACC (Weighted Average Cost of Capital) *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G92` Unlevered Free Cash Flow (UFCF) *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G93` Terminal value *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G94` Valuation football field *(module: Investment Banking)* — (no author note could be attributed to this link)
- → `G95` Equity Value ↔ Enterprise Value bridge *(module: Investment Banking)* — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `G24` EBITDA *(module: Private Equity)* — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `G25` Enterprise Value (EV) *(module: Private Equity)* — (no author note could be attributed to this link)
- → `G26` Equity Value *(module: Private Equity)* — (no author note could be attributed to this link)
- → `G27` Valuation multiples *(module: Private Equity)* — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `equity-research.z3.7` Valuation — The Toolkit, Reused *(module: Equity Research)* — (no author note could be attributed to this link)
- → `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple *(module: Equity Research)* — (no author note could be attributed to this link)
- → `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction *(module: Venture Capital)* — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- → `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector; `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric; `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head; `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote

**Real-world layer (DOCUMENTED):** Growth decomposition (units × comps, approximate identity); ★G310 cyclical trap; franchise fee multiples; Tesla GICS-vs-economics exhibit.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head (zone_order); `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine (connects_to_hint); `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric (connects_to_hint)

#### `sector-consumer-discretionary.z4.2` — Reading the Books: Leases, Franchises & the Credit Footnote

- local ID `Z4.2` · tag `core`
- **Quick definition (DOCUMENTED):** The sector's financial statements have three signature reading problems — the store fleet is an economically debt-like lease obligation, franchise accounting inflates top lines with pass-through, and inventory accounting hides judgment calls — and its credit analysis is the standard corporate template run on cycle-adjusted, lease-adjusted inputs.

**Explainer (DOCUMENTED):**

- Leases are the fixed obligation you almost didn't see. A 2,000-store fleet is a tower of economically debt-like fixed obligations that must be considered in leverage and fixed-charge analysis — fixed charges against cyclical revenue (Z1.2's deferral option working against the tenant). They are not legally or structurally identical to funded debt, but lease-adjusted leverage is the sector's credit arithmetic, and the lease burden is the recurring engine of retail bankruptcies: the sales leave, the rent doesn't. (The store-as-lease is the tenant's side of what Real Estate teaches from the landlord's side — `real-estate.z2.2`.)
- Franchise accounting — read past the top line. Marriott's $26.2B revenue contains $19.2B of cost reimbursements (pass-through with near-zero economics); the business is the $5.4B gross-fee stack (franchise + base + incentive), netted for contract amortization. Starbucks' 83%-of-revenue company-operated mix vs 48%-of-stores licensed is the same lesson smaller: revenue mix ≠ store mix ≠ profit mix. The analyst re-cuts the statements to the fee stream Z4.1 values — recurring capital-light royalties still exposed to franchisee sales, closures, contract terms, and brand health.
- Inventory's judgment calls. Obsolescence reserves (Nike's clock on $7.5B of fashion), markdown timing as an earnings lever, and each filer's self-defined comp base (Z3.1) — the footnotes where retail managements exercise discretion.
- The credit footnote (D4 — the FI Z4.8 handshake, weighted back-link, two bullets). (1) Consumer credit runs FI's standard four-part corporate frame (`fixed-income.z4.8`, ★G74/★G34/★G275–★G277) — but on cycle-adjusted revenue (never underwrite peak comps) and lease-adjusted leverage (the adjustment above); the discretionary sector is where "the cycle" in credit work stops being abstract. (2) The sector's own structures, named not built: whole-business securitization — franchise royalty streams as bond collateral, the restaurant-brand specialty (one line) — and retail ABL on the inventory borrowing base (★G76, from Z3.2). This closes FI Z4.8's deferral for its fourth sector.
- Two forward seams, named. Consumer ABS (card/auto receivables — FI's world) and the consumer LBO (PE's classic sector: brand + cash flow + leverage — PE's LBO nodes are currently generic). Both get forward-seam notes elsewhere, not content here.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond *(module: Fixed Income)* — (no author note could be attributed to this link)
- → `G74` Coverage ratios *(module: Private Credit)* — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `G34` Covenant *(module: Private Equity)* — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `G275` Investment grade vs. high yield (the ratings divide) (Z4.3) *(module: Fixed Income)* — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `G276` Credit ratings & the rating agencies (Z4.2) *(module: Fixed Income)* — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) *(module: Fixed Income)* — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `G76` Borrowing base *(module: Private Credit)* — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `real-estate.z2.2` Branch: The Traditional Sectors *(module: Real Estate)* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]
- → `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).” [INFERRED type: causal, prerequisite / foundation]

**Referenced by (DERIVED):** 2 node(s) — `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine; `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points

**Real-world layer (DOCUMENTED):** Marriott cost-reimbursement optics; Starbucks company-operated vs licensed mix; lease-adjusted leverage; retail ABL / whole-business securitization named.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap (zone_order); `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine (connects_to_hint); `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points (connects_to_hint)

### Zone 5 — The Cycle & the Store's Next Life

#### `sector-consumer-discretionary.z5.1` — The Consumer Cycle: The Economy's Mood Ring

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** Because its demand is deferrable (★G314), Consumer Discretionary swings harder than the economy it rides — spending on wants is the first thing cut and among the first to return, making the sector the market's high-beta read on household confidence. The cycle itself is inherited machinery; this node teaches the sector's exposure to it and mints nothing.

**Explainer (DOCUMENTED):**

- The transmission chain. Jobs and wages → confidence and the wealth effect (home equity, portfolios) → the residual wallet → discretionary volumes. Each link amplifies: a mild income shock becomes a sharp discretionary contraction, loudest at the big ticket (autos, furniture, travel — Z2.4's beta).
- The credit amplifier. Much discretionary spending is borrowed — cards, auto loans, point-of-sale credit — so the credit cycle (★G255) gears the consumer cycle: easy credit pulls demand forward, tightening snaps it back. The mirror image sits in sector-financials.z3.2: their consumer loan losses are this sector's demand read from the lender's chair — one cycle, two dashboards.
- The dashboard. Retail sales, consumer confidence, unemployment — the indicator layer `macro-economics.z1.10` already classifies (retail sales is on its list by name). The sector's market behavior — early-cycle leader, risk-on proxy — and the discretionary-vs-staples rotation as the market's risk dial (the staples half is a wave-two seam, stated only).
- The machinery, inherited. The business cycle is `macro-economics.z1.6`/★G237; the sentiment pendulum ★G127; the credit cycle ★G255. Fourth consecutive sector to teach its cycle on the corpus's machinery and mint nothing.
- The pandemic as the two-in-one exhibit. COVID was simultaneously the sector's sharpest demand shock and a structural rewiring of how the survivors sell — the hinge into Z5.2 (Stephens's "wormhole": not a pause, a passage).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G237` The business cycle (Z1.6) *(module: Macro & Economics)* — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).” [INFERRED type: causal, mathematical, contrast / boundary]
- → `macro-economics.z1.6` The Business Cycle *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).” [INFERRED type: causal, mathematical, contrast / boundary]
- → `G255` The credit cycle (Z4.1) *(module: Macro & Economics)* — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).” [INFERRED type: causal, mathematical, contrast / boundary]
- → `macro-economics.z1.10` Economic Indicators (Leading, Coincident, Lagging) *(module: Macro & Economics)* — (no author note could be attributed to this link)
- → `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good? *(module: Financials (Sector))* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).” [INFERRED type: causal, mathematical, contrast / boundary]
- → `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).” [INFERRED type: causal, mathematical, contrast / boundary]
- → `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).” [INFERRED type: causal, mathematical, contrast / boundary]

**Referenced by (DERIVED):** 4 node(s) — `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win; `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector; `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle; `sector-consumer-discretionary.z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators

**Real-world layer (DOCUMENTED):** Cycle exposure on inherited Macro/Financials machinery; pandemic as demand-shock + channel-rewiring hinge.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote (zone_order); `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win (connects_to_hint); `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector (connects_to_hint); `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle (connects_to_hint)

#### `sector-consumer-discretionary.z5.2` — The Future of the Store: E-commerce, Omnichannel & the Apex Predators

- local ID `Z5.2` · tag `global` · home of `G322` Omnichannel & the post-digital store (Z5.2)
- **Quick definition (DOCUMENTED):** E-commerce permanently rewired retail's structure, and omnichannel is the surviving playbook: one customer relationship served across store, web, and phone as a single unified commerce system — with the physical store's job changing from distribution point to experience, media, and fulfillment node.

**Explainer (DOCUMENTED):**

- Omnichannel, defined against its buzzword (★G322). Channel-siloed retail organizes around the company's divisions; omnichannel organizes around the customer — buy anywhere, fulfill anywhere, return anywhere, one inventory truth. Alibaba's New Retail (Stephens/Zakkour: commerce + media + logistics + data as one ecosystem) is the maximal version, folded here as orbit.
- The apex predators. Amazon, Alibaba, JD, Walmart — scale platforms whose flywheels (★G315) compounded through the pandemic and against whom the honest strategy is not imitation: Stephens's answer is archetypal depth (Z3.4's orbit) and allegiance over dependence. The platform gravity underneath is ★G297/★G298 — back-linked, not re-taught.
- The store's new job. Store as media (foot traffic valued like impressions), as experience (Stephens's proposed metrics — experiences per square foot, sales per click — flagged as proposals, not standards), as fulfillment node (ship-from-store; the logistics convergence with Z2.1's fulfillment layer).
- The mall question belongs to Real Estate. Mall economics, anchor-tenant math, retail-to-industrial conversion, and e-commerce's property-market pressure are `real-estate.z2.1/z2.2`'s territory — this node reads the retailer's side of the same storefront and points across.
- The recency discipline. The mechanism (structural channel shift; the store's changing job) is grounded; the verdicts — mall mortality rates, permanent post-pandemic behavior claims, "majority digital by 2033" — are a Nov-2020 book's contested forecasts, deliberately untaught.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G297` The multi-sided platform (Z3.1) *(module: Information Technology (Sector))* — “★G297 / ★G298 (the platform gravity — IT's machinery) · Z2.1 / ★G315 (the flywheel that got here first) · real-estate.z2.2 (the storefront boundary — property side) · Z3.4 (archetypal depth as the counter-strategy) · Z5.1 (the pandemic hinge).” [INFERRED type: contrast / boundary]
- → `G298` Network effects (Z3.1) *(module: Information Technology (Sector))* — “★G297 / ★G298 (the platform gravity — IT's machinery) · Z2.1 / ★G315 (the flywheel that got here first) · real-estate.z2.2 (the storefront boundary — property side) · Z3.4 (archetypal depth as the counter-strategy) · Z5.1 (the pandemic hinge).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics — “★G297 / ★G298 (the platform gravity — IT's machinery) · Z2.1 / ★G315 (the flywheel that got here first) · real-estate.z2.2 (the storefront boundary — property side) · Z3.4 (archetypal depth as the counter-strategy) · Z5.1 (the pandemic hinge).” [INFERRED type: contrast / boundary]
- → `G315` The retail flywheel (Z2.1) — “★G297 / ★G298 (the platform gravity — IT's machinery) · Z2.1 / ★G315 (the flywheel that got here first) · real-estate.z2.2 (the storefront boundary — property side) · Z3.4 (archetypal depth as the counter-strategy) · Z5.1 (the pandemic hinge).” [INFERRED type: contrast / boundary]
- → `real-estate.z2.2` Branch: The Traditional Sectors *(module: Real Estate)* — (no author note could be attributed to this link)
- → `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head — “★G297 / ★G298 (the platform gravity — IT's machinery) · Z2.1 / ★G315 (the flywheel that got here first) · real-estate.z2.2 (the storefront boundary — property side) · Z3.4 (archetypal depth as the counter-strategy) · Z5.1 (the pandemic hinge).” [INFERRED type: contrast / boundary]
- → `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “★G297 / ★G298 (the platform gravity — IT's machinery) · Z2.1 / ★G315 (the flywheel that got here first) · real-estate.z2.2 (the storefront boundary — property side) · Z3.4 (archetypal depth as the counter-strategy) · Z5.1 (the pandemic hinge).” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 2 node(s) — `real-estate.z2.2` Branch: The Traditional Sectors; `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics

**Real-world layer (DOCUMENTED):** Stephens Resurrecting Retail (omnichannel / New Retail / apex predators) — mechanisms grounded, pandemic forecasts contested.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — durable omnichannel mechanisms vs contested pandemic forecasts. (needed source: current post-pandemic retail channel/store evidence)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring (zone_order); `sector-consumer-discretionary.z2.1` Retail & E-commerce: The Everything Store's Economics (connects_to_hint); `sector-consumer-discretionary.z3.4` Brand: The Asset You Build in the Customer's Head (connects_to_hint)
