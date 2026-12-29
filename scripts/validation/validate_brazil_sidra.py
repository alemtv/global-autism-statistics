#!/usr/bin/env python3
"""Validate a timestamped Brazil SIDRA extraction run without changing its files."""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

EXPECTED_VARIABLES = {"93", "13267", "13408"}
VARIABLE_LABEL = "Variável (Código)"
VALUE_LABEL = "Valor"
UNIT_LABEL = "Unidade de Medida"


def locate_header_key(header: dict, expected_label: str) -> str | None:
    for key, label in header.items():
        if str(label).strip().casefold() == expected_label.casefold():
            return key
    return None


def number_or_none(value: object) -> float | None:
    text = str(value).strip().replace(",", ".")
    if text in {"", "-", "X", "..", "...", "...."}:
        return None
    try:
        result = float(text)
    except ValueError:
        return None
    return result if math.isfinite(result) else None


def validate_table(run_dir: Path, table_id: str) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []
    raw_path = run_dir / f"sidra_{table_id}_2022_raw.json"
    if not raw_path.exists():
        return [f"Missing raw response: {raw_path.name}"], warnings, {}

    try:
        payload = json.loads(raw_path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Cannot read {raw_path.name}: {exc}"], warnings, {}

    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[0], dict):
        return [f"{raw_path.name}: invalid SIDRA JSON structure"], warnings, {}

    header, rows = payload[0], payload[1:]
    variable_key = locate_header_key(header, VARIABLE_LABEL)
    value_key = locate_header_key(header, VALUE_LABEL)
    unit_key = locate_header_key(header, UNIT_LABEL)
    if not variable_key or not value_key:
        return [f"{table_id}: cannot locate variable-code/value fields in SIDRA header"], warnings, {}

    present = {str(row.get(variable_key, "")).strip() for row in rows}
    missing = EXPECTED_VARIABLES - present
    if missing:
        errors.append(f"{table_id}: missing expected variable code(s): {', '.join(sorted(missing))}")

    # Identify dimension code/name pairs, excluding the variable dimension.
    dimension_pairs = []
    for key, label in header.items():
        if key.endswith("C") and key.startswith("D") and str(label).endswith("(Código)"):
            name_key = key[:-1] + "N"
            if name_key in header and key != variable_key:
                dimension_pairs.append((key, name_key))

    grouped: dict[tuple, dict[str, dict]] = {}
    for row in rows:
        variable_code = str(row.get(variable_key, "")).strip()
        if variable_code not in EXPECTED_VARIABLES:
            continue
        group_key = tuple((code_key, str(row.get(code_key, ""))) for code_key, _ in dimension_pairs)
        grouped.setdefault(group_key, {})[variable_code] = row

    comparisons = 0
    mismatches = []
    for group_key, values in grouped.items():
        if not EXPECTED_VARIABLES.issubset(values):
            continue
        population = number_or_none(values["93"].get(value_key))
        diagnosed = number_or_none(values["13267"].get(value_key))
        percentage = number_or_none(values["13408"].get(value_key))
        if population is None or diagnosed is None or percentage is None:
            warnings.append(f"{table_id}: special/non-numeric value in group {group_key}; arithmetic check skipped")
            continue
        if population <= 0:
            errors.append(f"{table_id}: non-positive population denominator in group {group_key}")
            continue
        if diagnosed < 0 or diagnosed > population:
            errors.append(f"{table_id}: diagnosed count outside [0, population] in group {group_key}")
            continue
        calculated = diagnosed / population * 100
        comparisons += 1
        # The published percentage may be rounded. 0.11 percentage points
        # allows a one-decimal percentage with a small floating-point margin.
        if abs(calculated - percentage) > 0.11:
            mismatches.append({
                "group": group_key,
                "reported_percent": percentage,
                "calculated_percent": calculated,
                "difference_pp": abs(calculated - percentage),
            })

    if comparisons == 0:
        warnings.append(f"{table_id}: no complete population/count/percentage groups found for arithmetic validation")
    if mismatches:
        errors.append(f"{table_id}: {len(mismatches)} percentage mismatch(es) exceed 0.11 percentage points")
        for item in mismatches[:10]:
            warnings.append(f"{table_id}: mismatch {item}")

    csv_path = run_dir / f"sidra_{table_id}_2022.csv"
    if not csv_path.exists():
        errors.append(f"Missing processed CSV: {csv_path.name}")
    else:
        try:
            with csv_path.open(encoding="utf-8-sig", newline="") as stream:
                csv_rows = list(csv.DictReader(stream))
            if len(csv_rows) != len(rows):
                errors.append(f"{table_id}: CSV row count {len(csv_rows)} differs from raw JSON {len(rows)}")
        except (OSError, csv.Error) as exc:
            errors.append(f"{table_id}: cannot read CSV: {exc}")

    return errors, warnings, {
        "table_id": table_id,
        "raw_rows": len(rows),
        "csv_rows": len(rows) if csv_path.exists() else None,
        "variables_found": sorted(present),
        "complete_arithmetic_groups": comparisons,
        "percentage_mismatches": len(mismatches),
        "unit_field_detected": bool(unit_key),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path, help="Timestamped extraction directory containing manifest.json")
    parser.add_argument("--tables", nargs="+", choices=["10145", "10147"], default=["10145", "10147"])
    args = parser.parse_args()

    run_dir = args.run_dir
    manifest_path = run_dir / "manifest.json"
    if not manifest_path.exists():
        print(f"ERROR: manifest not found: {manifest_path}", file=sys.stderr)
        return 2

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read manifest: {exc}", file=sys.stderr)
        return 2

    errors: list[str] = []
    warnings: list[str] = []
    summaries = []
    for table_id in args.tables:
        table_errors, table_warnings, summary = validate_table(run_dir, table_id)
        errors.extend(table_errors)
        warnings.extend(table_warnings)
        if summary:
            summaries.append(summary)

    print(f"SIDRA validation run: {manifest.get('run_id', run_dir.name)}")
    print(f"Tables checked: {', '.join(args.tables)}")
    for summary in summaries:
        print(f"- Table {summary['table_id']}: {summary['raw_rows']} rows; "
              f"variables {summary['variables_found']}; "
              f"arithmetic groups {summary['complete_arithmetic_groups']}; "
              f"percentage mismatches {summary['percentage_mismatches']}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASSED: no blocking errors; {len(warnings)} warning(s)")
    print("NOTE: this validates extract structure and arithmetic only, not source release vintage or statistical validity.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
