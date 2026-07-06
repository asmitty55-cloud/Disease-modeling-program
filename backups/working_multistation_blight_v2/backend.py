import argparse
import json
import os
from datetime import datetime

from delia_model import run_delia_model
from weather_engine import run_weather_engine, load_stations
from blight_model import build_blight_model
from forecast_engine import load_station_forecast
from forecast_projection import apply_forecasts_to_station_outputs


DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
MODEL_DIR = os.path.join(DATA_DIR, "models")

os.makedirs(WEATHER_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)


def station_weather_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "weather.json")


def station_status_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "status.json")


def station_model_dir(station_id):
    return os.path.join(MODEL_DIR, station_id)


def station_model_path(station_id, file_name):
    return os.path.join(station_model_dir(station_id), file_name)


def save_json(path, data):
    output_dir = os.path.dirname(path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def unavailable_model_output(station_id, model_id, common_name, reason, crop=None):
    return {
        "model": model_id,
        "common_name": common_name,
        "station_id": station_id,
        "crop": crop,
        "status": "unavailable",
        "risk": "unavailable",
        "advisory": "Model output is unavailable for this station because usable weather data could not be loaded.",
        "unavailable_reason": reason,
        "data_quality": {
            "status": "unavailable",
            "notes": [
                reason,
                "No synthetic weather fallback was used."
            ]
        },
        "forecast": {
            "status": "not_available",
            "outlook": "Forecast projection is unavailable because observed model output is unavailable.",
            "timeline": []
        },
        "timeline": []
    }


def write_unavailable_outputs(station_id, reason):
    os.makedirs(station_model_dir(station_id), exist_ok=True)

    delia = unavailable_model_output(
        station_id=station_id,
        model_id="delia_radicum",
        common_name="Cabbage root maggot",
        reason=reason,
        crop="cabbage"
    )

    delia_rutabaga = unavailable_model_output(
        station_id=station_id,
        model_id="delia_radicum",
        common_name="Cabbage root maggot",
        reason=reason,
        crop="rutabaga"
    )

    blight = unavailable_model_output(
        station_id=station_id,
        model_id="blight",
        common_name="Potato late blight",
        reason=reason,
        crop="potato"
    )

    save_json(station_model_path(station_id, "delia.json"), delia)
    save_json(station_model_path(station_id, "delia_rutabaga.json"), delia_rutabaga)
    save_json(station_model_path(station_id, "blight.json"), blight)

    status_payload = {
        "station_id": station_id,
        "last_update_attempt": datetime.now().isoformat(timespec="seconds"),
        "status": "unavailable",
        "record_count": 0,
        "latest_valid_temperature_datetime": None,
        "quality": {
            "status": "unavailable",
            "missing_temp_rows": None,
            "missing_rh_rows": None,
            "long_essential_data_gaps": [],
            "notes": [
                reason,
                "Unavailable model outputs were written so the web app can fail safely."
            ]
        }
    }

    save_json(station_status_path(station_id), status_payload)

    return {
        "status": "unavailable",
        "station_id": station_id,
        "reason": reason,
        "outputs": {
            "delia": station_model_path(station_id, "delia.json"),
            "delia_rutabaga": station_model_path(station_id, "delia_rutabaga.json"),
            "blight": station_model_path(station_id, "blight.json")
        }
    }


def run_station_models(station_id):
    try:
        weather_payload = run_weather_engine(station_id=station_id)
        hourly_weather = weather_payload.get("hourly", [])

        if not hourly_weather:
            reason = f"No hourly weather records were produced for station '{station_id}'."
            return write_unavailable_outputs(station_id, reason)

    except Exception as exc:
        reason = f"Weather update failed for station '{station_id}': {str(exc)}"
        return write_unavailable_outputs(station_id, reason)

    os.makedirs(station_model_dir(station_id), exist_ok=True)

    output_paths = {
        "weather": station_weather_path(station_id),
        "delia": station_model_path(station_id, "delia.json"),
        "delia_rutabaga": station_model_path(station_id, "delia_rutabaga.json"),
        "blight": station_model_path(station_id, "blight.json")
    }

    run_delia_model(
        weather=hourly_weather,
        crop="cabbage",
        output_path=output_paths["delia"]
    )

    run_delia_model(
        weather=hourly_weather,
        crop="rutabaga",
        output_path=output_paths["delia_rutabaga"]
    )

    build_blight_model(
        station_id=station_id,
        weather=hourly_weather,
        output_path=output_paths["blight"]
    )

    forecast_records = load_station_forecast(station_id)

    forecast_results = apply_forecasts_to_station_outputs(
        station_id=station_id,
        forecast_records=forecast_records,
        output_paths=output_paths
    )

    return {
        "status": "ok",
        "station_id": station_id,
        "forecast_records": len(forecast_records),
        "forecast_outputs": forecast_results,
        "outputs": output_paths
    }


def enabled_station_ids():
    ids = []

    for station in load_stations():
        if station.get("update_enabled") is True:
            station_id = station.get("id")

            if station_id:
                ids.append(station_id)

    return ids


def run_backend(station_id="deerlake", all_stations=False):
    if all_stations:
        results = {}

        for sid in enabled_station_ids():
            results[sid] = run_station_models(sid)

        return {
            "status": "ok",
            "mode": "all_enabled_stations",
            "results": results
        }

    return run_station_models(station_id)


def parse_args():
    parser = argparse.ArgumentParser(description="Run Ag DSS backend models.")

    parser.add_argument(
        "--station",
        default="deerlake",
        help="Station ID from stations.json. Default: deerlake"
    )

    parser.add_argument(
        "--all-stations",
        action="store_true",
        help="Run all stations where update_enabled is true in stations.json."
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    result = run_backend(
        station_id=args.station,
        all_stations=args.all_stations
    )

    print(json.dumps(result, indent=2))