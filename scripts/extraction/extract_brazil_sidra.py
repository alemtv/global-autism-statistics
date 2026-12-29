#!/usr/bin/env python3
"""Download Brazil Census 2022 autism tables from the official IBGE SIDRA API.

Raw API responses are immutable per run. CSV files are convenience extracts whose
column names are taken from SIDRA's response header, not hard-coded positions.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = "https://apisidra.ibge.gov.br/values"
TABLES = {
    "10145": {
        "title": "Resident population, total and diagnosed with autism, by sex and age group",
        "variables": ["93", "13267", "13408"],
    },
    "10147": {
        "title": "Resident population, total and diagnosed with autism, by colour or race",
        "variables": ["93", "13267", "13408"],
    },
}
USER_AGENT = "global-autism-statistics/1.0 (research; reproducible public-data extraction)"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch_bytes(url: str, timeout: int, retries: int) -> bytes:
    request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    last_error: Exception | None = None
    for attempt in range(retries + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                if response.status != 200:
                    raise RuntimeError(f"Unexpected HTTP status: {response.status}")
                return response.read()
        except (HTTPError, URLError, TimeoutError, RuntimeError) as exc:
            last_error = exc
            logging.warning("Request attempt %s/%s failed: %s", attempt + 1, retries + 1, exc)
    raise RuntimeError(f"SIDRA request failed after {retries + 1} attempts: {last_error}")


def write_csv(path: Path, header: dict, rows: list[dict]) -> None:
    # SIDRA's first JSON object maps stable field codes to Portuguese labels.
    fieldnames = list(header.values())
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({header[key]: value for key, value in row.items() if key in header})


def extract_table(table_id: str, output_dir: Path, timeout: int, retries: int) -> dict:
    spec = TABLES[table_id]
    url = f"{BASE_URL}/t/{table_id}/n1/all/v/{','.join(spec['variables'])}/p/2022"
    logging.info("Requesting SIDRA table %s: %s", table_id, url)
    raw_bytes = fetch_bytes(url, timeout, retries)

    try:
        payload = json.loads(raw_bytes.decode("utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Table {table_id}: response is not valid UTF-8 JSON: {exc}") from exc

    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[0], dict):
        raise RuntimeError(f"Table {table_id}: unexpected SIDRA response structure")

    header = payload[0]
    rows = payload[1:]
    if not rows:
        raise RuntimeError(f"Table {table_id}: API returned no observations")

    raw_path = output_dir / f"sidra_{table_id}_2022_raw.json"
    csv_path = output_dir / f"sidra_{table_id}_2022.csv"
    raw_path.write_bytes(raw_bytes)
    write_csv(csv_path, header, rows)

    return {
        "table_id": table_id,
        "title": spec["title"],
        "url": url,
        "raw_file": raw_path.name,
        "raw_sha256": sha256_file(raw_path),
        "csv_file": csv_path.name,
        "csv_sha256": sha256_file(csv_path),
        "observation_count": len(rows),
        "response_header": header,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", type=Path, default=Path("data/raw/brazil/sidra"),
                        help="Root directory for timestamped raw extracts (default: data/raw/brazil/sidra)")
    parser.add_argument("--timeout", type=int, default=60, help="HTTP timeout in seconds (default: 60)")
    parser.add_argument("--retries", type=int, default=3, help="Retries after the first request (default: 3)")
    parser.add_argument("--tables", nargs="+", choices=sorted(TABLES), default=sorted(TABLES),
                        help="SIDRA table IDs to extract (default: both 10145 and 10147)")
    args = parser.parse_args()

    if args.timeout <= 0 or args.retries < 0:
        parser.error("--timeout must be positive and --retries cannot be negative")

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_dir = args.output_root / run_id
    output_dir.mkdir(parents=True, exist_ok=False)

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    table_results = []
    errors = []

    for table_id in args.tables:
        try:
            table_results.append(extract_table(table_id, output_dir, args.timeout, args.retries))
        except Exception as exc:  # Keep a clear run record if one table fails.
            logging.exception("Failed to extract table %s", table_id)
            errors.append({"table_id": table_id, "error": str(exc)})

    manifest = {
        "project": "Global Autism Statistics",
        "country_iso3": "BRA",
        "source_publisher": "Instituto Brasileiro de Geografia e Estatistica (IBGE)",
        "api": BASE_URL,
        "reference_period": "2022",
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": run_id,
        "requested_tables": args.tables,
        "results": table_results,
        "errors": errors,
        "notes": [
            "Raw JSON files preserve the API response bytes.",
            "CSV headers are mapped using the first SIDRA response object.",
            "This extraction does not establish whether the table release is preliminary or definitive.",
            "Do not overwrite earlier timestamped runs; compare vintages explicitly.",
        ],
    }
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    logging.info("Run directory: %s", output_dir)
    logging.info("Manifest: %s", manifest_path)
    for result in table_results:
        logging.info("Table %s: %s observations; raw SHA-256 %s",
                     result["table_id"], result["observation_count"], result["raw_sha256"])

    if errors:
        logging.error("%s table(s) failed. See manifest: %s", len(errors), manifest_path)
        return 1
    logging.info("Extraction completed successfully for %s table(s).", len(table_results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
