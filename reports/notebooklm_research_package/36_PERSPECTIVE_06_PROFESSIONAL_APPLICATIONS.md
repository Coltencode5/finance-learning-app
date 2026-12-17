# 36 — Perspective 6: Professional Applications

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

How the same financial knowledge is used from different professional seats. The nine `role` modules each describe one seat; a concept referenced from several role modules is knowledge shared across professions.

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

## 1. The professional seats — DOCUMENTED

| Seat (role module) | Nodes | Zones |
|---|---|---|
| Private Equity | 105 | The PE Ecosystem → Types of Private Equity → Doing Deals → Managing Investments → Fund Management & the GP–LP Relationship |
| Private Credit | 78 | The Private Credit Ecosystem → Types of Private Credit → Originating & Structuring Deals → Portfolio Management, Monitoring, Workouts & Recovery → Fund Management & the LP Relationship |
| Investment Banking | 53 | The Investment Banking Ecosystem → The Product Groups (Types of Investment Banking Work) → Doing Deals: The Valuation Toolkit & Execution Process → Executing & Managing the Transaction → The Franchise, the Business & the Relationship |
| Hedge Funds | 40 | The Hedge Fund Ecosystem → Types of Hedge Fund (Strategy Branches) → The Hedge Fund Process (From Idea to Trade) → Managing the Book & the Live Portfolio → The Firm, Performance & the Investor Relationship |
| Asset Management | 38 | The Asset Management Ecosystem → Types of Asset Management (Strategy Branches) → The Investment Process (from the Long-Only Seat) → Managing the Portfolio (the Ongoing Long-Only Hold) → The Firm & the Client |
| Wealth Management | 35 | The Wealth Management Ecosystem → Types of Wealth Management (Strategy & Service Branches) → The Wealth Management Process (from the Household's Seat) → Managing the Household Over a Life (the Ongoing Relationship) → The Firm & the Client |
| Equity Research | 43 | The Research Ecosystem → Types of Coverage → The Research Process → Maintaining Coverage → The Franchise |
| Venture Capital | 43 | The Venture Ecosystem → Stages & Types → The Investment Process → Portfolio & Value-Add → Exits & the Firm |
| Real Estate | 43 | The Real Estate Ecosystem → Property Sectors, Styles & Vehicles → The Investment Process & Underwriting → Asset Management, Leasing & Development → Exits, REITs & the Public Market |

Role modules share one zone meaning (five-zone template): Z1 ecosystem, Z2 types, Z3 process (the core workflow), Z4 managing (holding-period work), Z5 meta (the firm, economics, relationships, future).

## 2. Concepts used from three or more seats — DERIVED

| Concept | Seats using it (incl. home) | Count |
|---|---|---|
| G29 Leverage | Hedge Funds, Investment Banking, Private Credit, Private Equity, Real Estate, Venture Capital, Wealth Management | 7 |
| G1 IRR (Internal Rate of Return) | Hedge Funds, Investment Banking, Private Credit, Private Equity, Real Estate, Venture Capital | 6 |
| G7 LP (Limited Partner) | Hedge Funds, Private Credit, Private Equity, Real Estate, Venture Capital, Wealth Management | 6 |
| G8 Management fee | Asset Management, Private Credit, Private Equity, Real Estate, Venture Capital, Wealth Management | 6 |
| G9 "2 and 20" | Asset Management, Hedge Funds, Private Credit, Private Equity, Venture Capital, Wealth Management | 6 |
| G24 EBITDA | Asset Management, Hedge Funds, Investment Banking, Private Credit, Private Equity, Real Estate | 6 |
| G28 Due diligence | Hedge Funds, Investment Banking, Private Credit, Private Equity, Real Estate, Venture Capital | 6 |
| G2 MOIC / Multiple of Money | Hedge Funds, Private Credit, Private Equity, Real Estate, Venture Capital | 5 |
| G6 GP (General Partner) | Hedge Funds, Private Credit, Private Equity, Real Estate, Venture Capital | 5 |
| G27 Valuation multiples | Asset Management, Hedge Funds, Investment Banking, Private Equity, Venture Capital | 5 |
| G33 Debt stack / Funding instruments | Investment Banking, Private Credit, Private Equity, Real Estate, Venture Capital | 5 |
| G37 Preferred equity | Investment Banking, Private Credit, Private Equity, Real Estate, Venture Capital | 5 |
| G61 Recovery rate / Loss Given Default (LGD) | Asset Management, Hedge Funds, Investment Banking, Private Credit, Real Estate | 5 |
| G83 Sell-side vs. buy-side | Asset Management, Equity Research, Hedge Funds, Investment Banking, Venture Capital | 5 |
| G87 The valuation toolkit / "the three methodologies" | Asset Management, Equity Research, Hedge Funds, Investment Banking, Real Estate | 5 |
| G88 Comparable companies analysis ("comps") | Asset Management, Equity Research, Hedge Funds, Investment Banking, Real Estate | 5 |
| G90 Discounted Cash Flow (DCF) | Asset Management, Equity Research, Hedge Funds, Investment Banking, Real Estate | 5 |
| G102 The IPO (issuer/process view) | Asset Management, Equity Research, Investment Banking, Venture Capital, Wealth Management | 5 |
| G10 Carried interest ("carry") | Private Credit, Private Equity, Real Estate, Venture Capital | 4 |
| G12 Hurdle rate / Preferred return | Private Credit, Private Equity, Real Estate, Venture Capital | 4 |
| G15 Capital call / Drawdown | Private Credit, Private Equity, Real Estate, Venture Capital | 4 |
| G18 Vintage year | Private Credit, Private Equity, Real Estate, Venture Capital | 4 |
| G19 Blind pool | Private Credit, Private Equity, Real Estate, Venture Capital | 4 |
| G34 Covenant | Investment Banking, Private Credit, Private Equity, Real Estate | 4 |
| G52 Exit | Hedge Funds, Private Equity, Real Estate, Venture Capital | 4 |
| G62 Default rate / Probability of Default (PD) | Asset Management, Hedge Funds, Investment Banking, Private Credit | 4 |
| G69 Floating rate / Reference rate (SOFR) | Asset Management, Investment Banking, Private Credit, Real Estate | 4 |
| G78 Security & collateral / Lien priority | Hedge Funds, Investment Banking, Private Credit, Real Estate | 4 |
| G81 Workout / Out-of-court restructuring | Hedge Funds, Investment Banking, Private Credit, Real Estate | 4 |
| G93 Terminal value | Asset Management, Equity Research, Investment Banking, Real Estate | 4 |
| G94 Valuation football field | Equity Research, Hedge Funds, Investment Banking, Real Estate | 4 |
| G115 The Fundamental Law of Active Management | Asset Management, Equity Research, Hedge Funds, Venture Capital | 4 |
| G121 The investment thesis / variant perception | Asset Management, Equity Research, Hedge Funds, Venture Capital | 4 |
| G124 Second-level thinking | Asset Management, Equity Research, Hedge Funds, Wealth Management | 4 |
| G127 Market cycles & the pendulum | Asset Management, Hedge Funds, Real Estate, Wealth Management | 4 |
| G156 Manager selection (the allocator's manager due diligence) | Asset Management, Real Estate, Venture Capital, Wealth Management | 4 |
| G3 DPI / RVPI / TVPI | Private Equity, Real Estate, Venture Capital | 3 |
| G4 J-curve | Private Credit, Private Equity, Venture Capital | 3 |
| G11 Distribution waterfall | Private Equity, Real Estate, Venture Capital | 3 |
| G13 Catch-up | Private Equity, Real Estate, Venture Capital | 3 |
| G14 Clawback | Private Equity, Real Estate, Venture Capital | 3 |
| G16 Committed / Contributed / Invested capital | Private Credit, Private Equity, Venture Capital | 3 |
| G20 LPA (Limited Partnership Agreement) | Private Credit, Private Equity, Venture Capital | 3 |
| G25 Enterprise Value (EV) | Investment Banking, Private Credit, Private Equity | 3 |
| G35 SPV (Special Purpose Vehicle) | Investment Banking, Private Equity, Real Estate | 3 |
| G36 SPA (Sale & Purchase Agreement) | Investment Banking, Private Equity, Real Estate | 3 |
| G40 Cap table | Private Credit, Private Equity, Venture Capital | 3 |
| G42 Dilution | Investment Banking, Private Equity, Venture Capital | 3 |
| G53 IPO (as exit) | Investment Banking, Private Equity, Venture Capital | 3 |
| G56 Co-investment | Asset Management, Private Equity, Wealth Management | 3 |
| G57 Secondaries | Asset Management, Private Equity, Wealth Management | 3 |
| G58 Yield | Asset Management, Private Credit, Real Estate | 3 |
| G70 Spread / Credit margin | Investment Banking, Private Credit, Real Estate | 3 |
| G72 Call protection / Prepayment economics | Investment Banking, Private Credit, Real Estate | 3 |
| G79 Intercreditor agreement | Hedge Funds, Investment Banking, Private Credit | 3 |
| G89 Precedent transactions analysis ("deal comps") | Equity Research, Hedge Funds, Investment Banking | 3 |
| G91 WACC (Weighted Average Cost of Capital) | Equity Research, Hedge Funds, Investment Banking | 3 |
| G95 Equity Value ↔ Enterprise Value bridge | Equity Research, Hedge Funds, Investment Banking | 3 |
| G106 Alpha | Asset Management, Equity Research, Hedge Funds | 3 |
| G111 Sharpe ratio | Asset Management, Hedge Funds, Wealth Management | 3 |
| G112 Information ratio (IR) | Asset Management, Equity Research, Hedge Funds | 3 |
| G116 Drawdown & volatility | Asset Management, Hedge Funds, Wealth Management | 3 |
| G125 Market efficiency (and its limits) | Asset Management, Equity Research, Hedge Funds | 3 |
| G136 The edge / informational advantage | Asset Management, Equity Research, Hedge Funds | 3 |
| G143 Asset allocation (strategic vs. tactical) | Asset Management, Real Estate, Wealth Management | 3 |
| G144 The policy portfolio | Asset Management, Real Estate, Wealth Management | 3 |
| G146 Diversification | Asset Management, Real Estate, Wealth Management | 3 |
| G152 The mutual fund (open-end) | Asset Management, Real Estate, Wealth Management | 3 |
| G154 The endowment model | Asset Management, Real Estate, Wealth Management | 3 |

## 3. The same concept from different seats — DOCUMENTED quotes

For the 25 most widely shared concepts, how each seat's node describes its use (the author's link note):

### `G29` Leverage

- **Hedge Funds** · `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure — “★ G29 Leverage (the PE/IB node, here as return amplifier)”
- **Hedge Funds** · `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “★ G29 Leverage (enabled by margin)”
- **Hedge Funds** · `hedge-funds.z2.3` Pairs Trades & Relative Value — “★ G29 Leverage (the amplifier and the danger)”
- **Hedge Funds** · `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes — “★ G29 Leverage”
- **Hedge Funds** · `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model — “★ G29 Leverage (central financing)”
- **Hedge Funds** · `hedge-funds.z3.4` Position Sizing & Portfolio Construction — “★ G29 Leverage”
- **Hedge Funds** · `hedge-funds.z3.5` Risk Management — “★ G29 Leverage (the chief danger)”
- **Hedge Funds** · `hedge-funds.z4.1` Ongoing Risk & Exposure Management — “★ G29 Leverage”
- **Hedge Funds** · `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “★ G29 Leverage”
- **Hedge Funds** · `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught — “★ G29 Leverage”
- **Investment Banking** · `investment-banking.z2.11` Leveraged Finance Defined — “★ G29 leverage.”
- **Investment Banking** · `investment-banking.z3.7` WACC & Terminal Value — “★ G29 leverage (capital-structure weights)”
- **Private Credit** · `private-credit.z1.1` What Is Private Credit? — “★ G29 Leverage”
- **Private Credit** · `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage — “★ G29 Leverage”
- **Private Credit** · `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “★ G29 Leverage.”
- **Private Credit** · `private-credit.z2.1` The Private Credit Strategy Spectrum — “★ G29 Leverage”
- **Private Credit** · `private-credit.z2.5` Mezzanine Debt — “★ G29 Leverage. ## Branch 2C — Distressed & Special Situations *(Moyer spine)*”
- **Private Credit** · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G29 Leverage (*shared node — the credit-metric lens*)”
- **Private Credit** · `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “★ G29 Leverage.”
- **Private Credit** · `private-credit.z3.6` Structuring the Facility — “★ G29 Leverage”
- **Private Credit** · `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “★ G29 Leverage”
- **Private Credit** · `private-credit.z3.14` Loan-to-Value & Asset Coverage in Structuring — “★ G29 Leverage (the cash-flow alternative).”
- **Private Credit** · `private-credit.z5.3` Fund-Level Leverage & Financing Lines — “★ G29 Leverage”
- **Private Credit** · `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “★ G29 Leverage”
- **Private Equity** · `private-equity.z1.1` What Is Private Equity? — “G29 Leverage”
- **Private Equity** · `private-equity.z2.1` The PE Strategy Spectrum — “★ G29 Leverage”
- **Private Equity** · `private-equity.z2.20` Buyouts Defined — “★ G29 Leverage”
- **Private Equity** · `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “★ G29 Leverage”
- **Private Equity** · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G29 Leverage”
- **Private Equity** · `private-equity.z3.10` DCF & Cost of Capital — “★ G29 Leverage. **GAP: full modeling mechanics.**”
- **Private Equity** · `private-equity.z3.11` LBO Analysis / Ability-to-Pay — “★ G29 Leverage”
- **Private Equity** · `private-equity.z3.12` Deal Pricing Dynamics — “★ G29 Leverage”
- **Private Equity** · `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack — “★ G29 Leverage”
- **Private Equity** · `private-equity.z3.18` Buyout Debt Documentation & Covenants — “★ G29 Leverage”
- **Private Equity** · `private-equity.z4.17` Dividend Recapitalization — “★ G29 Leverage”
- **Private Equity** · `private-equity.z5.21` PE Risk Management — “★ G29 Leverage.”
- **Real Estate** · `real-estate.z1.4` The Four Return Drivers: Income, Appreciation, Leverage & Tax — “★G29 (leverage)”
- **Real Estate** · `real-estate.z2.4` The Risk-Return Styles — “★G29 (leverage — the defining axis across styles)”
- **Real Estate** · `real-estate.z3.6` The Capital Stack — “★G29 (leverage — the aggregate effect of the stack)”
- **Real Estate** · `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited) — “★G29 (leverage)”
- **Real Estate** · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G29 (leverage — the amplifier)”
- **Venture Capital** · `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “★G29”
- **Wealth Management** · `wealth-management.z2.7` Private Banking — “★ G29 leverage (securities-backed lending is household leverage)”

### `G1` IRR (Internal Rate of Return)

- **Hedge Funds** · `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)”
- **Hedge Funds** · `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution — “★ G1 IRR (the cross-module performance cousin).”
- **Investment Banking** · `investment-banking.z3.8` Supplemental Valuation Methods — “★ G1 IRR”
- **Private Credit** · `private-credit.z2.14` NAV Lending & Fund Finance — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)”
- **Private Credit** · `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)”
- **Private Credit** · `private-credit.z5.6` Yield & Income Metrics — “★ G1 IRR (the cousin metric).”
- **Private Credit** · `private-credit.z5.8` Benchmarking & Index Comparisons — “★ G1 IRR”
- **Private Equity** · `private-equity.z1.8` Vintage Year — “★ G1 IRR”
- **Private Equity** · `private-equity.z1.19` PE Returns — IRR & MOIC (intro) — “★ G1 IRR”
- **Private Equity** · `private-equity.z2.2` Venture Capital Defined — “★ G1 IRR”
- **Private Equity** · `private-equity.z2.15` VC Economics & the Power Law — “★ G1 IRR”
- **Private Equity** · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G1 IRR/★ G2 MOIC.”
- **Private Equity** · `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “★ G1 IRR”
- **Private Equity** · `private-equity.z5.12` MOIC / Multiple of Money — “★ G1 IRR”
- **Private Equity** · `private-equity.z5.14` PME (Public Market Equivalent) — “★ G1 IRR”
- **Real Estate** · `real-estate.z1.4` The Four Return Drivers: Income, Appreciation, Leverage & Tax — “★G1 (levered IRR)”
- **Real Estate** · `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens) — “★G1 (IRR)”
- **Real Estate** · `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited) — “★G1 (IRR)”
- **Real Estate** · `real-estate.z5.4` Fund Returns & Benchmarking (inherited) — “★G1”
- **Venture Capital** · `venture-capital.z1.7` The J-Curve in Venture (inherited) — “★G1/G2/G3 (return metrics)”
- **Venture Capital** · `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “★G1”
- **Venture Capital** · `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “★G1/G2 (at this stage, impossible to compute — noted at depth layer).”
- **Venture Capital** · `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “★G1/G2/G3”

### `G7` LP (Limited Partner)

- **Hedge Funds** · `hedge-funds.z1.4` Fund Structure & Key Players — “★ G6 GP / ★ G7 LP (the PE nodes, reused)”
- **Private Credit** · `private-credit.z1.1` What Is Private Credit? — “★ G6 GP / ★ G7 LP”
- **Private Credit** · `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation — “★ G7 LP (the yield-seeking capital).”
- **Private Credit** · `private-credit.z1.4` The Lender Ecosystem & Capital Sources — “★ G7 LP”
- **Private Credit** · `private-credit.z1.9` Business Development Companies (BDCs) — “★ G7 LP / retail access.”
- **Private Credit** · `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7) — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”
- **Private Credit** · `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6) — “★ G7 LP (shared)”
- **Private Equity** · `private-equity.z1.2` The PE Fund — “★ G7 LP”
- **Private Equity** · `private-equity.z1.3` Fund Structure & Key Players — “★ G7 LP”
- **Private Equity** · `private-equity.z1.20` The GP–LP Relationship (foundations) — “★ G7 LP”
- **Private Equity** · `private-equity.z5.6` LP Allocation to PE — “★ G7 LP (Z1)”
- **Real Estate** · `real-estate.z1.3` The Players — “★G7 LP”
- **Real Estate** · `real-estate.z2.7` The Sponsor & the JV — “★G6/★G7 (GP/LP — the same roles at deal level)”
- **Venture Capital** · `venture-capital.z1.1` What Is Venture Capital? — “★G7 LP”
- **Venture Capital** · `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup — “★G7”
- **Venture Capital** · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G7”
- **Wealth Management** · `wealth-management.z1.10` Where Wealth Management Sits Among the Modules — “★ G7 LP (the individual as ultimate LP)”
- **Wealth Management** · `wealth-management.z2.6` Generational Wealth Transfer & Philanthropy — “★ G7 LP (the family entity as an investor across generations)”

### `G8` Management fee

- **Asset Management** · `asset-management.z1.6` How Asset Managers Make Money: AUM-Based Fees & Scale — “★ G8 management fee (the PE/HF node, here as the *whole* fee not a base on top of carry)”
- **Private Credit** · `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- **Private Equity** · `private-equity.z1.6` Committed, Contributed & Invested Capital — “★ G8 Management fee”
- **Private Equity** · `private-equity.z1.10` Fund Economics: "2 and 20" — “★ G8 Management fee”
- **Private Equity** · `private-equity.z1.12` Other Fees & Fee Offsets — “★ G8 Management fee”
- **Private Equity** · `private-equity.z1.18` The J-curve — “★ G8 Management fee”
- **Real Estate** · `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens) — “★G8 (management fee)”
- **Venture Capital** · `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “★G8”
- **Wealth Management** · `wealth-management.z1.8` How Advisors Get Paid: Fee Models — “★ G8 management fee (the *product* fee layered under the advice fee — the "fee on a fee" problem)”

### `G9` "2 and 20"

- **Asset Management** · `asset-management.z1.2` The Buy-Side's Two Halves: Asset Management vs. Hedge Funds — “★ G9 "2 and 20"”
- **Asset Management** · `asset-management.z1.6` How Asset Managers Make Money: AUM-Based Fees & Scale — “★ G9 "2 and 20" (the contrast)”
- **Asset Management** · `asset-management.z5.1` The Asset Manager as a Business — “★ G9 "2 and 20" (the contrast model)”
- **Hedge Funds** · `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure — “★ G9 "2 and 20" (here with the incentive-fee origin)”
- **Hedge Funds** · `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “★ G9 "2 and 20" (the shared PE node)”
- **Hedge Funds** · `hedge-funds.z5.5` The Fee Debate & Alignment — “★ G9 "2 and 20"”
- **Private Credit** · `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- **Private Equity** · `private-equity.z1.11` Management Fees — “★ G9 "2 and 20"”
- **Private Equity** · `private-equity.z1.13` Carried Interest — “★ G9 "2 and 20".”
- **Private Equity** · `private-equity.z5.17` Co-investment — “★ G9 Fund economics (fee reduction)”
- **Private Equity** · `private-equity.z5.18` LP Direct Investment ("Going Direct") — “★ G9 Fund economics”
- **Venture Capital** · `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “★G9”
- **Wealth Management** · `wealth-management.z1.4` Client Segments & Channels — “★ G9 "2 and 20" (the alternatives UHNW clients reach)”
- **Wealth Management** · `wealth-management.z1.10` Where Wealth Management Sits Among the Modules — “★ G9 "2 and 20" (alternatives in the wealth channel)”
- **Wealth Management** · `wealth-management.z2.7` Private Banking — “★ G9 "2 and 20" (the alternatives private banks distribute)”
- **Wealth Management** · `wealth-management.z2.8` The Family Office — “★ G9 "2 and 20" (the alternatives it accesses)”
- **Wealth Management** · `wealth-management.z3.3` Product & Manager Selection (for a Household) — “★ G9 "2 and 20" (alternatives for the wealthy)”
- **Wealth Management** · `wealth-management.z5.3` Distribution & Reaching Households — “★ G9 "2 and 20" (alternatives reaching the wealth channel)”
- **Wealth Management** · `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat — “★ G9 "2 and 20"”
- **Wealth Management** · `wealth-management.z5.5` Where Wealth Management Is Heading — “★ G9 "2 and 20" (alternatives democratizing)”

### `G24` EBITDA

- **Asset Management** · `asset-management.z2.7` Quality Investing — “★ G24 EBITDA / return-on-capital metrics”
- **Hedge Funds** · `hedge-funds.z3.1` Idea Generation & Sourcing — “★ G24 EBITDA / ★ G27 Multiples (screening primitives).”
- **Investment Banking** · `investment-banking.z3.3` Comparable Companies Analysis — “★ G24 EBITDA”
- **Investment Banking** · `investment-banking.z3.6` Unlevered Free Cash Flow — “★ G24 EBITDA”
- **Private Credit** · `private-credit.z1.5` The Middle Market — “★ G24 EBITDA (the unit of measure)”
- **Private Credit** · `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “★ G24 EBITDA”
- **Private Credit** · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G24 EBITDA”
- **Private Credit** · `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “★ G24 EBITDA (*shared node — the add-back controversy is the credit nuance*)”
- **Private Equity** · `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “★ G24 EBITDA”
- **Private Equity** · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G24 EBITDA”
- **Private Equity** · `private-equity.z3.4` Due Diligence — “★ G24 EBITDA (adjustments)”
- **Private Equity** · `private-equity.z3.8` Valuation Multiples — “★ G24 EBITDA”
- **Real Estate** · `real-estate.z3.2` Net Operating Income (NOI) — “★G24 EBITDA (the disambiguation — different metric, different purpose)”

### `G28` Due diligence

- **Hedge Funds** · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G28 Due diligence”
- **Investment Banking** · `investment-banking.z3.11` Due Diligence & the Data Room — “★ G28 due diligence (shared)”
- **Private Credit** · `private-credit.z3.1` The Credit Origination Funnel & Value Chain — “★ G28 Due diligence”
- **Private Credit** · `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “★ G28 Due diligence (*shared node — credit-underwriting nuance added here*)”
- **Private Equity** · `private-equity.z3.1` The PE Deal Funnel & Value Chain — “★ G28 Due diligence”
- **Private Equity** · `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “★ G28 Due diligence”
- **Private Equity** · `private-equity.z3.3` The Auction Process — “★ G28 Due diligence”
- **Private Equity** · `private-equity.z3.5` Due Diligence Areas — “★ G28 Due diligence”
- **Private Equity** · `private-equity.z3.16` PE Transaction Documentation — “★ G28 Due diligence”
- **Private Equity** · `private-equity.z3.17` Sale & Purchase Agreement (SPA) — “★ G28 Due diligence”
- **Private Equity** · `private-equity.z4.10` Responsible Investment & ESG — “★ G28 Due diligence (ESG DD)”
- **Private Equity** · `private-equity.z4.12` Exit Preparation / Exit Shaping — “★ G28 Due diligence (vendor DD)”
- **Real Estate** · `real-estate.z3.9` Real Estate Due Diligence (inherited) — “★G28 (due diligence — the inherited global framework)”
- **Venture Capital** · `venture-capital.z3.5` Venture Due Diligence (inherited) — “★G28 (the global, contributed by PE)”

### `G2` MOIC / Multiple of Money

- **Hedge Funds** · `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)”
- **Private Credit** · `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)”
- **Private Equity** · `private-equity.z1.19` PE Returns — IRR & MOIC (intro) — “★ G2 MOIC”
- **Private Equity** · `private-equity.z2.2` Venture Capital Defined — “★ G2 MOIC”
- **Private Equity** · `private-equity.z2.15` VC Economics & the Power Law — “★ G2 MOIC”
- **Private Equity** · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G1 IRR/★ G2 MOIC.”
- **Private Equity** · `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “★ G2 MOIC”
- **Private Equity** · `private-equity.z5.11` IRR — “★ G2 MOIC”
- **Private Equity** · `private-equity.z5.13` DPI, RVPI & TVPI — “★ G2 MOIC”
- **Real Estate** · `real-estate.z1.4` The Four Return Drivers: Income, Appreciation, Leverage & Tax — “★G2 (equity multiple)”
- **Real Estate** · `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens) — “★G2 (equity multiple)”
- **Real Estate** · `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited) — “★G2 (equity multiple/MOIC)”
- **Real Estate** · `real-estate.z5.4` Fund Returns & Benchmarking (inherited) — “★G2”
- **Venture Capital** · `venture-capital.z1.7` The J-Curve in Venture (inherited) — “★G1/G2/G3 (return metrics)”
- **Venture Capital** · `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “★G2”
- **Venture Capital** · `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “★G1/G2 (at this stage, impossible to compute — noted at depth layer).”
- **Venture Capital** · `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “★G1/G2/G3”

### `G6` GP (General Partner)

- **Hedge Funds** · `hedge-funds.z1.4` Fund Structure & Key Players — “★ G6 GP / ★ G7 LP (the PE nodes, reused)”
- **Private Credit** · `private-credit.z1.1` What Is Private Credit? — “★ G6 GP / ★ G7 LP”
- **Private Credit** · `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7) — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”
- **Private Equity** · `private-equity.z1.2` The PE Fund — “★ G6 GP”
- **Private Equity** · `private-equity.z1.3` Fund Structure & Key Players — “★ G6 GP”
- **Private Equity** · `private-equity.z1.9` Blind Pool — “★ G6 GP”
- **Private Equity** · `private-equity.z1.20` The GP–LP Relationship (foundations) — “★ G6 GP”
- **Private Equity** · `private-equity.z5.20` Listed Private Equity — “★ G6 GP”
- **Real Estate** · `real-estate.z2.7` The Sponsor & the JV — “★G6/★G7 (GP/LP — the same roles at deal level)”
- **Venture Capital** · `venture-capital.z1.1` What Is Venture Capital? — “★G6 GP”
- **Venture Capital** · `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup — “★G6”
- **Venture Capital** · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G6”

### `G27` Valuation multiples

- **Asset Management** · `asset-management.z2.6` Growth Investing — “★ G27 valuation multiples”
- **Hedge Funds** · `hedge-funds.z3.1` Idea Generation & Sourcing — “★ G24 EBITDA / ★ G27 Multiples (screening primitives).”
- **Investment Banking** · `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “★ G27 multiples”
- **Investment Banking** · `investment-banking.z3.3` Comparable Companies Analysis — “★ G27 multiples”
- **Private Equity** · `private-equity.z2.18` The Growth Equity Investment Process — “★ G27 Valuation multiples”
- **Private Equity** · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G27 Valuation multiples”
- **Private Equity** · `private-equity.z3.6` The Valuation Toolkit — “★ G27 Multiples.”
- **Private Equity** · `private-equity.z3.7` Enterprise Value vs Equity Value — “★ G27 Multiples”
- **Private Equity** · `private-equity.z4.9` Buy-and-Build / Add-on Acquisitions — “★ G27 Multiples”
- **Venture Capital** · `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business — “★G27 (valuation multiples, now relevant).”
- **Venture Capital** · `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “★G27 (valuation multiples).”

### `G33` Debt stack / Funding instruments

- **Investment Banking** · `investment-banking.z2.11` Leveraged Finance Defined — “★ G33 debt stack”
- **Investment Banking** · `investment-banking.z2.12` The Leveraged Debt Toolkit — “★ G33 debt stack”
- **Investment Banking** · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G33 debt stack.”
- **Investment Banking** · `investment-banking.z4.3` Managing the Financing — “★ G33 debt stack.”
- **Private Credit** · `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “★ G33 Debt stack (the PE-map node it deepens from the lender's side)”
- **Private Credit** · `private-credit.z2.4` Second Lien Loans — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z2.5` Mezzanine Debt — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z2.8` The Fulcrum Security — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z2.16` Structured Credit & CLOs (as a strategy) — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z3.6` Structuring the Facility — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z3.12` Security, Collateral & Lien Priority — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z3.16` The Intercreditor Agreement — “★ G33 Debt stack”
- **Private Credit** · `private-credit.z4.8` Recovery Analysis & Loss Given Default — “★ G33 Debt stack”
- **Private Equity** · `private-equity.z2.26` Distressed Private Equity — “★ G33 Debt stack”
- **Private Equity** · `private-equity.z3.15` Investment Structures & SPVs — “★ G33 Debt stack”
- **Private Equity** · `private-equity.z3.18` Buyout Debt Documentation & Covenants — “★ G33 Debt stack”
- **Private Equity** · `private-equity.z4.17` Dividend Recapitalization — “★ G33 Debt stack (Z3)”
- **Real Estate** · `real-estate.z3.6` The Capital Stack — “★G33 (debt stack)”
- **Venture Capital** · `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “★G33”

### `G37` Preferred equity

- **Investment Banking** · `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products — “★ G37 preferred equity”
- **Private Credit** · `private-credit.z2.15` Opportunistic & Capital-Solutions Credit — “★ G37 Preferred equity (shared)”
- **Private Equity** · `private-equity.z2.7` VC Term Sheet — Economic Terms ★ GLOBAL (part of G46) — “★ G37 Preferred equity”
- **Private Equity** · `private-equity.z2.9` Liquidation Preference — “★ G37 Preferred equity”
- **Real Estate** · `real-estate.z3.6` The Capital Stack — “★G37 (preferred equity)”
- **Venture Capital** · `venture-capital.z2.1` The Funding Stages & the Round — “★G37”
- **Venture Capital** · `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) — “★G37”

### `G61` Recovery rate / Loss Given Default (LGD)

- **Asset Management** · `asset-management.z2.8` Active Fixed Income — “★ G61 recovery/LGD”
- **Hedge Funds** · `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- **Investment Banking** · `investment-banking.z2.14` Restructuring Advisory Defined — “★ G61 recovery/LGD (where the value lands)”
- **Investment Banking** · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G61 recovery/LGD”
- **Private Credit** · `private-credit.z1.15` Risk & Return Positioning of Private Credit — “★ G61 Recovery”
- **Private Credit** · `private-credit.z2.6` Distressed Debt & Special Situations — “★ G61 Recovery”
- **Private Credit** · `private-credit.z2.7` Loan-to-Own / Distressed-for-Control — “★ G61 Recovery.”
- **Private Credit** · `private-credit.z2.8` The Fulcrum Security — “★ G61 Recovery / LGD”
- **Private Credit** · `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “★ G61 Recovery”
- **Private Credit** · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G61 Recovery.”
- **Private Credit** · `private-credit.z3.17` Internal Credit Rating & Risk Assessment — “★ G61 Recovery/LGD”
- **Private Credit** · `private-credit.z4.4` Default & Events of Default — “★ G61 Recovery.”
- **Private Credit** · `private-credit.z4.5` Workouts & Out-of-Court Restructuring — “★ G61 Recovery”
- **Private Credit** · `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “★ G61 Recovery”
- **Private Credit** · `private-credit.z4.9` Default Rates & Probability of Default — “★ G61 Recovery”
- **Private Credit** · `private-credit.z4.10` Credit Loss Rates & Loss Experience — “★ G61 Recovery”
- **Private Credit** · `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8) — “★ G61 Recovery”
- **Real Estate** · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G61 (recovery/LGD from the lender's view)”

### `G83` Sell-side vs. buy-side

- **Asset Management** · `asset-management.z1.1` What Is Asset Management? — “IB Z1.3 (★ G83 the sell-side that serves it)”
- **Asset Management** · `asset-management.z1.9` Where Asset Management Sits on the Buy-Side — “★ G83 sell-side/buy-side”
- **Equity Research** · `equity-research.z1.7` How Research Is Paid For — “Z1.8 (★G198 — commissions flow through the trading desk) · Z5.2 (the economics in depth) · Z5.4 (★G199 — unbundling as a conflict remedy) · Z2.6 (★G195 — independents as beneficiaries) · ★G83 sell-side/buy-side *(the payment crosses this divide)* · AM Z5.x *(the manager's cost base that research budgets sit in)*.”
- **Equity Research** · `equity-research.z1.9` The Regulatory & Conflict Frame — “Z3.3 (★G190 vs. MNPI) · Z5.4 (★G199) · Z5.5 (★G200) · IB Z1.10 *(the information wall)* · IB Z2.8 *(the IPO quiet period)* · ★G83 *(the conflict lives at the sell-side/banking seam)*.”
- **Equity Research** · `equity-research.z2.4` Branch — Sell-Side Research — “Z1.3 (★G83) · Z3.x *(the full process, written sell-side)* · Z3.11 (the buy-rating bias) · Z5.1 (★G196 — the franchise this builds) · Z5.4 (★G199 — the conflict) · IB Z1.2 *(sell-side origin)* · ★G197 *(how it's paid)*.”
- **Equity Research** · `equity-research.z2.5` Branch — Buy-Side Research — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- **Equity Research** · `equity-research.z2.6` Branch — Independent & Alternative Research — “Z1.3 (★G83) · Z3.3 (★G190 — alt-data as industrialized channel checks) · Z5.2 (★G197 — independents as unbundling beneficiaries) · Z5.7 (the AI/alt-data future) · HF Z3.x *(quant and data-driven hedge funds as the core buyers of alt-data)* · ★G125 market efficiency *(AM — alt-data compresses the inefficiency the edge feeds on)*.”
- **Hedge Funds** · `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “★ G83 Sell-side/buy-side (the prime is the sell-side serving the buy-side)”
- **Hedge Funds** · `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit — “★ G83 Sell-side/buy-side”
- **Investment Banking** · `investment-banking.z1.1` What Is Investment Banking? — “Z1.3 (★ G83 sell-side/buy-side)”
- **Investment Banking** · `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit — “★ G83 sell-side/buy-side.”
- **Venture Capital** · `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “★G83 (sell-side vs. buy-side)”

### `G87` The valuation toolkit / "the three methodologies"

- **Asset Management** · `asset-management.z2.5` Value Investing — “★ G87 valuation toolkit”
- **Asset Management** · `asset-management.z3.3` Security Selection — The Active Thesis — “★ G87 valuation toolkit”
- **Equity Research** · `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map — “*(this is the hub node — it links outward to)* AM Z2.4 · HF Z3.1 · IB Z2.8 · IB Z3.x *(the toolkit's home)* · ★G87–G95 *(the inherited methods)* · ★G112”
- **Equity Research** · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- **Hedge Funds** · `hedge-funds.z2.2` Long/Short Equity Defined — “★ G87 The valuation toolkit (used to find the longs and shorts).”
- **Hedge Funds** · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G87 The valuation toolkit”
- **Investment Banking** · `investment-banking.z1.1` What Is Investment Banking? — “★ G87 valuation toolkit”
- **Investment Banking** · `investment-banking.z1.8` The Pitch and the Mandate — “★ G87 valuation toolkit”
- **Investment Banking** · `investment-banking.z1.9` The Deal Team & the Analyst's Role — “★ G87 valuation toolkit.”
- **Investment Banking** · `investment-banking.z1.12` How IB Connects to PE and Private Credit — “★ G87 valuation toolkit.”
- **Investment Banking** · `investment-banking.z2.1` The Investment Banking Product Spectrum — “★ G87 valuation toolkit”
- **Investment Banking** · `investment-banking.z2.2` M&A Advisory Defined — “★ G87 valuation toolkit”
- **Investment Banking** · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G87 valuation toolkit”
- **Investment Banking** · `investment-banking.z3.10` The Pitch & Winning the Mandate — “★ G87 valuation toolkit.”
- **Real Estate** · `real-estate.z3.4` The Three Appraisal Approaches — “★G87 (IB's three methodologies — the structural parallel)”

### `G88` Comparable companies analysis ("comps")

- **Asset Management** · `asset-management.z2.4` Active Equity & the Style Box — “★ G88 comps (the relative-value tool)”
- **Asset Management** · `asset-management.z2.5` Value Investing — “★ G88 comps”
- **Equity Research** · `equity-research.z2.2` Building the Coverage Universe — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- **Equity Research** · `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ — “sector-financials.z1.1 (GICS financials sector lens — the M8 deferral landed M9) · Z3.2 (★G191 — the home of the critical-factors concept) · Z3.3 (★G190 — checking the sector-specific metrics) · Z3.7 (valuation method follows sector) · Z3.8 (sector-appropriate multiples, ★G88) · AM Z2.5–2.7 *(the value/growth/quality lenses that sectors cluster into)* · ★G149 style *(AM — sectors as style exposures)*. · sector-information-technology.z1.1 (GICS IT sector lens — landed M10) · sector-energy.z1.1 (GICS energy sector lens — landed M11) · sector-consumer-discretionary.z1.1 (GICS consumer discretionary sector lens — landed M12)”
- **Equity Research** · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- **Equity Research** · `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- **Equity Research** · `equity-research.z3.10` The Price Target — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- **Hedge Funds** · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G88 Comps”
- **Investment Banking** · `investment-banking.z3.2` The Three Methodologies (overview) — “★ G88 comps”
- **Real Estate** · `real-estate.z3.4` The Three Appraisal Approaches — “★G88 (comps → sales comparison)”

### `G90` Discounted Cash Flow (DCF)

- **Asset Management** · `asset-management.z2.5` Value Investing — “★ G90 DCF”
- **Asset Management** · `asset-management.z2.6` Growth Investing — “★ G90 DCF”
- **Asset Management** · `asset-management.z3.3` Security Selection — The Active Thesis — “★ G90 DCF”
- **Equity Research** · `equity-research.z3.4` Building the Earnings Model — “Z3.2 (★G191 — the drivers) · Z3.5 (testing the model's accounting quality) · Z3.6 (★G184 — the model's output *is* the estimate) · Z3.7 (the model feeds the DCF, ★G90/G92) · ★G92 unlevered free cash flow *(IB Z3.4)* · PE Z3.x *(the LBO model — same engine)* · IB Z3.2 *(the deal model)* · Penman *(the financial-statement structure the model projects)*.”
- **Equity Research** · `equity-research.z3.5` Quality of Earnings & Forensic Analysis — “Z3.4 (★G183 — auditing the model's base) · Z3.6 (★G184 — quality-adjusted estimates) · Z3.11 (★G186 — earnings-quality red flags drive the rare sell) · Z4.3 (★G193 — quality determines whether a "beat" is real) · ★G90 DCF *(IB — cash flows, not earnings, drive intrinsic value)* · Penman *(the residual-earnings and accrual-quality spine)* · Koller *(conservation of value)* · HF Z3.x *(short-sellers as earnings-quality specialists)*.”
- **Equity Research** · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- **Equity Research** · `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- **Equity Research** · `equity-research.z3.10` The Price Target — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- **Hedge Funds** · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G90 DCF”
- **Investment Banking** · `investment-banking.z3.2` The Three Methodologies (overview) — “★ G90 DCF”
- **Real Estate** · `real-estate.z3.3` The Cap Rate & Direct Capitalization — “★G90 (DCF — the multi-year alternative)”
- **Real Estate** · `real-estate.z3.4` The Three Appraisal Approaches — “★G90 (DCF → income approach using multi-year projections)”
- **Real Estate** · `real-estate.z3.5` The Pro Forma & the Reversion — “★G90 (DCF mechanics — the pro forma is a property DCF)”

### `G102` The IPO (issuer/process view)

- **Asset Management** · `asset-management.z1.9` Where Asset Management Sits on the Buy-Side — “★ G102 the IPO process (the demand side)”
- **Equity Research** · `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map — “★G113 *(the skill metrics)* · ★G102 the IPO *(where research and banking meet)*.”
- **Investment Banking** · `investment-banking.z2.7` Equity Capital Markets Defined — “★ G102 IPO process”
- **Venture Capital** · `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map — “★G102 (the bank's IPO)”
- **Venture Capital** · `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business — “★G102”
- **Venture Capital** · `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “★G102 (the IPO the crossover investor is betting on)”
- **Venture Capital** · `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries — “★G102”
- **Wealth Management** · `wealth-management.z1.4` Client Segments & Channels — “★ G102 the IPO process (the liquidity event that creates clients)”
- **Wealth Management** · `wealth-management.z1.10` Where Wealth Management Sits Among the Modules — “★ G102 the IPO process (the client-creating event)”
- **Wealth Management** · `wealth-management.z3.4` Tax-Aware Implementation — “★ G102 the IPO process (the source of concentrated low-basis stock)”
- **Wealth Management** · `wealth-management.z4.4` Life Events & Estate Maintenance — “★ G102 the IPO process (a liquidity-event trigger)”

### `G10` Carried interest ("carry")

- **Private Credit** · `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- **Private Equity** · `private-equity.z1.10` Fund Economics: "2 and 20" — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z1.14` Distribution Waterfall — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z1.15` Hurdle Rate / Preferred Return — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z1.16` Catch-up Mechanism — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z1.17` Clawback — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z4.3` Alignment of Interest — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z5.2` The Limited Partnership Agreement (LPA) — “★ G10 Carried interest”
- **Private Equity** · `private-equity.z5.3` The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11 — “★ G10 Carried interest”
- **Real Estate** · `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens) — “★G10 (carry/promote)”
- **Real Estate** · `real-estate.z2.7` The Sponsor & the JV — “★G10 (promote)”
- **Venture Capital** · `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “★G10”

### `G12` Hurdle rate / Preferred return

- **Private Credit** · `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “★ G12 Hurdle”
- **Private Equity** · `private-equity.z1.10` Fund Economics: "2 and 20" — “★ G12 Hurdle rate.”
- **Private Equity** · `private-equity.z1.13` Carried Interest — “★ G12 Hurdle rate”
- **Private Equity** · `private-equity.z1.14` Distribution Waterfall — “★ G12 Hurdle”
- **Private Equity** · `private-equity.z1.16` Catch-up Mechanism — “★ G12 Hurdle rate”
- **Private Equity** · `private-equity.z5.2` The Limited Partnership Agreement (LPA) — “★ G12 Hurdle”
- **Private Equity** · `private-equity.z5.3` The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11 — “★ G12 Hurdle”
- **Real Estate** · `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens) — “★G12 (hurdle/pref)”
- **Real Estate** · `real-estate.z2.7` The Sponsor & the JV — “★G12 (pref)”
- **Venture Capital** · `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “★G12”

### `G15` Capital call / Drawdown

- **Private Credit** · `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4) — “★ G15 Capital call”
- **Private Credit** · `private-credit.z2.14` NAV Lending & Fund Finance — “★ G15 Capital call (*the commitments it lends against*)”
- **Private Equity** · `private-equity.z1.4` The PE Fund Lifecycle (10+2) — “★ G15 Capital call”
- **Private Equity** · `private-equity.z1.6` Committed, Contributed & Invested Capital — “★ G15 Capital call”
- **Private Equity** · `private-equity.z1.7` Dry Powder — “★ G15 Capital call”
- **Private Equity** · `private-equity.z1.18` The J-curve — “★ G15 Capital call”
- **Private Equity** · `private-equity.z5.19` PE Secondaries — “★ G15 Capital call / ★ G4 J-curve (liquidity)”
- **Real Estate** · `real-estate.z1.5` Real Estate Fund Structures (inherited) — “★G15/16 capital calls and commitments”
- **Venture Capital** · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G15”

### `G18` Vintage year

- **Private Credit** · `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4) — “★ G18 Vintage year”
- **Private Equity** · `private-equity.z1.4` The PE Fund Lifecycle (10+2) — “★ G18 Vintage year”
- **Private Equity** · `private-equity.z1.7` Dry Powder — “★ G18 Vintage year”
- **Private Equity** · `private-equity.z5.4` The Fundraising Process — “★ G18 Vintage year (Z1)”
- **Private Equity** · `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing — “★ G18 Vintage year”
- **Private Equity** · `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “★ G18 Vintage year”
- **Private Equity** · `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “★ G18 Vintage year.”
- **Private Equity** · `private-equity.z5.11` IRR — “★ G18 Vintage year.”
- **Private Equity** · `private-equity.z5.21` PE Risk Management — “★ G18 Vintage year”
- **Real Estate** · `real-estate.z5.4` Fund Returns & Benchmarking (inherited) — “★G18 (vintage benchmarking)”
- **Venture Capital** · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G18”

### `G19` Blind pool

- **Private Credit** · `private-credit.z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20) — “★ G19 Blind pool (shared)”
- **Private Equity** · `private-equity.z1.2` The PE Fund — “★ G19 Blind pool”
- **Private Equity** · `private-equity.z5.1` Fund Formation & Vehicles — “★ G19 Blind pool (Z1)”
- **Private Equity** · `private-equity.z5.4` The Fundraising Process — “★ G19 Blind pool”
- **Private Equity** · `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “★ G19 Blind pool”
- **Real Estate** · `real-estate.z1.5` Real Estate Fund Structures (inherited) — “★G19 blind pool”
- **Real Estate** · `real-estate.z2.6` Open-End vs. Closed-End Real Estate Funds — “★G19 (blind pool — the closed-end version)”
- **Venture Capital** · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G19”

### `G34` Covenant

- **Investment Banking** · `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin — “★ G34 covenant”
- **Private Credit** · `private-credit.z1.6` Why Borrowers Choose Private Credit — “★ G34 Covenant (the strings attached)”
- **Private Credit** · `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “★ G34 Covenant”
- **Private Credit** · `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “★ G34 Covenant”
- **Private Credit** · `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “★ G34 Covenant (*shared node — financial-covenant detail and the cov-lite debate are the credit nuance*)”
- **Private Credit** · `private-credit.z3.15` The Credit / Facility Agreement — “★ G34 Covenant”
- **Private Credit** · `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage — “★ G34 Covenant”
- **Private Credit** · `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance — “★ G34 Covenant”
- **Private Credit** · `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34) — “★ G34 Covenant”
- **Private Credit** · `private-credit.z4.4` Default & Events of Default — “★ G34 Covenant”
- **Private Equity** · `private-equity.z2.26` Distressed Private Equity — “★ G34 Covenant”
- **Private Equity** · `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack — “★ G34 Covenant”
- **Real Estate** · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G34 (covenant — the breach trigger)”

### `G52` Exit

- **Hedge Funds** · `hedge-funds.z3.8` Exit & Trade Management — “★ G52 Exit (the PE node, reused)”
- **Private Equity** · `private-equity.z1.1` What Is Private Equity? — “G52 Exit”
- **Private Equity** · `private-equity.z2.9` Liquidation Preference — “G52 Exit”
- **Private Equity** · `private-equity.z2.19` Minority Shareholder Rights — “G52 Exit. ## Branch 2C — Buyouts”
- **Private Equity** · `private-equity.z3.16` PE Transaction Documentation — “G52 Exit (Z4).”
- **Private Equity** · `private-equity.z4.1` Active Ownership & the Holding Period — “G52 Exit.”
- **Private Equity** · `private-equity.z4.5` Management Compensation & Sweet Equity — “G52 Exit.”
- **Private Equity** · `private-equity.z4.12` Exit Preparation / Exit Shaping — “G52 Exit”
- **Private Equity** · `private-equity.z4.13` Exit Paths — “★ G52 Exit.”
- **Private Equity** · `private-equity.z4.14` IPO as an Exit — “G52 Exit”
- **Private Equity** · `private-equity.z4.17` Dividend Recapitalization — “G52 Exit”
- **Real Estate** · `real-estate.z5.1` The Disposition (Sale & Exit) (inherited) — “★G52 (exit — the inherited global for exit mechanics)”
- **Venture Capital** · `venture-capital.z5.1` The Exit: Why Everything Points Here — “★G52”

## 4. Process nodes: the workflows — DOCUMENTED

Nodes tagged `process`, the step-by-step professional workflows:

- **Private Equity:** `Z2.5` The VC Investment Process; `Z2.18` The Growth Equity Investment Process; `Z3.2` Deal Sourcing & Generating Deal Flow; `Z3.3` The Auction Process; `Z3.12` Deal Pricing Dynamics; `Z4.12` Exit Preparation / Exit Shaping; `Z5.4` The Fundraising Process; `Z5.15` Winding Down a Fund
- **Private Credit:** `Z3.2` Deal Sourcing & Origination Channels; `Z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28); `Z3.6` Structuring the Facility; `Z4.6` In-Court Restructuring & Bankruptcy (Chapter 11); `Z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4)
- **Investment Banking:** `Z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach; `Z3.14` Signing, Closing & Announcement; `Z4.3` Managing the Financing
- **Hedge Funds:** `Z3.1` Idea Generation & Sourcing; `Z3.8` Exit & Trade Management; `Z5.3` The Investor Base & Raising Capital
- **Asset Management:** `Z3.5` Implementation & Trading
- **Equity Research:** `Z1.5` The Analyst's Workflow — The Five Tasks; `Z2.2` Building the Coverage Universe; `Z3.1` Process Overview — From Blank Page to Published Call; `Z4.5` Ratings & Target Changes
- **Venture Capital:** `Z3.1` The Venture Process Overview
- **Real Estate:** `Z3.1` The Acquisition Process Overview; `Z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited); `Z3.12` Structuring & Closing the Deal
- **Fixed Income:** `Z1.9` A Bond's Life: Issue → Coupons → Maturity (or Default)

## 5. Real-world layer notes — DOCUMENTED

The `real_world_layer` field, populated on 173 of 629 nodes, notes where a concept is seen in practice or in a named source:

### Private Equity (4/105)

- `Z1.20` The GP–LP Relationship (foundations): PE in Action Case #1 (Beroni Group: Managing GP–LP Relationships).
- `Z2.27` Real Assets PE: PE in Action Case #3 (Pro-invest: launching a PE real-estate fund).
- `Z5.7` LP Portfolio Construction & Commitment Pacing: PE in Action Case #4 (Hitting the Target: optimizing a PE portfolio with Partners Group).
- `Z5.18` LP Direct Investment ("Going Direct"): PE in Action Case #2 (Going Direct: Teachers' Private Capital).

### Hedge Funds (9/40)

- `Z1.2` The Origin: A.W. Jones & the Hedged Structure: Mallaby Ch. 1 ("Big Daddy").
- `Z2.2` Long/Short Equity Defined: Mallaby Ch. 5 ("Top Cat," Julian Robertson/Tiger); Schwager Part 3 (equity traders).
- `Z2.4` Global Macro Defined: Mallaby Ch. 4 & 6–7 (Soros "The Alchemist," "White Wednesday," Druckenmiller); Drobny,
- `Z2.6` Merger (Risk) Arbitrage: Mallaby Ch. 10 ("The Yale Men," Farallon's event-driven model).
- `Z2.8` Credit-Focused & Distressed Hedge Funds: Marks,
- `Z2.9` Quantitative & Systematic Investing: Mallaby Ch. 13 ("The Code Breakers," Renaissance/Simons); Schwager (Jaffray Woodriff, Edward Thorp).
- `Z2.11` Multi-Strategy & the Platform (Pod) Model: the modern platform era (Citadel, Millennium, Point72) — largely post-dates the narrative sources; see Part 9.
- `Z3.7` Conviction, Asymmetry & the Big Bet: Mallaby Ch. 6 ("Rock-and-Roll Cowboy," Druckenmiller) & Ch. 7 ("White Wednesday").
- `Z4.5` The Stress Test: What 2008 (and Other Crises) Taught: Mallaby Ch. 14–16 (the 2008 crisis: "Premonitions of a Crisis," "Riding the Storm," "How Could They Do This?").

### Asset Management (15/38)

- `Z2.5` Value Investing: Graham, The Intelligent Investor, Ch. 8 (Mr. Market) & Ch. 20 (margin of safety).
- `Z2.6` Growth Investing: Fisher, Common Stocks and Uncommon Profits (the fifteen points; scuttlebutt).
- `Z2.7` Quality Investing: Quality Investing (building blocks; patterns; pitfalls).
- `Z2.9` Smart Beta / Factor Investing: Malkiel, Ch. 9 (CAPM, Fama-French) & Ch. 11 (smart beta).
- `Z2.11` The Endowment Model: Swensen, Pioneering Portfolio Management (the whole book is this node's deep explainer).
- `Z3.2` Asset Allocation — Strategic & Tactical: Swensen Ch. 5–6 (asset allocation & its management).
- `Z3.3` Security Selection — The Active Thesis: Rappaport & Mauboussin (price-implied expectations); Graham (margin of safety).
- `Z3.6` Rebalancing: Swensen Ch. 6 (disciplined maintenance of policy targets).
- `Z3.7` Performance Measurement & Attribution: the active-management literature (Malkiel on the fund-performance record).
- `Z4.1` Rebalancing Discipline: Swensen Ch. 6.
- `Z4.3` Drift & Style Integrity: Swensen on discipline; the active-equity style literature.
- `Z4.5` Navigating Cycles as a Long-Horizon Holder: Malkiel Ch. 2–4 (bubbles); Graham Ch. 8 (Mr. Market); Marks (the pendulum).
- `Z5.2` The Active-vs-Passive Debate & Fee Compression: Malkiel (the index-fund case); Rappaport & Mauboussin Ch. 1 (the cost critique); Bogle (the canonical source — GAP, not in Drive).
- `Z5.4` The Institutional Allocator's Seat: Swensen (the entire allocator's-seat source).
- `Z5.5` Manager Selection: Swensen Ch. 10 (investment process; manager selection).

### Wealth Management (12/35)

- `Z1.6` Risk Capacity vs. Risk Tolerance: Berns Ch. 2 (the client risk profile; SLR; discretionary wealth).
- `Z1.8` How Advisors Get Paid: Fee Models: Swensen,
- `Z2.2` Goals-Based Investing & Bucketing: Berns (goals and SLR as the allocation driver); the goals-based-investing literature.
- `Z2.3` Lifecycle Investing & Target-Date: Berns (glide path from discretionary wealth); Malkiel's life-cycle chapter (the age-related-allocation logic), reused from AM.
- `Z3.2` Goals, Risk-Profiling & the Allocation Decision: Berns Ch. 2–5 (risk profile to optimization); Swensen,
- `Z3.3` Product & Manager Selection (for a Household): Swensen,
- `Z3.4` Tax-Aware Implementation: Swensen,
- `Z3.5` Rebalancing: Swensen,
- `Z3.6` Progress-to-Goal Review: Berns (re-profiling and goal flexibility); the goals-based-reporting literature.
- `Z4.1` The Advisor–Client Relationship & Behavioral Coaching: the "advisor's alpha"/behavior-gap research; Swensen and Graham on the investor's worst enemy.
- `Z5.2` What Is Advice Worth? The Fee & Value Debate: Swensen,
- `Z5.4` The HNW & Family-Office Allocator's Seat: Swensen,

### Macro & Economics (48/51)

- `Z1.2` The Circular Flow & the Four Agents: Harford Ch. 1 (the Phillips Machine); Wheelan Ch. 1 ("Who feeds Paris?").
- `Z1.3` GDP — Gross Domestic Product: Wheelan Ch. 9; Harford Ch. 11 ("The Cult of GNP").
- `Z1.6` The Business Cycle: Harford Ch. 2, 6–7; Dalio (the short-term cycle).
- `Z1.7` Recession & Depression: Harford Ch. 2 & 6; Friedman-Schwartz on the Great Contraction; Blinder Ch. 13 (the Great Recession).
- `Z1.8` Aggregate Demand, Aggregate Supply & the Output Gap: Harford Ch. 7 ("Output Gaps").
- `Z1.9` Unemployment & the Labor Market: Harford Ch. 8 ("The Invention of Unemployment").
- `Z1.10` Economic Indicators (Leading, Coincident, Lagging): Wheelan; Drobny (how macro traders read the data flow).
- `Z1.11` Fiscal Policy (Deficits, Debt & the Multiplier): Harford Ch. 5 ("Stimulus"); Blinder Ch. 1, 8, 10, 18.
- `Z1.12` Long-Run Growth & Productivity: Wheelan Ch. 6 & 13; Harford Ch. 13 ("Can Growth Continue Forever?").
- `Z2.1` Money (and Fiat Currency): Wheelan Ch. 10; Dalio MP0/MP1; the gold-standard history in Z5.7.
- `Z2.2` The Central Bank & the Federal Reserve: Wheelan Ch. 10; Blinder throughout; the Fed chairs as a through-line — Martin, Burns, Volcker, Greenspan, Bernanke, Yellen, Powell.
- `Z2.3` Monetary Policy: Wheelan Ch. 10; Blinder's entire 60-year narrative is the history of this node.
- `Z2.4` The Money Supply & Money Creation: Wheelan Ch. 10; Blinder Ch. 2–3 (the monetarist debate); Friedman-Schwartz.
- `Z2.5` The Federal Funds Rate (the Policy Rate): Wheelan Ch. 10; Blinder (the funds rate is the spine of his policy narrative — e.g., Volcker pushing it toward 20%).
- `Z2.6` The Risk-Free Rate & the Term Structure of Interest Rates: the Treasury market; Wheelan Ch. 7; the term-premium debate.
- `Z2.7` The Real vs. Nominal Interest Rate (the Fisher Relation): Wheelan Ch. 7; Blinder on the 1970s negative-real-rate trap and the Volcker correction; Dalio on real rates in deleveragings.
- `Z2.8` The Monetary Transmission Mechanism: Wheelan Ch. 10; Blinder on why transmission failed in the 1930s and clogged in 2008.
- `Z2.9` Quantitative Easing & Quantitative Tightening: Dalio MP2 and the central-bank-goes-broke mechanics; the Fed's 2008–14 and 2020–21 QE and 2022+ QT.
- `Z2.10` Central-Bank Independence: Blinder on Burns/Nixon and Volcker; the independence debates of the modern era.
- `Z2.11` The Zero Lower Bound & Forward Guidance: Harford on the liquidity trap and the Phillips Machine; the Fed 2008–15 and 2020–21; Dalio MP3.
- `Z2.12` The Neutral Rate of Interest (r*): the secular-stagnation debate; the Taylor rule's neutral-rate input; Wicksell's natural rate.
- `Z3.1` Inflation & Deflation: Wheelan Ch. 7; Blinder throughout; the 2021–23 inflation surge as the modern reference case (a recency GAP for the very latest data).
- `Z3.2` The Price Indices (CPI, PCE, PPI): BLS/BEA data; Wheelan on measuring inflation; the core-vs-headline debates of 2021–23.
- `Z3.3` The Causes of Inflation (Demand-Pull, Cost-Push & the Monetary View): Blinder on the 1970s cost-push shocks and the monetarist rebuttal; the 2021–23 debate over "transitory" (supply) vs. "persistent" (demand/money) inflation.
- `Z3.4` The Phillips Curve (the Inflation–Unemployment Tradeoff): Blinder Ch. 3 in full; Friedman's 1968 AEA address; the 1970s as the vertical curve's proof and the 2021–23 surge as its violent return.
- `Z3.5` Inflation Expectations & Anchoring: Blinder on adaptive vs. rational expectations and the 1970s un-anchoring; the 2021–23 anchoring debate; TIPS breakevens.
- `Z3.6` The Costs of Inflation: Hyperinflation & the Inflation Tax: Reinhart-Rogoff on inflation crises, debasement, and the "≥40%" threshold; Dalio on printing as a lever; the Weimar/Zimbabwe canon.
- `Z3.7` Stagflation & Supply Shocks: Blinder on the 1970s oil shocks and the death of the stable Phillips curve; the recurring "is this stagflation?" debate around energy and supply shocks.
- `Z3.8` Disinflation, the Sacrifice Ratio & the Volcker Episode: Blinder's Volcker chapters; the Great Moderation; the 2022+ tightening cycle as the modern echo (recency GAP for the latest data).
- `Z4.1` The Credit Cycle: Kindleberger on the pro-cyclicality of credit; Dalio's debt-cycle mechanics; Marks's "where are we in the cycle?"
- `Z4.2` The Debt Cycle (Short-Term, Long-Term & the Big Debt Cycle): Dalio's How Countries Go Broke — the MP phases, four levers, and beautiful deleveraging; the 1930s and 2008 as the reference deleveragings.
- `Z4.3` The Minsky Model of Financial Instability: Kindleberger's Manias, Panics, and Crashes in full; the tulip-to-2008 canon; the "Minsky moment" as market vocabulary.
- `Z4.4` Reflexivity & the Credit–Collateral Loop (Soros): Soros's The Alchemy of Finance — reflexivity, the credit/regulatory cycle, near- vs. far-from-equilibrium; the 1980s LATAM and the 1992 sterling trade as canonical cases.
- `Z4.5` The Yield Curve & Its Shape (the Inversion Signal): the Treasury curve; the 2-year/10-year and 3-month/10-year inversion record; the 2022–23 deep inversion as the modern case (recency GAP).
- `Z4.6` Financial Conditions (the Rate & Credit Environment): FCIs (Goldman, Chicago Fed NFCI); "don't fight the Fed"; the 2021 loose-vs-2022 tight swing.
- `Z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge): CAPM; the Fed-model debate; the 2022 "long-duration-asset" repricing as the textbook case (recency GAP for latest levels).
- `Z4.8` Credit Spreads & the Price of Risk: IG and HY spread indices (OAS); the 2008 and 2020 blowouts vs. the 2021 compression.
- `Z4.9` The Lender of Last Resort: Bagehot's Lombard Street; the Fed's 2008 facilities and 2020 backstops; Draghi's "whatever it takes"; the 1907 panic (the Fed's origin).
- `Z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations: the synthesis of Dalio, Kindleberger, Soros, and Marks with the role modules' own toolkits — the reason this module is the connective tissue of the whole app.
- `Z5.1` Exchange Rates & Currencies: the impossible trinity; Bretton Woods and its 1971 collapse; the 1992 ERM crisis; Soros on reflexive exchange rates.
- `Z5.2` What Moves Exchange Rates: the carry trade and its unwinds; PPP/Big Mac index; safe-haven flows; Soros's reflexive currency chapters.
- `Z5.3` The Balance of Payments (Trade, Current & Capital Accounts): US twin deficits; the global-imbalances debate; emerging-market sudden stops; the savings-glut hypothesis.
- `Z5.4` Sovereign Debt & Sovereign Risk: Reinhart-Rogoff's eight centuries of default; the 1980s LATAM crisis (Volcker-triggered); the euro-periphery crisis; Argentina's serial defaults.
- `Z5.5` Reserve Currencies & the Dollar System: Bretton Woods and the dollar's ascent; "exorbitant privilege" (Giscard/Rueff); Dalio's Changing World Order on reserve-currency succession; the de-dollarization debate.
- `Z5.6` Financial Crises (the Taxonomy & Contagion): Reinhart-Rogoff's crisis database and taxonomy; the Asian 1997 triple crisis; the 2008 GFC; the historical canon in Z5.9.
- `Z5.7` Global Macro Investing: Drobny's Inside the House of Money; Mallaby's More Money Than God; Soros's and Druckenmiller's canonical macro trades.
- `Z5.8` The Big Cycle: The Rise & Fall of Reserve Powers: Dalio's The Changing World Order and How Countries Go Broke; the Dutch/British/American reserve succession; the current US-China debate (flagged as contested).
- `Z5.9` The Historical Episodes (the Crisis Canon): Galbraith, Ahamed, Friedman-Schwartz, Blinder, Reinhart-Rogoff, Kindleberger, Dalio — the full source canon converging.

### Fixed Income (37/51)

- `Z1.3` Why Issuers Borrow & Why Investors Lend: Parameswaran Ch. 2 (leverage & tax shield tables); Thau Part 1.
- `Z1.5` The Players: Issuers, Investors & Dealers: Tuckman Ch. 0's market-participant map; Fabozzi Ch. 3.
- `Z1.6` The Primary Market: Auctions & Underwriting: Fabozzi Ch. 3 (primary market); Parameswaran (auction illustration).
- `Z2.1` Discounting & the Time Value of Money: Parameswaran Ch. 1 end-to-end.
- `Z2.3` Par, Premium & Discount (and the Pull to Par): Parameswaran's premium/discount tables.
- `Z2.4` Accrued Interest, Day Counts & the Dirty Price: Parameswaran Ch. 3 (the convention walkthroughs).
- `Z2.5` The Many Meanings of Yield: Thau Ch. 4; Parameswaran Ch. 3 (the full measure-by-measure derivations).
- `Z2.7` Spot, Forward & Par Rates (the Curve Toolkit): Parameswaran Ch. 4 (bootstrapping worked); Tuckman Ch. 2.
- `Z2.9` Duration & DV01: Parameswaran Ch. 5; Tuckman Ch. 4–5.
- `Z2.10` Convexity: Parameswaran Ch. 5; Tuckman Ch. 4.
- `Z3.1` The U.S. Treasury Market: Fabozzi Ch. 10; Tuckman Ch. 0.
- `Z3.2` Zeros & STRIPS: Parameswaran (synthetic zeros); Fabozzi Ch. 10.
- `Z3.3` TIPS & Inflation-Linked Bonds: Fabozzi Ch. 15 (Brynjolfsson); Thau's TIPS chapter.
- `Z3.4` Agencies & the GSEs: Fabozzi Ch. 10 (agency securities).
- `Z3.5` The Money Market: Parameswaran Ch. 6 end-to-end; Fabozzi Ch. 12.
- `Z3.6` Municipal Bonds: Thau Ch. 7 (the buyer's guide); Fabozzi Ch. 11 & 34.
- `Z3.7` Corporate Bonds: Fabozzi Ch. 13; Tuckman Ch. 14 (first half).
- `Z3.8` Floaters & Loans: the Floating-Rate Universe: Parameswaran Ch. 7; Fabozzi Ch. 16.
- `Z3.9` Callable, Putable & Convertible: Embedded Options: Parameswaran Ch. 13; Fabozzi Ch. 37, 59–60.
- `Z3.10` Securitization: Fabozzi Chs. 22–31.
- `Z3.11` Agency MBS & Prepayment: Parameswaran Ch. 8–9; Fabozzi Chs. 22–24; Tuckman Ch. 15.
- `Z3.12` Emerging Market Debt: Willer Chs. 1–3, 6, 9; Fabozzi Ch. 20.
- `Z4.2` Credit Ratings & the Rating Agencies: Fabozzi Chs. 13, 32, 35; Willer Ch. 9.
- `Z4.3` Investment Grade vs. High Yield (the Ratings Divide): Fabozzi Ch. 13; Willer Ch. 9.
- `Z4.4` Bond Spreads: G, Z & OAS: Fabozzi Ch. 39 (OAS); Tuckman Ch. 3; Huggins Ch. 12.
- `Z4.6` Default, Restructuring & Recovery in Public Markets: Fabozzi Ch. 13 (default/recovery data); Willer Ch. 9.
- `Z4.7` The Credit Default Swap: Tuckman Ch. 14; Huggins Ch. 13; Fabozzi Ch. 58.
- `Z4.8` The Credit Work: Analyzing a Corporate Bond: Fabozzi Chs. 32–33.
- `Z4.9` Credit Relative Value: Huggins Chs. 13, 16; Fabozzi Ch. 46; Willer Ch. 9.
- `Z5.1` The Dealer Desk, Liquidity & the Bid–Ask: Tuckman Ch. 0; Huggins Chs. 1, 18.
- `Z5.2` Reference Rates: SOFR & the Post-LIBOR World: Huggins Ch. 11; Tuckman Ch. 12.
- `Z5.3` Repo & Secured Financing: Tuckman Ch. 10; Huggins Chs. 11, 18; Fabozzi Ch. 45.
- `Z5.4` Rates Derivatives at the Desk: Futures & Swaps (Usage Level): Tuckman Chs. 11–13 (named as the depth source for the future module).
- `Z5.5` The Bond Index & the Benchmark: Fabozzi Chs. 4, 43–44.
- `Z5.6` Active Bond Management: Fabozzi Chs. 43–44, 46.
- `Z5.8` Immunization & LDI: Fabozzi Chs. 47–48; Parameswaran Ch. 5 (the immunization proof).
- `Z5.9` Relative Value & the Fitted Curve: Huggins Chs. 1–9, 12, 15–18.

### Financials (Sector) (10/11)

- `Z1.1` How Banks Make Money: Intermediation & the Margin: Golin & Delhaise Ch. 3.
- `Z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model: Golin Ch. 9; Admati & Hellwig.
- `Z2.1` Banks: Commercial, Universal & the Deposit Franchise: Golin Ch. 3; Greenwald & Kahn.
- `Z2.2` Insurance: The Business That Gets Paid Before It Pays: Buffett letters (float); Ramirez Ch. 11.
- `Z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides: Golin Ch. 4.
- `Z3.2` Asset Quality: Are the Loans Actually Good?: Golin Ch. 4.
- `Z4.1` Valuing a Financial: Why the Normal Toolkit Breaks: Damodaran, The Dark Side of Valuation, Ch. 14.
- `Z4.2` The Credit Lens: Sizing Up a Bank as a Borrower: Ramirez Ch. 6; Fabozzi (via FI Z4.8).
- `Z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets: Golin Ch. 9; Ramirez; Admati & Hellwig.
- `Z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does: Admati & Hellwig.

### Information Technology (Sector) (11/11)

- `Z1.1` What the Tech Sector Sells: Code, Chips & the People In Between: GICS IT classification; ER Z2.3 software contrast.
- `Z1.2` The Economics That Make Tech Different: Zero Marginal Cost: Tzuo; dossier 10-K subscription gross margins.
- `Z2.1` Software: From Licenses to Subscriptions: Tzuo, Subscribed; PANW/ServiceNow/CrowdStrike 10-Ks.
- `Z2.2` Semiconductors: The $20 Billion Factory Under Everything: Miller, Chip War; Apple Inc. FY2025 Form 10-K.
- `Z2.3` IT Services: Selling Hours, Not Software: Accenture FY2025 10-K; ServiceNow/CrowdStrike services lines.
- `Z3.1` Platform Economics: Network Effects & Winner-Take-Most: Cusumano/Gawer/Yoffie, The Business of Platforms; Parker et al.
- `Z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base: Tzuo; CrowdStrike/PANW 10-Ks (dollar-based retention, ARR).
- `Z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40: Damodaran, Investment Valuation Ch. 17–25.
- `Z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote: ServiceNow/CrowdStrike 10-Ks (RPO); Apple FY2025 10-K (IG issuer paradox).
- `Z5.1` Gravity & Antitrust: When Winner-Take-Most Wins: Cusumano Ch. 6; Apple FY2025 10-K (DMA, DOJ, Epic).
- `Z5.2` The AI Buildout: The Sector's Own Supercycle: Cusumano Ch. 7; Chip War; dossier FY2025 10-Ks.

### Energy (Sector) (13/13)

- `Z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road: ExxonMobil 10-K (integrated exhibit); Smil energy-density frame; GICS Energy boundary.
- `Z1.2` The Economics That Make Energy *Energy*: Price-Takers on a Depleting Asset: Price-taker vs. software pricing-power contrast; depleting-asset treadmill.
- `Z2.1` Upstream: The Treasure Hunt on a Treadmill: ConocoPhillips 10-K (pure upstream); Mu Ch. 2–3; Yergin shale chapters.
- `Z2.2` Midstream: The Toll Road & the MLP: Enterprise Products Partners 10-K (midstream MLP); Mu Ch. 4.
- `Z2.3` Downstream: Refining & the Crack Spread: Valero 10-K (refining); Mu Ch. 5 (crack spread, complexity).
- `Z2.4` Oilfield Services: Selling Picks & Shovels by the Rig: SLB 10-K (oilfield services); ER Z2.3 rig-count KPI.
- `Z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel: Mu Ch. 7; Blas & Farchy paper barrels; WTI/Brent/Henry Hub.
- `Z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know: Yergin shale & 2020 demand collapse; 2015–16 E&P HY bust; capital-discipline regime.
- `Z3.3` OPEC & the Visible Hand: Spare Capacity, Quotas & the Swing Producer: Mu Ch. 7 OPEC history; Yergin price-war episodes; Saudi spare capacity.
- `Z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels: Osmundsen EV/DACF & RoACE; Antill & Arnott OIES growth-vs-returns; Damodaran cyclical case via ER.
- `Z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote: COP/XOM reserve disclosures; Mu; Osmundsen; OIES monograph; RBL borrowing-base mechanics.
- `Z5.1` Oil & the State: NOCs, Petrostates & Energy Security: Yergin Oil and the State / sanctions chapters; Aramco IPO; petrostate fiscal breakevens.
- `Z5.2` The Energy Transition: The Sector Prices Its Own Sunset: Yergin Ch. 41–45; Smil transition speed; index-weight de-rating; AI/data-center power cross-current.

### Consumer Discretionary (Sector) (14/14)

- `Z1.1` What Consumer Discretionary Sells: The Want, Not the Need: GICS Consumer Discretionary industry groups; Nike / Starbucks / Amazon / Marriott / Tesla as everyday exhibits; ER Z2.3 retailer contrast.
- `Z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win: Wants-vs-needs residual-wallet frame; pricing-regime contrast vs Energy and IT; staples seam stated only.
- `Z2.1` Retail & E-commerce: The Everything Store's Economics: Amazon FY2025 10-K (net sales by activity, fulfillment, AWS mix); Stone Everything Store flywheel / 1P–3P / FBA.
- `Z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing: Nike FY2025 10-K (NIKE Direct vs wholesale, gross margin bridge); Trading Up durables chapters (era-stamped).
- `Z2.3` Restaurants & Hotels: The Franchise Machine: Starbucks FY2025 10-K (company-operated vs licensed mix); Marriott FY2025 10-K (fee stack, cost reimbursement, systemwide RevPAR).
- `Z2.4` Automobiles: The Hardest Business in the Sector: Niedermeyer Ludicrous (Tesla/EV, production hell, VI, direct-sales conflict, software overlay); auto GAP explicit.
- `Z3.1` Comps: The Sector's Heartbeat Metric: Starbucks FY2025 NA comps −2% (transactions −4%, ticket +2%); Nike Direct-store comps −1%; lodging RevPAR analogy.
- `Z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points: Nike FY2025 gross margin 42.7% (−190 bps), inventories $7.5B; Starbucks operating margin 7.9%; Stone negative operating cycle.
- `Z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle: Trading Up (Silverstein & Fiske) — mechanisms durable, numbers era-stamped 2003–08.
- `Z3.4` Brand: The Asset You Build in the Customer's Head: Moon Different (herd, augmentation treadmill, reverse/breakaway/hostile); brand as P&L-visible asset — moat concept left OPEN.
- `Z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap: Growth decomposition (units × comps, approximate identity); ★G310 cyclical trap; franchise fee multiples; Tesla GICS-vs-economics exhibit.
- `Z4.2` Reading the Books: Leases, Franchises & the Credit Footnote: Marriott cost-reimbursement optics; Starbucks company-operated vs licensed mix; lease-adjusted leverage; retail ABL / whole-business securitization named.
- `Z5.1` The Consumer Cycle: The Economy's Mood Ring: Cycle exposure on inherited Macro/Financials machinery; pandemic as demand-shock + channel-rewiring hinge.
- `Z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators: Stephens Resurrecting Retail (omnichannel / New Retail / apex predators) — mechanisms grounded, pandemic forecasts contested.

**MISSING:** no field records which decisions a concept informs, which data a professional would pull, or how practice differs from the textbook.
