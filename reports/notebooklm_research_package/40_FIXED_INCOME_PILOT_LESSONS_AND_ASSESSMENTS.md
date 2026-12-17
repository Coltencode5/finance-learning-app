# 40 — The Fixed Income Pilot: Lessons and Assessments

**Package:** finance-learning-app knowledge graph — NotebookLM research export  
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

The only learner-facing content in the repository: the lesson-layer design rules and every lesson, screen and assessment item of the ten-lesson Fixed Income path, reproduced verbatim. Use it to evaluate the current teaching approach against the vision in `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md`.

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

## 1. What the pilot looks like — DERIVED

- 10 lessons in one path, 74 screens in total (22 explanation, 21 check, 14 key_point, 10 example, 4 misconception, 3 comparison).
- Screen types form a closed set defined by the lesson-layer design; none of them lets the learner manipulate a variable or enter a free response.
- 21 assessment items, all multiple-choice (21 with 4 options); 21 of 21 have exactly one correct option. Item types as labeled by their authors: 6 scenario, 5 cause-effect, 5 comparison, 3 directional-reasoning, 2 formula-interpretation.
- Every wrong option carries an authored explanation, and 4 screens are dedicated misconception screens (myth → reality → why it matters).
- The items assess 22 distinct concepts; estimated lesson time 5–7 minutes.
- No learner data: no pilot results or findings memo exist in the repository.

## 2. Path: Fixed Income Foundations (`p-fi-foundations`)

- **Audience:** Students preparing for finance recruiting and early-career professionals who need bond mechanics for real.
- **Outcome:** You can explain why bond prices fall when rates rise, why duration is not maturity, what a yield quote actually assumes, and how to tell a rate loss from a credit loss — the core technical vocabulary of any fixed-income conversation, interview or desk.

### Lesson 1: What a Bond Is (`l-fi-what-a-bond-is`)

- **Teaches:** `G264` The bond (the debt security) (Z1.2)
- **Draws on:** `fixed-income.z1.1` What Fixed Income Is (the Asset Class), `fixed-income.z1.2` The Bond, `fixed-income.z1.3` Why Issuers Borrow & Why Investors Lend
- **Connects to:** `G265` Yield to maturity (& the meanings of yield) (Z2.5), `G266` Bond pricing & the price–yield inversion (Z2.2), `G29` Leverage, `G143` Asset allocation (strategic vs. tactical)
- **Requires (DOCUMENTED, path prerequisite):** nothing
- **Estimated time:** 5 min · **Status:** authored

Screens, in order:

- **Explanation: A tradable IOU** — A bond is borrowing turned into a security. An issuer — a government or a company — borrows from investors and puts two promises in writing: regular interest payments along the way, and the face amount back at the end. What makes it a bond rather than just a loan is that the promise is standardized and transferable: it can be sold on to someone else, and the market puts a price on it every day.
- **Key Point: Three numbers in the contract, one from the market** — The contract fixes the face value (the amount repaid at the end, and the base the interest is computed on), the coupon rate (the contractual interest, typically paid twice a year in the US), and the maturity (the date the debt ends). The fourth number — the price — is not in the contract at all. It is whatever the market will pay today, quoted per 100 of face value.
- **Example: One bond, in numbers** — A company issues a bond with $1,000 face value, a 5% coupon, and a 10-year maturity. As the holder, you receive $50 a year (usually as two $25 payments) for ten years, then the $1,000 face amount at the end — provided the issuer keeps paying. That schedule is fixed the day the bond is born, no matter what markets do afterward.
- **Comparison: A direct loan vs. a bond** — left: {"body": "Privately negotiated between a borrower and one lender or a small club. Terms are bespoke, the lender monitors the borrower directly, and there is usually no ready market to sell into — the lender generally expects to hold it.", "label": "Direct (bilateral) loan"} · right: {"body": "A standardized security: uniform terms, many holders, and a secondary market that reprices it continuously. If you want out, you sell at whatever today's price is. Larger bonds are typically rated by public agencies, though not every bond carries a rating.", "label": "Bond"} · verdict: The load-bearing difference is standardization and tradability, not the act of lending. The line is a spectrum, not a wall: syndicated corporate loans sit in between — distributed to many institutional lenders and actively traded in their own secondary market.
- **Check** `q-fi-what-a-bond-is-01` (comparison; concepts G264, fixed-income.z1.2): Which of a bond's key numbers is NOT fixed in the bond's contract?
    - (a) The face value — *Face value is written into the contract — it's the amount repaid at maturity and the base coupons are computed on.*
    - (b) The coupon rate — *For a plain fixed-rate bond the coupon is contractual — set at issue and unchanged thereafter.*
    - (c) ✔ The price — *Right. Price is set by the market, not the contract — it moves every day. That's the crack through which all of bond math enters.*
    - (d) The maturity date — *Maturity is contractual. (A callable bond gives the issuer an option to redeem early — but the dates and terms of that option are themselves written into the contract.)*
- **Explanation: Why both sides show up** — Issuers borrow this way to raise large sums without giving up ownership — debt doesn't dilute shareholders the way issuing stock does. Investors lend for predictable income and for seniority: if things go wrong, debt holders stand ahead of stockholders in the queue. Insurers, pensions, and retirees are structurally hungry for exactly this trade.
- **Key Point: "Fixed" income still moves** — The payments are fixed. The price is not. Between issue and maturity, a bond reprices continuously as interest rates and the issuer's creditworthiness change. Why and how it reprices is the entire next stretch of this path.
- **Check** `q-fi-what-a-bond-is-02` (cause-effect; concepts G264, fixed-income.z1.3): A profitable company needs $500m for a new plant. Why might it issue bonds rather than new shares?
    - (a) Bonds never have to be repaid — *Backwards — bonds must be repaid at maturity. It's equity that has no repayment date.*
    - (b) ✔ Borrowing raises the cash without diluting the existing owners' stake — *Exactly. Debt keeps ownership intact — bondholders get interest and principal, not a share of the company. That's the issuer's core reason to borrow rather than issue stock.*
    - (c) Bond investors accept whatever terms the company sets — *The market sets the terms: the coupon must match what investors demand for that issuer, maturity, and moment, or the deal doesn't get done.*
    - (d) Bonds are risk-free for the company — *Debt adds a hard obligation — miss the payments and creditors can accelerate and force a default. It's anything but risk-free for the issuer.*

### Lesson 2: Price and Yield (`l-fi-price-and-yield`)

- **Teaches:** `G266` Bond pricing & the price–yield inversion (Z2.2)
- **Draws on:** `fixed-income.z2.1` Discounting & the Time Value of Money, `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion
- **Connects to:** `G90` Discounted Cash Flow (DCF), `G265` Yield to maturity (& the meanings of yield) (Z2.5), `G248` The risk-free rate & the term structure of interest rates (Z2.6), `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-what-a-bond-is`
- **Estimated time:** 6 min · **Status:** authored

Screens, in order:

- **Explanation: A bond's price is just present value** — You already know the bond's promised cash flows — the contract fixes them. So what should you pay today for a known stream of future payments? The same answer as everywhere in finance: their present value. A dollar arriving in ten years is worth less than a dollar today, so each cash flow is discounted before you add them up.
- **Key Point: The pricing equation** — Price equals every promised future cash flow, each discounted at the yield. The yield y is the single rate that makes the discounting reproduce the market price — one number summarizing what the market demands for waiting and for bearing this issuer's risk. · formula: `P = Σ CFₜ / (1 + y)ᵗ`
- **Example: Run the machine once** — Take the $1,000 bond with a 5% coupon and 10 years left, and use annual coupons to keep the arithmetic clean. Discount its $50 coupons and final $1,000 at y = 5%: the pieces sum to exactly $1,000 — it prices at par. Now discount the same fixed cash flows at y = 6%: every piece shrinks, and the sum falls to roughly $926. Same bond, same contract, lower price — purely because the discount rate rose.
- **Check** `q-fi-price-and-yield-01` (formula-interpretation; concepts G266, fixed-income.z2.1): In the pricing equation P = Σ CFₜ/(1+y)ᵗ, what happens to each discounted cash flow when y rises?
    - (a) ✔ Each one shrinks, so the price falls — *Correct. A bigger denominator shrinks every term — and the far-away cash flows shrink the most. Sum smaller pieces, get a smaller price.*
    - (b) The coupons shrink but the face value doesn't — *Every cash flow is discounted, including the final face value — which, arriving latest, is hit hardest by a higher y.*
    - (c) The cash flows themselves get smaller — *The promised cash flows are contractual and don't change. Only their present value shrinks — same promise, less value today.*
    - (d) Nothing — price and yield are set independently — *They can't be: the equation ties them together. Fix the cash flows, and choosing a price implies the yield, and vice versa.*
- **Explanation: What moves the yield** — The yield the market demands has two main layers: the risk-free base — what government bonds of similar maturity pay, the price of pure time — plus a spread compensating for this issuer's credit risk and for the bond's liquidity. When either layer moves, y moves, and the price mechanically follows. Professionals attribute bond price moves to those two channels: 'rates' or 'spread'.
- **Key Point: Yield is derived, not written** — Nobody decrees a bond's yield. The market sets a price; the yield is the rate that makes the pricing equation reproduce it. Price and yield are two descriptions of the same fact — quote either one and the other is implied.
- **Check** `q-fi-price-and-yield-02` (scenario; concepts G266, G248, G277): A corporate bond's yield rises even though government bond yields haven't moved at all. What most likely happened?
    - (a) The risk-free base — the price of time — went up — *That base is what government yields measure, and they didn't move. So this isn't a 'rates' story.*
    - (b) ✔ The market now demands a bigger spread for this issuer's credit risk — *Right. Yield ≈ risk-free base + spread. Base unchanged means the move came through the spread channel — the market repriced the issuer's risk, and the bond's price fell accordingly.*
    - (c) The bond's coupon was increased — *Coupons on a fixed-rate bond don't move with the market — and a higher coupon would make the bond more valuable, not push its price down.*
    - (d) The bond's face value was reduced — *Face value is contractual. Yields move because prices move, not because the contract is rewritten.*

### Lesson 3: Current Yield vs. Yield to Maturity (`l-fi-current-yield-vs-ytm`)

- **Teaches:** `G265` Yield to maturity (& the meanings of yield) (Z2.5)
- **Draws on:** `fixed-income.z2.5` The Many Meanings of Yield, `fixed-income.z2.3` Par, Premium & Discount (and the Pull to Par)
- **Connects to:** `G1` IRR (Internal Rate of Return), `G58` Yield, `G285` Callable bonds & embedded options (Z3.9)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-price-and-yield`
- **Estimated time:** 7 min · **Status:** authored

Screens, in order:

- **Explanation: One word, several numbers** — "Yield" is the most overloaded word in fixed income. The coupon is what the bond pays — a contractual rate on face value. Current yield is the coupon divided by today's price — income right now. Yield to maturity (YTM) accounts for every remaining promised cash flow at today's price. And for a callable bond, the market usually quotes yield-to-worst instead. Several different calculations, one word. Never assume which one you're being handed — ask.
- **Key Point: Current yield: income now, and only income** — Buy a $1,000-face 5% bond at $900 and your current yield is 5.6% — you paid less, so the same $50 goes further. Simple, useful, and incomplete: it says nothing about the fact that a $900 bond is contracted to repay $1,000 at maturity. · formula: `Current yield = annual coupon / price`
- **Explanation: YTM: the whole promised story in one rate** — Yield to maturity is the internal rate of return on the bond's promised remaining cash flows at today's price — the discount rate at which all remaining coupons plus the face value exactly equal what you're paying. It is a quote built on assumptions: that you hold to maturity, that the issuer pays in full and on time (no default, no restructuring), and that every coupon is reinvested at that same YTM. Break any of those and your realized return differs from the quote.
- **Misconception** — myth: Current yield tells you the return you'll earn on a bond. · reality: Current yield measures only today's income. It ignores the pull to par: a bond bought below face value has a built-in gain to maturity that current yield misses, and one bought above face has a built-in loss it hides. YTM accounts for both; current yield never does. · why it matters: A premium bond can flash a juicy current yield while quietly locking in a capital loss to maturity. Comparing bonds on current yield is how retail investors get fooled — and it's a classic interview trap.
- **Check** `q-fi-current-yield-vs-ytm-01` (comparison; concepts G265, fixed-income.z2.3): A plain (non-callable) bond trades at a premium — above face value. How do its current yield and its YTM compare?
    - (a) ✔ Current yield is higher than YTM — *Right. The premium bond's price drifts DOWN to par by maturity — a built-in capital loss. Current yield shows only the fat coupon income; YTM nets out the drift, so it comes out lower.*
    - (b) YTM is higher than current yield — *That's the discount bond's pattern: a price below par drifts UP to face, so YTM adds a gain on top of the income. Above par, the drift works against you.*
    - (c) They're equal — both measure the same thing — *They coincide only for a bond trading exactly at par. Away from par, the pull to par drives a wedge between them — which is the whole point of this lesson.*
    - (d) It depends on the coupon frequency — *Payment frequency tweaks the arithmetic slightly but can't flip the ordering. Above par, current yield overstates and YTM corrects.*
- **Example (personal-investing): Same YTM is not the same bond** — A 7% coupon bond at 108 and a 3% coupon bond at 92 can carry the SAME yield to maturity. The premium bond pays more income and drifts down to par; the discount bond pays less and drifts up. Equal YTM, but not equal economics: they differ in when the cash arrives, how exposed you are to reinvesting coupons, how they're taxed, how much their prices move when rates move (duration and convexity — coming shortly), and whether either carries an embedded call. YTM makes them comparable on one dimension, not identical.
- **Key Point: Which yield are you being quoted?** — For a plain bond, a single quoted 'yield' usually means YTM. For a callable bond, the convention is yield-to-worst: recompute the yield assuming the issuer redeems at each possible call date, and quote the lowest result. Elsewhere the same word means something else again — a fund's distribution yield, a private loan's all-in yield. The number is only as good as the question it answers.
- **Check** `q-fi-current-yield-vs-ytm-02` (scenario; concepts G265, G58): A wealth manager says a client's bond portfolio "yields 4.5%," and a private-credit fund says its loans "yield 11%." Why can't you compare these two numbers directly?
    - (a) You can — yield is yield; the loans are simply better — *The two numbers are constructed differently. Treating them as one scale is exactly the conflation this lesson exists to prevent.*
    - (b) ✔ The bond figure aggregates market-quoted YTMs on continuously repriced securities; the loan figure is an underwriting construction on instruments that trade rarely, if at all — *Exactly. The portfolio yield aggregates YTMs that reprice with the market. The loan yield stacks a floating base rate, a contractual spread, and fees on privately negotiated loans that are relatively illiquid — a lender's arithmetic, not a market observation. Same word, different objects.*
    - (c) Bond yields include credit risk and loan yields don't — *Both compensate credit risk — loans often more, which is part of why the number is bigger. The real difference is how each number is built and where it comes from.*
    - (d) Private loans never trade, so they can't have a yield at all — *They're illiquid, not untradeable — syndicated loans in particular have an active secondary market. The issue isn't that a yield can't exist; it's that this yield answers a different question.*

### Lesson 4: Why Bond Prices Fall When Rates Rise (`l-fi-price-yield-inversion`)

- **Teaches:** `G266` Bond pricing & the price–yield inversion (Z2.2)
- **Draws on:** `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion, `fixed-income.z2.3` Par, Premium & Discount (and the Pull to Par), `fixed-income.z1.9` A Bond's Life: Issue → Coupons → Maturity (or Default)
- **Connects to:** `G248` The risk-free rate & the term structure of interest rates (Z2.6), `G267` Duration (& DV01) (Z2.9), `G285` Callable bonds & embedded options (Z3.9), `G259` The discount-rate channel & the equity risk premium (CAPM bridge) (Z4.7)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-price-and-yield`
- **Estimated time:** 5 min · **Status:** authored

Screens, in order:

- **Explanation: The see-saw** — The most important sentence in fixed income: when interest rates rise, existing bond prices fall — and vice versa. It isn't a market mood or a rule of thumb. It falls straight out of arithmetic you already have: fixed cash flows, discounted harder, are worth less today.
- **Example (personal-investing): Your 3% bond in a 5% world** — You hold a bond paying a 3% coupon. Rates rise, and new bonds from equally safe issuers now pay 5%. Who would pay full price for your 3% stream when 5% is on the shelf beside it? Nobody — until your bond's price drops far enough that a buyer earns roughly 5% on it too. The price falls until the old bond competes.
- **Key Point: Price adjusts until yields match** — The market doesn't renegotiate your bond's coupon — it reprices the bond. The price moves to the level where the old bond's yield matches what the market now demands for that issuer and maturity. The coupon is a time capsule of the rate environment at issue; the price is what reconciles that capsule with today.
- **Check** `q-fi-price-yield-inversion-01` (directional-reasoning; concepts G266): Market interest rates fall sharply. What happens to the price of an existing fixed-coupon bond, and why?
    - (a) ✔ It rises — its fixed coupon is now more attractive than what new bonds offer — *Correct. The old bond's above-market coupon is suddenly scarce. Buyers bid its price up until its yield falls into line with the new, lower market rate.*
    - (b) It falls — lower rates mean the issuer is weaker — *That mixes the channels. Rates are the price of time, not a statement about this issuer's health. A pure rate fall lifts existing bond prices.*
    - (c) Nothing — the contract fixed all the payments — *The payments are fixed; the price is not. The market reprices the fixed stream continuously — that gap is the core of this whole path.*
    - (d) It rises only if the issuer raises the coupon — *Issuers don't adjust coupons on outstanding fixed-rate bonds. The price does all the adjusting.*
- **Explanation: The pull to par — with caveats** — One force runs the other way. For a plain bond that runs its course, the contract repays face value at maturity — so as maturity nears, the price walks back toward par: a discounted bond drifts up, a premium bond drifts down. Rate moves swing the price around a path that lands on 100. The caveats matter, though: a callable bond may be redeemed early at a set price, and a distressed issuer may default or restructure, in which case the bond never reaches par at all. Pull to par describes the plain, performing, non-callable case.
- **Key Point: Not a straight line** — The see-saw isn't linear. For a given bond, a one-point fall in yields tends to lift the price a little MORE than a one-point rise cuts it. The relationship curves. Two lessons from now that curvature gets a name — convexity — and it turns out to be worth money.
- **Check** `q-fi-price-yield-inversion-02` (cause-effect; concepts G266, fixed-income.z1.9): In 2022, central banks raised rates rapidly — and highly rated bond funds posted large losses. What's the mechanism?
    - (a) The funds' bonds defaulted en masse — *There was no default wave in high-grade bonds — the issuers kept paying. The losses came through prices, not broken promises.*
    - (b) ✔ Existing fixed-coupon bonds were repriced downward so their yields matched the new, higher market rates — *Exactly. Rising rates push every outstanding fixed-rate bond's price down — the see-saw applied to whole portfolios at once. High credit quality means low default risk, not immunity to rate moves.*
    - (c) Investors panicked irrationally and sold below fair value — *No panic required — the repricing is arithmetic. Discount fixed cash flows at higher rates and the fair value itself is lower.*
    - (d) The funds' managers picked unusually bad bonds — *The losses were market-wide, not selection error. Any portfolio of fixed-coupon bonds loses price value when rates jump — the question is how much, which is what the next lessons measure.*

### Lesson 5: Yield Curves (`l-fi-yield-curves`)

- **Teaches:** `G269` Spot, forward & par rates (the curve toolkit) (Z2.7)
- **Draws on:** `fixed-income.z2.7` Spot, Forward & Par Rates (the Curve Toolkit), `fixed-income.z2.8` Term-Structure Theories: Why the Curve Has Its Shape
- **Connects to:** `G248` The risk-free rate & the term structure of interest rates (Z2.6), `G257` The yield curve & its shape (the inversion signal) (Z4.5)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-price-yield-inversion`
- **Estimated time:** 7 min · **Status:** authored

Screens, in order:

- **Explanation: One issuer, every maturity** — Line up one borrower's bonds — say, the US Treasury's — from shortest maturity to longest, and plot each one's yield. That line is the yield curve: the market's price of time at every horizon, in one picture. Most of the time it slopes upward — lenders want more to lock money away for longer.
- **Key Point: One curve, three hats** — The same curve does three jobs. It is the ANCHOR: the risk-free base other assets are priced off. It is a SIGNAL: its shape carries information about the market's macro view. And it is a TOOLKIT: from its prices you can extract discount factors, spot rates, and forward rates that price any fixed cash flow. Always know which hat the curve is wearing in a given conversation.
- **Explanation: The toolkit, briefly** — A spot rate is the pure yield for a single payment at one future date. A forward rate is the rate the curve implies for a period beginning in the future — today's 1-year and 2-year yields together imply a rate for the year starting one year from now. Extracting spots and forwards from bond prices turns the curve into a pricing machine.
- **Example (markets): "Priced in" is not "predicted"** — When a strategist says the market 'has cuts priced in,' they are reading forward rates. Forwards are break-evens, not forecasts: they are the future rates at which rolling short bonds and holding long bonds would pay the same. They also embed a term premium — extra compensation demanded for holding longer bonds — so the forward path and the market's genuine expected path can differ. What the curve pays you and what it predicts are two different questions.
- **Check** `q-fi-yield-curves-01` (scenario; concepts G269, G247): Forwards imply the short rate will be 3% one year from now. The central bank then cuts to exactly 3% on exactly that schedule. What do long-bond holders get from the cuts themselves?
    - (a) A windfall — rates fell, so bond prices must have jumped — *The fall was already embedded in today's prices. Delivering the path the market had priced produces no repricing gain — a bond only jumps on the SURPRISE, not on the expected.*
    - (b) ✔ No repricing gain from the cuts — they were already in the price; holders still earn the yield and any term premium the curve was paying — *Right. Forwards are break-evens: gains and losses accrue relative to what was already priced. Matching the implied path means no repricing surprise — though the position still earns its carry and whatever term premium was embedded in holding longer bonds. 'No surprise' is not 'no return'.*
    - (c) Nothing at all — an expected path means zero economic return — *Careful: no repricing SURPRISE is not the same as no return. The bond still pays its coupons, and the curve may have been compensating holders with a term premium all along.*
    - (d) Short-bond holders win, because they rolled at higher rates — *The forward is precisely the rate that equalizes rolling short with holding long. Deliver the forward path and the two strategies tie — that's what 'priced in' means.*
- **Explanation: When the curve inverts** — Occasionally short yields sit ABOVE long yields — an inverted curve. The primary beginner reading, and the historically useful one, is expectations: the market anticipates that today's high short rates will fall, which tends to accompany expectations of slowdown and central-bank cuts. But shape has more than one driver — a shrinking or negative term premium, and supply-and-demand pressures from investors with strong maturity preferences, can bend the curve too. Expectations first; one mechanism is not the whole story.
- **Check** `q-fi-yield-curves-02` (comparison; concepts G269, G257): The yield curve inverts: 2-year government yields exceed 10-year yields. What is the market most directly saying?
    - (a) Long-term government bonds have become riskier than short-term ones — *Same issuer — the credit risk didn't flip. Inversion is about the expected PATH of rates (and the premium demanded for duration), not about default risk.*
    - (b) ✔ It primarily reflects an expectation that today's high short-term rates will fall — *Correct, and 'primarily' is the right word. Expectations are the main reading — long yields sit below short yields when the market expects the short rate to come down. Term premium and maturity-preference effects also shape the curve, so inversion isn't produced by one mechanism alone.*
    - (c) Bond prices are about to crash — *If anything an inversion prices in FALLING future rates, which would lift bond prices. The gloom in an inversion is about the economy, not about bonds.*
    - (d) The government made an error issuing too much short-term debt — *Supply does affect yields at the margin — but inversion is driven by rate expectations and premiums, not by a clerical issuance mistake.*

### Lesson 6: Duration (`l-fi-duration`)

- **Teaches:** `G267` Duration (& DV01) (Z2.9)
- **Draws on:** `fixed-income.z2.9` Duration & DV01, `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion
- **Connects to:** `G268` Convexity (Z2.10), `G266` Bond pricing & the price–yield inversion (Z2.2), `G284` Immunization & liability-driven investing (LDI) (Z5.8), `G69` Floating rate / Reference rate (SOFR)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-price-yield-inversion`
- **Estimated time:** 7 min · **Status:** authored

Screens, in order:

- **Explanation: One number for rate risk** — You know prices fall when yields rise. The professional question is: by how much? Duration is the answer — the number that converts a yield move into a price move. It is the master risk number of fixed income: desks, funds, and hedges are all described in its terms. The word actually covers two closely related measures, and it pays to keep them straight from the start.
- **Key Point: Modified duration: the sensitivity number** — Modified duration is the price-sensitivity measure. A bond with modified duration 6 loses roughly 6% of its price if yields rise by one percentage point, and gains roughly 6% if they fall by one. Higher modified duration, bigger swings. Trading desks often restate the same idea in dollars per basis point (DV01), because they hedge dollars, not percentages. · formula: `%ΔPrice ≈ −Modified Duration × Δyield`
- **Example (asset-management): Read it off a portfolio** — A bond fund reports a modified duration of 6.5. Yields rise 0.5 percentage points across the board. Expected price impact: −6.5 × 0.5 ≈ −3.3%. One multiplication turns a rates headline into a P&L estimate — which is exactly how managers state their positions: 'we're half a year long duration versus the benchmark.'
- **Check** `q-fi-duration-01` (formula-interpretation; concepts G267): A bond has a modified duration of 8. Yields fall by 0.25 percentage points. Approximately what happens to its price?
    - (a) ✔ It rises about 2% — *Right: −8 × (−0.25%) ≈ +2%. Modified duration converts the yield move into the price move — sign flipped, size scaled.*
    - (b) It falls about 2% — *Direction error — yields FELL, so the price rises. The see-saw still runs everything; duration only sizes the move.*
    - (c) It rises about 8% — *That's the move for a full one-point change in yields. Scale by the actual move: 8 × 0.25 = 2, not 8.*
    - (d) Nothing — duration only matters if you hold to maturity — *Modified duration is about NOW: it measures how today's price responds to today's yield moves. Holding to maturity is a separate question.*
- **Explanation: Where the number comes from** — Behind modified duration sits Macaulay duration: the present-value-weighted average time until the bond's cash flows arrive, measured in years. Distant cash flows are discounted hardest, so the further out a bond's value sits, the more a yield change moves its price. Modified duration is that average timing adjusted for the bond's yield and compounding frequency — which, at positive yields, makes it slightly smaller than the Macaulay figure. The two are close cousins and often quoted interchangeably in casual talk, but only one of them is a price sensitivity: when someone says a bond 'has a duration of 6' and means a 6% price move per point of yield, they mean modified.
- **Misconception** — myth: Duration is how long you wait to get your money back — basically the bond's maturity. · reality: Modified duration measures price SENSITIVITY to yield changes, not a waiting time. Macaulay duration IS a timing measure — the PV-weighted average arrival of the cash flows — but even it is not the maturity: a coupon-paying bond returns much of its value before the final payment, so its Macaulay duration sits well below its maturity date. · why it matters: Reading duration as a calendar makes you misjudge risk in both directions. The next lesson stress-tests this exact confusion with three bonds that all mature in thirty years.
- **Key Point: Coupons pull duration down** — Two bonds, same maturity: the one with the higher coupon has the LOWER duration, on both measures. More of its value arrives sooner, so its price cares less about the discount rate applied to the far future. Push that to the limit — a zero-coupon bond, all value in one final payment — and duration reaches its maximum for that maturity.
- **Check** `q-fi-duration-02` (directional-reasoning; concepts G267, fixed-income.z2.9): Two bonds mature in exactly 10 years. Bond A pays an 8% coupon; Bond B pays a 2% coupon. Which price is more sensitive to a rise in yields?
    - (a) Bond A — bigger coupons mean bigger exposure — *Backwards: big coupons return value EARLY, which shields the price. Rate sensitivity lives in the far future, and Bond A has less of its value parked there.*
    - (b) ✔ Bond B — with a small coupon, most of its value arrives late, so its duration is higher — *Correct. A low coupon back-loads the payoff, and back-loaded value is discounted hardest when yields rise. Same maturity, higher duration, bigger price swing.*
    - (c) Identical — same maturity means same rate risk — *This is the duration-vs-maturity trap. The maturities match; the TIMING of the value does not. Sensitivity follows the timing, not the calendar.*
    - (d) Neither moves — coupons are fixed by contract — *Fixed payments, moving prices — the foundational distinction of this path. Both prices move; the question is which moves more.*

### Lesson 7: Duration Is Not Maturity (`l-fi-duration-vs-maturity`)

- **Teaches:** `G267` Duration (& DV01) (Z2.9)
- **Draws on:** `fixed-income.z2.9` Duration & DV01
- **Connects to:** `G69` Floating rate / Reference rate (SOFR), `G284` Immunization & liability-driven investing (LDI) (Z5.8), `G268` Convexity (Z2.10)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-duration`
- **Estimated time:** 7 min · **Status:** authored

Screens, in order:

- **Explanation: A date versus a risk number** — Maturity answers a calendar question: when does the final payment arrive? Duration answers a risk question: how hard does the price move when yields move? They rhyme — longer bonds usually do carry more rate risk — and that rhyme is exactly why people conflate them. Three bonds break the rhyme.
- **Example (markets): Three 30-year stories** — A 30-year COUPON bond: maturity 30 years, but duration well below that — commonly in the high teens, depending on its coupon and yield — because the coupons pull the average arrival of value forward. A 30-year ZERO-coupon bond: nothing arrives early, so its Macaulay duration is exactly 30 years, and at positive yields, its modified duration is a touch under that once the yield adjustment is applied — the most rate-sensitive of the three by a wide margin. A 30-year FLOATING-rate note: its coupon resets to market rates every few months, so its sensitivity to the base rate is roughly the time to the next reset — a fraction of a year, despite three decades on the calendar.
- **Misconception** — myth: A long-maturity bond is automatically a high-rate-risk bond. · reality: Rate risk follows duration, not the calendar. The floater is the proof: thirty years of maturity, but near-zero sensitivity to the base rate, because every coupon reset re-anchors the price to current market rates. Maturity tells you when the story ends; duration tells you how violently the plot moves in the meantime. · why it matters: It's why floating-rate instruments behaved so differently from long fixed-rate bonds when rates rose in 2022 — same long maturities, very different durations. Note the precision, though: low base-rate duration is not low risk. Floaters still carry credit risk and spread risk (their prices fall if the market demands a wider spread), they are often marked less frequently than traded bonds, and rising rates raise the borrower's interest burden — which can make default more likely, not less.
- **Check** `q-fi-duration-vs-maturity-01` (comparison; concepts G267, G69): Rank these by sensitivity to a change in the general level of interest rates, highest first: a 30-year zero-coupon bond, a 30-year coupon bond, a 30-year floating-rate note.
    - (a) ✔ Zero > coupon bond > floater — *Correct. The zero's value all arrives at the end, giving it the highest duration of the three; coupons pull the coupon bond's duration well below 30; the floater's resets leave it with only a few months of base-rate sensitivity despite the 30-year calendar.*
    - (b) Coupon bond > zero > floater — *The zero outranks the coupon bond: with no early cash flows, ALL of its value is far-future value — maximum sensitivity for that maturity.*
    - (c) All equal — they all mature in 30 years — *That's exactly the trap this lesson breaks. Same calendar, radically different durations: rate risk follows the timing of the value, not the end date.*
    - (d) Floater > coupon bond > zero — *Fully inverted. The floater is the LEAST sensitive to the base rate: every coupon reset re-anchors it to current market rates.*
- **Explanation: Why the zero is the extreme case** — A zero-coupon bond is the one place the two ideas touch: with a single cash flow at the end, the present-value-weighted average arrival time IS the maturity, so its Macaulay duration equals its maturity exactly. At positive yields, its modified duration — the price-sensitivity number — comes out slightly lower, because that measure divides the Macaulay figure by one plus the periodic yield. Every coupon a bond adds pulls both numbers below the maturity date, because value starts arriving early.
- **Comparison: Say what you mean** — left: {"body": "A statement about the calendar: the final payment is far away. On its own it implies nothing precise about risk — you still need to know the shape of the cash flows.", "label": "\"Long-maturity\""} · right: {"body": "A statement about risk: the price swings hard when yields move. This is the word professionals reach for when they mean rate exposure.", "label": "\"Long-duration\""} · verdict: When people borrow 'duration' for other assets — growth stocks, real estate — they are borrowing the risk meaning: value concentrated far in the future, and therefore highly sensitive to the discount rate.
- **Check** `q-fi-duration-vs-maturity-02` (scenario; concepts G267, G69): In 2022 rates rose sharply. Long-dated fixed-rate bonds lost heavily on price, while floating-rate loans of similar maturity showed much smaller price declines. What is the precise reason — and what does it NOT mean?
    - (a) ✔ Their coupons reset upward with market rates, so they had very little base-rate duration — though they still carried credit and spread risk — *Exactly right, including the caveat. A resetting coupon removes most of the sensitivity to the base rate, so long maturity coexists with near-zero duration. But the price still falls if the market demands a wider spread, the borrower's rising interest burden can make default more likely, and private loans are simply marked less often than traded bonds — less visible is not the same as less risky.*
    - (b) Floating-rate instruments carry no risk when rates rise — *Too strong. They shed base-rate duration, not risk. Credit risk and spread risk remain — and higher rates increase the borrower's interest cost, which can hurt exactly the credits you lent to.*
    - (c) The loans were simply shorter maturity than the bonds — *Many were long-dated too. Maturity wasn't the shield — the reset mechanism was, which is precisely why maturity is the wrong lens for rate risk.*
    - (d) Rising rates are good for every lender — *Tell that to holders of long fixed-rate bonds in 2022. Rising rates helped those whose income could rise with them — and even they took on more borrower stress.*
- **Check** `q-fi-duration-vs-maturity-03` (cause-effect; concepts G267): Which statement about a 30-year zero-coupon bond is correct?
    - (a) ✔ Its Macaulay duration equals 30 years, because its single cash flow arrives at maturity — so the PV-weighted average arrival time IS the maturity — *Correct. Macaulay duration is the PV-weighted average time of the cash flows; with only one cash flow, that average is the maturity date itself. Every coupon a bond adds pulls the average — and the duration — forward.*
    - (b) Its modified duration equals 30 years, for the same reason — *Close, but not right — and this is the distinction that matters. Modified duration adjusts Macaulay for the bond's yield and compounding, so at positive yields it comes out slightly BELOW 30. Only the Macaulay measure hits the maturity exactly.*
    - (c) Its duration is near zero, because it pays no coupons — *The opposite. Paying no coupons means NOTHING arrives early, so all the value sits at the far end — the maximum possible rate sensitivity for that maturity.*
    - (d) Duration is undefined for a zero, since duration requires coupons — *Duration is defined for any set of cash flows. The zero is simply the cleanest case: one cash flow, one arrival date.*

### Lesson 8: Convexity (`l-fi-convexity`)

- **Teaches:** `G268` Convexity (Z2.10)
- **Draws on:** `fixed-income.z2.10` Convexity, `fixed-income.z2.9` Duration & DV01
- **Connects to:** `G267` Duration (& DV01) (Z2.9), `G280` Agency MBS & prepayment (Z3.11), `G285` Callable bonds & embedded options (Z3.9)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-duration-vs-maturity`
- **Estimated time:** 6 min · **Status:** authored

Screens, in order:

- **Explanation: Modified duration is a straight-line guess** — Modified duration converts a yield move into a price move with one multiplication — a straight line. But the real price–yield relationship curves, as you saw two lessons ago. Duration is the tangent to that curve: accurate for small moves, and increasingly off for large ones. Convexity is the name of the bend.
- **Key Point: For a plain bond, the error runs in your favour** — For an option-free bond, duration's error is lopsided in a helpful way: when yields drop a lot, the price rises MORE than duration predicted; when yields jump a lot, the price falls LESS than predicted. That bowed-toward-you shape is positive convexity — an asymmetry the market prices, and one worth owning when big moves are likely.
- **Misconception** — myth: Duration tells you exactly how much a bond's price changes for any move in yields. · reality: Modified duration is a linear approximation — reliable for small moves, systematically off for large ones. And the miss has a direction: for an ordinary option-free bond, the actual price beats the duration estimate on the way up and undershoots the damage on the way down. Convexity is the correction term. · why it matters: Sizing a large-rate-move trade or hedge with duration alone gets the number wrong in a predictable direction — and predictable errors are exactly what markets charge for or exploit.
- **Check** `q-fi-convexity-01` (directional-reasoning; concepts G268, G267): Yields fall by a full 2 percentage points. For an ordinary, option-free bond, how does the actual price change compare with the estimate from modified duration?
    - (a) ✔ The actual gain is larger than duration predicted — *Correct. The price–yield curve bows toward the holder, so on a big downward move in yields, positive convexity adds to the straight-line estimate. Duration undershoots the gain.*
    - (b) The actual gain is smaller than duration predicted — *That's the signature of NEGATIVE convexity — prepayable or callable bonds. A plain bond's curvature works for you, not against you.*
    - (c) Exactly what duration predicted — that's what duration is for — *Duration is exact only in the limit of tiny moves. Two full percentage points is far outside straight-line territory; the curvature takes over.*
    - (d) The price falls — large moves reverse the see-saw — *The see-saw never reverses: yields down, price up. Convexity changes the SIZE of the move, never its direction.*
- **Explanation: When the curve bends the wrong way** — Some bonds bend AGAINST the holder. A mortgage-backed security is the classic case: when rates fall, homeowners refinance and repay early — returning your money precisely when reinvesting it is least attractive — so the price stops rising. When rates rise, refinancing dries up and the bond's expected life stretches out INTO the sell-off. Gains capped, losses extended: negative convexity. A callable corporate bond carries the same disease in miniature, since the issuer's right to redeem is a homeowner's refinancing option wearing a suit.
- **Example (hedge-funds): Two portfolios, same duration, different bend** — A desk can hold one medium-maturity bond (a bullet) or split the same money between a short and a long bond (a barbell) with the SAME overall duration. For small yield moves they behave alike; for large PARALLEL moves in the whole curve, the barbell — with more dispersed cash flows and therefore more convexity — comes out ahead in both directions. The caveat professionals insist on: if the curve twists rather than shifting in parallel, that comparison can flip. Convexity is a statement about a curve that moves as one.
- **Check** `q-fi-convexity-02` (cause-effect; concepts G268, G285): Rates fall sharply, but a callable bond's price rises only slightly and then stalls, well short of comparable non-callable bonds. Why?
    - (a) ✔ The market expects the issuer to redeem the bond early at the call price, which caps the upside — *Exactly. Falling rates make refinancing attractive to the ISSUER — and the issuer holds the option. The price can't rise far past the call price once redemption looks likely. Capped gains on a rate rally is negative convexity in action.*
    - (b) Callable bonds have no duration — *They have duration — it's their CONVEXITY that's pathological. The price still responds to rates; it just bends the wrong way as the call comes into view.*
    - (c) The issuer's credit must have deteriorated at the same time — *No credit event is needed — the stall is a pure structure effect. The embedded option explains it on its own.*
    - (d) Falling rates hurt all corporate bonds — *Falling rates lift ordinary bond prices — that's the comparison in the question. Only the embedded call explains why this one lags.*

### Lesson 9: Rate Risk vs. Credit Risk — and the Spread (`l-fi-rate-vs-credit-risk`)

- **Teaches:** `G277` Bond spreads (G-spread, Z-spread, OAS) (Z4.4)
- **Draws on:** `fixed-income.z4.1` Credit Risk in Traded Markets, `fixed-income.z4.4` Bond Spreads: G, Z & OAS, `fixed-income.z4.2` Credit Ratings & the Rating Agencies, `fixed-income.z2.2` Bond Pricing & the Price–Yield Inversion
- **Connects to:** `G70` Spread / Credit margin, `G276` Credit ratings & the rating agencies (Z4.2), `G62` Default rate / Probability of Default (PD), `G61` Recovery rate / Loss Given Default (LGD), `G255` The credit cycle (Z4.1), `G248` The risk-free rate & the term structure of interest rates (Z2.6)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-yield-curves`, `l-fi-duration`
- **Estimated time:** 7 min · **Status:** authored

Screens, in order:

- **Explanation: Two ways to lose money in a bond** — Everything so far has been rate risk: prices moving because the price of time moved. But a bond is also a promise from a specific borrower, and promises can weaken. Credit risk is the chance you are not paid in full and on time — and the market prices it separately, continuously, in its own channel.
- **Key Point: Yield decomposed** — A corporate bond's yield is roughly the risk-free rate for that maturity PLUS a spread — compensation for this issuer's default risk, for bearing that risk, and for the bond's lesser liquidity. Rates move the base; credit moves the spread. These are the two first-order channels through which a bond's mark-to-market value changes. They are not the whole of what you earn: income and the drift of the price along the curve also contribute, which is the final lesson's subject. · formula: `Corporate yield ≈ risk-free rate + credit spread`
- **Explanation: The spread is a live price** — At its floor, a spread has to cover expected loss — the chance of default times how much is lost when it happens. But spreads are quotes, not formulas: they widen when the market turns fearful and grind tighter when it is calm, repricing trade by trade. Watching a bond's spread is watching the market's running opinion of one borrower's promise.
- **Example (markets): Losing 15 points without a default** — A rating agency downgrades a company deep into junk territory. The company hasn't missed a payment and may never miss one — but funds whose mandates require higher ratings are forced to sell, buyers demand a wider spread, and the bond drops 15 points. In traded credit, credit OPINIONS hit your price immediately; you don't have to wait for an actual default to lose money.
- **Check** `q-fi-rate-vs-credit-risk-01` (scenario; concepts G277, fixed-income.z4.1): Government yields are flat on the day, but an airline's bonds drop 4 points on news of a fare war. Which risk channel just fired, and how do you know?
    - (a) Rate risk — bond prices only ever move because of rates — *The risk-free base didn't move: government yields were flat. This price move came through the other channel entirely.*
    - (b) ✔ Credit risk — the spread widened as the market repriced the airline's ability to pay, while the risk-free base stood still — *Correct. Decompose the yield: the base is unchanged, so the widening spread did the damage. Issuer-specific news moving a bond's price while rates sit still is the signature of the credit channel.*
    - (c) Neither — a 4-point drop means someone made a trading error — *Multi-point drops on bad issuer news are routine in credit markets. The market is repricing a promise, not fat-fingering an order.*
    - (d) Both channels equally, by definition — *The channels are separable — that's the point of the decomposition. Here one of them is observably still, so the move is attributable to the other.*
- **Comparison: Two spreads that share a word** — left: {"body": "Contractual: a margin over the floating base rate, negotiated at close and written into the loan agreement. It doesn't move with trading — it changes through an amendment, a repricing, or a pre-agreed pricing grid that steps the margin up or down with the borrower's leverage or rating.", "label": "Loan spread (private credit)"} · right: {"body": "Observed: backed out of the bond's market price against the government curve, and recomputed with every trade. It moves because the price moves — continuously, with no negotiation involved.", "label": "Bond spread (traded markets)"} · verdict: Same borrower, same underlying default risk — but one number is set in a negotiation and adjusted by agreement, and the other floats on a market. The gap between them is information professionals trade.
- **Check** `q-fi-rate-vs-credit-risk-02` (comparison; concepts G277, G70): The same company has a private loan priced at a contractual spread over the floating base rate, and a traded bond whose spread over the government curve is quoted in the market. Six months later, which spread has almost certainly moved — and how would the other one change if it did?
    - (a) The loan's — private lenders re-quote their spreads daily — *The loan spread is written into the agreement. It doesn't re-quote with the market; it changes only by amendment, repricing, or a pre-agreed pricing grid.*
    - (b) ✔ The bond's — it's recomputed from the market price with every trade; the loan spread would change only through an amendment, a repricing, or a pricing grid — *Right on both halves. The bond spread is observed, so six months of trading guarantees it has moved. The loan spread is contractual — it can change, but by agreement or a pre-set grid tied to the borrower's leverage or rating, not by trading.*
    - (c) Both change identically — same borrower, same risk — *Same underlying risk, different objects: one is a contract term, one is a market reading. They inform each other but move on entirely different clocks.*
    - (d) Neither — spreads are fixed at issuance and never change — *The bond's spread is a live market quote, and even the loan's contractual margin can be amended, repriced, or stepped by a grid.*

### Lesson 10: Total Return: What You Actually Earn (`l-fi-total-return`)

- **Teaches:** `fixed-income.z2.6` Total Return: Carry, Roll & Price
- **Draws on:** `fixed-income.z2.6` Total Return: Carry, Roll & Price, `fixed-income.z2.3` Par, Premium & Discount (and the Pull to Par)
- **Connects to:** `G265` Yield to maturity (& the meanings of yield) (Z2.5), `G282` Repo & secured financing (Z5.3), `G267` Duration (& DV01) (Z2.9)
- **Requires (DOCUMENTED, path prerequisite):** `l-fi-rate-vs-credit-risk`, `l-fi-convexity`
- **Estimated time:** 6 min · **Status:** authored

Screens, in order:

- **Explanation: The quote is not the outcome** — You buy a bond quoted at a 5% yield to maturity. Will you earn 5%? Not necessarily — and understanding the gap between the quoted number and the realized one is what separates reading a screen from managing money. Total return is what actually lands in the account, and it has three parts.
- **Key Point: The three engines of return** — Over any holding period, a bond's total return decomposes into: INCOME — the coupons you collect, net of any cost of financing the position; ROLL — the price drift that comes from the bond simply aging along the curve; and PRICE — the gains or losses from yields and spreads actually moving. Professionals attribute each period's P&L across exactly these engines.
- **Example (asset-management): Earning money on a frozen curve** — Suppose the yield curve slopes upward and never moves all year. Your 5-year bond quietly becomes a 4-year bond — and on that curve, 4-year bonds yield LESS, so its price drifts up. That's roll-down: a return harvested from pure aging, with no rate view required. Curve shape isn't only a signal; it's a return input.
- **Check** `q-fi-total-return-01` (cause-effect; concepts fixed-income.z2.6): The yield curve is upward-sloping and stays perfectly still for a year. A 5-year bond you hold posts a positive price return anyway. What produced it?
    - (a) ✔ Roll-down — the bond aged into a shorter maturity that the unchanged curve prices at a lower yield, so its price rose — *Correct. On an upward slope, shorter maturities carry lower yields; aging INTO them is a price gain that requires no market move at all. That's why curve shape is a return engine, not just a chart.*
    - (b) The coupon payments pushed the price up — *Coupons are the INCOME engine — cash paid out to you, not a force lifting the price. The price gain came from somewhere else.*
    - (c) Impossible — if the curve didn't move, no price change can occur — *The curve stood still, but the bond moved ALONG it by aging. Its position on the curve changed even though the curve didn't.*
    - (d) Its credit spread must have tightened — *Possible in general, but the question gives you a cleaner mechanism that needs no spread move — and on a frozen upward-sloping curve, roll-down is the one that's guaranteed.*
- **Explanation: The reinvestment catch** — Here is the YTM fine print from earlier, now with teeth. The quoted YTM assumes every coupon is reinvested at that same YTM. If rates fall over the bond's life, your coupons reinvest at worse rates and your realized return lands below the quote; if rates rise, reinvestment helps, but the bond's interim prices took the hit. The quoted yield is a well-defined convention — the realized return is the outcome of a fight between these forces.
- **Explanation: The machine, assembled** — Step back and the path connects. Price is discounted cash flow. Yield and price are one fact in two notations. The curve prices every horizon. Modified duration and convexity size the rate channel. The spread prices the credit channel. And total return is where all of it settles into money. You now hold the core mechanics that every fixed-income conversation assumes you already have.
- **Check** `q-fi-total-return-02` (scenario; concepts fixed-income.z2.6, G265): You buy a 10-year bond at a 5% quoted YTM and hold it to maturity, reinvesting every coupon as it arrives. Rates decline steadily throughout the decade, and the issuer pays in full. How does your realized return compare with the 5% quote?
    - (a) ✔ Below 5% — the coupons were reinvested at ever-lower rates than the quote assumed — *Correct. YTM's buried assumption is that coupons are reinvested at the YTM itself. A falling-rate decade breaks that assumption downward, so the realized compound return lands under the quote — even though the bond paid everything it promised.*
    - (b) Above 5% — falling rates always help bondholders — *Falling rates lift interim PRICES, but you held to maturity, so the bond redeemed at par regardless. What falling rates changed for you was reinvestment — and they changed it for the worse.*
    - (c) Exactly 5% — you held to maturity and were paid in full — *Full payment secures the promised CASH FLOWS, not the promised compound rate. The reinvestment leg is yours to manage, and the quote assumed you'd win it at 5%.*
    - (d) Can't say — realized return is unknowable in advance — *In advance, fair enough — but the question tells you the rate path. Given steadily falling rates, the direction of the reinvestment drag is determinate: below the quote.*

## 3. Lesson-layer design — DOCUMENTED (`docs/LESSON_LAYER_DESIGN.md`, verbatim)

**Status:** Canonical — ADR-004 Accepted 2026-07-11.
**Revision:** correction pass 1 (2026-07-11). Supersedes the first P0 draft.
**Peer document to:** `SECTOR_LAYER_DESIGN.md`. Governs `content/lessons/`, `content/paths/`, `content/assessments/`.
**Designed against:** the P0 read-only repository audit. Audit-derived facts are tagged **[AUDIT]**. Repo state: `main` @ `34c6a07` · 14 modules · G1–G313 · 615 nodes · 4,433 edges · strict 0/0 · `fixed-income` (asset-class, build order 11).
**Product track terminology:** P0 (this milestone: audit + lesson-layer architecture + authored FI pilot) → P1 (FI learning-loop implementation) → P2 (real-user pilot test) → **Gate G1** (evidence-based product decision). No new active-module migration after **M12** until G1.

#### Executive summary of design rulings

1. Lessons, paths, and assessment items form a **second content family** under `content/`, with their own schemas, loader, and validator checks — never touching `content/glossary/**` or `content/modules/**`.
2. **Two canons:** the graph owns financial truth; this family owns pedagogy. Everything references the graph **by ID only**; the drift test governs all authored copy.
3. **`teaches[]` accepts any canonical graph reference — global *or* node** (revised; §2). Load-bearing concepts are not all homed as globals, and a lesson must be able to name its actual subject.
4. **ID namespaces** are prefix-disjoint: `l-*`, `p-*`, `q-*` — avoiding `G*`, node IDs, and the reserved `A*` of the dormant activity schema **[AUDIT §1]**, which stays untouched.
5. **Six screen block types, hard ceiling:** `explanation`, `key_point`, `example`, `comparison`, `misconception`, `check`. Formula is a `key_point` field; application is an `example` role tag; the connection screen is **generated** from `connects[]`, never authored.
6. All V1 assessment items are **single-choice**, one correct option, an explanation on **every** option, mandatory `concept_ids[]`.
7. **The one-hop edge-reality rule** (§4) makes `connects[]` mechanically checkable against canonical content — decorative connections are a schema-level lie.
8. Lesson routes get their **own small `/learn` tree**, SSG'd from path files, never joining the ~928-page `/concepts` enumeration **[AUDIT obs 6]**.
9. Validation extends `pipeline/validate/validate.py` via a new `checks/lesson_checks.py`, following the observed sequential-call pattern **[AUDIT §4]**.
10. V1 learner behavior is fixed by a **minimal behavioral contract** (§8) so P1 invents nothing: no grading, no mastery, no gating beyond simple prerequisites.

---

#### 1. The five layers, mapped to this repo

| # | Layer | Location (actual) | Authority | Mutability | Validated by |
|---|---|---|---|---|---|
| 1 | Canonical knowledge graph | `content/glossary/globals.json`, `content/modules/{slug}/` (+ generated `graph/*`) | Financial truth | Append-only, M-track + ADRs | existing `validate.py --strict` |
| 2 | Canonical learning artifacts | `content/lessons/`, `content/paths/`, `content/assessments/` | Pedagogy | Authored freely, P-track | new `lesson_checks.py` |
| 3 | Generated / runtime presentation | connection screen, progress %, path duration, rendered blocks | — (recomputable) | n/a | n/a |
| 4 | Product configuration | `src/lib/lessons/` (loader), `app/learn/` (routes), renderers | App behavior | code review | `typecheck` + `build` |
| 5 | Learner state | localStorage (P1) → database (post-G1) | Runtime | runtime | n/a |

**[AUDIT obs 1]** No loader exists for layer 2 — P1 builds `src/lib/lessons/` analogous to `src/lib/graph/load.ts` (fs read at build, singleton store). **[AUDIT obs 3]** Types stay hand-maintained, mirroring the schemas; codegen is out of scope. **[AUDIT obs 5]** `getConceptOrNode` discriminates on `id.startsWith("G")`; the `l-`/`p-`/`q-` prefixes never collide with that branch and resolve only through the new loader.

##### File layout

```
content/
  lessons/       {lesson-id}.json                one file per lesson
  paths/         {path-id}.json                  one file per path
  assessments/   {lesson-id}.items.json          one file per lesson's items
```

Items are grouped per lesson so authoring and review stay atomic — an item is only ever reviewed alongside the lesson that uses it. Item IDs remain **globally unique** so deliberate cross-lesson reuse can be introduced later without renumbering; **V1 additionally requires** each lesson's checks to reference items from that lesson's own file (§7).

#### 2. The four reference fields — distinct, non-overlapping meanings

A **canonical graph reference** is either a global `G{n}` or a zone node `{slug}.z{zone}.{ordinal}`. One grammar, four uses:

| Field | Grammar | Means | Consumers |
|---|---|---|---|
| `teaches[]` (lesson) | global **or** node, ≥1 | The canonical concept(s) this lesson advances — its **subject** | drift review; mastery (future); misconception-pairing check |
| `draws_on[]` (lesson) | node only | Nodes consulted while authoring — the **fact-check trail** | node-change review; the one-hop anchor set |
| `connects[]` (lesson) | global only, ≥1 | Relationships surfaced on the **generated completion screen** | the learner-facing payoff; one-hop rule |
| `concept_ids[]` (item) | global **or** node, ≥1 | What the item **tests** | mastery (future); analytics event payload |

**Why `teaches[]` admits nodes** (correction, supersedes the globals-only first draft): pedagogically load-bearing concepts are not all homed as globals. Total Return lives at `fixed-income.z2.6` and has no global of its own; forcing that lesson to claim it teaches an adjacent global (`G265`, yield to maturity) would misattribute the mastery signal the field exists to carry and corrupt drift review. Accepting nodes costs nothing — the reference resolves, the review hook works, the mastery key is still a canonical entity. It grants the product layer **no** new power: it may not mint, re-home, or modify any graph entity.

`connects[]` stays **globals-only** because the completion screen offers the learner navigable *concepts*, and globals are the graph's concept currency.

#### 3. Lesson anatomy

5–8 screens, one primary idea per screen, 2–3 checks interleaved, 4–7 minutes (authoring rules; the schema's bounds are looser — pacing is editorial judgment, not a validity condition).

| Field | Required | Meaning |
|---|---|---|
| `id` | ✓ | `l-fi-duration` — stable, human-readable (§6) |
| `title` | ✓ | Learner-facing |
| `teaches[]` | ✓ | Subject (§2), unique items |
| `draws_on[]` | ✓ | Fact-check trail (§2), unique items; may be empty only if every `teaches` entry is a node |
| `estimated_minutes` | ✓ | Honest single number, shown on the path page |
| `screens[]` | ✓ | Ordered blocks (§4) |
| `checks[]` | ✓ | The lesson's item IDs **in screen order** — the tooling index, so analytics and future mastery never parse screens |
| `connects[]` | ✓ | Completion-screen payoff; one-hop rule (§4) |
| `status` | ✓ | `draft` \| `authored` \| `reviewed` \| `published` — **required**, never defaulted |

#### 4. Screen block types — the closed set of six

| Type | Fields | Notes |
|---|---|---|
| `explanation` | `heading?`, `body` | The teaching voice; one idea |
| `key_point` | `heading?`, `body`, `formula?` | The takeaway card; `formula` renders as the styled formula variant — **not** a seventh type |
| `example` | `heading?`, `body`, `role?` | Worked/practical instance; `role` turns it into an application screen — **not** a seventh type |
| `comparison` | `heading?`, `left{label,body}`, `right{label,body}`, `verdict?` | Two-column distinction card — the disambiguation workhorse |
| `misconception` | `myth`, `reality`, `why_it_matters?` | Names the confusion explicitly; a paired check must test it |
| `check` | `item` | References one `q-*` item; stem/options/feedback render from the item file |

The connection/completion screen is **generated** from `connects[]` (labels via the existing `resolveRefLabel`, links via `conceptHref` **[AUDIT §2]**) — authoring one is a schema violation.

##### The one-hop edge-reality rule (governs `connects[]`)

Every `connects[]` entry must be reachable in **one hop** from one of the lesson's `teaches[]` or `draws_on[]` entities, along a **real canonical edge**. The permitted edge kinds are exactly those the graph build emits **[AUDIT §1]**:

- **`references`** — a node's `connects_to[].ref`
- **`home_of`** — a node's `global_id`, and each entry of its `hosts_globals[]`
- **`disambiguates`** — a global's `disambiguate_with[]`

Formally, the lesson's **anchor set** is `teaches[] ∪ draws_on[]`, and for each anchor *a* the allowed neighborhood is:

- *a* is a **node** → `a.connects_to[].ref` ∪ `{a.global_id}` ∪ `a.hosts_globals[]`
- *a* is a **global** → `a.disambiguate_with[]` ∪ `{home_node(a)}` ∪ `home_node(a).connects_to[].ref`
  *(a global's graph relationships are carried by its home explainer node — this is the `home_of` edge traversed once, not an extra hop)*

Every `connects[]` entry must lie in the union of those neighborhoods. Computed **from canonical content directly**, so it has no dependency on `graph/*` being freshly regenerated.

**Mechanically enforceable:** whether the relationship *exists*. **Not mechanizable, and therefore an editorial review item:** whether the relationship is *pedagogically worth surfacing*. The check proves a connection is real; a human still decides it is worth showing. Decorative connections — real-but-pointless, or worse, invented — are forbidden by rule 6 of §5.

#### 5. Authoring rules — the two-canons checklist

Before any lesson merges, author and reviewer confirm:

1. **Facts flow one way.** Every definitional or numeric fact in the copy is expressible from the `teaches`/`draws_on` nodes. If a lesson needs a fact the graph lacks → defect/gap filing in `MIGRATION_DEFECTS.md`; never invent, never patch, never work around.
2. **The drift test, per screen:** *if the referenced node changed, would this text silently become wrong?* Paraphrase that the `teaches`/`draws_on` links make reviewable — yes. A hard-coded competing definition — forbidden.
3. **No re-homing by prose.** A lesson may mention a concept homed elsewhere only as that concept's home defines it.
4. **Authored, not derived.** Screens are written for a learner; node prose is the fact-checker, never the draft. A reader should never sense JSON underneath.
5. **Misconception blocks name the confusion explicitly**, and a check in the same lesson tests that exact confusion.
6. **`connects[]` entries are real and worth surfacing** — the one-hop rule proves the first; the reviewer judges the second.
7. **No absolutes the graph doesn't support.** "Always," "never," "identical," "riskless" get challenged at review: qualify for defaults, calls, restructurings, taxes, optionality, and liquidity wherever the canonical node does.

**Review procedure when a referenced node changes (M-track → P-track):** the milestone report lists changed graph IDs → grep `content/lessons|paths|assessments/` for those IDs (the reference fields make this mechanical) → every lesson whose `teaches`/`draws_on`/`connects` or item `concept_ids` hits a changed ID gets a human re-read against the new node text → outcome logged in `docs/LESSON_FEEDBACK.md`. Process, not schema — no review-tracking fields.

#### 6. ID conventions

| Family | Pattern | Example | Rationale |
|---|---|---|---|
| Lesson | `^l-[a-z0-9-]+$` | `l-fi-duration-vs-maturity` | module-abbrev + concept slug; path-independent (lessons are reusable across paths) |
| Path | `^p-[a-z0-9-]+$` | `p-fi-foundations` | |
| Item | `^q-[a-z0-9-]+-[0-9]{2}$` | `q-fi-duration-01` | lesson-slug base + counter; `q-` avoids the `A{n}` namespace the dormant activity schema reserves **[AUDIT §1]** |

Lowercase-kebab throughout (matching the module-slug convention). IDs are stable once merged; renaming means a new ID, never renumbering — the same append-only spirit as G-numbers, enforced by review rather than by validator in V1.

#### 7. Uniqueness and integrity policy (mirrored exactly in D3/D4)

- `status` is **required** on lessons, paths, and item files. Nothing relies on JSON Schema `default` to populate missing data.
- `teaches[]`, `draws_on[]`, `checks[]`, `connects[]`, `concept_ids[]`, `requires[]` are all **`uniqueItems: true`** — duplicates are never meaningful in any of them.
- **`draws_on[]` conditional invariant:** if any `teaches[]` entry is a global ID, `draws_on[]` must be non-empty; if every `teaches[]` entry is a node ID, an empty `draws_on[]` is permitted. Enforced by validator check V-4.
- A path may not list the **same lesson twice**.
- Item IDs are **globally unique** across `content/assessments/`.
- Option IDs are unique within an item, drawn contiguously from `a`, matching the option count.
- **Ordered equality:** the ordered list of item refs from a lesson's `check` screens must equal `checks[]` exactly — same items, same order, same length. Duplicates fail.
- **V1 item locality:** every ID in a lesson's `checks[]` must be defined in that lesson's own `{lesson-id}.items.json`.
- Exactly one option per item has `correct: true`; every option carries an `explanation`.
- Absent `content/lessons|paths|assessments/` directories are a **vacuous pass** — valid before P0 content is installed.

#### 8. The V1 behavioral contract (minimum, so P1 invents nothing)

No grading, no mastery thresholds, no review queues, no streaks, no accounts, no server state.

| Question | V1 answer |
|---|---|
| When is a lesson's prerequisite satisfied? | When **every** lesson in its path step's `requires[]` has a `completed_at` in local progress. A step with an empty `requires[]` is always available. |
| Can a locked lesson be opened directly? | **No.** Direct navigation to a locked lesson redirects to the path page, where it renders as locked. (Locking must mean something; the pilot measures ordered progression.) |
| When is a question attempt recorded? | On **submit** of a selected option — and on every subsequent retry, as an additional attempt. Selecting without submitting records nothing. |
| How does feedback work? | Immediately on submit: correct/incorrect state, the explanation for the option chosen, and — when wrong — the correct option's explanation as well. No score is shown. |
| Does a wrong answer block progression? | **No.** The learner may continue after seeing feedback. Retry is offered and optional; retries record additional attempts. Correctness is never required to advance. |
| What marks a lesson complete? | The learner advances past the final screen (reaching the generated completion screen) **and** every `check` screen in that lesson has ≥1 recorded attempt. Questions cannot be skipped; they can be answered wrongly. |
| What marks a path complete? | Every lesson listed in the path has a `completed_at`. |
| How does a learner resume? | Reopening an incomplete lesson restores at the highest screen index reached; previously answered checks render in their answered state with feedback visible. No prior progress → screen 0. |

#### 9. What P1 builds from this (one-sentence specs — the `content/` vs `src/` boundary)

Loader `src/lib/lessons/` mirroring `load.ts`; hand-written types mirroring the three schemas; route tree `app/learn/[pathId]/` + `app/learn/[pathId]/[lessonId]/` SSG'd from path files only; six block renderers plus one single-choice check renderer; the generated connection screen via `resolveRefLabel`/`conceptHref`; localStorage progress and the D5 event wrapper per §8. Everything authored is `content/`; everything rendered is `src/`.
