# NotebookLM research export — design note (2026-12-17)

## Intent

Produce the most faithful, transparent, research-ready representation of the existing knowledge graph for
Google NotebookLM (Gemini Notebook), so that the project's next phase — evaluating the graph against the
original literature and against the owner's vision of a mechanism-first, interconnected financial education —
starts from an accurate picture of what exists. NotebookLM must be able to tell **what was built** from **what
is wanted**.

## Goals

- Three introductory documents: `00` vision & research context, `01` architecture, `02` research questions.
- One self-contained file per module, plus glossary and perspective files covering the ten perspectives.
- Every statement labeled: DOCUMENTED, DERIVED, OWNER ACCOUNT, INFERRED, INTERPRETATION, AMBITION, MISSING.
- Provenance preserved; missing attribution shown as MISSING; no fabricated source relationships.
- Absence made visible (eight-dimension signals, ambition-domain check, Fed-hike trace, structural absences).

## Non-goals

- Changing canonical content (`content/`, `graph/`) or typing relationships in the graph itself.
- Using a language model to classify or summarize (output must be deterministic and auditable).
- Publishing verbatim source text (`raw_extractions/` is never opened; PDFs and filings are never read).

## Approaches considered

1. **Extend the July portable-knowledge exporter.** Reuses its loader, but its output (JSONL + many small
   files) targets machines, not a 50-source notebook.
2. **Hand-written documents.** Most readable, but unverifiable and stale on the next content change.
3. **New generator reusing the July loader, with authored templates for 00/02** *(chosen)*. Prose that only
   the owner can supply (vision, history, research agenda) lives in templates; every fact and count is
   computed and filled at build time; `--check` keeps the package honest.

## Design

- `pipeline/export/export_notebooklm_research_package.py` — builds 29 markdown sources + `_meta/`
  (manifest, upload guide) into `reports/notebooklm_research_package/`. Refuses to write inside canonical
  trees. `--check` compares bytes; `--source-root` reads another checkout.
- `pipeline/export/notebooklm_heuristics.py` — pure keyword heuristics (dimension signals, relation types for
  link notes, causal/mechanism/formula sentence candidates, inline-citation extraction, link-note parsing).
  All vocabularies are printed in `01` §12 so researchers can judge them.
- `pipeline/export/notebooklm_templates/` — authored `00` and `02` with `{{PLACEHOLDER}}` slots for computed
  facts; generation fails if any slot is unfilled.
- Package stamp is a content fingerprint (sha256 over `content/` and `graph/`, LF-normalized), not a git SHA,
  so commits that do not change knowledge do not make the package stale.

## Decisions made for the owner (review these)

- **Source budget:** 29 sources, leaving ~21 of NotebookLM's 50 free-plan slots for original books.
- **Committed output is generated from the main checkout** (`--source-root`), because the coverage class of
  four sector-dossier filings depends on locally kept, gitignored extract files. A fresh clone regenerates
  the same package except for those four classes.
- **Heuristic labels are leads, not facts.** Causal/mechanism/math candidates and relation types are labeled
  INFERRED with a banner; the ambition-domain → module mapping is labeled INTERPRETATION.
- **Fed +50 bp trace** reports two DERIVED tests: whether each step's vocabulary exists, and whether matched
  concepts are directly linked (step to step, and back to the rate shock).

## Left open

- Whether to type the graph's `references` edges canonically (causal / prerequisite / mathematical) — the
  INFERRED types in this package are a starting point for that decision, not a substitute.
