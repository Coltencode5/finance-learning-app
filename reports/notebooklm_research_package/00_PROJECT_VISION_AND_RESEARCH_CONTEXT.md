# 00 — Project Vision and Research Context

**Package:** finance-learning-app knowledge graph — NotebookLM research export
**Corpus snapshot:** content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

This is the introductory source for a research package that makes the finance-learning-app knowledge graph readable outside its software. It explains **why the project exists, what it is trying to achieve, how the existing knowledge infrastructure was built, where the learner-facing product fell short, and what this research initiative should investigate**.

Read this document for *intent and context*. Read `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` for *what was actually built*. Read `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md` for *what to investigate*. The vision in this document describes goals. It must never be read as a description of knowledge the graph already contains.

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

## 1. What this project is — DOCUMENTED / DERIVED

finance-learning-app is a financial education project built on a shared **knowledge graph**: a structured, validated, JSON-encoded map of financial concepts and the relationships between them, plus a small learner-facing web application that reads that graph. In the repository the graph is called the "finance-graph" content platform.

Verified against the repository at export time (DERIVED — counted by the exporter, not copied from status documents):

| Item | Count | Notes |
|---|---|---|
| Active modules | 15 | 1 asset-class, 1 core-concept, 9 role, 4 sector-layer1 |
| Shared concepts (globals) | 322 | G1–G322, append-only; each has exactly one home node |
| Zone nodes (learning nodes) | 629 | five zones per module |
| Graph edges | 4568 | 40 disambiguates, 353 home_of, 4175 references |
| Authored lessons | 10 | Fixed Income pilot only |
| Learning paths | 1 | p-fi-foundations |
| Assessment items | 21 | attached to the pilot lessons |

The modules, in the order they were built:

| Build order | Module | Slug | Kind | Nodes | Globals homed | File |
|---|---|---|---|---|---|---|
| 1 | Private Equity | `private-equity` | role | 105 | G1–G57 (57) | `10_MODULE_private-equity.md` |
| 2 | Private Credit | `private-credit` | role | 78 | G58–G82 (25) | `11_MODULE_private-credit.md` |
| 3 | Investment Banking | `investment-banking` | role | 53 | G83–G105 (23) | `12_MODULE_investment-banking.md` |
| 4 | Hedge Funds | `hedge-funds` | role | 40 | G106–G136 (31) | `13_MODULE_hedge-funds.md` |
| 5 | Asset Management | `asset-management` | role | 38 | G137–G158 (22) | `14_MODULE_asset-management.md` |
| 6 | Wealth Management | `wealth-management` | role | 35 | G159–G181 (23) | `15_MODULE_wealth-management.md` |
| 7 | Equity Research | `equity-research` | role | 43 | G182–G200 (19) | `16_MODULE_equity-research.md` |
| 8 | Venture Capital | `venture-capital` | role | 43 | G201–G216 (16) | `17_MODULE_venture-capital.md` |
| 9 | Real Estate | `real-estate` | role | 43 | G217–G235 (19) | `18_MODULE_real-estate.md` |
| 10 | Macro & Economics | `macro-economics` | core-concept | 51 | G236–G263 (28) | `19_MODULE_macro-economics.md` |
| 11 | Fixed Income | `fixed-income` | asset-class | 51 | G264–G285 (22) | `20_MODULE_fixed-income.md` |
| 12 | Financials (Sector) | `sector-financials` | sector-layer1 | 11 | G286–G292 (7) | `21_MODULE_sector-financials.md` |
| 13 | Information Technology (Sector) | `sector-information-technology` | sector-layer1 | 11 | G293–G303 (11) | `22_MODULE_sector-information-technology.md` |
| 14 | Energy (Sector) | `sector-energy` | sector-layer1 | 13 | G304–G313 (10) | `23_MODULE_sector-energy.md` |
| 15 | Consumer Discretionary (Sector) | `sector-consumer-discretionary` | sector-layer1 | 14 | G314–G322 (9) | `24_MODULE_sector-consumer-discretionary.md` |

The figures above are the **current verified state**. Earlier status documents may quote different figures from earlier milestones; where they differ, the counted figures above are authoritative for this snapshot.

---

## 2. The original product vision — AMBITION

The long-term ambition is an exceptionally comprehensive, interconnected, intuitive and practically applicable financial education platform. The original shorthand was **"Duolingo meets Bloomberg."**

**From Duolingo** the product should capture: structured learning progression; interactive participation; intuitive navigation; observable intellectual progress; personalized learning pathways; continuous reinforcement; increasing levels of difficulty; immediate and meaningful feedback; low barriers to beginning a session; an experience that encourages consistent engagement.

**From Bloomberg** it should capture: professional financial depth; real-world market relevance; interconnected financial information; institutional-quality analytical thinking; access to increasingly granular information; relationships between markets, companies and economic variables; practical financial investigation; the ability to explore unfamiliar subjects independently; the development of professional financial judgment.

**From educational creators such as 3Blue1Brown and Kurzgesagt** it should capture: intuition before technical complexity; visual explanations of abstract relationships; progressive construction of mental models; explanations that show *why* something works; making complicated systems feel understandable; curiosity-driven exploration; gradual introduction of mathematical formalism; prediction, experimentation and discovery.

The objective is to combine these into one coherent educational ecosystem that can take someone from limited financial knowledge toward sophisticated professional financial reasoning. Over time it should serve complete beginners, university students, aspiring finance professionals, practicing analysts, experienced investors, and people seeking institutional-level expertise.

---

## 3. The educational problem being addressed — AMBITION / INTERPRETATION

Financial education is fragmented across textbooks, university courses, professional certifications, technical training, financial publications, investment research, online courses, databases and individual professional experience. Each resource may explain its own subject well. The learner is left to build the relationships *between* subjects alone.

Someone can know how to calculate a DCF, bond duration, a leverage ratio, or a private-equity return, and still be unable to explain how those subjects interact inside the financial system. A learner may memorize that rising rates generally lower the price of an existing fixed-rate bond. Can that learner independently explain:

- why the relationship exists, and which interest rate matters;
- how market participants establish that rate;
- why different bonds respond differently, and how duration and convexity describe that sensitivity;
- how inflation expectations and changes in credit risk complicate the relationship;
- how the same development affects corporate borrowing costs, capital-structure decisions and equity valuations;
- how leveraged-buyout economics change and how institutional investors might reposition;
- what observable market information would support those conclusions, and when the original prediction could be wrong?

The educational opportunity is to help learners build this **interconnected understanding**, so they can reason through unfamiliar financial situations from an organized foundation. The knowledge graph is the infrastructure intended to make that possible.

---

## 4. The intellectual objective of the knowledge graph — AMBITION

The aim is a comprehensive representation of financial knowledge **and the relationships that give it meaning**. Finance is treated as interconnected systems operating at several levels of abstraction. The broader ambition spans subjects including: individual and corporate financial decisions; financial accounting and statement analysis; corporate finance and capital allocation; financial institutions and instruments; capital and money markets; banking, central banking, monetary and fiscal policy; macroeconomics and international economics; global financial infrastructure and market microstructure; fixed income, public equities, derivatives, foreign exchange, commodities and alternative investments; private equity, private credit, investment banking and capital-markets origination; asset management, portfolio construction and risk management; financial modeling, valuation, quantitative research, econometrics, probability and statistics; behavioral finance; financial regulation; industry-specific analysis; and investment research and decision-making.

**This list is the ambition, not a coverage claim.** Many of these subjects have no dedicated module in the current graph (see `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md`, which checks each against the repository).

For every meaningful concept, the project ultimately wants to be able to answer 25 questions: what it is; why it exists; what economic problem it addresses; the underlying principles; prerequisite knowledge; how it works mechanically; how it can be represented mathematically; the assumptions that representation requires; who uses it; what incentives influence those participants; what determines its behavior; what it influences; what influences it; how it interacts with other systems; how it can be observed in the real world; what data is needed to investigate it; how it is applied professionally; what decisions it informs; its limitations; when conventional reasoning breaks down; common misconceptions; how it unlocks more advanced knowledge; how different authoritative sources explain it; where those sources agree or disagree; and how to tell whether someone genuinely understands it.

The existing graph answers only a fraction of these questions for any given concept. **Making that distinction observable and researchable is part of the purpose of this export.** `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md` maps each question to where (if anywhere) the repository stores an answer.

---

## 5. How the knowledge infrastructure was developed — DOCUMENTED

The graph was built in milestones through a disciplined pipeline:

1. **Literature-grounded node maps.** Each module was first designed as a long-form markdown "node map", written from a library of financial books, textbooks, filings and practitioner sources. A node map defines the module's five zones, its learning nodes, the shared concepts it contributes, and the reasoning behind each connection. These maps are preserved, frozen, in `legacy/markdown/`.
2. **Migration to canonical JSON.** The maps were migrated into schema-validated JSON (`content/`), which became the **single source of truth** (ADR-001). Derived artifacts — the graph file, indexes, health reports — are regenerated from it and never hand-edited.
3. **A shared glossary as the spine.** Concepts used across modules are "globals" (G1, G2, …), each with exactly one home node. Other modules link back to that home rather than re-teaching the concept.
4. **Validation as a correctness gate.** A strict validator enforces schema, ID, reference and structural rules before any change is accepted.
5. **Research dossiers for sector modules.** The four sector modules were built from research dossiers (`research_dossiers/`) that record which sources were processed, extraction quality, chapter maps and concept inventories.
6. **A lesson layer and a learner-facing pilot.** A separate presentation layer (ADR-004) turns graph knowledge into lessons, paths and assessments without changing the graph. A ten-lesson Fixed Income pilot was authored, and a minimal Next.js app shipped it to a public URL.

Milestone history as recorded in the repository's status documents (DOCUMENTED, quoted):

**Content (architecture) track** — from `PROJECT_STATUS.md`:

| # | Module | Slug | Kind | build_order | Nodes | Globals | Status |
|---|---|---|---|---|---|---|---|
| 1–9 | Role modules (PE → RE) | various | role | 1–9 | 478 | G1–G235 | complete |
| 6 | Macro & Economics | macro-economics | core-concept | 10 | 51 | G236–G263 | complete |
| 7 | Fixed Income | fixed-income | asset-class | 11 | 51 | G264–G285 | complete |
| 8 | Sector Layer Prep | — | prep | — | — | — | complete |
| 9 | Financials (Sector) | sector-financials | sector-layer1 | 12 | 11 | G286–G292 | complete |
| 10 | Information Technology (Sector) | sector-information-technology | sector-layer1 | 13 | 11 | G293–G303 | complete |
| 11 | Energy (Sector) | sector-energy | sector-layer1 | 14 | 13 | G304–G313 | complete |
| **12** | **Consumer Discretionary (Sector)** | **sector-consumer-discretionary** | **sector-layer1** | **15** | **14** | **G314–G322** | **complete** |

**Product track** — from `PRODUCT_STATUS.md` (Status:** P1 complete — P2 next):

| Milestone | Status | Date | Notes |
|---|---|---|---|
| P0 | complete | 2026-07-11 | ADR-004 accepted; lesson/path/assessment canon installed; validator checks installed; Fixed Income pilot authored |
| P1 | complete | 2026-07-13 | Fixed Income learning loop shipped; 10-lesson phone journey completed successfully by owner; local progress/resume, locking/unlocking, assessment feedback, completion, PostHog wrapper, and Vercel production deployment installed |
| P2 | next | — | Real-user pilot with 10–20 target learners; governed by the G1 evidence gate |

---

## 6. Where previous educational implementation fell short — OWNER ACCOUNT

*The statements in this section come from the project owner's own assessment (December 2026). They are not yet backed by learner data in the repository: the planned real-user pilot (P2, 10–20 learners) is listed as "next" in `PRODUCT_STATUS.md`, and no pilot findings memo exists. Treat them as hypotheses to test.*

The project succeeded at **organizing** substantial financial knowledge, but the first learner-facing experience struggled to turn that knowledge into meaningful intellectual development. Concerns identified:

- questions that assessed superficial recognition, with excessive reliance on multiple-choice questions and predictable question structures;
- text-heavy explanations with limited visual intuition;
- insufficient opportunities for independent reasoning, and explanations that revealed answers before encouraging discovery;
- weak connections between abstract concepts and practical situations, and inadequate exploration of *why* financial relationships exist;
- limited opportunities to manipulate financial variables;
- insufficient diagnosis of learner misconceptions, and limited differentiation between memorization and understanding;
- inadequate integration of cross-domain relationships;
- generic lesson experiences with insufficient adaptation to a learner's existing knowledge;
- a disconnect between the sophistication of the knowledge infrastructure and the sophistication of the educational experience.

**Illustration.** An initial lesson might explain why bond prices fall when market yields rise, show a numerical example, summarize the conclusion, and ask the learner to pick the correct relationship. A more effective experience might let the learner own a bond with a fixed coupon, watch competing bonds appear at higher yields, try to sell their bond, predict what another investor would pay, and gradually discover the economic logic behind the mathematics.

**The central distinction:** a knowledge graph can establish *that* two concepts are related. An educational system must determine *how a human being can discover, understand, retain, apply and transfer* that relationship.

Repository evidence about the pilot's current shape (DERIVED — counted from `content/lessons/` and `content/assessments/`; see `40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md`):

- 10 lessons in one path, 74 screens in total (22 explanation, 21 check, 14 key_point, 10 example, 4 misconception, 3 comparison).
- Screen types form a closed set defined by the lesson-layer design; none of them lets the learner manipulate a variable or enter a free response.
- 21 assessment items, all multiple-choice (21 with 4 options); 21 of 21 have exactly one correct option. Item types as labeled by their authors: 6 scenario, 5 cause-effect, 5 comparison, 3 directional-reasoning, 2 formula-interpretation.
- Every wrong option carries an authored explanation, and 4 screens are dedicated misconception screens (myth → reality → why it matters).
- The items assess 22 distinct concepts; estimated lesson time 5–7 minutes.
- No learner data: no pilot results or findings memo exist in the repository.

---

## 7. The new strategic direction — AMBITION

Before committing to another major round of app development, the project is **independently investigating and evaluating the existing knowledge infrastructure**. Google NotebookLM, Gemini, Claude, ChatGPT and software-engineering agents are used as complementary parts of one research, curriculum and product process.

**NotebookLM** serves as the exploratory research environment: visualizing the knowledge architecture; generating hierarchical and thematic mind maps; investigating individual branches and the relationships between otherwise separate subjects; interrogating individual concepts and their dependencies; finding unexplained relationships and knowledge gaps; evaluating the relative depth of subjects; examining curriculum sequencing; investigating misconceptions; comparing the graph against the original literature; exploring alternative organizations of financial knowledge; and forming hypotheses for more effective educational experiences.

**Gemini and other language models** will then use these materials for financial research, curriculum architecture, lesson development, pedagogical experimentation, visual explanation, exercise design, misconception identification, assessment design, real-world application development, and independent quality assurance.

The resulting research will inform the next generation of the application's knowledge architecture, teaching system, interface and learning experience. **This export is the bridge** between the software repository and that research environment.

---

## 8. The relationship with the original financial literature — AMBITION / DERIVED

The graph was developed from a substantial collection of financial books, textbooks, publications and other resources, many held separately in Google Drive. Those originals are expected to be added to the same NotebookLM research environment, which makes it possible to compare **what the literature contains** with **what the graph captured**.

Keep three bodies of knowledge distinct:

- **A — Existing encoded knowledge:** everything explicitly in the repository (concepts, definitions, modules, nodes, relationships, metadata, explanations). In this package that is the material labeled DOCUMENTED or DERIVED.
- **B — Original source knowledge:** everything in the original literature, including material that was omitted, simplified, misread or insufficiently connected during extraction.
- **C — Research and improvement opportunities:** everything discovered later through investigation, source comparison, professional-application research and evaluation of the architecture.

What the repository can and cannot say about provenance (DERIVED):

- The structured `source_refs` field is populated on **0 of 629** nodes, and module-level `sources` lists hold 0 entries. Structured, machine-readable attribution is therefore **MISSING**.
- **86 of 629** nodes cite a book inline in their text (e.g. "Parameswaran Ch. 1"), concentrated in: Private Equity 2/105, Asset Management 6/38, Equity Research 13/43, Venture Capital 2/43, Real Estate 1/43, Macro & Economics 3/51, Fixed Income 45/51, Financials (Sector) 8/11, Information Technology (Sector) 3/11, Energy (Sector) 1/13, Consumer Discretionary (Sector) 2/14.
- **11** modules have an original node map (`legacy/markdown/`) whose introduction names the sources the module was built from (quoted in each module file).
- **4** sector modules have research dossiers cataloguing **47** sources, each rated by the evidence of extraction depth: 34 deep, 7 partial, 4 metadata_only, 1 citation_only, 1 unknown.
- No document records that any book was read in full, and no node records which passage of which source supports which claim.
- Verbatim source extracts kept locally for copyright reasons (`raw_extractions/`) are **not** included in this package; only the fact that they exist is used.

**Rule:** never assume that a textbook was the source of a concept without evidence in the repository. Where attribution is missing, this package says so explicitly. See `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`.

---

## 9. The dimensions of financial understanding — AMBITION (evaluation framework)

The eventual product should help learners investigate any financial subject through eight dimensions. They are also the yardstick for judging how complete and useful the graph is.

1. **Purpose** — Why does this concept, instrument, market or institution exist? What economic problem does it solve? What would happen without it?
2. **Architecture** — Who participates? What are their objectives, incentives, constraints, responsibilities and relationships? How is the system organized?
3. **Mechanics** — How does it actually work? What transactions occur, where does money move, and how do assets, liabilities, cash flows, ownership and contractual obligations change?
4. **Pricing and valuation** — What determines its economic value, price, yield, spread, return or cost? Which assumptions drive that valuation?
5. **Relationships** — How does it interact with other concepts, instruments, institutions and markets? Which relationships are direct, indirect, conditional or reciprocal?
6. **Observation** — How can someone see it operating in the real world? Which data, indicators, statements, prices, disclosures or publications would they examine?
7. **Transmission** — What happens when something changes? How does the change propagate, who benefits, who loses, and what second-order consequences emerge?
8. **Investigation** — How would someone research an unfamiliar development involving it? What questions, evidence and competing explanations matter, and what would invalidate the first conclusion?

Many areas of the graph are likely to hold substantial descriptive knowledge but thinner mechanical, observational or investigative knowledge. **Do not invent content to satisfy the framework — make absence visible.** Each module file and `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md` carry a disclosed, heuristic signal for each dimension.

---

## 10. Perspectives for exploring the graph — AMBITION / DERIVED

The same financial ecosystem should be explorable from several complementary perspectives. Do not force the whole graph into one tree if that would destroy meaningful relationships. The table shows which file serves each perspective and **how strongly the repository supports it**:

| Perspective | File | Repository support |
|---|---|---|
| 1 Domain hierarchy | `31_PERSPECTIVE_01_DOMAIN_HIERARCHY.md` | Strong: explicit module → zone → node structure |
| 2 Conceptual dependencies | `32_PERSPECTIVE_02_CONCEPTUAL_DEPENDENCIES.md` | Partial: zone order, back-links to homed concepts, and an experimental (non-canonical) prerequisite derivation; no typed prerequisite edges |
| 3 Causal relationships | `34_PERSPECTIVE_03_09_CAUSAL_AND_TRANSMISSION.md` | Weak: no typed causal edges; candidates INFERRED from authored text |
| 4 Financial mechanisms | `35_PERSPECTIVE_04_05_MECHANISMS_AND_MATHEMATICS.md` | Weak: no typed edges; candidates INFERRED from authored text |
| 5 Mathematical relationships | `35_PERSPECTIVE_04_05_MECHANISMS_AND_MATHEMATICS.md` | Weak: no typed edges; formula sentences and quantitative vocabulary INFERRED from authored text |
| 6 Professional applications | `36_PERSPECTIVE_06_PROFESSIONAL_APPLICATIONS.md` | Partial: nine role modules reference shared concepts; `real_world_layer` on a minority of nodes |
| 7 Learning progression | `37_PERSPECTIVE_07_LEARNING_PROGRESSION.md` | Partial: zone order within modules; one authored learning path (Fixed Income pilot) |
| 8 Source coverage | `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md` | Partial: sector dossiers + inline citations + original node-map source notes; structured `source_refs` are empty |
| 9 Real-world transmission | `34_PERSPECTIVE_03_09_CAUSAL_AND_TRANSMISSION.md` | Weak: assembled from cross-module links and INFERRED causal sentences |
| 10 Knowledge gaps | `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md` | Partial: structured gaps on some nodes, defect register, and structural absence checks |

**Important:** the repository's graph has only three explicit relationship types: `references`, `home_of` and `disambiguates`. It has **no typed causal, prerequisite, mathematical or transmission edges**. Those perspectives are assembled from the connection rationales and explanatory text authors wrote, and are labeled INFERRED wherever a type was assigned by keyword matching.

**A horizontal example.** A traditional curriculum puts interest rates in one chapter. In finance they touch central banking, inflation, monetary policy, growth, Treasury and money markets, bank funding, mortgages, corporate borrowing, bond valuation, DCF and equity valuation, private equity and private credit, FX, derivatives, portfolio construction, consumer spending, government debt sustainability and financial stability. The graph should let a researcher trace that role across the whole system. `33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md` shows where rate concepts actually appear today.

---

## 11. Keeping existing knowledge and proposed improvements separate — INTERPRETATION (working rules)

- Anything labeled **DOCUMENTED** or **DERIVED** describes the repository as it is. It is body A.
- Anything labeled **AMBITION** or **OWNER ACCOUNT** describes intent or opinion. It is not evidence that knowledge exists.
- Anything labeled **INFERRED** is a machine-generated lead. Verify it against the quoted text before relying on it.
- Proposals made during research belong to body C. Record them as proposals, with the evidence that motivated them, and never write them back as if they were part of the existing graph.
- When a researcher and the repository disagree, record the disagreement rather than silently "fixing" the export. The repository changes only through its own validated pipeline.

---

## 12. The kind of interconnected reasoning the product should enable — AMBITION (illustration)

Imagine a learner meets this hypothetical: **the Federal Reserve unexpectedly raises its policy rate by 50 basis points.** A sufficiently developed knowledge infrastructure should eventually help them investigate: why the Fed made the decision; how it is implemented; what changes in overnight funding markets; how expectations move the Treasury yield curve and why maturities respond differently; how existing fixed-rate bonds and floating-rate debt are affected; how corporate interest expense, interest coverage, borrowing capacity and refinancing risk change; how credit spreads might respond; how the cost of capital and DCF valuations change; how private-equity deal economics change; how bank profitability, FX and consumer behavior may respond; how portfolio managers might adjust risk; which indicators would confirm these developments; and which assumptions could make the predictions fail.

This is **not a predetermined causal chain**. Outcomes depend on expectations, positioning, market conditions, institutional behavior, contractual structures and time horizons. Being able to represent those qualifications is part of sophisticated understanding. `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md` §8 traces each step through the existing graph and marks the steps it cannot yet support.

---

## 13. Ultimate educational objectives — AMBITION

- Learners develop **interconnected, transferable understanding**, not isolated facts.
- Learners can **reason through unfamiliar financial situations**: form a view, find evidence, weigh competing explanations, and know what would prove them wrong.
- The experience combines **structured progression and engagement** (Duolingo), **professional depth and real-world relevance** (Bloomberg), and **intuition-first, visual, discovery-based explanation** (3Blue1Brown, Kurzgesagt).
- Progress is measured by **demonstrated capability**, not lessons completed.

---

## 14. Major research questions — summary

The full agenda is in `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md`. The headline questions:

1. What does the graph actually contain, and how well is it organized? Does a mind map of the module files reproduce a sensible map of finance?
2. Which important concepts appear in the literature but are absent from the graph? Which are present but oversimplified, duplicated under other names, or outdated?
3. Which relationships are implied by the literature but missing as connections, especially causal, mechanical, mathematical and transmission relationships the graph does not type?
4. For each of the eight dimensions, where is the graph strong and where is it thin?
5. Which areas of finance get disproportionately little attention relative to their importance, and what would a professional consider essential but missing?
6. Which additional textbooks, papers, regulatory publications, datasets or institutional sources would most improve coverage?
7. How could the graph support a learning experience built on discovery, prediction, manipulation of variables and misconception diagnosis, rather than recognition questions?

---

## 15. How to read the rest of this package

| File | What it contains |
|---|---|
| `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md` | Intent: vision, history, owner account of limitations, research context |
| `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` | What was built: data model, relationship types, design rules, validation, provenance |
| `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md` | Research agenda: questions, dimensions, literature comparison, worked investigations |
| `10_MODULE_private-equity.md` | Module: Private Equity — self-contained context + every node |
| `11_MODULE_private-credit.md` | Module: Private Credit — self-contained context + every node |
| `12_MODULE_investment-banking.md` | Module: Investment Banking — self-contained context + every node |
| `13_MODULE_hedge-funds.md` | Module: Hedge Funds — self-contained context + every node |
| `14_MODULE_asset-management.md` | Module: Asset Management — self-contained context + every node |
| `15_MODULE_wealth-management.md` | Module: Wealth Management — self-contained context + every node |
| `16_MODULE_equity-research.md` | Module: Equity Research — self-contained context + every node |
| `17_MODULE_venture-capital.md` | Module: Venture Capital — self-contained context + every node |
| `18_MODULE_real-estate.md` | Module: Real Estate — self-contained context + every node |
| `19_MODULE_macro-economics.md` | Module: Macro & Economics — self-contained context + every node |
| `20_MODULE_fixed-income.md` | Module: Fixed Income — self-contained context + every node |
| `21_MODULE_sector-financials.md` | Module: Financials (Sector) — self-contained context + every node |
| `22_MODULE_sector-information-technology.md` | Module: Information Technology (Sector) — self-contained context + every node |
| `23_MODULE_sector-energy.md` | Module: Energy (Sector) — self-contained context + every node |
| `24_MODULE_sector-consumer-discretionary.md` | Module: Consumer Discretionary (Sector) — self-contained context + every node |
| `30_GLOSSARY_SHARED_CONCEPTS.md` | Glossary of all shared concepts (globals), grouped by home module |
| `31_PERSPECTIVE_01_DOMAIN_HIERARCHY.md` | Perspective 1: domain hierarchy outline (best for mind maps) |
| `32_PERSPECTIVE_02_CONCEPTUAL_DEPENDENCIES.md` | Perspective 2: conceptual dependencies (module, concept and experimental node level) |
| `33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md` | Horizontal view: concepts shared across modules, rate concepts, disambiguation pairs |
| `34_PERSPECTIVE_03_09_CAUSAL_AND_TRANSMISSION.md` | Perspectives 3 & 9: causal and transmission candidates (INFERRED) |
| `35_PERSPECTIVE_04_05_MECHANISMS_AND_MATHEMATICS.md` | Perspectives 4 & 5: mechanism and mathematics candidates (INFERRED) |
| `36_PERSPECTIVE_06_PROFESSIONAL_APPLICATIONS.md` | Perspective 6: professional applications across role modules |
| `37_PERSPECTIVE_07_LEARNING_PROGRESSION.md` | Perspective 7: learning progression and the pilot path |
| `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md` | Perspective 8: source coverage and provenance |
| `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md` | Perspective 10: knowledge gaps register and dimension signals |
| `40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md` | The Fixed Income pilot: lesson design rules, all lessons, all assessment items |

**Source-selection recipes for NotebookLM** (select only these sources before asking):

- **Mind map of what has been built:** `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md`, `31_PERSPECTIVE_01_DOMAIN_HIERARCHY.md`, and the module files (`10`–`24`). Leave out 00 and 02, so the map reflects existing knowledge rather than the vision.
- **One branch in depth:** the relevant module file(s), `30_GLOSSARY_SHARED_CONCEPTS.md`, and `33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md`.
- **Does the graph fulfil the vision?** `00`, `02`, `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md`, and the module files.
- **Literature comparison:** a module file, `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`, and the original books for that module from Google Drive.
- **Teaching redesign:** `00`, `02`, `40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md`, and the Fixed Income module file.
