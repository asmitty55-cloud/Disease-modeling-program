import csv
import json
import os
import re
import urllib.request
import time
import random
from urllib.error import URLError, HTTPError
import xml.etree.ElementTree as ET
from datetime import datetime
from html.parser import HTMLParser
from urllib.parse import urljoin

from config.endpoints import CITYPAGE_FORECAST_BASE, CITYPAGE_FORECAST_TIMEOUT_SECONDS, HTTP_RETRY_ATTEMPTS, HTTP_RETRY_BACKOFF_SECONDS, REQUEST_TIMEOUT_SECONDS
from config.paths import FORECAST_DIR, FORECAST_LOCATIONS_FILE


PROVINCE_DEFAULT = "NL"
FORECAST_LOCATIONS_FILE = FORECAST_LOCATIONS_FILE
FORECAST_DIR = FORECAST_DIR
DATAMART_BASE = CITYPAGE_FORECAST_BASE + "/"


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return

        for name, value in attrs:
            if name.lower() == "href" and value:
                self.links.append(value)


def fetch_text(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Ag-DSS-Citypage-Forecast/1.0"}
    )

    max_attempts = HTTP_RETRY_ATTEMPTS
    backoff_factor = HTTP_RETRY_BACKOFF_SECONDS

    for attempt in range(1, max_attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=CITYPAGE_FORECAST_TIMEOUT_SECONDS) as response:
                return response.read().decode("utf-8", errors="replace")

        except HTTPError as e:
            code = getattr(e, "code", None)
            # Retry on 5xx
            if code and 500 <= code < 600 and attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                time.sleep(max(0, delay + jitter))
                continue
            raise

        except (URLError, TimeoutError, OSError):
            if attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                time.sleep(max(0, delay + jitter))
                continue
            raise


def list_links(url):
    html = fetch_text(url)
    parser = LinkParser()
    parser.feed(html)
    return parser.links


def load_json(path):
    if not os.path.exists(path):
        return None

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def save_text(path, text):
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def save_csv(path, records):
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

    fieldnames = [
        "datetime",
        "temp_c",
        "dewpoint_c",
        "rh",
        "precip_mm",
        "wind_kmh",
        "weather",
        "precip_probability_percent",
        "source",
        "forecast_location_name",
        "forecast_site_code"
    ]

    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for record in records:
            writer.writerow({key: record.get(key, "") for key in fieldnames})


def strip_namespace(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]

    return tag


def as_float(value):
    if value is None:
        return None

    value = str(value).strip()

    if value in ("", "NA", "N/A", "nan", "NaN"):
        return None

    value = value.replace("%", "")

    try:
        return float(value)
    except ValueError:
        return None


def parse_datetime_value(value):
    if value is None:
        return None

    value = str(value).strip()

    if not value:
        return None

    formats = [
        "%Y%m%d%H%M",
        "%Y%m%d%H%M%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S",
        "%Y/%m/%d %H:%M",
        "%Y/%m/%d %H:%M:%S"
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


def element_text(elem):
    if elem is None or elem.text is None:
        return ""

    return elem.text.strip()


def first_numeric_child(elem, wanted_tags):
    wanted = set(tag.lower() for tag in wanted_tags)

    for child in elem.iter():
        tag = strip_namespace(child.tag).lower()

        if tag not in wanted:
            continue

        value = as_float(element_text(child))

        if value is not None:
            return value

        for attr_value in child.attrib.values():
            value = as_float(attr_value)

            if value is not None:
                return value

    return None


def first_text_child(elem, wanted_tags):
    wanted = set(tag.lower() for tag in wanted_tags)

    for child in elem.iter():
        tag = strip_namespace(child.tag).lower()

        if tag not in wanted:
            continue

        text = element_text(child)

        if text:
            return text

        for attr_value in child.attrib.values():
            if attr_value:
                return str(attr_value).strip()

    return ""


def find_datetime_for_hourly_element(elem):
    preferred_attrs = [
        "dateTimeLocal",
        "dateTimeLST",
        "dateTimeUTC",
        "dateTime",
        "timeUTC",
        "timeLocal"
    ]

    for attr in preferred_attrs:
        if attr in elem.attrib:
            dt = parse_datetime_value(elem.attrib.get(attr))

            if dt:
                return dt

    for child in elem.iter():
        tag = strip_namespace(child.tag).lower()

        if tag in ["datetime", "datetimeutc", "datetimelocal", "time"]:
            dt = parse_datetime_value(element_text(child))

            if dt:
                return dt

            for attr_value in child.attrib.values():
                dt = parse_datetime_value(attr_value)

                if dt:
                    return dt

    return None


def is_hourly_forecast_element(elem):
    tag = strip_namespace(elem.tag).lower()

    if "hourlyforecast" in tag:
        return True

    if tag in ["hourly", "hour", "forecast"] and find_datetime_for_hourly_element(elem):
        has_temp = first_numeric_child(elem, ["temperature", "temp"]) is not None
        has_condition = bool(first_text_child(elem, ["condition", "summary", "textsummary"]))

        return has_temp or has_condition

    return False


def station_output_dir(station_id):
    return os.path.join(FORECAST_DIR, station_id)


def latest_xml_for_site(site_code, province=PROVINCE_DEFAULT):
    province_url = urljoin(DATAMART_BASE, province + "/")
    hour_links = list_links(province_url)

    hour_dirs = []

    for link in hour_links:
        clean = link.strip("/")

        if re.fullmatch(r"\d{2}", clean):
            hour_dirs.append(clean)

    hour_dirs = sorted(set(hour_dirs), reverse=True)

    matches = []

    for hour in hour_dirs:
        hour_url = urljoin(province_url, hour + "/")

        try:
            file_links = list_links(hour_url)
        except Exception:
            continue

        for link in file_links:
            if not link.endswith("_en.xml"):
                continue

            if f"_MSC_CitypageWeather_{site_code}_en.xml" not in link:
                continue

            matches.append({
                "hour": hour,
                "filename": link,
                "url": urljoin(hour_url, link)
            })

    if not matches:
        return None

    matches.sort(key=lambda item: item["filename"], reverse=True)

    return matches[0]


def parse_citypage_forecast_xml(xml_text, station_id, location_name, site_code):
    root = ET.fromstring(xml_text)
    records = []

    for elem in root.iter():
        if not is_hourly_forecast_element(elem):
            continue

        dt = find_datetime_for_hourly_element(elem)

        if dt is None:
            continue

        temp_c = first_numeric_child(elem, ["temperature", "temp"])
        dewpoint_c = first_numeric_child(elem, ["dewpoint", "dewpointtemperature", "dew_point"])
        rh = first_numeric_child(elem, ["relativehumidity", "relative_humidity", "rh"])
        precip_mm = first_numeric_child(elem, ["precipitation", "precipamount", "rain", "rainfall"])
        wind_kmh = first_numeric_child(elem, ["windspeed", "wind_speed", "speed"])
        pop = first_numeric_child(elem, ["lop", "pop", "chanceofprecip", "precipprobability"])

        weather = first_text_child(elem, [
            "condition",
            "textsummary",
            "summary",
            "weather",
            "iconcode"
        ])

        if temp_c is None and not weather:
            continue

        records.append({
            "datetime": dt.isoformat(timespec="minutes"),
            "temp_c": temp_c,
            "dewpoint_c": dewpoint_c,
            "rh": rh,
            "precip_mm": precip_mm,
            "wind_kmh": wind_kmh,
            "weather": weather,
            "precip_probability_percent": pop,
            "source": "eccc_citypage_xml",
            "forecast_location_name": location_name,
            "forecast_site_code": site_code,
            "station_id": station_id,
            "date": dt.date().isoformat(),
            "hour": dt.hour,
            "type": "forecast"
        })

    by_datetime = {}

    for record in records:
        dt = record.get("datetime")
        existing = by_datetime.get(dt)

        if existing is None:
            by_datetime[dt] = record
        else:
            if completeness_score(record) > completeness_score(existing):
                by_datetime[dt] = record

    output = list(by_datetime.values())
    output.sort(key=lambda item: item.get("datetime", ""))

    return output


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
        value = record.get(key)

        if value not in (None, ""):
            score += 1

    return score


def download_station_forecast(station_id, info, province=PROVINCE_DEFAULT):
    if not info.get("enabled", False):
        return {
            "station_id": station_id,
            "status": "disabled",
            "records": 0
        }

    site_code = info.get("forecast_site_code", "")
    location_name = info.get("forecast_location_name", "")

    if not site_code:
        return {
            "station_id": station_id,
            "status": "missing_site_code",
            "records": 0
        }

    latest = latest_xml_for_site(site_code, province=province)

    if latest is None:
        return {
            "station_id": station_id,
            "status": "xml_not_found",
            "site_code": site_code,
            "records": 0
        }

    xml_text = fetch_text(latest["url"])

    records = parse_citypage_forecast_xml(
        xml_text=xml_text,
        station_id=station_id,
        location_name=location_name,
        site_code=site_code
    )

    out_dir = station_output_dir(station_id)
    os.makedirs(out_dir, exist_ok=True)

    raw_xml_path = os.path.join(out_dir, "citypage_latest.xml")
    json_path = os.path.join(out_dir, "forecast.json")
    csv_path = os.path.join(out_dir, "forecast.csv")

    save_text(raw_xml_path, xml_text)

    payload = {
        "station_id": station_id,
        "forecast_source": "eccc_citypage_xml",
        "forecast_location_name": location_name,
        "forecast_site_code": site_code,
        "source_url": latest["url"],
        "downloaded_from_hour_folder": latest.get("hour"),
        "record_count": len(records),
        "hourly": records
    }

    save_json(json_path, payload)
    save_csv(csv_path, records)

    return {
        "station_id": station_id,
        "status": "ok" if records else "downloaded_but_no_hourly_records",
        "site_code": site_code,
        "location_name": location_name,
        "records": len(records),
        "source_url": latest["url"],
        "json": json_path,
        "csv": csv_path,
        "raw_xml": raw_xml_path
    }


def run_all_forecasts(province=PROVINCE_DEFAULT):
    locations = load_json(FORECAST_LOCATIONS_FILE)

    if not locations:
        raise RuntimeError(f"Could not load {FORECAST_LOCATIONS_FILE}")

    results = {}

    for station_id, info in locations.items():
        print(
            f"Downloading forecast for {station_id} -> "
            f"{info.get('forecast_location_name')} "
            f"({info.get('forecast_site_code')})"
        )

        try:
            results[station_id] = download_station_forecast(
                station_id=station_id,
                info=info,
                province=province
            )
        except Exception as exc:
            results[station_id] = {
                "station_id": station_id,
                "status": "error",
                "error": str(exc),
                "records": 0
            }

    summary = {
        "status": "ok",
        "province": province,
        "results": results
    }

    save_json(os.path.join(FORECAST_DIR, "forecast_download_summary.json"), summary)

    return summary


if __name__ == "__main__":
    result = run_all_forecasts()
    print(json.dumps(result, indent=2))