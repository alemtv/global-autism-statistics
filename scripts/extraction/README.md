# Extraction scripts

Place source-specific or format-specific extraction scripts here.

## Requirements

- Preserve the original source file in data/raw/ and record its provenance.
- Never silently modify or overwrite source values.
- Record source ID, source locator (page/table/figure/sheet/API field) and extraction date.
- Make scripts deterministic where possible; expose assumptions and parameters.
- Separate extraction from normalization and validation.
- Log warnings and failed records instead of silently skipping them.
- Do not store credentials, tokens or personal health data in scripts or repository files.

Every extracted observation must conform to methodology/data_dictionary.md and link to a source record.
