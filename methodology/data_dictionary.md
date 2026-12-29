# Data Dictionary

This document defines the initial logical data model. Exact CSV column constraints may evolve after the pilot.

## Core entities

### Country
- `iso3`: ISO 3166-1 alpha-3 identifier.
- `country_name`: canonical display name.
- `scope_status`: whether the entry is in the defined 195-entry scope.
- `notes`: jurisdiction or naming notes.

### Source
- `source_id`: stable project identifier.
- `iso3`: country the source concerns.
- `title`: source title as published.
- `publisher`: responsible institution.
- `url`: canonical source URL.
- `publication_date`: date published, if known.
- `accessed_date`: date reviewed.
- `evidence_class`: A, B or C for a source-level record.
- `source_type`: administrative, survey, surveillance, education, modeled, etc.
- `language`: source language.
- `notes`: coverage and limitations.

### Observation
- `observation_id`: stable project identifier.
- `source_id`: source supporting the observation.
- `iso3`: country code.
- `domain`: D01–D07.
- `indicator`: precise indicator name.
- `value` and `unit`: reported value and unit.
- `numerator`, `denominator`: where available.
- `population`, `age_group`, `sex`, `geography`: population dimensions.
- `period_start`, `period_end`: period described by the statistic.
- `diagnostic_definition`: ICD/DSM or operational definition.
- `measurement_type`: administrative, survey, modeled or other.
- `limitations`: interpretation notes.

### Research progress
- `iso3`: country code.
- `status`: workflow status, independent of evidence class.
- `last_reviewed`: date of last assessment.
- `sources_reviewed`: brief audit trail or linked source IDs.
- `next_action`: outstanding work.

## General rules

- Use ISO3 consistently for country joins.
- Keep source metadata in the source table and observation-specific values in observations.
- Use ISO dates (`YYYY-MM-DD`) where possible.
- Use blank/null for unknown values, never zero as a placeholder.
- Preserve original reported values and units when normalized fields are added.
- Do not invent missing metadata.
