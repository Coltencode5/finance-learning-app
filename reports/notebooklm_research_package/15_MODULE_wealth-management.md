# Module: Wealth Management (`wealth-management`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Wealth Management** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 35 nodes.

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
| Build order | 6 of 15 |
| Status / visibility | mapped / None |
| Zones | Z1 The Wealth Management Ecosystem → Z2 Types of Wealth Management (Strategy & Service Branches) → Z3 The Wealth Management Process (from the Household's Seat) → Z4 Managing the Household Over a Life (the Ongoing Relationship) → Z5 The Firm & the Client |
| Zone nodes | 35 |
| Shared concepts homed here | 23 (G159–G181) |
| Explainer bullets | 173 |
| Nodes with a real-world layer | 12/35 |
| Nodes citing a source inline | 0/35 |
| Nodes with recorded gaps | 22/35 |
| Original node map | `legacy/markdown/Wealth_Management_Module_Node_Map.md` |
| Research dossier | none |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `wealth-management.z1.1` — **What Is Wealth Management?**:

> The business of managing the whole financial life of an individual or family — planning, investing, tax, retirement, and estate — on their behalf and in their interest, organized around the family's goals over a finite human lifetime rather than around beating a market benchmark.

### 2.2 Original design intent — DOCUMENTED (frozen node map)

The introduction of the original node map `legacy/markdown/Wealth_Management_Module_Node_Map.md`, reproduced verbatim. It records the author's intent, scope and sources at design time; where it differs from the canonical JSON, the JSON wins (ADR-001).

**The sixth structural blueprint for the finance learning app — built as an exact mirror of the PE, Private Credit, Investment Banking, Hedge Fund, and (especially) Asset Management modules.** This is the fully-mapped Wealth Management module: every learning node, organized into the same five zones, with quick definitions, layered explainer scopes, and knowledge-graph connections. It is deliberately the *same shape* as the prior five maps so all six interlock into one graph rather than sitting as six separate courses. Wealth management is the **individual/private-client counterpart to Asset Management's institutional buy-side** — the distribution-and-allocation channel that packages the products asset managers (and the hedge funds, PE funds, and credit funds) produce, and delivers them to households from the mass-affluent through the ultra-high-net-worth. Where Asset Management runs *other institutions'* money against a benchmark at scale, wealth management runs *a family's* money against that family's *goals*, over a *finite human life*, with *taxes that actually get paid* and an *estate that must eventually pass to the next generation*. A large fraction of this module's value is in the edges that cross back into Asset Management (the institutional-vs-individual contrast is its spine) and out to the products of every other module.

**Sources mapped:** *Unconventional Success: A Fundamental Approach to Personal Investment* (David F. Swensen, Free Press 2005) — the **personal-investing spine** and the explicit sibling to *Pioneering Portfolio Management* already in the Drive: the individual's asset-allocation primacy (~90% of return variability), the equity-orientation / diversification / tax-sensitivity tripod, core vs. non-core asset classes for individuals (including inflation-protected bonds and REITs), rebalancing as the individual's discipline, market-timing/performance-chasing as the individual's chronic error, and the searing critique of the **for-profit mutual-fund industry's betrayal of the individual** (the conflict between a fund company's fiduciary duty and its profit motive) that motivates the whole fee-and-fiduciary frame of this module; *Modern Asset Allocation for Wealth Management* (David M. Berns, Wiley 2020) — the **modern, wealth-management-native risk-and-planning spine**: the three-dimensional client risk profile (risk aversion, loss aversion, reflection) measured by lottery questionnaires, standard-of-living risk and **discretionary wealth** as the personalized engine, **risk capacity vs. risk tolerance**, **human capital** as a (bond-like) balance-sheet asset, and the **glide path** as the output of a goals-based balance-sheet model; *Living Trusts + Wills, Retirement, Tax & Estate Planning* (Garrett Monroe, 2025 ed.) — the **estate, tax, decumulation, and family-office spine**: wills and probate, revocable vs. irrevocable living trusts, powers of attorney and healthcare directives, beneficiary designations, charitable vehicles (CRTs, DAFs, QCDs, bunching), dynasty / special-needs / QTIP / asset-protection trusts, the generation-skipping transfer tax, retirement income strategies and RMDs, and the family office and succession planning; with *Pioneering Portfolio Management* (David F. Swensen, rev. 2009) reused from the Asset Management map as the **institutional contrast** — the endowment's perpetual, intergenerational-equity seat against which the individual's finite-horizon, tax-paying, decumulating seat is defined. Where these run thin or out of date, gaps are flagged in Part 9 exactly as the prior five maps do.

> **Source-character note (build-time).** This module's center of gravity — *planning a finite human financial life* — is well served by a genuinely modern, wealth-management-native source (Berns, 2020) for the risk-profiling, goals, human-capital, and glide-path spine, and by the named personal-investing classic (Swensen's *Unconventional Success*) for the allocation/tax/rebalancing/fee spine. The estate, trust, tax, and family-office territory leans on a current popular guide (Monroe, 2025) that is *practically* comprehensive but is **a how-to trade book, not an academic or professional-standards source** — so every estate/tax node carries a `GAP:` flag for a professional spine (a CFP-curriculum text, a tax-code reference, a trusts-and-estates treatise). Three structural gaps recur and are flagged at the node level: (1) the **safe-withdrawal-rate / sequence-of-returns-risk academic spine** (Bengen, the Trinity study, Milevsky on longevity) is **absent** — Monroe covers retirement income only at a popular level, so the decumulation nodes (Z2's retirement branch, Z4's decumulation node, `★ G170`/`★ G171`) are built on best knowledge and flagged; (2) the **robo-advisor / digital-advice and direct-indexing story** — exactly the gap the brief predicted — has **no current source** (Berns mentions robo-advisors only in passing; direct indexing appears nowhere), so `★ G178`/`★ G179` and the Zone 5 "where it's heading" node are flagged for a current fintech/product source; and (3) **private banking and the UHNW/family-office world** beyond Monroe's popular treatment needs a dedicated source. As with every prior module, the graph grows at its seams.

---

##### How to read this map

Identical schema to the PE, Credit, IB, HF, and AM maps. Every entry is a **node** carrying four things:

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

The app has **one global glossary**, not one per module. This module does **not** recreate primitives it shares with the five prior modules. Throughout the "Connects to" lines:

- **Globals `G1`–`G57` are the PE-map glossary nodes; `G58`–`G82` are Private Credit; `G83`–`G105` are Investment Banking; `G106`–`G136` are Hedge Funds; `G137`–`G158` are Asset Management.** This module *reuses* all six sets by number and contributes only **`G159`–`G181`**. When wealth management puts a new spin on an inherited node — e.g., the index fund (`★ G138`) seen as the individual's *core building block* rather than an institutional product, asset allocation (`★ G143`) seen as *the individual's single most important decision* rather than the institution's, the cost/fee drag (`★ G150`) seen as the gap a *household* surrenders over a lifetime, or fiduciary duty (`★ G155`) seen as the *advisor's* duty to a person rather than the manager's duty to a fund — that nuance is added as **new context on the existing node**, not as a new node. IRR in PE, the Sharpe ratio in an asset manager's fact sheet, and the Sharpe ratio an advisor shows a client are the *same nodes*.
- **The Asset Management product-and-allocation spine is inherited wholesale and is the investment core of this module too.** `★ G137` passive vs. active, `★ G138` the index fund, `★ G139` the ETF, `★ G143` asset allocation, `★ G144` the policy portfolio, `★ G145` MPT/efficient frontier, `★ G146` diversification, `★ G147` rebalancing, `★ G148` smart beta, `★ G149` style, `★ G150` cost/fee drag, `★ G152` the mutual fund, `★ G155` fiduciary duty, `★ G157` relative return, and `★ G158` the active-vs-passive debate are **not rebuilt here.** This is the single most important design fact about the module: wealth management is the channel that *selects and allocates exactly these products for individuals.* The reframe is the *vantage* — the same index fund, asset allocation, and rebalancing, applied to a household with goals, a tax bill, and a finite horizon instead of to a perpetual institution against a benchmark.
- **The endowment model (`★ G154`) is reused as the explicit contrast — this is the AM↔WM spine.** Just as the hedge-fund and asset-management modules were the two halves of the buy-side, the **endowment model (institutional, perpetual, intergenerational-equity, illiquidity-tolerant) and the individual investor (finite-horizon, tax-paying, decumulating, liquidity-needing) are the two halves of the allocator world.** Swensen *himself* wrote the two books that define this split — *Pioneering Portfolio Management* (institutions, `★ G154`) and *Unconventional Success* (individuals, this module). The endowment model is not rebuilt; it is reused as the foil that defines, at every turn, what makes the individual's problem different.
- **The performance and risk primitives transfer directly.** `★ G111` the Sharpe ratio, `★ G116` drawdown/volatility, and `★ G125` market efficiency are **not rebuilt here** — they are the same nodes, read from the household's seat (where the operative risk is *failing to meet a goal*, a richer idea than either tracking error or drawdown, and where market efficiency is the reason the individual, even more than the institution, should mostly index).

**The contribution of this module (`G159`–`G181`, 23 new globals).** They are the concepts genuinely native to private wealth and to no prior module: financial planning and the financial plan; goals-based investing and bucketing; the advisor–client relationship and behavioral coaching (the "advisor's alpha"); human capital; risk capacity vs. risk tolerance; the individual's time horizon and glide path; lifecycle investing; tax-aware investing and asset location; tax-loss harvesting; tax-advantaged accounts; retirement decumulation; the 4% rule / safe withdrawal; sequence-of-returns risk; annuitization and longevity risk; estate planning; the trust; generational wealth transfer; private banking; the family office; the robo-advisor / digital advice; direct indexing; wealth-management fee models; and fiduciary vs. suitability. Several are the *individual mirror* of nodes already built on the institutional side — most importantly the glide path (the individual's policy portfolio that *moves with age*), tax-aware investing (the individual's version of the institution's tax-exemption-driven indifference), and fiduciary-vs-suitability (the household-facing version of the manager's fiduciary duty).

**Shared globals this module leans on most** (referenced, never rebuilt):
`★ G1` IRR · `★ G2` MOIC · `★ G7` LP (here: the individual is the *ultimate* LP, via funds) · `★ G8` Management fee · `★ G9` "2 and 20" (the alternatives the wealthy can access) · `★ G56` Co-investment · `★ G57` Secondaries · `★ G77` Credit ratings · `★ G102` The IPO process (the liquidity event that *creates* many wealth-management clients) · `★ G111` Sharpe ratio · `★ G116` Drawdown/volatility · `★ G125` Market efficiency · `★ G137` Passive vs. active · `★ G138` Index fund · `★ G139` ETF · `★ G143` Asset allocation · `★ G144` Policy portfolio · `★ G145` MPT/efficient frontier · `★ G146` Diversification · `★ G147` Rebalancing · `★ G148` Smart beta · `★ G149` Style · `★ G150` Cost/fee drag · `★ G151` AUM economics · `★ G152` Mutual fund · `★ G153` SMA/mandate (the individual's version is the SMA and now the direct-indexing account) · `★ G154` The endowment model (the contrast) · `★ G155` Fiduciary duty · `★ G156` Manager selection (here: fund/manager selection for a household) · `★ G157` Relative return (the contrast — the individual cares about goals, not benchmarks) · `★ G158` The active-vs-passive debate.

---

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`role` module: a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The Wealth Management Ecosystem** (front door `Z1.1`, 10 nodes): `Z1.1` What Is Wealth Management?; `Z1.2` The Individual vs. the Institution: Wealth Management vs. Asset Management; `Z1.3` Financial Planning: The Whole-Life Lens; `Z1.4` Client Segments & Channels; `Z1.5` Human Capital & the Individual's Balance Sheet; `Z1.6` Risk Capacity vs. Risk Tolerance; `Z1.7` Tax-Advantaged Accounts: The Wrappers; `Z1.8` How Advisors Get Paid: Fee Models; `Z1.9` Fiduciary vs. Suitability; `Z1.10` Where Wealth Management Sits Among the Modules
- **Zone 2 — Types of Wealth Management (Strategy & Service Branches)** (front door `Z2.1`, 10 nodes): `Z2.1` The Wealth Management Approach Spectrum; `Z2.2` Goals-Based Investing & Bucketing; `Z2.3` Lifecycle Investing & Target-Date; `Z2.4` Retirement Decumulation; `Z2.5` Estate Planning & the Trust; `Z2.6` Generational Wealth Transfer & Philanthropy; `Z2.7` Private Banking; `Z2.8` The Family Office; `Z2.9` The Robo-Advisor & Digital Advice; `Z2.10` Direct Indexing
- **Zone 3 — The Wealth Management Process (from the Household's Seat)** (front door `Z3.1`, 6 nodes): `Z3.1` Discovery & the Financial Plan; `Z3.2` Goals, Risk-Profiling & the Allocation Decision; `Z3.3` Product & Manager Selection (for a Household); `Z3.4` Tax-Aware Implementation; `Z3.5` Rebalancing; `Z3.6` Progress-to-Goal Review
- **Zone 4 — Managing the Household Over a Life (the Ongoing Relationship)** (front door `Z4.1`, 4 nodes): `Z4.1` The Advisor–Client Relationship & Behavioral Coaching; `Z4.2` Decumulation as a Managing Discipline; `Z4.3` Ongoing Tax Management; `Z4.4` Life Events & Estate Maintenance
- **Zone 5 — The Firm & the Client** (front door `Z5.1`, 5 nodes): `Z5.1` The Wealth Manager as a Business; `Z5.2` What Is Advice Worth? The Fee & Value Debate; `Z5.3` Distribution & Reaching Households; `Z5.4` The HNW & Family-Office Allocator's Seat; `Z5.5` Where Wealth Management Is Heading

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- Asset Management: 91 link(s) — `G143` Asset allocation (strategic vs. tactical); `G150` The cost/fee drag (Bogle's arithmetic); `asset-management.z1.7` Fiduciary Duty & the Prudent Investor; `G138` The index fund; `G139` The ETF & creation/redemption (the AP); `G144` The policy portfolio
- Private Equity: 25 link(s) — `G9` "2 and 20"; `private-equity.z5.6` LP Allocation to PE; `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing; `private-equity.z5.22` The Evolution & Future of PE; `G7` LP (Limited Partner); `G56` Co-investment
- Hedge Funds: 9 link(s) — `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View; `G127` Market cycles & the pendulum; `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events; `hedge-funds.z5.6` Where Hedge Funds Are Heading; `G111` Sharpe ratio; `G116` Drawdown & volatility
- Investment Banking: 4 link(s) — `G102` The IPO (issuer/process view)
- Private Credit: 1 link(s) — `private-credit.z5.14` The Evolution & Future of Private Credit

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Fixed Income: 3 link(s) — `G170` The 4% rule / safe withdrawal rate
- Financials (Sector): 3 link(s) — `wealth-management.z1.1` What Is Wealth Management?; `G180` Wealth-management fee models
- Real Estate: 2 link(s) — `G166` Tax-aware investing & asset location

**Not linked in either direction:** Equity Research, Venture Capital, Macro & Economics, Information Technology (Sector), Energy (Sector), Consumer Discretionary (Sector).

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G159 | Financial planning / the financial plan | The comprehensive, ongoing process of organizing a household's whole financial life — cash flow, saving, investing, insurance, taxes, retirement, and estate — into a single coordinated plan aimed at the family's goals, of which investing is only one part. | wealth-management.z1.3 | 0 |
| G160 | Goals-based investing & bucketing | Structuring a portfolio around a household's specific, dated goals (retirement, a home, education, legacy) rather than around beating a benchmark — often by carving wealth into separate "buckets," each with its own time horizon, risk level, and asset mix. | wealth-management.z2.2 | 0 |
| G161 | The advisor–client relationship & behavioral coaching ("advisor's alpha") | The core of the wealth-management product: a trusted advisor who plans, allocates, and — crucially — coaches the client through fear and greed, where the largest measurable value an advisor adds is often behavioral (stopping the client from buying high and selling low), not investment selection. | wealth-management.z4.1 | 0 |
| G162 | Human capital | The present value of a person's future earnings — the largest asset on most households' balance sheets early in life, usually bond-like in risk, which depletes as it is converted into financial capital over a working life and reshapes how much investment risk a person can bear. | wealth-management.z1.5 | 0 |
| G163 | Risk capacity vs. risk tolerance | Two distinct things often conflated: risk tolerance is how much volatility a client can emotionally stomach (a preference); risk capacity is how much risk their goals and balance sheet can actually withstand (a constraint) — and a prudent plan is governed by the lower of the two. | wealth-management.z1.6 | 0 |
| G164 | Time horizon & the glide path | An individual's finite, shifting investment horizon — and the glide path that follows from it: a planned schedule that reduces portfolio risk as a goal (usually retirement) approaches, the individual's policy portfolio that moves with age. | wealth-management.z2.3 | 0 |
| G165 | Lifecycle investing | The framework that treats investing as a multi-decade arc shaped by age, human capital, and goals — accumulate aggressively when young and human-capital-rich, de-risk and decumulate in retirement — the theory beneath target-date funds and glide paths. | wealth-management.z2.3 | 0 |
| G166 | Tax-aware investing & asset location | Managing a portfolio for after-tax return — the only return a taxable household actually keeps — most importantly by asset location: placing tax-inefficient assets (bonds, REITs, high-turnover strategies) in tax-sheltered accounts and tax-efficient assets (index equities) in taxable ones. | wealth-management.z3.4 | 1 |
| G167 | Tax-loss harvesting | Deliberately realizing investment losses to offset taxable gains (and a limited amount of ordinary income), then reinvesting in a similar-but-not-identical holding to stay invested — a systematic way to convert market volatility into a recurring tax benefit. | wealth-management.z3.4 | 0 |
| G168 | Tax-advantaged accounts (the wrappers) | The account types that shelter investment growth from tax — traditional (tax-deferred) and Roth (tax-free) IRAs and 401(k)s, plus 529s, HSAs, and others — whose contribution limits, tax treatment, and withdrawal rules shape the entire household saving-and-decumulation plan. | wealth-management.z1.7 | 0 |
| G169 | Retirement decumulation | The under-studied second half of investing: turning an accumulated nest egg into a reliable lifetime income — deciding how much to withdraw, from which accounts, in what order, without running out of money or leaving too much unspent. | wealth-management.z2.4 | 0 |
| G170 | The 4% rule / safe withdrawal rate | The planning heuristic that a retiree can withdraw roughly 4% of the initial portfolio (inflation-adjusted thereafter) with a high probability of not outliving the money over ~30 years — a rule of thumb, fiercely debated, that anchors decumulation planning. | wealth-management.z2.4 | 1 |
| G171 | Sequence-of-returns risk | The danger, unique to decumulation, that the order of returns matters: poor returns in the early retirement years — while withdrawals are draining the portfolio — can exhaust it even if the long-run average return is fine, because there is less capital left to recover. | wealth-management.z4.2 | 0 |
| G172 | Annuitization & longevity risk | Longevity risk is the risk of outliving one's money; annuitization is the main tool against it — converting a lump sum into a guaranteed lifetime income stream (a personal pension), trading liquidity and bequest for the certainty of never running out. | wealth-management.z2.4 | 0 |
| G173 | Estate planning | Arranging in advance how a person's assets and affairs will be managed at incapacity and transferred at death — through wills, trusts, powers of attorney, healthcare directives, and beneficiary designations — to direct the transfer, minimize tax and probate, and prevent family conflict. | wealth-management.z2.5 | 0 |
| G174 | The trust | A legal arrangement in which a trustee holds and manages assets for beneficiaries under the terms a grantor sets — the central instrument of estate planning, used to avoid probate, control how and when wealth passes, protect assets, and reduce transfer taxes. | wealth-management.z2.5 | 0 |
| G175 | Generational wealth transfer | The movement of wealth from one generation to the next — the gift-and-estate-tax system, the generation-skipping transfer tax, the strategies (gifting, trusts, valuation discounts) used to pass more of it intact, and the family-governance work of preparing heirs to receive it. | wealth-management.z2.6 | 0 |
| G176 | Private banking | The bundled, relationship-based service banks offer wealthy clients — combining banking, bespoke lending (against securities, art, or property), and investment management under one dedicated relationship manager — the high-touch channel for high-net-worth households. | wealth-management.z2.7 | 0 |
| G177 | The family office | A private organization that manages the entire financial life of a single ultra-wealthy family (a single-family office) or several families (a multi-family office) — investments, taxes, estate, philanthropy, governance, and concierge needs — the most bespoke and integrated form of wealth management. | wealth-management.z2.8 | 0 |
| G178 | The robo-advisor / digital advice | An automated platform that builds and maintains a diversified, low-cost portfolio for an individual algorithmically — onboarding, allocation, rebalancing, and tax-loss harvesting with little or no human advisor — the technology-driven democratization of basic wealth management. | wealth-management.z2.9 | 0 |
| G179 | Direct indexing | Owning the individual securities of an index directly in a separately managed account (rather than via a fund), so the holdings can be personalized and — most importantly — tax-loss-harvested at the single-stock level, bringing institutional tax techniques down to the individual. | wealth-management.z2.10 | 0 |
| G180 | Wealth-management fee models | How advice is paid for — a percentage of assets under management (the dominant model), flat or hourly fee-only planning, commission on products sold, or a fee-based hybrid — each carrying different incentives and conflicts that the client must understand. | wealth-management.z1.8 | 1 |
| G181 | Fiduciary vs. suitability | The defining standard-of-care question in advice: a fiduciary must act in the client's best interest, while a (historically lower) suitability standard required only that a product be "suitable" — the distinction that determines whose interest comes first when advisor and client incentives diverge. | wealth-management.z1.9 | 0 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The Wealth Management Ecosystem | 10 | 70% | 100% | 70% | 70% | 100% | 50% | 60% | 60% |
| Zone 2 Types of Wealth Management (Strategy & Service Branches) | 10 | 70% | 80% | 90% | 90% | 100% | 30% | 70% | 40% |
| Zone 3 The Wealth Management Process (from the Household's Seat) | 6 | 50% | 100% | 67% | 100% | 100% | 100% | 83% | 50% |
| Zone 4 Managing the Household Over a Life (the Ongoing Relationship) | 4 | 75% | 100% | 75% | 75% | 100% | 25% | 25% | 50% |
| Zone 5 The Firm & the Client | 5 | 20% | 100% | 80% | 60% | 100% | 60% | 0% | 20% |
| **Module** | 35 | 60% | 94% | 77% | 80% | 100% | 51% | 54% | 46% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- none detected (citations without a chapter/part/page marker are not detected).

**Nodes with no inline attribution (MISSING):** 35/35: Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z4.1, Z4.2, Z4.3, Z4.4, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5.

## 8. Known limitations and gaps — DOCUMENTED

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

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| 9 | wealth-management.z2.8 | WM Z5.7 | WM Zone 5 ends at Z5.5 | inspect source line | FIXED — `connects_to_raw` cites PE Z5.6/Z5.7; → `private-equity.z5.7` |
| 10 | wealth-management.z5.4 | WM Z5.7 | same | possibly PE Z5.7 (dropped prefix, same as AM pattern) | FIXED — `connects_to` → `private-equity.z5.7` |
| 11 | wealth-management.z5.4 | WM Z5.8 | same | possibly PE Z5.8 | FIXED — `connects_to` → `private-equity.z5.8` |

From the original node map — *PART 9 · Source gaps — material we need but don't have*:

Concepts the books *reference or assume* but don't cover deeply enough to build authoritative nodes from — plus the structural fact that this module's most modern territory (digital advice, direct indexing, the alternatives-in-wealth convergence) post-dates or sits outside its sources. Flagged by priority. **As the brief predicted, this module's defining source weakness is the digital-advice / direct-indexing / personalization story**, and a secondary one is that its estate/tax spine rests on a *popular trade book* rather than a professional standard.

**High priority (blocks whole node clusters or rests on a thin/popular spine):**
1. **A financial-planning professional standard is absent.** The integrated planning process (`★ G159`, Z1.3, Z3.1) — the CFP-curriculum loop of establish → gather → analyze → recommend → implement → monitor, with the full scope of insurance, cash-flow, tax, retirement, and estate planning — is built from Berns (risk/allocation), Swensen (investing), and Monroe (estate/tax) *in pieces*, not from a unified planning text. → Add a CFP-curriculum or comprehensive financial-planning source (e.g., the CFP Board curriculum, or a Kitces-style planning reference).
2. **The safe-withdrawal-rate and sequence-of-returns-risk academic spine is missing.** Decumulation (`★ G169`, Z2.4, Z4.2) and the 4% rule / sequence risk (`★ G170`/`★ G171`) are built on best knowledge: Monroe covers retirement income only at a popular how-to level, and Berns and Swensen don't address spend-down mechanics. → Add the decumulation research: Bengen's original work, the Trinity study, Milevsky on longevity and annuitization, and the dynamic-spending/guardrails literature (Guyton-Klinger).
3. **The estate, trust, and transfer spine rests on a popular trade book.** The estate/trust/transfer cluster (`★ G173`/`★ G174`/`★ G175`, Z2.5, Z2.6, Z4.4) leans on Monroe (2025), which is practically comprehensive but is a consumer how-to guide, not a trusts-and-estates treatise or tax-code reference — and estate law, exemption amounts, and GST rules are jurisdiction-specific and change with legislation. → Add a trusts-and-estates professional source and a current transfer-tax reference.

**Medium priority (deepens existing nodes):**
4. **A dedicated digital-advice / robo-advisor source.** The robo-advisor and hybrid-advice nodes (`★ G178`, Z2.9, Z5.5) are built from general knowledge — Berns mentions robo-advisors only in passing, and the field's economics, scale, and product evolution are post-source. → Add a current fintech/digital-advice source. **(Brief explicitly predicted this gap.)**
5. **A direct-indexing / personalized-portfolio source.** Direct indexing (`★ G179`, Z2.10, Z3.4) — its tax-alpha mechanics, capacity limits, and the technology enabling it for non-UHNW investors — appears in *none* of the Drive sources and is built entirely on current knowledge. → Add a current direct-indexing/tax-management source. **(Brief explicitly predicted this gap.)**
6. **A private-banking and UHNW/family-office source.** Private banking (`★ G176`, Z2.7) and the family office (`★ G177`, Z2.8, Z5.4) are touched only lightly by Monroe; their structures, economics, lending and direct-investing practices, and governance need a dedicated source. → Add a private-banking and/or family-office reference.
7. **A tax-code / account-rules reference.** The tax-advantaged-account rules, contribution limits, RMD rules, and tax-rate/bracket details (`★ G168`, Z1.7, Z4.3) are US-centric and change yearly — described here at a stable conceptual level but needing a current, jurisdiction-aware reference. → Add a current tax reference.

**Recency gaps (the sources run to ~2005–2025; flag for every node touched — this module's other defining weakness):**
8. **Digital advice, direct indexing, and personalization at scale (Z2.9, Z2.10, Z5.5).** Robo-advisors, hybrid models, single-stock tax-loss harvesting for the masses, and AI in advice are largely *post-2015* and outside the sources — the single most important current structural shift in the module, and the one the brief flagged in advance.
9. **The alternatives-in-the-wealth-channel convergence (Z2.8, Z5.3, Z5.4, Z5.5).** Evergreen/interval/semi-liquid PE, private-credit, and hedge-fund vehicles pushing into private (and even mass-affluent) wealth portfolios is a 2018–2025 phenomenon. *Shared living gap with PE Z5.22, AM Z5.6, HF Z5.6, and Credit Z5.14.* → Current product/distribution sources.
10. **The fiduciary-standard regulatory saga (Z1.9, Z5.2).** Reg BI, the on-again/off-again DOL fiduciary rules for retirement advice, and the state-by-state and global patchwork are a live, shifting 2016–2025 story. → Current advice-regulation sources.
11. **The great wealth transfer demographics (Z2.6, Z5.5).** The scale of the intergenerational transfer now underway, and its reshaping of the client base toward heirs with different values and lower advisor loyalty, is a current strategic story the sources predate. → Current industry/demographic material.
12. **AI and the advisor's role (Z4.1, Z5.5).** AI augmenting (or threatening) planning, coaching, and advice delivery post-dates the sources. *Shared live gap with the AM map (AM Part 9, item 12), the HF map, and the IB map.*

**Build note:** as with the prior five maps, every `GAP:`/recency-flagged node should attach to its future source at the flagged connection point — when a CFP-curriculum text, a decumulation-research source, a trusts-and-estates treatise, a digital-advice/direct-indexing source, or a family-office reference enters the Drive, its concepts become new nodes that clip onto these seams. The graph grows where it's marked to grow. Notably, this module inverts the prior module's source problem: where Asset Management had *active-investing classics anchoring a passive subject*, Wealth Management has a *modern, well-sourced investing-and-risk spine* (Berns, Swensen) but a *popular-trade-book estate/tax spine* and *no source at all* for its most modern territory (digital advice, direct indexing) — so its gaps cluster at the two ends (the professional-standards end and the bleeding-edge-technology end) rather than in the middle.

---

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 8 Investigation (46%) and 6 Observation (51%). Which nodes most need that content, and which sources supply it?
2. 35 of 35 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: Asset Management, Private Equity, Hedge Funds. It has no links with: Equity Research, Venture Capital, Macro & Economics, Information Technology (Sector), Energy (Sector). Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 22 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/wealth-management/zones/`.

### Zone 1 — The Wealth Management Ecosystem

#### `wealth-management.z1.1` — What Is Wealth Management?

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** The business of managing the whole financial life of an individual or family — planning, investing, tax, retirement, and estate — on their behalf and in their interest, organized around the family's goals over a finite human lifetime rather than around beating a market benchmark.

**Explainer (DOCUMENTED):**

- The simple model: a household has goals (retire comfortably, send kids to college, leave a legacy), a finite and shifting time horizon, a tax bill, and limited capacity to bear loss — and wealth management coordinates everything (not just the portfolio) toward those goals.
- What makes it wealth management and not asset management: it is goal-relative, not benchmark-relative (G160 vs. ★ G157); it is comprehensive (investing is one piece of a plan that also covers tax, insurance, retirement, and estate — G159); it is finite-horizon and tax-paying (an individual dies, decumulates, and pays taxes, where an endowment is perpetual and tax-exempt); and it is relationship-driven (the advisor coaches a person through fear and greed — G161).
- The spectrum of who is served: from mass-affluent households (served by advisors, platforms, and increasingly robo-advisors) through high-net-worth (HNW, served by private banks and full-service advisors) to ultra-high-net-worth (UHNW, served by family offices) — one continuum by complexity and assets.
- What the advisor actually delivers: a financial plan, an asset allocation built from low-cost products, ongoing rebalancing and tax management, retirement-income and estate coordination, and — most valuable and least visible — behavioral coaching.
- The size and centrality of the industry: the channel through which the products of every other module reach households — the retail demand side for the funds asset managers run, the IPOs and bonds banks underwrite, and (for the wealthy) the PE, credit, and hedge funds the alternatives world produces.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.1` What Is Asset Management? *(module: Asset Management)* — “and across the aisle: AM Z1.1 (the institutional buy-side it mirrors)” [INFERRED type: contrast / boundary]
- → `asset-management.z1.9` Where Asset Management Sits on the Buy-Side *(module: Asset Management)* — “AM Z1.9 (where AM flags this very module)”
- → `asset-management.z5.3` Distribution & the Client Relationship *(module: Asset Management)* — “AM Z5.3 (the advisor channel as AM's distribution)”
- → `wealth-management.z1.2` The Individual vs. the Institution: Wealth Management vs. Asset Management — “Z1.2 (the contrast with AM)” [INFERRED type: contrast / boundary]
- → `wealth-management.z1.3` Financial Planning: The Whole-Life Lens — “Z1.3 (G159 financial planning)”
- → `G159` Financial planning / the financial plan — “Z1.3 (G159 financial planning)”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor relationship”
- → `G155` Fiduciary duty / the prudent investor *(module: Asset Management)* — “★ G155 fiduciary duty”
- → `G138` The index fund *(module: Asset Management)* — “★ G138 index fund (the core product it sells). **GAP: a current source for industry size”

**Referenced by (DERIVED):** 3 node(s) — `sector-financials.z2.2` Insurance: The Business That Gets Paid Before It Pays; `sector-financials.z2.3` The Fee Machines: Capital Markets & Asset-Light Financials; `wealth-management.z5.5` Where Wealth Management Is Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a current source for industry size, the advice-channel landscape, and the mass-affluent/HNW/UHNW segmentation

#### `wealth-management.z1.2` — The Individual vs. the Institution: Wealth Management vs. Asset Management

- local ID `Z1.2` · tag `core`
- **Quick definition (DOCUMENTED):** Wealth management and asset management are the two halves of the money-management world split by whose money and what objective — asset management runs institutions' (and pooled retail) money against a benchmark at scale; wealth management runs a family's money against that family's goals over a human life — the same products and analytics, opposite seats.

**Explainer (DOCUMENTED):**

- The shared ground: both invest in (mostly) the same liquid securities, both use the same allocation and product toolkit (★ G143–★ G149), both are fiduciary disciplines, and wealth management is in large part the distribution channel that buys what asset managers build (AM Z5.3).
- The divide, axis by axis: objective (a goal/liability for a specific family, G160, vs. a benchmark-relative return, ★ G157); horizon (finite and shifting, ending in death and bequest, vs. perpetual or rolling); taxes (an individual pays real taxes on every gain and dividend — G166 — where the index, the endowment, and the 401(k) do not, making tax the individual's defining problem); the balance sheet (a household's biggest early asset is human capital, G162, which no institution has); decumulation (an individual must eventually turn the portfolio into lifetime income, G169 — an institution rarely "spends down" to zero); and the relationship (a person needs coaching, G161, where an institution's board does not).
- The unifying reframe, in Swensen's own words and books: Pioneering Portfolio Management is the institutional manual (the endowment model, ★ G154); Unconventional Success is its individual sibling — and its conclusion is that the endowment model does not transfer to individuals (who lack elite manager-selection resources), so the right answer for nearly all households is the opposite of the endowment's active-alternatives tilt: low-cost, broadly-diversified, equity-oriented, tax-aware indexing.
- Where the line blurs: the wealthiest individuals (UHNW, family offices, G177) can access the endowment model's alternatives (★ G9, ★ G56), and the giant asset managers now build wealth-channel and direct-indexing products — so the two worlds increasingly converge at the top and through technology (Z5).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.1` What Is Asset Management? *(module: Asset Management)* — “**AM Z1.1 / AM Z1.2** (the asset-management side of this map)”
- → `asset-management.z1.2` The Buy-Side's Two Halves: Asset Management vs. Hedge Funds *(module: Asset Management)* — “**AM Z1.1 / AM Z1.2** (the asset-management side of this map)”
- → `asset-management.z2.11` The Endowment Model *(module: Asset Management)* — “**AM Z2.11** (the endowment model this contrasts with)” [INFERRED type: contrast / boundary]
- → `asset-management.z1.9` Where Asset Management Sits on the Buy-Side *(module: Asset Management)* — “AM Z1.9 (AM's flag to WM). *This is the spine of the whole module — build it as a featured cross-module node”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing”
- → `G157` Relative (benchmark-relative) return *(module: Asset Management)* — “★ G157 relative return (the contrast)” [INFERRED type: contrast / boundary]
- → `G154` The endowment model *(module: Asset Management)* — “★ G154 endowment model (the institutional seat)”
- → `G162` Human capital — “G162 human capital”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing”
- → `G169` Retirement decumulation — “G169 decumulation”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor relationship”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z1.1` What Is Wealth Management?

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.1` What Is Wealth Management? (zone_order)

#### `wealth-management.z1.3` — Financial Planning: The Whole-Life Lens

- local ID `Z1.3` · tag `global` · home of `G159` Financial planning / the financial plan
- **Quick definition (DOCUMENTED):** The comprehensive, ongoing process of organizing a household's entire financial life — cash flow, saving, debt, insurance, investments, taxes, retirement, and estate — into one coordinated plan aimed at the family's goals, of which managing the portfolio is only a single component.

**Explainer (DOCUMENTED):**

- The scope that separates planning from investing: a financial plan covers cash-flow and budgeting, debt management, emergency reserves, insurance and risk protection (life, disability, liability), investment management, tax planning (G166), retirement planning (G169), and estate planning (G173) — the portfolio is one chapter, not the book.
- The planning process (the CFP-style loop): establish the relationship and goals → gather data → analyze the current state → develop recommendations → implement → monitor and revise — a repeating cycle, not a one-time document.
- Goals as the organizing principle (G160): every recommendation traces back to a specific, dated, prioritized goal; the plan's job is to make the trade-offs among goals explicit (save more now vs. retire later vs. leave a legacy) and fund them in priority order.
- The investment policy statement, individual version: the household's written objectives, constraints, risk capacity (G163), and target allocation — the personal analogue of the institution's IPS (AM Z3.1) and policy portfolio (★ G144).
- Why the plan, not the portfolio, is the product: the largest financial outcomes for most households come from planning decisions — how much to save, when to retire, how to insure, how to structure the estate, how to manage taxes — not from squeezing extra basis points out of security selection.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z3.1` Setting the Mandate & the Benchmark *(module: Asset Management)* — “Z3.1 (the planning process as the front of the WM "deal" flow)” [note attribution ambiguous]
- → `wealth-management.z3.1` Discovery & the Financial Plan — “Z3.1 (the planning process as the front of the WM "deal" flow)” [note attribution ambiguous]
- → `G159` Financial planning / the financial plan — “G159 (this node)”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing”
- → `G169` Retirement decumulation — “G169 retirement decumulation”
- → `G173` Estate planning — “G173 estate planning”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor relationship”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z1.1` What Is Wealth Management?

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a CFP-curriculum or financial-planning-process text — Monroe and Berns cover pieces, but not the integrated professional planning standard

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.2` The Individual vs. the Institution: Wealth Management vs. Asset Management (zone_order)

#### `wealth-management.z1.4` — Client Segments & Channels

- local ID `Z1.4` · tag `core`
- **Quick definition (DOCUMENTED):** Wealth management serves a spectrum of households — from mass-affluent to ultra-high-net-worth — through a matching spectrum of channels, from low-cost robo-advisors and platforms up to bespoke single-family offices, with service intensity and customization rising with assets and complexity.

**Explainer (DOCUMENTED):**

- The segments: mass-market / mass-affluent (modest to a few million in investable assets — served by advisors, broker-dealers, fund platforms, and robo-advisors); high-net-worth (HNW, roughly single-digit millions and up — full-service advisors and private banks); very-high and ultra-high-net-worth (VHNW/UHNW, tens of millions and up — private banks' top tier, multi-family and single-family offices).
- The channels, low- to high-touch: the robo-advisor (G178, automated, cheapest, mass-market); the independent RIA / financial advisor (fee-based planning and investment management); the wirehouse / broker-dealer (the traditional brokerage channel, historically commission-driven); private banking (G176, the bank's bundled HNW service); the multi-family office and single-family office (G177, the UHNW pinnacle).
- How needs change up the spectrum: mass-affluent clients need low-cost allocation, planning, and behavioral discipline; HNW clients add tax complexity, concentrated-stock and liquidity-event management, and estate planning; UHNW families add bespoke alternatives access (★ G9), multi-generational governance, philanthropy, and operating-business and direct-investment complexity.
- The economics of service intensity: low-asset clients are served profitably only at scale and through technology (the robo and platform model); high-asset clients support the cost of a dedicated team — which is why the industry is barbelling into cheap digital advice at one end and high-touch family-office service at the other.
- The liquidity-event pipeline: many wealth-management clients are created by an event — a company sale, an IPO (★ G102), an inheritance, a large equity-comp vesting — which is where concentrated-stock management and the whole planning apparatus first engage.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z5.3` Distribution & Reaching Households — “Z5.3 (distribution, from the AM side). **GAP: current segmentation data and the advice-channel competitive landscape.**”
- → `G176` Private banking — “G176 private banking”
- → `G177` The family office — “G177 the family office”
- → `G178` The robo-advisor / digital advice — “G178 robo-advisor”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor relationship”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (the alternatives UHNW clients reach)”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★ G102 the IPO process (the liquidity event that creates clients)”

**Referenced by (DERIVED):** 3 node(s) — `wealth-management.z2.1` The Wealth Management Approach Spectrum; `wealth-management.z2.7` Private Banking; `wealth-management.z5.3` Distribution & Reaching Households

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — current segmentation data and the advice-channel competitive landscape

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.3` Financial Planning: The Whole-Life Lens (zone_order)

#### `wealth-management.z1.5` — Human Capital & the Individual's Balance Sheet

- local ID `Z1.5` · tag `global` · home of `G162` Human capital
- **Quick definition (DOCUMENTED):** The largest asset most people own early in life is not their portfolio but their human capital — the present value of their future earnings — and treating it as a (usually bond-like) balance-sheet asset that depletes over a working life is the key to sizing how much investment risk a person can actually take.

**Explainer (DOCUMENTED):**

- The concept (Berns): human capital = the PV of future labor income. For a young worker it dwarfs financial capital; over a career it is steadily converted into financial capital (you sell your labor, save the proceeds), so it shrinks toward zero by retirement.
- Why it reshapes risk-taking: if your large human-capital "asset" is bond-like and stable (a tenured professor, a civil servant), your total balance sheet is already heavily "in bonds," so your financial portfolio can hold more equity early on; if your human capital is equity-like and volatile (a commission trader, a startup founder, someone whose income tracks the market), your financial portfolio should hold less. The portfolio's job is to balance the whole balance sheet, not just the investable part.
- The lifecycle implication (G165): young → human-capital-rich and financial-capital-poor → take more financial risk and save aggressively; old → human-capital-poor → de-risk, because there is no longer a long earnings stream to recover from a market loss. This is the theoretical engine under the glide path (G164) and target-date funds.
- The connection to risk capacity (G163): a big slug of safe human capital raises a household's capacity to bear portfolio risk; as human capital depletes, capacity falls — which is why a sensible glide path de-risks with age.
- The frontier and the simplification Berns makes: ideally the volatility and market-correlation of human capital would drive the allocation directly; in practice most planning (and Berns's own model) treats human capital as bond-like and instead anchors on whether the household is saving enough to fund its goals (standard-of-living risk / discretionary wealth, Z1.6).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z2.10` Multi-Asset & Asset Allocation Strategies *(module: Asset Management)* — “Z2.10 (target-date funds)” [note attribution ambiguous]
- → `wealth-management.z2.10` Direct Indexing — “Z2.10 (target-date funds)” [note attribution ambiguous]
- → `G162` Human capital — “G162 (this node)”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity”
- → `G164` Time horizon & the glide path — “G164 glide path”
- → `G165` Lifecycle investing — “G165 lifecycle investing”
- → `G169` Retirement decumulation — “G169 decumulation (human capital ≈ 0 by here)”
- → `G143` Asset allocation (strategic vs. tactical) *(module: Asset Management)* — “★ G143 asset allocation (human capital is the hidden asset class)”
- → `G146` Diversification *(module: Asset Management)* — “★ G146 diversification (job + portfolio should diversify each other — don't load the 401(k) with employer stock)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — human-capital modeling depth (volatility, correlation, labor flexibility) — Berns flags this as a simplification

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.4` Client Segments & Channels (zone_order)

#### `wealth-management.z1.6` — Risk Capacity vs. Risk Tolerance

- local ID `Z1.6` · tag `global` · home of `G163` Risk capacity vs. risk tolerance
- **Quick definition (DOCUMENTED):** Two different things the industry constantly conflates: risk tolerance is how much volatility a client can emotionally stomach (a psychological preference); risk capacity is how much risk their goals and balance sheet can actually withstand (a financial constraint) — and a prudent portfolio is governed by the lower of the two.

**Explainer (DOCUMENTED):**

- The distinction (Berns's core idea): tolerance is subjective (a feeling, measurable but irrational — Berns measures it with three lottery-style questionnaires for risk aversion, loss aversion, and reflection); capacity is objective (set by the goals, the time horizon, the savings rate, and the balance sheet). The two are independent and frequently in conflict.
- Standard-of-living risk and discretionary wealth (Berns's engine): capacity is made concrete through discretionary wealth (assets minus the present value of the liabilities/goals) and standard-of-living risk (SLR, an inverse measure of the probability of meeting goals). When SLR is high (goals barely funded), risk aversion must be moderated upward — the client can't afford to take the risk they might emotionally want; when SLR is low (goals over-funded), the client's natural risk tolerance can govern.
- The "use the lower of the two" rule: you never run a portfolio at a risk level above the client's capacity, no matter how high their tolerance (a thrill-seeker near a hard goal must still de-risk); and you generally don't run far below capacity if that would fail to fund the goals (an over-cautious client with under-saved goals may need more equity, paired with coaching). Berns frames this as deploying the higher of subjective and objective risk aversion.
- Time-varying tolerance: risk tolerance itself drifts — clients feel more risk-averse after losses (the "break-even effect") and less after gains (the "house-money effect") — so the advisor should measure it periodically and anchor on the average-environment level, a core behavioral-coaching task (G161).
- Why this is the heart of suitability: matching the portfolio to capacity (not just stated tolerance) is the substance of acting in the client's best interest (G181) — and the most common planning error is letting a client's high tolerance override their low capacity, or vice versa.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z3.2` Goals, Risk-Profiling & the Allocation Decision — “Z3.2 (allocation under capacity).”
- → `G163` Risk capacity vs. risk tolerance — “G163 (this node)”
- → `G162` Human capital — “G162 human capital (raises capacity)” [INFERRED type: causal]
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing (each goal sets a capacity)”
- → `G164` Time horizon & the glide path — “G164 glide path (capacity falls with horizon)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (managing time-varying tolerance)”
- → `G181` Fiduciary vs. suitability — “G181 fiduciary vs. suitability (matching to capacity *is* the best-interest test)” [INFERRED type: contrast / boundary]
- → `G116` Drawdown & volatility *(module: Hedge Funds)* — “★ G116 drawdown/volatility (what tolerance is a tolerance *for*)”

**Real-world layer (DOCUMENTED):** Berns Ch. 2 (the client risk profile; SLR; discretionary wealth).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.5` Human Capital & the Individual's Balance Sheet (zone_order)

#### `wealth-management.z1.7` — Tax-Advantaged Accounts: The Wrappers

- local ID `Z1.7` · tag `global` · home of `G168` Tax-advantaged accounts (the wrappers)
- **Quick definition (DOCUMENTED):** The account types that shelter investment growth from tax — tax-deferred and tax-free retirement accounts plus targeted vehicles for education and health — whose contribution limits, tax treatment, and withdrawal rules frame the entire household saving-and-decumulation plan.

**Explainer (DOCUMENTED):**

- The two big tax treatments: tax-deferred (traditional IRA / 401(k): contributions may be pre-tax, growth is untaxed, withdrawals are taxed as ordinary income) vs. tax-free (Roth IRA / Roth 401(k): contributions are after-tax, growth and qualified withdrawals are tax-free) — the central "pay tax now or later?" decision, driven by whether you expect a higher tax rate now or in retirement.
- The account menagerie (Swensen's "alphanumeric soup"): IRAs, 401(k)/403(b)/457 employer plans, SEP and SIMPLE IRAs for the self-employed, 529 education-savings accounts (tax-free for qualified education), and HSAs (the triple-tax-advantaged health account) — each with its own limits, rules, and ideal use.
- Why the wrapper matters as much as the investment: sheltering high-tax assets inside these accounts is the single most powerful lever an individual has to close the gap between pre-tax and after-tax return (Swensen: taxes can cost a taxable equity investor multiple percentage points a year) — which is why asset location (G166) decides what goes in which wrapper.
- The contribution-and-withdrawal rules that shape the plan: annual contribution limits, early-withdrawal penalties, required minimum distributions (RMDs) that force taxable withdrawals from traditional accounts in later life, and the Roth's absence of RMDs — all of which drive both the accumulation plan and the decumulation order (Z4).
- The estate angle: retirement accounts pass by beneficiary designation (outside the will), and inherited-account rules (the "see-through trust," the 10-year payout) make them a distinct estate-planning problem (G173).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.7` Fiduciary Duty & the Prudent Investor *(module: Asset Management)* — “AM Z1.7 (the institution's tax-exemption — *the wrapper an endowment gets for free*). **GAP: a current tax-code/account-rules reference — limits and rules change yearly and are jurisdiction-specific (US-centric here).**”
- → `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching — “Z4.1 (decumulation sequencing)”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 (this node)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing & asset location”
- → `G167` Tax-loss harvesting — “G167 tax-loss harvesting (a *taxable*-account technique — the wrappers are where you *don't* need it)”
- → `G169` Retirement decumulation — “G169 decumulation (withdrawal order across wrappers)”
- → `G159` Financial planning / the financial plan — “G159 financial planning”
- → `G173` Estate planning — “G173 estate planning (beneficiary designations, inherited accounts)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a current tax-code/account-rules reference — limits and rules change yearly and are jurisdiction-specific (US-centric here

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.6` Risk Capacity vs. Risk Tolerance (zone_order)

#### `wealth-management.z1.8` — How Advisors Get Paid: Fee Models

- local ID `Z1.8` · tag `global` · home of `G180` Wealth-management fee models
- **Quick definition (DOCUMENTED):** Advice is paid for in a few distinct ways — a percentage of assets under management, flat or hourly fee-only planning, commissions on products sold, or a fee-based hybrid — and each model embeds different incentives and conflicts the client must understand to know whose interest is being served.

**Explainer (DOCUMENTED):**

- The AUM model (dominant): the advisor charges an annual percentage of assets managed (often ~1%, declining for larger accounts) — aligning the advisor with growing the portfolio, but charging the same whether or not advice adds value, and creating conflicts around advice that reduces AUM (paying off a mortgage, buying an annuity, gifting to heirs).
- Fee-only / flat / hourly planning: the advisor is paid directly by the client for advice (a retainer, a project fee, an hourly rate) and sells no products — the model with the fewest product conflicts, and the one most cleanly aligned with planning (G159) rather than asset-gathering.
- Commission: the advisor (historically a broker) is paid by the product provider when the client buys a fund, annuity, or insurance policy — the model with the sharpest conflict, since it rewards selling the highest-commission product rather than the best one (the abuse Swensen documents in the for-profit fund industry).
- Fee-based (hybrid): a mix — an AUM or planning fee plus commissions on some products — common and legitimate but requiring disclosure, because the conflicts of both models coexist.
- Why the model is inseparable from the fiduciary question (G181): how someone is paid shapes whose interest they serve — which is exactly why the fiduciary-vs-suitability distinction (Z1.9) matters most where commissions and product sales are involved. The cost-drag arithmetic (★ G150) applies to advice fees too: a 1% AUM fee, compounded over decades, is a large share of lifetime return — so the fee must buy commensurate planning and behavioral value (G161).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z5.1` The Wealth Manager as a Business — “Z5.1 (the WM firm as a business).”
- → `G180` Wealth-management fee models — “G180 (this node)”
- → `G181` Fiduciary vs. suitability — “G181 fiduciary vs. suitability” [INFERRED type: contrast / boundary]
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor's value (what the fee must buy)”
- → `G150` The cost/fee drag (Bogle's arithmetic) *(module: Asset Management)* — “★ G150 cost/fee drag (advice fees compound too)”
- → `G151` AUM-based fee economics & scale *(module: Asset Management)* — “★ G151 AUM economics (the advisor's business is an AUM business)”
- → `G8` Management fee *(module: Private Equity)* — “★ G8 management fee (the *product* fee layered under the advice fee — the "fee on a fee" problem)”
- → `G158` The active-vs-passive debate *(module: Asset Management)* — “★ G158 the active-vs-passive debate (cheap products make the advice fee more visible)”

**Real-world layer (DOCUMENTED):** Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.7` Tax-Advantaged Accounts: The Wrappers (zone_order)

#### `wealth-management.z1.9` — Fiduciary vs. Suitability

- local ID `Z1.9` · tag `global` · home of `G181` Fiduciary vs. suitability
- **Quick definition (DOCUMENTED):** The defining standard-of-care question in advice: a fiduciary must act in the client's best interest and put the client first; a (historically lower) suitability standard required only that a recommendation be "suitable" — a distinction that decides whose interest wins when advisor and client incentives diverge.

**Explainer (DOCUMENTED):**

- The two standards: a fiduciary (a registered investment adviser, a true financial planner) owes duties of loyalty and care — act solely in the client's interest, disclose and manage conflicts, control costs; a suitability standard (historically the broker-dealer world) required only that a product fit the client's situation, even if a cheaper or better one existed and even if the broker earned more on the one sold.
- Why it matters in dollars: under suitability, a broker could sell a high-commission, high-fee fund that was "suitable" but inferior — the precise mechanism by which, in Swensen's account, the for-profit fund industry extracted wealth from individuals. The fiduciary standard is meant to close that gap.
- The same duty, two seats (the cross-module link): this is the individual-facing version of the fiduciary duty an asset manager owes its fund (★ G155) and a GP owes its LPs (PE Z1.20) — the same legal and ethical concept, here owed by an advisor to a person rather than by a manager to a pool.
- The regulatory patchwork and its motion: the standard varies by who the advisor is (RIA vs. broker-dealer), by jurisdiction, and over time (the US has moved toward — and partly back from — a uniform best-interest standard; Reg BI; the on-again/off-again fiduciary rules for retirement advice) — a live, contested area.
- The practical client takeaway: ask how the advisor is paid (G180) and what standard they're held to — the two questions that, together, reveal whose interest comes first.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.20` The GP–LP Relationship (foundations) *(module: Private Equity)* — “**PE Z1.20** (the GP's fiduciary duty to LPs)”
- → `asset-management.z1.7` Fiduciary Duty & the Prudent Investor *(module: Asset Management)* — “**AM Z1.7** (the manager's fiduciary duty — *the same node, fund seat*). **GAP: jurisdiction- and regulation-specific advice law (Reg BI, the DOL fiduciary saga, the global patchwork) — recency.**”
- → `wealth-management.z4.4` Life Events & Estate Maintenance — “Z4.4 (acting in the client's interest through life events)”
- → `G181` Fiduciary vs. suitability — “G181 (this node)”
- → `G180` Wealth-management fee models — “G180 fee models”
- → `G155` Fiduciary duty / the prudent investor *(module: Asset Management)* — “★ G155 fiduciary duty (the institutional/GP version — *the same duty*)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor relationship”
- → `G150` The cost/fee drag (Bogle's arithmetic) *(module: Asset Management)* — “★ G150 cost/fee drag (the cost the duty obliges controlling)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — jurisdiction- and regulation-specific advice law (Reg BI, the DOL fiduciary saga, the global patchwork) — recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.8` How Advisors Get Paid: Fee Models (zone_order)

#### `wealth-management.z1.10` — Where Wealth Management Sits Among the Modules

- local ID `Z1.10` · tag `core`
- **Quick definition (DOCUMENTED):** The map of where wealth management touches the five sibling modules — as the individual-client counterpart to Asset Management, the retail (and HNW) demand for the products every other module builds, the place the institutional allocator's seat gets a private-client mirror, and the channel through which households reach public markets, funds, and (for the wealthy) alternatives.

**Explainer (DOCUMENTED):**

- WM ↔ Asset Management: the two halves of the money-management world (Z1.2) — same products and analytics, split by individual-vs-institutional objective; wealth management is also AM's distribution channel (AM Z5.3) and the buyer of its funds. The densest seam in this module.
- WM ↔ the institutional allocator (the LP-side mirror): the endowment/pension/foundation seat (AM Z5.4, ★ G154, and the LP-side nodes of PE Z5, HF Z5, Credit Z5) has a private-client mirror — the family office (G177) and the HNW investor who, like a mini-endowment, sets a policy portfolio, selects managers, and (uniquely) plans around taxes, a finite horizon, and an estate. The endowment model is the contrast that defines the individual's problem.
- WM ↔ Investment Banking: wealth-management clients are often created by IB events — the founder whose company is sold or taken public (★ G102), the executive with concentrated equity comp — and the resulting liquidity event is where concentrated-stock management and the whole planning apparatus engage; the wealthy also buy the IPOs and bond deals IB underwrites.
- WM ↔ Private Equity, Private Credit & Hedge Funds: for HNW/UHNW clients, wealth management is the retail-and-private-wealth demand for alternatives — the PE, private-credit, and hedge-fund products (★ G9, ★ G56, ★ G57) that the democratization/evergreen-vehicle trend (PE Z5.22, AM Z5.6) is pushing down into the wealth channel; the individual is the ultimate LP (★ G7), reaching these funds through advisors, feeders, and now semi-liquid vehicles.
- The unifying lesson: one capital market, now six seats — the bank advises and finances, PE owns private companies, private credit lends and holds, the hedge fund trades for absolute return, the asset manager holds for a benchmark at scale, and the wealth manager plans, allocates, and coaches a family's money across a human life — assembling the products of all five into one household's goals.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.9` Where Asset Management Sits on the Buy-Side *(module: Asset Management)* — “**AM Z1.9** (the asset-management side of this map — *where AM names WM*)”
- → `asset-management.z5.4` The Institutional Allocator's Seat *(module: Asset Management)* — “**AM Z5.4** (the institutional allocator the family office mirrors)” [INFERRED type: contrast / boundary]
- → `private-equity.z5.22` The Evolution & Future of PE *(module: Private Equity)* — “**PE Z5.22** (retail democratization of PE)”
- → `asset-management.z5.6` Where Asset Management Is Heading *(module: Asset Management)* — “**AM Z5.6** (the wealth-channel push). *This is the module's "how it all connects" hub — build it as the WM counterpart to AM Z1.9.*”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing”
- → `G177` The family office — “G177 the family office”
- → `G154` The endowment model *(module: Asset Management)* — “★ G154 endowment model (the allocator mirror)” [INFERRED type: contrast / boundary]
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★ G102 the IPO process (the client-creating event)”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G7 LP (the individual as ultimate LP)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (alternatives in the wealth channel)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.9` Fiduciary vs. Suitability (zone_order)

### Zone 2 — Types of Wealth Management (Strategy & Service Branches)

#### `wealth-management.z2.1` — The Wealth Management Approach Spectrum

- local ID `Z2.1` · tag `core`
- **Quick definition (DOCUMENTED):** A map of how an individual's money is actually run — from a single low-cost goals-based portfolio, through lifecycle glide paths and the decumulation and estate problems unique to a human life, to the channels (robo to family office) that deliver the service at every level of wealth.

**Explainer (DOCUMENTED):**

- The axes that differentiate the branches: the investing approach (a benchmark-relative product vs. a goals-based, tax-aware, lifecycle-shaped portfolio for this family); the life stage (accumulation → decumulation → transfer); and the service channel and client tier (robo/mass-affluent → advisor/HNW → family office/UHNW).
- How each branch adds value: goals-based investing aligns the portfolio to what the money is for; lifecycle/glide-path management aligns risk to age and human capital; decumulation solves income for life; estate planning and transfer solve passing it on intact; and the channels solve delivery at a viable cost for each wealth tier.
- The reused investment engine: every investing branch here is built from the Asset Management product spine (★ G137–★ G149) — index funds, ETFs, asset allocation, diversification, rebalancing — reused, not rebuilt; what's new is the individual vantage (goals, taxes, horizon, behavior) wrapped around those products.
- Where the branches sit by client tier: mass-affluent households get goals-based allocation and lifecycle products through advisors and robo-advisors; HNW households add tax management, decumulation, and estate planning; UHNW families add bespoke alternatives, multi-generational transfer, and family-office service.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z1.4` Client Segments & Channels — “Z1.4 (the client segments these serve). ## Branch 2A — The Individual's Investing Approach”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing (the master approach)”
- → `G164` Time horizon & the glide path — “G164 glide path”
- → `G169` Retirement decumulation — “G169 decumulation”
- → `G173` Estate planning — “G173 estate planning”
- → `G176` Private banking — “G176/G177/G178 the channels”
- → `G177` The family office — “G176/G177/G178 the channels”
- → `G178` The robo-advisor / digital advice — “G176/G177/G178 the channels”
- → `G143` Asset allocation (strategic vs. tactical) *(module: Asset Management)* — “★ G143 asset allocation (the reused engine)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z1.10` Where Wealth Management Sits Among the Modules (zone_order); `wealth-management.z1.4` Client Segments & Channels (connects_to_hint)

#### `wealth-management.z2.2` — Goals-Based Investing & Bucketing

- local ID `Z2.2` · tag `global` · home of `G160` Goals-based investing & bucketing
- **Quick definition (DOCUMENTED):** Structuring a household's portfolio around its specific, dated goals rather than around beating a benchmark — often by dividing wealth into separate "buckets," each goal with its own time horizon, risk level, and asset mix, so the money is managed for what it's for.

**Explainer (DOCUMENTED):**

- The core reframe (the AM↔WM hinge): success is funding the goals, not beating an index (★ G157). A retiree whose plan funds every goal has won even if a benchmark was missed; an investor who beat the market but can't retire has lost. The benchmark is the family's own life, and the operative risk is failing to meet a goal — a richer idea than tracking error (★ G141) or drawdown (★ G116).
- The bucketing method: carve wealth into goal-buckets by horizon — a near-term safety bucket (cash and short bonds for spending and emergencies), an intermediate bucket (balanced, for goals 5–15 years out), and a long-term growth bucket (equity-heavy, for distant goals and legacy) — each invested to its own capacity (G163) and horizon (G164). Mental-accounting made into portfolio structure.
- How it connects to capacity and human capital: each goal carries its own risk capacity (a hard, near-term goal can bear little risk; a soft, distant one can bear much), and the whole structure is anchored by whether the household is saving enough to fund the goals (Berns's discretionary-wealth/SLR engine, Z1.6).
- The behavioral payoff (G161): bucketing helps clients stay the course — a market crash is easier to endure when the near-term spending bucket is visibly safe and only the long-term bucket is down, which is exactly when behavioral coaching keeps a client from selling.
- The honest tension: goals-based bucketing can be less mean-variance "efficient" than a single optimized portfolio (you may hold more cash than a pure optimizer would) — but the behavioral and goal-clarity benefits usually outweigh the small theoretical cost, the same way the policy portfolio's discipline beats tactical cleverness for institutions.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.4` Relative Return & the Benchmark *(module: Asset Management)* — “AM Z1.4 (relative return — *the seat this contrasts with*).” [INFERRED type: contrast / boundary]
- → `wealth-management.z3.2` Goals, Risk-Profiling & the Allocation Decision — “Z3.2 (allocation under goals)”
- → `G160` Goals-based investing & bucketing — “G160 (this node)”
- → `G157` Relative (benchmark-relative) return *(module: Asset Management)* — “★ G157 relative return (the contrast — *the featured AM↔WM disambiguation*)” [INFERRED type: contrast / boundary]
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity”
- → `G164` Time horizon & the glide path — “G164 time horizon & glide path”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching”
- → `G143` Asset allocation (strategic vs. tactical) *(module: Asset Management)* — “★ G143 asset allocation (applied per bucket)” [INFERRED type: application]
- → `G146` Diversification *(module: Asset Management)* — “★ G146 diversification”
- → `G144` The policy portfolio *(module: Asset Management)* — “★ G144 policy portfolio (the institutional analogue)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z3.2` Goals, Risk-Profiling & the Allocation Decision

**Real-world layer (DOCUMENTED):** Berns (goals and SLR as the allocation driver); the goals-based-investing literature.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.1` The Wealth Management Approach Spectrum (zone_order)

#### `wealth-management.z2.3` — Lifecycle Investing & Target-Date

- local ID `Z2.3` · tag `global` · home of `G165` Lifecycle investing · also hosts `G164`
- **Quick definition (DOCUMENTED):** The framework that treats investing as a multi-decade arc shaped by age, human capital, and goals — aggressive accumulation when young and human-capital-rich, steady de-risking and then decumulation in retirement — operationalized for the masses by the target-date fund's automatic glide path.

**Explainer (DOCUMENTED):**

- The lifecycle arc (G165): the right portfolio changes predictably over a life — high equity early (long horizon, large bond-like human capital to lean on, G162), declining equity toward and through retirement (shrinking horizon, depleting human capital, rising sequence risk, G171). Investing is not one allocation but a path.
- The glide path (G164) as the engine: the planned schedule of de-risking with age — the individual's policy portfolio that moves. Berns shows the same de-risking can be derived bottom-up from a household's funding status (discretionary wealth/SLR) rather than imposed top-down from age alone, which personalizes it to savers vs. over-spenders.
- Target-date funds (TDFs): the mass-market product that bundles the whole arc — pick a retirement year, and the fund automatically rides the glide path from equity-heavy to bond-heavy — now the default in most 401(k) plans and the single most important vehicle for ordinary retirement savers. (This is the same product the AM map flags at AM Z2.10, here seen from the individual saver's seat.)
- Where TDFs fall short for wealth management: a one-size-fits-a-birth-year glide path ignores the individual's goals, tax situation, human-capital riskiness, and total balance sheet — exactly the personalization a wealth manager (or a sophisticated robo, G178) adds on top.
- The theory-vs-practice debate: aggressive lifecycle theory (e.g., young investors using leverage to diversify across time) is academically interesting but rarely implemented; the practical lifecycle product is the de-risking glide path — and its central insight (de-risk as human capital depletes) is sound and widely adopted.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z2.10` Multi-Asset & Asset Allocation Strategies *(module: Asset Management)* — “Z2.10-equivalent AM Z2.10 (the institutional multi-asset/glide-path note).”
- → `wealth-management.z2.10` Direct Indexing — “Z2.10-equivalent AM Z2.10 (the institutional multi-asset/glide-path note).”
- → `G165` Lifecycle investing — “G165 (this node)”
- → `G164` Time horizon & the glide path — “G164 glide path”
- → `G162` Human capital — “G162 human capital (the engine)”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity”
- → `G171` Sequence-of-returns risk — “G171 sequence-of-returns risk (why late-career de-risking matters)”
- → `G169` Retirement decumulation — “G169 decumulation (where the glide path lands)”
- → `G143` Asset allocation (strategic vs. tactical) *(module: Asset Management)* — “★ G143 asset allocation”
- → `G147` Rebalancing *(module: Asset Management)* — “★ G147 rebalancing (the glide path is rebalancing to a moving target)”

**Real-world layer (DOCUMENTED):** Berns (glide path from discretionary wealth); Malkiel's life-cycle chapter (the age-related-allocation logic), reused from AM.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.2` Goals-Based Investing & Bucketing (zone_order)

#### `wealth-management.z2.4` — Retirement Decumulation

- local ID `Z2.4` · tag `global` · home of `G169` Retirement decumulation · also hosts `G170`, `G172`
- **Quick definition (DOCUMENTED):** The under-studied second half of investing — turning an accumulated nest egg into a reliable lifetime income — where the questions flip from "how do I grow this?" to "how much can I safely spend, from which accounts, in what order, without running out or dying with too much unspent?"

**Explainer (DOCUMENTED):**

- Why decumulation is harder than accumulation: in accumulation, volatility is tolerable (you're adding money and have time to recover); in decumulation, you are withdrawing into volatility, which introduces sequence-of-returns risk (G171) — a bad first decade can ruin a plan that would have worked on average. The goal also shifts from maximize wealth to don't run out, an asymmetric, loss-averse objective.
- The withdrawal-rate question (G170): how much can you take? The 4%-rule heuristic (and its many critiques and refinements — dynamic spending, guardrails, lower rates for longer retirements or lower expected returns) is the anchor of the debate. No fixed rate is safe in all regimes, which is why decumulation is a managed, not a set-and-forget, problem.
- The withdrawal-order question (tax-smart drawdown): from which accounts, in what sequence? Conventional ordering (taxable → tax-deferred → Roth) to manage lifetime taxes, threaded with RMDs (G168) that force traditional-account withdrawals, Roth conversions in low-income years, and Social Security claiming timing (delaying to 70 buys an inflation-adjusted, government-backed longevity hedge) — a multi-account tax-optimization problem unique to the individual.
- The income-flooring approach: cover essential spending with guaranteed income (Social Security, pensions, annuities — G172) and fund discretionary spending from the risk portfolio — a goals-based (G160) structuring of retirement that quarantines sequence risk away from the must-haves.
- Healthcare and long-term-care costs: the large, uncertain late-life liability (Medicare gaps, long-term-care insurance, the cost of care) that decumulation planning must reserve for — often the biggest single risk to a retirement plan.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z2.11` The Endowment Model *(module: Asset Management)* — “AM Z2.11 (the endowment's *spending rule* — *the institutional analogue of a withdrawal rate, but perpetual*). **GAP: the safe-withdrawal-rate and sequence-risk academic spine (Bengen, the Trinity study, Milevsky, dynamic-spending research) is absent — Monroe is popular-level”
- → `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching — “Z4.1 (decumulation as an ongoing managing discipline)”
- → `G169` Retirement decumulation — “G169 (this node)”
- → `G170` The 4% rule / safe withdrawal rate — “G170 the 4% rule”
- → `G171` Sequence-of-returns risk — “G171 sequence-of-returns risk”
- → `G172` Annuitization & longevity risk — “G172 annuitization & longevity risk”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts (the drawdown order)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing (income flooring)”
- → `G164` Time horizon & the glide path — “G164 glide path (decumulation is where it lands)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z4.2` Decumulation as a Managing Discipline

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — the safe-withdrawal-rate and sequence-risk academic spine (Bengen, the Trinity study, Milevsky, dynamic-spending research) is absent — Monroe is popular-level; build on best knowledge and flag

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.3` Lifecycle Investing & Target-Date (zone_order)

#### `wealth-management.z2.5` — Estate Planning & the Trust

- local ID `Z2.5` · tag `global` · home of `G173` Estate planning · also hosts `G174`
- **Quick definition (DOCUMENTED):** Arranging in advance how a person's assets and affairs are managed at incapacity and transferred at death — through wills, trusts, powers of attorney, healthcare directives, and beneficiary designations — to direct the transfer, avoid probate, minimize tax, and prevent family conflict; the trust is its central instrument.

**Explainer (DOCUMENTED):**

- The core documents (G173): the will (directs asset distribution and names guardians and an executor, but goes through probate); the living trust (holds assets to pass outside probate, privately and immediately); the durable power of attorney (someone to manage finances at incapacity); the healthcare power of attorney / advance directive / living will (medical decisions and end-of-life wishes); and beneficiary designations (which pass retirement accounts and insurance outside the will and override it).
- Probate and why people avoid it: probate is the court-supervised, public, often slow and costly process of validating a will and settling an estate — which living trusts, joint ownership with right of survivorship, and transfer-on-death designations are used to bypass, preserving privacy, speed, and cost.
- The trust, anatomy (G174): a grantor transfers assets to a trustee who manages them for beneficiaries under the trust's terms — the instrument that lets you control how and when wealth passes (staggered distributions, conditions), keep it private, protect it, and reduce transfer taxes. The pivotal split is revocable (changeable, but counted in your taxable estate and exposed to creditors) vs. irrevocable (locked, but removed from your estate and creditor-protected).
- Specialized trusts (zone sub-nodes under G174, not separate globals): the dynasty trust (multi-generational, GST-tax-efficient — the Rockefeller/Walton structure); the special-needs trust (provides for a disabled beneficiary without disqualifying them from means-tested benefits); the QTIP trust (provides for a surviving spouse while preserving principal for children of a prior marriage — the blended-family tool); the charitable-remainder trust (income to you now, remainder to charity — Z2.6); and asset-protection trusts (domestic or offshore, shielding assets from creditors).
- The fiduciary echo: a trustee owes the same fiduciary duties of loyalty, care, and impartiality (★ G155) that run through the whole app — here owed to trust beneficiaries; choosing a trustee (family member vs. corporate trustee) is a governance decision with the same trade-offs as manager selection.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z4.4` Stewardship: Proxy Voting & ESG *(module: Asset Management)* — “Z4.4 (life events that trigger estate updates)” [note attribution ambiguous]
- → `wealth-management.z4.4` Life Events & Estate Maintenance — “Z4.4 (life events that trigger estate updates)” [note attribution ambiguous]
- → `wealth-management.z2.6` Generational Wealth Transfer & Philanthropy — “Z2.6 (charitable trusts)”
- → `G173` Estate planning — “G173 estate planning”
- → `G174` The trust — “G174 the trust”
- → `G175` Generational wealth transfer — “G175 generational wealth transfer”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts (beneficiary designations, inherited IRAs)”
- → `G155` Fiduciary duty / the prudent investor *(module: Asset Management)* — “★ G155 fiduciary duty (the trustee's duty)”
- → `G177` The family office — “G177 the family office (which runs this at the UHNW level)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z4.4` Life Events & Estate Maintenance

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a trusts-and-estates professional/legal source — Monroe is a how-to trade book; estate law is jurisdiction-specific and changes (exemption amounts, GST rules

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.4` Retirement Decumulation (zone_order)

#### `wealth-management.z2.6` — Generational Wealth Transfer & Philanthropy

- local ID `Z2.6` · tag `global` · home of `G175` Generational wealth transfer
- **Quick definition (DOCUMENTED):** Moving wealth from one generation to the next (and to charity) as efficiently and harmoniously as possible — navigating the gift-and-estate-tax system, deploying the strategies that pass more of it intact, and doing the family-governance work of preparing heirs to receive it.

**Explainer (DOCUMENTED):**

- The transfer-tax system: the unified gift-and-estate tax (a lifetime exemption, above which transfers are taxed), the annual gift exclusion (give a set amount per recipient per year tax-free), the generation-skipping transfer (GST) tax (which stops dynasty trusts from skipping a generation's worth of estate tax), and the step-up in basis at death (heirs inherit assets at current value, erasing the embedded capital gain — a powerful, much-debated feature interacting with G166).
- The strategies to pass more intact: lifetime gifting (use the annual exclusion and exemption while alive), irrevocable trusts (G174) to remove assets from the taxable estate, valuation discounts (on minority interests in family entities — FLPs/LLCs), dynasty trusts (multi-generational, GST-efficient), and grantor trusts and other advanced structures — the toolkit by which the wealthy minimize transfer tax.
- Charitable giving as transfer strategy: donor-advised funds (DAFs — an immediate deduction, grant out over time), charitable-remainder trusts (CRTs — income now, charity later, capital-gains-efficient), qualified charitable distributions (QCDs — give from an IRA after 70½, satisfying RMDs tax-free), and bunching contributions to clear the standard-deduction threshold — philanthropy that also reduces tax and estate.
- The "soft" side — preparing heirs and family governance: the hardest part of transfer is often not the tax structure but readying the next generation — family meetings, communicating the why of the plan, financial education of heirs, and governance structures (family councils, family-office charters) that keep wealth and family intact across generations ("shirtsleeves to shirtsleeves in three generations" is the failure mode this work guards against).
- The estate-conflict dimension: the largest destroyer of transferred wealth is often family conflict and litigation, which clear documents, no-contest clauses, neutral trustees, and transparent communication are designed to prevent (Monroe's recurring theme).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z4.4` Life Events & Estate Maintenance — “Z4.4 (the life events that drive transfer)” [INFERRED type: causal]
- → `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat — “Z5.4 (the family office as the UHNW channel). **GAP: a transfer-tax/estate-planning professional source and current exemption/GST figures — jurisdiction-specific and frequently changing.** ## Branch 2C — The Service Channels”
- → `G175` Generational wealth transfer — “G175 (this node)”
- → `G173` Estate planning — “G173 estate planning”
- → `G174` The trust — “G174 the trust”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing (step-up in basis; gifting low-basis assets)”
- → `G177` The family office — “G177 the family office (the institution that runs multi-generational transfer)”
- → `G7` LP (Limited Partner) *(module: Private Equity)* — “★ G7 LP (the family entity as an investor across generations)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z2.5` Estate Planning & the Trust

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a transfer-tax/estate-planning professional source and current exemption/GST figures — jurisdiction-specific and frequently changing

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.5` Estate Planning & the Trust (zone_order)

#### `wealth-management.z2.7` — Private Banking

- local ID `Z2.7` · tag `global` · home of `G176` Private banking
- **Quick definition (DOCUMENTED):** The bundled, relationship-based service banks offer wealthy clients — combining everyday and bespoke banking, tailored lending (against securities, art, real estate, or a business), and investment management under one dedicated relationship manager — the high-touch channel for high-net-worth households.

**Explainer (DOCUMENTED):**

- What's bundled: premium banking and cash management, bespoke credit (securities-backed lines of credit, jumbo and structured mortgages, art and aircraft lending, lending against a concentrated or pre-IPO position), discretionary and advisory investment management, and access to the bank's alternatives, structured products, and capital-markets desks.
- Securities-backed lending — the signature tool: borrowing against a portfolio rather than selling it — which lets a client raise liquidity without triggering capital-gains tax or unwinding a position (the tax-and-liquidity bridge that is core to HNW planning, and a link to G166), at the cost of margin risk if markets fall.
- The relationship-manager model: a single point of contact who coordinates the bank's whole apparatus for the client — the high-touch, high-margin service that distinguishes private banking from a brokerage account or a robo-advisor.
- Where it sits in the channel spectrum (Z1.4): private banking serves the HNW tier above the mass-affluent advisor channel and below the single-family office — and the largest private banks blur into wealth-management and family-office services at the top.
- The conflicts to watch: a bank earns on the products it sells, the credit it extends, and the deposits it holds — so the private-banking relationship carries the fee-and-fiduciary questions (G180/G181) in concentrated form, and the client must know whether their banker is a fiduciary or a salesperson.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z1.4` Client Segments & Channels — “Z1.4 (the client tier it serves)”
- → `G176` Private banking — “G176 (this node)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing (borrow-don't-sell)”
- → `G177` The family office — “G177 the family office (the tier above)”
- → `G180` Wealth-management fee models — “G180/G181 fee models and fiduciary standard (the conflicts)”
- → `G181` Fiduciary vs. suitability — “G180/G181 fee models and fiduciary standard (the conflicts)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (the alternatives private banks distribute)”
- → `G29` Leverage *(module: Private Equity)* — “★ G29 leverage (securities-backed lending is household leverage)” [INFERRED type: causal]

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a dedicated private-banking source — Monroe touches it only lightly

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.6` Generational Wealth Transfer & Philanthropy (zone_order); `wealth-management.z1.4` Client Segments & Channels (connects_to_hint)

#### `wealth-management.z2.8` — The Family Office

- local ID `Z2.8` · tag `global` · home of `G177` The family office
- **Quick definition (DOCUMENTED):** A private organization that manages the entire financial life of a single ultra-wealthy family (a single-family office) or several families (a multi-family office) — investments, taxes, estate, philanthropy, governance, and concierge needs — the most bespoke and integrated form of wealth management, and the private-client mirror of the institutional endowment.

**Explainer (DOCUMENTED):**

- What a family office does: it is a mini-institution for one family — running the investment portfolio (often including direct investments and an endowment-style alternatives allocation), coordinating tax and estate planning, managing the generational-transfer apparatus (G175), administering philanthropy, handling reporting and bill-pay, and providing governance and even concierge/lifestyle services.
- Single- vs. multi-family: a single-family office (SFO) serves one family and is justified only at very large scale (the cost of a dedicated team requires, very roughly, hundreds of millions in assets); a multi-family office (MFO) spreads that cost across several families, extending family-office-style service further down the wealth scale.
- The endowment mirror (the key cross-module link): a family office is the private-client version of the institutional allocator's seat (AM Z5.4, ★ G154) — it sets a policy portfolio, selects external managers (★ G156), accesses PE/credit/hedge-fund alternatives (★ G9, ★ G56, ★ G57), and can adopt much of the endowment model (★ G154) because it has the scale and resources Swensen says the model requires. The decisive differences from an endowment remain the individual ones: taxes, a finite (if multi-generational) horizon, decumulation/spending for living family members, and estate and governance across generations.
- Direct investing and operating businesses: many family offices invest directly in companies and real estate (not just through funds), and often steward the operating business that created the wealth — making them, at the top end, indistinguishable from PE and credit principals (a link to PE Z5 co-investment and direct LP investment).
- Family governance: the SFO is also the institutional home of the "soft" transfer work (G175) — family councils, constitutions, next-generation education, and conflict prevention — the machinery that tries to keep both the wealth and the family intact across generations.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z5.4` The Institutional Allocator's Seat *(module: Asset Management)* — “**AM Z5.4** (the institutional allocator's seat it mirrors)” [INFERRED type: contrast / boundary] [note attribution ambiguous]
- → `private-equity.z5.6` LP Allocation to PE *(module: Private Equity)* — “**PE Z5.6/Z5.7** (the family office as a PE LP/co-investor)”
- → `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View *(module: Hedge Funds)* — “HF Z5.4 (allocating to hedge funds). **GAP: a dedicated family-office/UHNW source — Monroe's treatment is brief and popular.**”
- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing *(module: Private Equity)* — “**PE Z5.6/Z5.7** (the family office as a PE LP/co-investor)”
- → `G177` The family office — “G177 (this node)”
- → `G154` The endowment model *(module: Asset Management)* — “★ G154 endowment model (the institutional mirror — *the densest cross-module link in the module*)” [INFERRED type: contrast / boundary]
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★ G156 manager selection (the family office as allocator)”
- → `G56` Co-investment *(module: Private Equity)* — “★ G56 co-investment / ★ G57 secondaries (the family office going direct and managing its private sleeve)”
- → `G57` Secondaries *(module: Private Equity)* — “★ G56 co-investment / ★ G57 secondaries (the family office going direct and managing its private sleeve)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (the alternatives it accesses)”
- → `G175` Generational wealth transfer — “G175 generational transfer”
- → `G173` Estate planning — “G173 estate planning”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a dedicated family-office/UHNW source — Monroe's treatment is brief and popular

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.7` Private Banking (zone_order)

#### `wealth-management.z2.9` — The Robo-Advisor & Digital Advice

- local ID `Z2.9` · tag `global` · home of `G178` The robo-advisor / digital advice
- **Quick definition (DOCUMENTED):** An automated platform that builds and maintains a diversified, low-cost portfolio for an individual algorithmically — onboarding, risk-profiling, allocation, rebalancing, and even tax-loss harvesting with little or no human advisor — the technology-driven democratization of basic wealth management.

**Explainer (DOCUMENTED):**

- What a robo-advisor automates: a short risk questionnaire → an algorithmic asset allocation built from low-cost index ETFs (★ G138/★ G139) → automatic rebalancing (★ G147) → automated tax-loss harvesting (G167) in taxable accounts → all at a fraction of a traditional advisor's fee (often ~0.25% vs. ~1%). It is the AM product spine wrapped in software and pointed at the individual.
- Why it matters — democratization: it brings disciplined, diversified, tax-aware, rebalanced investing — the things that actually drive individual outcomes — to mass-affluent and even small-balance savers who could never support a human advisor's fee, undercutting the high-fee, conflicted product-sales model Swensen attacks.
- What it does well and poorly: it excels at the mechanical disciplines (allocation, rebalancing, harvesting, low cost) that are most of the value for a straightforward saver; it is weaker at comprehensive planning (G159), complex tax and estate work, and — crucially — behavioral coaching (G161) at the moment of panic, when an app is no substitute for a trusted human voice.
- The hybrid model (where the industry landed): most scaled offerings now pair the robo's automated portfolio with access to human advisors for planning and reassurance — the "digital + human" model that captures the cost efficiency while restoring the coaching the pure-robo model lacks.
- The risk-questionnaire critique (the Berns link): robo onboarding leans on exactly the simplistic, qualitative risk questionnaires Berns critiques (Z1.6) — measuring a single "tolerance" score and mapping it to a portfolio, without separating tolerance from capacity or grounding it in the household's goals and balance sheet — so the personalization is often shallower than it appears.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z5.5` Where Wealth Management Is Heading — “Z5.5 (where WM is heading — automation and democratization). **GAP: a current fintech/digital-advice source — the brief predicted this”
- → `G178` The robo-advisor / digital advice — “G178 (this node)”
- → `G138` The index fund *(module: Asset Management)* — “★ G138 index fund / ★ G139 ETF (the products it uses)”
- → `G139` The ETF & creation/redemption (the AP) *(module: Asset Management)* — “★ G138 index fund / ★ G139 ETF (the products it uses)”
- → `G147` Rebalancing *(module: Asset Management)* — “★ G147 rebalancing (automated)”
- → `G167` Tax-loss harvesting — “G167 tax-loss harvesting (automated)”
- → `G179` Direct indexing — “G179 direct indexing (the next step in automated personalization)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (what it struggles to automate)”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity (the questionnaire critique)”
- → `G159` Financial planning / the financial plan — “G159 financial planning (what hybrids add)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a current fintech/digital-advice source — the brief predicted this; Berns mentions robo-advisors only in passing and the field has moved fast

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.8` The Family Office (zone_order)

#### `wealth-management.z2.10` — Direct Indexing

- local ID `Z2.10` · tag `global` · home of `G179` Direct indexing
- **Quick definition (DOCUMENTED):** Owning the individual securities of an index directly in a separately managed account rather than through a fund — so the holdings can be personalized and, above all, tax-loss-harvested at the single-stock level — bringing techniques once reserved for institutions and the wealthy down to the individual investor.

**Explainer (DOCUMENTED):**

- The mechanics: instead of buying an S&P 500 fund, you own (a sampled basket of) the 500 stocks in an SMA (★ G153) that tracks the index — same market exposure (★ G138), but you hold the underlying names, which technology and fractional shares now make feasible at modest account sizes.
- The killer feature — single-stock tax-loss harvesting (G167): in any given year some index members are down even when the index is up; owning them directly lets you harvest those individual losers (sell for the tax loss, buy a close substitute to stay invested and avoid the wash-sale rule) — generating a recurring stream of tax savings ("tax alpha") a single index fund cannot, because the fund nets winners against losers internally.
- Personalization: direct ownership also lets the investor customize the index — exclude a sector or company (ESG/values screens), avoid over-concentration in an employer's stock, or tilt toward a factor — tailoring the "index" to the individual in a way a fund can't.
- Why it's a "WM-native" product even though it's old parts: it fuses the exposure of an index fund (★ G138), the wrapper of an institutional SMA (★ G153), and the purpose of individual tax management (G166) — the clearest example in the module of existing components reassembled into a product that exists specifically to serve the individual's tax bill (the problem the index, the endowment, and the 401(k) don't have).
- The limits: it helps only taxable accounts (no benefit in an IRA/401(k), G168), its tax benefit front-loads and decays as the portfolio's embedded gains grow, it adds complexity and tracking error vs. a fund, and it requires the technology and scale that have only recently made it viable for non-UHNW investors.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z2.2` The Index Fund *(module: Asset Management)* — “AM Z2.2 (the index fund it disaggregates). **GAP: a current source for direct indexing and personalized-portfolio technology — the brief predicted this”
- → `wealth-management.z3.3` Product & Manager Selection (for a Household) — “Z3.3 (selection/implementation for the individual)”
- → `G179` Direct indexing — “G179 (this node)”
- → `G167` Tax-loss harvesting — “G167 tax-loss harvesting (the engine)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing & asset location”
- → `G138` The index fund *(module: Asset Management)* — “★ G138 index fund (the exposure) / ★ G153 SMA (the wrapper) — *the featured "old parts”
- → `G153` Separately managed account / institutional mandate *(module: Asset Management)* — “★ G138 index fund (the exposure) / ★ G153 SMA (the wrapper) — *the featured "old parts”
- → `G148` Smart beta / factor investing *(module: Asset Management)* — “★ G148 smart beta (the customization/tilt overlap)” [INFERRED type: mathematical]
- → `G178` The robo-advisor / digital advice — “G178 robo-advisor (which increasingly bundles direct indexing)”

**Referenced by (DERIVED):** 2 node(s) — `wealth-management.z1.5` Human Capital & the Individual's Balance Sheet; `wealth-management.z2.3` Lifecycle Investing & Target-Date

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a current source for direct indexing and personalized-portfolio technology — the brief predicted this; direct indexing appears in none of the Drive sources

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.9` The Robo-Advisor & Digital Advice (zone_order)

### Zone 3 — The Wealth Management Process (from the Household's Seat)

#### `wealth-management.z3.1` — Discovery & the Financial Plan

- local ID `Z3.1` · tag `global` · home of `G159` Financial planning / the financial plan
- **Quick definition (DOCUMENTED):** Every engagement begins not with a portfolio but with discovery — gathering the household's full financial picture, goals, constraints, and balance sheet — and translating it into a written financial plan that sets what "success" means before a single security is chosen.

**Explainer (DOCUMENTED):**

- Discovery / data-gathering: assets and liabilities (the full balance sheet, including human capital, G162), income and spending, existing accounts and their tax types (G168), insurance, prior estate documents, and — most importantly — the family's goals, their priorities, and their hard vs. soft deadlines.
- Goal definition and prioritization (G160): turning vague wishes ("retire comfortably," "help the grandkids") into specific, dated, dollar-quantified, ranked goals — the raw material the whole plan is optimized against, and the individual's substitute for an institution's return target and liability stream.
- The plan as the deliverable (G159): the written financial plan / personal IPS — objectives, constraints, risk capacity (G163), target allocation, and the tax, retirement, and estate strategies — the analogue of the institution's investment policy statement (AM Z3.1) and the document every later step traces back to.
- The "know your client" and fiduciary frame (G181): discovery is also where the suitability/best-interest obligation is grounded — you cannot act in a client's interest without understanding their whole situation, which is why thorough discovery is the substance of fiduciary care.
- Why this front-loads the value: the largest outcomes are set here — how much to save, when to retire, how to insure and structure the estate — long before allocation and selection, which is why the plan, not the portfolio, is the product (G159).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z3.1` Setting the Mandate & the Benchmark *(module: Asset Management)* — “AM Z3.1 (setting the mandate & benchmark — *the institutional analogue of building the plan*)”
- → `private-equity.z1.2` The PE Fund *(module: Private Equity)* — “PE Z1.2 (the fund mandate — *the private-markets analogue*). **GAP: a financial-planning-process (CFP-curriculum) source for the integrated discovery-to-monitoring loop.**”
- → `wealth-management.z3.2` Goals, Risk-Profiling & the Allocation Decision — “Z3.2 (risk-profiling and allocation follow)”
- → `G159` Financial planning / the financial plan — “G159 financial planning”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing”
- → `G162` Human capital — “G162 human capital”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts”
- → `G181` Fiduciary vs. suitability — “G181 fiduciary vs. suitability” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z1.3` Financial Planning: The Whole-Life Lens

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a financial-planning-process (CFP-curriculum) source for the integrated discovery-to-monitoring loop

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z2.10` Direct Indexing (zone_order)

#### `wealth-management.z3.2` — Goals, Risk-Profiling & the Allocation Decision

- local ID `Z3.2` · tag `global` · home of `G163` Risk capacity vs. risk tolerance
- **Quick definition (DOCUMENTED):** With the plan in hand, the advisor profiles the client's risk tolerance and capacity, then makes the single most consequential investment decision — the asset allocation — building a goal-aligned policy mix the household will hold and rebalance toward.

**Explainer (DOCUMENTED):**

- Risk-profiling done right (G163, Berns): measure tolerance (risk aversion, loss aversion, reflection — ideally via lottery-style questions, not a crude single-score questionnaire) and compute capacity (via discretionary wealth / standard-of-living risk), then govern the portfolio by the binding one — moderating tolerance upward when goals are barely funded, letting it govern when they're over-funded.
- Asset allocation, the individual version (★ G143): the same decision that drives ~90% of return variability for institutions drives it for individuals too (Swensen) — set the strategic mix across equities, bonds, and (for some) real assets and alternatives, built from the same MPT/efficient-frontier logic (★ G145) and diversification (★ G146), but anchored to goals and capacity rather than to a benchmark.
- Core asset classes for individuals (Swensen): domestic and foreign equities, real-estate securities (REITs), and inflation-protected and nominal government bonds — the "core" classes that deliver market-driven, differentiated returns; with a sharp warning to avoid the high-cost, conflict-ridden "non-core" products (private retail REITs, high-fee active funds) that enrich the seller, not the saver.
- The glide-path dimension (G164): the individual's allocation is not static — it rides a glide path that de-risks as goals approach, the policy portfolio that moves with age and funding status (Z2.3).
- The equity-orientation-with-discipline tension: individuals need equity's growth to fund long goals (Swensen's equity bias), but must size it to their capacity and horizon and hold it through volatility — which is why allocation and behavioral coaching (G161) are inseparable.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z3.2` Asset Allocation — Strategic & Tactical *(module: Asset Management)* — “**AM Z3.2** (the institutional allocation step — *the same decision, individual seat*).”
- → `wealth-management.z3.3` Product & Manager Selection (for a Household) — “Z3.3 (selection within the allocation)”
- → `wealth-management.z2.2` Goals-Based Investing & Bucketing — “Z2.2 (goals-based structuring)”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity”
- → `G143` Asset allocation (strategic vs. tactical) *(module: Asset Management)* — “★ G143 asset allocation”
- → `G164` Time horizon & the glide path — “G164 glide path”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing”
- → `G145` Modern Portfolio Theory & the efficient frontier *(module: Asset Management)* — “★ G145 MPT/efficient frontier”
- → `G146` Diversification *(module: Asset Management)* — “★ G146 diversification”
- → `G144` The policy portfolio *(module: Asset Management)* — “★ G144 policy portfolio”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching”

**Referenced by (DERIVED):** 3 node(s) — `wealth-management.z1.6` Risk Capacity vs. Risk Tolerance; `wealth-management.z2.2` Goals-Based Investing & Bucketing; `wealth-management.z3.1` Discovery & the Financial Plan

**Real-world layer (DOCUMENTED):** Berns Ch. 2–5 (risk profile to optimization); Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z3.1` Discovery & the Financial Plan (zone_order); `wealth-management.z2.2` Goals-Based Investing & Bucketing (connects_to_hint)

#### `wealth-management.z3.3` — Product & Manager Selection (for a Household)

- local ID `Z3.3` · tag `global` · home of `G156` Manager selection (the allocator's manager due diligence)
- **Quick definition (DOCUMENTED):** Choosing the actual vehicles that fill each slice of the allocation — overwhelmingly low-cost index funds and ETFs, occasionally a vetted active manager, and for the wealthy a curated set of alternatives — the individual's version of manager selection, where the dominant lesson is cost and the active-vs-passive verdict.

**Explainer (DOCUMENTED):**

- The default answer — index it (★ G137/★ G138): because the average active manager underperforms after fees (Sharpe's arithmetic, ★ G150/★ G158) and individuals are worse than institutions at picking winners and pay taxes on active turnover, the right default for nearly all households is low-cost, tax-efficient index funds and ETFs — Swensen's core prescription and the AM↔WM through-line.
- Selecting the vehicle: choose by cost (expense ratio first — the one reliable predictor of fund returns, ★ G150), tracking fidelity (★ G141), tax efficiency (ETFs over mutual funds in taxable accounts, ★ G139), and fit to the allocation slice — and prefer not-for-profit / low-cost providers over the high-fee, conflicted ones Swensen indicts.
- Manager selection when active is used (★ G156): the same discipline an institution applies (judge process, people, edge, fees, and persistence — AM Z5.5) — but applied by or for a household, with an even higher bar, since the individual pays taxes on the manager's turnover and rarely has the resources to identify rare persistent skill. This is the same node as the institutional allocator's manager selection, one rung down.
- Vehicle selection by account type (the location interaction, G166): which product to use depends on which account it goes in — tax-inefficient strategies belong in tax-sheltered accounts, tax-efficient index equities in taxable ones — so selection and location (Z3.2/Z3.4) are decided together.
- Alternatives for the wealthy: for HNW/UHNW clients, selection extends to PE, private credit, and hedge funds (★ G9, ★ G56) — accessed through feeders, funds-of-funds, or now semi-liquid/evergreen vehicles — where the institutional manager-selection and due-diligence discipline (and its costs and illiquidity) fully apply.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z5.5` Manager Selection *(module: Asset Management)* — “**AM Z5.5** (manager selection — *the same node, institutional seat*)”
- → `asset-management.z2.2` The Index Fund *(module: Asset Management)* — “AM Z2.2 (the index-fund case).” [INFERRED type: application]
- → `wealth-management.z3.4` Tax-Aware Implementation — “Z3.4 (implementation)”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★ G156 manager selection”
- → `G137` Passive vs. active investing *(module: Asset Management)* — “★ G137 passive vs. active” [INFERRED type: contrast / boundary]
- → `G138` The index fund *(module: Asset Management)* — “★ G138 index fund / ★ G139 ETF”
- → `G139` The ETF & creation/redemption (the AP) *(module: Asset Management)* — “★ G138 index fund / ★ G139 ETF”
- → `G150` The cost/fee drag (Bogle's arithmetic) *(module: Asset Management)* — “★ G150 cost/fee drag”
- → `G158` The active-vs-passive debate *(module: Asset Management)* — “★ G158 the active-vs-passive debate”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing (location decides the vehicle)”
- → `G179` Direct indexing — “G179 direct indexing (a selection option)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (alternatives for the wealthy)”

**Referenced by (DERIVED):** 2 node(s) — `wealth-management.z2.10` Direct Indexing; `wealth-management.z3.2` Goals, Risk-Profiling & the Allocation Decision

**Real-world layer (DOCUMENTED):** Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z3.2` Goals, Risk-Profiling & the Allocation Decision (zone_order)

#### `wealth-management.z3.4` — Tax-Aware Implementation

- local ID `Z3.4` · tag `global` · home of `G166` Tax-aware investing & asset location · also hosts `G167`
- **Quick definition (DOCUMENTED):** Putting the plan into the market in the way that maximizes after-tax return — placing each asset in the right account (asset location), harvesting losses, managing turnover and capital gains, and handling concentrated low-basis positions — the individual's single biggest source of guaranteed, risk-free value.

**Explainer (DOCUMENTED):**

- Asset location (G166) — the core move: place tax-inefficient assets (taxable bonds, REITs, high-turnover and income-producing strategies) inside tax-sheltered accounts (G168), and tax-efficient assets (broad index equities, which throw off little taxable income and defer gains) in taxable accounts — a pure-arithmetic improvement to after-tax return that an institution (tax-exempt) never has to make. Distinct from asset allocation (★ G143) — same word, different decision.
- Tax-loss harvesting (G167): systematically realize losses to offset gains and a limited amount of ordinary income, reinvesting in a close-but-not-identical substitute to stay invested — turning volatility into a recurring tax benefit, bounded by the wash-sale rule (no repurchase of a "substantially identical" security within 30 days), which is exactly why direct indexing (G179) supercharges it.
- Managing realizations and turnover: favor long-term over short-term gains (lower rates), avoid unnecessary turnover (every sale is a taxable event), use specific-lot identification to sell high-basis shares first, and time realizations across tax years and brackets — the discipline that closes Swensen's multi-percentage-point pre-tax/after-tax gap.
- Concentrated, low-basis positions (the liquidity-event problem): the client who comes in with a huge low-basis stake (from a company sale, IPO ★ G102, or decades of holding) faces a tax-vs-diversification dilemma — diversifying triggers a big gain — addressed with staged sales, borrowing against the position (private banking, G176), exchange funds, charitable gifting of appreciated shares (G175/Z2.6), and hedging.
- The location/selection/rebalancing knot: tax-aware implementation is decided jointly with product selection (Z3.3) and rebalancing (Z3.5) — e.g., rebalance with new contributions and inside sheltered accounts to avoid triggering taxable gains — because in taxable wealth management, every transaction has a tax consequence.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.7` Fiduciary Duty & the Prudent Investor *(module: Asset Management)* — “AM Z1.7 (the institution's tax exemption — *why it skips all of this*).”
- → `wealth-management.z3.5` Rebalancing — “Z3.5 (tax-aware rebalancing)”
- → `G166` Tax-aware investing & asset location — “G166 asset location”
- → `G167` Tax-loss harvesting — “G167 tax-loss harvesting”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts”
- → `G179` Direct indexing — “G179 direct indexing (harvesting at the single-stock level)”
- → `G143` Asset allocation (strategic vs. tactical) *(module: Asset Management)* — “★ G143 asset allocation (the contrast — *location vs. allocation*)” [INFERRED type: contrast / boundary]
- → `G139` The ETF & creation/redemption (the AP) *(module: Asset Management)* — “★ G139 ETF (the tax-efficient wrapper)”
- → `G176` Private banking — “G176 private banking (borrow-don't-sell on concentrated stock)”
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★ G102 the IPO process (the source of concentrated low-basis stock)”

**Referenced by (DERIVED):** 2 node(s) — `wealth-management.z3.3` Product & Manager Selection (for a Household); `wealth-management.z4.3` Ongoing Tax Management

**Real-world layer (DOCUMENTED):** Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z3.3` Product & Manager Selection (for a Household) (zone_order)

#### `wealth-management.z3.5` — Rebalancing

- local ID `Z3.5` · tag `global` · home of `G147` Rebalancing
- **Quick definition (DOCUMENTED):** Periodically trading the household's portfolio back toward its target allocation — and along its glide path — selling what has outgrown its target and buying what has fallen below, the discipline that controls risk drift and quietly enforces "buy low, sell high," done tax-aware for a taxable investor.

**Explainer (DOCUMENTED):**

- The discipline and its premium (★ G147, Swensen): as markets move, winners grow into oversized positions and portfolio risk drifts above target; rebalancing pulls it back, harvests a small "rebalancing bonus," and is the structural opposite of the performance-chasing that sinks individual investors. The same node as AM Z3.6/Z4.1, here with the individual's two twists.
- Twist one — the glide path (G164): the individual rebalances not to a fixed policy mix but to a moving target that de-risks with age — so rebalancing and the lifecycle glide path are the same machinery (Z2.3).
- Twist two — taxes (G166): for a taxable investor, naive rebalancing triggers capital gains, so the individual rebalances tax-aware — preferentially using new contributions and dividends to buy underweight assets, rebalancing inside tax-sheltered accounts (no tax consequence), and pairing rebalancing sales with loss harvesting (G167) — the location/rebalancing knot from Z3.4.
- The methods: calendar (rebalance on a schedule) vs. threshold/band (act when an asset drifts more than X% from target) rebalancing, traded off against transaction costs and — for individuals especially — taxes.
- The behavioral hardness (G161): rebalancing means selling this year's winners and buying its losers exactly when it feels wrong — which for an emotional individual investor (more than a dispassionate institution) is the single hardest discipline to maintain, and the clearest place an advisor earns the "advisor's alpha."

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z3.6` Rebalancing *(module: Asset Management)* — “**AM Z3.6 / AM Z4.1** (the institutional rebalancing nodes — *the same discipline, individual + tax twists*).”
- → `asset-management.z4.1` Rebalancing Discipline *(module: Asset Management)* — “Z4.1 (the managing-discipline view)” [note attribution ambiguous]
- → `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching — “Z4.1 (the managing-discipline view)” [note attribution ambiguous]
- → `G147` Rebalancing *(module: Asset Management)* — “★ G147 rebalancing”
- → `G164` Time horizon & the glide path — “G164 glide path (the moving target)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing (tax-aware rebalancing)”
- → `G167` Tax-loss harvesting — “G167 tax-loss harvesting (paired with rebalancing sales)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (the hard part)”
- → `G144` The policy portfolio *(module: Asset Management)* — “★ G144 policy portfolio (what it maintains)”
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★ G127 cycles (rebalancing is contrarian to the pendulum)” [INFERRED type: causal]

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z3.4` Tax-Aware Implementation

**Real-world layer (DOCUMENTED):** Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z3.4` Tax-Aware Implementation (zone_order)

#### `wealth-management.z3.6` — Progress-to-Goal Review

- local ID `Z3.6` · tag `global` · home of `G111` Sharpe ratio
- **Quick definition (DOCUMENTED):** The household's version of performance review — judging the portfolio and plan not (only) by risk-adjusted return against a benchmark but by progress toward the family's goals, and feeding that back into the plan, the allocation, and the savings rate.

**Explainer (DOCUMENTED):**

- The right scorecard (the AM↔WM contrast): an institution measures relative return and the information ratio against a benchmark (AM Z3.7); a household measures whether it is on track to fund its goals (G160) — am I saving enough, is the plan still funded, has my standard-of-living risk (G163) changed? The benchmark is the plan, not an index.
- Risk-adjusted return still matters (★ G111): the Sharpe ratio and the portfolio's volatility are still used to sanity-check the portfolio's efficiency — but as inputs to the goals question, not as the objective itself; "we beat the S&P" is not success if the client is off-track, and "we trailed it" is not failure if every goal is funded.
- Re-profiling and re-planning: review re-measures risk tolerance (which drifts with markets and life events — the break-even/house-money effects, G163) and capacity (which changes as human capital depletes, goals near, and wealth grows or shrinks), and updates the glide path, allocation, and savings rate accordingly — the monitoring step that closes the planning loop (G159).
- The levers when off-track: unlike an institution (which mostly adjusts the portfolio), a household has planning levers — save more, spend less, work longer, retire later, adjust goals, take more (or less) risk within capacity — and review is where those trade-offs are revisited (Berns's flexibility-of-goals discussion).
- Behavioral framing of review (G161): how results are presented is itself coaching — framing a down year against the still-safe near-term bucket and the long horizon keeps a client invested, where presenting it as a raw loss vs. a benchmark invites panic-selling.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z3.7` Performance Measurement & Attribution *(module: Asset Management)* — “**AM Z3.7** (performance measurement & attribution — *the institutional scorecard this contrasts with*).” [INFERRED type: contrast / boundary]
- → `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching — “Z4.1 (ongoing managing)”
- → `G111` Sharpe ratio *(module: Hedge Funds)* — “★ G111 Sharpe ratio” [INFERRED type: mathematical]
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing (the scorecard)”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity (re-profiling)”
- → `G159` Financial planning / the financial plan — “G159 financial planning (closing the loop)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (framing the review)”
- → `G164` Time horizon & the glide path — “G164 glide path (updated at review)”

**Real-world layer (DOCUMENTED):** Berns (re-profiling and goal flexibility); the goals-based-reporting literature.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z3.5` Rebalancing (zone_order)

### Zone 4 — Managing the Household Over a Life (the Ongoing Relationship)

#### `wealth-management.z4.1` — The Advisor–Client Relationship & Behavioral Coaching

- local ID `Z4.1` · tag `global` · home of `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha")
- **Quick definition (DOCUMENTED):** The ongoing relationship at the center of wealth management — and its highest-value activity, behavioral coaching: keeping the client invested through fear and greed, where the largest measurable value an advisor adds is often stopping the client from buying high and selling low, not picking investments.

**Explainer (DOCUMENTED):**

- The "advisor's alpha" idea (G161): studies that decompose an advisor's value find the biggest, most reliable component is behavioral — preventing the panic-selling and performance-chasing that destroy individual returns — typically dwarfing any value from security selection or even allocation. The advisor's edge is temperament-as-a-service.
- The behavioral problems being coached (the AM/HF behavioral nodes, individual seat): herding, overconfidence, loss aversion, recency bias, and the performance-chasing that the AM and HF maps describe (AM Z4.5, ★ G124, ★ G127) — but here suffered by an emotional individual whose own behavior, as Swensen says, "administers self-inflicted pain" more reliably than any bad manager.
- The coaching toolkit: a written plan to point back to in a crisis (G159), goal-bucketing that makes a crash feel survivable (G160), pre-committed rebalancing rules (G147) that force contrarian action, periodic re-measurement of risk tolerance to catch the break-even/house-money drift (G163), and the simple, decisive value of a trusted human voice saying "stay the course" at the bottom.
- The relationship as retention and trust: beyond crises, the relationship is built on understanding the family, communicating clearly, coordinating their whole financial life (G159), and earning the trust that makes the coaching work — which is also why a pure robo-advisor (G178), lacking the human bond, struggles at the exact moment coaching matters most.
- Why this is the product: the allocation and products are largely commoditized (cheap index funds anyone can buy); what a household actually pays for — and what justifies the fee (G180) under a fiduciary standard (G181) — is the planning and the coaching that turn good investments into good investor outcomes.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z4.5` Navigating Cycles as a Long-Horizon Holder *(module: Asset Management)* — “**AM Z4.5** (navigating cycles as a long-horizon holder — *the institutional-temperament node, here made personal*)” [INFERRED type: causal]
- → `hedge-funds.z4.4` Navigating Cycles, Crowding & Tail Events *(module: Hedge Funds)* — “HF Z4.4 (the trader's discipline — *the contrast: coach to hold, not to trade*).” [INFERRED type: contrast / boundary]
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 (this node)”
- → `G159` Financial planning / the financial plan — “G159 financial planning”
- → `G160` Goals-based investing & bucketing — “G160 goals-based investing (bucketing as a coaching tool)”
- → `G147` Rebalancing *(module: Asset Management)* — “★ G147 rebalancing (forced contrarianism)”
- → `G163` Risk capacity vs. risk tolerance — “G163 risk capacity (tolerance drift)”
- → `G180` Wealth-management fee models — “G180 fee models (what the fee buys)”
- → `G178` The robo-advisor / digital advice — “G178 robo-advisor (what it can't automate)”
- → `G124` Second-level thinking *(module: Hedge Funds)* — “★ G124 second-level thinking / ★ G127 cycles (the behavioral terrain)” [INFERRED type: causal]
- → `G127` Market cycles & the pendulum *(module: Hedge Funds)* — “★ G124 second-level thinking / ★ G127 cycles (the behavioral terrain)” [INFERRED type: causal]

**Referenced by (DERIVED):** 4 node(s) — `wealth-management.z1.7` Tax-Advantaged Accounts: The Wrappers; `wealth-management.z2.4` Retirement Decumulation; `wealth-management.z3.5` Rebalancing; `wealth-management.z3.6` Progress-to-Goal Review

**Real-world layer (DOCUMENTED):** the "advisor's alpha"/behavior-gap research; Swensen and Graham on the investor's worst enemy.

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z3.6` Progress-to-Goal Review (zone_order)

#### `wealth-management.z4.2` — Decumulation as a Managing Discipline

- local ID `Z4.2` · tag `global` · home of `G169` Retirement decumulation · also hosts `G171`
- **Quick definition (DOCUMENTED):** The ongoing late-life work of running a portfolio that is being spent down — adjusting withdrawals, managing sequence-of-returns risk, and sequencing account drawdowns year by year so the income lasts a lifetime — the managing-zone counterpart to the decumulation branch (Z2.4).

**Explainer (DOCUMENTED):**

- The managing view of decumulation (G169): not a one-time withdrawal-rate decision but a standing discipline — each year revisiting how much to withdraw given portfolio performance, spending needs, and remaining horizon, and adjusting (dynamic spending, "guardrails" that cut withdrawals after bad years and allow raises after good ones) rather than blindly indexing a 4% rule (G170).
- Managing sequence risk in real time (G171): the live defense against an early-retirement bear market — holding a cash/short-bond buffer to spend from so you don't sell equities into a crash, flexing discretionary spending downward in bad years, and keeping essential spending covered by guaranteed income (G172) so the must-haves are immune to market sequence.
- The drawdown-order discipline (G168): the year-by-year tax sequencing of which account to draw from — generally taxable first, then tax-deferred, then Roth, threaded with RMDs that force traditional withdrawals, Roth conversions in low-bracket years, and Social Security timing — re-optimized annually as brackets, balances, and tax law change.
- The glide path's destination (G164): decumulation is where the lifecycle glide path lands — but the modern view is that risk should not simply keep falling to zero; a modest "rising equity glide path" through retirement can actually reduce ruin risk, because the most dangerous moment for sequence risk is early retirement, not late.
- The behavioral dimension (G161): retirees are often too frugal (under-spending from fear of running out) or too rigid — coaching here means giving permission to spend safely, or conversely reining in overspending, both grounded in the plan's funded status (G163).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z2.11` The Endowment Model *(module: Asset Management)* — “AM Z2.11 (the endowment *spending rule* — *the perpetual analogue of a withdrawal rate*). **GAP: the dynamic-withdrawal and sequence-risk research (guardrails, rising glide paths, Milevsky on longevity) — absent from the Drive sources” [INFERRED type: causal]
- → `wealth-management.z2.4` Retirement Decumulation — “Z2.4 (the decumulation branch)”
- → `G169` Retirement decumulation — “G169 decumulation”
- → `G170` The 4% rule / safe withdrawal rate — “G170 the 4% rule”
- → `G171` Sequence-of-returns risk — “G171 sequence-of-returns risk”
- → `G172` Annuitization & longevity risk — “G172 annuitization & longevity risk”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts (drawdown order)”
- → `G164` Time horizon & the glide path — “G164 glide path (its destination)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (spending permission)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — the dynamic-withdrawal and sequence-risk research (guardrails, rising glide paths, Milevsky on longevity) — absent from the Drive sources; built on best knowledge and flagged

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z4.1` The Advisor–Client Relationship & Behavioral Coaching (zone_order); `wealth-management.z2.4` Retirement Decumulation (connects_to_hint)

#### `wealth-management.z4.3` — Ongoing Tax Management

- local ID `Z4.3` · tag `global` · home of `G166` Tax-aware investing & asset location
- **Quick definition (DOCUMENTED):** The year-round, multi-year discipline of managing a household's tax exposure as life and law change — harvesting losses, managing realizations and brackets, executing Roth conversions, and coordinating the investment plan with the tax return — the individual's recurring, guaranteed source of added value.

**Explainer (DOCUMENTED):**

- The managing view of tax (vs. the Z3.4 process view): tax-aware implementation is set up once, but tax management is continuous — every year brings new losses to harvest (G167), gains to manage, bracket-filling opportunities (realize gains or convert to Roth cheaply in low-income years), and law changes to adapt to.
- Multi-year tax planning: smoothing income and realizations across years and brackets — accelerating or deferring income, Roth conversions in low-bracket windows (early retirement, before RMDs and Social Security begin), and tax-gain harvesting in 0%-capital-gains years — a chess game an institution (tax-exempt) never plays.
- Coordinating with the whole plan: tax management touches everything — charitable giving timing (DAF funding, bunching, QCDs — G175/Z2.6), the decumulation drawdown order (G169), gifting low-basis assets for transfer (G175), and the location of new assets (G166) — so the tax view must be integrated across the plan, not run in a silo.
- Adapting to changing law: tax rates, brackets, exemption amounts, and account rules change with legislation — so a live plan continuously re-optimizes (and flags the recency risk that any specific rule cited today may change), exactly the "ever-changing landscape" Swensen describes.
- The value framing: tax management, like behavioral coaching, is a reliable, risk-free source of added after-tax return — unlike security selection, it doesn't require beating the market, just not paying more tax than necessary — which is why it ranks with coaching as a core justification for the advisor's fee (G180).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z1.7` Fiduciary Duty & the Prudent Investor *(module: Asset Management)* — “AM Z1.7 (the institution's tax exemption — *the contrast*). **GAP: a current tax-code reference — rates” [INFERRED type: contrast / boundary]
- → `wealth-management.z3.4` Tax-Aware Implementation — “Z3.4 (the implementation view)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing & asset location”
- → `G167` Tax-loss harvesting — “G167 tax-loss harvesting”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts (Roth conversions, RMDs)”
- → `G169` Retirement decumulation — “G169 decumulation (drawdown tax sequencing)”
- → `G175` Generational wealth transfer — “G175 generational transfer (gifting low-basis assets; step-up)”
- → `G179` Direct indexing — “G179 direct indexing (the ongoing-harvesting engine)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — a current tax-code reference — rates, brackets, and rules are jurisdiction-specific and change yearly (US-centric, recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z4.2` Decumulation as a Managing Discipline (zone_order); `wealth-management.z3.4` Tax-Aware Implementation (connects_to_hint)

#### `wealth-management.z4.4` — Life Events & Estate Maintenance

- local ID `Z4.4` · tag `global` · home of `G173` Estate planning
- **Quick definition (DOCUMENTED):** The ongoing work of keeping the plan and the estate current as life happens — marriage, divorce, children, inheritance, business sale, disability, and death — updating documents, beneficiaries, and the plan so the family's wishes stay accurately reflected and conflict is avoided.

**Explainer (DOCUMENTED):**

- The life events that trigger updates (G173): marriage or partnership, divorce, the birth or adoption of children, a death in the family, a liquidity event (business sale, IPO ★ G102, inheritance), a move across state lines, disability or declining capacity, and the approach of retirement — each requiring the plan, allocation, and estate documents to be revisited.
- Keeping estate documents current: the most common, most damaging estate failure is neglect — outdated beneficiary designations (an ex-spouse still named on a 401(k) or policy, overriding the will — G168), an unfunded living trust, stale guardianship or trustee choices, or documents that no longer match the family — and the discipline of periodic review that prevents the Aretha-Franklin/Brooke-Astor-style disasters Monroe documents.
- Coordinating documents and the plan: ensure the will, trust(s), beneficiary designations, and powers of attorney are mutually consistent and aligned with the current allocation and plan — and that someone (a successor trustee, an executor, an agent under power of attorney) is properly empowered for incapacity and death.
- Planning for incapacity, not just death: durable financial and healthcare powers of attorney and advance directives so that if the client can't act, a trusted agent can — sparing the family costly guardianship/conservatorship proceedings (a core Monroe theme often overlooked in favor of pure death-planning).
- The fiduciary and family-harmony frame (G181, G175): keeping the estate current and the family informed (communicating the why of the plan, using neutral trustees and no-contest clauses) is both an act of fiduciary care for the client and the principal defense against the family conflict that destroys transferred wealth (G175).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `wealth-management.z2.5` Estate Planning & the Trust — “Z2.5 (the estate-planning branch)”
- → `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat — “Z5.4 (the family office that runs this at scale). **GAP: a trusts-and-estates professional source and current exemption/rule figures (recency, jurisdiction-specific).**”
- → `G173` Estate planning — “G173 estate planning”
- → `G174` The trust — “G174 the trust (kept funded and current)”
- → `G175` Generational wealth transfer — “G175 generational transfer (the documents that execute it)”
- → `G168` Tax-advantaged accounts (the wrappers) — “G168 tax-advantaged accounts (beneficiary designations)”
- → `G181` Fiduciary vs. suitability — “G181 fiduciary vs. suitability (keeping the estate current as care)” [INFERRED type: contrast / boundary]
- → `G102` The IPO (issuer/process view) *(module: Investment Banking)* — “★ G102 the IPO process (a liquidity-event trigger)”
- → `G159` Financial planning / the financial plan — “G159 financial planning (the plan updated at each event)”

**Referenced by (DERIVED):** 3 node(s) — `wealth-management.z1.9` Fiduciary vs. Suitability; `wealth-management.z2.5` Estate Planning & the Trust; `wealth-management.z2.6` Generational Wealth Transfer & Philanthropy

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — a trusts-and-estates professional source and current exemption/rule figures (recency, jurisdiction-specific

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z4.3` Ongoing Tax Management (zone_order); `wealth-management.z2.5` Estate Planning & the Trust (connects_to_hint)

### Zone 5 — The Firm & the Client

#### `wealth-management.z5.1` — The Wealth Manager as a Business

- local ID `Z5.1` · tag `global` · home of `G180` Wealth-management fee models
- **Quick definition (DOCUMENTED):** Beyond serving any one family, a wealth-management firm is a business — most often an AUM business whose revenue is a slice of client assets — whose economics, like an asset manager's, reward gathering and retaining assets, but whose product is advice and relationship, not a fund.

**Explainer (DOCUMENTED):**

- The AUM business model (★ G151 reused): most advisory revenue is a percentage of client assets (G180), so the firm's economics turn on gathering and retaining assets — high operating leverage on a platform of advisors, planning tools, and custody — the same scale logic as asset management (AM Z5.1), but with the advisor relationship as the moat.
- The firm structures: the independent RIA (fiduciary, fee-based, often a boutique or a fast-growing aggregator), the wirehouse/broker-dealer (the traditional brokerage, historically commission-driven, now migrating to fee-based advice), the bank/private bank (G176), the multi-family office (G177), and the robo/digital platform (G178) — each a different business model around the same core service.
- The two businesses inside one (echoing AM Z5.1): the advice/planning business (relationship, coaching, planning — the value, G161) and the asset-gathering business (distribution, brand, scale) — and as fees compress, efficiency and scale increasingly decide which firms thrive.
- Consolidation and the RIA roll-up: the industry is consolidating fast — RIA aggregators buying up independent advisors for scale and succession, banks and asset managers buying wealth platforms for the stable, recurring fee stream the wealth channel provides (the reason every asset manager now wants a wealth business — AM Z5.6).
- The succession problem: advisory firms are often built around individual advisors nearing retirement, making advisor succession (and the transfer of client relationships) a defining business challenge — and a driver of the roll-up wave.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z5.1` The Asset Manager as a Business *(module: Asset Management)* — “**AM Z5.1** (the asset manager as a business — *the same AUM logic, product is advice not funds*)”
- → `asset-management.z5.6` Where Asset Management Is Heading *(module: Asset Management)* — “AM Z5.6 (asset managers buying wealth businesses). **GAP: current industry-structure and RIA-consolidation data (recency).**” [INFERRED type: mechanism]
- → `wealth-management.z5.2` What Is Advice Worth? The Fee & Value Debate — “Z5.2 (the fee debate)”
- → `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat — “Z5.4 (the family-office model)”
- → `G180` Wealth-management fee models — “G180 fee models”
- → `G151` AUM-based fee economics & scale *(module: Asset Management)* — “★ G151 AUM economics (the same engine)”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 the advisor's value (the product)”
- → `G176` Private banking — “G176/G177/G178 the firm types/channels”
- → `G177` The family office — “G176/G177/G178 the firm types/channels”
- → `G178` The robo-advisor / digital advice — “G176/G177/G178 the firm types/channels”
- → `G150` The cost/fee drag (Bogle's arithmetic) *(module: Asset Management)* — “★ G150 cost/fee drag (the fee pressure)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z1.8` How Advisors Get Paid: Fee Models

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — current industry-structure and RIA-consolidation data (recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z4.4` Life Events & Estate Maintenance (zone_order)

#### `wealth-management.z5.2` — What Is Advice Worth? The Fee & Value Debate

- local ID `Z5.2` · tag `global` · home of `G158` The active-vs-passive debate
- **Quick definition (DOCUMENTED):** The defining argument of modern wealth management — whether paying ~1% of assets for advice is worth it — which turns on cleanly separating the commodity (cheap index products anyone can buy) from the real value (planning, tax, and behavioral coaching) the fee should buy.

**Explainer (DOCUMENTED):**

- The cost-drag arithmetic applied to advice (★ G150): a 1% AUM advice fee, on top of product fees, compounded over a lifetime, is a large share of returns (Bogle's/Swensen's arithmetic, reused) — so advice must add at least its fee in value or the client is better off self-directing with cheap index funds. The same active-vs-passive logic (★ G158) that indicts expensive funds now scrutinizes the advice fee.
- The value that justifies the fee (G161): the defensible value is not market-beating selection (which the evidence says advisors can't reliably deliver any more than fund managers can) — it is behavioral coaching (preventing the panic-selling and performance-chasing that cost individuals far more than 1%), tax management (G166, a reliable risk-free gain), comprehensive planning (G159), and decumulation and estate coordination — the "advisor's alpha" components that are worth the fee for many households.
- Swensen's indictment of the conflicted model: the for-profit fund and commission-broker complex extracts wealth from individuals by selling high-fee, "suitable"-but-inferior products — the abuse the fiduciary standard (G181) and the fee-only model (G180) exist to remedy. The debate is partly which fee model deserves trust, not just how much.
- Fee compression and transparency: as cheap index products make the product nearly free, the advice fee becomes newly visible and contestable — driving fees down, pushing low-balance clients toward robo/hybrid models (G178), and forcing advisors to demonstrate planning and behavioral value rather than hide behind product selection.
- The honest resolution: for a disciplined, knowledgeable saver with a simple situation, low-cost self-direction (or a robo) may be the right answer; for the many who aren't — who would otherwise buy high, sell low, mismanage taxes, and neglect their estate — good advice is worth well more than its fee. The question is fit, not a universal verdict.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z5.2` The Active-vs-Passive Debate & Fee Compression *(module: Asset Management)* — “**AM Z5.2** (the active-vs-passive/fee debate — *the same arithmetic, applied to the advice fee*)” [INFERRED type: application]
- → `asset-management.z2.2` The Index Fund *(module: Asset Management)* — “AM Z2.2 (the index-fund case).” [INFERRED type: application]
- → `G158` The active-vs-passive debate *(module: Asset Management)* — “★ G158 the active-vs-passive debate”
- → `G150` The cost/fee drag (Bogle's arithmetic) *(module: Asset Management)* — “★ G150 cost/fee drag”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (the value)”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing (reliable value)”
- → `G159` Financial planning / the financial plan — “G159 financial planning (the value)”
- → `G180` Wealth-management fee models — “G180 fee models”
- → `G181` Fiduciary vs. suitability — “G181 fiduciary vs. suitability” [INFERRED type: contrast / boundary]
- → `G178` The robo-advisor / digital advice — “G178 robo-advisor (the low-cost alternative)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z5.1` The Wealth Manager as a Business

**Real-world layer (DOCUMENTED):** Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — — not in Drive

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z5.1` The Wealth Manager as a Business (zone_order)

#### `wealth-management.z5.3` — Distribution & Reaching Households

- local ID `Z5.3` · tag `core`
- **Quick definition (DOCUMENTED):** How wealth-management services and products actually reach families — through advisors and their custodial platforms, employer retirement plans, direct-to-consumer and robo channels, and the model-portfolio and product pipelines that connect asset managers to households — the demand-side plumbing of the whole investment industry.

**Explainer (DOCUMENTED):**

- The channels to the household: the advisor channel (RIAs and broker-dealers, working on custodial platforms like the big custodians), employer retirement plans (the 401(k)/DC system, where target-date defaults and plan menus shape most Americans' investing — the link to AM Z5.3), direct-to-consumer (fund-company and brokerage platforms), and robo/digital (G178) — the routes by which products and advice reach families at each wealth tier (Z1.4).
- Wealth management as asset management's distribution (the cross-module hinge): from the asset manager's seat (AM Z5.3), the advisor channel and model portfolios are the distribution system — a mediocre fund with great advisor/platform distribution outsells a great fund with none — so the wealth channel is where the demand for AM's products is aggregated. This module is the other side of AM Z5.3.
- Model portfolios: pre-built allocations (often by asset managers or platforms) that advisors deploy across many clients — an increasingly dominant distribution form that bundles fund selection and allocation into a turnkey product, blurring the line between asset and wealth management.
- The retirement-plan gateway: the 401(k)/DC menu and its target-date default (G165) are how most households invest at all — making plan-menu placement and the default-option design decisive for both savers' outcomes and asset-gathering.
- The HNW/UHNW "distribution" of alternatives: for wealthy clients, distribution includes the feeders, platforms, and now semi-liquid/evergreen vehicles that channel PE, private credit, and hedge funds (★ G9, ★ G56) into private-wealth portfolios — the democratization pipeline (Z5.5, PE Z5.22, AM Z5.6).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z5.3` Distribution & the Client Relationship *(module: Asset Management)* — “**AM Z5.3** (distribution from the asset-manager seat — *this module is its mirror/demand side*). **GAP: distribution economics” [INFERRED type: contrast / boundary]
- → `wealth-management.z1.4` Client Segments & Channels — “Z1.4 (the segments reached)”
- → `wealth-management.z5.5` Where Wealth Management Is Heading — “Z5.5 (where distribution is heading)”
- → `G178` The robo-advisor / digital advice — “G178 robo-advisor (a direct channel)”
- → `G165` Lifecycle investing — “G165 lifecycle/target-date (the DC default)”
- → `G177` The family office — “G177 family office (the UHNW alternatives channel)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (alternatives reaching the wealth channel)”
- → `G152` The mutual fund (open-end) *(module: Asset Management)* — “★ G152 mutual fund / ★ G139 ETF (the products distributed)”
- → `G139` The ETF & creation/redemption (the AP) *(module: Asset Management)* — “★ G152 mutual fund / ★ G139 ETF (the products distributed)”

**Referenced by (DERIVED):** 1 node(s) — `wealth-management.z1.4` Client Segments & Channels

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — distribution economics, the DC/401(k) system, custodial-platform and model-portfolio mechanics, and the alternatives-feeder ecosystem (recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z5.2` What Is Advice Worth? The Fee & Value Debate (zone_order); `wealth-management.z1.4` Client Segments & Channels (connects_to_hint)

#### `wealth-management.z5.4` — The HNW & Family-Office Allocator's Seat

- local ID `Z5.4` · tag `global` · home of `G177` The family office
- **Quick definition (DOCUMENTED):** At the top of the wealth spectrum, the private client becomes an allocator — the HNW investor and especially the family office (G177) set a policy portfolio, select managers, and access alternatives much like an endowment — the seat where this module fuses with the LP-side nodes of every other module, but always under the individual's tax, horizon, and estate constraints.

**Explainer (DOCUMENTED):**

- The private client as allocator: a wealthy family (or its family office) does what an institutional allocator does — sets a policy portfolio (★ G144), chooses asset classes, selects and monitors external managers (★ G156), and accesses PE, private credit, and hedge funds (★ G9, ★ G56, ★ G57) — the private-client mirror of AM Z5.4.
- The endowment model, adopted and adapted (★ G154): the UHNW family can run an endowment-style program (equity-oriented, diversified, alternatives-heavy, manager-selected) because it has the scale and resources Swensen says the model requires — but it must adapt for the things no endowment faces: taxes (every gain is taxed — G166), a finite, multi-generational horizon (not perpetuity), spending for living family members (decumulation, G169), and estate and generational transfer (G175). This is the AM↔WM contrast at the top of the wealth scale: same allocator's seat, individual's constraints.
- The LP-side convergence (the densest cross-module thread): the family office is the same investor as the LP in PE Z5, the hedge-fund allocator in HF Z5.4, the credit allocator in Credit Z5, and the institutional allocator in AM Z5.4 — funding private equity, hedge funds, private credit, and public markets out of one (taxable, finite-horizon) family portfolio. This node is where the user sees the private-wealth version of the whole allocator portfolio assembled.
- Direct investing and the operating business: at the top end, family offices invest directly (co-investing, buying companies and real estate, stewarding the family operating business) — making them indistinguishable from PE/credit principals (PE Z5.6/Z5.7 co-investment and direct LP investment).
- Manager selection and net-of-tax thinking: the family-office allocator selects managers with the same rigor as an institution (AM Z5.5) but evaluates them net of taxes — an active manager's pre-tax alpha can vanish after the taxes their turnover generates, sharpening the case for tax-efficient indexing even at the top.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `asset-management.z5.4` The Institutional Allocator's Seat *(module: Asset Management)* — “**AM Z5.4** (the institutional allocator's seat — *the same seat, individual constraints*)” [note attribution ambiguous]
- → `private-equity.z5.6` LP Allocation to PE *(module: Private Equity)* — “**PE Z5.6/Z5.7/Z5.8** (the PE LP/co-investor seat)”
- → `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View *(module: Hedge Funds)* — “**HF Z5.4** (allocating to hedge funds)”
- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing *(module: Private Equity)* — “**PE Z5.6/Z5.7/Z5.8** (the PE LP/co-investor seat)”
- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) *(module: Private Equity)* — “**PE Z5.6/Z5.7/Z5.8** (the PE LP/co-investor seat)”
- → `G177` The family office — “G177 the family office”
- → `G154` The endowment model *(module: Asset Management)* — “★ G154 endowment model (adopted-and-adapted — *the key AM↔WM contrast at scale*)” [INFERRED type: contrast / boundary]
- → `G144` The policy portfolio *(module: Asset Management)* — “★ G144 policy portfolio”
- → `G156` Manager selection (the allocator's manager due diligence) *(module: Asset Management)* — “★ G156 manager selection”
- → `G166` Tax-aware investing & asset location — “G166 tax-aware investing (net-of-tax allocation)”
- → `G169` Retirement decumulation — “G169 decumulation / G175 transfer (the individual constraints)”
- → `G175` Generational wealth transfer — “G169 decumulation / G175 transfer (the individual constraints)”
- → `G56` Co-investment *(module: Private Equity)* — “★ G56 co-investment / ★ G57 secondaries”
- → `G57` Secondaries *(module: Private Equity)* — “★ G56 co-investment / ★ G57 secondaries”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20"”

**Referenced by (DERIVED):** 4 node(s) — `wealth-management.z2.6` Generational Wealth Transfer & Philanthropy; `wealth-management.z4.4` Life Events & Estate Maintenance; `wealth-management.z5.1` The Wealth Manager as a Business; `wealth-management.z5.5` Where Wealth Management Is Heading

**Real-world layer (DOCUMENTED):** Swensen,

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — a dedicated UHNW/family-office investment source

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z5.3` Distribution & Reaching Households (zone_order)

#### `wealth-management.z5.5` — Where Wealth Management Is Heading

- local ID `Z5.5` · tag `core`
- **Quick definition (DOCUMENTED):** The forces reshaping the field — the technology-driven democratization of advice (robo and direct indexing), relentless fee compression and the premium on planning-and-behavioral value, the push of private-markets alternatives into the wealth channel, the great generational wealth transfer, and the personalization of portfolios at scale.

**Explainer (DOCUMENTED):**

- Democratization through technology: robo-advisors (G178) and direct indexing (G179) are bringing low-cost allocation, automated rebalancing, and single-stock tax-loss harvesting — techniques once reserved for institutions and the UHNW — down to ordinary investors, compressing the price of the commodity part of wealth management toward zero.
- Fee compression and the value premium: as products and even basic allocation become nearly free, the advice fee (G180) is squeezed and must be justified by planning, tax, and behavioral value (G161) — pushing the industry toward a barbell of cheap digital advice for simple needs and high-touch, high-value planning for complex ones (echoing AM's barbell, AM Z5.1).
- Alternatives in the wealth channel (the convergence): PE, private credit, and hedge funds are being packaged in semi-liquid/evergreen vehicles and pushed into private-wealth and even mass-affluent portfolios — the democratization of alternatives and the convergence of public and private wealth management (the shared "where is this heading" thread with PE Z5.22, AM Z5.6, HF Z5.6, Credit Z5.14). A major opportunity and a major suitability risk (G181) — illiquid, complex, high-fee products reaching investors who may not understand them.
- The great wealth transfer: an enormous intergenerational transfer of wealth is underway (the aging of the post-war generations), reshaping the client base toward heirs (often with different values, lower advisor loyalty, and digital expectations) — making generational transfer (G175), heir engagement, and the retention of next-generation clients a defining strategic problem.
- Personalization and AI: technology enabling mass personalization — custom-indexed, tax-managed, values-aligned portfolios (G179) at scale — and AI reshaping advice delivery, planning, and the advisor's role (augmenting the human advisor's coaching and planning rather than fully replacing it, given that behavioral trust resists automation).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.22` The Evolution & Future of PE *(module: Private Equity)* — “**PE Z5.22** (retail democratization of PE)”
- → `asset-management.z5.6` Where Asset Management Is Heading *(module: Asset Management)* — “**AM Z5.6** (the public/private convergence and direct indexing from the AM seat)” [note attribution ambiguous]
- → `hedge-funds.z5.6` Where Hedge Funds Are Heading *(module: Hedge Funds)* — “**AM Z5.6** (the public/private convergence and direct indexing from the AM seat)” [note attribution ambiguous]
- → `private-credit.z5.14` The Evolution & Future of Private Credit *(module: Private Credit)* — “**HF Z5.6 / Credit Z5.14** (the convergence from those seats). **GAP: the dominant theme of the whole zone — robo/digital advice”
- → `wealth-management.z1.1` What Is Wealth Management? — “Z1.1 (what wealth management is — capstone)”
- → `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat — “Z5.4 (the family-office frontier)”
- → `G178` The robo-advisor / digital advice — “G178 robo-advisor”
- → `G179` Direct indexing — “G179 direct indexing”
- → `G180` Wealth-management fee models — “G180 fee models”
- → `G161` The advisor–client relationship & behavioral coaching ("advisor's alpha") — “G161 behavioral coaching (the durable human value)”
- → `G175` Generational wealth transfer — “G175 generational transfer (the great wealth transfer)”
- → `G9` "2 and 20" *(module: Private Equity)* — “★ G9 "2 and 20" (alternatives democratizing)”
- → `G158` The active-vs-passive debate *(module: Asset Management)* — “★ G158 the active-vs-passive/fee debate”

**Referenced by (DERIVED):** 2 node(s) — `wealth-management.z2.9` The Robo-Advisor & Digital Advice; `wealth-management.z5.3` Distribution & Reaching Households

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — the dominant theme of the whole zone — robo/digital advice, direct indexing, evergreen-alternatives-in-wealth, AI in advice, and the wealth-transfer demographics are all

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat (zone_order); `wealth-management.z1.1` What Is Wealth Management? (connects_to_hint)

## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)

### PART 7 · Cross-zone connective tissue

The graph's power is in the edges that **jump between zones** — and, more than almost any module, between *modules*. Wealth management shares its entire *product* spine with Asset Management and its *allocator* seat (at the top) with every module's LP side, while contributing a planning/tax/estate/behavioral layer that is genuinely its own. The strongest threads:

1. **Goals-based investing (G160) is the spine of the entire module**: introduced in Zone 1 (Z1.1/Z1.2) as the thing that *defines* wealth management against asset management → it organizes the branches in Zone 2 (bucketing, lifecycle) → it is the decision criterion of the Zone 3 process (allocation to goals, not a benchmark) → it is the scorecard of progress-review (Z3.6) → and it is what behavioral coaching keeps the client committed to (Z4.1). One distinction — *the family's goals, not the market* — threaded through all five zones. The individual analogue of AM's "relative return is the spine" thread, *inverted*: here the benchmark is the plan.
2. **Risk capacity vs. tolerance (G163) and human capital (G162) thread through the whole life-cycle**: capacity is computed in Zone 1 (Z1.6) from the balance sheet (including human capital, Z1.5) → it governs the allocation in Zone 3 (Z3.2) → it sets the glide path (G164) that de-risks as human capital depletes (Z2.3) → and it is re-measured at every review (Z3.6) and through decumulation (Z4.2). The Berns engine — fund the goals, govern by capacity — runs across the map.
3. **Tax is the individual's defining problem and runs end-to-end**: introduced in Zone 1 (the wrappers, Z1.7) → it is the *implementation* discipline of Zone 3 (asset location + loss harvesting, Z3.4) → the *ongoing management* discipline of Zone 4 (Z4.3) → the drawdown-ordering problem of decumulation (Z4.2) → and the engine behind direct indexing (Z2.10) and step-up-aware transfer (Z2.6). **Asset location (G166) vs. asset allocation (`★ G143`)** is the featured one-word-apart disambiguation. This is the single largest *structural* difference from Asset Management (the institution is tax-exempt; the household is not) — build it as the tax through-line.
4. **The advisor relationship and behavioral coaching (G161) is the value spine**: it is what wealth management *is* (Z1.1), the reason a robo struggles (Z2.9), the hardest part of rebalancing and the thing that keeps clients invested (Z3.5/Z4.1), the "advisor's alpha" that justifies the fee (Z5.2), and the durable human value that resists automation (Z5.5). The product is not the portfolio; it is the planning and the coaching.
5. **The estate-and-transfer cluster (G173/G174/G175)** connects the estate branch (Z2.5), the transfer/philanthropy branch (Z2.6), the life-event maintenance node (Z4.4), and the family-office seat (Z5.4) — the "passing it on" half of a financial life that no prior module touches, anchored by the trust (G174) and its fiduciary echo (`★ G155`).
6. **The decumulation cluster (G169/G170/G171/G172)** connects the retirement branch (Z2.4), the managing-discipline node (Z4.2), and the glide path's destination (G164) — the "second half of investing" that flips the objective from *grow* to *don't run out*, and whose sequence-of-returns risk (G171) is the danger unique to spending-down.

**The cross-module bridges (this module is, like AM, unusually well-connected):**

7. **Asset Management ↔ Wealth Management is the spine — the institutional and individual halves of money management.** The product/allocation spine (G137–G158) is *one shared set*, reused wholesale, and the two modules are built to be read against each other through explicit "this vs. that" nodes: **relative/benchmark return (AM Z1.4) vs. goals-based return (WM Z2.2)**, **the endowment model (AM Z2.11) vs. the individual investor (WM Z1.2)**, **the institution's tax-exemption (AM Z1.7) vs. the household's tax problem (WM Z3.4)**, **the institutional policy portfolio (AM, fixed) vs. the individual glide path (WM Z2.3, moving)**, and **manager selection for an institution (AM Z5.5) vs. for a household (WM Z3.3, net-of-tax)**. The single sharpest one: **Swensen wrote both books** — *Pioneering Portfolio Management* (institutions) and *Unconventional Success* (individuals) — and concluded the endowment model *does not transfer* to individuals, so the household's correct answer is the *opposite*: low-cost indexing. Same author, same analytics, opposite seat. This is the AM↔WM counterpart to the HF↔AM buy-side spine.
8. **The endowment model (G154), reused as the contrast and then *adopted* at the top.** For ordinary individuals the endowment model is the *foil* that defines what makes their problem different (finite, taxed, decumulating). But for the UHNW family office (WM Z5.4), the endowment model is *adopted* — the family becomes an allocator with the scale to run it — and then *adapted* for taxes, horizon, and estate. The same node plays *contrast* in Zone 1 and *template* in Zone 5: the clearest demonstration that the institutional/individual line is a spectrum, not a wall.
9. **The LP-side convergence — one (taxable, finite-horizon) family portfolio across every module.** The family-office allocator (WM Z5.4) is the *same seat* as the LP in PE Z5, the hedge-fund allocator in HF Z5.4, the credit allocator in Credit Z5, and the institutional allocator in AM Z5.4 — funding private equity, hedge funds, private credit, *and* public markets out of one portfolio, but now under the individual's tax, decumulation, and generational-transfer constraints. The private-wealth completion of the densest LP-side thread in the app.
10. **The liquidity event creates the client — the IB ↔ WM pipeline.** Many wealth-management clients are *created by* an Investment Banking event: the founder whose company is sold or IPO'd (`★ G102`), the executive with concentrated equity comp. The resulting concentrated low-basis position (WM Z3.4) is the household's defining first problem, and the IPO process node (`★ G102`) is the same node seen as PE's exit, IB's process, and now *the origin of private wealth*. Build `★ G102` as a three-seat node (PE exit / IB process / WM client-creation event).
11. **The product is the same, the wrapper is the same, the purpose is new — direct indexing (G179).** Direct indexing fuses the *exposure* of AM's index fund (`★ G138`), the *wrapper* of AM's institutional SMA (`★ G153`), and the *purpose* of the household's tax management (G166) — the clearest "one glossary, recombined for a new seat" node since AM's factors-as-alpha-vs-cheap-beta thread. The same parts, reassembled to serve the individual's tax bill.

---
