# Brazil SIDRA extraction runbook

This runbook downloads the official IBGE SIDRA tables used in the Brazil pilot and validates the resulting files locally.

## What this workflow does

- Downloads SIDRA Table 10145 (sex and age) and Table 10147 (colour/race) for reference period 2022.
- Requests variables 93 (resident population), 13267 (resident population diagnosed with autism), and 13408 (percentage diagnosed).
- Saves the exact API response bytes as raw JSON.
- Creates a CSV using the field labels returned by SIDRA itself.
- Writes a manifest with retrieval time, query URL, row counts and SHA-256 hashes.
- Checks that all expected variables are present and that the reported percentage is arithmetically consistent with count / population, allowing 0.11 percentage points for rounding.

The scripts use only the Python standard library. No API key or third-party Python package is required.

## 1. Synchronize the repository

Open a terminal and run:

\`\`\`bash
cd /home/saniokas/Code/global-autism-statistics
git pull origin main
\`\`\`

If Git reports local changes, do not overwrite them blindly. Inspect and commit or stash your work first.

## 2. Check Python

Python 3.10 or newer is recommended.

\`\`\`bash
python3 --version
\`\`\`

No virtual environment or package installation is necessary for these two scripts. The accompanying requirements file is intentionally empty apart from comments.

## 3. Run the extraction

From the repository root:

\`\`\`bash
python3 scripts/extraction/extract_brazil_sidra.py
\`\`\`

By default, both tables are requested. The script creates a timestamped directory, for example:

\`\`\`text
data/raw/brazil/sidra/20261229T140000Z/
\`\`\`

Expected files:

- \`sidra_10145_2022_raw.json\`
- \`sidra_10145_2022.csv\`
- \`sidra_10147_2022_raw.json\`
- \`sidra_10147_2022.csv\`
- \`manifest.json\`

The actual timestamp will differ. Keep each run: do not overwrite or manually edit raw JSON files.

Optional commands:

\`\`\`bash
# Extract only table 10145
python3 scripts/extraction/extract_brazil_sidra.py --tables 10145

# Increase timeout and retries
python3 scripts/extraction/extract_brazil_sidra.py --timeout 120 --retries 5
\`\`\`

If extraction fails, inspect the terminal error and the run's manifest. A failed table is recorded in the manifest and the script exits with a non-zero status.

## 4. Validate the extraction

Copy the exact timestamped directory printed by the extraction script:

\`\`\`bash
python3 scripts/validation/validate_brazil_sidra.py data/raw/brazil/sidra/20261229T140000Z
\`\`\`

Replace the example timestamp with your actual directory name.

A successful run reports \`PASSED\`. A failed run reports explicit errors and exits with status 1. Warnings require review even if the script passes.

The validation checks structural completeness, presence of the three expected variables, CSV/raw row-count agreement, plausible count/denominator relationships, and arithmetic agreement between the percentage and count divided by population. It does not certify the statistical methodology or whether the table is preliminary/final.

## 5. Inspect the results

Open the CSV files in a spreadsheet application or inspect them from the terminal:

\`\`\`bash
head -n 10 data/raw/brazil/sidra/<RUN_ID>/sidra_10145_2022.csv
head -n 10 data/raw/brazil/sidra/<RUN_ID>/sidra_10147_2022.csv
\`\`\`

SIDRA returns values as text. Preserve special symbols such as \`-\`, \`X\`, \`..\` and \`...\`; do not convert them to zero. The raw JSON is the authoritative copy of what the API returned.

## 6. Record the release-vintage review (manual)

This is a separate research task; the scripts cannot determine release status from the values endpoint alone.

1. Open the official IBGE Census 2022 product page:
   https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html
2. Review the current technical notes, especially the 2026 note concerning expansion of the 2022 Census sample for definitive results.
3. Open the official SIDRA table pages:
   - https://sidra.ibge.gov.br/tabela/10145
   - https://sidra.ibge.gov.br/tabela/10147
4. Record the exact table title, displayed update date (if present), reference period, publication/release wording and links to technical notes.
5. Determine whether these exact autism tables were recalculated under definitive sample weights. A general census sample revision does not, by itself, prove that the autism tables were revised.
6. If both preliminary and definitive values exist, retain both timestamped extracts and create a documented vintage comparison. Never overwrite the earlier extract.
7. Record the decision, evidence and reviewer in \`research/south_america/BRA.md\` and \`inventory/research_progress.csv\`.

Do not label the current SIDRA values definitive unless an official IBGE table or technical note explicitly supports that conclusion.

## 7. Commit the results

Raw data should be committed only after checking repository size, licensing/reuse conditions and the project's data-retention policy. The manifest and extraction scripts should be committed. If the raw API response is too large or its reuse terms require a different approach, retain it in an approved archival location and commit the manifest with the retrieval URL and SHA-256.

Before committing, inspect:

\`\`\`bash
git status --short
git diff --stat
\`\`\`

Do not commit unrelated local files, credentials, personal data or temporary Python environments.

## 8. Report back

Send the following to the project maintainer:

- the exact run directory name;
- whether extraction succeeded for both tables;
- the full validation output;
- any warnings or errors;
- the release-vintage evidence found (links and exact wording).

Do not manually change the existing 18 prevalence observations or replace the rounded 2.4 million / 1.2% result until the API extract and release vintage have been reviewed.
