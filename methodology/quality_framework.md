# Quality Framework

**Version:** 1.1  
**Status:** Initial working standard

## 1. Purpose

Assess source quality, observation quality and cross-country comparability separately. Do not collapse them into one unexplained score. Evidence class A–E is not a quality score.

## 2. Assessment dimensions

Record an assessment and supporting notes for each relevant dimension:

1. Authority and provenance — who produced the data, who published it, and can the chain be verified?
2. ASD specificity — is autism/ASD explicitly identifiable in the underlying data?
3. Indicator validity — does the statistic measure the stated construct (prevalence, diagnosis, service use, mortality, etc.)?
4. Coverage — national, subnational, selected sites or a specific service/school population?
5. Representativeness — census/register coverage, probability sample, administrative coverage, cohort or convenience sample?
6. Definition and ascertainment — diagnostic criteria, coding system/version and case identification method?
7. Time — is the observation period clear and suitable for the intended analysis?
8. Denominator — is the reference population defined and aligned to the numerator, geography and period?
9. Statistical uncertainty — are confidence intervals, standard errors, weighting or other uncertainty measures reported where relevant?
10. Reproducibility — can the observation be located and independently checked in the source?

## 3. Quality flags

Use zero or more descriptive flags. These flags are non-exclusive and should be justified in notes.

- nationally_representative
- national_administrative_coverage
- subnational_only
- selected_population
- administrative_case_count
- survey_self_report
- survey_proxy_report
- diagnostic_definition_unclear
- denominator_missing
- period_unclear
- age_coverage_limited
- sex_gender_definition_unclear
- modeled_estimate
- source_inaccessible
- source_secondary_only
- not_directly_comparable
- conflicting_sources
- uncertainty_not_reported

Do not infer nationally_representative from a national publisher name. It must be supported by the study design or coverage description.

## 4. Validation layers

### 4.1 Structural validation

- CSV headers match Data Dictionary exactly.
- IDs are present and unique.
- ISO3 codes exist in the country inventory.
- Domain value matches the observation file.
- Controlled vocabularies are respected.
- Dates and numeric fields parse correctly.

### 4.2 Semantic validation

- ASD is explicitly identifiable.
- Indicator meaning and unit match the source.
- Numerator and denominator are appropriate and compatible, where applicable.
- Population, age, sex/gender and geography are represented accurately.
- Observation period is distinct from publication date.
- Measurement type is correctly assigned.
- Mortality basis is explicit for D06 observations.
- Original values and source locator are preserved.
- Any transformation is documented and reproducible.

### 4.3 Plausibility and consistency

- Numeric values are finite and within defensible bounds for their units.
- Counts and denominators are non-negative.
- Numerator does not exceed denominator where the indicator logically requires this; exceptions require explanation.
- Percentages and rates are checked against unit scale and denominator.
- Age bands and periods are valid and non-contradictory.
- Duplicates and conflicting values are flagged, not silently deleted.
- A true zero is distinguished from missing data.

Automated plausibility checks identify records for review; they do not prove a statistic is wrong.

## 5. Comparability assessment

Before comparing countries or producing rankings, assess at minimum:

- case definition and diagnostic system;
- case ascertainment and underdiagnosis/identification effects;
- population and age coverage;
- sex/gender variable definitions;
- denominator and population reference year;
- survey wording, proxy reporting, sampling and weighting;
- administrative system coverage and eligibility;
- geography and representativeness;
- observation period and publication lag;
- measurement type (administrative, survey, modeled, service/school caseload).

Use one of these comparison dispositions:

- comparable_within_defined_scope
- conditionally_comparable
- not_directly_comparable
- not_assessed

State the scope and rationale. Similar units alone do not make two observations comparable. Do not publish league tables or country rankings unless the comparison criteria, exclusions and uncertainty are explicit.

## 6. Promotion between data layers

- Raw: unmodified source files and captured extracts; no analytical corrections.
- Processed: normalized and transformed data with reproducible scripts and retained raw values.
- Validated: records that passed structural and semantic checks and have been reviewed for material limitations.

A validation pass does not imply cross-country comparability. Keep validation status and comparability disposition separate.

## 7. Validation report

Every validation run should record:

- run date and time;
- script name, version and commit;
- input file paths and checksums where applicable;
- number of records checked;
- errors, warnings and records requiring manual review;
- outcome and unresolved limitations.

Never silently discard invalid or conflicting records. Preserve the failed record and document the correction or exclusion decision.
