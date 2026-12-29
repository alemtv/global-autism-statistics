# Brazil raw source data

Brazil source downloads must be retained unchanged and separated by source and retrieval run.

For SIDRA API extracts, the extraction script writes timestamped runs under \`data/raw/brazil/sidra/<UTC_RUN_ID>/\`. Each run contains the exact API response JSON, a convenience CSV and a manifest with query URLs, retrieval time, row counts and SHA-256 hashes.

Do not edit raw JSON files, overwrite previous runs, or treat a newer retrieval timestamp as proof of a definitive statistical release. See [the Brazil SIDRA runbook](../../../scripts/extraction/BRAZIL_SIDRA_RUNBOOK.md).
