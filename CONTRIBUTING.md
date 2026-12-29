# Contributing

This project prioritizes traceable evidence, reproducibility and conservative interpretation. Contributions must follow the research standards in methodology/.

## Before contributing

Read, in order:

1. methodology/research_scope.md
2. methodology/research_methodology.md
3. methodology/source_classification.md
4. methodology/data_dictionary.md
5. methodology/quality_framework.md

## Research contributions

- Use the country inventory's ISO3 code as the canonical identifier.
- Record search activity in inventory/research_progress.csv.
- Add source metadata to inventory/sources.csv before adding observations.
- Preserve the original source file or extract in data/raw/ when redistribution is permitted.
- Record source URL, access date, publisher, data producer and a precise source locator.
- Add source-reported values to the appropriate observations CSV using the exact schema in the Data Dictionary.
- Keep normalized values and transformations in data/processed/; never overwrite source-reported values.
- Do not infer ASD from broader disability categories.
- Do not assign country-level D or E before completing and documenting the search protocol.
- Do not encode missing values as zero.
- Do not make country rankings or comparability claims without a documented assessment.

## Privacy and licensing

Only commit public, aggregated evidence and metadata. Never commit patient-level data, personal identifiers, credentials, access tokens, cookies or restricted material.

Before copying or redistributing a source file, check its terms of use. Link to the original source when redistribution is not permitted. Repository visibility does not grant permission to republish third-party material.

The repository license and data reuse policy are not yet selected. Until those are documented, do not assume that repository contents are offered under an open license.

## Changes to schemas or methodology

A schema or controlled-vocabulary change must update all affected items in one coherent change:

- methodology/data_dictionary.md;
- relevant CSV templates;
- validation scripts and tests;
- README or workflow instructions where necessary.

Explain the migration impact and avoid silently changing the meaning of existing fields.

## Review checklist

Before submitting a contribution, verify:

- [ ] Source is ASD-specific or clearly labeled as contextual/non-ASD evidence.
- [ ] Source provenance and source locator are recorded.
- [ ] Original value, unit, population and observation period are preserved.
- [ ] Source class and research status follow the definitions.
- [ ] Unknown values remain blank rather than zero.
- [ ] CSV schema and controlled vocabularies are respected.
- [ ] Limitations and conflicts are documented.
- [ ] No personal or restricted data is included.

For substantial changes, use a topic branch and pull request. Keep commits focused and explain the evidence or methodological reason for each change.
