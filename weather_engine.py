import csv
import os
import re
import urllib.request
import time
import random
from html import unescape
from urllib.error import URLError, HTTPError
from datetime import datetime, timedelta
from urllib.parse import urlencode

from config.endpoints import DATAMART_HOURLY_BASE, REQUEST_TIMEOUT_SECONDS
from config.paths import STATIONS_FILE, WEATHER_DIR_STR
from config.runtime import HTTP_RETRY_ATTEMPTS, HTTP_RETRY_BACKOFF_SECONDS, MAX_GAP_FILL_HOURS
from config.settings import DEFAULT_STATION
from utils.json_utils import load_json, save_json
from utils.logging_utils import get_logger
from utils.path_utils import ensure_directory, resolve_path


WEATHER_DIR = WEATHER_DIR_STR
logger = get_logger("weather_engine")

ensure_directory(WEATHER_DIR)


def load_stations():
    stations = load_json(STATIONS_FILE, default=[])

    if stations is None:
        return []

    return stations


def get_station(station_id):
    for station in load_stations():
        if station.get("id") == station_id:
            return station

    raise ValueError(f"Unknown station_id: {station_id}")


def station_weather_dir(station_id):
    return resolve_path(WEATHER_DIR, station_id)


def station_raw_dir(station_id):
    return resolve_path(station_weather_dir(station_id), "raw")


def station_weather_json_path(station_id):
    return resolve_path(station_weather_dir(station_id), "weather.json")


def station_status_path(station_id):
    return resolve_path(station_weather_dir(station_id), "status.json")


def station_csv_candidates(station):
    station_id = station.get("id", "")
    climate_id = station.get("climate_id", "")

    candidates = []

    if station.get("csv_path"):
        candidates.append(station["csv_path"])

    if station_id:
        candidates.append(os.path.join(WEATHER_DIR, station_id + ".csv"))
        candidates.append(os.path.join(station_weather_dir(station_id), "raw.csv"))

    if climate_id:
        candidates.append(os.path.join(WEATHER_DIR, climate_id + ".csv"))
        candidates.append(os.path.join(station_weather_dir(station_id), "raw.csv"))

    if station_id == "deerlake" or climate_id == "8401502":
        candidates.append(os.path.join(WEATHER_DIR, "deer_lake.csv"))

    return candidates


def find_station_csv(station):
    for path in station_csv_candidates(station):
        if os.path.exists(path):
            return path

    return None


def as_float(value):
    if value in (None, "", "NA", "NaN", "nan"):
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
        "%Y/%m/%d %H:%M",
        "%Y/%m/%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%S%z"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).replace(tzinfo=None)
        except ValueError:
            pass

    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        return None


def safe_text(value):
    if value is None:
        return ""

    value = str(value).strip()

    if value.upper() == "NA":
        return ""

    return value


def first_existing_value(row, keys):
    for key in keys:
        if key in row and row.get(key) not in (None, ""):
            return row.get(key)

    return None


def open_with_encoding_fallback(path, encodings=["utf-8-sig", "utf-8", "latin-1", "iso-8859-1", "windows-1252", "cp1252"]):
    """
    Try opening a file with multiple encodings in sequence.
    Returns the file object or raises the last encoding error if all fail.
    """
    last_error = None
    
    for encoding in encodings:
        try:
            f = open(path, "r", encoding=encoding, newline="")
            # Test encoding by reading first chunk
            f.seek(0)
            f.read(4096)
            f.seek(0)
            return f
        except UnicodeDecodeError as e:
            last_error = e
            try:
                f.close()
            except:
                pass
            continue
    
    if last_error:
        raise last_error
    raise FileNotFoundError(f"Could not open {path} with any supported encoding")


def load_eccc_csv(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Weather CSV not found: {path}")

    records = []

    with open_with_encoding_fallback(path) as f:
        reader = csv.DictReader(f)

        for row in reader:
            dt_value = first_existing_value(row, [
                "Date/Time (LST)",
                "LOCAL_DATE",
                "LOCAL_DATETIME",
                "Date/Time",
                "Datetime",
                "datetime"
            ])

            dt = parse_datetime(dt_value)

            if dt is None:
                continue

            station_name = first_existing_value(row, [
                "Station Name",
                "STATION_NAME",
                "station_name"
            ])

            climate_id = first_existing_value(row, [
                "Climate ID",
                "CLIMATE_IDENTIFIER",
                "climate_id"
            ])

            temp_c = as_float(first_existing_value(row, [
                "Temp (°C)",
                "TEMP",
                "TEMP_C",
                "temp_c"
            ]))

            dewpoint_c = as_float(first_existing_value(row, [
                "Dew Point Temp (°C)",
                "DEW_POINT_TEMP",
                "DEW_POINT_TEMP_C",
                "dewpoint_c"
            ]))

            rh = as_float(first_existing_value(row, [
                "Rel Hum (%)",
                "RELATIVE_HUMIDITY",
                "REL_HUM",
                "rh"
            ]))

            precip_mm = as_float(first_existing_value(row, [
                "Precip. Amount (mm)",
                "PRECIP_AMOUNT",
                "PRECIP_AMOUNT_MM",
                "precip_mm"
            ]))

            wind_kmh = as_float(first_existing_value(row, [
                "Wind Spd (km/h)",
                "WIND_SPEED",
                "WIND_SPEED_KMH",
                "wind_kmh"
            ]))

            weather_text = safe_text(first_existing_value(row, [
                "Weather",
                "WEATHER",
                "weather"
            ]))

            record = {
                "datetime": dt.isoformat(timespec="minutes"),
                "date": dt.date().isoformat(),
                "hour": dt.hour,
                "type": "observed",
                "source": "observed",
                "station_name": station_name or "",
                "climate_id": str(climate_id or ""),
                "temp_c": temp_c,
                "dewpoint_c": dewpoint_c,
                "rh": rh,
                "precip_mm": precip_mm,
                "wind_kmh": wind_kmh,
                "weather": weather_text,
                "filled": False,
                "quality": "observed",
                "quality_flags": []
            }

            records.append(record)

    records.sort(key=lambda r: r["datetime"])

    return records


def inspect_weather_records(records):
    parsed_records = len(records)
    usable_temp_records = 0
    usable_rh_records = 0
    usable_temp_and_rh_records = 0
    usable_weather_text_records = 0
    usable_precip_records = 0

    first_datetime = None
    last_datetime = None

    for record in records:
        dt = parse_datetime(record.get("datetime"))

        if dt is not None:
            if first_datetime is None or dt < first_datetime:
                first_datetime = dt

            if last_datetime is None or dt > last_datetime:
                last_datetime = dt

        has_temp = record.get("temp_c") is not None
        has_rh = record.get("rh") is not None

        if has_temp:
            usable_temp_records += 1

        if has_rh:
            usable_rh_records += 1

        if has_temp and has_rh:
            usable_temp_and_rh_records += 1

        if record.get("weather"):
            usable_weather_text_records += 1

        if record.get("precip_mm") is not None:
            usable_precip_records += 1

    return {
        "parsed_records": parsed_records,
        "usable_temp_records": usable_temp_records,
        "usable_rh_records": usable_rh_records,
        "usable_temp_and_rh_records": usable_temp_and_rh_records,
        "usable_weather_text_records": usable_weather_text_records,
        "usable_precip_records": usable_precip_records,
        "first_datetime": first_datetime.isoformat(timespec="minutes") if first_datetime else None,
        "last_datetime": last_datetime.isoformat(timespec="minutes") if last_datetime else None
    }


def validate_raw_csv(path):
    if not os.path.exists(path):
        return {
            "validation_status": "file_missing",
            "file_exists": False,
            "file_size_bytes": 0,
            "parsed_records": 0,
            "usable_temp_records": 0,
            "usable_rh_records": 0,
            "usable_temp_and_rh_records": 0,
            "usable_weather_text_records": 0,
            "usable_precip_records": 0,
            "first_datetime": None,
            "last_datetime": None,
            "validation_notes": ["Raw CSV file does not exist."]
        }

    file_size = os.path.getsize(path)

    try:
        records = load_eccc_csv(path)
        inspection = inspect_weather_records(records)

        notes = []

        if inspection["parsed_records"] == 0:
            status = "downloaded_but_no_usable_records"
            notes.append("Raw CSV was downloaded, but no parseable hourly records were found.")
        elif inspection["usable_temp_records"] == 0:
            status = "downloaded_but_no_temperature"
            notes.append("Raw CSV was downloaded and parsed, but no usable temperature records were found.")
        elif inspection["usable_rh_records"] == 0:
            status = "downloaded_with_temp_only"
            notes.append("Raw CSV has usable temperature but no usable relative humidity records.")
        elif inspection["usable_temp_and_rh_records"] == 0:
            status = "downloaded_but_no_combined_temp_rh"
            notes.append("Raw CSV has temperature and RH records, but not in the same hourly rows.")
        else:
            status = "downloaded_and_usable"
            notes.append("Raw CSV has usable temperature and relative humidity records.")

        return {
            "validation_status": status,
            "file_exists": True,
            "file_size_bytes": file_size,
            **inspection,
            "validation_notes": notes
        }

    except Exception as exc:
        return {
            "validation_status": "downloaded_but_unparseable",
            "file_exists": True,
            "file_size_bytes": file_size,
            "parsed_records": 0,
            "usable_temp_records": 0,
            "usable_rh_records": 0,
            "usable_temp_and_rh_records": 0,
            "usable_weather_text_records": 0,
            "usable_precip_records": 0,
            "first_datetime": None,
            "last_datetime": None,
            "validation_notes": [
                "Raw CSV exists but could not be parsed.",
                str(exc)
            ]
        }


def build_datamart_url(station, year):
    province = station.get("province") or station.get("prov") or "NL"
    climate_id = station.get("climate_id", "")

    if not climate_id:
        return None

    filename = f"climate_hourly_{province}_{climate_id}_{year}_P1H.csv"

    return f"{DATAMART_HOURLY_BASE}/{province}/{filename}"


def normalize_archive_text(value):
    if value is None:
        return ""

    text = unescape(str(value)).replace("&nbsp;", " ").replace("\xa0", " ")
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def clean_archive_numeric(value):
    text = normalize_archive_text(value)
    if not text or text.lower() in {"na", "n/a", "--", "—", "missing"}:
        return ""

    text = text.replace(",", "")
    if text.lower().endswith("mm"):
        text = text[:-2].strip()
    if text.lower().endswith("%"):
        text = text[:-1].strip()
    if text.lower().endswith("c"):
        text = text[:-1].strip()

    try:
        return str(float(text))
    except ValueError:
        return text


def build_climate_archive_url(station, year, month=None, day=None):
    province = station.get("province") or station.get("prov") or "NL"
    climate_id = station.get("climate_id", "")
    station_name = station.get("name", "") or station.get("id", "")

    if not climate_id:
        return None

    now = datetime.now()
    target_year = int(year)
    target_month = int(month) if month is not None else now.month
    target_day = int(day) if day is not None else min(now.day, 1)

    if target_month < 1 or target_month > 12:
        target_month = now.month
    if target_day < 1 or target_day > 31:
        target_day = 1

    params = {
        "searchType": "stnName",
        "optLimit": "yearRange",
        "StartYear": "1840",
        "EndYear": str(target_year),
        "Line": "1",
        "searchMethod": "contains",
        "Month": str(target_month),
        "Day": str(target_day),
        "txtStationName": station_name,
        "timeframe": "1",
        "Year": str(target_year),
        "climate_id": climate_id,
        "Prov": province,
    }

    return "https://climate.weather.gc.ca/climate_data/hourly_data_e.html?" + urlencode(params)


def days_in_month(year, month):
    if month == 12:
        next_month = datetime(year + 1, 1, 1)
    else:
        next_month = datetime(year, month + 1, 1)

    return (next_month - datetime(year, month, 1)).days


def parse_climate_archive_hourly_html(html, station, year=None, month=None, day=None):
    rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", html, flags=re.I | re.S)
    if not rows:
        return []

    header_idx = None
    for idx, row_html in enumerate(rows):
        cells = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row_html, flags=re.I | re.S)
        labels = [normalize_archive_text(cell).lower() for cell in cells]
        if any("time" in label for label in labels) and any("temp" in label for label in labels):
            header_idx = idx
            break

    if header_idx is None:
        return []

    station_name = station.get("name") or station.get("id") or ""
    climate_id = station.get("climate_id", "")
    target_year = int(year) if year is not None else datetime.now().year
    target_month = int(month) if month is not None else datetime.now().month
    target_day = int(day) if day is not None else datetime.now().day

    parsed_rows = []
    for row_html in rows[header_idx + 1:]:
        cells = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row_html, flags=re.I | re.S)
        if not cells:
            continue

        values = [normalize_archive_text(cell) for cell in cells]
        if len(values) < 12:
            continue

        time_text = values[0]
        if not re.fullmatch(r"\d{1,2}:\d{2}", time_text):
            continue

        date_value = f"{target_year:04d}-{target_month:02d}-{target_day:02d}"
        dt_value = f"{date_value} {time_text}"

        temperature = clean_archive_numeric(values[1])
        dew_point = clean_archive_numeric(values[2])
        rh_value = clean_archive_numeric(values[3])
        precip_value = clean_archive_numeric(values[4])
        wind_value = clean_archive_numeric(values[6])
        weather_value = values[11] if len(values) > 11 else ""
        weather_text = "" if not weather_value or weather_value.lower().startswith("legend") else weather_value

        row = {
            "Date/Time (LST)": dt_value,
            "Station Name": station_name,
            "Climate ID": climate_id,
            "Temp (°C)": temperature,
            "Dew Point Temp (°C)": dew_point,
            "Rel Hum (%)": rh_value,
            "Precip. Amount (mm)": precip_value,
            "Wind Spd (km/h)": wind_value,
            "Weather": weather_text,
        }

        parsed_rows.append(row)

        if len(parsed_rows) >= 24:
            break

    return parsed_rows


def write_climate_archive_csv(rows, output_path):
    fieldnames = [
        "Date/Time (LST)",
        "Station Name",
        "Climate ID",
        "Temp (°C)",
        "Dew Point Temp (°C)",
        "Rel Hum (%)",
        "Precip. Amount (mm)",
        "Wind Spd (km/h)",
        "Weather",
    ]

    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

    return output_path


def download_climate_archive_hourly(station, year, output_path):
    url = build_climate_archive_url(station, year)
    if not url:
        return {
            "status": "no_climate_id",
            "year": year,
            "url": None,
            "path": output_path,
            "validation": {
                "validation_status": "no_climate_id",
                "parsed_records": 0,
                "usable_temp_records": 0,
                "usable_rh_records": 0
            }
        }

    now = datetime.now()
    target_year = int(year)
    months_to_fetch = list(range(1, 13 if target_year != now.year else now.month + 1))

    month_counts = {}
    merged_rows = {}
    months_retrieved = []
    representative_url = None

    logger.info("Climate Archive fallback for station=%s year=%s months=%s", station.get("id", DEFAULT_STATION), year, months_to_fetch)

    for month in months_to_fetch:
        month_rows = []
        max_day = days_in_month(target_year, month)
        if target_year == now.year and month == now.month:
            max_day = min(max_day, now.day)

        for day in range(1, max_day + 1):
            daily_url = build_climate_archive_url(station, target_year, month=month, day=day)
            if representative_url is None:
                representative_url = daily_url

            try:
                request = urllib.request.Request(daily_url, headers={"User-Agent": "Ag-DSS-Weather-Engine/1.0"})
                with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                    html = response.read().decode("utf-8", errors="replace")
            except Exception as exc:
                logger.warning("Climate Archive fetch failed for station=%s year=%s month=%s day=%s: %s", station.get("id", DEFAULT_STATION), target_year, month, day, exc)
                continue

            rows = parse_climate_archive_hourly_html(html, station, year=target_year, month=month, day=day)
            if not rows:
                continue

            month_rows.extend(rows)
            for row in rows:
                merged_rows[row["Date/Time (LST)"]] = row

        if month_rows:
            months_retrieved.append(month)
            month_counts[month] = len(month_rows)

    ordered_rows = sorted(merged_rows.values(), key=lambda row: row["Date/Time (LST)"])

    if not ordered_rows:
        validation = validate_raw_csv(output_path)
        return {
            "status": "download_failed",
            "year": year,
            "url": representative_url or url,
            "path": output_path,
            "months_retrieved": months_retrieved,
            "record_counts_per_month": month_counts,
            "merged_record_count": 0,
            "first_timestamp": None,
            "last_timestamp": None,
            "error": "Climate Archive monthly page aggregation did not contain parseable hourly table rows.",
            "validation": validation
        }

    write_climate_archive_csv(ordered_rows, output_path)
    validation = validate_raw_csv(output_path)
    status = "ok" if validation.get("validation_status") == "downloaded_and_usable" else validation.get("validation_status", "unknown")

    return {
        "status": status,
        "year": year,
        "url": representative_url or url,
        "path": output_path,
        "months_retrieved": months_retrieved,
        "record_counts_per_month": month_counts,
        "merged_record_count": len(ordered_rows),
        "first_timestamp": ordered_rows[0]["Date/Time (LST)"],
        "last_timestamp": ordered_rows[-1]["Date/Time (LST)"],
        "validation": validation
    }


def download_url_to_file(url, output_path):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Ag-DSS-Weather-Engine/1.0"
        }
    )

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Retry policy
    max_attempts = HTTP_RETRY_ATTEMPTS
    backoff_factor = HTTP_RETRY_BACKOFF_SECONDS

    for attempt in range(1, max_attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                content = response.read()

            with open(output_path, "wb") as f:
                f.write(content)

            return output_path

        except HTTPError as e:
            code = getattr(e, "code", None)
            # Retry on server errors (5xx)
            if code and 500 <= code < 600 and attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                sleep_for = max(0, delay + jitter)
                logger.warning("HTTPError %s on attempt %s for %s, retrying after %.2fs", code, attempt, url, sleep_for)
                time.sleep(sleep_for)
                continue
            raise

        except (URLError, TimeoutError, OSError) as e:
            # Transient network errors: retry
            if attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                sleep_for = max(0, delay + jitter)
                logger.warning("Network error on attempt %s for %s: %s; retrying after %.2fs", attempt, url, e, sleep_for)
                time.sleep(sleep_for)
                continue
            raise


def download_station_year(station, year):
    station_id = station.get("id", DEFAULT_STATION)
    url = build_datamart_url(station, year)
    logger.info("Starting weather download for station=%s year=%s url=%s", station_id, year, url)

    if url is None:
        return {
            "status": "no_climate_id",
            "year": year,
            "reason": "Station does not have a climate_id.",
            "url": None,
            "path": None,
            "validation": {
                "validation_status": "no_climate_id",
                "parsed_records": 0,
                "usable_temp_records": 0,
                "usable_rh_records": 0
            }
        }

    province = station.get("province") or "NL"
    climate_id = station.get("climate_id")
    filename = f"climate_hourly_{province}_{climate_id}_{year}_P1H.csv"
    output_path = os.path.join(station_raw_dir(station_id), filename)

    try:
        download_url_to_file(url, output_path)
        validation = validate_raw_csv(output_path)

        validation_status = validation.get("validation_status", "unknown")

        if validation_status == "downloaded_and_usable":
            status = "ok"
        elif validation_status == "downloaded_with_temp_only":
            status = "warning"
        else:
            status = validation_status

        logger.info("Weather download completed for station=%s year=%s status=%s", station_id, year, status)
        return {
            "status": status,
            "year": year,
            "url": url,
            "path": output_path,
            "validation": validation
        }

    except HTTPError as exc:
        if getattr(exc, "code", None) == 404:
            logger.warning("DataMart hourly URL returned 404 for station=%s year=%s; trying Climate Archive fallback.", station_id, year)
            return download_climate_archive_hourly(station, year, output_path)

        logger.exception("Weather download failed for station=%s year=%s", station_id, year)
        validation = validate_raw_csv(output_path)
        return {
            "status": "download_failed",
            "year": year,
            "url": url,
            "path": output_path,
            "error": str(exc),
            "validation": validation
        }

    except Exception as exc:
        logger.exception("Weather download failed for station=%s year=%s", station_id, year)
        validation = validate_raw_csv(output_path)

        return {
            "status": "download_failed",
            "year": year,
            "url": url,
            "path": output_path,
            "error": str(exc),
            "validation": validation
        }


def load_existing_weather_records(station_id):
    path = station_weather_json_path(station_id)

    payload = load_json(path, default=None)

    if not payload:
        return []

    hourly = payload.get("hourly", [])

    if not isinstance(hourly, list):
        return []

    return hourly


def latest_valid_datetime(records):
    latest = None

    for record in records:
        if record.get("temp_c") is None:
            continue

        dt = parse_datetime(record.get("datetime"))

        if dt is None:
            continue

        if latest is None or dt > latest:
            latest = dt

    return latest


def years_to_download(station_id):
    existing_records = load_existing_weather_records(station_id)
    latest = latest_valid_datetime(existing_records)

    now = datetime.now()
    years = set()

    years.add(now.year)

    if latest is not None:
        for year in range(latest.year, now.year + 1):
            years.add(year)

    return sorted(years)


def collect_raw_csv_paths(station):
    station_id = station.get("id", DEFAULT_STATION)
    paths = []

    raw_dir = station_raw_dir(station_id)

    if os.path.exists(raw_dir):
        for name in os.listdir(raw_dir):
            if name.lower().endswith(".csv"):
                paths.append(os.path.join(raw_dir, name))

    if not paths:
        local_csv = find_station_csv(station)
        if local_csv:
            paths.append(local_csv)

    seen = set()
    unique = []

    for path in paths:
        normalized = os.path.abspath(path)

        if normalized in seen:
            continue

        seen.add(normalized)
        unique.append(path)

    return unique


def record_completeness_score(record):
    score = 0

    for key in ["temp_c", "dewpoint_c", "rh", "precip_mm", "wind_kmh"]:
        if record.get(key) is not None:
            score += 1

    if record.get("weather"):
        score += 1

    if record.get("filled") is False:
        score += 1

    return score


def choose_better_record(a, b):
    score_a = record_completeness_score(a)
    score_b = record_completeness_score(b)

    if score_b > score_a:
        return b

    return a


def merge_weather_records(*record_sets):
    by_datetime = {}

    for records in record_sets:
        for record in records:
            dt = record.get("datetime")

            if not dt:
                continue

            existing = by_datetime.get(dt)

            if existing is None:
                by_datetime[dt] = record
                continue

            by_datetime[dt] = choose_better_record(existing, record)

    merged = list(by_datetime.values())
    merged.sort(key=lambda r: r.get("datetime", ""))

    return merged


def expected_hourly_range(records):
    if not records:
        return []

    start = parse_datetime(records[0]["datetime"])
    end = parse_datetime(records[-1]["datetime"])

    if start is None or end is None:
        return []

    expected = []
    current = start

    while current <= end:
        expected.append(current)
        current += timedelta(hours=1)

    return expected


def index_records_by_datetime(records):
    indexed = {}

    for record in records:
        dt = parse_datetime(record.get("datetime"))

        if dt is not None:
            indexed[dt] = record

    return indexed


def interpolate_value(before_value, after_value, position, gap_size):
    if before_value is None or after_value is None:
        return None

    fraction = position / float(gap_size + 1)

    return before_value + ((after_value - before_value) * fraction)


def gap_fill_short_missing_hours(records, max_gap_hours=MAX_GAP_FILL_HOURS):
    if not records:
        return [], {
            "status": "unavailable",
            "filled_hours": 0,
            "missing_timestamp_hours": 0,
            "longest_timestamp_gap_hours": 0,
            "long_timestamp_gaps": [],
            "notes": ["No weather records available."]
        }

    indexed = index_records_by_datetime(records)
    expected = expected_hourly_range(records)

    output = []
    filled_hours = 0
    missing_hours = 0
    long_gaps = []
    longest_gap = 0

    i = 0

    while i < len(expected):
        dt = expected[i]

        if dt in indexed:
            output.append(indexed[dt])
            i += 1
            continue

        gap_start_index = i

        while i < len(expected) and expected[i] not in indexed:
            i += 1

        gap_end_index = i - 1
        gap_size = gap_end_index - gap_start_index + 1

        missing_hours += gap_size

        if gap_size > longest_gap:
            longest_gap = gap_size

        before_dt = expected[gap_start_index - 1] if gap_start_index > 0 else None
        after_dt = expected[i] if i < len(expected) else None

        can_fill = (
            gap_size <= max_gap_hours
            and before_dt in indexed
            and after_dt in indexed
        )

        if not can_fill:
            long_gaps.append({
                "start": expected[gap_start_index].isoformat(timespec="minutes"),
                "end": expected[gap_end_index].isoformat(timespec="minutes"),
                "hours": gap_size
            })
            continue

        before = indexed[before_dt]
        after = indexed[after_dt]

        for pos in range(1, gap_size + 1):
            fill_dt = expected[gap_start_index + pos - 1]

            filled_record = {
                "datetime": fill_dt.isoformat(timespec="minutes"),
                "date": fill_dt.date().isoformat(),
                "hour": fill_dt.hour,
                "type": "observed",
                "source": "observed",
                "station_name": before.get("station_name"),
                "climate_id": before.get("climate_id"),
                "temp_c": interpolate_value(before.get("temp_c"), after.get("temp_c"), pos, gap_size),
                "dewpoint_c": interpolate_value(before.get("dewpoint_c"), after.get("dewpoint_c"), pos, gap_size),
                "rh": interpolate_value(before.get("rh"), after.get("rh"), pos, gap_size),
                "precip_mm": None,
                "wind_kmh": interpolate_value(before.get("wind_kmh"), after.get("wind_kmh"), pos, gap_size),
                "weather": "",
                "filled": True,
                "quality": "filled_short_gap",
                "quality_flags": ["filled_short_gap"]
            }

            output.append(filled_record)
            filled_hours += 1

    output.sort(key=lambda r: r["datetime"])

    status = "ok"
    notes = []

    if filled_hours:
        status = "warning"
        notes.append(f"{filled_hours} short missing timestamp hour(s) were gap-filled.")

    if long_gaps:
        status = "warning"
        notes.append("One or more long timestamp gaps were not filled.")

    quality = {
        "status": status,
        "filled_hours": filled_hours,
        "missing_timestamp_hours": missing_hours,
        "longest_timestamp_gap_hours": longest_gap,
        "long_timestamp_gaps": long_gaps,
        "notes": notes
    }

    return output, quality


def flag_rows_with_missing_essentials(records):
    missing_temp = 0
    missing_rh = 0
    missing_both = 0

    for record in records:
        flags = record.get("quality_flags", [])

        if record.get("temp_c") is None:
            flags.append("missing_temp_c")
            missing_temp += 1

        if record.get("rh") is None:
            flags.append("missing_rh")
            missing_rh += 1

        if record.get("temp_c") is None and record.get("rh") is None:
            missing_both += 1

        record["quality_flags"] = flags

        if flags and record.get("quality") == "observed":
            record["quality"] = "essential_data_missing"

    return {
        "missing_temp_rows": missing_temp,
        "missing_rh_rows": missing_rh,
        "missing_temp_and_rh_rows": missing_both
    }


def find_long_essential_data_gaps(records, max_gap_hours=MAX_GAP_FILL_HOURS):
    gaps = []

    current_start = None
    current_end = None
    current_hours = 0

    for record in records:
        dt = parse_datetime(record.get("datetime"))

        essential_missing = (
            record.get("temp_c") is None
            or record.get("rh") is None
        )

        if essential_missing:
            if current_start is None:
                current_start = dt
                current_hours = 1
            else:
                current_hours += 1

            current_end = dt

        else:
            if current_start is not None and current_hours > max_gap_hours:
                gaps.append({
                    "start": current_start.isoformat(timespec="minutes"),
                    "end": current_end.isoformat(timespec="minutes"),
                    "hours": current_hours
                })

            current_start = None
            current_end = None
            current_hours = 0

    if current_start is not None and current_hours > max_gap_hours:
        gaps.append({
            "start": current_start.isoformat(timespec="minutes"),
            "end": current_end.isoformat(timespec="minutes"),
            "hours": current_hours
        })

    return gaps


def load_records_from_all_sources(station):
    all_records = []
    source_results = []

    paths = collect_raw_csv_paths(station)

    for path in paths:
        validation = validate_raw_csv(path)

        try:
            records = load_eccc_csv(path)
            all_records.append(records)

            source_results.append({
                "path": path,
                "status": "ok" if records else validation.get("validation_status", "no_records"),
                "records": len(records),
                "validation": validation
            })

        except Exception as exc:
            source_results.append({
                "path": path,
                "status": "error",
                "error": str(exc),
                "validation": validation
            })

    merged = merge_weather_records(*all_records)

    if not merged:
        fallback_station_id, fallback_records = get_weather_fallback_records(station.get("id", DEFAULT_STATION))
        if fallback_records:
            merged = list(fallback_records)
            source_results.append({
                "path": f"fallback:{fallback_station_id}",
                "status": "fallback_used",
                "records": len(merged),
                "validation": {
                    "validation_status": "fallback_used",
                    "validation_notes": [f"Used latest available weather from {fallback_station_id} because no direct station records were available."
                    ]
                }
            })

    return merged, source_results


def get_weather_fallback_records(station_id):
    fallback_candidates = []

    for candidate_id in ["deerlake", "badger_aut", "cormack_rcs", "terra_nova_nat_park_cs", "winterland_branch_hill"]:
        if candidate_id == station_id:
            continue

        payload = load_json(station_weather_json_path(candidate_id), default=None)
        if not payload:
            continue

        hourly = payload.get("hourly", [])
        if not isinstance(hourly, list) or not hourly:
            continue

        latest = latest_valid_datetime(hourly)
        if latest is None:
            continue

        fallback_candidates.append((candidate_id, hourly, latest))

    if not fallback_candidates:
        return None, []

    fallback_candidates.sort(key=lambda item: (item[2], len(item[1])), reverse=True)
    candidate_id, hourly, _ = fallback_candidates[0]
    return candidate_id, hourly


def update_raw_downloads(station):
    station_id = station.get("id", DEFAULT_STATION)
    years = years_to_download(station_id)

    results = []

    for year in years:
        result = download_station_year(station, year)
        results.append(result)

    return results


def save_weather(records, station, quality, output_path=None):
    station_id = station.get("id", DEFAULT_STATION)

    if output_path is None:
        output_path = station_weather_json_path(station_id)

    payload = {
        "station": station,
        "data_quality": quality,
        "hourly": records
    }

    save_json(output_path, payload)

    return payload


def write_status(station_id, status_payload):
    save_json(station_status_path(station_id), status_payload)


def run_weather_engine(station_id=DEFAULT_STATION, allow_download=True):
    station = get_station(station_id)
    logger.info("Starting weather engine run for station=%s allow_download=%s", station_id, allow_download)

    download_results = []

    if allow_download:
        download_results = update_raw_downloads(station)

    source_records, source_results = load_records_from_all_sources(station)

    if not source_records:
        logger.warning("No weather records available for station=%s", station_id)
        status_payload = {
            "station_id": station_id,
            "station_name": station.get("name", station_id),
            "last_update_attempt": datetime.now().isoformat(timespec="seconds"),
            "latest_valid_temperature_datetime": None,
            "status": "unavailable",
            "record_count": 0,
            "raw_downloads": download_results,
            "source_files": source_results,
            "quality": {
                "status": "unavailable",
                "missing_temp_rows": None,
                "missing_rh_rows": None,
                "long_essential_data_gaps": [],
                "notes": [
                    "No usable weather records were available after download/source validation.",
                    "No synthetic weather fallback was used."
                ]
            }
        }

        write_status(station_id, status_payload)

        raise FileNotFoundError(
            f"No weather records available for station '{station_id}'. "
            f"Download results: {download_results}. "
            f"CSV candidates: {station_csv_candidates(station)}"
        )

    filled_records, gap_quality = gap_fill_short_missing_hours(
        source_records,
        max_gap_hours=MAX_GAP_FILL_HOURS
    )

    essential_quality = flag_rows_with_missing_essentials(filled_records)

    long_essential_gaps = find_long_essential_data_gaps(
        filled_records,
        max_gap_hours=MAX_GAP_FILL_HOURS
    )

    latest_valid = latest_valid_datetime(filled_records)

    notes = []
    notes.extend(gap_quality.get("notes", []))

    failed_downloads = [d for d in download_results if d.get("status") == "download_failed"]
    unusable_downloads = [
        d for d in download_results
        if d.get("status") not in ("ok", "warning")
    ]

    if failed_downloads:
        notes.append("One or more ECCC raw downloads failed; existing/local data were used where available.")

    if unusable_downloads:
        notes.append("One or more ECCC raw downloads were empty, unparseable, or lacked usable weather records.")

    if long_essential_gaps:
        notes.append("One or more long essential-data gaps were detected. These are not filled.")

    if essential_quality["missing_temp_rows"] > 0:
        notes.append(f"{essential_quality['missing_temp_rows']} row(s) are missing temperature.")

    if essential_quality["missing_rh_rows"] > 0:
        notes.append(f"{essential_quality['missing_rh_rows']} row(s) are missing relative humidity.")

    status = "ok"

    if notes:
        status = "warning"

    quality = {
        "status": status,
        "record_count": len(filled_records),
        "no_synthetic_fallback": True,
        "max_gap_fill_hours": MAX_GAP_FILL_HOURS,
        "latest_valid_temperature_datetime": latest_valid.isoformat(timespec="minutes") if latest_valid else None,
        "raw_downloads": download_results,
        "source_files": source_results,
        "long_essential_data_gaps": long_essential_gaps,
        **gap_quality,
        **essential_quality,
        "notes": notes
    }

    payload = save_weather(
        records=filled_records,
        station=station,
        quality=quality,
        output_path=station_weather_json_path(station_id)
    )

    status_payload = {
        "station_id": station_id,
        "station_name": station.get("name", station_id),
        "last_update_attempt": datetime.now().isoformat(timespec="seconds"),
        "latest_valid_temperature_datetime": quality["latest_valid_temperature_datetime"],
        "status": status,
        "record_count": len(filled_records),
        "raw_downloads": download_results,
        "source_files": source_results,
        "quality": quality
    }

    write_status(station_id, status_payload)
    logger.info("Completed weather engine run for station=%s records=%s status=%s", station_id, len(filled_records), status)

    return payload


def run_enabled_weather_stations():
    results = {}

    for station in load_stations():
        station_id = station.get("id")

        if not station_id:
            continue

        if station.get("update_enabled") is not True:
            continue

        try:
            payload = run_weather_engine(station_id=station_id, allow_download=True)
            results[station_id] = {
                "status": "ok",
                "weather_file": station_weather_json_path(station_id),
                "record_count": len(payload.get("hourly", []))
            }
        except Exception as exc:
            results[station_id] = {
                "status": "error",
                "error": str(exc)
            }

    return results


if __name__ == "__main__":
    result = run_weather_engine(DEFAULT_STATION, allow_download=True)
    print(json.dumps(result["data_quality"], indent=2))