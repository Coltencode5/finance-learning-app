# Module: Venture Capital (`venture-capital`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Venture Capital** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 43 nodes.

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
| Build order | 8 of 15 |
| Status / visibility | mapped / None |
| Zones | Z1 The Venture Ecosystem → Z2 Stages & Types → Z3 The Investment Process → Z4 Portfolio & Value-Add → Z5 Exits & the Firm |
| Zone nodes | 43 |
| Shared concepts homed here | 16 (G201–G216) |
| Explainer bullets | 209 |
| Nodes with a real-world layer | 0/43 |
| Nodes citing a source inline | 2/43 |
| Nodes with recorded gaps | 10/43 |
| Original node map | `legacy/markdown/Venture_Capital_Module_Node_Map.md` |
| Research dossier | none |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `venture-capital.z1.1` — **What Is Venture Capital?**:

> Venture capital is the financing of early-stage, high-risk, high-growth private companies in exchange for an equity stake, structured around the expectation that a handful of extraordinary winners will generate enough return to pay for many failures.

### 2.2 Original design intent — DOCUMENTED (frozen node map)

The introduction of the original node map `legacy/markdown/Venture_Capital_Module_Node_Map.md`, reproduced verbatim. It records the author's intent, scope and sources at design time; where it differs from the canonical JSON, the JSON wins (ADR-001).

*The eighth module in the asset-class series. Where Private Equity funds mature, cash-generative companies and applies leverage to extract value, Venture Capital funds the earliest, riskiest bets — the companies that do not yet exist as viable businesses, in the belief that a tiny number of outsized winners will pay for every failure. VC is the headwaters of the corporate lifecycle: it finances the startups that eventually IPO, become equity-research-covered public companies, and are held in the portfolios of asset managers and hedge funds. It is also PE's closest sibling, sharing almost its entire vocabulary of fund mechanics and deal structure — making it the most inheritance-heavy module yet built.*

---

##### A note on this module's sources and their character

This map is grounded in three canonical books, with a fourth as supplementary reference:

- **Feld & Mendelson, *Venture Deals*, 4th ed. (Wiley, 2019)** — THE term-sheet and cap-table mechanics spine. Every economic and control term in Zone 3 traces here: pre/post-money valuation and the founder arithmetic trap, the option pool and the pre-money shuffle, liquidation preferences (the two-component structure: the preference itself and participation), pay-to-play, anti-dilution (weighted average vs. full ratchet), board composition, protective provisions, and the convertible note. The book's organizing insight — that the term sheet has only two things that matter, **economics and control** — structures the entire Zone 3 treatment.
- **Kupor, *Secrets of Sand Hill Road* (Portfolio/Penguin, 2019)** — the LP/GP/fund and portfolio mechanics from the VC's chair, with the founder's perspective always in frame. Grounds: how LPs construct their allocations and why VC is the power-law asset class in those portfolios; how early-stage VCs evaluate (people → product → market); reserves and follow-on strategy; board governance and the board's legal duties; the mechanics of difficult financings (down rounds, recaps); and exits. The Yale endowment example — 77% annualized VC returns over twenty years, 16% allocation — is the sharpest illustration of why manager selection (★G156) matters above all else in this asset class.
- **Mallaby, *The Power Law* (Penguin Press, 2022)** — the conceptual organizing principle of the entire module. Grounds: the power-law return distribution (G201) as the empirical fact that dictates how venture is practiced; why the power law requires VCs to make non-obvious bets on what looks like bad ideas; the history of the asset class from ARD through Sequoia and a16z. The Kupor/Mallaby pairing is important — Kupor explains the mechanics, Mallaby explains why those mechanics exist.
- **Ramsinghani, *The Business of Venture Capital*, 3rd ed. (Wiley, 2021)** — comprehensive supplementary reference covering the art of raising a fund, structuring investments, portfolio management, and exits; provides additional context on deal flow, portfolio construction, and the LP relationship.

**Recency note / source gaps**: All three primary sources predate the 2021–22 venture boom and subsequent 2022–24 reset. The current cycle — the crossover retreat, the exit/liquidity drought, the AI-investment wave — is not covered. Flagged explicitly in Part 9 and at the relevant nodes.

---

##### How to read this map

| Element | What it means |
|---|---|
| **Zone** | One of five structural layers (the canonical five-zone template, identical across all modules). |
| **Node** | A single learning unit: `Z{zone}.{n}` plus a stable ID. |
| **★ GLOBAL (G*n*)** | A concept that lives in the **one shared glossary** spanning every module. Defined once, referenced everywhere by its number. |
| **[core] / [process] / [branch]** | Node role: a core concept, a step in a workflow, or an optional specialization the learner can skip. |
| **Quick definition** | One sentence — the "say it in a breath" version. |
| **Explainer covers** | What the full node teaches, ordered basic → technical. |
| **Connects to** | The edges. `★ G*n*` for globals; `IB Z3.1`, `HF Z3.3`, `AM Z2.4` for cross-module references. Dense by design. |
| **GAP / recency** | A flag that the underlying sources are thin, dated, or silent here. |

---

##### The shared-glossary rule (the scaling discipline)

There is **one** global glossary for the entire app, currently numbered **G1–G200** across the seven prior modules. This module does two things and only two things with it:

1. **Reuses G1–G200 by number.** The entire fund-mechanics layer (★G1–G23) and the private-company deal-mechanics layer (★G37–G46) — contributed by PE — are inherited wholesale. The IB valuation toolkit (★G87–G95), the HF/ER skill primitives (★G106, ★G115, ★G121), and the AM/WM LP infrastructure (★G156) are referenced where VC touches them. None of this is rebuilt.

2. **Contributes exactly 16 genuinely novel globals, G201–G216.** These are the concepts no prior module needed: the power law, the funding round, the SAFE, the option pool and its shuffle, pre/post-money, the 409A, pro-rata rights, the down round, VC governance, deal flow, the founder bet, burn/runway, crossover investing, the markup, and the venture platform. Each is net-new. Nothing below G201 is redefined.

The 16-global count is **below the series average (18–24) by design** — the correct, expected consequence of inheritance-first discipline. PE had already globalized both the fund- and deal-mechanics layers. The below-band count is not under-building; it is the inheritance principle working correctly. This is noted explicitly in Part 10.

---

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`role` module: a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The Venture Ecosystem** (front door `Z1.1`, 10 nodes): `Z1.1` What Is Venture Capital?; `Z1.2` The Power Law — Venture's Organizing Logic; `Z1.3` The Players: LPs, GPs, Founders & the Startup; `Z1.4` VC vs. PE vs. Growth Equity vs. Angel; `Z1.5` The Venture Fund Structure (inherited from PE); `Z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited); `Z1.7` The J-Curve in Venture (inherited); `Z1.8` The Venture Platform & the Partnership; `Z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited); `Z1.10` Where Venture Capital Sits — The Cross-Module Map
- **Zone 2 — Stages & Types** (front door `Z2.1`, 8 nodes): `Z2.1` The Funding Stages & the Round; `Z2.2` Pre-Seed & Seed: The Earliest Capital; `Z2.3` Series A & B: The Classic Venture Round; `Z2.4` Series C & Growth Rounds: Scaling the Business; `Z2.5` Branch: Angel Investors & Micro-VC; `Z2.6` Branch: Multistage & Platform Funds; `Z2.7` Branch: Crossover & Growth-Stage Investing; `Z2.8` The Sector & Thesis Lens
- **Zone 3 — The Investment Process** (front door `Z3.1`, 12 nodes): `Z3.1` The Venture Process Overview; `Z3.2` Deal Flow & Sourcing; `Z3.3` The Founder Bet; `Z3.4` Evaluating the Opportunity: Market, Product & Traction; `Z3.5` Venture Due Diligence (inherited); `Z3.6` The Term Sheet (inherited, venture lens); `Z3.7` Pre-Money & Post-Money Valuation; `Z3.8` The Cap Table & Dilution (inherited, venture lens); `Z3.9` The Option Pool & the Pre-Money Shuffle; `Z3.10` Economic Terms: Liquidation Preference & the Stack (inherited); `Z3.11` The SAFE & the Convertible Note; `Z3.12` The 409A Valuation
- **Zone 4 — Portfolio & Value-Add** (front door `Z4.1`, 7 nodes): `Z4.1` The Portfolio After the Check; `Z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions; `Z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test; `Z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves; `Z4.5` The Venture Markup & Mark-to-Market; `Z4.6` Burn Rate & Runway; `Z4.7` The Down Round & the Recap
- **Zone 5 — Exits & the Firm** (front door `Z5.1`, 6 nodes): `Z5.1` The Exit: Why Everything Points Here; `Z5.2` Exit Routes: IPO, M&A & Secondaries; `Z5.3` The Exit Waterfall: Who Gets What; `Z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited); `Z5.5` Raising the Next Fund & the GP Franchise; `Z5.6` The Venture Career & Where VC Is Heading

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Private Equity: 101 link(s) — `G38` Liquidation preference; `G39` Anti-dilution; `G1` IRR (Internal Rate of Return); `G2` MOIC / Multiple of Money; `G40` Cap table; `G42` Dilution
- Investment Banking: 9 link(s) — `G102` The IPO (issuer/process view); `investment-banking.z2.8` The IPO (Issuer & Process View); `G83` Sell-side vs. buy-side; `G97` Merger model
- Asset Management: 7 link(s) — `G156` Manager selection (the allocator's manager due diligence)
- Equity Research: 5 link(s) — `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map; `equity-research.z5.6` The Career & the Sell-Side → Buy-Side Path; `equity-research.z5.7` Where Equity Research Is Heading
- Hedge Funds: 5 link(s) — `G115` The Fundamental Law of Active Management; `G121` The investment thesis / variant perception; `hedge-funds.z3.2` Fundamental Research & Valuation

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Information Technology (Sector): 6 link(s) — `G215` Crossover & growth-stage investing; `venture-capital.z2.8` The Sector & Thesis Lens; `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction; `G201` The power law; `G216` The venture platform & the partnership
- Energy (Sector): 2 link(s) — `G209` Pro-rata rights, reserves & follow-on strategy; `G216` The venture platform & the partnership
- Consumer Discretionary (Sector): 1 link(s) — `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction

**Not linked in either direction:** Private Credit, Wealth Management, Real Estate, Macro & Economics, Fixed Income, Financials (Sector).

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G209` Pro-rata rights, reserves & follow-on strategy ↔ `G305` Proved reserves & the depleting producing asset (Z2.1); `G216` The venture platform & the partnership ↔ `G297` The multi-sided platform (Z3.1); `G216` The venture platform & the partnership ↔ `G306` The master limited partnership (MLP) (Z2.2)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G201 | The power law | The venture return distribution in which a tiny number of investments produce nearly all of a fund's returns — the empirical law that dictates how VC is sourced, sized, and managed. | venture-capital.z1.2 | 1 |
| G202 | Power-law portfolio construction & the "return-the-fund" test | The discipline of building a portfolio of bets each sized to be capable of returning the entire fund on its own, using ownership targets rather than diversification logic. | venture-capital.z4.3 | 0 |
| G203 | The venture markup & mark-to-market | The convention of carrying a holding at its most recent round price, producing paper gains (TVPI) that may diverge sharply from realized cash (DPI) until exit actually occurs. | venture-capital.z4.5 | 0 |
| G204 | The funding stages & the round | The sequence of discrete financing events (pre-seed → seed → Series A/B/C → growth) that take a startup from idea to scale, each funding the company to its next value-creating milestone. | venture-capital.z2.1 | 0 |
| G205 | Pre-money & post-money valuation | The round-pricing identity (post-money = pre-money + new investment) that determines how much ownership new capital buys — the single most consequential arithmetic in a venture financing. | venture-capital.z3.7 | 0 |
| G206 | The SAFE & the convertible note | Early-stage instruments that accept money now and defer pricing to a future priced round, bridged by a valuation cap and/or a discount rate. | venture-capital.z3.11 | 0 |
| G207 | The option pool & the pre-money shuffle | The employee equity reserve (ESOP), and the VC convention of expanding it inside the pre-money valuation so that the dilution falls on existing shareholders rather than new investors. | venture-capital.z3.9 | 0 |
| G208 | The 409A valuation | The independent third-party valuation of a private company's common stock that sets the strike price for employee options — typically well below the preferred-share round price. | venture-capital.z3.12 | 0 |
| G209 | Pro-rata rights, reserves & follow-on strategy | The contractual right to invest in later rounds to maintain ownership percentage, combined with the fund-level discipline of reserving capital to double down on the portfolio's winners. | venture-capital.z4.4 | 1 |
| G210 | The down round & the recap | A financing priced below the prior round, triggering anti-dilution protections, reordering the liquidation-preference stack, and often damaging morale and the cap table simultaneously. | venture-capital.z4.7 | 0 |
| G211 | VC governance: board seats, information rights & protective provisions | The minority-investor control toolkit — influence exercised through board representation and veto rights rather than through the majority-control ownership of a buyout. | venture-capital.z4.2 | 0 |
| G212 | Deal flow & sourcing | The top of the venture funnel — generating and accessing investable opportunities — where the power law makes seeing the best deals as decisive as picking well among average ones. | venture-capital.z3.2 | 0 |
| G213 | The founder bet | Underwriting the team over the financials at the earliest stages — "the jockey, not the horse" — as the central and often dominant judgment of early-stage venture investing. | venture-capital.z3.3 | 0 |
| G214 | Burn rate & runway | The startup's cash-consumption rate and the number of months of survival that current cash buys — the company's clock, driving every financing decision and every milestone target. | venture-capital.z4.6 | 0 |
| G215 | Crossover & growth-stage investing | Late-stage pre-IPO venture in which public-market investors (hedge funds, mutual funds) cross into private financing rounds, blurring the boundary between private and public capital. | venture-capital.z2.7 | 1 |
| G216 | The venture platform & the partnership | The VC firm as institution — the partnership structure, its principals, scouts, and platform team that source, win, and support deals beyond the check itself. | venture-capital.z1.8 | 2 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The Venture Ecosystem | 10 | 60% | 50% | 40% | 90% | 100% | 30% | 50% | 30% |
| Zone 2 Stages & Types | 8 | 25% | 62% | 25% | 88% | 100% | 0% | 25% | 62% |
| Zone 3 The Investment Process | 12 | 50% | 67% | 42% | 75% | 100% | 8% | 58% | 42% |
| Zone 4 Portfolio & Value-Add | 7 | 43% | 71% | 14% | 86% | 100% | 14% | 57% | 57% |
| Zone 5 Exits & the Firm | 6 | 0% | 83% | 67% | 100% | 100% | 17% | 67% | 83% |
| **Module** | 43 | 40% | 65% | 37% | 86% | 100% | 14% | 51% | 51% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- **Feld & Mendelson:** `Z3.10` (Feld & Mendelson Chapter 5)
- **Kupor:** `Z4.2` (Kupor Chapter 13)

**Nodes with no inline attribution (MISSING):** 41/43: Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.11, Z3.12, Z4.1, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6.

The original node map's own source notes are quoted in §2.2.

## 8. Known limitations and gaps — DOCUMENTED

- `Z2.1` The Funding Stages & the Round — `recency`: round sizing figures are from the pre-2021 environment; the post-reset landscape is different
- `Z2.3` Series A & B: The Classic Venture Round — `source`: the 2022–24 Series A crunch was severe by historical standards; no source covers it
- `Z2.4` Series C & Growth Rounds: Scaling the Business — `recency`: the 2021–24 cycle dramatically altered what Series C and growth rounds look like; sources predate it
- `Z2.7` Branch: Crossover & Growth-Stage Investing — `recency`: the post-2021 crossover retreat is the largest source gap in this zone; no source covers it
- `Z2.8` The Sector & Thesis Lens — `recency`: AI's role as both the dominant venture investment thesis and a tool reshaping company-building and diligence is the largest recency gap in this module; none of the sources cover it
- `Z2.8` The Sector & Thesis Lens — `recency`: Part 9 #2 — AI's dual role in venture (investment thesis and firm operations)
- `Z3.12` The 409A Valuation — `source`: Part 9 #4 — regulatory/legal depth (409A, exemptions, CFIUS, crypto financing) beyond accredited-investor basics (needed source: venture securities/regulatory source)
- `Z4.7` The Down Round & the Recap — `recency`: recency:
- `Z5.2` Exit Routes: IPO, M&A & Secondaries — `recency`: the post-2021 growth of the venture secondary market — driven by the exit drought — is significant and not covered in the primary sources
- `Z5.2` Exit Routes: IPO, M&A & Secondaries — `recency`: Part 9 #3 — venture secondary market growth (fund and direct stakes) as liquidity option
- `Z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited) — `recency`: recency data is thin in the sources
- `Z5.6` The Venture Career & Where VC Is Heading — `recency`: — the module's largest:
- `Z5.6` The Venture Career & Where VC Is Heading — `recency`: — flagged here and in Part 9
- `Z5.6` The Venture Career & Where VC Is Heading — `source`: flags:
- `Z5.6` The Venture Career & Where VC Is Heading — `recency`: Part 9 #1 — 2021 venture boom and 2022–24 reset (exit drought, down-round wave); Part 9 #2 — AI as dual thesis and tool (needed source: sources published 2023+)

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| 8 | venture-capital.z5.6 | VC Z5.7 | VC Zone 5 ends at Z5.6 | self-reference intent unclear — inspect source line | FIXED — `connects_to_raw` cites ER Z5.6/Z5.7; → `equity-research.z5.7` |

From the original node map — *PART 9 · Source Gaps (Consolidated)*:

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

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 6 Observation (14%) and 3 Mechanics (37%). Which nodes most need that content, and which sources supply it?
2. 41 of 43 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Private Equity, Investment Banking, Asset Management. It has no links with: Private Credit, Wealth Management, Real Estate, Macro & Economics, Fixed Income. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 15 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/venture-capital/zones/`.

### Zone 1 — The Venture Ecosystem

#### `venture-capital.z1.1` — What Is Venture Capital?

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** Venture capital is the financing of early-stage, high-risk, high-growth private companies in exchange for an equity stake, structured around the expectation that a handful of extraordinary winners will generate enough return to pay for many failures.

**Explainer (DOCUMENTED):**

- The basic bargain: a VC provides capital (and often support) in exchange for an equity stake; neither the stake nor the capital is recovered until an exit, which may be years away.
- Why VC finances companies that cannot access debt: no cash flow, no collateral, uncertain survival — the opposite of what banks lend against.
- The risk/return profile: most VC-backed companies fail; the model survives because the winners can return 10×, 100×, or more on a single investment.
- VC as a subset of private equity broadly conceived: the same closed-end fund structure and LP/GP relationship (inherited from PE) but applied to earlier, smaller, higher-risk companies.
- Scale context: the US VC industry invests roughly $60–100B annually — a tiny fraction of global financial markets — yet the venture-backed companies it has produced (Apple, Google, Amazon, Facebook, Cisco) account for a disproportionate share of public-market value and R&D.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.1` What Is Private Equity? *(module: Private Equity)* — “PE Z1.1.”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2”
- → `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “Z1.4 (VC vs. PE)” [INFERRED type: contrast / boundary]
- → `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “Z1.5 (fund structure)” [INFERRED type: mechanism]
- → `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map — “Z1.10 (cross-module map)”
- → `G201` The power law — “★G201 (the power law, the reason VC works this way)”
- → `G6` GP (General Partner) *(module: Private Equity)* — “★G6 GP”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★G7 LP”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `venture-capital.z1.2` — The Power Law — Venture's Organizing Logic

- local ID `Z1.2` · tag `global` · home of `G201` The power law
- **Quick definition (DOCUMENTED):** The venture return distribution in which a tiny number of investments produce nearly all of a fund's returns — the empirical law that dictates how VC is sourced, sized, and managed.

**Explainer (DOCUMENTED):**

- The statistical shape: venture returns do not follow a normal (bell-curve) distribution. They follow a power-law (Pareto) distribution in which a small percentage of investments capture a large percentage of total returns. A single investment — Sequoia's Google stake, Accel's Facebook investment — can return more than an entire fund's invested capital.
- Why outliers dominate: in power-law environments, once a winner begins winning, success multiplies success (Mallaby's observation about Jeff Bezos walking out of the cinema — average wealth of remaining people plummets). Network effects, brand, talent attraction, and capital access all accelerate.
- The implication for practice: if a few investments make everything, VC must be practiced very differently from other investment disciplines. Missing the best deal matters more than avoiding the worst. A "bad" batting average (losing on 50% of investments) is acceptable — even expected — if the home runs are large enough. The goal is not a good batting average; it is "at-bats per home run."
- Why this single fact organizes everything: sourcing (see every deal, especially the best ones), ownership (hold enough of the winners), reserves (follow the winners with more capital), portfolio construction (size each bet as if it could return the fund), and exits (wait for the outsized outcome).
- The power-law curve applies not just within a single fund's portfolio but also across VC firms: a small set of top-quartile firms captures most of the industry's returns, and those firms' records tend to persist across fund cycles.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test — “Z4.3 (★G202, portfolio construction)”
- → `venture-capital.z3.2` Deal Flow & Sourcing — “Z3.2 (★G212, deal flow)”
- → `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “Z1.9 (return metrics)”
- → `G202` Power-law portfolio construction & the "return-the-fund" test — “Z4.3 (★G202, portfolio construction)”
- → `G212` Deal flow & sourcing — “Z3.2 (★G212, deal flow)”
- → `G115` The Fundamental Law of Active Management *(module: Hedge Funds)* — “★G115 (Fundamental Law of Active Management, the inverted version)”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “AM Z5.x (manager selection, ★G156).”

**Referenced by (DERIVED):** 7 node(s) — `venture-capital.z1.1` What Is Venture Capital?; `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel; `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited); `venture-capital.z3.1` The Venture Process Overview; `venture-capital.z3.6` The Term Sheet (inherited, venture lens); `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.1` What Is Venture Capital? (zone_order)

#### `venture-capital.z1.3` — The Players: LPs, GPs, Founders & the Startup

- local ID `Z1.3` · tag `core`
- **Quick definition (DOCUMENTED):** The venture ecosystem runs on LPs who fund the GPs who back the founders who build the startups — four actors bound by overlapping, sometimes diverging, incentives.

**Explainer (DOCUMENTED):**

- Reuse ★G6 (GP) and ★G7 (LP): the same legal relationship as PE, with the GP managing a closed-end fund on behalf of passive LPs.
- The founder as the central new actor: unlike PE, where management teams are hired or retained, the VC relationship is built around the founding team — the people who identified the problem, built the initial product, and are asking a VC to bet on their judgment.
- Who LPs are in VC: university endowments (Yale, Stanford, MIT), foundations, pension funds, sovereign wealth funds, family offices, and funds-of-funds — the same LP base as PE, but with a higher tolerance for illiquidity and power-law risk (evidenced by Yale's 16% allocation to VC vs. 5% average, per Kupor).
- The syndicate: most rounds involve a lead investor (who sets terms and takes a board seat) plus co-investors (who participate at the lead's terms). The syndicate assembles quickly in competitive rounds.
- The four-actor tension: LPs want DPI (realized cash); GPs want TVPI (markups that support the next fundraise); founders want to keep building; employees want liquidity. These interests diverge in slow-exit environments.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — “PE Z1.3”
- → `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “Z1.5”
- → `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “Z1.6”
- → `venture-capital.z3.3` The Founder Bet — “Z3.3 (★G213, the founder bet)”
- → `G6` GP (General Partner) *(module: Private Equity)* — “★G6”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★G7”
- → `G213` The founder bet — “Z3.3 (★G213, the founder bet)”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★G156 (manager selection, the LP's view)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (zone_order)

#### `venture-capital.z1.4` — VC vs. PE vs. Growth Equity vs. Angel

- local ID `Z1.4` · tag `core`
- **Quick definition (DOCUMENTED):** Venture buys minority stakes in unprofitable high-growth companies using equity alone, while PE buys controlling stakes in mature, cash-generative businesses often using leverage — the two most important private capital strategies, and the most commonly conflated.

**Explainer (DOCUMENTED):**

- The deal spectrum by company maturity: angel/seed (idea + founder) → early venture (product, pre-revenue) → growth equity (revenue, not yet profitable) → buyout (mature, profitable, cash-generative).
- Minority vs. control: VCs almost always hold minority stakes and influence through board seats and protective provisions (★G211); PE buyout funds almost always hold majority stakes and control through board domination. This is the single biggest structural difference.
- Leverage: PE buyouts are powered by debt (★G29, ★G33) amplifying equity returns; VC is almost entirely equity financed at the portfolio-company level (no cash flow to service debt).
- Return construction: PE returns are driven by multiple expansion, leverage, and operational improvement across a diversified portfolio; VC returns are driven by the power law (G201) — the math is different enough that the same word ("private equity") causes persistent confusion.
- Growth equity sits in between: it takes minority stakes in companies that have reached revenue but not yet profitability, typically without leverage; it shares features of both. The spectrum is a continuum, not a set of hard-edged boxes.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.1` What Is Private Equity? *(module: Private Equity)* — “PE Z1.1”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2 (G201)”
- → `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “Z2.7 (G215, crossover)”
- → `G201` The power law — “Z1.2 (G201)”
- → `G215` Crossover & growth-stage investing — “Z2.7 (G215, crossover)”
- → `G83` Sell-side vs. buy-side *(module: Investment Banking)* — “★G83 (sell-side vs. buy-side)” [INFERRED type: contrast / boundary]
- → `G29` Leverage *(module: Private Equity)* — “★G29”
- → `G33` Debt stack / Funding instruments *(module: Private Equity)* — “★G33”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.1` What Is Venture Capital?

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup (zone_order); `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (connects_to_hint)

#### `venture-capital.z1.5` — The Venture Fund Structure (inherited from PE)

- local ID `Z1.5` · tag `core`
- **Quick definition (DOCUMENTED):** A venture fund is the same closed-end, ten-year limited-partnership vehicle as a PE fund — raising committed capital it draws down as it invests and returns over its life — with venture-specific nuances in scale and timing.

**Explainer (DOCUMENTED):**

- The LP/GP structure: reuse ★G6 (GP), ★G7 (LP), ★G19 (blind pool), ★G20 (LPA), ★G15 (capital call), ★G16 (committed/contributed capital), ★G18 (vintage year), ★G21 (investment period).
- The ten-year life with the investment period (typically years 1–5, when new investments are made) and the harvest period (years 5–10, when holdings are managed and exited). Extensions of one to two years are common and more frequent in venture than PE, because startup exits take longer.
- The venture nuance on fund size: VC funds are typically smaller than PE buyout funds (micro-VCs at $10–50M; institutional seed funds at $50–200M; traditional Series A funds at $200–700M; crossover/multistage funds at $1B+). Smaller funds make more of them and diversify more bets.
- Capital calls in venture: called as the GP identifies opportunities and makes investments, usually over the first three to four years. Not called all at once because idle cash drags returns (★G4 J-curve logic).
- The blind-pool principle (★G19): LPs commit to the fund before knowing which companies will be invested in, trusting the GP's mandate.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.2` The PE Fund *(module: Private Equity)* — “PE Z1.2–Z1.18.”
- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.4` The PE Fund Lifecycle (10+2) *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.5` Capital Calls & Drawdowns *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.6` Committed, Contributed & Invested Capital *(module: Private Equity)* — “Z1.6”
- → `private-equity.z1.7` Dry Powder *(module: Private Equity)* — “Z1.7 (J-curve)”
- → `private-equity.z1.8` Vintage Year *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.9` Blind Pool *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.10` Fund Economics: "2 and 20" *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.11` Management Fees *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.12` Other Fees & Fee Offsets *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.13` Carried Interest *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.14` Distribution Waterfall *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.15` Hurdle Rate / Preferred Return *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.16` Catch-up Mechanism *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.17` Clawback *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.18` The J-curve *(module: Private Equity)* — “PE Z1.2–Z1.18.”
- → `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “Z1.6”
- → `venture-capital.z1.7` The J-Curve in Venture (inherited) — “Z1.7 (J-curve)”
- → `venture-capital.z5.5` Raising the Next Fund & the GP Franchise — “Z5.5 (raising the next fund)”
- → `G6` GP (General Partner) *(module: Private Equity)* — “★G6”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★G7”
- → `G19` Blind pool *(module: Private Equity)* — “★G19”
- → `G20` LPA (Limited Partnership Agreement) *(module: Private Equity)* — “★G20”
- → `G15` Capital call / Drawdown *(module: Private Equity)* — “★G15”
- → `G16` Committed / Contributed / Invested capital *(module: Private Equity)* — “★G16”
- → `G18` Vintage year *(module: Private Equity)* — “★G18”
- → `G21` Commitment / Investment period *(module: Private Equity)* — “★G21”

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z1.1` What Is Venture Capital?; `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel (zone_order)

#### `venture-capital.z1.6` — Fund Economics: Carry, Fees & GP Commitment (inherited)

- local ID `Z1.6` · tag `core`
- **Quick definition (DOCUMENTED):** Venture funds run on the same "2 and 20" economics as PE funds — roughly 2% annual management fee and 20% carried interest — but the power law means that carry from a single portfolio company can dwarf management fees across an entire fund's life.

**Explainer (DOCUMENTED):**

- Reuse ★G9 ("2 and 20"), ★G10 (carried interest), ★G8 (management fee), ★G23 (GP commitment/"skin in the game"), ★G12 (hurdle/preferred return), ★G13 (catch-up), ★G14 (clawback), ★G11 (distribution waterfall).
- The management fee in venture: charged on committed capital during the investment period, often stepping down to invested capital in the harvest period. For a $500M fund, the management fee stream over ten years might total $70–90M — meaningful, but dwarfed by carry if the fund generates 3× net.
- Why carry dominates in venture: unlike PE, where carry is spread across many medium-sized wins, venture carry concentrates in the handful of power-law outcomes. A VC firm's carry from one investment in one fund can exceed the management fees earned across the firm's entire history. This is why VC professionals are willing to tolerate lower salaries than banking peers — they're buying lottery tickets on the best companies in the world.
- GP commitment (★G23): typically 1–5% of the fund, demonstrating conviction and aligning interests with LPs. In a $500M fund, a 2% GP commitment is $10M — real skin in the game.
- The waterfall (★G11): same contractual priority-of-distributions structure as PE. European (whole-fund) waterfalls are more common in venture than American deal-by-deal.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.10` Fund Economics: "2 and 20" *(module: Private Equity)* — “PE Z1.10–Z1.17”
- → `private-equity.z1.11` Management Fees *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.12` Other Fees & Fee Offsets *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.13` Carried Interest *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.14` Distribution Waterfall *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.15` Hurdle Rate / Preferred Return *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.16` Catch-up Mechanism *(module: Private Equity)* — (no author note could be attributed to this link)
- → `private-equity.z1.17` Clawback *(module: Private Equity)* — “PE Z1.10–Z1.17”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2 (why carry matters so much in venture).”
- → `G9` "2 and 20" *(module: Private Equity)* — “★G9”
- → `G10` Carried interest ("carry") *(module: Private Equity)* — “★G10”
- → `G8` Management fee *(module: Private Equity)* — “★G8”
- → `G23` GP commitment ("skin in the game") *(module: Private Equity)* — “★G23”
- → `G12` Hurdle rate / Preferred return *(module: Private Equity)* — “★G12”
- → `G13` Catch-up *(module: Private Equity)* — “★G13”
- → `G14` Clawback *(module: Private Equity)* — “★G14”
- → `G11` Distribution waterfall *(module: Private Equity)* — “★G11”

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup; `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) (zone_order); `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (connects_to_hint)

#### `venture-capital.z1.7` — The J-Curve in Venture (inherited)

- local ID `Z1.7` · tag `core`
- **Quick definition (DOCUMENTED):** The venture J-curve is deeper and longer than PE's — more early failures and exits 8–12+ years out — and the markup convention (G203) makes the reported curve look shallower than the cash curve until exits materialize.

**Explainer (DOCUMENTED):**

- Reuse ★G4 (J-curve): the negative-then-positive net-cash-flow shape that all closed-end fund LPs experience, as management fees and early losses dominate before exits return capital.
- Why venture's J is deeper: a higher fraction of investments go to zero or near-zero in venture than in PE buyouts, pushing the trough lower. Seed and Series A failures are common and expected (part of the model).
- Why venture's J is longer: startups take a long time — often 8–12 years from founding to a liquidity event — compared with PE's typical 5–7 year hold. The harvest phase is pushed further right.
- The markup complication (G203): portfolio companies are marked at their last round price, creating paper TVPI gains that appear before any cash is realized. A fund can look like it's performing well (TVPI rising) while the J-curve in cash terms (DPI) remains negative for years. This is the deepest source of LP anxiety in venture.
- The implication for pacing: LPs who want to invest continuously in VC must tolerate long periods of negative J-curve before earlier-vintage funds begin to generate distributions.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.18` The J-curve *(module: Private Equity)* — “PE Z1.18 (★G4)”
- → `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “Z4.5 (★G203, the markup)”
- → `venture-capital.z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited) — “Z5.4 (DPI vs. TVPI)” [INFERRED type: contrast / boundary]
- → `G4` J-curve *(module: Private Equity)* — “PE Z1.18 (★G4)”
- → `G203` The venture markup & mark-to-market — “Z4.5 (★G203, the markup)”
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★G1/G2/G3 (return metrics)”
- → `G2` MOIC / Multiple of Money *(module: Private Equity)* — “★G1/G2/G3 (return metrics)”
- → `G3` DPI / RVPI / TVPI *(module: Private Equity)* — “★G1/G2/G3 (return metrics)”

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z4.5` The Venture Markup & Mark-to-Market

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) (zone_order)

#### `venture-capital.z1.8` — The Venture Platform & the Partnership

- local ID `Z1.8` · tag `global` · home of `G216` The venture platform & the partnership
- **Quick definition (DOCUMENTED):** The VC firm as institution — the partnership structure, its principals, scouts, and platform team that source, win, and support deals beyond the check itself.

**Explainer (DOCUMENTED):**

- The partnership structure: general partners (GPs, senior decision-makers), principals/vice-presidents (deal-sourcing, diligence, board support), associates/analysts, and the growing category of "platform" employees who do not invest.
- The platform as competitive moat: at large firms like Andreessen Horowitz (described extensively in Kupor), the platform team provides portfolio companies with recruiting assistance, business development introductions, PR/communications support, and access to a network of potential customers, partners, and future employees. The platform is itself a sourcing edge — founders choose the firm partly for what it does beyond the check.
- Scouts: a network of trusted individuals (often founders or operators) who receive small amounts of capital to invest in early-stage companies in exchange for a carry share; they extend the firm's sourcing reach into networks the GPs don't personally access.
- The partnership decision-making process: investment committee (IC) structures vary, ranging from consensus-required to individual GP discretion; unanimous IC approval can kill contrarian bets.
- The brand as a compounding asset: a firm's track record signals quality to founders, employees, and LPs, creating a positive feedback loop (signaling → better deal flow → better returns → stronger brand → repeat). Mallaby documents this dynamic extensively in the histories of Sequoia and Kleiner Perkins.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.1` Fund Formation & Vehicles *(module: Private Equity)* — “PE Z5.1 (the GP franchise)”
- → `venture-capital.z5.5` Raising the Next Fund & the GP Franchise — “Z5.5 (raising the next fund)”
- → `venture-capital.z3.2` Deal Flow & Sourcing — “Z3.2 (★G212, deal flow as a sourcing advantage)”
- → `G212` Deal flow & sourcing — “Z3.2 (★G212, deal flow as a sourcing advantage)”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★G156.”

**Referenced by (DERIVED):** 5 node(s) — `venture-capital.z2.5` Branch: Angel Investors & Micro-VC; `venture-capital.z2.6` Branch: Multistage & Platform Funds; `venture-capital.z3.2` Deal Flow & Sourcing; `venture-capital.z4.1` The Portfolio After the Check; `venture-capital.z5.5` Raising the Next Fund & the GP Franchise

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.7` The J-Curve in Venture (inherited) (zone_order)

#### `venture-capital.z1.9` — Venture Returns: IRR, MOIC, DPI/TVPI (inherited)

- local ID `Z1.9` · tag `core`
- **Quick definition (DOCUMENTED):** Venture funds are judged on the same return metrics as PE funds, but the power-law return distribution gives those metrics a distinctive shape — extreme dispersion, late realization, and a persistent gap between paper and cash.

**Explainer (DOCUMENTED):**

- Reuse ★G1 (IRR), ★G2 (MOIC), ★G3 (DPI/RVPI/TVPI): the three return languages common to all private funds.
- The power-law shape in fund returns: venture fund returns are more dispersed than any other asset class. Kupor cites data showing median ten-year VC returns are 160 basis points below Nasdaq — meaning the average VC investor would have been better off in an index fund. But top-quartile returns are dramatically higher. In Yale's portfolio, VC has returned roughly 18% annualized over ten years and 77% over twenty years (a dot-com-era effect). Dispersion across funds dwarfs dispersion within funds.
- Why manager selection (★G156) is more important in VC than anywhere: because top-quartile returns persist (the same firms that win tend to keep winning, per Kupor), and because the gap between top- and bottom-quartile is so large (as much as 3,000 basis points, per Kupor), picking the right GP is the most important decision an LP can make. This is the most persistence-driven asset class in finance.
- The DPI/TVPI tension (G203): because venture markups are carried at last-round price, TVPI rises with every new up-round but DPI accumulates only when exits close. A fund can show 2.5× TVPI and 0.2× DPI for years.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 *(module: Private Equity)* — “PE Z5.10.”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2 (G201, the power law shapes the return distribution)”
- → `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “Z4.5 (★G203, the markup)”
- → `venture-capital.z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited) — “Z5.4”
- → `venture-capital.z5.5` Raising the Next Fund & the GP Franchise — “Z5.5”
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★G1”
- → `G2` MOIC / Multiple of Money *(module: Private Equity)* — “★G2”
- → `G3` DPI / RVPI / TVPI *(module: Private Equity)* — “★G3”
- → `G201` The power law — “Z1.2 (G201, the power law shapes the return distribution)”
- → `G203` The venture markup & mark-to-market — “Z4.5 (★G203, the markup)”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★G156 (manager selection)”

**Referenced by (DERIVED):** 5 node(s) — `venture-capital.z1.2` The Power Law — Venture's Organizing Logic; `venture-capital.z3.2` Deal Flow & Sourcing; `venture-capital.z4.5` The Venture Markup & Mark-to-Market; `venture-capital.z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited); `venture-capital.z5.5` Raising the Next Fund & the GP Franchise

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.8` The Venture Platform & the Partnership (zone_order); `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (connects_to_hint)

#### `venture-capital.z1.10` — Where Venture Capital Sits — The Cross-Module Map

- local ID `Z1.10` · tag `core`
- **Quick definition (DOCUMENTED):** Venture is the headwaters of the corporate lifecycle — it finances the companies that eventually IPO, become covered by equity research, and are held in public investors' portfolios — and its sibling relationship to PE is the densest inheritance link in the series.

**Explainer (DOCUMENTED):**

- VC as headwaters: the companies venture funds back at the seed stage eventually (if successful) raise growth rounds, prepare for an IPO (★G102, IB's process), list on public markets, receive sell-side equity research coverage (ER Z1.10), and are owned by public market fund managers (AM/HF). The entire public-markets ecosystem inherits from venture's output.
- VC as PE's sibling: the two closest modules in the series. Both use the same closed-end LP/GP fund structure, the same economic terms (carry, fees, waterfall), and a substantial overlap in deal-mechanics vocabulary (term sheet, cap table, liquidation preference, anti-dilution). The differences are control vs. minority, leverage vs. equity-only, and power-law vs. diversified-portfolio return logic.
- VC as an LP's alternative allocation (AM/WM view): for asset managers and wealth managers, VC is an illiquid alternative allocation where the expected return (if the right managers are selected) is high but the dispersion is extreme and the J-curve is long. The LP's framework (★G156) for selecting VC managers is the bridge node.
- VC and the public/private blur (G215): in the 2010s and 2020s, the lines between venture and public markets blurred as hedge funds and mutual funds crossed into late-stage private rounds, creating a zone (crossover investing, G215) that the VC module maps at Z2.7 and that HF and AM modules reference.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.8` The IPO (Issuer & Process View) *(module: Investment Banking)* — “IB Z2.8”
- → `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map *(module: Equity Research)* — “ER Z1.10”
- → `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “Z2.7 (★G215).”
- → `G53` IPO (as exit) *(module: Private Equity)* — “★G53 (exit)”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★G102 (the bank's IPO)”
- → `G215` Crossover & growth-stage investing — “Z2.7 (★G215).”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.1` What Is Venture Capital?

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) (zone_order)

### Zone 2 — Stages & Types

#### `venture-capital.z2.1` — The Funding Stages & the Round

- local ID `Z2.1` · tag `global` · home of `G204` The funding stages & the round
- **Quick definition (DOCUMENTED):** The sequence of discrete financing events — pre-seed → seed → Series A → Series B → Series C → growth — each designed to fund the company to its next value-creating milestone and priced to reflect how much has been de-risked since the last round.

**Explainer (DOCUMENTED):**

- The milestone logic: each round is sized to buy the company enough time (runway, G214) to reach a specific milestone — usually proof of team, then product, then product-market fit, then repeatable growth, then scale. The milestone achieved de-risks the company and justifies a higher valuation at the next round.
- The dilution treadmill: each round issues new shares, diluting all prior holders. Founders who start at 100% ownership typically hold 10–20% by IPO after five or six rounds. This is expected and acceptable if the company is worth vastly more.
- Round sizing: pre-seed ($100K–$2M), seed ($1–5M), Series A ($5–20M), Series B ($15–50M), Series C ($30–100M+), growth ($100M+). These ranges have inflated significantly since 2010 and compressed in 2022–24. GAP / recency: round sizing figures are from the pre-2021 environment; the post-reset landscape is different.
- The pricing event vs. the deferred instrument: most seed rounds and many pre-seed rounds use SAFEs or convertible notes (G206) to avoid setting a price; Series A and beyond are almost always priced rounds that set a valuation (G205), issue preferred stock (★G37), and generate a cap table (★G40).
- The financing treadmill risk: a company that raises on an optimistic round-price assumption must perform well enough to justify an up-round at the next raise. Missing the milestone — raising a flat or down round (G210) — damages the cap table and morale.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “Z2.2–Z2.4 (stage details)”
- → `venture-capital.z2.3` Series A & B: The Classic Venture Round — (no author note could be attributed to this link)
- → `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business — “Z2.2–Z2.4 (stage details)”
- → `venture-capital.z3.11` The SAFE & the Convertible Note — “Z3.11 (G206, SAFEs/notes)”
- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, pre/post-money)”
- → `venture-capital.z4.6` Burn Rate & Runway — “Z4.6 (G214, burn/runway)”
- → `G206` The SAFE & the convertible note — “Z3.11 (G206, SAFEs/notes)”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, pre/post-money)”
- → `G214` Burn rate & runway — “Z4.6 (G214, burn/runway)”
- → `G40` Cap table *(module: Private Equity)* — “★G40”
- → `G37` Preferred equity *(module: Private Equity)* — “★G37”
- → `G42` Dilution *(module: Private Equity)* — “★G42.”

**Referenced by (DERIVED):** 7 node(s) — `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital; `venture-capital.z2.5` Branch: Angel Investors & Micro-VC; `venture-capital.z2.6` Branch: Multistage & Platform Funds; `venture-capital.z2.8` The Sector & Thesis Lens; `venture-capital.z3.2` Deal Flow & Sourcing; `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves; `venture-capital.z4.6` Burn Rate & Runway

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — round sizing figures are from the pre-2021 environment; the post-reset landscape is different

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map (zone_order)

#### `venture-capital.z2.2` — Pre-Seed & Seed: The Earliest Capital

- local ID `Z2.2` · tag `branch`
- **Quick definition (DOCUMENTED):** The earliest institutional or near-institutional capital, funding a team and an idea toward initial product and first customers, often on SAFEs or convertible notes rather than priced rounds.

**Explainer (DOCUMENTED):**

- What is being funded: the team (★G213, the founder bet) and an idea; there may be an MVP but almost never meaningful revenue. The bet is almost entirely on people and market.
- Who invests: angels (high-net-worth individuals investing personal capital), micro-VCs (small professional funds, typically $10–100M), accelerators (Y Combinator, Techstars — provide small checks plus structured mentorship in exchange for equity), and occasionally traditional VCs writing small checks.
- The instrument: most pre-seed and seed rounds use SAFEs (G206) or convertible notes (G206) because valuation negotiation at the idea stage is premature and can damage the relationship. A cap and discount are set instead of a price.
- The failure rate: seed-stage investments fail at the highest rate in the venture lifecycle — 50–70% return nothing. This is not dysfunction; it is the expected cost of funding a large enough sample of early bets to find the power-law winners.
- Check sizes: typically $25K–$2M per investor at pre-seed, $500K–$5M at seed.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.11` The SAFE & the Convertible Note — “Z3.11 (G206, the SAFE)”
- → `venture-capital.z2.5` Branch: Angel Investors & Micro-VC — “Z2.5 (angels/micro-VCs)”
- → `venture-capital.z3.3` The Founder Bet — “Z3.3 (G213, the founder bet)”
- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1 (G204, the funding stages)” [INFERRED type: mechanism]
- → `G206` The SAFE & the convertible note — “Z3.11 (G206, the SAFE)”
- → `G213` The founder bet — “Z3.3 (G213, the founder bet)”
- → `G204` The funding stages & the round — “Z2.1 (G204, the funding stages)” [INFERRED type: mechanism]
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★G1/G2 (at this stage, impossible to compute — noted at depth layer).”
- → `G2` MOIC / Multiple of Money *(module: Private Equity)* — “★G1/G2 (at this stage, impossible to compute — noted at depth layer).”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z2.1` The Funding Stages & the Round; `venture-capital.z2.5` Branch: Angel Investors & Micro-VC; `venture-capital.z3.3` The Founder Bet; `venture-capital.z3.11` The SAFE & the Convertible Note

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.1` The Funding Stages & the Round (zone_order)

#### `venture-capital.z2.3` — Series A & B: The Classic Venture Round

- local ID `Z2.3` · tag `branch`
- **Quick definition (DOCUMENTED):** The first and second priced institutional rounds, in which a lead VC sets a valuation, negotiates a full term sheet, takes a board seat, and backs a company that has demonstrated enough evidence to price its equity.

**Explainer (DOCUMENTED):**

- The priced round: unlike seed, Series A is a full negotiated financing — pre-money valuation (G205), option pool expansion (G207), liquidation preference (★G38), board seat (G211), protective provisions (G211), anti-dilution provision (★G39). Feld & Mendelson's Venture Deals is the guide to every term.
- The lead investor: the firm that sets the terms, commits the largest check, and takes the board seat. Other investors participate at the lead's terms (the syndicate). Finding the lead is the most important fundraising task.
- What Series A evidence looks like: product built, early users or customers, some signal of product-market fit, a clear thesis for how the market is large enough (★G201 and the market-size requirement).
- Series B: typically larger, used to scale a business model that has already been proven at Series A. The lead may be the existing VC doubling down (following its pro-rata right, G209) or a new, later-stage firm.
- The time between seed and Series A: often 12–24 months. Companies that cannot raise a Series A ("die in the Series A crunch") are a recurring feature of the venture landscape. GAP: the 2022–24 Series A crunch was severe by historical standards; no source covers it.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.6` The Term Sheet (inherited, venture lens) — “Z3.6 (★G46, the term sheet)”
- → `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions — “Z4.2 (G211, board/governance)”
- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, pre/post-money)”
- → `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle — “Z3.9 (G207, option pool)”
- → `G46` Term sheet *(module: Private Equity)* — “Z3.6 (★G46, the term sheet)”
- → `G211` VC governance: board seats, information rights & protective provisions — “Z4.2 (G211, board/governance)”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, pre/post-money)”
- → `G207` The option pool & the pre-money shuffle — “Z3.9 (G207, option pool)”
- → `G38` Liquidation preference *(module: Private Equity)* — “★G38”
- → `G39` Anti-dilution *(module: Private Equity)* — “★G39.”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z2.1` The Funding Stages & the Round

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — the 2022–24 Series A crunch was severe by historical standards; no source covers it

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital (zone_order)

#### `venture-capital.z2.4` — Series C & Growth Rounds: Scaling the Business

- local ID `Z2.4` · tag `branch`
- **Quick definition (DOCUMENTED):** Later, larger rounds that fund the scaling of a proven business model, taken at higher valuations with lower risk, increasingly involving crossover capital from public-market investors.

**Explainer (DOCUMENTED):**

- What is being funded: scaling the go-to-market, expanding into new geographies or products, building the management team that will lead the company to an eventual exit. The business model works; the question is how big it can get.
- Valuation dynamics: Series C+ companies are valued on metrics closer to public-company multiples (revenue, ARR, EBITDA growth) than on pure team-and-market judgment. The gap between the approaches to valuation at seed vs. Series C is significant.
- Crossover investors entering: at later stages, hedge funds (★G215) and mutual funds begin to participate in private rounds, providing larger checks but applying public-market return expectations. The 2020–21 surge of crossover capital into late-stage venture created a wave of unicorns ($1B+ private valuations) that struggled in the post-2021 environment.
- The unicorn threshold: "unicorn" (company with $1B+ private valuation) became a meaningful concept from roughly 2012; by 2021 there were hundreds. The term has lost some precision. GAP / recency: the 2021–24 cycle dramatically altered what Series C and growth rounds look like; sources predate it.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.8` The IPO (Issuer & Process View) *(module: Investment Banking)* — “IB Z2.8 (the IPO, the natural next step)”
- → `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “Z2.7 (G215, crossover)”
- → `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries — “Z5.2 (exit routes)”
- → `G215` Crossover & growth-stage investing — “Z2.7 (G215, crossover)”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★G102”
- → `G27` Valuation multiples *(module: Private Equity)* — “★G27 (valuation multiples, now relevant).”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z2.1` The Funding Stages & the Round

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — the 2021–24 cycle dramatically altered what Series C and growth rounds look like; sources predate it

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.3` Series A & B: The Classic Venture Round (zone_order)

#### `venture-capital.z2.5` — Branch: Angel Investors & Micro-VC

- local ID `Z2.5` · tag `branch`
- **Quick definition (DOCUMENTED):** Individual angels and small specialized funds that provide the earliest capital to startups, before or alongside institutional venture, often operating within personal networks and using higher-risk/higher-failure-rate economics.

**Explainer (DOCUMENTED):**

- The angel: a high-net-worth individual — often a successful entrepreneur or operator — investing personal capital in early-stage companies. Angels may provide the first $25K–$500K into a company, before any institutional VC has looked.
- The micro-VC / nano-fund: small professional funds ($10–100M), often focused on a specific sector, geography, or founder community. Raised from institutional and high-net-worth LPs; make many small, early bets.
- Rolling funds: an innovation (prominent since ~2018) in which the GP raises capital on a rolling annual or quarterly basis from a subscriber base, rather than a traditional fixed-close fund. Allows continuous deployment but complicates vintage benchmarking.
- Scouts: a formal VC firm may extend its sourcing reach by providing capital to trusted individuals (often founders) to invest as "scouts," in exchange for a share of carry. A scout who discovers the next Airbnb gets paid; the firm gets access to a deal it wouldn't have seen.
- The risk profile: angels and micro-VCs have even higher failure rates than institutional venture, because they invest earlier with less evidence. Returns are correspondingly more power-law-skewed: a few early bets on Google, Twitter, or Uber defined angel fortunes.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “Z2.2 (the pre-seed/seed stage)”
- → `venture-capital.z3.2` Deal Flow & Sourcing — “Z3.2 (G212, deal flow)”
- → `venture-capital.z1.8` The Venture Platform & the Partnership — “Z1.8 (G216, scouts as a firm strategy)”
- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1 (G204, the funding stages).” [INFERRED type: mechanism]
- → `G212` Deal flow & sourcing — “Z3.2 (G212, deal flow)”
- → `G216` The venture platform & the partnership — “Z1.8 (G216, scouts as a firm strategy)”
- → `G204` The funding stages & the round — “Z2.1 (G204, the funding stages).” [INFERRED type: mechanism]

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business (zone_order); `venture-capital.z1.8` The Venture Platform & the Partnership (connects_to_hint); `venture-capital.z2.1` The Funding Stages & the Round (connects_to_hint); `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital (connects_to_hint)

#### `venture-capital.z2.6` — Branch: Multistage & Platform Funds

- local ID `Z2.6` · tag `branch`
- **Quick definition (DOCUMENTED):** Large venture firms that invest at every stage — from seed through growth — out of large flagship funds, competing on brand, platform, and the ability to follow winners with very large checks.

**Explainer (DOCUMENTED):**

- The multistage model: a firm like Andreessen Horowitz, Sequoia, or Accel invests at seed (small checks, establishing relationship), Series A, B, C, and growth (large checks, exercising pro-rata and follow-on rights). The goal is to own a meaningful stake in a winner from the earliest stage through exit.
- Fund size implications: large multistage funds ($1–15B+) must find companies capable of returning the entire fund (G202) — which means they need to target companies that can reach $5–15B+ valuations. This constrains what multistage funds can responsibly do at seed.
- The platform advantage: described in Z1.8 (G216), large firms offer founders recruiting, BD, PR, and network resources beyond capital. This is the explicit rationale for the platform model (Kupor documents a16z's platform team extensively).
- Concentration risk: large funds making large bets at every stage have high exposure to the same companies across multiple fund vintages. If a portfolio company underperforms dramatically, multiple funds can be marked down simultaneously.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z1.8` The Venture Platform & the Partnership — “Z1.8 (G216, the platform)”
- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1 (G204, stages)”
- → `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves — “Z4.4 (G209, follow-on and pro-rata)”
- → `G216` The venture platform & the partnership — “Z1.8 (G216, the platform)”
- → `G204` The funding stages & the round — “Z2.1 (G204, stages)”
- → `G209` Pro-rata rights, reserves & follow-on strategy — “Z4.4 (G209, follow-on and pro-rata)”
- → `G202` Power-law portfolio construction & the "return-the-fund" test — “★G202”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★G156.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.5` Branch: Angel Investors & Micro-VC (zone_order); `venture-capital.z1.8` The Venture Platform & the Partnership (connects_to_hint); `venture-capital.z2.1` The Funding Stages & the Round (connects_to_hint)

#### `venture-capital.z2.7` — Branch: Crossover & Growth-Stage Investing

- local ID `Z2.7` · tag `global` · home of `G215` Crossover & growth-stage investing
- **Quick definition (DOCUMENTED):** Late-stage pre-IPO venture in which public-market investors — hedge funds and mutual funds — cross into private financing rounds, blurring the boundary between private and public capital.

**Explainer (DOCUMENTED):**

- What crossover is: a hedge fund or long-only mutual fund (Tiger Global being the canonical example) makes an equity investment in a private company, often at Series C or later, expecting to hold through the IPO and into the public stock. The investment is at the intersection of the VC and public-market worlds.
- Why public investors cross over: they have access to large pools of capital, can move quickly, apply public-market valuation methodologies (revenue multiples, comps), and want earlier exposure to companies before they go public — and before the IPO premium is captured by others.
- The 2020–21 surge and the 2022–24 reversal: the crossover boom inflated late-stage private valuations dramatically; when public-market multiples compressed in 2022 (rising rates, risk-off environment), crossover investors withdrew rapidly, contributing to the private market valuation reset and the exit drought. GAP / recency: the post-2021 crossover retreat is the largest source gap in this zone; no source covers it.
- The blur: when hedge funds and mutual funds own large private positions, the distinction between public and private markets partially dissolves. Portfolio managers with both public and private holdings face mark-to-market complexity; their LPs face unexpected illiquidity.
- The link to ER: publicly covered stocks of crossover-funded companies provide the comps that crossover investors use to value the private round; the two valuation disciplines converge.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map *(module: Equity Research)* — “ER Z1.10 (the public side)”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★G102 (the IPO the crossover investor is betting on)”
- → `G27` Valuation multiples *(module: Private Equity)* — “★G27 (valuation multiples).”

**Referenced by (DERIVED):** 3 node(s) — `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel; `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map; `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — the post-2021 crossover retreat is the largest source gap in this zone; no source covers it

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.6` Branch: Multistage & Platform Funds (zone_order)

#### `venture-capital.z2.8` — The Sector & Thesis Lens

- local ID `Z2.8` · tag `branch`
- **Quick definition (DOCUMENTED):** Venture firms specialize by sector — software, biotech, fintech, deep tech, AI — and invest from an explicit thesis about where in the technology landscape the next power-law outcomes will occur.

**Explainer (DOCUMENTED):**

- Sector specialization: a generalist early-stage VC sees many industries; a specialist fund (biotech VC, fintech-focused fund, climate-tech fund) trades breadth for depth and can diligence companies more quickly and with more domain insight.
- The investment thesis (★G121): a VC firm's thesis is its structured argument for why a specific set of markets or technologies is about to produce venture-scale companies. It determines what deals the firm sees, how it evaluates them, and what support it can offer portfolio companies.
- Thesis-driven vs. opportunistic sourcing: thesis-driven firms proactively build relationships in their target sector before companies are even seeking capital; opportunistic firms respond to what comes through the door. The power law (G201) argues for thesis-driven sourcing — seeing the best deals in a category before everyone else sees them.
- AI as the current dominant thesis: as of 2022–24, the dominant venture investment thesis is the application of large language models and AI broadly across every sector. This has attracted both a wave of new companies and an enormous influx of capital. GAP / recency: AI's role as both the dominant venture investment thesis and a tool reshaping company-building and diligence is the largest recency gap in this module; none of the sources cover it.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.2` Deal Flow & Sourcing — “Z3.2 (G212, deal flow and sourcing)”
- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1 (G204).”
- → `G121` The investment thesis / variant perception *(module: Hedge Funds)* — “★G121 (investment thesis)”
- → `G212` Deal flow & sourcing — “Z3.2 (G212, deal flow and sourcing)”
- → `G201` The power law — “★G201”
- → `G204` The funding stages & the round — “Z2.1 (G204).”

**Referenced by (DERIVED):** 1 node(s) — `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — AI's role as both the dominant venture investment thesis and a tool reshaping company-building and diligence is the largest recency gap in this module; none of the sources cover it
- `recency` — Part 9 #2 — AI's dual role in venture (investment thesis and firm operations)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing (zone_order); `venture-capital.z2.1` The Funding Stages & the Round (connects_to_hint)

### Zone 3 — The Investment Process

#### `venture-capital.z3.1` — The Venture Process Overview

- local ID `Z3.1` · tag `process`
- **Quick definition (DOCUMENTED):** The venture investment process runs sourcing → selection → diligence → term sheet → structuring → close, shaped at every step by the power law's demand for picking the rare company capable of an outsized outcome.

**Explainer (DOCUMENTED):**

- The funnel shape: a firm may see thousands of companies per year and invest in a handful. The funnel is very wide at the top (cold inbound, warm intro, conference, scout network) and very narrow at the bottom (check written, board seat taken).
- How the power law reshapes process: the standard investment discipline of "minimize downside" partially inverts in venture. The worst investment mistake is not making a bad bet on a loser (you lose the check); it is failing to back a winner (you lose the entire asymmetric upside). So the VC's error function is asymmetric: false positives (investing in a loser) are survivable; false negatives (passing on the next Google) are career-defining failures.
- Speed vs. diligence: competitive rounds, especially at seed, can close in days. Later-stage rounds take weeks to months. Speed-diligence trade-off is an active tension.
- The steps:

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.2` Deal Flow & Sourcing — “Z3.2 → Z3.12”
- → `venture-capital.z3.12` The 409A Valuation — “Z3.2 → Z3.12”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2 (G201, the power law shapes the process)”
- → `venture-capital.z4.1` The Portfolio After the Check — “Z4.1 (post-close).”
- → `G201` The power law — “Z1.2 (G201, the power law shapes the process)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z2.8` The Sector & Thesis Lens (zone_order); `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (connects_to_hint)

#### `venture-capital.z3.2` — Deal Flow & Sourcing

- local ID `Z3.2` · tag `global` · home of `G212` Deal flow & sourcing
- **Quick definition (DOCUMENTED):** The top of the venture funnel — generating and accessing investable opportunities — where the power law makes seeing the best deals as decisive as picking well among average ones.

**Explainer (DOCUMENTED):**

- Why sourcing is existential: if the power law is true (a few companies produce almost all the returns), then missing the best deals is the primary risk. The VC who never saw Google or Facebook couldn't have invested, regardless of skill. Sourcing is not just operational; it is competitive.
- The sourcing channels: warm introductions from trusted founders and operators; proprietary networks built through content, events, and thought leadership; platform advantages (Z1.8, G216); scout networks; accelerator relationships (YC, Techstars); cold inbound (less useful; most top firms don't invest heavily from cold inbound alone).
- Proprietary vs. competitive: proprietary deal flow — seeing and winning a deal before others — is the VC's most valuable operational advantage. It comes from reputation, relationship depth, and platform resources.
- The signal problem: at early stages, there are few objective metrics to assess deal quality. Investors rely heavily on signal-from-referral (who is recommending this founder?) and signal-from-credibility (does this founder have a track record?). Both signals are imperfect and systematically biased toward familiar networks.
- The power-law argument for sourcing discipline: because the return on missing the best deal (a zero return, versus a 100× return) is so asymmetric, a VC who wants to invest in the best companies should invest time and reputation in being the first call for the best founders, not in developing a better filter for average deals.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “Z1.9”
- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1”
- → `venture-capital.z3.3` The Founder Bet — “Z3.3”
- → `venture-capital.z1.8` The Venture Platform & the Partnership — “Z1.8 (G216, platform as sourcing edge)”
- → `G216` The venture platform & the partnership — “Z1.8 (G216, platform as sourcing edge)”
- → `G201` The power law — “★G201 (the power law as the reason sourcing is decisive).”

**Referenced by (DERIVED):** 6 node(s) — `venture-capital.z1.2` The Power Law — Venture's Organizing Logic; `venture-capital.z1.8` The Venture Platform & the Partnership; `venture-capital.z2.5` Branch: Angel Investors & Micro-VC; `venture-capital.z2.8` The Sector & Thesis Lens; `venture-capital.z3.1` The Venture Process Overview; `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.1` The Venture Process Overview (zone_order); `venture-capital.z1.8` The Venture Platform & the Partnership (connects_to_hint); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) (connects_to_hint); `venture-capital.z2.1` The Funding Stages & the Round (connects_to_hint)

#### `venture-capital.z3.3` — The Founder Bet

- local ID `Z3.3` · tag `global` · home of `G213` The founder bet
- **Quick definition (DOCUMENTED):** Underwriting the team over the financials at the earliest stages — "the jockey, not the horse" — as the central and often dominant judgment of early-stage venture investing.

**Explainer (DOCUMENTED):**

- Why team dominates early: at the seed and Series A stage, there are no financials to model, no proven product-market fit, and often no revenue. The VC is buying the founder's judgment, resilience, and ability to attract talent and capital. The business plan will change; the person executing it matters most.
- Founder-market fit (Kupor's concept): the specific link between this founder's background, experience, and insight and the market problem she is attacking. The most defensible founders are those for whom this particular idea is not just plausible but inevitable given their biography — Martin Casado inventing software-defined networking because his entire career led there.
- The founder evaluation framework (Kupor): three axes — people (track record, unique insight, leadership and recruiting ability, the will to walk through walls), product (whether the product will be 10× better or cheaper than existing solutions, not merely marginally better), and market (is the TAM large enough to sustain a power-law outcome?).
- "Egomaniacal" vs. "strong convictions weakly held": founders need sufficient self-belief to ignore the inevitable stream of doubters, but must also incorporate market feedback and pivot. The combination — conviction + adaptability — is the hardest combination to identify in advance.
- The jockey/horse tension: investing in a great team in a small market is a canonical VC mistake. The founder bet requires a believable large market too.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction — “Z3.4 (market and product evaluation)”
- → `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “Z2.2”
- → `G121` The investment thesis / variant perception *(module: Hedge Funds)* — “★G121 (variant perception — the founder has a non-consensus view of the market)”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup; `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital; `venture-capital.z3.2` Deal Flow & Sourcing; `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.2` Deal Flow & Sourcing (zone_order); `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital (connects_to_hint)

#### `venture-capital.z3.4` — Evaluating the Opportunity: Market, Product & Traction

- local ID `Z3.4` · tag `core`
- **Quick definition (DOCUMENTED):** Alongside the founder assessment, the VC sizes the market (must be large enough to produce a power-law return), tests product-market fit, and reads the early traction metrics that signal whether the product is pulling customers or being pushed.

**Explainer (DOCUMENTED):**

- Market size: the fundamental filter. A company that executes perfectly but in a small market cannot return a venture fund (G202). VCs require large addressable markets (TAM) — typically $1B+ to justify a Series A bet, much larger for later stages. Market size is hardest to estimate for genuinely new markets (the Airbnb case: did it expand the travel market or substitute for hotels?).
- Product-market fit: the state in which a product is so compelling to its target customers that they feel compelled to use it, return to it, and tell others. Evidence includes low churn, strong net promoter scores, organic growth, and customer retention curves that flatten (rather than decay). Paul Graham's characterization: "People are buying your product even though you have a buggy MVP and terrible customer service."
- Traction metrics by stage: at seed, evidence might be 100 active users or a single passionate customer cohort. At Series A, a VC might look for $100K–$500K ARR, strong growth rates (doubling monthly or better), and early cohort retention. At growth stage, revenue, growth rate, and unit economics matter.
- The 10× rule (Kupor): for a product to overcome customer inertia and institutional resistance, it typically needs to be 10× better or 10× cheaper than the current best alternative. Marginal improvements do not displace entrenched behavior.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.3` The Founder Bet — “Z3.3 (the founder must be in a big enough market)”
- → `venture-capital.z3.2` Deal Flow & Sourcing — “Z3.2 (deal flow)”
- → `venture-capital.z4.6` Burn Rate & Runway — “Z4.6 (G214, burn and the runway-to-next-milestone)”
- → `G214` Burn rate & runway — “Z4.6 (G214, burn and the runway-to-next-milestone)”
- → `G201` The power law — “★G201”
- → `G212` Deal flow & sourcing — “G212.”

**Referenced by (DERIVED):** 5 node(s) — `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap; `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base; `venture-capital.z3.3` The Founder Bet; `venture-capital.z3.5` Venture Due Diligence (inherited); `venture-capital.z4.6` Burn Rate & Runway

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.3` The Founder Bet (zone_order); `venture-capital.z3.2` Deal Flow & Sourcing (connects_to_hint)

#### `venture-capital.z3.5` — Venture Due Diligence (inherited)

- local ID `Z3.5` · tag `core`
- **Quick definition (DOCUMENTED):** Venture diligence is faster and lighter early-stage than PE diligence and heavier later, but follows the same evidence-gathering logic: verifying what the founder claims and identifying the risks that aren't in the pitch deck.

**Explainer (DOCUMENTED):**

- Reuse ★G28 (due diligence): the same systematic investigation logic — financial, operational, legal, market — applied with different evidence sources and different time constraints.
- The speed tension: seed-stage rounds can close in a week; a VC that requires six months of diligence will lose the deal. Diligence depth scales with stage: seed is almost purely reference-based and conversation-based; growth-stage diligence is much closer to PE diligence with financial models, customer interviews, and legal review.
- Reference calls and founder background: at early stages, reference calls on the founder — from prior employers, co-founders, customers, and investors — are among the most valuable diligence inputs available.
- Customer and technical diligence: at Series B and beyond, a serious VC will call customers to verify usage, retention, and NPS claims, and may bring in a technical advisor to assess the engineering team's work.
- What diligence cannot answer: at early stages, no amount of diligence can tell you whether the product will find a market. This is why ★G213 (the founder bet) takes precedence over quantitative analysis at seed and Series A.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction — “Z3.4”
- → `venture-capital.z3.6` The Term Sheet (inherited, venture lens) — “Z3.6”
- → `G28` Due diligence *(module: Private Equity)* — “★G28 (the global, contributed by PE)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction (zone_order)

#### `venture-capital.z3.6` — The Term Sheet (inherited, venture lens)

- local ID `Z3.6` · tag `core`
- **Quick definition (DOCUMENTED):** The venture term sheet is the same non-binding document as in PE but splits into two buckets the founder must read together — economics (how the money is made) and control (who makes decisions) — and getting either wrong has lasting consequences.

**Explainer (DOCUMENTED):**

- Reuse ★G46 (term sheet, contributed by PE): a non-binding document setting the headline terms of an investment. In venture, it is typically four to ten pages.
- The Feld & Mendelson organizing principle: the term sheet has only two things that actually matter — economics (valuation, option pool, liquidation preference, anti-dilution, pay-to-play) and control (board composition, protective provisions, drag-along). Everything else is a second-order term.
- Economic terms: set the price (G205), the option pool (G207), the liquidation preference and participation (★G38), the anti-dilution mechanism (★G39), vesting schedules, and pay-to-play provisions.
- Control terms: board composition (G211), protective provisions (G211, the veto rights), drag-along rights (★G43), information rights, right of first refusal.
- Founder-friendly vs. investor-friendly: the market cycle determines which side has more leverage. In a hot market, founders negotiate away board seats, eliminate liquidation preference participation, and set large pre-money valuations. In a down market, investors demand more protection and more control. The 2022 reset sharply shifted leverage back toward investors.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 → Z3.12 (each key economic/control term in detail)”
- → `venture-capital.z3.12` The 409A Valuation — “Z3.7 → Z3.12 (each key economic/control term in detail)”
- → `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions — “Z4.2 (G211, governance)”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2 (how the power law makes this the moment of maximum leverage for the VC if the deal is competitive).” [INFERRED type: causal]
- → `G46` Term sheet *(module: Private Equity)* — “★G46”
- → `G211` VC governance: board seats, information rights & protective provisions — “Z4.2 (G211, governance)”
- → `G38` Liquidation preference *(module: Private Equity)* — “★G38”
- → `G39` Anti-dilution *(module: Private Equity)* — “★G39”
- → `G43` Drag-along / Tag-along *(module: Private Equity)* — “★G43”

**Referenced by (DERIVED):** 3 node(s) — `venture-capital.z2.3` Series A & B: The Classic Venture Round; `venture-capital.z3.5` Venture Due Diligence (inherited); `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.5` Venture Due Diligence (inherited) (zone_order); `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (connects_to_hint)

#### `venture-capital.z3.7` — Pre-Money & Post-Money Valuation

- local ID `Z3.7` · tag `global` · home of `G205` Pre-money & post-money valuation
- **Quick definition (DOCUMENTED):** The round-pricing identity (post-money = pre-money + new investment) that determines how much ownership new capital buys — the single most consequential arithmetic in a venture financing, and the source of the most common early negotiation miscommunication.

**Explainer (DOCUMENTED):**

- The identity: post-money valuation = pre-money valuation + amount of new investment. New investor ownership % = new investment ÷ post-money. This is simple but routinely misunderstood.
- The verbal trap (Feld & Mendelson): when a VC says "I'll invest $5M at a $20M valuation," she almost always means $20M post-money — implying a $15M pre-money and 25% ownership. A founder who hears "$20M pre-money" calculates 20% dilution. The five-point gap is real and compounds through subsequent rounds.
- Why there is no model: at early stages, the pre-money valuation is negotiated, not derived from a DCF or from comps in any rigorous sense. There are no cash flows to discount. Comparables are loose. The number reflects market conditions, the GP's conviction, and the founder's leverage.
- The relationship to dilution (★G42): each round's pre-money sets the denominator that determines how much of the company each prior investor retains. A lower pre-money at any round shrinks prior holders' stakes.
- The relationship to the option pool (G207): the option pool expansion happens inside the pre-money, making the effective pre-money lower than the stated pre-money. This is the pre-money shuffle.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens) — “Z3.8 (cap table mechanics)” [INFERRED type: mechanism]
- → `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle — “Z3.9 (G207, option pool shuffle)”
- → `G40` Cap table *(module: Private Equity)* — “★G40 (cap table)”
- → `G42` Dilution *(module: Private Equity)* — “★G42 (dilution)”
- → `G207` The option pool & the pre-money shuffle — “Z3.9 (G207, option pool shuffle)”
- → `G205` Pre-money & post-money valuation — “★G205. Cross-module: PE Z2.x uses the pre/post identity too (★G41 in PE, which covers the same concept from the buyout side — venture is the dominant context for this arithmetic).”
- → `G41` Pre-money / Post-money *(module: Private Equity)* — “★G205. Cross-module: PE Z2.x uses the pre/post identity too (★G41 in PE, which covers the same concept from the buyout side — venture is the dominant context for this arithmetic).”

**Referenced by (DERIVED):** 8 node(s) — `venture-capital.z2.1` The Funding Stages & the Round; `venture-capital.z2.3` Series A & B: The Classic Venture Round; `venture-capital.z3.6` The Term Sheet (inherited, venture lens); `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens); `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle; `venture-capital.z3.11` The SAFE & the Convertible Note; `venture-capital.z3.12` The 409A Valuation; `venture-capital.z5.3` The Exit Waterfall: Who Gets What

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.6` The Term Sheet (inherited, venture lens) (zone_order)

#### `venture-capital.z3.8` — The Cap Table & Dilution (inherited, venture lens)

- local ID `Z3.8` · tag `core`
- **Quick definition (DOCUMENTED):** The cap table is the evolving ledger of who owns what — shares, options, warrants, and ownership percentages — and each venture round dilutes existing holders pro-rata to make room for new capital.

**Explainer (DOCUMENTED):**

- Reuse ★G40 (cap table, contributed by PE): the master ledger of equity ownership. In venture, the cap table grows dramatically more complex round over round, as each new series adds a new class of preferred stock with its own liquidation preference.
- The dilution mechanism (★G42): when new shares are issued, every existing holder's percentage ownership falls proportionally — this is dilution. If the company is worth more at each round, dilution is acceptable (you own less of a bigger pie). If the company is flat or down, dilution is damaging.
- Round-by-round evolution: at founding, the cap table is clean — founders hold common stock. After seed, a SAFE holder or note holder is added. After Series A, preferred Series A shares appear, with their own rights. After Series B, another preferred class. The table grows until the exit, when it determines the distribution (Z5.3).
- Founder dilution across stages: a typical founder starts at ~80% (the rest to a co-founder and initial employees), drops to ~60% after seed, ~45% after Series A, ~30% after Series B, ~20% by Series C. By IPO, founders may hold 10–20%. The dollar value of that stake can still be enormous if the company is worth $10B.
- SAFE mechanics in the cap table: SAFEs (G206) appear on the cap table only when they convert at the next priced round. Prior to conversion, they are not equity — but their conversion terms determine how much they will dilute existing holders.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, the pre/post-money sets the price)” [INFERRED type: causal]
- → `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle — “Z3.9 (G207, option pool)”
- → `venture-capital.z5.3` The Exit Waterfall: Who Gets What — “Z5.3 (exit waterfall).” [INFERRED type: mechanism]
- → `G40` Cap table *(module: Private Equity)* — “★G40”
- → `G42` Dilution *(module: Private Equity)* — “★G42”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, the pre/post-money sets the price)” [INFERRED type: causal]
- → `G207` The option pool & the pre-money shuffle — “Z3.9 (G207, option pool)”

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z3.7` Pre-Money & Post-Money Valuation; `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.7` Pre-Money & Post-Money Valuation (zone_order)

#### `venture-capital.z3.9` — The Option Pool & the Pre-Money Shuffle

- local ID `Z3.9` · tag `global` · home of `G207` The option pool & the pre-money shuffle
- **Quick definition (DOCUMENTED):** The employee equity reserve (ESOP), and the VC convention of requiring the option pool to be expanded inside the pre-money valuation — the "pre-money shuffle" — so that the dilution falls on existing shareholders rather than on new investors.

**Explainer (DOCUMENTED):**

- The option pool: equity reserved for employees, advisors, and contractors, typically 10–20% of fully diluted shares at Series A. Options incentivize the team that will build the company between financing rounds.
- The shuffle mechanic (Feld & Mendelson): VCs typically insist that the option pool be expanded (or created) as part of the Series A before the new investment is priced. This means the option pool shares reduce the pre-money, not the post-money. Example: a $20M pre-money with a required 20% option pool that needs to be created from scratch effectively gives the founders a $16M pre-money (the 20% comes out of the existing holders). This reduces what founders were told they were getting.
- The negotiation: founders should understand the effective pre-money (pre-money minus the new-option-pool creation) and try to minimize the size of the option pool required at closing. VCs, conversely, want a large option pool so future hires don't require additional dilution before the next round.
- Issued vs. unissued options: Feld & Mendelson make explicit that the pool the VCs are discussing is unissued options — not the options already granted. Adding existing grants to the required pool is a trap to watch for.
- The 409A connection: the option pool determines how many options will be issued; the 409A valuation (G208) sets the strike price of those options.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, pre-money)”
- → `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens) — “Z3.8 (cap table)”
- → `venture-capital.z3.12` The 409A Valuation — “Z3.12 (G208, 409A). Source: *Venture Deals*”
- → `G42` Dilution *(module: Private Equity)* — “★G42 (dilution)”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, pre-money)”
- → `G208` The 409A valuation — “Z3.12 (G208, 409A). Source: *Venture Deals*”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z2.3` Series A & B: The Classic Venture Round; `venture-capital.z3.7` Pre-Money & Post-Money Valuation; `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens); `venture-capital.z3.12` The 409A Valuation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens) (zone_order); `venture-capital.z3.7` Pre-Money & Post-Money Valuation (connects_to_hint)

#### `venture-capital.z3.10` — Economic Terms: Liquidation Preference & the Stack (inherited)

- local ID `Z3.10` · tag `core`
- **Quick definition (DOCUMENTED):** The liquidation preference grants preferred shareholders their investment back (sometimes more) before common holders receive anything, and across multiple rounds these preferences stack into a structure that can dominate the exit outcome in weak scenarios.

**Explainer (DOCUMENTED):**

- Reuse ★G38 (liquidation preference, contributed by PE) and ★G37 (preferred equity): the two globals that carry the core concept. In venture, preferred stock is the standard instrument for every priced round (G204).
- The two components (Feld & Mendelson, Chapter 5): the preference (how much preferred holders get back: typically 1×, meaning they recover their investment before common gets anything) and participation (do preferred holders also share in the remaining proceeds alongside common, after their preference is returned?). Non-participating preferred holders choose between taking their preference or converting to common; participating preferred holders take both.
- The multi-round stack: a company that has raised five priced rounds has five layers of preferred stock, each with its own liquidation preference. In a weak exit, the preferences are paid out in reverse chronological order (most recent first, in a senior/subordinate structure), and common holders — founders and employees — may receive nothing.
- Pay-to-play: a provision (Feld & Mendelson, Chapter 5) requiring existing investors to participate in a down round (G210) or lose some or all of their preferred-stock protections. Pay-to-play provisions are friendly to founders in difficult financings because they prevent investors from sitting on their preferences without supporting the company.
- When the stack is invisible vs. decisive: at a $2B exit for a company that raised $50M, every preferred series converts to common because the per-share value is so high. At a $40M exit for the same company, the $50M in preferences means common gets nothing. The disambiguation callout in Part 1 covers this.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z5.3` The Exit Waterfall: Who Gets What — “Z5.3 (exit waterfall, where the stack resolves)” [INFERRED type: mechanism]
- → `venture-capital.z4.7` The Down Round & the Recap — “Z4.7 (G210, the down round triggers the stack acutely).”
- → `G38` Liquidation preference *(module: Private Equity)* — “★G38”
- → `G37` Preferred equity *(module: Private Equity)* — “★G37”
- → `G39` Anti-dilution *(module: Private Equity)* — “★G39 (anti-dilution)”
- → `G210` The down round & the recap — “Z4.7 (G210, the down round triggers the stack acutely).”

**Referenced by (DERIVED):** 3 node(s) — `venture-capital.z3.12` The 409A Valuation; `venture-capital.z4.7` The Down Round & the Recap; `venture-capital.z5.3` The Exit Waterfall: Who Gets What

**Inline source citations (DERIVED from the text):** Feld & Mendelson Chapter 5

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle (zone_order)

#### `venture-capital.z3.11` — The SAFE & the Convertible Note

- local ID `Z3.11` · tag `global` · home of `G206` The SAFE & the convertible note
- **Quick definition (DOCUMENTED):** Early-stage instruments that accept an investor's money today and defer pricing to a future priced round, bridged by a valuation cap and/or a discount rate — the standard instruments of pre-seed and seed investing.

**Explainer (DOCUMENTED):**

- The convertible note: a debt instrument with an interest rate, a maturity date (when the company must either repay or convert), a discount rate (the percentage below the next round's price at which the note converts), and often a valuation cap (the maximum valuation at which the note converts, regardless of how high the next round's pre-money is). It is debt until it converts; if the company fails before a priced round, noteholders are creditors.
- The SAFE (Simple Agreement for Future Equity, introduced by Y Combinator ~2013): similar economic terms (cap, discount) but not debt — no interest, no maturity. The investor receives no rights until conversion. SAFEs convert at the next priced round automatically. If the company fails, SAFE holders receive nothing because they are not creditors.
- The cap and discount bridge: a $1M SAFE with a $10M valuation cap will convert into as many shares as a $1M investment at $10M pre-money — regardless of what the Series A pre-money actually is. If the Series A is at $20M pre-money, the SAFE holder gets twice as many shares as someone investing $1M in the round at the round price. The cap protects early investors from having their early risk diluted away by a high subsequent round price.
- Why they exist: at pre-seed and seed, negotiating a full priced round (legal costs, valuation debate, preferred-stock terms) is disproportionately burdensome. SAFEs and notes are simple (a few pages), fast, and defer the hard conversation to when there is more information.
- The risk of stacking SAFEs: a company that raises multiple SAFEs before a priced round can find that the conversion at Series A creates substantial dilution for founders — all the SAFE holders convert at their capped prices and the resulting cap table can be surprising. This was a meaningful issue in 2020–22 for companies that raised large pre-seed and seed rounds on SAFEs.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “Z2.2 (seed stage, where SAFEs/notes are the norm)”
- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, the priced round that SAFEs convert into)”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, the priced round that SAFEs convert into)” [note attribution ambiguous]

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z2.1` The Funding Stages & the Round; `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) (zone_order); `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital (connects_to_hint); `venture-capital.z3.7` Pre-Money & Post-Money Valuation (connects_to_hint)

#### `venture-capital.z3.12` — The 409A Valuation

- local ID `Z3.12` · tag `global` · home of `G208` The 409A valuation
- **Quick definition (DOCUMENTED):** The independent third-party valuation of a private company's common stock required by the IRS under section 409A to set a fair-market-value strike price for employee stock options — and the reason the option strike price is always far below the preferred round price.

**Explainer (DOCUMENTED):**

- Why it exists: IRS section 409A requires that options be granted at or above the fair market value of the underlying stock to avoid adverse tax treatment for the employee. If options are granted below fair market value, the holder owes taxes immediately on grant (not on exercise), plus penalties.
- Why common is worth far less than preferred: preferred stock carries liquidation preferences (★G38), conversion rights, and other protections that make it more valuable per share than common. The 409A valuation applies a discount to reflect the subordinate economic and control rights of common stock. A Series B preferred-stock round at a $500M post-money may yield a 409A common-stock value of $2–5 per share versus a preferred price of $10 per share.
- The independence requirement: 409A valuations must be conducted by a qualified, independent third-party appraiser. Common service providers include Carta and other cap-table-management platforms.
- Refresh cadence: companies typically refresh the 409A valuation every 12 months or after a material event (a new financing round, an M&A transaction, a significant change in business fundamentals). Options granted between a round close and the next 409A use the last 409A's common-stock value.
- The preferred/common gap and its effect on employee perception: employees who receive options priced at $1 per share while the company has a $50-per-share preferred round price may not intuitively understand the value of their equity. Communicating the gap — and what it means at various exit scenarios — is a governance and retention challenge.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle — “Z3.9 (G207, options are struck at the 409A price)”
- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, the round price that the 409A sits below)”
- → `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) — “Z3.10 (the preferred/common gap is the same economics as the liq-pref vs. common gap).” [INFERRED type: contrast / boundary]
- → `G207` The option pool & the pre-money shuffle — “Z3.9 (G207, options are struck at the 409A price)”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, the round price that the 409A sits below)”

**Referenced by (DERIVED):** 3 node(s) — `venture-capital.z3.1` The Venture Process Overview; `venture-capital.z3.6` The Term Sheet (inherited, venture lens); `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — Part 9 #4 — regulatory/legal depth (409A, exemptions, CFIUS, crypto financing) beyond accredited-investor basics (needed source: venture securities/regulatory source)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.11` The SAFE & the Convertible Note (zone_order); `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) (connects_to_hint); `venture-capital.z3.7` Pre-Money & Post-Money Valuation (connects_to_hint); `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle (connects_to_hint)

### Zone 4 — Portfolio & Value-Add

#### `venture-capital.z4.1` — The Portfolio After the Check

- local ID `Z4.1` · tag `core`
- **Quick definition (DOCUMENTED):** Once invested, the VC shifts from picking to helping — taking a board seat, providing strategic support, and accompanying the company through the long road to exit while monitoring whether the power-law bet is playing out.

**Explainer (DOCUMENTED):**

- The pick-to-help transition: the investment decision is binary (invest or pass); the post-investment relationship is continuous. The VC's role changes from evaluator to partner, with a board seat (G211) as the formal mechanism.
- What "help" looks like: recruiting (the most common request from portfolio companies, per Kupor — VCs with large networks can open doors to executives, engineers, and early customers); strategic advice (framing the next round, navigating a pivot); business development (introductions to potential customers, partners, and acquirers); follow-on financing (exercising pro-rata rights and reserves, G209).
- The monitoring obligation: the VC also monitors. At each board meeting, she reviews financial performance against plan, headcount against budget, burn and runway (G214), and the company's progress toward the next financing milestone.
- The power law again: not all portfolio companies get the same time and attention. The best-performing companies attract the most support (and more capital via follow-on). This is rational given the power law — the few winners deserve the most help. The underperformers may be triage'd.
- The founder relationship: the VC-founder relationship can span 8–12 years. The quality of this relationship — built on trust and candor — often matters more than any specific tactical input.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions — “Z4.2 (G211, board/governance)”
- → `venture-capital.z5.1` The Exit: Why Everything Points Here — “Z5.1 (exit, the end of the relationship)”
- → `venture-capital.z1.8` The Venture Platform & the Partnership — “Z1.8 (G216, platform support)”
- → `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves — “Z4.4 (G209, follow-on)”
- → `venture-capital.z4.6` Burn Rate & Runway — “Z4.6 (G214, monitoring burn).”
- → `G211` VC governance: board seats, information rights & protective provisions — “Z4.2 (G211, board/governance)”
- → `G216` The venture platform & the partnership — “Z1.8 (G216, platform support)”
- → `G209` Pro-rata rights, reserves & follow-on strategy — “Z4.4 (G209, follow-on)”
- → `G214` Burn rate & runway — “Z4.6 (G214, monitoring burn).”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z3.1` The Venture Process Overview

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z3.12` The 409A Valuation (zone_order); `venture-capital.z1.8` The Venture Platform & the Partnership (connects_to_hint)

#### `venture-capital.z4.2` — VC Governance: Board Seats, Information Rights & Protective Provisions

- local ID `Z4.2` · tag `global` · home of `G211` VC governance: board seats, information rights & protective provisions
- **Quick definition (DOCUMENTED):** The minority-investor control toolkit — influence exercised through board representation and veto rights rather than through the majority-control ownership of a buyout — the mechanism by which a VC shapes a company without owning it.

**Explainer (DOCUMENTED):**

- The board of directors: a VC typically takes one board seat at Series A (often as part of a five-person board: two founders, two investors, one independent). The board seat is the formal channel for oversight, strategy, and — in extremis — management changes.
- Information rights: the contractual right (in the term sheet, Z3.6) to receive regular financial statements, board observer status, and access to audited financials. These rights matter most when things go wrong and the VC needs to monitor a company she doesn't control.
- Protective provisions (vetoes): contractual rights granted to preferred shareholders that require their consent before the company can take certain major actions — selling the company, issuing new securities, incurring debt above a threshold, changing the certificate of incorporation. These provisions let a minority investor block decisions that would damage its position.
- VC governance vs. PE control: the PE buyout investor owns a majority and decides; the VC minority investor persuades and vetoes. The critical consequence: a VC cannot force a founder to sell (unless drag-along rights apply, ★G43), cannot unilaterally replace the CEO (unless board dynamics allow it), and cannot set strategy over the founder's objection in most cases.
- The fiduciary complexity (Kupor, Chapter 13 — "In Trados We Trust"): board members owe fiduciary duties to all shareholders, including common holders (founders and employees). When a company is sold at a price that returns the preferred preferences but gives common nothing, board members face potential liability. The Trados case is the canonical VC governance cautionary tale.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.6` The Term Sheet (inherited, venture lens) — “Z3.6 (the term sheet provisions that create these rights)”
- → `venture-capital.z4.7` The Down Round & the Recap — “Z4.7 (G210, down round, where governance is tested)”
- → `G210` The down round & the recap — “Z4.7 (G210, down round, where governance is tested)”
- → `G43` Drag-along / Tag-along *(module: Private Equity)* — “★G43”
- → `G44` Minority shareholder rights *(module: Private Equity)* — “★G44.”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z2.3` Series A & B: The Classic Venture Round; `venture-capital.z3.6` The Term Sheet (inherited, venture lens); `venture-capital.z4.1` The Portfolio After the Check; `venture-capital.z4.6` Burn Rate & Runway

**Inline source citations (DERIVED from the text):** Kupor Chapter 13

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.1` The Portfolio After the Check (zone_order); `venture-capital.z3.6` The Term Sheet (inherited, venture lens) (connects_to_hint)

#### `venture-capital.z4.3` — Power-Law Portfolio Construction & the "Return-the-Fund" Test

- local ID `Z4.3` · tag `global` · home of `G202` Power-law portfolio construction & the "return-the-fund" test
- **Quick definition (DOCUMENTED):** The discipline of building a portfolio in which every bet is sized and targeted to be capable of returning the entire fund on its own — using ownership targets rather than diversification to allocate capital.

**Explainer (DOCUMENTED):**

- The return-the-fund test: for a $500M fund, each investment should have a plausible path to generating $500M+ in returns to the fund. This does not mean every investment will; it means that the analysis at the time of investment should make that outcome believable — otherwise the bet cannot be a power-law winner, and the VC is essentially making a diversified allocation that cannot justify the illiquidity or the fees.
- Ownership targets: the test is a function of ownership. If the VC needs a $500M return and the portfolio company is expected to be worth $2B at exit, the VC needs to own ~25% of the company at exit. This sets the minimum ownership target at investment, which in turn sets the check size relative to the round (you need to buy enough ownership to reach the target after dilution from future rounds).
- Portfolio concentration vs. diversification: this logic inverts the standard diversification argument. A VC running a $500M fund cannot afford to make fifty equal-sized $10M bets and call it diversification — no single investment can return the fund at $10M. The portfolio construction is concentrated in terms of conviction, even if there are many positions.
- The implication for follow-on: if the return-the-fund test passes at Series A, the VC should maintain ownership through subsequent rounds (pro-rata, G209) to ensure the stake hasn't been diluted away by the time the winner is worth enough to return the fund.
- The Fundamental Law of Active Management (★G115) — inverted: in quantitative and long-only active management, the Fundamental Law says returns scale with breadth (more bets × higher IC). Venture inverts this: the power law makes breadth a trap (spreading capital too thin can't produce fund-returners). Extreme low breadth + extreme high required skill-per-bet is the right framing.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.2` Fundamental Research & Valuation *(module: Hedge Funds)* — “HF Z3.2”
- → `venture-capital.z1.2` The Power Law — Venture's Organizing Logic — “Z1.2 (★G201, the power law is the reason for this discipline)”
- → `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves — “Z4.4 (G209, reserves and follow-on to maintain ownership)”
- → `G201` The power law — “Z1.2 (★G201, the power law is the reason for this discipline)”
- → `G209` Pro-rata rights, reserves & follow-on strategy — “Z4.4 (G209, reserves and follow-on to maintain ownership)”
- → `G115` The Fundamental Law of Active Management *(module: Hedge Funds)* — “★G115 (the Fundamental Law, inverted)”

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z1.2` The Power Law — Venture's Organizing Logic; `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions (zone_order); `venture-capital.z1.2` The Power Law — Venture's Organizing Logic (connects_to_hint)

#### `venture-capital.z4.4` — Pro-Rata Rights, Follow-On Strategy & Reserves

- local ID `Z4.4` · tag `global` · home of `G209` Pro-rata rights, reserves & follow-on strategy
- **Quick definition (DOCUMENTED):** The contractual right to invest in later rounds to maintain ownership percentage, combined with the fund-level discipline of reserving capital to double down on the portfolio's winners.

**Explainer (DOCUMENTED):**

- Pro-rata rights: a contractual term (often in the original term sheet, Z3.6) giving a VC the right — but not the obligation — to invest in the company's next financing round at the same terms as new investors, in an amount sufficient to maintain its ownership percentage. Without pro-rata, every subsequent round dilutes the early investor.
- The reserve ratio: a fund's reserve ratio is the proportion of its committed capital set aside for follow-on investments (vs. new investments). Typical VC funds hold reserves of 50–70% of committed capital for follow-on into existing portfolio companies. The reserve allocation depends on the fund's strategy, stage focus, and expected company capital needs.
- The winners-only discipline: the key strategic decision is which companies to follow into subsequent rounds. A VC who follows every investment proportionally is not exercising judgment — they are passively maintaining dilution protection. The power law says: reserve your follow-on capital for the companies showing signs of being the rare winner. Doubling down on losers to recover cost is a trap.
- Reserves and fund timing: late-vintage investments (made in years 4–5 of the investment period) leave less time for the company to develop and require less reserve because there are fewer rounds remaining before the fund's harvest period. Kupor discusses this at length — for founders, understanding where the fund is in its lifecycle matters for predicting the VC's follow-on capacity.
- The pro-rata right and its market: in hot markets, pro-rata rights are often exercised and honored; in competitive rounds, companies sometimes exclude existing investors to add new strategic ones. The pro-rata right is a negotiated term, not an absolute guarantee.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test — “Z4.3 (G202, portfolio construction — reserves enable maintaining ownership in winners)”
- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1 (G204, each new round triggers pro-rata considerations).”
- → `G202` Power-law portfolio construction & the "return-the-fund" test — “Z4.3 (G202, portfolio construction — reserves enable maintaining ownership in winners)”
- → `G39` Anti-dilution *(module: Private Equity)* — “★G39 (anti-dilution is a different protection: adjusting price, not maintaining percentage)”
- → `G204` The funding stages & the round — “Z2.1 (G204, each new round triggers pro-rata considerations).”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z2.6` Branch: Multistage & Platform Funds; `venture-capital.z4.1` The Portfolio After the Check; `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test; `venture-capital.z4.7` The Down Round & the Recap

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test (zone_order); `venture-capital.z2.1` The Funding Stages & the Round (connects_to_hint)

#### `venture-capital.z4.5` — The Venture Markup & Mark-to-Market

- local ID `Z4.5` · tag `global` · home of `G203` The venture markup & mark-to-market
- **Quick definition (DOCUMENTED):** The convention of carrying a venture holding at its most recent round price, producing paper gains (TVPI) that may diverge sharply from realized cash (DPI) — the source of venture's distinctive reporting complexity and the reason "paper unicorn" and "realized returns" require separate tracking.

**Explainer (DOCUMENTED):**

- The convention: when a VC-backed company raises a new round at a higher valuation, the VC marks up all its holdings in that company to the new price. A firm that invested $5M for 20% of a company that is now worth $500M (in a new round) marks its position to $100M — even if no shares have been sold.
- The paper vs. cash distinction (★G3): TVPI (total value to paid-in) counts both realized cash and marked-up unrealized holdings. DPI (distributions to paid-in) counts only realized cash. In PE, this gap is moderated by regular exits and audited valuations. In venture, the gap can be enormous: a fund with several "unicorn" holdings may show a 5× TVPI and a 0.1× DPI for years.
- Why markups matter to LPs: LPs report their portfolios to their own beneficiaries (university boards, pension fund trustees) using the marked-up valuations. A high TVPI is useful for reporting — but only DPI pays the university's operating budget. The 2021 vintage of VC funds saw massive TVPIs based on inflated late-stage round prices; when those companies' implied valuations collapsed in 2022–24, TVPIs compressed sharply.
- The markup game: critics argue that aggressive markups — carried at the most recent round price even when the company's trajectory has worsened — inflate apparent fund performance and assist in fundraising for subsequent funds. This is an incentive misalignment between the GP (who benefits from high TVPI for fundraising) and the LP (who needs DPI).
- Connecting to the J-curve (★G4): the markup convention makes the reported J-curve shallower than the cash J-curve. The trough is narrowed because marked-up positions look positive before any cash is returned. This can give LPs a false sense of how well the fund is doing in early years.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z1.7` The J-Curve in Venture (inherited) — “Z1.7 (the J-curve)”
- → `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “Z1.9 (return metrics)”
- → `venture-capital.z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited) — “Z5.4 (DPI vs. TVPI at the fund level)” [INFERRED type: contrast / boundary]
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★G1/G2/G3”
- → `G2` MOIC / Multiple of Money *(module: Private Equity)* — “★G1/G2/G3”
- → `G3` DPI / RVPI / TVPI *(module: Private Equity)* — “★G1/G2/G3”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z1.7` The J-Curve in Venture (inherited); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited); `venture-capital.z5.1` The Exit: Why Everything Points Here; `venture-capital.z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves (zone_order); `venture-capital.z1.7` The J-Curve in Venture (inherited) (connects_to_hint); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) (connects_to_hint)

#### `venture-capital.z4.6` — Burn Rate & Runway

- local ID `Z4.6` · tag `global` · home of `G214` Burn rate & runway
- **Quick definition (DOCUMENTED):** The startup's cash-consumption rate and the number of months of survival that current cash buys — the company's clock, driving every financing decision, every milestone target, and every conversation with its board and investors.

**Explainer (DOCUMENTED):**

- Burn rate defined: the net amount of cash a company spends each month — gross cash out minus any cash in from revenues. A pre-revenue company burning $300K/month has a gross burn equal to its net burn. A company with $100K of monthly revenue burning $400K gross has a net burn of $300K.
- Runway: burn rate ÷ cash on hand = months of runway (time to zero). A company with $3M in the bank burning $300K/month has 10 months of runway. This is the clock.
- Why runway to the next milestone matters more than runway to zero: a company that runs to zero is dead. But a company that raises its next round after a good milestone has a much better chance of survival than one that raises in desperation with three months left. The rule of thumb: start raising at 12–18 months of runway. By the time a round closes (typically 3–6 months), the company has 6–12 months left.
- The financing treadmill: if each new round buys only 12–18 months of runway, the company is perpetually on the treadmill — close a round, deploy, raise again. This is expected and normal; the question is whether each round's milestone justifies a higher valuation.
- Burn rate as a governance signal: the board (G211) monitors burn relative to plan. A company burning faster than planned without proportional progress is a warning signal that requires either a strategic change or an earlier-than-planned raise.
- The relationship to the down round (G210): a company that runs out of runway without achieving its next milestone must raise a flat or down round (G210), which is damaging to cap table and morale.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z2.1` The Funding Stages & the Round — “Z2.1 (G204, runway determines when the next round must happen)” [INFERRED type: causal]
- → `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction — “Z3.4 (milestone achievement justifies a higher round price)”
- → `venture-capital.z4.7` The Down Round & the Recap — “Z4.7 (G210, what happens when burn exceeds plan)”
- → `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions — “Z4.2 (G211, board monitors burn).”
- → `G204` The funding stages & the round — “Z2.1 (G204, runway determines when the next round must happen)” [INFERRED type: causal]
- → `G210` The down round & the recap — “Z4.7 (G210, what happens when burn exceeds plan)”
- → `G211` VC governance: board seats, information rights & protective provisions — “Z4.2 (G211, board monitors burn).”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z2.1` The Funding Stages & the Round; `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction; `venture-capital.z4.1` The Portfolio After the Check; `venture-capital.z4.7` The Down Round & the Recap

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.5` The Venture Markup & Mark-to-Market (zone_order); `venture-capital.z2.1` The Funding Stages & the Round (connects_to_hint); `venture-capital.z3.4` Evaluating the Opportunity: Market, Product & Traction (connects_to_hint); `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions (connects_to_hint)

#### `venture-capital.z4.7` — The Down Round & the Recap

- local ID `Z4.7` · tag `global` · home of `G210` The down round & the recap
- **Quick definition (DOCUMENTED):** A financing priced below the prior round, triggering anti-dilution protections for existing preferred holders, potentially reordering the liquidation-preference stack, and damaging morale and the cap table simultaneously — venture's most painful event.

**Explainer (DOCUMENTED):**

- Definition: a round in which the pre-money valuation (G205) is lower than the post-money valuation of the previous round. If a company raised a Series B at a $200M post-money and now raises a Series C at a $150M pre-money, that is a down round.
- Anti-dilution triggers (★G39): most preferred stock includes anti-dilution protection — when a down round occurs, the formula (weighted-average, or in extreme cases full-ratchet) adjusts earlier investors' effective price per share downward, issuing them additional shares. This protects their percentage ownership but further dilutes common holders (founders, employees).
- The preference stack reordering: new investors in a down round typically demand senior liquidation preferences (ahead of existing preferred series), further subordinating common holders. The cap table in a down round often leaves founders with little or no value in all but the most optimistic exit scenarios.
- Pay-to-play provisions (★G38 context): if the company included pay-to-play in its prior term sheets (Z3.10), investors who don't participate in the down round may lose some or all of their anti-dilution protections and convert from preferred to common — a forced conversion that can rebalance the cap table.
- Human consequences: down rounds are demoralizing. They signal that the company failed to achieve its projected growth, reset options (employee options are now often underwater — struck above the current common price), and can trigger founder vesting resets. The Kupor chapter on "difficult financings" (Chapter 14: "When Bad Things Happen to Good People") covers the dynamics in detail.
- GAP / recency: the 2022–24 down-round wave — following the peak-2021 valuations — is the largest cluster of venture down rounds in a decade. No primary source covers this cycle.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) — “Z3.10 (the full preference stack discussion)”
- → `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves — “Z4.4 (G209, existing investors must decide whether to exercise pro-rata in a down round)”
- → `venture-capital.z4.6` Burn Rate & Runway — “Z4.6 (G214, running out of runway creates the down-round situation).”
- → `G39` Anti-dilution *(module: Private Equity)* — “★G39 (anti-dilution, the mechanism triggered)” [INFERRED type: mechanism]
- → `G38` Liquidation preference *(module: Private Equity)* — “★G38 (liquidation preference, which reorders)”
- → `G209` Pro-rata rights, reserves & follow-on strategy — “Z4.4 (G209, existing investors must decide whether to exercise pro-rata in a down round)”
- → `G214` Burn rate & runway — “Z4.6 (G214, running out of runway creates the down-round situation).”

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited); `venture-capital.z4.2` VC Governance: Board Seats, Information Rights & Protective Provisions; `venture-capital.z4.6` Burn Rate & Runway; `venture-capital.z5.3` The Exit Waterfall: Who Gets What

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — recency:

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.6` Burn Rate & Runway (zone_order); `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) (connects_to_hint); `venture-capital.z4.4` Pro-Rata Rights, Follow-On Strategy & Reserves (connects_to_hint)

### Zone 5 — Exits & the Firm

#### `venture-capital.z5.1` — The Exit: Why Everything Points Here

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** Venture returns are realized only at exit — often 8–12+ years from the initial investment — and the power law means that a single exit can define a fund, a firm, and a career.

**Explainer (DOCUMENTED):**

- Reuse ★G52 (exit, contributed by PE): the sale or listing through which a fund realizes its investment and returns capital to LPs.
- The illiquidity until exit: unlike public-market investments, a venture stake cannot be sold in the open market. From the day of the first check to the day of the exit, the investor holds an illiquid, unmarketable position (subject to lock-up and transfer restrictions). This is the fundamental illiquidity risk of the asset class.
- The power-law exit: the expected value of a venture portfolio is often dominated by one or two exits. The fund economics (carry, DPI, fund reputation) can turn on a single company's outcome. Kupor: the fund that backs Airbnb, even if 40 other portfolio companies fail, is likely a top-quartile fund.
- The time to exit: the median time from first investment to liquidity event has lengthened from roughly four years in the dot-com era to ten-plus years in the 2010s. Private companies are staying private longer (for complex reasons: more private capital available, regulatory burden of being public, founder control desire). This extends the J-curve (★G4) and tests LP patience.
- The exit as the moment of truth for the markup (G203): paper TVPI becomes DPI only at exit. The markup that looked like a 5× on paper may produce a 2× in cash if the exit price is below the last round's implied valuation.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries — “Z5.2 (exit routes)”
- → `venture-capital.z5.3` The Exit Waterfall: Who Gets What — “Z5.3 (exit waterfall)” [INFERRED type: mechanism]
- → `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “Z4.5 (G203, the markup turns to cash)”
- → `G52` Exit *(module: Private Equity)* — “★G52”
- → `G203` The venture markup & mark-to-market — “Z4.5 (G203, the markup turns to cash)”
- → `G4` J-curve *(module: Private Equity)* — “★G4 (J-curve).”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z4.1` The Portfolio After the Check

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z4.7` The Down Round & the Recap (zone_order); `venture-capital.z4.5` The Venture Markup & Mark-to-Market (connects_to_hint)

#### `venture-capital.z5.2` — Exit Routes: IPO, M&A & Secondaries

- local ID `Z5.2` · tag `core`
- **Quick definition (DOCUMENTED):** A venture stake is realized through an IPO (the company lists publicly), an acquisition (a buyer purchases the company), or increasingly a secondary sale (the VC sells its stake directly before either of those events).

**Explainer (DOCUMENTED):**

- The IPO (★G53 — the VC/PE exit lens; ★G102 — the bank's issuer/process lens): reuse both globals. For the VC, an IPO is the realization event — the company lists, lockup periods apply (typically 180 days), and the VC then sells its stake on the public market over time. For the bank (IB Z2.8), the IPO is the transaction. Equity Research (ER Z1.10) covers the newly public stock. All three perspectives are linked at this node.
- The M&A exit (★G97 — merger model, IB): acquisition by a strategic buyer or a financial buyer. Acquisitions tend to generate cleaner, faster cash — the deal closes, the preference stack is resolved (Z5.3), and cash is distributed. M&A exits can be at any valuation: a distress acquisition may yield near zero; a strategic acquisition of a category winner may yield billions.
- The secondary market: VC funds and individual founders can sell their stakes to secondary buyers (institutional investors and funds-of-funds that specialize in buying private equity stakes before exit). The secondary market has grown substantially since 2015 and provides an additional liquidity option before IPO or M&A. Secondaries allow LPs to rebalance, allow VCs to early-return capital, and allow founders to receive partial liquidity. GAP / recency: the post-2021 growth of the venture secondary market — driven by the exit drought — is significant and not covered in the primary sources.
- Route choice: driven by company performance, market conditions (public market receptiveness to IPO), buyer demand, and the preference stack. In a strong exit, the VC prefers IPO (higher valuation, public-market premium) or a strategic acquisition at a premium. In a weak exit, secondaries and distress M&A become more important.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.8` The IPO (Issuer & Process View) *(module: Investment Banking)* — “IB Z2.8”
- → `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map *(module: Equity Research)* — “ER Z1.10”
- → `venture-capital.z5.3` The Exit Waterfall: Who Gets What — “Z5.3 (exit waterfall follows the route). Disambiguation: the two IPO globals (★G53 vs. ★G102) — covered in Part 1.” [INFERRED type: mechanism, contrast / boundary]
- → `G53` IPO (as exit) *(module: Private Equity)* — “★G53” [note attribution ambiguous]
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★G102” [note attribution ambiguous]
- → `G97` Merger model *(module: Investment Banking)* — “★G97”

**Referenced by (DERIVED):** 2 node(s) — `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business; `venture-capital.z5.1` The Exit: Why Everything Points Here

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — the post-2021 growth of the venture secondary market — driven by the exit drought — is significant and not covered in the primary sources
- `recency` — Part 9 #3 — venture secondary market growth (fund and direct stakes) as liquidity option

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z5.1` The Exit: Why Everything Points Here (zone_order)

#### `venture-capital.z5.3` — The Exit Waterfall: Who Gets What

- local ID `Z5.3` · tag `core`
- **Quick definition (DOCUMENTED):** At exit, the stacked liquidation preferences and participation rights determine the payout order — preferred shareholders are paid first according to their terms, and common holders (founders, employees) receive only what remains.

**Explainer (DOCUMENTED):**

- The waterfall mechanics: in a company that has raised multiple rounds of preferred stock, the distribution at exit follows the contractual seniority of each series. Typically, the most recent round's preferred is senior to earlier rounds (Series C senior to Series B, which is senior to Series A). Each series receives its liquidation preference (★G38) before the next in line receives anything.
- Participating preferred vs. non-participating: non-participating preferred holders choose at exit between taking their preference or converting to common (they take the better outcome). Participating preferred holders take their preference and then participate in the remaining proceeds as if they had converted. In a strong exit, non-participating preferred almost always converts to common. In a mediocre exit, participating preferred extracts maximum value at the expense of common.
- Common holders last: founders, employees, and any investors holding common stock are paid after all preferred preferences are exhausted. If the exit price is less than the total liquidation preferences, common holders receive nothing. A company sold for $50M after raising $60M in preferred equity (with 1× non-participating preferences) returns $50M to preferred holders and nothing to common — even the most senior employee options are worthless.
- The employee option pool at exit: options that have vested give employees the right to buy stock at the strike price. If the exit price per share (after preference satisfaction) exceeds the 409A strike price (G208), options are "in the money." If the preferences consume all exit proceeds before common stock is reached, vested options expire worthless.
- Modeling the exit at signing: Feld & Mendelson's key advice for founders: model the term sheet's economic terms across a range of exit scenarios — $20M, $50M, $100M, $500M. The picture at each value reveals when the stack is advantageous and when it is devastating.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) — “Z3.10 (★G38, the preference stack as negotiated)”
- → `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “Z3.7 (G205, the round prices that set preference amounts)”
- → `venture-capital.z4.7` The Down Round & the Recap — “Z4.7 (G210, down rounds make the stack worse)”
- → `G38` Liquidation preference *(module: Private Equity)* — “Z3.10 (★G38, the preference stack as negotiated)”
- → `G205` Pre-money & post-money valuation — “Z3.7 (G205, the round prices that set preference amounts)”
- → `G210` The down round & the recap — “Z4.7 (G210, down rounds make the stack worse)”
- → `G11` Distribution waterfall *(module: Private Equity)* — “★G11 (distribution waterfall — the PE concept; the venture exit waterfall is the same logic applied at the portfolio-company level)” [INFERRED type: mechanism, application]
- → `G40` Cap table *(module: Private Equity)* — “★G40 (cap table determines who holds what at exit).” [INFERRED type: causal]

**Referenced by (DERIVED):** 4 node(s) — `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens); `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited); `venture-capital.z5.1` The Exit: Why Everything Points Here; `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries (zone_order); `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) (connects_to_hint); `venture-capital.z3.7` Pre-Money & Post-Money Valuation (connects_to_hint); `venture-capital.z4.7` The Down Round & the Recap (connects_to_hint)

#### `venture-capital.z5.4` — Fund Returns: DPI, TVPI & the Power Law (inherited)

- local ID `Z5.4` · tag `core`
- **Quick definition (DOCUMENTED):** Venture funds report the same DPI/TVPI/IRR metrics as PE funds, but the gap between paper TVPI and realized DPI is wider here than anywhere, the return distribution is more extreme, and a handful of exits drives virtually the entire result.

**Explainer (DOCUMENTED):**

- Reuse ★G1 (IRR), ★G2 (MOIC), ★G3 (DPI/RVPI/TVPI): the three return languages of all private funds. The mechanics are identical to PE; the interpretation differs.
- The DPI/TVPI gap in venture (via G203): a venture fund's TVPI rises with every up-round markup; its DPI rises only when exits close. The 2021 vintage of many VC funds showed spectacular TVPI numbers as late-stage valuations peaked; the 2022–24 correction compressed TVPI sharply, and DPI remained thin because the IPO and M&A markets largely closed.
- Return benchmarking (vintage-controlled): ★G18 (vintage year) is the foundation of fair comparison. A 2015-vintage fund should be compared with other 2015-vintage funds — comparing a 2015 fund to a 2019 fund during the boom year of 2021 would be misleading. The Cambridge Associates VC index and PitchBook/NVCA benchmarks are the standard references. GAP: recency data is thin in the sources.
- The top/bottom quartile gap: the difference between a top-quartile and a bottom-quartile venture fund can be 2,000–3,000 basis points (20–30 percentage points) in annual returns. No asset class has wider return dispersion. This makes the LP's fund-selection decision the most impactful variable in the asset class.
- The persistence finding (Kupor): unlike hedge funds and mutual funds, where past performance does not reliably predict future performance, VC shows meaningful persistence — top-quartile firms in one fund cycle tend to remain top-quartile in the next. This is because brand and reputation drive deal flow (G212), which drives returns, which reinforces the brand — the flywheel of the best franchise.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 *(module: Private Equity)* — “PE Z5.10 (same metrics, different dynamics)”
- → `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “Z4.5 (G203, markups drive TVPI)” [INFERRED type: causal]
- → `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “Z1.9 (return metrics in the ecosystem context)”
- → `G203` The venture markup & mark-to-market — “Z4.5 (G203, markups drive TVPI)” [INFERRED type: causal]
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★G156 (manager selection, the LP's response to dispersion and persistence)”

**Referenced by (DERIVED):** 3 node(s) — `venture-capital.z1.7` The J-Curve in Venture (inherited); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited); `venture-capital.z4.5` The Venture Markup & Mark-to-Market

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — recency data is thin in the sources

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z5.3` The Exit Waterfall: Who Gets What (zone_order); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) (connects_to_hint); `venture-capital.z4.5` The Venture Markup & Mark-to-Market (connects_to_hint)

#### `venture-capital.z5.5` — Raising the Next Fund & the GP Franchise

- local ID `Z5.5` · tag `core`
- **Quick definition (DOCUMENTED):** A VC firm renews itself by raising successor funds on the strength of its realized track record, its brand among the best founders, and LPs' confidence in the partnership's continued deal-flow access.

**Explainer (DOCUMENTED):**

- The fundraising cycle: most successful VC firms raise a new fund every three to four years — roughly aligned with the investment period of the prior fund. Fund I → Fund II → Fund III, each typically larger than the last if the strategy is working.
- What LPs evaluate (★G156 — manager selection): the LP's due diligence on a VC fund is one of the most judgment-intensive processes in institutional investing. Key factors: track record (DPI of realized investments, TVPI of portfolio), team stability (has the partnership that generated the track record stayed together?), deal-flow access (is the firm seeing the best deals?), portfolio construction (does the firm understand the power law?), and ownership discipline.
- The DPI imperative: LPs who are deploying into VC Fund II are often doing so with capital that they expect Fund I to eventually return. If Fund I has high TVPI but low DPI, LPs have paper profits and no cash. This can create pressure on the GP to exit prematurely, or conversely, can make LP re-up decisions difficult if DPI hasn't materialized. The exit drought of 2022–24 created acute fundraising difficulty for firms that had strong 2018–21 vintage paper returns but had not yet realized them in cash.
- The brand franchise: the best VC firms have a self-reinforcing brand. Sequoia's track record means the best founders want Sequoia's backing; Sequoia's access to the best founders produces better returns; better returns reinforce the brand. Getting into this flywheel is the hardest task for a first-time fund.
- The GP transition risk: when a successful VC partnership retires or splinters, the franchise can deteriorate rapidly. LPs watch partnership stability closely. The departure of a founding partner who is the source of the deal flow can fundamentally change what a firm is.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process *(module: Private Equity)* — “PE Z5.4 (fund-raising from the PE context)”
- → `venture-capital.z1.8` The Venture Platform & the Partnership — “Z1.8 (G216, the platform and partnership)”
- → `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “Z1.9 (return metrics that LPs evaluate).”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★G156 (manager selection)”
- → `G216` The venture platform & the partnership — “Z1.8 (G216, the platform and partnership)”

**Referenced by (DERIVED):** 3 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.8` The Venture Platform & the Partnership; `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z5.4` Fund Returns: DPI, TVPI & the Power Law (inherited) (zone_order); `venture-capital.z1.8` The Venture Platform & the Partnership (connects_to_hint); `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) (connects_to_hint)

#### `venture-capital.z5.6` — The Venture Career & Where VC Is Heading

- local ID `Z5.6` · tag `core`
- **Quick definition (DOCUMENTED):** The venture career path runs analyst → associate → principal → general partner, with a constant revolving door between operating roles and investing, and the industry is being reshaped by the post-2021 reset and by AI's dual presence as both the dominant investment thesis and a tool disrupting how companies are built and funded.

**Explainer (DOCUMENTED):**

- The career ladder: analyst or associate (2–4 years, sourcing support, diligence, board preparation) → principal or VP (deal-sourcing with some investment authority) → general partner (full investment decision-making authority, carry participation). The path from entry to GP typically takes 8–12 years in a traditional firm, though operators who join as "venture partners" or "EIR" (entrepreneurs-in-residence) may move faster.
- The founder ↔ VC revolving door: the most reliable path into a senior VC role is a successful exit as a founder or a high-profile operating role at a venture-backed company. Many GPs at top firms are former founders. Conversely, many GPs eventually spin out to start companies. The two roles are complementary and the careers blend.
- Compensation: junior VC salaries are significantly below banking or management consulting peers; the prize is carry participation. A junior investor who joins a fund in its early vintage and earns carry on a top-quartile fund can make career-defining money in year eight when exits arrive. Until then, the total comp is modest relative to Wall Street alternatives.
- The post-2021 reset: the 2021 venture boom (record capital raised, record valuations, crossover surge) was followed by a sharp 2022–24 contraction: fewer deals, lower valuations, almost no IPOs, cross-over retreat, staff reductions at several large firms. The industry is recalibrating to a more disciplined capital environment. GAP / recency — the module's largest: the 2021 boom and 2022–24 reset (including the exit drought, the down-round wave, and the AI thesis displacement of all other investment narratives) are not covered by any primary source and represent the largest gap in this map.
- AI as a dual disruptor: AI is simultaneously (1) the dominant investment thesis — virtually all early-stage capital is now flowing toward AI-application and foundation-model companies — and (2) a tool reshaping how venture itself operates (AI-assisted diligence, AI for sourcing, AI for portfolio monitoring) and how startups are built (smaller teams, faster product development, cheaper infrastructure). Neither dimension is covered in the sources. GAP / recency — flagged here and in Part 9.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `equity-research.z5.6` The Career & the Sell-Side → Buy-Side Path *(module: Equity Research)* — “ER Z5.6/Z5.7 (career comparisons across the financial ecosystem). *GAP flags:* the 2021 boom”
- → `equity-research.z5.7` Where Equity Research Is Heading *(module: Equity Research)* — “ER Z5.6/Z5.7 (career comparisons across the financial ecosystem). *GAP flags:* the 2021 boom”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — — the module's largest:
- `recency` — — flagged here and in Part 9
- `source` — flags:
- `recency` — Part 9 #1 — 2021 venture boom and 2022–24 reset (exit drought, down-round wave); Part 9 #2 — AI as dual thesis and tool (needed source: sources published 2023+)

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `venture-capital.z5.5` Raising the Next Fund & the GP Franchise (zone_order)

## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)

### PART 7 · Cross-Zone & Cross-Module Connective Tissue

The venture module sits at the structural center of the corporate lifecycle, inheriting more from prior modules than any other and feeding forward into the public-markets modules. The five key cross-module relationships:

**A. VC as the headwaters of the corporate lifecycle.**
The companies venture funds back at seed eventually raise growth rounds (Z2.4), prepare for an IPO via an investment bank (★G102, IB Z2.8), list on public markets, attract equity research coverage (ER Z1.10, Z3.x), and are held in the portfolios of asset managers (AM Z2.x) and hedge funds (HF Z3.x). The entire public-market ecosystem inherits from VC's output. Every major company in the S&P 500 that was founded after 1975 is likely venture-backed. The VC module should be understood as the origin node of a corporate lifecycle that runs continuously through to wealth management's allocation of public equities to end clients (WM Z3.x).

**B. VC as PE's sibling — the most inheritance-dense relationship in the series.**
The two modules share both the fund-mechanics layer (★G1–G23: IRR, MOIC, DPI/TVPI/RVPI, J-curve, GP, LP, management fee, "2 and 20," carried interest, distribution waterfall, hurdle, catch-up, clawback, capital call, committed capital, dry powder, vintage year, blind pool, LPA, investment period, GP commitment) and the deal-mechanics layer (★G37–G46: preferred equity, liquidation preference, anti-dilution, cap table, dilution, term sheet). The differences are structural: VC is minority/power-law/equity-only; PE is majority/diversified/levered. Understanding this distinction is the minimum requirement for discussing either asset class accurately.

**C. The LP's view (→ AM / WM): VC as the most extreme illiquid alternative.**
For the asset management modules (AM, WM), VC is the private-capital allocation with the most extreme properties: highest return dispersion, most persistence in manager returns, longest J-curve, most dependency on exit markets, and highest illiquidity premium (if the right managers are selected). The LP's manager-selection discipline (★G156, contributed by AM) is the critical bridge concept. The Yale endowment example — 16% VC allocation, ~18% annualized ten-year returns — is the canonical illustration of what the LP's VC program can produce and what the manager-selection discipline looks like in practice (Kupor, Chapter 4).

**D. The inverted Fundamental Law of Active Management (★G115 → HF).**
In long-short equity hedge funds, the Fundamental Law (★G115, contributed by HF) says that active returns scale with breadth (number of independent bets) × IC (skill per bet). The law assumes a normal return distribution. Venture inverts this: the power law (G201) makes breadth a trap (spreading capital across too many companies makes it impossible for any single investment to return the fund) and makes IC per bet the overwhelming variable. A VC who is right once — spectacularly, on the right company — can generate better outcomes than a VC with a higher batting average across a more diversified portfolio. This inversion is the sharpest structural difference between public-market active management (HF, AM) and venture.

**E. The crossover blur (G215 → HF / AM / ER).**
In the 2015–22 era, the boundary between venture and public markets was eroded by crossover investing (G215): hedge funds and mutual funds entering late-stage private rounds. This created a zone in which the same company was simultaneously in a venture portfolio and an active public-equity fund. The valuation methods converged: late-stage venture used revenue multiples from public comps (★G27, ★G88); equity research analysts began publishing "private company" notes. The 2022–24 reversal showed that crossover capital is pro-cyclical and flighty — when public-market multiples compressed, crossover investors withdrew rapidly, contributing to the private-market valuation reset. This crossover zone is shared territory for the VC, HF, AM, and ER modules.

---
