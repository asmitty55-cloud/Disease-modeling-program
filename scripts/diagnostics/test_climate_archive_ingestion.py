#!/usr/bin/env python3
"""Prototype parser for ECCC Climate Archive hourly reports.

This is a diagnostic script only. It is intentionally standalone and does not modify
production code. It checks whether the official Climate Archive hourly report for a
station exposes the fields required by weather_engine.py.

The script fetches the public page for climate_id 8401295 and attempts to parse the
per-hour values into the same record shape expected by weather_engine.load_eccc_csv().
"""

import json
import re
import urllib.request
from datetime import datetime
from html import unescape
from typing import Dict, Iterable, List, Tuple

URL = (
    "https://climate.weather.gc.ca/climate_data/hourly_data_e.html"
    "?searchType=stnName&optLimit=yearRange&StartYear=1840&EndYear=2026&Line=1"
    "&searchMethod=contains&Month=8&Day=28&txtStationName=Cormack%20RCS"
    "&timeframe=1&Year=2026&climate_id=8401295&Prov=NL"
)

REQUIRED_FIELDS = {
    "datetime": [
        "date/time (lst)",
        "local_date",
        "local_datetime",
        "date/time",
        "datetime",
        "time",
    ],
    "temp_c": [
        "temp (°c)",
        "temp (c)",
        "temperature",
        "temp",
    ],
    "dewpoint_c": [
        "dew point temp (°c)",
        "dew point temp (c)",
        "dew point",
    ],
    "rh": [
        "rel hum (%)",
        "relative humidity",
        "rel_hum",
    ],
    "precip_mm": [
        "precip. amount (mm)",
        "precip amount",
        "precipitation",
    ],
    "wind_kmh": [
        "wind spd (km/h)",
        "wind speed",
        "wind",
    ],
    "weather": [
        "weather",
        "condition",
    ],
}


def fetch_page(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Ag-DSS-Archive-Prototype/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response:
        body = response.read().decode("utf-8", errors="replace")
    return body


def normalize_label(value: str) -> str:
    text = unescape((value or "")).replace("&nbsp;", " ").replace("\xa0", " ")
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def extract_rows(html: str) -> List[List[str]]:
    rows: List[List[str]] = []
    for tr in re.finditer(r"<tr\b[^>]*>(.*?)</tr>", html, flags=re.I | re.S):
        row_html = tr.group(1)
        cells = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row_html, flags=re.I | re.S)
        if not cells:
            continue
        vals = []
        for cell in cells:
            text = re.sub(r"<.*?>", " ", cell)
            text = unescape(text)
            text = text.replace("\xa0", " ")
            text = re.sub(r"\s+", " ", text).strip()
            vals.append(text)
        rows.append(vals)
    return rows


def label_matches(label: str, candidates: Iterable[str]) -> bool:
    label_norm = normalize_label(label)
    for candidate in candidates:
        if candidate in label_norm:
            return True
    return False


def find_header_index(rows: List[List[str]]) -> Dict[str, int]:
    mapping: Dict[str, int] = {}
    for row in rows:
        for idx, cell in enumerate(row):
            label = normalize_label(cell)
            if not label:
                continue
            for field, candidates in REQUIRED_FIELDS.items():
                if label_matches(label, candidates):
                    mapping[field] = idx
                    break
    return mapping


def parse_time_cell(value: str) -> str:
    v = (value or "").strip()
    if not v:
        return ""
    if re.fullmatch(r"\d{1,2}:\d{2}", v):
        return v
    return v


def clean_numeric(value: str):
    if value is None:
        return None
    text = (value or "").strip()
    if not text or text.lower() in {"na", "n/a", "", "--", "—", "missing"}:
        return None
    text = text.replace(",", "")
    try:
        return float(text)
    except ValueError:
        return None


def parse_report_date(html: str) -> str:
    m = re.search(r"Hourly Data Report for ([A-Za-z]+ \d{1,2}, \d{4})", html)
    if not m:
        return "2026-08-28"
    date_text = m.group(1)
    try:
        return datetime.strptime(date_text, "%B %d, %Y").strftime("%Y-%m-%d")
    except ValueError:
        try:
            return datetime.strptime(date_text, "%B %d, %Y").strftime("%Y-%m-%d")
        except ValueError:
            return "2026-08-28"


def parse_archive_hourly_records(html: str) -> Dict[str, object]:
    rows = extract_rows(html)
    mapping = find_header_index(rows)
    if not mapping:
        raise ValueError("Could not identify hourly table headers in the Climate Archive page.")

    report_date = parse_report_date(html)
    sample_records: List[Dict[str, object]] = []
    header_row_index = None
    for idx, row in enumerate(rows):
        if any(normalize_label(cell) for cell in row):
            if any(field in mapping for field in ["temp_c", "rh", "precip_mm", "wind_kmh"]):
                header_row_index = idx
                break

    if header_row_index is None:
        raise ValueError("No hourly data table header found in the archive page.")

    data_rows = rows[header_row_index + 1 :]
    for row in data_rows:
        if len(row) < max(mapping.values()) + 1:
            continue

        time_index = mapping.get("datetime", 0)
        time_value = row[time_index] if time_index < len(row) else ""
        parsed_time = parse_time_cell(time_value)
        if not parsed_time:
            continue

        row_record = {
            "date": report_date,
            "time": parsed_time,
            "datetime": f"{report_date} {parsed_time}",
            "temp_c": clean_numeric(row[mapping["temp_c"]]) if "temp_c" in mapping else None,
            "dewpoint_c": clean_numeric(row[mapping["dewpoint_c"]]) if "dewpoint_c" in mapping else None,
            "rh": clean_numeric(row[mapping["rh"]]) if "rh" in mapping else None,
            "precip_mm": clean_numeric(row[mapping["precip_mm"]]) if "precip_mm" in mapping else None,
            "wind_kmh": clean_numeric(row[mapping["wind_kmh"]]) if "wind_kmh" in mapping else None,
            "weather": row[mapping["weather"]] if "weather" in mapping else "",
        }

        if any(v is not None for k, v in row_record.items() if k not in {"date", "time", "datetime", "weather"}):
            sample_records.append(row_record)
        if len(sample_records) >= 5:
            break

    return {
        "field_mapping": mapping,
        "required_fields": REQUIRED_FIELDS,
        "sample_records": sample_records,
        "page_url": URL,
    }


def assess_compatibility(mapping: Dict[str, int], sample_records: List[Dict[str, object]]) -> Dict[str, object]:
    results = {}
    for field in ["temp_c", "dewpoint_c", "rh", "precip_mm", "wind_kmh", "weather"]:
        results[field] = field in mapping

    required_present = all(results.values())
    return {
        "all_required_fields_present": required_present,
        "field_support": results,
        "sample_record_count": len(sample_records),
    }


def main() -> None:
    page = fetch_page(URL)
    parsed = parse_archive_hourly_records(page)
    compatibility = assess_compatibility(parsed["field_mapping"], parsed["sample_records"])

    print("Climate Archive hourly ingestion prototype")
    print("URL:", URL)
    print("\nField mapping:")
    for key, idx in parsed["field_mapping"].items():
        print(f"  {key}: column index {idx}")

    print("\nRequired fields by weather_engine.py:")
    for key, variants in REQUIRED_FIELDS.items():
        print(f"  {key}: {variants}")

    print("\nParsed sample records:")
    for record in parsed["sample_records"]:
        print(json.dumps(record, ensure_ascii=False, sort_keys=True))

    print("\nCompatibility assessment:")
    print(json.dumps(compatibility, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
