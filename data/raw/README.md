# Raw data

**Purpose:** immutable evidence archive.

Store original public source files and captured extracts here. Do not edit, normalize, rename destructively or overwrite an original source file.

## File and directory conventions

- Organize files by ISO3 and source ID where practical, for example data/raw/LTU/SRC-LTU-0001/.
- Preserve the source's original filename inside the source-specific directory.
- Keep only public, aggregated evidence and metadata. Never commit patient-level or otherwise identifiable health data.
- Do not commit credentials, access tokens, cookies or restricted material.

## Provenance manifest

For each downloaded asset, record in a README or manifest:
- source_id and ISO3;
- original filename and media type;
- canonical source URL;
- access date;
- checksum (prefer SHA-256);
- relevant page, table, figure, sheet or API endpoint;
- notes about extraction or access restrictions.

Raw files are immutable. If a source is updated, retain the previous version and record the new access date/checksum.
