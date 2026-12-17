# 35 — Perspectives 4 & 5: Financial Mechanisms and Mathematical Relationships

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

Where the authored text describes how money, collateral and obligations move, and where it states formulas or uses quantitative tools.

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

> **INFERRED — read before using.** The repository has no typed causal, transmission, mechanism or mathematical edges. Every item below is a sentence or link note that the authors wrote, selected because it contains vocabulary listed in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12. Selection does not establish that a relationship is correct, complete or conditional. Quotes are verbatim, with node IDs so each can be checked.

## 1. Formula statements — INFERRED (contain an operator such as `=`, `×`, `÷`, `≈`)

### Private Equity

- `private-equity.z1.6` Committed, Contributed & Invested Capital: “Uninvested committed capital = dry powder.”
- `private-equity.z1.18` The J-curve: “Breakeven (crossing the x-axis) and the final point = net profit.”
- `private-equity.z3.7` Enterprise Value vs Equity Value: “EV = equity value + net debt (+ minorities − associates, etc.); the EV→equity bridge.”
- `private-equity.z5.13` DPI, RVPI & TVPI: “Definitions on a paid-in basis; DPI = realized, RVPI = NAV/unrealized, TVPI = DPI + RVPI.”

### Private Credit

- `private-credit.z1.5` The Middle Market: “Segmentation: lower MM (≈ <$25M EBITDA), core MM (≈ $25–75M), upper MM (≈ $75–100M+); definitions vary by lender.”
- `private-credit.z2.10` Asset-Based Lending (ABL): “The mechanic: a borrowing base = eligible collateral × advance rates (e.g., 85% of receivables, 50% of inventory).”
- `private-credit.z4.8` Recovery Analysis & Loss Given Default: “LGD = 1 − recovery, and how it feeds loss-rate math.”
- `private-credit.z4.10` Credit Loss Rates & Loss Experience: “The arithmetic: loss rate = PD × LGD; gross yield − loss rate − fees = net return.”
- `private-credit.z5.2` Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10): “The lower load: ~1% management fee, incentive ~10–15% — often on income (not just gains) above a hurdle (≈6–7%).”

### Investment Banking

- `investment-banking.z2.4` Accretion / Dilution & the Merger Model: “The intuition: a deal is accretive if the target's earnings yield exceeds the after-tax cost of funding it (cheap debt = accretive; expensive stock = dilutive).”
- `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge: “The real definitions: enterprise value = value of core operations to all investors; equity value = value of the shareholders' residual.”
- `investment-banking.z3.1` Equity Value vs. Enterprise Value & the Bridge: “The bridge: equity value + net debt + preferred + noncontrolling interests − non-core assets = enterprise value (and back).”
- `investment-banking.z3.7` WACC & Terminal Value: “WACC: cost of equity (CAPM: risk-free + β × equity risk premium) × %equity + after-tax cost of debt × %debt; un-levering and re-levering beta off the peer set.”

### Hedge Funds

- `hedge-funds.z2.10` Factors, Signals & the Quant Research Process: “Turning raw data into a forecast: the alpha = IC × volatility × score decomposition — controlling a raw signal for skill, volatility, and expectations (Grinold & Kahn).”
- `hedge-funds.z3.4` Position Sizing & Portfolio Construction: “The quant frame: optimal holdings ∝ alpha ÷ (risk-aversion × variance) — bigger positions for higher edge and lower risk, scaled by correlation (Grinold & Kahn); the Kelly-criterion intuition and why practitioners bet fractional Kelly.”
- `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events: “Liquidity spirals: leverage + crowding + a shock = forced synchronized selling into a falling market, converting paper losses into permanent ones (the ★ G126 mechanism at the system level).”

### Asset Management

- `asset-management.z2.3` The ETF & Creation/Redemption: “The creation/redemption mechanism: when the ETF trades above its underlying value, an authorized participant (AP — a large bank/market-maker) buys the basket, delivers it to the fund for new ETF shares, and sells them (and the reverse when it trades cheap) — an arbitrage that keeps price ≈ NAV without the fund ever trading.”
- `asset-management.z2.4` Active Equity & the Style Box: “The style box (G149): the Morningstar-popularized 3×3 grid (value/blend/growth × large/mid/small) that sorts equity funds — the organizing map of the active-equity industry and the basis for benchmark choice and peer comparison.”
- `asset-management.z3.4` Portfolio Construction Under Tracking-Error & Fiduciary Constraints: “Active share (★ G142) as the honesty check: a manager charging active fees should run genuinely different holdings; low active share + active fees = a closet indexer (the problem the metric was built to expose).”
- `asset-management.z3.4` Portfolio Construction Under Tracking-Error & Fiduciary Constraints: “The Fundamental Law, long-only version (★ G115): information ratio ≈ skill × √breadth × implementation efficiency — and the long-only constraint is itself a major drag on implementation efficiency (Grinold & Kahn's result, established in the HF map): not being able to short caps how fully a manager can express negative views, which is exactly why the hedge fund's freedom to short is an efficiency gain and the long-only manager's fiduciary constraint is a cost.”
- `asset-management.z3.7` Performance Measurement & Attribution: “The headline metrics, reused (★ G111/★ G112): the Sharpe ratio (excess return over total risk) and the information ratio (active return over active risk = tracking error) — the same nodes as the HF map, but here the information ratio is the central one because the benchmark is the whole point.”

### Wealth Management

- `wealth-management.z1.5` Human Capital & the Individual's Balance Sheet: “The concept (Berns): human capital = the PV of future labor income.”

### Equity Research

- `equity-research.z3.7` Valuation — The Toolkit, Reused: “The ROIC grounding for the DCF (Koller): intrinsic value comes from ROIC × growth → cash flow; growth only adds value when ROIC exceeds WACC.”

### Venture Capital

- `venture-capital.z3.7` Pre-Money & Post-Money Valuation: “The identity: post-money valuation = pre-money valuation + amount of new investment.”
- `venture-capital.z3.7` Pre-Money & Post-Money Valuation: “New investor ownership % = new investment ÷ post-money.”
- `venture-capital.z4.3` Power-Law Portfolio Construction & the "Return-the-Fund" Test: “The Fundamental Law of Active Management (★G115) — inverted: in quantitative and long-only active management, the Fundamental Law says returns scale with breadth (more bets × higher IC).”
- `venture-capital.z4.6` Burn Rate & Runway: “Runway: burn rate ÷ cash on hand = months of runway (time to zero).”

### Real Estate

- `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens): “The promote = carry (★G10): the GP/sponsor's share of profits above the pref hurdle, typically 20% or rising to a higher share at higher IRR tiers — reuses ★G10 exactly, with "promote" as the RE vocabulary.”
- `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens): “The pref = hurdle rate (★G12): the LP's or capital partner's preferred return threshold (commonly 8–9%) that must be paid before the sponsor earns any promote — "pref" is the RE vocabulary for ★G12.”
- `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens): “Cash-on-cash yield: annual pre-tax cash flow ÷ equity invested; the RE-specific current-income metric that tells the LP how much income is being generated each year without waiting for the exit; distinct from the cap rate (which is unlevered and uses value, not equity as denominator).”
- `real-estate.z2.4` The Risk-Return Styles: “Core: stabilized, high-quality assets with strong occupancy and long-term leases; low leverage (≤30–40% LTV); income-driven (most of the return comes from the current yield); typical target net IRR ≈ 6–9%; held in open-end core funds (★G224) or by institutions directly; the "bond-like" end of the risk spectrum.”
- `real-estate.z2.4` The Risk-Return Styles: “Core-plus: similar to core but with a modest value-creation component — slightly shorter leases, slightly higher leverage, or a minor re-tenanting required; target net IRR ≈ 9–12%.”
- `real-estate.z2.4` The Risk-Return Styles: “Value-add: assets requiring active work — renovating, re-tenanting, repositioning, or improving operations — to lift NOI from an unstabilized current level to a durable stabilized run-rate; moderate leverage (50–65% LTV); balanced income-and-appreciation return; target net IRR ≈ 12–18%; held in closed-end funds.”
- `real-estate.z3.3` The Cap Rate & Direct Capitalization: “The identity: cap rate = NOI ÷ value; value = NOI ÷ cap rate; the cap rate is the inverse of a price-to-income multiple (a 5% cap rate = 20× NOI; a 8% cap rate = 12.5× NOI) — Geltner et al.”
- `real-estate.z3.3` The Cap Rate & Direct Capitalization: “Direct capitalization: value = stabilized NOI ÷ market cap rate; this one-year income snapshot is the dominant valuation method for stabilized income-producing properties (the income approach by direct cap); DCF (★G90) is used when cash flows are uneven or the hold is being explicitly modeled.”
- `real-estate.z3.4` The Three Appraisal Approaches: “The income approach: the dominant approach for income-producing properties; takes two forms — direct capitalization (value = NOI ÷ cap rate, ★G219) for stabilized assets, and DCF analysis (★G90) for properties with uneven or growing cash flows; the appraiser selects the cap rate or discount rate from market evidence.”
- `real-estate.z3.4` The Three Appraisal Approaches: “The parallel to IB's three methodologies (★G87): income approach ≈ DCF; sales-comparison ≈ comps (★G88); cost approach ≈ a check on absolute value, analogous to how liquidation value works in IB.”
- `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited): “LTV (★G75, inherited from Private Credit): loan ÷ appraised value; the fundamental leverage gauge; a 65% LTV senior loan means the lender will absorb up to a 35% property-value decline before losing principal; typical ranges: 55–65% senior only, up to 75–80% for total debt.”
- `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited): “DSCR (within ★G74, inherited from Private Credit): NOI ÷ annual debt service (interest plus amortization); a DSCR of 1.25× means the property generates 25% more income than needed to service the debt; lenders typically require 1.20–1.30× minimum; below 1.0× means the property cannot service the debt from operating income.”
- `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited): “Debt yield (the RE-specific third test): NOI ÷ loan amount; the value-independent, interest-rate-independent check; a 9% debt yield means the property's NOI represents 9% of the loan; lenders set floors (e.g., 8–10%) to ensure that even if cap rates expand (values fall), the loan is still covered by income alone.”
- `real-estate.z3.7` Sizing the Debt: LTV, DSCR & Debt Yield (inherited): “Loan-to-cost (LTC): the fourth metric used specifically in development (★G231) where the property has no stabilized value yet — loan ÷ total project cost (land + construction + soft costs); typical 65–75%.”
- `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited): “Return outputs: the levered IRR (★G1) over the projected hold period, typically 3–7 years for value-add and 5–10 for opportunistic; the equity multiple (★G2 = MOIC) as the intuitive "how many times my money" metric; cash-on-cash by year as the current-income check.”
- `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited): “Return calibration by style (★G222): core targets ≈ 6–9% net levered IRR and 1.4–1.7× equity multiple; value-add targets ≈ 12–18% IRR and 1.7–2.2×; opportunistic targets ≥ 18–20% IRR and 2.0–2.5×+.”
- `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited): “The sensitivity table: the standard RE output — a grid of exit cap rate × rent-growth assumptions showing the levered IRR at each combination; reveals how quickly the deal degrades if the exit cap expands by 50 bps or rents grow at 1% instead of 3%.”
- `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited): “Why exit cap dominates: a property generating $5M NOI sold at a 5.0% exit cap = $100M; at a 5.5% exit cap = $90.9M — a $9M difference on a deal whose equity might be $30–35M; the return difference is enormous from a single 50-bps move in the exit cap assumption.”
- `real-estate.z4.2` The Lease & Net-Lease Structures: “The gross lease: the landlord pays all or most operating expenses (property taxes, insurance, utilities, maintenance); the tenant pays a fixed rent; NOI = base rent minus all operating expenses; the landlord bears all expense-inflation risk; common in multifamily and some older office buildings.”
- `real-estate.z4.2` The Lease & Net-Lease Structures: “Lease term, escalations, and optionality: term (shorter = more frequent rent resets to market; longer = income certainty but mark-to-market risk on rollover); fixed annual escalations (1–3% CPI or fixed bumps); renewal options (the tenant's right to extend — optionality for the tenant, uncertainty for the landlord); termination options (particularly in office leases).”
- `real-estate.z4.5` The Real Estate Development Process: “The development spread (yield-on-cost vs. market cap rate): a developer underwrites a deal by comparing the projected stabilized NOI ÷ total cost (the yield on cost) to the market cap rate for stabilized properties; if yield-on-cost = 7% and market cap rate = 5.5%, there is a 150-bps development spread — the reward for construction risk; if the spread is thin or negative, development does not pencil.”
- `real-estate.z4.7` Managing Through the Cycle: Risk, Leverage & Distress: “Leverage as the risk amplifier (★G29): positive leverage (cap rate > debt cost) amplifies returns on the way up; the same leverage creates a "negative leverage spiral" when cap rates expand — falling NOI + rising debt service + falling values = rapid equity wipeout on a highly-levered deal.”
- `real-estate.z5.1` The Disposition (Sale & Exit) (inherited): “Pricing the exit: the exit value = projected stabilized NOI ÷ exit cap rate (the reversion from ★G228); this is the price as a property-level concept; selling costs (typically 1–2% commission plus transfer taxes and legal) reduce the net proceeds.”
- `real-estate.z5.2` FFO & AFFO — The REIT Earnings Metric: “FFO = GAAP net income + real-estate depreciation and amortization − gains on property sales: the NAREIT (National Association of Real Estate Investment Trusts) standardized definition, used for comparability across REITs; adding back depreciation reveals the cash-generating capacity of the portfolio.”
- `real-estate.z5.2` FFO & AFFO — The REIT Earnings Metric: “AFFO (Adjusted FFO) = FFO − recurring capital expenditures − TI/LC + straight-line rent normalization: the closer-to-distributable-cash refinement; a REIT that is FFO-positive but AFFO-thin may be under-investing in its properties and deferring maintenance.”
- `real-estate.z5.3` NAV & the Public-Private Valuation Gap: “Computing REIT NAV: for each property, estimate stabilized NOI ÷ private-market cap rate (sector- and market-specific, derived from recent comparable transactions) = property value; sum across the portfolio; subtract total debt and other liabilities; divide by shares outstanding = NAV per share; the exercise requires sector expertise and access to current private-market transaction data.”

### Macro & Economics

- `macro-economics.z1.4` The Expenditure Identity (C + I + G + NX): “The four components: C (household consumption — the biggest, ~⅔ of US GDP), I (business investment — the most volatile, and the channel monetary policy works through), G (government spending — the fiscal lever), NX (net exports = exports − imports — the link to the rest of the world).”
- `macro-economics.z1.5` Real vs. Nominal: “The Fisher relation (preview of ★ G249): real rate ≈ nominal rate − expected inflation.”
- `macro-economics.z1.9` Unemployment & the Labor Market: “The measure and its traps: the unemployment rate = unemployed ÷ labor force, where "unemployed" means actively looking.”
- `macro-economics.z1.12` Long-Run Growth & Productivity: “Why it's the most important number over long horizons: small differences in the growth rate compound enormously (the "rule of 70" — years to double ≈ 70 ÷ growth rate). 1% vs. 3% growth is the difference between stagnation and doubling living standards in a generation.”
- `macro-economics.z2.6` The Risk-Free Rate & the Term Structure of Interest Rates: “It is the floor every risky asset is priced against: no rational investor accepts less than the risk-free rate for taking more risk, so every required return = risk-free rate + a risk premium.”
- `macro-economics.z2.6` The Risk-Free Rate & the Term Structure of Interest Rates: “WACC (★ G91, homed in IB) is built as "risk-free rate + equity risk premium × beta, blended with after-tax cost of debt." But the risk-free rate itself — the first term — had no home node anywhere across the nine modules.”
- `macro-economics.z2.7` The Real vs. Nominal Interest Rate (the Fisher Relation): “The Fisher equation: nominal rate ≈ real rate + expected inflation.”
- `macro-economics.z2.7` The Real vs. Nominal Interest Rate (the Fisher Relation): “Rearranged: real rate ≈ nominal rate − expected inflation.”
- `macro-economics.z2.7` The Real vs. Nominal Interest Rate (the Fisher Relation): “The investing implication: the real risk-free rate (TIPS yield) is the true anchor; nominal Treasury yield = real yield + breakeven inflation (the market's inflation forecast).”
- `macro-economics.z3.1` Inflation & Deflation: “This is why central banks target positive low inflation (≈2%) rather than zero, keeping a buffer away from the deflation trap.”
- `macro-economics.z3.4` The Phillips Curve (the Inflation–Unemployment Tradeoff): “The empirical verdict moved toward α = 1 — a vertical long-run curve.”
- `macro-economics.z3.5` Inflation Expectations & Anchoring: “Anchoring: expectations are "anchored" when people ignore transient inflation blips and keep expecting ≈2% because they trust the central bank to bring it back.”
- `macro-economics.z3.5` Inflation Expectations & Anchoring: “How it's measured: survey measures (consumer and professional forecasters) and market measures (breakeven inflation = nominal Treasury yield − TIPS yield, the Fisher decomposition from Z2.7).”
- `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge): “The one equation everything rests on: the value of any asset is the present value of its future cash flows, discounted at a rate = risk-free rate + risk premium.”
- `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge): “The required return on equity = risk-free rate + ERP (scaled by the asset's beta in CAPM — its sensitivity to market risk).”
- `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge): “This is the exact content that WACC (★ G91, IB) assumes when it writes "cost of equity = risk-free rate + β × equity risk premium" — but neither the risk-free rate nor the ERP was homed anywhere in the graph.”
- `macro-economics.z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge): “Why cap rates rise when rates rise (the RE payoff): a cap rate (★ G219, RE) is a discount rate for property (net operating income ÷ value).”
- `macro-economics.z4.8` Credit Spreads & the Price of Risk: “The components of a spread: expected loss (default probability × loss given default — the ★ G77 credit-ratings link), plus a risk premium (compensation for uncertainty and illiquidity, above the mathematically expected loss), plus a liquidity premium.”
- `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations: “Private Equity: cheap, available leverage (loose credit cycle) + low discount rates (high justified multiples) = high entry multiples and deal volume; the reverse = multiple compression and a financing freeze.”
- `macro-economics.z4.10` The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations: “Real Estate: cap rates (★ G219) = risk-free rate + spread, so rising rates lift cap rates and cut values (the RE gap-flags on cap-rate compression and the rising-rate environment); debt availability tracks financial conditions; the RE cycle (★ G232) is the credit cycle in property.”
- `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts): “The structure: the current account = the trade balance (exports − imports of goods and services) + net income from abroad (investment income, remittances).”
- `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts): “The capital/financial account = net cross-border investment and lending (foreigners buying your assets and vice versa).”
- `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts): “The accounting identity: current account + capital account = 0 (abstracting from reserve changes) — they must sum to zero because every real transaction has a financial counterpart.”
- `macro-economics.z5.3` The Balance of Payments (Trade, Current & Capital Accounts): “"A country lives beyond its means" = "a country imports capital."”
- `macro-economics.z5.6` Financial Crises (the Taxonomy & Contagion): “The taxonomy (Reinhart-Rogoff's varieties, with rough thresholds): a banking crisis (bank runs, failures, and bailouts — the most economically destructive and expensive); a currency crisis/crash (a sharp devaluation, e.g., ≥15% in a year); an inflation crisis (inflation above a high threshold, ≈≥20–40% annually — the debasement default of Z3.6/Z5.4); and a sovereign-debt crisis (external or domestic default/restructuring, Z5.4).”

### Fixed Income

- `fixed-income.z2.1` Discounting & the Time Value of Money: “The discount factor as the primitive (Tuckman Ch. 1): d(t) = the price today of $1 at time t.”
- `fixed-income.z2.1` Discounting & the Time Value of Money: “Annuities and perpetuities as bond building blocks: a coupon bond = an annuity (the coupons) + a zero (the face).”
- `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion: “The pricing equation (Parameswaran Ch. 2): price = coupon annuity discounted at y + face discounted at y.”
- `fixed-income.z2.4` Accrued Interest, Day Counts & the Dirty Price: “Dirty price = clean price + accrued; the screen shows clean, the wire moves dirty.”
- `fixed-income.z2.6` Total Return: Carry, Roll & Price: “Total return = income earned + price change, and the price change splits into the passage of time (pull-to-par + roll-down — knowable today) and market moves (rates + spread — not knowable).”
- `fixed-income.z2.8` Term-Structure Theories: Why the Curve Has Its Shape: “The term premium correction (Tuckman Ch. 8; Fabozzi Ch. 8, Ilmanen): duration risk deserves compensation, so long yields = expected shorts + a premium that varies over time — and can go negative under QE (★ G251 distorting the signal, Macro's flagged caveat, now with its mechanism).”
- `fixed-income.z2.9` Duration & DV01: “The intuition ladder: (1) longer bonds swing more; (2) precisely, price sensitivity ≈ the PV-weighted average time to the cash flows (Macaulay), because distant cash flows get discounted hardest; (3) the trading form is DV01 — dollars per basis point — because desks hedge dollars, not percentages (Tuckman Ch. 4).”
- `fixed-income.z2.9` Duration & DV01: “The duration-vs-maturity disambiguation (Part 1 callout, the worked cases): 30-year coupon bond ≈ 18-year duration; 30-year zero = 30-year duration (nothing arrives early); floater ≈ duration to the next reset (★ G69 — why private credit "has no duration" and why floaters were 2022's shelter); higher coupon → lower duration (more of the value arrives sooner).”
- `fixed-income.z3.3` TIPS & Inflation-Linked Bonds: “The breakeven as information: nominal 10y minus TIPS 10y ≈ expected inflation plus an inflation-risk premium — the bond market's inflation expectation read in real time, the anchoring evidence Macro Z3.5 relies on (back-link).”
- `fixed-income.z3.6` Municipal Bonds: “The tax math that defines the market (Thau Ch. 7): TEY = muni yield ÷ (1 − marginal tax rate).”
- `fixed-income.z3.6` Municipal Bonds: “A 3.5% muni beats a 5% taxable for a 37%-bracket buyer (TEY ≈ 5.6%) and loses for a low-bracket one — which is why munis are a household and high-bracket market, largely absent from pensions and foreign portfolios (they can't use the exemption).”
- `fixed-income.z3.8` Floaters & Loans: the Floating-Rate Universe: “The mechanics in one line: coupon = reference rate (★ G69 SOFR — back-link, the home) + a quoted margin fixed at issue; the reset clock, caps/floors on the coupon, and the margin-measure family (discount margin as the floater's YTM-equivalent — Parameswaran Ch. 7).”
- `fixed-income.z4.1` Credit Risk in Traded Markets: “Expected loss as the spread's floor: spread ≈ PD × LGD + risk premium + liquidity premium (Macro Z4.8's decomposition — back-link — now applied instrument-by-instrument).”
- `fixed-income.z5.2` Reference Rates: SOFR & the Post-LIBOR World: “The manufacture (Huggins Ch. 11 — the definitive treatment in the source base): SOFR = a volume-weighted median of actual overnight repo transactions against Treasury collateral.”
- `fixed-income.z5.9` Relative Value & the Fitted Curve: “The analytic process (Huggins Ch. 9's three-step, the map's chosen frame): (1) fitted curves (Ch. 8 — a smooth discount function through all of a sovereign's bonds; each bond's residual = its richness/cheapness, adjusted for benchmark status and repo specialness ★ G282); (2) factor structure (PCA — level/slope/curvature as the curve's real degrees of freedom; hedge those, trade the residual); (3) mean reversion (Ch. 2 — the statistical engine: half-lives, conditional Sharpe ratios, first-passage times — when the convergence pays, not just whether).”

### Financials (Sector)

- `sector-financials.z2.1` Banks: Commercial, Universal & the Deposit Franchise: “Why the deposit base is the real moat (Greenwald's lens): customers who don't switch + rules that keep new banks out = one of the most durable advantages in the whole economy — which is why deposit cost and stickiness separate banks more than loan growth does.”
- `sector-financials.z3.1` How a Bank's Earnings Actually Work — and Where the Risk Hides: “The ROE stack, tied back to Z1.2: return on equity = return on assets × leverage — so two banks with the same ROE but different leverage are not equally good businesses.”
- `sector-financials.z5.1` The Capital Rules: Basel, CET1 & Risk-Weighted Assets: “★G287, assembled: the three layers (CET1 = common equity and retained earnings, minus deductions like goodwill and deferred-tax assets; AT1 = perpetual convertibles/CoCos; Tier 2 = subordinated debt); risk-weighted assets as the denominator — assets scaled by how risky they are, the cleverest and most game-able idea in the whole framework; and the headline: CET1 has to clear 4.5% plus buffers, which in practice binds the big banks around 10–13%.”

### Information Technology (Sector)

- `sector-information-technology.z1.2` The Economics That Make Tech Different: Zero Marginal Cost: “Where this is heading: costless copies + upfront costs + scale rewards = markets that tip toward one or two winners.”
- `sector-information-technology.z2.2` Semiconductors: The $20 Billion Factory Under Everything: “The geopolitics you now can't skip (Chip War's thesis): leading-edge manufacturing concentrated in Taiwan + one Dutch equipment monopoly + US export controls on China = the sector where industrial policy, national security, and stock prices share one story.”
- `sector-information-technology.z2.3` IT Services: Selling Hours, Not Software: “The economics, contrasted honestly: a services firm's "factory" is billable humans — revenue ≈ headcount × utilization × rate — so gross margins sit far below software's and scale brings almost no operating leverage.”
- `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base: “★G301 NRR, built up in layers: start with last year's customer cohort's revenue = 100.”
- `sector-information-technology.z3.2` Keeping Score in Subscription Land: ARR, NRR & the Compounding Base: “The seam, stated in-node: VC z3.4 uses this same vocabulary as traction evidence for pre-scale startups (retention curves flattening = product-market fit; CAC/LTV as the unit-economics test — taught there, back-linked here).”
- `sector-information-technology.z4.1` Valuing Tech: Growth, Revenue Multiples & the Rule of 40: “Damodaran's young-company frame gives the intrinsic anchor: value = revenue growth × target operating margin at maturity × probability of surviving to get there.”

### Energy (Sector)

- `sector-energy.z1.1` What the Energy Sector Sells: The Barrel's Journey from Rock to Road: “The integrated major (ExxonMobil, the exhibit) owns the whole chain under one roof; pure-plays own one link (ConocoPhillips = upstream only, Valero = refining only).”
- `sector-energy.z3.2` The Oil Cycle: Boom, Bust & the Machinery You Already Know: “The cycle is supply lag × demand swing.”
- `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote: “Reserve-replacement ratio (did you replace >100% of what you produced?), finding-&-development (F&D) cost (what a new barrel cost to add), and the recycle ratio (netback ÷ F&D — is finding barrels actually profitable?).”
- `sector-energy.z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote: “Upstream revolvers are sized to a borrowing base = the lender's PV of the borrower's proved reserves (★G305/★G311), redetermined ~semi-annually.”

### Consumer Discretionary (Sector)

- `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine: “Marriott (2025): the full asset-light endgame — franchise fees $3.3B + base $1.3B + incentive $0.8B = gross fees $5.4B, against a $26.2B top line of which $19.2B is cost-reimbursement pass-through (huge revenue, thin economics — the optics trap Z4.2 deepens).”
- `sector-consumer-discretionary.z2.3` Restaurants & Hotels: The Franchise Machine: “RevPAR = occupancy × ADR (Marriott systemwide US/Canada 2025: $132.35 = 69.5% × $190.33) — the lodging cousin of retail's traffic and ticket (Z3.1).”
- `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric: “Restaurants and retail use comps directly; lodging runs the same logic as comparable-property RevPAR = occupancy × ADR (Z2.3) — occupancy is lodging's traffic, ADR its ticket.”
- `sector-consumer-discretionary.z3.2` Margin & Inventory: The Retail P&L's Two Pressure Points: “Cash conversion = days of inventory + receivables − payables.”
- `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle: “Positioned between the poles = squeezed by both.”
- `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap: “Approximately, (1 + revenue growth) ≈ (1 + unit/footprint growth) × (1 + comparable-sales growth) — unit/footprint growth plus comps plus their interaction; closures, partial-year openings, mix, acquisitions, and FX can make reported growth differ from that sketch, so it is not an exact identity.”
- `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap: “(EV here = ★G25 enterprise value; in Z2.4 "EV" also means electric vehicle.)”

### Formulas on pilot lesson key-point screens — DOCUMENTED

- `l-fi-current-yield-vs-ytm` — Current yield: income now, and only income: `Current yield = annual coupon / price`
- `l-fi-duration` — Modified duration: the sensitivity number: `%ΔPrice ≈ −Modified Duration × Δyield`
- `l-fi-price-and-yield` — The pricing equation: `P = Σ CFₜ / (1 + y)ᵗ`
- `l-fi-rate-vs-credit-risk` — Yield decomposed: `Corporate yield ≈ risk-free rate + credit spread`

## 2. Quantitative concepts by module — INFERRED (vocabulary index)

Nodes whose text uses quantitative vocabulary, with the terms found. An empty module here means quantitative tools are absent or described without these words.

- **Private Equity** (28/105 nodes): `Z1.8` (irr); `Z1.19` (irr, moic, multiple); `Z2.2` (irr, moic); `Z2.5` (multiple); `Z2.7` (multiple); `Z2.9` (multiple); `Z2.15` (irr, moic); `Z2.18` (multiple); `Z2.21` (multiple); `Z2.23` (irr, moic, multiple); `Z3.1` (ratio); `Z3.3` (multiple); `Z3.6` (multiple); `Z3.7` (multiple); `Z3.8` (ratio, multiple); `Z3.9` (multiple); `Z3.10` (present value); `Z4.5` (ratio); `Z4.6` (multiple); `Z4.7` (ratio); `Z4.8` (multiple, beta); `Z4.9` (multiple); `Z5.6` (ratio); `Z5.10` (irr, moic); `Z5.11` (irr, moic, annualiz); `Z5.12` (irr, moic, multiple); `Z5.13` (moic, ratio, multiple); `Z5.14` (irr)
- **Private Credit** (12/78 nodes): `Z2.13` (duration); `Z2.14` (irr); `Z3.4` (ratio); `Z3.7` (irr); `Z3.11` (ratio); `Z3.17` (probability); `Z4.9` (probability); `Z4.10` (annualiz); `Z5.5` (irr, moic, multiple); `Z5.6` (irr); `Z5.8` (irr); `Z5.10` (ratio)
- **Investment Banking** (7/53 nodes): `Z3.1` (multiple); `Z3.3` (multiple); `Z3.4` (multiple); `Z3.7` (multiple, beta); `Z3.8` (irr, multiple); `Z4.1` (multiple); `Z4.4` (multiple)
- **Hedge Funds** (20/40 nodes): `Z1.1` (beta); `Z1.3` (ratio, beta, sharpe); `Z1.5` (irr, moic); `Z1.8` (ratio, beta, sharpe); `Z2.3` (beta); `Z2.4` (beta); `Z2.6` (ratio, probability); `Z2.9` (ratio); `Z2.10` (beta, volatility); `Z2.11` (sharpe); `Z3.1` (multiple); `Z3.4` (variance, correlation); `Z3.5` (ratio, sharpe, volatility); `Z3.6` (ratio, variance, correlation); `Z3.7` (multiple); `Z4.5` (compounding); `Z5.2` (irr, ratio, beta, sharpe, volatility); `Z5.4` (sharpe, correlation); `Z5.5` (beta); `Z5.6` (sharpe)
- **Asset Management** (24/38 nodes): `Z1.2` (beta); `Z1.3` (beta); `Z1.4` (ratio); `Z1.8` (sharpe); `Z2.1` (beta); `Z2.2` (beta); `Z2.3` (beta); `Z2.4` (beta); `Z2.5` (multiple, beta); `Z2.6` (multiple); `Z2.7` (multiple, beta, compounding); `Z2.8` (duration, convexity, beta); `Z2.9` (beta, volatility); `Z2.10` (multiple); `Z2.11` (correlation, volatility); `Z3.2` (variance, correlation); `Z3.3` (compounding); `Z3.4` (ratio); `Z3.7` (ratio, beta, sharpe); `Z4.2` (beta, volatility); `Z4.5` (compounding, volatility); `Z5.2` (beta); `Z5.4` (beta); `Z5.5` (ratio, sharpe)
- **Wealth Management** (12/35 nodes): `Z1.5` (present value, correlation, volatility); `Z1.6` (present value, probability, volatility); `Z1.7` (multiple); `Z1.8` (sharpe); `Z2.2` (variance); `Z2.4` (volatility); `Z2.10` (beta); `Z3.2` (volatility); `Z3.3` (ratio, sharpe); `Z3.4` (volatility); `Z3.6` (ratio, sharpe, volatility); `Z5.4` (sharpe)
- **Equity Research** (9/43 nodes): `Z1.10` (ratio); `Z2.3` (ratio, multiple); `Z2.5` (ratio); `Z2.7` (multiple); `Z3.7` (multiple); `Z3.8` (multiple); `Z3.10` (multiple); `Z4.2` (sharpe); `Z5.6` (ratio)
- **Venture Capital** (13/43 nodes): `Z1.4` (multiple); `Z1.8` (compounding); `Z1.9` (irr, moic, annualiz); `Z2.4` (multiple); `Z2.6` (ratio, multiple); `Z2.7` (multiple); `Z3.10` (multiple); `Z3.11` (multiple); `Z4.1` (ratio); `Z4.4` (ratio); `Z5.1` (expected value); `Z5.3` (multiple); `Z5.4` (irr, moic)
- **Real Estate** (16/43 nodes): `Z1.4` (irr, multiple); `Z1.6` (irr, multiple); `Z1.8` (irr, moic, ratio, multiple); `Z1.9` (correlation, volatility); `Z1.10` (multiple); `Z2.1` (correlation); `Z2.4` (irr); `Z3.3` (irr, ratio, multiple); `Z3.5` (irr, multiple); `Z3.6` (ratio); `Z3.7` (ratio); `Z3.11` (irr, moic, multiple); `Z4.1` (ratio); `Z4.5` (irr, ratio); `Z5.2` (ratio, multiple); `Z5.4` (irr, moic, multiple, volatility)
- **Macro & Economics** (23/51 nodes): `Z1.1` (irr); `Z1.3` (annualiz); `Z1.5` (irr); `Z1.6` (multiple); `Z1.7` (duration); `Z1.11` (ratio); `Z2.4` (multiple); `Z2.6` (ratio, multiple, beta); `Z2.9` (duration); `Z2.10` (ratio); `Z2.12` (multiple); `Z3.5` (ratio); `Z3.6` (ratio); `Z3.8` (ratio); `Z4.1` (multiple); `Z4.2` (ratio); `Z4.4` (ratio, sharpe); `Z4.5` (duration); `Z4.7` (duration, present value, multiple, beta); `Z4.8` (probability); `Z4.10` (duration, multiple); `Z5.6` (compounding); `Z5.9` (ratio)
- **Fixed Income** (30/51 nodes): `Z1.4` (multiple); `Z1.8` (volatility); `Z1.9` (duration); `Z2.1` (irr, discount factor, compounding); `Z2.2` (duration, discount factor, present value, multiple); `Z2.5` (irr, yield to maturity); `Z2.6` (duration); `Z2.7` (discount factor, ratio); `Z2.8` (duration); `Z2.9` (duration, convexity, dv01, ratio); `Z2.10` (duration, convexity); `Z2.11` (duration, convexity, dv01, regression); `Z3.2` (duration, convexity, volatility); `Z3.8` (duration); `Z3.9` (convexity); `Z3.11` (duration, convexity, variance); `Z3.12` (volatility); `Z4.1` (probability); `Z4.3` (duration, correlation); `Z4.7` (probability); `Z4.8` (ratio); `Z4.9` (ratio); `Z5.1` (volatility); `Z5.4` (duration, convexity, dv01, volatility); `Z5.5` (duration); `Z5.6` (duration, ratio); `Z5.7` (duration); `Z5.8` (duration); `Z5.9` (duration, convexity, ratio, sharpe); `Z5.10` (volatility)
- **Financials (Sector)** (5/11 nodes): `Z2.2` (ratio); `Z3.1` (ratio); `Z4.1` (multiple); `Z4.2` (multiple); `Z5.1` (ratio)
- **Information Technology (Sector)** (3/11 nodes): `Z3.1` (compounding); `Z3.2` (annualiz); `Z4.1` (multiple, probability)
- **Energy (Sector)** (3/13 nodes): `Z2.4` (beta); `Z4.1` (multiple); `Z4.2` (ratio)
- **Consumer Discretionary (Sector)** (6/14 nodes): `Z1.2` (beta); `Z2.4` (beta); `Z3.1` (multiple); `Z3.3` (sharpe); `Z4.1` (multiple); `Z5.1` (beta, sharpe)

## 3. Links whose author note reads as mathematical — INFERRED

### Private Equity

- `Z1.8` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”
- `Z1.19` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”
- `Z2.2` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”
- `Z2.15` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”
- `Z2.23` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR/★ G2 MOIC.”
- `Z2.23` → `G2` MOIC / Multiple of Money — “★ G1 IRR/★ G2 MOIC.”
- `Z5.10` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”
- `Z5.12` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”
- `Z5.14` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”

### Private Credit

- `Z2.14` → `G4` J-curve — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)”
- `Z2.14` → `G1` IRR (Internal Rate of Return) — “★ G4 J-curve / ★ G1 IRR (*the metrics it distorts*)”
- `Z3.4` → `G74` Coverage ratios — “★ G74 Coverage ratios”
- `Z3.11` → `G74` Coverage ratios — “★ G74 Coverage ratios”
- `Z5.5` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)”
- `Z5.5` → `G2` MOIC / Multiple of Money — “★ G1 IRR / ★ G2 MOIC (*shared nodes — credit measures them but leads with yield/loss*)”
- `Z5.6` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR (the cousin metric).”
- `Z5.8` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”

### Investment Banking

- `Z3.8` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR”

### Hedge Funds

- `Z1.1` → `investment-banking.z1.3` Sell-Side vs. Buy-Side — “Z1.3 (★ G106 alpha vs. ★ G107 beta)”
- `Z1.1` → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “Z1.3 (★ G106 alpha vs. ★ G107 beta)”
- `Z1.1` → `G106` Alpha — “Z1.3 (★ G106 alpha vs. ★ G107 beta)”
- `Z1.1` → `G107` Beta / market exposure — “Z1.3 (★ G106 alpha vs. ★ G107 beta)”
- `Z1.3` → `G112` Information ratio (IR) — “★ G112 Information ratio”
- `Z1.5` → `G2` MOIC / Multiple of Money — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)”
- `Z1.5` → `G1` IRR (Internal Rate of Return) — “★ G2 MOIC / ★ G1 IRR (how investors measure the net result)”
- `Z1.8` → `G111` Sharpe ratio — “★ G111 Sharpe ratio”
- `Z2.4` → `G107` Beta / market exposure — “★ G107 Beta (macro trades *are* big directional bets)”
- `Z2.10` → `G107` Beta / market exposure — “★ G107 Beta (factors as cheap beta)”
- `Z3.5` → `G111` Sharpe ratio — “★ G111 Sharpe ratio (the reward-for-risk scorecard).”
- `Z5.2` → `G111` Sharpe ratio — “★ G111 Sharpe ratio”
- `Z5.2` → `G112` Information ratio (IR) — “★ G112 Information ratio”
- `Z5.2` → `G106` Alpha — “★ G106 Alpha / ★ G107 Beta (attribution)”
- `Z5.2` → `G107` Beta / market exposure — “★ G106 Alpha / ★ G107 Beta (attribution)”
- `Z5.2` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR (the cross-module performance cousin).”
- `Z5.5` → `G107` Beta / market exposure — “★ G107 Beta (cheap-beta pressure)”

### Asset Management

- `Z1.3` → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “HF Z1.3 (alpha vs. beta — *the hedge-fund framing of the same idea*).”
- `Z1.3` → `G148` Smart beta / factor investing — “★ G148 smart beta (the middle ground)”
- `Z1.4` → `G112` Information ratio (IR) — “★ G112 information ratio (active return ÷ active risk — *the benchmark-relative skill metric*)”
- `Z2.2` → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “HF Z1.3 (the alpha/beta framing — index funds *are* cheap beta). **GAP: a dedicated indexing source (Bogle) and a current source for passive's market share and systemic effects (recency).**”
- `Z2.3` → `G148` Smart beta / factor investing — “★ G148 smart beta (often ETF-wrapped)”
- `Z2.4` → `G148` Smart beta / factor investing — “★ G148 smart beta (style *is* factor exposure)”
- `Z2.5` → `G148` Smart beta / factor investing — “★ G148 smart beta (the value factor)”
- `Z2.7` → `G148` Smart beta / factor investing — “★ G148 smart beta (the quality factor)”
- `Z2.8` → `G127` Market cycles & the pendulum — “★ G127 cycles. **GAP: fixed-income portfolio mechanics (duration/convexity math, curve positioning) and a dedicated bond-management source.** ## Branch 2D — Factor / Smart Beta (the middle ground)”
- `Z2.9` → `hedge-funds.z1.3` Alpha vs. Beta — Why Hedge Funds Exist — “HF Z1.3 (alpha vs. beta).”
- `Z2.9` → `G107` Beta / market exposure — “★ G107 beta”
- `Z3.4` → `G112` Information ratio (IR) — “★ G112 information ratio”
- `Z3.7` → `G111` Sharpe ratio — “★ G111 Sharpe ratio”
- `Z3.7` → `G112` Information ratio (IR) — “★ G112 information ratio”
- `Z3.7` → `G106` Alpha — “★ G106 alpha / ★ G107 beta (attribution)”
- `Z3.7` → `G107` Beta / market exposure — “★ G106 alpha / ★ G107 beta (attribution)”
- `Z3.7` → `G148` Smart beta / factor investing — “★ G148 smart beta (style/factor attribution)”
- `Z4.2` → `G148` Smart beta / factor investing — “★ G148 smart beta (unwanted factor exposure)”
- `Z5.2` → `G148` Smart beta / factor investing — “★ G148 smart beta (the cheap-beta middle)”
- `Z5.5` → `G112` Information ratio (IR) — “★ G112 information ratio (the skill metric)”

### Wealth Management

- `Z2.10` → `G148` Smart beta / factor investing — “★ G148 smart beta (the customization/tilt overlap)”
- `Z3.6` → `G111` Sharpe ratio — “★ G111 Sharpe ratio”

### Equity Research

- `Z2.2` → `equity-research.z2.1` Coverage by Sector & the Coverage Universe — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `equity-research.z3.2` Identifying the Critical Factors — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `G189` Sector coverage & the coverage universe — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `G191` Critical factors (the stock's swing factors) — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `G88` Comparable companies analysis ("comps") — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `G114` Breadth — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `G115` The Fundamental Law of Active Management — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.2` → `G197` How research is paid for (the bundle, soft dollars & MiFID II unbundling) — “Z2.1 (★G189 — the universe being built) · Z3.2 (★G191) · Z3.8 (relative valuation across the universe) · ★G88 comps *(IB — the comparable set the universe maps to)* · ★G114 breadth *(HF Z5.x)* · ★G115 the Fundamental Law of Active Management *(HF — breadth × skill)* · ★G197 *(the economics that shrink universes)*.”
- `Z2.5` → `hedge-funds.z3.2` Fundamental Research & Valuation — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `asset-management.z2.4` Active Equity & the Style Box — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `hedge-funds.z3.1` Idea Generation & Sourcing — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `equity-research.z1.3` Sell-Side vs. Buy-Side vs. Independent Research — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `equity-research.z1.4` Who Consumes Research & Why — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `equity-research.z5.6` The Career & the Sell-Side → Buy-Side Path — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `G83` Sell-side vs. buy-side — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `G124` Second-level thinking — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `G112` Information ratio (IR) — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z2.5` → `G121` The investment thesis / variant perception — “Z1.3 (★G83) · Z1.4 (the buy-side as consumer) · Z5.6 (the career path) · ★G124 second-level thinking *(HF Z3.2)* · ★G112 information ratio *(HF — the only scoreboard)* · ★G121 the internal thesis *(HF Z3 — the buy-side's unpublished call)* · AM Z2.4 *(the active manager's in-house team)* · HF Z3.1 *(the hedge-fund analyst)*.”
- `Z3.6` → `asset-management.z3.3` Security Selection — The Active Thesis — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `hedge-funds.z3.2` Fundamental Research & Valuation — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `equity-research.z3.4` Building the Earnings Model — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `equity-research.z3.5` Quality of Earnings & Forensic Analysis — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `equity-research.z3.9` Forming the Thesis — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `equity-research.z4.3` Earnings Surprises & Company Guidance — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `equity-research.z4.4` Estimate Revisions & the Revision Cycle — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `G183` The earnings model — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `G187` The published thesis (the reputation-staked call) — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `G193` The earnings surprise & company guidance — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `G188` Earnings revisions & the estimate-revision cycle — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.6` → `G125` Market efficiency (and its limits) — “Z3.4 (★G183 — the model produces the estimate) · Z3.5 (quality-adjusting the base) · Z3.9 (★G187 — the estimate is the thesis's quantitative core) · Z4.3 (★G193 — surprise = actual vs. this estimate) · Z4.4 (★G188 — revising this estimate) · ★G125 market efficiency *(AM — consensus as the efficient baseline)* · AM Z3.3 *(the active manager's use of estimate dispersion)* · HF Z3.2 *(the "variant perception" = a differentiated estimate)* · Koller *(the expectations treadmill)*.”
- `Z3.8` → `investment-banking.z3.2` The Three Methodologies (overview) — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `equity-research.z2.7` The Style Lens on Coverage — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `equity-research.z3.9` Forming the Thesis — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `equity-research.z3.10` The Price Target — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `G185` The price target — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `G88` Comparable companies analysis ("comps") — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `G90` Discounted Cash Flow (DCF) — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.8` → `G149` Style & the style box — “Z3.7 (the toolkit) · Z2.7 (style lenses map to companion variables) · Z3.9 (the thesis as disciplined story) · Z3.10 (★G185 — multiple × estimate = target) · ★G88 comps *(IB Z3.2 — the multiple's home)* · ★G90 DCF *(intrinsic)* · ★G149 style *(AM)* · Damodaran *(intrinsic vs. pricing, the companion variable, the 3P test)* · Koller *(ROIC as EV/EBITDA's companion)*.”
- `Z3.10` → `asset-management.z3.3` Security Selection — The Active Thesis — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `equity-research.z3.7` Valuation — The Toolkit, Reused — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `equity-research.z3.8` Intrinsic vs. Relative Valuation & the Multiple — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `equity-research.z3.9` Forming the Thesis — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `equity-research.z3.11` The Rating — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `equity-research.z4.5` Ratings & Target Changes — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `G187` The published thesis (the reputation-staked call) — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `G186` The rating (buy / hold / sell) — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `G88` Comparable companies analysis ("comps") — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `G90` Discounted Cash Flow (DCF) — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z3.10` → `G94` Valuation football field — “Z3.7 (the toolkit produces it) · Z3.8 (multiple × estimate) · Z3.9 (★G187 — the thesis justifies it) · Z3.11 (★G186 — implied return → rating) · Z4.5 (revising the target) · ★G88 comps *(the target multiple)* · ★G90 DCF *(the intrinsic cross-check)* · ★G94 football field *(IB — the range the target is drawn from)* · AM Z3.3 *(how PMs use targets)*.”
- `Z4.3` → `asset-management.z3.3` Security Selection — The Active Thesis — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `equity-research.z4.2` The Quarterly Earnings Cycle — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `equity-research.z4.4` Estimate Revisions & the Revision Cycle — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `equity-research.z3.5` Quality of Earnings & Forensic Analysis — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `equity-research.z3.6` Setting Estimates & Forecasting Scenarios — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `G192` The quarterly earnings cycle (the print, the call, the update) — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `G188` Earnings revisions & the estimate-revision cycle — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `G184` The estimate & the consensus — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.3` → `G124` Second-level thinking — “Z4.2 (★G192 — surprise/guidance occur in the cycle) · Z4.4 (★G188 — a surprise triggers revisions) · Z3.5 (earnings quality — is the beat real?) · Z3.6 (★G184 — surprise = actual vs. estimate) · Koller *(the expectations treadmill, conservation of value)* · ★G124 second-level thinking *(knowing the real bar)* · AM Z3.3 · HF Z3.x *(event-driven trading)*.”
- `Z4.4` → `asset-management.z3.3` Security Selection — The Active Thesis — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `equity-research.z4.3` Earnings Surprises & Company Guidance — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `equity-research.z4.2` The Quarterly Earnings Cycle — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `equity-research.z4.5` Ratings & Target Changes — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `equity-research.z3.6` Setting Estimates & Forecasting Scenarios — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `G193` The earnings surprise & company guidance — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `G192` The quarterly earnings cycle (the print, the call, the update) — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `G184` The estimate & the consensus — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `G125` Market efficiency (and its limits) — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z4.4` → `G196` The research franchise & analyst rankings (the II survey) — “Z4.3 (★G193 — surprises trigger revisions) · Z4.2 (★G192 — the cycle's rhythm) · Z4.5 (revisions move targets/ratings) · Z3.6 (★G184 — what's being revised) · ★G125 market efficiency *(AM — gradual information diffusion = the inefficiency)* · AM Z3.3 *(revision momentum as a factor)* · HF Z3.x *(trading the revision trend)* · ★G196 *(early revisions build the franchise)*.”
- `Z5.6` → `hedge-funds.z3.1` Idea Generation & Sourcing — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `asset-management.z2.4` Active Equity & the Style Box — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `equity-research.z1.6` The Research Team & the Analyst's Role — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `equity-research.z2.5` Branch — Buy-Side Research — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `equity-research.z5.1` The Research Franchise & Analyst Rankings — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `G194` Buy-side (in-house) research — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `G196` The research franchise & analyst rankings (the II survey) — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `G112` Information ratio (IR) — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”
- `Z5.6` → `G197` How research is paid for (the bundle, soft dollars & MiFID II unbundling) — “Z1.6 (the team structure the ladder sits in) · Z2.5 (★G194 — the buy-side destination) · Z5.1 (★G196 — the sell-side scoreboard) · ★G112 information ratio *(HF — the buy-side scoreboard)* · ★G197 *(economics reshaping the path)* · HF Z3.1 *(the buy-side analyst role)* · AM Z2.4 *(the active-management destination)*.”

### Real Estate

- `Z1.4` → `G1` IRR (Internal Rate of Return) — “★G1 (levered IRR)”
- `Z1.8` → `G1` IRR (Internal Rate of Return) — “★G1 (IRR)”
- `Z2.4` → `G231` The real estate development process — “★G231 (development = the opportunistic end)”
- `Z3.2` → `G219` The capitalization rate (cap rate) & direct capitalization — “★G219 (cap rate = NOI ÷ value — the valuation link)”
- `Z3.3` → `real-estate.z3.5` The Pro Forma & the Reversion — “Z3.5 (exit cap in the pro forma model). *Disambiguation anchors:* cap rate vs. yield/IRR/cash-on-cash (see Part 1)”
- `Z3.5` → `real-estate.z3.11` Underwriting the Return: IRR, Equity Multiple & Sensitivity (inherited) — “Z3.11 (IRR and equity multiple fall out of the pro forma). *Disambiguation anchor:* going-in vs. exit cap rate — see Part 1.”
- `Z3.7` → `G74` Coverage ratios — “★G74 (coverage ratios — inherited from PC, DSCR lives here)”
- `Z3.11` → `G1` IRR (Internal Rate of Return) — “★G1 (IRR)”
- `Z5.4` → `G224` Open-end vs. closed-end real estate funds — “★G224 (ODCE = the open-end core-fund universe)”

### Macro & Economics

- `Z1.2` → `macro-economics.z1.4` The Expenditure Identity (C + I + G + NX) — “Z1.4 (the expenditure identity — the loop as an equation)”
- `Z1.5` → `G253` The price indices (CPI, PCE, PPI) (Z3.2) — “★ G253 the price indices (how the adjustment is made). Across the graph: every return metric (IRR G1, yield G58, cap rate G219) has a real-vs-nominal reading the app should surface.”
- `Z1.5` → `G1` IRR (Internal Rate of Return) — “★ G253 the price indices (how the adjustment is made). Across the graph: every return metric (IRR G1, yield G58, cap rate G219) has a real-vs-nominal reading the app should surface.”
- `Z1.5` → `G58` Yield — “★ G253 the price indices (how the adjustment is made). Across the graph: every return metric (IRR G1, yield G58, cap rate G219) has a real-vs-nominal reading the app should surface.”
- `Z1.5` → `G219` The capitalization rate (cap rate) & direct capitalization — “★ G253 the price indices (how the adjustment is made). Across the graph: every return metric (IRR G1, yield G58, cap rate G219) has a real-vs-nominal reading the app should surface.”
- `Z1.8` → `G240` Unemployment & the labor market (Z1.9) — “★ G240 unemployment (a negative gap = high unemployment — the labor-market face of the same thing)”
- `Z2.4` → `G255` The credit cycle (Z4.1) — “★ G255 the credit cycle (lending = money creation)”
- `Z2.6` → `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) — “★ G259 the discount-rate channel & ERP (the risk-free rate **+ the premium** = the discount rate — the CAPM bridge, Z4)”
- `Z2.6` → `G27` Valuation multiples — “★ G27 valuation multiples (a multiple is the inverse of a discount rate built on this — *back-link*). Across the graph: **PE”
- `Z2.8` → `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) — “★ G259 the discount-rate channel (channel 2, formalized for valuation — Z4)”
- `Z2.12` → `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) — “★ G259 the discount-rate channel (r\* sets long-run discounting gravity). Across the graph: **AM/WM** (long-run capital-market assumptions hinge on r\*)”
- `Z3.8` → `macro-economics.z3.5` Inflation Expectations & Anchoring — “Z3.5 expectations (the sacrifice ratio depends on anchoring)”
- `Z4.4` → `G262` Sovereign debt & sovereign risk (Z5.4) — “★ G262 sovereign risk (the reflexive debt-ratio example, Z5)”
- `Z4.5` → `G258` Financial conditions (the rate & credit environment) (Z4.6) — “★ G258 financial conditions (the curve is a key input). Across the graph: **HF/AM** (curve trades, duration positioning)”
- `Z4.7` → `G248` The risk-free rate & the term structure of interest rates (Z2.6) — “★ G248 the risk-free rate (the base of the discount rate — **the two together close the WACC gap**)”
- `Z4.7` → `G27` Valuation multiples — “★ G27 valuation multiples (the inverse of the discount rate — *back-link*, IB/ER)”
- `Z4.7` → `G219` The capitalization rate (cap rate) & direct capitalization — “★ G219 cap rate (a property discount rate over the risk-free rate — *back-link*, RE)”
- `Z4.7` → `G258` Financial conditions (the rate & credit environment) (Z4.6) — “★ G258 financial conditions (the discount rate is a core component). Across the graph: **PE** (entry/exit multiples, the "why now" of pricing)”
- `Z4.10` → `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) — “★ G259 discount-rate channel & ERP”

### Fixed Income

- `Z2.1` → `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion — “Z2.2 (pricing as applied discounting)”
- `Z2.1` → `fixed-income.z2.7` Spot, Forward & Par Rates (the Curve Toolkit) — “Z2.7 (extracting discount factors)”
- `Z2.1` → `G248` The risk-free rate & the term structure of interest rates (Z2.6) — “★ G248 (the risk-free rate as the base discount rate)”
- `Z2.1` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR (YTM is an IRR — the PE bridge).”
- `Z2.2` → `asset-management.z2.8` Active Fixed Income — “AM Z2.8 (duration positioning is a bet on this).”
- `Z2.2` → `G265` Yield to maturity (& the meanings of yield) (Z2.5) — “★ G265 YTM (the y in the equation)”
- `Z2.3` → `G71` Original Issue Discount (OID) — “★ G71 OID (back-link — the private-market discount mechanics)”
- `Z2.3` → `G273` Municipal bonds & tax-equivalent yield (Z3.6) — “★ G273 munis (premium/discount tax treatment).”
- `Z2.5` → `G1` IRR (Internal Rate of Return) — “★ G1 IRR (the shared math)”
- `Z2.5` → `G170` The 4% rule / safe withdrawal rate — “★ G170 (WM's withdrawal math consumes this number).”
- `Z2.7` → `fixed-income.z2.1` Discounting & the Time Value of Money — “Z2.1 (discount factors)”
- `Z2.9` → `fixed-income.z5.4` Rates Derivatives at the Desk: Futures & Swaps (Usage Level) — “Z5.4 (futures/swaps as duration tools)”
- `Z2.9` → `G268` Convexity (Z2.10) — “★ G268 convexity (the correction)”
- `Z2.9` → `G284` Immunization & liability-driven investing (LDI) (Z5.8) — “★ G284 immunization (duration-matching as strategy)”
- `Z2.9` → `G69` Floating rate / Reference rate (SOFR) — “★ G69 floaters (the near-zero-duration case)”
- `Z2.10` → `hedge-funds.z2.3` Pairs Trades & Relative Value — “HF Z2.3 (convexity trades)”
- `Z2.10` → `G280` Agency MBS & prepayment (Z3.11) — “★ G280 MBS & ★ G285 callables (negative convexity's homes)”
- `Z2.10` → `G285` Callable bonds & embedded options (Z3.9) — “★ G280 MBS & ★ G285 callables (negative convexity's homes)”
- `Z2.10` → `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7) — “★ G259 (the discount-rate channel — long-duration assets are also the most *convex*, the VC/growth-equity rhyme).”
- `Z3.2` → `G267` Duration (& DV01) (Z2.9) — “★ G267 (duration = maturity case)”
- `Z3.2` → `G71` Original Issue Discount (OID) — “★ G71 OID (back-link — accretion math shared with loans).”
- `Z3.5` → `fixed-income.z2.4` Accrued Interest, Day Counts & the Dirty Price — “Z2.4 (discount-rate quoting)”
- `Z3.8` → `G267` Duration (& DV01) (Z2.9) — “★ G267 (the duration case)”
- `Z3.9` → `G268` Convexity (Z2.10) — “★ G268 (negative convexity)”
- `Z3.11` → `G268` Convexity (Z2.10) — “★ G268 (negative convexity — the defining pathology)”
- `Z4.8` → `G74` Coverage ratios — “★ G74/★ G29/★ G34 (back-links — the ratio kit)”
- `Z4.8` → `G29` Leverage — “★ G74/★ G29/★ G34 (back-links — the ratio kit)”
- `Z4.8` → `G34` Covenant — “★ G74/★ G29/★ G34 (back-links — the ratio kit)”
- `Z5.4` → `G280` Agency MBS & prepayment (Z3.11) — “★ G280 (convexity hedging)”
- `Z5.7` → `G170` The 4% rule / safe withdrawal rate — “★ G170 (the withdrawal math bond income feeds)”
- `Z5.8` → `fixed-income.z2.11` Hedging & Immunization Logic — “★ G267/Z2.11 (the math)”
- `Z5.8` → `G267` Duration (& DV01) (Z2.9) — “★ G267/Z2.11 (the math)”
- `Z5.8` → `G248` The risk-free rate & the term structure of interest rates (Z2.6) — “★ G248 (the liability discount rate).”

### Consumer Discretionary (Sector)

- `Z2.3` → `G196` The research franchise & analyst rankings (the II survey) — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).”
- `Z2.3` → `G230` Leasing & occupancy — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).”
- `Z2.3` → `sector-consumer-discretionary.z3.1` Comps: The Sector's Heartbeat Metric — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).”
- `Z2.3` → `sector-consumer-discretionary.z4.2` Reading the Books: Leases, Franchises & the Credit Footnote — “★G196 (disambiguation — the other "franchise") · real-estate.z2.2 / ★G230 (hospitality's property side — back-link, don't re-home) · sector-financials.z2.3 (the fee-machine kinship) · Z3.1 (comps travel here: comparable-property RevPAR is lodging's traffic × ticket) · Z4.2 (franchise accounting & the pass-through optics, deepened).”
- `Z2.4` → `G310` Normalized (mid-cycle) earnings & cyclical valuation (Z4.1) — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).”
- `Z2.4` → `G237` The business cycle (Z1.6) — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).”
- `Z2.4` → `sector-consumer-discretionary.z4.1` Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).”
- `Z2.4` → `sector-consumer-discretionary.z2.2` Brands, Apparel & Durables: Selling the Label, Not Just the Thing — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).”
- `Z2.4` → `G317` The franchise model (Z2.3) — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).”
- `Z2.4` → `sector-consumer-discretionary.z5.1` The Consumer Cycle: The Economy's Mood Ring — “★G310 (mid-cycle earnings — the auto valuation discipline) · ★G237 (the demand cycle at maximum beta) · Z4.1 (the Tesla problem — a factory priced as a platform) · Z2.2 (direct sales as channel-mix-with-statutes) · ★G317 (the dealer franchise — the model's other face) · Z5.1 (autos as the cycle's loudest instrument).”
- `Z5.1` → `G237` The business cycle (Z1.6) — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- `Z5.1` → `G127` Market cycles & the pendulum — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- `Z5.1` → `G255` The credit cycle (Z4.1) — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- `Z5.1` → `sector-consumer-discretionary.z1.2` The Economics of the Deferrable Purchase: Demand You Have to Win — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- `Z5.1` → `sector-consumer-discretionary.z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”
- `Z5.1` → `sector-consumer-discretionary.z2.4` Automobiles: The Hardest Business in the Sector — “★G237 / macro-economics.z1.6 · ★G127 · ★G255 (the inherited machinery) · macro-economics.z1.10 (the indicator dashboard) · sector-financials.z3.2 (the lender's mirror) · Z1.2 (the deferral option, cycled) · Z3.3 (downturns polarize) · Z2.4 (maximum beta).”

## 4. Mechanism statements — INFERRED (cash flows, collateral, balance sheets, settlement, funding)

### Private Equity

#### `private-equity.z1.2` — The PE Fund
- “Closed-end structure: finite life, no early redemption, capital committed up front but drawn over time.” *(terms: redemption)*

#### `private-equity.z1.5` — Capital Calls & Drawdowns
- “Committed → contributed (paid-in) → invested capital.” *(terms: paid)*

#### `private-equity.z1.6` — Committed, Contributed & Invested Capital
- “How fees draw on committed vs. invested capital at different stages.” *(terms: fees)*

#### `private-equity.z1.10` — Fund Economics: "2 and 20"
- “Evolution and fee pressure since the 2008 crisis (offsets, discounted co-invest).” *(terms: fee)*

#### `private-equity.z1.11` — Management Fees
- “Fee drag over a fund's life; first-time vs. mega-fund differences.” *(terms: fee)*
- “Paid quarterly/semi-annually in advance; drawn from commitments early, offset by exits later.” *(terms: paid)*

#### `private-equity.z1.12` — Other Fees & Fee Offsets
- “The fee categories and where they're charged (often at the portfolio-company level).” *(terms: fee)*
- “Management-fee offsets (historically 50–100%, trending to 100%) and what they do to economics.” *(terms: fee)*
- “ILPA pressure and the shift of fee-based value from GP to the partnership.” *(terms: fee)*

#### `private-equity.z1.13` — Carried Interest
- “Tied to the waterfall, gated by the hurdle, trued-up by catch-up, protected by clawback.” *(terms: waterfall)*

#### `private-equity.z1.14` — Distribution Waterfall
- “The standard steps, common to every waterfall.” *(terms: waterfall)*

#### `private-equity.z2.5` — The VC Investment Process
- “Staged funding as buying options; momentum signaling.” *(terms: funding)*

#### `private-equity.z2.8` — VC Term Sheet — Control Terms ★ GLOBAL (part of G46)
- “Drag-along/tag-along; transfer rights, pre-emption, ROFR; information rights.” *(terms: transfer)*

#### `private-equity.z2.11` — Capitalization Table (Cap Table)
- “The exit waterfall as read off the cap table.” *(terms: waterfall)*

#### `private-equity.z2.19` — Minority Shareholder Rights
- “Anti-dilution; tag-along; exit rights and redemption.” *(terms: redemption)*

#### `private-equity.z2.22` — Sources & Uses of Funds
- “The funding mix and where each layer sits in risk terms.” *(terms: funding)*
- “Uses: equity purchase, existing-debt repayment, transaction fees, minimum cash.” *(terms: repay, fees)*

#### `private-equity.z3.19` — Equity Documentation
- “Key provisions: board, reserved matters, transfers, leaver provisions, drag/tag.” *(terms: transfer)*

#### `private-equity.z4.17` — Dividend Recapitalization
- “Risk transferred to the company; LP and reputational optics.” *(terms: transfer)*

#### `private-equity.z5.2` — The Limited Partnership Agreement (LPA)
- “Key terms: term & extensions, investment period, fees, carry, waterfall, hurdle, GP commit, key-man, no-fault divorce, LPAC, recycling, default remedies.” *(terms: waterfall, fees)*

#### `private-equity.z5.3` — The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11
- “American / deal-by-deal waterfalls, step by step.” *(terms: waterfall)*

#### `private-equity.z5.10` — Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3
- “The "IRR conundrum" (reinvestment assumptions, early-distribution distortion, manipulation) and MIRR as a partial fix.” *(terms: distribution)*

#### `private-equity.z5.11` — IRR
- “Sensitivity to timing and early distributions; the conundrum and manipulation tactics.” *(terms: distribution)*

#### `private-equity.z5.13` — DPI, RVPI & TVPI
- “Definitions on a paid-in basis; DPI = realized, RVPI = NAV/unrealized, TVPI = DPI + RVPI.” *(terms: paid)*

#### `private-equity.z5.17` — Co-investment
- “What co-investment is and the LP attractions (lower blended fees, return enhancement, selection).” *(terms: fees)*

### Private Credit

#### `private-credit.z1.1` — What Is Private Credit?
- “The simple model: originate a loan, earn the coupon and fees, get repaid (or restructure) — return is contractual income, not capital appreciation.” *(terms: fees)*
- “Private credit vs. private equity: a lender's fixed, senior, downside-protected claim vs. an owner's residual, unlimited-upside stake — two sides of the same deal.” *(terms: lend)*
- “The umbrella of strategies (direct lending → mezzanine → distressed → specialty) as one spectrum by seniority and risk.” *(terms: lend)*
- “Why the asset class exists at all: a structural lending gap left by banks (Z1.2).” *(terms: lend)*

#### `private-credit.z1.2` — Why Private Credit Exists: Bank Retrenchment & Disintermediation
- “The drivers: Basel III capital rules, Dodd-Frank, the Leveraged Lending Guidance, and post-crisis bank risk aversion.” *(terms: lend)*
- “Disintermediation: lending moving from regulated deposit-funded balance sheets to fund-funded asset managers.” *(terms: balance sheet, lend, deposit)*
- “The supply/demand fit: borrowers needing capital, institutions needing yield.” *(terms: borrow)*

#### `private-credit.z1.5` — The Middle Market
- “Segmentation: lower MM (≈ <$25M EBITDA), core MM (≈ $25–75M), upper MM (≈ $75–100M+); definitions vary by lender.” *(terms: lend)*
- “Why the middle market is structurally underserved (too big for bank relationship lending, too small for the bond/BSL market).” *(terms: lend)*
- “How segment choice drives everything: deal size, pricing, leverage, competition, and lender scale.” *(terms: lend)*
- “The move up-market over time as funds got bigger (and the convergence with syndicated lending at the top).” *(terms: lend)*

#### `private-credit.z1.6` — Why Borrowers Choose Private Credit
- “Speed and certainty of execution (one lender, no syndication/ratings process).” *(terms: lend)*

#### `private-credit.z1.7` — Private Credit vs. the Broadly Syndicated Loan (BSL) Market
- “How a borrower (and its sponsor) chooses between them.” *(terms: borrow)*

#### `private-credit.z1.10` — BDC Regulation, Leverage & Asset Coverage
- “The RIC distribution mandate and its cash-flow implications.” *(terms: distribution)*

#### `private-credit.z1.11` — Sponsored vs. Non-Sponsored Lending
- “Non-sponsored (direct-to-borrower): higher origination cost, more diligence to do yourself, often higher pricing and stronger terms, but harder to source at scale.” *(terms: borrow)*
- “How the split shapes sourcing, underwriting depth, pricing, and the lender–owner relationship.” *(terms: lend)*

#### `private-credit.z1.12` — How Private Lenders Make Money
- “The income stack: spread over the reference rate, OID, arrangement/upfront fees, and ongoing amendment/consent fees.” *(terms: fees)*
- “Call protection capturing yield when loans repay early.” *(terms: repay)*
- “The leverage multiplier (fund-level borrowing on top of a senior loan book).” *(terms: borrow)*

#### `private-credit.z1.13` — Seniority, Security & the Capital Structure ★ GLOBAL (part of G78)
- “Security and collateral as downside protection; the equity cushion beneath the loan.” *(terms: collateral)*
- “How seniority maps directly to recovery in a default (the lender's safety net).” *(terms: lend)*

#### `private-credit.z1.14` — Floating Rate & the Income Profile
- “Why floating rate protects lenders (and stresses borrowers) when rates climb — the 2022–2024 rate cycle as the live case.” *(terms: borrow, lend)*

#### `private-credit.z1.15` — Risk & Return Positioning of Private Credit
- “Historically low realized loss rates in senior direct lending (seniority + security + covenants + workout effort).” *(terms: lend)*

#### `private-credit.z1.16` — The Private Credit J-curve (or the lack of one)  (deepens ★ G4)
- “Why the PE J-curve (★ G4) is deep and slow but the credit one is shallow and short: income arrives immediately, there's no multi-year "blind period" of fees-only.” *(terms: fees)*

#### `private-credit.z1.18` — The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7)
- “The fiduciary and reporting relationship (shared with PE) but with income distributions rather than back-ended carry.” *(terms: distribution)*
- “Lower fee load, incentive fees on income, and the alignment questions fund-level leverage raises.” *(terms: fee, fees)*

#### `private-credit.z2.2` — Direct Lending
- “Typical economics (spread + OID + fees + call protection) and the low historical loss rate.” *(terms: fees)*

#### `private-credit.z2.3` — Unitranche
- “The concept: one facility, one rate, one lender relationship — replacing a senior+sub structure.” *(terms: lend)*
- “The hidden plumbing: first-out/last-out (FOLO) tranching via an Agreement Among Lenders (AAL).” *(terms: lend)*
- “The borrower appeal (speed, certainty, simplicity) and why it took share from both syndicated senior and mezzanine.” *(terms: borrow)*

#### `private-credit.z2.4` — Second Lien Loans
- “The intercreditor relationship with the first lien (payment vs. lien subordination, standstills).” *(terms: payment)*
- “When a borrower uses a 1L/2L structure vs. a unitranche.” *(terms: borrow)*
- “Recovery implications of being second in line on the collateral.” *(terms: collateral)*

#### `private-credit.z2.7` — Loan-to-Own / Distressed-for-Control
- “Why it blurs the credit/PE line (a lender becomes an owner).” *(terms: lend)*

#### `private-credit.z2.9` — Specialty Finance
- “The common thread: lend against a defined asset or cash-flow stream, not a corporate balance sheet.” *(terms: balance sheet, lend)*

#### `private-credit.z2.10` — Asset-Based Lending (ABL)
- “The mechanic: a borrowing base = eligible collateral × advance rates (e.g., 85% of receivables, 50% of inventory).” *(terms: collateral, borrow)*
- “Why ABL is lower-risk/lower-yield than cash-flow lending (repayment comes from the assets).” *(terms: lend, repay)*
- “Monitoring via borrowing-base certificates and field exams.” *(terms: borrow)*
- “When a borrower is an ABL candidate vs. a cash-flow candidate.” *(terms: borrow)*

#### `private-credit.z2.11` — Venture Debt
- “The model: lend against the backing of strong VC investors and growth, not current cash flow.” *(terms: cash flow, lend)*

#### `private-credit.z2.12` — Real Estate Debt / CRE Lending
- “Bridge, transitional, and construction lending; LTV as the master risk gauge.” *(terms: lend)*

#### `private-credit.z2.13` — Infrastructure Debt
- “How the return and risk profile differs from corporate direct lending.” *(terms: lend)*

#### `private-credit.z2.14` — NAV Lending & Fund Finance
- “Why this market exploded — and how subscription lines flatter reported IRRs by deferring capital calls.” *(terms: capital call)*
- “This node directly fills PE-map gap #10 (fund finance / NAV lending).” *(terms: lend)*

#### `private-credit.z2.16` — Structured Credit & CLOs (as a strategy)
- “Investing across the tranches (CLO equity/mezz) vs. issuing a CLO to finance direct lending.” *(terms: lend)*

#### `private-credit.z3.2` — Deal Sourcing & Origination Channels
- “Channels: sponsor coverage (the dominant one), agented/club deals, proprietary/direct, and add-ons to existing borrowers (incumbency).” *(terms: borrow)*

#### `private-credit.z3.3` — Credit Due Diligence & Underwriting  (deepens ★ G28)
- “The lender's distinct lens vs.” *(terms: lend)*
- “PE's: can they service and repay the debt, and what do we recover if not?” *(terms: repay)*

#### `private-credit.z3.4` — Credit Analysis: Cash Flow, Leverage & Coverage
- “The three questions: interest serviceability (coverage), principal repayment (deleveraging / free cash flow), and downside (recovery).” *(terms: cash flow, repay)*
- “Leverage seen as the lender's risk gauge, not the sponsor's return amplifier.” *(terms: lend)*

#### `private-credit.z3.5` — EBITDA, Add-Backs & Adjusted EBITDA in Credit  (deepens ★ G24)
- “The lender's discipline: haircutting management's adjusted EBITDA.” *(terms: lend)*

#### `private-credit.z3.7` — Loan Pricing & Economics
- “The components: spread (G70), base rate + floor (G69), OID (G71), arrangement/upfront fees, and call protection (G72).” *(terms: fees)*

#### `private-credit.z3.8` — Original Issue Discount (OID)
- “Why lenders use it (yield enhancement, downside buffer) and borrowers accept it.” *(terms: borrow, lend)*

#### `private-credit.z3.9` — Call Protection & Prepayment Economics
- “Why early repayment is the lender's enemy (loans rarely run to maturity — hence yield-to-3-year).” *(terms: lend, repay)*

#### `private-credit.z3.11` — Financial Covenants  (deepens ★ G34)
- “How a covenant breach hands the lender a seat at the table early.” *(terms: lend)*

#### `private-credit.z3.13` — The Borrowing Base (ABL structuring)
- “Eligible collateral and advance rates (e.g., 85% of eligible receivables, 50% of inventory).” *(terms: collateral)*
- “The borrowing-base certificate and how availability flexes with the assets.” *(terms: borrow)*
- “Reserves, ineligibles, and field exams.” *(terms: reserves)*

#### `private-credit.z3.14` — Loan-to-Value & Asset Coverage in Structuring
- “How LTV (asset value) differs from leverage (cash flow) as a sizing tool.” *(terms: cash flow)*

#### `private-credit.z3.16` — The Intercreditor Agreement
- “Ranking first vs. second lien; payment vs. lien subordination; standstill periods.” *(terms: payment)*
- “The Agreement Among Lenders (AAL) and first-out/last-out mechanics inside a unitranche.” *(terms: lend)*

#### `private-credit.z3.18` — Sponsor Dynamics & Documentation Leverage
- “The erosion of lender protections in competitive, capital-flooded markets.” *(terms: lend)*

#### `private-credit.z4.1` — Portfolio Monitoring & Credit Surveillance
- “The information edge of a private, relationship lender vs. a public bondholder.” *(terms: lend)*

#### `private-credit.z4.2` — Covenant Compliance, Headroom & Amendments  (deepens ★ G34)
- “Covenant testing and the difference between a technical (covenant) and a payment breach.” *(terms: payment)*
- “Amendment and waiver requests; amend-and-extend; the fees lenders charge for consent.” *(terms: lend, fees)*

#### `private-credit.z4.4` — Default & Events of Default
- “Payment default vs. covenant default vs. cross-default; acceleration rights.” *(terms: payment)*
- “The lender's options at default: waive, amend, forbear, restructure, or enforce.” *(terms: lend)*
- “How the decision depends on recovery prospects and the borrower's viability.” *(terms: borrow)*

#### `private-credit.z4.5` — Workouts & Out-of-Court Restructuring
- “Why workout capability is a core competitive edge for a lender (Z1.17).” *(terms: lend)*

#### `private-credit.z4.10` — Credit Loss Rates & Loss Experience
- “The arithmetic: loss rate = PD × LGD; gross yield − loss rate − fees = net return.” *(terms: fees)*
- “The historically low loss experience of senior direct lending across cycles.” *(terms: lend)*

#### `private-credit.z4.12` — Non-Accrual Loans & PIK in Stress  (deepens ★ G73)
- “Non-accrual: when repayment is doubtful, income stops being recognized — hitting reported yield and NAV.” *(terms: repay)*
- “PIK as a red flag (a struggling borrower conserving cash).” *(terms: borrow)*

#### `private-credit.z5.1` — Private Credit Fund Formation & Vehicles  (deepens ★ G20)
- “How the LPA differs from a PE LPA (distribution mechanics, leverage provisions, redemption in evergreens).” *(terms: redemption, distribution)*

#### `private-credit.z5.2` — Private Credit Fund Economics & Fees  (deepens ★ G8/★ G9/★ G10)
- “The lower load: ~1% management fee, incentive ~10–15% — often on income (not just gains) above a hurdle (≈6–7%).” *(terms: fee)*
- “The BDC twist: management fee on gross assets (including leverage) — and the misalignment critique that it rewards levering up.” *(terms: fee)*

#### `private-credit.z5.5` — Performance Measurement in Private Credit  (deepens ★ G1/★ G2)
- “Why net-of-losses return (gross yield − loss rate − fees) is the truest measure.” *(terms: fees)*

#### `private-credit.z5.6` — Yield & Income Metrics
- “How OID and fees lift yield above the coupon; how call protection defends it.” *(terms: fees)*

#### `private-credit.z5.7` — The Cliffwater Direct Lending Index (CDLI)
- “Its limits: BDC-sourced (a survivorship/selection question), U.S.-only, direct-lending-only.” *(terms: lend)*

#### `private-credit.z5.8` — Benchmarking & Index Comparisons
- “PME-style comparison: what the same cash flows would have earned in public credit.” *(terms: cash flow)*

#### `private-credit.z5.11` — Portfolio Construction & Diversification (Lender Side)
- “Diversification by borrower, sector, sponsor, geography, and vintage; concentration limits.” *(terms: borrow)*

#### `private-credit.z5.12` — BDC Structure, Economics & the Public Market  (deepens ★ G64)
- “The BDC fee model (gross-asset fees + income/gains incentive) and dividend coverage.” *(terms: fee, fees)*
- “Non-traded/perpetual BDCs and the retail/wealth distribution wave.” *(terms: distribution)*

#### `private-credit.z5.13` — Private Credit Risk Management  (deepens PE Z5.21)
- “Leverage risk on two levels — the borrower's and the fund's (G67).” *(terms: borrow)*
- “Liquidity/redemption risk in evergreen vehicles; rate risk (floating-rate mitigates); concentration risk.” *(terms: redemption)*

### Investment Banking

#### `investment-banking.z1.1` — What Is Investment Banking?
- “The simple model: a bank sells advice and access to capital markets, earning fees rather than holding assets to maturity.” *(terms: fees)*

#### `investment-banking.z1.2` — What Banks Actually Do: The Three Franchises
- “Advisory: sell-side and buy-side M&A, restructuring, fairness opinions — paid on success.” *(terms: paid)*
- “Capital markets: equity capital markets (ECM) and debt capital markets (DCM) — raising money by issuing securities, paid via the underwriting spread.” *(terms: paid)*

#### `investment-banking.z1.3` — Sell-Side vs. Buy-Side
- “Who sits on each side and what each is paid for (fees and spreads vs. investment returns and carry).” *(terms: paid, fees)*
- “Why the same person's skills transfer across the line — and why the classic career path runs sell-side analyst → buy-side associate.” *(terms: transfer)*

#### `investment-banking.z1.7` — How Banks Make Money: Advisory Fees & Underwriting Spreads
- “Advisory (M&A) fees: success fees scaled to deal size (often with retainers and "Lehman formula"-style tiers); paid only if the deal closes.” *(terms: paid, fees)*
- “Underwriting spread (G103): the gross spread between what the bank pays the issuer and what it sells to investors — split into management fee, underwriting fee, and selling concession.” *(terms: pays, fee)*
- “Restructuring fees (monthly + completion); financing fees on arranged debt.” *(terms: fees)*

#### `investment-banking.z1.8` — The Pitch and the Mandate
- “The engagement letter: scope, the success fee, exclusivity, indemnification, tail provisions.” *(terms: fee)*

#### `investment-banking.z1.9` — The Deal Team & the Analyst's Role
- “The analyst's core outputs: the model, the pitchbook, the comps, the data room, the buyer/lender outreach.” *(terms: lend)*

#### `investment-banking.z1.10` — The Regulatory & Reputational Frame
- “The information barrier ("Chinese wall") between banking and research/trading, post-Global-Settlement.” *(terms: settle)*

#### `investment-banking.z1.12` — How IB Connects to PE and Private Credit
- “IB → PE: sell-side advisor on the deals PE buys and sells; the IPO route for exits; the LBO/valuation toolkit PE borrows wholesale.” *(terms: borrow)*
- “IB → Private Credit: the LevFin desk originates and syndicates the very loans direct lenders compete to hold (and increasingly lose share to).” *(terms: lend)*
- “Why studying all three together reveals one deal seen from three seats (advisor, owner, lender).” *(terms: lend)*

#### `investment-banking.z2.1` — The Investment Banking Product Spectrum
- “The two families: advisory (M&A, Restructuring — paid on success, capital-light) and capital markets (ECM, DCM, LevFin — paid on the spread, distribution-driven).” *(terms: paid, distribution)*
- “How the required skillset differs across branches (negotiation/process vs. markets/distribution vs. structuring/credit).” *(terms: distribution)*

#### `investment-banking.z2.3` — Buy-Side vs. Sell-Side M&A Mandates
- “Sell-side: prepare the asset, run the auction, maximize price and certainty (the bulk of fee revenue).” *(terms: fee)*

#### `investment-banking.z2.4` — Accretion / Dilution & the Merger Model
- “The intuition: a deal is accretive if the target's earnings yield exceeds the after-tax cost of funding it (cheap debt = accretive; expensive stock = dilutive).” *(terms: funding)*

#### `investment-banking.z2.11` — Leveraged Finance Defined
- “The bridge to Private Credit: the leveraged loan a LevFin desk syndicates to institutional investors is the same instrument a direct lender holds privately.” *(terms: lend)*

#### `investment-banking.z2.12` — The Leveraged Debt Toolkit
- “Unitranche (★ G68): the single blended instrument — here arranged/distributed by the bank, vs. held by a direct lender in the Credit module.” *(terms: lend)*

#### `investment-banking.z2.13` — Syndication, Covenants & Documentation in LevFin
- “Security, lien priority, and intercreditor terms (★ G78, ★ G79) — the same documents the Credit module's lender side negotiates.” *(terms: lend)*

#### `investment-banking.z2.14` — Restructuring Advisory Defined
- “The two sides: company-side (debtor advisory) vs. creditor-side (representing lenders/bondholders).” *(terms: lend)*
- “The fee model: monthly retainers + a completion fee, regardless of market direction.” *(terms: fee)*

#### `investment-banking.z2.15` — Restructuring Analytics & the Distressed Toolkit
- “The valuation waterfall: enterprise value flows down the debt stack by seniority, determining who recovers and who's impaired (the "fulcrum security").” *(terms: waterfall)*

#### `investment-banking.z3.2` — The Three Methodologies (overview)
- “Intrinsic valuation (DCF): value off the company's own projected cash flows — rigorous, but assumption-sensitive.” *(terms: cash flow)*

#### `investment-banking.z3.4` — Precedent Transactions Analysis
- “When it's most useful: thin comps, hard-to-forecast cash flows, M&A context.” *(terms: cash flow)*

#### `investment-banking.z3.8` — Supplemental Valuation Methods
- “M&A premiums analysis: valuing off premiums paid over unaffected share prices.” *(terms: paid)*

#### `investment-banking.z3.10` — The Pitch & Winning the Mandate
- “The engagement letter: scope, success fee, exclusivity, tail.” *(terms: fee)*

#### `investment-banking.z3.14` — Signing, Closing & Announcement
- “Break fees, reverse break fees, and deal-protection devices.” *(terms: fees)*

#### `investment-banking.z4.6` — When Deals Break or Restructure
- “Deal breaks: failed conditions, financing falling through, regulatory blocks, walk-aways — and break/reverse-break fees.” *(terms: fees)*

#### `investment-banking.z5.1` — The Franchise: What a Bank Is Really Selling
- “The components: brand, league-table credibility, sector expertise, distribution to the buy-side, and balance sheet.” *(terms: balance sheet, distribution)*
- “Bulge-bracket franchise (scale, balance sheet, full product) vs. boutique franchise (independence, advice, no conflicts).” *(terms: balance sheet)*

#### `investment-banking.z5.4` — How Banks Compete: Scale vs. Boutique, and Regulation
- “Bulge-bracket model: balance sheet, full product suite, financing power, global reach — and the conflicts that come with it.” *(terms: balance sheet)*
- “Elite-boutique model: conflict-free advice, senior attention, no lending — and why the model has gained share post-2008.” *(terms: lend)*

#### `investment-banking.z5.6` — Where Investment Banking Is Heading
- “Private capital's rise: as sponsors and direct lenders grow, banks both serve them and compete with them (ties to the LevFin-vs-private-credit dynamic).” *(terms: lend)*
- “The blurring boundary: banks building private-capital arms; the buy-side disintermediating fees.” *(terms: fees)*

### Hedge Funds

#### `hedge-funds.z1.2` — The Origin: A.W. Jones & the Hedged Structure
- “The three structural innovations that all survive today: the long/short hedge, the use of leverage, and the performance fee that aligns manager and investor.” *(terms: fee)*

#### `hedge-funds.z1.3` — Alpha vs. Beta — Why Hedge Funds Exist
- “"Alpha is scarce and zero-sum-ish": Sharpe's arithmetic — in aggregate, active management can't beat the market before costs, so the average manager underperforms after fees (deep version in Z5.x).” *(terms: fees)*

#### `hedge-funds.z1.5` — How Hedge Funds Make Money: "2 and 20," the High-Water Mark & Hurdles
- “The two components (management fee to keep the lights on; performance fee as the real prize) and the 80/20 profit split — the same ★ G9 node as PE, with the HF-specific nuances layered on.” *(terms: fee)*
- “High-water mark (G118): the peak-NAV rule — after a loss, the manager earns no performance fee until investors are made whole, which is why a bad year is doubly painful and can trigger team departures.” *(terms: fee)*
- “Fee compression and its drivers: the shift toward "1-and-15," founders' share classes, and the divergence between commodity strategies and scarce, capacity-constrained ones.” *(terms: fee)*

#### `hedge-funds.z1.6` — Prime Brokerage & the Financing Plumbing
- “What a prime broker does: clears and settles trades, lends the securities that make short selling possible, lends the cash/margin that makes leverage possible, holds assets in custody, and provides reporting.” *(terms: settle, lend, custody)*

#### `hedge-funds.z1.7` — Liquidity Terms & the Liquidity Mismatch
- “Lock-up periods (initial and rolling), redemption frequency (monthly/quarterly/annual) and notice periods, and why they exist (to prevent forced selling into a panic).” *(terms: redemption)*

#### `hedge-funds.z1.8` — Absolute Return & the Hedge Fund Mandate
- “Why absolute return justifies the fee and the freedom: it requires the short book and the hedging that long-only can't use.” *(terms: fee)*

#### `hedge-funds.z1.10` — How Hedge Funds Connect to IB, PE & Private Credit
- “HF ↔ PE: both are buy-side performance-fee businesses chasing alpha, but on opposite liquidity and control axes — PE takes control of private companies for years; most HFs take minority positions in public securities they can exit daily.” *(terms: fee)*
- “HF ↔ Private Credit: credit and distressed hedge funds (Z2.8) trade the same instruments direct lenders hold — and increasingly some HFs originate private credit themselves, blurring the line.” *(terms: lend)*
- “The unifying lesson: one capital market, four seats — the bank advises and finances, PE owns, private credit lends and holds, the hedge fund trades for mispricing.” *(terms: lend)*

#### `hedge-funds.z2.2` — Long/Short Equity Defined
- “Why it scales less well than it looks: the short book is hard, borrow is finite, and crowded longs/shorts move together.” *(terms: borrow)*

#### `hedge-funds.z2.6` — Merger (Risk) Arbitrage
- “What the spread pays you for: deal-break risk (regulatory, financing, shareholder vote, MAC clauses) and time — it's an insurance-like return, small and steady until a deal breaks and it isn't.” *(terms: pays)*

#### `hedge-funds.z2.8` — Credit-Focused & Distressed Hedge Funds
- “The bridge back to Private Credit: these funds trade the very instruments the credit module's lenders originate and hold — so they reuse the credit glossary wholesale: ★ G61 recovery/LGD, ★ G62 default/PD, ★ G78 security/lien priority, ★ G79 intercreditor, ★ G81 workout, ★ G82 non-accrual/watch-list, ★ G33 debt stack, ★ G34 covenant.” *(terms: lend)*

#### `hedge-funds.z2.11` — Multi-Strategy & the Platform (Pod) Model
- “The pass-through fee economics (revisited from Z1.5): investors bear the actual costs, including the intense competition for pod talent, plus a performance cut.” *(terms: fee)*
- “Why this model now commands an outsized share of industry capital and the best-paid seats.” *(terms: paid)*

#### `hedge-funds.z3.3` — The Investment Thesis: Variant Perception & Catalyst
- “Long vs. short theses and their asymmetry: a short thesis must also answer "what's the catalyst and what's my borrow?" (ties to ★ G109).” *(terms: borrow)*

#### `hedge-funds.z3.5` — Risk Management
- “Drawdown as the operative metric (★ G116): peak-to-trough loss is what triggers redemptions and ends careers, so HF risk management centers on drawdown control, not tracking error — the absolute-return mandate (Z1.8) made concrete.” *(terms: redemption)*

#### `hedge-funds.z3.6` — Systematic Portfolio Construction & Execution
- “The transfer coefficient (★ G115 component): the correlation between the portfolio you can build (with costs and constraints) and the ideal "paper" portfolio — and how the long-only constraint alone can halve a strategy's information ratio (Grinold & Kahn).” *(terms: transfer)*

#### `hedge-funds.z3.8` — Exit & Trade Management
- “Liquidity at the exit: can you actually get out at scale without moving the price? — the link back to ★ G119 and to the liquidity-matching of the fund's own redemption terms.” *(terms: redemption)*

#### `hedge-funds.z4.5` — The Stress Test: What 2008 (and Other Crises) Taught
- “2008 as the canonical case: prime-broker counterparty risk (Lehman's collapse trapping client assets), the redemption wave (the liquidity mismatch of Z1.7 made real), forced deleveraging, and the funds that gated vs. those that paid out.” *(terms: paid, redemption)*

#### `hedge-funds.z5.1` — The Hedge Fund Firm as a Business
- “The economics of the firm: management fees fund the business; performance fees and the principals' own capital are the wealth engine — and the platform model's pass-through economics change the calculus entirely.” *(terms: fees)*

#### `hedge-funds.z5.2` — Performance Measurement: Sharpe, Information Ratio & Attribution
- “Attribution: decomposing returns into alpha vs. beta (★ G106/★ G107) — how much was skill vs. just market exposure — and into factor contributions; the test of whether the fee was earned.” *(terms: fee)*
- “Sharpe's arithmetic, revisited: in aggregate, active management is worse than zero-sum after fees — so the average fund disappoints, and identifying the persistent outperformers ex ante is the LP's hard problem.” *(terms: fees)*

#### `hedge-funds.z5.3` — The Investor Base & Raising Capital
- “Retaining capital: transparency, reporting, and the brutal reality that a bad drawdown (the high-water-mark trap) triggers redemptions exactly when the manager most needs stable capital — the run dynamic of Z1.7.” *(terms: redemption)*

#### `hedge-funds.z5.4` — Allocating to Hedge Funds — The LP's View
- “Fee-adjusted thinking: evaluating net-of-fee returns, and the "five myths about fees" — how fee structures (not just levels) affect the investor's real outcome (Grinold & Kahn).” *(terms: fee, fees)*

#### `hedge-funds.z5.5` — The Fee Debate & Alignment
- “The alignment logic: the performance fee is meant to make the manager think like the investor — but only the upside is shared, creating an option-like incentive to take risk (heads I win, tails you lose), partly offset by the manager's own capital and the high-water mark.” *(terms: fee)*
- “The pressure on fees: the rise of cheap beta and factor "smart beta" (★ G107) has compressed fees for commodity strategies, even as scarce, capacity-constrained strategies (and the platforms' pass-through) command more.” *(terms: fees)*
- “"Five myths about fees" (Grinold & Kahn): why headline fee levels mislead, and how to compare products with different structures on a true net basis.” *(terms: fee, fees)*
- “The verdict the literature keeps circling: fees are justified only by persistent net-of-fee alpha, which is scarce — so the debate is really the alpha-sustainability question of Z5.6.” *(terms: fee, fees)*

#### `hedge-funds.z5.6` — Where Hedge Funds Are Heading
- “Fee compression and the barbell: cheap passive/factor products on one end, expensive scarce-alpha and pass-through platforms on the other, squeezing the undifferentiated middle.” *(terms: fee)*

### Asset Management

#### `asset-management.z1.1` — What Is Asset Management?
- “The simple model: a manager pools money from many investors (or runs it for one big one), buys a diversified portfolio of securities, and charges a fee measured as a slice of the assets — the opposite of the performance-fee, absolute-return hedge-fund model.” *(terms: fee)*

#### `asset-management.z1.2` — The Buy-Side's Two Halves: Asset Management vs. Hedge Funds
- “The divide, axis by axis: objective (relative return ★ G157 vs. absolute return ★ G135), fees (a fee on assets ★ G151 vs. 2-and-20 ★ G9), tools (long-only and unlevered vs. short, leverage, derivatives), risk metric (tracking error ★ G141 vs. drawdown ★ G116), constraint (fiduciary/diversified ★ G155 vs. lightly-regulated/concentrated), and business (gather assets at scale vs. generate scarce alpha).” *(terms: fee, fees)*

#### `asset-management.z1.3` — Active vs. Passive Investing — The Defining Split
- “The passive case in one line: since the market return is, by arithmetic, the average return of all investors before costs, the cheapest way to capture it is to own the whole index and pay almost nothing — and that reliably beats the average active manager after fees (deep version of the cost argument in Z5, ★ G150).” *(terms: fees)*
- “The active case in one line: markets are not perfectly efficient (★ G125), so a skilled manager can find mispriced securities and beat the benchmark — if their skill exceeds their fees, which the evidence says is rare and hard to identify ex ante.” *(terms: fees)*
- “Most "active" money sits closer to the benchmark than its fees imply (the closet-indexer problem, ★ G142).” *(terms: fees)*
- “Why this is the question: it determines the fee you pay, the tracking error you accept, and the entire economics of the manager you hire — and the decades-long shift of money from active to passive is the dominant structural story in the industry.” *(terms: fee)*

#### `asset-management.z1.5` — Fund & Firm Structures
- “The ETF (★ G139): an exchange-listed fund that trades intraday and stays near its underlying value through in-kind creation/redemption by authorized participants — cheaper and more tax-efficient than a mutual fund, and the vehicle driving the passive boom.” *(terms: redemption)*
- “The separately managed account / institutional mandate (★ G153): a portfolio run for one large client who owns the securities directly, with custom guidelines, fees, and reporting — the institutional counterpart to a pooled fund.” *(terms: fees)*

#### `asset-management.z1.6` — How Asset Managers Make Money: AUM-Based Fees & Scale
- “The model: a fee of anywhere from ~3–5 basis points (a broad index ETF) to ~50–100+ bps (active equity) on AUM, charged whether the fund wins or loses — predictable, recurring revenue that scales with assets, not performance.” *(terms: fee)*
- “Why scale is everything: costs are largely fixed (one research team, one platform), so each incremental dollar of AUM is high-margin — which drives relentless consolidation, the race to cut fees, and the dominance of the largest players (the ★ G150 cost-drag story is the flip side of this).” *(terms: fees)*
- “The fee-compression spiral: passive's low fees drag the whole industry's fees down, squeezing the undifferentiated active middle and forcing managers toward either ultra-cheap scale (index) or genuinely scarce active skill — the barbell.” *(terms: fee, fees)*
- “The economics of the firm: management fees fund the business and the profits; distribution (getting into 401(k) menus, advisor platforms, and model portfolios) is as decisive as investment skill.” *(terms: distribution, fees)*

#### `asset-management.z1.7` — Fiduciary Duty & the Prudent Investor
- “Where it bites: suitability of investments to the mandate, the duty to control costs (a high-fee closet indexer can be a fiduciary problem), conflicts of interest (proprietary products, soft dollars), and the duty to monitor.” *(terms: fee)*

#### `asset-management.z1.8` — Market Efficiency & Why Most Active Managers Lag
- “The implication for strategy: efficient corners (large-cap US equities) reward cost discipline and indexing; less-efficient corners (small-cap, emerging markets, distressed) reward depth and may justify active fees — the same inefficiency-map the hedge-fund module uses, read from the long-only seat.” *(terms: fees)*
- “The behavioral counterpoint (Malkiel Ch. 10, Graham throughout): markets are moved by crowds and emotion (bubbles, the pendulum ★ G127), so inefficiency is real — but exploiting it consistently, net of fees, is what almost no one does.” *(terms: fees)*

#### `asset-management.z1.9` — Where Asset Management Sits on the Buy-Side
- “AM ↔ Wealth Management (the sibling not built here): wealth management / private-client advisory is the retail distribution and allocation layer that packages asset-management products for individuals — flag the connection, build it later.” *(terms: distribution)*
- “The unifying lesson: one capital market, now five seats — the bank advises and finances, PE owns private companies, private credit lends and holds, the hedge fund trades public securities for absolute return, and the asset manager holds public securities for a benchmark-relative return at scale, as a fiduciary.” *(terms: lend)*

#### `asset-management.z2.2` — The Index Fund
- “The mechanics: replicate the index (full replication for liquid indices, sampling for broad/illiquid ones), reinvest dividends, and minimize the only thing that matters — tracking difference (★ G141), which for a good index fund is essentially just the fee.” *(terms: fee)*
- “Why it wins: near-zero cost, broad diversification (★ G146), tax efficiency, and the arithmetic certainty of capturing the market return — which, after fees, beats the average active manager (the ★ G150 Bogle argument).” *(terms: fees)*

#### `asset-management.z2.3` — The ETF & Creation/Redemption
- “The creation/redemption mechanism: when the ETF trades above its underlying value, an authorized participant (AP — a large bank/market-maker) buys the basket, delivers it to the fund for new ETF shares, and sells them (and the reverse when it trades cheap) — an arbitrage that keeps price ≈ NAV without the fund ever trading.” *(terms: redemption)*
- “Why the in-kind mechanism matters: it makes ETFs cheaper (the AP, not the fund, bears trading costs) and dramatically more tax-efficient (in-kind redemptions purge low-basis shares without triggering taxable gains) than a mutual fund.” *(terms: redemption)*

#### `asset-management.z2.8` — Active Fixed Income
- “The benchmark complication: bond indices weight issuers by amount of debt outstanding (you lend most to the most indebted) — a perverse feature that gives active fixed income a more defensible case than active equity, and shapes the whole discipline.” *(terms: lend)*
- “Where it sits vs. private credit and credit hedge funds: the same instruments, three seats — the bond manager holds public bonds against a benchmark, the direct lender originates and holds private loans, the credit hedge fund trades the paper for absolute return.” *(terms: lend)*

#### `asset-management.z2.11` — The Endowment Model
- “The investment philosophy (Swensen Ch. 4): returns come from three tools — asset allocation (★ G143, the dominant one), market timing (deviating from policy — used sparingly), and security selection — and the manager should concentrate effort where it pays.” *(terms: pays)*

#### `asset-management.z3.3` — Security Selection — The Active Thesis
- “Expectations Investing's key move: don't forecast cash flows, reverse-engineer the expectations already in the price and judge whether they're beatable (the ★ G124 second-level-thinking discipline made operational).” *(terms: cash flow)*

#### `asset-management.z3.4` — Portfolio Construction Under Tracking-Error & Fiduciary Constraints
- “Active share (★ G142) as the honesty check: a manager charging active fees should run genuinely different holdings; low active share + active fees = a closet indexer (the problem the metric was built to expose).” *(terms: fees)*

#### `asset-management.z3.5` — Implementation & Trading
- “The cost connection (★ G150): trading costs are part of the total drag that the active-vs-passive arithmetic counts against active managers — a hidden cost on top of the visible fee.” *(terms: fee)*
- “Index-fund implementation as its own craft: minimizing tracking difference is an operational discipline (handling index changes, corporate actions, and cash flows) rather than a research one.” *(terms: cash flow)*

#### `asset-management.z3.7` — Performance Measurement & Attribution
- “Why this closes the loop: attribution feeds back into the process — confirming or disconfirming the manager's edge and informing whether the active fee was earned.” *(terms: fee)*

#### `asset-management.z4.2` — Risk & Tracking-Error Management
- “Liquidity and capacity risk (★ G120): the risk that the portfolio (or the fund's own redemptions) can't be traded at scale without moving prices — the long-only echo of the HF liquidity-mismatch lesson.” *(terms: redemption)*

#### `asset-management.z4.3` — Drift & Style Integrity
- “Closet indexing as drift toward the benchmark (★ G142): the most common drift of all — an "active" manager hugging the index to protect their career, collecting active fees for near-passive holdings; active share is the metric that catches it.” *(terms: fees)*

#### `asset-management.z5.1` — The Asset Manager as a Business
- “The two businesses inside one: the investment business (generating returns / tracking the benchmark) and the asset-gathering business (distribution, brand, client service, operations) — and at scale, the second increasingly dominates the firm's fate.” *(terms: distribution)*
- “The AUM economics (★ G151): fixed costs (one platform, one research team) against a fee on assets means high operating leverage — each incremental dollar of AUM is high-margin, which drives relentless M&A, fee cuts, and the dominance of the largest players.” *(terms: fee)*
- “The barbell that's emerging: cheap passive scale at one end (Vanguard, BlackRock's iShares, State Street) and genuinely scarce active skill / alternatives at the other — with the undifferentiated active middle being squeezed out (the strategic consequence of fee compression, Z5.2).” *(terms: fee)*
- “The regulatory and operational backbone (★ G155): fiduciary obligations, fund boards, custody, compliance — the cost of being a trusted manager of the public's retirement savings.” *(terms: custody)*

#### `asset-management.z5.2` — The Active-vs-Passive Debate & Fee Compression
- “Bogle's arithmetic (★ G150), the spine: active management is a zero-sum game before costs, so the average active dollar must underperform the market by its fees and trading costs — and compounded over an investing lifetime, that drag is enormous (Malkiel's $10k example; Rappaport & Mauboussin's ~75%-of-managers-lag finding).” *(terms: fees)*
- “Fee compression: cheap beta has dragged fees down across the industry — index funds at a few basis points, free ETFs, and relentless pressure on active fees — squeezing margins and the undifferentiated active middle (the Z5.1 barbell).” *(terms: fee, fees)*

#### `asset-management.z5.3` — Distribution & the Client Relationship
- “Why distribution is decisive: a mediocre fund with great distribution outsells a great fund with none — which is why asset managers spend enormously on platform relationships, and why scale and brand compound (the rich get richer).” *(terms: distribution)*

#### `asset-management.z5.4` — The Institutional Allocator's Seat
- “The LP-side convergence (the densest cross-module thread in the app): this is the same investor as the LP in PE Z5 (allocation, the J-curve, GP due diligence), the allocator to hedge funds in HF Z5.4, and the credit allocator in Credit Z5 — funding private equity, hedge funds, private credit, and public markets out of one portfolio.” *(terms: funding)*
- “The consultant ecosystem: investment consultants who advise allocators on policy and manager selection — the gatekeepers of institutional flows, and a key distribution channel (Z5.3).” *(terms: distribution)*
- “Fee-adjusted, net-of-everything thinking: the allocator evaluates managers on net returns and on whether a manager's "alpha" is really cheap factor beta (★ G148) — the discipline that drives the active-vs-passive choice at the institutional level.” *(terms: fee)*

#### `asset-management.z5.5` — Manager Selection
- “The core difficulty (Sharpe's arithmetic, ★ G150): since the average active manager underperforms after fees, manager selection only adds value if the allocator can identify persistent skill ex ante — and past returns are a famously weak predictor (this year's winners rarely repeat).” *(terms: fees)*
- “What to actually judge (Swensen Ch. 10): not the track record alone but the process, the people, the edge (★ G136), the alignment (fees and incentives), and integrity — the qualitative due diligence that separates skill from luck, run with the same rigor Swensen's Yale team applies.” *(terms: fees)*
- “The agency problem (Swensen's second theme): external managers pursue stable fee income (gathering assets, hugging benchmarks, diluting effort across products) while the allocator wants risk-adjusted returns — the conflict manager selection must see through.” *(terms: fee)*

#### `asset-management.z5.6` — Where Asset Management Is Heading
- “Fee compression toward zero: free ETFs, basis-point index funds, and the squeeze on the active middle — the barbell hardening into cheap scale at one end and scarce alpha/alternatives at the other (Z5.1).” *(terms: fee)*
- “Direct indexing and AI: technology letting investors own a personalized index directly (for tax and customization) rather than through a fund, and AI/data reshaping research and distribution — the frontier of the product itself.” *(terms: distribution)*

### Wealth Management

#### `wealth-management.z1.1` — What Is Wealth Management?
- “★ G157); it is comprehensive (investing is one piece of a plan that also covers tax, insurance, retirement, and estate — G159); it is finite-horizon and tax-paying (an individual dies, decumulates, and pays taxes, where an endowment is perpetual and tax-exempt); and it is relationship-driven (the advisor coaches a person through fear and greed — G161).” *(terms: pays)*

#### `wealth-management.z1.2` — The Individual vs. the Institution: Wealth Management vs. Asset Management
- “The shared ground: both invest in (mostly) the same liquid securities, both use the same allocation and product toolkit (★ G143–★ G149), both are fiduciary disciplines, and wealth management is in large part the distribution channel that buys what asset managers build (AM Z5.3).” *(terms: distribution)*
- “The divide, axis by axis: objective (a goal/liability for a specific family, G160, vs. a benchmark-relative return, ★ G157); horizon (finite and shifting, ending in death and bequest, vs. perpetual or rolling); taxes (an individual pays real taxes on every gain and dividend — G166 — where the index, the endowment, and the 401(k) do not, making tax the individual's defining problem); the balance sheet (a household's biggest early asset is human capital, G162, which no institution has); decumulation (an individual must eventually turn the portfolio into lifetime income, G169 — an institution rarely "spends down" to zero); and the relationship (a person needs coaching, G161, where an institution's board does not).” *(terms: pays, balance sheet)*
- “The unifying reframe, in Swensen's own words and books: Pioneering Portfolio Management is the institutional manual (the endowment model, ★ G154); Unconventional Success is its individual sibling — and its conclusion is that the endowment model does not transfer to individuals (who lack elite manager-selection resources), so the right answer for nearly all households is the opposite of the endowment's active-alternatives tilt: low-cost, broadly-diversified, equity-oriented, tax-aware indexing.” *(terms: transfer)*

#### `wealth-management.z1.3` — Financial Planning: The Whole-Life Lens
- “The scope that separates planning from investing: a financial plan covers cash-flow and budgeting, debt management, emergency reserves, insurance and risk protection (life, disability, liability), investment management, tax planning (G166), retirement planning (G169), and estate planning (G173) — the portfolio is one chapter, not the book.” *(terms: reserves)*

#### `wealth-management.z1.4` — Client Segments & Channels
- “The channels, low- to high-touch: the robo-advisor (G178, automated, cheapest, mass-market); the independent RIA / financial advisor (fee-based planning and investment management); the wirehouse / broker-dealer (the traditional brokerage channel, historically commission-driven); private banking (G176, the bank's bundled HNW service); the multi-family office and single-family office (G177, the UHNW pinnacle).” *(terms: fee)*

#### `wealth-management.z1.5` — Human Capital & the Individual's Balance Sheet
- “Why it reshapes risk-taking: if your large human-capital "asset" is bond-like and stable (a tenured professor, a civil servant), your total balance sheet is already heavily "in bonds," so your financial portfolio can hold more equity early on; if your human capital is equity-like and volatile (a commission trader, a startup founder, someone whose income tracks the market), your financial portfolio should hold less.” *(terms: balance sheet)*
- “The portfolio's job is to balance the whole balance sheet, not just the investable part.” *(terms: balance sheet)*

#### `wealth-management.z1.6` — Risk Capacity vs. Risk Tolerance
- “The distinction (Berns's core idea): tolerance is subjective (a feeling, measurable but irrational — Berns measures it with three lottery-style questionnaires for risk aversion, loss aversion, and reflection); capacity is objective (set by the goals, the time horizon, the savings rate, and the balance sheet).” *(terms: balance sheet)*

#### `wealth-management.z1.7` — Tax-Advantaged Accounts: The Wrappers
- “The contribution-and-withdrawal rules that shape the plan: annual contribution limits, early-withdrawal penalties, required minimum distributions (RMDs) that force taxable withdrawals from traditional accounts in later life, and the Roth's absence of RMDs — all of which drive both the accumulation plan and the decumulation order (Z4).” *(terms: distribution)*

#### `wealth-management.z1.8` — How Advisors Get Paid: Fee Models
- “Fee-only / flat / hourly planning: the advisor is paid directly by the client for advice (a retainer, a project fee, an hourly rate) and sells no products — the model with the fewest product conflicts, and the one most cleanly aligned with planning (G159) rather than asset-gathering.” *(terms: paid, fee)*
- “Commission: the advisor (historically a broker) is paid by the product provider when the client buys a fund, annuity, or insurance policy — the model with the sharpest conflict, since it rewards selling the highest-commission product rather than the best one (the abuse Swensen documents in the for-profit fund industry).” *(terms: paid)*
- “Fee-based (hybrid): a mix — an AUM or planning fee plus commissions on some products — common and legitimate but requiring disclosure, because the conflicts of both models coexist.” *(terms: fee)*
- “Why the model is inseparable from the fiduciary question (G181): how someone is paid shapes whose interest they serve — which is exactly why the fiduciary-vs-suitability distinction (Z1.9) matters most where commissions and product sales are involved.” *(terms: paid)*
- “The cost-drag arithmetic (★ G150) applies to advice fees too: a 1% AUM fee, compounded over decades, is a large share of lifetime return — so the fee must buy commensurate planning and behavioral value (G161).” *(terms: fee, fees)*

#### `wealth-management.z1.9` — Fiduciary vs. Suitability
- “Why it matters in dollars: under suitability, a broker could sell a high-commission, high-fee fund that was "suitable" but inferior — the precise mechanism by which, in Swensen's account, the for-profit fund industry extracted wealth from individuals.” *(terms: fee)*
- “The practical client takeaway: ask how the advisor is paid (G180) and what standard they're held to — the two questions that, together, reveal whose interest comes first.” *(terms: paid)*

#### `wealth-management.z1.10` — Where Wealth Management Sits Among the Modules
- “WM ↔ Asset Management: the two halves of the money-management world (Z1.2) — same products and analytics, split by individual-vs-institutional objective; wealth management is also AM's distribution channel (AM Z5.3) and the buyer of its funds.” *(terms: distribution)*
- “The unifying lesson: one capital market, now six seats — the bank advises and finances, PE owns private companies, private credit lends and holds, the hedge fund trades for absolute return, the asset manager holds for a benchmark at scale, and the wealth manager plans, allocates, and coaches a family's money across a human life — assembling the products of all five into one household's goals.” *(terms: lend)*

#### `wealth-management.z2.1` — The Wealth Management Approach Spectrum
- “The axes that differentiate the branches: the investing approach (a benchmark-relative product vs. a goals-based, tax-aware, lifecycle-shaped portfolio for this family); the life stage (accumulation → decumulation → transfer); and the service channel and client tier (robo/mass-affluent → advisor/HNW → family office/UHNW).” *(terms: transfer)*
- “How each branch adds value: goals-based investing aligns the portfolio to what the money is for; lifecycle/glide-path management aligns risk to age and human capital; decumulation solves income for life; estate planning and transfer solve passing it on intact; and the channels solve delivery at a viable cost for each wealth tier.” *(terms: transfer)*
- “Where the branches sit by client tier: mass-affluent households get goals-based allocation and lifecycle products through advisors and robo-advisors; HNW households add tax management, decumulation, and estate planning; UHNW families add bespoke alternatives, multi-generational transfer, and family-office service.” *(terms: transfer)*

#### `wealth-management.z2.2` — Goals-Based Investing & Bucketing
- “The core reframe (the AM↔WM hinge): success is funding the goals, not beating an index (★ G157).” *(terms: funding)*

#### `wealth-management.z2.3` — Lifecycle Investing & Target-Date
- “Berns shows the same de-risking can be derived bottom-up from a household's funding status (discretionary wealth/SLR) rather than imposed top-down from age alone, which personalizes it to savers vs. over-spenders.” *(terms: funding)*
- “Where TDFs fall short for wealth management: a one-size-fits-a-birth-year glide path ignores the individual's goals, tax situation, human-capital riskiness, and total balance sheet — exactly the personalization a wealth manager (or a sophisticated robo, G178) adds on top.” *(terms: balance sheet)*

#### `wealth-management.z2.5` — Estate Planning & the Trust
- “The core documents (G173): the will (directs asset distribution and names guardians and an executor, but goes through probate); the living trust (holds assets to pass outside probate, privately and immediately); the durable power of attorney (someone to manage finances at incapacity); the healthcare power of attorney / advance directive / living will (medical decisions and end-of-life wishes); and beneficiary designations (which pass retirement accounts and insurance outside the will and override it).” *(terms: distribution)*
- “Probate and why people avoid it: probate is the court-supervised, public, often slow and costly process of validating a will and settling an estate — which living trusts, joint ownership with right of survivorship, and transfer-on-death designations are used to bypass, preserving privacy, speed, and cost.” *(terms: transfer)*
- “The trust, anatomy (G174): a grantor transfers assets to a trustee who manages them for beneficiaries under the trust's terms — the instrument that lets you control how and when wealth passes (staggered distributions, conditions), keep it private, protect it, and reduce transfer taxes.” *(terms: transfer, distribution)*

#### `wealth-management.z2.6` — Generational Wealth Transfer & Philanthropy
- “The transfer-tax system: the unified gift-and-estate tax (a lifetime exemption, above which transfers are taxed), the annual gift exclusion (give a set amount per recipient per year tax-free), the generation-skipping transfer (GST) tax (which stops dynasty trusts from skipping a generation's worth of estate tax), and the step-up in basis at death (heirs inherit assets at current value, erasing the embedded capital gain — a powerful, much-debated feature interacting with G166).” *(terms: transfer)*
- “The strategies to pass more intact: lifetime gifting (use the annual exclusion and exemption while alive), irrevocable trusts (G174) to remove assets from the taxable estate, valuation discounts (on minority interests in family entities — FLPs/LLCs), dynasty trusts (multi-generational, GST-efficient), and grantor trusts and other advanced structures — the toolkit by which the wealthy minimize transfer tax.” *(terms: transfer)*
- “Charitable giving as transfer strategy: donor-advised funds (DAFs — an immediate deduction, grant out over time), charitable-remainder trusts (CRTs — income now, charity later, capital-gains-efficient), qualified charitable distributions (QCDs — give from an IRA after 70½, satisfying RMDs tax-free), and bunching contributions to clear the standard-deduction threshold — philanthropy that also reduces tax and estate.” *(terms: transfer, distribution)*
- “The "soft" side — preparing heirs and family governance: the hardest part of transfer is often not the tax structure but readying the next generation — family meetings, communicating the why of the plan, financial education of heirs, and governance structures (family councils, family-office charters) that keep wealth and family intact across generations ("shirtsleeves to shirtsleeves in three generations" is the failure mode this work guards against).” *(terms: transfer)*
- “The estate-conflict dimension: the largest destroyer of transferred wealth is often family conflict and litigation, which clear documents, no-contest clauses, neutral trustees, and transparent communication are designed to prevent (Monroe's recurring theme).” *(terms: transfer)*

#### `wealth-management.z2.7` — Private Banking
- “What's bundled: premium banking and cash management, bespoke credit (securities-backed lines of credit, jumbo and structured mortgages, art and aircraft lending, lending against a concentrated or pre-IPO position), discretionary and advisory investment management, and access to the bank's alternatives, structured products, and capital-markets desks.” *(terms: lend)*
- “Securities-backed lending — the signature tool: borrowing against a portfolio rather than selling it — which lets a client raise liquidity without triggering capital-gains tax or unwinding a position (the tax-and-liquidity bridge that is core to HNW planning, and a link to G166), at the cost of margin risk if markets fall.” *(terms: borrow, lend)*
- “The conflicts to watch: a bank earns on the products it sells, the credit it extends, and the deposits it holds — so the private-banking relationship carries the fee-and-fiduciary questions (G180/G181) in concentrated form, and the client must know whether their banker is a fiduciary or a salesperson.” *(terms: deposit, fee)*

#### `wealth-management.z2.8` — The Family Office
- “What a family office does: it is a mini-institution for one family — running the investment portfolio (often including direct investments and an endowment-style alternatives allocation), coordinating tax and estate planning, managing the generational-transfer apparatus (G175), administering philanthropy, handling reporting and bill-pay, and providing governance and even concierge/lifestyle services.” *(terms: transfer)*
- “Family governance: the SFO is also the institutional home of the "soft" transfer work (G175) — family councils, constitutions, next-generation education, and conflict prevention — the machinery that tries to keep both the wealth and the family intact across generations.” *(terms: transfer)*

#### `wealth-management.z2.9` — The Robo-Advisor & Digital Advice
- “What a robo-advisor automates: a short risk questionnaire → an algorithmic asset allocation built from low-cost index ETFs (★ G138/★ G139) → automatic rebalancing (★ G147) → automated tax-loss harvesting (G167) in taxable accounts → all at a fraction of a traditional advisor's fee (often ~0.25% vs. ~1%).” *(terms: fee)*
- “Why it matters — democratization: it brings disciplined, diversified, tax-aware, rebalanced investing — the things that actually drive individual outcomes — to mass-affluent and even small-balance savers who could never support a human advisor's fee, undercutting the high-fee, conflicted product-sales model Swensen attacks.” *(terms: fee)*
- “The risk-questionnaire critique (the Berns link): robo onboarding leans on exactly the simplistic, qualitative risk questionnaires Berns critiques (Z1.6) — measuring a single "tolerance" score and mapping it to a portfolio, without separating tolerance from capacity or grounding it in the household's goals and balance sheet — so the personalization is often shallower than it appears.” *(terms: balance sheet)*

#### `wealth-management.z3.1` — Discovery & the Financial Plan
- “Discovery / data-gathering: assets and liabilities (the full balance sheet, including human capital, G162), income and spending, existing accounts and their tax types (G168), insurance, prior estate documents, and — most importantly — the family's goals, their priorities, and their hard vs. soft deadlines.” *(terms: balance sheet)*

#### `wealth-management.z3.2` — Goals, Risk-Profiling & the Allocation Decision
- “Core asset classes for individuals (Swensen): domestic and foreign equities, real-estate securities (REITs), and inflation-protected and nominal government bonds — the "core" classes that deliver market-driven, differentiated returns; with a sharp warning to avoid the high-cost, conflict-ridden "non-core" products (private retail REITs, high-fee active funds) that enrich the seller, not the saver.” *(terms: fee)*
- “The glide-path dimension (G164): the individual's allocation is not static — it rides a glide path that de-risks as goals approach, the policy portfolio that moves with age and funding status (Z2.3).” *(terms: funding)*

#### `wealth-management.z3.3` — Product & Manager Selection (for a Household)
- “The default answer — index it (★ G137/★ G138): because the average active manager underperforms after fees (Sharpe's arithmetic, ★ G150/★ G158) and individuals are worse than institutions at picking winners and pay taxes on active turnover, the right default for nearly all households is low-cost, tax-efficient index funds and ETFs — Swensen's core prescription and the AM↔WM through-line.” *(terms: fees)*
- “Selecting the vehicle: choose by cost (expense ratio first — the one reliable predictor of fund returns, ★ G150), tracking fidelity (★ G141), tax efficiency (ETFs over mutual funds in taxable accounts, ★ G139), and fit to the allocation slice — and prefer not-for-profit / low-cost providers over the high-fee, conflicted ones Swensen indicts.” *(terms: fee)*
- “Manager selection when active is used (★ G156): the same discipline an institution applies (judge process, people, edge, fees, and persistence — AM Z5.5) — but applied by or for a household, with an even higher bar, since the individual pays taxes on the manager's turnover and rarely has the resources to identify rare persistent skill.” *(terms: pays, fees)*

#### `wealth-management.z3.4` — Tax-Aware Implementation
- “Concentrated, low-basis positions (the liquidity-event problem): the client who comes in with a huge low-basis stake (from a company sale, IPO ★ G102, or decades of holding) faces a tax-vs-diversification dilemma — diversifying triggers a big gain — addressed with staged sales, borrowing against the position (private banking, G176), exchange funds, charitable gifting of appreciated shares (G175/Z2.6), and hedging.” *(terms: borrow)*

#### `wealth-management.z4.1` — The Advisor–Client Relationship & Behavioral Coaching
- “Why this is the product: the allocation and products are largely commoditized (cheap index funds anyone can buy); what a household actually pays for — and what justifies the fee (G180) under a fiduciary standard (G181) — is the planning and the coaching that turn good investments into good investor outcomes.” *(terms: pays, fee)*

#### `wealth-management.z4.3` — Ongoing Tax Management
- “Coordinating with the whole plan: tax management touches everything — charitable giving timing (DAF funding, bunching, QCDs — G175/Z2.6), the decumulation drawdown order (G169), gifting low-basis assets for transfer (G175), and the location of new assets (G166) — so the tax view must be integrated across the plan, not run in a silo.” *(terms: transfer, funding)*
- “The value framing: tax management, like behavioral coaching, is a reliable, risk-free source of added after-tax return — unlike security selection, it doesn't require beating the market, just not paying more tax than necessary — which is why it ranks with coaching as a core justification for the advisor's fee (G180).” *(terms: fee)*

#### `wealth-management.z4.4` — Life Events & Estate Maintenance
- “The fiduciary and family-harmony frame (G181, G175): keeping the estate current and the family informed (communicating the why of the plan, using neutral trustees and no-contest clauses) is both an act of fiduciary care for the client and the principal defense against the family conflict that destroys transferred wealth (G175).” *(terms: transfer)*

#### `wealth-management.z5.1` — The Wealth Manager as a Business
- “The AUM business model (★ G151 reused): most advisory revenue is a percentage of client assets (G180), so the firm's economics turn on gathering and retaining assets — high operating leverage on a platform of advisors, planning tools, and custody — the same scale logic as asset management (AM Z5.1), but with the advisor relationship as the moat.” *(terms: custody)*
- “The firm structures: the independent RIA (fiduciary, fee-based, often a boutique or a fast-growing aggregator), the wirehouse/broker-dealer (the traditional brokerage, historically commission-driven, now migrating to fee-based advice), the bank/private bank (G176), the multi-family office (G177), and the robo/digital platform (G178) — each a different business model around the same core service.” *(terms: fee)*
- “The two businesses inside one (echoing AM Z5.1): the advice/planning business (relationship, coaching, planning — the value, G161) and the asset-gathering business (distribution, brand, scale) — and as fees compress, efficiency and scale increasingly decide which firms thrive.” *(terms: distribution, fees)*
- “Consolidation and the RIA roll-up: the industry is consolidating fast — RIA aggregators buying up independent advisors for scale and succession, banks and asset managers buying wealth platforms for the stable, recurring fee stream the wealth channel provides (the reason every asset manager now wants a wealth business — AM Z5.6).” *(terms: fee)*
- “The succession problem: advisory firms are often built around individual advisors nearing retirement, making advisor succession (and the transfer of client relationships) a defining business challenge — and a driver of the roll-up wave.” *(terms: transfer)*

#### `wealth-management.z5.2` — What Is Advice Worth? The Fee & Value Debate
- “The cost-drag arithmetic applied to advice (★ G150): a 1% AUM advice fee, on top of product fees, compounded over a lifetime, is a large share of returns (Bogle's/Swensen's arithmetic, reused) — so advice must add at least its fee in value or the client is better off self-directing with cheap index funds.” *(terms: fee, fees)*
- “The same active-vs-passive logic (★ G158) that indicts expensive funds now scrutinizes the advice fee.” *(terms: fee)*
- “The value that justifies the fee (G161): the defensible value is not market-beating selection (which the evidence says advisors can't reliably deliver any more than fund managers can) — it is behavioral coaching (preventing the panic-selling and performance-chasing that cost individuals far more than 1%), tax management (G166, a reliable risk-free gain), comprehensive planning (G159), and decumulation and estate coordination — the "advisor's alpha" components that are worth the fee for many households.” *(terms: fee)*
- “Swensen's indictment of the conflicted model: the for-profit fund and commission-broker complex extracts wealth from individuals by selling high-fee, "suitable"-but-inferior products — the abuse the fiduciary standard (G181) and the fee-only model (G180) exist to remedy.” *(terms: fee)*
- “The debate is partly which fee model deserves trust, not just how much.” *(terms: fee)*
- “Fee compression and transparency: as cheap index products make the product nearly free, the advice fee becomes newly visible and contestable — driving fees down, pushing low-balance clients toward robo/hybrid models (G178), and forcing advisors to demonstrate planning and behavioral value rather than hide behind product selection.” *(terms: fee, fees)*
- “The honest resolution: for a disciplined, knowledgeable saver with a simple situation, low-cost self-direction (or a robo) may be the right answer; for the many who aren't — who would otherwise buy high, sell low, mismanage taxes, and neglect their estate — good advice is worth well more than its fee.” *(terms: fee)*

#### `wealth-management.z5.3` — Distribution & Reaching Households
- “Wealth management as asset management's distribution (the cross-module hinge): from the asset manager's seat (AM Z5.3), the advisor channel and model portfolios are the distribution system — a mediocre fund with great advisor/platform distribution outsells a great fund with none — so the wealth channel is where the demand for AM's products is aggregated.” *(terms: distribution)*
- “Model portfolios: pre-built allocations (often by asset managers or platforms) that advisors deploy across many clients — an increasingly dominant distribution form that bundles fund selection and allocation into a turnkey product, blurring the line between asset and wealth management.” *(terms: distribution)*
- “The HNW/UHNW "distribution" of alternatives: for wealthy clients, distribution includes the feeders, platforms, and now semi-liquid/evergreen vehicles that channel PE, private credit, and hedge funds (★ G9, ★ G56) into private-wealth portfolios — the democratization pipeline (Z5.5, PE Z5.22, AM Z5.6).” *(terms: distribution)*

#### `wealth-management.z5.4` — The HNW & Family-Office Allocator's Seat
- “The endowment model, adopted and adapted (★ G154): the UHNW family can run an endowment-style program (equity-oriented, diversified, alternatives-heavy, manager-selected) because it has the scale and resources Swensen says the model requires — but it must adapt for the things no endowment faces: taxes (every gain is taxed — G166), a finite, multi-generational horizon (not perpetuity), spending for living family members (decumulation, G169), and estate and generational transfer (G175).” *(terms: transfer)*
- “The LP-side convergence (the densest cross-module thread): the family office is the same investor as the LP in PE Z5, the hedge-fund allocator in HF Z5.4, the credit allocator in Credit Z5, and the institutional allocator in AM Z5.4 — funding private equity, hedge funds, private credit, and public markets out of one (taxable, finite-horizon) family portfolio.” *(terms: funding)*

#### `wealth-management.z5.5` — Where Wealth Management Is Heading
- “Fee compression and the value premium: as products and even basic allocation become nearly free, the advice fee (G180) is squeezed and must be justified by planning, tax, and behavioral value (G161) — pushing the industry toward a barbell of cheap digital advice for simple needs and high-touch, high-value planning for complex ones (echoing AM's barbell, AM Z5.1).” *(terms: fee)*
- “A major opportunity and a major suitability risk (G181) — illiquid, complex, high-fee products reaching investors who may not understand them.” *(terms: fee)*
- “The great wealth transfer: an enormous intergenerational transfer of wealth is underway (the aging of the post-war generations), reshaping the client base toward heirs (often with different values, lower advisor loyalty, and digital expectations) — making generational transfer (G175), heir engagement, and the retention of next-generation clients a defining strategic problem.” *(terms: transfer)*

### Equity Research

#### `equity-research.z1.3` — Sell-Side vs. Buy-Side vs. Independent Research
- “Sell-side research (the spine of this module, Z2.4): produced by investment banks and brokers, distributed to institutional clients, historically paid via trading commissions — and carrying the banking conflict (★G199).” *(terms: paid)*
- “The defining question across all three — who pays, and what conflict does that create? — is the thread that runs through Zone 5.” *(terms: pays)*

#### `equity-research.z1.7` — How Research Is Paid For
- “The historical model: research was "free" — the buy-side paid inflated trading commissions, and a slice of those commissions (soft dollars) implicitly compensated the broker for the research and access.” *(terms: paid)*
- “Why that was fragile: it bundled a research payment inside a trading payment, obscured the true cost, and let mediocre research ride along on order flow.” *(terms: payment)*
- “MiFID II (2018) detonated the bundle in Europe: asset managers must now pay for research with hard dollars, separately from execution, and budget for it explicitly — collapsing research budgets and forcing a brutal consolidation of who gets paid.” *(terms: paid)*

#### `equity-research.z1.8` — The Sales / Trading / Research Triangle
- “How unbundling (★G197) strained the triangle: once research must be paid for separately, the commission-funds-research leg is cut, and the three desks' economics decouple.” *(terms: paid)*

#### `equity-research.z1.9` — The Regulatory & Conflict Frame
- “The post-Spitzer Global Research Settlement (2003) — the regulatory earthquake that walled research off from investment banking after analysts were caught publicly touting stocks they privately disparaged (★G199, Z5.4).” *(terms: settle)*
- “No securities-law source sits in the folder; this frame is grounded in Valentine's treatment of Reg FD and the Spitzer settlement plus the IB module's wall plus general knowledge.” *(terms: settle)*

#### `equity-research.z2.4` — Branch — Sell-Side Research
- “The defining features: research is published (attributed, rated, distributed to all clients), paid for via commissions (★G197), and conflicted by the firm's banking and trading interests (★G199).” *(terms: paid)*

#### `equity-research.z3.4` — Building the Earnings Model
- “What the model is (Valentine, Ch15–18): a linked three-statement model (income statement, balance sheet, cash flow) driven by assumptions about the critical factors, producing forecast revenue, margins, EPS, and free cash flow.” *(terms: cash flow, balance sheet)*
- “The build logic: start from the critical factors (Z3.2) as the key drivers, forecast the operating line items they control, then let the accounting flow through to EPS and to the free cash flow the valuation will need (★G92, inherited).” *(terms: cash flow)*

#### `equity-research.z3.5` — Quality of Earnings & Forensic Analysis
- “The forensic toolkit (Valentine, Ch11/14): yellow flags — aggressive revenue recognition, growing gaps between net income and operating cash flow, rising days-sales-outstanding, one-time items that recur, capitalized costs that should be expensed.” *(terms: cash flow)*
- “The Koller grounding — conservation of value: accounting changes, buybacks, and EPS-accretive financial engineering do not create value because they don't change cash flows.” *(terms: cash flow)*

#### `equity-research.z3.7` — Valuation — The Toolkit, Reused
- “The inherited toolkit (all from IB, reused wholesale, not rebuilt): the three core methodologies (★G87), comparable companies (★G88), precedent transactions (★G89), the discounted cash flow (★G90), WACC (★G91), unlevered free cash flow (★G92), terminal value (★G93), the football field (★G94), and the enterprise-value-to-equity-value bridge (★G95).” *(terms: cash flow)*
- “The ROIC grounding for the DCF (Koller): intrinsic value comes from ROIC × growth → cash flow; growth only adds value when ROIC exceeds WACC.” *(terms: cash flow)*

#### `equity-research.z3.8` — Intrinsic vs. Relative Valuation & the Multiple
- “The two modes (Damodaran): intrinsic valuation asks what the business is worth from its cash flows, growth, and risk (the DCF, ★G90); relative valuation / pricing asks what the market will pay, read off a multiple (★G88) of comparable companies.” *(terms: cash flow)*
- “The four keys to a multiple (Damodaran): know what's in the numerator and denominator; know the cross-sectional distribution (what's high vs. low for this sector); know the companion variable that drives it; and know when the multiple breaks.” *(terms: distribution)*

#### `equity-research.z3.11` — The Rating
- “Why "hold" is often a disguised sell: given the buy-bias, a downgrade to hold frequently means sell, and sophisticated clients read the rating distribution and the direction of change, not just the label.” *(terms: distribution)*

#### `equity-research.z3.12` — Initiating Coverage — Publishing the Report
- “The distribution mechanics (Z1.8): the report goes out through the sales force to all clients at once (Reg FD-compliant, Z5.5), and is amplified on the morning call — the research triangle (★G198) in action.” *(terms: distribution)*

#### `equity-research.z4.6` — Managing Company Relationships
- “Corporate access as a product (Z1.4): the analyst's management relationships are something the buy-side pays for — getting PMs in front of management — which MiFID II's unbundling (★G197) forced to be priced separately and scrutinized.” *(terms: pays)*
- “The banking-conflict shadow (★G199): the covered company may also be a banking client of the analyst's firm, which is exactly the conflict the wall (IB Z1.10) and the Global Settlement (Z5.4) exist to manage.” *(terms: settle)*

#### `equity-research.z4.7` — Managing Client & Sales-Force Relationships
- “The unbundling pressure (★G197): once research and access must be paid for separately (MiFID II), clients ruthlessly prioritize which analysts they pay for — raising the bar for the client-servicing that sustains the franchise.” *(terms: paid)*

#### `equity-research.z5.2` — How Research Makes Money
- “The historical economics (★G197, Z1.7): research was paid for through bundled trading commissions and soft dollars — the buy-side over-paid on execution, and a slice funded the research and access.” *(terms: paid)*
- “The banking subsidy (the conflicted part): research also justified itself by supporting the bank's equity capital markets franchise (IB Z2.8) — a respected analyst helped win IPO and follow-on mandates, which is exactly the conflict the Global Settlement (Z5.4) attacked.” *(terms: settle)*

#### `equity-research.z5.3` — The Sales / Trading / Research Triangle, In Depth
- “How unbundling (★G197) decoupled the triangle: once research must be paid for with hard dollars separately from execution, the "commissions fund research" leg is severed, and research's economic link to trading weakens — a structural strain the model is still absorbing.” *(terms: paid)*

#### `equity-research.z5.4` — The Research/Banking Conflict & the Global Research Settlement
- “The conflict (the core): a bank earns enormous fees from investment banking (IPOs, M&A, IB Z2.x), and a covered company is often a banking client or prospect — creating pressure on the analyst to publish favorable research to win or keep the banking business.” *(terms: fees)*
- “The Global Research Settlement (2003): the landmark settlement between regulators and the major banks that erected the information wall between research and banking (IB Z1.10), barred banking from influencing analyst pay, prohibited analysts from soliciting banking business, and funded independent research.” *(terms: settle)*
- “The buy-bias connection (Damodaran, Z3.11): even after the wall, the residual pressure to maintain corporate access and avoid angering banking clients sustains the structural tilt toward buy ratings — the settlement curbed the conflict but did not erase its gravity.” *(terms: settle)*
- “The link to the rest of the regulatory frame: the settlement is the structural remedy (separation); Reg AC and Reg FD (Z5.5) are the behavioral remedies (certification and disclosure) — together they form the cage around modern research.” *(terms: settle)*
- “Grounded in Valentine's ethics treatment plus the IB module's wall plus general knowledge; no securities-law source sits in the folder, and the post-settlement evolution (and MiFID II's distinct conflict rules) is part of the same gap.” *(terms: settle)*

#### `equity-research.z5.5` — Regulation AC, Reg FD & Compliance
- “The publication compliance stack (Valentine, Ch27): every note runs a gauntlet of required conflict disclosures (the firm's banking relationships, the analyst's holdings), editorial review, and legal/compliance sign-off before distribution.” *(terms: distribution)*

#### `equity-research.z5.6` — The Career & the Sell-Side → Buy-Side Path
- “Why the move is so common: the same skills (finding the critical factors, modeling, forming a thesis) transfer directly, and the buy-side offers freedom from the buy-bias, the quiet periods, and the client-servicing grind — plus, often, more money.” *(terms: transfer)*

### Venture Capital

#### `venture-capital.z1.1` — What Is Venture Capital?
- “Why VC finances companies that cannot access debt: no cash flow, no collateral, uncertain survival — the opposite of what banks lend against.” *(terms: cash flow, collateral, lend)*

#### `venture-capital.z1.2` — The Power Law — Venture's Organizing Logic
- “The statistical shape: venture returns do not follow a normal (bell-curve) distribution.” *(terms: distribution)*
- “They follow a power-law (Pareto) distribution in which a small percentage of investments capture a large percentage of total returns.” *(terms: distribution)*
- “Why this single fact organizes everything: sourcing (see every deal, especially the best ones), ownership (hold enough of the winners), reserves (follow the winners with more capital), portfolio construction (size each bet as if it could return the fund), and exits (wait for the outsized outcome).” *(terms: reserves)*

#### `venture-capital.z1.4` — VC vs. PE vs. Growth Equity vs. Angel
- “Leverage: PE buyouts are powered by debt (★G29, ★G33) amplifying equity returns; VC is almost entirely equity financed at the portfolio-company level (no cash flow to service debt).” *(terms: cash flow)*

#### `venture-capital.z1.5` — The Venture Fund Structure (inherited from PE)
- “The LP/GP structure: reuse ★G6 (GP), ★G7 (LP), ★G19 (blind pool), ★G20 (LPA), ★G15 (capital call), ★G16 (committed/contributed capital), ★G18 (vintage year), ★G21 (investment period).” *(terms: capital call)*
- “Capital calls in venture: called as the GP identifies opportunities and makes investments, usually over the first three to four years.” *(terms: capital call)*

#### `venture-capital.z1.6` — Fund Economics: Carry, Fees & GP Commitment (inherited)
- “Reuse ★G9 ("2 and 20"), ★G10 (carried interest), ★G8 (management fee), ★G23 (GP commitment/"skin in the game"), ★G12 (hurdle/preferred return), ★G13 (catch-up), ★G14 (clawback), ★G11 (distribution waterfall).” *(terms: waterfall, distribution, fee)*
- “The management fee in venture: charged on committed capital during the investment period, often stepping down to invested capital in the harvest period.” *(terms: fee)*
- “For a $500M fund, the management fee stream over ten years might total $70–90M — meaningful, but dwarfed by carry if the fund generates 3× net.” *(terms: fee)*
- “A VC firm's carry from one investment in one fund can exceed the management fees earned across the firm's entire history.” *(terms: fees)*
- “The waterfall (★G11): same contractual priority-of-distributions structure as PE.” *(terms: waterfall, distribution)*
- “European (whole-fund) waterfalls are more common in venture than American deal-by-deal.” *(terms: waterfall)*

#### `venture-capital.z1.7` — The J-Curve in Venture (inherited)
- “Reuse ★G4 (J-curve): the negative-then-positive net-cash-flow shape that all closed-end fund LPs experience, as management fees and early losses dominate before exits return capital.” *(terms: fees)*
- “The implication for pacing: LPs who want to invest continuously in VC must tolerate long periods of negative J-curve before earlier-vintage funds begin to generate distributions.” *(terms: distribution)*

#### `venture-capital.z1.10` — Where Venture Capital Sits — The Cross-Module Map
- “Both use the same closed-end LP/GP fund structure, the same economic terms (carry, fees, waterfall), and a substantial overlap in deal-mechanics vocabulary (term sheet, cap table, liquidation preference, anti-dilution).” *(terms: waterfall, fees)*

#### `venture-capital.z2.2` — Pre-Seed & Seed: The Earliest Capital
- “This is not dysfunction; it is the expected cost of funding a large enough sample of early bets to find the power-law winners.” *(terms: funding)*

#### `venture-capital.z2.5` — Branch: Angel Investors & Micro-VC
- “A scout who discovers the next Airbnb gets paid; the firm gets access to a deal it wouldn't have seen.” *(terms: paid)*

#### `venture-capital.z3.7` — Pre-Money & Post-Money Valuation
- “There are no cash flows to discount.” *(terms: cash flow)*

#### `venture-capital.z3.8` — The Cap Table & Dilution (inherited, venture lens)
- “The table grows until the exit, when it determines the distribution (Z5.3).” *(terms: distribution)*

#### `venture-capital.z3.10` — Economic Terms: Liquidation Preference & the Stack (inherited)
- “In a weak exit, the preferences are paid out in reverse chronological order (most recent first, in a senior/subordinate structure), and common holders — founders and employees — may receive nothing.” *(terms: paid)*

#### `venture-capital.z3.11` — The SAFE & the Convertible Note
- “The convertible note: a debt instrument with an interest rate, a maturity date (when the company must either repay or convert), a discount rate (the percentage below the next round's price at which the note converts), and often a valuation cap (the maximum valuation at which the note converts, regardless of how high the next round's pre-money is).” *(terms: repay)*

#### `venture-capital.z4.1` — The Portfolio After the Check
- “What "help" looks like: recruiting (the most common request from portfolio companies, per Kupor — VCs with large networks can open doors to executives, engineers, and early customers); strategic advice (framing the next round, navigating a pivot); business development (introductions to potential customers, partners, and acquirers); follow-on financing (exercising pro-rata rights and reserves, G209).” *(terms: reserves)*

#### `venture-capital.z4.3` — Power-Law Portfolio Construction & the "Return-the-Fund" Test
- “This does not mean every investment will; it means that the analysis at the time of investment should make that outcome believable — otherwise the bet cannot be a power-law winner, and the VC is essentially making a diversified allocation that cannot justify the illiquidity or the fees.” *(terms: fees)*

#### `venture-capital.z4.4` — Pro-Rata Rights, Follow-On Strategy & Reserves
- “Typical VC funds hold reserves of 50–70% of committed capital for follow-on into existing portfolio companies.” *(terms: reserves)*
- “Reserves and fund timing: late-vintage investments (made in years 4–5 of the investment period) leave less time for the company to develop and require less reserve because there are fewer rounds remaining before the fund's harvest period.” *(terms: reserves)*

#### `venture-capital.z4.5` — The Venture Markup & Mark-to-Market
- “The paper vs. cash distinction (★G3): TVPI (total value to paid-in) counts both realized cash and marked-up unrealized holdings.” *(terms: paid)*
- “DPI (distributions to paid-in) counts only realized cash.” *(terms: paid, distribution)*
- “A high TVPI is useful for reporting — but only DPI pays the university's operating budget.” *(terms: pays)*

#### `venture-capital.z5.1` — The Exit: Why Everything Points Here
- “From the day of the first check to the day of the exit, the investor holds an illiquid, unmarketable position (subject to lock-up and transfer restrictions).” *(terms: transfer)*

#### `venture-capital.z5.3` — The Exit Waterfall: Who Gets What
- “The waterfall mechanics: in a company that has raised multiple rounds of preferred stock, the distribution at exit follows the contractual seniority of each series.” *(terms: waterfall, distribution)*
- “Common holders last: founders, employees, and any investors holding common stock are paid after all preferred preferences are exhausted.” *(terms: paid)*

### Real Estate

#### `real-estate.z1.1` — What Is (Commercial) Real Estate Investing?
- “The two organizing axes: equity vs. debt (do you own the property or lend against it?) and public vs. private (is your stake traded on an exchange?); these two binary dimensions create the four-quadrant structure that organizes the entire module.” *(terms: lend)*

#### `real-estate.z1.2` — The Four Quadrants
- “The quadrant as a cross-module organizing insight: the four cells directly map to the prior modules — private equity is PE's real-asset sibling, private debt is Private Credit's collateral cousin, public equity is ER/AM/HF territory, and public debt is IB/PC territory.” *(terms: collateral)*

#### `real-estate.z1.3` — The Players
- “Equity investors: LP investors in closed-end funds (the same base as PE, ★G7) or open-end fund participants (★G224) or REIT shareholders (★G223); their capital funds the equity; they receive returns after debt service and the promote waterfall.” *(terms: waterfall)*
- “Lenders: banks (construction and bridge loans), debt funds (bridge, mezzanine), life insurance companies (core fixed-rate), agencies (Fannie/Freddie for multifamily), CMBS conduits (★G227); they occupy the PC module's seat in the RE deal.” *(terms: lend)*
- “The service layer: investment-sales brokers (market transactions, earn a commission); leasing brokers (tenant representation and landlord representation); property managers (day-to-day operations); appraisers (independent valuation opinions for lenders and transactions).” *(terms: lend)*
- “The tenant: the counterparty to the lease (★G229) whose rent payment is the source of NOI (★G218) and therefore the source of every investor's return; tenant credit quality and lease term are the two most critical underwriting variables.” *(terms: payment)*

#### `real-estate.z1.4` — The Four Return Drivers: Income, Appreciation, Leverage & Tax
- “Income return: the going-in cap rate (★G219) approximates the unlevered current yield — the NOI the property generates divided by what you paid for it; this is the "bond-like" component.” *(terms: paid)*
- “Leverage as the amplifier (★G29): when the going-in cap rate exceeds the after-tax cost of debt ("positive leverage"), borrowing magnifies the equity return; when cap rates compress below borrowing costs ("negative leverage"), adding debt destroys equity return.” *(terms: borrow)*

#### `real-estate.z1.5` — Real Estate Fund Structures (inherited)
- “The closed-end fund (the PE structure): finite life (typically 10 years), ★G19 blind pool, capital called via ★G15, ★G18 vintage, ★G21 investment period, ★G22 holding period — inherited wholesale from PE Z1.2–Z1.4; used for value-add and opportunistic strategies.” *(terms: capital call)*
- “The open-end core fund (★G224 in depth): perpetual life, continuous subscriptions and redemptions at NAV, the NCREIF Fund Index-ODCE universe; investors join via contributions and exit via quarterly redemption queues — the structural anomaly unique to real estate among private funds.” *(terms: redemption)*

#### `real-estate.z1.6` — Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens)
- “The pref = hurdle rate (★G12): the LP's or capital partner's preferred return threshold (commonly 8–9%) that must be paid before the sponsor earns any promote — "pref" is the RE vocabulary for ★G12.” *(terms: paid)*
- “The multi-tier IRR waterfall (★G11): return of capital → pref → first promote tier (e.g., 80/20 split to a 12% IRR) → second tier (70/30 to 18% IRR) → third tier (60/40 above 18%) — more tiers than standard PE, increasing the sponsor's upside above the first hurdle.” *(terms: waterfall)*
- “The catch-up (★G13) and clawback (★G14): same mechanics as PE — the catch-up accelerates the GP into its split after the pref is paid; the clawback returns excess promote if early deals outperformed and later ones disappointed.” *(terms: paid)*
- “Fee structures: the management fee (★G8) — typically 1–1.5% on committed or invested equity — and the promote; deal-level fees (acquisition, asset management, disposition) are common in JVs and sometimes rebated against the fund management fee.” *(terms: fee, fees)*

#### `real-estate.z1.8` — Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens)
- “IRR (★G1) reused: the levered IRR incorporates debt service and the timing of equity cash flows; the unlevered IRR (also called the property yield or going-in yield) measures the return as if the property were purchased with all-equity — the pure property return.” *(terms: cash flow)*
- “★G3 (DPI/RVPI/TVPI): same mechanics as PE — distributions paid, residual value, and total value relative to paid-in capital — used in fund reporting.” *(terms: paid, distribution)*
- “Cash-on-cash yield: annual pre-tax cash flow ÷ equity invested; the RE-specific current-income metric that tells the LP how much income is being generated each year without waiting for the exit; distinct from the cap rate (which is unlevered and uses value, not equity as denominator).” *(terms: cash flow)*

#### `real-estate.z1.10` — Where Real Estate Sits — The Cross-Module Map
- “The four-quadrant hub: the same building is simultaneously relevant to PE (as a private-equity asset), PC (as collateral for a mortgage), AM/HF (as a publicly-traded REIT), and ER (as a REIT covered by a research analyst) — no other module sits at this intersection.” *(terms: collateral)*
- “RE debt as Private Credit's collateral cousin: LTV (★G75), DSCR (★G74), lien priority (★G78), and the workout (★G81) are all inherited from PC without modification; the mortgage (★G227) is simply a collateral-backed direct loan where the collateral is real property.” *(terms: collateral)*

#### `real-estate.z2.1` — The Property Sectors
- “The traditional five "food groups": office (commercial workspace), retail (consumer-facing stores and centers), industrial (warehouses, distribution, light manufacturing), multifamily (apartment complexes, the residential rental sector), and hospitality (hotels, which are operating businesses with daily pricing, not long-term leases).” *(terms: distribution)*

#### `real-estate.z2.4` — The Risk-Return Styles
- “The leverage/income-return trade-off: higher leverage amplifies potential appreciation returns but reduces current income and magnifies downside in a correction (negative leverage when cap rates are below borrowing costs).” *(terms: borrow)*

#### `real-estate.z2.5` — The REIT
- “The tax structure: a REIT qualifies as a tax-exempt pass-through by meeting income, asset, and distribution tests — the 90% distribution requirement means REITs distribute most earnings as dividends, making them high-yield equity instruments; investors pay tax on dividends, not the REIT itself.” *(terms: distribution)*
- “Public-listed vs. public-non-traded vs. private REITs: listed REITs trade on stock exchanges (NYSE, Nasdaq) and offer daily liquidity; non-traded public REITs are registered with the SEC but not exchange-listed (illiquid, often higher fees); private REITs are for institutional or accredited investors only.” *(terms: fees)*

#### `real-estate.z2.6` — Open-End vs. Closed-End Real Estate Funds
- “The closed-end fund (the PE structure): finite life (typically 10–12 years), blind-pool capital commitment (★G19), draw-down and return structure (★G15/G3), promote waterfall (★G10/★G11) — the standard mode for value-add and opportunistic; the GP deploys capital over the investment period and harvests via dispositions; the LP cannot redeem early.” *(terms: waterfall)*
- “The open-end core fund: perpetual life, no finite termination date; investors subscribe and receive fund units at current NAV; to exit, investors submit redemption requests and join a queue — in normal markets, redemptions are filled quarterly; in stressed markets, queues can extend to a year or more.” *(terms: redemption)*
- “Why core uses open-end: stabilized income-producing assets generate consistent quarterly cash flows, have liquid appraisal-based NAVs, and can support perpetual capital; value-add and opportunistic require finite business plans and the promote incentive structure.” *(terms: cash flow)*
- “The redemption-queue risk: the 2020 and 2022 episodes illustrated that in stressed markets, open-end fund gates can trap investors who expected liquidity — the queue mechanism is the price of illiquidity premium in a structure that looks liquid.” *(terms: redemption)*

#### `real-estate.z2.7` — The Sponsor & the JV
- “The deal-level JV structure: typically a limited liability company (LLC) or limited partnership (LP) formed for a single asset or a defined portfolio; governed by an operating agreement (the deal-level equivalent of the LPA, ★G20) that sets the promote tiers, the pref, the capital calls, and the major-decision approval rights.” *(terms: capital call)*
- “Beyond the single-asset JV: programmatic JVs (a series of deals under a standing agreement with a capital partner), separate accounts (a large institutional investor funding a platform sponsor directly), and co-GP structures (two sponsors sharing the GP role and promote).” *(terms: funding)*

#### `real-estate.z2.8` — Access Routes: Direct, Fund, REIT & Debt
- “Real-estate debt (★G227): senior mortgage or mezzanine lending, or CMBS investing; current income with downside protection from the collateral; capped upside (lenders don't share in appreciation); can be accessed directly (debt funds) or through public markets (CMBS bonds or mortgage REIT shares).” *(terms: collateral, lend)*

#### `real-estate.z3.1` — The Acquisition Process Overview
- “The letter of intent (LOI) and the purchase-and-sale agreement (PSA, ★G36): the LOI is non-binding but establishes price, deposit, diligence period, and key terms; the PSA is the binding contract; real-estate contracts give the buyer a defined due-diligence period (typically 30–60 days) during which they can exit (the "hard" deposit period follows).” *(terms: deposit)*
- “Financing contingency and the closing timeline: most acquisitions are conditioned on securing debt financing; the lender's underwriting timeline (4–8 weeks) is the rate-limiting step; closing typically follows 60–90 days after contract execution.” *(terms: lend)*

#### `real-estate.z3.2` — Net Operating Income (NOI)
- “What is in operating expenses: property taxes, insurance, utilities, property management fees, maintenance and repairs, and administrative costs — expenses the landlord pays regardless of the lease structure.” *(terms: pays, fees)*
- “Why the below-NOI items matter: TI/LC and recurring capex can be substantial — in an office building, TI on a lease renewal can run $50–$100/SF, converting a high NOI into modest actual cash flow; the pro forma (★G228) must model all of them.” *(terms: cash flow)*
- “Key disambiguation (grounded in the Technical Topics PDF): NOI ≠ cash flow (cash flow is NOI minus debt service, capex, and TI/LC) and NOI ≠ EBITDA (★G24 — a corporate earnings metric that does not strip operating expenses the same way and does not separate capex in the RE underwriting sense).” *(terms: cash flow)*

#### `real-estate.z3.3` — The Cap Rate & Direct Capitalization
- “Direct capitalization: value = stabilized NOI ÷ market cap rate; this one-year income snapshot is the dominant valuation method for stabilized income-producing properties (the income approach by direct cap); DCF (★G90) is used when cash flows are uneven or the hold is being explicitly modeled.” *(terms: cash flow)*

#### `real-estate.z3.4` — The Three Appraisal Approaches
- “The income approach: the dominant approach for income-producing properties; takes two forms — direct capitalization (value = NOI ÷ cap rate, ★G219) for stabilized assets, and DCF analysis (★G90) for properties with uneven or growing cash flows; the appraiser selects the cap rate or discount rate from market evidence.” *(terms: cash flow)*

#### `real-estate.z3.5` — The Pro Forma & the Reversion
- “The pro forma structure: rent roll and lease expiration schedule → projected occupancy and rents by year → NOI by year (★G218) → below-NOI items (debt service from ★G226/★G227, capex, TI/LC from ★G230) → levered cash flow available to equity by year.” *(terms: cash flow)*
- “DCF mechanics (★G90 reused): the pro forma is fundamentally a multi-period DCF — the levered cash flows plus the reversion are discounted at the target levered IRR to check whether the assumed entry price is justified.” *(terms: cash flow)*
- “Terminal value parallel: the reversion parallels the terminal value (★G93) in a corporate DCF — the large back-end cash flow that dominates present-value analysis.” *(terms: cash flow)*

#### `real-estate.z3.6` — The Capital Stack
- “Priority of payment: the senior lender is paid first, every period; mezzanine is paid next; preferred equity receives its current return; common equity receives whatever remains; in a distress scenario, this priority order determines who gets what.” *(terms: paid, payment, lend)*
- “Preferred equity vs. mezzanine debt (the thin line): preferred equity is technically equity — there is no default remedy, just a right to distributions ahead of common; mezzanine debt is debt — there is a loan agreement, a maturity, and a pledge of the equity interests (or a second mortgage) as collateral; the practical difference matters most in a default.” *(terms: collateral, distribution)*

#### `real-estate.z3.7` — Sizing the Debt: LTV, DSCR & Debt Yield (inherited)
- “LTV (★G75, inherited from Private Credit): loan ÷ appraised value; the fundamental leverage gauge; a 65% LTV senior loan means the lender will absorb up to a 35% property-value decline before losing principal; typical ranges: 55–65% senior only, up to 75–80% for total debt.” *(terms: lend)*
- “DSCR (within ★G74, inherited from Private Credit): NOI ÷ annual debt service (interest plus amortization); a DSCR of 1.25× means the property generates 25% more income than needed to service the debt; lenders typically require 1.20–1.30× minimum; below 1.0× means the property cannot service the debt from operating income.” *(terms: lend)*
- “Debt yield (the RE-specific third test): NOI ÷ loan amount; the value-independent, interest-rate-independent check; a 9% debt yield means the property's NOI represents 9% of the loan; lenders set floors (e.g., 8–10%) to ensure that even if cap rates expand (values fall), the loan is still covered by income alone.” *(terms: lend)*
- “How the three interact: in a low-rate environment, DSCR typically binds first (cheap debt allows high LTV but DSCR limits borrowing when the cap rate is low relative to the debt constant); in a high-rate environment, DSCR binds harder (debt is expensive relative to NOI), making the debt-yield constraint simultaneously more binding.” *(terms: borrow)*

#### `real-estate.z3.8` — The Commercial Mortgage & CMBS
- “The commercial mortgage: typically a 5–10-year term with a 25–30-year amortization schedule (many are interest-only for 2–3 years, then switching to amortizing); the balloon payment (the remaining principal balance due at maturity) is the key refinancing risk; non-recourse means the lender's remedy in default is limited to the property and does not extend to the sponsor's personal or corporate assets (vs. recourse, which does).” *(terms: payment, lend)*
- “Lender types and their niches: commercial banks (construction and bridge loans, floating rate, ★G69); life insurance companies (core permanent financing, long-term fixed rate, conservative underwriting); agency lenders (Fannie Mae/Freddie Mac for multifamily — the dominant liquidity source for apartments); CMBS conduits (fixed-rate, 10-year terms, pooled and securitized).” *(terms: lend)*
- “CMBS mechanics (Geltner et al., Ch. 20): a conduit lender originates mortgages to CMBS standards, pools 50–150 loans, and passes them to a trust; the trust issues bond tranches (AAA senior, mezzanine tranches, BB and B bonds) that absorb credit losses from the bottom up (the B-piece buyer absorbs first losses); a master servicer handles current loans; a special servicer handles defaults.” *(terms: lend)*
- “Prepayment and call protection (★G72): CMBS loans typically include defeasance (replacing the loan with Treasury securities that replicate the cash flows — expensive but necessary for fixed-rate CMBS) or yield maintenance (a make-whole premium); these protect the securitization's cash flows.” *(terms: cash flow)*

#### `real-estate.z3.9` — Real Estate Due Diligence (inherited)
- “Lease diligence: reviewing the full rent roll (★G230) — every lease, term, rent, concessions, co-tenancy clauses, options; estoppels (written certifications from each tenant confirming the lease terms — the tenant can't later claim different terms); SNDA (subordination, non-disturbance, and attornment agreements — lender protections with tenants); tenant credit quality.” *(terms: lend)*

#### `real-estate.z3.10` — The Real Estate Tax Shield
- “Depreciation recapture: when the property is eventually sold in a taxable transaction, the IRS recaptures depreciation deductions at a 25% rate (Section 1250) — the "tax bill you paid back" for years of depreciation deductions; planning the exit timing and 1031 strategy mitigates this.” *(terms: paid)*

#### `real-estate.z3.12` — Structuring & Closing the Deal
- “The single-asset SPV (★G35): the deal is held in a newly-formed LLC or LP that ring-fences the asset from the sponsor's other portfolio and limits lender recourse to the one asset; this is the standard closing vehicle — the sponsor (and often the capital partner) become members of the LLC.” *(terms: lend)*
- “The purchase-and-sale agreement (★G36, the RE version known as the PSA): the binding sale contract specifying price, closing date, deposit amounts and hard/soft periods, representations and warranties, closing conditions; negotiated by the parties between the LOI and close.” *(terms: deposit)*
- “The JV operating agreement (★G225): the deal-level partnership agreement setting the capital-account structure, promote tiers, capital-call mechanics, major-decision approval rights, and transfer restrictions — executed simultaneously at closing.” *(terms: transfer)*
- “Title insurance and escrow: the title company issues an owner's policy and a lender's policy insuring against undisclosed liens or title defects; the escrow agent holds the deposit, coordinates the payoff of the seller's existing loan, and disburses funds at close.” *(terms: lend, deposit)*
- “Funds flow at closing: buyer's equity → escrow → (less existing loan payoff) → net proceeds to seller; simultaneously, the lender funds the acquisition loan directly to escrow; the balance is the equity funded by the JV.” *(terms: lend)*

#### `real-estate.z4.2` — The Lease & Net-Lease Structures
- “The gross lease: the landlord pays all or most operating expenses (property taxes, insurance, utilities, maintenance); the tenant pays a fixed rent; NOI = base rent minus all operating expenses; the landlord bears all expense-inflation risk; common in multifamily and some older office buildings.” *(terms: pays)*
- “The net-lease spectrum: single-net (tenant pays property taxes); double-net or NN (tenant pays taxes + insurance); triple-net or NNN (tenant pays taxes + insurance + maintenance and repairs — the landlord's net rent is NOI, truly); NNN to an investment-grade credit tenant on a 15–20-year lease is the closest real-estate instrument to a bond.” *(terms: pays)*
- “Modified gross (the middle ground): tenant pays base operating expenses up to a base-year stop; the landlord and tenant share expense growth above the stop; standard in Class A office markets.” *(terms: pays)*
- “Base rent plus CAM (common-area maintenance) reimbursements: in retail and commercial properties, the tenant pays base rent plus a pro-rata share of operating expenses (CAM) and sometimes property taxes; the total rent is "NNN" in economic effect even if not contractually NNN.” *(terms: pays)*

#### `real-estate.z4.3` — Leasing & Occupancy
- “TI/LC (tenant improvements and leasing commissions): the capital cost of signing a tenant — TI is the landlord's build-out allowance for the tenant's space ($30–$100+/SF in office markets); LC is the broker's commission (typically 3–6% of the lease value); these items sit below NOI (★G218) but are real cash expenditures that reduce equity cash flow and must be in the pro forma (★G228).” *(terms: cash flow)*

#### `real-estate.z4.5` — The Real Estate Development Process
- “The construction loan and LTC: the construction lender extends credit based on loan-to-cost (LTC), not loan-to-value; draws are disbursed as construction progresses against an inspector-certified draw schedule; the developer contributes equity first ("equity in first") before the lender disburses; the construction loan is typically floating-rate (★G69) and short-term (18–36 months).” *(terms: lend)*

#### `real-estate.z4.6` — Capital Events: Refinancing & Recapitalization
- “Waterfall implications: a cash-out refinance (a return of equity) typically does not trigger the promote — the waterfall runs on net profits from operations and sale, not debt proceeds; a partial-sale or recapitalization does trigger the waterfall calculation, requiring careful accounting.” *(terms: waterfall)*

#### `real-estate.z4.7` — Managing Through the Cycle: Risk, Leverage & Distress
- “Covenant breaches (★G34): commercial mortgage loan agreements contain maintenance covenants (minimum DSCR, maximum LTV) that breach when the property deteriorates; a covenant breach does not immediately default the loan but gives the lender consent rights, modifications, and additional collateral demands.” *(terms: collateral, lend)*
- “The distress sequence: covenant breach → forbearance negotiation or amend-and-extend (★G81 workout) → maturity default (loan comes due and cannot be refinanced) → lender enforcement (foreclosure on the property or foreclosure on the borrowing entity's equity interests via the mezzanine pledge).” *(terms: borrow, lend)*
- “Recovery for lenders (★G61): commercial mortgage lenders have generally high recovery rates in historical cycles because they lend at 55–65% LTV — a 35–45% property-value cushion before first-loss; mezzanine lenders and preferred equity holders face higher loss in severe downturns.” *(terms: lend)*
- “Distressed investing as the opportunistic entry: the buyer who purchases a property in distress (from a lender selling REO — real-estate owned — or from a sponsor forced to sell) acquires at a discount to replacement cost (★G220), with the potential to re-stabilize and capture the appreciation; this is the cycle's mechanism for clearing excess supply and correcting overvaluation.” *(terms: lend, clearing)*

#### `real-estate.z5.1` — The Disposition (Sale & Exit) (inherited)
- “Pricing the exit: the exit value = projected stabilized NOI ÷ exit cap rate (the reversion from ★G228); this is the price as a property-level concept; selling costs (typically 1–2% commission plus transfer taxes and legal) reduce the net proceeds.” *(terms: transfer)*
- “Alternatives to outright sale: partial-interest sale (selling a percentage of the asset to a new capital partner while retaining operating control), a recapitalization (bringing in a new LP at a new valuation, ★Z4.6), or a refinance-and-hold (extracting liquidity without selling); all have different tax, waterfall, and LP-reporting implications.” *(terms: waterfall)*

#### `real-estate.z5.2` — FFO & AFFO — The REIT Earnings Metric
- “Why GAAP net income misleads for REITs: commercial real estate is depreciated over 39 years under GAAP, generating a large annual non-cash charge that reduces reported earnings even when the underlying property is holding or appreciating in value; a REIT can report thin or negative GAAP net income while generating strong and growing cash flow.” *(terms: cash flow)*
- “The payout ratio and the 90% distribution rule: the REIT tax election requires distributing at least 90% of taxable income; in practice most REITs target 70–90% of AFFO as the dividend (retaining some cash for capex); this makes the dividend yield a central investor metric.” *(terms: distribution)*

#### `real-estate.z5.5` — Raising the Next Fund & the Sponsor Franchise (inherited)
- “What LPs diligence in RE managers (★G156): realized DPI (not just TVPI — distributions prove the return is real, not just paper marks); sector and geographic expertise; underwriting track record (did they hit pro forma targets?); team stability; the quality and integration of the operating platform (leasing, asset management, construction management capabilities embedded in the firm); fees and alignment.” *(terms: distribution, fees)*

### Macro & Economics

#### `macro-economics.z1.1` — What Macroeconomics Is
- “The "dismal science" framing (Wheelan/Malkiel): macro is harder than physics because you can't run controlled experiments and people don't behave predictably — so macro is a field of contested models, not settled laws.” *(terms: settle)*

#### `macro-economics.z1.2` — The Circular Flow & the Four Agents
- “The four agents and what each does in macro: households (consume and save), firms (invest and produce), the government (taxes, spends, borrows — the fiscal lever ★ G242), and the central bank (issues money, sets rates — the monetary lever ★ G245).” *(terms: borrow)*

#### `macro-economics.z1.4` — The Expenditure Identity (C + I + G + NX)
- “The savings-investment identity: in a closed economy, saving must equal investment; opening to the world, a country that invests more than it saves runs a current-account deficit (Z5.3) — the bridge to the balance of payments.” *(terms: payment)*

#### `macro-economics.z1.5` — Real vs. Nominal
- “Where it bites in macro: real GDP (output, not price changes — Z1.3), the real interest rate (★ G249 — what a lender truly earns), real wages, real returns.” *(terms: lend)*

#### `macro-economics.z1.6` — The Business Cycle
- “The relationship to the other cycles (Part 1, restated because it's load-bearing): the business cycle is the real-economy object; Marks's pendulum (★ G127) is the sentiment object; the credit cycle (★ G255) is the lending object; Dalio's short-term debt cycle (★ G256) is essentially this business cycle viewed through the lens of debt accumulation.” *(terms: lend)*

#### `macro-economics.z1.11` — Fiscal Policy (Deficits, Debt & the Multiplier)
- “It works directly on the G of C+I+G+NX, and on C through taxes and transfers.” *(terms: transfer)*
- “Whether deficits are inflationary depends, per Friedman, on whether they're financed by printing money or by borrowing.” *(terms: borrow)*

#### `macro-economics.z2.1` — Money (and Fiat Currency)
- “The distinction between currency (physical notes and coins) and money (a far broader aggregate including bank deposits — see money supply, ★ G246).” *(terms: deposit)*
- “Most "money" today is not currency at all; it is electronic bank-deposit entries.” *(terms: deposit)*

#### `macro-economics.z2.2` — The Central Bank & the Federal Reserve
- “It (1) issues currency, (2) sets the policy interest rate, (3) acts as lender of last resort in a panic (the Z4 link), (4) supervises parts of the banking system, and (5) holds the nation's reserves.” *(terms: lend, reserves)*

#### `macro-economics.z2.3` — Monetary Policy
- “The two directions, in plain terms: when the economy is weak and unemployment rising, the Fed eases — cuts the policy rate, making borrowing cheaper, spending and investment rise.” *(terms: borrow)*
- “When inflation is too high, the Fed tightens — raises the rate, making borrowing dearer, demand cools.” *(terms: borrow)*
- “The map flags this as a genuine school-of-thought disagreement, not settled doctrine.” *(terms: settle)*

#### `macro-economics.z2.4` — The Money Supply & Money Creation
- “The aggregates: M1 (currency + checkable deposits — the most liquid money) and M2 (M1 + savings deposits, money-market funds, small time deposits — "broad money").” *(terms: deposit)*
- “Banks create money by lending (the single most counterintuitive idea in the zone).” *(terms: lend)*
- “When a bank makes a loan, it doesn't hand over someone else's savings — it credits the borrower's deposit account, creating a new deposit (new money) out of nothing but its own balance sheet, constrained by reserves and capital.” *(terms: balance sheet, borrow, deposit, reserves)*
- “The old "money multiplier / fractional-reserve" story (one dollar of reserves supports several dollars of deposits) is the textbook version; the modern reality is that lending is constrained more by capital and demand than by a mechanical reserve multiple.” *(terms: lend, deposit, reserves)*
- “Why this matters for the cycle: because banks create money when they lend, the money supply is pro-cyclical — it expands in booms (eager lending) and contracts in busts (lending freezes).” *(terms: lend)*
- “How the central bank influences the supply: not by printing currency, but by adding/draining bank reserves (through open-market operations and, in the QE era, large-scale asset purchases — Z2.12) and by setting the price of reserves (the funds rate).” *(terms: reserves)*

#### `macro-economics.z2.5` — The Federal Funds Rate (the Policy Rate)
- “What it actually is: an overnight rate on lending of reserves between banks.” *(terms: lend, reserves)*
- “The Fed doesn't dictate it by decree; it sets a target (a range, e.g., 5.25–5.50%) and steers the market rate into that range using its tools (Z2.6 toolkit — open-market operations and, in the modern "ample-reserves" regime, the interest it pays on reserves).” *(terms: pays, reserves)*
- “How a change propagates: a funds-rate hike raises banks' funding costs → raises SOFR → raises floating-rate loan coupons (the direct hit to PE/Credit/RE borrowers) → with a lag, feeds into longer rates and the discount rate (the hit to valuations).” *(terms: borrow, funding)*

#### `macro-economics.z2.6` — The Risk-Free Rate & the Term Structure of Interest Rates
- “The 10-year is the canonical "the risk-free rate" used to discount long-lived cash flows (equities, real estate, PE).” *(terms: cash flow)*
- “Every valuation in the app that discounts cash flows is standing on G248.” *(terms: cash flow)*

#### `macro-economics.z2.7` — The Real vs. Nominal Interest Rate (the Fisher Relation)
- “The core idea: a 6% loan when inflation is 2% costs the borrower ~4% in real terms; the same 6% loan when inflation is 6% is free in real terms (and a 6% loan when inflation is 8% actually pays the borrower to take it).” *(terms: pays, borrow)*
- “The borrower/lender asymmetry and the link to inflation surprises: unexpected inflation transfers wealth from lenders to borrowers (the real value of fixed debt erodes) — the "inflation tax" on creditors (Z3).” *(terms: transfer, borrow, lend)*

#### `macro-economics.z2.9` — Quantitative Easing & Quantitative Tightening
- “It creates electronic bank reserves and uses them to buy bonds (Treasuries, mortgage-backed securities) from the market, paying interest on those reserves.” *(terms: reserves)*
- “Effects: (1) it bids up bond prices / pushes down long-term yields (the term-premium and duration channel), (2) it floods the banking system with reserves, (3) it pushes investors out of safe bonds into riskier assets (the "portfolio-balance" / risk-asset reflation channel), and (4) it signals the Fed's commitment to easy policy (the expectations channel).” *(terms: reserves)*
- “Why "money-printing" is the wrong mental model but the right intuition: mechanically it's a balance-sheet swap (reserves for bonds), not a printing press — but the intent and effect (more money and credit, suppressed long rates, reflated assets) is why the colloquial shorthand persists.” *(terms: reserves)*
- “QT (the reversal): the Fed stops reinvesting maturing bonds (or sells them), so its balance sheet shrinks and reserves drain — a tightening of financial conditions through the quantity channel, on top of any rate hikes.” *(terms: balance sheet, reserves)*
- “The deep Dalio twist (the bridge to Z5): because the central bank pays interest on the reserves it created but earns the (lower, fixed) coupon on the bonds it bought, a sharp rise in rates can make the central bank lose money on its QE portfolio — the "central bank goes broke" dynamic that becomes central to the sovereign-debt and Big-Debt-Cycle nodes (★ G256, ★ G262).” *(terms: pays, reserves)*

#### `macro-economics.z2.10` — Central-Bank Independence
- “The map flags the live modern debate over political pressure on the Fed as an ongoing tension, not a settled question (a recency GAP — see Source Gaps).” *(terms: settle)*

#### `macro-economics.z3.5` — Inflation Expectations & Anchoring
- “Why expectations are the mechanism (not a footnote): if everyone expects 5% inflation, workers bargain for 5% raises, firms pre-emptively raise prices 5%, and lenders demand a 5% inflation premium in nominal rates — all of which produces 5% inflation.” *(terms: lend)*

#### `macro-economics.z4.1` — The Credit Cycle
- “The basic rhythm: in an upswing, lenders are confident, spreads narrow, credit standards loosen, leverage rises, and the flood of cheap debt bids up asset prices — which makes borrowers look more creditworthy (their collateral is worth more), justifying still more lending.” *(terms: collateral, borrow, lend)*
- “In the downswing it reverses violently: confidence breaks, spreads blow out, standards tighten, credit vanishes exactly when borrowers need it, forcing asset sales that push prices down and make everyone look less creditworthy.” *(terms: borrow)*
- “Why it's distinct from the business cycle (★ G237, the Part 1 disambiguation): the business cycle is fluctuation in real output; the credit cycle is fluctuation in lending and leverage.” *(terms: lend)*
- “Private Credit's spread-compression-and-widening is the credit cycle from the lender's seat.” *(terms: lend)*
- “VC's funding environment and down-rounds are the credit cycle in venture.” *(terms: funding)*

#### `macro-economics.z4.2` — The Debt Cycle (Short-Term, Long-Term & the Big Debt Cycle)
- “The four levers to reduce a debt burden (Dalio, verbatim): (1) austerity (spending less), (2) debt defaults/restructurings, (3) the central bank "printing money" and making purchases or guarantees (monetization), and (4) transfers of money and credit from those who have more to those who have less (wealth transfers, e.g., taxes on the rich).” *(terms: transfer)*
- “The condition that makes it manageable: it works cleanest when the debt is denominated in a currency the central bank controls (it can always print to service it) — which is why sovereign crises are far worse for countries that borrow in someone else's currency (the Z5 sovereign-risk link, ★ G262).” *(terms: borrow)*

#### `macro-economics.z4.3` — The Minsky Model of Financial Instability
- “The Financial Instability Hypothesis (Minsky's core idea): a long period of stability and rising asset prices makes lenders and borrowers progressively less cautious — they shift from hedge finance (income covers principal + interest) to speculative finance (income covers interest only, must roll over principal) to Ponzi finance (income covers neither — reliant purely on rising asset prices to refinance).” *(terms: borrow, lend)*
- “The connective payoff: this is the deep structure beneath every bubble the role modules touch — the LBO-boom-then-bust, the CRE cycle, the VC funding mania and down-round reckoning, the credit-spread compression then blowout.” *(terms: funding)*

#### `macro-economics.z4.4` — Reflexivity & the Credit–Collateral Loop (Soros)
- “The boom-bust shape: a prevailing bias (say, optimism about a sector) lifts prices; higher prices improve the actual fundamentals (easier financing, higher collateral, more investment), which appears to confirm the bias, lifting prices further — a self-reinforcing spiral.” *(terms: collateral)*
- “The credit–collateral loop (the mechanism most relevant to this module): credit is extended against collateral; the act of lending bids up the price of the collateral; higher collateral values justify more credit; and so on — a reflexive spiral that inflates asset prices and debt together on the way up and collapses them together on the way down.” *(terms: collateral, lend)*
- “Soros's own example (via the text): in the late-1970s LATAM lending boom, bankers used debt ratios to judge creditworthiness without recognizing those ratios were reflexive — their own lending inflated the collateral and incomes the ratios were measured against, so the ratios flattered exactly when risk was building (the direct Z5 sovereign-crisis link).” *(terms: collateral, lend)*
- “The connective payoff: the credit–collateral loop is literally the mechanism behind LBO/CRE leverage spirals (rising asset values support more debt support higher values), margin-based bubbles, and the "capital-flooded market" spread compression Private Credit flags.” *(terms: collateral)*

#### `macro-economics.z4.6` — Financial Conditions (the Rate & Credit Environment)
- “PE deal volume, Private Credit issuance, RE transaction volume and cap rates, VC funding, IPO windows — all track financial conditions far more tightly than they track GDP.” *(terms: funding)*

#### `macro-economics.z4.7` — The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge)
- “The one equation everything rests on: the value of any asset is the present value of its future cash flows, discounted at a rate = risk-free rate + risk premium.” *(terms: cash flow)*
- “Raise the risk-free rate (Z2.6) and you raise the denominator on every future cash flow, lowering every asset's present value — most severely for assets whose cash flows are furthest in the future (growth equities, VC, long-duration real estate).” *(terms: cash flow)*

#### `macro-economics.z4.8` — Credit Spreads & the Price of Risk
- “When spreads are tight (compressed), risk is "cheap" — lenders are complacent, credit is abundant, the cycle is late/frothy (Private Credit's "capital-flooded market").” *(terms: lend)*
- “When spreads blow out (widen), risk is "expensive" — lenders are fearful, credit is scarce, the cycle has turned.” *(terms: lend)*
- “Why spreads lead and amplify: rising spreads raise borrowing costs for everyone precisely as the economy weakens (pro-cyclical, the credit-cycle engine), and spread blowouts can be self-fulfilling (higher costs → more defaults → wider spreads — a reflexive loop).” *(terms: borrow)*

#### `macro-economics.z4.9` — The Lender of Last Resort
- “The problem it solves: in a panic (the revulsion/crash phase of Minsky, Z4.3), everyone tries to sell assets and hoard cash at once; credit freezes; even solvent institutions can't roll over funding and are forced into fire sales that make the panic worse — a self-feeding liquidity spiral.” *(terms: funding)*
- “Private markets can't stop this because no individual lender will step in front of a stampede.” *(terms: lend)*
- “Bagehot's rule (the classic prescription): the central bank should lend freely, against good collateral, at a penalty rate.” *(terms: collateral, lend)*
- “"Freely" stops the panic (there's always cash available, so the incentive to run disappears); "good collateral" limits losses to illiquidity, not insolvency; "penalty rate" ensures it's used only in genuine distress and unwound afterward.” *(terms: collateral)*
- “The distinction that matters: the lender of last resort is meant to solve illiquidity (a fundamentally sound institution can't access cash right now), not insolvency (the institution is actually bust).” *(terms: lend)*
- “Moral hazard (the cost): if institutions expect rescue, they take more risk (heads they win, tails the central bank pays) — which feeds the next Minsky buildup.” *(terms: pays)*
- “The lender-of-last-resort function thus sits in permanent tension: necessary to stop panics, but corrosive to discipline over time (the Soros "regulatory cycle" link).” *(terms: lend)*
- “The modern extensions — QE (Z2.9), emergency facilities, and "whatever it takes" — are the lender-of-last-resort function scaled to the shadow-banking and sovereign-bond eras.” *(terms: lend)*

#### `macro-economics.z4.10` — The Macro–Markets Bridge: Why Rates & Credit Drive Deals & Valuations
- “Venture Capital: long-duration cash flows are the most discount-rate-sensitive (the harshest ★ G259 hit), so VC valuations, funding availability, and exit windows (IPO market) swing hardest with financial conditions — the macro behind down-rounds and exit droughts.” *(terms: cash flow, funding)*

#### `macro-economics.z5.1` — Exchange Rates & Currencies
- “The regimes (the key taxonomy): floating (the market sets it — USD, EUR, JPY, GBP); fixed/pegged (the central bank commits to a rate and defends it with reserves and rate policy — e.g., Hong Kong's dollar peg, historical Bretton Woods); managed float (the market leads but the central bank intervenes); and currency union/dollarization (giving up a national currency entirely — the euro, or countries that adopt the dollar).” *(terms: reserves)*
- “This is the trap behind most currency crises (Z5.6): a country pegs, borrows in foreign currency, and is forced to choose between defending the peg (crushing the domestic economy with high rates) and abandoning it (a devaluation that blows up foreign-currency debts).” *(terms: borrow)*

#### `macro-economics.z5.2` — What Moves Exchange Rates
- “The carry trade (borrow a low-yield currency, invest in a high-yield one) is this force operationalized — profitable until a sudden reversal ("carry unwinds" are violent, a recurring HF risk).” *(terms: borrow)*
- “Flow driver — the balance of payments (★ G261): persistent trade surpluses tend to support a currency (foreigners must buy it to pay for exports); persistent deficits must be financed by capital inflows, which can support the currency until confidence wavers — then the financing stops and the currency drops (a sudden stop, Z5.6).” *(terms: payment)*

#### `macro-economics.z5.3` — The Balance of Payments (Trade, Current & Capital Accounts)
- “The capital/financial account = net cross-border investment and lending (foreigners buying your assets and vice versa).” *(terms: lend)*
- “The identity's meaning (the counter-intuitive core): a country running a current-account deficit (importing more than it exports) must be running a capital-account surplus — it is financing the excess consumption by borrowing from or selling assets to foreigners.” *(terms: borrow)*
- “A current-account surplus country (a net lender — China, Germany, Japan) has the opposite, more comfortable position.” *(terms: lend)*
- “The finance takeaway: the balance of payments is the flow backdrop for currencies (Z5.2) and sovereign risk (Z5.4) — it tells you whether a country is accumulating claims on the world or obligations to it, and thus how vulnerable its currency and debt are to a shift in global sentiment.” *(terms: payment)*

#### `macro-economics.z5.4` — Sovereign Debt & Sovereign Risk
- “The two kinds of sovereign default (Reinhart-Rogoff's taxonomy): external default (on debt owed to foreigners, usually in foreign currency — the classic emerging-market crisis) and domestic default (on debt owed at home, often in local currency — rarer, more hidden, frequently accomplished through inflation rather than outright non-payment).” *(terms: payment)*
- “The own-currency fault line (the single most important distinction, tying to Dalio's debt cycle): a government that borrows in its own currency can always avoid nominal default — it can print (the Z2/Z4 link).” *(terms: borrow)*
- “Its risk is therefore inflation/currency depreciation, not non-payment.” *(terms: payment)*
- “A government that borrows in a foreign currency (or under a gold standard, or in a currency union it can't print — e.g., Greece in the euro) can be forced into outright default, because it can't print what it owes.” *(terms: borrow)*
- “Debt intolerance (Reinhart-Rogoff): some countries repeatedly hit crisis at debt levels that others carry comfortably — because of weak institutions, a history of default (which raises borrowing costs and shortens maturities), and "original sin" (inability to borrow abroad in their own currency).” *(terms: borrow)*

#### `macro-economics.z5.5` — Reserve Currencies & the Dollar System
- “What reserve status is and why it matters: the dollar is used far beyond US borders — to price oil and commodities, settle trade between third countries, denominate the majority of international debt, and hold as central-bank reserves.” *(terms: settle, reserves)*
- “The "exorbitant privilege": because the world needs dollars and dollar assets, the US can (1) borrow enormous sums in its own currency at low rates (foreigners want to lend to it), (2) run persistent trade and fiscal deficits that would trigger a crisis for anyone else, and (3) project power through the financial system (sanctions work because the dollar is unavoidable).” *(terms: borrow, lend)*
- “This is the deep reason the US sovereign-risk story (Z5.4) is different — it borrows in the currency it prints, and the world lines up to hold that debt.” *(terms: borrow)*
- “The cost and the reflexive tension (Soros's Imperial Circle, Z5.8): reserve status also means the dollar can stay "too strong" (hurting US exporters) and that US monetary policy is the world's monetary policy — a Fed hike tightens conditions globally (the dollar-funding channel), which is why US rate cycles trigger emerging-market crises (the Z5.4 LATAM case).” *(terms: funding)*
- “Reserve status is cyclical (Dalio's Big Cycle, the bridge to Z5.8): history shows a succession of reserve currencies — Dutch guilder → British pound → US dollar — each tied to the rise of a dominant commercial-military-financial power, and each losing status as that power over-borrows, over-extends, and is challenged.” *(terms: borrow)*
- “Dalio argues reserve status lags real economic decline (it persists on inertia and network effects long after the fundamentals turn), which makes its eventual erosion slow but consequential — and a live macro question about the dollar's future (a recency/forward-looking GAP the map flags as contested, not settled).” *(terms: settle)*

#### `macro-economics.z5.6` — Financial Crises (the Taxonomy & Contagion)
- “A "twin crisis" pairs a banking and a currency crisis (a bank run drains reserves and breaks the peg, or a devaluation blows up banks' foreign-currency liabilities).” *(terms: reserves)*
- “The anatomy (tying the whole module together): crises follow the Minsky/Kindleberger arc (Z4.3) — displacement, credit-fueled boom, euphoria, distress, revulsion, panic — amplified by Soros's reflexivity (Z4.4) and the credit-collateral loop, and often triggered by a macro shock from earlier zones (a Fed tightening cycle raising the cost of dollar debt, a commodity bust, a sudden stop in capital flows).” *(terms: collateral)*
- “The 2008 GFC is the archetype: a housing/credit Minsky bubble, a reflexive collateral spiral, a banking panic, and a lender-of-last-resort/QE response (Z4.9/Z2.9).” *(terms: collateral, lend)*

#### `macro-economics.z5.8` — The Big Cycle: The Rise & Fall of Reserve Powers
- “At the peak, success breeds the seeds of decline: wealth gaps widen, the leading power over-consumes and over-borrows (financing itself by issuing the reserve debt the world will hold), it over-extends militarily, and a rising rival (with better fundamentals and less debt) challenges it.” *(terms: borrow)*
- “This connects the macro-financial story to the political-economy backdrop (populism, conflict over distribution — the "wealth transfer" lever of Z4.2).” *(terms: transfer, distribution)*
- “It is taught as a way to think, not a settled forecast.” *(terms: settle)*

#### `macro-economics.z5.9` — The Historical Episodes (the Crisis Canon)
- “1929 and the Great Depression (Galbraith, The Great Crash 1929; Friedman-Schwartz): the archetypal Minsky bubble and crash (Z4.3) in equities, followed by the Great Contraction — Friedman-Schwartz's thesis that the Fed's failure as lender of last resort (Z4.9), letting the money supply (★ G246) collapse by a third, turned a crash into a decade-long depression.” *(terms: lend)*
- “The Volcker disinflation, 1979–82 (Blinder): breaking inflation with 20% rates and a deliberate recession (Z3.8), the sacrifice ratio paid, and the re-anchoring of expectations that launched the Great Moderation — the case study in how inflation gets beaten and why independence matters.” *(terms: paid)*
- “The 2008 Global Financial Crisis (the synthesis episode): a housing/credit Minsky bubble (Z4.3) with a reflexive collateral spiral (Z4.4), a shadow-banking run, a global banking + credit crisis (Z5.6) transmitted by contagion worldwide, met with the full modern toolkit — lender of last resort, ZLB, QE (Z4.9/Z2.11/Z2.9), and Dalio's "beautiful deleveraging" attempt (Z4.2).” *(terms: collateral, lend)*
- “The 2020 COVID shock & response: an exogenous real shock triggering the fastest-ever crash and the most aggressive-ever coordinated monetary-fiscal response (Dalio's MP3, Z4.2/Z2.11) — massive QE plus direct fiscal transfers — which reflated assets and then contributed to the 2021–23 inflation surge (Z3), closing the loop back to the start of the module.” *(terms: transfer)*
- “How to use this node: each episode is a hub linking back to the frameworks it illustrates — a learner can enter from "what happened in 2008?" and be routed to Minsky, reflexivity, the lender of last resort, QE, and the debt cycle.” *(terms: lend)*

### Fixed Income

#### `fixed-income.z1.1` — What Fixed Income Is (the Asset Class)
- “The defining contrast with equity: a bondholder is a lender with a contract, not an owner with a claim on profits.” *(terms: lend)*
- “Upside is capped at the promised payments; downside protection comes from seniority (★ G78) and the contract.” *(terms: payment)*
- “Why "fixed" income still moves: the payments are fixed but the price is not — it reprices continuously as rates (★ G248) and credit conditions (★ G258) move.” *(terms: payment)*
- “Where this module sits in the app: Macro built the rates variables; Private Credit built the private lending world; Asset/Wealth Management built the vehicles and mandates.” *(terms: lend)*

#### `fixed-income.z1.2` — The Bond
- “The anatomy (Parameswaran Ch. 2): face/par value (the principal repaid at the end, the base coupons are computed on), the coupon rate (the contractual interest, usually paid semiannually in the US), the maturity (when the debt ceases to exist), and the price (what the market pays today — quoted per 100 of face).” *(terms: pays, paid)*
- “Bond vs. loan vs. note vs. debenture: a bond is securitized borrowing — standardized, registered, transferable.” *(terms: transfer, borrow)*
- “The two things that can happen to a holder: get paid as promised, or default (★ G62) — with recovery (★ G61) governed by seniority (★ G78).” *(terms: paid)*

#### `fixed-income.z1.5` — The Players: Issuers, Investors & Dealers
- “The investor roster and what each wants: central banks (reserves — the Fed itself via QE ★ G251), commercial banks (liquidity portfolios), insurers and pensions (liability matching, ★ G284), mutual funds and ETFs (benchmark tracking, ★ G283), hedge funds (RV and macro — HF Z2.3/Z2.4), money-market funds, and households (Thau's reader).” *(terms: reserves)*
- “Post-Basel III their balance sheets are scarcer — a structural liquidity change the older sources predate (Huggins Ch. 18).” *(terms: balance sheet)*

#### `fixed-income.z1.6` — The Primary Market: Auctions & Underwriting
- “The auction route (Treasuries, detailed at Z3.1): announced size and date, competitive bids in yield from primary dealers and directs, a single clearing yield, when-issued trading before settlement (Parameswaran Ch. 2).” *(terms: settle, clearing)*

#### `fixed-income.z1.8` — Public/Traded Credit vs. Private Credit (the Seam)
- “The two-column contrast, made concrete with one borrower: a sponsor-backed company might carry a private unitranche (★ G68) and a public high-yield bond.” *(terms: borrow)*
- “The unitranche: one lender, SOFR + spread set at close (★ G69/★ G70), maintenance covenants (★ G34), no secondary price.” *(terms: lend)*
- “What "traded" buys and costs: liquidity (you can exit) and price discovery (you know the mark) — paid for with mark-to-market volatility, thinner covenants, and disclosure obligations.” *(terms: paid)*
- “What "private" buys: yield premium, covenant control, information access — paid for with illiquidity (★ G63's disintermediation story is the supply side of this).” *(terms: paid)*

#### `fixed-income.z2.1` — Discounting & the Time Value of Money
- “Bonds are the cleanest possible DCF: the cash flows are contractual, so all the uncertainty lives in the discount rate.” *(terms: cash flow)*
- “A bond's price is just its cash flows times the discount factors.” *(terms: cash flow)*

#### `fixed-income.z2.2` — Bond Pricing & the Price–Yield Inversion
- “Why this is the single most consequential fact in retail finance: "bonds are safe" and "bond funds lost 13% in 2022" are both true — the payments were safe; the prices repriced to a 4-handle world. 2022 is the canonical modern case (GAP: post-dates Thau/Fabozzi; Tuckman's framework covers it, the episode itself needs current-data authoring).” *(terms: payment)*

#### `fixed-income.z2.3` — Par, Premium & Discount (and the Pull to Par)
- “The income-vs-capital composition: a premium bond pays more coupon and gives some back in price; a discount bond pays less coupon and makes it up in appreciation.” *(terms: pays)*

#### `fixed-income.z2.4` — Accrued Interest, Day Counts & the Dirty Price
- “The mechanism: coupons pay the holder of record on the coupon date, so a mid-period seller would lose earned interest — accrued interest fixes that at settlement.” *(terms: settle)*
- “The saw-tooth: dirty price climbs between coupons and drops by the coupon on payment date — a pattern that is not a market move, which is exactly why quoting convention strips it out.” *(terms: payment)*
- “Where it bites: settlement fails, coupon rolls, and the ex-dividend mechanics of specific markets — leaf-level detail; this node places the concept and flags the depth.” *(terms: settle)*

#### `fixed-income.z2.5` — The Many Meanings of Yield
- “The ★ G58 seam (Part 1 callout, restated because it's load-bearing): Private Credit's "yield" is an underwriting construction — SOFR + spread + OID + fees on a loan that never trades.” *(terms: fees)*

#### `fixed-income.z2.6` — Total Return: Carry, Roll & Price
- “Carry properly defined: coupon accrual minus the cost of financing the position (repo, ★ G282) — positive carry means the position pays you to wait; negative carry means the clock is against you (Willer's "learn to love negative carry" for EM is the exception that proves the rule).” *(terms: pays)*

#### `fixed-income.z2.7` — Spot, Forward & Par Rates (the Curve Toolkit)
- “The extraction chain (Tuckman Ch. 1–2, Parameswaran Ch. 4): observed bond prices → discount factors → spot rates by bootstrapping (strip the short bond's cash flows out of the longer bond's price, iterate out the curve) → implied forwards from ratios of discount factors → par curve from the spots.” *(terms: cash flow)*
- “Why YTM alone isn't enough: YTM discounts every cash flow at one rate, which is internally inconsistent across bonds (Huggins Ch. 5's caveat).” *(terms: cash flow)*
- “Spot rates discount each cash flow at its own maturity's rate — the arbitrage-consistent frame, and the reason STRIPS (Z3.2) exist as its physical embodiment.” *(terms: cash flow)*

#### `fixed-income.z2.9` — Duration & DV01
- “The intuition ladder: (1) longer bonds swing more; (2) precisely, price sensitivity ≈ the PV-weighted average time to the cash flows (Macaulay), because distant cash flows get discounted hardest; (3) the trading form is DV01 — dollars per basis point — because desks hedge dollars, not percentages (Tuckman Ch. 4).” *(terms: cash flow)*

#### `fixed-income.z2.10` — Convexity
- “Where convexity comes from: dispersion of cash flows — zeros have the least for their duration, long low-coupon bonds the most.” *(terms: cash flow)*

#### `fixed-income.z2.11` — Hedging & Immunization Logic
- “The single-position hedge: short enough Treasuries (or futures/swaps — Z5.4, usage level) to zero the DV01, leaving only the spread exposure — the standard way a credit desk isolates what it's actually paid to take (★ G277).” *(terms: paid)*

#### `fixed-income.z3.1` — The U.S. Treasury Market
- “Why Treasuries are special (Thau Ch. 6): full-faith-and-credit backing (default risk treated as ~zero in pricing — with the sovereign caveat parked at ★ G262), unmatched liquidity, exemption from state tax, and the role of the collateral of the financial system (★ G282).” *(terms: collateral)*
- “The auction machine (Parameswaran Ch. 2; Z1.6 deepened): the announced calendar, competitive bids in yield, single-price clearing, primary dealers obligated to bid, when-issued trading before settlement, and re-openings.” *(terms: settle, clearing)*
- “What the market does for everyone else: supplies the risk-free curve every spread is measured against (★ G277), the collateral repo runs on (★ G282), the hedge instrument for every desk (Z2.11), and the deliverable for the futures complex (Z5.4).” *(terms: collateral)*

#### `fixed-income.z3.2` — Zeros & STRIPS
- “The cleanest bond there is: one cash flow, so yield is the spot rate, duration equals maturity (★ G267's limiting case), and convexity is maximal per unit of duration (★ G268).” *(terms: cash flow)*

#### `fixed-income.z3.4` — Agencies & the GSEs
- “The two products of one system: agency debentures (this node — bullet or callable senior debt funding the enterprises) and agency MBS guarantees (Z3.11 — the credit wrap on pooled mortgages).” *(terms: funding)*

#### `fixed-income.z3.5` — The Money Market
- “The instrument roster (Parameswaran Ch. 6; Fabozzi Ch. 12): T-bills (discount instruments — quoted on a discount rate that understates the true yield, the day-count trap of Z2.4), commercial paper (corporates borrowing short, unsecured), negotiable CDs (banks borrowing short), bankers' acceptances (vestigial), and fed funds (banks trading reserves overnight — the market ★ G247 literally names).” *(terms: borrow, reserves)*
- “Why it matters beyond plumbing: the money market is where funding stress shows first — CP freezing in 2008, the bill curve kinking around debt-ceiling dates, money funds "breaking the buck" (★ G263's early-warning gauges).” *(terms: funding)*

#### `fixed-income.z3.6` — Municipal Bonds
- “The two credit species (Fabozzi Ch. 11, 34): general obligation (backed by taxing power — analyzed like a sovereign-in-miniature: tax base, pension burden) vs. revenue (backed by a project's cash flows — tolls, water, hospitals — analyzed like project finance: coverage ★ G74's cousin, rate covenants).” *(terms: cash flow)*

#### `fixed-income.z3.7` — Corporate Bonds
- “The three-market view of one borrower (Z1.8 completed): the same credit can have bonds (here), a TLB (PC Z1.7), and CDS (★ G278) — the capital-structure map ER and HF Z2.8 trade across.” *(terms: borrow)*

#### `fixed-income.z3.9` — Callable, Putable & Convertible: Embedded Options
- “The call, from both seats: the issuer holds a refinancing option (call when rates fall or spreads tighten); the holder has sold that option and is paid for it in extra yield.” *(terms: paid)*
- “The private-market cousin, disambiguated (Part 1): ★ G72 call protection is the negotiated shield against early repayment in loans; this node is the securitized option the market prices.” *(terms: repay)*

#### `fixed-income.z3.10` — Securitization
- “The assembly line (Fabozzi Ch. 22, 26–29): originate → pool → sell to an SPV (true sale, bankruptcy-remote) → tranche the liabilities → wrap with credit enhancement (subordination, over-collateralization, excess spread) → rate (★ G276) → distribute.” *(terms: collateral)*
- “The originator gets balance-sheet relief and fees; investors get tailored risk slices.” *(terms: fees)*
- “Tranching as the core invention: the same pool supports AAA seniors and equity residuals because losses hit bottom-up while cash flows fill top-down — the waterfall.” *(terms: cash flow, waterfall)*
- “Why the machine exists and when it breaks: it converts lending capacity into market capacity (disintermediation's other face, ★ G63), and it moved underwriting risk away from originators — the incentive fault line 2008 exposed (rating-agency structured-finance process per Fabozzi Ch. 35 named; GAP: post-crisis reform detail — risk retention, rating reform — post-dates parts of the source base; flag for depth).” *(terms: lend)*

#### `fixed-income.z3.11` — Agency MBS & Prepayment
- “The pass-through (Parameswaran Ch. 8–9; Thau Ch. 9): homeowners' monthly payments (interest + scheduled principal + prepayments) flow through the pool to holders, minus servicing.” *(terms: payment)*

#### `fixed-income.z3.12` — Emerging Market Debt
- “The historical arc: "original sin" (forced dollar borrowing) → the crises of the 1980s–90s (Bradys — Fabozzi Ch. 20 — restructuring's founding technology) → the deliberate build-out of local markets (Willer's 15% CAGR story) → China as half the local universe.” *(terms: borrow)*

#### `fixed-income.z4.2` — Credit Ratings & the Rating Agencies
- “The disambiguation (Part 1 callout): ★ G77 internal ratings are a lender's private grade for portfolio monitoring (watch-list ★ G82 as its action); this node's grades are public infrastructure with market consequences.” *(terms: lend)*
- “The known pathologies, stated honestly: issuer-pays conflicts, structured-finance inflation pre-2008 (★ G279's fault line; Fabozzi Ch. 35's process view), ratings lagging markets (Willer Ch. 9: "late, but market-moving" — spreads and CDS move first, ratings confirm).” *(terms: pays)*

#### `fixed-income.z4.4` — Bond Spreads: G, Z & OAS
- “The same borrower's TLB spread and bond Z-spread inform each other but are different objects; their gap is capital-structure information (Z4.9).” *(terms: borrow)*

#### `fixed-income.z4.6` — Default, Restructuring & Recovery in Public Markets
- “The event taxonomy: missed payment (past grace), bankruptcy filing, and the distressed exchange (a haircut dressed as a tender — the majority of modern "defaults" — a definitional point that matters for reading default statistics and triggers ★ G278's committee machinery).” *(terms: payment)*
- “The waterfall in action: recoveries by seniority and security (★ G78 — back-link) — secured loans recover most, senior unsecured bonds the benchmark ~40¢ heuristic, subordinated less — the LGD (★ G61) statistics behind every spread floor (Z4.1), with the honest caveat that recoveries are cycle-dependent (they fall exactly when defaults cluster).” *(terms: waterfall)*
- “Public vs. private workout, the seam completed: ★ G81 (out-of-court restructuring) and ★ G82 (watch-list) are the private lender's quiet process; the public version plays out in prices — bonds trade to recovery estimates within days, and control shifts to whoever buys the fulcrum security.” *(terms: lend)*

#### `fixed-income.z4.7` — The Credit Default Swap
- “The mechanics at concept level (Tuckman Ch. 14; Huggins Ch. 13): protection buyer pays a running spread; on a credit event (failure to pay, bankruptcy, restructuring — determined by committee), the seller pays par minus recovery.” *(terms: pays)*
- “The CDS spread is thus a near-pure market quote on PD×LGD (★ G62×★ G61) — cleaner than a bond spread because funding and curve noise are stripped out.” *(terms: funding)*
- “What the instrument enables: shorting credit without borrowing bonds, hedging a loan book without selling relationships, expressing single-name views at size, and index trading (CDX/iTraxx) as the credit market's futures.” *(terms: borrow)*
- “The scope-boundary note, stated in the map (Part 4 repeats it): CDS is homed here because the sources treat it as inseparable from traded credit; the future Derivatives module owns general swap/option mechanics and the post-crisis clearing/margin plumbing, and will back-link G278 rather than re-home it.” *(terms: clearing)*

#### `fixed-income.z4.8` — The Credit Work: Analyzing a Corporate Bond
- “The four-part frame (Fabozzi Ch. 32): industry (cyclicality, competitive position — the sector layer, deferred per scope boundary 3 to the sector modules hanging off ER Z2.3), financials (coverage ★ G74, leverage ★ G29/debt-to-EBITDA — back-links: the ratios are homed with PC), indenture (covenants ★ G34, structural subordination, guarantees — where the bonds sit in the org chart), management/event risk (LBO risk to bondholders — the IB/PE event that transfers value from creditors to sponsors).” *(terms: transfer)*
- “The credit-vs-equity lens inversion: the equity analyst (★ G182's world) asks "how good can it get?"; the credit analyst asks "how bad can it get and am I paid for it?" — same company, asymmetric payoff, different work.” *(terms: paid)*

#### `fixed-income.z5.2` — Reference Rates: SOFR & the Post-LIBOR World
- “The manufacture (Huggins Ch. 11 — the definitive treatment in the source base): SOFR = a volume-weighted median of actual overnight repo transactions against Treasury collateral.” *(terms: collateral)*
- “Transaction-based (unmanipulable in principle), secured (collateralized), and overnight (no term credit component) — each property the exact negation of a LIBOR flaw.” *(terms: collateral)*
- “What changed analytically (Huggins's preface, operationalized): LIBOR embedded bank credit risk; SOFR doesn't — so swap spreads versus SOFR became cleanly linkable to sovereign/funding factors (the Z5.9 yardstick), while the secured–unsecured basis became its own traded object.” *(terms: funding)*

#### `fixed-income.z5.3` — Repo & Secured Financing
- “The mechanics (Tuckman Ch. 10 — the modern chapter-length treatment): cash lender takes the bond as collateral with a haircut; the borrower pays the repo rate; reverse repo is the same trade from the other side.” *(terms: pays, collateral, borrow, lend)*
- “Overnight vs. term; general collateral (any Treasury) vs. specials (a specific issue in demand repos below GC — scarcity priced as a financing subsidy, the mechanism behind on-the-run richness, Z3.1).” *(terms: collateral)*
- “Leverage manufactured: buy a bond, repo it, use the cash to buy another — the loop that turns 2% yields into levered carry (Z2.6's financing leg) and the reason haircut changes are margin calls system-wide.” *(terms: margin call)*
- “The stress file: September 2019 — quarter-end collateral supply met constrained dealer balance sheets and overnight repo printed ~10% intraday, forcing the Fed's return to open-market operations (Huggins Ch. 18's canonical case for shadow balance-sheet costs); March 2020's dash-for-cash as the sequel.” *(terms: collateral, balance sheet)*

#### `fixed-income.z5.5` — The Bond Index & the Benchmark
- “The debtor's-weight quirk and its consequences (AM Z2.8 flags it; this node owns it): more issuance → bigger index weight → passive flows fund the biggest borrowers; index duration extends when issuers term out debt (the 2010s duration creep — benchmark risk rose while yields fell, no one voted on it).” *(terms: borrow)*

#### `fixed-income.z5.6` — Active Bond Management
- “The honest base rate: core bond active management is a low-dispersion game (the index is efficient at the rates level; edge concentrates in credit and structure) — which is why AM's core/satellite logic (Fabozzi Ch. 43) puts indexed rates at the core and active credit/EM/HY in satellites, and why the fee question (★ G143's adjacent debates) bites hard in FI.” *(terms: fee)*

#### `fixed-income.z5.8` — Immunization & LDI
- “The problem it solves: a pension's liabilities are a stream of promised payments — economically a short bond position (★ G248 discounting — liabilities balloon when rates fall).” *(terms: payment)*
- “The implementation ladder: duration matching (rebalance as Z2.11's conditions drift), cash-flow matching/dedication (zeros — Z3.2 — and bullets laddered to the payment schedule; certain but expensive), and derivative overlay (swaps to extend duration without cash — Z5.4's usage case) — the modern institutional default.” *(terms: payment)*
- “The stress case that made LDI famous: the 2022 UK gilt/LDI spiral — levered duration overlays met a gilt crash, collateral calls forced gilt sales, prices fell further (★ G263's doom-loop anatomy in a pension wrapper; Z2.8's habitat-demand point inverted).” *(terms: collateral)*

#### `fixed-income.z5.9` — Relative Value & the Fitted Curve
- “The analytic process (Huggins Ch. 9's three-step, the map's chosen frame): (1) fitted curves (Ch. 8 — a smooth discount function through all of a sovereign's bonds; each bond's residual = its richness/cheapness, adjusted for benchmark status and repo specialness ★ G282); (2) factor structure (PCA — level/slope/curvature as the curve's real degrees of freedom; hedge those, trade the residual); (3) mean reversion (Ch. 2 — the statistical engine: half-lives, conditional Sharpe ratios, first-passage times — when the convergence pays, not just whether).” *(terms: pays)*
- “The trade zoo, named: on/off-the-run (Z3.1's liquidity premium harvested), butterflies (Z2.10's convexity in pair form), swap spreads and asset swaps (Huggins Ch. 12 — the bond-vs-swap axis, post-SOFR cleanly linkable to credit/funding factors — Z5.2's payoff), the bond–CDS basis (Z4.9's arbitrage), and cross-currency RV (Chs. 15–17's global yardstick: everything as a spread to USD SOFR).” *(terms: funding)*
- “Why the free lunch isn't (Huggins Ch. 1's honest frame): RV premia are payment for immediacy provision, model risk, and balance-sheet rent (Ch. 18) — LTCM as the permanent cautionary tale that convergence trades embed liquidity and leverage risk (★ G282's haircut spiral; ★ G263's 1998 file).” *(terms: payment)*

#### `fixed-income.z5.10` — Global & EM Bond Investing
- “The closing bridge: this node hands back to Macro Z5 — currencies (★ G260), the balance of payments (★ G261), sovereign risk (★ G262), and crises (★ G263) are the why under every EM bond price; HF Z2.4's global macro strategy is the who.” *(terms: payment)*

### Financials (Sector)

#### `sector-financials.z1.1` — How Banks Make Money: Intermediation & the Margin
- “The core idea, told plainly (Golin Ch. 3): a bank sits between savers who want their money safe and available, and borrowers who need funds, and gets paid the rate gap for standing in the middle.” *(terms: paid, borrow)*
- “Why that's genuinely useful work — pooling many small deposits, transforming short savings into long loans, and knowing who's creditworthy.” *(terms: deposit)*
- “What a bank is actually made of: the deposit types that fund it (checking/demand, savings, time deposits) and why cheap, sticky deposits are the sector's crown jewel — the thing that separates a great bank from an ordinary one (picked up in Z2.1).” *(terms: deposit)*
- “What pushes it around: what loans yield, what deposits cost, and the interest-rate weather set by the Fed and the yield curve (★G244, ★G257 — this sector lives and dies by rates).” *(terms: deposit)*
- “The second engine: fee income — wealth management, dealmaking, cards, moving money around (Golin's four) — and why it grew as the plain lending margin got squeezed (★G63 — the flip side of money leaving banks for private lenders).” *(terms: lend, fee)*

#### `sector-financials.z1.2` — Why Banks Run on Borrowed Money — Leverage as the Business Model
- “Why it's built-in, not a choice (Golin Ch. 9): a bank deals in cash itself, and borrowing is the business — this is fundamentally unlike a factory choosing how much debt to take on (★G29, corporate leverage as an elective decision).” *(terms: borrow)*
- “The vocabulary trap worth clearing early (Golin's "capital confusion"): "capital" means five different things in banking (total funding / owners' stake / the regulator's definition / the analyst's / the bank's internal one).” *(terms: funding, clearing)*
- “The ROE illusion, in plain terms (Admati & Hellwig): heavy borrowing makes returns on equity look spectacular in good years and turns modest losses into wipeouts in bad ones — so a bank's headline profitability never means much until you know how much leverage produced it.” *(terms: borrow)*

#### `sector-financials.z2.1` — Banks: Commercial, Universal & the Deposit Franchise
- “The one-roof question: universal banking vs. the split model — Glass-Steagall's rise and repeal as the industry's structural fault line, and why one bank's stock can contain a lender, a trading desk, and an advisor all at once (the IB module's world, seen here as a segment of the sector).” *(terms: lend)*
- “Why the deposit base is the real moat (Greenwald's lens): customers who don't switch + rules that keep new banks out = one of the most durable advantages in the whole economy — which is why deposit cost and stickiness separate banks more than loan growth does.” *(terms: deposit)*
- “What banks lend on (Golin): loans sorted by term, security, and purpose — and why a bank's loan mix (consumer vs. business vs. commercial real estate) is a big part of its identity and its risk.” *(terms: lend)*

#### `sector-financials.z2.2` — Insurance: The Business That Gets Paid Before It Pays
- “★G288 float, explained: the pile of policyholder money sitting between premium and claim; it behaves like borrowing without a lender, and the famous insight (Buffett's) is that its "cost" is just the underwriting result — so an insurer that breaks even on underwriting gets to invest a large pool for free.” *(terms: borrow, lend)*

#### `sector-financials.z2.3` — The Fee Machines: Capital Markets & Asset-Light Financials
- “The map and how each one earns: advisory and underwriting fees (★G101, ★G103), trading and prime brokerage (★G117), fees on assets under management (★G151, ★G180), and exchange/data tolls — each of which is a whole role module viewed here as one segment.” *(terms: fees)*
- “What actually moves them: fee compression as a slow tide against traditional asset managers (★G150 — Bogle's arithmetic), how much of a firm's revenue simply rides the market, deal-cycle swings for the advisory names, and the near-unbeatable network-effect moat of a dominant exchange.” *(terms: fee)*
- “Why these decouple from banks: barely any balance sheet, no NIM, no loan-loss cycle in the earnings — but a strong pull from the market cycle.” *(terms: balance sheet)*
- “Consumer finance in a paragraph: card and consumer-credit firms as hybrids — a spread business (Z1.1) with bank-like credit costs (Z3.2) but often funded outside the deposit system.” *(terms: deposit)*

#### `sector-financials.z3.1` — How a Bank's Earnings Actually Work — and Where the Risk Hides
- “The anatomy, walked through (Golin Ch. 4): net interest income, plus fee and trading income (the swingy part), minus operating costs, minus provisions, equals profit — and which of those lines are steady versus cyclical.” *(terms: fee)*
- “★G290, the line that matters most: the provision is this period's charge for loans expected to sour; the allowance is the reserve on the balance sheet it feeds; write-offs draw that reserve down.” *(terms: balance sheet)*
- “The dashboard, as a way to size up any bank: the margin (★G286), the efficiency ratio (costs vs. income — how tightly it's run), how much comes from fees, and how heavy the loan-loss charge is.” *(terms: fees)*

#### `sector-financials.z3.2` — Asset Quality: Are the Loans Actually Good?
- “The reflexive link to Z3.1: reserves should be built up ahead of the losses; when bad loans climb faster than the reserving does, the bank is quietly borrowing from its own cushion — a classic late-in-the-cycle warning sign.” *(terms: borrow, reserves)*

#### `sector-financials.z4.1` — Valuing a Financial: Why the Normal Toolkit Breaks
- “The two breakages, plainly (Damodaran Ch. 14): (1) you can't separate a bank's operations from its financing — deposits and debt are the product — so enterprise value (★G25) and the EV↔equity bridge (★G95) are undefined; (2) there's no meaningful capex or working capital, so free cash flow (★G92) can't be computed — regulatory capital plays the role reinvestment plays elsewhere.” *(terms: cash flow, deposit)*

#### `sector-financials.z4.2` — The Credit Lens: Sizing Up a Bank as a Borrower
- “What replaces them is the classic bank checklist: capital (★G287), asset quality (★G291), management, earnings (Z3.1), and liquidity/funding — captured by the old "CAMELS" shorthand.” *(terms: funding)*
- “Funding as the bank-specific art: sticky insured deposits versus flighty wholesale money — two banks with equal capital but different funding are genuinely different credit risks (this is the run exposure, Z5.2).” *(terms: funding, deposit)*
- “The capital stack a lender faces after 2008: senior vs. subordinated vs. the newer AT1/CoCo instruments built to convert to equity or get written off when a bank gets into trouble (Ramirez Ch. 6) — "bail-in" as the deliberate replacement for taxpayer "bail-out," and why a bank's junior debt is closer to equity risk than its name suggests (★G275/★G276/★G277 for the market's read; ★G278 CDS as the hedge and the signal).” *(terms: lend)*

#### `sector-financials.z5.2` — Runs, Panics & the Cycle: Why Finance Fails the Way It Does
- “★G292, mechanically: because a bank turns short-term deposits into long-term loans, no bank — even a healthy one — can survive everyone withdrawing at once; runs feed on themselves (the It's a Wonderful Life logic); and why a liquidity panic and genuine insolvency blur together in the moment.” *(terms: deposit)*
- “Deposit insurance as the circuit-breaker (FDIC, $250k): why it stops runs, and what it costs — insured depositors stop watching risk, so regulators and capital rules (Z5.1) have to watch instead; the post-2008 liquidity rules (LCR, NSFR) as the admission that capital alone doesn't stop a run.” *(terms: deposit)*
- “Too big to fail: the implicit government backstop, the cheaper funding it hands the giants, and the surcharges and resolution/bail-in regimes (Z4.2) built to defuse it — with Admati's skepticism as the honest counterweight.” *(terms: funding)*
- “The sector and the economic cycle: bank losses cluster (★G255 — the credit cycle); banks lend freely at the top and slam the brakes at the bottom, amplifying downturns (★G238) — which is why financials are both the transmitter and the casualty of most crises (★G263's crisis canon lives in Macro; this node explains the sector's role in it).” *(terms: lend)*

### Information Technology (Sector)

#### `sector-information-technology.z2.1` — Software: From Licenses to Subscriptions
- “The old model, so the new one makes sense: perpetual licenses meant lumpy, one-shot sales (win the deal, book the revenue, start over), an installed base running old versions, and a maintenance fee as the only recurring piece.” *(terms: fee)*

#### `sector-information-technology.z2.2` — Semiconductors: The $20 Billion Factory Under Everything
- “Product markets face aggressive price competition and downward margin pressure; the services attach (App Store, subscriptions, cloud, AppleCare, payments) is where software-like economics and switching costs live.” *(terms: payment)*

#### `sector-information-technology.z3.1` — Platform Economics: Network Effects & Winner-Take-Most
- “★G297, assembled (Cusumano Ch. 1/3): the pipeline firm makes a thing and sells it downstream; the platform stands between groups and gets paid for the match.” *(terms: paid)*
- “The two clean types — transaction platforms (marketplaces: app stores, ride-hailing, payments) and innovation platforms (foundations others build on: operating systems, cloud platforms, the "Falcon platform" sense in the dossier's 10-Ks) — plus the hybrids that run both.” *(terms: payment)*

#### `sector-information-technology.z4.1` — Valuing Tech: Growth, Revenue Multiples & the Rule of 40
- “The rates bend, back-linked not re-taught: ★G259 already teaches why multiples compress when rates rise; tech's twist is only that its cash flows are the market's most back-loaded, so it sits at the end of the whip — 2022 as the exhibit (growth software de-rated hardest as the risk-free rate repriced).” *(terms: cash flow)*

#### `sector-information-technology.z4.2` — Reading a Tech 10-K: SBC, RPO & the Credit Footnote
- “The analyst's discipline: SBC is a cost, paid by shareholders through dilution (★G42 — the concept's home; here is its industrial-scale exhibit) rather than through the cash-flow statement.” *(terms: paid)*
- “The credit footnote — the FI Z4.8 handshake, completed as a back-link: judging a tech company as a borrower uses the standard template FI already taught — coverage (★G74), leverage (★G29), covenants (★G34) all apply cleanly; recurring revenue actually makes the template work unusually well (predictable EBITDA is what lenders price — the reason software became modern private credit's and PE's favorite borrower, and lenders now underwrite pre-profit software on ARR itself).” *(terms: borrow, lend)*
- “That second phenomenon — ARR-based lending — has no home in the Private Credit map yet; seam flagged rather than taught out of place here.” *(terms: lend)*

### Energy (Sector)

#### `sector-energy.z2.1` — Upstream: The Treasure Hunt on a Treadmill
- “Reserves, graded by certainty.” *(terms: reserves)*
- “Proved (1P) reserves are ~reasonably certain to be produced; add probable for 2P, possible for 3P.” *(terms: reserves)*
- “These are SEC-governed estimates disclosed in supplemental oil-and-gas information — not a standalone line item that books the barrels themselves onto the balance sheet.” *(terms: balance sheet)*
- “What appears on the balance sheet are capitalized oil-and-gas property costs; the reserve estimates drive depletion, impairment, valuation, and disclosures such as the standardized measure (Z4.2).” *(terms: balance sheet)*
- “Reserves are still the closest thing the sector has to invisible inventory (★G305).” *(terms: reserves)*
- “So a producer must find or buy new reserves just to keep production flat — running to stand still.” *(terms: reserves)*
- “Under a concession/royalty regime the company owns the production and pays a royalty; under a production-sharing contract the state owns it and the company earns a share of output.” *(terms: pays)*
- “And "reserves" here means hydrocarbons in the ground — not ★G209's VC follow-on dry powder set aside for later rounds.” *(terms: reserves)*

#### `sector-energy.z2.2` — Midstream: The Toll Road & the MLP
- “A pipeline earns a fee per barrel shipped, often under take-or-pay contracts (the shipper pays for reserved capacity whether it ships or not).” *(terms: pays, fee)*
- “So midstream cash flows track throughput and contracts, not the oil price — the least commodity-exposed link in the chain, and the reason it reads like infrastructure.” *(terms: cash flow)*
- “Built for stable, high-payout, fee-based cash — midstream's natural home.” *(terms: fee)*
- “Tax efficiency comes with complexity (K-1s deter many investors; limited eligibility in many broad corporate equity indexes, even though dedicated MLP and energy-infrastructure indexes exist), so a wave of MLPs rolled up into C-corps for a broader investor base — a live structuring debate, not a settled fact.” *(terms: settle)*
- “Coverage & distributions (orbit).” *(terms: distribution)*
- “The metric that matters is distribution coverage — cash flow relative to the payout — because the vehicle's promise is the distribution; thin coverage is the midstream warning light.” *(terms: cash flow, distribution)*
- “Fee-based, contracted, asset-heavy cash flows are exactly what infrastructure debt lends against — midstream is private-credit.z2.13's live exhibit.” *(terms: cash flow, lend, fee)*

#### `sector-energy.z3.1` — How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel
- “Crude is quoted and settled in USD, so the dollar's level is an input to the oil price — the seam into macro-economics.z5.5.” *(terms: settle)*

#### `sector-energy.z3.2` — The Oil Cycle: Boom, Bust & the Machinery You Already Know
- “A high price → a capex boom → new supply that arrives years later (a deepwater project sanctioned today produces late this decade — this is ★G232's supply-lag structure, borrowed wholesale from real estate) → oversupply → price crash → capex slashed → underinvestment → eventual shortage → recovery.” *(terms: borrow)*

#### `sector-energy.z4.1` — Valuing an Energy Company: Normalize the Cycle, Value the Barrels
- “So energy leans on NAV (net asset value) — value the reserves and assets and run them to exhaustion — the direct cousin of ★G235's NAV machinery and real-estate.z5.3's asset-value approach.” *(terms: reserves)*
- “EV/boe (enterprise value per barrel of reserves) is the quick asset-value yardstick.” *(terms: reserves)*
- “EV/DACF (debt-adjusted cash flow) is the headline energy multiple — it neutralizes the leverage and DD&A-method differences that make P/E incomparable across producers — alongside RoACE (return on average capital employed), the sector's signature return metric.” *(terms: cash flow)*

#### `sector-energy.z4.2` — Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote
- “The reserves disclosure (the standardized measure & PV-10).” *(terms: reserves)*
- “SEC/FASB rules require producers to report a standardized measure of discounted future net cash flows from proved reserves — using prescribed average prices, year-end costs, legislated tax rates (so future income taxes are included), and a 10% discount rate.” *(terms: cash flow, reserves)*
- “Producers depreciate capitalized oil-and-gas costs as they produce — units-of-production DD&A depends on the depletable cost base, the applicable reserve denominator (typically proved developed reserves), and production, and it moves when costs are added, reserves are revised, properties are acquired, or impairments are taken — the accounting mirror of Z2.1's treadmill.” *(terms: reserves)*
- “The catch is the inputs: run the ratios on mid-cycle (★G310) numbers, because lenders stress a price deck — a credit that's investment-grade at $80 crude is distressed at $40.” *(terms: lend)*
- “One novel structure — reserve-based lending (RBL).” *(terms: lend)*
- “Upstream revolvers are sized to a borrowing base = the lender's PV of the borrower's proved reserves (★G305/★G311), redetermined ~semi-annually.” *(terms: borrow, lend, reserves)*
- “When prices crash the borrowing base is cut precisely when the borrower most needs liquidity — a pro-cyclical squeeze (the 2015–16/2020 redetermination crunches).” *(terms: borrow)*

#### `sector-energy.z5.1` — Oil & the State: NOCs, Petrostates & Energy Security
- “NOCs — Saudi Aramco, ADNOC, Petrobras, PetroChina, and peers — control a dominant share of global proved reserves and a substantial share of production (★G312).” *(terms: reserves)*

#### `sector-energy.z5.2` — The Energy Transition: The Sector Prices Its Own Sunset
- “Capitalized oil-and-gas property costs sit on the balance sheet, and proved reserves are disclosed as the depleting resource base (Z2.1/★G305) — but if demand falls or policy tightens, some of those barrels may become unburnable or uneconomic, never produced.” *(terms: balance sheet, reserves)*

### Consumer Discretionary (Sector)

#### `sector-consumer-discretionary.z1.1` — What Consumer Discretionary Sells: The Want, Not the Need
- “The four industry groups, walked as four business models: Distribution & Retail (move other people's goods — thin margins, huge volumes, Z2.1) · Consumer Durables & Apparel (make and brand your own goods — the margin lives in the label, Z2.2) · Consumer Services (sell an experience, often through franchisees — restaurants, hotels, leisure, Z2.3) · Automobiles & Components (the sector's heavy industry, Z2.4).” *(terms: distribution)*

#### `sector-consumer-discretionary.z2.1` — Retail & E-commerce: The Everything Store's Economics
- “★G315 homes only the specifically defined retail flywheel taught here; the sponsor, banking-franchise, lending-origination, capital-allocation, and VC-reputation uses remain separate generic applications and are not retrofitted to this global.” *(terms: lend)*
- “First-party retail buys inventory and resells it (fat revenue, thin margin, inventory risk); the third-party marketplace lets others sell on your pages while you earn seller-services fees whose structure varies by category and service (thin revenue recognition relative to GMV, attractive economics when inventory risk sits with the seller).” *(terms: fees)*

#### `sector-consumer-discretionary.z2.2` — Brands, Apparel & Durables: Selling the Label, Not Just the Thing
- “NIKE Direct $18.8B (~42% of brand revenue) vs wholesale $25.9B — and the year shows the model's risk: Direct fell 13% (digital −20%), gross margin compressed 190 bps on discounts, channel mix, and obsolescence reserves.” *(terms: reserves)*
- “Channel mix is a lever, not a free lunch; the DTC pivot is a strategy debate, not a settled law.” *(terms: settle)*

#### `sector-consumer-discretionary.z2.3` — Restaurants & Hotels: The Franchise Machine
- “Company-operated units book full revenue and full costs; franchised/licensed units book only the royalty and fees — lower revenue, higher margin, substantially less capital than company-operated units.” *(terms: fees)*
- “Franchising converts a restaurant or hotel company toward recurring, capital-light royalty and fee streams — still exposed to franchisee sales, closures, contract terms, and brand health.” *(terms: fee)*
- “Marriott (2025): the full asset-light endgame — franchise fees $3.3B + base $1.3B + incentive $0.8B = gross fees $5.4B, against a $26.2B top line of which $19.2B is cost-reimbursement pass-through (huge revenue, thin economics — the optics trap Z4.2 deepens).” *(terms: fees)*
- “The fee-machine kinship.” *(terms: fee)*
- “Asset-light fee streams on other people's assets is a pattern the corpus already teaches in finance form — `sector-financials.z2.3`'s fee machines — pointed at, not re-derived.” *(terms: fee)*
- “This franchise — the licensed store, and Z2.4's franchised dealer — is not ★G196's research franchise (an analyst's reputation asset), nor the deposit franchise in `sector-financials.z2.1`'s title (a bank's sticky funding base).” *(terms: funding, deposit)*

#### `sector-consumer-discretionary.z2.4` — Automobiles: The Hardest Business in the Sector
- “Distribution is a legal battlefield (orbit, episodic in-source).” *(terms: distribution)*

#### `sector-consumer-discretionary.z3.2` — Margin & Inventory: The Retail P&L's Two Pressure Points
- “Nike FY2025: gross margin 42.7%, down 190 bps — the filing's own causes: discounts, channel mix, obsolescence reserves.” *(terms: reserves)*
- “Turns (how fast stock converts to sales), markdowns (the price you pay to move a buying mistake), obsolescence reserves (fashion ages; Nike holds $7.5B of inventory against exactly that clock), shrink.” *(terms: reserves)*
- “Inventory as collateral (the credit hook).” *(terms: collateral)*
- “Retail's asset-based lending borrows against the inventory itself — ★G76's borrowing base with merchandise in the box; deepened with the credit reading in Z4.2.” *(terms: borrow, lend)*

#### `sector-consumer-discretionary.z3.3` — The Polarized Consumer: Trading Up, Trading Down & the Dying Middle
- “The trade-down is not weakness; it's the funding mechanism of the trade-up.” *(terms: funding)*

#### `sector-consumer-discretionary.z4.1` — Valuing a Consumer Company: The Growth Algorithm & the Cyclical Trap
- “Valuing the fee stream and the brand.” *(terms: fee)*
- “Franchise royalties (Z2.3) are recurring, capital-light fee streams that often command richer multiples than owned-unit earnings — still exposed to franchisee sales, closures, contract terms, and brand health — and for brand companies, enterprise value (★G25) is substantially ★G321.” *(terms: fee)*
- “Internally generated brand erosion normally shows up through weaker demand, pricing, margins, and cash flows; acquired brands, goodwill, and identifiable intangibles may require impairment testing under the applicable accounting rules — not every brand stumble auto-impairs on the books.” *(terms: cash flow)*

#### `sector-consumer-discretionary.z4.2` — Reading the Books: Leases, Franchises & the Credit Footnote
- “Marriott's $26.2B revenue contains $19.2B of cost reimbursements (pass-through with near-zero economics); the business is the $5.4B gross-fee stack (franchise + base + incentive), netted for contract amortization.” *(terms: fee)*
- “The analyst re-cuts the statements to the fee stream Z4.1 values — recurring capital-light royalties still exposed to franchisee sales, closures, contract terms, and brand health.” *(terms: fee)*
- “Obsolescence reserves (Nike's clock on $7.5B of fashion), markdown timing as an earnings lever, and each filer's self-defined comp base (Z3.1) — the footnotes where retail managements exercise discretion.” *(terms: reserves)*
- “(2) The sector's own structures, named not built: whole-business securitization — franchise royalty streams as bond collateral, the restaurant-brand specialty (one line) — and retail ABL on the inventory borrowing base (★G76, from Z3.2).” *(terms: collateral, borrow)*
- “Consumer ABS (card/auto receivables — FI's world) and the consumer LBO (PE's classic sector: brand + cash flow + leverage — PE's LBO nodes are currently generic).” *(terms: cash flow)*

#### `sector-consumer-discretionary.z5.1` — The Consumer Cycle: The Economy's Mood Ring
- “Much discretionary spending is borrowed — cards, auto loans, point-of-sale credit — so the credit cycle (★G255) gears the consumer cycle: easy credit pulls demand forward, tightening snaps it back.” *(terms: borrow)*
- “The mirror image sits in sector-financials.z3.2: their consumer loan losses are this sector's demand read from the lender's chair — one cycle, two dashboards.” *(terms: lend)*

DERIVED: 113 formula sentences and 689 mechanism sentences across 629 nodes.

**MISSING:** no node states the assumptions behind its formulas as a separate field, and no derivation, worked numerical example or variable-sensitivity exercise is stored in the graph (pilot lessons hold a few examples; see `40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md`).
