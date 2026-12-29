# Validation scripts

Place schema, integrity, plausibility and provenance checks here.

## Minimum checks

- CSV headers match methodology/data_dictionary.md exactly.
- ISO3 codes exist in inventory/countries.csv.
- IDs are unique and required references resolve.
- Domain values match their observation file.
- Controlled vocabularies and date/numeric types are valid.
- Missing values are not silently converted to zero.
- Every observation links to a source and source locator where available.
- Conflicts and implausible values are reported for review, not silently deleted.

Validation must be reproducible and return explicit errors, warnings and a summary. A successful validation run does not establish cross-country comparability.

## Brazil — IBGE SIDRA

Use [validate_brazil_sidra.py](validate_brazil_sidra.py) against the timestamped output directory created by the extraction script. It checks expected variable codes, raw/CSV row counts, population/count plausibility and arithmetic consistency of the diagnosed percentage. It does not certify source release vintage, sampling validity or cross-country comparability. See [the runbook](../extraction/BRAZIL_SIDRA_RUNBOOK.md).
