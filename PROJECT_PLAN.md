# Global Autism Statistics — Project Plan

**Version:** 1.0  
**Last updated:** 2026-12-29  
**Status:** Foundation

## 1. Project objective

Build a traceable, maintainable global dataset of official autism spectrum disorder (ASD) statistics and clearly distinguished authoritative estimates.

The project will document what each country measures, how it measures it, which populations and periods are covered, and where the underlying evidence can be verified. It will not assume that statistics from different countries are directly comparable.

## 2. Geographic scope

The initial country inventory covers:

- 193 United Nations member states;
- the Holy See;
- the State of Palestine.

**Total: 195 country-level entries.**

Use ISO 3166-1 alpha-3 codes as stable country identifiers. Document any exceptional territorial or jurisdictional treatment explicitly.

## 3. Research domains

| ID | Domain | Examples of indicators |
|---|---|---|
| D01 | Prevalence | Diagnosed ASD prevalence, survey-based prevalence, age-specific prevalence |
| D02 | Demographics | Age and sex distribution, population characteristics |
| D03 | Diagnosis | Diagnoses, age at diagnosis, diagnostic pathways |
| D04 | Education | ASD identification and support in education systems |
| D05 | Healthcare | Service use, treatment and support access |
| D06 | Mortality | Mortality statistics where ASD is explicitly identified and methodology is clear |
| D07 | Trends | Changes over time, repeated surveys and administrative series |

D01 (prevalence) is the first research priority. Other domains should be added only when reliable, explicitly ASD-specific evidence is available.

## 4. Source classification

Classify evidence at the source level. A country may have multiple source types.

- **A — National administrative data or register:** national diagnosis, health, disability or other administrative system with an explicit ASD indicator.
- **B — Nationally representative official survey:** an official population survey that explicitly identifies ASD and documents its method.
- **C — Official subnational, school or service data:** official evidence that is not nationally representative.
- **D — International modeled estimates only:** modeled estimates from an international organization, without an identified national ASD-specific statistic.
- **E — No reliable official ASD-specific statistic found:** use only after a documented search has been completed.

Do not classify a country as E merely because it has not yet been researched. Track research status separately from evidence classification.

## 5. Research principles

1. Prefer primary sources from national statistical offices, ministries, public health agencies and official registries.
2. Use international organizations for harmonized or modeled estimates, clearly distinguished from national observations.
3. Preserve the original source URL, title, publisher, publication date and access date.
4. Record the indicator definition, numerator, denominator, population coverage, age range, geography, observation period and collection method whenever available.
5. Distinguish diagnosed prevalence, administrative counts, survey estimates and modeled estimates. Never merge them into one undifferentiated measure.
6. Do not treat general disability, developmental disability or special-education counts as ASD statistics unless ASD is explicitly identifiable.
7. Preserve source values and units. Normalization must not overwrite raw evidence.
8. Do not rank countries by prevalence until comparability limitations have been assessed and documented.
9. Record negative search results and unresolved questions so that evidence gaps are auditable.
10. Keep personal or identifiable health data out of the repository. Store only public, aggregated evidence and metadata.

## 6. Implementation roadmap

### Phase 1 — Project foundation

- [x] Confirm GitHub repository and local repository relationship.
- [ ] Add project plan and research methodology documents.
- [ ] Define repository conventions, contribution workflow and licensing.
- [ ] Establish a reproducible research log.

**Exit criteria:** repository structure and research rules are documented.

### Phase 2 — Data model and repository structure

- [ ] Define country, source, observation and research-progress schemas.
- [ ] Define controlled vocabularies for indicators, evidence classes, methods and population coverage.
- [ ] Create initial CSV templates and a data dictionary.
- [ ] Separate raw, processed and validated data.

**Exit criteria:** schemas are documented and machine-readable templates pass basic validation.

### Phase 3 — Global source discovery

- [ ] Create the 195-entry country inventory.
- [ ] Identify national statistical, health and education institutions for each country.
- [ ] Record candidate sources and source URLs.
- [ ] Track research status independently from evidence classification.

**Exit criteria:** every country has an inventory record and a transparent research status.

### Phase 4 — Country-level research

- [ ] Research countries systematically by region.
- [ ] Prioritize D01 prevalence evidence.
- [ ] Classify each located source and document its limitations.
- [ ] Record search date, queries or institutions checked, and unresolved gaps.
- [ ] Review evidence classifications before assigning D or E.

**Exit criteria:** each country has a documented evidence assessment, including explicit unknown or incomplete status where appropriate.

### Phase 5 — Data extraction and normalization

- [ ] Extract observations without changing source values.
- [ ] Normalize units, dates, age groups and geographic identifiers in separate fields.
- [ ] Preserve diagnostic definitions and source methodology.
- [ ] Link every observation to one or more source records.

**Exit criteria:** every published observation is traceable to its source and has the required metadata or an explicit missing-value reason.

### Phase 6 — Validation and quality assurance

- [ ] Validate schemas, ISO codes, required fields and data types.
- [ ] Check numerator/denominator consistency and unit conversions.
- [ ] Detect duplicate, conflicting and implausible records.
- [ ] Review source authority, representativeness and temporal coverage.
- [ ] Assign documented quality flags; do not silently discard conflicts.

**Exit criteria:** automated checks pass and material limitations are documented.

### Phase 7 — Analysis

- [ ] Produce descriptive summaries by region and evidence type.
- [ ] Analyze time series only where definitions and methods are sufficiently stable.
- [ ] Separate national observations from modeled estimates.
- [ ] Explain missingness, coverage bias and comparability constraints.

**Exit criteria:** analyses are reproducible and do not imply unsupported cross-country comparability.

### Phase 8 — Visualization and reporting

- [ ] Publish a global evidence-coverage overview.
- [ ] Visualize prevalence only with clear source and comparability labels.
- [ ] Publish country profiles and methodological notes.
- [ ] Include limitations and data provenance in every report.

**Exit criteria:** reports can be independently traced to validated observations and sources.

### Phase 9 — Maintenance

- [ ] Define review intervals for sources and observations.
- [ ] Track source updates and changed definitions.
- [ ] Version datasets and document releases.
- [ ] Maintain a backlog of unresolved country and indicator gaps.

**Exit criteria:** updates are reproducible, reviewed and versioned.

## 7. Initial repository layout

```text
global-autism-statistics/
├── README.md
├── PROJECT_PLAN.md
├── methodology/
│   ├── research_scope.md
│   ├── research_methodology.md
│   ├── source_classification.md
│   ├── data_dictionary.md
│   └── quality_framework.md
├── inventory/
│   ├── countries.csv
│   ├── sources.csv
│   └── research_progress.csv
├── data/
│   ├── raw/
│   ├── processed/
│   └── validated/
├── observations/
│   ├── prevalence.csv
│   ├── demographics.csv
│   ├── diagnosis.csv
│   ├── education.csv
│   ├── healthcare.csv
│   ├── mortality.csv
│   └── trends.csv
├── research/
│   ├── africa/
│   ├── asia/
│   ├── europe/
│   ├── north_america/
│   ├── south_america/
│   └── oceania/
├── scripts/
│   ├── extraction/
│   ├── validation/
│   └── analysis/
└── reports/
    ├── regional/
    ├── global/
    └── data_quality/
```

This is a target structure, not a requirement to create every directory immediately. Add files when their schemas and purpose are defined.

## 8. Core data entities

At minimum, the data model should distinguish:

- **Country:** ISO3 code, canonical name and relevant jurisdiction notes.
- **Source:** publisher, title, URL, source type, publication date, access date and source classification.
- **Observation:** indicator, value, unit, numerator, denominator, population, age range, sex, geography and observation period.
- **Methodology:** diagnostic definition, case ascertainment, sampling or administrative method, representativeness and limitations.
- **Research status:** status, last reviewed date, researcher notes and next action.

A source may support multiple observations; an observation may require multiple source references. Avoid embedding source metadata redundantly in every observation.

## 9. Quality and comparability rules

Every observation should be assessed for:

- **Authority:** who produced the evidence?
- **Specificity:** does it explicitly measure ASD?
- **Coverage:** national, subnational or selected population?
- **Representativeness:** population-based, administrative coverage or selected sample?
- **Definition:** which diagnostic criteria or operational definition were used?
- **Time:** what period does the observation describe?
- **Denominator:** is the population at risk or reference population defined?
- **Reproducibility:** can the value and method be verified from the cited source?

Use explicit missingness states (for example: not searched, searched/no source found, source inaccessible, data not published, not applicable). Do not encode all missing values as zero or as evidence class E.

## 10. Immediate next steps

1. Add the research scope and source-classification documents.
2. Define the CSV schemas and data dictionary before collecting large volumes of observations.
3. Generate and validate the 195-country inventory.
4. Pilot the research workflow on a small, diverse set of countries before scaling it globally.
5. Review the pilot and refine the methodology before full country-by-country research.

## 11. Definition of done

The project is successful when:

- every country in scope has a documented research status;
- every observation has traceable provenance and clear definitions;
- raw evidence is preserved separately from normalized data;
- evidence classes and missingness are applied consistently;
- validation and analysis can be rerun from versioned inputs;
- published reports state limitations and do not overclaim comparability.
