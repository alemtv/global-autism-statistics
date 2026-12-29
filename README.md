# Global Autism Statistics

A research project to discover, document and analyze official autism spectrum disorder (ASD) statistics across 195 country-level entries.

## Project status

Foundation phase. The project plan and initial research scope are documented; country-level source discovery and data extraction are not yet complete.

## Start here

- [Project plan](PROJECT_PLAN.md)
- [Research scope](methodology/research_scope.md)
- [Research methodology](methodology/research_methodology.md)
- [Source classification](methodology/source_classification.md)
- [Data dictionary](methodology/data_dictionary.md)
- [Quality framework](methodology/quality_framework.md)

## Repository layout

- `methodology/` — scope, methods, definitions and quality rules.
- `inventory/` — country list, source catalog and research progress.
- `data/raw/` — immutable source extracts and original files.
- `data/processed/` — normalized intermediate datasets.
- `data/validated/` — reviewed datasets suitable for analysis.
- `observations/` — domain-specific observation tables.
- `research/` — country and regional research notes.
- `scripts/` — extraction, validation and analysis code.
- `reports/` — regional, global and data-quality outputs.

## Core principles

1. Preserve provenance for every observation.
2. Separate observed, administrative, survey-based and modeled statistics.
3. Never infer ASD-specific data from broader disability categories.
4. Keep raw source values separate from normalized values.
5. Document missingness and comparability limitations.
6. Do not rank countries before assessing comparability.

See [PROJECT_PLAN.md](PROJECT_PLAN.md) for the roadmap.
