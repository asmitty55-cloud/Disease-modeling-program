import json
import math
import os
from collections import defaultdict
from datetime import datetime, date


SETTINGS_CANDIDATES = [
    "model_settings.json",
    "Model_settings.json",
    os.path.join("config", "model_settings.json"),
    os.path.join("config", "Model_settings.json")
]


DEFAULT_SETTINGS = {
    "base_temp_c": 4.4,
    "official_degree_day_method": "daily_min_max_average",
    "thresholds_dd": {
        "first_generation_monitoring_start": 200,
        "first_generation_peak": 220,
        "first_generation_monitoring_end": 250,
        "second_generation_rutabaga_monitoring_start": 780,
        "second_generation_rutabaga_monitoring_end": 800
    },
    "experimental": {
        "calculate_hourly_degree_days": True,
        "hourly_dd_is_advisory": False,
        "hourly_note": "Calculated for comparison only; official advisory uses the NL daily min/max method."
    },
    "data_quality": {
        "minimum_hourly_temperature_observations_per_day": 18,
        "maximum_fill_gap_hours_for_model_use": 3
    }
}


def load_settings():
    for path in SETTINGS_CANDIDATES:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                all_settings = json.load(f)

            raw = all_settings.get("delia_radicum", all_settings)

            settings = DEFAULT_SETTINGS.copy()
            settings.update(raw)

            if "base_temp" in raw and "base_temp_c" not in raw:
                settings["base_temp_c"] = raw["base_temp"]

            if "thresholds" in raw and "thresholds_dd" not in raw:
                old = raw["thresholds"]
                settings["thresholds_dd"] = {
                    "first_generation_monitoring_start": old.get("emergence_start", 200),
                    "first_generation_peak": old.get("peak", 220),
                    "first_generation_monitoring_end": old.get("generation_complete", 250),
                    "second_generation_rutabaga_monitoring_start": 780,
                    "second_generation_rutabaga_monitoring_end": 800
                }

            return settings

    return DEFAULT_SETTINGS


SETTINGS = load_settings()
BASE_TEMP_C = float(SETTINGS.get("base_temp_c", 4.4))
THRESHOLDS = SETTINGS.get("thresholds_dd", DEFAULT_SETTINGS["thresholds_dd"])

MIN_OBS_PER_DAY = int(
    SETTINGS.get("data_quality", {}).get(
        "minimum_hourly_temperature_observations_per_day",
        18
    )
)


def parse_datetime(value):
    if value is None:
        return None

    if isinstance(value, datetime):
        return value

    if isinstance(value, date):
        return datetime(value.year, value.month, value.day)

    if isinstance(value, str):
        value = value.strip()

        formats = [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%d %H:%M",
            "%Y-%m-%d",
            "%Y/%m/%d %H:%M:%S",
            "%Y/%m/%d %H:%M",
            "%Y/%m/%d"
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

    return None


def as_float(value):
    if value in (None, "", "NA", "NaN", "nan"):
        return None

    try:
        result = float(value)
    except (TypeError, ValueError):
        return None

    if math.isnan(result):
        return None

    return result


def extract_datetime(row):
    keys = [
        "datetime",
        "date_time",
        "timestamp",
        "time",
        "Date/Time (LST)",
        "date"
    ]

    for key in keys:
        if key in row:
            parsed = parse_datetime(row.get(key))
            if parsed:
                return parsed

    return None


def extract_temp_c(row):
    keys = [
        "temp_c",
        "temperature_c",
        "temperature",
        "temp",
        "Temp (°C)",
        "Temp (C)"
    ]

    for key in keys:
        if key in row:
            value = as_float(row.get(key))
            if value is not None:
                return value

    return None


def record_type(row):
    return row.get("type") or row.get("source") or "observed"


def load_weather_from_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Weather file not found: {path}")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, dict):
        if "hourly" in data:
            return data["hourly"]

        if "timeline" in data:
            return data["timeline"]

        if "weather" in data:
            return data["weather"]

        return []

    return data


def group_weather_by_day(weather):
    grouped = defaultdict(list)
    skipped = 0

    for row in weather:
        if not isinstance(row, dict):
            skipped += 1
            continue

        dt = extract_datetime(row)
        temp_c = extract_temp_c(row)

        if dt is None or temp_c is None:
            skipped += 1
            continue

        grouped[dt.date().isoformat()].append({
            "datetime": dt.isoformat(timespec="minutes"),
            "temp_c": temp_c,
            "type": record_type(row),
            "filled": bool(row.get("filled", False)),
            "quality": row.get("quality", "observed")
        })

    return dict(sorted(grouped.items())), skipped


def daily_degree_day_from_min_max(temps, base_temp_c=BASE_TEMP_C):
    if not temps:
        return None

    tmin = min(temps)
    tmax = max(temps)

    dd = ((tmin + tmax) / 2.0) - base_temp_c

    if dd <= 0:
        return 0.0

    return dd


def daily_degree_day_from_hourly(temps, base_temp_c=BASE_TEMP_C):
    if not temps:
        return None

    total = 0.0

    for temp in temps:
        hourly_value = temp - base_temp_c

        if hourly_value > 0:
            total += hourly_value

    return total / 24.0


def activity_index(cumulative_dd, crop="cabbage"):
    first_peak = THRESHOLDS["first_generation_peak"]

    first_distance = (cumulative_dd - first_peak) / 55.0
    first = math.exp(-0.5 * pow(first_distance, 2)) * 100.0

    crop = crop.lower()

    if crop == "rutabaga":
        second_peak = (
            THRESHOLDS["second_generation_rutabaga_monitoring_start"]
            + THRESHOLDS["second_generation_rutabaga_monitoring_end"]
        ) / 2.0

        second_distance = (cumulative_dd - second_peak) / 75.0
        second = math.exp(-0.5 * pow(second_distance, 2)) * 70.0

        value = max(first, second)

        if value > 100:
            value = 100.0

        return round(value, 1)

    if first > 100:
        first = 100.0

    return round(first, 1)


def get_stage(cumulative_dd, crop="cabbage"):
    crop = (crop or "cabbage").lower()

    first_start = THRESHOLDS["first_generation_monitoring_start"]
    first_peak = THRESHOLDS["first_generation_peak"]
    first_end = THRESHOLDS["first_generation_monitoring_end"]
    second_start = THRESHOLDS["second_generation_rutabaga_monitoring_start"]
    second_end = THRESHOLDS["second_generation_rutabaga_monitoring_end"]

    if cumulative_dd < first_start:
        return {
            "stage": "pre_first_generation_monitoring",
            "risk": "low",
            "advisory": "Not yet at the first-generation monitoring threshold. Prepare traps/scouting as 200 DD approaches.",
            "next_threshold_dd": first_start,
            "dd_remaining": round(first_start - cumulative_dd, 1)
        }

    if first_start <= cumulative_dd < first_peak:
        return {
            "stage": "begin_first_generation_egg_monitoring",
            "risk": "watch",
            "advisory": "Begin monitoring for eggs using felt traps or soil counts. Check fields 2-3 times per week.",
            "next_threshold_dd": first_peak,
            "dd_remaining": round(first_peak - cumulative_dd, 1)
        }

    if first_peak <= cumulative_dd <= first_end:
        return {
            "stage": "first_generation_peak",
            "risk": "high",
            "advisory": "First-generation adult emergence is near peak. Continue egg monitoring; treatment decisions should be based on first eggs observed and label guidance.",
            "next_threshold_dd": first_end,
            "dd_remaining": max(round(first_end - cumulative_dd, 1), 0)
        }

    if crop == "rutabaga" and cumulative_dd < second_start:
        return {
            "stage": "between_first_and_second_generation",
            "risk": "moderate",
            "advisory": "First-generation peak has passed. For rutabaga, continue accumulating DD toward second-generation monitoring at 780-800 DD.",
            "next_threshold_dd": second_start,
            "dd_remaining": round(second_start - cumulative_dd, 1)
        }

    if crop == "rutabaga" and second_start <= cumulative_dd <= second_end:
        return {
            "stage": "second_generation_rutabaga_monitoring",
            "risk": "high",
            "advisory": "Rutabaga second-generation monitoring window. Monitor for eggs and base treatment decisions on field observations and label guidance.",
            "next_threshold_dd": second_end,
            "dd_remaining": max(round(second_end - cumulative_dd, 1), 0)
        }

    return {
        "stage": "post_key_monitoring_window",
        "risk": "declining",
        "advisory": "The main DD monitoring window has passed for this crop. Continue field scouting if local pressure remains high.",
        "next_threshold_dd": None,
        "dd_remaining": None
    }


def calculate_gdd(weather, crop="cabbage", biofix_date=None):
    grouped, skipped_rows = group_weather_by_day(weather)

    if biofix_date:
        parsed_biofix = parse_datetime(biofix_date)
        biofix_dt = parsed_biofix.date() if parsed_biofix else None
    else:
        biofix_dt = None

    cumulative_dd = 0.0
    cumulative_hourly_dd = 0.0

    timeline = []

    invalid_days = 0
    partial_days = 0
    total_filled_rows = 0

    for day, rows in grouped.items():
        day_date = parse_datetime(day).date()

        if biofix_dt and day_date < biofix_dt:
            continue

        temps = [r["temp_c"] for r in rows]
        obs_count = len(temps)
        filled_count = sum(1 for r in rows if r.get("filled"))

        total_filled_rows += filled_count

        valid_for_official = obs_count >= MIN_OBS_PER_DAY

        if not valid_for_official:
            invalid_days += 1

            daily_dd = None
            hourly_dd = None

            stage_info = {
                "stage": "insufficient_weather_data",
                "risk": "unavailable",
                "advisory": "Insufficient temperature observations for this day; DD not accumulated.",
                "next_threshold_dd": None,
                "dd_remaining": None
            }

        else:
            if obs_count < 24:
                partial_days += 1

            daily_dd = daily_degree_day_from_min_max(temps, BASE_TEMP_C)
            hourly_dd = daily_degree_day_from_hourly(temps, BASE_TEMP_C)

            cumulative_dd += daily_dd
            cumulative_hourly_dd += hourly_dd

            stage_info = get_stage(cumulative_dd, crop=crop)

        entry = {
            "date": day,
            "type": "forecast" if any(r["type"] == "forecast" for r in rows) else "observed",
            "daily_dd": None if daily_dd is None else round(daily_dd, 2),
            "cumulative_dd": round(cumulative_dd, 2),
            "hourly_dd_experimental": None if hourly_dd is None else round(hourly_dd, 2),
            "cumulative_hourly_dd_experimental": round(cumulative_hourly_dd, 2),
            "activity": activity_index(cumulative_dd, crop=crop),
            "temperature_min_c": None if not temps else round(min(temps), 2),
            "temperature_max_c": None if not temps else round(max(temps), 2),
            "temperature_observation_count": obs_count,
            "filled_temperature_count": filled_count,
            "data_quality": "ok" if obs_count >= 24 else ("partial" if valid_for_official else "insufficient")
        }

        entry.update(stage_info)

        timeline.append(entry)

    final_stage = get_stage(cumulative_dd, crop=crop)

    status = "ok"
    notes = []

    if invalid_days:
        status = "warning"
        notes.append(f"{invalid_days} day(s) had insufficient temperature observations and were not accumulated.")

    if partial_days:
        status = "warning"
        notes.append(f"{partial_days} day(s) had partial hourly coverage but met the minimum observation rule.")

    if skipped_rows:
        notes.append(f"{skipped_rows} weather row(s) were skipped because date/time or temperature was missing.")

    result = {
        "model": "delia_radicum",
        "common_name": "Cabbage root maggot",
        "crop": crop,
        "region": SETTINGS.get("region", "Newfoundland and Labrador"),
        "base_temp_c": BASE_TEMP_C,
        "degree_day_method": SETTINGS.get("official_degree_day_method", "daily_min_max_average"),
        "formula": "max((((daily_min_c + daily_max_c) / 2) - base_temp_c), 0)",
        "thresholds_dd": THRESHOLDS,
        "current_cumulative_dd": round(cumulative_dd, 2),
        "current_cumulative_hourly_dd_experimental": round(cumulative_hourly_dd, 2),
        "hourly_dd_experimental_note": SETTINGS.get("experimental", {}).get(
            "hourly_note",
            "Calculated for comparison only; official advisory uses the NL daily min/max method."
        ),
        "status": final_stage["stage"],
        "risk": final_stage["risk"],
        "advisory": final_stage["advisory"],
        "next_threshold_dd": final_stage["next_threshold_dd"],
        "dd_remaining": final_stage["dd_remaining"],
        "data_quality": {
            "status": status,
            "days_modelled": len(timeline),
            "invalid_days": invalid_days,
            "partial_days": partial_days,
            "filled_temperature_rows": total_filled_rows,
            "skipped_weather_rows": skipped_rows,
            "minimum_hourly_temperature_observations_per_day": MIN_OBS_PER_DAY,
            "notes": notes
        },
        "timeline": timeline
    }

    return result


def run_delia_model(
    weather=None,
    crop="cabbage",
    biofix_date=None,
    input_path=os.path.join("data", "weather", "weather.json"),
    output_path=os.path.join("data", "models", "delia.json")
):
    if weather is None:
        weather = load_weather_from_file(input_path)

    result = calculate_gdd(
        weather=weather,
        crop=crop,
        biofix_date=biofix_date
    )

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return result


if __name__ == "__main__":
    run_delia_model()