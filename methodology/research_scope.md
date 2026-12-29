# Research Scope

**Version:** 1.1  
**Last updated:** 2026-12-29  
**Status:** Initial baseline

## 1. Project objective

Build a traceable, maintainable global dataset of official autism spectrum disorder (ASD) statistics and clearly distinguished authoritative estimates.

The project records what each country measures, how it is measured, which populations and periods are covered, and where the evidence can be verified. It does not assume that statistics from different countries are directly comparable.

## 2. Geographic scope

The initial inventory covers 195 country-level entries:

- 193 United Nations member states;
- the Holy See;
- the State of Palestine.

Use ISO 3166-1 alpha-3 (ISO3) codes as stable identifiers. Any exceptional territorial or jurisdictional treatment must be documented explicitly.

## 3. Statistical domains

| ID | Domain | Scope and examples |
|---|---|---|
| D01 | Prevalence | Diagnosed ASD prevalence, survey-based prevalence, age-specific prevalence and administrative prevalence rates |
| D02 | Demographics | Age and sex distribution, and other population characteristics when explicitly reported |
| D03 | Diagnosis | Number or rate of diagnoses, age at diagnosis, diagnostic pathways and diagnostic access |
| D04 | Education | ASD-identified students, special education participation and education support |
| D05 | Healthcare | Healthcare access, service utilization, treatment and support |
| D06 | Mortality | Mortality among autistic people and life expectancy, where ASD is explicitly identifiable and methodology is clear |
| D07 | Trends | Changes over time in prevalence, diagnosis, service use and other ASD-specific indicators |

D01 (prevalence) is the initial priority. Other domains are included when reliable, explicitly ASD-specific evidence is available.

## 4. What qualifies as an ASD statistic

A statistic qualifies when the source explicitly identifies autism, autism spectrum disorder, or a clearly equivalent diagnostic category.

Do not treat general disability, intellectual disability, developmental disability or special-education counts as ASD statistics unless ASD can be explicitly identified in the source.

Distinguish the statistical concept for every observation:

- diagnosed prevalence;
- administrative count or register-based rate;
- survey-based prevalence;
- modeled estimate;
- service or education caseload.

These concepts must not be merged into one undifferentiated measure. In particular, a count of diagnoses made during a period is not automatically prevalence: preserve its period, population coverage and denominator, if any.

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

Peer-reviewed research may be used when it documents official national datasets or provides relevant methodological context. Record the study as a secondary publication and distinguish it from the original data-producing institution. A peer-reviewed article does not, by itself, make its underlying data an official national statistic.

## 6. Official source priority

Prioritize the following source producers, while recording the actual publisher and provenance:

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
- sex or gender variable exactly as defined by the source (do not relabel sex as gender);
- geographic coverage and representativeness;
- observation period and publication year (separately);
- diagnostic definition or coding system (for example, ICD or DSM version);
- case ascertainment and collection methodology;
- whether the statistic is observed, administrative, survey-based or modeled;
- limitations and notes on comparability;
- downloadable format, where available.

For mortality, distinguish deaths where ASD is recorded as the underlying or contributing cause from mortality measured among a cohort or population identified as autistic. These are different indicators and must not be conflated. Life expectancy is a separate derived measure and requires a documented method.

Do not infer missing metadata. Mark it as unknown or not reported.

## 8. Language and source handling

Sources may be in any language. Preserve:

- the original title and URL;
- the original value and unit;
- the original definition where feasible;
- a concise English description for cross-country discovery.

Do not replace an original source URL with a search-result URL. Record downloadable formats such as CSV, XLSX, PDF or API when available.

## 9. Research principles

- Preserve raw source values; normalization must not overwrite them.
- Keep raw, processed and validated data in separate layers.
- Every observation must link to its source record.
- Keep publication year separate from the period the statistic describes.
- Do not combine counts, rates and prevalence estimates without explicit transformation rules.
- Do not rank countries by prevalence before comparability has been assessed.
- Record conflicts between sources instead of silently choosing one.
- Store only public, aggregated evidence and metadata; do not collect personal or identifiable health data.

## 10. Initial priorities

The first milestone is a complete country inventory and a documented assessment of D01 prevalence evidence across all 195 entries. Research should be piloted on a small, geographically diverse group of countries before scaling to the full inventory.

## 11. Out of scope

Unless separately approved, the project does not:

- collect individual-level patient records or personal health information;
- infer ASD prevalence from non-ASD disability categories;
- treat school enrollment or service utilization as population prevalence;
- generate independent epidemiological estimates from incomplete data;
- claim direct cross-country comparability where definitions or methods differ.


## 12. Geographic scope references

The 193-member count is based on the United Nations' current Member States list. The Holy See and the State of Palestine are included as the two UN non-member observer states.

- UN Member States: https://www.un.org/about-us/member-states
- UN overview identifying the 193 Member States and two observer states: https://www.un.org/en/model-united-nations/un-glance

The country inventory uses ISO3 identifiers. Country names are project display labels; ISO3 is the stable join key. Review names and membership against the official references when the inventory is independently validated.
