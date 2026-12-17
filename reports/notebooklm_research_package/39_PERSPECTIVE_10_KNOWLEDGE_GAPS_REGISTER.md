# 39 — Perspective 10: Knowledge Gaps Register

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

Everything the repository records as missing, everything visible as absent from its structure, and heuristic signals of thin coverage. Use it to decide where research should look first.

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

## 1. Structural absences — DERIVED

- Typed causal / prerequisite / mathematical / transmission edges: **none** (edge kinds: disambiguates, home_of, references).
- Structured `source_refs`: 0/629 nodes.
- `real_world_layer`: 173/629 nodes.
- Recorded gaps: 107/629 nodes (138 gap records).
- Connections with no attributable author note: 162 of 4175.
- Lessons exist for 1 of 15 modules; `content/activities/` is empty.

## 2. Weakly connected nodes and concepts — DERIVED (`graph/orphan_low_reference.json`)

- Orphan nodes: 0
- Low-reference nodes: `real-estate.z5.6` The Real Estate Career & Where Real Estate Is Heading; `private-equity.z2.17` Growth Equity Targets; `venture-capital.z5.6` The Venture Career & Where VC Is Heading
- Globals referenced fewer than twice: `G128` Long/short equity; `G272` The money market (bills, CP, CDs) (Z3.5); `G288` Insurance float (Z2.2); `G289` The combined ratio (Z2.2); `G292` The bank run & deposit insurance (Z5.2); `G300` ARR (annual recurring revenue) (Z3.2); `G302` The Rule of 40 (Z4.1); `G303` Stock-based compensation (SBC) (Z4.2); `G304` The petroleum value chain (upstream · midstream · downstream) (Z1.1); `G306` The master limited partnership (MLP) (Z2.2); `G307` The crack spread (the refining margin) (Z2.3); `G308` The oil price: benchmarks & how crude is priced (Z3.1); `G309` OPEC, spare capacity & the swing producer (Z3.3); `G311` Reserve-based valuation & the reserves disclosures (Z4.2); `G312` The national oil company (NOC) & resource nationalism (Z5.1); `G313` The energy transition & stranded assets (Z5.2); `G316` Direct-to-consumer (DTC) & channel mix (Z2.2); `G318` Comparable store sales ("comps") (Z3.1); `G319` Retail inventory & the cash cycle (Z3.2); `G322` Omnichannel & the post-digital store (Z5.2)

## 3. Recorded gaps on nodes — DOCUMENTED

| Gap kind | Records |
|---|---|
| source | 86 |
| recency | 52 |

### Private Equity

- `Z2.26` Distressed Private Equity — `source`: restructuring depth
- `Z2.27` Real Assets PE — `source`: real-estate & infrastructure texts
- `Z3.10` DCF & Cost of Capital — `source`: full modeling mechanics
- `Z3.14` Buyout Funding Instruments / The Debt Stack — `source`: private-credit depth (partly covered by Ippolito Ch. 2 & 11
- `Z3.15` Investment Structures & SPVs — `source`: tax structuring
- `Z3.18` Buyout Debt Documentation & Covenants — `source`: private-credit & restructuring depth
- `Z4.10` Responsible Investment & ESG — `recency`: post-2017 ESG/impact frameworks (recency
- `Z5.19` PE Secondaries — `recency`: post-2017 continuation-fund boom (recency
- `Z5.22` The Evolution & Future of PE — `source`: post-2017 developments (NAV lending, evergreen/semi-liquid vehicles, private-wealth channel

### Hedge Funds

- `Z2.10` Factors, Signals & the Quant Research Process — `source`: post-2015 alt-data and machine-learning methods are barely covered by the 2020 source
- `Z2.10` Factors, Signals & the Quant Research Process — `recency`: alternative data & ML (recency
- `Z3.6` Systematic Portfolio Construction & Execution — `source`: full execution / market-microstructure mechanics
- `Z5.6` Where Hedge Funds Are Heading — `source`: post-2020 ML/AI in investing
- `Z5.6` Where Hedge Funds Are Heading — `recency`: post-2020 AI/ML, platform-era data, and private-market convergence (recency

### Asset Management

- `Z1.1` What Is Asset Management? — `recency`: a current source for the modern scale, the Big Three, and the passive tipping point (recency
- `Z1.5` Fund & Firm Structures — `source`: fund operations, transfer agency, and the 40-Act/UCITS regulatory detail
- `Z1.7` Fiduciary Duty & the Prudent Investor — `source`: jurisdiction-specific fiduciary law (ERISA, UPMIFA, the global patchwork
- `Z2.2` The Index Fund — `recency`: a dedicated indexing source (Bogle) and a current source for passive's market share and systemic effects (recency
- `Z2.3` The ETF & Creation/Redemption — `source`: ETF market microstructure, the AP/market-maker ecosystem, and bond-ETF liquidity mechanics
- `Z2.8` Active Fixed Income — `source`: fixed-income portfolio mechanics (duration/convexity math, curve positioning) and a dedicated bond-management source
- `Z2.10` Multi-Asset & Asset Allocation Strategies — `recency`: target-date glide-path design and risk-parity mechanics (recency/depth
- `Z2.11` The Endowment Model — `recency`: post-2009 evolution of the endowment model (its crowding, its critics, the "Yale model" backlash) — recency
- `Z3.1` Setting the Mandate & the Benchmark — `source`: IPS construction and liability-driven investing (LDI) detail
- `Z3.5` Implementation & Trading — `source`: market-microstructure and transaction-cost-analysis (TCA) mechanics — shared with HF Z3.6
- `Z4.4` Stewardship: Proxy Voting & ESG — `recency`: post-2017 ESG/stewardship standardization (SFDR, ISSB, the stewardship codes) and the ESG backlash — recency; shared live gap with PE Z4.10
- `Z5.1` The Asset Manager as a Business — `recency`: a current source for industry consolidation, the Big Three's scale, and asset-manager M&A (recency
- `Z5.3` Distribution & the Client Relationship — `source`: distribution economics, retirement-plan (DC/401k) mechanics, and the consultant/gatekeeper ecosystem
- `Z5.6` Where Asset Management Is Heading — `source`: the dominant theme of the whole module — passive's tipping point, fee-to-zero, the Big Three's stewardship power, direct indexing, evergreen retail vehicles, and AI in asset management are all

### Wealth Management

- `Z1.1` What Is Wealth Management? — `source`: a current source for industry size, the advice-channel landscape, and the mass-affluent/HNW/UHNW segmentation
- `Z1.3` Financial Planning: The Whole-Life Lens — `source`: a CFP-curriculum or financial-planning-process text — Monroe and Berns cover pieces, but not the integrated professional planning standard
- `Z1.4` Client Segments & Channels — `source`: current segmentation data and the advice-channel competitive landscape
- `Z1.5` Human Capital & the Individual's Balance Sheet — `source`: human-capital modeling depth (volatility, correlation, labor flexibility) — Berns flags this as a simplification
- `Z1.7` Tax-Advantaged Accounts: The Wrappers — `source`: a current tax-code/account-rules reference — limits and rules change yearly and are jurisdiction-specific (US-centric here
- `Z1.9` Fiduciary vs. Suitability — `recency`: jurisdiction- and regulation-specific advice law (Reg BI, the DOL fiduciary saga, the global patchwork) — recency
- `Z2.4` Retirement Decumulation — `source`: the safe-withdrawal-rate and sequence-risk academic spine (Bengen, the Trinity study, Milevsky, dynamic-spending research) is absent — Monroe is popular-level; build on best knowledge and flag
- `Z2.5` Estate Planning & the Trust — `source`: a trusts-and-estates professional/legal source — Monroe is a how-to trade book; estate law is jurisdiction-specific and changes (exemption amounts, GST rules
- `Z2.6` Generational Wealth Transfer & Philanthropy — `source`: a transfer-tax/estate-planning professional source and current exemption/GST figures — jurisdiction-specific and frequently changing
- `Z2.7` Private Banking — `source`: a dedicated private-banking source — Monroe touches it only lightly
- `Z2.8` The Family Office — `source`: a dedicated family-office/UHNW source — Monroe's treatment is brief and popular
- `Z2.9` The Robo-Advisor & Digital Advice — `source`: a current fintech/digital-advice source — the brief predicted this; Berns mentions robo-advisors only in passing and the field has moved fast
- `Z2.10` Direct Indexing — `source`: a current source for direct indexing and personalized-portfolio technology — the brief predicted this; direct indexing appears in none of the Drive sources
- `Z3.1` Discovery & the Financial Plan — `source`: a financial-planning-process (CFP-curriculum) source for the integrated discovery-to-monitoring loop
- `Z4.2` Decumulation as a Managing Discipline — `source`: the dynamic-withdrawal and sequence-risk research (guardrails, rising glide paths, Milevsky on longevity) — absent from the Drive sources; built on best knowledge and flagged
- `Z4.3` Ongoing Tax Management — `recency`: a current tax-code reference — rates, brackets, and rules are jurisdiction-specific and change yearly (US-centric, recency
- `Z4.4` Life Events & Estate Maintenance — `recency`: a trusts-and-estates professional source and current exemption/rule figures (recency, jurisdiction-specific
- `Z5.1` The Wealth Manager as a Business — `recency`: current industry-structure and RIA-consolidation data (recency
- `Z5.2` What Is Advice Worth? The Fee & Value Debate — `source`: — not in Drive
- `Z5.3` Distribution & Reaching Households — `recency`: distribution economics, the DC/401(k) system, custodial-platform and model-portfolio mechanics, and the alternatives-feeder ecosystem (recency
- `Z5.4` The HNW & Family-Office Allocator's Seat — `source`: a dedicated UHNW/family-office investment source
- `Z5.5` Where Wealth Management Is Heading — `source`: the dominant theme of the whole zone — robo/digital advice, direct indexing, evergreen-alternatives-in-wealth, AI in advice, and the wealth-transfer demographics are all

### Equity Research

- `Z1.7` How Research Is Paid For — `recency`: flag
- `Z1.7` How Research Is Paid For — `recency`: Part 9 #1 — post-MiFID-II research economics (budgets, headcount, survival); no source after 2018 unbundling (needed source: current post-MiFID-II research industry source)
- `Z1.9` The Regulatory & Conflict Frame — `recency`: flag
- `Z1.9` The Regulatory & Conflict Frame — `source`: Part 9 #3 — securities-regulation frame (Reg AC, Reg FD, MiFID II conflicts); no dedicated securities-law source (needed source: securities-law / regulation source)
- `Z2.6` Branch — Independent & Alternative Research — `recency`: flag
- `Z2.6` Branch — Independent & Alternative Research — `recency`: Part 9 #2 — AI/alt-data as disruption of the research product
- `Z5.2` How Research Makes Money — `recency`: flag — the module's largest
- `Z5.2` How Research Makes Money — `recency`: Part 9 #1 — modern sell-side research business model after unbundling
- `Z5.4` The Research/Banking Conflict & the Global Research Settlement — `recency`: flag
- `Z5.4` The Research/Banking Conflict & the Global Research Settlement — `source`: Part 9 #3 — securities-regulation frame for research independence
- `Z5.5` Regulation AC, Reg FD & Compliance — `recency`: flag
- `Z5.5` Regulation AC, Reg FD & Compliance — `source`: Part 9 #3 — securities-regulation frame (rules at learner level, not legal practice)
- `Z5.7` Where Equity Research Is Heading — `recency`: flag — flagged throughout
- `Z5.7` Where Equity Research Is Heading — `recency`: Part 9 #1 — current quantitative state of the research business (budgets, pricing, consolidation)
- `Z5.7` Where Equity Research Is Heading — `recency`: Part 9 #2 — AI and alternative data reshaping the research product

### Venture Capital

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

### Real Estate

- `Z2.2` Branch: The Traditional Sectors — `source`: flag: this is post-source — see Part 9
- `Z2.2` Branch: The Traditional Sectors — `source`: flag:
- `Z2.2` Branch: The Traditional Sectors — `recency`: Part 9 #2 — office-sector distress and work-from-home structural shift
- `Z2.3` Branch: Alternative & Specialty Sectors — `source`: flag: the AI demand wave is post-source); long-term leases to hyperscale tenants (Amazon, Google, Microsoft) and colocation tenants; technically complex, capital-intensive, and increasingly institutional
- `Z2.3` Branch: Alternative & Specialty Sectors — `source`: flags:
- `Z2.3` Branch: Alternative & Specialty Sectors — `recency`: Part 9 #3 — data-center and AI demand wave (scale, power constraints, hyperscale leases)
- `Z3.8` The Commercial Mortgage & CMBS — `source`: flag:
- `Z3.8` The Commercial Mortgage & CMBS — `recency`: Part 9 #6 — post-2022 CMBS dislocation (spreads, special servicer volumes, office-backed tranche distress)
- `Z3.10` The Real Estate Tax Shield — `source`: flag: tax legislation governing opportunity zones changes with Congress
- `Z3.10` The Real Estate Tax Shield — `source`: flag:
- `Z3.10` The Real Estate Tax Shield — `recency`: Part 9 #5 — climate-risk repricing (insurance, decarbonization capex, ESG mandates)
- `Z4.6` Capital Events: Refinancing & Recapitalization — `source`: flag:
- `Z4.6` Capital Events: Refinancing & Recapitalization — `source`: flag:
- `Z4.6` Capital Events: Refinancing & Recapitalization — `recency`: Part 9 #1 — post-2022 interest-rate shock, cap-rate expansion, refinancing wall, distressed opportunities
- `Z4.7` Managing Through the Cycle: Risk, Leverage & Distress — `source`: flag:
- `Z4.7` Managing Through the Cycle: Risk, Leverage & Distress — `recency`: Part 9 #1 — CRE value reset and distress cycle detail post-2022
- `Z5.6` The Real Estate Career & Where Real Estate Is Heading — `source`: flag: post-source
- `Z5.6` The Real Estate Career & Where Real Estate Is Heading — `source`: flag: post-source
- `Z5.6` The Real Estate Career & Where Real Estate Is Heading — `source`: flag: post-source
- `Z5.6` The Real Estate Career & Where Real Estate Is Heading — `source`: flag: post-source
- `Z5.6` The Real Estate Career & Where Real Estate Is Heading — `source`: flag (the module's largest):
- `Z5.6` The Real Estate Career & Where Real Estate Is Heading — `recency`: Part 9 #2 — office distress; #3 — data-center/AI demand; #4 — proptech/AI in operations; #5 — climate-risk repricing

### Macro & Economics

- `Z3.1` Inflation & Deflation — `source`: for the very latest data
- `Z3.8` Disinflation, the Sacrifice Ratio & the Volcker Episode — `source`: for the latest data
- `Z4.2` The Debt Cycle (Short-Term, Long-Term & the Big Debt Cycle) — `source`: Dalio's canonical
- `Z4.7` The Discount-Rate Channel & the Equity Risk Premium (the CAPM Bridge) — `source`: for latest levels

### Fixed Income

- `Z1.4` The Scale of the Market — `source`: outstanding-size figures are level-data that date quickly — sources run to ~2022; refresh at authoring depth
- `Z1.7` The Secondary Market: OTC Dealer Trading — `source`: Thau (2011) and Fabozzi (7th ed.) predate this; Tuckman covers the modern structure partially. Flag for refresh at depth
- `Z2.2` Bond Pricing & the Price–Yield Inversion — `source`: ` post-dates Thau/Fabozzi; Tuckman's framework covers it, the episode itself needs current-data authoring
- `Z2.4` Accrued Interest, Day Counts & the Dirty Price — `source`: ` full per-market convention tables are reference material for the depth layer, not the map
- `Z2.8` Term-Structure Theories: Why the Curve Has Its Shape — `recency`: ` post-2022 term-premium estimates and the QT-era curve are recency-flagged; frameworks stable, levels stale
- `Z2.11` Hedging & Immunization Logic — `source`: ` key-rate, regression, and PCA hedging are placed by name; full treatment belongs to depth authoring against Tuckman Ch. 5–6
- `Z3.3` TIPS & Inflation-Linked Bonds — `source`: ` the episode post-dates the sources' data; framework covered by Tuckman/Willer, levels need current authoring
- `Z3.4` Agencies & the GSEs — `source`: ` post-dates all sources; flag for current authoring
- `Z3.7` Corporate Bonds — `source`: ` deliberate, per scope boundary 3
- `Z3.9` Callable, Putable & Convertible: Embedded Options — `source`: ` deliberate; the convertible node is that module's natural attachment point back into FI
- `Z3.10` Securitization — `source`: ` post-crisis reform detail — risk retention, rating reform — post-dates parts of the source base; flag for depth
- `Z4.5` What Moves Spreads (the Spread Cycle) — `source`: ` the 2020 COVID spread event and the Fed's corporate-credit facilities post-date most sources' data — framework covered, episode needs current authoring
- `Z4.7` The Credit Default Swap — `source`: ` ISDA determinations detail and the cleared-CDS market structure are deferred to that module
- `Z4.8` The Credit Work: Analyzing a Corporate Bond — `source`: ` the modeling layer is an authoring-depth item, with the Derivatives module's math as a prerequisite
- `Z5.1` The Dealer Desk, Liquidity & the Bid–Ask — `source`: ` current market-structure data (ETF-driven liquidity, all-to-all share) post-dates the source base — flagged for depth authoring
- `Z5.1` The Dealer Desk, Liquidity & the Bid–Ask — `source`: ` episode post-dates sources, framework doesn't
- `Z5.4` Rates Derivatives at the Desk: Futures & Swaps (Usage Level) — `source`: ` (structural, deliberate): the entire mechanics layer is a designed gap with a named future home — the map's cleanest example of the seam-flagging-over-retrofitting principle
- `Z5.7` Bond Funds, ETFs & the Individual Investor — `recency`: ` (recency): the bond-ETF ecosystem's scale and the 2020/2022 episodes post-date Thau (2011) and Fabozzi's edition — the frameworks hold; the market-structure facts need current-data authoring
- `Z5.8` Immunization & LDI — `source`: ` post-dates all sources; framework fully covered by this zone's machinery, episode needs current authoring
- `Z5.9` Relative Value & the Fitted Curve — `source`: ` both flagged, both deliberate
- `Z5.10` Global & EM Bond Investing — `source`: ` Willer's data runs to ~2019 — the 2020 EM crisis, the 2021–23 EM hiking cycle (EM hiked

### Financials (Sector)

- `Z2.2` Insurance: The Business That Gets Paid Before It Pays — `source`: insurance-source-depth — thin insurance coverage dossier-wide; drafted from standard material + Ramirez Ch. 11. Revisit on insurance-text acquisition.
- `Z3.2` Asset Quality: Are the Loans Actually Good? — `source`: golin-ch7-not-extracted — Golin's dedicated asset-quality chapter (Ch. 7) isn't in the licensed extracts; built from Ch. 4's provisioning material plus standard classification conventions. Verify if Ch. 7 exported.

### Information Technology (Sector)

- `Z2.2` Semiconductors: The $20 Billion Factory Under Everything — `source`: software-paradox-absent — Apple's FY2025 10-K now grounds devices/OEM economics (Products vs. Services mix, margin split, ecosystem attach). *The Software Paradox* was configured but never supplied; revisit if a dedicated software-economics text is acquired. Severity: low. (needed source: The Software Paradox (or equivalent software-economics text))
- `Z5.2` The AI Buildout: The Sector's Own Supercycle — `recency`: ai-cycle-recency — Tier B, fast-moving subject: grounded in Cusumano Ch. 7's direction, Chip War's later chapters, and the four FY2025 10-Ks' AI disclosures, but the cycle's current state moves quarterly and any supercycle-vs-overbuild verdict is deliberately not taught. Mirrors the standing recency flags on the corpus's other AI nodes (ER z2.6/z5.7, VC z2.8, RE z2.3). Revisit each authoring-depth pass. Severity: medium.

### Energy (Sector)

- `Z3.1` How the Oil Price Gets Made: Benchmarks, the Cost Curve & the Marginal Barrel — `source`: oil101-extraction-poor — Oil 101, the market-plumbing primer, came in with broken OCR; the benchmark/curve/trading-plumbing detail is drawn from Mu Ch. 7 and The World for Sale and is sound, but citation depth on the physical-trading mechanics is lighter than Tier A intends. Severity: low-medium. (needed source: Oil 101)
- `Z4.2` Reading the Oil Patch's Books: Reserves Disclosures, DD&A & the Credit Footnote — `source`: reserves-valuation-source-absent — Antill & Arnott's Valuing Oil and Gas Companies (the reserves-accounting/valuation handbook) was never supplied; PV-10 mechanics, successful-efforts-vs-full-cost nuance, and RBL detail are drafted from the COP/XOM 10-K disclosures, Mu, Osmundsen, the OIES monograph, and architect knowledge. Severity: medium. (needed source: Valuing Oil and Gas Companies)
- `Z5.2` The Energy Transition: The Sector Prices Its Own Sunset — `recency`: transition-recency — the pace and the peak-demand date are genuinely contested and post-cutoff-sensitive; the mechanism is grounded (Yergin Ch. 41–45, Smil), but the verdict is deliberately untaught. Severity: medium.

### Consumer Discretionary (Sector)

- `Z2.3` Restaurants & Hotels: The Franchise Machine — `source`: OTA gross bookings/take rates thin; Starbucks system-wide-sales/restaurant KPI depth thin. (needed source: Booking Holdings filing and/or stronger restaurant-franchise disclosure)
- `Z2.4` Automobiles: The Hardest Business in the Sector — `source`: ICE OEM, scaled dealer, captive finance, post-2019 thin. (needed source: GM or Ford 10-K plus current industry/OEM material)
- `Z3.3` The Polarized Consumer: Trading Up, Trading Down & the Dying Middle — `recency`: Trading Up mechanisms retained, quantitative evidence primarily 2003-08. (needed source: contemporary premiumization/trade-down/polarization evidence)
- `Z5.2` The Future of the Store: E-commerce, Omnichannel & the Apex Predators — `recency`: durable omnichannel mechanisms vs contested pandemic forecasts. (needed source: current post-pandemic retail channel/store evidence)

## 4. The eight-dimension signal — INFERRED

Share of nodes whose text carries each dimension's vocabulary. Low values mark where to look first; high values do not establish quality.

| Module | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Private Equity | 105 | 27% | 18% | 31% | 69% | 70% | 10% | 20% | 17% |
| Private Credit | 78 | 50% | 62% | 49% | 65% | 96% | 14% | 24% | 29% |
| Investment Banking | 53 | 57% | 68% | 45% | 75% | 98% | 17% | 38% | 53% |
| Hedge Funds | 40 | 58% | 48% | 25% | 82% | 100% | 50% | 55% | 58% |
| Asset Management | 38 | 66% | 79% | 37% | 89% | 100% | 50% | 26% | 71% |
| Wealth Management | 35 | 60% | 94% | 77% | 80% | 100% | 51% | 54% | 46% |
| Equity Research | 43 | 81% | 72% | 49% | 84% | 100% | 77% | 58% | 100% |
| Venture Capital | 43 | 40% | 65% | 37% | 86% | 100% | 14% | 51% | 51% |
| Real Estate | 43 | 33% | 79% | 63% | 98% | 98% | 28% | 74% | 53% |
| Macro & Economics | 51 | 92% | 43% | 63% | 86% | 98% | 96% | 92% | 25% |
| Fixed Income | 51 | 67% | 73% | 84% | 98% | 100% | 88% | 63% | 31% |
| Financials (Sector) | 11 | 91% | 73% | 82% | 82% | 73% | 100% | 73% | 82% |
| Information Technology (Sector) | 11 | 91% | 36% | 55% | 73% | 64% | 100% | 82% | 64% |
| Energy (Sector) | 13 | 77% | 54% | 62% | 100% | 100% | 100% | 85% | 77% |
| Consumer Discretionary (Sector) | 14 | 36% | 50% | 57% | 86% | 100% | 100% | 57% | 71% |
| **All modules** | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

**Eight-dimension vocabularies** (a node has a signal for a dimension when its text contains any listed word as a word-prefix; a trailing `$` marks a whole word):

- **1 Purpose:** `why`, `exists`, `purpose`, `the problem`, `solves`, `the point of`, `in order to`, `the reason`, `need for`, `economic function`, `role of`, `what it is for`, `without it`
- **2 Architecture:** `participant`, `player`, `investor`, `issuer`, `dealer`, `lender`, `borrower`, `sponsor`, `limited partner`, `general partner`, `regulator`, `counterpart`, `intermediar`, `incentive`, `stakeholder`, `client`, `institution`
- **3 Mechanics:** `cash flow`, `pays`, `paid`, `payment`, `collateral`, `balance sheet`, `waterfall`, `settle`, `transfer`, `borrow`, `repay`, `issuance`, `funding`, `flows`, `mechanic`, `custody`, `clearing`, `step by step`
- **4 Pricing & valuation:** `price`, `pricing`, `valuation`, `value`, `yield`, `spread`, `discount`, `multiple`, `return`, `cost of`, `premium`, `irr$`, `npv`, `dcf`, `cap rate`
- **5 Relationships:** structural — the node has at least one connection whose author note includes an explanatory parenthetical (the *why* of the link).
- **6 Observation:** the node's `real_world_layer` field is populated, or: `10-k`, `filing`, `data`, `indicator`, `disclos`, `fred$`, `bloomberg`, `published`, `observable`, `survey`, `statistic`, `report`, `quoted`, `headline`
- **7 Transmission:** `when`, `rises`, `rising`, `falls`, `falling`, `widen`, `tighten`, `shock`, `transmi`, `pass-through`, `pass through`, `feeds`, `spill`, `contagion`, `second-order`, `knock-on`, `ripple`, `sensitiv`, `reprice`, `→`
- **8 Investigation:** `diligence`, `analy`, `question`, `evidence`, `test`, `red flag`, `thesis`, `falsif`, `invalidat`, `assumption`, `scenario`, `stress`, `investigat`, `research`, `what to look`

**Connection-rationale types** (assigned when the author's note for a link contains any listed word):

- **causal:** `drive`, `driven`, `cause`, `because`, `raises`, `lowers`, `pushes`, `lifts`, `feeds`, `transmi`, `effect`, `impact`, `sensitiv`, `reprice`, `moves`, `determines`, `sets the`, `shock`, `lever`, `pass-through`, `cycle`
- **mechanism:** `mechanism`, `mechanics`, `how it works`, `cash flow`, `waterfall`, `pays`, `payment`, `collateral`, `balance sheet`, `settle`, `funding`, `financing`, `flows`, `plumbing`, `structure`
- **mathematical:** `formula`, `math`, `equation`, `compounding`, `discount`, `duration`, `convexity`, `dv01`, `irr$`, `npv`, `ratio`, `regression`, `beta`, `variance`, `approximation`, `=`, `×`, `÷`
- **prerequisite / foundation:** `prerequisite`, `builds on`, `requires`, `assumes`, `foundation`, `the home`, `back-link`, `specializ`, `primitive`, `underlies`, `under all`, `built on`
- **contrast / boundary:** `vs.`, `versus`, `contrast`, `confus`, `distinct`, `sibling`, `seam$`, `seams$`, `boundary`, `not the same`, `disambig`, `mirror`
- **application:** `applied`, `application`, `in practice`, `desk`, `underwrit`, `analyst`, `real-world`, `used by`, `workflow`, `case`

**Sentence candidates:** causal/transmission = a strong causal marker (`drive`, `drives`, `driving`, `drove`, `cause`, `causes`, `causing`, `caused`, `transmi`, `amplif`, `leads to`, `lead to`, `led to`, `results in`, `because`, `therefore`, `as a result`, `→`, `forcing`, `forces`, `feeds through`, `feeds into`, `which means`, `knock-on`, `spill`), or a directional verb (`rise`, `rises`, `rising`, `rose`, `fall`, `falls`, `falling`, `fell`, `widen`, `tighten`, `increas`, `decreas`, `push`, `lift`, `cut`, `hike`, `squeez`, `reprice`, `repricing`, `collaps`, `surg`, `declin`, `expand`, `contraction`, `contracts$`, `erod`, `boost`, `jump`, `drop`) plus a second directional verb or a connector (`so`, `when`, `if`, `until`, `so that`, `then`); hyphen compounds such as "fee-driven" are ignored; mechanism = any of `cash flow`, `pays`, `paid`, `payment`, `collateral`, `balance sheet`, `waterfall`, `settle`, `transfer`, `borrow`, `lend`, `repay`, `funding`, `margin call`, `custody`, `clearing`, `deposit`, `reserves`, `redemption`, `capital call`, `distribution`, `fee$`, `fees$`; formula = contains `=`, `≈`, `÷`, `√`, `×`, `^`; quantitative concept = any of `duration`, `convexity`, `dv01`, `irr$`, `npv`, `moic`, `discount factor`, `present value`, `ratio`, `multiple`, `regression`, `standard deviation`, `variance`, `beta`, `sharpe`, `compounding`, `annualiz`, `correlation`, `probability`, `expected value`, `volatility`, `yield to maturity`.

## 5. Ambition domains against the graph — INTERPRETATION mapping, INFERRED matches

Each subject from the project's ambition (00 §4), whether a module is dedicated to it, and how many node titles/definitions and concept names use its vocabulary. A dedicated module is a judgment written for this export; matches are keyword hits, not proof of coverage.

| Ambition domain | Dedicated module | Nodes matching | Concepts matching | Reading |
|---|---|---|---|---|
| Individual / household financial decisions | Wealth Management | 24 | 2 | dedicated module |
| Corporate financial decisions & corporate finance | — | 14 | 1 | covered inside other modules |
| Financial accounting | — | 13 | 1 | covered inside other modules |
| Financial statement analysis | — | 12 | 0 | covered inside other modules |
| Capital allocation | — | 1 | 0 | thin |
| Financial institutions & banking | Financials (Sector) | 19 | 3 | dedicated module |
| Capital markets & origination | Investment Banking | 32 | 4 | dedicated module |
| Money markets | — | 4 | 2 | thin |
| Central banking & monetary policy | Macro & Economics | 14 | 3 | dedicated module |
| Fiscal policy | — | 4 | 1 | thin |
| Macroeconomics | Macro & Economics | 29 | 7 | dedicated module |
| International economics & foreign exchange | — | 16 | 3 | covered inside other modules |
| Global financial infrastructure | — | 4 | 1 | thin |
| Market microstructure | — | 3 | 0 | thin |
| Fixed income | Fixed Income | 63 | 10 | dedicated module |
| Public equities | Equity Research | 42 | 4 | dedicated module |
| Derivatives | — | 14 | 3 | covered inside other modules |
| Commodities | Energy (Sector) | 15 | 4 | dedicated module |
| Private equity & venture capital | Private Equity, Venture Capital | 53 | 4 | dedicated module |
| Private credit | Private Credit | 37 | 2 | dedicated module |
| Hedge funds & alternative strategies | Hedge Funds | 31 | 3 | dedicated module |
| Real estate | Real Estate | 40 | 9 | dedicated module |
| Asset management & portfolio construction | Asset Management | 54 | 9 | dedicated module |
| Risk management | — | 12 | 0 | covered inside other modules |
| Financial modeling | — | 3 | 0 | thin |
| Valuation | — | 64 | 12 | covered inside other modules |
| Quantitative research | — | 13 | 3 | covered inside other modules |
| Econometrics, probability & statistics | — | 6 | 1 | covered inside other modules |
| Behavioral finance | — | 11 | 1 | covered inside other modules |
| Financial regulation | — | 14 | 2 | covered inside other modules |
| Industry-specific (sector) analysis | Financials (Sector), Information Technology (Sector), Energy (Sector), Consumer Discretionary (Sector) | 56 | 2 | dedicated module |
| Investment research & decision-making | Equity Research, Hedge Funds | 19 | 4 | dedicated module |

Search words per domain: *Individual / household financial decisions*: `household`, `retirement`, `personal finance`, `financial plan`; *Corporate financial decisions & corporate finance*: `corporate finance`, `capital budgeting`, `cost of capital`, `wacc`, `capital structure`, `dividend`, `buyback`; *Financial accounting*: `accounting`, `gaap`, `ifrs`, `accrual`, `depreciation`; *Financial statement analysis*: `income statement`, `balance sheet`, `cash flow statement`, `financial statement`, `10-k`; *Capital allocation*: `capital allocation`, `reinvest`; *Financial institutions & banking*: `commercial bank`, `deposit`, `insur`, `bank run`, `net interest margin`, `bank capital`, `lender of last resort`, `regional bank`; *Capital markets & origination*: `capital markets`, `ipo$`, `ipos$`, `underwrit`, `ecm$`, `dcm$`, `issuance`; *Money markets*: `money market`, `repo$`, `repurchase`, `commercial paper`, `t-bill`; *Central banking & monetary policy*: `federal reserve`, `central bank`, `monetary policy`, `fed funds`, `quantitative easing`; *Fiscal policy*: `fiscal`, `government spending`, `deficit`, `taxation`; *Macroeconomics*: `gdp`, `inflation`, `unemployment`, `business cycle`, `recession`; *International economics & foreign exchange*: `exchange rate`, `currency`, `currencies`, `foreign exchange`, `fx$`, `balance of payments`, `capital flow`; *Global financial infrastructure*: `clearing`, `settlement`, `custody`, `payment system`, `central counterpart`; *Market microstructure*: `order book`, `bid-ask`, `bid–ask`, `market maker`, `market-mak`, `market making`, `microstructure`, `liquidity provision`, `dealer desk`, `otc$`, `secondary market`; *Fixed income*: `bond`, `fixed income`, `yield curve`, `duration`; *Public equities*: `public equit`, `stock$`, `stocks$`, `equity research`, `shareholder`; *Derivatives*: `derivative`, `option$`, `options$`, `futures`, `swap$`, `swaps$`, `forward contract`; *Commodities*: `commodit`, `oil$`, `crude`, `contango`, `backwardation`; *Private equity & venture capital*: `private equity`, `buyout`, `venture`; *Private credit*: `private credit`, `direct lending`, `unitranche`; *Hedge funds & alternative strategies*: `hedge fund`, `long/short`, `global macro`, `event-driven`; *Real estate*: `real estate`, `cap rate`, `reit`, `property`; *Asset management & portfolio construction*: `asset allocation`, `portfolio construction`, `mandate`, `benchmark`; *Risk management*: `risk management`, `value at risk`, `var$`, `hedging`, `hedge ratio`, `hedged`, `stress test`, `risk budget`; *Financial modeling*: `financial model`, `three-statement`, `lbo model`, `the model$`, `modeling`, `modelling`; *Valuation*: `valuation`, `dcf`, `multiple`, `comparable`; *Quantitative research*: `quant$`, `quantitative`, `factor investing`, `factor model`, `backtest`, `systematic`; *Econometrics, probability & statistics*: `regression`, `econometric`, `statistic`, `probability`, `standard deviation`, `correlation`; *Behavioral finance*: `behavioral`, `bias`, `psycholog`, `sentiment`, `herd`; *Financial regulation*: `regulat`, `basel`, `dodd-frank`, `capital requirement`, `sec$`; *Industry-specific (sector) analysis*: `sector`, `industry`; *Investment research & decision-making*: `thesis`, `investment committee`, `research process`, `due diligence`

## 6. Defect register — DOCUMENTED (`docs/MIGRATION_DEFECTS.md`, verbatim)

Generated during Milestone 1 migration (legacy markdown → canonical JSON).
These are defects **in the legacy content itself**, verified against the source
files — not parser artifacts. They are deliberately NOT auto-fixed: each needs a
human (or Opus architecture-pass) decision, because the right fix is a judgment
call about what the reference *meant*.

**Status legend:** OPEN → DECIDED → FIXED (fix lands in canonical JSON, never in legacy/).

---

#### A. Broken graph references (validation errors — block `--strict` CI)

| # | Where | Reference | Problem | Likely intent | Status |
|---|---|---|---|---|---|
| 1 | asset-management.z2.3 | AM Z5.7 | AM Zone 5 ends at Z5.6 | Z5.6 "Where AM Is Heading" (source text says "Z5.7 (where AM is heading)") | FIXED — `connects_to` → `asset-management.z5.6` |
| 2 | asset-management.z4.4 | AM Z5.7 | same | Z5.6 (context: "the giants' stewardship power" — confirm) | FIXED — `connects_to` → `asset-management.z5.6` |
| 3 | asset-management.z5.2 | AM Z5.7 | same | Z5.6 | FIXED — `connects_to` → `asset-management.z5.6` |
| 4 | asset-management.z5.4 | AM Z5.7 | same | PE Z5.7 (context is the PE allocator seat — may be a dropped "PE" prefix) | FIXED — `connects_to` → `private-equity.z5.7` |
| 5 | asset-management.z5.4 | AM Z5.8 | same | PE Z5.8 (same pattern as #4) | FIXED — `connects_to` → `private-equity.z5.8` |
| 6 | investment-banking.z3.13 | PE Z3.20 | PE Zone 3 ends at Z3.19 | PE Z3.17 (SPA) or Z3.19 (equity documentation) — "transaction documentation" | FIXED — `connects_to` → `private-equity.z3.16` (PE Transaction Documentation) |
| 7 | investment-banking.z3.14 | PE Z3.20 | same | same as #6 | FIXED — `connects_to` → `private-equity.z3.16` |
| 8 | venture-capital.z5.6 | VC Z5.7 | VC Zone 5 ends at Z5.6 | self-reference intent unclear — inspect source line | FIXED — `connects_to_raw` cites ER Z5.6/Z5.7; → `equity-research.z5.7` |
| 9 | wealth-management.z2.8 | WM Z5.7 | WM Zone 5 ends at Z5.5 | inspect source line | FIXED — `connects_to_raw` cites PE Z5.6/Z5.7; → `private-equity.z5.7` |
| 10 | wealth-management.z5.4 | WM Z5.7 | same | possibly PE Z5.7 (dropped prefix, same as AM pattern) | FIXED — `connects_to` → `private-equity.z5.7` |
| 11 | wealth-management.z5.4 | WM Z5.8 | same | possibly PE Z5.8 | FIXED — `connects_to` → `private-equity.z5.8` |

**Pattern note:** defects 1–5 and 9–11 cluster in AM and WM Zone-5 references,
suggesting a renumbering pass during authoring that didn't update inbound refs —
the exact failure mode a validator prevents going forward.

#### B. Known-intentional term collision (warning — needs confirmation)

| Term | IDs | Note |
|---|---|---|
| IPO | G53, G102 | G53 = IPO **as exit** (PE lens); G102 = IPO **process** (IB lens). VC module Part 7 explicitly treats these as an intentional dual-lens pair. **FIXED:** mutual `disambiguate_with`; validator suppresses the dupe warning. |

#### C. Globals without a hosting zone node (45 warnings)

45 of 235 globals had no zone node carrying their `global_id` (e.g. G6 GP,
G7 LP, G24 EBITDA). In the legacy maps these globals' deep explainers live
*inside* a broader zone node (G6/G7 inside PE Z1.3 "Fund Structure & Key
Players") without a `★ GLOBAL` tag on that node.

**Decision (Milestone 2 — applied):** `hosts_globals` array on `node.schema.json`;
each orphan global assigned to the zone node whose legacy prose contains its deep
explainer. Validator accepts `global_id` or `hosts_globals` as hosting.

**Human review — ambiguous host assignments (approved for v0; refine later if needed):**

| Global | Assigned host | Ambiguity |
|---|---|---|
| G73 PIK | `private-credit.z2.5` Mezzanine Debt | `home_zone` is Z3 but no Z3 node owns PIK; mezzanine (Z2) is the upside explainer; `private-credit.z4.11` deepens stress-signal nuance |
| G113 IC / skill | `hedge-funds.z3.4` Position Sizing | IC also introduced in `hedge-funds.z2.9` Quant; Z3.4 hosts the Fundamental Law cluster (G113–G115) |

#### D. Legacy schema drift (informational — absorbed by the parser, normalize on render)

- Real Estate uses `# ZONE 1 —` headers; all others use `# PART n · Zone n —`.
- PC Z1.1 uses `**Quick definition (basic → technical).**` variant.
- HF Z2.8 uses non-standard tag `★ GLOBAL (G127-adjacent)` — parsed as a plain
  node (correctly: it is not G127's home). Confirm.
- GAP flags exist in two formats (inline `GAP:` tags vs. consolidated Part 9
  sections). Canonical JSON uses the structured `gaps` field only; consolidated
  Part 9 gaps in ER/VC/RE were NOT parsed node-level (they aren't attached to
  nodes in the source) — they need a one-time manual attachment pass in
  Milestone 2 (~12 gap items total across the three modules).
- Hedge Funds' own prose says "29 new global nodes (G106–G136)"; the actual
  table (and now `derived.globals_contributed`) is 31. Derived counts are the
  fix: module summaries are now generated, never hand-written.

**GAP normalization (Milestone 2):** Consolidated Part 9 summaries from ER, VC,
and RE attached to primary anchor nodes (see `pipeline/build/apply_m2.py`
`CONSOLIDATED_GAPS`). Node-level inline gaps preserved. **Deferred:** ER Part 9
item #4 (sector-specific valuation depth — breadth item, not a true gap); RE
Part 9 item #7 (source-quality/file-access note — module-level, not node-level).

#### E. Macro & Economics migration (Milestone 6)

| # | Where | Issue | Decision | Status |
|---|---|---|---|---|
| 12 | Macro map Part 1 source list | **Z5.10** cited as the historical-episode layer alongside Z5.9, but no `### Z5.10` node header exists in the legacy map | Z5.9 "The Historical Episodes (the Crisis Canon)" subsumes the canon; 51 nodes emitted (not 52). No phantom node created. | DECIDED |
| 13 | `validate.py` + draft modules | G236–G263 are in `globals.json` while `macro-economics` is draft; validator loads all globals but skips draft module nodes | **FIXED:** `check_required` skips hosting warnings for globals whose `contributed_by` module is draft. Re-run strict validation after promotion. | FIXED |
| 14 | macro-economics.z1.6 connects_to | Legacy prose `PE Z2.21 / Z3.12 / Z5.21` — bare `Z3.12`/`Z5.21` were parsed as in-module refs | **FIXED** in `parse_markdown.py` via `propagate_abbrev_prefix()`; re-parsed to `private-equity.z3.12` / `.z5.21`. | FIXED |

#### F. Scaffold conventions (Milestone 8)

| # | Where | Issue | Decision | Status |
|---|---|---|---|---|
| 15 | `scaffold_module.py` `zone_titles_for_kind()` | Unmapped kinds (e.g. `asset-class`) silently fall back to `ROLE_ZONE_TITLES` instead of erroring or requiring an explicit mapping | Logged for deliberate decision — fallback vs. explicit mapping should not be fixed drive-by; Fixed Income is complete so nothing is broken today | OPEN |

#### G. Backlog — unhomed cross-module concepts (Milestone 10)

Surfaced by the IT sector inheritance pass: concepts in wide textual use across modules with **no global home**. Deliberately not minted in a sector module (would wrong-home a corpus-wide concept). Reuse OPEN lifecycle.

| # | Concept | Where used (sample) | Recommended future home | Status |
|---|---|---|---|---|
| 16 | Moat / durable competitive advantage | VC z1.8, ER z2.7, AM z2.7/z3.3, WM z5.1, sector-financials z2.1/z2.3 (7 nodes, 5 modules) | AM Z2.7 (quality) or ER competitive-analysis territory | OPEN |
| 17 | Operating leverage | AM z5.1, WM z5.1, RE z2.3; taught concretely inside sector-IT ★G293 | Unresolved — resurfaces the D5 corporate-finance question | OPEN |
| 18 | TAM / addressable market | VC z3.3/z3.4, PE z2.5, macro | VC Z3.4 | OPEN |

**Related M10 seam (no PC edit):** ARR-based lending (underwriting pre-EBITDA software on recurring revenue) has no home in the Private Credit map. When PC's authoring-depth layer covers it, back-link ★G300/★G294 rather than re-defining them.

#### H. Backlog — unhomed concepts & forward seams (Milestone 11)

Surfaced by the Energy sector inheritance pass. Same OPEN lifecycle as §G: do not mint corpus-wide or asset-class concepts inside a sector module.

| # | Concept | Where used (sample) | Recommended future home | Status |
|---|---|---|---|---|
| 19 | Commodities (the asset class) & physical trading houses (Vitol / Glencore / Trafigura) | HF z2.1/z2.4/z2.5 (paper); macro z5.5/z5.7; FI z3.12 (EM commodity link); *The World for Sale* (physical houses — unhomed) | Commodities/derivatives asset-class module (resurfaces deferred-Derivatives) | OPEN |

**Related M11 seam (no PC edit):** Reserve-based lending (RBL) — borrowing-base revolvers sized to PV of proved reserves, redetermined ~semi-annually — is taught inside `sector-energy.z4.2` / ★G311. When Private Credit gets an energy/RBL depth pass, back-link ★G305/★G311 rather than re-defining them. Mirror of M10's ARR-lending flag.

**Related M11 seam (wave-two Utilities):** Natural-gas market structure, LNG, and electricity/power were kept thin in Energy (oil is the spine; GICS puts power in Utilities). Wave-two Utilities inherits this boundary cleanly.

**Resolved by M11 (no backlog row):** "Normalized / mid-cycle earnings" — seven prior textual uses across PE/ER/IB/RE/sector-IT now home at ★G310.

#### I. Forward seams (Milestone 12)

Surfaced by the Consumer Discretionary sector pass. Same OPEN lifecycle as §G–§H: do not mint these inside the sector module.

| # | Concept / seam | Where noted | Recommended future home | Status |
|---|---|---|---|---|
| 20 | Consumer ABS (card / auto receivables) | `sector-consumer-discretionary.z4.2` (named, not built) | Fixed Income depth (ABS / consumer credit securities) | OPEN |
| 21 | Consumer LBO (brand + cash flow + leverage) | `sector-consumer-discretionary.z4.2` (named, not built) | Private Equity depth (sector LBO application) | OPEN |
| 22 | Deeper automobiles coverage (ICE OEM / dealer P&L / captive finance / post-2019) | `sector-consumer-discretionary.z2.4` GAP `auto-economics-source-thin` | Possible `sector-automobiles` sector-layer2 escalation (ADR-003 rule 6) if needed | OPEN |

**M12 confirmation (untouched OPEN backlog):** §G #16 moat / durable competitive advantage, §G #17 operating leverage, §G #18 TAM, §H #19 commodities — all remain OPEN. G315 homes the specifically defined *retail* flywheel only; G321 homes *consumer brand equity & differentiation* only — neither claims resolution of prior generic textual diasporas, and no IB/PC/VC/WM/AM flywheel or brand nodes were retrofitted.

## 7. Graph health report — DERIVED by the build (`graph/graph_health_report.md`, verbatim)

Generated by `pipeline/build/graph_health.py` — derived from the graph build artifacts, not from wall-clock time.

#### Summary

| Metric | Value |
|---|---|
| Globals | 322 |
| Module zone nodes | 629 |
| Total edges | 4568 |
| Cross-module reference edges | 2857 |

##### Edge kinds

- **disambiguates**: 40
- **home_of**: 353
- **references**: 4175

##### Inbound degree distribution (all indexed ids)

- min: 0
- max: 52
- mean: 4.8

##### Outbound degree distribution

- min: 0
- max: 28
- mean: 4.8

#### Top 10 most-referenced globals

| Rank | ID | Term | Inbound refs |
|---|---|---|---|
| 1 | G29 | Leverage | 52 |
| 2 | G127 | Market cycles & the pendulum | 33 |
| 3 | G1 | IRR (Internal Rate of Return) | 27 |
| 4 | G255 | The credit cycle (Z4.1) | 24 |
| 5 | G9 | "2 and 20" | 23 |
| 6 | G124 | Second-level thinking | 22 |
| 7 | G247 | The federal funds rate (the policy rate) (Z2.5) | 22 |
| 8 | G61 | Recovery rate / Loss Given Default (LGD) | 22 |
| 9 | G248 | The risk-free rate & the term structure of interest rates (Z2.6) | 20 |
| 10 | G33 | Debt stack / Funding instruments | 20 |

#### Disambiguation edges (canonical metadata only)

- `G102` → `G53`
- `G132` → `G297`
- `G196` → `G317`
- `G20` → `G306`
- `G209` → `G305`
- `G216` → `G297`
- `G216` → `G306`
- `G225` → `G306`
- `G265` → `G58`
- `G269` → `G248`
- `G269` → `G257`
- `G276` → `G77`
- `G277` → `G286`
- `G277` → `G307`
- `G277` → `G70`
- `G285` → `G72`
- `G286` → `G277`
- `G286` → `G307`
- `G286` → `G70`
- `G288` → `G69`
- `G294` → `G67`
- `G297` → `G132`
- `G297` → `G216`
- `G305` → `G209`
- `G306` → `G20`
- `G306` → `G216`
- `G306` → `G225`
- `G307` → `G277`
- `G307` → `G286`
- `G307` → `G70`
- `G317` → `G196`
- `G318` → `G88`
- `G318` → `G89`
- `G53` → `G102`
- `G67` → `G294`
- `G69` → `G288`
- `G70` → `G286`
- `G70` → `G307`
- `G88` → `G318`
- `G89` → `G318`

#### Orphan nodes (zero inbound and zero outbound)

_None._

#### Low-reference nodes (≤2 total edges)

Count: 3 (see `graph/orphan_low_reference.json` for full list)

#### Low-reference globals (<2 inbound references)

Count: 20
- `G128` Long/short equity (1 refs)
- `G272` The money market (bills, CP, CDs) (Z3.5) (1 refs)
- `G288` Insurance float (Z2.2) (1 refs)
- `G289` The combined ratio (Z2.2) (1 refs)
- `G292` The bank run & deposit insurance (Z5.2) (1 refs)
- `G300` ARR (annual recurring revenue) (Z3.2) (1 refs)
- `G302` The Rule of 40 (Z4.1) (1 refs)
- `G303` Stock-based compensation (SBC) (Z4.2) (1 refs)
- `G304` The petroleum value chain (upstream · midstream · downstream) (Z1.1) (1 refs)
- `G306` The master limited partnership (MLP) (Z2.2) (1 refs)
- `G307` The crack spread (the refining margin) (Z2.3) (1 refs)
- `G308` The oil price: benchmarks & how crude is priced (Z3.1) (1 refs)
- `G309` OPEC, spare capacity & the swing producer (Z3.3) (1 refs)
- `G311` Reserve-based valuation & the reserves disclosures (Z4.2) (1 refs)
- `G312` The national oil company (NOC) & resource nationalism (Z5.1) (1 refs)
- … and 5 more

#### Cross-module dependencies (reference counts)

- **asset-management** → global (192), hedge-funds (31), private-equity (14), investment-banking (3), private-credit (2)
- **equity-research** → global (181), asset-management (24), investment-banking (24), hedge-funds (19), real-estate (3)
- **fixed-income** → global (197), hedge-funds (14), asset-management (7), private-credit (6), macro-economics (4)
- **hedge-funds** → global (181), private-equity (12), investment-banking (9), private-credit (2)
- **investment-banking** → global (120), private-equity (31), private-credit (18)
- **macro-economics** → global (307), private-equity (3), hedge-funds (2)
- **private-credit** → global (181), private-equity (27), sector-energy (1)
- **private-equity** → global (298)
- **real-estate** → global (161), private-equity (17), investment-banking (2), private-credit (1), sector-consumer-discretionary (1)
- **sector-consumer-discretionary** → global (49), sector-information-technology (5), equity-research (4), macro-economics (3), real-estate (3)
- **sector-energy** → global (42), macro-economics (5), sector-information-technology (4), equity-research (3), hedge-funds (3)
- **sector-financials** → global (37), equity-research (3), fixed-income (2), investment-banking (2), macro-economics (2)
- **sector-information-technology** → global (48), asset-management (4), equity-research (4), sector-financials (4), macro-economics (3)
- **venture-capital** → global (152), private-equity (33), equity-research (5), investment-banking (3), hedge-funds (1)
- **wealth-management** → global (249), asset-management (38), private-equity (9), hedge-funds (4), private-credit (1)

#### Human review queue

These items are warnings, not validation errors:

- **Orphan nodes**: 0 — may be front-door nodes or missing connects_to
- **Low-reference globals**: 20 — candidate demotions or missing cross-links
- **Disambiguation pairs**: only globals with `disambiguate_with` in `globals.json` produce edges; other legacy "this vs. that" pairs remain prose-only until metadata is added
- **Prerequisites**: `graph/prerequisites.json` is experimental — do not treat as canonical

#### Regeneration

```bash
python pipeline/build/build_graph.py
python pipeline/validate/validate.py
python pipeline/validate/validate.py --strict
```
