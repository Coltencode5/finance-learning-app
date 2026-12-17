# 00 — Project Vision and Research Context

**Package:** finance-learning-app knowledge graph — NotebookLM research export
**Corpus snapshot:** {{EXPORT_STAMP}}

This is the introductory source for a research package that makes the finance-learning-app knowledge graph readable outside its software. It explains **why the project exists, what it is trying to achieve, how the existing knowledge infrastructure was built, where the learner-facing product fell short, and what this research initiative should investigate**.

Read this document for *intent and context*. Read `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md` for *what was actually built*. Read `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md` for *what to investigate*. The vision in this document describes goals. It must never be read as a description of knowledge the graph already contains.

{{LABEL_LEGEND}}

---

## 1. What this project is — DOCUMENTED / DERIVED

finance-learning-app is a financial education project built on a shared **knowledge graph**: a structured, validated, JSON-encoded map of financial concepts and the relationships between them, plus a small learner-facing web application that reads that graph. In the repository the graph is called the "finance-graph" content platform.

Verified against the repository at export time (DERIVED — counted by the exporter, not copied from status documents):

{{CORPUS_FACTS_TABLE}}

The modules, in the order they were built:

{{MODULE_TABLE}}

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

{{MILESTONE_HISTORY}}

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

{{PILOT_FACTS}}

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

{{PROVENANCE_FACTS}}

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

{{PERSPECTIVE_SUPPORT_TABLE}}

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

{{FILE_MAP}}

**Source-selection recipes for NotebookLM** (select only these sources before asking):

- **Mind map of what has been built:** `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md`, `31_PERSPECTIVE_01_DOMAIN_HIERARCHY.md`, and the module files (`10`–`24`). Leave out 00 and 02, so the map reflects existing knowledge rather than the vision.
- **One branch in depth:** the relevant module file(s), `30_GLOSSARY_SHARED_CONCEPTS.md`, and `33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md`.
- **Does the graph fulfil the vision?** `00`, `02`, `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md`, and the module files.
- **Literature comparison:** a module file, `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`, and the original books for that module from Google Drive.
- **Teaching redesign:** `00`, `02`, `40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md`, and the Fixed Income module file.
