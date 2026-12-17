# Module: Private Equity (`private-equity`)

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

A self-contained export of the **Private Equity** module: what it represents, where it sits in the financial ecosystem, how it connects to other modules, how deep and well-sourced it is, what is missing, and the full text of all 105 nodes.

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
| Build order | 1 of 15 |
| Status / visibility | mapped / None |
| Zones | Z1 The PE Ecosystem → Z2 Types of Private Equity → Z3 Doing Deals → Z4 Managing Investments → Z5 Fund Management & the GP–LP Relationship |
| Zone nodes | 105 |
| Shared concepts homed here | 57 (G1–G57) |
| Explainer bullets | 319 |
| Nodes with a real-world layer | 4/105 |
| Nodes citing a source inline | 2/105 |
| Nodes with recorded gaps | 9/105 |
| Original node map | `legacy/markdown/PE_Module_Node_Map.md` |
| Research dossier | none |

## 2. What this module represents and why it matters

### 2.1 In the repository's own words — DOCUMENTED

Front-door node `private-equity.z1.1` — **What Is Private Equity?**:

> Long-term capital invested in private (or soon-to-be-private) companies in exchange for an equity stake that isn't traded on a public market, with the goal of improving the business and selling it at a profit.

### 2.2 Original design intent — DOCUMENTED (frozen node map)

The introduction of the original node map `legacy/markdown/PE_Module_Node_Map.md`, reproduced verbatim. It records the author's intent, scope and sources at design time; where it differs from the canonical JSON, the JSON wins (ADR-001).

**The structural blueprint for the finance learning app.** This is the fully-mapped PE module: every learning node, organized into the five zones, with quick definitions, layered explainer scopes, and knowledge-graph connections. Once the interaction patterns are validated on this module, this same structure becomes the template for Investment Banking, Private Credit, Equity Research, Venture Capital, and the sector modules.

**Sources mapped:** *Mastering Private Equity* (Zeisberger, Prahl & White, INSEAD/Wiley 2017) — primary spine; *Private Equity in Action* (same authors) — the real-world/case layer; *Private Capital Investing* (Ippolito, Wiley) — supplementary, found in Drive, partially fills the private-credit and modeling gaps.

---

##### How to read this map

Every entry is a **node**. Each node carries four things, matching the app's progressive-depth design:

| Field | What it is | Maps to app layer |
|---|---|---|
| **Quick definition** | One sentence, inline-able | Layer 1 — the hover/tap definition |
| **Explainer covers** | Bulleted scope, ordered basic → technical | Layers 2–4 — overview → mechanics → technical depth |
| **Connects to** | Every other node this links to | The graph edges |
| **Tag** | Node role (see legend) | Routing / page type |

**Legend**
- `★ GLOBAL` — a **canonical glossary node**. It appears across multiple zones and gets **one standalone explainer page that everything else links back to**. These are listed up front in the Global Glossary Layer; their deep explainer lives in a stated "home" zone.
- `[core]` — a foundational concept node within a zone.
- `[process]` — a step in a sequential workflow.
- `[branch]` — a sub-strategy or variant that opens its own sub-tree.

**Node IDs** use `Z{zone}.{n}` so edges are concrete and buildable (e.g., `Z3.14`). Glossary nodes also get a `G{n}` index number.

---

### 2.3 Where it sits in the ecosystem — DOCUMENTED / DERIVED

`role` module: a professional seat or industry. It uses the locked five-zone semantic spine Ecosystem → Types → Process → Managing → Meta (`docs/five_zone_template.md`).

## 3. Internal structure — DOCUMENTED

- **Zone 1 — The PE Ecosystem** (front door `Z1.1`, 20 nodes): `Z1.1` What Is Private Equity?; `Z1.2` The PE Fund; `Z1.3` Fund Structure & Key Players; `Z1.4` The PE Fund Lifecycle (10+2); `Z1.5` Capital Calls & Drawdowns; `Z1.6` Committed, Contributed & Invested Capital; `Z1.7` Dry Powder; `Z1.8` Vintage Year; `Z1.9` Blind Pool; `Z1.10` Fund Economics: "2 and 20"; `Z1.11` Management Fees; `Z1.12` Other Fees & Fee Offsets; `Z1.13` Carried Interest; `Z1.14` Distribution Waterfall; `Z1.15` Hurdle Rate / Preferred Return; `Z1.16` Catch-up Mechanism; `Z1.17` Clawback; `Z1.18` The J-curve; `Z1.19` PE Returns — IRR & MOIC (intro); `Z1.20` The GP–LP Relationship (foundations)
- **Zone 2 — Types of Private Equity** (front door `Z2.1`, 27 nodes): `Z2.1` The PE Strategy Spectrum; `Z2.2` Venture Capital Defined; `Z2.3` Start-up Development Stages; `Z2.4` The VC Investor Ecosystem; `Z2.5` The VC Investment Process; `Z2.6` Funding in Rounds & Staged Financing; `Z2.7` VC Term Sheet — Economic Terms ★ GLOBAL (part of G46); `Z2.8` VC Term Sheet — Control Terms ★ GLOBAL (part of G46); `Z2.9` Liquidation Preference; `Z2.10` Anti-dilution Provisions; `Z2.11` Capitalization Table (Cap Table); `Z2.12` Pre-money / Post-money Valuation; `Z2.13` Dilution; `Z2.14` ESOP & Employee Equity; `Z2.15` VC Economics & the Power Law; `Z2.16` Growth Equity Defined; `Z2.17` Growth Equity Targets; `Z2.18` The Growth Equity Investment Process; `Z2.19` Minority Shareholder Rights; `Z2.20` Buyouts Defined; `Z2.21` Leveraged Buyout (LBO) Mechanics; `Z2.22` Sources & Uses of Funds; `Z2.23` Buyout Value Drivers & Returns; `Z2.24` Management Teams in a Buyout; `Z2.25` Types of Buyout Transactions; `Z2.26` Distressed Private Equity; `Z2.27` Real Assets PE
- **Zone 3 — Doing Deals** (front door `Z3.1`, 19 nodes): `Z3.1` The PE Deal Funnel & Value Chain; `Z3.2` Deal Sourcing & Generating Deal Flow; `Z3.3` The Auction Process; `Z3.4` Due Diligence; `Z3.5` Due Diligence Areas; `Z3.6` The Valuation Toolkit; `Z3.7` Enterprise Value vs Equity Value; `Z3.8` Valuation Multiples; `Z3.9` Valuing Early-stage vs Mature Companies; `Z3.10` DCF & Cost of Capital; `Z3.11` LBO Analysis / Ability-to-Pay; `Z3.12` Deal Pricing Dynamics; `Z3.13` Pricing Adjustments & Closing Mechanisms; `Z3.14` Buyout Funding Instruments / The Debt Stack; `Z3.15` Investment Structures & SPVs; `Z3.16` PE Transaction Documentation; `Z3.17` Sale & Purchase Agreement (SPA); `Z3.18` Buyout Debt Documentation & Covenants; `Z3.19` Equity Documentation
- **Zone 4 — Managing Investments** (front door `Z4.1`, 17 nodes): `Z4.1` Active Ownership & the Holding Period; `Z4.2` Corporate Governance in PE; `Z4.3` Alignment of Interest; `Z4.4` Securing & Working with Management Teams; `Z4.5` Management Compensation & Sweet Equity; `Z4.6` Operational Value Creation; `Z4.7` The 100-Day Plan / Value Creation Plan; `Z4.8` Measuring Operational Value Creation; `Z4.9` Buy-and-Build / Add-on Acquisitions; `Z4.10` Responsible Investment & ESG; `Z4.11` Exit; `Z4.12` Exit Preparation / Exit Shaping; `Z4.13` Exit Paths; `Z4.14` IPO as an Exit; `Z4.15` Trade Sale; `Z4.16` Secondary Buyout (SBO); `Z4.17` Dividend Recapitalization
- **Zone 5 — Fund Management & the GP–LP Relationship** (front door `Z5.1`, 22 nodes): `Z5.1` Fund Formation & Vehicles; `Z5.2` The Limited Partnership Agreement (LPA); `Z5.3` The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11; `Z5.4` The Fundraising Process; `Z5.5` Fundraising Documentation; `Z5.6` LP Allocation to PE; `Z5.7` LP Portfolio Construction & Commitment Pacing; `Z5.8` PE Fund Manager Selection (GP Due Diligence); `Z5.9` Managing an Existing PE Portfolio; `Z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3; `Z5.11` IRR; `Z5.12` MOIC / Multiple of Money; `Z5.13` DPI, RVPI & TVPI; `Z5.14` PME (Public Market Equivalent); `Z5.15` Winding Down a Fund; `Z5.16` Zombie Funds & Tail-end Solutions; `Z5.17` Co-investment; `Z5.18` LP Direct Investment ("Going Direct"); `Z5.19` PE Secondaries; `Z5.20` Listed Private Equity; `Z5.21` PE Risk Management; `Z5.22` The Evolution & Future of PE

## 4. Relationships with other modules — DERIVED

**Foundational dependencies** — other modules whose nodes or homed concepts this module references:

- none

**Downstream use** — other modules that reference this module's nodes or the concepts it homes:

- Venture Capital: 101 link(s) — `G38` Liquidation preference; `G39` Anti-dilution; `G1` IRR (Internal Rate of Return); `G2` MOIC / Multiple of Money; `G40` Cap table; `G42` Dilution
- Private Credit: 97 link(s) — `G29` Leverage; `G33` Debt stack / Funding instruments; `G34` Covenant; `G7` LP (Limited Partner); `G1` IRR (Internal Rate of Return); `G24` EBITDA
- Investment Banking: 61 link(s) — `private-equity.z4.13` Exit Paths; `G33` Debt stack / Funding instruments; `G36` SPA (Sale & Purchase Agreement); `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z3.10` DCF & Cost of Capital; `G42` Dilution
- Real Estate: 60 link(s) — `G29` Leverage; `G1` IRR (Internal Rate of Return); `G2` MOIC / Multiple of Money; `G3` DPI / RVPI / TVPI; `private-equity.z1.2` The PE Fund; `G7` LP (Limited Partner)
- Hedge Funds: 34 link(s) — `G29` Leverage; `G9` "2 and 20"; `private-equity.z4.2` Corporate Governance in PE; `G1` IRR (Internal Rate of Return); `private-equity.z1.1` What Is Private Equity?; `private-equity.z1.3` Fund Structure & Key Players
- Wealth Management: 25 link(s) — `G9` "2 and 20"; `private-equity.z5.6` LP Allocation to PE; `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing; `private-equity.z5.22` The Evolution & Future of PE; `G7` LP (Limited Partner); `G56` Co-investment
- Asset Management: 24 link(s) — `private-equity.z5.6` LP Allocation to PE; `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence); `G9` "2 and 20"; `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing; `private-equity.z1.1` What Is Private Equity?; `private-equity.z1.2` The PE Fund
- Macro & Economics: 11 link(s) — `G27` Valuation multiples; `G4` J-curve; `G29` Leverage; `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z3.12` Deal Pricing Dynamics; `private-equity.z5.21` PE Risk Management
- Fixed Income: 8 link(s) — `G29` Leverage; `G34` Covenant; `G1` IRR (Internal Rate of Return)
- Energy (Sector): 8 link(s) — `private-equity.z2.27` Real Assets PE; `G20` LPA (Limited Partnership Agreement); `G24` EBITDA; `G25` Enterprise Value (EV); `G26` Equity Value; `G27` Valuation multiples
- Consumer Discretionary (Sector): 6 link(s) — `G24` EBITDA; `G25` Enterprise Value (EV); `G26` Equity Value; `G27` Valuation multiples; `G31` Working capital; `G34` Covenant
- Information Technology (Sector): 6 link(s) — `G27` Valuation multiples; `G28` Due diligence; `G29` Leverage; `G34` Covenant; `G42` Dilution; `G53` IPO (as exit)
- Financials (Sector): 5 link(s) — `G29` Leverage; `G25` Enterprise Value (EV); `G27` Valuation multiples; `G34` Covenant

**Not linked in either direction:** Equity Research.

**Disambiguation pairs involving concepts homed here (DOCUMENTED):** `G20` LPA (Limited Partnership Agreement) ↔ `G306` The master limited partnership (MLP) (Z2.2); `G53` IPO (as exit) ↔ `G102` The IPO (issuer/process view)

## 5. Shared concepts homed in this module — DOCUMENTED

| ID | Term | Definition | Home node | Other modules using it |
|---|---|---|---|---|
| G1 | IRR (Internal Rate of Return) | The annualized, time-weighted rate that discounts a fund's or deal's cash flows to zero — PE's headline return number. | private-equity.z5.11 | 7 |
| G2 | MOIC / Multiple of Money | The absolute multiple capital returns — total value ÷ capital invested (e.g., 2.5×); ignores time. | private-equity.z5.12 | 4 |
| G3 | DPI / RVPI / TVPI | The three multiples splitting fund value into cash already returned (DPI), value still held (RVPI), and the sum (TVPI). | private-equity.z5.13 | 2 |
| G4 | J-curve | The shape of an LP's cumulative net cash flow — negative early (fees + drawdowns), turning positive as exits return capital. | private-equity.z1.18 | 3 |
| G5 | PME (Public Market Equivalent) | A benchmark comparing a fund's return to what the same cash flows would have earned in a public index. | private-equity.z5.14 | 1 |
| G6 | GP (General Partner) | The fund's manager — makes all investment decisions, owes a fiduciary duty to LPs, and bears unlimited liability. | private-equity.z1.3 | 4 |
| G7 | LP (Limited Partner) | A passive investor in the fund whose liability is capped at its committed capital. | private-equity.z1.3 | 5 |
| G8 | Management fee | The annual fee (~1.3–2.5% of committed, then invested, capital) paid to the manager to run the fund. | private-equity.z1.11 | 5 |
| G9 | "2 and 20" | The standard PE comp model: ~2% management fee + 20% of profits (carry) to the GP. | hedge-funds.z1.5 | 5 |
| G10 | Carried interest ("carry") | The GP's ~20% share of net fund profits — the main performance incentive. | private-equity.z1.13 | 3 |
| G11 | Distribution waterfall | The contractual order proceeds flow back: return capital → preferred return → GP catch-up → split profits. | private-equity.z1.14 | 2 |
| G12 | Hurdle rate / Preferred return | The minimum annual return (typically 8%) LPs must get before the GP earns carry. | private-equity.z1.15 | 3 |
| G13 | Catch-up | The waterfall step letting the GP collect profits until it holds its full ~20% once the hurdle is met. | private-equity.z1.16 | 2 |
| G14 | Clawback | An LPA provision forcing the GP to return any carry it was overpaid across the fund's life. | private-equity.z1.17 | 2 |
| G15 | Capital call / Drawdown | The GP's demand for a portion of committed capital as deals and fees arise. | private-equity.z1.5 | 3 |
| G16 | Committed / Contributed / Invested capital | Capital pledged vs. capital actually called (paid-in) vs. capital deployed into deals. | private-equity.z1.6 | 2 |
| G17 | Dry powder | Committed-but-not-yet-invested capital available to deploy (fund-level or industry-wide). | private-equity.z1.7 | 1 |
| G18 | Vintage year | The year a fund first closes and starts investing — the basis for peer benchmarking. | private-equity.z1.8 | 3 |
| G19 | Blind pool | A fund whose investors commit before knowing which companies it will buy, trusting the mandate. | private-equity.z1.9 | 3 |
| G20 | LPA (Limited Partnership Agreement) | The fund's governing contract — mandate, economics, governance, and LP–GP rights. | private-equity.z5.2 | 3 |
| G21 | Commitment / Investment period | The ~4–5-year window during which the GP can call capital for new investments. | private-equity.z1.4 | 1 |
| G22 | Holding period | The ~3–7 years a fund owns a company, working to create value before exit. | private-equity.z1.4 | 0 |
| G23 | GP commitment ("skin in the game") | The GP's own capital in the fund (typically 1–5%) that aligns it with LPs. | private-equity.z1.3 | 1 |
| G24 | EBITDA | Earnings before interest, taxes, depreciation & amortization — the cash-earnings proxy PE prices and lends against. | private-equity.z3.8 | 7 |
| G25 | Enterprise Value (EV) | The value of the whole business — what you'd pay to own its operations free of its capital structure. | private-equity.z3.7 | 5 |
| G26 | Equity Value | What's left for shareholders after subtracting net debt from enterprise value. | private-equity.z3.7 | 3 |
| G27 | Valuation multiples | Shorthand pricing ratios (EV/EBITDA, EV/Sales, P/E) that value a company relative to peers or precedents. | private-equity.z3.8 | 9 |
| G28 | Due diligence | The systematic investigation of a target's business, finances, legal standing, and risks before committing. | investment-banking.z3.11 | 6 |
| G29 | Leverage | Borrowed money used alongside equity to fund a deal, amplifying both returns and risk. | private-equity.z2.21 | 10 |
| G30 | Net debt | Total debt minus cash — the figure that bridges enterprise value to equity value. | private-equity.z3.7 | 1 |
| G31 | Working capital | The cash tied up in day-to-day operations; its "normal" level is pegged at closing. | private-equity.z3.13 | 2 |
| G32 | Sources & uses | The deal-funding table showing where money comes from (debt + equity) and what it pays for. | private-equity.z2.22 | 0 |
| G33 | Debt stack / Funding instruments | The layered mix of debt instruments ranked by seniority and risk (senior → mezzanine → PIK). | private-equity.z3.14 | 4 |
| G34 | Covenant | A condition in a loan agreement that protects lenders and constrains the borrower. | private-equity.z3.18 | 7 |
| G35 | SPV (Special Purpose Vehicle) | A holding company created to ring-fence a deal, house debt, and hold equity. | private-equity.z3.15 | 2 |
| G36 | SPA (Sale & Purchase Agreement) | The master contract governing a company's sale — price, conditions, warranties, remedies. | private-equity.z3.17 | 2 |
| G37 | Preferred equity | Shares that rank ahead of common stock for distributions and carry special rights. | private-equity.z2.7 | 4 |
| G38 | Liquidation preference | Preferred holders' right to get their money back (sometimes a multiple) before common in an exit. | private-equity.z2.9 | 1 |
| G39 | Anti-dilution | Protections adjusting earlier investors' price if a later round is raised at a lower valuation. | private-equity.z2.10 | 1 |
| G40 | Cap table | The ledger of who owns what — shares, options, and ownership percentages. | private-equity.z2.11 | 2 |
| G41 | Pre-money / Post-money | A company's value before vs. after new investment (post = pre + new money). | private-equity.z2.12 | 1 |
| G42 | Dilution | The drop in existing owners' percentage stake when new shares are issued. | private-equity.z2.13 | 4 |
| G43 | Drag-along / Tag-along | Rights letting a majority force, or a minority join, a sale of shares. | private-equity.z2.8 | 1 |
| G44 | Minority shareholder rights | The protections a non-controlling investor negotiates to safeguard its stake and influence. | private-equity.z2.19 | 1 |
| G45 | Sweet equity / Management equity | The outsized-upside equity package given to portfolio-company management. | private-equity.z4.5 | 0 |
| G46 | Term sheet | The non-binding document setting the headline economic and control terms of an investment. | private-equity.z2.7 | 1 |
| G47 | Active ownership | PE's hands-on, urgency-driven involvement in a company during the holding period. | private-equity.z4.1 | 1 |
| G48 | Alignment of interest | Structuring incentives so management, GP, and LPs all win from the same outcome. | private-equity.z4.3 | 0 |
| G49 | Operational value creation | Growing returns by improving the actual business — revenue, margins, operations — not just leverage. | private-equity.z4.6 | 0 |
| G50 | 100-Day Plan / Value Creation Plan | The urgent post-close action plan setting priorities, metrics, and quick wins from day one. | private-equity.z4.7 | 0 |
| G51 | Corporate governance | The board-level control and oversight structures PE uses to steer a portfolio company. | private-equity.z4.2 | 1 |
| G52 | Exit | The sale or listing through which a fund realizes its investment and returns capital. | private-equity.z4.11 | 3 |
| G53 | IPO (as exit) | Listing the company publicly to sell the stake down over time. | private-equity.z4.14 | 4 |
| G54 | Trade sale | Selling the company to a strategic (corporate) buyer. | private-equity.z4.15 | 0 |
| G55 | Secondary buyout (SBO) | Selling a portfolio company to another PE fund. | private-equity.z4.16 | 1 |
| G56 | Co-investment | LPs investing directly alongside a GP in a specific deal, usually fee-free. | private-equity.z5.17 | 2 |
| G57 | Secondaries | The market for buying/selling existing fund stakes and portfolios. | private-equity.z5.19 | 2 |

## 6. Depth and coverage signals

Share of this module's nodes whose text carries each dimension's vocabulary (INFERRED; vocabularies in `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` §12). A high share means the words appear, not that the dimension is well taught; a low share is a place to look.

| Scope | Nodes | 1 Purpose | 2 Architecture | 3 Mechanics | 4 Pricing & valuation | 5 Relationships | 6 Observation | 7 Transmission | 8 Investigation |
|---|---|---|---|---|---|---|---|---|---|
| Zone 1 The PE Ecosystem | 20 | 45% | 25% | 50% | 50% | 60% | 5% | 25% | 0% |
| Zone 2 Types of Private Equity | 27 | 26% | 22% | 33% | 78% | 74% | 4% | 19% | 4% |
| Zone 3 Doing Deals | 19 | 26% | 26% | 21% | 68% | 89% | 16% | 42% | 58% |
| Zone 4 Managing Investments | 17 | 18% | 12% | 18% | 82% | 71% | 12% | 6% | 18% |
| Zone 5 Fund Management & the GP–LP Relationship | 22 | 18% | 5% | 32% | 64% | 59% | 18% | 9% | 14% |
| **Module** | 105 | 27% | 18% | 31% | 69% | 70% | 10% | 20% | 17% |
| *All modules* | 629 | 55% | 58% | 50% | 81% | 93% | 45% | 48% | 46% |

## 7. Source provenance

**Inline citations found in node text (DERIVED):**

- **Ippolito:** `Z3.10` (Ippolito Ch. 7); `Z3.14` (Ippolito Ch. 2)

**Nodes with no inline attribution (MISSING):** 103/105: Z1.1, Z1.2, Z1.3, Z1.4, Z1.5, Z1.6, Z1.7, Z1.8, Z1.9, Z1.10, Z1.11, Z1.12, Z1.13, Z1.14, Z1.15, Z1.16, Z1.17, Z1.18, Z1.19, Z1.20, Z2.1, Z2.2, Z2.3, Z2.4, Z2.5, Z2.6, Z2.7, Z2.8, Z2.9, Z2.10, Z2.11, Z2.12, Z2.13, Z2.14, Z2.15, Z2.16, Z2.17, Z2.18, Z2.19, Z2.20, Z2.21, Z2.22, Z2.23, Z2.24, Z2.25, Z2.26, Z2.27, Z3.1, Z3.2, Z3.3, Z3.4, Z3.5, Z3.6, Z3.7, Z3.8, Z3.9, Z3.11, Z3.12, Z3.13, Z3.15, Z3.16, Z3.17, Z3.18, Z3.19, Z4.1, Z4.2, Z4.3, Z4.4, Z4.5, Z4.6, Z4.7, Z4.8, Z4.9, Z4.10, Z4.11, Z4.12, Z4.13, Z4.14, Z4.15, Z4.16, Z4.17, Z5.1, Z5.2, Z5.3, Z5.4, Z5.5, Z5.6, Z5.7, Z5.8, Z5.9, Z5.10, Z5.11, Z5.12, Z5.13, Z5.14, Z5.15, Z5.16, Z5.17, Z5.18, Z5.19, Z5.20, Z5.21, Z5.22.

## 8. Known limitations and gaps — DOCUMENTED

- `Z2.26` Distressed Private Equity — `source`: restructuring depth
- `Z2.27` Real Assets PE — `source`: real-estate & infrastructure texts
- `Z3.10` DCF & Cost of Capital — `source`: full modeling mechanics
- `Z3.14` Buyout Funding Instruments / The Debt Stack — `source`: private-credit depth (partly covered by Ippolito Ch. 2 & 11
- `Z3.15` Investment Structures & SPVs — `source`: tax structuring
- `Z3.18` Buyout Debt Documentation & Covenants — `source`: private-credit & restructuring depth
- `Z4.10` Responsible Investment & ESG — `recency`: post-2017 ESG/impact frameworks (recency
- `Z5.19` PE Secondaries — `recency`: post-2017 continuation-fund boom (recency
- `Z5.22` The Evolution & Future of PE — `source`: post-2017 developments (NAV lending, evergreen/semi-liquid vehicles, private-wealth channel

Mentions in the defect register (`docs/MIGRATION_DEFECTS.md`):

| 4 | asset-management.z5.4 | AM Z5.7 | same | PE Z5.7 (context is the PE allocator seat — may be a dropped "PE" prefix) | FIXED — `connects_to` → `private-equity.z5.7` |
| 5 | asset-management.z5.4 | AM Z5.8 | same | PE Z5.8 (same pattern as #4) | FIXED — `connects_to` → `private-equity.z5.8` |
| 6 | investment-banking.z3.13 | PE Z3.20 | PE Zone 3 ends at Z3.19 | PE Z3.17 (SPA) or Z3.19 (equity documentation) — "transaction documentation" | FIXED — `connects_to` → `private-equity.z3.16` (PE Transaction Documentation) |
| 7 | investment-banking.z3.14 | PE Z3.20 | same | same as #6 | FIXED — `connects_to` → `private-equity.z3.16` |
| 9 | wealth-management.z2.8 | WM Z5.7 | WM Zone 5 ends at Z5.5 | inspect source line | FIXED — `connects_to_raw` cites PE Z5.6/Z5.7; → `private-equity.z5.7` |
| 10 | wealth-management.z5.4 | WM Z5.7 | same | possibly PE Z5.7 (dropped prefix, same as AM pattern) | FIXED — `connects_to` → `private-equity.z5.7` |
| 11 | wealth-management.z5.4 | WM Z5.8 | same | possibly PE Z5.8 | FIXED — `connects_to` → `private-equity.z5.8` |
| 14 | macro-economics.z1.6 connects_to | Legacy prose `PE Z2.21 / Z3.12 / Z5.21` — bare `Z3.12`/`Z5.21` were parsed as in-module refs | **FIXED** in `parse_markdown.py` via `propagate_abbrev_prefix()`; re-parsed to `private-equity.z3.12` / `.z5.21`. | FIXED |
| 21 | Consumer LBO (brand + cash flow + leverage) | `sector-consumer-discretionary.z4.2` (named, not built) | Private Equity depth (sector LBO application) | OPEN |

From the original node map — *PART 9 · Source gaps — material we need but don't have*:

Concepts the books *reference or assume* but don't cover deeply enough to build authoritative nodes from. Flagged by priority.

**High priority (blocks whole node clusters):**
1. **Private credit / direct lending (fund-level).** Mastering PE covers mezzanine and distressed debt only as buyout inputs. → *Partially solved:* **Ippolito's *Private Capital Investing* is now in the Drive** and covers debt products (Ch. 2), private debt structuring (Ch. 11), and distress (Ch. 13). Still ideal: **Nesbitt, *Private Debt***, for the direct-lending *fund* business (BDCs, fund economics, the asset class). Needed for Z2.26, Z3.14, Z3.18 and the future Private Credit module.
2. **LBO / DCF / comps modeling mechanics.** Z3.10 and Z3.11 are survey-level in Mastering PE. → **Rosenbaum & Pearl, *Investment Banking*** (already flagged in the project; needs a text-based PDF) is the canonical source; Ippolito Ch. 6–9 helps in the interim.
3. **Macroeconomics, interest rates & credit cycles.** The engine behind leverage availability, entry multiples, and exit windows — assumed throughout, taught nowhere. Needed for Core Concepts and to give Z2.21/Z3.12/Z5.21 their "why now" context. → need a dedicated macro/credit-cycle text.

**Medium priority (deepens existing nodes):**
4. **Dedicated venture capital text.** Mastering PE's VC chapter is a strong survey but predates modern instruments (SAFEs, convertible notes, valuation caps, pro-rata rights, modern seed mechanics, startup-secondary markets). → **Feld & Mendelson, *Venture Deals*** is the standard — and Brad Feld is already a guest author in Mastering PE. Needed to flesh out Z2.7–Z2.15 and the future VC module.
5. **Restructuring / distressed depth.** Turnaround and loan-to-own (Z2.26) need real mechanics. → **Moyer, *Distressed Debt Analysis***.
6. **Real estate & infrastructure.** Z2.27 (real assets) is thin; each vertical needs its own source for the sector modules. → real-estate (e.g., Linneman/Geltner) and an infrastructure-investing text.
7. **Tax structuring.** SPV/jurisdiction choices (Z3.15) are sketched, not explained. → a cross-border PE tax-structuring source.

**Recency gaps (both core books are 2017 — flag for every node touched):**
8. **ESG / impact frameworks** (Z4.10): the field has standardized since 2017 (PRI evolution, SFDR, the ISSB/SASB consolidation, the SDR regime). The book's "emerging frameworks" framing is now dated.
9. **Secondaries & continuation funds** (Z5.19, Z5.15): the GP-led / continuation-vehicle market barely existed in 2017 and is now a dominant exit and liquidity route. Needs a current source.
10. **Fund finance & NAV lending** (touches Z1.5, Z5.21): subscription lines and NAV facilities now materially shape reported IRRs and LP cash flows — absent from the 2017 text. Needs a current source.
11. **Retail / democratization** (Z5.22): evergreen, interval, and semi-liquid vehicles and the private-wealth distribution channel have moved fast since 2017. Needs a current source.
12. **Fund accounting & ILPA reporting standards** (Z1.12, Z5.5, Z5.10): referenced (ILPA, "Performance Reporting 2.0") but the operational detail needs a dedicated fund-accounting source.

**Build note:** every node with a `GAP:` tag in the map above should carry a visible "source needed" flag in the CMS so content isn't written from memory where the books are thin. When a gap-filling book is added to the Drive, its concepts become new nodes that attach at the flagged connection points — the graph grows at its seams, exactly as the architecture intends.

---

## 9. Open research questions for this module — INTERPRETATION

1. The weakest dimension signals here are 6 Observation (10%) and 8 Investigation (17%). Which nodes most need that content, and which sources supply it?
2. 103 of 105 nodes carry no inline attribution. Which original sources support them, and do those sources agree with the node text?
3. Which concepts that a professional in this area relies on have no node at all? Compare against the original literature (02 §6).
4. This module links most to: none. It has no links with: Equity Research. Are those absences real, or missing connections?
5. Which relationships listed in §10 are explained (the author's note says *why*), and which are bare references that a learner could not follow?
6. 9 recorded gaps (§8) name missing or thin sources. Which can be closed with materials already in the Drive library?

## 10. Full node content — DOCUMENTED

Every node in zone order, reproduced from `content/modules/private-equity/zones/`.

### Zone 1 — The PE Ecosystem

#### `private-equity.z1.1` — What Is Private Equity?

- local ID `Z1.1` · tag `core`
- **Quick definition (DOCUMENTED):** Long-term capital invested in private (or soon-to-be-private) companies in exchange for an equity stake that isn't traded on a public market, with the goal of improving the business and selling it at a profit.

**Explainer (DOCUMENTED):**

- The simple business model: buy a stake, improve the company, sell after a limited holding period.
- PE vs. public equity: illiquidity, long horizon, control/influence, information access.
- The PE umbrella: venture capital, growth equity, buyouts, and alternative strategies — one spectrum by company maturity.
- "Organized" PE (professional funds) vs. "informal" private capital (angels, family money).
- Scale of the asset class and why companies seek PE at inflection points (growth, succession, turnaround, take-private).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.2` The PE Fund — “Z1.2”
- → `private-equity.z2.1` The PE Strategy Spectrum — “Z2.1 (the strategy spectrum)”
- → `private-equity.z5.22` The Evolution & Future of PE — “Z5.22 (industry evolution).”
- → `G29` Leverage — “G29 Leverage” [INFERRED type: causal]
- → `G52` Exit — “G52 Exit”

**Referenced by (DERIVED):** 10 node(s) — `asset-management.z1.1` What Is Asset Management?; `hedge-funds.z1.1` What Is a Hedge Fund?; `investment-banking.z1.1` What Is Investment Banking?; `investment-banking.z1.3` Sell-Side vs. Buy-Side; `private-credit.z1.1` What Is Private Credit?; `private-equity.z2.1` The PE Strategy Spectrum; `private-equity.z5.22` The Evolution & Future of PE; `real-estate.z1.1` What Is (Commercial) Real Estate Investing?; `venture-capital.z1.1` What Is Venture Capital?; `venture-capital.z1.4` VC vs. PE vs. Growth Equity vs. Angel

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

#### `private-equity.z1.2` — The PE Fund

- local ID `Z1.2` · tag `core`
- **Quick definition (DOCUMENTED):** A stand-alone, finite-life pooled vehicle that raises committed capital to buy and later sell equity stakes, with investors locked in for roughly ten years.

**Explainer (DOCUMENTED):**

- Closed-end structure: finite life, no early redemption, capital committed up front but drawn over time.
- The blind-pool principle and the fund mandate.
- Fund (the vehicle) vs. firm (the manager) vs. family of funds.
- Why the limited-partnership form dominates (vs. LLC/corporate vehicles).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players — “Z1.3”
- → `private-equity.z5.1` Fund Formation & Vehicles — “Z5.1 (fund formation).”
- → `G19` Blind pool — “★ G19 Blind pool”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”
- → `G16` Committed / Contributed / Invested capital — “★ G16 Committed capital”
- → `G6` GP (General Partner) — “★ G6 GP”
- → `G7` LP (Limited Partner) — “★ G7 LP”

**Referenced by (DERIVED):** 6 node(s) — `asset-management.z3.1` Setting the Mandate & the Benchmark; `private-equity.z1.1` What Is Private Equity?; `real-estate.z1.5` Real Estate Fund Structures (inherited); `real-estate.z2.6` Open-End vs. Closed-End Real Estate Funds; `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `wealth-management.z3.1` Discovery & the Financial Plan

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.1` What Is Private Equity? (zone_order)

#### `private-equity.z1.3` — Fund Structure & Key Players

- local ID `Z1.3` · tag `core` · also hosts `G6`, `G7`, `G23`
- **Quick definition (DOCUMENTED):** The legal architecture linking the PE firm, the GP, the investment manager, the LPs, and the portfolio companies into one fund.

**Explainer (DOCUMENTED):**

- PE firm vs. GP vs. investment manager — why they're separate legal entities (liability insulation).
- GP: fiduciary duty, decision-making authority, unlimited liability; the investment committee (IC).
- LPs: who they are — pensions, endowments, insurers, banks, family offices, sovereign wealth funds, funds-of-funds — and why they stay passive (limited-liability rule).
- Portfolio / investee / target company and the 10–15-company portfolio.
- GP commitment ("skin in the game") and the two relationships a GP must manage (LPs ↔ companies).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.4` The PE Fund Lifecycle (10+2) — “Z1.4”
- → `private-equity.z5.1` Fund Formation & Vehicles — “Z5.1”
- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “Z5.8 (manager selection)”
- → `G6` GP (General Partner) — “★ G6 GP”
- → `G7` LP (Limited Partner) — “★ G7 LP”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”
- → `G23` GP commitment ("skin in the game") — “★ G23 GP commitment”
- → `G48` Alignment of interest — “G48 Alignment.”

**Referenced by (DERIVED):** 12 node(s) — `hedge-funds.z1.4` Fund Structure & Key Players; `investment-banking.z5.5` Talent, the Career & the Buy-Side Exit; `private-credit.z1.11` Sponsored vs. Non-Sponsored Lending; `private-credit.z1.17` Key Players & Roles Inside a Credit Fund; `private-credit.z3.18` Sponsor Dynamics & Documentation Leverage; `private-equity.z1.2` The PE Fund; `private-equity.z2.27` Real Assets PE; `private-equity.z5.1` Fund Formation & Vehicles; `private-equity.z5.20` Listed Private Equity; `real-estate.z1.5` Real Estate Fund Structures (inherited); `venture-capital.z1.3` The Players: LPs, GPs, Founders & the Startup; `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.2` The PE Fund (zone_order)

#### `private-equity.z1.4` — The PE Fund Lifecycle (10+2)

- local ID `Z1.4` · tag `core` · also hosts `G21`, `G22`
- **Quick definition (DOCUMENTED):** The staged timeline over which a fund raises, deploys, holds, and harvests capital — typically ten years plus two one-year extensions.

**Explainer (DOCUMENTED):**

- The four overlapping periods: fundraising → investment → holding → divestment/harvest.
- First close vs. final close; the 12–18-month fundraising window.
- Investment period (4–5 yrs), follow-ons and add-ons after it closes, recycling of capital.
- Extensions ("+2") and why funds need them.
- Successor funds, "re-ups," and the lifecycle of a successful firm running overlapping vintages.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process — “Z5.4 (fundraising).”
- → `G21` Commitment / Investment period — “★ G21 Investment period”
- → `G22` Holding period — “★ G22 Holding period”
- → `G18` Vintage year — “★ G18 Vintage year”
- → `G15` Capital call / Drawdown — “★ G15 Capital call”
- → `G17` Dry powder — “★ G17 Dry powder”
- → `G4` J-curve — “★ G4 J-curve”

**Referenced by (DERIVED):** 6 node(s) — `investment-banking.z1.6` The Financial Sponsors Coverage Relationship; `private-equity.z1.3` Fund Structure & Key Players; `private-equity.z4.9` Buy-and-Build / Add-on Acquisitions; `private-equity.z5.15` Winding Down a Fund; `real-estate.z1.5` Real Estate Fund Structures (inherited); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.3` Fund Structure & Key Players (zone_order)

#### `private-equity.z1.5` — Capital Calls & Drawdowns

- local ID `Z1.5` · tag `global` · home of `G15` Capital call / Drawdown
- **Quick definition (DOCUMENTED):** The GP's demands for portions of LPs' committed capital as deals and fees arise, rather than taking all the cash up front.

**Explainer (DOCUMENTED):**

- Mechanics and the ~10-business-day notice period.
- Committed → contributed (paid-in) → invested capital.
- LP default remedies: penalty interest, forced secondary sale, loss of future profit share.
- Recycling provisions and "quick-flip" reinvestment rules.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing — “Z5.7 (commitment pacing).”
- → `G16` Committed / Contributed / Invested capital — “★ G16 Committed/contributed capital”
- → `G17` Dry powder — “★ G17 Dry powder”
- → `G4` J-curve — “★ G4 J-curve”
- → `G57` Secondaries — “★ G57 Secondaries”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.4` The PE Fund Lifecycle (10+2) (zone_order)

#### `private-equity.z1.6` — Committed, Contributed & Invested Capital

- local ID `Z1.6` · tag `global` · home of `G16` Committed / Contributed / Invested capital
- **Quick definition (DOCUMENTED):** The distinction between capital pledged (committed), capital actually called (contributed/paid-in), and capital actually deployed into deals (invested).

**Explainer (DOCUMENTED):**

- Definitions and how they diverge over a fund's life.
- Uninvested committed capital = dry powder.
- How fees draw on committed vs. invested capital at different stages.
- Why the gap matters for LP cash management.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G15` Capital call / Drawdown — “★ G15 Capital call”
- → `G17` Dry powder — “★ G17 Dry powder”
- → `G8` Management fee — “★ G8 Management fee”
- → `G4` J-curve — “★ G4 J-curve.”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.5` Capital Calls & Drawdowns (zone_order)

#### `private-equity.z1.7` — Dry Powder

- local ID `Z1.7` · tag `global` · home of `G17` Dry powder
- **Quick definition (DOCUMENTED):** Committed but not-yet-invested capital available to a fund — or, in aggregate, to the whole industry — waiting to be deployed.

**Explainer (DOCUMENTED):**

- Fund-level vs. industry-level dry powder.
- Drivers and the deployment-pressure dynamic (and its effect on entry prices).
- Reading dry powder by vintage year.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “Z3.2 (deal sourcing).”
- → `G16` Committed / Contributed / Invested capital — “★ G16 Committed capital”
- → `G15` Capital call / Drawdown — “★ G15 Capital call”
- → `G18` Vintage year — “★ G18 Vintage year”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.6` Committed, Contributed & Invested Capital (zone_order)

#### `private-equity.z1.8` — Vintage Year

- local ID `Z1.8` · tag `global` · home of `G18` Vintage year
- **Quick definition (DOCUMENTED):** The year a fund holds its first close and starts investing — used to benchmark it against all other funds raised the same year.

**Explainer (DOCUMENTED):**

- Definition and why benchmarking must be vintage-controlled.
- Macro/credit-cycle exposure baked into a vintage.
- Quartile-by-vintage performance comparison.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process — “Z5.4 (fundraising)”
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10 (performance)”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]
- → `G17` Dry powder — “★ G17 Dry powder.”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.7` Dry Powder (zone_order)

#### `private-equity.z1.9` — Blind Pool

- local ID `Z1.9` · tag `global` · home of `G19` Blind pool
- **Quick definition (DOCUMENTED):** A fund whose investors commit capital before knowing which specific companies it will buy, trusting the GP's stated mandate.

**Explainer (DOCUMENTED):**

- Definition; mandate breadth vs. GP discretion.
- Why LPs accept blind-pool risk (track record, trust).
- Implications for fundraising and manager selection.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process — “Z5.4”
- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “Z5.8.”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”
- → `G6` GP (General Partner) — “★ G6 GP”

**Referenced by (DERIVED):** 1 node(s) — `venture-capital.z1.5` The Venture Fund Structure (inherited from PE)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.8` Vintage Year (zone_order)

#### `private-equity.z1.10` — Fund Economics: "2 and 20"

- local ID `Z1.10` · tag `global` · home of `G9` "2 and 20"
- **Quick definition (DOCUMENTED):** The standard PE compensation model — roughly a 2% annual management fee plus 20% of profits (carried interest) to the GP, with 80% of profits to LPs.

**Explainer (DOCUMENTED):**

- The two components and the 80/20 profit split.
- How the structure is meant to align GP and LP incentives.
- Evolution and fee pressure since the 2008 crisis (offsets, discounted co-invest).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G8` Management fee — “★ G8 Management fee”
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G11` Distribution waterfall — “★ G11 Distribution waterfall” [INFERRED type: mechanism]
- → `G12` Hurdle rate / Preferred return — “★ G12 Hurdle rate.”

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.9` Blind Pool (zone_order)

#### `private-equity.z1.11` — Management Fees

- local ID `Z1.11` · tag `global` · home of `G8` Management fee
- **Quick definition (DOCUMENTED):** The annual fee (~1.3–2.5%) paid to the investment manager to cover the cost of running the fund.

**Explainer (DOCUMENTED):**

- Basis: committed capital during the investment period → invested capital after, often with a step-down.
- Fee drag over a fund's life; first-time vs. mega-fund differences.
- Paid quarterly/semi-annually in advance; drawn from commitments early, offset by exits later.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.12` Other Fees & Fee Offsets — “Z1.12 (other fees)”
- → `G9` "2 and 20" — “★ G9 "2 and 20"”
- → `G16` Committed / Contributed / Invested capital — “★ G16 Committed/invested capital.”

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.10` Fund Economics: "2 and 20" (zone_order)

#### `private-equity.z1.12` — Other Fees & Fee Offsets

- local ID `Z1.12` · tag `core`
- **Quick definition (DOCUMENTED):** Transaction, monitoring, director, and broken-deal fees a manager may charge — increasingly rebated to LPs through management-fee offsets.

**Explainer (DOCUMENTED):**

- The fee categories and where they're charged (often at the portfolio-company level).
- Management-fee offsets (historically 50–100%, trending to 100%) and what they do to economics.
- ILPA pressure and the shift of fee-based value from GP to the partnership.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.5` Fundraising Documentation — “Z5.5 (fundraising docs)”
- → `private-equity.z4.2` Corporate Governance in PE — “Z4.2 (governance).”
- → `G8` Management fee — “★ G8 Management fee”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”

**Referenced by (DERIVED):** 4 node(s) — `private-equity.z1.11` Management Fees; `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.11` Management Fees (zone_order)

#### `private-equity.z1.13` — Carried Interest

- local ID `Z1.13` · tag `global` · home of `G10` Carried interest ("carry")
- **Quick definition (DOCUMENTED):** The GP's ~20% share of a fund's net profits — the single biggest performance incentive for PE professionals.

**Explainer (DOCUMENTED):**

- Definition and being "in the carry."
- Tied to the waterfall, gated by the hurdle, trued-up by catch-up, protected by clawback.
- The tax debate (carry as capital gains vs. income).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G11` Distribution waterfall — “★ G11 Distribution waterfall” [INFERRED type: mechanism]
- → `G12` Hurdle rate / Preferred return — “★ G12 Hurdle rate”
- → `G13` Catch-up — “★ G13 Catch-up”
- → `G14` Clawback — “★ G14 Clawback”
- → `G9` "2 and 20" — “★ G9 "2 and 20".”

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.12` Other Fees & Fee Offsets (zone_order)

#### `private-equity.z1.14` — Distribution Waterfall

- local ID `Z1.14` · tag `global` · home of `G11` Distribution waterfall
- **Quick definition (DOCUMENTED):** The contractual order in which exit proceeds flow back: return LP capital → pay the preferred return → GP catch-up → split remaining profits 80/20.

**Explainer (DOCUMENTED):**

- The standard steps, common to every waterfall.
- European / "all-capital-first" (whole-fund) vs. American / "deal-by-deal" (with loss carry-forward and make-whole).
- Where it's defined (the LPA) — deep mechanics and worked math live in Z5.3.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.3` The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11 — “**Z5.3** (deep)”
- → `private-equity.z5.1` Fund Formation & Vehicles — “Z5.1.”
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G12` Hurdle rate / Preferred return — “★ G12 Hurdle”
- → `G13` Catch-up — “★ G13 Catch-up”
- → `G14` Clawback — “★ G14 Clawback”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.13` Carried Interest (zone_order)

#### `private-equity.z1.15` — Hurdle Rate / Preferred Return

- local ID `Z1.15` · tag `global` · home of `G12` Hurdle rate / Preferred return
- **Quick definition (DOCUMENTED):** The minimum annual return (typically 8%) LPs must receive before the GP earns any carry.

**Explainer (DOCUMENTED):**

- Definition and the 8% norm, negotiated during fundraising.
- Hard vs. soft hurdle and the effect on carry timing.
- Interaction with the catch-up.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G13` Catch-up — “★ G13 Catch-up”
- → `G11` Distribution waterfall — “★ G11 Distribution waterfall.” [INFERRED type: mechanism]

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.14` Distribution Waterfall (zone_order)

#### `private-equity.z1.16` — Catch-up Mechanism

- local ID `Z1.16` · tag `global` · home of `G13` Catch-up
- **Quick definition (DOCUMENTED):** The waterfall step that lets the GP collect profits until it holds its full ~20% share, once the hurdle has been cleared.

**Explainer (DOCUMENTED):**

- Definition; 100% catch-up vs. an 80/20 catch-up rate.
- How it interacts with the hurdle to make the GP "whole" on its carry.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G12` Hurdle rate / Preferred return — “★ G12 Hurdle rate”
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G11` Distribution waterfall — “★ G11 Distribution waterfall.” [INFERRED type: mechanism]

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.15` Hurdle Rate / Preferred Return (zone_order)

#### `private-equity.z1.17` — Clawback

- local ID `Z1.17` · tag `global` · home of `G14` Clawback
- **Quick definition (DOCUMENTED):** An LPA provision forcing the GP to return any carried interest it was overpaid across the fund's life.

**Explainer (DOCUMENTED):**

- When it's triggered (typically under deal-by-deal carry after later losses).
- Escrows/holdbacks and other LP protections.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G11` Distribution waterfall — “★ G11 Distribution waterfall” [INFERRED type: mechanism]
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA.”

**Referenced by (DERIVED):** 3 node(s) — `real-estate.z1.6` Fund & Deal Economics: The Promote, the Pref & Fees (inherited, RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.6` Fund Economics: Carry, Fees & GP Commitment (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.16` Catch-up Mechanism (zone_order)

#### `private-equity.z1.18` — The J-curve

- local ID `Z1.18` · tag `global` · home of `G4` J-curve
- **Quick definition (DOCUMENTED):** The curve of an LP's cumulative net cash flow — dipping negative early as fees and investments go out, then turning positive as exits return capital.

**Explainer (DOCUMENTED):**

- The shape and its drivers; why it rarely dips below ~80% of committed capital.
- Breakeven (crossing the x-axis) and the final point = net profit.
- Single-fund J-curve vs. an LP's blended portfolio J-curve.
- How secondaries shorten and flatten the curve.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing — “Z5.7”
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10.”
- → `G15` Capital call / Drawdown — “★ G15 Capital call”
- → `G8` Management fee — “★ G8 Management fee”
- → `G16` Committed / Contributed / Invested capital — “★ G16 Committed capital”
- → `G57` Secondaries — “★ G57 Secondaries”

**Referenced by (DERIVED):** 5 node(s) — `asset-management.z2.11` The Endowment Model; `private-credit.z1.16` The Private Credit J-curve (or the lack of one)  (deepens ★ G4); `real-estate.z1.8` Real Estate Returns: IRR, Equity Multiple & Cash-on-Cash (inherited + RE lens); `venture-capital.z1.5` The Venture Fund Structure (inherited from PE); `venture-capital.z1.7` The J-Curve in Venture (inherited)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.17` Clawback (zone_order)

#### `private-equity.z1.19` — PE Returns — IRR & MOIC (intro)

- local ID `Z1.19` · tag `core`
- **Quick definition (DOCUMENTED):** PE measures success two ways at once: a time-weighted rate (IRR) and an absolute multiple of money (MOIC), always assessed net of fees.

**Explainer (DOCUMENTED):**

- Gross vs. net returns and why net is what LPs live on.
- IRR in one line; MOIC in one line; why you need both (IRR ignores scale, MOIC ignores time).
- Pointer to the deep performance node.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “**Z5.10** (deep performance)”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]
- → `G2` MOIC / Multiple of Money — “★ G2 MOIC”
- → `G4` J-curve — “★ G4 J-curve.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.18` The J-curve (zone_order)

#### `private-equity.z1.20` — The GP–LP Relationship (foundations)

- local ID `Z1.20` · tag `core`
- **Quick definition (DOCUMENTED):** The fiduciary, economic, and reporting bond between fund managers and their investors that underpins all of PE.

**Explainer (DOCUMENTED):**

- Fiduciary duty and the alignment toolkit (carry, GP commitment, hurdle, clawback).
- Information, transparency, and reporting expectations.
- Trust, track record, and conflicts of interest.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.2` Corporate Governance in PE — “Z4.2 (governance).”
- → `G6` GP (General Partner) — “★ G6 GP”
- → `G7` LP (Limited Partner) — “★ G7 LP”
- → `G48` Alignment of interest — “★ G48 Alignment”

**Referenced by (DERIVED):** 4 node(s) — `asset-management.z1.7` Fiduciary Duty & the Prudent Investor; `investment-banking.z5.3` The Client Relationship as the Asset; `private-credit.z1.18` The GP–LP Relationship in Private Credit  (deepens ★ G6/★ G7); `wealth-management.z1.9` Fiduciary vs. Suitability

**Real-world layer (DOCUMENTED):** PE in Action Case #1 (Beroni Group: Managing GP–LP Relationships).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.19` PE Returns — IRR & MOIC (intro) (zone_order)

### Zone 2 — Types of Private Equity

#### `private-equity.z2.1` — The PE Strategy Spectrum

- local ID `Z2.1` · tag `core`
- **Quick definition (DOCUMENTED):** A map of PE strategies by company maturity, control, and leverage — from minority early-stage VC to majority mature-company buyouts to special situations.

**Explainer (DOCUMENTED):**

- The axes: company stage · risk/return profile · minority vs. control · use of leverage.
- How required skillsets differ across the spectrum (financial vs. operational vs. process).
- Capital deployed by strategy (buyouts historically dominate; VC/growth rising).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6 (valuation differs by strategy)”
- → `private-equity.z1.1` What Is Private Equity? — “Z1.1. ## Branch 2A — Venture Capital”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z1.1` What Is Private Equity?

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z1.20` The GP–LP Relationship (foundations) (zone_order); `private-equity.z1.1` What Is Private Equity? (connects_to_hint)

#### `private-equity.z2.2` — Venture Capital Defined

- local ID `Z2.2` · tag `branch`
- **Quick definition (DOCUMENTED):** Minority investment in pre-profit, often pre-revenue start-ups, betting on outsized growth from innovation.

**Explainer (DOCUMENTED):**

- Defining characteristics: minority but highly active; vertical/stage specialization.
- The power-law return model and high deal-level target IRRs (40–80%).
- Why VCs diversify across many companies and fund in stages.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.3` Start-up Development Stages — “Z2.3”
- → `private-equity.z2.5` The VC Investment Process — “Z2.5”
- → `private-equity.z2.15` VC Economics & the Power Law — “Z2.15.”
- → `G46` Term sheet — “★ G46 Term sheet”
- → `G38` Liquidation preference — “★ G38 Liquidation preference”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]
- → `G2` MOIC / Multiple of Money — “★ G2 MOIC”

**Referenced by (DERIVED):** 4 node(s) — `private-credit.z2.11` Venture Debt; `private-equity.z2.4` The VC Investor Ecosystem; `private-equity.z2.15` VC Economics & the Power Law; `private-equity.z2.16` Growth Equity Defined

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.1` The PE Strategy Spectrum (zone_order)

#### `private-equity.z2.3` — Start-up Development Stages

- local ID `Z2.3` · tag `core`
- **Quick definition (DOCUMENTED):** The path a start-up travels — proof-of-concept → commercialization → scaling up — with different capital needs at each step.

**Explainer (DOCUMENTED):**

- The three stages and the milestones that gate each.
- Burn rate and runway; why most start-ups never reach scale.
- Who funds each stage (seed → early → mid/late VC → growth).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.4` The VC Investor Ecosystem — “Z2.4”
- → `private-equity.z2.6` Funding in Rounds & Staged Financing — “Z2.6”
- → `private-equity.z2.16` Growth Equity Defined — “Z2.16 (growth equity picks up at scaling)”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z2.2` Venture Capital Defined; `private-equity.z2.4` The VC Investor Ecosystem

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.2` Venture Capital Defined (zone_order)

#### `private-equity.z2.4` — The VC Investor Ecosystem

- local ID `Z2.4` · tag `core`
- **Quick definition (DOCUMENTED):** The range of early-stage backers — angels, incubators, accelerators, seed/early/late VC funds, and corporate VC.

**Explainer (DOCUMENTED):**

- Business angels; incubators vs. accelerators (the real differences).
- Seed vs. early vs. late-stage VC funds and their specialization.
- Corporate VC (CVC) motives (strategic access over pure return).
- Crowdfunding and the "lean start-up" alternative path.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.2` Venture Capital Defined — “Z2.2”
- → `private-equity.z2.3` Start-up Development Stages — “Z2.3”
- → `private-equity.z2.5` The VC Investment Process — “Z2.5 (syndication).”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z2.3` Start-up Development Stages

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.3` Start-up Development Stages (zone_order); `private-equity.z2.2` Venture Capital Defined (connects_to_hint)

#### `private-equity.z2.5` — The VC Investment Process

- local ID `Z2.5` · tag `process`
- **Quick definition (DOCUMENTED):** How VCs source, value, structure, and support deals — a process distinct from buyouts at every step.

**Explainer (DOCUMENTED):**

- Reputation-driven deal sourcing (demo days, networks, inbound).
- Subjective valuation (revenue/KPI multiples, team, addressable market).
- Staged funding as buying options; momentum signaling.
- Hands-on mentorship and syndicated/"club" deals with a lead investor.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.9` Valuing Early-stage vs Mature Companies — “Z3.9 (early-stage valuation).”
- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money”
- → `G42` Dilution — “★ G42 Dilution”
- → `G40` Cap table — “★ G40 Cap table”
- → `G46` Term sheet — “★ G46 Term sheet”
- → `G47` Active ownership — “G47 Active ownership (Z4)”

**Referenced by (DERIVED):** 4 node(s) — `private-equity.z2.2` Venture Capital Defined; `private-equity.z2.4` The VC Investor Ecosystem; `private-equity.z2.12` Pre-money / Post-money Valuation; `private-equity.z3.9` Valuing Early-stage vs Mature Companies

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.4` The VC Investor Ecosystem (zone_order)

#### `private-equity.z2.6` — Funding in Rounds & Staged Financing

- local ID `Z2.6` · tag `core`
- **Quick definition (DOCUMENTED):** VC capital deployed in discrete rounds tied to milestones, each a fresh decision to double down or walk away.

**Explainer (DOCUMENTED):**

- Round mechanics and milestone gating; progressively larger preferred rounds.
- "Buying an option" and momentum as proof of value.
- Up rounds vs. down rounds and their knock-on effects.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money”
- → `G42` Dilution — “★ G42 Dilution”
- → `G39` Anti-dilution — “★ G39 Anti-dilution”
- → `G40` Cap table — “★ G40 Cap table.”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z2.3` Start-up Development Stages

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.5` The VC Investment Process (zone_order)

#### `private-equity.z2.7` — VC Term Sheet — Economic Terms ★ GLOBAL (part of G46)

- local ID `Z2.7` · tag `core` · also hosts `G37`, `G46`
- **Quick definition (DOCUMENTED):** The part of a VC term sheet that sets price, amount, and the economic rights of the newly created preferred share class.

**Explainer (DOCUMENTED):**

- Share price and pre-money valuation; amount, shares, price per share; series naming.
- Liquidation preference (incl. participating vs. non-participating, and multiples).
- ESOP: pool size (~20%), vesting, strike price, dilution impact.
- Anti-dilution (full-ratchet vs. weighted-average) and conversion rights.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.14` ESOP & Employee Equity — “Z2.14 ESOP”
- → `G46` Term sheet — “★ G46 Term sheet”
- → `G38` Liquidation preference — “★ G38 Liquidation preference”
- → `G39` Anti-dilution — “★ G39 Anti-dilution”
- → `G37` Preferred equity — “★ G37 Preferred equity”
- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.6` Funding in Rounds & Staged Financing (zone_order)

#### `private-equity.z2.8` — VC Term Sheet — Control Terms ★ GLOBAL (part of G46)

- local ID `Z2.8` · tag `core` · also hosts `G43`
- **Quick definition (DOCUMENTED):** The governance rights VCs secure despite holding a minority stake.

**Explainer (DOCUMENTED):**

- Board representation and observer rights; founder board planning.
- Protective/veto provisions on key corporate actions.
- Drag-along/tag-along; transfer rights, pre-emption, ROFR; information rights.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G46` Term sheet — “★ G46 Term sheet”
- → `G43` Drag-along / Tag-along — “★ G43 Drag/tag”
- → `G44` Minority shareholder rights — “★ G44 Minority rights”
- → `G51` Corporate governance — “G51 Governance (Z4).”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z2.19` Minority Shareholder Rights; `private-equity.z4.2` Corporate Governance in PE

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.7` VC Term Sheet — Economic Terms ★ GLOBAL (part of G46) (zone_order)

#### `private-equity.z2.9` — Liquidation Preference

- local ID `Z2.9` · tag `global` · home of `G38` Liquidation preference
- **Quick definition (DOCUMENTED):** Preferred shareholders' right to get their money back — sometimes a multiple of it — before common shareholders in an exit or liquidation.

**Explainer (DOCUMENTED):**

- Definition; 1× vs. multiple; participating vs. non-participating.
- Stacking/seniority across successive rounds.
- The effect on founder and common-shareholder payouts at exit.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G37` Preferred equity — “★ G37 Preferred equity”
- → `G40` Cap table — “★ G40 Cap table”
- → `G52` Exit — “G52 Exit”
- → `G46` Term sheet — “★ G46 Term sheet”
- → `G11` Distribution waterfall — “(analogy) ★ G11 Waterfall.” [INFERRED type: mechanism]

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.8` VC Term Sheet — Control Terms ★ GLOBAL (part of G46) (zone_order)

#### `private-equity.z2.10` — Anti-dilution Provisions

- local ID `Z2.10` · tag `global` · home of `G39` Anti-dilution
- **Quick definition (DOCUMENTED):** Protections that adjust earlier investors' conversion price downward if a later round is raised at a lower valuation (a down round).

**Explainer (DOCUMENTED):**

- Full-ratchet vs. broad/narrow weighted-average mechanics.
- Why founders resist and how to negotiate severity.
- Interaction with the cap table and ESOP.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G42` Dilution — “★ G42 Dilution”
- → `G40` Cap table — “★ G40 Cap table”
- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money”
- → `G46` Term sheet — “★ G46 Term sheet”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.9` Liquidation Preference (zone_order)

#### `private-equity.z2.11` — Capitalization Table (Cap Table)

- local ID `Z2.11` · tag `global` · home of `G40` Cap table
- **Quick definition (DOCUMENTED):** The ledger of who owns what — shares, options, and ownership percentages — across all stakeholders.

**Explainer (DOCUMENTED):**

- Common vs. preferred vs. options/ESOP; fully-diluted ownership.
- How each round changes it; the option-pool shuffle.
- The exit waterfall as read off the cap table.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.14` ESOP & Employee Equity — “Z2.14 ESOP”
- → `private-equity.z2.15` VC Economics & the Power Law — “Z2.15.”
- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money”
- → `G42` Dilution — “★ G42 Dilution”
- → `G38` Liquidation preference — “★ G38 Liquidation preference”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.10` Anti-dilution Provisions (zone_order)

#### `private-equity.z2.12` — Pre-money / Post-money Valuation

- local ID `Z2.12` · tag `global` · home of `G41` Pre-money / Post-money
- **Quick definition (DOCUMENTED):** A company's value before (pre) and after (post) new investment; post-money = pre-money + new money.

**Explainer (DOCUMENTED):**

- Definitions and how they set ownership percentages.
- Round dynamics and the option-pool-before-vs-after wrinkle.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.9` Valuing Early-stage vs Mature Companies — “Z3.9 (valuing early-stage)”
- → `private-equity.z2.5` The VC Investment Process — “Z2.5.”
- → `G40` Cap table — “★ G40 Cap table”
- → `G42` Dilution — “★ G42 Dilution”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.11` Capitalization Table (Cap Table) (zone_order); `private-equity.z2.5` The VC Investment Process (connects_to_hint)

#### `private-equity.z2.13` — Dilution

- local ID `Z2.13` · tag `global` · home of `G42` Dilution
- **Quick definition (DOCUMENTED):** The reduction in existing owners' percentage stake when new shares are issued.

**Explainer (DOCUMENTED):**

- Mechanics; per-round dilution as valuations rise.
- Anti-dilution protection; ESOP-driven dilution; cumulative founder dilution.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.14` ESOP & Employee Equity — “Z2.14.”
- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money”
- → `G39` Anti-dilution — “★ G39 Anti-dilution”
- → `G40` Cap table — “★ G40 Cap table”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.12` Pre-money / Post-money Valuation (zone_order)

#### `private-equity.z2.14` — ESOP & Employee Equity

- local ID `Z2.14` · tag `core`
- **Quick definition (DOCUMENTED):** A reserved pool of shares/options used to attract and retain start-up talent.

**Explainer (DOCUMENTED):**

- Pool sizing (~20%), vesting schedules, strike price.
- Dilution impact and option-pool timing in negotiations.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.5` Management Compensation & Sweet Equity — “Z4.5 (management comp — the buyout analogue).”
- → `G42` Dilution — “★ G42 Dilution”
- → `G40` Cap table — “★ G40 Cap table”
- → `G46` Term sheet — “★ G46 Term sheet”

**Referenced by (DERIVED):** 4 node(s) — `private-equity.z2.7` VC Term Sheet — Economic Terms ★ GLOBAL (part of G46); `private-equity.z2.11` Capitalization Table (Cap Table); `private-equity.z2.13` Dilution; `private-equity.z4.5` Management Compensation & Sweet Equity

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.13` Dilution (zone_order)

#### `private-equity.z2.15` — VC Economics & the Power Law

- local ID `Z2.15` · tag `core`
- **Quick definition (DOCUMENTED):** The return math of venture — a few "home runs" returning 10–100× must carry a portfolio in which most investments fail.

**Explainer (DOCUMENTED):**

- The "two-thirds lose money" reality and home-run dependence.
- Fund-level vs. deal-level target returns; portfolio sizing as risk management.
- The Kauffman Foundation critique of venture's contribution to LP portfolios.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.2` Venture Capital Defined — “Z2.2”
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10 (fund returns). ## Branch 2B — Growth Equity”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]
- → `G2` MOIC / Multiple of Money — “★ G2 MOIC”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z2.2` Venture Capital Defined; `private-equity.z2.11` Capitalization Table (Cap Table)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.14` ESOP & Employee Equity (zone_order); `private-equity.z2.2` Venture Capital Defined (connects_to_hint)

#### `private-equity.z2.16` — Growth Equity Defined

- local ID `Z2.16` · tag `branch`
- **Quick definition (DOCUMENTED):** Minority investment in established, fast-growing, often profitable companies that need capital to scale — without taking control.

**Explainer (DOCUMENTED):**

- Defining characteristics; the space between VC and buyout.
- Primary (into the company) vs. secondary (to founders) capital.
- Minority but influential; emerging-markets relevance.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.2` Venture Capital Defined — “Z2.2”
- → `private-equity.z2.20` Buyouts Defined — “Z2.20”
- → `G44` Minority shareholder rights — “★ G44 Minority rights”
- → `G49` Operational value creation — “G49 Operational value creation (Z4).”

**Referenced by (DERIVED):** 3 node(s) — `hedge-funds.z2.7` Activist Investing; `private-equity.z2.3` Start-up Development Stages; `private-equity.z2.17` Growth Equity Targets

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.15` VC Economics & the Power Law (zone_order); `private-equity.z2.2` Venture Capital Defined (connects_to_hint)

#### `private-equity.z2.17` — Growth Equity Targets

- local ID `Z2.17` · tag `core`
- **Quick definition (DOCUMENTED):** The profile of companies growth funds back — proven model, strong growth, capital-constrained, often founder-led.

**Explainer (DOCUMENTED):**

- Target characteristics and founder/owner motivations.
- Primary capital for expansion vs. founder partial liquidity.
- Why emerging markets are a natural hunting ground.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.16` Growth Equity Defined — “Z2.16”
- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “Z3.2 (sourcing)”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.16` Growth Equity Defined (zone_order)

#### `private-equity.z2.18` — The Growth Equity Investment Process

- local ID `Z2.18` · tag `process`
- **Quick definition (DOCUMENTED):** How growth investors win, structure, and add value in minority deals where they can't dictate terms.

**Explainer (DOCUMENTED):**

- Sourcing proprietary deals; valuation on revenue/EBITDA multiples.
- Structuring minority protections; partnering with founders.
- Operational support without control.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G44` Minority shareholder rights — “★ G44 Minority rights”
- → `G27` Valuation multiples — “★ G27 Valuation multiples”
- → `G46` Term sheet — “★ G46 Term sheet”
- → `G49` Operational value creation — “G49 Operational value creation.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.17` Growth Equity Targets (zone_order)

#### `private-equity.z2.19` — Minority Shareholder Rights

- local ID `Z2.19` · tag `global` · home of `G44` Minority shareholder rights
- **Quick definition (DOCUMENTED):** The contractual protections a non-controlling investor negotiates to safeguard its stake and influence key decisions.

**Explainer (DOCUMENTED):**

- Board seats; veto/protective provisions; information rights.
- Anti-dilution; tag-along; exit rights and redemption.
- How these differ from a control investor's levers.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.8` VC Term Sheet — Control Terms ★ GLOBAL (part of G46) — “Z2.8 (VC control terms)”
- → `G43` Drag-along / Tag-along — “★ G43 Drag/tag”
- → `G51` Corporate governance — “G51 Governance (Z4)”
- → `G46` Term sheet — “★ G46 Term sheet”
- → `G52` Exit — “G52 Exit. ## Branch 2C — Buyouts”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.18` The Growth Equity Investment Process (zone_order); `private-equity.z2.8` VC Term Sheet — Control Terms ★ GLOBAL (part of G46) (connects_to_hint)

#### `private-equity.z2.20` — Buyouts Defined

- local ID `Z2.20` · tag `branch`
- **Quick definition (DOCUMENTED):** Acquisition of a controlling (usually majority) stake in a mature company, often using significant debt — a leveraged buyout (LBO).

**Explainer (DOCUMENTED):**

- Defining characteristics; control vs. minority; mature, cash-generative targets.
- The LBO concept in one breath.
- The skillset: financial + process + operational value creation.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “Z2.21”
- → `private-equity.z2.25` Types of Buyout Transactions — “Z2.25 (types)”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G49` Operational value creation — “G49 Value creation (Z4)”
- → `G32` Sources & uses — “★ G32 Sources & uses.”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z2.16` Growth Equity Defined

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.19` Minority Shareholder Rights (zone_order)

#### `private-equity.z2.21` — Leveraged Buyout (LBO) Mechanics

- local ID `Z2.21` · tag `core` · also hosts `G29`
- **Quick definition (DOCUMENTED):** Buying a company with a mix of equity and borrowed money, using the target's own cash flows to service and repay the debt.

**Explainer (DOCUMENTED):**

- Why leverage amplifies equity returns (and risk).
- Sources & uses; debt capacity and cash-flow coverage; the equity cheque.
- Deleveraging over the hold; the three return drivers (deleveraging, EBITDA growth, multiple expansion).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack — “Z3.14 (debt instruments)”
- → `private-equity.z2.23` Buyout Value Drivers & Returns — “Z2.23”
- → `private-equity.z3.11` LBO Analysis / Ability-to-Pay — “Z3.11 (LBO analysis).”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G32` Sources & uses — “★ G32 Sources & uses”
- → `G30` Net debt — “★ G30 Net debt”
- → `G24` EBITDA — “★ G24 EBITDA”

**Referenced by (DERIVED):** 9 node(s) — `investment-banking.z1.5` The Client: Who Hires a Bank, and Why; `investment-banking.z1.12` How IB Connects to PE and Private Credit; `investment-banking.z2.11` Leveraged Finance Defined; `macro-economics.z1.6` The Business Cycle; `private-credit.z1.1` What Is Private Credit?; `private-credit.z2.2` Direct Lending; `private-equity.z2.20` Buyouts Defined; `private-equity.z2.22` Sources & Uses of Funds; `private-equity.z3.11` LBO Analysis / Ability-to-Pay

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.20` Buyouts Defined (zone_order)

#### `private-equity.z2.22` — Sources & Uses of Funds

- local ID `Z2.22` · tag `global` · home of `G32` Sources & uses
- **Quick definition (DOCUMENTED):** The deal-funding table showing where the acquisition money comes from (debt tranches + sponsor equity + management equity) and what it pays for (price, fees, refinancing).

**Explainer (DOCUMENTED):**

- Structure of the table and how it must balance.
- The funding mix and where each layer sits in risk terms.
- Uses: equity purchase, existing-debt repayment, transaction fees, minimum cash.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “Z2.21”
- → `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack — “Z3.14 (debt stack)”
- → `private-equity.z3.15` Investment Structures & SPVs — “Z3.15 (SPV structure).” [INFERRED type: mechanism]
- → `G45` Sweet equity / Management equity — “★ G45 Sweet equity”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics (zone_order)

#### `private-equity.z2.23` — Buyout Value Drivers & Returns

- local ID `Z2.23` · tag `core`
- **Quick definition (DOCUMENTED):** The three engines of LBO returns — paying down debt, growing EBITDA, and exiting at a higher multiple.

**Explainer (DOCUMENTED):**

- Deleveraging; operational/EBITDA growth; multiple expansion.
- How leverage magnifies the equity return on each.
- The value-attribution bridge (which engine did the work).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.8` Measuring Operational Value Creation — “Z4.8 (measuring it)”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G24` EBITDA — “★ G24 EBITDA”
- → `G27` Valuation multiples — “★ G27 Valuation multiples”
- → `G49` Operational value creation — “G49 Value creation (Z4)”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR/★ G2 MOIC.” [INFERRED type: mathematical]
- → `G2` MOIC / Multiple of Money — “★ G1 IRR/★ G2 MOIC.” [INFERRED type: mathematical]

**Referenced by (DERIVED):** 5 node(s) — `investment-banking.z2.5` Synergies, Premiums & Value Creation in M&A; `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z3.8` Valuation Multiples; `private-equity.z4.6` Operational Value Creation; `private-equity.z4.8` Measuring Operational Value Creation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.22` Sources & Uses of Funds (zone_order)

#### `private-equity.z2.24` — Management Teams in a Buyout

- local ID `Z2.24` · tag `core`
- **Quick definition (DOCUMENTED):** How buyout funds assess, retain, incentivize, and align the executives who'll run the company after the deal.

**Explainer (DOCUMENTED):**

- Assessing management; rollover vs. replacement.
- Introducing sweet equity and management co-investment (full detail in Z4.5).
- Why alignment with management is the founding PE principle.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.5` Management Compensation & Sweet Equity — “Z4.5 (management comp)”
- → `G45` Sweet equity / Management equity — “★ G45 Sweet equity”
- → `G51` Corporate governance — “G51 Governance (Z4)”
- → `G48` Alignment of interest — “G48 Alignment.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.23` Buyout Value Drivers & Returns (zone_order)

#### `private-equity.z2.25` — Types of Buyout Transactions

- local ID `Z2.25` · tag `core`
- **Quick definition (DOCUMENTED):** The deal situations buyouts arise from — public-to-private, carve-outs, privatizations, family successions, secondary buyouts, and management buyouts/buy-ins.

**Explainer (DOCUMENTED):**

- Public-to-private (P2P); corporate carve-out/divestiture; privatization (state asset).
- Family-business succession; secondary buyout.
- MBO vs. MBI vs. BIMBO — who's driving the deal.
- The distinct PE value-add angle for each.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “Z3.2 (sourcing)”
- → `private-equity.z3.12` Deal Pricing Dynamics — “Z3.12 (P2P pricing)”
- → `G55` Secondary buyout (SBO) — “★ G55 Secondary buyout (Z4 exit)”
- → `G49` Operational value creation — “G49 Value creation (Z4). ## Branch 2D — Alternative Strategies”

**Referenced by (DERIVED):** 5 node(s) — `private-equity.z2.20` Buyouts Defined; `private-equity.z3.2` Deal Sourcing & Generating Deal Flow; `private-equity.z3.12` Deal Pricing Dynamics; `private-equity.z4.14` IPO as an Exit; `private-equity.z4.16` Secondary Buyout (SBO)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.24` Management Teams in a Buyout (zone_order)

#### `private-equity.z2.26` — Distressed Private Equity

- local ID `Z2.26` · tag `branch`
- **Quick definition (DOCUMENTED):** Investing in troubled companies — either to turn around operations or to gain control through their distressed debt ("loan-to-own").

**Explainer (DOCUMENTED):**

- Turnaround investing (operational fix) vs. distressed-debt-to-control.
- The typical turnaround process.
- Why Europe differs from the US; the specialist skillset.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.18` Buyout Debt Documentation & Covenants — “Z3.18 (debt docs/covenants)”
- → `G34` Covenant — “★ G34 Covenant”
- → `G33` Debt stack / Funding instruments — “★ G33 Debt stack”
- → `G49` Operational value creation — “G49 Value creation (Z4)”

**Referenced by (DERIVED):** 6 node(s) — `hedge-funds.z2.8` Credit-Focused & Distressed Hedge Funds; `private-credit.z2.6` Distressed Debt & Special Situations; `private-credit.z2.7` Loan-to-Own / Distressed-for-Control; `private-credit.z4.5` Workouts & Out-of-Court Restructuring; `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack; `private-equity.z3.18` Buyout Debt Documentation & Covenants

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — restructuring depth

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.25` Types of Buyout Transactions (zone_order)

#### `private-equity.z2.27` — Real Assets PE

- local ID `Z2.27` · tag `branch`
- **Quick definition (DOCUMENTED):** Applying the PE operating model to real estate, infrastructure, and natural resources rather than to operating companies.

**Explainer (DOCUMENTED):**

- Real estate PE; infrastructure (long-life, yield-oriented); natural resources.
- Project-stage risk: greenfield → brownfield → operating.
- How the fund model and return profile adapt to each vertical.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players — “Z1.3 (fund structure)” [INFERRED type: mechanism]
- → `private-equity.z5.1` Fund Formation & Vehicles — “Z5.1 (fund formation)”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z2.12` Real Estate Debt / CRE Lending; `private-credit.z2.13` Infrastructure Debt; `sector-energy.z2.1` Upstream: The Treasure Hunt on a Treadmill

**Real-world layer (DOCUMENTED):** PE in Action Case #3 (Pro-invest: launching a PE real-estate fund).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — real-estate & infrastructure texts

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.26` Distressed Private Equity (zone_order); `private-equity.z1.3` Fund Structure & Key Players (connects_to_hint)

### Zone 3 — Doing Deals

#### `private-equity.z3.1` — The PE Deal Funnel & Value Chain

- local ID `Z3.1` · tag `core`
- **Quick definition (DOCUMENTED):** The funnel narrowing many sourced opportunities down to the few deals actually closed — and the end-to-end value chain of a PE transaction.

**Explainer (DOCUMENTED):**

- Funnel ratios: sourced → screened → diligenced → IC-approved → closed.
- The PE value chain overview as the spine of this zone.
- Conversion economics and why sourcing volume matters.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “Z3.2”
- → `G28` Due diligence — “★ G28 Due diligence”
- → `G17` Dry powder — “★ G17 Dry powder.”

**Referenced by (DERIVED):** 5 node(s) — `investment-banking.z2.3` Buy-Side vs. Sell-Side M&A Mandates; `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach; `private-credit.z3.1` The Credit Origination Funnel & Value Chain; `private-equity.z3.2` Deal Sourcing & Generating Deal Flow; `real-estate.z3.1` The Acquisition Process Overview

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z2.27` Real Assets PE (zone_order)

#### `private-equity.z3.2` — Deal Sourcing & Generating Deal Flow

- local ID `Z3.2` · tag `process`
- **Quick definition (DOCUMENTED):** How PE firms originate opportunities — from proprietary networks to intermediated, competitive auctions.

**Explainer (DOCUMENTED):**

- Deal sources: proprietary/relationship, intermediated, and auctioned.
- Networks and reputation as the real edge; sourcing in emerging markets.
- Proprietary vs. auctioned trade-offs.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.1` The PE Deal Funnel & Value Chain — “Z3.1”
- → `private-equity.z3.3` The Auction Process — “Z3.3 (auctions)”
- → `private-equity.z2.25` Types of Buyout Transactions — “Z2.25 (buyout types as sources)”
- → `G28` Due diligence — “★ G28 Due diligence”
- → `G17` Dry powder — “★ G17 Dry powder.”

**Referenced by (DERIVED):** 7 node(s) — `private-credit.z3.2` Deal Sourcing & Origination Channels; `private-equity.z1.7` Dry Powder; `private-equity.z2.17` Growth Equity Targets; `private-equity.z2.25` Types of Buyout Transactions; `private-equity.z3.1` The PE Deal Funnel & Value Chain; `private-equity.z3.3` The Auction Process; `private-equity.z4.16` Secondary Buyout (SBO)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.1` The PE Deal Funnel & Value Chain (zone_order); `private-equity.z2.25` Types of Buyout Transactions (connects_to_hint)

#### `private-equity.z3.3` — The Auction Process

- local ID `Z3.3` · tag `process`
- **Quick definition (DOCUMENTED):** A structured, competitive sale (often bank-run) in which multiple bidders compete for a target, typically across two stages.

**Explainer (DOCUMENTED):**

- One- vs. two-stage auctions; indicative (NBO) vs. binding bids.
- The data room and SPA mark-up dynamics.
- Strategic vs. financial buyers; competitive tension and the winner's curse.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “Z3.2”
- → `private-equity.z3.12` Deal Pricing Dynamics — “Z3.12 (pricing)”
- → `private-equity.z4.15` Trade Sale — “Z4.15 (trade sale — the other side).”
- → `G36` SPA (Sale & Purchase Agreement) — “★ G36 SPA”
- → `G28` Due diligence — “★ G28 Due diligence”

**Referenced by (DERIVED):** 3 node(s) — `private-equity.z3.2` Deal Sourcing & Generating Deal Flow; `private-equity.z3.12` Deal Pricing Dynamics; `private-equity.z4.15` Trade Sale

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.2` Deal Sourcing & Generating Deal Flow (zone_order)

#### `private-equity.z3.4` — Due Diligence

- local ID `Z3.4` · tag `global` · home of `G28` Due diligence
- **Quick definition (DOCUMENTED):** The systematic investigation of a target's business, finances, legal standing, and risks before committing capital.

**Explainer (DOCUMENTED):**

- Purpose and the DD process; reliance and the role of advisors.
- The "areas" (see Z3.5); red flags and deal-breakers.
- Quality of earnings and how DD feeds the model and the SPA warranties.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.5` Due Diligence Areas — “Z3.5”
- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6 (valuation)”
- → `private-equity.z4.10` Responsible Investment & ESG — “Z4.10 (ESG DD).”
- → `G24` EBITDA — “★ G24 EBITDA (adjustments)”
- → `G36` SPA (Sale & Purchase Agreement) — “★ G36 SPA (warranties)”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z3.11` Due Diligence & the Data Room; `private-credit.z3.3` Credit Due Diligence & Underwriting  (deepens ★ G28)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.3` The Auction Process (zone_order)

#### `private-equity.z3.5` — Due Diligence Areas

- local ID `Z3.5` · tag `core`
- **Quick definition (DOCUMENTED):** The specific domains a DD effort covers — commercial, financial, legal, tax, operational, and beyond.

**Explainer (DOCUMENTED):**

- Commercial/market DD; financial DD and quality of earnings.
- Legal and tax DD; operational and management DD.
- Environmental/ESG, IT, and insurance DD.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6”
- → `private-equity.z4.10` Responsible Investment & ESG — “Z4.10 (ESG).”
- → `G28` Due diligence — “★ G28 Due diligence”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z3.4` Due Diligence

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.4` Due Diligence (zone_order)

#### `private-equity.z3.6` — The Valuation Toolkit

- local ID `Z3.6` · tag `core`
- **Quick definition (DOCUMENTED):** The core methods PE uses to value targets — DCF, comparable companies, precedent transactions, and LBO/ability-to-pay analysis.

**Explainer (DOCUMENTED):**

- Intrinsic (DCF) vs. relative (comps, precedents) vs. LBO analysis.
- The "football field" of overlapping value ranges.
- When each method applies and its limits.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.7` Enterprise Value vs Equity Value — “Z3.7”
- → `private-equity.z3.8` Valuation Multiples — “Z3.8”
- → `private-equity.z3.9` Valuing Early-stage vs Mature Companies — “Z3.9”
- → `private-equity.z3.10` DCF & Cost of Capital — “Z3.10”
- → `private-equity.z3.11` LBO Analysis / Ability-to-Pay — “Z3.11”
- → `G25` Enterprise Value (EV) — “★ G25 EV”
- → `G26` Equity Value — “★ G26 Equity value”
- → `G27` Valuation multiples — “★ G27 Multiples.”

**Referenced by (DERIVED):** 10 node(s) — `investment-banking.z3.2` The Three Methodologies (overview); `investment-banking.z3.3` Comparable Companies Analysis; `private-equity.z2.1` The PE Strategy Spectrum; `private-equity.z3.4` Due Diligence; `private-equity.z3.5` Due Diligence Areas; `private-equity.z3.7` Enterprise Value vs Equity Value; `private-equity.z3.8` Valuation Multiples; `private-equity.z3.9` Valuing Early-stage vs Mature Companies; `private-equity.z3.10` DCF & Cost of Capital; `private-equity.z3.11` LBO Analysis / Ability-to-Pay

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.5` Due Diligence Areas (zone_order)

#### `private-equity.z3.7` — Enterprise Value vs Equity Value

- local ID `Z3.7` · tag `global` · home of `G25` Enterprise Value (EV) · also hosts `G26`, `G30`
- **Quick definition (DOCUMENTED):** Enterprise value is the value of the whole business; equity value is what's left for shareholders after subtracting net debt.

**Explainer (DOCUMENTED):**

- EV = equity value + net debt (+ minorities − associates, etc.); the EV→equity bridge.
- Why valuation multiples are usually built on EV.
- The classic mistakes (mixing EV and equity metrics).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6”
- → `private-equity.z3.13` Pricing Adjustments & Closing Mechanisms — “Z3.13 (pricing adjustments)”
- → `G30` Net debt — “★ G30 Net debt”
- → `G27` Valuation multiples — “★ G27 Multiples”
- → `G32` Sources & uses — “★ G32 Sources & uses.”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z3.6` The Valuation Toolkit; `private-equity.z3.13` Pricing Adjustments & Closing Mechanisms

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.6` The Valuation Toolkit (zone_order)

#### `private-equity.z3.8` — Valuation Multiples

- local ID `Z3.8` · tag `global` · home of `G27` Valuation multiples · also hosts `G24`
- **Quick definition (DOCUMENTED):** Shorthand valuation ratios (e.g., EV/EBITDA) that price a company relative to peers or precedent deals.

**Explainer (DOCUMENTED):**

- EV/EBITDA, EV/EBIT, EV/Sales, P/E; revenue/KPI multiples for early-stage.
- Choosing and normalizing the multiple; what drives it (growth, margins, sector, cycle).
- Reading historical multiple ranges.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6”
- → `private-equity.z2.23` Buyout Value Drivers & Returns — “Z2.23 (multiple expansion)”
- → `private-equity.z4.8` Measuring Operational Value Creation — “Z4.8.”
- → `G24` EBITDA — “★ G24 EBITDA”
- → `G25` Enterprise Value (EV) — “★ G25 EV”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z3.6` The Valuation Toolkit; `private-equity.z4.8` Measuring Operational Value Creation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.7` Enterprise Value vs Equity Value (zone_order); `private-equity.z2.23` Buyout Value Drivers & Returns (connects_to_hint); `private-equity.z3.6` The Valuation Toolkit (connects_to_hint)

#### `private-equity.z3.9` — Valuing Early-stage vs Mature Companies

- local ID `Z3.9` · tag `core`
- **Quick definition (DOCUMENTED):** Early-stage firms are valued on potential (revenue/KPI multiples and the VC method); mature firms on cash flows and earnings multiples.

**Explainer (DOCUMENTED):**

- The VC method: target return → implied post-money.
- Growth/buyout valuation: DCF plus multiples.
- Why early-stage valuation is irreducibly subjective.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6”
- → `private-equity.z2.5` The VC Investment Process — “Z2.5 (VC process)”
- → `private-equity.z3.10` DCF & Cost of Capital — “Z3.10 (DCF).”
- → `G41` Pre-money / Post-money — “★ G41 Pre/post-money”

**Referenced by (DERIVED):** 3 node(s) — `private-equity.z2.5` The VC Investment Process; `private-equity.z2.12` Pre-money / Post-money Valuation; `private-equity.z3.6` The Valuation Toolkit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.8` Valuation Multiples (zone_order); `private-equity.z2.5` The VC Investment Process (connects_to_hint); `private-equity.z3.6` The Valuation Toolkit (connects_to_hint)

#### `private-equity.z3.10` — DCF & Cost of Capital

- local ID `Z3.10` · tag `core`
- **Quick definition (DOCUMENTED):** Valuing a business as the present value of its future cash flows, discounted at its cost of capital.

**Explainer (DOCUMENTED):**

- Free-cash-flow projection; WACC; terminal value.
- APV for leveraged structures; sensitivity analysis.
- (Covered lightly in Mastering PE; modeling depth from Ippolito Ch. 7 / Rosenbaum & Pearl.)

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6”
- → `private-equity.z3.11` LBO Analysis / Ability-to-Pay — “Z3.11 (LBO analysis)”
- → `G25` Enterprise Value (EV) — “★ G25 EV”
- → `G29` Leverage — “★ G29 Leverage. **GAP: full modeling mechanics.**” [INFERRED type: causal, mechanism]

**Referenced by (DERIVED):** 5 node(s) — `investment-banking.z3.5` Discounted Cash Flow Analysis; `investment-banking.z3.8` Supplemental Valuation Methods; `investment-banking.z4.2` Building & Maintaining the Model Through the Deal; `private-equity.z3.6` The Valuation Toolkit; `private-equity.z3.9` Valuing Early-stage vs Mature Companies

**Inline source citations (DERIVED from the text):** Ippolito Ch. 7

**Recorded gaps (DOCUMENTED):**

- `source` — full modeling mechanics

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.9` Valuing Early-stage vs Mature Companies (zone_order); `private-equity.z3.6` The Valuation Toolkit (connects_to_hint)

#### `private-equity.z3.11` — LBO Analysis / Ability-to-Pay

- local ID `Z3.11` · tag `core`
- **Quick definition (DOCUMENTED):** Working backward from a target equity return and the available leverage to the maximum price a buyout investor can pay.

**Explainer (DOCUMENTED):**

- Entry leverage → debt capacity; required equity return; exit assumptions.
- How leverage sets the price ceiling; LBO as a valuation method, not just a financing plan.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics — “Z2.21 (LBO mechanics)” [INFERRED type: mechanism]
- → `private-equity.z3.6` The Valuation Toolkit — “Z3.6”
- → `private-equity.z3.12` Deal Pricing Dynamics — “Z3.12.”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G32` Sources & uses — “★ G32 Sources & uses”

**Referenced by (DERIVED):** 6 node(s) — `investment-banking.z3.7` WACC & Terminal Value; `investment-banking.z3.8` Supplemental Valuation Methods; `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z3.6` The Valuation Toolkit; `private-equity.z3.10` DCF & Cost of Capital; `private-equity.z3.12` Deal Pricing Dynamics

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.10` DCF & Cost of Capital (zone_order); `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics (connects_to_hint); `private-equity.z3.6` The Valuation Toolkit (connects_to_hint)

#### `private-equity.z3.12` — Deal Pricing Dynamics

- local ID `Z3.12` · tag `process`
- **Quick definition (DOCUMENTED):** How the headline price actually gets set and competed for, and how leverage and auction tension shape it.

**Explainer (DOCUMENTED):**

- Bidding strategy; leverage's effect on the price you can justify.
- Pricing "outside the model" — qualitative and relationship factors.
- Strategic vs. financial-buyer pricing; the winner's curse.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.3` The Auction Process — “Z3.3 (auctions)”
- → `private-equity.z3.11` LBO Analysis / Ability-to-Pay — “Z3.11 (LBO analysis)”
- → `private-equity.z2.25` Types of Buyout Transactions — “Z2.25 (P2P).”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]

**Referenced by (DERIVED):** 4 node(s) — `macro-economics.z1.6` The Business Cycle; `private-equity.z2.25` Types of Buyout Transactions; `private-equity.z3.3` The Auction Process; `private-equity.z3.11` LBO Analysis / Ability-to-Pay

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.11` LBO Analysis / Ability-to-Pay (zone_order); `private-equity.z2.25` Types of Buyout Transactions (connects_to_hint); `private-equity.z3.3` The Auction Process (connects_to_hint)

#### `private-equity.z3.13` — Pricing Adjustments & Closing Mechanisms

- local ID `Z3.13` · tag `core` · also hosts `G31`
- **Quick definition (DOCUMENTED):** The mechanisms that adjust the final price between signing and closing — locked-box vs. completion accounts, plus net-debt and working-capital adjustments.

**Explainer (DOCUMENTED):**

- Locked-box vs. completion-accounts mechanisms.
- The net-debt adjustment and the target/normalized working-capital peg.
- Cash-free/debt-free convention; earn-outs; post-closing disputes and remedies.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.7` Enterprise Value vs Equity Value — “Z3.7 (EV→equity bridge)”
- → `G30` Net debt — “★ G30 Net debt”
- → `G31` Working capital — “★ G31 Working capital”
- → `G36` SPA (Sale & Purchase Agreement) — “★ G36 SPA.”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z3.7` Enterprise Value vs Equity Value; `private-equity.z3.17` Sale & Purchase Agreement (SPA)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.12` Deal Pricing Dynamics (zone_order); `private-equity.z3.7` Enterprise Value vs Equity Value (connects_to_hint)

#### `private-equity.z3.14` — Buyout Funding Instruments / The Debt Stack

- local ID `Z3.14` · tag `global` · home of `G33` Debt stack / Funding instruments
- **Quick definition (DOCUMENTED):** The layered mix of debt and equity instruments used to fund a buyout, ranked by seniority and risk.

**Explainer (DOCUMENTED):**

- Senior debt (Term Loan A/B, RCF); second lien; mezzanine; PIK.
- High-yield bonds; unitranche; vendor loan/notes.
- Sponsor equity, shareholder loans, and preferred — the bottom of the stack.
- The risk-return ladder and who holds each layer.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.15` Investment Structures & SPVs — “Z3.15 (SPV)”
- → `private-equity.z2.26` Distressed Private Equity — “Z2.26 (distressed). **GAP: private-credit depth (partly covered by Ippolito Ch. 2 & 11).**”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G32` Sources & uses — “★ G32 Sources & uses”
- → `G34` Covenant — “★ G34 Covenant”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z2.21` Leveraged Buyout (LBO) Mechanics; `private-equity.z2.22` Sources & Uses of Funds

**Inline source citations (DERIVED from the text):** Ippolito Ch. 2

**Recorded gaps (DOCUMENTED):**

- `source` — private-credit depth (partly covered by Ippolito Ch. 2 & 11

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.13` Pricing Adjustments & Closing Mechanisms (zone_order); `private-equity.z2.26` Distressed Private Equity (connects_to_hint)

#### `private-equity.z3.15` — Investment Structures & SPVs

- local ID `Z3.15` · tag `global` · home of `G35` SPV (Special Purpose Vehicle)
- **Quick definition (DOCUMENTED):** The stack of holding companies (TopCo / MidCo / BidCo) used to ring-fence the deal, place debt at the right level, and house the equity.

**Explainer (DOCUMENTED):**

- Why SPVs are used; simple vs. complex structures.
- TopCo / MidCo / BidCo layering and where debt vs. equity sits.
- Tax and jurisdiction considerations; structural subordination.
- Equity vehicles within the structure (institutional strip + sweet equity).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.16` PE Transaction Documentation — “Z3.16 (docs)”
- → `G35` SPV (Special Purpose Vehicle) — “★ G35 SPV”
- → `G32` Sources & uses — “★ G32 Sources & uses”
- → `G33` Debt stack / Funding instruments — “★ G33 Debt stack”
- → `G45` Sweet equity / Management equity — “★ G45 Sweet equity”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z2.22` Sources & Uses of Funds; `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — tax structuring

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.14` Buyout Funding Instruments / The Debt Stack (zone_order)

#### `private-equity.z3.16` — PE Transaction Documentation

- local ID `Z3.16` · tag `core`
- **Quick definition (DOCUMENTED):** The suite of legal agreements that execute a deal — the SPA, the shareholders' agreement, the disclosure letter, and more.

**Explainer (DOCUMENTED):**

- The key-documents map for a buyout.
- "Clean exit" vs. purchaser-protection tension between seller and buyer.
- How DD findings flow into warranties and disclosure.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.17` Sale & Purchase Agreement (SPA) — “Z3.17”
- → `private-equity.z3.18` Buyout Debt Documentation & Covenants — “Z3.18”
- → `private-equity.z3.19` Equity Documentation — “Z3.19”
- → `G28` Due diligence — “★ G28 Due diligence”
- → `G52` Exit — “G52 Exit (Z4).”

**Referenced by (DERIVED):** 4 node(s) — `investment-banking.z3.13` Negotiation, Documentation & the Fairness Opinion; `investment-banking.z3.14` Signing, Closing & Announcement; `private-equity.z3.15` Investment Structures & SPVs; `private-equity.z3.17` Sale & Purchase Agreement (SPA)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.15` Investment Structures & SPVs (zone_order)

#### `private-equity.z3.17` — Sale & Purchase Agreement (SPA)

- local ID `Z3.17` · tag `global` · home of `G36` SPA (Sale & Purchase Agreement)
- **Quick definition (DOCUMENTED):** The master contract governing a company's sale — price, conditions, representations, warranties, and remedies.

**Explainer (DOCUMENTED):**

- Structure; price and adjustment mechanism; conditions precedent.
- Reps & warranties, indemnities, and warranty & indemnity (W&I) insurance.
- Restrictive covenants; seller vs. buyer protections.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.13` Pricing Adjustments & Closing Mechanisms — “Z3.13 (pricing adjustments)”
- → `private-equity.z3.16` PE Transaction Documentation — “Z3.16”
- → `private-equity.z4.15` Trade Sale — “Z4.15 (trade sale uses it again).”
- → `G28` Due diligence — “★ G28 Due diligence”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z3.16` PE Transaction Documentation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.16` PE Transaction Documentation (zone_order); `private-equity.z3.13` Pricing Adjustments & Closing Mechanisms (connects_to_hint)

#### `private-equity.z3.18` — Buyout Debt Documentation & Covenants

- local ID `Z3.18` · tag `global` · home of `G34` Covenant
- **Quick definition (DOCUMENTED):** The loan agreements — and the covenants — that govern the deal's debt and protect its lenders.

**Explainer (DOCUMENTED):**

- The facility/loan agreement and the intercreditor agreement.
- Maintenance vs. incurrence covenants; the rise of cov-lite.
- Cash-flow cover / debt service; the security package; events of default.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.26` Distressed Private Equity — “Z2.26 (distressed)”
- → `G33` Debt stack / Funding instruments — “★ G33 Debt stack”
- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G30` Net debt — “★ G30 Net debt”

**Referenced by (DERIVED):** 3 node(s) — `private-credit.z3.15` The Credit / Facility Agreement; `private-equity.z2.26` Distressed Private Equity; `private-equity.z3.16` PE Transaction Documentation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — private-credit & restructuring depth

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.17` Sale & Purchase Agreement (SPA) (zone_order); `private-equity.z2.26` Distressed Private Equity (connects_to_hint)

#### `private-equity.z3.19` — Equity Documentation

- local ID `Z3.19` · tag `core`
- **Quick definition (DOCUMENTED):** The shareholders' agreement and articles that set ownership, governance, and the management-equity (sweet-equity) terms.

**Explainer (DOCUMENTED):**

- Shareholders' agreement and articles of association.
- Key provisions: board, reserved matters, transfers, leaver provisions, drag/tag.
- The management-equity package: institutional strip + sweet equity + ratchets.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.5` Management Compensation & Sweet Equity — “Z4.5 (management comp)”
- → `G45` Sweet equity / Management equity — “★ G45 Sweet equity”
- → `G43` Drag-along / Tag-along — “★ G43 Drag/tag”
- → `G51` Corporate governance — “G51 Governance (Z4)”
- → `G44` Minority shareholder rights — “★ G44 Minority rights.”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z3.16` PE Transaction Documentation; `private-equity.z4.5` Management Compensation & Sweet Equity

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.18` Buyout Debt Documentation & Covenants (zone_order)

### Zone 4 — Managing Investments

#### `private-equity.z4.1` — Active Ownership & the Holding Period

- local ID `Z4.1` · tag `global` · home of `G47` Active ownership
- **Quick definition (DOCUMENTED):** The post-close phase in which PE works hands-on with a company — with a sense of urgency — to create value before exit.

**Explainer (DOCUMENTED):**

- The 3–7-year holding period; active vs. passive ownership.
- The shift from "financial engineer" to "industrialist."
- The value-creation mandate that frames everything in this zone.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G22` Holding period — “★ G22 Holding period”
- → `G51` Corporate governance — “G51 Governance”
- → `G49` Operational value creation — “G49 Operational value creation”
- → `G50` 100-Day Plan / Value Creation Plan — “★ G50 100-Day Plan”
- → `G52` Exit — “G52 Exit.”

**Referenced by (DERIVED):** 1 node(s) — `hedge-funds.z4.3` Activist Engagement — The Active Hold

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z3.19` Equity Documentation (zone_order)

#### `private-equity.z4.2` — Corporate Governance in PE

- local ID `Z4.2` · tag `global` · home of `G51` Corporate governance
- **Quick definition (DOCUMENTED):** The board-level control and oversight structures PE uses to steer a portfolio company.

**Explainer (DOCUMENTED):**

- Core governance principles in a control buyout; board composition and reserved matters.
- Reporting cadence and the information edge.
- Governance in minority/growth settings; the special case of family-owned businesses.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.8` VC Term Sheet — Control Terms ★ GLOBAL (part of G46) — “Z2.8 (board rights)”
- → `private-equity.z4.4` Securing & Working with Management Teams — “Z4.4.”
- → `G47` Active ownership — “G47 Active ownership”
- → `G48` Alignment of interest — “G48 Alignment”
- → `G44` Minority shareholder rights — “★ G44 Minority rights”

**Referenced by (DERIVED):** 4 node(s) — `hedge-funds.z2.7` Activist Investing; `hedge-funds.z4.3` Activist Engagement — The Active Hold; `private-equity.z1.12` Other Fees & Fee Offsets; `private-equity.z1.20` The GP–LP Relationship (foundations)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.1` Active Ownership & the Holding Period (zone_order); `private-equity.z2.8` VC Term Sheet — Control Terms ★ GLOBAL (part of G46) (connects_to_hint)

#### `private-equity.z4.3` — Alignment of Interest

- local ID `Z4.3` · tag `global` · home of `G48` Alignment of interest
- **Quick definition (DOCUMENTED):** Structuring incentives so management, the GP, and LPs all win from the same outcome — value creation and a strong exit.

**Explainer (DOCUMENTED):**

- The founding principle of PE (Kravis): owner-mindset management.
- The three alignment layers: management ownership, GP commitment, LP carry.
- How misalignment quietly destroys value.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.5` Management Compensation & Sweet Equity — “Z4.5”
- → `G45` Sweet equity / Management equity — “★ G45 Sweet equity”
- → `G23` GP commitment ("skin in the game") — “★ G23 GP commitment (Z1)”
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G51` Corporate governance — “G51 Governance.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.2` Corporate Governance in PE (zone_order)

#### `private-equity.z4.4` — Securing & Working with Management Teams

- local ID `Z4.4` · tag `core`
- **Quick definition (DOCUMENTED):** How PE owners recruit, retain, motivate, and sometimes replace the executives running a portfolio company.

**Explainer (DOCUMENTED):**

- Assessing management; what makes a great PE CEO.
- Rollover vs. new hires; the PE owner's role (two competing views).
- Aligning VC funds with founders (the minority analogue).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.5` Management Compensation & Sweet Equity — “Z4.5”
- → `G45` Sweet equity / Management equity — “★ G45 Sweet equity”
- → `G51` Corporate governance — “G51 Governance”
- → `G48` Alignment of interest — “G48 Alignment”
- → `G49` Operational value creation — “G49 Value creation.”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z4.2` Corporate Governance in PE

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.3` Alignment of Interest (zone_order)

#### `private-equity.z4.5` — Management Compensation & Sweet Equity

- local ID `Z4.5` · tag `global` · home of `G45` Sweet equity / Management equity
- **Quick definition (DOCUMENTED):** The equity incentive package — sweet equity, ratchets, leaver terms — that gives management outsized upside for hitting targets.

**Explainer (DOCUMENTED):**

- Sweet equity vs. the institutional strip; the two-tiered structure.
- The envy ratio; ratchets (positive/negative); vesting.
- Good-leaver / bad-leaver provisions; cash-flow and sweet-equity returns at exit.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z3.19` Equity Documentation — “Z3.19 (equity docs)”
- → `private-equity.z2.14` ESOP & Employee Equity — “Z2.14 (ESOP — the VC analogue)”
- → `G48` Alignment of interest — “G48 Alignment”
- → `G32` Sources & uses — “★ G32 Sources & uses”
- → `G52` Exit — “G52 Exit.”

**Referenced by (DERIVED):** 5 node(s) — `private-equity.z2.14` ESOP & Employee Equity; `private-equity.z2.24` Management Teams in a Buyout; `private-equity.z3.19` Equity Documentation; `private-equity.z4.3` Alignment of Interest; `private-equity.z4.4` Securing & Working with Management Teams

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.4` Securing & Working with Management Teams (zone_order); `private-equity.z2.14` ESOP & Employee Equity (connects_to_hint); `private-equity.z3.19` Equity Documentation (connects_to_hint)

#### `private-equity.z4.6` — Operational Value Creation

- local ID `Z4.6` · tag `global` · home of `G49` Operational value creation
- **Quick definition (DOCUMENTED):** Growing returns by improving the actual business — revenue, margins, operations, strategy — rather than relying on leverage or multiple expansion.

**Explainer (DOCUMENTED):**

- The value-creation roadmap and the levers: revenue growth, margin/cost, capital efficiency, M&A/buy-and-build, strategic repositioning.
- Resources: in-house operating partners (e.g., KKR Capstone–style teams).
- The "skilled industrialists" model and the 100-day plan.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.23` Buyout Value Drivers & Returns — “Z2.23 (value drivers)” [INFERRED type: causal]
- → `private-equity.z4.9` Buy-and-Build / Add-on Acquisitions — “Z4.9 (buy-and-build)”
- → `private-equity.z4.8` Measuring Operational Value Creation — “Z4.8 (measuring it)”
- → `G50` 100-Day Plan / Value Creation Plan — “★ G50 100-Day Plan”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.5` Management Compensation & Sweet Equity (zone_order); `private-equity.z2.23` Buyout Value Drivers & Returns (connects_to_hint)

#### `private-equity.z4.7` — The 100-Day Plan / Value Creation Plan

- local ID `Z4.7` · tag `global` · home of `G50` 100-Day Plan / Value Creation Plan
- **Quick definition (DOCUMENTED):** The urgent post-close action plan that sets priorities, metrics, and quick wins from day one of ownership.

**Explainer (DOCUMENTED):**

- Origins and rationale; upfront operating metrics that surface problems early.
- Quick wins vs. structural change; the ownership model in practice.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G47` Active ownership — “G47 Active ownership”
- → `G49` Operational value creation — “G49 Operational value creation”
- → `G51` Corporate governance — “G51 Governance.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.6` Operational Value Creation (zone_order)

#### `private-equity.z4.8` — Measuring Operational Value Creation

- local ID `Z4.8` · tag `core`
- **Quick definition (DOCUMENTED):** Frameworks that decompose a deal's return into how much came from operations vs. leverage vs. multiple expansion — "isolating alpha."

**Explainer (DOCUMENTED):**

- The standard value-creation bridge.
- "IVC 2.0"–style driver decomposition; isolating alpha from market beta.
- Attribution analysis as a diligence and reporting tool.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z2.23` Buyout Value Drivers & Returns — “Z2.23 (value drivers)” [INFERRED type: causal]
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10 (performance)”
- → `private-equity.z3.8` Valuation Multiples — “Z3.8 (multiples).”
- → `G49` Operational value creation — “G49 Operational value creation”

**Referenced by (DERIVED):** 3 node(s) — `private-equity.z2.23` Buyout Value Drivers & Returns; `private-equity.z3.8` Valuation Multiples; `private-equity.z4.6` Operational Value Creation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.7` The 100-Day Plan / Value Creation Plan (zone_order); `private-equity.z2.23` Buyout Value Drivers & Returns (connects_to_hint); `private-equity.z3.8` Valuation Multiples (connects_to_hint)

#### `private-equity.z4.9` — Buy-and-Build / Add-on Acquisitions

- local ID `Z4.9` · tag `core`
- **Quick definition (DOCUMENTED):** Growing a platform company by acquiring smaller add-ons to gain scale, multiple arbitrage, and synergies.

**Explainer (DOCUMENTED):**

- Platform + add-ons; multiple arbitrage (buy small cheap, sell big dear).
- Integration risk; follow-on capital during the holding period.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.4` The PE Fund Lifecycle (10+2) — “Z1.4 (follow-on investment).”
- → `G49` Operational value creation — “G49 Operational value creation”
- → `G32` Sources & uses — “★ G32 Sources & uses”
- → `G27` Valuation multiples — “★ G27 Multiples”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z4.6` Operational Value Creation

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.8` Measuring Operational Value Creation (zone_order); `private-equity.z1.4` The PE Fund Lifecycle (10+2) (connects_to_hint)

#### `private-equity.z4.10` — Responsible Investment & ESG

- local ID `Z4.10` · tag `core`
- **Quick definition (DOCUMENTED):** Integrating environmental, social, and governance factors into PE investing — from risk management to genuine value creation.

**Explainer (DOCUMENTED):**

- The responsible-investment continuum; ESG "from risk to opportunity."
- Three categories of ESG; the challenge of measuring impact.
- Emerging frameworks (PRI and successors); ESG in emerging markets; the impact-investing boundary.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.6` LP Allocation to PE — “Z5.6 (LP demands). **GAP: post-2017 ESG/impact frameworks (recency).**” [INFERRED type: causal]
- → `G28` Due diligence — “★ G28 Due diligence (ESG DD)”
- → `G51` Corporate governance — “G51 Governance”
- → `G49` Operational value creation — “G49 Value creation”

**Referenced by (DERIVED):** 3 node(s) — `asset-management.z4.4` Stewardship: Proxy Voting & ESG; `private-equity.z3.4` Due Diligence; `private-equity.z3.5` Due Diligence Areas

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — post-2017 ESG/impact frameworks (recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.9` Buy-and-Build / Add-on Acquisitions (zone_order)

#### `private-equity.z4.11` — Exit

- local ID `Z4.11` · tag `global` · home of `G52` Exit
- **Quick definition (DOCUMENTED):** The sale or listing through which a PE fund realizes its investment and returns capital to LPs.

**Explainer (DOCUMENTED):**

- Why exit is planned from entry; unrealized value sitting in funds.
- Exit timing and readiness; how the chosen route shapes the return.
- "The proof is in the exit."

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.12` Exit Preparation / Exit Shaping — “Z4.12”
- → `private-equity.z4.13` Exit Paths — “Z4.13”
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10.”
- → `G22` Holding period — “★ G22 Holding period”
- → `G53` IPO (as exit) — “★ G53 IPO”
- → `G54` Trade sale — “★ G54 Trade sale”
- → `G55` Secondary buyout (SBO) — “★ G55 SBO”
- → `G11` Distribution waterfall — “★ G11 Waterfall” [INFERRED type: mechanism]

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z3.4` Precedent Transactions Analysis; `investment-banking.z3.9` The Valuation Football Field

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.10` Responsible Investment & ESG (zone_order)

#### `private-equity.z4.12` — Exit Preparation / Exit Shaping

- local ID `Z4.12` · tag `process`
- **Quick definition (DOCUMENTED):** The work of grooming a company and its equity story to maximize value and certainty at sale.

**Explainer (DOCUMENTED):**

- The equity story; financial readiness and audited accounts.
- Management presentation; vendor due diligence; cleaning up the cap table and contracts.
- Timing the market.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G52` Exit — “G52 Exit”
- → `G28` Due diligence — “★ G28 Due diligence (vendor DD)”
- → `G36` SPA (Sale & Purchase Agreement) — “★ G36 SPA”
- → `G53` IPO (as exit) — “★ G53 IPO”
- → `G54` Trade sale — “★ G54 Trade sale.”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z4.11` Exit

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.11` Exit (zone_order)

#### `private-equity.z4.13` — Exit Paths

- local ID `Z4.13` · tag `core`
- **Quick definition (DOCUMENTED):** The menu of ways out — IPO, trade sale, secondary buyout, dual-track, recapitalization, or write-off.

**Explainer (DOCUMENTED):**

- Each route's pros/cons and what drives the choice.
- Partial exits and staged sell-downs.
- Dual-track (run IPO and M&A in parallel) as a tension-creator.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.14` IPO as an Exit — “Z4.14”
- → `private-equity.z4.15` Trade Sale — “Z4.15”
- → `private-equity.z4.16` Secondary Buyout (SBO) — “Z4.16”
- → `private-equity.z4.17` Dividend Recapitalization — “Z4.17”
- → `G52` Exit — “★ G52 Exit.”

**Referenced by (DERIVED):** 9 node(s) — `investment-banking.z1.5` The Client: Who Hires a Bank, and Why; `investment-banking.z1.12` How IB Connects to PE and Private Credit; `investment-banking.z2.2` M&A Advisory Defined; `investment-banking.z3.12` Marketing the Deal: Auctions, CIMs & Buyer Outreach; `investment-banking.z4.5` Post-Announcement: Integration Support, Stabilization & Follow-On; `private-equity.z4.11` Exit; `private-equity.z4.14` IPO as an Exit; `private-equity.z4.15` Trade Sale; `private-equity.z4.16` Secondary Buyout (SBO)

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.12` Exit Preparation / Exit Shaping (zone_order)

#### `private-equity.z4.14` — IPO as an Exit

- local ID `Z4.14` · tag `global` · home of `G53` IPO (as exit)
- **Quick definition (DOCUMENTED):** Listing the company on a public market to sell the stake down over time.

**Explainer (DOCUMENTED):**

- IPO mechanics; partial exit and lock-up periods.
- Valuation vs. a trade sale; when an IPO wins.
- Dual-track with M&A.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.13` Exit Paths — “Z4.13”
- → `private-equity.z2.25` Types of Buyout Transactions — “Z2.25 (P2P — the reverse trade)”
- → `G52` Exit — “G52 Exit”

**Referenced by (DERIVED):** 3 node(s) — `investment-banking.z2.8` The IPO (Issuer & Process View); `investment-banking.z2.9` Follow-Ons, Converts & Other Equity Products; `private-equity.z4.13` Exit Paths

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.13` Exit Paths (zone_order); `private-equity.z2.25` Types of Buyout Transactions (connects_to_hint)

#### `private-equity.z4.15` — Trade Sale

- local ID `Z4.15` · tag `global` · home of `G54` Trade sale
- **Quick definition (DOCUMENTED):** Selling the company to a strategic (corporate) buyer — often the highest-value, cleanest exit.

**Explainer (DOCUMENTED):**

- Strategic-buyer synergies and why they can pay more.
- Clean break; auction vs. bilateral; SPA and warranties.
- Trade sale vs. secondary buyout.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.13` Exit Paths — “Z4.13”
- → `private-equity.z3.3` The Auction Process — “Z3.3 (auction)”
- → `G36` SPA (Sale & Purchase Agreement) — “★ G36 SPA”
- → `G55` Secondary buyout (SBO) — “★ G55 SBO.”

**Referenced by (DERIVED):** 3 node(s) — `private-equity.z3.3` The Auction Process; `private-equity.z3.17` Sale & Purchase Agreement (SPA); `private-equity.z4.13` Exit Paths

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.14` IPO as an Exit (zone_order); `private-equity.z3.3` The Auction Process (connects_to_hint); `private-equity.z4.13` Exit Paths (connects_to_hint)

#### `private-equity.z4.16` — Secondary Buyout (SBO)

- local ID `Z4.16` · tag `global` · home of `G55` Secondary buyout (SBO)
- **Quick definition (DOCUMENTED):** Selling a portfolio company to another PE fund.

**Explainer (DOCUMENTED):**

- Why SBOs happen; pricing dynamics.
- The "pass-the-parcel" critique vs. the speed/certainty advantages.
- How one fund's exit becomes another's entry (links Z2 buyout types ↔ Z4 exit).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z4.13` Exit Paths — “Z4.13”
- → `private-equity.z2.25` Types of Buyout Transactions — “Z2.25 (buyout types)”
- → `private-equity.z3.2` Deal Sourcing & Generating Deal Flow — “Z3.2 (sourcing)”
- → `G57` Secondaries — “★ G57 Secondaries (**not the same thing** — cross-link the distinction).” [INFERRED type: contrast / boundary]

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z4.13` Exit Paths

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.15` Trade Sale (zone_order); `private-equity.z2.25` Types of Buyout Transactions (connects_to_hint); `private-equity.z3.2` Deal Sourcing & Generating Deal Flow (connects_to_hint); `private-equity.z4.13` Exit Paths (connects_to_hint)

#### `private-equity.z4.17` — Dividend Recapitalization

- local ID `Z4.17` · tag `branch`
- **Quick definition (DOCUMENTED):** Re-leveraging a portfolio company to pay its PE owner a dividend without selling the business.

**Explainer (DOCUMENTED):**

- Mechanics; partial liquidity ahead of a full exit.
- Risk transferred to the company; LP and reputational optics.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G29` Leverage — “★ G29 Leverage” [INFERRED type: causal]
- → `G33` Debt stack / Funding instruments — “★ G33 Debt stack (Z3)”
- → `G52` Exit — “G52 Exit”

**Referenced by (DERIVED):** 2 node(s) — `investment-banking.z1.6` The Financial Sponsors Coverage Relationship; `private-equity.z4.13` Exit Paths

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.16` Secondary Buyout (SBO) (zone_order)

### Zone 5 — Fund Management & the GP–LP Relationship

#### `private-equity.z5.1` — Fund Formation & Vehicles

- local ID `Z5.1` · tag `core`
- **Quick definition (DOCUMENTED):** How a PE fund is legally assembled — the partnership vehicle, parallel/feeder structures, and the governing LPA.

**Explainer (DOCUMENTED):**

- Setting up a fund; the main fund plus complementary vehicles (parallel funds, feeders, co-invest vehicles, AIVs).
- Jurisdictions (Delaware, Cayman, Luxembourg) and the carry/GP vehicle.
- The LPA as the constitution of the fund.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players — “Z1.3 (structure)” [INFERRED type: mechanism]
- → `private-equity.z5.4` The Fundraising Process — “Z5.4.”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”
- → `G19` Blind pool — “★ G19 Blind pool (Z1)”
- → `G11` Distribution waterfall — “★ G11 Waterfall” [INFERRED type: mechanism]

**Referenced by (DERIVED):** 9 node(s) — `private-credit.z1.8` Fund Vehicles & Structures in Private Credit; `private-credit.z5.1` Private Credit Fund Formation & Vehicles  (deepens ★ G20); `private-equity.z1.2` The PE Fund; `private-equity.z1.3` Fund Structure & Key Players; `private-equity.z1.14` Distribution Waterfall; `private-equity.z2.27` Real Assets PE; `private-equity.z5.2` The Limited Partnership Agreement (LPA); `private-equity.z5.3` The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11; `venture-capital.z1.8` The Venture Platform & the Partnership

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z4.17` Dividend Recapitalization (zone_order); `private-equity.z1.3` Fund Structure & Key Players (connects_to_hint)

#### `private-equity.z5.2` — The Limited Partnership Agreement (LPA)

- local ID `Z5.2` · tag `global` · home of `G20` LPA (Limited Partnership Agreement)
- **Quick definition (DOCUMENTED):** The governing contract of a PE fund — setting the mandate, economics, governance, and the rights of LPs and GP.

**Explainer (DOCUMENTED):**

- Key terms: term & extensions, investment period, fees, carry, waterfall, hurdle, GP commit, key-man, no-fault divorce, LPAC, recycling, default remedies.
- ILPA principles as the LP-side standard.
- Negotiation, side letters, and MFN clauses.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.1` Fund Formation & Vehicles — “Z5.1”
- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing — “Z5.7.”
- → `G11` Distribution waterfall — “★ G11 Waterfall” [INFERRED type: mechanism]
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G12` Hurdle rate / Preferred return — “★ G12 Hurdle”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.1` Fund Formation & Vehicles (zone_order)

#### `private-equity.z5.3` — The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11

- local ID `Z5.3` · tag `core`
- **Quick definition (DOCUMENTED):** The detailed mechanics and worked math of how proceeds are split between LPs and the GP.

**Explainer (DOCUMENTED):**

- European / whole-fund vs. American / deal-by-deal waterfalls, step by step.
- A full worked example: return capital → preferred return → catch-up → 80/20 carry split.
- Loss carry-forward, make-whole, and interim clawback.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.1` Fund Formation & Vehicles — “Z5.1.”
- → `G10` Carried interest ("carry") — “★ G10 Carried interest”
- → `G12` Hurdle rate / Preferred return — “★ G12 Hurdle”
- → `G13` Catch-up — “★ G13 Catch-up”
- → `G14` Clawback — “★ G14 Clawback (all Z1)”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z1.14` Distribution Waterfall

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.2` The Limited Partnership Agreement (LPA) (zone_order); `private-equity.z5.1` Fund Formation & Vehicles (connects_to_hint)

#### `private-equity.z5.4` — The Fundraising Process

- local ID `Z5.4` · tag `process`
- **Quick definition (DOCUMENTED):** How GPs raise a new fund — the roadshow, the documentation, the closings, and securing LP commitments.

**Explainer (DOCUMENTED):**

- Fundraising timeline and success factors; the placement agent's role.
- First vs. final closing; re-ups; first-time-fund challenges.
- LP due diligence on the GP (the other side of Z5.8).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.5` Fundraising Documentation — “Z5.5”
- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “Z5.8”
- → `G18` Vintage year — “★ G18 Vintage year (Z1)”
- → `G19` Blind pool — “★ G19 Blind pool”
- → `G46` Term sheet — “★ G46 Term sheet (fund-level).”

**Referenced by (DERIVED):** 10 node(s) — `hedge-funds.z5.3` The Investor Base & Raising Capital; `private-credit.z5.4` Fundraising & the LP Base in Private Credit  (deepens PE Z5.4); `private-equity.z1.4` The PE Fund Lifecycle (10+2); `private-equity.z1.8` Vintage Year; `private-equity.z1.9` Blind Pool; `private-equity.z5.1` Fund Formation & Vehicles; `private-equity.z5.5` Fundraising Documentation; `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence); `real-estate.z5.5` Raising the Next Fund & the Sponsor Franchise (inherited); `venture-capital.z5.5` Raising the Next Fund & the GP Franchise

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.3` The Distribution Waterfall (deep) ★ GLOBAL — deep home of G11 (zone_order)

#### `private-equity.z5.5` — Fundraising Documentation

- local ID `Z5.5` · tag `core`
- **Quick definition (DOCUMENTED):** The documents GPs present to prospective LPs — the PPM, the DDQ, the fund term sheet, and the track record.

**Explainer (DOCUMENTED):**

- PPM (private placement memorandum) contents; the fund term sheet.
- Track record and performance attribution; the DDQ.
- ILPA templates and standardization.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.4` The Fundraising Process — “Z5.4”
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10 (performance)”
- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “Z5.8.”
- → `G20` LPA (Limited Partnership Agreement) — “★ G20 LPA”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z1.12` Other Fees & Fee Offsets; `private-equity.z5.4` The Fundraising Process

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.4` The Fundraising Process (zone_order)

#### `private-equity.z5.6` — LP Allocation to PE

- local ID `Z5.6` · tag `core`
- **Quick definition (DOCUMENTED):** How institutional investors decide how much of their portfolio to put into PE, and why.

**Explainer (DOCUMENTED):**

- The rationale: historical return premium and diversification.
- Target allocation by investor type; the illiquidity budget.
- The denominator effect and strategic asset allocation.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing — “Z5.7”
- → `private-equity.z5.21` PE Risk Management — “Z5.21 (risk)”
- → `G7` LP (Limited Partner) — “★ G7 LP (Z1)”
- → `G4` J-curve — “★ G4 J-curve.”

**Referenced by (DERIVED):** 9 node(s) — `asset-management.z1.9` Where Asset Management Sits on the Buy-Side; `asset-management.z2.11` The Endowment Model; `asset-management.z5.4` The Institutional Allocator's Seat; `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View; `private-credit.z5.10` LP Allocation to Private Credit  (deepens PE Z5.6); `private-equity.z4.10` Responsible Investment & ESG; `private-equity.z5.14` PME (Public Market Equivalent); `wealth-management.z2.8` The Family Office; `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.5` Fundraising Documentation (zone_order)

#### `private-equity.z5.7` — LP Portfolio Construction & Commitment Pacing

- local ID `Z5.7` · tag `core`
- **Quick definition (DOCUMENTED):** How LPs build and balance a PE portfolio across vintages, strategies, and managers while managing the cash-flow timing.

**Explainer (DOCUMENTED):**

- Diversification by vintage, strategy, geography, and manager.
- Commitment pacing and over-commitment; the denominator effect.
- Portfolio-level J-curves; managing a "ballooning" portfolio.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “Z5.8”
- → `G18` Vintage year — “★ G18 Vintage year”
- → `G4` J-curve — “★ G4 J-curve”
- → `G57` Secondaries — “★ G57 Secondaries.”

**Referenced by (DERIVED):** 10 node(s) — `asset-management.z2.11` The Endowment Model; `asset-management.z5.4` The Institutional Allocator's Seat; `private-credit.z2.14` NAV Lending & Fund Finance; `private-credit.z5.11` Portfolio Construction & Diversification (Lender Side); `private-equity.z1.5` Capital Calls & Drawdowns; `private-equity.z1.18` The J-curve; `private-equity.z5.2` The Limited Partnership Agreement (LPA); `private-equity.z5.6` LP Allocation to PE; `wealth-management.z2.8` The Family Office; `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat

**Real-world layer (DOCUMENTED):** PE in Action Case #4 (Hitting the Target: optimizing a PE portfolio with Partners Group).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.6` LP Allocation to PE (zone_order)

#### `private-equity.z5.8` — PE Fund Manager Selection (GP Due Diligence)

- local ID `Z5.8` · tag `core`
- **Quick definition (DOCUMENTED):** How LPs evaluate and pick GPs — on track record, team, strategy, and the persistence of returns.

**Explainer (DOCUMENTED):**

- The manager-selection process and operational due diligence on GPs.
- Track record and quartiles by vintage; the persistence debate.
- The access problem (getting into top-quartile funds).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10”
- → `private-equity.z5.4` The Fundraising Process — “Z5.4”
- → `private-equity.z5.21` PE Risk Management — “Z5.21 (manager risk).”
- → `G18` Vintage year — “★ G18 Vintage year”
- → `G19` Blind pool — “★ G19 Blind pool”

**Referenced by (DERIVED):** 12 node(s) — `asset-management.z2.11` The Endowment Model; `asset-management.z5.4` The Institutional Allocator's Seat; `asset-management.z5.5` Manager Selection; `hedge-funds.z5.4` Allocating to Hedge Funds — The LP's View; `private-credit.z5.9` Manager Selection & GP Due Diligence (Credit)  (deepens PE Z5.8); `private-equity.z1.3` Fund Structure & Key Players; `private-equity.z1.9` Blind Pool; `private-equity.z5.4` The Fundraising Process; `private-equity.z5.5` Fundraising Documentation; `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing; `private-equity.z5.21` PE Risk Management; `wealth-management.z5.4` The HNW & Family-Office Allocator's Seat

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.7` LP Portfolio Construction & Commitment Pacing (zone_order); `private-equity.z5.4` The Fundraising Process (connects_to_hint)

#### `private-equity.z5.9` — Managing an Existing PE Portfolio

- local ID `Z5.9` · tag `core`
- **Quick definition (DOCUMENTED):** The ongoing work of monitoring funds, managing cash flows, and rebalancing exposure over time.

**Explainer (DOCUMENTED):**

- Monitoring and reporting; cash-flow management.
- Re-ups vs. new managers; using secondaries to rebalance; NAV management.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10”
- → `G4` J-curve — “★ G4 J-curve”
- → `G57` Secondaries — “★ G57 Secondaries”
- → `G56` Co-investment — “★ G56 Co-investment.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) (zone_order)

#### `private-equity.z5.10` — Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3

- local ID `Z5.10` · tag `core`
- **Quick definition (DOCUMENTED):** The metrics and conventions used to measure and compare PE fund performance, net of fees.

**Explainer (DOCUMENTED):**

- Gross vs. net; interim vs. final performance.
- IRR; MOIC/TVPI; DPI (realized) and RVPI (unrealized).
- The "IRR conundrum" (reinvestment assumptions, early-distribution distortion, manipulation) and MIRR as a partial fix.
- Benchmarking, vintage quartiles, and PME.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]
- → `G2` MOIC / Multiple of Money — “★ G2 MOIC”
- → `G3` DPI / RVPI / TVPI — “★ G3 DPI/RVPI/TVPI”
- → `G5` PME (Public Market Equivalent) — “★ G5 PME”
- → `G4` J-curve — “★ G4 J-curve”
- → `G18` Vintage year — “★ G18 Vintage year.”

**Referenced by (DERIVED):** 17 node(s) — `private-equity.z1.8` Vintage Year; `private-equity.z1.18` The J-curve; `private-equity.z1.19` PE Returns — IRR & MOIC (intro); `private-equity.z2.15` VC Economics & the Power Law; `private-equity.z4.8` Measuring Operational Value Creation; `private-equity.z4.11` Exit; `private-equity.z5.5` Fundraising Documentation; `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence); `private-equity.z5.9` Managing an Existing PE Portfolio; `private-equity.z5.11` IRR; `private-equity.z5.12` MOIC / Multiple of Money; `private-equity.z5.13` DPI, RVPI & TVPI; `private-equity.z5.14` PME (Public Market Equivalent); `private-equity.z5.16` Zombie Funds & Tail-end Solutions; `real-estate.z5.4` Fund Returns & Benchmarking (inherited); +2 more

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.9` Managing an Existing PE Portfolio (zone_order)

#### `private-equity.z5.11` — IRR

- local ID `Z5.11` · tag `global` · home of `G1` IRR (Internal Rate of Return)
- **Quick definition (DOCUMENTED):** The annualized, time-weighted discount rate that sets a fund's cash flows to zero — PE's headline return number.

**Explainer (DOCUMENTED):**

- Definition; gross vs. net.
- Sensitivity to timing and early distributions; the conundrum and manipulation tactics.
- MIRR; since-inception vs. point-to-point IRR.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10”
- → `G2` MOIC / Multiple of Money — “★ G2 MOIC”
- → `G4` J-curve — “★ G4 J-curve”
- → `G18` Vintage year — “★ G18 Vintage year.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 (zone_order)

#### `private-equity.z5.12` — MOIC / Multiple of Money

- local ID `Z5.12` · tag `global` · home of `G2` MOIC / Multiple of Money
- **Quick definition (DOCUMENTED):** The absolute multiple an investment returns — total value ÷ capital invested (e.g., 2.5×); time-blind by design.

**Explainer (DOCUMENTED):**

- Gross vs. net MOIC; "cash-on-cash."
- Relation to TVPI/DPI/RVPI.
- Why it complements IRR (and where it misleads).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10.”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]
- → `G3` DPI / RVPI / TVPI — “★ G3 DPI/RVPI/TVPI”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.11` IRR (zone_order); `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 (connects_to_hint)

#### `private-equity.z5.13` — DPI, RVPI & TVPI

- local ID `Z5.13` · tag `global` · home of `G3` DPI / RVPI / TVPI
- **Quick definition (DOCUMENTED):** The three "multiple" ratios splitting fund value into cash already returned (DPI), value still held (RVPI), and the two combined (TVPI).

**Explainer (DOCUMENTED):**

- Definitions on a paid-in basis; DPI = realized, RVPI = NAV/unrealized, TVPI = DPI + RVPI.
- How they evolve over a fund's life (RVPI converts to DPI as exits happen).

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10”
- → `G2` MOIC / Multiple of Money — “★ G2 MOIC”
- → `G4` J-curve — “★ G4 J-curve”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.12` MOIC / Multiple of Money (zone_order); `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 (connects_to_hint)

#### `private-equity.z5.14` — PME (Public Market Equivalent)

- local ID `Z5.14` · tag `global` · home of `G5` PME (Public Market Equivalent)
- **Quick definition (DOCUMENTED):** A benchmark that compares a PE fund's return to what the same cash flows would have earned in a public-market index.

**Explainer (DOCUMENTED):**

- Why public benchmarking matters (opportunity cost).
- PME methods (Long-Nickels, Kaplan-Schoar, Direct Alpha).
- What the PE-vs-public-market record actually shows.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10”
- → `private-equity.z5.21` PE Risk Management — “Z5.21 (risk)”
- → `private-equity.z5.6` LP Allocation to PE — “Z5.6 (allocation).”
- → `G1` IRR (Internal Rate of Return) — “★ G1 IRR” [INFERRED type: mathematical]

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.13` DPI, RVPI & TVPI (zone_order); `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 (connects_to_hint); `private-equity.z5.6` LP Allocation to PE (connects_to_hint)

#### `private-equity.z5.15` — Winding Down a Fund

- local ID `Z5.15` · tag `process`
- **Quick definition (DOCUMENTED):** The end-of-life process of liquidating remaining assets, returning capital, and closing a fund.

**Explainer (DOCUMENTED):**

- Liquidating a fund; tail-end / end-of-life options and extensions.
- GP-led secondaries and continuation funds as a wind-down tool.
- The transition into zombie-fund territory.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.16` Zombie Funds & Tail-end Solutions — “Z5.16”
- → `private-equity.z1.4` The PE Fund Lifecycle (10+2) — “Z1.4 (lifecycle).”
- → `G57` Secondaries — “★ G57 Secondaries (GP-led)”
- → `G22` Holding period — “★ G22 Holding period”

**Referenced by (DERIVED):** 2 node(s) — `private-equity.z5.16` Zombie Funds & Tail-end Solutions; `private-equity.z5.19` PE Secondaries

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.14` PME (Public Market Equivalent) (zone_order); `private-equity.z1.4` The PE Fund Lifecycle (10+2) (connects_to_hint)

#### `private-equity.z5.16` — Zombie Funds & Tail-end Solutions

- local ID `Z5.16` · tag `core`
- **Quick definition (DOCUMENTED):** Funds stuck past their life with unexited assets and no new fund — plus the tools (secondaries, restructurings) used to resolve them.

**Explainer (DOCUMENTED):**

- The zombie-fund lifecycle and tail-end assets.
- GP-led restructurings and continuation vehicles.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.15` Winding Down a Fund — “Z5.15”
- → `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 — “Z5.10 (stuck NAV).”
- → `G57` Secondaries — “★ G57 Secondaries”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z5.15` Winding Down a Fund

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.15` Winding Down a Fund (zone_order); `private-equity.z5.10` Performance Reporting & Measurement ★ GLOBAL — deep home of G1, G2, G3 (connects_to_hint)

#### `private-equity.z5.17` — Co-investment

- local ID `Z5.17` · tag `global` · home of `G56` Co-investment
- **Quick definition (DOCUMENTED):** LPs investing directly alongside a GP in a specific deal, usually fee-free, on top of their fund commitment.

**Explainer (DOCUMENTED):**

- What co-investment is and the LP attractions (lower blended fees, return enhancement, selection).
- GP motivations and risks; implementation challenges.
- The relative-value approach to using co-invest.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.18` LP Direct Investment ("Going Direct") — “Z5.18”
- → `private-equity.z5.21` PE Risk Management — “Z5.21 (direct-investment risk)”
- → `G9` "2 and 20" — “★ G9 Fund economics (fee reduction)”
- → `G57` Secondaries — “★ G57 Secondaries.”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.16` Zombie Funds & Tail-end Solutions (zone_order)

#### `private-equity.z5.18` — LP Direct Investment ("Going Direct")

- local ID `Z5.18` · tag `branch`
- **Quick definition (DOCUMENTED):** Large LPs building in-house teams to invest directly in companies, bypassing GPs and their fees.

**Explainer (DOCUMENTED):**

- Going direct vs. co-investing; the CPPIB / Teachers' model.
- Attractions and risks; the talent/governance implementation challenge.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.21` PE Risk Management — “Z5.21”
- → `G56` Co-investment — “★ G56 Co-investment”
- → `G9` "2 and 20" — “★ G9 Fund economics”
- → `G51` Corporate governance — “G51 Governance.”

**Referenced by (DERIVED):** 2 node(s) — `hedge-funds.z1.10` How Hedge Funds Connect to IB, PE & Private Credit; `private-equity.z5.17` Co-investment

**Real-world layer (DOCUMENTED):** PE in Action Case #2 (Going Direct: Teachers' Private Capital).

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.17` Co-investment (zone_order)

#### `private-equity.z5.19` — PE Secondaries

- local ID `Z5.19` · tag `global` · home of `G57` Secondaries
- **Quick definition (DOCUMENTED):** The market for buying and selling existing fund stakes and portfolios, giving otherwise-illiquid LPs an exit.

**Explainer (DOCUMENTED):**

- Why secondaries exist; LP-led vs. GP-led.
- Transaction types: LP stake sale, direct secondary, structured secondary, total-return-swap, continuation funds.
- Deal structuring and pricing (discount/premium to NAV); execution.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.15` Winding Down a Fund — “Z5.15 (GP-led/continuation)”
- → `G15` Capital call / Drawdown — “★ G15 Capital call / ★ G4 J-curve (liquidity)”
- → `G4` J-curve — “★ G15 Capital call / ★ G4 J-curve (liquidity)”
- → `G56` Co-investment — “★ G56 Co-investment”
- → `G55` Secondary buyout (SBO) — “★ G55 SBO (**clarify the difference**). **GAP: post-2017 continuation-fund boom (recency).**”

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `recency` — post-2017 continuation-fund boom (recency

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.18` LP Direct Investment ("Going Direct") (zone_order); `private-equity.z5.15` Winding Down a Fund (connects_to_hint)

#### `private-equity.z5.20` — Listed Private Equity

- local ID `Z5.20` · tag `branch`
- **Quick definition (DOCUMENTED):** PE accessed through public markets — either listed PE firms (the manager) or listed PE funds/vehicles.

**Explainer (DOCUMENTED):**

- Listed PE firms (GP/management-company IPOs) vs. listed PE funds.
- How listed-PE vehicles generate revenue; discount-to-NAV dynamics.
- Pros/cons for retail and LP access.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.3` Fund Structure & Key Players — “Z1.3 (structure)” [INFERRED type: mechanism]
- → `G6` GP (General Partner) — “★ G6 GP”
- → `G53` IPO (as exit) — “★ G53 IPO.”

**Referenced by (DERIVED):** 1 node(s) — `private-equity.z5.22` The Evolution & Future of PE

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.19` PE Secondaries (zone_order); `private-equity.z1.3` Fund Structure & Key Players (connects_to_hint)

#### `private-equity.z5.21` — PE Risk Management

- local ID `Z5.21` · tag `core`
- **Quick definition (DOCUMENTED):** Identifying and managing the distinct risks of PE — asset-class, portfolio, manager, and direct-investment risk — for both LPs and GPs.

**Explainer (DOCUMENTED):**

- Asset-class risk (illiquidity, valuation lag, range of returns).
- Portfolio/idiosyncratic risk; fund-manager risk; direct-investment risk.
- FX risk ("hedge or hope"); risk management from the GP's side.

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) — “Z5.8”
- → `G4` J-curve — “★ G4 J-curve”
- → `G18` Vintage year — “★ G18 Vintage year”
- → `G56` Co-investment — “★ G56 Co-investment”
- → `G5` PME (Public Market Equivalent) — “★ G5 PME”
- → `G29` Leverage — “★ G29 Leverage.” [INFERRED type: causal]

**Referenced by (DERIVED):** 7 node(s) — `macro-economics.z1.6` The Business Cycle; `private-credit.z5.13` Private Credit Risk Management  (deepens PE Z5.21); `private-equity.z5.6` LP Allocation to PE; `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence); `private-equity.z5.14` PME (Public Market Equivalent); `private-equity.z5.17` Co-investment; `private-equity.z5.18` LP Direct Investment ("Going Direct")

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.20` Listed Private Equity (zone_order); `private-equity.z5.8` PE Fund Manager Selection (GP Due Diligence) (connects_to_hint)

#### `private-equity.z5.22` — The Evolution & Future of PE

- local ID `Z5.22` · tag `core`
- **Quick definition (DOCUMENTED):** Where PE came from and the forces — scale, competition, diversity, returns sustainability, democratization — shaping where it's going.

**Explainer (DOCUMENTED):**

- The history (from "barbarians" to "industrialists").
- AUM growth and maturation; can returns persist as the industry scales?
- Democratization/retail access; diversity; "quo vadis."

**Connections (DOCUMENTED; the quoted text is the author's own note for the link):**

- → `private-equity.z1.1` What Is Private Equity? — “Z1.1 (what is PE)”
- → `private-equity.z5.20` Listed Private Equity — “Z5.20”
- → `G56` Co-investment — “★ G56 Co-investment”
- → `G57` Secondaries — “★ G57 Secondaries”

**Referenced by (DERIVED):** 6 node(s) — `asset-management.z5.6` Where Asset Management Is Heading; `hedge-funds.z5.6` Where Hedge Funds Are Heading; `private-credit.z5.14` The Evolution & Future of Private Credit; `private-equity.z1.1` What Is Private Equity?; `wealth-management.z1.10` Where Wealth Management Sits Among the Modules; `wealth-management.z5.5` Where Wealth Management Is Heading

**Inline source citations (DERIVED from the text):** MISSING — this node's text names no source with a chapter/part reference.

**Recorded gaps (DOCUMENTED):**

- `source` — post-2017 developments (NAV lending, evergreen/semi-liquid vehicles, private-wealth channel

**Suggested prerequisites (EXPERIMENTAL, non-canonical `graph/prerequisites.json`):** `private-equity.z5.21` PE Risk Management (zone_order); `private-equity.z1.1` What Is Private Equity? (connects_to_hint); `private-equity.z5.20` Listed Private Equity (connects_to_hint)

## 11. Cross-module notes from the original node map — DOCUMENTED (frozen)

### PART 7 · Cross-zone connective tissue

The graph's power is in the edges that **jump between zones**. These are the highest-value links to build — they're what make the app feel like a connected knowledge environment rather than five separate courses. The strongest cross-zone threads:

1. **IRR / MOIC** (G1/G2) thread through *every* zone: VC target returns (Z2.2/Z2.15) → buyout return drivers (Z2.23) → LBO ability-to-pay (Z3.11) → value-creation attribution (Z4.8) → fund performance (Z5.10). One canonical pair, dozens of contextual entry points.
2. **Leverage** (G29) connects buyout strategy (Z2.21) → the debt stack (Z3.14) → debt documentation/covenants (Z3.18) → return drivers (Z2.23) → dividend recaps (Z4.17) → risk (Z5.21).
3. **The waterfall + carry + hurdle + catch-up + clawback cluster** (G10–G14) is introduced in Zone 1, lives deeply in Zone 5 (Z5.3), and is the economic engine LPs evaluate in Z5.8/Z5.10. Build Z1's quick versions as links into Z5.3's deep version.
4. **Sweet equity** (G45) spans buyout management (Z2.24) → equity documentation (Z3.19) → management compensation (Z4.5) → alignment (Z4.3), and rhymes with the VC-side **ESOP** (Z2.14) — link the two as "the same idea in two strategies."
5. **Due diligence** (G28) reappears as *vendor* DD at exit (Z4.12) — same skill, opposite side of the table.
6. **The buyout entry ↔ exit loop:** "Types of buyout" (Z2.25) and "Exit paths" (Z4.13) are the same transactions seen from opposite ends — a P2P entry (Z2.25) is some public-market exit; a secondary buyout is one fund's exit (Z4.16) and another's entry. These should explicitly cross-link.
7. **Minority rights** (G44) connect VC control terms (Z2.8) ↔ growth equity (Z2.19) ↔ governance (Z4.2) — the through-line of "investing without control."
8. **Valuation** (Z3.6 + EV/equity/multiples) underpins VC pricing (Z3.9/Z2.5), buyout pricing (Z3.11/Z3.12), value attribution (Z4.8), and exit value (Z4.11).

---
