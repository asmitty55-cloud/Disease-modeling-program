import json
import math
import os
from datetime import datetime, date

CONFIG_FILE = "delia_config.json"

DEFAULT_CONFIG = {
    "season_start": {
        "month": 3,
        "day": 1,
        "label": "March 1"
    },
    "spring_emergence_base4c": {
        "base_temp_c": 4.0,
        "thresholds": [
            {"dd": 161, "label": "First emergence / ~1%", "short_label": "~1%"},
            {"dd": 204, "label": "~25% adult emergence", "short_label": "25%"},
            {"dd": 251, "label": "~50% / peak spring flight", "short_label": "50% / peak"},
            {"dd": 304, "label": "~75% adult emergence", "short_label": "75%"},
            {"dd": 387, "label": "~95% adult emergence", "short_label": "95%"}
        ]
    },
    "generation_model_base43f": {
        "base_temp_f": 43.0,
        "base_temp_c": 6.111,
        "thresholds": [
            {"dd": 300, "generation": 1, "label": "1st generation adults", "short_label": "Gen 1 adults"},
            {"dd": 1476, "generation": 2, "label": "2nd generation peak / egg laying", "short_label": "Gen 2 peak"},
            {"dd": 2652, "generation": 3, "label": "3rd generation peak / egg laying", "short_label": "Gen 3 peak"}
        ]
    }
}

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


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    if path:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


def load_config():
    config = load_json(CONFIG_FILE, default=None)
    if not config:
        return DEFAULT_CONFIG
    return config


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
            return datetime.strptime(value, fmt).replace(tzinfo=None, minute=0, second=0, microsecond=0)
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

    if date_value is not None:
        return parse_datetime(f"{date_value} 00:00")

    return None


def get_temp_c(record):
    return as_float(first_present(record, TEMP_KEYS))


def record_is_backfilled(record):
    if record.get("filled") is True:
        return True

    flags = record.get("quality_flags", [])
    if not isinstance(flags, list):
        flags = []

    if "temp_backfilled_from_nearby_stations" in flags:
        return True

    if "network_temperature_gapfill" in flags:
        return True

    gapfill = record.get("gapfill", {})
    if isinstance(gapfill, dict) and gapfill.get("variable") == "temp_c":
        return True

    return False


def record_gapfill_method(record):
    gapfill = record.get("gapfill", {})
    if isinstance(gapfill, dict):
        return gapfill.get("method")
    return None


def season_start_for_year(year, config):
    season = config.get("season_start", {})
    return date(
        year,
        int(season.get("month", 3)),
        int(season.get("day", 1))
    )


def hourly_degree_day(temp_c, base_temp_c):
    if temp_c is None:
        return 0.0
    return max(temp_c - base_temp_c, 0.0) / 24.0


def spring_stage(cumulative_dd, thresholds):
    if cumulative_dd is None:
        return {
            "stage": "unknown",
            "activity": "unknown",
            "risk": "unknown"
        }

    if cumulative_dd < thresholds[0]["dd"]:
        return {
            "stage": "pre-emergence reference period",
            "activity": "below first emergence reference",
            "risk": "low_modelled_emergence"
        }

    if cumulative_dd < thresholds[1]["dd"]:
        return {
            "stage": "first emergence",
            "activity": "early adult emergence possible",
            "risk": "early_emergence"
        }

    if cumulative_dd < thresholds[2]["dd"]:
        return {
            "stage": "increasing spring flight",
            "activity": "adult activity increasing",
            "risk": "moderate"
        }

    if cumulative_dd < thresholds[3]["dd"]:
        return {
            "stage": "peak spring flight window",
            "activity": "near peak spring adult emergence",
            "risk": "high"
        }

    if cumulative_dd < thresholds[4]["dd"]:
        return {
            "stage": "late spring flight",
            "activity": "adult emergence continuing but past peak",
            "risk": "moderate_high"
        }

    return {
        "stage": "post main spring emergence",
        "activity": "most spring adult emergence completed",
        "risk": "declining_spring_flight"
    }


def generation_stage(cumulative_dd43, gen_thresholds):
    if cumulative_dd43 is None:
        return {
            "generation_stage": "unknown",
            "current_generation": None,
            "next_generation_event": None,
            "next_generation_dd_remaining": None
        }

    passed = []
    remaining = []

    for threshold in gen_thresholds:
        if cumulative_dd43 >= threshold["dd"]:
            passed.append(threshold)
        else:
            remaining.append(threshold)

    if not passed:
        next_event = gen_thresholds[0]
        return {
            "generation_stage": "before 1st generation adult threshold",
            "current_generation": 0,
            "last_generation_event": None,
            "next_generation_event": next_event,
            "next_generation_dd_remaining": round(next_event["dd"] - cumulative_dd43, 1)
        }

    last_event = passed[-1]
    next_event = remaining[0] if remaining else None

    if next_event:
        label = f"after {last_event['short_label']}; before {next_event['short_label']}"
        remaining_dd = round(next_event["dd"] - cumulative_dd43, 1)
    else:
        label = f"after {last_event['short_label']}"
        remaining_dd = None

    return {
        "generation_stage": label,
        "current_generation": last_event.get("generation"),
        "last_generation_event": last_event,
        "next_generation_event": next_event,
        "next_generation_dd_remaining": remaining_dd
    }


def summarize_gapfill_methods(records):
    method_tally = {}

    for record in records:
        if not record_is_backfilled(record):
            continue

        method = record_gapfill_method(record) or "unknown_temperature_gapfill"
        method_tally[method] = method_tally.get(method, 0) + 1

    return method_tally


def advisory_text(cumulative_dd4, cumulative_dd43, spring_status, gen_status, coverage_complete):
    coverage_warning = ""
    if not coverage_complete:
        coverage_warning = (
            " Seasonal weather coverage does not start on March 1, so the seasonal DD value is incomplete "
            "unless earlier weather has been added."
        )

    return (
        f"Cabbage root maggot / Delia radicum seasonal DD from March 1: "
        f"{round(cumulative_dd4, 1)} DD base 4°C for spring emergence timing, and "
        f"{round(cumulative_dd43, 1)} DD base 43°F for generation-stage timing. "
        f"Spring emergence stage: {spring_status['stage']}. "
        f"Generation stage: {gen_status['generation_stage']}. "
        f"Use with field scouting, traps, crop stage, and confirmed observations."
        f"{coverage_warning}"
    )


def run_delia_model(weather, crop="cabbage", output_path=None):
    config = load_config()

    base4 = float(config["spring_emergence_base4c"].get("base_temp_c", 4.0))
    base43c = float(config["generation_model_base43f"].get("base_temp_c", 6.111))

    spring_thresholds = config["spring_emergence_base4c"].get("thresholds", [])
    gen_thresholds = config["generation_model_base43f"].get("thresholds", [])

    parsed_records = []

    for record in weather or []:
        dt = parse_datetime_from_record(record)
        if dt is None:
            continue

        temp_c = get_temp_c(record)

        parsed_records.append({
            "datetime": dt,
            "date": dt.date(),
            "record": record,
            "temp_c": temp_c,
            "has_temp": temp_c is not None,
            "is_backfilled": record_is_backfilled(record),
            "gapfill_method": record_gapfill_method(record)
        })

    parsed_records.sort(key=lambda item: item["datetime"])

    if not parsed_records:
        output = {
            "model": "delia_radicum",
            "common_name": "Cabbage root maggot",
            "scientific_name": "Delia radicum",
            "crop": crop,
            "status": "unavailable",
            "risk": "unavailable",
            "advisory": "No parseable weather records were available for Delia degree-day calculation.",
            "timeline": [],
            "data_quality": {
                "status": "unavailable",
                "notes": ["No parseable weather records were available."]
            }
        }
        save_json(output_path, output)
        return output

    latest_date = parsed_records[-1]["date"]
    season_start = season_start_for_year(latest_date.year, config)

    seasonal_records = [
        item for item in parsed_records
        if item["date"] >= season_start
    ]

    if not seasonal_records:
        output = {
            "model": "delia_radicum",
            "common_name": "Cabbage root maggot",
            "scientific_name": "Delia radicum",
            "crop": crop,
            "status": "unavailable",
            "risk": "unavailable",
            "season_start_date": season_start.isoformat(),
            "advisory": "No weather records were available on or after the configured March 1 Delia season start.",
            "timeline": [],
            "data_quality": {
                "status": "unavailable",
                "notes": [
                    f"Configured Delia season start is {season_start.isoformat()}.",
                    "No weather records were available on or after that date."
                ]
            }
        }
        save_json(output_path, output)
        return output

    first_weather_date = seasonal_records[0]["date"]
    coverage_complete = first_weather_date <= season_start

    daily = {}

    for item in seasonal_records:
        day = item["date"].isoformat()

        if day not in daily:
            daily[day] = {
                "date": day,
                "daily_dd_base4c": 0.0,
                "daily_dd_base43f": 0.0,
                "daily_dd": 0.0,
                "temperature_observation_count": 0,
                "missing_temperature_count": 0,
                "filled_temperature_count": 0,
                "backfilled_temperature_count": 0,
                "gapfill_method_tally": {}
            }

        temp_c = item["temp_c"]

        if temp_c is None:
            daily[day]["missing_temperature_count"] += 1
            continue

        daily[day]["temperature_observation_count"] += 1
        daily[day]["daily_dd_base4c"] += hourly_degree_day(temp_c, base4)
        daily[day]["daily_dd_base43f"] += hourly_degree_day(temp_c, base43c)

        if item["is_backfilled"]:
            daily[day]["filled_temperature_count"] += 1
            daily[day]["backfilled_temperature_count"] += 1

            method = item["gapfill_method"] or "unknown_temperature_gapfill"
            tally = daily[day]["gapfill_method_tally"]
            tally[method] = tally.get(method, 0) + 1

    timeline = []
    cumulative_dd4 = 0.0
    cumulative_dd43 = 0.0
    threshold_crossings = []
    crossed = set()

    all_thresholds = []
    for threshold in spring_thresholds:
        all_thresholds.append({
            "track": "spring_emergence_base4c",
            **threshold
        })
    for threshold in gen_thresholds:
        all_thresholds.append({
            "track": "generation_model_base43f",
            **threshold
        })

    for day in sorted(daily.keys()):
        row = daily[day]

        row["daily_dd_base4c"] = round(row["daily_dd_base4c"], 3)
        row["daily_dd_base43f"] = round(row["daily_dd_base43f"], 3)
        row["daily_dd"] = row["daily_dd_base4c"]

        cumulative_dd4 += row["daily_dd_base4c"]
        cumulative_dd43 += row["daily_dd_base43f"]

        row["cumulative_dd_base4c"] = round(cumulative_dd4, 3)
        row["cumulative_dd_base43f"] = round(cumulative_dd43, 3)
        row["cumulative_dd"] = row["cumulative_dd_base4c"]

        row["has_backfilled_temperature"] = row["backfilled_temperature_count"] > 0

        spring_status = spring_stage(cumulative_dd4, spring_thresholds)
        gen_status = generation_stage(cumulative_dd43, gen_thresholds)

        row["stage"] = spring_status["stage"]
        row["activity"] = spring_status["activity"]
        row["risk"] = spring_status["risk"]
        row["generation_stage"] = gen_status["generation_stage"]
        row["current_generation"] = gen_status["current_generation"]
        row["next_generation_event"] = gen_status["next_generation_event"]
        row["next_generation_dd_remaining"] = gen_status["next_generation_dd_remaining"]
        row["type"] = "observed"

        for threshold in all_thresholds:
            key = f"{threshold['track']}::{threshold['dd']}"
            if key in crossed:
                continue

            if threshold["track"] == "spring_emergence_base4c" and cumulative_dd4 >= threshold["dd"]:
                threshold_crossings.append({
                    "date": day,
                    "track": threshold["track"],
                    "dd": threshold["dd"],
                    "label": threshold["label"]
                })
                crossed.add(key)

            if threshold["track"] == "generation_model_base43f" and cumulative_dd43 >= threshold["dd"]:
                threshold_crossings.append({
                    "date": day,
                    "track": threshold["track"],
                    "dd": threshold["dd"],
                    "generation": threshold.get("generation"),
                    "label": threshold["label"]
                })
                crossed.add(key)

        timeline.append(row)

    current_cumulative_dd4 = round(cumulative_dd4, 3)
    current_cumulative_dd43 = round(cumulative_dd43, 3)

    current_spring_status = spring_stage(current_cumulative_dd4, spring_thresholds)
    current_generation_status = generation_stage(current_cumulative_dd43, gen_thresholds)

    total_records = len(seasonal_records)
    usable_temp_records = sum(1 for item in seasonal_records if item["has_temp"])
    missing_temp_records = total_records - usable_temp_records
    backfilled_temp_records = sum(1 for item in seasonal_records if item["is_backfilled"])

    notes = [
        f"Delia degree-day accumulation starts on March 1: {season_start.isoformat()}.",
        f"Spring emergence track uses base {base4}°C.",
        "Generation-stage track uses base 43°F / 6.111°C.",
        "Hourly degree-days are calculated as max(temp_c - base_temp_c, 0) / 24 and summed by day.",
        "Backfilled or estimated temperature values are included in DD accumulation but flagged in timeline and data quality."
    ]

    data_quality_status = "ok"

    if not coverage_complete:
        data_quality_status = "warning"
        notes.append(
            f"Weather coverage starts on {first_weather_date.isoformat()}, after the March 1 season start. "
            "Cumulative DD is incomplete unless earlier seasonal weather is added."
        )

    if missing_temp_records > 0:
        data_quality_status = "warning"
        notes.append(
            f"{missing_temp_records} seasonal hourly record(s) still lack usable temperature and were excluded from DD accumulation."
        )

    if backfilled_temp_records > 0:
        notes.append(
            f"{backfilled_temp_records} seasonal hourly temperature value(s) were backfilled or estimated and are flagged."
        )

    output = {
        "model": "delia_radicum",
        "common_name": "Cabbage root maggot",
        "scientific_name": "Delia radicum",
        "crop": crop,
        "status": current_spring_status["stage"],
        "risk": current_spring_status["risk"],
        "activity": current_spring_status["activity"],
        "season_start_rule": "March 1",
        "season_start_date": season_start.isoformat(),
        "first_weather_date_used": first_weather_date.isoformat(),
        "latest_weather_date": latest_date.isoformat(),
        "seasonal_weather_coverage_complete": coverage_complete,
        "base_temp_c": base4,
        "current_cumulative_dd": current_cumulative_dd4,
        "current_cumulative_dd_base4c": current_cumulative_dd4,
        "current_cumulative_dd_base43f": current_cumulative_dd43,
        "spring_emergence_status": current_spring_status,
        "generation_status": current_generation_status,
        "threshold_reference_lines": spring_thresholds,
        "generation_threshold_reference_lines": gen_thresholds,
        "threshold_crossings": threshold_crossings,
        "threshold_reference_note": (
            "Spring emergence reference lines use DD base 4°C. "
            "Generation-stage reference lines use DD base 43°F / 6.111°C from March 1."
        ),
        "advisory": advisory_text(
            current_cumulative_dd4,
            current_cumulative_dd43,
            current_spring_status,
            current_generation_status,
            coverage_complete
        ),
        "timeline": timeline,
        "data_quality": {
            "status": data_quality_status,
            "season_start_date": season_start.isoformat(),
            "first_weather_date_used": first_weather_date.isoformat(),
            "latest_weather_date": latest_date.isoformat(),
            "seasonal_weather_coverage_complete": coverage_complete,
            "seasonal_hourly_records": total_records,
            "usable_temperature_records": usable_temp_records,
            "missing_temperature_records": missing_temp_records,
            "backfilled_temperature_records": backfilled_temp_records,
            "temperature_gapfill_method_tally": summarize_gapfill_methods([item["record"] for item in seasonal_records]),
            "notes": notes
        }
    }

    save_json(output_path, output)
    return output