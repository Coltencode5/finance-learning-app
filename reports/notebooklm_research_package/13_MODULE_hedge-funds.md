# Module: Hedge Funds (`hedge-funds`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Hedge Funds** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 40 nodes.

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
| Build order | 4 of 15 |
| Status / visibility | mapped / None |
| Zones | Z1 The Hedge Fund Ecosystem → Z2 Types of Hedge Fund (Strategy Branches) → Z3 The Hedge Fund Process (From Idea to Trade) → Z4 Managing the Book & the Live Portfolio → Z5 The Firm, Performance & the Investor Relationship |
| Zone nodes | 40 |
| Shared concepts homed here | 31 (G106–G136) |
| Explainer bullets | 184 |
| Nodes with a real-world layer | 9/40 |
| Nodes citing a source inline | 0/40 |
| Nodes with recorded gaps | 3/40 |
| Original node map | `legacy/markdown/Hedge_Fund_Module_Node_Map.md` |
| Research dossier | none |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `hedge-funds.z1.1` — **What Is a Hedge Fund?**:

> A lightly-regulated private investment fund that pools capital from sophisticated investors and pursues absolute returns using a wide toolkit — leverage, short selling, derivatives, and concentrated bets — that long-only funds can't or won't use, in exchange for performance-based fees.

### 2.2 Original design intent — DOCUMENTED (frozen node map)

The introduction of the original node map `legacy/markdown/Hedge_Fund_Module_Node_Map.md`, reproduced verbatim. It records the author's intent, scope and sources at design time; where it differs from the canonical JSON, the JSON wins (ADR-001).

**The fourth structural blueprint for the finance learning app — built as an exact mirror of the PE, Private Credit, and Investment Banking modules.** This is the fully-mapped Hedge Fund module: every learning node, organized into the same five zones, with quick definitions, layered explainer scopes, and knowledge-graph connections. It is deliberately the *same shape* as the prior three maps so all four interlock into one graph rather than sitting as four separate courses. Hedge funds are the **flagship of the buy-side**: they consume the investment bank's research and capital-markets plumbing (IB Zone 1–2), they hire out of the two-year analyst program (IB Zone 5), they compete with and sometimes become private-credit lenders (Credit Zone 2), and they borrow the same valuation toolkit PE and IB use — but they sit in a distinct seat, hunting *mispriced securities in public (and some private) markets* and getting paid for **alpha**, not for advising or for control.

**Sources mapped:** *More Money Than God* (Sebastian Mallaby, Penguin 2010) — **primary spine** for the asset class's history, the strategy archetypes, and the alpha-vs-beta framing (told through A.W. Jones, Steinhardt, Soros, Robertson, Druckenmiller, Simons, and the 2008 stress test); *Advances in Active Portfolio Management* (Richard Grinold & Ronald Kahn, McGraw-Hill 2020) — the **quantitative and risk technical spine**, supplying the Fundamental Law of Active Management (the information ratio, information coefficient, breadth, transfer coefficient), the alpha decomposition, the long/short efficiency gain, and Sharpe's arithmetic of active management; *Hedge Fund Market Wizards* (Jack Schwager, Wiley 2012) — the practitioner layer on risk management, position sizing, and the trader's craft across macro, multi-strategy, and equity styles; *The Most Important Thing Illuminated* (Howard Marks, Columbia 2013) — the **risk-and-cycles philosophy spine** (second-level thinking, price vs. value, risk as permanent loss, the pendulum), and the bridge to distressed/credit; *Inside the House of Money* (Steven Drobny, Wiley 2006) — the **global-macro process** layer (expressing top-down views across rates, FX, equities, and commodities). Where these run thin or out of date, gaps are flagged in Part 9 exactly as the prior three maps do.

> **Source-character note (build-time).** Four of the five books are **narrative or philosophy** texts rather than technical manuals — they are extraordinarily rich on *what each strategy is, why it works, and who pioneered it*, but light on step-by-step mechanics (position-sizing math, borrow mechanics, merger-spread arithmetic). The single technical spine, **Grinold & Kahn**, is rigorous but covers only the *quantitative/active-management* corner of the field. The map therefore leans on Grinold & Kahn for the analytical nodes (Zone 2D, Zone 3 sizing/risk) and on the narrative quartet for the strategy, history, and risk-philosophy nodes — and **flags every node whose mechanics outrun its source** with a `GAP:` tag, exactly as the PE map flagged its thin spots. The graph grows at its seams. A dedicated hedge-fund-operations / strategy-mechanics text (e.g., Lhabitant, *Handbook of Hedge Funds*) and a merger-arbitrage / event-driven source would retire many of these flags.

---

##### How to read this map

Identical schema to the PE, Credit, and IB maps. Every entry is a **node** carrying four things:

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

The app has **one global glossary**, not one per module. This module does **not** recreate primitives it shares with PE, Private Credit, or Investment Banking. Throughout the "Connects to" lines:

- **Globals `G1`–`G57` are the PE-map glossary nodes; `G58`–`G82` are the Private Credit-map nodes; `G83`–`G105` are the Investment Banking nodes.** This module *reuses* all three sets by number. When a hedge fund puts a new spin on one — e.g., "leverage" (`★ G29`) as a return *amplifier and risk* rather than a buyout funding layer, "EBITDA" (`★ G24`) as a screen for a long/short stock pick, or the "2 and 20" (`★ G9`) seen with a *high-water mark* bolted on — that nuance is added as **new context on the existing node**, not as a new node. IRR in PE, IRR in private credit, and IRR in a hedge fund's annual letter are the *same node*.
- **The Investment Banking valuation toolkit transfers directly and is reused wholesale, from the investor's seat.** `★ G87` (the three methodologies), `★ G88` comparable companies, `★ G89` precedent transactions, `★ G90` DCF, `★ G91` WACC, `★ G94` the football field, and `★ G95` the EV↔equity bridge are **not rebuilt here**. The banker builds them to *advise and price a deal*; the hedge-fund analyst runs the *same* analysis to find the gap between price and value and decide whether to be long or short. The difference is the seat, not the math — so these nodes are referenced, with the investor's-vantage context added where relevant.
- **Globals `G106`–`G130` are new, and this module contributes them to the app's global graph.** They are the concepts genuinely native to hedge funds: alpha and beta, the hedge itself, short selling, net/gross exposure, the information ratio and the Fundamental Law, the Sharpe ratio, drawdown, prime brokerage, liquidity terms, the investment thesis and its catalyst, and the strategy families (long/short, macro, event-driven, quant, multi-strategy). Several will be *reused* by a future Asset Management or Equity Research module.

**The bridge back to Private Credit (credit hedge funds & distressed).** Branch 2F (Credit-Focused & Distressed Hedge Funds) is where this module fuses with the Private Credit map. A distressed bond or a stressed loan a credit hedge fund trades *is the same instrument* a direct lender or a workout desk holds — so credit/distressed HF strategies **reuse the credit glossary** rather than rebuilding it: `★ G61` recovery/LGD, `★ G62` default/PD, `★ G78` security/lien priority, `★ G79` intercreditor, `★ G81` workout, `★ G82` non-accrual/watch-list, plus `★ G33` debt stack and `★ G34` covenant. The difference is vantage point: the direct lender *originates and holds to maturity*; the hedge fund *trades the paper for price appreciation or control*. The two modules meet on these shared nodes — and on Howard Marks, whose Oaktree sits on exactly this seam.

**Shared PE + Credit + IB globals this module leans on most** (referenced, never rebuilt):
`★ G1` IRR · `★ G2` MOIC · `★ G9` "2 and 20" · `★ G24` EBITDA · `★ G25` EV · `★ G26` Equity value · `★ G27` Valuation multiples · `★ G28` Due diligence · `★ G29` Leverage · `★ G30` Net debt · `★ G37` Preferred equity · `★ G52` Exit · `★ G55` Secondary buyout · `★ G61` Recovery/LGD · `★ G62` Default/PD · `★ G78` Security/lien · `★ G79` Intercreditor · `★ G81` Workout · `★ G82` Non-accrual/watch-list · `★ G83` Sell-side vs. buy-side · `★ G86` Coverage vs. product groups · `★ G87` The valuation toolkit · `★ G88` Comps · `★ G89` Precedent transactions · `★ G90` DCF · `★ G91` WACC · `★ G94` Football field · `★ G95` EV↔EqV bridge · `★ G99` Control premium · `★ G102` The IPO process · `★ G104` League tables.

---

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`role` module: a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The Hedge Fund Ecosystem** (front door `Z1.1`, 10 nodes): `Z1.1` What Is a Hedge Fund?; `Z1.2` The Origin: A.W. Jones & the Hedged Structure; `Z1.3` Alpha vs. Beta — Why Hedge Funds Exist; `Z1.4` Fund Structure & Key Players; `Z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles; `Z1.6` Prime Brokerage & the Financing Plumbing; `Z1.7` Liquidity Terms & the Liquidity Mismatch; `Z1.8` Absolute Return & the Hedge Fund Mandate; `Z1.9` Market Efficiency & Its Limits — What Hedge Funds Bet Against; `Z1.10` How Hedge Funds Connect to IB, PE & Private Credit
- **Zone 2 — Types of Hedge Fund (Strategy Branches)** (front door `Z2.1`, 11 nodes): `Z2.1` The Hedge Fund Strategy Spectrum; `Z2.2` Long/Short Equity Defined; `Z2.3` Pairs Trades & Relative Value; `Z2.4` Global Macro Defined; `Z2.5` Expressing a Macro View Across Asset Classes; `Z2.6` Merger (Risk) Arbitrage; `Z2.7` Activist Investing; `Z2.8` Credit-Focused & Distressed Hedge Funds; `Z2.9` Quantitative & Systematic Investing; `Z2.10` Factors, Signals & the Quant Research Process; `Z2.11` Multi-Strategy & the Platform (Pod) Model
- **Zone 3 — The Hedge Fund Process (From Idea to Trade)** (front door `Z3.1`, 8 nodes): `Z3.1` Idea Generation & Sourcing; `Z3.2` Fundamental Research & Valuation; `Z3.3` The Investment Thesis: Variant Perception & Catalyst; `Z3.4` Position Sizing & Portfolio Construction; `Z3.5` Risk Management; `Z3.6` Systematic Portfolio Construction & Execution; `Z3.7` Conviction, Asymmetry & the Big Bet; `Z3.8` Exit & Trade Management
- **Zone 4 — Managing the Book & the Live Portfolio** (front door `Z4.1`, 5 nodes): `Z4.1` Ongoing Risk & Exposure Management; `Z4.2` Monitoring Theses & Catalysts; `Z4.3` Activist Engagement — The Active Hold; `Z4.4` Navigating Cycles, Crowding & Tail Events; `Z4.5` The Stress Test: What 2008 (and Other Crises) Taught
- **Zone 5 — The Firm, Performance & the Investor Relationship** (front door `Z5.1`, 6 nodes): `Z5.1` The Hedge Fund Firm as a Business; `Z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution; `Z5.3` The Investor Base & Raising Capital; `Z5.4` Allocating to Hedge Funds — The LP's View; `Z5.5` The Fee Debate & Alignment; `Z5.6` Where Hedge Funds Are Heading

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Private Equity: 34 link(s) — `G29` Leverage; `G9` "2 and 20"; `private-equity.z4.2` Corporate Governance in PE; `G1` IRR (Internal Rate of Return); `private-equity.z1.1` What Is Private Equity?; `private-equity.z1.3` Fund Structure & Key Players
- Investment Banking: 22 link(s) — `G99` Control premium; `investment-banking.z1.2` What Banks Actually Do: The Three Franchises; `G83` Sell-side vs. buy-side; `G87` The valuation toolkit / "the three methodologies"; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `investment-banking.z1.12` How IB Connects to PE and Private Credit
- Private Credit: 9 link(s) — `G62` Default rate / Probability of Default (PD); `private-credit.z1.1` What Is Private Credit?; `private-credit.z5.14` The Evolution & Future of Private Credit; `G61` Recovery rate / Loss Given Default (LGD); `G78` Security & collateral / Lien priority; `G79` Intercreditor agreement

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Asset Management: 77 link(s) — `G125` Market efficiency (and its limits); `G124` Second-level thinking; `G127` Market cycles & the pendulum; `G136` The edge / informational advantage; `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist; `G112` Information ratio (IR)
- Equity Research: 47 link(s) — `hedge-funds.z3.1` Idea Generation & Sourcing; `G125` Market efficiency (and its limits); `G136` The edge / informational advantage; `hedge-funds.z3.2` Fundamental Research & Valuation; `G124` Second-level thinking; `hedge-funds.z5.1` The Hedge Fund Firm as a Business
- Macro & Economics: 19 link(s) — `G129` Global macro; `G127` Market cycles & the pendulum; `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds; `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet
- Fixed Income: 15 link(s) — `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds; `hedge-funds.z2.3` Pairs Trades & Relative Value; `hedge-funds.z2.4` Global Macro Defined; `G127` Market cycles & the pendulum
- Wealth Management: 9 link(s) — `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View; `G127` Market cycles & the pendulum; `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events; `hedge-funds.z5.6` Where Hedge Funds Are Heading; `G111` Sharpe ratio; `G116` Drawdown & volatility
- Energy (Sector): 5 link(s) — `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes; `G127` Market cycles & the pendulum; `hedge-funds.z2.4` Global Macro Defined
- Venture Capital: 5 link(s) — `G115` The Fundamental Law of Active Management; `G121` The investment thesis / variant perception; `hedge-funds.z3.2` Fundamental Research & Valuation
- Information Technology (Sector): 4 link(s) — `G127` Market cycles & the pendulum; `G132` Multi-strategy / the platform (pod) model
- Financials (Sector): 2 link(s) — `hedge-funds.z1.1` What Is a Hedge Fund?; `G117` Prime brokerage
- Real Estate: 1 link(s) — `G127` Market cycles & the pendulum
- Consumer Discretionary (Sector): 1 link(s) — `G127` Market cycles & the pendulum

**Not linked in either direction:** none.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G132` Multi-strategy / the platform (pod) model ↔ `G297` The multi-sided platform (Z3.1)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G106 | Alpha | The return a manager earns above what market exposure alone would deliver — the skill-based excess return that is the entire point of a hedge fund, and the thing it charges 20% of. | hedge-funds.z1.3 | 2 |
| G107 | Beta / market exposure | The portion of a portfolio's return that simply comes from moving with the market — the cheap, passive exposure a hedge fund tries to strip out so that what's left is alpha. | hedge-funds.z1.1 | 1 |
| G108 | The hedge / long–short construction | Holding offsetting long and short positions so that broad market moves cancel and the bet is on relative performance — the structural innovation (A.W. Jones, 1949) that named the industry. | hedge-funds.z1.2 | 0 |
| G109 | Short selling | Borrowing a security to sell it now and buy it back later, profiting if the price falls — the tool that lets a fund express negative views and hedge, with uniquely asymmetric risk. | hedge-funds.z2.2 | 0 |
| G110 | Net & gross exposure | Two readings of how a book is positioned: net (longs minus shorts) measures directional market bet; gross (longs plus shorts) measures total capital at work and thus leverage. | hedge-funds.z1.6 | 0 |
| G111 | Sharpe ratio | A fund's excess return (over the risk-free rate) divided by its volatility — the headline risk-adjusted return number, the way IRR is PE's and yield is private credit's. | asset-management.z3.7 | 2 |
| G112 | Information ratio (IR) | Active return divided by active risk — the ratio of how much a manager beats their benchmark to how much tracking risk they take; the central statistic of active management. | hedge-funds.z5.2 | 2 |
| G113 | Information coefficient (IC) / skill | The correlation between a manager's forecasts and what actually happens — a direct measure of skill; even a great IC is only ~0.1 (being right ~53% of the time). | hedge-funds.z3.4 | 1 |
| G114 | Breadth | The number of independent investment decisions a manager makes per year — a rate, not a holding count; the diversification term that lets a small edge compound into a high information ratio. | hedge-funds.z3.4 | 1 |
| G115 | The Fundamental Law of Active Management | Grinold's relation IR ≈ IC · √BR · TC — that consistent outperformance requires skill × breadth × implementation efficiency; the equation behind every active strategy's design. | hedge-funds.z3.4 | 3 |
| G116 | Drawdown & volatility | The two faces of hedge-fund risk: volatility (how much returns swing) and drawdown (the peak-to-trough loss) — the latter being what triggers redemptions and ends careers. | hedge-funds.z3.5 | 2 |
| G117 | Prime brokerage | The bank service bundle a hedge fund runs on — trade execution, securities lending (to enable shorting), financing/margin (to enable leverage), custody, and capital introduction. | hedge-funds.z1.6 | 1 |
| G118 | High-water mark | The peak NAV a fund must exceed before charging performance fees again — so investors never pay 20% twice on the same dollar of gains; the key nuance bolted onto the "2 and 20." | hedge-funds.z1.5 | 0 |
| G119 | Liquidity terms (lock-ups, gates, redemptions) | The contractual rules governing when investors can pull money out — lock-up periods, redemption notice and windows, gates, and side pockets — which must match the liquidity of what the fund trades. | hedge-funds.z1.7 | 0 |
| G120 | Capacity & crowding | The limit on how much capital a strategy can absorb before its own size erodes its returns — worsened when many managers crowd the same trade and must share that capacity. | hedge-funds.z5.4 | 1 |
| G121 | The investment thesis / variant perception | The specific, falsifiable argument for why a security is mispriced — and crucially why the consensus is wrong (the "variant perception"); the unit of work a hedge fund produces. | asset-management.z3.3 | 3 |
| G122 | Catalyst | The identifiable event expected to close the gap between price and value — earnings, a merger, a spin-off, a refinancing, a restructuring — that turns a cheap security into a realized gain. | hedge-funds.z3.3 | 0 |
| G123 | Position sizing & portfolio construction | The discipline of deciding how much to bet on each idea given conviction, risk, and correlation — where edge is converted into return and where most blow-ups actually happen. | asset-management.z3.4 | 1 |
| G124 | Second-level thinking | Marks's idea that superior returns require thinking differently and better than the consensus — not "this is a good company" but "this is better than the market thinks, and that view isn't yet priced." | hedge-funds.z2.3 | 3 |
| G125 | Market efficiency (and its limits) | The theory that prices already reflect all information — the proposition hedge funds bet against; alpha exists only to the degree markets are inefficient, which they are, partially and unevenly. | asset-management.z1.8 | 2 |
| G126 | Risk as permanent loss of capital | Marks's reframing of risk away from "volatility" toward the probability of a permanent, unrecoverable loss — the definition that actually governs how thoughtful investors size and hedge. | hedge-funds.z3.5 | 0 |
| G127 | Market cycles & the pendulum | The recurring swing of markets between greed and fear, cheap and dear — never a straight line; recognizing where the pendulum sits is, for Marks, the closest thing to an edge in timing. | asset-management.z4.5 | 8 |
| G128 | Long/short equity | The flagship hedge-fund strategy: buy undervalued stocks, short overvalued ones, and earn the spread between them with reduced market exposure — the direct descendant of A.W. Jones. | hedge-funds.z2.2 | 0 |
| G129 | Global macro | Top-down investing on the direction of whole economies — expressed across currencies, rates, equity indices, and commodities — the strategy of Soros's sterling trade and the macro "rock stars." | hedge-funds.z2.4 | 1 |
| G130 | Event-driven | Investing around specific corporate events — mergers (merger arbitrage), activism, spin-offs, bankruptcies (distressed) — where the return comes from the event resolving, not the market rising. | hedge-funds.z2.6 | 0 |
| G131 | Quantitative / systematic investing | Using models, data, and code rather than discretionary judgment to find and trade many small edges at scale — the Renaissance/D.E. Shaw approach; breadth as the engine. | hedge-funds.z2.9 | 0 |
| G132 | Multi-strategy / the platform (pod) model | Running many small, independently-managed teams ("pods") under one risk umbrella and one financing arrangement — the Citadel/Millennium model that now dominates the industry's capital. | hedge-funds.z2.11 | 1 |
| G133 | Merger (risk) arbitrage | Buying the target and (often) shorting the acquirer after a deal is announced, to capture the spread between the current price and the deal price — paid for bearing the risk the deal breaks. | hedge-funds.z2.6 | 0 |
| G134 | Activist investing | Taking a meaningful stake in a public company and using it to push for change — board seats, strategy, capital return, a sale — to force the value gap closed rather than waiting for it. | hedge-funds.z2.7 | 0 |
| G135 | Absolute return | The hedge-fund mandate of making money in any market environment, measured against zero (or cash), rather than beating a benchmark index — the promise that distinguishes it from long-only. | hedge-funds.z1.8 | 1 |
| G136 | The edge / informational advantage | The durable reason a manager can profit where others can't — better information, better analysis, better behavior, or better structure; without an articulable edge, returns are just luck or beta. | hedge-funds.z3.1 | 2 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The Hedge Fund Ecosystem | 10 | 80% | 70% | 10% | 80% | 100% | 20% | 30% | 30% |
| Zone 2 Types of Hedge Fund (Strategy Branches) | 11 | 73% | 36% | 45% | 82% | 100% | 82% | 45% | 73% |
| Zone 3 The Hedge Fund Process (From Idea to Trade) | 8 | 62% | 25% | 25% | 100% | 100% | 25% | 62% | 62% |
| Zone 4 Managing the Book & the Live Portfolio | 5 | 0% | 20% | 20% | 80% | 100% | 40% | 80% | 40% |
| Zone 5 The Firm, Performance & the Investor Relationship | 6 | 33% | 83% | 17% | 67% | 100% | 83% | 83% | 83% |
| **Module** | 40 | 58% | 48% | 25% | 82% | 100% | 50% | 55% | 58% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- none detected (citations without a chapter/part/page marker are not detected).

**Nodes with no inline attribution (MISSING):** 40/40: Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6.

## 8. Known limitations and gaps — DOCUMENTED

- `Z2.10` Factors, Signals & the Quant Research Process — `source`: post-2015 alt-data and machine-learning methods are barely covered by the 2020 source
- `Z2.10` Factors, Signals & the Quant Research Process — `recency`: alternative data & ML (recency
- `Z3.6` Systematic Portfolio Construction & Execution — `source`: full execution / market-microstructure mechanics
- `Z5.6` Where Hedge Funds Are Heading — `source`: post-2020 ML/AI in investing
- `Z5.6` Where Hedge Funds Are Heading — `recency`: post-2020 AI/ML, platform-era data, and private-market convergence (recency

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| G113 IC / skill | `hedge-funds.z3.4` Position Sizing | IC also introduced in `hedge-funds.z2.9` Quant; Z3.4 hosts the Fundamental Law cluster (G113–G115) |
- Hedge Funds' own prose says "29 new global nodes (G106–G136)"; the actual

From the original node map — *PART 9 · Source gaps — material we need but don't have*:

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

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 3 Mechanics (25%) and 2 Architecture (48%). Which nodes most need that content, and which sources supply it?
2. 40 of 40 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Private Equity, Investment Banking, Private Credit. It has no links with: none. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 5 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/hedge-funds/zones/`.

### Zone 1 — The Hedge Fund Ecosystem

#### `hedge-funds.z1.1` — What Is a Hedge Fund?

- local ID `Z1.1` · tag `core` · also hosts `G107`
- **Quick definition (DOCUMENTED):** A lightly-regulated private investment fund that pools capital from sophisticated investors and pursues absolute returns using a wide toolkit — leverage, short selling, derivatives, and concentrated bets — that long-only funds can't or won't use, in exchange for performance-based fees.

**Explainer (DOCUMENTED):**

- The simple model: a manager promises to make money in any market by being skillful, not just by riding the market up — and takes a large share of the profits for doing so.
- What makes a fund a "hedge" fund: the freedom to go short, use leverage, trade almost any instrument, and concentrate — versus the constraints (long-only, benchmark-relative, diversified) that bind mutual funds and pensions.
- "Hedge fund" as a structure and mandate, not a single strategy — the umbrella over long/short equity, macro, event-driven, quant, and multi-strategy.
- Who can invest (accredited/qualified investors, institutions) and why the regulatory perimeter is lighter (the investor-protection bargain).
- The scale and outsized cultural footprint of the industry relative to its AUM; why it attracts the talent it does.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.3` Sell-Side vs. Buy-Side *(module: Investment Banking)* — “Z1.3 (★ G106 alpha vs. ★ G107 beta)” [INFERRED type: mathematical, contrast / boundary] [note attribution ambiguous]
- → `private-equity.z1.1` What Is Private Equity? *(module: Private Equity)* — “PE Z1.1 (the other major buy-side discipline)” [note attribution ambiguous]
- → `private-credit.z1.1` What Is Private Credit? *(module: Private Credit)* — “PE Z1.1 (the other major buy-side discipline)” [note attribution ambiguous]
- → `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure — “Z1.2 (the origin)”
- → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “Z1.3 (★ G106 alpha vs. ★ G107 beta)” [INFERRED type: mathematical, contrast / boundary] [note attribution ambiguous]
- → `hedge-funds.z2.1` The Hedge Fund Strategy Spectrum — “Z2.1 (the strategy spectrum)”
- → `G106` Alpha — “Z1.3 (★ G106 alpha vs. ★ G107 beta)” [INFERRED type: mathematical, contrast / boundary]
- → `G107` Beta / market exposure — “Z1.3 (★ G106 alpha vs. ★ G107 beta)” [INFERRED type: mathematical, contrast / boundary]
- → `G135` Absolute return — “★ G135 absolute return”
- → `G108` The hedge / long–short construction — “★ G108 the hedge”

**Referenced by (DERIVED):** 6 node(s) — `asset-management.z1.1` What Is Asset Management?; `asset-management.z1.2` The Buy-Side's Two Halves: Asset Management vs. Hedge Funds; `equity-research.z1.3` Sell-Side vs. Buy-Side vs. Independent Research; `hedge-funds.z2.1` The Hedge Fund Strategy Spectrum; `hedge-funds.z5.6` Where Hedge Funds Are Heading; `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `hedge-funds.z1.2` — The Origin: A.W. Jones & the Hedged Structure

- local ID `Z1.2` · tag `core` · also hosts `G108`
- **Quick definition (DOCUMENTED):** The hedge fund was invented in 1949 by Alfred Winslow Jones, who combined three ideas — a hedged long/short book, leverage, and a 20% incentive fee — into the template the whole industry still runs on.

**Explainer (DOCUMENTED):**

- Jones's insight: by holding both longs and shorts, you can remove the market's direction from your returns and isolate stock-picking skill (alpha) — letting you safely use leverage on top.
- The three structural innovations that all survive today: the long/short hedge, the use of leverage, and the performance fee that aligns manager and investor.
- Why "hedged fund" became "hedge fund," and how the model stayed obscure for decades before exploding.
- The lineage from Jones to the modern industry — the "Jones men" who spun out, and the strategy's descendants.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.2` Long/Short Equity Defined — “Z2.2 (long/short equity — the direct descendant)”
- → `hedge-funds.z1.4` Fund Structure & Key Players — “Z1.4.”
- → `G108` The hedge / long–short construction — “★ G108 The hedge / long–short construction”
- → `G109` Short selling — “★ G109 Short selling”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (the PE/IB node, here as return amplifier)” [INFERRED type: causal]
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (here with the incentive-fee origin)”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z1.1` What Is a Hedge Fund?

**Real-world layer (DOCUMENTED):** Mallaby Ch. 1 ("Big Daddy").

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.1` What Is a Hedge Fund? (zone_order)

#### `hedge-funds.z1.3` — Alpha vs. Beta — Why Hedge Funds Exist

- local ID `Z1.3` · tag `global` · home of `G106` Alpha
- **Quick definition (DOCUMENTED):** Beta is the return you get just for being exposed to the market; alpha is the return a manager adds through skill, above beta — and the entire economic case for a hedge fund is its claim to deliver alpha.

**Explainer (DOCUMENTED):**

- The decomposition: any return splits into a market (beta) component and a residual (alpha) component — the foundation of active management (Grinold & Kahn).
- Why this matters: beta is now nearly free (index funds cost a few basis points), so a hedge fund charging 2-and-20 must justify itself entirely on alpha.
- "Alpha is scarce and zero-sum-ish": Sharpe's arithmetic — in aggregate, active management can't beat the market before costs, so the average manager underperforms after fees (deep version in Z5.x). The burden of proof is on the manager.
- The critique that haunts the industry: much apparent alpha is disguised beta — leverage, illiquidity premia, or a factor tilt dressed up as skill.
- How a fund demonstrates alpha: benchmark-relative returns, the information ratio, attribution.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution — “Z5.2 (performance measurement)”
- → `hedge-funds.z2.1` The Hedge Fund Strategy Spectrum — “Z2.1.”
- → `G135` Absolute return — “★ G135 Absolute return”
- → `G112` Information ratio (IR) — “★ G112 Information ratio” [INFERRED type: mathematical]
- → `G115` The Fundamental Law of Active Management — “★ G115 Fundamental Law”
- → `G125` Market efficiency (and its limits) — “★ G125 Market efficiency”
- → `G136` The edge / informational advantage — “★ G136 The edge”

**Referenced by (DERIVED):** 7 node(s) — `asset-management.z1.2` The Buy-Side's Two Halves: Asset Management vs. Hedge Funds; `asset-management.z1.3` Active vs. Passive Investing — The Defining Split; `asset-management.z2.2` The Index Fund; `asset-management.z2.9` Smart Beta / Factor Investing; `hedge-funds.z1.1` What Is a Hedge Fund?; `hedge-funds.z1.8` Absolute Return & the Hedge Fund Mandate; `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure (zone_order)

#### `hedge-funds.z1.4` — Fund Structure & Key Players

- local ID `Z1.4` · tag `core`
- **Quick definition (DOCUMENTED):** The legal and human architecture of a hedge fund — the management company and its GP, the fund vehicle(s), the portfolio managers and analysts, and the investors (LPs) — plus the service providers that make it run.

**Explainer (DOCUMENTED):**

- Management company vs. the fund vs. the GP — why they're separate entities (mirrors the PE structure; reuse the PE Zone 1 framing).
- The investment team: the portfolio manager (PM) who makes the calls, the analysts who generate ideas, and (in larger shops) the CIO and risk team.
- The investors (LPs): funds of funds, endowments, pensions, sovereign wealth funds, family offices, and high-net-worth individuals — and why each allocates to HFs (return, diversification, downside protection).
- The master-feeder structure (onshore/offshore feeders into one master fund) and why it exists (tax and access for different investor types).
- The service providers: prime broker, administrator, auditor, legal — the operational backbone.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players *(module: Private Equity)* — “PE Z1.3 (the analogous PE structure).” [INFERRED type: mechanism]
- → `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “Z1.6”
- → `hedge-funds.z5.1` The Hedge Fund Firm as a Business — “Z5.1 (the firm as a business)”
- → `G6` GP (General Partner) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP (the PE nodes, reused)”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G6 GP / ★ G7 LP (the PE nodes, reused)”
- → `G117` Prime brokerage — “★ G117 Prime brokerage”
- → `G119` Liquidity terms (lock-ups, gates, redemptions) — “★ G119 Liquidity terms”

**Referenced by (DERIVED):** 2 node(s) — `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure; `hedge-funds.z5.1` The Hedge Fund Firm as a Business

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist (zone_order)

#### `hedge-funds.z1.5` — How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles

- local ID `Z1.5` · tag `global` · home of `G9` "2 and 20" · also hosts `G118`
- **Quick definition (DOCUMENTED):** The classic hedge-fund fee model — roughly a 2% management fee plus 20% of profits — refined by a high-water mark (so investors never pay twice on the same gains) and sometimes a hurdle (a minimum return before performance fees apply).

**Explainer (DOCUMENTED):**

- The two components (management fee to keep the lights on; performance fee as the real prize) and the 80/20 profit split — the same ★ G9 node as PE, with the HF-specific nuances layered on.
- High-water mark (G118): the peak-NAV rule — after a loss, the manager earns no performance fee until investors are made whole, which is why a bad year is doubly painful and can trigger team departures.
- Hurdle rate in the HF context (less universal than in PE): a minimum or cash-plus threshold before the 20% kicks in.
- Fee compression and its drivers: the shift toward "1-and-15," founders' share classes, and the divergence between commodity strategies and scarce, capacity-constrained ones.
- The pass-through ("2-and-20 is dead; pass-through is worse") model of the big multi-strategy platforms, where the fund charges investors its actual costs (including pod-team comp) plus a performance cut.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution — “Z5.2 (performance)”
- → `hedge-funds.z5.5` The Fee Debate & Alignment — “Z5.5 (the fee debate).”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (the shared PE node)”
- → `G118` High-water mark — “★ G118 High-water mark”
- → `G2` MOIC / Multiple of Money *(module: Private Equity)* — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)” [INFERRED type: mathematical]
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)” [INFERRED type: mathematical]
- → `G132` Multi-strategy / the platform (pod) model — “★ G132 Multi-strategy (the pass-through model)” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `asset-management.z1.6` How Asset Managers Make Money: AUM-Based Fees & Scale; `hedge-funds.z5.5` The Fee Debate & Alignment

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.4` Fund Structure & Key Players (zone_order)

#### `hedge-funds.z1.6` — Prime Brokerage & the Financing Plumbing

- local ID `Z1.6` · tag `global` · home of `G117` Prime brokerage · also hosts `G110`
- **Quick definition (DOCUMENTED):** The bundle of bank services — execution, securities lending, margin financing, custody, and capital introduction — that a hedge fund cannot operate without, because shorting and leverage both depend on it.

**Explainer (DOCUMENTED):**

- What a prime broker does: clears and settles trades, lends the securities that make short selling possible, lends the cash/margin that makes leverage possible, holds assets in custody, and provides reporting.
- Capital introduction ("cap intro"): the prime broker as matchmaker between the fund and prospective investors — a quiet but crucial channel.
- The risk dimension: a fund is exposed to its prime broker (counterparty risk — vivid after Lehman 2008), and primes manage their exposure to the fund through margin terms; multi-prime arrangements as a response.
- How financing terms (haircuts, rebate rates, term) directly shape what strategies are viable and how much leverage is achievable.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises *(module: Investment Banking)* — “IB Z1.2 (the bank's markets/financing franchise)” [INFERRED type: mechanism]
- → `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “Z4.4 (counterparty risk).”
- → `G109` Short selling — “★ G109 Short selling (enabled by securities lending)”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (enabled by margin)” [INFERRED type: causal]
- → `G110` Net & gross exposure — “★ G110 Net & gross exposure”
- → `G83` Sell-side vs. buy-side *(module: Investment Banking)* — “★ G83 Sell-side/buy-side (the prime is the sell-side serving the buy-side)”

**Referenced by (DERIVED):** 4 node(s) — `hedge-funds.z1.4` Fund Structure & Key Players; `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit; `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught; `hedge-funds.z5.3` The Investor Base & Raising Capital

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles (zone_order)

#### `hedge-funds.z1.7` — Liquidity Terms & the Liquidity Mismatch

- local ID `Z1.7` · tag `global` · home of `G119` Liquidity terms (lock-ups, gates, redemptions)
- **Quick definition (DOCUMENTED):** The contractual rules — lock-ups, redemption notice periods and windows, gates, and side pockets — that govern when investors can withdraw, which must be matched to how quickly the fund can actually sell what it owns.

**Explainer (DOCUMENTED):**

- Lock-up periods (initial and rolling), redemption frequency (monthly/quarterly/annual) and notice periods, and why they exist (to prevent forced selling into a panic).
- Gates (caps on how much can be redeemed at once) and side pockets (segregating illiquid positions) — the emergency valves, and the reputational cost of using them.
- The core principle: liquidity terms must match the liquidity of the assets. A fund holding liquid equities can offer monthly liquidity; a fund holding distressed loans or private positions cannot — and a mismatch is how funds blow up in a run (2008's "I want my money back" wave).
- The investor's-side concern: liquidity as a key diligence item, and the trade-off between liquidity and the illiquidity premium a fund may be harvesting.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “Z4.4 (liquidity risk)”
- → `hedge-funds.z5.3` The Investor Base & Raising Capital — “Z5.3 (the investor base)”
- → `G119` Liquidity terms (lock-ups, gates, redemptions) — “★ G119 (this node)”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss (a run forces permanent losses)”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles (runs happen at cycle turns)” [INFERRED type: causal]

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing (zone_order)

#### `hedge-funds.z1.8` — Absolute Return & the Hedge Fund Mandate

- local ID `Z1.8` · tag `global` · home of `G135` Absolute return
- **Quick definition (DOCUMENTED):** The promise to make money in any market environment — measured against zero or cash rather than against a market index — which is what distinguishes a hedge fund's goal from a long-only manager's.

**Explainer (DOCUMENTED):**

- Absolute vs. relative return: a long-only manager who loses 5% while the index loses 10% has "won"; a hedge fund that loses 5% has lost money and failed its mandate.
- Why absolute return justifies the fee and the freedom: it requires the short book and the hedging that long-only can't use.
- The tension in practice: many "hedge funds" are quietly directional and rise and fall with the market — the gap between the absolute-return promise and the beta-laden reality.
- How absolute return shapes everything downstream: risk management centered on drawdown, not tracking error; the focus on capital preservation.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “Z1.3”
- → `hedge-funds.z4.1` Ongoing Risk & Exposure Management — “Z4.1 (risk management).”
- → `G106` Alpha — “★ G106 Alpha (absolute return *is* the alpha promise)”
- → `G116` Drawdown & volatility — “★ G116 Drawdown”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss”
- → `G111` Sharpe ratio — “★ G111 Sharpe ratio” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 1 node(s) — `asset-management.z1.4` Relative Return & the Benchmark

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.7` Liquidity Terms & the Liquidity Mismatch (zone_order); `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist (connects_to_hint)

#### `hedge-funds.z1.9` — Market Efficiency & Its Limits — What Hedge Funds Bet Against

- local ID `Z1.9` · tag `global` · home of `G125` Market efficiency (and its limits)
- **Quick definition (DOCUMENTED):** The efficient-market hypothesis says prices already reflect all available information, leaving no room to outperform — the proposition hedge funds exist to disprove, profiting precisely where and when markets are inefficient.

**Explainer (DOCUMENTED):**

- The EMH in one line and why it's the intellectual antagonist of active management — if markets were perfectly efficient, alpha would be impossible and hedge funds pointless.
- The reality Marks and the practitioners describe: markets are mostly efficient most of the time, but inefficiency appears in pockets (small caps, distressed, complex situations, panics) and at extremes (bubbles and crashes) — and that's where the money is.
- Second-level thinking as the response: you can only beat the market by knowing something it doesn't or seeing it differently and better (deep version in Z3).
- The implication for strategy choice: efficient corners (large-cap US equities) reward breadth and cost discipline; inefficient corners (distressed, emerging markets, event-driven) reward depth and specialization.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.1` The Hedge Fund Strategy Spectrum — “Z2.1 (strategy choice follows inefficiency)”
- → `hedge-funds.z3.1` Idea Generation & Sourcing — “Z3.1 (idea generation)”
- → `G124` Second-level thinking — “★ G124 Second-level thinking”
- → `G106` Alpha — “★ G106 Alpha”
- → `G136` The edge / informational advantage — “★ G136 The edge”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles” [INFERRED type: causal]
- → `G115` The Fundamental Law of Active Management — “★ G115 Fundamental Law.”

**Referenced by (DERIVED):** 1 node(s) — `asset-management.z1.8` Market Efficiency & Why Most Active Managers Lag

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.8` Absolute Return & the Hedge Fund Mandate (zone_order)

#### `hedge-funds.z1.10` — How Hedge Funds Connect to IB, PE & Private Credit

- local ID `Z1.10` · tag `core`
- **Quick definition (DOCUMENTED):** The map of where hedge funds touch the three sibling modules — as a client of the investment bank, a peer-and-rival of private equity, and a competitor-and-cousin of private credit.

**Explainer (DOCUMENTED):**

- HF ↔ IB: the hedge fund is the buy-side the bank serves — it consumes sell-side research, executes through the bank's trading desk, finances through prime brokerage, and is a top recruiter of the bank's analysts (ties to ★ G83 and IB Z5.5, the buy-side exit). Cross-reference IB Z1.3.
- HF ↔ PE: both are buy-side performance-fee businesses chasing alpha, but on opposite liquidity and control axes — PE takes control of private companies for years; most HFs take minority positions in public securities they can exit daily. Activist HFs (Z2.7) are the bridge — public-market investors who act like owners.
- HF ↔ Private Credit: credit and distressed hedge funds (Z2.8) trade the same instruments direct lenders hold — and increasingly some HFs originate private credit themselves, blurring the line. Cross-reference Credit Z1.7.
- The unifying lesson: one capital market, four seats — the bank advises and finances, PE owns, private credit lends and holds, the hedge fund trades for mispricing.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.12` How IB Connects to PE and Private Credit *(module: Investment Banking)* — “IB Z1.12 (the IB side of this map)”
- → `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit *(module: Investment Banking)* — “IB Z5.5 (the career pipeline)”
- → `private-equity.z5.18` LP Direct Investment ("Going Direct") *(module: Private Equity)* — “PE Z5.18 (LPs going direct — the converging buy-side).”
- → `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “Z1.6 (prime brokerage)”
- → `hedge-funds.z2.7` Activist Investing — “Z2.7 (activism — the PE bridge)”
- → `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “Z2.8 (credit/distressed — the credit bridge)”
- → `G83` Sell-side vs. buy-side *(module: Investment Banking)* — “★ G83 Sell-side/buy-side”

**Referenced by (DERIVED):** 2 node(s) — `asset-management.z1.2` The Buy-Side's Two Halves: Asset Management vs. Hedge Funds; `asset-management.z1.9` Where Asset Management Sits on the Buy-Side

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.9` Market Efficiency & Its Limits — What Hedge Funds Bet Against (zone_order); `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing (connects_to_hint)

### Zone 2 — Types of Hedge Fund (Strategy Branches)

#### `hedge-funds.z2.1` — The Hedge Fund Strategy Spectrum

- local ID `Z2.1` · tag `core`
- **Quick definition (DOCUMENTED):** A map of hedge-fund strategies along the axes that actually differentiate them — directional vs. market-neutral, discretionary vs. systematic, and liquid vs. illiquid — from stock-picking long/short to top-down macro to model-driven quant.

**Explainer (DOCUMENTED):**

- The axes: direction (net-long vs. neutral vs. net-short), decision style (discretionary judgment vs. systematic models), time horizon (intraday to multi-year), asset class (equity, rates, FX, credit, commodities), and liquidity.
- How each family maps to a source of inefficiency: long/short exploits mispriced stocks, macro exploits mispriced economies, event-driven exploits mispriced corporate events, quant exploits many tiny statistical edges.
- How the required skill differs: deep fundamental research (long/short, event, credit) vs. macro judgment (macro) vs. data and engineering (quant) vs. risk-allocation and manager-selection (multi-strat).
- Where the industry's capital actually sits today (the multi-strategy platforms and quant shops having gathered an outsized share).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z1.1` What Is a Hedge Fund? — “Z1.1”
- → `G125` Market efficiency (and its limits) — “★ G125 Market efficiency (each strategy hunts a different inefficiency)”
- → `G115` The Fundamental Law of Active Management — “★ G115 Fundamental Law (the lens that compares them)”
- → `G124` Second-level thinking — “★ G124 Second-level thinking. ## Branch 2A — Long/Short Equity (the flagship)”

**Referenced by (DERIVED):** 3 node(s) — `hedge-funds.z1.1` What Is a Hedge Fund?; `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist; `hedge-funds.z1.9` Market Efficiency & Its Limits — What Hedge Funds Bet Against

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit (zone_order); `hedge-funds.z1.1` What Is a Hedge Fund? (connects_to_hint)

#### `hedge-funds.z2.2` — Long/Short Equity Defined

- local ID `Z2.2` · tag `global` · home of `G128` Long/short equity · also hosts `G109`
- **Quick definition (DOCUMENTED):** The original and still-largest hedge-fund strategy: buy undervalued stocks (longs), sell short overvalued ones (shorts), and profit from the spread between them while dampening exposure to the overall market.

**Explainer (DOCUMENTED):**

- The direct descent from A.W. Jones; why it remains the archetypal "hedge fund."
- The two engines of return: long alpha (the longs beat the market) and short alpha (the shorts lag it) — and how the short book both adds return and hedges.
- Net exposure as the dial: from market-neutral (~0% net) to net-long "directional" L/S (a long-biased book with a short overlay) — the choice that defines a fund's risk.
- Sub-styles: fundamental L/S, sector-specialist (e.g., TMT, healthcare), and the famous "Tiger Cub" lineage out of Julian Robertson.
- Why it scales less well than it looks: the short book is hard, borrow is finite, and crowded longs/shorts move together.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.3` Pairs Trades & Relative Value — “Z2.3 (pairs/relative value)”
- → `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst — “Z3.3 (the thesis)”
- → `G108` The hedge / long–short construction — “★ G108 The hedge”
- → `G109` Short selling — “★ G109 Short selling”
- → `G110` Net & gross exposure — “★ G110 Net & gross exposure”
- → `G106` Alpha — “★ G106 Alpha”
- → `G124` Second-level thinking — “★ G124 Second-level thinking”
- → `G87` The valuation toolkit / "the three methodologies" *(module: Investment Banking)* — “★ G87 The valuation toolkit (used to find the longs and shorts).”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z2.4` Active Equity & the Style Box; `asset-management.z2.5` Value Investing; `asset-management.z2.6` Growth Investing; `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure

**Real-world layer (DOCUMENTED):** Mallaby Ch. 5 ("Top Cat," Julian Robertson/Tiger); Schwager Part 3 (equity traders).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.1` The Hedge Fund Strategy Spectrum (zone_order)

#### `hedge-funds.z2.3` — Pairs Trades & Relative Value

- local ID `Z2.3` · tag `global` · home of `G124` Second-level thinking
- **Quick definition (DOCUMENTED):** Betting on the relative performance of two related securities — long one, short the other — so the trade pays off on the gap between them regardless of which way the market moves.

**Explainer (DOCUMENTED):**

- The canonical pair: two similar companies (or a stock vs. its sector), long the cheaper, short the dearer; the market move cancels and the spread is the bet.
- Why relative value is "purer alpha": it removes market direction (beta) almost entirely, isolating the relative call.
- Extensions: statistical arbitrage (many pairs at once, systematically — bridges to quant), capital-structure arbitrage (a company's debt vs. its equity — bridges to credit), and convertible arbitrage.
- The risk that defines it: spreads can widen before they converge (the trade is right but you're carried out) — leverage turns a temporary divergence into a permanent loss.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “Z2.8 (capital-structure arb → credit)” [INFERRED type: mechanism]
- → `G108` The hedge / long–short construction — “★ G108 The hedge”
- → `G124` Second-level thinking — “★ G124 Pairs/relative value (this node)”
- → `G131` Quantitative / systematic investing — “★ G131 Quant (stat arb)”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (the amplifier and the danger)” [INFERRED type: causal]
- → `G116` Drawdown & volatility — “★ G116 Drawdown. ## Branch 2B — Global Macro”

**Referenced by (DERIVED):** 5 node(s) — `fixed-income.z2.6` Total Return: Carry, Roll & Price; `fixed-income.z2.10` Convexity; `fixed-income.z4.9` Credit Relative Value; `fixed-income.z5.9` Relative Value & the Fitted Curve; `hedge-funds.z2.2` Long/Short Equity Defined

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.2` Long/Short Equity Defined (zone_order)

#### `hedge-funds.z2.4` — Global Macro Defined

- local ID `Z2.4` · tag `global` · home of `G129` Global macro
- **Quick definition (DOCUMENTED):** Top-down investing on the direction of whole economies and markets — interest rates, currencies, equity indices, commodities — expressed wherever the view is cleanest, anywhere in the world.

**Explainer (DOCUMENTED):**

- The macro mindset: start from the big picture (growth, inflation, policy, geopolitics) and find the security that best expresses the view — often in rates or FX, where liquidity is deepest and leverage cheapest.
- Discretionary macro (a PM's judgment — Soros, Druckenmiller, Dalio) vs. systematic macro and managed futures/CTAs (trend-following models — bridges to quant).
- The signature trade: Soros and the British pound, 1992 ("breaking the Bank of England") — a one-way bet against an unsustainable policy peg, sized enormously because the downside was capped (deep dive in Z3.7 on conviction sizing).
- Why macro is "lumpy": few high-conviction bets per year (low breadth) means it lives or dies on being very right occasionally — the Grinold tension between skill and breadth, made flesh.
- Tools: futures, forwards, options, and swaps across asset classes; expressing views with limited, defined downside.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet — “Z3.7 (conviction & sizing)”
- → `G129` Global macro — “★ G129 (this node)”
- → `G107` Beta / market exposure — “★ G107 Beta (macro trades *are* big directional bets)” [INFERRED type: mathematical]
- → `G114` Breadth — “★ G114 Breadth (macro is low-breadth, high-conviction)”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles” [INFERRED type: causal]
- → `G131` Quantitative / systematic investing — “★ G131 Quant (systematic macro/CTAs).”

**Referenced by (DERIVED):** 7 node(s) — `fixed-income.z2.8` Term-Structure Theories: Why the Curve Has Its Shape; `fixed-income.z3.12` Emerging Market Debt; `fixed-income.z5.4` Rates Derivatives at the Desk: Futures & Swaps (Usage Level); `fixed-income.z5.10` Global & EM Bond Investing; `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes; `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet; `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel

**Real-world layer (DOCUMENTED):** Mallaby Ch. 4 & 6–7 (Soros "The Alchemist," "White Wednesday," Druckenmiller); Drobny,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.3` Pairs Trades & Relative Value (zone_order)

#### `hedge-funds.z2.5` — Expressing a Macro View Across Asset Classes

- local ID `Z2.5` · tag `core`
- **Quick definition (DOCUMENTED):** The craft of turning a top-down opinion into a concrete position — choosing among rates, FX, equities, and commodities for the cleanest, best-risk/reward way to be right.

**Explainer (DOCUMENTED):**

- The same view, many expressions: a "US slowdown" thesis could be long bonds, short the dollar, short cyclical equities, or short copper — each with different liquidity, carry, and asymmetry.
- Asymmetry and optionality: macro traders prize trades where the downside is defined and the upside is large (options, or pegs that can only break one way) — the 1992 sterling logic.
- Carry, leverage, and time: how the cost of holding a position and the financing available shape which expression wins.
- Risk management in macro: sizing to the pain the position can inflict, cutting losers fast, and the discipline that separates the survivors from the blow-ups (Schwager's recurring theme).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.4` Global Macro Defined — “Z2.4”
- → `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet — “Z3.7 (conviction)”
- → `G123` Position sizing & portfolio construction — “★ G123 Position sizing”
- → `G116` Drawdown & volatility — “★ G116 Drawdown”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G122` Catalyst — “★ G122 Catalyst (the macro event that resolves the view). ## Branch 2C — Event-Driven” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `sector-energy.z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel; `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.4` Global Macro Defined (zone_order)

#### `hedge-funds.z2.6` — Merger (Risk) Arbitrage

- local ID `Z2.6` · tag `global` · home of `G130` Event-driven · also hosts `G133`
- **Quick definition (DOCUMENTED):** After a merger is announced, buying the target (and often shorting the acquirer) to capture the spread between the target's current price and the agreed deal price — a return earned for bearing the risk the deal falls through.

**Explainer (DOCUMENTED):**

- The mechanics: an announced target trades below the offer price (the spread) because the deal might break; the arbitrageur collects that spread if it closes.
- What the spread pays you for: deal-break risk (regulatory, financing, shareholder vote, MAC clauses) and time — it's an insurance-like return, small and steady until a deal breaks and it isn't.
- Long target / short acquirer in a stock deal (to lock the exchange ratio); cash-deal mechanics differ.
- Reuses the IB M&A toolkit from the investor's seat: the same ★ G99 control premium and deal terms the banker structures (IB Z2.x), now handicapped for probability of close.
- Why it's "picking up nickels in front of a steamroller": many small gains punctuated by rare large losses — risk management and deal selection are everything.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z2.2` M&A Advisory Defined *(module: Investment Banking)* — “IB Z2.2 (the M&A deal being arbitraged)”
- → `G130` Event-driven — “★ G130 Event-driven (this branch)” [INFERRED type: causal]
- → `G133` Merger (risk) arbitrage — “★ G133 Merger arbitrage”
- → `G122` Catalyst — “★ G122 Catalyst (the deal close *is* the catalyst)”
- → `G99` Control premium *(module: Investment Banking)* — “★ G99 Control premium (IB)”
- → `G62` Default rate / Probability of Default (PD) *(module: Private Credit)* — “★ G62 Default/PD-style probability thinking (deal-break odds)”
- → `G116` Drawdown & volatility — “★ G116 Drawdown.”

**Real-world layer (DOCUMENTED):** Mallaby Ch. 10 ("The Yale Men," Farallon's event-driven model).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes (zone_order)

#### `hedge-funds.z2.7` — Activist Investing

- local ID `Z2.7` · tag `global` · home of `G134` Activist investing
- **Quick definition (DOCUMENTED):** Taking a meaningful minority stake in a public company and using it as leverage to push management and the board for change — strategic, operational, financial, or a sale — to force the value gap closed rather than waiting for it.

**Explainer (DOCUMENTED):**

- The playbook: build a stake quietly, publish a thesis (the "white paper"), agitate for board seats, capital return, a break-up, cost cuts, or a sale; escalate to a proxy fight if resisted.
- The bridge to PE: an activist is a public-market investor behaving like an owner — it uses governance and influence (PE's tools) without taking control or going private. Cross-link to PE Z2 (control) and PE Z4.2 (governance).
- The value-creation logic: the activist supplies the catalyst the market was missing — the reason a cheap stock re-rates.
- The debate: short-termism and balance-sheet engineering vs. genuine accountability and value creation; why the same action draws both critiques.
- Famous campaigns and the rise of activism as an asset class.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.2` Corporate Governance in PE *(module: Private Equity)* — “PE Z4.2 (governance — the shared toolkit)”
- → `private-equity.z2.16` Growth Equity Defined *(module: Private Equity)* — “PE Z2.16 (minority influence)”
- → `hedge-funds.z4.3` Activist Engagement — The Active Hold — “Z4.3 (engagement during the hold)”
- → `G134` Activist investing — “★ G134 (this node)”
- → `G122` Catalyst — “★ G122 Catalyst (the activist *is* the catalyst)”
- → `G124` Second-level thinking — “★ G124 Second-level thinking”
- → `G99` Control premium *(module: Investment Banking)* — “★ G99 Control premium.”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.6` Merger (Risk) Arbitrage (zone_order)

#### `hedge-funds.z2.8` — Credit-Focused & Distressed Hedge Funds

- local ID `Z2.8` · tag `global` · home of `G127` Market cycles & the pendulum
- **Quick definition (DOCUMENTED):** Funds that trade corporate credit — from relative-value bets in healthy bonds and loans to deep-distressed and "loan-to-own" plays in defaulted companies — the strategy family that overlaps most with private credit and restructuring.

**Explainer (DOCUMENTED):**

- The spectrum: long/short credit and capital-structure arbitrage (relative value in a company's bonds vs. loans vs. equity) → stressed credit → distressed debt (buying defaulted or near-default paper) → distressed-for-control (loan-to-own).
- The bridge back to Private Credit: these funds trade the very instruments the credit module's lenders originate and hold — so they reuse the credit glossary wholesale: ★ G61 recovery/LGD, ★ G62 default/PD, ★ G78 security/lien priority, ★ G79 intercreditor, ★ G81 workout, ★ G82 non-accrual/watch-list, ★ G33 debt stack, ★ G34 covenant.
- The distressed analytical core: estimating recovery, modeling the capital structure, and figuring out where in the stack value "breaks" (the fulcrum security) — and using the bankruptcy/restructuring process to convert debt into control or a recovery.
- Howard Marks and the Oaktree philosophy as the spine: buying when others must sell, second-level thinking applied to credit, risk as permanent loss, and reading the credit cycle.
- Why distressed is counter-cyclical: its opportunity set explodes exactly when the macro and equity strategies are suffering.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.26` Distressed Private Equity *(module: Private Equity)* — “PE Z2.26 (distressed PE — the control cousin)”
- → `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A *(module: Investment Banking)* — “IB Z2.5 (restructuring advisory).”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles (distressed is a cycle play)” [INFERRED type: causal]
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss”
- → `G61` Recovery rate / Loss Given Default (LGD) *(module: Private Credit)* — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- → `G62` Default rate / Probability of Default (PD) *(module: Private Credit)* — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- → `G78` Security & collateral / Lien priority *(module: Private Credit)* — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- → `G79` Intercreditor agreement *(module: Private Credit)* — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- → `G81` Workout / Out-of-court restructuring *(module: Private Credit)* — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- → `G82` Non-accrual & Watch-list *(module: Private Credit)* — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”

**Referenced by (DERIVED):** 10 node(s) — `asset-management.z2.8` Active Fixed Income; `fixed-income.z1.5` The Players: Issuers, Investors & Dealers; `fixed-income.z1.8` Public/Traded Credit vs. Private Credit (the Seam); `fixed-income.z4.3` Investment Grade vs. High Yield (the Ratings Divide); `fixed-income.z4.6` Default, Restructuring & Recovery in Public Markets; `fixed-income.z4.7` The Credit Default Swap; `fixed-income.z4.9` Credit Relative Value; `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit; `hedge-funds.z2.3` Pairs Trades & Relative Value; `macro-economics.z1.7` Recession & Depression

**Real-world layer (DOCUMENTED):** Marks,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.7` Activist Investing (zone_order)

#### `hedge-funds.z2.9` — Quantitative & Systematic Investing

- local ID `Z2.9` · tag `global` · home of `G131` Quantitative / systematic investing
- **Quick definition (DOCUMENTED):** Replacing discretionary judgment with models, data, and code — systematically finding many small statistical edges and trading them at scale, so that breadth, not deep conviction in a few names, is the engine of returns.

**Explainer (DOCUMENTED):**

- The core idea via the Fundamental Law (★ G115): a tiny per-bet edge (a low information coefficient) becomes a high information ratio if you diversify it across thousands of independent bets — quant maximizes breadth (Grinold & Kahn).
- The families: statistical arbitrage (mean-reversion across many pairs), factor/systematic equity (value, momentum, quality, low-vol tilts), managed futures/CTA (trend-following across markets), and high-frequency trading (speed as the edge).
- The pioneers: Renaissance Technologies (Simons, "The Code Breakers") and D.E. Shaw — and how secrecy and engineering, not narrative, define the culture.
- The disciplines that keep quant honest: guarding against data mining (a signal that worked in backtest by luck), out-of-sample testing, and the "sensible, predictive, consistent, additive" screen for new signals (Grinold & Kahn, "Data mining is easy").
- The signature risks: crowding and shared capacity (many quants on the same signals — the August 2007 "quant quake"), and model decay as edges get arbitraged away.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.6` Systematic Portfolio Construction & Execution — “Z3.6 (systematic portfolio construction)”
- → `G131` Quantitative / systematic investing — “★ G131 (this node)”
- → `G115` The Fundamental Law of Active Management — “★ G115 Fundamental Law”
- → `G114` Breadth — “★ G114 Breadth”
- → `G113` Information coefficient (IC) / skill — “★ G113 Information coefficient”
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G136` The edge / informational advantage — “★ G136 The edge”
- → `G129` Global macro — “★ G129 Macro (systematic macro/CTAs overlap).”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z2.9` Smart Beta / Factor Investing; `hedge-funds.z2.10` Factors, Signals & the Quant Research Process; `hedge-funds.z3.4` Position Sizing & Portfolio Construction; `hedge-funds.z3.6` Systematic Portfolio Construction & Execution

**Real-world layer (DOCUMENTED):** Mallaby Ch. 13 ("The Code Breakers," Renaissance/Simons); Schwager (Jaffray Woodriff, Edward Thorp).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds (zone_order)

#### `hedge-funds.z2.10` — Factors, Signals & the Quant Research Process

- local ID `Z2.10` · tag `core`
- **Quick definition (DOCUMENTED):** The engine room of quant — the hunt for factors (broad, persistent return drivers like value or momentum) and signals (specific predictive inputs), and the research discipline that separates real edges from statistical noise.

**Explainer (DOCUMENTED):**

- Factors vs. alpha signals: factors (value, momentum, quality, size, low-volatility) are now widely known and cheaply accessible ("smart beta" — arguably beta, not alpha); true alpha signals are proprietary and decay when discovered.
- Turning raw data into a forecast: the alpha = IC × volatility × score decomposition — controlling a raw signal for skill, volatility, and expectations (Grinold & Kahn).
- The research pipeline: hypothesis → backtest → out-of-sample/cross-validation → paper trading → live, with the four-part screen (sensible, predictive, consistent, additive).
- Alternative data and the modern edge: satellite imagery, credit-card flows, web traffic, NLP on filings — the frontier of finding signals before competitors (GAP: post-2015 alt-data and machine-learning methods are barely covered by the 2020 source).
- Why most backtests disappoint live: data mining, overfitting, transaction costs, and capacity.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.9` Quantitative & Systematic Investing — “Z2.9”
- → `hedge-funds.z3.6` Systematic Portfolio Construction & Execution — “Z3.6 (construction)”
- → `G113` Information coefficient (IC) / skill — “★ G113 Information coefficient”
- → `G136` The edge / informational advantage — “★ G136 The edge”
- → `G107` Beta / market exposure — “★ G107 Beta (factors as cheap beta)” [INFERRED type: mathematical]
- → `G120` Capacity & crowding — “★ G120 Capacity”
- → `G131` Quantitative / systematic investing — “★ G131 Quant. **GAP: alternative data & ML (recency).** ## Branch 2E — Multi-Strategy / Platform”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — post-2015 alt-data and machine-learning methods are barely covered by the 2020 source
- `recency` — alternative data & ML (recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.9` Quantitative & Systematic Investing (zone_order)

#### `hedge-funds.z2.11` — Multi-Strategy & the Platform (Pod) Model

- local ID `Z2.11` · tag `global` · home of `G132` Multi-strategy / the platform (pod) model
- **Quick definition (DOCUMENTED):** Running many small, independent investment teams ("pods") — each trading its own book under tight risk limits — beneath one centralized risk-management and financing umbrella, so the firm harvests diversified alpha and controls aggregate risk.

**Explainer (DOCUMENTED):**

- The structure: dozens to hundreds of pods (PMs with their own analysts and capital), each on a leash of strict risk limits and stop-losses; the central risk team allocates capital and cuts underperformers fast.
- Why it works: diversification across many uncorrelated pods produces a smoother return stream (a high Sharpe), and centralized leverage amplifies a modest aggregate edge into an attractive return — the Citadel/Millennium/Point72 model.
- The pass-through fee economics (revisited from Z1.5): investors bear the actual costs, including the intense competition for pod talent, plus a performance cut.
- The risks the model concentrates: crowding (pods across firms in the same trades), deleveraging cascades (a shock forces synchronized cutting — "the dangers of diversification," Grinold & Kahn), and the war for talent inflating costs.
- Why this model now commands an outsized share of industry capital and the best-paid seats.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z4.1` Ongoing Risk & Exposure Management — “Z4.1 (risk management — the platform's core competence)”
- → `hedge-funds.z5.1` The Hedge Fund Firm as a Business — “Z5.1 (the firm as a business).”
- → `G132` Multi-strategy / the platform (pod) model — “★ G132 (this node)”
- → `G123` Position sizing & portfolio construction — “★ G123 Position sizing (centralized risk budgeting)”
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G116` Drawdown & volatility — “★ G116 Drawdown”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (central financing)” [INFERRED type: causal, mechanism]

**Referenced by (DERIVED):** 2 node(s) — `hedge-funds.z4.1` Ongoing Risk & Exposure Management; `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events

**Real-world layer (DOCUMENTED):** the modern platform era (Citadel, Millennium, Point72) — largely post-dates the narrative sources; see Part 9.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.10` Factors, Signals & the Quant Research Process (zone_order)

### Zone 3 — The Hedge Fund Process (From Idea to Trade)

#### `hedge-funds.z3.1` — Idea Generation & Sourcing

- local ID `Z3.1` · tag `process` · also hosts `G136`
- **Quick definition (DOCUMENTED):** Where investable ideas come from — the screening, reading, networking, and pattern-recognition that surface a candidate security worth deep work, before a single dollar is committed.

**Explainer (DOCUMENTED):**

- The funnel: a universe of thousands of securities narrowed to the handful worth full research — the HF analogue of PE's deal funnel.
- Sources of ideas: quantitative screens (cheap on EBITDA/multiples, high short interest, insider buying), sell-side research (consumed but not trusted at face value — the bank's role, IB Z1.2), industry networks and expert calls, special situations (spin-offs, index changes, forced sellers), and catalysts scanned for in news and filings.
- Where to fish follows from market efficiency (Z1.9): hunt in the inefficient corners (small caps, complex situations, distressed, the under-covered) where an edge is possible.
- The discipline of saying no: most ideas die in screening; the rare survivor earns deep work.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z1.2` What Banks Actually Do: The Three Franchises *(module: Investment Banking)* — “IB Z1.2 (sell-side research as an input)”
- → `hedge-funds.z3.2` Fundamental Research & Valuation — “Z3.2 (research)”
- → `G125` Market efficiency (and its limits) — “★ G125 Market efficiency (fish where it's inefficient)”
- → `G136` The edge / informational advantage — “★ G136 The edge”
- → `G122` Catalyst — “★ G122 Catalyst”
- → `G24` EBITDA *(module: Private Equity)* — “★ G24 EBITDA / ★ G27 Multiples (screening primitives).” [INFERRED type: prerequisite / foundation]
- → `G27` Valuation multiples *(module: Private Equity)* — “★ G24 EBITDA / ★ G27 Multiples (screening primitives).” [INFERRED type: prerequisite / foundation]

**Referenced by (DERIVED):** 9 node(s) — `equity-research.z1.1` What Is Equity Research?; `equity-research.z1.4` Who Consumes Research & Why; `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map; `equity-research.z2.1` Coverage by Sector & the Coverage Universe; `equity-research.z2.5` Branch — Buy-Side Research; `equity-research.z4.7` Managing Client & Sales-Force Relationships; `equity-research.z5.1` The Research Franchise & Analyst Rankings; `equity-research.z5.6` The Career & the Sell-Side → Buy-Side Path; `hedge-funds.z1.9` Market Efficiency & Its Limits — What Hedge Funds Bet Against

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model (zone_order)

#### `hedge-funds.z3.2` — Fundamental Research & Valuation

- local ID `Z3.2` · tag `global` · home of `G87` The valuation toolkit / "the three methodologies"
- **Quick definition (DOCUMENTED):** The deep-dive analysis of a candidate — its business, financials, industry, and intrinsic value — using the same valuation toolkit the investment bank uses, but to answer a different question: is the market wrong?

**Explainer (DOCUMENTED):**

- The IB valuation toolkit, reused from the investor's seat: comparable companies (★ G88), precedent transactions (★ G89), and DCF (★ G90) discounted at WACC (★ G91), summarized as a value range (★ G94 football field) and bridged from enterprise to equity value (★ G95). Same tools as IB Z3; opposite purpose — the banker prices to advise, the analyst values to find mispricing.
- Quality of earnings and forensic work: reading the financials for what management isn't saying — the short-seller's specialty (aggressive accounting, channel stuffing, unsustainable margins).
- The variant-perception question: the analysis isn't done when you have a value; it's done when you know why your view differs from the market's and why the market is wrong (sets up Z3.3).
- Building the model: projecting the business, stress-testing assumptions, and identifying the few variables that actually drive the outcome.
- For credit/distressed, the parallel work: recovery analysis and the fulcrum security (ties to Z2.8 and the credit module).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst — “Z3.3 (the thesis this feeds)” [INFERRED type: causal]
- → `G87` The valuation toolkit / "the three methodologies" *(module: Investment Banking)* — “★ G87 The valuation toolkit”
- → `G88` Comparable companies analysis ("comps") *(module: Investment Banking)* — “★ G88 Comps”
- → `G89` Precedent transactions analysis ("deal comps") *(module: Investment Banking)* — “★ G89 Precedents”
- → `G90` Discounted Cash Flow (DCF) *(module: Investment Banking)* — “★ G90 DCF”
- → `G91` WACC (Weighted Average Cost of Capital) *(module: Investment Banking)* — “★ G91 WACC”
- → `G94` Valuation football field *(module: Investment Banking)* — “★ G94 Football field”
- → `G95` Equity Value ↔ Enterprise Value bridge *(module: Investment Banking)* — “★ G95 EV↔EqV bridge”
- → `G28` Due diligence *(module: Private Equity)* — “★ G28 Due diligence”

**Referenced by (DERIVED):** 8 node(s) — `equity-research.z1.5` The Analyst's Workflow — The Five Tasks; `equity-research.z2.5` Branch — Buy-Side Research; `equity-research.z3.2` Identifying the Critical Factors; `equity-research.z3.6` Setting Estimates & Forecasting Scenarios; `equity-research.z3.9` Forming the Thesis; `hedge-funds.z3.1` Idea Generation & Sourcing; `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst; `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.1` Idea Generation & Sourcing (zone_order)

#### `hedge-funds.z3.3` — The Investment Thesis: Variant Perception & Catalyst

- local ID `Z3.3` · tag `global` · home of `G121` The investment thesis / variant perception · also hosts `G122`
- **Quick definition (DOCUMENTED):** The crystallized argument for a position — why this security is mispriced, why the consensus is wrong (the variant perception), and what catalyst will close the gap — the core unit of work a hedge fund produces.

**Explainer (DOCUMENTED):**

- The thesis (G121): a specific, falsifiable claim ("the market is pricing X; the truth is Y; the gap is worth Z%") — not a vague "good company."
- Variant perception: the heart of ★ G124 second-level thinking — superior returns require a view that is different from and better than consensus, and not yet in the price. If everyone agrees with you, it's already priced.
- The catalyst (G122): the event expected to force re-rating — earnings, a product launch, a merger, a spin-off, a refinancing, an activist campaign, a restructuring. A cheap stock with no catalyst can stay cheap indefinitely (the "value trap").
- The pre-mortem: what would make this thesis wrong? Defining the disconfirming evidence and the exit before entering.
- Long vs. short theses and their asymmetry: a short thesis must also answer "what's the catalyst and what's my borrow?" (ties to ★ G109).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.2` Fundamental Research & Valuation — “Z3.2 (the research behind it)”
- → `hedge-funds.z3.4` Position Sizing & Portfolio Construction — “Z3.4 (sizing the thesis)”
- → `G121` The investment thesis / variant perception — “★ G121 The thesis”
- → `G122` Catalyst — “★ G122 Catalyst”
- → `G124` Second-level thinking — “★ G124 Second-level thinking”
- → `G136` The edge / informational advantage — “★ G136 The edge”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss (the pre-mortem).”

**Referenced by (DERIVED):** 6 node(s) — `asset-management.z3.3` Security Selection — The Active Thesis; `equity-research.z3.3` Channel Checks & the Mosaic Theory; `hedge-funds.z2.2` Long/Short Equity Defined; `hedge-funds.z3.2` Fundamental Research & Valuation; `hedge-funds.z3.8` Exit & Trade Management; `hedge-funds.z4.2` Monitoring Theses & Catalysts

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.2` Fundamental Research & Valuation (zone_order)

#### `hedge-funds.z3.4` — Position Sizing & Portfolio Construction

- local ID `Z3.4` · tag `global` · home of `G123` Position sizing & portfolio construction · also hosts `G113`, `G114`, `G115`
- **Quick definition (DOCUMENTED):** Deciding how much to bet on each idea — given conviction, risk, correlation, and liquidity — and assembling the individual bets into a coherent portfolio; the step where edge is converted into return and where most blow-ups actually happen.

**Explainer (DOCUMENTED):**

- Sizing to conviction and risk, not just conviction: the biggest position isn't the best idea, it's the best risk-adjusted idea — and over-sizing a high-conviction bet is the classic path to ruin (Schwager's recurring lesson).
- The quant frame: optimal holdings ∝ alpha ÷ (risk-aversion × variance) — bigger positions for higher edge and lower risk, scaled by correlation (Grinold & Kahn); the Kelly-criterion intuition and why practitioners bet fractional Kelly.
- Portfolio construction: managing net and gross exposure (★ G110), factor and sector tilts, and the correlation between positions — because two "different" longs that move together are one bet, not two.
- Breadth and diversification (★ G114): why many independent, well-sized bets beat a few big ones — the Fundamental Law made operational; and the flip side, "the dangers of diversification" (over-diversifying into hidden common-factor/tail risk).
- The leverage decision (★ G29): how much gross to run, and the iron constraint that you cannot set risk level and leverage independently (Grinold's "optimal gearing").

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.5` Risk Management — “Z3.5 (risk management)”
- → `hedge-funds.z2.9` Quantitative & Systematic Investing — “Z2.9 (systematic construction)”
- → `G123` Position sizing & portfolio construction — “★ G123 (this node)”
- → `G114` Breadth — “★ G114 Breadth”
- → `G110` Net & gross exposure — “★ G110 Net & gross exposure”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G116` Drawdown & volatility — “★ G116 Drawdown”
- → `G115` The Fundamental Law of Active Management — “★ G115 Fundamental Law.”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z3.4` Portfolio Construction Under Tracking-Error & Fiduciary Constraints; `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst; `hedge-funds.z3.6` Systematic Portfolio Construction & Execution; `hedge-funds.z4.2` Monitoring Theses & Catalysts

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst (zone_order); `hedge-funds.z2.9` Quantitative & Systematic Investing (connects_to_hint)

#### `hedge-funds.z3.5` — Risk Management

- local ID `Z3.5` · tag `global` · home of `G116` Drawdown & volatility · also hosts `G126`
- **Quick definition (DOCUMENTED):** The discipline of surviving — defining how much can be lost, on each position and in aggregate, and enforcing the limits that keep a bad bet or a bad market from ending the fund.

**Explainer (DOCUMENTED):**

- Risk as permanent loss, not volatility (★ G126): Marks's reframing — the goal is avoiding the unrecoverable loss, which governs how you size, hedge, and when you refuse a bet despite the apparent edge.
- Drawdown as the operative metric (★ G116): peak-to-trough loss is what triggers redemptions and ends careers, so HF risk management centers on drawdown control, not tracking error — the absolute-return mandate (Z1.8) made concrete.
- The toolkit: stop-losses and risk limits (hard in the platform model), stress testing and scenario analysis, VaR and its limits (it misses the tails), exposure limits (net, gross, single-name, sector, factor), and hedging overlays.
- The two killers the practitioners name: leverage (it converts a temporary loss into a permanent one — forced selling at the bottom) and crowding/liquidity (everyone for the exit at once — the 2008 and Aug-2007 lessons).
- Behavioral risk: the discipline to cut losers, not average down out of ego; the difference between a good decision and a good outcome (Schwager).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “Z4.4 (portfolio-level risks)”
- → `G116` Drawdown & volatility — “★ G116 Drawdown & volatility”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage (the chief danger)” [INFERRED type: causal]
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G119` Liquidity terms (lock-ups, gates, redemptions) — “★ G119 Liquidity terms”
- → `G111` Sharpe ratio — “★ G111 Sharpe ratio (the reward-for-risk scorecard).” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 3 node(s) — `asset-management.z4.2` Risk & Tracking-Error Management; `hedge-funds.z3.4` Position Sizing & Portfolio Construction; `hedge-funds.z4.1` Ongoing Risk & Exposure Management

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.4` Position Sizing & Portfolio Construction (zone_order)

#### `hedge-funds.z3.6` — Systematic Portfolio Construction & Execution

- local ID `Z3.6` · tag `core`
- **Quick definition (DOCUMENTED):** The quant counterpart to Z3.4–3.5 — turning model forecasts into an optimized portfolio while controlling for transaction costs and constraints, where implementation efficiency can quietly destroy a real edge.

**Explainer (DOCUMENTED):**

- Mean-variance optimization of model alphas into holdings, subject to risk, exposure, and turnover constraints.
- The transfer coefficient (★ G115 component): the correlation between the portfolio you can build (with costs and constraints) and the ideal "paper" portfolio — and how the long-only constraint alone can halve a strategy's information ratio (Grinold & Kahn). This is why hedge funds short: relaxing long-only is a massive efficiency gain.
- The long/short efficiency gain: the first ~20% of short positions deliver ~80% of the improvement — the logic behind 130/30 and market-neutral construction.
- Transaction costs and capacity: trading costs rise faster than size; a strategy's capacity is the point where its own market impact eats its edge — worsened when correlated managers share that capacity (★ G120).
- Execution as alpha preservation: getting the trade done without signaling or moving the price.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.9` Quantitative & Systematic Investing — “Z2.9 (the quant strategies this serves)”
- → `hedge-funds.z3.4` Position Sizing & Portfolio Construction — “Z3.4. **GAP: full execution / market-microstructure mechanics.**” [INFERRED type: mechanism]
- → `G115` The Fundamental Law of Active Management — “★ G115 Fundamental Law (transfer coefficient)”
- → `G108` The hedge / long–short construction — “★ G108 The hedge (why shorting helps)”
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G114` Breadth — “★ G114 Breadth”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z3.4` Portfolio Construction Under Tracking-Error & Fiduciary Constraints; `asset-management.z3.5` Implementation & Trading; `hedge-funds.z2.9` Quantitative & Systematic Investing; `hedge-funds.z2.10` Factors, Signals & the Quant Research Process

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — full execution / market-microstructure mechanics

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.5` Risk Management (zone_order); `hedge-funds.z2.9` Quantitative & Systematic Investing (connects_to_hint); `hedge-funds.z3.4` Position Sizing & Portfolio Construction (connects_to_hint)

#### `hedge-funds.z3.7` — Conviction, Asymmetry & the Big Bet

- local ID `Z3.7` · tag `core`
- **Quick definition (DOCUMENTED):** The other end of the spectrum from breadth — the discretionary art of recognizing the rare, high-conviction, asymmetric opportunity and sizing it enormously, because the downside is capped and the upside is vast.

**Explainer (DOCUMENTED):**

- The low-breadth, high-skill path (the Grinold tension): macro and concentrated equity managers make few bets, so each must be very right — the opposite of quant's many-small-bets engine.
- Asymmetry as the key: the best bets risk a little to make a lot — Soros and Druckenmiller's sterling trade, sized at multiples of capital precisely because a broken peg could only move one way (ties to Z2.4–2.5).
- "Bet big when you have an edge" (Stanley Druckenmiller via Mallaby; echoed across Schwager) — and the discipline to stay small or flat when you don't.
- Why this is hard to teach and harder to repeat: it depends on pattern recognition, temperament, and the willingness to be contrarian at the extremes (★ G127 cycles, ★ G124 second-level thinking).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.4` Global Macro Defined — “Z2.4 (macro)”
- → `G114` Breadth — “★ G114 Breadth (the low-breadth case)” [INFERRED type: application]
- → `G123` Position sizing & portfolio construction — “★ G123 Position sizing”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles” [INFERRED type: causal]
- → `G124` Second-level thinking — “★ G124 Second-level thinking”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk (the capped downside).”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z4.5` Navigating Cycles as a Long-Horizon Holder; `hedge-funds.z2.4` Global Macro Defined; `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes; `macro-economics.z1.6` The Business Cycle

**Real-world layer (DOCUMENTED):** Mallaby Ch. 6 ("Rock-and-Roll Cowboy," Druckenmiller) & Ch. 7 ("White Wednesday").

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.6` Systematic Portfolio Construction & Execution (zone_order); `hedge-funds.z2.4` Global Macro Defined (connects_to_hint)

#### `hedge-funds.z3.8` — Exit & Trade Management

- local ID `Z3.8` · tag `process`
- **Quick definition (DOCUMENTED):** The end of the lifecycle — deciding when a thesis has played out, been proven wrong, or simply run its course, and getting out; the half of the process that is as hard as the entry and far more neglected.

**Explainer (DOCUMENTED):**

- Exit triggers: the catalyst resolved (thesis played out), the price reached fair value (the gap closed), the thesis broke (disconfirmed — cut it), or the opportunity cost rose (better idea elsewhere).
- Cutting losers vs. running winners: the behavioral asymmetry — the discipline to take a loss when wrong, and the patience to let a winner compound — that (Schwager) repeatedly names as separating the great from the average.
- Short-covering and the squeeze: exiting a short is uniquely fraught (a crowded short can be squeezed violently — the asymmetry of ★ G109).
- Liquidity at the exit: can you actually get out at scale without moving the price? — the link back to ★ G119 and to the liquidity-matching of the fund's own redemption terms.
- The pre-defined exit (from the Z3.3 pre-mortem) as the antidote to exiting on emotion.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst — “Z3.3 (the pre-defined exit)”
- → `G122` Catalyst — “★ G122 Catalyst (its resolution triggers exit)”
- → `G109` Short selling — “★ G109 Short selling (the squeeze)”
- → `G119` Liquidity terms (lock-ups, gates, redemptions) — “★ G119 Liquidity terms”
- → `G52` Exit *(module: Private Equity)* — “★ G52 Exit (the PE node, reused)”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk.”

**Referenced by (DERIVED):** 2 node(s) — `hedge-funds.z4.2` Monitoring Theses & Catalysts; `hedge-funds.z4.3` Activist Engagement — The Active Hold

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet (zone_order); `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst (connects_to_hint)

### Zone 4 — Managing the Book & the Live Portfolio

#### `hedge-funds.z4.1` — Ongoing Risk & Exposure Management

- local ID `Z4.1` · tag `global` · home of `G116` Drawdown & volatility
- **Quick definition (DOCUMENTED):** The daily discipline of keeping the whole book within its risk budget — monitoring net and gross exposure, factor and sector tilts, leverage, and drawdown — as prices move and theses evolve.

**Explainer (DOCUMENTED):**

- The daily dashboard: net/gross exposure (★ G110), leverage, single-name and sector concentration, factor exposures, liquidity, and current drawdown against limits.
- Dynamic hedging: adjusting the hedge as exposures drift — adding shorts or index hedges when net exposure creeps up, trimming when risk limits bind.
- Rebalancing vs. conviction: the tension between trimming winners (risk control) and letting them run (conviction) — and how the platform model resolves it with hard rules.
- The platform-model version: real-time, centralized risk monitoring across pods, with automatic de-risking when limits are breached (ties to Z2.11).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.5` Risk Management — “Z3.5 (the risk framework)”
- → `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model — “Z2.11 (the platform's risk core)”
- → `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “Z4.4 (the risks being managed).”
- → `G116` Drawdown & volatility — “★ G116 Drawdown”
- → `G110` Net & gross exposure — “★ G110 Net & gross exposure”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 2 node(s) — `hedge-funds.z1.8` Absolute Return & the Hedge Fund Mandate; `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z3.8` Exit & Trade Management (zone_order); `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model (connects_to_hint); `hedge-funds.z3.5` Risk Management (connects_to_hint)

#### `hedge-funds.z4.2` — Monitoring Theses & Catalysts

- local ID `Z4.2` · tag `core`
- **Quick definition (DOCUMENTED):** The ongoing work of tracking whether each position's thesis is still intact — watching for the catalyst, re-underwriting as new information arrives, and being honest about when the thesis has broken.

**Explainer (DOCUMENTED):**

- Tracking the catalyst (★ G122): is the expected event on track, delayed, or off? — and what each means for the position.
- Re-underwriting: every earnings report, data point, and news item is a test of the thesis; the discipline of updating (or killing) the view rather than anchoring to the entry.
- Avoiding the value trap and the confirmation trap: distinguishing "cheap and catalyzing" from "cheap for a reason," and seeking disconfirming evidence rather than reasons to hold.
- The link to sizing: a strengthening thesis earns a bigger position; a weakening one earns a trim — risk management as a continuous, not one-time, act.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst — “Z3.3 (the original thesis)”
- → `hedge-funds.z3.8` Exit & Trade Management — “Z3.8 (exit when broken)”
- → `hedge-funds.z3.4` Position Sizing & Portfolio Construction — “Z3.4 (re-sizing).”
- → `G122` Catalyst — “★ G122 Catalyst”
- → `G121` The investment thesis / variant perception — “★ G121 The thesis”
- → `G124` Second-level thinking — “★ G124 Second-level thinking”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z4.1` Ongoing Risk & Exposure Management (zone_order); `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst (connects_to_hint); `hedge-funds.z3.4` Position Sizing & Portfolio Construction (connects_to_hint); `hedge-funds.z3.8` Exit & Trade Management (connects_to_hint)

#### `hedge-funds.z4.3` — Activist Engagement — The Active Hold

- local ID `Z4.3` · tag `global` · home of `G134` Activist investing
- **Quick definition (DOCUMENTED):** For activist funds, the work of the holding period is the engagement — running the campaign that forces the value-creating change, the one hedge-fund strategy with a genuinely "active" hold like PE's.

**Explainer (DOCUMENTED):**

- The campaign arc during the hold: private engagement → public pressure → proxy contest → board representation → the change (capital return, break-up, sale, management change) → re-rating.
- The governance toolkit (★ G99, PE Z4.2): board seats, shareholder proposals, public letters, and the threat of a proxy fight — PE-style influence without control.
- Supplying the catalyst: the activist's defining feature is that it creates the event the market was waiting for, rather than waiting for one (ties Z2.7 to ★ G122).
- Working with (or against) other holders, management, and the board; the reputational and relationship dynamics that determine success.
- The exit: once the change is made and the stock re-rates, the activist sells — the catalyst-resolved exit of Z3.8.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.2` Corporate Governance in PE *(module: Private Equity)* — “PE Z4.2 (governance — the shared toolkit)”
- → `private-equity.z4.1` Active Ownership & the Holding Period *(module: Private Equity)* — “PE Z4.1 (active ownership — the analogue)”
- → `hedge-funds.z3.8` Exit & Trade Management — “Z3.8 (exit on re-rating)”
- → `G134` Activist investing — “★ G134 Activist investing”
- → `G122` Catalyst — “★ G122 Catalyst”
- → `G99` Control premium *(module: Investment Banking)* — “★ G99 Control premium.”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z2.7` Activist Investing

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z4.2` Monitoring Theses & Catalysts (zone_order); `hedge-funds.z3.8` Exit & Trade Management (connects_to_hint)

#### `hedge-funds.z4.4` — Navigating Cycles, Crowding & Tail Events

- local ID `Z4.4` · tag `global` · home of `G127` Market cycles & the pendulum
- **Quick definition (DOCUMENTED):** Managing the risks that don't show up in a single position but in the whole market's behavior — where the cycle sits, whether your trades are crowded, and what happens when everyone heads for the exit at once.

**Explainer (DOCUMENTED):**

- Reading the cycle (★ G127): Marks's pendulum — recognizing when markets are greedy and dear (reduce risk, raise hedges) vs. fearful and cheap (deploy) — the closest thing to timing edge.
- Crowding (★ G120): when many funds hold the same positions, an exit by one forces losses on all — the mechanism behind the August 2007 "quant quake" and countless deleveraging spirals.
- Tail risk and "the dangers of diversification": how multi-strategy and multi-manager books can look diversified while concentrating hidden common-factor exposure that all goes wrong together (Grinold & Kahn).
- Liquidity spirals: leverage + crowding + a shock = forced synchronized selling into a falling market, converting paper losses into permanent ones (the ★ G126 mechanism at the system level).
- Positioning for the tail: carrying hedges, holding dry powder, and sizing so a tail event is survivable, not fatal.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model — “Z2.11 (platform deleveraging risk)”
- → `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught — “Z4.5 (the canonical stress test)”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles” [INFERRED type: causal]
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G116` Drawdown & volatility — “★ G116 Drawdown.”

**Referenced by (DERIVED):** 8 node(s) — `asset-management.z4.2` Risk & Tracking-Error Management; `asset-management.z4.5` Navigating Cycles as a Long-Horizon Holder; `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing; `hedge-funds.z1.7` Liquidity Terms & the Liquidity Mismatch; `hedge-funds.z3.5` Risk Management; `hedge-funds.z4.1` Ongoing Risk & Exposure Management; `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught; `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z4.3` Activist Engagement — The Active Hold (zone_order); `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model (connects_to_hint)

#### `hedge-funds.z4.5` — The Stress Test: What 2008 (and Other Crises) Taught

- local ID `Z4.5` · tag `core`
- **Quick definition (DOCUMENTED):** The recurring lesson of every crisis — that leverage, crowding, illiquidity, and counterparty risk are the real killers, and that the strategies which survive are the ones that managed those, not the ones with the cleverest theses.

**Explainer (DOCUMENTED):**

- 2008 as the canonical case: prime-broker counterparty risk (Lehman's collapse trapping client assets), the redemption wave (the liquidity mismatch of Z1.7 made real), forced deleveraging, and the funds that gated vs. those that paid out.
- The winners and losers: who had hedged tail risk, kept leverage modest, and matched liquidity to assets — and who blew up despite being "right" too early (carried out before convergence).
- Recurring patterns across crises (1998 LTCM, 2007 quant quake, 2008, 2020 COVID, 2021 Archegos): the same quartet — leverage, crowding, illiquidity, counterparty risk — in new clothes.
- The meta-lesson (Marks, Schwager): survival is the precondition for compounding; the manager who avoids the permanent loss wins over time even with a lower peak return.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “Z1.6 (counterparty/prime risk)”
- → `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “Z4.4 (the system-level risks)”
- → `G126` Risk as permanent loss of capital — “★ G126 Risk as permanent loss”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 Leverage” [INFERRED type: causal]
- → `G120` Capacity & crowding — “★ G120 Crowding”
- → `G119` Liquidity terms (lock-ups, gates, redemptions) — “★ G119 Liquidity terms”
- → `G127` Market cycles & the pendulum — “★ G127 Cycles.” [INFERRED type: causal]

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events

**Real-world layer (DOCUMENTED):** Mallaby Ch. 14–16 (the 2008 crisis: "Premonitions of a Crisis," "Riding the Storm," "How Could They Do This?").

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events (zone_order); `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing (connects_to_hint)

### Zone 5 — The Firm, Performance & the Investor Relationship

#### `hedge-funds.z5.1` — The Hedge Fund Firm as a Business

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** Beyond the portfolio, a hedge fund is a company — with a brand, a team, infrastructure, regulatory obligations, and economics — and building the firm is as decisive to long-term success as picking the trades.

**Explainer (DOCUMENTED):**

- The two businesses inside one: the investment business (generating returns) and the asset-management business (gathering and keeping capital, running operations, managing people).
- Scaling and key-person risk: the founder-PM problem (returns tied to one person), institutionalizing a process, and building a bench.
- Infrastructure and regulation: compliance, risk systems, operations, and the post-2008 regulatory perimeter (registration, reporting) that raised the cost of being a firm.
- The economics of the firm: management fees fund the business; performance fees and the principals' own capital are the wealth engine — and the platform model's pass-through economics change the calculus entirely.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z5.3` The Client Relationship as the Asset *(module: Investment Banking)* — “IB Z5.3 (the franchise/relationship parallel on the sell-side).”
- → `hedge-funds.z1.4` Fund Structure & Key Players — “Z1.4 (the structure)” [INFERRED type: mechanism]
- → `hedge-funds.z5.5` The Fee Debate & Alignment — “Z5.5 (fees)”
- → `G118` High-water mark — “★ G118 High-water mark (the firm's revenue mechanics)” [INFERRED type: mechanism]
- → `G132` Multi-strategy / the platform (pod) model — “★ G132 Multi-strategy (the platform as a business)”

**Referenced by (DERIVED):** 8 node(s) — `asset-management.z5.1` The Asset Manager as a Business; `equity-research.z1.1` What Is Equity Research?; `equity-research.z3.1` Process Overview — From Blank Page to Published Call; `equity-research.z3.2` Identifying the Critical Factors; `equity-research.z3.9` Forming the Thesis; `hedge-funds.z1.4` Fund Structure & Key Players; `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model; `hedge-funds.z5.3` The Investor Base & Raising Capital

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught (zone_order); `hedge-funds.z1.4` Fund Structure & Key Players (connects_to_hint)

#### `hedge-funds.z5.2` — Performance Measurement: Sharpe, Information Ratio & Attribution

- local ID `Z5.2` · tag `global` · home of `G111` Sharpe ratio · also hosts `G112`
- **Quick definition (DOCUMENTED):** The metrics and conventions used to judge a hedge fund — risk-adjusted return (the Sharpe ratio), benchmark-relative skill (the information ratio), and the attribution that separates real alpha from luck, beta, and fees.

**Explainer (DOCUMENTED):**

- The Sharpe ratio (G111): excess return over the risk-free rate, divided by volatility — the headline risk-adjusted number; the way IRR is PE's headline and yield is credit's.
- The information ratio (G112) vs. Sharpe: active return over active risk — skill relative to a benchmark; the central statistic of active management, and not the same as Sharpe (cross-link the distinction).
- Attribution: decomposing returns into alpha vs. beta (★ G106/★ G107) — how much was skill vs. just market exposure — and into factor contributions; the test of whether the fee was earned.
- The honesty problems: smoothed/illiquid marks inflating Sharpe, survivorship and backfill bias in indices, short track records, and the difficulty of distinguishing skill from luck over the periods investors actually observe (Grinold & Kahn; Mallaby's appendices on whether the pioneers truly generated alpha).
- Sharpe's arithmetic, revisited: in aggregate, active management is worse than zero-sum after fees — so the average fund disappoints, and identifying the persistent outperformers ex ante is the LP's hard problem.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “Z1.3 (the alpha case)” [INFERRED type: application]
- → `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View — “Z5.4 (how LPs select)”
- → `G111` Sharpe ratio — “★ G111 Sharpe ratio” [INFERRED type: mathematical]
- → `G112` Information ratio (IR) — “★ G112 Information ratio” [INFERRED type: mathematical]
- → `G106` Alpha — “★ G106 Alpha / ★ G107 Beta (attribution)” [INFERRED type: mathematical]
- → `G107` Beta / market exposure — “★ G106 Alpha / ★ G107 Beta (attribution)” [INFERRED type: mathematical]
- → `G113` Information coefficient (IC) / skill — “★ G113 Information coefficient”
- → `G1` IRR (Internal Rate of Return) *(module: Private Equity)* — “★ G1 IRR (the cross-module performance cousin).” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z3.7` Performance Measurement & Attribution; `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist; `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles; `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z5.1` The Hedge Fund Firm as a Business (zone_order); `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist (connects_to_hint)

#### `hedge-funds.z5.3` — The Investor Base & Raising Capital

- local ID `Z5.3` · tag `process`
- **Quick definition (DOCUMENTED):** How a hedge fund raises and retains the capital it manages — who the investors are, what they want, and the fundraising and investor-relations work that keeps them.

**Explainer (DOCUMENTED):**

- The investor types and what each wants: funds of funds (access and diligence), endowments and foundations (long-horizon alpha and diversification), pensions (steady risk-adjusted returns), sovereign wealth funds (scale), and family offices / HNW (return and relationship).
- The capital-raising process: the track record, the pitch, the DDQ, operational due diligence by allocators, and the role of prime-broker capital introduction (Z1.6) and placement agents.
- Retaining capital: transparency, reporting, and the brutal reality that a bad drawdown (the high-water-mark trap) triggers redemptions exactly when the manager most needs stable capital — the run dynamic of Z1.7.
- Liquidity terms as a fundraising variable (★ G119): the negotiation between the fund's need for stable capital and the investor's need for access.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process *(module: Private Equity)* — “Z5.4 (the allocator's decision)” [note attribution ambiguous]
- → `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “Z1.6 (cap intro)”
- → `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View — “Z5.4 (the allocator's decision)” [note attribution ambiguous]
- → `hedge-funds.z5.1` The Hedge Fund Firm as a Business — “Z5.1 (the firm)”
- → `G119` Liquidity terms (lock-ups, gates, redemptions) — “★ G119 Liquidity terms”
- → `G118` High-water mark — “★ G118 High-water mark (redemption trigger)”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z1.7` Liquidity Terms & the Liquidity Mismatch

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution (zone_order); `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing (connects_to_hint); `hedge-funds.z5.1` The Hedge Fund Firm as a Business (connects_to_hint)

#### `hedge-funds.z5.4` — Allocating to Hedge Funds — The LP's View

- local ID `Z5.4` · tag `core` · also hosts `G120`
- **Quick definition (DOCUMENTED):** How institutional investors decide whether, how much, and which hedge funds to allocate to — the diligence, the portfolio role, and the persistent question of whether the fees are worth it.

**Explainer (DOCUMENTED):**

- The portfolio role: hedge funds as a diversifier and downside protector (low-correlation, absolute-return) rather than a return-maximizer — the "uncorrelated alpha" pitch and whether it holds up.
- Manager selection: the core difficulty — Sharpe's arithmetic says the average manager underperforms, so allocation only makes sense if you can identify persistent skill ex ante (track record, IC, process, team, edge) — the LP's version of GP due diligence (PE Z5.8).
- The access and capacity problem (★ G120): the best funds are closed or capacity-constrained; getting in is itself the challenge.
- Fee-adjusted thinking: evaluating net-of-fee returns, and the "five myths about fees" — how fee structures (not just levels) affect the investor's real outcome (Grinold & Kahn).
- The disillusionment cycle: periods when institutions pile in chasing past returns and later retreat when the average disappoints (the industry's own cyclicality).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) *(module: Private Equity)* — “PE Z5.8 (manager selection — the analogue)”
- → `private-equity.z5.6` LP Allocation to PE *(module: Private Equity)* — “PE Z5.6 (allocation logic).”
- → `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution — “Z5.2 (the metrics they judge on)”
- → `hedge-funds.z5.5` The Fee Debate & Alignment — “Z5.5 (fees)”
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G106` Alpha — “★ G106 Alpha (what they're buying)”
- → `G135` Absolute return — “★ G135 Absolute return (the portfolio role)”

**Referenced by (DERIVED):** 8 node(s) — `asset-management.z2.11` The Endowment Model; `asset-management.z5.4` The Institutional Allocator's Seat; `asset-management.z5.5` Manager Selection; `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution; `hedge-funds.z5.3` The Investor Base & Raising Capital; `hedge-funds.z5.5` The Fee Debate & Alignment; `wealth-management.z2.8` The Family Office; `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z5.3` The Investor Base & Raising Capital (zone_order); `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution (connects_to_hint)

#### `hedge-funds.z5.5` — The Fee Debate & Alignment

- local ID `Z5.5` · tag `global` · home of `G9` "2 and 20"
- **Quick definition (DOCUMENTED):** The long-running argument over whether hedge funds are worth their fees — and how the fee structure (2-and-20, the high-water mark, the pass-through model) does and doesn't align manager and investor.

**Explainer (DOCUMENTED):**

- The alignment logic: the performance fee is meant to make the manager think like the investor — but only the upside is shared, creating an option-like incentive to take risk (heads I win, tails you lose), partly offset by the manager's own capital and the high-water mark.
- The pressure on fees: the rise of cheap beta and factor "smart beta" (★ G107) has compressed fees for commodity strategies, even as scarce, capacity-constrained strategies (and the platforms' pass-through) command more.
- The high-water-mark double-edge (★ G118): protects investors from paying twice, but incentivizes a deeply underwater manager to either swing for the fences or shut down and start fresh.
- "Five myths about fees" (Grinold & Kahn): why headline fee levels mislead, and how to compare products with different structures on a true net basis.
- The verdict the literature keeps circling: fees are justified only by persistent net-of-fee alpha, which is scarce — so the debate is really the alpha-sustainability question of Z5.6.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “Z1.5 (the fee model)”
- → `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View — “Z5.4 (the LP's fee-adjusted view)”
- → `hedge-funds.z5.6` Where Hedge Funds Are Heading — “Z5.6.”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20"”
- → `G118` High-water mark — “★ G118 High-water mark”
- → `G107` Beta / market exposure — “★ G107 Beta (cheap-beta pressure)” [INFERRED type: mathematical]
- → `G106` Alpha — “★ G106 Alpha (what justifies the fee)”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z5.2` The Active-vs-Passive Debate & Fee Compression; `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles; `hedge-funds.z5.1` The Hedge Fund Firm as a Business; `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View (zone_order); `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles (connects_to_hint)

#### `hedge-funds.z5.6` — Where Hedge Funds Are Heading

- local ID `Z5.6` · tag `core`
- **Quick definition (DOCUMENTED):** The forces reshaping the industry — the sustainability of alpha as markets get more efficient, the dominance of the platform model, the quant/AI frontier, fee pressure, and the blurring lines with private capital.

**Explainer (DOCUMENTED):**

- The alpha-sustainability question (Mallaby's central tension): as the industry scales and markets get more efficient, can aggregate alpha persist? — Sharpe's arithmetic says the average manager can't win, so the field consolidates toward the genuinely skilled.
- The platform era: the gravitational pull of multi-strategy platforms (Z2.11) gathering capital, talent, and the best risk infrastructure — and the systemic questions their crowding and leverage raise.
- The quant/AI frontier (extends Grinold & Kahn): machine learning, alternative data, and faster signals — and the arms race as edges get arbitraged away ever faster (GAP: post-2020 ML/AI in investing).
- Fee compression and the barbell: cheap passive/factor products on one end, expensive scarce-alpha and pass-through platforms on the other, squeezing the undifferentiated middle.
- Blurring boundaries: hedge funds moving into private credit and private equity (and vice versa), the "everything is alternatives" convergence — ties to the IB Z5.6 and Credit Z5.x "where is this heading" nodes.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `investment-banking.z5.6` Where Investment Banking Is Heading *(module: Investment Banking)* — “IB Z5.6 (the convergence from the sell-side)”
- → `private-credit.z5.14` The Evolution & Future of Private Credit *(module: Private Credit)* — “Credit Z5.14 (private credit's future)”
- → `private-equity.z5.22` The Evolution & Future of PE *(module: Private Equity)* — “PE Z5.22 (PE's future). **GAP: post-2020 AI/ML”
- → `hedge-funds.z1.1` What Is a Hedge Fund? — “Z1.1 (what a hedge fund is — capstone)”
- → `G106` Alpha — “★ G106 Alpha (its sustainability)”
- → `G120` Capacity & crowding — “★ G120 Capacity & crowding”
- → `G132` Multi-strategy / the platform (pod) model — “★ G132 Multi-strategy”
- → `G131` Quantitative / systematic investing — “★ G131 Quant”

**Referenced by (DERIVED):** 3 node(s) — `asset-management.z5.6` Where Asset Management Is Heading; `hedge-funds.z5.5` The Fee Debate & Alignment; `wealth-management.z5.5` Where Wealth Management Is Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — post-2020 ML/AI in investing
- `recency` — post-2020 AI/ML, platform-era data, and private-market convergence (recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `hedge-funds.z5.5` The Fee Debate & Alignment (zone_order); `hedge-funds.z1.1` What Is a Hedge Fund? (connects_to_hint)

## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)

### PART 7 · Cross-zone connective tissue

The graph's power is in the edges that **jump between zones** — and, increasingly, between *modules*. These are the highest-value links to build. The strongest cross-zone (and cross-module) threads in the Hedge Fund map:

1. **Alpha vs. beta (G106/G107)** is the spine of the entire module: introduced in Zone 1 (Z1.3) as the reason hedge funds exist → it defines every strategy in Zone 2 (each hunts a different inefficiency) → it's the goal of the process in Zone 3 → and it's what performance attribution in Zone 5 (Z5.2) tries to isolate. One distinction, threaded through all five zones.
2. **The Fundamental Law (G115) and its components (IC G113, breadth G114, transfer coefficient)** connect the *quant* branch (Z2.9) → idea generation and breadth (Z3.1) → position sizing and construction (Z3.4, Z3.6) → and performance (Z5.2). It also frames the *contrast* between quant (high breadth, low per-bet skill) and discretionary macro/concentrated (low breadth, high skill — Z3.7) — the same equation explaining opposite styles.
3. **Leverage (★ G29, the PE/IB node) is the recurring villain**: it's the A.W. Jones innovation (Z1.2), the prime-brokerage enabler (Z1.6), the platform amplifier (Z2.11), the sizing constraint (Z3.4, "optimal gearing"), the chief risk (Z3.5), and the killer in every crisis (Z4.5). Build it as the thread connecting opportunity to ruin.
4. **The risk cluster — drawdown (G116), risk-as-permanent-loss (G126), crowding (G120), and cycles (G127)** — is introduced across Zone 3's risk node (Z3.5), lives at the portfolio level in Zone 4 (Z4.4–4.5), and is the lens the LP applies in Zone 5 (Z5.4). The 2008 stress test (Z4.5) is where all four converge.
5. **The catalyst (G122) and the thesis (G121)** thread through event-driven and activist strategies (Z2.6–2.7), the core of the process (Z3.3), the monitoring of the hold (Z4.2), and the exit (Z3.8) — the through-line of "what closes the gap between price and value."
6. **Second-level thinking (G124) and market efficiency (G125)** connect Marks's philosophy (Z1.9) to where you fish for ideas (Z3.1), how you form a variant perception (Z3.3), and how you read cycles (Z4.4) — the intellectual backbone shared with the distressed/credit strategies.
7. **The IB valuation toolkit (G87–G95), reused** — comps, precedents, DCF, WACC, the football field, the EV↔equity bridge — is the same set built in IB Zone 3, now applied in HF Zone 3.2 from the *investor's* seat. This is the single clearest "one glossary, many seats" cross-module thread: the banker prices to advise, the analyst values to find mispricing.
8. **The credit bridge (G61, G62, G78, G79, G81, G82)**: credit/distressed hedge funds (Z2.8) *trade* the instruments private-credit lenders *originate* (Credit Z2–Z3) and *work out* (Credit Z4). Marks/Oaktree sits on this seam. Build explicit cross-links so the user sees the same defaulted loan from the lender's, the trader's, and the restructuring advisor's seats.
9. **The buy-side/sell-side relationship (★ G83)**: the hedge fund is the buy-side client of the investment bank — consuming research (IB Z1.2), executing and financing through prime brokerage (Z1.6 ↔ IB Z1.2), and hiring out of the analyst program (Z1.10 ↔ IB Z5.5). The career pipeline and the service relationship are two of the densest cross-module edges in the whole app.

---
