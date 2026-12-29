# Brazil — Country Research Note

- ISO3: BRA
- Region: South America
- Research status: in_progress
- Last reviewed: 2026-12-29
- Priority: D01 — prevalence

## 1. Research summary

The Brazilian Institute of Geography and Statistics (IBGE) included an autism-specific item for the first time in the 2022 Demographic Census sample questionnaire. The published sample estimate identifies approximately 2.4 million residents with a reported prior autism diagnosis, equivalent to 1.2% of Brazil's resident population. A secondary academic paper reproducing SIDRA Table 10145 reports 2,405,337 people and calculates 1.18%; this exact count is a cross-check lead, not yet an independently retrieved official API value.

The source qualifies provisionally as **Class B**: an official, nationally representative sample survey with an explicit ASD item. The estimate is not a clinical assessment of the population and captures reported prior diagnosis only. It will therefore undercount people who are autistic but have not received a diagnosis or whose diagnosis was not reported by the household informant.

## 2. Candidate source assessment

| Source ID | Title | Producer | Evidence class | Assessment |
|---|---|---|---|---|
| SRC-BRA-0001 | Censo Demográfico 2022: Pessoas com deficiência e pessoas diagnosticadas com transtorno do espectro autista — Resultados preliminares da amostra | IBGE | B | Official sample survey; autism item is asked of all residents in sampled households. IBGE states that sample selection is designed to produce estimates valid for the Brazilian population. Results remain preliminary. |
| SRC-BRA-0002 | Manual de Entrevista CD-1.04 — Censo Demográfico 2022 | IBGE | blank | Official fieldwork/instrument manual documenting question wording, respondent handling and instructions. Methodological documentation, not a separate statistical estimate. |
| SRC-BRA-0003 | SIDRA Table 10145 — População residente, total e diagnosticada com autismo, por sexo e grupo de idade | IBGE / SIDRA | B | Official tabulation of resident population, diagnosed population and diagnosed share by sex and age; same preliminary 2022 Census sample release. |
| SRC-BRA-0004 | SIDRA Table 10147 — População residente, total e diagnosticada com autismo, por cor ou raça | IBGE / SIDRA | B | Official tabulation of resident population, diagnosed population and diagnosed share by race/colour; same preliminary 2022 Census sample release. |

## 3. D01 — Prevalence

### Main national estimate

- Reference year: 2022.
- Estimated diagnosed population: approximately 2.4 million (the official report narrative is rounded; do not treat 2.406 million as an independently verified exact count).
- Reported proportion: 1.2% of the resident population.
- Population: all ages; all residents in households selected for the sample questionnaire, expanded to population estimates.
- Measurement type: survey.
- Case ascertainment: household informant reports whether each resident has ever been diagnosed with autism by a health professional.
- Exact question: "Já foi diagnosticado(a) com autismo por algum profissional de saúde?" (Has [the person] ever been diagnosed with autism by a health professional?)
- Response options: yes / no.
- Geography: Brazil; report also provides regional, state and municipal breakdowns.
- Source locators: report pp. 63–65, especially p. 64 and Table 12; SIDRA Table 10145 (sex and age) and Table 10147 (race/colour).
- The question was included in the sample questionnaire, not the basic questionnaire. The sample is selected from a subset of households; IBGE states that sample information is used to produce estimates for the Brazilian population.

### Selected disaggregations

| Group | Diagnosed proportion |
|---|---:|
| Total | 1.2% |
| Men | 1.5% |
| Women | 0.9% |
| Age 0–4 | 2.1% |
| Age 5–9 | 2.6% |
| Age 10–14 | 1.9% |
| Age 15–19 | 1.3% |
| Age 20–24 | 1.0% |
| Age 25–29 | 0.9% |
| Age 30–34 | 0.9% |
| Age 35–39 | 0.9% |
| Age 40–44 | 0.8% |
| Age 45–49 | 0.9% |
| Age 50–54 | 0.9% |
| Age 55–59 | 0.9% |
| Age 60–64 | 0.9% |
| Age 65–69 | 1.0% |
| Age 70+ | 1.0% |

The source labels the sex comparison as sex at birth. The project records this in the `sex` field, not `gender`.

### Methodological limitations

1. **Diagnosed prevalence, not total ASD prevalence.** The item asks about a previous professional diagnosis. It does not screen for undiagnosed autism.
2. **Informant-reported.** The census interviewer did not clinically verify diagnoses; a household informant answered for residents.
3. **Sample questionnaire.** The autism item was asked in selected households and estimates were expanded using the sample design; it was not asked in every household.
4. **Release vintage.** The original autism publication explicitly labels its estimates preliminary and says they were based on preliminary census-sector/weighting areas. IBGE's current Census 2022 technical page now lists 2026 methodological notes, including Note 04/2026 on expansion of the sample for definitive results. It is not yet established whether the autism-specific SIDRA tables have been recalculated under that definitive process; do not silently relabel the existing autism tables as final.
5. **Uncertainty.** A confidence interval or standard error was not identified in the extracted headline results. Do not invent one.
6. **Single-item case definition.** The question does not capture diagnostic criteria, date of diagnosis, severity/support needs, or diagnostic provider specialty.

## 4. Search activity and gaps

Completed for this assessment:
- Reviewed the IBGE thematic report and its Table 12.
- Reviewed the official census interviewer manual.
- Reviewed the official IBGE Census 2022 product page, which links the autism tabulations in SIDRA and explicitly labels the publication's results preliminary.
- Identified SIDRA Table 10145 (sex and age) and Table 10147 (race/colour), including their published variable definitions: resident population, diagnosed resident population, and percentage diagnosed.

Not a completed country-wide source search. A secondary academic paper reports the Brazil total from SIDRA Table 10145 as 2,405,337 diagnosed residents out of 203,080,756 residents (1.18%), but the paper's extraction has not yet been independently reproduced from the official SIDRA API. The API endpoint could not be retrieved through the current web-access route, so the exact count remains unverified for project extraction. Separately, IBGE's current Census 2022 technical page lists 2026 methodological notes, including Note 04/2026 on expansion of the sample for definitive results. This is evidence of a newer census-wide sample-expansion methodology, but not proof that autism tables 10145/10147 have been republished with revised values. The official autism product page still describes the autism release as preliminary. The project must verify the SIDRA table vintage and any corresponding definitive autism output before changing the status. Further search is required for other national administrative sources.

## 5. Evidence decision

- Source-level class for SRC-BRA-0001: B.
- SRC-BRA-0002: methodological documentation; no A/B/C statistical source class assigned.
- Country-level D/E: not assigned.
- Research status: in_progress.
- Comparability: do not compare directly with clinical-screening estimates, administrative diagnosis prevalence, or service/school caseloads without explicit harmonization.

## 6. Next actions

1. Retrieve SIDRA Table 10145 and 10147 through the official API and reproduce the reported 2,405,337 total, denominator and 1.18% calculation.
2. Determine whether the 2026 definitive sample-expansion methodology has been applied to the autism-specific SIDRA tables; retain preliminary and definitive vintages separately if both exist.
3. Check technical notes for sample weights, variance estimation, non-response and confidence intervals, including whether autism-specific coefficients of variation are published.
4. Complete search of Brazilian health and administrative sources for ASD-specific indicators.

## 7. Change log

| Date | Change |
|---|---|
| 2026-12-29 | Initial pilot note; first-pass source discovery. |
| 2026-12-29 | Reviewed IBGE report and interviewer manual; confirmed Class B design and extracted D01 headline/sex/age estimates. |
| 2026-12-29 | Identified official SIDRA tables 10145 and 10147; confirmed these are tabulations of the same preliminary sample release. Corrected the headline count to the source-supported rounded value of approximately 2.4 million. Exact SIDRA API values and any later revision remain unverified. |
| 2026-12-29 | Found a secondary academic paper reporting 2,405,337 diagnosed residents (1.18%) from SIDRA 10145, and discovered IBGE's 2026 Note 04/2026 on definitive sample expansion. Neither direct API reproduction nor an autism-specific definitive-table revision has yet been confirmed; both are recorded as verification tasks, not validated data. |


## 8. Reproducible SIDRA extraction

The local extraction and validation workflow is documented in [the Brazil SIDRA runbook](../../scripts/extraction/BRAZIL_SIDRA_RUNBOOK.md). It retrieves Tables 10145 and 10147, preserves timestamped raw JSON responses, generates CSV extracts and validates the arithmetic relationship between population, diagnosed count and diagnosed percentage. The scripts have not yet been run against the live API; no new observation values are validated.
