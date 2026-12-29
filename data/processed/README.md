# Processed data

**Purpose:** reproducible normalized intermediate datasets.

Store normalized and transformed data here. Never overwrite raw source material.

## Requirements

- Every processed output must be reproducible from identified raw inputs.
- Keep transformation code in scripts/ and record its version/commit.
- Preserve original reported value and unit alongside normalized values.
- Document formulas, assumptions, conversion factors and missingness handling.
- Record input source IDs, run date and output version.
- Do not combine different measurement types or populations without a documented analytical rule.

Processed data is not automatically validated or suitable for publication.
