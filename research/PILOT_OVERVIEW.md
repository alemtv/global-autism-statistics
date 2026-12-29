# D01 Pilot — Initial Research Overview

**Review date:** 2026-12-29  
**Status:** First-pass source discovery completed; source assessment and extraction remain in progress.

## 1. Pilot scope

The initial pilot covers eight countries across six world regions:

| Country | ISO3 | Region | Country note |
|---|---|---|---|
| United States | USA | North America | [USA](north_america/USA.md) |
| Canada | CAN | North America | [CAN](north_america/CAN.md) |
| Brazil | BRA | South America | [BRA](south_america/BRA.md) |
| United Kingdom | GBR | Europe | [GBR](europe/GBR.md) |
| South Africa | ZAF | Africa | [ZAF](africa/ZAF.md) |
| Japan | JPN | Asia | [JPN](asia/JPN.md) |
| India | IND | Asia | [IND](asia/IND.md) |
| Australia | AUS | Oceania | [AUS](oceania/AUS.md) |

The pilot tests source discovery and D01 extraction across different statistical systems. It is not a representative sample of countries and is not intended to estimate global prevalence.

## 2. First-pass findings

| Country | Candidate evidence | Measure identified | Main caveat |
|---|---|---|---|
| USA | CDC ADDM Network | 2022: 32.2 per 1,000 among 8-year-olds | 16 surveillance sites; not a full-population census |
| CAN | CCDSS | 2023–2024: 2.25% among children and youth | Administrative case definition and jurisdictional coverage need review |
| BRA | IBGE Census 2022 | 2.406 million; 1.2% of residents | Household respondent reported prior professional diagnosis; preliminary sample estimates |
| GBR | Government review; ONS clarification | Around 1.2% among young people from 2017 survey | Must separate four UK nations, survey estimates and England-only administrative data |
| ZAF | Department of Health statements; mental health policy | 0.08%–2% local-study range; 0.8% policy figure | Underlying sources, denominators and representativeness unresolved; no national estimate established |
| JPN | NDB-based cohort study summary | 2.75% cumulative diagnosis incidence by age five in 2009–2014 birth cohorts | Not all-age point prevalence; original study and case definition need review |
| IND | Ministry of Health parliamentary answer citing NMHS 2016 | 1.6% among ages 13–17 in 12 states | Not a nationally representative all-age estimate |
| AUS | ABS SDAC 2022 | 290,900 people; 1.1% | Verify question wording, respondent basis, age coverage and sampling uncertainty |

These values are discovery leads, not validated observations. Do not compare or aggregate them directly.

## 3. Repository records created

- Eight country research notes created under regional folders.
- Candidate source records added to `inventory/sources.csv`.
- Eight initial search activities logged in `inventory/research_progress.csv`.
- The eight pilot countries marked `in_progress` in `inventory/countries.csv`.
- No observation rows have been promoted to the extraction registers yet.
- No country-level D or E outcome has been assigned.

## 4. Methodological cautions

1. A diagnosis count, administrative prevalence, survey-reported diagnosis and cumulative cohort incidence are different measures.
2. National publication does not automatically imply national representativeness.
3. Country-level coverage must be distinguished from selected sites, regions or constituent nations.
4. A source-level A/B/C classification remains provisional until its methods and coverage are reviewed.
5. Missing national data must not be replaced with a global estimate or interpreted as zero.

## 5. Next stage

For each pilot country:

1. Retrieve the full source and technical documentation.
2. Verify case definition, numerator, denominator, population, geography, age range and observation period.
3. Confirm whether the source is primary or secondary and identify the actual data producer.
4. Assign or revise source evidence class only after review.
5. Add D01 observation rows only when the statistic can be precisely described and located.
6. Continue the documented search before assigning country-level D/E outcomes.

## 6. Change log

| Date | Change |
|---|---|
| 2026-12-29 | Initial eight-country D01 pilot overview. |
