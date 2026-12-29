# Global Autism Statistics

A reproducible research project to discover, document and analyze autism spectrum disorder (ASD) statistics across 195 country-level entries.

## Project status

**Foundation baseline prepared.** The repository contains the initial research standards, aligned CSV templates and a seeded 195-entry country inventory. Country-level ASD source discovery and statistical extraction have not yet started.

## Start here

Read these documents in order before adding research data:

1. [Project plan](PROJECT_PLAN.md) — phases, responsibilities and definition of done.
2. [Research scope](methodology/research_scope.md) — countries, domains and inclusion rules.
3. [Research methodology](methodology/research_methodology.md) — repeatable country search and extraction procedure.
4. [Source classification](methodology/source_classification.md) — A–E evidence classification.
5. [Data dictionary](methodology/data_dictionary.md) — authoritative CSV schemas and controlled vocabularies.
6. [Quality framework](methodology/quality_framework.md) — validation and comparability rules.
7. [Country research note template](research/COUNTRY_RESEARCH_TEMPLATE.md) — standard country-level research record.
8. [Contributing guide](CONTRIBUTING.md) — contribution and data-handling rules.

## First working session

1. Synchronize the repository locally: git pull origin main.
2. Review inventory/countries.csv and verify the country names/ISO3 identifiers.
3. Choose a small, geographically diverse pilot set before scaling research.
4. For each pilot country, record searches in inventory/research_progress.csv and sources in inventory/sources.csv.
5. Extract only well-defined observations into the matching domain CSV under observations/ (prevalence.csv, demographics.csv, diagnosis.csv, education.csv, healthcare.csv, mortality.csv or trends.csv).
6. Keep downloaded original source files in data/raw/ and preserve their provenance.
7. Do not mark a country D or E until the documented search requirements are met.

## Repository layout

- methodology/ — scope, procedures, source classification, data definitions and quality rules.
- inventory/ — canonical country list, source catalog and append-only research activity log.
- data/raw/ — immutable public source files and captured extracts.
- data/processed/ — normalized intermediate datasets and reproducible transformations.
- data/validated/ — records that passed documented validation.
- observations/ — domain-specific observation tables using one common schema.
- research/ — country and regional research notes.
- scripts/ — extraction, validation and analysis code.
- reports/ — regional, global and data-quality outputs.

## Core principles

1. Every observation must be traceable to a source and a source locator.
2. Separate national observations, administrative counts, survey estimates, modeled estimates and service/school caseloads.
3. Never infer ASD-specific data from broader disability categories.
4. Preserve raw source values and files; transformations belong in processed data.
5. Keep research status, evidence class, quality flags and comparability disposition separate.
6. Missing data is not zero.
7. Do not rank countries before assessing comparability.
8. Store only public aggregated evidence and metadata; never commit personal or identifiable health data.

## Data conventions

- CSV: UTF-8, comma-delimited, one header row.
- Country key: ISO 3166-1 alpha-3 (ISO3).
- Dates: ISO YYYY-MM-DD when precision is available.
- Unknown values: empty fields, not numeric zero.
- Source evidence class: A/B/C only.
- Country evidence outcome: A/B/C, D or E according to the classification rules.
- Research status: controlled vocabulary in the Data Dictionary.

See [PROJECT_PLAN.md](PROJECT_PLAN.md) for the full roadmap and operating sequence.
