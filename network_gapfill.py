import json
import math
import os
from datetime import datetime, timedelta

DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
REPORT_DIR = os.path.join(DATA_DIR, "gapfill_reports")

DEFAULT_MAX_DISTANCE_KM = 250
DEFAULT_MAX_DONORS = 3
BIAS_LOOKBACK_HOURS = 168
IDW_POWER = 2
TEMPORAL_LOOKBACK_DAYS = 7

TEMP_KEYS = [
    "temp_c",
    "temperature_c",
    "temperature",
    "temp",
    "air_temp_c",
    "air_temperature_c",
    "Temp (°C)",
    "Temp (C)",
    "Temperature (°C)",
    "Temperature (C)"
]

DATETIME_KEYS = [
    "datetime",
    "date_time",
    "dateTime",
    "timestamp",
    "time",
    "local_datetime",
    "local_time",
    "Date/Time",
    "Date/Time (LST)",
    "Date/Time (UTC)",
    "LOCAL_DATE_TIME"
]

DATE_KEYS = [
    "date",
    "local_date",
    "Date",
    "LOCAL_DATE"
]

HOUR_KEYS = [
    "hour",
    "local_hour",
    "Hour",
    "LOCAL_HOUR"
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


def first_present(record, keys):
    for key in keys:
        if key in record and record.get(key) not in (None, ""):
            return record.get(key)
    return None


def parse_datetime(value):
    if value is None:
        return None

    if isinstance(value, datetime):
        return value.replace(tzinfo=None, minute=0, second=0, microsecond=0)

    value = str(value).strip()

    formats = [
        "%Y-%m-%dT%H:%M",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S",
        "%Y/%m/%d %H:%M",
        "%Y/%m/%d %H:%M:%S",
        "%d/%m/%Y %H:%M",
        "%d/%m/%Y %H:%M:%S",
        "%m/%d/%Y %H:%M",
        "%m/%d/%Y %H:%M:%S"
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


def parse_datetime_from_record(record):
    direct_value = first_present(record, DATETIME_KEYS)
    dt = parse_datetime(direct_value)
    if dt is not None:
        return dt

    date_value = first_present(record, DATE_KEYS)
    hour_value = first_present(record, HOUR_KEYS)

    if date_value is not None and hour_value is not None:
        try:
            hour_text = str(hour_value).strip()
            hour_int = int(float(hour_text.split(":")[0]))
            return parse_datetime(f"{date_value} {hour_int:02d}:00")
        except (TypeError, ValueError):
            return None

    return None


def hour_key(dt):
    return dt.strftime("%Y-%m-%dT%H")


def record_hour_key(record):
    dt = parse_datetime_from_record(record)
    if dt is None:
        return None
    return hour_key(dt)


def valid_temp(record):
    return as_float(first_present(record, TEMP_KEYS))


def get_record_date(record):
    date = first_present(record, DATE_KEYS)
    if date:
        return str(date)

    dt = parse_datetime_from_record(record)
    if dt is None:
        return None

    return dt.date().isoformat()


def haversine_km(lat1, lon1, lat2, lon2):
    radius = 6371.0

    phi1 = math.radians(float(lat1))
    phi2 = math.radians(float(lat2))
    d_phi = math.radians(float(lat2) - float(lat1))
    d_lambda = math.radians(float(lon2) - float(lon1))

    a = (
        math.sin(d_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    )

    return radius * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def weather_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "weather.json")


def station_has_coordinates(station):
    return station.get("lat") is not None and station.get("lon") is not None


def station_supports_model(station, model_id):
    supported = station.get("models_supported", [])
    return model_id in supported


def eligible_station_candidates_for_site(
    site,
    model_id,
    stations_file="stations.json",
    max_distance_km=None,
    require_enabled=True,
    require_update_enabled=True,
    require_model_supported=True
):
    if site.get("lat") is None or site.get("lon") is None:
        return []

    selection = site.get("weather_station_selection", {})

    if max_distance_km is None:
        max_distance_km = selection.get("max_distance_km", DEFAULT_MAX_DISTANCE_KM)

    require_enabled = selection.get("require_enabled", require_enabled)
    require_update_enabled = selection.get("require_update_enabled", require_update_enabled)
    require_model_supported = selection.get("require_model_supported", require_model_supported)

    candidates = []

    for station in load_stations(stations_file):
        station_id = station.get("id")
        if not station_id:
            continue

        distance = None
        eligible = True
        reasons = []

        if not station_has_coordinates(station):
            eligible = False
            reasons.append("missing_coordinates")
        else:
            distance = haversine_km(
                site["lat"],
                site["lon"],
                station["lat"],
                station["lon"]
            )

        if distance is not None and distance > max_distance_km:
            eligible = False
            reasons.append("outside_max_distance")

        if require_enabled and station.get("enabled") is not True:
            eligible = False
            reasons.append("not_enabled")

        if require_update_enabled and station.get("update_enabled") is not True:
            eligible = False
            reasons.append("update_not_enabled")

        if require_model_supported and not station_supports_model(station, model_id):
            eligible = False
            reasons.append("model_not_supported")

        candidates.append({
            "station_id": station_id,
            "name": station.get("name", station_id),
            "distance_km": None if distance is None else round(distance, 1),
            "eligible": eligible,
            "reasons": reasons,
            "station": station
        })

    candidates.sort(
        key=lambda item: (
            0 if item["eligible"] else 1,
            item["distance_km"] if item["distance_km"] is not None else 999999
        )
    )

    return candidates


def resolve_weather_station_for_site(site, model_id, stations_file="stations.json"):
    candidates = eligible_station_candidates_for_site(
        site=site,
        model_id=model_id,
        stations_file=stations_file
    )

    eligible = [item for item in candidates if item["eligible"]]

    if not eligible:
        return {
            "status": "unavailable",
            "method": "nearest_eligible",
            "model": model_id,
            "selected_station_id": None,
            "selected_station_name": None,
            "distance_km": None,
            "candidate_stations": [
                {
                    "station_id": item["station_id"],
                    "name": item["name"],
                    "distance_km": item["distance_km"],
                    "eligible": item["eligible"],
                    "reasons": item["reasons"]
                }
                for item in candidates
            ]
        }

    selected = eligible[0]

    return {
        "status": "ok",
        "method": "nearest_eligible",
        "model": model_id,
        "selected_station_id": selected["station_id"],
        "selected_station_name": selected["name"],
        "distance_km": selected["distance_km"],
        "candidate_stations": [
            {
                "station_id": item["station_id"],
                "name": item["name"],
                "distance_km": item["distance_km"],
                "eligible": item["eligible"],
                "reasons": item["reasons"]
            }
            for item in candidates
        ]
    }


def load_weather_records(station_id):
    payload = load_json(weather_path(station_id), default=None)

    if not payload:
        return []

    hourly = payload.get("hourly", [])

    if not isinstance(hourly, list):
        return []

    return hourly


def weather_hour_map_from_records(records):
    by_hour = {}
    parse_failures = 0
    usable_temp_records = 0

    for record in records:
        key = record_hour_key(record)
        if key is None:
            parse_failures += 1
            continue

        if valid_temp(record) is not None:
            usable_temp_records += 1

        by_hour[key] = {
            "datetime": parse_datetime_from_record(record),
            "record": record
        }

    return by_hour, {
        "record_count": len(records),
        "hour_map_count": len(by_hour),
        "parse_failures": parse_failures,
        "usable_temp_records": usable_temp_records,
        "first_hour": min(by_hour.keys()) if by_hour else None,
        "last_hour": max(by_hour.keys()) if by_hour else None
    }


def station_lookup(stations_file="stations.json"):
    lookup = {}

    for station in load_stations(stations_file):
        station_id = station.get("id")

        if not station_id:
            continue

        if not station_has_coordinates(station):
            continue

        lookup[station_id] = {
            "id": station_id,
            "name": station.get("name", station_id),
            "lat": float(station["lat"]),
            "lon": float(station["lon"]),
            "enabled": station.get("enabled", False),
            "update_enabled": station.get("update_enabled", False),
            "models_supported": station.get("models_supported", [])
        }

    return lookup


def build_station_weather_cache(station_ids):
    cache = {}

    for station_id in station_ids:
        log(f"    Loading donor weather: {station_id}")
        records = load_weather_records(station_id)
        hour_map, diagnostics = weather_hour_map_from_records(records)
        cache[station_id] = {
            "records": records,
            "hour_map": hour_map,
            "diagnostics": diagnostics
        }
        log(
            f"    Donor {station_id}: "
            f"{diagnostics['record_count']} records, "
            f"{diagnostics['hour_map_count']} parsed hours, "
            f"{diagnostics['usable_temp_records']} usable temps"
        )

    return cache


def recent_bias(target_map, donor_map, target_dt):
    differences = []

    for offset in range(1, BIAS_LOOKBACK_HOURS + 1):
        key = hour_key(target_dt - timedelta(hours=offset))

        target_item = target_map.get(key)
        donor_item = donor_map.get(key)

        if not target_item or not donor_item:
            continue

        target_temp = valid_temp(target_item["record"])
        donor_temp = valid_temp(donor_item["record"])

        if target_temp is None or donor_temp is None:
            continue

        differences.append(target_temp - donor_temp)

    if not differences:
        return 0.0

    return sum(differences) / len(differences)


def exact_hour_donor_candidates(
    target_station_id,
    target_dt,
    target_info,
    target_map,
    all_station_info,
    donor_weather_cache,
    model_id,
    max_distance_km=DEFAULT_MAX_DISTANCE_KM,
    max_donors=DEFAULT_MAX_DONORS
):
    candidates = []
    target_hour_key = hour_key(target_dt)

    for donor_id, donor_info in all_station_info.items():
        if donor_id == target_station_id:
            continue

        if donor_info.get("enabled") is not True:
            continue

        if donor_info.get("update_enabled") is not True:
            continue

        if model_id not in donor_info.get("models_supported", []):
            continue

        donor_cached = donor_weather_cache.get(donor_id)
        if not donor_cached:
            continue

        donor_map = donor_cached.get("hour_map", {})
        donor_item = donor_map.get(target_hour_key)

        if donor_item is None:
            continue

        donor_temp = valid_temp(donor_item["record"])
        if donor_temp is None:
            continue

        distance = haversine_km(
            target_info["lat"],
            target_info["lon"],
            donor_info["lat"],
            donor_info["lon"]
        )

        if distance > max_distance_km:
            continue

        bias = recent_bias(
            target_map=target_map,
            donor_map=donor_map,
            target_dt=target_dt
        )

        adjusted_temp = donor_temp + bias

        candidates.append({
            "donor_id": donor_id,
            "donor_name": donor_info["name"],
            "distance_km": round(distance, 3),
            "raw_temp_c": donor_temp,
            "bias_c": round(bias, 3),
            "adjusted_temp_c": round(adjusted_temp, 3),
            "source_datetime": donor_item["record"].get("datetime"),
            "method": "exact_hour_spatial"
        })

    candidates.sort(key=lambda item: item["distance_km"])
    return candidates[:max_donors]


def same_hour_recent_values(hour_map, target_dt, days=TEMPORAL_LOOKBACK_DAYS):
    values = []

    for day_offset in range(1, days + 1):
        dt = target_dt - timedelta(days=day_offset)
        item = hour_map.get(hour_key(dt))
        if not item:
            continue

        temp = valid_temp(item["record"])
        if temp is None:
            continue

        values.append({
            "datetime": dt.isoformat(),
            "temp_c": temp
        })

    return values


def temporal_candidate_from_target(target_map, target_dt):
    values = same_hour_recent_values(target_map, target_dt)

    if not values:
        return None

    avg = sum(item["temp_c"] for item in values) / len(values)

    return {
        "method": "target_same_hour_recent_mean",
        "adjusted_temp_c": round(avg, 3),
        "raw_temp_c": round(avg, 3),
        "bias_c": 0,
        "source_values": values
    }


def temporal_donor_candidates(
    target_station_id,
    target_dt,
    target_info,
    target_map,
    all_station_info,
    donor_weather_cache,
    model_id,
    max_distance_km=DEFAULT_MAX_DISTANCE_KM,
    max_donors=DEFAULT_MAX_DONORS
):
    candidates = []

    for donor_id, donor_info in all_station_info.items():
        if donor_id == target_station_id:
            continue

        if donor_info.get("enabled") is not True:
            continue

        if donor_info.get("update_enabled") is not True:
            continue

        if model_id not in donor_info.get("models_supported", []):
            continue

        distance = haversine_km(
            target_info["lat"],
            target_info["lon"],
            donor_info["lat"],
            donor_info["lon"]
        )

        if distance > max_distance_km:
            continue

        donor_cached = donor_weather_cache.get(donor_id)
        if not donor_cached:
            continue

        donor_map = donor_cached.get("hour_map", {})
        values = same_hour_recent_values(donor_map, target_dt)

        if not values:
            continue

        donor_recent_mean = sum(item["temp_c"] for item in values) / len(values)
        bias = recent_bias(
            target_map=target_map,
            donor_map=donor_map,
            target_dt=target_dt
        )

        adjusted_temp = donor_recent_mean + bias

        candidates.append({
            "donor_id": donor_id,
            "donor_name": donor_info["name"],
            "distance_km": round(distance, 3),
            "raw_temp_c": round(donor_recent_mean, 3),
            "bias_c": round(bias, 3),
            "adjusted_temp_c": round(adjusted_temp, 3),
            "source_values": values,
            "method": "donor_same_hour_recent_mean"
        })

    candidates.sort(key=lambda item: item["distance_km"])
    return candidates[:max_donors]


def idw_temperature(candidates):
    weighted_sum = 0.0
    weight_sum = 0.0

    for donor in candidates:
        distance = max(float(donor.get("distance_km", 1.0)), 1.0)
        weight = 1.0 / (distance ** IDW_POWER)

        weighted_sum += donor["adjusted_temp_c"] * weight
        weight_sum += weight

    if weight_sum == 0:
        return None

    return weighted_sum / weight_sum


def apply_temp_fill(record, filled_temp, method, candidates, model_id):
    record["temp_c"] = round(filled_temp, 2)
    record["filled"] = True
    record["quality"] = "temp_backfilled_nearby_station"

    flags = record.get("quality_flags", [])
    if not isinstance(flags, list):
        flags = []

    base_flags = [
        "temp_backfilled_from_nearby_stations",
        "network_temperature_gapfill",
        f"{model_id}_temperature_gapfill",
        method
    ]

    for flag in base_flags:
        if flag not in flags:
            flags.append(flag)

    record["quality_flags"] = flags

    record["gapfill"] = {
        "variable": "temp_c",
        "model_scope": model_id,
        "method": method,
        "max_distance_km": DEFAULT_MAX_DISTANCE_KM,
        "max_donors": DEFAULT_MAX_DONORS,
        "bias_lookback_hours": BIAS_LOOKBACK_HOURS,
        "temporal_lookback_days": TEMPORAL_LOOKBACK_DAYS,
        "idw_power": IDW_POWER,
        "donors": candidates,
        "warning": "Only temperature was backfilled. RH, dew point, precipitation, wind, weather text, and wetness inputs were not filled."
    }


def build_gapfilled_temperature_records(
    target_station_id,
    records,
    stations_file="stations.json",
    model_id="delia",
    max_distance_km=DEFAULT_MAX_DISTANCE_KM,
    max_donors=DEFAULT_MAX_DONORS,
    write_report=True,
    report_suffix="temperature_gapfill"
):
    log(f"  Starting temperature gapfill for {target_station_id} [{model_id}]")

    stations = station_lookup(stations_file)

    if target_station_id not in stations:
        log(f"  Gapfill skipped: {target_station_id} lacks coordinates in stations.json")
        return {
            "records": [dict(r) for r in records],
            "report": {
                "station_id": target_station_id,
                "status": "not_available",
                "reason": "Target station lacks coordinates in stations.json.",
                "filled_temp_hours": 0,
                "remaining_missing_temp_after_backfill": None
            }
        }

    output_records = [dict(r) for r in records]
    target_info = stations[target_station_id]
    target_map, target_diagnostics = weather_hour_map_from_records(output_records)

    donor_station_ids = [
        station_id
        for station_id, station_info in stations.items()
        if station_id != target_station_id
        and station_info.get("enabled") is True
        and station_info.get("update_enabled") is True
        and model_id in station_info.get("models_supported", [])
    ]

    log(f"  Target records: {target_diagnostics['record_count']}")
    log(f"  Target parsed hours: {target_diagnostics['hour_map_count']}")
    log(f"  Loading {len(donor_station_ids)} donor station(s): {', '.join(donor_station_ids)}")

    donor_weather_cache = build_station_weather_cache(donor_station_ids)

    missing_hour_keys = []
    unparseable_missing_rows = 0

    for record in output_records:
        if valid_temp(record) is not None:
            continue

        key = record_hour_key(record)
        if key is None:
            unparseable_missing_rows += 1
            continue

        missing_hour_keys.append(key)

    log(f"  Missing temp rows found: {len(missing_hour_keys) + unparseable_missing_rows}")
    log(f"  Parseable missing temp rows: {len(missing_hour_keys)}")
    log(f"  Unparseable missing temp rows: {unparseable_missing_rows}")

    donor_diagnostics = {}

    for donor_id, cached in donor_weather_cache.items():
        donor_map = cached.get("hour_map", {})
        matching_hours = 0
        matching_hours_with_temp = 0

        for key in missing_hour_keys:
            donor_item = donor_map.get(key)
            if donor_item is not None:
                matching_hours += 1
                if valid_temp(donor_item["record"]) is not None:
                    matching_hours_with_temp += 1

        donor_diagnostics[donor_id] = {
            **cached.get("diagnostics", {}),
            "matching_target_missing_hours": matching_hours,
            "matching_target_missing_hours_with_temp": matching_hours_with_temp
        }

        log(
            f"  Donor match check {donor_id}: "
            f"{matching_hours} matching missing hours, "
            f"{matching_hours_with_temp} with usable temp"
        )

    filled_count = 0
    remaining_missing = 0
    method_tally = {
        "exact_hour_spatial_idw": 0,
        "target_same_hour_recent_mean": 0,
        "donor_same_hour_recent_idw": 0
    }

    filled_examples = []
    not_filled_examples = []

    for record in output_records:
        if valid_temp(record) is not None:
            continue

        dt = parse_datetime_from_record(record)
        if dt is None:
            remaining_missing += 1
            if len(not_filled_examples) < 20:
                not_filled_examples.append({
                    "reason": "target_datetime_unparseable",
                    "record_keys": list(record.keys())
                })
            continue

        candidates = exact_hour_donor_candidates(
            target_station_id=target_station_id,
            target_dt=dt,
            target_info=target_info,
            target_map=target_map,
            all_station_info=stations,
            donor_weather_cache=donor_weather_cache,
            model_id=model_id,
            max_distance_km=max_distance_km,
            max_donors=max_donors
        )

        fill_method = None
        filled_temp = None
        fill_candidates = []

        if candidates:
            filled_temp = idw_temperature(candidates)
            fill_method = "exact_hour_spatial_idw"
            fill_candidates = candidates

        if filled_temp is None:
            target_temporal = temporal_candidate_from_target(target_map, dt)
            if target_temporal:
                filled_temp = target_temporal["adjusted_temp_c"]
                fill_method = "target_same_hour_recent_mean"
                fill_candidates = [target_temporal]

        if filled_temp is None:
            temporal_donors = temporal_donor_candidates(
                target_station_id=target_station_id,
                target_dt=dt,
                target_info=target_info,
                target_map=target_map,
                all_station_info=stations,
                donor_weather_cache=donor_weather_cache,
                model_id=model_id,
                max_distance_km=max_distance_km,
                max_donors=max_donors
            )
            if temporal_donors:
                filled_temp = idw_temperature(temporal_donors)
                fill_method = "donor_same_hour_recent_idw"
                fill_candidates = temporal_donors

        if filled_temp is None:
            remaining_missing += 1
            if len(not_filled_examples) < 20:
                not_filled_examples.append({
                    "datetime": dt.isoformat(),
                    "hour_key": hour_key(dt),
                    "reason": "no_exact_spatial_or_temporal_temperature_candidate"
                })
            continue

        apply_temp_fill(
            record=record,
            filled_temp=filled_temp,
            method=fill_method,
            candidates=fill_candidates,
            model_id=model_id
        )

        target_map[hour_key(dt)] = {
            "datetime": dt,
            "record": record
        }

        filled_count += 1
        method_tally[fill_method] = method_tally.get(fill_method, 0) + 1

        if len(filled_examples) < 20:
            filled_examples.append({
                "datetime": record.get("datetime") or dt.isoformat(),
                "filled_temp_c": record.get("temp_c"),
                "method": fill_method,
                "candidates": fill_candidates
            })

    report = {
        "station_id": target_station_id,
        "status": "ok",
        "model_scope": model_id,
        "filled_temp_hours": filled_count,
        "visited_missing_temp_rows": len(missing_hour_keys) + unparseable_missing_rows,
        "unparseable_missing_temp_rows": unparseable_missing_rows,
        "remaining_missing_temp_after_backfill": remaining_missing,
        "method": "tiered_temperature_gapfill",
        "method_order": [
            "observed_target_temp",
            "exact_hour_spatial_idw",
            "target_same_hour_recent_mean",
            "donor_same_hour_recent_idw"
        ],
        "method_tally": method_tally,
        "max_distance_km": max_distance_km,
        "max_donors": max_donors,
        "bias_lookback_hours": BIAS_LOOKBACK_HOURS,
        "temporal_lookback_days": TEMPORAL_LOOKBACK_DAYS,
        "idw_power": IDW_POWER,
        "target_diagnostics": target_diagnostics,
        "donor_station_ids_loaded_once": donor_station_ids,
        "donor_diagnostics": donor_diagnostics,
        "examples": filled_examples,
        "not_filled_examples": not_filled_examples,
        "notes": [
            "Only temp_c was backfilled.",
            "Every filled hourly value is flagged with quality_flags and a gapfill metadata object.",
            "RH, dew point, precipitation amount, wind, weather text, and wetness inputs were not filled.",
            "Exact-hour spatial gapfill is preferred. If all nearby stations are also missing for the same hour, a same-hour recent temperature estimate is used and explicitly flagged.",
            "Temporal estimates should be interpreted as operational imputation for temperature-based model continuity, not as observed weather."
        ]
    }

    if write_report:
        os.makedirs(REPORT_DIR, exist_ok=True)
        report_path = os.path.join(REPORT_DIR, f"{target_station_id}_{report_suffix}.json")
        save_json(report_path, report)
        log(f"  Wrote gapfill report: {report_path}")

    log(
        f"  Gapfill complete for {target_station_id} [{model_id}]: "
        f"filled={filled_count}, remaining={remaining_missing}, methods={method_tally}"
    )

    return {
        "records": output_records,
        "report": report
    }


def build_gapfilled_temperature_weather_payload(
    target_station_id,
    weather_payload,
    stations_file="stations.json",
    model_id="delia",
    max_distance_km=DEFAULT_MAX_DISTANCE_KM,
    max_donors=DEFAULT_MAX_DONORS,
    write_report=True
):
    records = weather_payload.get("hourly", [])

    result = build_gapfilled_temperature_records(
        target_station_id=target_station_id,
        records=records,
        stations_file=stations_file,
        model_id=model_id,
        max_distance_km=max_distance_km,
        max_donors=max_donors,
        write_report=write_report,
        report_suffix=f"{model_id}_temperature_gapfill_report"
    )

    payload = dict(weather_payload)
    payload["hourly"] = result["records"]

    data_quality = payload.get("data_quality", {})
    if not isinstance(data_quality, dict):
        data_quality = {}

    key = f"{model_id}_temperature_gapfill"
    data_quality[key] = result["report"]
    data_quality["temperature_gapfill_standard"] = True

    notes = data_quality.get("notes", [])
    if not isinstance(notes, list):
        notes = []

    if result["report"].get("filled_temp_hours", 0) > 0:
        notes.append(
            f"{result['report']['filled_temp_hours']} missing temperature hour(s) were backfilled for {model_id} using tiered temperature gapfill."
        )

    notes.append("Temperature backfill did not fill RH, dew point, precipitation, wind, weather text, or wetness inputs.")
    data_quality["notes"] = notes

    payload["data_quality"] = data_quality

    return payload


def date_gapfill_counts(records):
    counts = {}

    for record in records:
        date = get_record_date(record)

        if not date:
            continue

        flags = record.get("quality_flags", [])
        if not isinstance(flags, list):
            flags = []

        gapfill = record.get("gapfill", {})
        if not isinstance(gapfill, dict):
            gapfill = {}

        is_backfilled = (
            record.get("filled") is True
            and (
                "temp_backfilled_from_nearby_stations" in flags
                or "network_temperature_gapfill" in flags
                or gapfill.get("variable") == "temp_c"
            )
        )

        if is_backfilled:
            counts[date] = counts.get(date, 0) + 1

    return counts


if __name__ == "__main__":
    print("network_gapfill.py provides nearest-station resolver and tiered diagnostic temperature-only backfill.")