# Research Methodology

**Version:** 1.1  
**Last updated:** 2026-12-29  
**Status:** Initial working standard

## 1. Purpose and relationship to other documents

This document defines how country-level research is conducted and recorded. It operationalizes the scope in [Research Scope](research_scope.md).

Use the other methodology documents for their specific responsibilities:

- [Source Classification](source_classification.md): definitions and application of evidence classes A–E.
- [Data Dictionary](data_dictionary.md): field definitions and data structures.
- [Quality Framework](quality_framework.md): validation, quality dimensions and comparability flags.

Do not duplicate those definitions here. If a procedure conflicts with the approved project scope, the scope takes precedence and the discrepancy must be resolved explicitly.

## 2. Unit of research and separation of records

The primary research unit is a country-level evidence assessment. Within it, maintain separate records for:

1. Research activity: what was searched, when, by whom or by which process, and with what result.
2. Source: the publication, dataset, registry, portal or institution that provides evidence.
3. Observation: one specific statistic for an indicator, population, geography and period.

A source may support multiple observations. An observation must link to at least one source record. Do not treat a country research status as a property of an individual observation.

## 3. Country search protocol

For every country, follow a consistent search sequence:

1. Identify the national statistical office and official statistics portal.
2. Identify relevant health ministries, public health agencies and national health or disability registries.
3. Identify education ministries and official education statistics.
4. Identify government-funded surveillance programs and research institutions.
5. Search international organizations for harmonized or modeled ASD estimates.
6. Search peer-reviewed literature for references to official datasets, national surveys and relevant methodology.

Search using the country's official language(s) where practical, as well as English. Use combinations of terms for autism/ASD with prevalence, statistics, registry, survey, diagnosis, education, healthcare and mortality. Adapt terminology to the country's diagnostic and administrative context.

For each search activity, record enough detail to reproduce or meaningfully repeat it: date, institution or portal, query/approach, filters or period where relevant, and outcome. A search-engine result alone is not evidence; open and assess the underlying source whenever possible.

## 4. Candidate source assessment

Before extracting statistics, assess each candidate source:

- Provenance: actual data producer, publisher and any intermediary publication.
- Authority: official, publicly funded, academic or other; primary or secondary.
- ASD specificity: whether autism/ASD is explicitly identifiable in the data.
- Indicator meaning: prevalence, diagnosis count, service caseload, education count, modeled estimate or another measure.
- Coverage: national or subnational; population, age and sex coverage.
- Representativeness: census, population register, probability sample, convenience sample, service population or unknown.
- Case definition: diagnostic criteria, coding system and version, where available.
- Ascertainment: how cases were identified and data collected.
- Time: observation period, publication date and update frequency.
- Statistical detail: numerator, denominator, uncertainty and weighting, where available.
- Access: stable URL, downloadable format, API and access restrictions.

Do not assume that a source is nationally representative because it is published by a national institution. Do not assume that an official publication contains original data; identify the original producer where possible.

## 5. Source classification and research status

Apply evidence classes A–E according to [Source Classification](source_classification.md). Apply the classification at the appropriate source/evidence level and preserve the possibility that multiple classes apply to one country.

Track research progress separately. Suggested country-level statuses:

- not_started
- in_progress
- sources_found
- assessed
- no_source_found_after_search
- blocked_or_inaccessible

Use no_source_found_after_search only when the documented search protocol has been completed to a reasonable standard. Use blocked_or_inaccessible when potentially relevant material exists but cannot be assessed. Neither status should be silently converted into evidence class E.

Record negative findings, including the institutions and source locations checked. A lack of search results is not proof that no data exists.

## 6. Data extraction

Extract only statistics whose meaning and source context can be described.

For every candidate observation, capture as available:

- country and ISO3;
- domain and indicator;
- reported value and original unit;
- numerator and denominator;
- population, age and sex/gender coverage;
- geographic coverage and representativeness;
- observation period and publication date;
- diagnostic definition and case ascertainment;
- source type (administrative, survey, modeled, service/school caseload or other);
- uncertainty or confidence interval;
- source reference, page/table/figure and relevant notes.

Preserve the original wording and value. Record unavailable fields as unknown or not reported; do not infer them from context without a documented, defensible derivation.

A diagnosis count over a period is not automatically prevalence. A school or service count is not a population estimate. A modeled estimate must remain distinguishable from directly observed or administratively recorded data.

## 7. Normalization and transformation

Perform normalization only in the processed data layer. Keep raw source material immutable.

- Normalize country identifiers to ISO3 and dates to the project's agreed representation.
- Standardize indicator names and units only where the conversion is valid and documented.
- Retain the original value, unit and definition alongside normalized values.
- Document formulas, assumptions, conversion factors and code version for every derived value.
- Do not calculate rates without a defensible numerator, denominator and matching population/time coverage.
- Do not pool or directly compare observations with materially different definitions, populations or ascertainment methods.
- Never replace missing values with zero.

If the source reports multiple estimates or revisions, retain their distinct periods or versions and explain any selection rule used for analysis.

## 8. Search log and provenance

Each country research log should include:

- country and ISO3;
- review date;
- institution, portal or database checked;
- search terms or search approach;
- date range or filters, if used;
- candidate sources found and sources assessed;
- result and reason for exclusion, where applicable;
- unresolved questions, access barriers and next action;
- researcher or process identifier, where applicable.

For each source, preserve a stable source URL and, where possible, a direct link to the dataset or document. Record access date. For PDF or tabular sources, capture page, table, figure or sheet references sufficient to locate the extracted statistic.

## 9. Validation and review

Before an observation is promoted to the validated layer, check at minimum:

1. ASD is explicitly identifiable.
2. The indicator and unit are correctly interpreted.
3. The country, population and geographic coverage are clear or explicitly marked unknown.
4. The observation period is distinguished from publication date.
5. Numerator and denominator are consistent, where applicable.
6. Original values and source references are preserved.
7. Any transformation is reproducible.
8. Known limitations and comparability issues are recorded.

Flag contradictions, implausible values, duplicate records and ambiguous definitions for review. Do not silently resolve conflicting sources. Apply the detailed checks and quality labels in [Quality Framework](quality_framework.md).

## 10. Pilot, change control and completion

Pilot the protocol on a geographically diverse sample of countries before scaling. Review search coverage, extraction effort, ambiguous indicator definitions and recurring data gaps. Update this document when the procedure changes and record the reason and date.

A country assessment is not complete merely because one source was found. Completion requires a documented search, assessment of relevant candidate sources, a clear research status, recorded evidence classes where applicable, and explicit unresolved gaps.
