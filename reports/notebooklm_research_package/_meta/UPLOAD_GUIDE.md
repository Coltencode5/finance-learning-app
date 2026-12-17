# Upload guide (not a NotebookLM source)

Corpus snapshot: content fingerprint `99ce2fb1fa12` · 15 modules · 322 shared concepts (globals) · 629 zone nodes · 4568 graph edges · exporter v1.0.0

Upload the **29 markdown files at the top level of this folder** as NotebookLM sources. Do not upload the `_meta/` folder. NotebookLM's free plan allows 50 sources per notebook (paid plans allow more), so this package leaves room for 21 original books from Google Drive in the same notebook.

Sources in this package:

- `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md`
- `01_KNOWLEDGE_GRAPH_ARCHITECTURE.md`
- `02_RESEARCH_QUESTIONS_AND_INVESTIGATION_FRAMEWORK.md`
- `10_MODULE_private-equity.md`
- `11_MODULE_private-credit.md`
- `12_MODULE_investment-banking.md`
- `13_MODULE_hedge-funds.md`
- `14_MODULE_asset-management.md`
- `15_MODULE_wealth-management.md`
- `16_MODULE_equity-research.md`
- `17_MODULE_venture-capital.md`
- `18_MODULE_real-estate.md`
- `19_MODULE_macro-economics.md`
- `20_MODULE_fixed-income.md`
- `21_MODULE_sector-financials.md`
- `22_MODULE_sector-information-technology.md`
- `23_MODULE_sector-energy.md`
- `24_MODULE_sector-consumer-discretionary.md`
- `30_GLOSSARY_SHARED_CONCEPTS.md`
- `31_PERSPECTIVE_01_DOMAIN_HIERARCHY.md`
- `32_PERSPECTIVE_02_CONCEPTUAL_DEPENDENCIES.md`
- `33_PERSPECTIVE_CROSS_DOMAIN_CONNECTIONS.md`
- `34_PERSPECTIVE_03_09_CAUSAL_AND_TRANSMISSION.md`
- `35_PERSPECTIVE_04_05_MECHANISMS_AND_MATHEMATICS.md`
- `36_PERSPECTIVE_06_PROFESSIONAL_APPLICATIONS.md`
- `37_PERSPECTIVE_07_LEARNING_PROGRESSION.md`
- `38_PERSPECTIVE_08_SOURCE_COVERAGE_AND_PROVENANCE.md`
- `39_PERSPECTIVE_10_KNOWLEDGE_GAPS_REGISTER.md`
- `40_FIXED_INCOME_PILOT_LESSONS_AND_ASSESSMENTS.md`

Suggested selections are listed in `00_PROJECT_VISION_AND_RESEARCH_CONTEXT.md` §15.

Regenerate with `python pipeline/export/export_notebooklm_research_package.py` and verify with `--check`. The coverage classes of some dossier sources depend on locally kept, gitignored source extracts (`raw_extractions/`; 68 files were present when this package was built). Run from a checkout that has them, or pass `--source-root <that checkout>`, to reproduce the package exactly.
