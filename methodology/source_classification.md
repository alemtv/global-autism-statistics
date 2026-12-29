# Source Classification

**Version:** 1.1  
**Status:** Initial working standard

## 1. Purpose and classification levels

This document defines evidence classes used by the project. Apply classifications to the correct level:

- A–C are source-level evidence classes. Assign them to individual national sources.
- D–E are country-level evidence outcomes. They describe the national evidence position after a documented search; they are not source types.
- Research status is separate. A country can be in_progress without any evidence class being assigned.

A country may have multiple A, B and C sources. Do not force one class onto all evidence from a country.

## 2. Source-level evidence classes

| Class | Definition | Typical examples | Main limitations to assess |
|---|---|---|---|
| A | National administrative data or register with an explicit ASD indicator | National health register, national diagnosis or disability administrative system | Coverage may depend on diagnosis, service contact, eligibility, coding and reporting |
| B | Nationally representative official survey with an explicit ASD indicator | National household, health or disability survey | Self/proxy reporting, sample design, non-response, question wording and uncertainty |
| C | Official subnational, school or service data that is not nationally representative | Regional register, school census, public service caseload | Selected geography or service population; not a national population estimate |

A source must explicitly identify autism/ASD or a clearly equivalent diagnostic category to qualify as ASD-specific evidence. General disability totals do not qualify.

## 3. Country-level evidence outcomes

| Class | Definition | Assignment rule |
|---|---|---|
| D | International modeled ASD estimates only; no identified national ASD-specific statistic | Assign only after the country search has been completed and no qualifying national source was identified, while a relevant international modeled estimate exists |
| E | No reliable official ASD-specific statistic found after a documented search | Assign only after the country search has been completed and no qualifying official national statistic or relevant modeled estimate is available for the intended country-level evidence record |

D and E are not interchangeable. If an international modeled estimate exists but no national ASD-specific statistic was found, use D. If no reliable official ASD-specific statistic or relevant modeled estimate was found after documented search, use E. If research is incomplete or potentially relevant sources are inaccessible, do not assign D or E; retain the appropriate research status.

## 4. Additional source attributes

Record these independently of A–C:

- producer/publisher type: government, public agency, intergovernmental organization, academic, NGO, other;
- publication role: primary data source or secondary publication;
- measurement basis: administrative, survey, surveillance, modeled, service caseload, school caseload, other;
- geographic coverage: national, subnational, selected sites, unknown;
- population basis: general population, diagnosed population, service users, students, cohort, other;
- access: downloadable, view-only, API, restricted, inaccessible;
- language: original publication language.

An academic article may document or analyze official national data. Record the article as a secondary publication and separately identify the original data producer. Peer review does not itself make a dataset an official national statistic.

## 5. Decision rules

1. Confirm explicit ASD specificity before assigning an evidence class.
2. Assign A, B or C to each qualifying national source based on its design and coverage, not the prestige of its publisher alone.
3. Preserve multiple source classes when multiple source types exist.
4. Do not promote a subnational or service-based source to A or B merely because a national agency published it.
5. Assign D or E only after the search protocol in Research Methodology has been completed and logged.
6. Keep evidence class, research status and quality flags in separate fields.
7. Record source limitations separately; a class is not a quality score.

## 6. Relationship to the repository

- inventory/sources.csv: source-level evidence_class accepts A, B or C only.
- inventory/countries.csv: evidence_classes summarizes the country evidence position; values may be A, B, C (multiple values separated by semicolons), D or E.
- inventory/research_progress.csv: records dated search/review activities; it does not replace the current country research status.
- Observation-level quality and comparability are recorded using Quality Framework.

Never put D or E in the source-level evidence_class field.
