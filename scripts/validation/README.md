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
