# 37 — Perspective 7: Learning Progression

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

How a learner could progress through the graph: the order inside modules, the zone semantics, and the single authored learning path.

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

## 1. The five-zone template — DOCUMENTED (verbatim)

Validated 9/9 across Private Equity, Private Credit, Investment Banking,
Hedge Funds, Asset Management, Wealth Management, Equity Research, Venture
Capital, and Real Estate. This is standing architecture: new modules apply it;
they do not re-derive it.

#### The spine

| Zone | Generalized meaning | Front door |
|---|---|---|
| Z1 Ecosystem | What it is, who the players are, how the money works | Z1.1 |
| Z2 Types | The strategy/style/product branches | Z2.1 |
| Z3 Process | The core workflow, taught in sequence | Z3.1 |
| Z4 Managing | The ongoing/holding-period work | Z4.1 |
| Z5 Meta | The firm, the economics, the relationships, the future | Z5.1 |

Zone *titles* may be domain-flavored ("Maintaining Coverage" for ER's Z4);
zone *meaning* and count may not. A module that appears to need a sixth zone or
a merged zone is an architecture escalation, not a local decision.

#### The node contract (four fields, unchanged since PE)

quick_definition (one inline-able sentence) → explainer_covers (bullets,
basic → technical) → connects_to (the graph edges) → tag
(core | process | branch | global).

#### Standing rules

1. **Inheritance first.** A concept already in the glossary is referenced by
   G-number, never redefined. New globals are minted only when genuinely
   net-new. Falling per-module global counts are the expected sign of health
   (57 → 25 → 23 → 31 → 22 → 23 → 19 → 16 → 19).
2. **One home per global.** Every global has exactly one deep-explainer home
   (a zone node). "Same node, different seat" context lives at referencing
   nodes, not in forked definitions.
3. **Disambiguation pairs are first-class.** Terms learners confuse
   (secondaries vs. secondary buyout; hurdle vs. preferred equity; G53 vs.
   G102 IPO lenses) get explicit `disambiguate_with` links.
4. **GAP flags, one format.** Source/recency gaps are structured entries on
   the node's `gaps` field. No inline prose tags, no consolidated prose
   sections — both legacy formats are retired.
5. **Derived facts are derived.** Counts, ranges, and reuse lists come from
   the build, never from prose.
6. **Sector modules** (open question, resolve before first sector build):
   recommended as compact depth-layer clusters (8–12 nodes) attached at
   ER Z2.3, not full five-zone peers. Decide once, record as ADR-003, apply
   uniformly. (Zone *semantics* for core-concept modules is ADR-002.)

## 2. Progression inside each module — DOCUMENTED

Zones are ordered; each starts at a front-door node; nodes are ordered within zones. Core-concept and asset-class modules use a concept-progression spine in which each zone builds on the previous one.

- **Private Equity** (role): Z1 The PE Ecosystem (20) → Z2 Types of Private Equity (27) → Z3 Doing Deals (19) → Z4 Managing Investments (17) → Z5 Fund Management & the GP–LP Relationship (22)
- **Private Credit** (role): Z1 The Private Credit Ecosystem (18) → Z2 Types of Private Credit (16) → Z3 Originating & Structuring Deals (18) → Z4 Portfolio Management, Monitoring, Workouts & Recovery (12) → Z5 Fund Management & the LP Relationship (14)
- **Investment Banking** (role): Z1 The Investment Banking Ecosystem (12) → Z2 The Product Groups (Types of Investment Banking Work) (15) → Z3 Doing Deals: The Valuation Toolkit & Execution Process (14) → Z4 Executing & Managing the Transaction (6) → Z5 The Franchise, the Business & the Relationship (6)
- **Hedge Funds** (role): Z1 The Hedge Fund Ecosystem (10) → Z2 Types of Hedge Fund (Strategy Branches) (11) → Z3 The Hedge Fund Process (From Idea to Trade) (8) → Z4 Managing the Book & the Live Portfolio (5) → Z5 The Firm, Performance & the Investor Relationship (6)
- **Asset Management** (role): Z1 The Asset Management Ecosystem (9) → Z2 Types of Asset Management (Strategy Branches) (11) → Z3 The Investment Process (from the Long-Only Seat) (7) → Z4 Managing the Portfolio (the Ongoing Long-Only Hold) (5) → Z5 The Firm & the Client (6)
- **Wealth Management** (role): Z1 The Wealth Management Ecosystem (10) → Z2 Types of Wealth Management (Strategy & Service Branches) (10) → Z3 The Wealth Management Process (from the Household's Seat) (6) → Z4 Managing the Household Over a Life (the Ongoing Relationship) (4) → Z5 The Firm & the Client (5)
- **Equity Research** (role): Z1 The Research Ecosystem (10) → Z2 Types of Coverage (7) → Z3 The Research Process (12) → Z4 Maintaining Coverage (7) → Z5 The Franchise (7)
- **Venture Capital** (role): Z1 The Venture Ecosystem (10) → Z2 Stages & Types (8) → Z3 The Investment Process (12) → Z4 Portfolio & Value-Add (7) → Z5 Exits & the Firm (6)
- **Real Estate** (role): Z1 The Real Estate Ecosystem (10) → Z2 Property Sectors, Styles & Vehicles (8) → Z3 The Investment Process & Underwriting (12) → Z4 Asset Management, Leasing & Development (7) → Z5 Exits, REITs & the Public Market (6)
- **Macro & Economics** (core-concept): Z1 The Macro Framework (12) → Z2 Money, Rates & the Fed (12) → Z3 Inflation & the Price Level (8) → Z4 Credit Cycles & Financial Conditions (10) → Z5 Global Macro & Markets (9)
- **Fixed Income** (asset-class): Z1 The Bond & Its Market (9) → Z2 Bond Math & the Curve (11) → Z3 The Instrument Universe (12) → Z4 Credit & Spread (9) → Z5 Trading, Financing & the Portfolio (10)
- **Financials (Sector)** (sector-layer1): Z1 The Spread Business (2) → Z2 Three Businesses, One Sector (3) → Z3 What Drives the Firms (2) → Z4 Going Deeper: Analyzing One (2) → Z5 The Rules & the Fragility (2)
- **Information Technology (Sector)** (sector-layer1): Z1 Code Eats the World (2) → Z2 Three Businesses, One Ticker Prefix (3) → Z3 Networks, Lock-In & the Scoreboard (2) → Z4 Going Deeper: Analyzing One (2) → Z5 Gravity, Regulators & the Next Wave (2)
- **Energy (Sector)** (sector-layer1): Z1 Powering Everything, Pricing Nothing (2) → Z2 Four Businesses Along One Barrel's Journey (4) → Z3 The Price, the Cycle & the Cartel (3) → Z4 Going Deeper: Analyzing One (2) → Z5 The State, the Sunset & the New Map (2)
- **Consumer Discretionary (Sector)** (sector-layer1): Z1 Selling What Nobody Needs (2) → Z2 Four Ways to Sell a Want (4) → Z3 The Scoreboard & the Consumer's Head (4) → Z4 The Analyst's Layer (2) → Z5 The Cycle & the Store's Next Life (2)

## 3. The only authored learning path — DOCUMENTED

### Fixed Income Foundations (`p-fi-foundations`)

*Learn how the world's biggest market actually works — bonds, yields, duration, and credit.*

- **Description:** The bond market is larger than the stock market, and every corner of finance is priced off it. This path takes you from what a bond literally is to the two risk numbers professionals live by — duration and convexity — and the spread that prices credit risk. No prior fixed-income knowledge assumed; you should be comfortable with the idea of present value.
- **Outcome:** You can explain why bond prices fall when rates rise, why duration is not maturity, what a yield quote actually assumes, and how to tell a rate loss from a credit loss — the core technical vocabulary of any fixed-income conversation, interview or desk.
- **Audience:** Students preparing for finance recruiting and early-career professionals who need bond mechanics for real.

Lessons in order:

1. **What a Bond Is** (`l-fi-what-a-bond-is`, ~5 min) — teaches `G264` The bond (the debt security) (Z1.2); draws on `fixed-income.z1.1`, `fixed-income.z1.2`, `fixed-income.z1.3`; requires nothing
2. **Price and Yield** (`l-fi-price-and-yield`, ~6 min) — teaches `G266` Bond pricing & the price–yield inversion (Z2.2); draws on `fixed-income.z2.1`, `fixed-income.z2.2`; requires `l-fi-what-a-bond-is`
3. **Current Yield vs. Yield to Maturity** (`l-fi-current-yield-vs-ytm`, ~7 min) — teaches `G265` Yield to maturity (& the meanings of yield) (Z2.5); draws on `fixed-income.z2.5`, `fixed-income.z2.3`; requires `l-fi-price-and-yield`
4. **Why Bond Prices Fall When Rates Rise** (`l-fi-price-yield-inversion`, ~5 min) — teaches `G266` Bond pricing & the price–yield inversion (Z2.2); draws on `fixed-income.z2.2`, `fixed-income.z2.3`, `fixed-income.z1.9`; requires `l-fi-price-and-yield`
5. **Yield Curves** (`l-fi-yield-curves`, ~7 min) — teaches `G269` Spot, forward & par rates (the curve toolkit) (Z2.7); draws on `fixed-income.z2.7`, `fixed-income.z2.8`; requires `l-fi-price-yield-inversion`
6. **Duration** (`l-fi-duration`, ~7 min) — teaches `G267` Duration (& DV01) (Z2.9); draws on `fixed-income.z2.9`, `fixed-income.z2.2`; requires `l-fi-price-yield-inversion`
7. **Duration Is Not Maturity** (`l-fi-duration-vs-maturity`, ~7 min) — teaches `G267` Duration (& DV01) (Z2.9); draws on `fixed-income.z2.9`; requires `l-fi-duration`
8. **Convexity** (`l-fi-convexity`, ~6 min) — teaches `G268` Convexity (Z2.10); draws on `fixed-income.z2.10`, `fixed-income.z2.9`; requires `l-fi-duration-vs-maturity`
9. **Rate Risk vs. Credit Risk — and the Spread** (`l-fi-rate-vs-credit-risk`, ~7 min) — teaches `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4); draws on `fixed-income.z4.1`, `fixed-income.z4.4`, `fixed-income.z4.2`, `fixed-income.z2.2`; requires `l-fi-yield-curves`, `l-fi-duration`
10. **Total Return: What You Actually Earn** (`l-fi-total-return`, ~6 min) — teaches `fixed-income.z2.6` Total Return: Carry, Roll & Price; draws on `fixed-income.z2.6`, `fixed-income.z2.3`; requires `l-fi-rate-vs-credit-risk`, `l-fi-convexity`

DERIVED: the path draws on 16 of the 51 Fixed Income nodes. Not drawn on: `Z1.4` The Scale of the Market, `Z1.5` The Players: Issuers, Investors & Dealers, `Z1.6` The Primary Market: Auctions & Underwriting, `Z1.7` The Secondary Market: OTC Dealer Trading, `Z1.8` Public/Traded Credit vs. Private Credit (the Seam), `Z2.4` Accrued Interest, Day Counts & the Dirty Price, `Z2.11` Hedging & Immunization Logic, `Z3.1` The U.S. Treasury Market, `Z3.2` Zeros & STRIPS, `Z3.3` TIPS & Inflation-Linked Bonds, `Z3.4` Agencies & the GSEs, `Z3.5` The Money Market, `Z3.6` Municipal Bonds, `Z3.7` Corporate Bonds, `Z3.8` Floaters & Loans: the Floating-Rate Universe, `Z3.9` Callable, Putable & Convertible: Embedded Options, `Z3.10` Securitization, `Z3.11` Agency MBS & Prepayment, `Z3.12` Emerging Market Debt, `Z4.3` Investment Grade vs. High Yield (the Ratings Divide), `Z4.5` What Moves Spreads (the Spread Cycle), `Z4.6` Default, Restructuring & Recovery in Public Markets, `Z4.7` The Credit Default Swap, `Z4.8` The Credit Work: Analyzing a Corporate Bond, `Z4.9` Credit Relative Value, `Z5.1` The Dealer Desk, Liquidity & the Bid–Ask, `Z5.2` Reference Rates: SOFR & the Post-LIBOR World, `Z5.3` Repo & Secured Financing, `Z5.4` Rates Derivatives at the Desk: Futures & Swaps (Usage Level), `Z5.5` The Bond Index & the Benchmark, `Z5.6` Active Bond Management, `Z5.7` Bond Funds, ETFs & the Individual Investor, `Z5.8` Immunization & LDI, `Z5.9` Relative Value & the Fitted Curve, `Z5.10` Global & EM Bond Investing.

## 4. What is missing — MISSING

- No path for any module other than Fixed Income, and no path that crosses modules.
- No difficulty levels, entry assessments or adaptation to prior knowledge.
- No mastery model: progress is stored only in the learner's browser, and the roadmap defers mastery tracking to a later stage.
- No spaced review or retrieval schedule.
