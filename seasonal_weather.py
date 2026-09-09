import csv
import io
import json
import os
from datetime import datetime, date, timedelta
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
import time
import random

from config.runtime import HTTP_RETRY_ATTEMPTS, HTTP_RETRY_BACKOFF_SECONDS, SEASON_START_MONTH, SEASON_START_DAY

DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
SEASONAL_DIR = os.path.join(DATA_DIR, "seasonal_weather")

DATAMART_HOURLY_BASE = "https://dd.weather.gc.ca/today/climate/observations/hourly/csv"

DATETIME_KEYS = [
    "LOCAL_DATE",
    "Date/Time (LST)",
    "Date/Time",
    "date_time",
    "datetime"
]

TEMP_KEYS = [
    "TEMP",
    "Temp (°C)",
    "Temp (C)",
    "temperature",
    "temp_c"
]

RH_KEYS = [
    "RELATIVE_HUMIDITY",
    "Rel Hum (%)",
    "RH",
    "rh"
]

DEWPOINT_KEYS = [
    "DEW_POINT_TEMP",
    "Dew Point Temp (°C)",
    "dewpoint_c"
]

PRECIP_KEYS = [
    "PRECIP_AMOUNT",
    "Precip. Amount (mm)",
    "precip_mm"
]

WEATHER_KEYS = [
    "WEATHER_ENG_DESC",
    "Weather",
    "weather"
]

WIND_SPEED_KEYS = [
    "WIND_SPEED",
    "Wind Spd (km/h)",
    "wind_speed_kmh"
]

WIND_DIR_KEYS = [
    "WIND_DIRECTION",
    "Wind Dir (10s deg)",
    "wind_dir"
]


def log(message):
    print(message, flush=True)


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def normalize_list(payload):
    if isinstance(payload, list):
        return payload

    if isinstance(payload, dict):
        output = []
        for item_id, value in payload.items():
            if isinstance(value, dict):
                item = dict(value)
                item.setdefault("id", item_id)
                output.append(item)
        return output

    return []


def load_stations(stations_file="stations.json"):
    return normalize_list(load_json(stations_file, default=[]))


def station_by_id(station_id, stations_file="stations.json"):
    for station in load_stations(stations_file):
        if station.get("id") == station_id:
            return station
    return None


def first_present(row, keys):
    for key in keys:
        if key in row and row.get(key) not in (None, ""):
            return row.get(key)
    return None


def as_float(value):
    if value in (None, "", "NA", "N/A", "NaN", "nan", "--"):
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
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M",
        "%Y-%m-%dT%H:%M:%S",
        "%Y/%m/%d %H:%M",
        "%Y/%m/%d %H:%M:%S",
        "%d/%m/%Y %H:%M",
        "%d/%m/%Y %H:%M:%S"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).replace(
                tzinfo=None,
                minute=0,
                second=0,
                microsecond=0
            )
        except ValueError:
            pass

    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(
            tzinfo=None,
            minute=0,
            second=0,
            microsecond=0
        )
    except ValueError:
        return None


def normalize_datetime_to_hour(dt):
    if dt is None:
        return None
    return dt.replace(minute=0, second=0, microsecond=0)


def hour_key_from_record(record):
    dt = parse_datetime(record.get("datetime"))
    if dt is None:
        return None
    return normalize_datetime_to_hour(dt).strftime("%Y-%m-%dT%H")


def season_start_for_year(year):
    return date(year, SEASON_START_MONTH, SEASON_START_DAY)


def current_weather_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "weather.json")


def seasonal_weather_path(station_id, year):
    return os.path.join(SEASONAL_DIR, station_id, f"seasonal_weather_{year}.json")


def datamart_hourly_url(province, climate_id, year):
    province = province.upper()
    return f"{DATAMART_HOURLY_BASE}/{province}/climate_hourly_{province}_{climate_id}_{year}_P1H.csv"


def download_text(url, timeout=60):
    request = Request(url, headers={"User-Agent": "Disease-modeling-program/1.0"})

    max_attempts = HTTP_RETRY_ATTEMPTS
    backoff_factor = HTTP_RETRY_BACKOFF_SECONDS

    for attempt in range(1, max_attempts + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                content = response.read()

            # Try multiple encodings - ECCC sends CSV in latin-1, not UTF-8
            encodings = ["utf-8-sig", "utf-8", "latin-1", "iso-8859-1", "windows-1252", "cp1252"]
            for encoding in encodings:
                try:
                    return content.decode(encoding)
                except (UnicodeDecodeError, LookupError):
                    continue
            # Fallback to utf-8 with error replacement if all fail
            return content.decode("utf-8", errors="replace")

        except HTTPError as e:
            code = getattr(e, "code", None)
            if code and 500 <= code < 600 and attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                time.sleep(max(0, delay + jitter))
                continue
            raise

        except (URLError, TimeoutError, OSError) as e:
            if attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                time.sleep(max(0, delay + jitter))
                continue
            raise


def row_to_hourly_record(row, station_id):
    dt = parse_datetime(first_present(row, DATETIME_KEYS))
    if dt is None:
        return None

    dt = normalize_datetime_to_hour(dt)

    return {
        "datetime": dt.strftime("%Y-%m-%dT%H:%M:%S"),
        "date": dt.date().isoformat(),
        "hour": dt.hour,
        "station_id": station_id,
        "temp_c": as_float(first_present(row, TEMP_KEYS)),
        "rh": as_float(first_present(row, RH_KEYS)),
        "dewpoint_c": as_float(first_present(row, DEWPOINT_KEYS)),
        "precip_mm": as_float(first_present(row, PRECIP_KEYS)),
        "wind_speed_kmh": as_float(first_present(row, WIND_SPEED_KEYS)),
        "wind_dir": first_present(row, WIND_DIR_KEYS),
        "weather": first_present(row, WEATHER_KEYS),
        "source": "eccc_msc_datamart_hourly_climate_csv"
    }


def parse_hourly_csv(csv_text, station_id, start_date, end_date):
    records = []
    reader = csv.DictReader(io.StringIO(csv_text))

    for row in reader:
        record = row_to_hourly_record(row, station_id)
        if not record:
            continue

        dt = parse_datetime(record.get("datetime"))
        if dt is None:
            continue

        if dt.date() < start_date or dt.date() > end_date:
            continue

        records.append(record)

    records.sort(key=lambda item: item["datetime"])
    return records


def load_existing_current_weather(station_id):
    payload = load_json(current_weather_path(station_id), default=None)
    if not payload:
        return {
            "station_id": station_id,
            "hourly": [],
            "data_quality": {
                "status": "missing",
                "notes": ["No current weather.json file found."]
            }
        }
    return payload


def load_fallback_current_weather(station_id, current_records=None):
    if current_records is None:
        current_payload = load_existing_current_weather(station_id)
        current_records = current_payload.get("hourly", [])

    current_first, current_last = record_date_bounds(current_records)
    cutoff = date.today() - timedelta(days=7)
    best_payload = None
    best_last_date = None

    for candidate_id in ["deerlake", "badger_aut", "cormack_rcs", "terra_nova_nat_park_cs", "winterland_branch_hill"]:
        if candidate_id == station_id:
            continue

        payload = load_existing_current_weather(candidate_id)
        hourly = payload.get("hourly", [])
        if not isinstance(hourly, list) or not hourly:
            continue

        first_date, last_date = record_date_bounds(hourly)
        if first_date is None or last_date is None:
            continue

        if last_date < cutoff:
            continue

        if current_last is None or last_date > current_last:
            if best_payload is None or last_date > best_last_date or (
                last_date == best_last_date and len(hourly) > len(best_payload.get("hourly", []))
            ):
                best_payload = payload
                best_last_date = last_date

    return best_payload


def normalize_current_record(record):
    copied = dict(record)

    dt = parse_datetime(copied.get("datetime"))
    if dt is not None:
        dt = normalize_datetime_to_hour(dt)
        copied["datetime"] = dt.strftime("%Y-%m-%dT%H:%M:%S")
        copied["date"] = dt.date().isoformat()
        copied["hour"] = dt.hour

    return copied


def merge_records(primary_records, fallback_records):
    """
    Merge by normalized hour key.

    Seasonal records are primary. Current records are fallback/refresh records.
    Exact timestamp matching is not used because some local files may be stamped
    at :30 while ECCC seasonal hourly files are stamped at :00.
    """
    merged = {}

    for record in fallback_records or []:
        normalized = normalize_current_record(record)
        key = hour_key_from_record(normalized)
        if key:
            merged[key] = normalized

    for record in primary_records or []:
        normalized = normalize_current_record(record)
        key = hour_key_from_record(normalized)
        if key:
            merged[key] = normalized

    return [merged[key] for key in sorted(merged.keys())]


def record_date_bounds(records):
    if not records:
        return None, None

    dates = []
    for record in records:
        dt = parse_datetime(record.get("datetime"))
        if dt:
            dates.append(dt.date())

    if not dates:
        return None, None

    return min(dates), max(dates)


def expected_hourly_timestamps(start_date, end_date):
    if start_date is None or end_date is None:
        return set()

    if end_date < start_date:
        return set()

    expected = set()
    cursor = datetime.combine(start_date, datetime.min.time())
    end_dt = datetime.combine(end_date, datetime.min.time()) + timedelta(hours=23)

    while cursor <= end_dt:
        expected.add(normalize_datetime_to_hour(cursor).strftime("%Y-%m-%dT%H:%M:%S"))
        cursor += timedelta(hours=1)

    return expected


def missing_hour_count(records, start_date, end_date):
    if not records:
        return 0

    expected = expected_hourly_timestamps(start_date, end_date)
    if not expected:
        return 0

    actual = set()
    for record in records:
        dt = parse_datetime(record.get("datetime"))
        if dt is None:
            continue
        dt = normalize_datetime_to_hour(dt)
        if start_date <= dt.date() <= end_date:
            actual.add(dt.strftime("%Y-%m-%dT%H:%M:%S"))

    return len(expected - actual)


def cache_has_complete_march1_coverage(payload, start_date, as_of_date=None):
    if not payload:
        return False

    hourly = payload.get("hourly", [])
    if not hourly:
        return False

    first_date, last_date = record_date_bounds(hourly)
    if first_date is None or last_date is None:
        return False

    if as_of_date is None:
        as_of_date = date.today()

    freshness_cutoff = as_of_date - timedelta(days=7)
    if first_date > start_date or last_date < freshness_cutoff:
        return False

    missing_hours = missing_hour_count(hourly, start_date, freshness_cutoff)
    return missing_hours == 0


def load_seasonal_weather_for_station(
    station_id,
    year=None,
    stations_file="stations.json",
    allow_download=True,
    force_download_if_incomplete=True
):
    if year is None:
        year = datetime.now().year

    station = station_by_id(station_id, stations_file=stations_file)
    current_payload = load_existing_current_weather(station_id)
    current_records = current_payload.get("hourly", [])

    fallback_payload = load_fallback_current_weather(station_id, current_records=current_records)
    if fallback_payload and fallback_payload.get("hourly"):
        fallback_records = fallback_payload.get("hourly", [])
        fallback_first, fallback_last = record_date_bounds(fallback_records)
        current_first, current_last = record_date_bounds(current_records)

        if not current_records or (current_first is None or current_last is None or current_last < fallback_last):
            current_payload = fallback_payload
            current_records = fallback_records

    start_date = season_start_for_year(year)
    end_date = datetime.now().date()

    if not station:
        payload = dict(current_payload)
        payload.setdefault("data_quality", {})
        payload["data_quality"]["seasonal_weather"] = {
            "status": "unavailable",
            "reason": f"Station {station_id} not found in stations.json.",
            "season_start_date": start_date.isoformat()
        }
        return payload

    province = station.get("province", "NL")
    climate_id = station.get("climate_id")

    if not climate_id:
        payload = dict(current_payload)
        payload.setdefault("data_quality", {})
        payload["data_quality"]["seasonal_weather"] = {
            "status": "unavailable",
            "reason": f"Station {station_id} has no climate_id.",
            "season_start_date": start_date.isoformat()
        }
        return payload

    output_path = seasonal_weather_path(station_id, year)
    cached_payload = load_json(output_path, default=None)

    if cached_payload and cached_payload.get("hourly"):
        if cache_has_complete_march1_coverage(cached_payload, start_date, as_of_date=end_date):
            first_date, last_date = record_date_bounds(cached_payload.get("hourly", []))
            log(
                f"  Seasonal weather cache found and complete for {station_id}: "
                f"{len(cached_payload.get('hourly', []))} records, first={first_date}, last={last_date}"
            )
            return cached_payload

        if not allow_download or not force_download_if_incomplete:
            log(f"  Seasonal weather cache found but incomplete for {station_id}; using cached fallback.")
            if current_records and current_records != cached_payload.get("hourly", []):
                merged_records = merge_records(primary_records=cached_payload.get("hourly", []), fallback_records=current_records)
                if len(merged_records) > len(cached_payload.get("hourly", [])):
                    cached_payload["hourly"] = merged_records
                    cached_payload["data_quality"]["seasonal_weather"]["notes"].append("Merged stale cached seasonal records with newer current weather fallback.")
                    save_json(output_path, cached_payload)
            return cached_payload

        log(f"  Seasonal weather cache found but incomplete for {station_id}; retrying download.")

    seasonal_records = []
    source_url = datamart_hourly_url(province, climate_id, year)
    download_status = "not_attempted"
    download_error = None

    if allow_download:
        try:
            log(f"  Downloading seasonal hourly weather for {station_id}: {source_url}")
            csv_text = download_text(source_url)
            seasonal_records = parse_hourly_csv(
                csv_text=csv_text,
                station_id=station_id,
                start_date=start_date,
                end_date=end_date
            )
            download_status = "ok"
            log(f"  Seasonal hourly records downloaded for {station_id}: {len(seasonal_records)}")
        except (HTTPError, URLError, TimeoutError, Exception) as exc:
            download_status = "failed"
            download_error = str(exc)
            log(f"  Seasonal weather download failed for {station_id}: {exc}")

    # If the seasonal download failed or is sparse, fall back to the latest current weather payload.
    if seasonal_records:
        merged_records = merge_records(
            primary_records=seasonal_records,
            fallback_records=current_records
        )
    else:
        merged_records = list(current_records)

    first_date, last_date = record_date_bounds(merged_records)
    coverage_complete = bool(first_date and first_date <= start_date)

    # If the current weather payload already spans the relevant period, treat it as usable for Delia.
    if not seasonal_records and current_records:
        current_first, current_last = record_date_bounds(current_records)
        if current_first and current_last and current_first <= start_date:
            coverage_complete = True

    payload = {
        "station_id": station_id,
        "station_name": station.get("name", station_id),
        "source": "seasonal_weather_loader",
        "season_start_date": start_date.isoformat(),
        "year": year,
        "hourly": merged_records,
        "data_quality": {
            "status": "ok" if merged_records else "unavailable",
            "seasonal_weather": {
                "status": "ok" if coverage_complete else "incomplete",
                "download_status": download_status,
                "download_error": download_error,
                "source_url": source_url,
                "season_start_date": start_date.isoformat(),
                "first_record_date": first_date.isoformat() if first_date else None,
                "last_record_date": last_date.isoformat() if last_date else None,
                "seasonal_records_downloaded": len(seasonal_records),
                "current_records_merged": len(current_records),
                "merged_records": len(merged_records),
                "coverage_complete_from_march_1": coverage_complete,
                "notes": [
                    "Seasonal weather is used for Delia degree-day accumulation.",
                    "Current weather records are merged by normalized hour key as fallback/refresh records.",
                    "Seasonal ECCC records are preferred over overlapping current records.",
                    "Temperature gapfill is applied later by network_gapfill.py.",
                    "If coverage_complete_from_march_1 is false, Delia seasonal DD remains incomplete."
                ]
            }
        }
    }

    save_json(output_path, payload)
    log(
        f"  Seasonal weather prepared for {station_id}: "
        f"{len(merged_records)} records, first={first_date}, last={last_date}, "
        f"march1_complete={coverage_complete}"
    )

    return payload