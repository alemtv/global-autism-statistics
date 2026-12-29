# Global Autism Statistics — Project Plan

**Version:** 1.2  
**Last updated:** 2026-12-29  
**Status:** Foundation baseline

## 1. Objective

Build a traceable, maintainable global dataset of official autism spectrum disorder (ASD) statistics and clearly distinguished authoritative estimates.

The project documents what each country measures, how it is measured, which populations and periods are covered, and where the evidence can be verified. It does not assume statistics from different countries are directly comparable.

## 2. Scope

- 193 United Nations Member States.
- The Holy See.
- The State of Palestine.
- Total: 195 country-level entries.
- Country key: ISO 3166-1 alpha-3 (ISO3).

Research domains:
- D01 — Prevalence (initial priority).
- D02 — Demographics.
- D03 — Diagnosis.
- D04 — Education.
- D05 — Healthcare.
- D06 — Mortality.
- D07 — Trends.

The detailed inclusion rules and indicator boundaries are defined in methodology/research_scope.md. Do not redefine them in country notes or scripts.

## 3. Evidence and research model

Keep four concepts separate:

1. **Source evidence class:** A, B or C assigned to qualifying national sources.
2. **Country evidence outcome:** D or E only after a documented search when no national ASD-specific statistic is identified; see source_classification.md.
3. **Research status:** progress of the search and assessment; see data_dictionary.md.
4. **Quality/comparability:** descriptive flags and comparison disposition; see quality_framework.md.

A country may have multiple A/B/C sources. D and E must not be used for incomplete research. A source may be academic/secondary while documenting an official dataset; preserve both the publication role and original data producer.

## 4. Research and data principles

1. Prefer primary sources from national statistical offices, ministries, public health agencies and official registries.
2. Use international organizations for harmonized or modeled estimates, clearly distinguished from national observations.
3. Preserve original source URL, title, publisher, data producer, publication date and access date.
4. Record indicator definition, numerator, denominator, population coverage, age range, geography, observation period and collection method where available.
5. Distinguish diagnosed prevalence, administrative counts, survey estimates, modeled estimates and service/school caseloads.
6. Do not treat general disability, intellectual disability, developmental disability or special-education counts as ASD statistics unless ASD is explicitly identifiable.
7. Preserve source values and units; normalization must not overwrite raw evidence.
8. Do not rank countries by prevalence before comparability has been assessed.
9. Record negative search results and unresolved questions so evidence gaps are auditable.
10. Keep personal or identifiable health data out of the repository. Store only public, aggregated evidence and metadata.

## 5. Repository architecture

- methodology/ — project scope, research procedure, evidence classification, data dictionary and quality framework.
- inventory/countries.csv — canonical country register and latest research status.
- inventory/sources.csv — source catalog.
- inventory/research_progress.csv — append-only search/review activity log.
- data/raw/ — immutable original files and extracts.
- data/processed/ — normalized intermediate data and transformations.
- data/validated/ — records passing documented validation.
- observations/ — seven domain-specific CSVs with a common schema.
- research/ — country-level research notes grouped by region.
- scripts/ — extraction, validation and analysis code.
- reports/ — reproducible regional, global and quality outputs.

The Data Dictionary is authoritative for CSV schemas. Do not add columns ad hoc; update the dictionary and all affected templates together.

## 6. Implementation roadmap

### Phase 1 — Project foundation

- [x] Create the public GitHub repository and initial documentation structure.
- [x] Define research scope and country coverage.
- [x] Define research methodology and source classification.
- [x] Define initial data dictionary and quality framework.
- [ ] Document license, contribution workflow and citation policy.

**Exit criteria:** project scope, operating procedure and governance are documented.

### Phase 2 — Data model and repository structure

- [x] Define country, source, research activity and observation entities.
- [x] Define controlled vocabularies and common observation schema.
- [x] Create initial CSV templates.
- [x] Separate raw, processed and validated data layers.
- [x] Seed the 195-entry country inventory with ISO3 identifiers.
- [ ] Independently validate the country inventory against the UN membership and ISO reference lists.
- [ ] Add automated schema validation.

**Exit criteria:** all templates match the Data Dictionary and pass automated structural checks; country identifiers are validated.

### Phase 3 — Global source discovery

- [ ] Identify national statistical, health, education and public health institutions.
- [ ] Record candidate sources with canonical URLs and provenance.
- [ ] Track search status independently from evidence classification.
- [ ] Pilot the search log on a geographically diverse sample.

**Exit criteria:** every country has a documented source-discovery status and reproducible search trail.

### Phase 4 — Country-level research

- [ ] Research countries systematically by region.
- [ ] Prioritize D01 prevalence evidence.
- [ ] Classify each located source and document limitations.
- [ ] Review evidence classifications before assigning D or E.

**Exit criteria:** each completed country assessment has a documented search, reviewed candidate sources, evidence classification where applicable and explicit unresolved gaps.

### Phase 5 — Data extraction and normalization

- [ ] Extract observations without changing source values.
- [ ] Normalize units, dates, age groups and geographic identifiers in separate fields.
- [ ] Preserve diagnostic definitions and source methodology.
- [ ] Link every observation to source records and source locators.

**Exit criteria:** every observation is traceable and has required metadata or explicit missingness.

### Phase 6 — Validation and quality assurance

- [ ] Validate schemas, ISO3 codes, required fields and data types.
- [ ] Check numerator/denominator consistency and unit conversions.
- [ ] Detect duplicate, conflicting and implausible records.
- [ ] Review source authority, representativeness and temporal coverage.
- [ ] Assign documented quality flags and comparability dispositions.

**Exit criteria:** automated checks pass; material limitations and unresolved conflicts are documented.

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

**Exit criteria:** reports can be traced to validated observations and sources.

### Phase 9 — Maintenance

- [ ] Define review intervals for sources and observations.
- [ ] Track source updates and changed definitions.
- [ ] Version datasets and document releases.
- [ ] Maintain a backlog of unresolved country and indicator gaps.

**Exit criteria:** updates are reproducible, reviewed and versioned.

## 7. Definition of done

The project is successful when:
- every country in scope has a documented research status;
- every observation has traceable provenance and a clear definition;
- raw evidence is preserved separately from normalized data;
- evidence classes and missingness are applied consistently;
- validation and analysis can be rerun from versioned inputs;
- published reports state limitations and do not overclaim comparability.
