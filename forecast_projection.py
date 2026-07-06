import json
import os
from collections import defaultdict


DELIA_BASE_TEMP_C = 4.4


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


def as_float(value):
    try:
        if value is None:
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def group_by_day(records):
    grouped = defaultdict(list)

    for row in records:
        date = row.get("date")

        if date:
            grouped[date].append(row)

    return grouped


def forecast_summary(records):
    if not records:
        return {
            "status": "not_available",
            "record_count": 0,
            "start": None,
            "end": None
        }

    return {
        "status": "available",
        "record_count": len(records),
        "start": records[0].get("datetime"),
        "end": records[-1].get("datetime")
    }


def delia_thresholds_for_crop(crop):
    if crop == "rutabaga":
        return [
            {"name": "first_generation_monitoring", "dd": 200},
            {"name": "first_generation_peak", "dd": 220},
            {"name": "rutabaga_second_generation_monitoring", "dd": 780},
            {"name": "rutabaga_second_generation_peak", "dd": 800}
        ]

    return [
        {"name": "first_generation_monitoring", "dd": 200},
        {"name": "first_generation_peak", "dd": 220}
    ]


def next_delia_threshold(current_dd, crop):
    for threshold in delia_thresholds_for_crop(crop):
        if current_dd < threshold["dd"]:
            return threshold

    return None


def build_delia_forecast(model_output, forecast_records, crop):
    summary = forecast_summary(forecast_records)

    if not forecast_records:
        return {
            **summary,
            "model": "delia",
            "forecast_type": "temperature_dd_projection",
            "outlook": "No forecast data available for this station.",
            "next_threshold": None,
            "projected_next_threshold_date": None,
            "projected_dd_added": 0,
            "projected_cumulative_dd_end": model_output.get("current_cumulative_dd"),
            "timeline": []
        }

    current_dd = as_float(model_output.get("current_cumulative_dd"))

    if current_dd is None:
        current_dd = 0

    projected_cumulative_dd = current_dd
    projected_dd_added = 0

    threshold = next_delia_threshold(current_dd, crop)
    projected_threshold_date = None

    grouped = group_by_day(forecast_records)
    timeline = []

    for day in sorted(grouped.keys()):
        rows = grouped[day]

        temps = [
            as_float(row.get("temp_c"))
            for row in rows
            if as_float(row.get("temp_c")) is not None
        ]

        if not temps:
            continue

        tmin = min(temps)
        tmax = max(temps)
        tavg = (tmin + tmax) / 2.0

        daily_dd = max(tavg - DELIA_BASE_TEMP_C, 0)

        hourly_dd = sum(
            max(temp - DELIA_BASE_TEMP_C, 0)
            for temp in temps
        ) / 24.0

        projected_cumulative_dd += daily_dd
        projected_dd_added += daily_dd

        if threshold and projected_threshold_date is None:
            if projected_cumulative_dd >= threshold["dd"]:
                projected_threshold_date = day

        timeline.append({
            "date": day,
            "type": "forecast",
            "forecast_daily_dd": round(daily_dd, 2),
            "forecast_hourly_dd_experimental": round(hourly_dd, 2),
            "projected_cumulative_dd": round(projected_cumulative_dd, 2),
            "tmin_c": round(tmin, 2),
            "tmax_c": round(tmax, 2),
            "valid_hour_count": len(temps)
        })

    if threshold and projected_threshold_date:
        outlook = (
            f"Forecast temperatures project the next Delia threshold "
            f"({threshold['name']} at {threshold['dd']} DD) around {projected_threshold_date}."
        )
    elif threshold:
        outlook = (
            f"Forecast temperatures do not reach the next Delia threshold "
            f"({threshold['name']} at {threshold['dd']} DD) within the available forecast window."
        )
    else:
        outlook = "No remaining configured Delia threshold is pending."

    return {
        **summary,
        "model": "delia",
        "forecast_type": "temperature_dd_projection",
        "outlook": outlook,
        "next_threshold": threshold,
        "projected_next_threshold_date": projected_threshold_date,
        "projected_dd_added": round(projected_dd_added, 2),
        "projected_cumulative_dd_end": round(projected_cumulative_dd, 2),
        "timeline": timeline
    }


def unavailable_blight_forecast(forecast_records):
    summary = forecast_summary(forecast_records)

    return {
        **summary,
        "model": "blight",
        "forecast_type": "not_available_from_citypage_source",
        "outlook": (
            "Blight forecast is not enabled from ECCC Citypage forecast data because "
            "relative humidity, dew point, and precipitation amount are not available in this forecast source."
        ),
        "timeline": []
    }


def apply_forecast_to_model_file(path, forecast_records, crop):
    data = load_json(path)

    if data is None:
        return None

    file_name = os.path.basename(path)
    model = data.get("model")

    if model == "delia_radicum" or file_name in ["delia.json", "delia_rutabaga.json"]:
        data["forecast"] = build_delia_forecast(
            model_output=data,
            forecast_records=forecast_records,
            crop=crop
        )
    elif model == "blight" or file_name == "blight.json":
        data["forecast"] = unavailable_blight_forecast(forecast_records)
    else:
        data["forecast"] = {
            **forecast_summary(forecast_records),
            "forecast_type": "not_implemented",
            "outlook": "Forecast projection is not implemented for this model.",
            "timeline": []
        }

    save_json(path, data)

    return data


def apply_forecasts_to_station_outputs(station_id, forecast_records, output_paths):
    crop_map = {
        "delia": "cabbage",
        "delia_rutabaga": "rutabaga",
        "blight": "potato"
    }

    results = {}

    for key, path in output_paths.items():
        if key == "weather":
            continue

        updated = apply_forecast_to_model_file(
            path=path,
            forecast_records=forecast_records,
            crop=crop_map.get(key, "")
        )

        if updated:
            forecast = updated.get("forecast", {})
            results[key] = {
                "path": path,
                "forecast_status": forecast.get("status"),
                "forecast_type": forecast.get("forecast_type"),
                "forecast_records": forecast.get("record_count", 0)
            }
        else:
            results[key] = {
                "path": path,
                "forecast_status": "not_updated",
                "forecast_records": 0
            }

    return results