import argparse
import datetime as dt
import json
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from urllib.error import URLError, HTTPError
import random
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

from config.runtime import (
    DEFAULT_FORECAST_HOURS,
    DEFAULT_WORKERS,
    HRDPS_REQUEST_TIMEOUT_SECONDS,
    REQUEST_SLEEP_SECONDS,
)

DATA_DIR = "data"
FORECAST_BLIGHT_DIR = os.path.join(DATA_DIR, "forecast_blight")

PRODUCTION_SITES_FILE = "production_sites.json"
STATIONS_FILE = "stations.json"

GEOMET_WMS_BASE = "https://geo.weather.gc.ca/geomet"
WMS_VERSION = "1.3.0"

REQUEST_TIMEOUT_SECONDS = HRDPS_REQUEST_TIMEOUT_SECONDS

_CAPABILITIES_CACHE = None
_DISCOVERY_CACHE = None


VARIABLES = {
    "temp_c": {
        "known_layer_names": ["HRDPS.CONTINENTAL_TT"],
        "title_keywords_any": ["air temperature", "temperature"],
        "name_keywords_any": ["HRDPS.CONTINENTAL_TT", "_TT"],
        "required": True
    },
    "rh": {
        "known_layer_names": ["HRDPS.CONTINENTAL_HR", "HRDPS.CONTINENTAL_RH"],
        "title_keywords_any": ["relative humidity", "humidity"],
        "name_keywords_any": ["_HR", "_RH", "HUMID"],
        "required": False
    },
    "dewpoint_c": {
        "known_layer_names": ["HRDPS.CONTINENTAL_TD", "HRDPS.CONTINENTAL_DEWPOINT"],
        "title_keywords_any": ["dew point", "dewpoint"],
        "name_keywords_any": ["_TD", "DEW"],
        "required": False
    },
    "precip_accum_mm": {
        "known_layer_names": [
            "HRDPS.CONTINENTAL_PR",
            "HRDPS.CONTINENTAL_APCP",
            "HRDPS.CONTINENTAL_PRECIP"
        ],
        "title_keywords_any": ["precipitation", "rain"],
        "name_keywords_any": ["_PR", "APCP", "PRECIP"],
        "required": False
    },
    "wind_speed_kmh": {
        "known_layer_names": ["HRDPS.CONTINENTAL_WSPD", "HRDPS.CONTINENTAL_WIND"],
        "title_keywords_any": ["wind speed"],
        "name_keywords_any": ["WSPD", "WIND"],
        "required": False
    }
}


def log(message):
    print(message, flush=True)


def utc_now():
    return dt.datetime.now(dt.UTC).replace(tzinfo=None, microsecond=0)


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


def load_production_sites():
    return normalize_list(load_json(PRODUCTION_SITES_FILE, default=[]))


def load_stations():
    return normalize_list(load_json(STATIONS_FILE, default=[]))


def get_site_or_station(target_id):
    for site in load_production_sites():
        if site.get("id") == target_id:
            return {
                "id": site.get("id"),
                "name": site.get("name", site.get("id")),
                "type": "production_site",
                "lat": site.get("lat"),
                "lon": site.get("lon"),
                "raw": site
            }

    for station in load_stations():
        if station.get("id") == target_id:
            return {
                "id": station.get("id"),
                "name": station.get("name", station.get("id")),
                "type": "weather_station",
                "lat": station.get("lat"),
                "lon": station.get("lon"),
                "raw": station
            }

    return None


def as_float(value):
    if value in (None, "", "NA", "N/A", "NaN", "nan", "--"):
        return None

    try:
        value = float(value)
    except (TypeError, ValueError):
        return None

    if math.isnan(value):
        return None

    return value


def http_get_text(url, timeout=REQUEST_TIMEOUT_SECONDS):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Disease-modeling-program/0.2 HRDPS blight forecast"
        }
    )

    max_attempts = 3
    backoff_factor = 0.5

    for attempt in range(1, max_attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read().decode("utf-8", errors="replace")

        except HTTPError as e:
            code = getattr(e, "code", None)
            if code and 500 <= code < 600 and attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                log(f"HTTPError {code} fetching {url} (attempt {attempt}), retrying after {delay + jitter:.2f}s")
                time.sleep(max(0, delay + jitter))
                continue
            raise

        except (URLError, TimeoutError, OSError) as e:
            if attempt < max_attempts:
                delay = backoff_factor * (2 ** (attempt - 1))
                jitter = delay * random.uniform(-0.2, 0.2)
                log(f"Network error fetching {url} (attempt {attempt}): {e}; retrying after {delay + jitter:.2f}s")
                time.sleep(max(0, delay + jitter))
                continue
            raise


def wms_url(params):
    merged = {
        "SERVICE": "WMS",
        "VERSION": WMS_VERSION
    }

    merged.update(params)

    return GEOMET_WMS_BASE + "?" + urllib.parse.urlencode(merged)


def get_capabilities_xml():
    global _CAPABILITIES_CACHE

    if _CAPABILITIES_CACHE is not None:
        return _CAPABILITIES_CACHE

    log("Fetching MSC GeoMet WMS capabilities...")

    _CAPABILITIES_CACHE = http_get_text(
        wms_url({
            "REQUEST": "GetCapabilities",
            "LANG": "en"
        })
    )

    return _CAPABILITIES_CACHE


def strip_namespace(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]

    return tag


def parse_capabilities(xml_text):
    root = ET.fromstring(xml_text)
    layers = []

    def walk_layer(node):
        if strip_namespace(node.tag) != "Layer":
            return

        name = None
        title = None
        dimensions = {}

        for child in list(node):
            tag = strip_namespace(child.tag)

            if tag == "Name":
                name = (child.text or "").strip()

            elif tag == "Title":
                title = (child.text or "").strip()

            elif tag == "Dimension":
                dim_name = child.attrib.get("name")

                if dim_name:
                    dimensions[dim_name] = (child.text or "").strip()

        if name:
            layers.append({
                "name": name,
                "title": title or name,
                "dimensions": dimensions
            })

        for child in list(node):
            if strip_namespace(child.tag) == "Layer":
                walk_layer(child)

    for node in root.iter():
        if strip_namespace(node.tag) == "Layer":
            walk_layer(node)

    by_name = {}

    for layer in layers:
        by_name[layer["name"]] = layer

    return list(by_name.values())


def score_layer_for_variable(layer, config):
    name = layer.get("name", "")
    title = layer.get("title", "")

    name_upper = name.upper()
    title_lower = title.lower()

    score = 0

    if name in config.get("known_layer_names", []):
        score += 1000

    for keyword in config.get("name_keywords_any", []):
        if keyword.upper() in name_upper:
            score += 100

    for keyword in config.get("title_keywords_any", []):
        if keyword.lower() in title_lower:
            score += 50

    if "HRDPS" in name_upper and "CONTINENTAL" in name_upper:
        score += 20

    if "HRDPS" not in name_upper:
        score -= 50

    return score


def discover_layers(layers):
    selected = {}
    diagnostics = {}

    by_name = {
        layer["name"]: layer
        for layer in layers
    }

    for variable, config in VARIABLES.items():
        chosen = None

        for known_name in config.get("known_layer_names", []):
            if known_name in by_name:
                chosen = by_name[known_name]
                break

        if not chosen:
            scored = []

            for layer in layers:
                score = score_layer_for_variable(layer, config)

                if score > 0:
                    scored.append((score, layer))

            scored.sort(key=lambda item: item[0], reverse=True)

            if scored:
                chosen = scored[0][1]

        if chosen:
            selected[variable] = chosen
            diagnostics[variable] = {
                "status": "selected",
                "layer_name": chosen["name"],
                "layer_title": chosen["title"],
                "dimensions": chosen.get("dimensions", {})
            }
        else:
            selected[variable] = None
            diagnostics[variable] = {
                "status": "not_found",
                "required": config.get("required", False),
                "message": f"No HRDPS WMS layer found for {variable}."
            }

    return selected, diagnostics


def get_discovery():
    global _DISCOVERY_CACHE

    if _DISCOVERY_CACHE is not None:
        return _DISCOVERY_CACHE

    layers = parse_capabilities(get_capabilities_xml())

    log(f"Discovered {len(layers)} WMS layers from MSC GeoMet.")

    selected_layers, layer_diagnostics = discover_layers(layers)

    _DISCOVERY_CACHE = {
        "layers": layers,
        "selected_layers": selected_layers,
        "layer_diagnostics": layer_diagnostics
    }

    return _DISCOVERY_CACHE


def parse_iso_datetime(value):
    if not value:
        return None

    value = str(value).strip()

    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        pass

    formats = [
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M"
    ]

    for fmt in formats:
        try:
            return dt.datetime.strptime(value, fmt).replace(tzinfo=None)
        except ValueError:
            pass

    return None


def parse_iso_duration(value):
    if not value:
        return None

    value = value.strip().upper()

    match = re.fullmatch(
        r"P(?:T(?:(\d+)H)?(?:(\d+)M)?)",
        value
    )

    if not match:
        return None

    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)

    if hours == 0 and minutes == 0:
        return None

    return dt.timedelta(hours=hours, minutes=minutes)


def expand_time_interval(part):
    bits = [
        bit.strip()
        for bit in part.split("/")
    ]

    if len(bits) != 3:
        return []

    start = parse_iso_datetime(bits[0])
    end = parse_iso_datetime(bits[1])
    step = parse_iso_duration(bits[2])

    if not start or not end or not step:
        return []

    times = []
    current = start

    for _ in range(500):
        if current > end:
            break

        times.append(current)
        current += step

    return times


def parse_dimension_times(raw):
    if not raw:
        return []

    times = []

    for part in [p.strip() for p in raw.split(",") if p.strip()]:
        if "/" in part:
            times.extend(expand_time_interval(part))
        else:
            parsed = parse_iso_datetime(part)

            if parsed:
                times.append(parsed)

    return sorted(set(times))


def parse_layer_times(layer):
    dimensions = layer.get("dimensions", {}) if layer else {}

    return {
        "times": parse_dimension_times(dimensions.get("time") or ""),
        "reference_times": parse_dimension_times(dimensions.get("reference_time") or "")
    }


def choose_forecast_times(selected_layers, max_hours=DEFAULT_FORECAST_HOURS):
    all_times = []
    all_reference_times = []

    layer_order = [selected_layers.get("temp_c")] + [
        layer
        for key, layer in selected_layers.items()
        if key != "temp_c" and layer is not None
    ]

    for layer in layer_order:
        if not layer:
            continue

        parsed = parse_layer_times(layer)
        all_times.extend(parsed["times"])
        all_reference_times.extend(parsed["reference_times"])

    unique_times = sorted(set(all_times))
    unique_reference_times = sorted(set(all_reference_times))

    now = utc_now()

    if unique_times:
        future = [
            item
            for item in unique_times
            if item >= now - dt.timedelta(hours=3)
        ]

        if not future:
            future = unique_times[-max_hours:]

        selected_times = future[:max_hours]
    else:
        selected_times = []

    selected_reference_time = unique_reference_times[-1] if unique_reference_times else None

    return selected_times, selected_reference_time


def parse_numeric_value_from_feature_info(text):
    if text is None:
        return None

    priority_patterns = [
        r"value_0\s*=\s*'?\s*(-?\d+(?:\.\d+)?)",
        r"value_list\s*=\s*'?\s*(-?\d+(?:\.\d+)?)",
        r"value\s*[:=]\s*'?\s*(-?\d+(?:\.\d+)?)",
        r"GRAY_INDEX\s*[:=]\s*'?\s*(-?\d+(?:\.\d+)?)",
        r"Pixel value\s*[:=]\s*'?\s*(-?\d+(?:\.\d+)?)"
    ]

    for pattern in priority_patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)

        if match:
            return as_float(match.group(1))

    for line in text.splitlines():
        lower = line.lower()

        if (
            "feature" in lower
            or "red" in lower
            or "green" in lower
            or "blue" in lower
            or "class" in lower
        ):
            continue

        match = re.search(r"-?\d+(?:\.\d+)?", line)

        if match:
            return as_float(match.group(0))

    return None


def parse_multi_layer_feature_info(text):
    results = {}

    if not text:
        return results

    current_layer = None
    current_lines = []

    def flush_current():
        if current_layer is None:
            return

        block = "\n".join(current_lines)

        results[current_layer] = {
            "value": parse_numeric_value_from_feature_info(block),
            "raw_text": block
        }

    for line in text.splitlines():
        match = re.search(r"Layer\s+'([^']+)'", line)

        if match:
            flush_current()
            current_layer = match.group(1)
            current_lines = [line]
        elif current_layer is not None:
            current_lines.append(line)

    flush_current()

    return results


def point_params(lat, lon):
    delta = 0.03

    min_lat = float(lat) - delta
    max_lat = float(lat) + delta
    min_lon = float(lon) - delta
    max_lon = float(lon) + delta

    return {
        "CRS": "EPSG:4326",
        "BBOX": f"{min_lat},{min_lon},{max_lat},{max_lon}",
        "WIDTH": "101",
        "HEIGHT": "101",
        "I": "50",
        "J": "50",
        "INFO_FORMAT": "text/plain"
    }


def add_time_params(params, valid_time=None, reference_time=None):
    if valid_time:
        params["TIME"] = valid_time.strftime("%Y-%m-%dT%H:%M:%SZ")

    if reference_time:
        ref_string = reference_time.strftime("%Y-%m-%dT%H:%M:%SZ")
        params["REFERENCE_TIME"] = ref_string
        params["DIM_REFERENCE_TIME"] = ref_string
        params["reference_time"] = ref_string

    return params


def get_feature_info(layer_name, lat, lon, valid_time=None, reference_time=None):
    params = {
        "REQUEST": "GetFeatureInfo",
        "LAYERS": layer_name,
        "QUERY_LAYERS": layer_name,
        "STYLES": ""
    }

    params.update(point_params(lat, lon))
    add_time_params(params, valid_time, reference_time)

    text = http_get_text(wms_url(params))
    value = parse_numeric_value_from_feature_info(text)

    return value, text


def get_feature_info_multi(layer_names, lat, lon, valid_time=None, reference_time=None):
    layer_csv = ",".join(layer_names)

    params = {
        "REQUEST": "GetFeatureInfo",
        "LAYERS": layer_csv,
        "QUERY_LAYERS": layer_csv,
        "STYLES": ",".join([""] * len(layer_names))
    }

    params.update(point_params(lat, lon))
    add_time_params(params, valid_time, reference_time)

    text = http_get_text(wms_url(params))

    return parse_multi_layer_feature_info(text), text


def c_to_dewpoint_from_temp_rh(temp_c, rh):
    temp_c = as_float(temp_c)
    rh = as_float(rh)

    if temp_c is None or rh is None or rh <= 0:
        return None

    a = 17.625
    b = 243.04

    gamma = math.log(rh / 100.0) + (a * temp_c) / (b + temp_c)

    return round((b * gamma) / (a - gamma), 2)


def rh_from_temp_dewpoint(temp_c, dewpoint_c):
    temp_c = as_float(temp_c)
    dewpoint_c = as_float(dewpoint_c)

    if temp_c is None or dewpoint_c is None:
        return None

    a = 17.625
    b = 243.04

    numerator = math.exp((a * dewpoint_c) / (b + dewpoint_c))
    denominator = math.exp((a * temp_c) / (b + temp_c))

    return round(
        max(0.0, min(100.0 * numerator / denominator, 100.0)),
        1
    )


def normalize_variable_value(variable, value):
    if value is None:
        return None

    if variable in ("temp_c", "dewpoint_c"):
        if value > 150:
            return round(value - 273.15, 2)

        return round(value, 2)

    if variable == "rh":
        if value <= 1.5:
            return round(value * 100.0, 1)

        return round(max(0.0, min(value, 100.0)), 1)

    if variable == "wind_speed_kmh":
        return round(value * 3.6, 1)

    if variable == "precip_accum_mm":
        return round(max(value, 0.0), 3)

    return value


def derive_hourly_precip_increments(records):
    previous_accum = None

    for record in sorted(records, key=lambda row: row.get("datetime") or ""):
        accum = as_float(record.get("precip_accum_mm"))

        if accum is None:
            record["precip_mm"] = None
            record.setdefault("quality_flags", []).append("precip_increment_unavailable")
            continue

        if previous_accum is None:
            increment = accum
        else:
            increment = accum - previous_accum

            if increment < -0.001:
                increment = accum
                record.setdefault("quality_flags", []).append("precip_accumulation_reset_detected")

        if increment < 0:
            increment = 0.0

        record["precip_mm"] = round(increment, 3)
        record["precip_accum_previous_mm"] = previous_accum
        record["precip_increment_method"] = "difference_from_hrdps_accumulation"

        previous_accum = accum

    return records


def query_one_hour(index, total, valid_time, forecast_times, variable_layer_pairs, layer_names, lat, lon, reference_time):
    if valid_time:
        forecast_hour = int(round((valid_time - forecast_times[0]).total_seconds() / 3600.0))

        if forecast_hour < 0:
            forecast_hour = index
    else:
        forecast_hour = None

    record = {
        "datetime": valid_time.strftime("%Y-%m-%dT%H:%M:%S") if valid_time else None,
        "forecast_hour": forecast_hour,
        "temp_c": None,
        "rh": None,
        "dewpoint_c": None,
        "precip_accum_mm": None,
        "precip_mm": None,
        "wind_speed_kmh": None,
        "source": "eccc_hrdps_geomet_wms",
        "quality_flags": []
    }

    raw_samples = {}

    try:
        multi_results, _ = get_feature_info_multi(
            layer_names,
            lat,
            lon,
            valid_time=valid_time,
            reference_time=reference_time
        )

        for variable, layer in variable_layer_pairs:
            layer_name = layer["name"]
            layer_result = multi_results.get(layer_name)

            if not layer_result or layer_result.get("value") is None:
                record["quality_flags"].append(f"{variable}_missing_from_multi_query")

                try:
                    value, raw_text = get_feature_info(
                        layer_name,
                        lat,
                        lon,
                        valid_time=valid_time,
                        reference_time=reference_time
                    )

                    normalized = normalize_variable_value(variable, value)
                    record[variable] = normalized

                    raw_samples[variable] = {
                        "layer": layer_name,
                        "raw_text_sample": raw_text[:500] if raw_text else None,
                        "parsed_value": value,
                        "normalized_value": normalized,
                        "query_method": "single_layer_fallback_after_multi_missing"
                    }

                    time.sleep(REQUEST_SLEEP_SECONDS)

                except Exception as fallback_exc:
                    record["quality_flags"].append(
                        f"{variable}_single_layer_fallback_failed:{fallback_exc}"
                    )

                continue

            value = layer_result.get("value")
            normalized = normalize_variable_value(variable, value)
            record[variable] = normalized

            raw_text = layer_result.get("raw_text")

            raw_samples[variable] = {
                "layer": layer_name,
                "raw_text_sample": raw_text[:500] if raw_text else None,
                "parsed_value": value,
                "normalized_value": normalized,
                "query_method": "multi_layer"
            }

        time.sleep(REQUEST_SLEEP_SECONDS)

    except Exception as multi_exc:
        record["quality_flags"].append(f"multi_layer_query_failed:{multi_exc}")

        for variable, layer in variable_layer_pairs:
            layer_name = layer["name"]

            try:
                value, raw_text = get_feature_info(
                    layer_name,
                    lat,
                    lon,
                    valid_time=valid_time,
                    reference_time=reference_time
                )

                normalized = normalize_variable_value(variable, value)
                record[variable] = normalized

                raw_samples[variable] = {
                    "layer": layer_name,
                    "raw_text_sample": raw_text[:500] if raw_text else None,
                    "parsed_value": value,
                    "normalized_value": normalized,
                    "query_method": "single_layer_after_multi_error"
                }

                time.sleep(REQUEST_SLEEP_SECONDS)

            except Exception as one_exc:
                record["quality_flags"].append(f"{variable}_query_failed:{one_exc}")
                raw_samples.setdefault(
                    variable,
                    {
                        "layer": layer_name,
                        "error": str(one_exc)
                    }
                )

    if record["rh"] is None and record["temp_c"] is not None and record["dewpoint_c"] is not None:
        record["rh"] = rh_from_temp_dewpoint(record["temp_c"], record["dewpoint_c"])
        record["quality_flags"].append("rh_derived_from_temp_dewpoint")

    if record["dewpoint_c"] is None and record["temp_c"] is not None and record["rh"] is not None:
        record["dewpoint_c"] = c_to_dewpoint_from_temp_rh(record["temp_c"], record["rh"])
        record["quality_flags"].append("dewpoint_derived_from_temp_rh")

    return index, record, raw_samples


def fetch_hrdps_point_forecast(lat, lon, max_hours=DEFAULT_FORECAST_HOURS, workers=DEFAULT_WORKERS):
    discovery = get_discovery()

    selected_layers = discovery["selected_layers"]
    layer_diagnostics = discovery["layer_diagnostics"]

    if not selected_layers.get("temp_c"):
        raise RuntimeError("Could not find an HRDPS temperature layer.")

    forecast_times, reference_time = choose_forecast_times(
        selected_layers,
        max_hours=max_hours
    )

    if not forecast_times:
        log("No forecast TIME dimension values found. Querying one current/default WMS value for diagnostics.")
        forecast_times = [None]

    log(f"Using forecast time count: {len(forecast_times)}")

    if reference_time:
        log(f"Using reference_time: {reference_time.isoformat()}Z")

    variable_layer_pairs = [
        (variable, layer)
        for variable, layer in selected_layers.items()
        if layer is not None
    ]

    layer_names = [
        layer["name"]
        for variable, layer in variable_layer_pairs
    ]

    records_by_index = {}
    raw_samples = {}

    workers = max(
        1,
        min(int(workers or 1), len(forecast_times))
    )

    log(f"Querying HRDPS hours using {workers} worker(s); one multi-layer request per hour where supported.")

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = []

        for index, valid_time in enumerate(forecast_times, start=1):
            futures.append(
                executor.submit(
                    query_one_hour,
                    index,
                    len(forecast_times),
                    valid_time,
                    forecast_times,
                    variable_layer_pairs,
                    layer_names,
                    lat,
                    lon,
                    reference_time
                )
            )

        done_count = 0

        for future in as_completed(futures):
            index, record, sample = future.result()

            records_by_index[index] = record

            for variable, value in sample.items():
                raw_samples.setdefault(variable, value)

            done_count += 1

            if (
                done_count == 1
                or done_count == len(futures)
                or done_count % max(1, min(5, len(futures))) == 0
            ):
                log(f"  HRDPS progress: {done_count}/{len(futures)} hours complete")

    records = [
        records_by_index[index]
        for index in sorted(records_by_index.keys())
    ]

    records = derive_hourly_precip_increments(records)

    return {
        "records": records,
        "layer_diagnostics": layer_diagnostics,
        "raw_samples": raw_samples,
        "reference_time": reference_time.strftime("%Y-%m-%dT%H:%M:%SZ") if reference_time else None
    }


def hour_is_blight_favourable(record):
    temp_c = as_float(record.get("temp_c"))
    rh = as_float(record.get("rh"))
    precip_mm = as_float(record.get("precip_mm"))

    if temp_c is None:
        return False

    wet_like = False

    if rh is not None and rh >= 90:
        wet_like = True

    if precip_mm is not None and precip_mm >= 0.1:
        wet_like = True

    temp_ok = 7 <= temp_c <= 27

    return wet_like and temp_ok


def daily_blight_summary(records):
    by_date = {}

    for record in records:
        timestamp = record.get("datetime")
        parsed = parse_iso_datetime(timestamp) if timestamp else None

        if not parsed:
            continue

        day = parsed.date().isoformat()

        if day not in by_date:
            by_date[day] = {
                "date": day,
                "type": "forecast",
                "forecast_hour_count": 0,
                "valid_temp_hours": 0,
                "valid_rh_hours": 0,
                "valid_precip_hours": 0,
                "rh90_hours": 0,
                "wet_hours_proxy": 0,
                "favourable_hours": 0,
                "precip_total_mm": 0.0,
                "precip_accum_end_mm": None,
                "temp_values": [],
                "risk_score": 0,
                "risk_level": "low"
            }

        row = by_date[day]
        row["forecast_hour_count"] += 1

        temp_c = as_float(record.get("temp_c"))
        rh = as_float(record.get("rh"))
        precip_mm = as_float(record.get("precip_mm"))
        precip_accum_mm = as_float(record.get("precip_accum_mm"))

        if temp_c is not None:
            row["valid_temp_hours"] += 1
            row["temp_values"].append(temp_c)

        if rh is not None:
            row["valid_rh_hours"] += 1

            if rh >= 90:
                row["rh90_hours"] += 1
                row["wet_hours_proxy"] += 1

        if precip_mm is not None:
            row["valid_precip_hours"] += 1
            row["precip_total_mm"] += max(precip_mm, 0.0)

            if precip_mm >= 0.1:
                row["wet_hours_proxy"] += 1

        if precip_accum_mm is not None:
            row["precip_accum_end_mm"] = precip_accum_mm

        if hour_is_blight_favourable(record):
            row["favourable_hours"] += 1

    days = []

    for day in sorted(by_date.keys()):
        row = by_date[day]
        temps = row.pop("temp_values", [])

        row["tmin_c"] = round(min(temps), 2) if temps else None
        row["tmax_c"] = round(max(temps), 2) if temps else None
        row["tmean_c"] = round(sum(temps) / len(temps), 2) if temps else None
        row["precip_total_mm"] = round(row["precip_total_mm"], 3)

        enough_temp = row["tmin_c"] is not None and row["tmin_c"] >= 10
        smith_like = enough_temp and row["rh90_hours"] >= 11

        row["smith_period_day"] = smith_like

        if row["favourable_hours"] >= 11 or smith_like:
            row["risk_score"] = 3
            row["risk_level"] = "high_favourable"
        elif row["favourable_hours"] >= 6 or row["rh90_hours"] >= 6 or row["wet_hours_proxy"] >= 6:
            row["risk_score"] = 2
            row["risk_level"] = "watch"
        elif row["favourable_hours"] > 0 or row["wet_hours_proxy"] > 0:
            row["risk_score"] = 1
            row["risk_level"] = "low_some_favourable_hours"
        else:
            row["risk_score"] = 0
            row["risk_level"] = "low_not_favourable"

        days.append(row)

    for i, row in enumerate(days):
        row["two_day_smith_like_period"] = False

        if i > 0 and days[i - 1].get("smith_period_day") and row.get("smith_period_day"):
            row["two_day_smith_like_period"] = True
            row["risk_score"] = max(row["risk_score"], 3)
            row["risk_level"] = "high_two_day_smith_like"

    return days


def summarize_data_quality(records, layer_diagnostics):
    total = len(records)

    def count_present(key):
        return sum(
            1
            for item in records
            if item.get(key) is not None
        )

    temp_count = count_present("temp_c")
    rh_count = count_present("rh")
    dewpoint_count = count_present("dewpoint_c")
    precip_count = count_present("precip_mm")
    precip_accum_count = count_present("precip_accum_mm")
    wind_count = count_present("wind_speed_kmh")

    notes = [
        "HRDPS forecast is intended for late blight weather-favourability projection.",
        "Risk scoring is a prototype Smith/Hutton-style weather favourability screen, not a locally validated DSS.",
        "HRDPS precipitation is handled as accumulated precipitation; hourly precip_mm is derived by differencing consecutive accumulation values."
    ]

    if rh_count == 0 and dewpoint_count == 0:
        notes.append("No RH or dew point forecast field was extracted; blight forecast confidence is low.")

    if precip_count == 0:
        notes.append("No derived hourly precipitation increments were available; wetness/rain-driven risk may be underestimated.")

    if temp_count == 0:
        status = "unavailable"
    elif rh_count == 0 and dewpoint_count == 0 and precip_count == 0:
        status = "limited"
    else:
        status = "available"

    return {
        "status": status,
        "record_count": total,
        "temp_records": temp_count,
        "rh_records": rh_count,
        "dewpoint_records": dewpoint_count,
        "precip_increment_records": precip_count,
        "precip_accum_records": precip_accum_count,
        "wind_records": wind_count,
        "layer_diagnostics": layer_diagnostics,
        "notes": notes
    }


def output_path(target_id):
    return os.path.join(
        FORECAST_BLIGHT_DIR,
        target_id,
        "hrdps_blight_forecast.json"
    )


def build_hrdps_blight_forecast(target_id, lat, lon, max_hours=DEFAULT_FORECAST_HOURS, workers=DEFAULT_WORKERS):
    log(f"Building HRDPS blight forecast for {target_id} at lat={lat}, lon={lon}")

    fetched = fetch_hrdps_point_forecast(
        lat=lat,
        lon=lon,
        max_hours=max_hours,
        workers=workers
    )

    records = fetched["records"]
    daily = daily_blight_summary(records)
    quality = summarize_data_quality(records, fetched["layer_diagnostics"])

    highest = max(
        [row.get("risk_score", 0) for row in daily],
        default=0
    )

    if highest >= 3:
        outlook = "high_favourable_period_possible"
    elif highest == 2:
        outlook = "watch_conditions_possible"
    elif highest == 1:
        outlook = "low_some_favourable_hours"
    else:
        outlook = "low_not_favourable"

    payload = {
        "target_id": target_id,
        "source": "eccc_hrdps_geomet_wms",
        "status": quality["status"],
        "forecast_type": "hrdps_moisture_temperature_blight_projection",
        "generated_at": utc_now().isoformat() + "Z",
        "reference_time": fetched.get("reference_time"),
        "lat": float(lat),
        "lon": float(lon),
        "forecast_hours_requested": max_hours,
        "forecast_hour_records": len(records),
        "outlook": outlook,
        "records": records,
        "timeline": daily,
        "raw_samples": fetched["raw_samples"],
        "data_quality": quality,
        "limitations": [
            "Prototype forecast; not yet locally validated for Newfoundland potato late blight decisions.",
            "Uses HRDPS point-extracted gridded forecast values.",
            "Late blight risk assumes inoculum may be present; weather favourability alone does not confirm disease presence.",
            "RH, dew point, precipitation and wetness availability depend on layer discovery and GetFeatureInfo support.",
            "HRDPS accumulated precipitation is converted to approximate hourly precipitation increments for blight wetness scoring."
        ]
    }

    path = output_path(target_id)
    save_json(path, payload)

    log(f"Wrote HRDPS blight forecast: {path}")
    log(
        f"Forecast summary for {target_id}: "
        f"records={len(records)}, days={len(daily)}, "
        f"status={quality['status']}, outlook={outlook}"
    )

    return payload


def run_for_target(target_id, max_hours=DEFAULT_FORECAST_HOURS, workers=DEFAULT_WORKERS):
    target = get_site_or_station(target_id)

    if not target:
        raise RuntimeError(f"Unknown site/station id: {target_id}")

    lat = target.get("lat")
    lon = target.get("lon")

    if lat is None or lon is None:
        raise RuntimeError(f"Target {target_id} has no lat/lon.")

    return build_hrdps_blight_forecast(
        target_id=target_id,
        lat=lat,
        lon=lon,
        max_hours=max_hours,
        workers=workers
    )


def enabled_targets_for_blight():
    targets = []

    for site in load_production_sites():
        if site.get("enabled") is True and "blight" in site.get("models_supported", []):
            targets.append(site.get("id"))

    for station in load_stations():
        if station.get("update_enabled") is True and "blight" in station.get("models_supported", []):
            targets.append(station.get("id"))

    seen = set()
    unique = []

    for item in targets:
        if not item:
            continue

        if item in seen:
            continue

        seen.add(item)
        unique.append(item)

    return unique


def parse_args():
    parser = argparse.ArgumentParser(
        description="Build HRDPS-based late blight forecast for production sites or weather stations."
    )

    parser.add_argument(
        "--target",
        default=None,
        help="Site or station id, e.g. springdale or badger_aut."
    )

    parser.add_argument(
        "--site",
        default=None,
        help="Production site id. Alias for --target."
    )

    parser.add_argument(
        "--station",
        default=None,
        help="Weather station id. Alias for --target."
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help="Run all enabled production sites and blight-capable weather stations."
    )

    parser.add_argument(
        "--hours",
        type=int,
        default=DEFAULT_FORECAST_HOURS,
        help="Maximum forecast hours to extract. Default: 48."
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help="Concurrent HRDPS requests. Default: 8. Use 1 for slow/safest mode."
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    try:
        if args.all:
            results = {}
            target_ids = enabled_targets_for_blight()

            log(f"Running HRDPS blight forecast for {len(target_ids)} target(s): {', '.join(target_ids)}")

            for target_id in target_ids:
                try:
                    results[target_id] = run_for_target(
                        target_id,
                        max_hours=args.hours,
                        workers=args.workers
                    )
                except Exception as exc:
                    log(f"ERROR for {target_id}: {exc}")
                    results[target_id] = {
                        "status": "error",
                        "error": str(exc)
                    }

            print(json.dumps({
                "status": "ok",
                "mode": "all",
                "targets": target_ids,
                "results": results
            }, indent=2))

            sys.exit(0)

        target_id = args.target or args.site or args.station or "springdale"

        result = run_for_target(
            target_id,
            max_hours=args.hours,
            workers=args.workers
        )

        print(json.dumps(result, indent=2))

    except Exception as exc:
        print(json.dumps({
            "status": "error",
            "error": str(exc)
        }, indent=2))
        sys.exit(1)