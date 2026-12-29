# Data Dictionary

**Version:** 1.1  
**Status:** Initial working standard  
**Scope:** Logical model and CSV contracts for the initial research phase.

This document is the authoritative definition of repository CSV fields. If a CSV header and this dictionary disagree, treat the dictionary as intended design and update the CSV template before adding data.

## 1. Entity model

The repository separates five entities:

1. Country — one row per country-level entry in scope.
2. Research activity — one row per search or review activity; append-only history.
3. Source — one row per identifiable publication, dataset, registry or source endpoint.
4. Observation — one row per statistic, indicator, population/geography and observation period.
5. Raw asset — an original downloaded file or captured extract, linked to a source.

A source can support multiple observations. An observation can cite multiple sources in its notes or be represented as multiple source-linked records when provenance differs. Do not duplicate source metadata into every observation.

## 2. Controlled vocabularies

### 2.1 Research status

Use one of:

- not_started — no research activity recorded.
- in_progress — active search or assessment is underway.
- sources_found — candidate sources have been located but not all have been assessed.
- assessed — the planned search and candidate-source assessment have been completed; findings and gaps are documented.
- no_source_found_after_search — documented search completed, no qualifying candidate source found.
- blocked_or_inaccessible — potentially relevant evidence exists but could not be assessed.

Research status is not an evidence class. Do not infer E from not_started, in_progress or blocked_or_inaccessible.

### 2.2 Evidence classes

- Source records: A, B or C only.
- Country evidence summary: A, B, C (multiple allowed); or country-level outcome D or E.
- Never use D or E in sources.csv.evidence_class.

### 2.3 Measurement type

Use one of:

- administrative
- survey
- surveillance
- modeled
- service_caseload
- school_caseload
- cohort
- other

Use the closest defensible value; explain ambiguity in notes.

### 2.4 Missingness

For unknown scalar values, use an empty CSV field (null). Do not use zero, N/A, unknown or - as numeric placeholders. Explain important missingness in limitations, notes or extraction_notes. A true measured zero must be recorded as numeric zero with source evidence.

## 3. CSV contracts

### 3.1 inventory/countries.csv

One row per country-level entry (195 rows expected).

| Field | Meaning |
|---|---|
| iso3 | ISO 3166-1 alpha-3 identifier; unique primary key |
| country_name | Project display name |
| scope_status | in_scope for the defined 195 entries |
| research_status | Controlled research status from section 2.1 |
| evidence_classes | Country evidence summary; semicolon-separated A/B/C or single D/E; blank until assessed |
| last_reviewed | Last country-level assessment date, ISO YYYY-MM-DD |
| notes | Jurisdiction, naming or assessment notes |

Do not add territories outside the approved 195-entry scope without a scope decision.

### 3.2 inventory/sources.csv

One row per source.

| Field | Meaning |
|---|---|
| source_id | Stable unique source identifier |
| iso3 | Country primarily covered by the source |
| title | Original title |
| publisher | Publishing institution or platform |
| data_producer | Actual data-producing institution, if different or identifiable |
| url | Canonical source or dataset URL |
| publication_date | Publication/release date, ISO date if known |
| accessed_date | Date source was accessed, ISO date |
| evidence_class | A, B or C only |
| source_type | Measurement/source type from section 2.3 |
| primary_secondary | primary or secondary |
| publisher_type | Government, public agency, intergovernmental, academic, NGO or other |
| geographic_coverage | national, subnational, selected_sites or unknown |
| language | Original language or language code |
| download_format | CSV, XLSX, PDF, API, HTML, other or blank |
| checksum | Optional checksum for a downloaded raw asset |
| notes | Scope, limitations, access and provenance notes |

If a source is international modeled data rather than a national A–C source, record it in the source inventory with evidence_class blank and explain its modeled/international role in source_type and notes. Country-level D is assigned separately.

### 3.3 inventory/research_progress.csv

Append-only activity log; multiple rows per country are expected.

| Field | Meaning |
|---|---|
| research_activity_id | Stable unique activity identifier |
| iso3 | Country code |
| review_date | Date of search/review |
| researcher | Researcher or process identifier |
| activity_type | search, source_assessment, extraction, validation or follow_up |
| institution_or_portal | Institution, repository or portal checked |
| search_terms | Terms or search approach used |
| filters | Date range, filters or scope restrictions |
| outcome | Sources found, no result, inaccessible, assessed, etc. |
| source_ids | Semicolon-separated source IDs, if applicable |
| notes | Evidence, exclusions and limitations |
| next_action | Concrete next step |

The current country-level status remains in countries.csv; do not overwrite the activity log when status changes.

### 3.4 Observation files

All seven files under observations/ use the same schema and field order:

observation_id,source_id,iso3,domain,indicator,indicator_definition,value,unit,numerator,denominator,population,age_group,sex,gender,geography,period_start,period_end,period_label,diagnostic_definition,measurement_type,uncertainty,lower_bound,upper_bound,education_level,service_type,mortality_basis,source_locator,limitations,extraction_notes

| Field | Meaning |
|---|---|
| observation_id | Stable unique observation identifier |
| source_id | Source record supporting this row |
| iso3 | Country code |
| domain | D01–D07; must match the file |
| indicator | Concise indicator name |
| indicator_definition | Operational meaning, including denominator/age basis if relevant |
| value | Value exactly as reported in the source; normalization belongs in processed data |
| unit | Count, percent, per_1000, per_10000, per_100000, years, etc.; preserve original unit in extraction notes if normalized |
| numerator | Numerator, if reported |
| denominator | Denominator, if reported |
| population | Population represented (general population, diagnosed people, students, service users, cohort, etc.) |
| age_group | Age band or age definition as reported |
| sex | Sex variable as reported by source; never relabel as gender |
| gender | Gender variable only when source explicitly measures/reports gender |
| geography | National, region or named subnational geography |
| period_start, period_end | Observation period boundaries, ISO dates where the source provides sufficient precision |
| period_label | Original period wording, for example 2020, 2019–2021 or school year 2021/22; preserves source precision and calendar conventions |
| diagnostic_definition | ICD/DSM version or operational case definition |
| measurement_type | Controlled measurement type from section 2.3 |
| uncertainty | Reported confidence interval, standard error or uncertainty description |
| lower_bound, upper_bound | Numeric bounds when separately reported |
| education_level | Education level or stage, where relevant |
| service_type | Healthcare/service category, where relevant |
| mortality_basis | Underlying cause, contributing cause, mortality among identified autistic people, life expectancy method, etc. |
| source_locator | Page, table, figure, sheet, API field or section locator |
| limitations | Known limitations and comparability caveats |
| extraction_notes | Original wording, conversion notes and analyst notes |

The observations/*.csv files are the structured extraction register: value and unit are the original source-reported values. Publication date belongs in inventory/sources.csv and is not duplicated in observation rows. period_label preserves source-reported time wording when exact date boundaries are unavailable. Do not normalize these fields in place. Store normalized values in data/processed/ with a documented transformation and link back to source_id and observation_id.\n\nDo not populate irrelevant domain-specific fields merely to avoid blanks. Leave them empty.

Domain/file mapping:
- prevalence.csv → D01
- demographics.csv → D02
- diagnosis.csv → D03
- education.csv → D04
- healthcare.csv → D05
- mortality.csv → D06
- trends.csv → D07

### 3.5 Raw asset metadata

For every downloaded raw file, preserve the original file and record at minimum source ID, original filename, source URL, access date, checksum and media type. A small adjacent README.md or manifest may be used until a dedicated asset manifest is introduced.

## 4. Identifier conventions

Use stable, non-semantic IDs that are not derived from row position alone. Initial suggested formats:

- Source: SRC-<ISO3>-0001
- Observation: OBS-<ISO3>-<DOMAIN>-0001
- Research activity: ACT-<ISO3>-0001

IDs must remain stable after sorting or inserting records. Do not reuse retired IDs.

## 5. General data rules

- UTF-8 encoding; comma-delimited CSV; one header row; LF line endings.
- Dates use ISO YYYY-MM-DD where the source provides sufficient precision.
- Do not invent a day or month for year-only data; preserve year precision in notes or use an explicitly documented convention.
- Preserve the original value and unit in the observation register. Processed outputs must retain a link to the original observation and document any conversion.
- Do not calculate rates without a defensible numerator, denominator and matching population/time coverage.
- Do not conflate diagnosis counts, prevalence, school counts, service caseloads and modeled estimates.
- Do not silently deduplicate conflicting observations.
- Every observation must link to a source record and a precise source locator where available.
