import csv
import json
import os
from datetime import datetime


FORECAST_DIR = os.path.join("data", "forecast")


def as_float(value):
    if value in (None, "", "NA", "N/A", "NaN", "nan"):
        return None

    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def parse_datetime(value):
    if value is None:
        return None

    value = str(value).strip()

    formats = [
        "%Y-%m-%dT%H:%M",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            pass

    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        return None


def station_forecast_dir(station_id):
    return os.path.join(FORECAST_DIR, station_id)


def station_forecast_csv_path(station_id):
    return os.path.join(station_forecast_dir(station_id), "forecast.csv")


def station_forecast_json_path(station_id):
    return os.path.join(station_forecast_dir(station_id), "forecast.json")


def normalize_record(row, station_id):
    dt = parse_datetime(row.get("datetime"))

    if dt is None:
        return None

    return {
        "datetime": dt.isoformat(timespec="minutes"),
        "date": dt.date().isoformat(),
        "hour": dt.hour,
        "type": "forecast",
        "station_id": station_id,
        "temp_c": as_float(row.get("temp_c")),
        "dewpoint_c": as_float(row.get("dewpoint_c")),
        "rh": as_float(row.get("rh")),
        "precip_mm": as_float(row.get("precip_mm")),
        "wind_kmh": as_float(row.get("wind_kmh")),
        "weather": row.get("weather", ""),
        "precip_probability_percent": as_float(row.get("precip_probability_percent")),
        "source": row.get("source", "forecast"),
        "forecast_location_name": row.get("forecast_location_name", ""),
        "forecast_site_code": row.get("forecast_site_code", "")
    }


def load_forecast_csv(station_id, path):
    if not os.path.exists(path):
        return []

    records = []

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            record = normalize_record(row, station_id)

            if record is not None:
                records.append(record)

    records.sort(key=lambda item: item["datetime"])

    return records


def load_forecast_json(station_id, path):
    if not os.path.exists(path):
        return []

    with open(path, "r", encoding="utf-8") as f:
        payload = json.load(f)

    raw_records = payload.get("hourly", [])

    records = []

    for row in raw_records:
        record = normalize_record(row, station_id)

        if record is not None:
            records.append(record)

    records.sort(key=lambda item: item["datetime"])

    return records


def completeness_score(record):
    score = 0

    for key in [
        "temp_c",
        "dewpoint_c",
        "rh",
        "precip_mm",
        "wind_kmh",
        "weather",
        "precip_probability_percent"
    ]:
        if record.get(key) not in (None, ""):
            score += 1

    return score


def load_station_forecast(station_id):
    records = []

    csv_path = station_forecast_csv_path(station_id)
    json_path = station_forecast_json_path(station_id)

    records.extend(load_forecast_csv(station_id, csv_path))
    records.extend(load_forecast_json(station_id, json_path))

    by_datetime = {}

    for record in records:
        dt = record.get("datetime")

        if not dt:
            continue

        existing = by_datetime.get(dt)

        if existing is None:
            by_datetime[dt] = record
        elif completeness_score(record) > completeness_score(existing):
            by_datetime[dt] = record

    output = list(by_datetime.values())
    output.sort(key=lambda item: item["datetime"])

    return output