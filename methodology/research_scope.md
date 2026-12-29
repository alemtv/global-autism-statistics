# Research Scope

**Version:** 1.0  
**Last updated:** 2026-12-29  
**Status:** Approved baseline

## 1. Objective

Build a traceable, maintainable global dataset of official autism spectrum disorder (ASD) statistics and clearly distinguished authoritative estimates.

The project records what each country measures, how it is measured, which populations and periods are covered, and where the evidence can be verified. It does not assume that statistics from different countries are directly comparable.

## 2. Geographic scope

The initial inventory covers 195 country-level entries:

- 193 United Nations member states;
- the Holy See;
- the State of Palestine.

Use ISO 3166-1 alpha-3 (ISO3) codes as stable identifiers. Any exceptional territorial or jurisdictional treatment must be documented explicitly.

## 3. Statistical domains

| ID | Domain | Scope |
|---|---|---|
| D01 | Prevalence | Diagnosed ASD prevalence, survey-based prevalence and age-specific prevalence |
| D02 | Demographics | Age and sex distribution and other population characteristics |
| D03 | Diagnosis | Diagnoses, age at diagnosis and diagnostic pathways |
| D04 | Education | ASD identification and support in education systems |
| D05 | Healthcare | Healthcare access, service use, treatment and support |
| D06 | Mortality | Mortality where ASD is explicitly identified and methodology is clear |
| D07 | Trends | Changes over time and repeated surveys or administrative series |

D01 (prevalence) is the initial priority. Other domains are included when reliable, explicitly ASD-specific evidence is available.

## 4. What qualifies as an ASD statistic

A statistic qualifies when the source explicitly identifies autism, autism spectrum disorder, or a clearly equivalent diagnostic category.

Do not treat general disability, intellectual disability, developmental disability or special-education counts as ASD statistics unless ASD can be explicitly identified in the source.

For every observation, distinguish the statistical concept:
- diagnosed prevalence;
- administrative count or register-based rate;
- survey-based prevalence;
- modeled estimate;
- service or education caseload.

These concepts must not be merged into one undifferentiated measure.

## 5. Source classification

Classify sources individually. A country may have multiple source classes.

| Class | Definition |
|---|---|
| A | National administrative data or register with an explicit ASD indicator |
| B | Nationally representative official survey with an explicit ASD indicator |
| C | Official subnational, school or service data that is not nationally representative |
| D | International modeled estimates only; no identified national ASD-specific statistic |
| E | No reliable official ASD-specific statistic found after a documented search |

Important rules:
- A, B and C describe evidence types and may coexist within one country.
- Record all applicable source classes; do not force each country into only one class.
- D is appropriate only when the available ASD-specific evidence is modeled international data and no national ASD-specific statistic has been identified.
- E is appropriate only after a documented search has been completed.
- “Not searched”, “in progress”, “source inaccessible” and “not yet assessed” are research statuses, not evidence classes.
- Do not use D or E as a substitute for incomplete research.

## 6. Source hierarchy

Prioritize sources in this order, while recording the actual publisher and provenance:

1. National statistical offices and national statistical agencies.
2. Ministries of health, education and social affairs, and national public health agencies.
3. National disease, disability or health registries.
4. Officially funded surveillance programs and research institutions.
5. International organizations publishing harmonized or modeled estimates.

An official publisher does not automatically mean that a statistic is a direct population measurement. Record whether it is observed, administrative, survey-based or modeled.

## 7. Required metadata and comparability

Capture the following fields whenever the source provides them:

- country and ISO3 code;
- source title, publisher, URL and publication date;
- access date and source language;
- indicator name and definition;
- value, unit and any reported uncertainty;
- numerator and denominator;
- population and age coverage;
- sex coverage;
- geographic coverage and representativeness;
- observation period and publication year (separately);
- diagnostic definition or coding system (for example, ICD or DSM version);
- case ascertainment and collection methodology;
- whether the statistic is observed, administrative, survey-based or modeled;
- limitations and notes on comparability;
- downloadable format, where available.

Do not infer missing metadata. Mark it as unknown or not reported.

## 8. Language and source handling

Sources may be in any language. Preserve:
- the original title and URL;
- the original value and unit;
- the original definition where feasible;
- a concise English description for cross-country discovery.

Do not replace an original source URL with a search-result URL. Record downloadable formats such as CSV, XLSX, PDF or API when available.

## 9. Research workflow

For each country:

1. Identify relevant national statistical, health, education and public health institutions.
2. Search for explicitly ASD-specific statistics, prioritizing D01.
3. Record each candidate source and its provenance.
4. Assess source authority, coverage, representativeness, definition and method.
5. Assign source-level evidence classes.
6. Record search status and unresolved gaps separately.
7. Extract observations only when their definitions and source context are sufficiently clear.
8. Preserve source evidence and normalized data separately.

A country must not be marked E merely because it has not yet been researched.

## 10. Data integrity principles

- Preserve raw source values; normalization must not overwrite them.
- Keep raw, processed and validated data in separate layers.
- Every observation must link to its source record.
- Keep publication year separate from the period the statistic describes.
- Do not combine counts, rates and prevalence estimates without explicit transformation rules.
- Do not rank countries by prevalence before comparability has been assessed.
- Record conflicts between sources instead of silently choosing one.
- Store only public, aggregated evidence and metadata; do not collect personal or identifiable health data.

## 11. Initial research priority

The first milestone is a complete country inventory and a documented assessment of D01 prevalence evidence across all 195 entries. Research should be piloted on a small, geographically diverse group of countries before scaling to the full inventory.

## 12. Out of scope

Unless separately approved, the project does not:
- collect individual-level patient records or personal health information;
- infer ASD prevalence from non-ASD disability categories;
- treat school enrollment or service utilization as population prevalence;
- generate independent epidemiological estimates from incomplete data;
- claim direct cross-country comparability where definitions or methods differ.
