# 33 — Cross-Domain Connections (Horizontal View)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

How individual concepts cut across otherwise separate modules. Use this to see a concept's role throughout the system rather than inside one chapter.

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

## 1. Module-to-module link counts — DERIVED

Reference links from nodes in the row module to nodes in, or concepts homed in, another module:

- **Private Equity** → none
- **Private Credit** → Private Equity 97, Energy (Sector) 1
- **Investment Banking** → Private Equity 61, Private Credit 34
- **Hedge Funds** → Private Equity 34, Investment Banking 22, Private Credit 9
- **Asset Management** → Hedge Funds 77, Private Equity 24, Investment Banking 14, Private Credit 7
- **Wealth Management** → Asset Management 91, Private Equity 25, Hedge Funds 9, Investment Banking 4, Private Credit 1
- **Equity Research** → Investment Banking 54, Hedge Funds 47, Asset Management 27, Real Estate 3, Consumer Discretionary (Sector) 1, Energy (Sector) 1, Financials (Sector) 1, Information Technology (Sector) 1
- **Venture Capital** → Private Equity 101, Investment Banking 9, Asset Management 7, Equity Research 5, Hedge Funds 5
- **Real Estate** → Private Equity 60, Private Credit 14, Investment Banking 9, Asset Management 8, Equity Research 2, Wealth Management 2, Hedge Funds 1, Consumer Discretionary (Sector) 1, Information Technology (Sector) 1
- **Macro & Economics** → Hedge Funds 19, Private Equity 11, Private Credit 9, Real Estate 7, Investment Banking 3
- **Fixed Income** → Macro & Economics 49, Private Credit 34, Hedge Funds 15, Asset Management 10, Private Equity 8, Investment Banking 4, Wealth Management 3, Real Estate 2, Equity Research 1, Financials (Sector) 1, Information Technology (Sector) 1
- **Financials (Sector)** → Investment Banking 10, Macro & Economics 9, Fixed Income 8, Private Equity 5, Asset Management 3, Equity Research 3, Private Credit 3, Wealth Management 3, Hedge Funds 2, Real Estate 1
- **Information Technology (Sector)** → Asset Management 10, Equity Research 9, Private Equity 6, Venture Capital 6, Fixed Income 5, Macro & Economics 5, Hedge Funds 4, Investment Banking 4, Financials (Sector) 4, Real Estate 3, Private Credit 2, Consumer Discretionary (Sector) 1, Energy (Sector) 1
- **Energy (Sector)** → Investment Banking 10, Macro & Economics 9, Private Equity 8, Real Estate 7, Asset Management 5, Hedge Funds 5, Information Technology (Sector) 5, Equity Research 4, Private Credit 4, Fixed Income 3, Financials (Sector) 2, Venture Capital 2
- **Consumer Discretionary (Sector)** → Information Technology (Sector) 13, Investment Banking 11, Equity Research 8, Macro & Economics 7, Private Equity 6, Fixed Income 4, Real Estate 4, Energy (Sector) 4, Private Credit 3, Financials (Sector) 3, Hedge Funds 1, Venture Capital 1

## 2. Concepts used across the most modules — DERIVED

| Concept | Home | Modules using it | Referencing nodes |
|---|---|---|---|
| G29 Leverage | private-equity | 11 | 51 |
| G27 Valuation multiples | private-equity | 10 | 18 |
| G127 Market cycles & the pendulum | hedge-funds | 9 | 30 |
| G90 Discounted Cash Flow (DCF) | investment-banking | 9 | 17 |
| G88 Comparable companies analysis ("comps") | investment-banking | 9 | 15 |
| G1 IRR (Internal Rate of Return) | private-equity | 8 | 26 |
| G34 Covenant | private-equity | 8 | 19 |
| G24 EBITDA | private-equity | 8 | 15 |
| G69 Floating rate / Reference rate (SOFR) | private-credit | 7 | 19 |
| G87 The valuation toolkit / "the three methodologies" | investment-banking | 7 | 17 |
| G28 Due diligence | private-equity | 7 | 15 |
| G102 The IPO (issuer/process view) | investment-banking | 7 | 13 |
| G91 WACC (Weighted Average Cost of Capital) | investment-banking | 7 | 11 |
| G61 Recovery rate / Loss Given Default (LGD) | private-credit | 6 | 21 |
| G9 "2 and 20" | private-equity | 6 | 20 |
| G7 LP (Limited Partner) | private-equity | 6 | 18 |
| G70 Spread / Credit margin | private-credit | 6 | 14 |
| G94 Valuation football field | investment-banking | 6 | 14 |
| G25 Enterprise Value (EV) | private-equity | 6 | 10 |
| G8 Management fee | private-equity | 6 | 9 |
| G92 Unlevered Free Cash Flow (UFCF) | investment-banking | 6 | 8 |
| G74 Coverage ratios | private-credit | 6 | 7 |
| G93 Terminal value | investment-banking | 6 | 7 |
| G95 Equity Value ↔ Enterprise Value bridge | investment-banking | 6 | 7 |
| G255 The credit cycle (Z4.1) | macro-economics | 5 | 23 |
| G33 Debt stack / Funding instruments | private-equity | 5 | 19 |
| G2 MOIC / Multiple of Money | private-equity | 5 | 17 |
| G58 Yield | private-credit | 5 | 16 |
| G78 Security & collateral / Lien priority | private-credit | 5 | 16 |
| G42 Dilution | private-equity | 5 | 15 |
| G277 Bond spreads (G-spread, Z-spread, OAS) (Z4.4) | fixed-income | 5 | 15 |
| G6 GP (General Partner) | private-equity | 5 | 12 |
| G62 Default rate / Probability of Default (PD) | private-credit | 5 | 12 |
| G83 Sell-side vs. buy-side | investment-banking | 5 | 12 |
| G89 Precedent transactions analysis ("deal comps") | investment-banking | 5 | 9 |
| G53 IPO (as exit) | private-equity | 5 | 8 |
| G37 Preferred equity | private-equity | 5 | 7 |
| G81 Workout / Out-of-court restructuring | private-credit | 5 | 7 |
| G124 Second-level thinking | hedge-funds | 4 | 21 |
| G4 J-curve | private-equity | 4 | 18 |
| G143 Asset allocation (strategic vs. tactical) | asset-management | 4 | 18 |
| G156 Manager selection (the allocator's manager due diligence) | asset-management | 4 | 17 |
| G237 The business cycle (Z1.6) | macro-economics | 4 | 16 |
| G20 LPA (Limited Partnership Agreement) | private-equity | 4 | 14 |
| G52 Exit | private-equity | 4 | 13 |
| G10 Carried interest ("carry") | private-equity | 4 | 12 |
| G18 Vintage year | private-equity | 4 | 11 |
| G115 The Fundamental Law of Active Management | hedge-funds | 4 | 11 |
| G138 The index fund | asset-management | 4 | 11 |
| G12 Hurdle rate / Preferred return | private-equity | 4 | 10 |
| G77 Internal credit rating / Risk rating | private-credit | 4 | 10 |
| G137 Passive vs. active investing | asset-management | 4 | 10 |
| G15 Capital call / Drawdown | private-equity | 4 | 9 |
| G72 Call protection / Prepayment economics | private-credit | 4 | 9 |
| G149 Style & the style box | asset-management | 4 | 9 |
| G276 Credit ratings & the rating agencies (Z4.2) | fixed-income | 4 | 9 |
| G19 Blind pool | private-equity | 4 | 8 |
| G121 The investment thesis / variant perception | hedge-funds | 4 | 8 |
| G275 Investment grade vs. high yield (the ratings divide) (Z4.3) | fixed-income | 4 | 6 |
| G26 Equity Value | private-equity | 4 | 4 |
| G263 Financial crises (the taxonomy & contagion) (Z5.6) | macro-economics | 3 | 18 |
| G125 Market efficiency (and its limits) | hedge-funds | 3 | 17 |
| G136 The edge / informational advantage | hedge-funds | 3 | 17 |
| G150 The cost/fee drag (Bogle's arithmetic) | asset-management | 3 | 17 |
| G11 Distribution waterfall | private-equity | 3 | 13 |
| G40 Cap table | private-equity | 3 | 12 |
| G57 Secondaries | private-equity | 3 | 12 |
| G116 Drawdown & volatility | hedge-funds | 3 | 12 |
| G144 The policy portfolio | asset-management | 3 | 12 |
| G36 SPA (Sale & Purchase Agreement) | private-equity | 3 | 11 |
| G154 The endowment model | asset-management | 3 | 11 |
| G191 Critical factors (the stock's swing factors) | equity-research | 3 | 11 |
| G106 Alpha | hedge-funds | 3 | 10 |
| G146 Diversification | asset-management | 3 | 10 |
| G3 DPI / RVPI / TVPI | private-equity | 3 | 9 |
| G112 Information ratio (IR) | hedge-funds | 3 | 9 |
| G232 The real estate cycle | real-estate | 3 | 9 |
| G244 The central bank & the Federal Reserve (Z2.2) | macro-economics | 3 | 9 |
| G56 Co-investment | private-equity | 3 | 8 |
| G257 The yield curve & its shape (the inversion signal) (Z4.5) | macro-economics | 3 | 8 |
| G259 The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) | macro-economics | 3 | 8 |
| G16 Committed / Contributed / Invested capital | private-equity | 3 | 7 |
| G79 Intercreditor agreement | private-credit | 3 | 7 |
| G103 The underwriting spread / gross spread | investment-banking | 3 | 7 |
| G151 AUM-based fee economics & scale | asset-management | 3 | 7 |
| G216 The venture platform & the partnership | venture-capital | 3 | 7 |
| G13 Catch-up | private-equity | 3 | 6 |
| G71 Original Issue Discount (OID) | private-credit | 3 | 6 |
| G192 The quarterly earnings cycle (the print, the call, the update) | equity-research | 3 | 6 |
| G193 The earnings surprise & company guidance | equity-research | 3 | 6 |
| G293 Zero marginal cost & the economics of software (Z1.2) | sector-information-technology | 3 | 6 |
| G14 Clawback | private-equity | 3 | 5 |
| G64 Business Development Company (BDC) | private-credit | 3 | 5 |
| G82 Non-accrual & Watch-list | private-credit | 3 | 5 |
| G111 Sharpe ratio | hedge-funds | 3 | 5 |
| G140 The benchmark | asset-management | 3 | 5 |
| G152 The mutual fund (open-end) | asset-management | 3 | 5 |
| G31 Working capital | private-equity | 3 | 4 |
| G35 SPV (Special Purpose Vehicle) | private-equity | 3 | 4 |
| G153 Separately managed account / institutional mandate | asset-management | 3 | 4 |

## 3. How each widely shared concept is used, module by module — DOCUMENTED quotes

For the 40 most widely shared concepts: every referencing node and the author's note explaining the link.

### `G29` Leverage — home: Private Equity

*Borrowed money used alongside equity to fund a deal, amplifying both returns and risk.*

- Fixed Income · `fixed-income.z1.2` The Bond — “★ G29 leverage (the issuer's side — bonds are how companies lever without diluting)”
- Fixed Income · `fixed-income.z1.3` Why Issuers Borrow & Why Investors Lend — “★ G29 leverage”
- Fixed Income · `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond — “★ G74/★ G29/★ G34 (back-links — the ratio kit)”
- Hedge Funds · `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure — “★ G29 Leverage (the PE/IB node, here as return amplifier)”
- Hedge Funds · `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “★ G29 Leverage (enabled by margin)”
- Hedge Funds · `hedge-funds.z2.3` Pairs Trades & Relative Value — “★ G29 Leverage (the amplifier and the danger)”
- Hedge Funds · `hedge-funds.z2.5` Expressing a Macro View Across Asset Classes — “★ G29 Leverage”
- Hedge Funds · `hedge-funds.z2.11` Multi-Strategy & the Platform (Pod) Model — “★ G29 Leverage (central financing)”
- Hedge Funds · `hedge-funds.z3.4` Position Sizing & Portfolio Construction — “★ G29 Leverage”
- Hedge Funds · `hedge-funds.z3.5` Risk Management — “★ G29 Leverage (the chief danger)”
- Hedge Funds · `hedge-funds.z4.1` Ongoing Risk & Exposure Management — “★ G29 Leverage”
- Hedge Funds · `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “★ G29 Leverage”
- Hedge Funds · `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught — “★ G29 Leverage”
- Investment Banking · `investment-banking.z2.11` Leveraged Finance Defined — “★ G29 leverage.”
- Investment Banking · `investment-banking.z3.7` WACC & Terminal Value — “★ G29 leverage (capital-structure weights)”
- Macro & Economics · `macro-economics.z4.1` The Credit Cycle — “★ G29 leverage (*back-link*, PE — what expands and contracts). Across the graph: **PE** (entry multiples, leverage availability)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G29 leverage (PE)”
- Private Credit · `private-credit.z1.1` What Is Private Credit? — “★ G29 Leverage”
- Private Credit · `private-credit.z1.10` BDC Regulation, Leverage & Asset Coverage — “★ G29 Leverage”
- Private Credit · `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “★ G29 Leverage.”
- Private Credit · `private-credit.z2.1` The Private Credit Strategy Spectrum — “★ G29 Leverage”
- Private Credit · `private-credit.z2.5` Mezzanine Debt — “★ G29 Leverage. ## Branch 2C — Distressed & Special Situations *(Moyer spine)*”
- Private Credit · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G29 Leverage (*shared node — the credit-metric lens*)”
- Private Credit · `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “★ G29 Leverage.”
- Private Credit · `private-credit.z3.6` Structuring the Facility — “★ G29 Leverage”
- Private Credit · `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “★ G29 Leverage”
- Private Credit · `private-credit.z3.14` Loan-to-Value & Asset Coverage in Structuring — “★ G29 Leverage (the cash-flow alternative).”
- Private Credit · `private-credit.z5.3` Fund-Level Leverage & Financing Lines — “★ G29 Leverage”
- Private Credit · `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “★ G29 Leverage”
- Private Equity · `private-equity.z1.1` What Is Private Equity? — “G29 Leverage”
- Private Equity · `private-equity.z2.1` The PE Strategy Spectrum — “★ G29 Leverage”
- Private Equity · `private-equity.z2.20` Buyouts Defined — “★ G29 Leverage”
- Private Equity · `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “★ G29 Leverage”
- Private Equity · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G29 Leverage”
- Private Equity · `private-equity.z3.10` DCF & Cost of Capital — “★ G29 Leverage. **GAP: full modeling mechanics.**”
- Private Equity · `private-equity.z3.11` LBO Analysis / Ability-to-Pay — “★ G29 Leverage”
- Private Equity · `private-equity.z3.12` Deal Pricing Dynamics — “★ G29 Leverage”
- Private Equity · `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack — “★ G29 Leverage”
- Private Equity · `private-equity.z3.18` Buyout Debt Documentation & Covenants — “★ G29 Leverage”
- Private Equity · `private-equity.z4.17` Dividend Recapitalization — “★ G29 Leverage”
- Private Equity · `private-equity.z5.21` PE Risk Management — “★ G29 Leverage.”
- Real Estate · `real-estate.z1.4` The Four Return Drivers: Income, Appreciation, Leverage & Tax — “★G29 (leverage)”
- Real Estate · `real-estate.z2.4` The Risk-Return Styles — “★G29 (leverage — the defining axis across styles)”
- Real Estate · `real-estate.z3.6` The Capital Stack — “★G29 (leverage — the aggregate effect of the stack)”
- Real Estate · `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited) — “★G29 (leverage)”
- Real Estate · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G29 (leverage — the amplifier)”
- Financials (Sector) · `sector-financials.z1.2` Why Banks Run on Borrowed Money — Leverage as the Business Model — “★G29 (elective vs. structural leverage)”
- Financials (Sector) · `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “★G74/★G29 (the negative seam)”
- Information Technology (Sector) · `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “★G74/★G29/★G34”
- Venture Capital · `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “★G29”
- Wealth Management · `wealth-management.z2.7` Private Banking — “★ G29 leverage (securities-backed lending is household leverage)”

### `G27` Valuation multiples — home: Private Equity

*Shorthand pricing ratios (EV/EBITDA, EV/Sales, P/E) that value a company relative to peers or precedents.*

- Asset Management · `asset-management.z2.6` Growth Investing — “★ G27 valuation multiples”
- Hedge Funds · `hedge-funds.z3.1` Idea Generation & Sourcing — “★ G24 EBITDA / ★ G27 Multiples (screening primitives).”
- Investment Banking · `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “★ G27 multiples”
- Investment Banking · `investment-banking.z3.3` Comparable Companies Analysis — “★ G27 multiples”
- Macro & Economics · `macro-economics.z2.6` The Risk-Free Rate & the Term Structure of Interest Rates — “★ G27 valuation multiples (a multiple is the inverse of a discount rate built on this — *back-link*). Across the graph: **PE”
- Macro & Economics · `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge) — “★ G27 valuation multiples (the inverse of the discount rate — *back-link*, IB/ER)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G27 valuation multiples (IB/ER)”
- Private Equity · `private-equity.z2.18` The Growth Equity Investment Process — “★ G27 Valuation multiples”
- Private Equity · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G27 Valuation multiples”
- Private Equity · `private-equity.z3.6` The Valuation Toolkit — “★ G27 Multiples.”
- Private Equity · `private-equity.z3.7` Enterprise Value vs Equity Value — “★ G27 Multiples”
- Private Equity · `private-equity.z4.9` Buy-and-Build / Add-on Acquisitions — “★ G27 Multiples”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- Financials (Sector) · `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “★G27”
- Information Technology (Sector) · `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “★G88/★G90/★G27”
- Venture Capital · `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business — “★G27 (valuation multiples, now relevant).”
- Venture Capital · `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “★G27 (valuation multiples).”

### `G127` Market cycles & the pendulum — home: Hedge Funds

*The recurring swing of markets between greed and fear, cheap and dear — never a straight line; recognizing where the pendulum sits is, for Marks, the closest thing to an edge in timing.*

- Asset Management · `asset-management.z1.8` Market Efficiency & Why Most Active Managers Lag — “★ G127 cycles”
- Asset Management · `asset-management.z2.8` Active Fixed Income — “★ G127 cycles. **GAP: fixed-income portfolio mechanics (duration/convexity math, curve positioning) and a dedicated bond-management source.** ## Branch 2D — Factor / Smart Beta (the middle ground)”
- Asset Management · `asset-management.z3.2` Asset Allocation — Strategic & Tactical — “★ G127 cycles (the tactical input)”
- Asset Management · `asset-management.z3.6` Rebalancing — “★ G127 cycles (rebalancing is contrarian to the pendulum)”
- Asset Management · `asset-management.z4.1` Rebalancing Discipline — “★ G127 cycles”
- Asset Management · `asset-management.z4.5` Navigating Cycles as a Long-Horizon Holder — “★ G127 cycles & the pendulum”
- Fixed Income · `fixed-income.z4.5` What Moves Spreads (the Spread Cycle) — “★ G127 (the sentiment overlay)”
- Hedge Funds · `hedge-funds.z1.7` Liquidity Terms & the Liquidity Mismatch — “★ G127 Cycles (runs happen at cycle turns)”
- Hedge Funds · `hedge-funds.z1.9` Market Efficiency & Its Limits — What Hedge Funds Bet Against — “★ G127 Cycles”
- Hedge Funds · `hedge-funds.z2.4` Global Macro Defined — “★ G127 Cycles”
- Hedge Funds · `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “★ G127 Cycles (distressed is a cycle play)”
- Hedge Funds · `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet — “★ G127 Cycles”
- Hedge Funds · `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events — “★ G127 Cycles”
- Hedge Funds · `hedge-funds.z4.5` The Stress Test: What 2008 (and Other Crises) Taught — “★ G127 Cycles.”
- Macro & Economics · `macro-economics.z1.1` What Macroeconomics Is — “★ G127 (the *sentiment* cycle it must be distinguished from — Part 1). Across the graph: every role module's "macro backdrop" — this is the node that names what that backdrop is.”
- Macro & Economics · `macro-economics.z1.6` The Business Cycle — “★ G127 (the sentiment cycle — **disambiguate**, Part 1). Across the graph: **HF Z3.7 / ★ G127** (navigating cycles)”
- Macro & Economics · `macro-economics.z4.1` The Credit Cycle — “★ G127 Marks's sentiment pendulum (*back-link*, HF — the psychology driving it)”
- Macro & Economics · `macro-economics.z4.3` The Minsky Model of Financial Instability — “★ G127 Marks's sentiment pendulum (*back-link*, HF — the psychology)”
- Macro & Economics · `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge) — “★ G127 Marks's pendulum (*back-link*, HF — the ERP as sentiment)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G127 sentiment pendulum (HF)”
- Macro & Economics · `macro-economics.z5.7` Global Macro Investing — “★ G127 the sentiment pendulum (*back-link*, HF). Across the graph: **HF** (the home strategy)”
- Real Estate · `real-estate.z1.7` The Real Estate Cycle — “HF ★G127 (navigating cycles — the hedge-fund parallel)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- Energy (Sector) · `sector-energy.z2.4` Oilfield Services: Selling Picks & Shovels by the Rig — “Z2.1 (its customers — the E&P capex it lives on) · Z3.2 (the cycle, amplified) · equity-research.z2.3 (the rig-count KPI) · ★G127 / ★G237 (the cycle it levers) · Z5.2 (the services pivot).”
- Energy (Sector) · `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).”
- Information Technology (Sector) · `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything — “★G127/★G237 (the cycle machinery)”
- Information Technology (Sector) · `sector-information-technology.z5.1` Gravity & Antitrust: When Winner-Take-Most Wins — “★G127”
- Information Technology (Sector) · `sector-information-technology.z5.2` The AI Buildout: The Sector's Own Supercycle — “★G127”
- Wealth Management · `wealth-management.z3.5` Rebalancing — “★ G127 cycles (rebalancing is contrarian to the pendulum)”
- Wealth Management · `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching — “★ G124 second-level thinking / ★ G127 cycles (the behavioral terrain)”

### `G90` Discounted Cash Flow (DCF) — home: Investment Banking

*Valuing a company by projecting its unlevered free cash flow and discounting it to present value at WACC — the intrinsic, cash-flow-based method.*

- Asset Management · `asset-management.z2.5` Value Investing — “★ G90 DCF”
- Asset Management · `asset-management.z2.6` Growth Investing — “★ G90 DCF”
- Asset Management · `asset-management.z3.3` Security Selection — The Active Thesis — “★ G90 DCF”
- Equity Research · `equity-research.z3.4` Building the Earnings Model — “Z3.2 (★G191 — the drivers) · Z3.5 (testing the model's accounting quality) · Z3.6 (★G184 — the model's output *is* the estimate) · Z3.7 (the model feeds the DCF, ★G90/G92) · ★G92 unlevered free cash flow *(IB Z3.4)* · PE Z3.x *(the LBO model — same engine)* · IB Z3.2 *(the deal model)* · Penman *(the financial-statement structure the model projects)*.”
- Equity Research · `equity-research.z3.5` Quality of Earnings & Forensic Analysis — “Z3.4 (★G183 — auditing the model's base) · Z3.6 (★G184 — quality-adjusted estimates) · Z3.11 (★G186 — earnings-quality red flags drive the rare sell) · Z4.3 (★G193 — quality determines whether a "beat" is real) · ★G90 DCF *(IB — cash flows, not earnings, drive intrinsic value)* · Penman *(the residual-earnings and accrual-quality spine)* · Koller *(conservation of value)* · HF Z3.x *(short-sellers as earnings-quality specialists)*.”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Equity Research · `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- Equity Research · `equity-research.z3.10` The Price Target — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- Fixed Income · `fixed-income.z2.1` Discounting & the Time Value of Money — “★ G90 DCF (the home — back-link)”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G90 DCF”
- Investment Banking · `investment-banking.z3.2` The Three Methodologies (overview) — “★ G90 DCF”
- Real Estate · `real-estate.z3.3` The Cap Rate & Direct Capitalization — “★G90 (DCF — the multi-year alternative)”
- Real Estate · `real-estate.z3.4` The Three Appraisal Approaches — “★G90 (DCF → income approach using multi-year projections)”
- Real Estate · `real-estate.z3.5` The Pro Forma & the Reversion — “★G90 (DCF mechanics — the pro forma is a property DCF)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Information Technology (Sector) · `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “★G88/★G90/★G27”

### `G88` Comparable companies analysis ("comps") — home: Investment Banking

*Valuing a company off the trading multiples of similar public companies — a market-based, relative valuation.*

- Asset Management · `asset-management.z2.4` Active Equity & the Style Box — “★ G88 comps (the relative-value tool)”
- Asset Management · `asset-management.z2.5` Value Investing — “★ G88 comps”
- Equity Research · `equity-research.z2.2` Building the Coverage Universe — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- Equity Research · `equity-research.z2.3` Sector Frameworks — How the Critical Factors Differ — “sector-financials.z1.1 (GICS financials sector lens — the M8 deferral landed M9) · Z3.2 (★G191 — the home of the critical-factors concept) · Z3.3 (★G190 — checking the sector-specific metrics) · Z3.7 (valuation method follows sector) · Z3.8 (sector-appropriate multiples, ★G88) · AM Z2.5–2.7 *(the value/growth/quality lenses that sectors cluster into)* · ★G149 style *(AM — sectors as style exposures)*. · sector-information-technology.z1.1 (GICS IT sector lens — landed M10) · sector-energy.z1.1 (GICS energy sector lens — landed M11) · sector-consumer-discretionary.z1.1 (GICS consumer discretionary sector lens — landed M12)”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Equity Research · `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- Equity Research · `equity-research.z3.10` The Price Target — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G88 Comps”
- Investment Banking · `investment-banking.z3.2` The Three Methodologies (overview) — “★ G88 comps”
- Real Estate · `real-estate.z3.4` The Three Appraisal Approaches — “★G88 (comps → sales comparison)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Financials (Sector) · `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “★G88”
- Information Technology (Sector) · `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40 — “★G88/★G90/★G27”

### `G1` IRR (Internal Rate of Return) — home: Private Equity

*The annualized, time-weighted rate that discounts a fund's or deal's cash flows to zero — PE's headline return number.*

- Fixed Income · `fixed-income.z2.1` Discounting & the Time Value of Money — “★ G1 IRR (YTM is an IRR — the PE bridge).”
- Fixed Income · `fixed-income.z2.5` The Many Meanings of Yield — “★ G1 IRR (the shared math)”
- Hedge Funds · `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)”
- Hedge Funds · `hedge-funds.z5.2` Performance Measurement: Sharpe, Information Ratio & Attribution — “★ G1 IRR (the cross-module performance cousin).”
- Investment Banking · `investment-banking.z3.8` Supplemental Valuation Methods — “★ G1 IRR”
- Macro & Economics · `macro-economics.z1.5` Real vs. Nominal — “★ G253 the price indices (how the adjustment is made). Across the graph: every return metric (IRR G1, yield G58, cap rate G219) has a real-vs-nominal reading the app should surface.”
- Private Credit · `private-credit.z2.14` NAV Lending & Fund Finance — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)”
- Private Credit · `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)”
- Private Credit · `private-credit.z5.6` Yield & Income Metrics — “★ G1 IRR (the cousin metric).”
- Private Credit · `private-credit.z5.8` Benchmarking & Index Comparisons — “★ G1 IRR”
- Private Equity · `private-equity.z1.8` Vintage Year — “★ G1 IRR”
- Private Equity · `private-equity.z1.19` PE Returns — IRR & MOIC (intro) — “★ G1 IRR”
- Private Equity · `private-equity.z2.2` Venture Capital Defined — “★ G1 IRR”
- Private Equity · `private-equity.z2.15` VC Economics & the Power Law — “★ G1 IRR”
- Private Equity · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G1 IRR/★ G2 MOIC.”
- Private Equity · `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “★ G1 IRR”
- Private Equity · `private-equity.z5.12` MOIC / Multiple of Money — “★ G1 IRR”
- Private Equity · `private-equity.z5.14` PME (Public Market Equivalent) — “★ G1 IRR”
- Real Estate · `real-estate.z1.4` The Four Return Drivers: Income, Appreciation, Leverage & Tax — “★G1 (levered IRR)”
- Real Estate · `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens) — “★G1 (IRR)”
- Real Estate · `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited) — “★G1 (IRR)”
- Real Estate · `real-estate.z5.4` Fund Returns & Benchmarking (inherited) — “★G1”
- Venture Capital · `venture-capital.z1.7` The J-Curve in Venture (inherited) — “★G1/G2/G3 (return metrics)”
- Venture Capital · `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “★G1”
- Venture Capital · `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “★G1/G2 (at this stage, impossible to compute — noted at depth layer).”
- Venture Capital · `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “★G1/G2/G3”

### `G34` Covenant — home: Private Equity

*A condition in a loan agreement that protects lenders and constrains the borrower.*

- Fixed Income · `fixed-income.z1.2` The Bond — “★ G34 covenant (the contract's teeth, lighter in bonds than loans)”
- Fixed Income · `fixed-income.z3.7` Corporate Bonds — “★ G34 (covenant contrast)”
- Fixed Income · `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond — “★ G74/★ G29/★ G34 (back-links — the ratio kit)”
- Investment Banking · `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin — “★ G34 covenant”
- Private Credit · `private-credit.z1.6` Why Borrowers Choose Private Credit — “★ G34 Covenant (the strings attached)”
- Private Credit · `private-credit.z1.7` Private Credit vs. the Broadly Syndicated Loan (BSL) Market — “★ G34 Covenant”
- Private Credit · `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “★ G34 Covenant”
- Private Credit · `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “★ G34 Covenant (*shared node — financial-covenant detail and the cov-lite debate are the credit nuance*)”
- Private Credit · `private-credit.z3.15` The Credit / Facility Agreement — “★ G34 Covenant”
- Private Credit · `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage — “★ G34 Covenant”
- Private Credit · `private-credit.z4.1` Portfolio Monitoring & Credit Surveillance — “★ G34 Covenant”
- Private Credit · `private-credit.z4.2` Covenant Compliance, Headroom & Amendments  (deepens ★ G34) — “★ G34 Covenant”
- Private Credit · `private-credit.z4.4` Default & Events of Default — “★ G34 Covenant”
- Private Equity · `private-equity.z2.26` Distressed Private Equity — “★ G34 Covenant”
- Private Equity · `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack — “★ G34 Covenant”
- Real Estate · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G34 (covenant — the breach trigger)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).”
- Financials (Sector) · `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “★G34”
- Information Technology (Sector) · `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “★G74/★G29/★G34”

### `G24` EBITDA — home: Private Equity

*Earnings before interest, taxes, depreciation & amortization — the cash-earnings proxy PE prices and lends against.*

- Asset Management · `asset-management.z2.7` Quality Investing — “★ G24 EBITDA / return-on-capital metrics”
- Hedge Funds · `hedge-funds.z3.1` Idea Generation & Sourcing — “★ G24 EBITDA / ★ G27 Multiples (screening primitives).”
- Investment Banking · `investment-banking.z3.3` Comparable Companies Analysis — “★ G24 EBITDA”
- Investment Banking · `investment-banking.z3.6` Unlevered Free Cash Flow — “★ G24 EBITDA”
- Private Credit · `private-credit.z1.5` The Middle Market — “★ G24 EBITDA (the unit of measure)”
- Private Credit · `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “★ G24 EBITDA”
- Private Credit · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G24 EBITDA”
- Private Credit · `private-credit.z3.5` EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24) — “★ G24 EBITDA (*shared node — the add-back controversy is the credit nuance*)”
- Private Equity · `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “★ G24 EBITDA”
- Private Equity · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G24 EBITDA”
- Private Equity · `private-equity.z3.4` Due Diligence — “★ G24 EBITDA (adjustments)”
- Private Equity · `private-equity.z3.8` Valuation Multiples — “★ G24 EBITDA”
- Real Estate · `real-estate.z3.2` Net Operating Income (NOI) — “★G24 EBITDA (the disambiguation — different metric, different purpose)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”

### `G69` Floating rate / Reference rate (SOFR) — home: Private Credit

*The base rate (SOFR, post-LIBOR) over which a loan's spread is set, usually with a floor — why private credit income rises with interest rates.*

- Asset Management · `asset-management.z2.8` Active Fixed Income — “★ G69 floating vs. fixed rate”
- Fixed Income · `fixed-income.z2.9` Duration & DV01 — “★ G69 floaters (the near-zero-duration case)”
- Fixed Income · `fixed-income.z3.5` The Money Market — “★ G69 SOFR (manufactured here — back-link)”
- Fixed Income · `fixed-income.z3.8` Floaters & Loans: the Floating-Rate Universe — “★ G69 (the home — back-link)”
- Fixed Income · `fixed-income.z5.2` Reference Rates: SOFR & the Post-LIBOR World — “★ G69 (the home — back-link; this is its market-side story)”
- Fixed Income · `fixed-income.z5.3` Repo & Secured Financing — “★ G69/Z5.2 (SOFR made from this)”
- Investment Banking · `investment-banking.z2.10` Debt Capital Markets Defined — “★ G69 floating rate/SOFR”
- Investment Banking · `investment-banking.z2.12` The Leveraged Debt Toolkit — “★ G69 SOFR”
- Macro & Economics · `macro-economics.z2.5` The Federal Funds Rate (the Policy Rate) — “★ G69 SOFR (tracks it — *back-link*, homed in Private Credit)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G69 SOFR (Private Credit)”
- Private Credit · `private-credit.z2.2` Direct Lending — “★ G69 Floating rate”
- Private Credit · `private-credit.z2.13` Infrastructure Debt — “★ G69 Floating vs. fixed”
- Private Credit · `private-credit.z3.7` Loan Pricing & Economics — “★ G69 Floating rate”
- Private Credit · `private-credit.z3.10` Spread, Reference Rates & Floors — “★ G69 Floating rate”
- Private Credit · `private-credit.z5.6` Yield & Income Metrics — “★ G69 Floating rate”
- Private Credit · `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21) — “★ G69 Floating rate”
- Real Estate · `real-estate.z3.3` The Cap Rate & Direct Capitalization — “★G69 (interest rates drive cap rates)”
- Real Estate · `real-estate.z3.8` The Commercial Mortgage & CMBS — “★G69 (SOFR/floating rate)”
- Financials (Sector) · `sector-financials.z2.2` Insurance: The Business That Gets Paid Before It Pays — “★G69 (the float / floating near-miss)”

### `G87` The valuation toolkit / "the three methodologies" — home: Investment Banking

*The banker's standard trio for valuing a company — comparable companies, precedent transactions, and DCF — run together because each checks the others.*

- Asset Management · `asset-management.z2.5` Value Investing — “★ G87 valuation toolkit”
- Asset Management · `asset-management.z3.3` Security Selection — The Active Thesis — “★ G87 valuation toolkit”
- Equity Research · `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map — “*(this is the hub node — it links outward to)* AM Z2.4 · HF Z3.1 · IB Z2.8 · IB Z3.x *(the toolkit's home)* · ★G87–G95 *(the inherited methods)* · ★G112”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Hedge Funds · `hedge-funds.z2.2` Long/Short Equity Defined — “★ G87 The valuation toolkit (used to find the longs and shorts).”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G87 The valuation toolkit”
- Investment Banking · `investment-banking.z1.1` What Is Investment Banking? — “★ G87 valuation toolkit”
- Investment Banking · `investment-banking.z1.8` The Pitch and the Mandate — “★ G87 valuation toolkit”
- Investment Banking · `investment-banking.z1.9` The Deal Team & the Analyst's Role — “★ G87 valuation toolkit.”
- Investment Banking · `investment-banking.z1.12` How IB Connects to PE and Private Credit — “★ G87 valuation toolkit.”
- Investment Banking · `investment-banking.z2.1` The Investment Banking Product Spectrum — “★ G87 valuation toolkit”
- Investment Banking · `investment-banking.z2.2` M&A Advisory Defined — “★ G87 valuation toolkit”
- Investment Banking · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G87 valuation toolkit”
- Investment Banking · `investment-banking.z3.10` The Pitch & Winning the Mandate — “★ G87 valuation toolkit.”
- Real Estate · `real-estate.z3.4` The Three Appraisal Approaches — “★G87 (IB's three methodologies — the structural parallel)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”

### `G28` Due diligence — home: Private Equity

*The systematic investigation of a target's business, finances, legal standing, and risks before committing.*

- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G28 Due diligence”
- Investment Banking · `investment-banking.z3.11` Due Diligence & the Data Room — “★ G28 due diligence (shared)”
- Private Credit · `private-credit.z3.1` The Credit Origination Funnel & Value Chain — “★ G28 Due diligence”
- Private Credit · `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “★ G28 Due diligence (*shared node — credit-underwriting nuance added here*)”
- Private Equity · `private-equity.z3.1` The PE Deal Funnel & Value Chain — “★ G28 Due diligence”
- Private Equity · `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “★ G28 Due diligence”
- Private Equity · `private-equity.z3.3` The Auction Process — “★ G28 Due diligence”
- Private Equity · `private-equity.z3.5` Due Diligence Areas — “★ G28 Due diligence”
- Private Equity · `private-equity.z3.16` PE Transaction Documentation — “★ G28 Due diligence”
- Private Equity · `private-equity.z3.17` Sale & Purchase Agreement (SPA) — “★ G28 Due diligence”
- Private Equity · `private-equity.z4.10` Responsible Investment & ESG — “★ G28 Due diligence (ESG DD)”
- Private Equity · `private-equity.z4.12` Exit Preparation / Exit Shaping — “★ G28 Due diligence (vendor DD)”
- Real Estate · `real-estate.z3.9` Real Estate Due Diligence (inherited) — “★G28 (due diligence — the inherited global framework)”
- Information Technology (Sector) · `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software — “★G28”
- Venture Capital · `venture-capital.z3.5` Venture Due Diligence (inherited) — “★G28 (the global, contributed by PE)”

### `G102` The IPO (issuer/process view) — home: Investment Banking

*A company's first sale of shares to the public — the registration, pricing, and allocation process a bank runs (distinct from G53, the PE exit view of the same event).*

- Asset Management · `asset-management.z1.9` Where Asset Management Sits on the Buy-Side — “★ G102 the IPO process (the demand side)”
- Equity Research · `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map — “★G113 *(the skill metrics)* · ★G102 the IPO *(where research and banking meet)*.”
- Investment Banking · `investment-banking.z2.7` Equity Capital Markets Defined — “★ G102 IPO process”
- Energy (Sector) · `sector-energy.z5.1` Oil & the State: NOCs, Petrostates & Energy Security — “Z3.3 (OPEC — NOCs coordinating supply) · macro-economics.z5.3 (current accounts — petrostate external balances) · macro-economics.z5.4 (sovereign risk — the petrostate as issuer) · ★G53 / ★G102 (the Aramco valuation footnote) · Z1.1 (the cast — NOCs named up front).”
- Information Technology (Sector) · `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between — “★G215/★G53/★G102 (the VC pipeline)”
- Venture Capital · `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map — “★G102 (the bank's IPO)”
- Venture Capital · `venture-capital.z2.4` Series C & Growth Rounds: Scaling the Business — “★G102”
- Venture Capital · `venture-capital.z2.7` Branch: Crossover & Growth-Stage Investing — “★G102 (the IPO the crossover investor is betting on)”
- Venture Capital · `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries — “★G102”
- Wealth Management · `wealth-management.z1.4` Client Segments & Channels — “★ G102 the IPO process (the liquidity event that creates clients)”
- Wealth Management · `wealth-management.z1.10` Where Wealth Management Sits Among the Modules — “★ G102 the IPO process (the client-creating event)”
- Wealth Management · `wealth-management.z3.4` Tax-Aware Implementation — “★ G102 the IPO process (the source of concentrated low-basis stock)”
- Wealth Management · `wealth-management.z4.4` Life Events & Estate Maintenance — “★ G102 the IPO process (a liquidity-event trigger)”

### `G91` WACC (Weighted Average Cost of Capital) — home: Investment Banking

*The blended after-tax cost of a company's debt and equity, weighted by capital structure — the discount rate that pairs with unlevered free cash flow.*

- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G91 WACC”
- Investment Banking · `investment-banking.z3.5` Discounted Cash Flow Analysis — “★ G91 WACC”
- Investment Banking · `investment-banking.z3.6` Unlevered Free Cash Flow — “★ G91 WACC (its partner)”
- Investment Banking · `investment-banking.z3.7` WACC & Terminal Value — “★ G91”
- Macro & Economics · `macro-economics.z2.6` The Risk-Free Rate & the Term Structure of Interest Rates — “★ G91 WACC (**closes the gap** — *back-link*, homed in IB)”
- Macro & Economics · `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge) — “★ G91 WACC (**homes the ERP/CAPM term** — *back-link*, IB)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G91 WACC (IB)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Financials (Sector) · `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “★G91”

### `G61` Recovery rate / Loss Given Default (LGD) — home: Private Credit

*How many cents on the dollar a lender recovers when a borrower defaults — driven by seniority, security, and enterprise value.*

- Asset Management · `asset-management.z2.8` Active Fixed Income — “★ G61 recovery/LGD”
- Fixed Income · `fixed-income.z4.1` Credit Risk in Traded Markets — “★ G61/★ G62/★ G60 (back-links — the homes)”
- Fixed Income · `fixed-income.z4.6` Default, Restructuring & Recovery in Public Markets — “★ G61/★ G62 (the statistics)”
- Fixed Income · `fixed-income.z4.7` The Credit Default Swap — “★ G61/★ G62 (what it prices)”
- Hedge Funds · `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- Investment Banking · `investment-banking.z2.14` Restructuring Advisory Defined — “★ G61 recovery/LGD (where the value lands)”
- Investment Banking · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G61 recovery/LGD”
- Private Credit · `private-credit.z1.15` Risk & Return Positioning of Private Credit — “★ G61 Recovery”
- Private Credit · `private-credit.z2.6` Distressed Debt & Special Situations — “★ G61 Recovery”
- Private Credit · `private-credit.z2.7` Loan-to-Own / Distressed-for-Control — “★ G61 Recovery.”
- Private Credit · `private-credit.z2.8` The Fulcrum Security — “★ G61 Recovery / LGD”
- Private Credit · `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28) — “★ G61 Recovery”
- Private Credit · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G61 Recovery.”
- Private Credit · `private-credit.z3.17` Internal Credit Rating & Risk Assessment — “★ G61 Recovery/LGD”
- Private Credit · `private-credit.z4.4` Default & Events of Default — “★ G61 Recovery.”
- Private Credit · `private-credit.z4.5` Workouts & Out-of-Court Restructuring — “★ G61 Recovery”
- Private Credit · `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “★ G61 Recovery”
- Private Credit · `private-credit.z4.9` Default Rates & Probability of Default — “★ G61 Recovery”
- Private Credit · `private-credit.z4.10` Credit Loss Rates & Loss Experience — “★ G61 Recovery”
- Private Credit · `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8) — “★ G61 Recovery”
- Real Estate · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G61 (recovery/LGD from the lender's view)”

### `G9` "2 and 20" — home: Private Equity

*The standard PE comp model: ~2% management fee + 20% of profits (carry) to the GP.*

- Asset Management · `asset-management.z1.2` The Buy-Side's Two Halves: Asset Management vs. Hedge Funds — “★ G9 "2 and 20"”
- Asset Management · `asset-management.z1.6` How Asset Managers Make Money: AUM-Based Fees & Scale — “★ G9 "2 and 20" (the contrast)”
- Asset Management · `asset-management.z5.1` The Asset Manager as a Business — “★ G9 "2 and 20" (the contrast model)”
- Hedge Funds · `hedge-funds.z1.2` The Origin: A.W. Jones & the Hedged Structure — “★ G9 "2 and 20" (here with the incentive-fee origin)”
- Hedge Funds · `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “★ G9 "2 and 20" (the shared PE node)”
- Hedge Funds · `hedge-funds.z5.5` The Fee Debate & Alignment — “★ G9 "2 and 20"”
- Private Credit · `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- Private Equity · `private-equity.z1.11` Management Fees — “★ G9 "2 and 20"”
- Private Equity · `private-equity.z1.13` Carried Interest — “★ G9 "2 and 20".”
- Private Equity · `private-equity.z5.17` Co-investment — “★ G9 Fund economics (fee reduction)”
- Private Equity · `private-equity.z5.18` LP Direct Investment ("Going Direct") — “★ G9 Fund economics”
- Venture Capital · `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “★G9”
- Wealth Management · `wealth-management.z1.4` Client Segments & Channels — “★ G9 "2 and 20" (the alternatives UHNW clients reach)”
- Wealth Management · `wealth-management.z1.10` Where Wealth Management Sits Among the Modules — “★ G9 "2 and 20" (alternatives in the wealth channel)”
- Wealth Management · `wealth-management.z2.7` Private Banking — “★ G9 "2 and 20" (the alternatives private banks distribute)”
- Wealth Management · `wealth-management.z2.8` The Family Office — “★ G9 "2 and 20" (the alternatives it accesses)”
- Wealth Management · `wealth-management.z3.3` Product & Manager Selection (for a Household) — “★ G9 "2 and 20" (alternatives for the wealthy)”
- Wealth Management · `wealth-management.z5.3` Distribution & Reaching Households — “★ G9 "2 and 20" (alternatives reaching the wealth channel)”
- Wealth Management · `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat — “★ G9 "2 and 20"”
- Wealth Management · `wealth-management.z5.5` Where Wealth Management Is Heading — “★ G9 "2 and 20" (alternatives democratizing)”

### `G7` LP (Limited Partner) — home: Private Equity

*A passive investor in the fund whose liability is capped at its committed capital.*

- Hedge Funds · `hedge-funds.z1.4` Fund Structure & Key Players — “★ G6 GP / ★ G7 LP (the PE nodes, reused)”
- Private Credit · `private-credit.z1.1` What Is Private Credit? — “★ G6 GP / ★ G7 LP”
- Private Credit · `private-credit.z1.2` Why Private Credit Exists: Bank Retrenchment & Disintermediation — “★ G7 LP (the yield-seeking capital).”
- Private Credit · `private-credit.z1.4` The Lender Ecosystem & Capital Sources — “★ G7 LP”
- Private Credit · `private-credit.z1.9` Business Development Companies (BDCs) — “★ G7 LP / retail access.”
- Private Credit · `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7) — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”
- Private Credit · `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6) — “★ G7 LP (shared)”
- Private Equity · `private-equity.z1.2` The PE Fund — “★ G7 LP”
- Private Equity · `private-equity.z1.3` Fund Structure & Key Players — “★ G7 LP”
- Private Equity · `private-equity.z1.20` The GP–LP Relationship (foundations) — “★ G7 LP”
- Private Equity · `private-equity.z5.6` LP Allocation to PE — “★ G7 LP (Z1)”
- Real Estate · `real-estate.z1.3` The Players — “★G7 LP”
- Real Estate · `real-estate.z2.7` The Sponsor & the JV — “★G6/★G7 (GP/LP — the same roles at deal level)”
- Venture Capital · `venture-capital.z1.1` What Is Venture Capital? — “★G7 LP”
- Venture Capital · `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup — “★G7”
- Venture Capital · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G7”
- Wealth Management · `wealth-management.z1.10` Where Wealth Management Sits Among the Modules — “★ G7 LP (the individual as ultimate LP)”
- Wealth Management · `wealth-management.z2.6` Generational Wealth Transfer & Philanthropy — “★ G7 LP (the family entity as an investor across generations)”

### `G70` Spread / Credit margin — home: Private Credit

*The fixed premium over the reference rate that compensates the lender for credit risk and illiquidity (e.g., SOFR + 550 bps).*

- Fixed Income · `fixed-income.z1.8` Public/Traded Credit vs. Private Credit (the Seam) — “★ G70 vs. ★ G277 (Part 1 spread callout)”
- Fixed Income · `fixed-income.z4.4` Bond Spreads: G, Z & OAS — “★ G70 (disambiguate_with — the loan spread)”
- Fixed Income · `fixed-income.z4.9` Credit Relative Value — “★ G277/★ G278/★ G70 (the three quotes traded against each other)”
- Investment Banking · `investment-banking.z2.12` The Leveraged Debt Toolkit — “★ G70 spread”
- Macro & Economics · `macro-economics.z4.1` The Credit Cycle — “★ G70 credit spread (*back-link*, Private Credit — the price of it)”
- Macro & Economics · `macro-economics.z4.8` Credit Spreads & the Price of Risk — “★ G70 credit spread (*back-link* — the same object, homed in Private Credit; here as macro signal)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G70 spread (Private Credit)”
- Private Credit · `private-credit.z1.12` How Private Lenders Make Money — “★ G70 Spread”
- Private Credit · `private-credit.z1.14` Floating Rate & the Income Profile — “★ G70 Spread”
- Private Credit · `private-credit.z3.7` Loan Pricing & Economics — “★ G70 Spread”
- Private Credit · `private-credit.z3.8` Original Issue Discount (OID) — “★ G70 Spread”
- Private Credit · `private-credit.z5.6` Yield & Income Metrics — “★ G70 Spread”
- Real Estate · `real-estate.z3.8` The Commercial Mortgage & CMBS — “★G70 (credit spread)”
- Energy (Sector) · `sector-energy.z2.3` Downstream: Refining & the Crack Spread — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).”

### `G94` Valuation football field — home: Investment Banking

*The summary chart stacking the value range from each methodology side by side, framing where a company is "worth" — the banker's headline output.*

- Equity Research · `equity-research.z1.2` The Research Product & the Five Outputs — “Z3.4 (model → ★G183) · Z3.6 (estimates → ★G184) · Z3.10 (target → ★G185) · Z3.11 (rating → ★G186) · Z3.12 (report → ★G182) · ★G94 the football field *(IB Z3.6 — how the valuation range is shown)*.”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Equity Research · `equity-research.z3.10` The Price Target — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- Equity Research · `equity-research.z3.12` Initiating Coverage — Publishing the Report — “Z3.9 (★G187 — the thesis the report carries) · Z3.10 (★G185) · Z3.11 (★G186) · Z4.1 (the note as the maintenance unit) · Z5.5 (★G200 — the certification and review) · Z1.8 (★G198 — distribution) · ★G94 football field *(IB — the valuation exhibit in the report)* · IB Z2.8 *(quiet-period silencing around the firm's deals)* · AM Z2.4 *(the client who reads it)*.”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G94 Football field”
- Investment Banking · `investment-banking.z1.8` The Pitch and the Mandate — “★ G94 football field”
- Investment Banking · `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A — “★ G94 football field.”
- Investment Banking · `investment-banking.z3.2` The Three Methodologies (overview) — “★ G94 football field”
- Investment Banking · `investment-banking.z3.9` The Valuation Football Field — “★ G94”
- Investment Banking · `investment-banking.z3.10` The Pitch & Winning the Mandate — “★ G94 football field”
- Investment Banking · `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion — “★ G94 football field”
- Real Estate · `real-estate.z3.4` The Three Appraisal Approaches — “★G94 (football field — the weighting/reconciliation parallel)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels

### `G25` Enterprise Value (EV) — home: Private Equity

*The value of the whole business — what you'd pay to own its operations free of its capital structure.*

- Investment Banking · `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “★ G25 EV”
- Private Credit · `private-credit.z2.8` The Fulcrum Security — “★ G25 Enterprise Value (*shared PE node — the valuation it rests on*)”
- Private Credit · `private-credit.z4.6` In-Court Restructuring & Bankruptcy (Chapter 11) — “★ G25 Enterprise Value (the valuation fight)”
- Private Credit · `private-credit.z4.8` Recovery Analysis & Loss Given Default — “★ G25 Enterprise Value.”
- Private Equity · `private-equity.z3.6` The Valuation Toolkit — “★ G25 EV”
- Private Equity · `private-equity.z3.8` Valuation Multiples — “★ G25 EV”
- Private Equity · `private-equity.z3.10` DCF & Cost of Capital — “★ G25 EV”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Financials (Sector) · `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “★G25”

### `G8` Management fee — home: Private Equity

*The annual fee (~1.3–2.5% of committed, then invested, capital) paid to the manager to run the fund.*

- Asset Management · `asset-management.z1.6` How Asset Managers Make Money: AUM-Based Fees & Scale — “★ G8 management fee (the PE/HF node, here as the *whole* fee not a base on top of carry)”
- Private Credit · `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10) — “★ G8 Management fee / ★ G9 "2 and 20" / ★ G10 Carried interest (*shared nodes — credit-fee nuance lives here*)”
- Private Equity · `private-equity.z1.6` Committed, Contributed & Invested Capital — “★ G8 Management fee”
- Private Equity · `private-equity.z1.10` Fund Economics: "2 and 20" — “★ G8 Management fee”
- Private Equity · `private-equity.z1.12` Other Fees & Fee Offsets — “★ G8 Management fee”
- Private Equity · `private-equity.z1.18` The J-curve — “★ G8 Management fee”
- Real Estate · `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens) — “★G8 (management fee)”
- Venture Capital · `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited) — “★G8”
- Wealth Management · `wealth-management.z1.8` How Advisors Get Paid: Fee Models — “★ G8 management fee (the *product* fee layered under the advice fee — the "fee on a fee" problem)”

### `G92` Unlevered Free Cash Flow (UFCF) — home: Investment Banking

*Cash flow from the core business available to all investors before financing — NOPAT + D&A ± change in working capital − CapEx; the numerator in a DCF.*

- Equity Research · `equity-research.z3.4` Building the Earnings Model — “Z3.2 (★G191 — the drivers) · Z3.5 (testing the model's accounting quality) · Z3.6 (★G184 — the model's output *is* the estimate) · Z3.7 (the model feeds the DCF, ★G90/G92) · ★G92 unlevered free cash flow *(IB Z3.4)* · PE Z3.x *(the LBO model — same engine)* · IB Z3.2 *(the deal model)* · Penman *(the financial-statement structure the model projects)*.”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Investment Banking · `investment-banking.z3.5` Discounted Cash Flow Analysis — “★ G92 UFCF”
- Investment Banking · `investment-banking.z3.6` Unlevered Free Cash Flow — “★ G92”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- Financials (Sector) · `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “★G92”
- Information Technology (Sector) · `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “★G92”

### `G74` Coverage ratios — home: Private Credit

*Tests of a borrower's ability to service debt from cash flow — interest coverage, fixed-charge coverage (FCCR), debt-service coverage (DSCR).*

- Fixed Income · `fixed-income.z4.8` The Credit Work: Analyzing a Corporate Bond — “★ G74/★ G29/★ G34 (back-links — the ratio kit)”
- Private Credit · `private-credit.z3.4` Credit Analysis: Cash Flow, Leverage & Coverage — “★ G74 Coverage ratios”
- Private Credit · `private-credit.z3.11` Financial Covenants  (deepens ★ G34) — “★ G74 Coverage ratios”
- Real Estate · `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited) — “★G74 (coverage ratios — inherited from PC, DSCR lives here)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).”
- Financials (Sector) · `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “★G74/★G29 (the negative seam)”
- Information Technology (Sector) · `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “★G74/★G29/★G34”

### `G93` Terminal value — home: Investment Banking

*The lump-sum value of a company's cash flows beyond the explicit forecast, via perpetuity-growth or an exit multiple — usually most of a DCF's value.*

- Asset Management · `asset-management.z2.6` Growth Investing — “★ G93 terminal value”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Investment Banking · `investment-banking.z3.5` Discounted Cash Flow Analysis — “★ G93 terminal value”
- Investment Banking · `investment-banking.z3.7` WACC & Terminal Value — “★ G93 terminal value”
- Real Estate · `real-estate.z3.5` The Pro Forma & the Reversion — “★G93 (terminal value → the reversion)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels

### `G95` Equity Value ↔ Enterprise Value bridge — home: Investment Banking

*The walk between what the whole business is worth (EV) and what the shareholders' stake is worth (equity value) — adding cash, subtracting debt and other claims.*

- Equity Research · `equity-research.z1.10` Where Equity Research Sits — The Cross-Module Map — “*(this is the hub node — it links outward to)* AM Z2.4 · HF Z3.1 · IB Z2.8 · IB Z3.x *(the toolkit's home)* · ★G87–G95 *(the inherited methods)* · ★G112”
- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Fixed Income · `fixed-income.z1.3` Why Issuers Borrow & Why Investors Lend — “★ G95 EV bridge (IB)”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G95 EV↔EqV bridge”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “sector-financials.z4.1 · sector-information-technology.z4.1 · sector-energy.z4.1 (the four-dialect chain — this node points to all three; no retrofit) · ★G310 (the cyclical discipline) · ★G87–★G95 / ★G24–★G27 / equity-research.z3.7–3.8 (the inherited toolkit) · venture-capital.z3.4 (the unit-economics vocabulary) · Z3.1 (comps — the algorithm's second term) · Z2.3 / Z3.4 (the fee stream & the brand — what's actually being valued).”
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels — “★G87–★G95 / ★G24–★G27 (the assumed toolkit) · ★G235 / real-estate.z5.3 (the NAV cousin) · sector-financials.z4.1 · sector-information-technology.z4.1 (the three valuation dialects) · ★G149 / asset-management.z2.5 (the value/cyclical style) · Z3.2 (capital discipline, the valuation regime).”
- Financials (Sector) · `sector-financials.z4.1` Valuing a Financial: Why the Normal Toolkit Breaks — “★G95”

### `G255` The credit cycle (Z4.1) — home: Macro & Economics

*The pro-cyclical expansion and contraction of lending, leverage, and credit availability — the macro engine behind deal volume, entry multiples, and default waves.*

- Fixed Income · `fixed-income.z1.9` A Bond's Life: Issue → Coupons → Maturity (or Default) — “★ G255 the credit cycle (the weather across the life)”
- Fixed Income · `fixed-income.z4.1` Credit Risk in Traded Markets — “★ G255 (the cycle)”
- Fixed Income · `fixed-income.z4.3` Investment Grade vs. High Yield (the Ratings Divide) — “★ G255 (HY as the cycle's amplifier).”
- Fixed Income · `fixed-income.z4.5` What Moves Spreads (the Spread Cycle) — “★ G255/★ G258 (back-links — the macro machinery)”
- Fixed Income · `fixed-income.z4.9` Credit Relative Value — “★ G255 (the cycle timing)”
- Macro & Economics · `macro-economics.z1.6` The Business Cycle — “★ G255 the credit cycle / ★ G256 the debt cycle (its financial drivers)”
- Macro & Economics · `macro-economics.z2.4` The Money Supply & Money Creation — “★ G255 the credit cycle (lending = money creation)”
- Macro & Economics · `macro-economics.z2.8` The Monetary Transmission Mechanism — “★ G255 the credit cycle (channel 3)”
- Macro & Economics · `macro-economics.z4.1` The Credit Cycle — “★ G255→Z4.3 Minsky & Z4.4 reflexivity (why it self-destructs)”
- Macro & Economics · `macro-economics.z4.2` The Debt Cycle (Short-Term, Long-Term & the Big Debt Cycle) — “★ G255 the credit cycle (its engine)”
- Macro & Economics · `macro-economics.z4.3` The Minsky Model of Financial Instability — “★ G255 the credit cycle (Minsky is its behavioral engine)”
- Macro & Economics · `macro-economics.z4.4` Reflexivity & the Credit–Collateral Loop (Soros) — “★ G255 the credit cycle (reflexivity is its perception-fundamental engine)”
- Macro & Economics · `macro-economics.z4.6` Financial Conditions (the Rate & Credit Environment) — “★ G255 the credit cycle (conditions *are* the credit cycle's current reading)”
- Macro & Economics · `macro-economics.z4.8` Credit Spreads & the Price of Risk — “★ G255 the credit cycle (spreads are its quantitative face)”
- Macro & Economics · `macro-economics.z4.9` The Lender of Last Resort — “★ G255 the credit cycle (the circuit-breaker on the downswing)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “★ G255 credit cycle”
- Macro & Economics · `macro-economics.z5.6` Financial Crises (the Taxonomy & Contagion) — “★ G255 the credit cycle & Z4.3 Minsky & Z4.4 reflexivity (the crisis anatomy)”
- Macro & Economics · `macro-economics.z5.7` Global Macro Investing — “and effectively *every* global in this module (rates ★ G247/★ G248, FX ★ G260, the cycle ★ G255/★ G258, crises ★ G263, the debt cycle ★ G256)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- Energy (Sector) · `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).”
- Energy (Sector) · `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote — “fixed-income.z4.8 (the mandatory handshake — FI's deferral completed) · fixed-income.z3.7 (which named "energy" in the market's geography) · Z2.1 / ★G305 (reserves — the asset the books and the loans both rest on) · ★G310 (mid-cycle inputs) · ★G255 / Z3.2 (the default canon) · private-credit.z2.13 (midstream's infrastructure-debt lender).”
- Financials (Sector) · `sector-financials.z3.2` Asset Quality: Are the Loans Actually Good? — “★G255 (the credit cycle — where the losses come from).”
- Financials (Sector) · `sector-financials.z5.2` Runs, Panics & the Cycle: Why Finance Fails the Way It Does — “★G255”

### `G33` Debt stack / Funding instruments — home: Private Equity

*The layered mix of debt instruments ranked by seniority and risk (senior → mezzanine → PIK).*

- Investment Banking · `investment-banking.z2.11` Leveraged Finance Defined — “★ G33 debt stack”
- Investment Banking · `investment-banking.z2.12` The Leveraged Debt Toolkit — “★ G33 debt stack”
- Investment Banking · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G33 debt stack.”
- Investment Banking · `investment-banking.z4.3` Managing the Financing — “★ G33 debt stack.”
- Private Credit · `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “★ G33 Debt stack (the PE-map node it deepens from the lender's side)”
- Private Credit · `private-credit.z2.4` Second Lien Loans — “★ G33 Debt stack”
- Private Credit · `private-credit.z2.5` Mezzanine Debt — “★ G33 Debt stack”
- Private Credit · `private-credit.z2.8` The Fulcrum Security — “★ G33 Debt stack”
- Private Credit · `private-credit.z2.16` Structured Credit & CLOs (as a strategy) — “★ G33 Debt stack”
- Private Credit · `private-credit.z3.6` Structuring the Facility — “★ G33 Debt stack”
- Private Credit · `private-credit.z3.12` Security, Collateral & Lien Priority — “★ G33 Debt stack”
- Private Credit · `private-credit.z3.16` The Intercreditor Agreement — “★ G33 Debt stack”
- Private Credit · `private-credit.z4.8` Recovery Analysis & Loss Given Default — “★ G33 Debt stack”
- Private Equity · `private-equity.z2.26` Distressed Private Equity — “★ G33 Debt stack”
- Private Equity · `private-equity.z3.15` Investment Structures & SPVs — “★ G33 Debt stack”
- Private Equity · `private-equity.z3.18` Buyout Debt Documentation & Covenants — “★ G33 Debt stack”
- Private Equity · `private-equity.z4.17` Dividend Recapitalization — “★ G33 Debt stack (Z3)”
- Real Estate · `real-estate.z3.6` The Capital Stack — “★G33 (debt stack)”
- Venture Capital · `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “★G33”

### `G2` MOIC / Multiple of Money — home: Private Equity

*The absolute multiple capital returns — total value ÷ capital invested (e.g., 2.5×); ignores time.*

- Hedge Funds · `hedge-funds.z1.5` How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)”
- Private Credit · `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)”
- Private Equity · `private-equity.z1.19` PE Returns — IRR & MOIC (intro) — “★ G2 MOIC”
- Private Equity · `private-equity.z2.2` Venture Capital Defined — “★ G2 MOIC”
- Private Equity · `private-equity.z2.15` VC Economics & the Power Law — “★ G2 MOIC”
- Private Equity · `private-equity.z2.23` Buyout Value Drivers & Returns — “★ G1 IRR/★ G2 MOIC.”
- Private Equity · `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “★ G2 MOIC”
- Private Equity · `private-equity.z5.11` IRR — “★ G2 MOIC”
- Private Equity · `private-equity.z5.13` DPI, RVPI & TVPI — “★ G2 MOIC”
- Real Estate · `real-estate.z1.4` The Four Return Drivers: Income, Appreciation, Leverage & Tax — “★G2 (equity multiple)”
- Real Estate · `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens) — “★G2 (equity multiple)”
- Real Estate · `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited) — “★G2 (equity multiple/MOIC)”
- Real Estate · `real-estate.z5.4` Fund Returns & Benchmarking (inherited) — “★G2”
- Venture Capital · `venture-capital.z1.7` The J-Curve in Venture (inherited) — “★G1/G2/G3 (return metrics)”
- Venture Capital · `venture-capital.z1.9` Venture Returns: IRR, MOIC, DPI/TVPI (inherited) — “★G2”
- Venture Capital · `venture-capital.z2.2` Pre-Seed & Seed: The Earliest Capital — “★G1/G2 (at this stage, impossible to compute — noted at depth layer).”
- Venture Capital · `venture-capital.z4.5` The Venture Markup & Mark-to-Market — “★G1/G2/G3”

### `G58` Yield — home: Private Credit

*A loan's income return — cash coupon plus fees, expressed as cash yield, yield-to-maturity, or yield-to-3-year (assuming early take-out); credit's headline number, the way IRR is PE's.*

- Asset Management · `asset-management.z2.8` Active Fixed Income — “★ G58 yield”
- Fixed Income · `fixed-income.z1.8` Public/Traded Credit vs. Private Credit (the Seam) — “★ G58 vs. ★ G265 (Part 1 yield callout)”
- Fixed Income · `fixed-income.z2.5` The Many Meanings of Yield — “★ G58 (disambiguate_with — the paired yield)”
- Macro & Economics · `macro-economics.z1.5` Real vs. Nominal — “★ G253 the price indices (how the adjustment is made). Across the graph: every return metric (IRR G1, yield G58, cap rate G219) has a real-vs-nominal reading the app should surface.”
- Private Credit · `private-credit.z1.14` Floating Rate & the Income Profile — “★ G58 Yield.”
- Private Credit · `private-credit.z1.15` Risk & Return Positioning of Private Credit — “★ G58 Yield”
- Private Credit · `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4) — “★ G58 Yield”
- Private Credit · `private-credit.z3.7` Loan Pricing & Economics — “★ G58 Yield”
- Private Credit · `private-credit.z3.8` Original Issue Discount (OID) — “★ G58 Yield”
- Private Credit · `private-credit.z3.9` Call Protection & Prepayment Economics — “★ G58 Yield”
- Private Credit · `private-credit.z3.10` Spread, Reference Rates & Floors — “★ G58 Yield”
- Private Credit · `private-credit.z4.10` Credit Loss Rates & Loss Experience — “★ G58 Yield”
- Private Credit · `private-credit.z5.5` Performance Measurement in Private Credit  (deepens ★ G1/★ G2) — “★ G58 Yield”
- Private Credit · `private-credit.z5.7` The Cliffwater Direct Lending Index (CDLI) — “★ G58 Yield”
- Private Credit · `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6) — “★ G58 Yield”
- Real Estate · `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited) — “★G58 (debt yield — the return metric for the lender)”

### `G78` Security & collateral / Lien priority — home: Private Credit

*The assets pledged to a lender and the rank of its claim — first lien, second lien, unsecured — which sets who gets paid first in a default.*

- Fixed Income · `fixed-income.z3.7` Corporate Bonds — “★ G78 (back-link — seniority)”
- Fixed Income · `fixed-income.z4.6` Default, Restructuring & Recovery in Public Markets — “★ G81/★ G82/★ G78 (back-links — the private process)”
- Hedge Funds · `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- Investment Banking · `investment-banking.z2.13` Syndication, Covenants & Documentation in LevFin — “★ G78 security/lien”
- Investment Banking · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G78 lien priority”
- Private Credit · `private-credit.z1.13` Seniority, Security & the Capital Structure ★ GLOBAL (part of G78) — “★ G78 Security/lien priority”
- Private Credit · `private-credit.z2.1` The Private Credit Strategy Spectrum — “★ G78 Seniority”
- Private Credit · `private-credit.z2.2` Direct Lending — “★ G78 Seniority”
- Private Credit · `private-credit.z2.4` Second Lien Loans — “★ G78 Lien priority”
- Private Credit · `private-credit.z2.9` Specialty Finance — “★ G78 Security.”
- Private Credit · `private-credit.z2.10` Asset-Based Lending (ABL) — “★ G78 Security. ## Branch 2E — Sector & Specialist Credit”
- Private Credit · `private-credit.z2.12` Real Estate Debt / CRE Lending — “★ G78 Security”
- Private Credit · `private-credit.z3.13` The Borrowing Base (ABL structuring) — “★ G78 Security”
- Private Credit · `private-credit.z3.16` The Intercreditor Agreement — “★ G78 Security”
- Real Estate · `real-estate.z3.6` The Capital Stack — “★G78 (lien priority)”
- Real Estate · `real-estate.z3.8` The Commercial Mortgage & CMBS — “★G78 (lien priority — the mortgage has first-lien position)”

### `G42` Dilution — home: Private Equity

*The drop in existing owners' percentage stake when new shares are issued.*

- Investment Banking · `investment-banking.z2.4` Accretion / Dilution & the Merger Model — “★ G42 dilution”
- Investment Banking · `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products — “★ G42 dilution”
- Investment Banking · `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge — “★ G42 dilution”
- Private Equity · `private-equity.z2.5` The VC Investment Process — “★ G42 Dilution”
- Private Equity · `private-equity.z2.6` Funding in Rounds & Staged Financing — “★ G42 Dilution”
- Private Equity · `private-equity.z2.10` Anti-dilution Provisions — “★ G42 Dilution”
- Private Equity · `private-equity.z2.11` Capitalization Table (Cap Table) — “★ G42 Dilution”
- Private Equity · `private-equity.z2.12` Pre-money / Post-money Valuation — “★ G42 Dilution”
- Private Equity · `private-equity.z2.14` ESOP & Employee Equity — “★ G42 Dilution”
- Energy (Sector) · `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know — “★G127 · ★G237 · ★G232 · ★G255 (the four inherited engines this node runs on) · macro-economics.z3.7 (one-way — giving the demand-shock canon its supply-side counterpart) · ★G42 (buybacks — the capital-returns regime) · Z2.4 (the cycle, amplified through services) · hedge-funds.z2.5 (who trades it).”
- Information Technology (Sector) · `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “★G42”
- Venture Capital · `venture-capital.z2.1` The Funding Stages & the Round — “★G42.”
- Venture Capital · `venture-capital.z3.7` Pre-Money & Post-Money Valuation — “★G42 (dilution)”
- Venture Capital · `venture-capital.z3.8` The Cap Table & Dilution (inherited, venture lens) — “★G42”
- Venture Capital · `venture-capital.z3.9` The Option Pool & the Pre-Money Shuffle — “★G42 (dilution)”

### `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) — home: Fixed Income

*The extra yield a bond offers over the Treasury curve — measured against a point (G), the whole curve (Z), or net of embedded options (OAS) — the market's running price of credit risk.*

- Fixed Income · `fixed-income.z1.8` Public/Traded Credit vs. Private Credit (the Seam) — “★ G70 vs. ★ G277 (Part 1 spread callout)”
- Fixed Income · `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion — “★ G248 + ★ G277 (the two components of yield)”
- Fixed Income · `fixed-income.z2.11` Hedging & Immunization Logic — “★ G277 (the residual this isolates). GAP: key-rate”
- Fixed Income · `fixed-income.z3.7` Corporate Bonds — “★ G275/★ G276/★ G277 (Zone 4's machinery applied to these)”
- Fixed Income · `fixed-income.z3.8` Floaters & Loans: the Floating-Rate Universe — “★ G277 (the spread exposure that remains)”
- Fixed Income · `fixed-income.z3.9` Callable, Putable & Convertible: Embedded Options — “★ G277 (OAS — the proper strip)”
- Fixed Income · `fixed-income.z3.11` Agency MBS & Prepayment — “★ G277 (OAS as the honest spread)”
- Fixed Income · `fixed-income.z3.12` Emerging Market Debt — “★ G277 (external spreads)”
- Fixed Income · `fixed-income.z4.1` Credit Risk in Traded Markets — “★ G277 (the measurement)”
- Fixed Income · `fixed-income.z4.7` The Credit Default Swap — “★ G277 (the cash-market quote — the basis pair)”
- Fixed Income · `fixed-income.z4.9` Credit Relative Value — “★ G277/★ G278/★ G70 (the three quotes traded against each other)”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote — “fixed-income.z4.8 (the D4 handshake — weighted back-link, in-node) · ★G74 / ★G34 / ★G275 / ★G276 / ★G277 (the credit interface) · ★G76 (the borrowing base) · real-estate.z2.2 (the landlord's side of the lease) · Z3.2 (inventory & the reserves) · Z2.3 (franchise economics, now in the statements) · Z4.1 (the fee stream this reading feeds).”
- Energy (Sector) · `sector-energy.z2.3` Downstream: Refining & the Crack Spread — “★G70 · ★G277 · ★G286 (disambiguation — the "spread" family) · Z1.1 (the chain's downstream link) · Z2.1 (crude is upstream's product and downstream's cost — the inverse-exposure hinge) · Z5.2 (renewable diesel).”
- Financials (Sector) · `sector-financials.z4.2` The Credit Lens: Sizing Up a Bank as a Borrower — “★G277”
- Information Technology (Sector) · `sector-information-technology.z4.2` Reading a Tech 10-K: SBC, RPO & the Credit Footnote — “★G274–★G277”

### `G6` GP (General Partner) — home: Private Equity

*The fund's manager — makes all investment decisions, owes a fiduciary duty to LPs, and bears unlimited liability.*

- Hedge Funds · `hedge-funds.z1.4` Fund Structure & Key Players — “★ G6 GP / ★ G7 LP (the PE nodes, reused)”
- Private Credit · `private-credit.z1.1` What Is Private Credit? — “★ G6 GP / ★ G7 LP”
- Private Credit · `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7) — “★ G6 GP / ★ G7 LP / ★ G20 LPA (*shared nodes — credit nuance added here*)”
- Private Equity · `private-equity.z1.2` The PE Fund — “★ G6 GP”
- Private Equity · `private-equity.z1.3` Fund Structure & Key Players — “★ G6 GP”
- Private Equity · `private-equity.z1.9` Blind Pool — “★ G6 GP”
- Private Equity · `private-equity.z1.20` The GP–LP Relationship (foundations) — “★ G6 GP”
- Private Equity · `private-equity.z5.20` Listed Private Equity — “★ G6 GP”
- Real Estate · `real-estate.z2.7` The Sponsor & the JV — “★G6/★G7 (GP/LP — the same roles at deal level)”
- Venture Capital · `venture-capital.z1.1` What Is Venture Capital? — “★G6 GP”
- Venture Capital · `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup — “★G6”
- Venture Capital · `venture-capital.z1.5` The Venture Fund Structure (inherited from PE) — “★G6”

### `G62` Default rate / Probability of Default (PD) — home: Private Credit

*The share of borrowers that breach or fail to pay over a period — distinct from loss, since a default with full recovery costs nothing.*

- Asset Management · `asset-management.z2.8` Active Fixed Income — “★ G62 default/PD”
- Fixed Income · `fixed-income.z4.1` Credit Risk in Traded Markets — “★ G61/★ G62/★ G60 (back-links — the homes)”
- Fixed Income · `fixed-income.z4.6` Default, Restructuring & Recovery in Public Markets — “★ G61/★ G62 (the statistics)”
- Fixed Income · `fixed-income.z4.7` The Credit Default Swap — “★ G61/★ G62 (what it prices)”
- Hedge Funds · `hedge-funds.z2.6` Merger (Risk) Arbitrage — “★ G62 Default/PD-style probability thinking (deal-break odds)”
- Hedge Funds · `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- Investment Banking · `investment-banking.z2.15` Restructuring Analytics & the Distressed Toolkit — “★ G62 default/PD”
- Private Credit · `private-credit.z3.17` Internal Credit Rating & Risk Assessment — “★ G62 Default/PD”
- Private Credit · `private-credit.z4.3` Risk-Rating Migration & the Watch-List — “★ G62 Default/PD”
- Private Credit · `private-credit.z4.8` Recovery Analysis & Loss Given Default — “★ G62 Default/PD”
- Private Credit · `private-credit.z4.10` Credit Loss Rates & Loss Experience — “★ G62 Default”
- Private Credit · `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side) — “★ G62 Default (diversifying it away)”

### `G83` Sell-side vs. buy-side — home: Investment Banking

*The two sides of every Wall Street transaction — the sell-side (banks, brokers) that advises, structures, and distributes, versus the buy-side (PE, hedge funds, asset managers) that invests; the line that defines a banking career.*

- Asset Management · `asset-management.z1.1` What Is Asset Management? — “IB Z1.3 (★ G83 the sell-side that serves it)”
- Asset Management · `asset-management.z1.9` Where Asset Management Sits on the Buy-Side — “★ G83 sell-side/buy-side”
- Equity Research · `equity-research.z1.7` How Research Is Paid For — “Z1.8 (★G198 — commissions flow through the trading desk) · Z5.2 (the economics in depth) · Z5.4 (★G199 — unbundling as a conflict remedy) · Z2.6 (★G195 — independents as beneficiaries) · ★G83 sell-side/buy-side *(the payment crosses this divide)* · AM Z5.x *(the manager's cost base that research budgets sit in)*.”
- Equity Research · `equity-research.z1.9` The Regulatory & Conflict Frame — “Z3.3 (★G190 vs. MNPI) · Z5.4 (★G199) · Z5.5 (★G200) · IB Z1.10 *(the information wall)* · IB Z2.8 *(the IPO quiet period)* · ★G83 *(the conflict lives at the sell-side/banking seam)*.”
- Equity Research · `equity-research.z2.4` Branch — Sell-Side Research — “Z1.3 (★G83) · Z3.x *(the full process, written sell-side)* · Z3.11 (the buy-rating bias) · Z5.1 (★G196 — the franchise this builds) · Z5.4 (★G199 — the conflict) · IB Z1.2 *(sell-side origin)* · ★G197 *(how it's paid)*.”
- Equity Research · `equity-research.z2.5` Branch — Buy-Side Research — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- Equity Research · `equity-research.z2.6` Branch — Independent & Alternative Research — “Z1.3 (★G83) · Z3.3 (★G190 — alt-data as industrialized channel checks) · Z5.2 (★G197 — independents as unbundling beneficiaries) · Z5.7 (the AI/alt-data future) · HF Z3.x *(quant and data-driven hedge funds as the core buyers of alt-data)* · ★G125 market efficiency *(AM — alt-data compresses the inefficiency the edge feeds on)*.”
- Hedge Funds · `hedge-funds.z1.6` Prime Brokerage & the Financing Plumbing — “★ G83 Sell-side/buy-side (the prime is the sell-side serving the buy-side)”
- Hedge Funds · `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit — “★ G83 Sell-side/buy-side”
- Investment Banking · `investment-banking.z1.1` What Is Investment Banking? — “Z1.3 (★ G83 sell-side/buy-side)”
- Investment Banking · `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit — “★ G83 sell-side/buy-side.”
- Venture Capital · `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel — “★G83 (sell-side vs. buy-side)”

### `G89` Precedent transactions analysis ("deal comps") — home: Investment Banking

*Valuing a company off the multiples paid in prior M&A deals for similar companies — relative valuation that bakes in a control premium.*

- Equity Research · `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.6 (★G184 — estimates feed the valuation) · Z3.8 (intrinsic vs. relative) · Z3.10 (★G185 — the toolkit's output) · ★G87 three methodologies *(IB Z3.1)* · ★G88 comps *(IB Z3.2)* · ★G89 precedents *(IB Z3.3)* · ★G90 DCF *(IB Z3.4)* · ★G91 WACC · ★G92 UFCF · ★G93 terminal value · ★G94 football field *(IB Z3.6)* · ★G95 EV↔equity bridge · Koller *(ROIC → value)*.”
- Hedge Funds · `hedge-funds.z3.2` Fundamental Research & Valuation — “★ G89 Precedents”
- Investment Banking · `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A — “★ G89 precedent transactions (premiums embedded)”
- Investment Banking · `investment-banking.z3.2` The Three Methodologies (overview) — “★ G89 precedents”
- Investment Banking · `investment-banking.z3.3` Comparable Companies Analysis — “★ G89 precedents (the contrast)”
- Investment Banking · `investment-banking.z3.4` Precedent Transactions Analysis — “★ G89”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric — “★G88 / ★G89 (disambiguation — the other "comps") · ★G191 / ★G192 / ★G193 (the critical-factors & KPI-before-EPS machinery this instantiates) · equity-research.z2.3 (the contrast, closed) · Z2.3 (RevPAR — the lodging cousin) · Z4.1 (comps as the growth algorithm's second term).”
- Consumer Discretionary (Sector) · `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- Energy (Sector) · `sector-energy.z4.1` Valuing an Energy Company: Normalize the Cycle, Value the Barrels

### `G53` IPO (as exit) — home: Private Equity

*Listing the company publicly to sell the stake down over time.*

- Investment Banking · `investment-banking.z2.8` The IPO (Issuer & Process View) — “★ G53 IPO as exit (cross-link)”
- Private Equity · `private-equity.z4.11` Exit — “★ G53 IPO”
- Private Equity · `private-equity.z4.12` Exit Preparation / Exit Shaping — “★ G53 IPO”
- Private Equity · `private-equity.z5.20` Listed Private Equity — “★ G53 IPO.”
- Energy (Sector) · `sector-energy.z5.1` Oil & the State: NOCs, Petrostates & Energy Security — “Z3.3 (OPEC — NOCs coordinating supply) · macro-economics.z5.3 (current accounts — petrostate external balances) · macro-economics.z5.4 (sovereign risk — the petrostate as issuer) · ★G53 / ★G102 (the Aramco valuation footnote) · Z1.1 (the cast — NOCs named up front).”
- Information Technology (Sector) · `sector-information-technology.z1.1` What the Tech Sector Sells: Code, Chips & the People In Between — “★G215/★G53/★G102 (the VC pipeline)”
- Venture Capital · `venture-capital.z1.10` Where Venture Capital Sits — The Cross-Module Map — “★G53 (exit)”
- Venture Capital · `venture-capital.z5.2` Exit Routes: IPO, M&A & Secondaries — “★G53”

### `G37` Preferred equity — home: Private Equity

*Shares that rank ahead of common stock for distributions and carry special rights.*

- Investment Banking · `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products — “★ G37 preferred equity”
- Private Credit · `private-credit.z2.15` Opportunistic & Capital-Solutions Credit — “★ G37 Preferred equity (shared)”
- Private Equity · `private-equity.z2.7` VC Term Sheet — Economic Terms ★ GLOBAL (part of G46) — “★ G37 Preferred equity”
- Private Equity · `private-equity.z2.9` Liquidation Preference — “★ G37 Preferred equity”
- Real Estate · `real-estate.z3.6` The Capital Stack — “★G37 (preferred equity)”
- Venture Capital · `venture-capital.z2.1` The Funding Stages & the Round — “★G37”
- Venture Capital · `venture-capital.z3.10` Economic Terms: Liquidation Preference & the Stack (inherited) — “★G37”

### `G81` Workout / Out-of-court restructuring — home: Private Credit

*The negotiated repair of a troubled loan outside bankruptcy — forbearance, amend-and-extend, new money, or debt-for-equity.*

- Fixed Income · `fixed-income.z4.6` Default, Restructuring & Recovery in Public Markets — “★ G81/★ G82/★ G78 (back-links — the private process)”
- Hedge Funds · `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds — “★ G61/★ G62/★ G78/★ G79/★ G81/★ G82 (the reused credit nodes)”
- Investment Banking · `investment-banking.z2.14` Restructuring Advisory Defined — “★ G81 workout.”
- Investment Banking · `investment-banking.z4.6` When Deals Break or Restructure — “★ G81 workout.”
- Private Credit · `private-credit.z2.6` Distressed Debt & Special Situations — “★ G81 Workout”
- Private Credit · `private-credit.z2.15` Opportunistic & Capital-Solutions Credit — “★ G81 Workout”
- Real Estate · `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress — “★G81 (workout — the out-of-court resolution)”

### `G124` Second-level thinking — home: Hedge Funds

*Marks's idea that superior returns require thinking differently and better than the consensus — not "this is a good company" but "this is better than the market thinks, and that view isn't yet priced."*

- Asset Management · `asset-management.z1.8` Market Efficiency & Why Most Active Managers Lag — “★ G124 second-level thinking”
- Asset Management · `asset-management.z2.5` Value Investing — “★ G124 second-level thinking”
- Asset Management · `asset-management.z2.7` Quality Investing — “★ G124 second-level thinking”
- Asset Management · `asset-management.z3.3` Security Selection — The Active Thesis — “★ G124 second-level thinking”
- Asset Management · `asset-management.z3.6` Rebalancing — “★ G124 second-level thinking.”
- Asset Management · `asset-management.z4.1` Rebalancing Discipline — “★ G124 second-level thinking.”
- Asset Management · `asset-management.z4.5` Navigating Cycles as a Long-Horizon Holder — “★ G124 second-level thinking”
- Equity Research · `equity-research.z1.5` The Analyst's Workflow — The Five Tasks — “Z3.2 (task 1 → ★G191) · Z3.4 (task 2 → ★G183) · Z3.7 (task 3 valuation) · Z3.11 (task 4 → ★G186) · Z3.12 (task 5 → ★G182) · ★G114 breadth *(HF — applying the process across the coverage universe)* · ★G124 second-level thinking *(HF Z3.2 — what "find where consensus is wrong" demands cognitively)*.”
- Equity Research · `equity-research.z2.5` Branch — Buy-Side Research — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- Equity Research · `equity-research.z3.2` Identifying the Critical Factors — “Z1.5 (task 1) · Z2.3 (sector frameworks — factors differ by sector) · Z3.3 (★G190 — checking the factors) · Z3.4 (the factors become the model's key drivers) · Z3.6 (★G184 — the estimate *is* the forecast of the critical factor) · ★G124 second-level thinking *(HF Z3.2)* · ★G136 the edge *(HF Z5.1)* · HF Z3.2 *(the buy-side's identical hunt for the variant driver)*.”
- Equity Research · `equity-research.z3.9` Forming the Thesis — “Z3.2 (★G191 — the thesis rests on the factors) · Z3.6 (★G184 — the estimate is the thesis quantified) · Z3.8 (the thesis as disciplined story) · Z3.10 (★G185 — the thesis yields the target) · Z3.11 (★G186 — the thesis yields the rating) · ★G121 the internal thesis *(HF Z3 — the unpublished twin)* · ★G124 second-level thinking *(HF Z3.2)* · ★G136 the edge *(HF Z5.1)* · PE Z3.x *(the investment thesis in a deal memo)*.”
- Equity Research · `equity-research.z4.3` Earnings Surprises & Company Guidance — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- Hedge Funds · `hedge-funds.z1.9` Market Efficiency & Its Limits — What Hedge Funds Bet Against — “★ G124 Second-level thinking”
- Hedge Funds · `hedge-funds.z2.1` The Hedge Fund Strategy Spectrum — “★ G124 Second-level thinking. ## Branch 2A — Long/Short Equity (the flagship)”
- Hedge Funds · `hedge-funds.z2.2` Long/Short Equity Defined — “★ G124 Second-level thinking”
- Hedge Funds · `hedge-funds.z2.3` Pairs Trades & Relative Value — “★ G124 Pairs/relative value (this node)”
- Hedge Funds · `hedge-funds.z2.7` Activist Investing — “★ G124 Second-level thinking”
- Hedge Funds · `hedge-funds.z3.3` The Investment Thesis: Variant Perception & Catalyst — “★ G124 Second-level thinking”
- Hedge Funds · `hedge-funds.z3.7` Conviction, Asymmetry & the Big Bet — “★ G124 Second-level thinking”
- Hedge Funds · `hedge-funds.z4.2` Monitoring Theses & Catalysts — “★ G124 Second-level thinking”
- Wealth Management · `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching — “★ G124 second-level thinking / ★ G127 cycles (the behavioral terrain)”

### `G4` J-curve — home: Private Equity

*The shape of an LP's cumulative net cash flow — negative early (fees + drawdowns), turning positive as exits return capital.*

- Macro & Economics · `macro-economics.z1.7` Recession & Depression — “**PE/VC** (the J-curve G4 and exit windows shift)”
- Macro & Economics · `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations — “Z4.8 spreads. *Downstream (back-links into the role modules):* ★ G4 J-curve (PE)”
- Private Credit · `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4) — “★ G4 J-curve (*the canonical node — credit adds the "flat J-curve" contrast*)”
- Private Credit · `private-credit.z2.14` NAV Lending & Fund Finance — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)”
- Private Equity · `private-equity.z1.4` The PE Fund Lifecycle (10+2) — “★ G4 J-curve”
- Private Equity · `private-equity.z1.5` Capital Calls & Drawdowns — “★ G4 J-curve”
- Private Equity · `private-equity.z1.6` Committed, Contributed & Invested Capital — “★ G4 J-curve.”
- Private Equity · `private-equity.z1.19` PE Returns — IRR & MOIC (intro) — “★ G4 J-curve.”
- Private Equity · `private-equity.z5.6` LP Allocation to PE — “★ G4 J-curve.”
- Private Equity · `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing — “★ G4 J-curve”
- Private Equity · `private-equity.z5.9` Managing an Existing PE Portfolio — “★ G4 J-curve”
- Private Equity · `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “★ G4 J-curve”
- Private Equity · `private-equity.z5.11` IRR — “★ G4 J-curve”
- Private Equity · `private-equity.z5.13` DPI, RVPI & TVPI — “★ G4 J-curve”
- Private Equity · `private-equity.z5.19` PE Secondaries — “★ G15 Capital call / ★ G4 J-curve (liquidity)”
- Private Equity · `private-equity.z5.21` PE Risk Management — “★ G4 J-curve”
- Venture Capital · `venture-capital.z1.7` The J-Curve in Venture (inherited) — “PE Z1.18 (★G4)”
- Venture Capital · `venture-capital.z5.1` The Exit: Why Everything Points Here — “★G4 (J-curve).”

## 4. The interest-rate family across the system — INFERRED selection, DERIVED counts

Concepts whose name contains rate-related vocabulary (`rate$`, `rates$`, `yield`, `spread`, `curve`, `coupon`, `discount`, `sofr`, `libor`, `fed$`, `federal funds`, `monetary`, `inflation`, `duration`, `convexity`, `term premium`), with the modules that use them:

| Concept | Home | Used by modules |
|---|---|---|
| G90 Discounted Cash Flow (DCF) | Investment Banking | Asset Management, Consumer Discretionary (Sector), Energy (Sector), Equity Research, Fixed Income, Hedge Funds, Information Technology (Sector), Investment Banking, Real Estate |
| G1 IRR (Internal Rate of Return) | Private Equity | Fixed Income, Hedge Funds, Investment Banking, Macro & Economics, Private Credit, Private Equity, Real Estate, Venture Capital |
| G69 Floating rate / Reference rate (SOFR) | Private Credit | Asset Management, Financials (Sector), Fixed Income, Investment Banking, Macro & Economics, Private Credit, Real Estate |
| G61 Recovery rate / Loss Given Default (LGD) | Private Credit | Asset Management, Fixed Income, Hedge Funds, Investment Banking, Private Credit, Real Estate |
| G70 Spread / Credit margin | Private Credit | Energy (Sector), Fixed Income, Investment Banking, Macro & Economics, Private Credit, Real Estate |
| G58 Yield | Private Credit | Asset Management, Fixed Income, Macro & Economics, Private Credit, Real Estate |
| G277 Bond spreads (G-spread, Z-spread, OAS) (Z4.4) | Fixed Income | Consumer Discretionary (Sector), Energy (Sector), Financials (Sector), Fixed Income, Information Technology (Sector) |
| G62 Default rate / Probability of Default (PD) | Private Credit | Asset Management, Fixed Income, Hedge Funds, Investment Banking, Private Credit |
| G4 J-curve | Private Equity | Macro & Economics, Private Credit, Private Equity, Venture Capital |
| G12 Hurdle rate / Preferred return | Private Equity | Private Credit, Private Equity, Real Estate, Venture Capital |
| G275 Investment grade vs. high yield (the ratings divide) (Z4.3) | Fixed Income | Consumer Discretionary (Sector), Financials (Sector), Fixed Income, Information Technology (Sector) |
| G257 The yield curve & its shape (the inversion signal) (Z4.5) | Macro & Economics | Financials (Sector), Fixed Income, Macro & Economics |
| G259 The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) | Macro & Economics | Fixed Income, Information Technology (Sector), Macro & Economics |
| G103 The underwriting spread / gross spread | Investment Banking | Financials (Sector), Fixed Income, Investment Banking |
| G71 Original Issue Discount (OID) | Private Credit | Fixed Income, Investment Banking, Private Credit |
| G247 The federal funds rate (the policy rate) (Z2.5) | Macro & Economics | Fixed Income, Macro & Economics |
| G248 The risk-free rate & the term structure of interest rates (Z2.6) | Macro & Economics | Fixed Income, Macro & Economics |
| G252 Inflation & deflation (Z3.1) | Macro & Economics | Fixed Income, Macro & Economics |
| G219 The capitalization rate (cap rate) & direct capitalization | Real Estate | Macro & Economics, Real Estate |
| G258 Financial conditions (the rate & credit environment) (Z4.6) | Macro & Economics | Fixed Income, Macro & Economics |
| G260 Exchange rates & currencies (Z5.1) | Macro & Economics | Fixed Income, Macro & Economics |
| G250 The monetary transmission mechanism (Z2.8) | Macro & Economics | Fixed Income, Macro & Economics |
| G249 The real vs. nominal interest rate (the Fisher relation) (Z2.7) | Macro & Economics | Fixed Income, Macro & Economics |
| G60 Credit loss rate | Private Credit | Fixed Income, Private Credit |
| G170 The 4% rule / safe withdrawal rate | Wealth Management | Fixed Income, Wealth Management |
| G245 Monetary policy (Z2.3) | Macro & Economics | Macro & Economics |
| G254 The Phillips curve (the inflation–unemployment tradeoff) (Z3.4) | Macro & Economics | Macro & Economics |
| G267 Duration (& DV01) (Z2.9) | Fixed Income | Fixed Income |
| G265 Yield to maturity (& the meanings of yield) (Z2.5) | Fixed Income | Fixed Income |
| G268 Convexity (Z2.10) | Fixed Income | Fixed Income |
| G214 Burn rate & runway | Venture Capital | Venture Capital |
| G269 Spot, forward & par rates (the curve toolkit) (Z2.7) | Fixed Income | Fixed Income |
| G271 TIPS & inflation-linked bonds (Z3.3) | Fixed Income | Fixed Income |
| G266 Bond pricing & the price–yield inversion (Z2.2) | Fixed Income | Fixed Income |
| G273 Municipal bonds & tax-equivalent yield (Z3.6) | Fixed Income | Fixed Income |
| G307 The crack spread (the refining margin) (Z2.3) | Energy (Sector) | — |
| G308 The oil price: benchmarks & how crude is priced (Z3.1) | Energy (Sector) | — |

**Rate channels from the vision (00 §10) with no concept or node title match (MISSING):** consumer spending, financial stability

## 5. Disambiguation pairs — DOCUMENTED

Concepts that learners confuse, explicitly contrasted in the graph:

- `G20` LPA (Limited Partnership Agreement) ↔ `G306` The master limited partnership (MLP) (Z2.2)
- `G53` IPO (as exit) ↔ `G102` The IPO (issuer/process view)
- `G58` Yield ↔ `G265` Yield to maturity (& the meanings of yield) (Z2.5)
- `G67` Fund leverage & asset coverage ↔ `G294` SaaS & the subscription model (Z2.1)
- `G69` Floating rate / Reference rate (SOFR) ↔ `G288` Insurance float (Z2.2)
- `G70` Spread / Credit margin ↔ `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- `G70` Spread / Credit margin ↔ `G286` Net interest margin (NIM) (Z1.1)
- `G70` Spread / Credit margin ↔ `G307` The crack spread (the refining margin) (Z2.3)
- `G72` Call protection / Prepayment economics ↔ `G285` Callable bonds & embedded options (Z3.9)
- `G77` Internal credit rating / Risk rating ↔ `G276` Credit ratings & the rating agencies (Z4.2)
- `G88` Comparable companies analysis ("comps") ↔ `G318` Comparable store sales ("comps") (Z3.1)
- `G89` Precedent transactions analysis ("deal comps") ↔ `G318` Comparable store sales ("comps") (Z3.1)
- `G132` Multi-strategy / the platform (pod) model ↔ `G297` The multi-sided platform (Z3.1)
- `G196` The research franchise & analyst rankings (the II survey) ↔ `G317` The franchise model (Z2.3)
- `G209` Pro-rata rights, reserves & follow-on strategy ↔ `G305` Proved reserves & the depleting producing asset (Z2.1)
- `G216` The venture platform & the partnership ↔ `G297` The multi-sided platform (Z3.1)
- `G216` The venture platform & the partnership ↔ `G306` The master limited partnership (MLP) (Z2.2)
- `G225` The sponsor & the joint venture (JV) ↔ `G306` The master limited partnership (MLP) (Z2.2)
- `G248` The risk-free rate & the term structure of interest rates (Z2.6) ↔ `G269` Spot, forward & par rates (the curve toolkit) (Z2.7)
- `G257` The yield curve & its shape (the inversion signal) (Z4.5) ↔ `G269` Spot, forward & par rates (the curve toolkit) (Z2.7)
- `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) ↔ `G286` Net interest margin (NIM) (Z1.1)
- `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4) ↔ `G307` The crack spread (the refining margin) (Z2.3)
- `G286` Net interest margin (NIM) (Z1.1) ↔ `G307` The crack spread (the refining margin) (Z2.3)
