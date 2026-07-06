# code_bundle.md

Generated: 2026-07-03T09:41:35

This bundle was created for code review / continuation in chat.



==========================================================================================
## FILE: app.py
==========================================================================================

```python
from flask import Flask, jsonify, request, send_from_directory
import json
import os


app = Flask(__name__)

BASE_DIR = os.path.abspath(".")
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(DATA_DIR, "models")
WEATHER_DIR = os.path.join(DATA_DIR, "weather")

STATIONS_FILE = os.path.join(BASE_DIR, "stations.json")
CROPS_FILE = os.path.join(BASE_DIR, "crops.json")
MODEL_METADATA_FILE = os.path.join(BASE_DIR, "model_metadata.json")


ALLOWED_MODELS = {
    "delia": "delia.json",
    "delia_rutabaga": "delia_rutabaga.json",
    "blight": "blight.json"
}


def load_json(path):
    if not os.path.exists(path):
        return None

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_stations():
    stations = load_json(STATIONS_FILE)

    if stations is None:
        return []

    return stations


def station_exists(station_id):
    for station in load_stations():
        if station.get("id") == station_id:
            return True

    return False


def model_file_name(model_id, crop=None):
    if model_id == "delia" and crop == "rutabaga":
        return "delia_rutabaga.json"

    return ALLOWED_MODELS.get(model_id)


def station_model_path(station_id, model_id, crop=None):
    file_name = model_file_name(model_id, crop=crop)

    if not file_name:
        return None

    return os.path.join(MODEL_DIR, station_id, file_name)


def legacy_model_path(model_id, crop=None):
    file_name = model_file_name(model_id, crop=crop)

    if not file_name:
        return None

    return os.path.join(MODEL_DIR, file_name)


def load_model(station_id, model_id, crop=None):
    path = station_model_path(station_id, model_id, crop=crop)

    if path and os.path.exists(path):
        return load_json(path), path

    legacy_path = legacy_model_path(model_id, crop=crop)

    if legacy_path and os.path.exists(legacy_path):
        return load_json(legacy_path), legacy_path

    return None, path or legacy_path


def station_weather_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "weather.json")


def station_status_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "status.json")


def weather_range(weather_data):
    if not weather_data:
        return None, None

    hourly = weather_data.get("hourly", [])

    if not hourly:
        return None, None

    first = hourly[0].get("datetime") or hourly[0].get("date")
    last = hourly[-1].get("datetime") or hourly[-1].get("date")

    return first, last


def summarize_station_status(station):
    station_id = station.get("id", "")

    weather_status_path = station_status_path(station_id)
    weather_path = station_weather_path(station_id)

    status_data = load_json(weather_status_path)
    weather_data = load_json(weather_path)

    weather_status = "missing"
    latest_valid_temperature_datetime = None
    record_count = 0
    missing_temp_rows = None
    missing_rh_rows = None
    long_essential_data_gaps = []
    notes = []
    data_range_start = None
    data_range_end = None

    if weather_data:
        data_range_start, data_range_end = weather_range(weather_data)

    if status_data:
        weather_status = status_data.get("status", "unknown")
        latest_valid_temperature_datetime = status_data.get("latest_valid_temperature_datetime")
        record_count = status_data.get("record_count", 0)

        quality = status_data.get("quality", {})
        missing_temp_rows = quality.get("missing_temp_rows")
        missing_rh_rows = quality.get("missing_rh_rows")
        long_essential_data_gaps = quality.get("long_essential_data_gaps", [])
        notes = quality.get("notes", [])

    elif weather_data:
        quality = weather_data.get("data_quality", {})
        weather_status = quality.get("status", "unknown")
        latest_valid_temperature_datetime = quality.get("latest_valid_temperature_datetime")
        record_count = len(weather_data.get("hourly", []))
        missing_temp_rows = quality.get("missing_temp_rows")
        missing_rh_rows = quality.get("missing_rh_rows")
        long_essential_data_gaps = quality.get("long_essential_data_gaps", [])
        notes = quality.get("notes", [])

    model_files = {}

    for model_id, file_name in ALLOWED_MODELS.items():
        path = os.path.join(MODEL_DIR, station_id, file_name)

        model_files[model_id] = {
            "path": path,
            "exists": os.path.exists(path)
        }

    supported_models = station.get("models_supported", [])

    supported_model_status = {}

    for model_id in supported_models:
        if model_id == "delia":
            supported_model_status["delia"] = model_files.get("delia", {})
            supported_model_status["delia_rutabaga"] = model_files.get("delia_rutabaga", {})
        elif model_id == "blight":
            supported_model_status["blight"] = model_files.get("blight", {})

    all_supported_outputs_exist = True

    if supported_models:
        for model_id, info in supported_model_status.items():
            if not info.get("exists"):
                all_supported_outputs_exist = False
    else:
        all_supported_outputs_exist = False

    if weather_status == "missing":
        overall_status = "missing_weather"
    elif weather_status == "unavailable":
        overall_status = "missing_weather"
    elif not all_supported_outputs_exist and station.get("update_enabled") is True:
        overall_status = "missing_model_output"
    elif weather_status == "warning":
        overall_status = "warning"
    elif weather_status == "ok" and all_supported_outputs_exist:
        overall_status = "ok"
    else:
        overall_status = "not_active"

    return {
        "station_id": station_id,
        "name": station.get("name", station_id),
        "role": station.get("role", "candidate"),
        "enabled": station.get("enabled", False),
        "update_enabled": station.get("update_enabled", False),
        "climate_id": station.get("climate_id", ""),
        "station_id_external": station.get("station_id", ""),
        "models_supported": supported_models,
        "overall_status": overall_status,
        "weather": {
            "status": weather_status,
            "weather_file": weather_path,
            "status_file": weather_status_path,
            "weather_file_exists": os.path.exists(weather_path),
            "status_file_exists": os.path.exists(weather_status_path),
            "data_range_start": data_range_start,
            "data_range_end": data_range_end,
            "latest_valid_temperature_datetime": latest_valid_temperature_datetime,
            "record_count": record_count,
            "missing_temp_rows": missing_temp_rows,
            "missing_rh_rows": missing_rh_rows,
            "long_essential_data_gaps": long_essential_data_gaps,
            "notes": notes
        },
        "models": supported_model_status,
        "example_command": f"python backend.py --station {station_id}"
    }


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/crop")
def crop():
    return send_from_directory(BASE_DIR, "crop.html")


@app.route("/model")
def model():
    return send_from_directory(BASE_DIR, "model.html")


@app.route("/status")
def status_page():
    return send_from_directory(BASE_DIR, "status.html")


@app.route("/crops.json")
def crops_json():
    data = load_json(CROPS_FILE)

    if data is None:
        return jsonify({
            "error": "crops.json not found"
        }), 404

    return jsonify(data)


@app.route("/model_metadata.json")
def model_metadata_json():
    data = load_json(MODEL_METADATA_FILE)

    if data is None:
        return jsonify({
            "error": "model_metadata.json not found"
        }), 404

    return jsonify(data)


@app.route("/stations.json")
def stations_json():
    data = load_stations()

    return jsonify(data)


@app.route("/api/stations")
def api_stations():
    stations = load_stations()

    enabled_only = request.args.get("enabled", "false").lower() == "true"

    if enabled_only:
        stations = [s for s in stations if s.get("enabled", False)]

    return jsonify({
        "stations": stations
    })


@app.route("/api/status")
def api_status():
    stations = load_stations()

    station_id = request.args.get("station", "").lower()

    if station_id:
        for station in stations:
            if station.get("id") == station_id:
                return jsonify(summarize_station_status(station))

        return jsonify({
            "error": "Unknown station",
            "requested_station": station_id
        }), 404

    summaries = [summarize_station_status(station) for station in stations]

    counts = {
        "ok": 0,
        "warning": 0,
        "missing_weather": 0,
        "missing_model_output": 0,
        "not_active": 0,
        "other": 0
    }

    for item in summaries:
        status = item.get("overall_status", "other")

        if status in counts:
            counts[status] += 1
        else:
            counts["other"] += 1

    return jsonify({
        "summary": counts,
        "stations": summaries
    })


@app.route("/api/model")
def api_model():
    model_id = request.args.get("model", "delia").lower()
    crop_id = request.args.get("crop", "").lower()
    station_id = request.args.get("station", "deerlake").lower()

    if model_id not in ALLOWED_MODELS:
        return jsonify({
            "error": "Unknown or unavailable model",
            "requested_model": model_id,
            "allowed_models": sorted(ALLOWED_MODELS.keys())
        }), 400

    if not station_exists(station_id):
        return jsonify({
            "error": "Unknown station",
            "requested_station": station_id
        }), 400

    data, loaded_path = load_model(
        station_id=station_id,
        model_id=model_id,
        crop=crop_id
    )

    if data is None:
        return jsonify({
            "error": "Model output not found for selected station. Run backend.py for this station.",
            "model": model_id,
            "crop": crop_id,
            "station": station_id,
            "expected_path": loaded_path,
            "example_command": f"python backend.py --station {station_id}"
        }), 404

    data["_request"] = {
        "station": station_id,
        "crop": crop_id,
        "model": model_id,
        "loaded_path": loaded_path
    }

    return jsonify(data)


@app.route("/api/weather")
def api_weather():
    station_id = request.args.get("station", "deerlake").lower()

    path = os.path.join(WEATHER_DIR, station_id, "weather.json")

    if not os.path.exists(path):
        legacy_path = os.path.join(WEATHER_DIR, "weather.json")

        if os.path.exists(legacy_path):
            path = legacy_path

    data = load_json(path)

    if data is None:
        return jsonify({
            "error": "weather.json not found for station. Run weather_engine.py or backend.py first.",
            "station": station_id,
            "expected_path": path
        }), 404

    return jsonify(data)


@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })


if __name__ == "__main__":
    app.run(debug=True)
```


==========================================================================================
## FILE: backend.py
==========================================================================================

```python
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
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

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
            "record_count": 0,
            "start": None,
            "end": None,
            "outlook": "Forecast projection is unavailable because observed model output is unavailable.",
            "timeline": []
        },
        "timeline": []
    }


def write_unavailable_outputs(station_id, reason):
    os.makedirs(station_model_dir(station_id), exist_ok=True)

    save_json(
        station_model_path(station_id, "delia.json"),
        unavailable_model_output(
            station_id=station_id,
            model_id="delia_radicum",
            common_name="Cabbage root maggot",
            reason=reason,
            crop="cabbage"
        )
    )

    save_json(
        station_model_path(station_id, "delia_rutabaga.json"),
        unavailable_model_output(
            station_id=station_id,
            model_id="delia_radicum",
            common_name="Cabbage root maggot",
            reason=reason,
            crop="rutabaga"
        )
    )

    save_json(
        station_model_path(station_id, "blight.json"),
        unavailable_model_output(
            station_id=station_id,
            model_id="blight",
            common_name="Potato late blight",
            reason=reason,
            crop="potato"
        )
    )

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
        "reason": reason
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

    forecast_outputs = apply_forecasts_to_station_outputs(
        station_id=station_id,
        forecast_records=forecast_records,
        output_paths=output_paths
    )

    return {
        "status": "ok",
        "station_id": station_id,
        "forecast_records": len(forecast_records),
        "forecast_outputs": forecast_outputs,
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
```


==========================================================================================
## FILE: weather_engine.py
==========================================================================================

```python
import csv
import json
import os
import urllib.request
from datetime import datetime, timedelta


DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
STATIONS_FILE = "stations.json"

DEFAULT_STATION = "deerlake"
MAX_GAP_FILL_HOURS = 3

REQUEST_TIMEOUT_SECONDS = 60

DATAMART_HOURLY_BASE = "https://dd.weather.gc.ca/today/climate/observations/hourly/csv"

os.makedirs(WEATHER_DIR, exist_ok=True)


def load_json(path, default=None):
    if not os.path.exists(path):
        return default

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    output_dir = os.path.dirname(path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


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
    return os.path.join(WEATHER_DIR, station_id)


def station_raw_dir(station_id):
    return os.path.join(station_weather_dir(station_id), "raw")


def station_weather_json_path(station_id):
    return os.path.join(station_weather_dir(station_id), "weather.json")


def station_status_path(station_id):
    return os.path.join(station_weather_dir(station_id), "status.json")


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


def load_eccc_csv(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Weather CSV not found: {path}")

    records = []

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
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

    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
        content = response.read()

    with open(output_path, "wb") as f:
        f.write(content)

    return output_path


def download_station_year(station, year):
    station_id = station.get("id", DEFAULT_STATION)
    url = build_datamart_url(station, year)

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

        return {
            "status": status,
            "year": year,
            "url": url,
            "path": output_path,
            "validation": validation
        }

    except Exception as exc:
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

    return merged, source_results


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

    download_results = []

    if allow_download:
        download_results = update_raw_downloads(station)

    source_records, source_results = load_records_from_all_sources(station)

    if not source_records:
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
```


==========================================================================================
## FILE: delia_model.py
==========================================================================================

```python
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
```


==========================================================================================
## FILE: blight_model.py
==========================================================================================

```python
import json
import os
from collections import defaultdict


MODEL_VERSION = "interim_blight_v2_wetness_decay"

RH_WET_THRESHOLD = 90
DEWPOINT_SPREAD_WET_C = 1.0
SMITH_MIN_TEMP_C = 10
SMITH_RH_HOURS = 11
MIN_HOURS_FOR_DAY = 18

RISK_DECAY_DRY_DAY = 1
RISK_DECAY_VERY_DRY_DAY = 2


def safe_number(value):
    try:
        if value is None:
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def has_weather_text_signal(text):
    weather_text = str(text or "").lower()

    return (
        "rain" in weather_text
        or "drizzle" in weather_text
        or "fog" in weather_text
        or "mist" in weather_text
        or "shower" in weather_text
    )


def is_wet_hour(row):
    temp_c = safe_number(row.get("temp_c"))
    dewpoint_c = safe_number(row.get("dewpoint_c"))
    rh = safe_number(row.get("rh"))
    precip_mm = safe_number(row.get("precip_mm"))

    if rh is not None and rh >= RH_WET_THRESHOLD:
        return True

    if precip_mm is not None and precip_mm > 0:
        return True

    if temp_c is not None and dewpoint_c is not None:
        if (temp_c - dewpoint_c) <= DEWPOINT_SPREAD_WET_C:
            return True

    if has_weather_text_signal(row.get("weather")):
        return True

    return False


def wet_hour_reason(row):
    reasons = []

    temp_c = safe_number(row.get("temp_c"))
    dewpoint_c = safe_number(row.get("dewpoint_c"))
    rh = safe_number(row.get("rh"))
    precip_mm = safe_number(row.get("precip_mm"))

    if rh is not None and rh >= RH_WET_THRESHOLD:
        reasons.append("rh90")

    if precip_mm is not None and precip_mm > 0:
        reasons.append("precip")

    if temp_c is not None and dewpoint_c is not None:
        if (temp_c - dewpoint_c) <= DEWPOINT_SPREAD_WET_C:
            reasons.append("dewpoint_spread")

    if has_weather_text_signal(row.get("weather")):
        reasons.append("weather_text")

    return reasons


def classify_daily_risk(daily_favourability, risk_index, full_smith_period):
    if full_smith_period or risk_index >= 18:
        return "high"

    if daily_favourability >= 4 or risk_index >= 10:
        return "watch"

    if daily_favourability > 0 or risk_index >= 4:
        return "low_watch"

    return "low"


def advisory_for_day(risk_level, full_smith_period, smith_day, wet_hours, precip_hours, risk_change):
    if full_smith_period:
        return "Full Smith Period detected. Extended humid/wet blight-favourable weather occurred; scout fields and review protectant coverage."

    if risk_level == "high":
        return "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage."

    if risk_level == "watch":
        return "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions."

    if risk_level == "low_watch":
        if smith_day:
            return "One Smith day occurred but a full Smith Period was not detected. Continue monitoring closely."

        if wet_hours >= 10:
            return "Extended wet/humid period occurred. Blight risk remains low-watch; continue monitoring."

        if precip_hours > 0:
            return "Some precipitation-associated wetness occurred. Continue monitoring."

        if risk_change < 0:
            return "Conditions were less favourable and the risk index declined, but continue routine monitoring."

        return "Some wetness/favourability present. Continue monitoring."

    return "No major blight-favourable weather signal detected for this day."


def daily_favourability_score(
    wet_hours,
    rh90_hours,
    precip_hours,
    dewpoint_wet_hours,
    tavg,
    wet_tavg,
    smith_day,
    full_smith_period
):
    score = 0

    if wet_hours >= 16:
        score += 3
    elif wet_hours >= 10:
        score += 2
    elif wet_hours >= 6:
        score += 1

    if wet_hours >= 6:
        if wet_tavg is not None and 10 <= wet_tavg <= 24:
            score += 2
        elif wet_tavg is not None and 7 <= wet_tavg < 10:
            score += 1
        elif wet_tavg is not None and 24 < wet_tavg <= 28:
            score += 1

    if rh90_hours >= 11 and tavg >= 10:
        score += 1

    if precip_hours >= 3:
        score += 1

    if dewpoint_wet_hours >= 10:
        score += 1

    if full_smith_period:
        score += 4
    elif smith_day:
        score += 2

    return score


def build_blight_model(station_id, weather=None, output_path=None):
    if weather is None:
        weather = []

    if output_path is None:
        output_path = os.path.join("data", "models", station_id, "blight.json")

    by_day = defaultdict(list)
    skipped = 0

    for row in weather:
        date = row.get("date")

        temp_c = safe_number(row.get("temp_c"))
        rh = safe_number(row.get("rh"))

        if not date or temp_c is None or rh is None:
            skipped += 1
            continue

        by_day[date].append(row)

    timeline = []
    risk_index = 0
    previous_smith_day = False

    for day in sorted(by_day.keys()):
        rows = by_day[day]

        temps = [
            safe_number(r.get("temp_c"))
            for r in rows
            if safe_number(r.get("temp_c")) is not None
        ]

        rhs = [
            safe_number(r.get("rh"))
            for r in rows
            if safe_number(r.get("rh")) is not None
        ]

        if not temps or not rhs:
            continue

        tmin = min(temps)
        tavg = sum(temps) / len(temps)

        wet_rows = [r for r in rows if is_wet_hour(r)]
        wet_temps = [
            safe_number(r.get("temp_c"))
            for r in wet_rows
            if safe_number(r.get("temp_c")) is not None
        ]

        wet_tavg = None

        if wet_temps:
            wet_tavg = sum(wet_temps) / len(wet_temps)

        rh90_hours = sum(
            1
            for r in rows
            if safe_number(r.get("rh")) is not None
            and safe_number(r.get("rh")) >= RH_WET_THRESHOLD
        )

        precip_hours = sum(
            1
            for r in rows
            if safe_number(r.get("precip_mm")) is not None
            and safe_number(r.get("precip_mm")) > 0
        )

        precip_total_mm = sum(
            safe_number(r.get("precip_mm")) or 0
            for r in rows
        )

        dewpoint_wet_hours = 0

        for r in rows:
            temp_c = safe_number(r.get("temp_c"))
            dewpoint_c = safe_number(r.get("dewpoint_c"))

            if temp_c is not None and dewpoint_c is not None:
                if (temp_c - dewpoint_c) <= DEWPOINT_SPREAD_WET_C:
                    dewpoint_wet_hours += 1

        weather_text_wet_hours = sum(
            1
            for r in rows
            if has_weather_text_signal(r.get("weather"))
        )

        wet_hours = len(wet_rows)

        smith_day = (
            len(rows) >= MIN_HOURS_FOR_DAY
            and tmin >= SMITH_MIN_TEMP_C
            and rh90_hours >= SMITH_RH_HOURS
        )

        full_smith_period = smith_day and previous_smith_day
        previous_smith_day = smith_day

        favourability = daily_favourability_score(
            wet_hours=wet_hours,
            rh90_hours=rh90_hours,
            precip_hours=precip_hours,
            dewpoint_wet_hours=dewpoint_wet_hours,
            tavg=tavg,
            wet_tavg=wet_tavg,
            smith_day=smith_day,
            full_smith_period=full_smith_period
        )

        previous_risk_index = risk_index

        if favourability > 0:
            risk_index += favourability
        else:
            if wet_hours <= 2 and rh90_hours <= 2 and precip_hours == 0:
                risk_index = max(risk_index - RISK_DECAY_VERY_DRY_DAY, 0)
            else:
                risk_index = max(risk_index - RISK_DECAY_DRY_DAY, 0)

        risk_change = risk_index - previous_risk_index

        risk_level = classify_daily_risk(
            daily_favourability=favourability,
            risk_index=risk_index,
            full_smith_period=full_smith_period
        )

        advisory = advisory_for_day(
            risk_level=risk_level,
            full_smith_period=full_smith_period,
            smith_day=smith_day,
            wet_hours=wet_hours,
            precip_hours=precip_hours,
            risk_change=risk_change
        )

        wetness_methods = defaultdict(int)

        for r in rows:
            for reason in wet_hour_reason(r):
                wetness_methods[reason] += 1

        timeline.append({
            "date": day,
            "type": "observed",

            "risk": round(risk_index, 2),
            "daily_favourability": favourability,
            "risk_level": risk_level,
            "event": full_smith_period,
            "smith_day": smith_day,
            "full_smith_period": full_smith_period,
            "tmin_c": round(tmin, 2),
            "tavg_c": round(tavg, 2),
            "rh90_hours": rh90_hours,
            "rain_or_fog_hours": weather_text_wet_hours,
            "wet_hours_proxy": wet_hours,
            "advisory": advisory,

            "risk_index": round(risk_index, 2),
            "risk_change": round(risk_change, 2),
            "wet_tavg_c": round(wet_tavg, 2) if wet_tavg is not None else None,
            "precip_hours": precip_hours,
            "precip_total_mm": round(precip_total_mm, 2),
            "dewpoint_wet_hours": dewpoint_wet_hours,
            "weather_text_wet_hours": weather_text_wet_hours,
            "wetness_methods": dict(wetness_methods),
            "valid_hour_count": len(rows)
        })

    latest = timeline[-1] if timeline else None

    result = {
        "model": "blight",
        "model_version": MODEL_VERSION,
        "common_name": "Potato late blight",
        "station_id": station_id,
        "method": "Smith Period plus RH/precipitation/dewpoint wetness proxy with risk decay",
        "status": latest.get("risk_level") if latest else "unavailable",
        "risk": latest.get("risk_level") if latest else "unavailable",
        "current_risk_index": latest.get("risk_index") if latest else None,
        "advisory": latest.get("advisory") if latest else "No valid weather data available for blight model.",
        "data_quality": {
            "status": "warning" if skipped else "ok",
            "skipped_weather_rows": skipped,
            "notes": [
                "This is an interim potato late blight model pending local validation.",
                "Wetness is estimated from RH, precipitation, dewpoint spread, and weather text where available.",
                "Risk index may decline after dry/unfavourable days; it is not a fungicide recommendation by itself.",
                "Use field scouting, crop susceptibility, local disease presence, and label guidance before management action."
            ]
        },
        "thresholds": {
            "rh_wet_threshold_percent": RH_WET_THRESHOLD,
            "dewpoint_spread_wet_c": DEWPOINT_SPREAD_WET_C,
            "smith_min_temp_c": SMITH_MIN_TEMP_C,
            "smith_rh_hours": SMITH_RH_HOURS,
            "min_hours_for_day": MIN_HOURS_FOR_DAY
        },
        "timeline": timeline
    }

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return result
```


==========================================================================================
## FILE: forecast_engine.py
==========================================================================================

```python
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
```


==========================================================================================
## FILE: forecast_projection.py
==========================================================================================

```python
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
```


==========================================================================================
## FILE: eccc_citypage_forecast.py
==========================================================================================

```python
import csv
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from html.parser import HTMLParser
from urllib.parse import urljoin


PROVINCE_DEFAULT = "NL"
FORECAST_LOCATIONS_FILE = "forecast_locations.json"
FORECAST_DIR = os.path.join("data", "forecast")
DATAMART_BASE = "https://dd.weather.gc.ca/today/citypage_weather/"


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

    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8", errors="replace")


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
```


==========================================================================================
## FILE: discover_forecast_locations.py
==========================================================================================

```python
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin


PROVINCE = "NL"
BASE_URL = f"https://dd.weather.gc.ca/today/citypage_weather/{PROVINCE}/"
OUTPUT_DIR = os.path.join("data", "forecast")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, f"forecast_site_candidates_{PROVINCE}.json")
FORECAST_LOCATIONS_FILE = "forecast_locations.json"


BAD_NAME_VALUES = {
    "xmlCreation",
    "forecastIssue",
    "currentConditions",
    "forecastGroup",
    "regionalNormals",
    "riseSet",
    "yesterdayConditions",
    "warnings",
    "dateTime",
    "textSummary",
    "en",
    "fr",
    "NL",
    "Canada",
    "Newfoundland and Labrador"
}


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
        headers={"User-Agent": "Ag-DSS-Forecast-Discovery/1.0"}
    )

    with urllib.request.urlopen(request, timeout=45) as response:
        return response.read().decode("utf-8", errors="replace")


def list_links(url):
    html = fetch_text(url)
    parser = LinkParser()
    parser.feed(html)
    return parser.links


def strip_namespace(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]

    return tag


def site_code_from_filename(filename):
    match = re.search(r"_MSC_CitypageWeather_(s\d+)_en\.xml$", filename)

    if match:
        return match.group(1)

    return None


def looks_like_place_name(value):
    if value is None:
        return False

    value = str(value).strip()

    if not value:
        return False

    if value in BAD_NAME_VALUES:
        return False

    if len(value) < 2 or len(value) > 80:
        return False

    if value.startswith("http"):
        return False

    if re.fullmatch(r"\d+", value):
        return False

    if re.search(r"^\d{4}-\d{2}-\d{2}", value):
        return False

    return True


def possible_names_from_xml_text(xml_text):
    names = []

    patterns = [
        r"<siteData[^>]*\bname=\"([^\"]+)\"",
        r"<siteData[^>]*\bnameEn=\"([^\"]+)\"",
        r"<location[^>]*\bname=\"([^\"]+)\"",
        r"<location[^>]*\bnameEn=\"([^\"]+)\"",
        r"<station[^>]*\bname=\"([^\"]+)\"",
        r"<region[^>]*\bname=\"([^\"]+)\""
    ]

    for pattern in patterns:
        for match in re.findall(pattern, xml_text, flags=re.IGNORECASE):
            if looks_like_place_name(match) and match not in names:
                names.append(match.strip())

    return names


def possible_names_from_xml_tree(root):
    names = []

    for elem in root.iter():
        tag = strip_namespace(elem.tag).lower()

        if tag in ["sitedata", "location", "station", "region", "name", "sitename", "locationname", "city"]:
            for attr_name, attr_value in elem.attrib.items():
                if attr_name.lower() in ["name", "nameen", "sitename", "locationname", "city"]:
                    if looks_like_place_name(attr_value) and attr_value not in names:
                        names.append(attr_value.strip())

            if elem.text and looks_like_place_name(elem.text):
                text = elem.text.strip()

                if text not in names:
                    names.append(text)

    return names


def parse_citypage_xml(xml_text, url, site_code):
    names = possible_names_from_xml_text(xml_text)

    try:
        root = ET.fromstring(xml_text)
        tree_names = possible_names_from_xml_tree(root)

        for name in tree_names:
            if name not in names:
                names.append(name)

    except Exception:
        pass

    name = names[0] if names else ""

    return {
        "site_code": site_code,
        "name": name,
        "possible_names": names[:10],
        "url": url
    }


def normalize_text(value):
    return re.sub(r"[^a-z0-9]+", " ", str(value).lower()).strip()


def score_match(target, candidate):
    target_norm = normalize_text(target)
    candidate_norm = normalize_text(candidate)

    if not target_norm or not candidate_norm:
        return 0

    if target_norm == candidate_norm:
        return 100

    if target_norm in candidate_norm or candidate_norm in target_norm:
        return 80

    target_words = set(target_norm.split())
    candidate_words = set(candidate_norm.split())

    if not target_words or not candidate_words:
        return 0

    overlap = target_words.intersection(candidate_words)

    return int(100 * len(overlap) / max(len(target_words), len(candidate_words)))


def load_forecast_locations():
    if not os.path.exists(FORECAST_LOCATIONS_FILE):
        return {}

    with open(FORECAST_LOCATIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def discover_candidates():
    print("Reading ECCC citypage forecast directory:")
    print(BASE_URL)
    print("")

    hour_links = list_links(BASE_URL)

    hour_dirs = []

    for link in hour_links:
        clean = link.strip("/")

        if re.fullmatch(r"\d{2}", clean):
            hour_dirs.append(clean)

    hour_dirs = sorted(set(hour_dirs))

    print("Hour folders found:", ", ".join(hour_dirs) if hour_dirs else "none")
    print("")

    candidates_by_code = {}

    for hour in hour_dirs:
        hour_url = urljoin(BASE_URL, hour + "/")

        print(f"Scanning {hour_url}")

        try:
            file_links = list_links(hour_url)
        except Exception as exc:
            print(f"  Could not read hour folder {hour}: {exc}")
            continue

        xml_files = []

        for link in file_links:
            if link.endswith("_en.xml") and "_MSC_CitypageWeather_" in link:
                xml_files.append(link)

        print(f"  English XML files found: {len(xml_files)}")

        for xml_file in xml_files:
            site_code = site_code_from_filename(xml_file)

            if not site_code:
                continue

            if site_code in candidates_by_code:
                continue

            xml_url = urljoin(hour_url, xml_file)

            try:
                xml_text = fetch_text(xml_url)

                candidate = parse_citypage_xml(
                    xml_text=xml_text,
                    url=xml_url,
                    site_code=site_code
                )

                candidates_by_code[site_code] = candidate

                display_name = candidate.get("name") or "name not detected"

                print(f"  {site_code}: {display_name}")

            except Exception as exc:
                print(f"  Could not parse {xml_file}: {exc}")

    candidates = list(candidates_by_code.values())
    candidates.sort(key=lambda item: item.get("name", ""))

    return candidates


def build_match_report(candidates, forecast_locations):
    report = {}

    for station_id, info in forecast_locations.items():
        target = info.get("forecast_location_name", "")

        matches = []

        for candidate in candidates:
            score = score_match(target, candidate.get("name", ""))

            if score > 0:
                matches.append({
                    "score": score,
                    "site_code": candidate.get("site_code"),
                    "name": candidate.get("name"),
                    "possible_names": candidate.get("possible_names", []),
                    "url": candidate.get("url")
                })

        matches.sort(key=lambda item: item["score"], reverse=True)

        report[station_id] = {
            "target": target,
            "matches": matches[:10]
        }

    return report


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    forecast_locations = load_forecast_locations()

    candidates = discover_candidates()
    match_report = build_match_report(candidates, forecast_locations)

    payload = {
        "province": PROVINCE,
        "base_url": BASE_URL,
        "candidate_count": len(candidates),
        "candidates": candidates,
        "match_report": match_report
    }

    save_json(OUTPUT_FILE, payload)

    print("")
    print("Forecast location discovery complete.")
    print(f"Candidates found: {len(candidates)}")
    print(f"Wrote: {OUTPUT_FILE}")

    if not forecast_locations:
        print("")
        print("No forecast_locations.json entries found to match.")
        return

    print("")
    print("Best matches from forecast_locations.json:")
    print("------------------------------------------")

    for station_id, item in match_report.items():
        print("")
        print(f"{station_id}: target={item.get('target')}")

        matches = item.get("matches", [])

        if not matches:
            print("  No matches found.")
            continue

        for match in matches[:5]:
            print(
                f"  score={match['score']:>3} | "
                f"{match['site_code']} | "
                f"{match['name']}"
            )


if __name__ == "__main__":
    main()
```


==========================================================================================
## FILE: network_gapfill.py
==========================================================================================

```python
import json
import math
import os
from datetime import datetime, timedelta


DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
REPORT_DIR = os.path.join(DATA_DIR, "gapfill_reports")

MAX_DISTANCE_KM = 250
MAX_DONORS = 3
BIAS_LOOKBACK_HOURS = 168
IDW_POWER = 2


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
        if value is None or value == "":
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def parse_datetime_from_record(record):
    value = record.get("datetime")

    if value:
        value = str(value).strip()

        for fmt in [
            "%Y-%m-%dT%H:%M",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d %H:%M",
            "%Y-%m-%d %H:%M:%S"
        ]:
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                pass

        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
        except ValueError:
            pass

    date = record.get("date")
    hour = record.get("hour")

    if date is not None and hour is not None:
        try:
            return datetime.strptime(f"{date} {int(hour):02d}:00", "%Y-%m-%d %H:%M")
        except (TypeError, ValueError):
            return None

    return None


def hour_key(dt):
    return dt.strftime("%Y-%m-%dT%H")


def haversine_km(lat1, lon1, lat2, lon2):
    radius = 6371.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)

    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(d_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius * c


def station_lookup(stations_file="stations.json"):
    stations = load_json(stations_file) or []

    lookup = {}

    for station in stations:
        station_id = station.get("id")

        if not station_id:
            continue

        lat = station.get("lat")
        lon = station.get("lon")

        if lat is None or lon is None:
            continue

        lookup[station_id] = {
            "id": station_id,
            "name": station.get("name", station_id),
            "lat": float(lat),
            "lon": float(lon),
            "update_enabled": station.get("update_enabled", False),
            "models_supported": station.get("models_supported", [])
        }

    return lookup


def weather_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "weather.json")


def weather_hour_map(weather_payload):
    records = weather_payload.get("hourly", [])

    by_hour = {}

    for record in records:
        dt = parse_datetime_from_record(record)

        if dt is None:
            continue

        key = hour_key(dt)

        by_hour[key] = {
            "datetime": dt,
            "record": record
        }

    return by_hour


def valid_temp(record):
    return as_float(record.get("temp_c"))


def recent_bias(target_map, donor_map, target_dt):
    differences = []

    for offset in range(1, BIAS_LOOKBACK_HOURS + 1):
        dt = target_dt - timedelta(hours=offset)
        key = hour_key(dt)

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


def donor_candidates(target_station_id, target_dt, target_info, target_map, all_station_info):
    candidates = []

    for donor_id, donor_info in all_station_info.items():
        if donor_id == target_station_id:
            continue

        donor_weather = load_json(weather_path(donor_id))

        if not donor_weather:
            continue

        donor_map = weather_hour_map(donor_weather)
        donor_item = donor_map.get(hour_key(target_dt))

        if not donor_item:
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

        if distance > MAX_DISTANCE_KM:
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
            "distance_km": distance,
            "raw_temp_c": donor_temp,
            "bias_c": bias,
            "adjusted_temp_c": adjusted_temp,
            "source_datetime": donor_item["record"].get("datetime")
        })

    candidates.sort(key=lambda item: item["distance_km"])

    return candidates[:MAX_DONORS]


def idw_temperature(candidates):
    weighted_sum = 0.0
    weight_sum = 0.0

    for donor in candidates:
        distance = max(donor["distance_km"], 1.0)
        weight = 1 / (distance ** IDW_POWER)

        weighted_sum += donor["adjusted_temp_c"] * weight
        weight_sum += weight

    if weight_sum == 0:
        return None

    return weighted_sum / weight_sum


def fill_station_weather(station_id, stations_file="stations.json"):
    stations = station_lookup(stations_file)

    if station_id not in stations:
        return None

    target_info = stations[station_id]
    payload = load_json(weather_path(station_id))

    if not payload:
        return None

    records = payload.get("hourly", [])
    target_map = weather_hour_map(payload)

    filled_count = 0
    remaining_missing = 0
    filled_examples = []

    for record in records:
        current_temp = valid_temp(record)

        if current_temp is not None:
            continue

        dt = parse_datetime_from_record(record)

        if dt is None:
            remaining_missing += 1
            continue

        candidates = donor_candidates(
            target_station_id=station_id,
            target_dt=dt,
            target_info=target_info,
            target_map=target_map,
            all_station_info=stations
        )

        if not candidates:
            remaining_missing += 1
            continue

        filled_temp = idw_temperature(candidates)

        if filled_temp is None:
            remaining_missing += 1
            continue

        record["temp_c"] = round(filled_temp, 2)
        record["filled"] = True

        flags = record.get("quality_flags", [])

        if not isinstance(flags, list):
            flags = []

        flags.append("temp_backfilled_from_nearby_stations")

        record["quality_flags"] = flags

        record["gapfill"] = {
            "variable": "temp_c",
            "method": "bias_corrected_idw",
            "max_distance_km": MAX_DISTANCE_KM,
            "max_donors": MAX_DONORS,
            "bias_lookback_hours": BIAS_LOOKBACK_HOURS,
            "idw_power": IDW_POWER,
            "donors": candidates
        }

        filled_count += 1

        if len(filled_examples) < 10:
            filled_examples.append({
                "datetime": record.get("datetime"),
                "filled_temp_c": record.get("temp_c"),
                "donors": [
                    {
                        "donor_id": donor["donor_id"],
                        "distance_km": round(donor["distance_km"], 1),
                        "raw_temp_c": donor["raw_temp_c"],
                        "bias_c": round(donor["bias_c"], 2),
                        "adjusted_temp_c": round(donor["adjusted_temp_c"], 2)
                    }
                    for donor in candidates
                ]
            })

    payload["hourly"] = records

    data_quality = payload.get("data_quality", {})

    if not isinstance(data_quality, dict):
        data_quality = {}

    data_quality["temp_backfilled_hours"] = filled_count
    data_quality["remaining_missing_temp_after_backfill"] = remaining_missing
    data_quality["temp_backfill_method"] = "bias_corrected_idw_nearby_stations"

    notes = data_quality.get("notes", [])

    if not isinstance(notes, list):
        notes = []

    if filled_count > 0:
        notes.append(
            f"{filled_count} missing temperature hours backfilled using nearby validated stations. "
            "Backfilled temperatures are flagged at the hourly record level."
        )

    data_quality["notes"] = notes
    payload["data_quality"] = data_quality

    save_json(weather_path(station_id), payload)

    report = {
        "station_id": station_id,
        "filled_temp_hours": filled_count,
        "remaining_missing_temp_after_backfill": remaining_missing,
        "method": "bias_corrected_idw",
        "max_distance_km": MAX_DISTANCE_KM,
        "max_donors": MAX_DONORS,
        "bias_lookback_hours": BIAS_LOOKBACK_HOURS,
        "examples": filled_examples
    }

    os.makedirs(REPORT_DIR, exist_ok=True)
    save_json(os.path.join(REPORT_DIR, f"{station_id}_gapfill_report.json"), report)

    return payload


def fill_all_enabled_stations(stations_file="stations.json"):
    stations = station_lookup(stations_file)
    results = {}

    for station_id, info in stations.items():
        if not info.get("update_enabled"):
            continue

        if "delia" not in info.get("models_supported", []):
            continue

        print(f"Backfilling Delia temperature gaps for {station_id}")

        filled = fill_station_weather(station_id, stations_file=stations_file)

        if not filled:
            results[station_id] = {
                "status": "not_filled"
            }
            continue

        dq = filled.get("data_quality", {})

        results[station_id] = {
            "status": "ok",
            "temp_backfilled_hours": dq.get("temp_backfilled_hours", 0),
            "remaining_missing_temp_after_backfill": dq.get("remaining_missing_temp_after_backfill")
        }

    return results


if __name__ == "__main__":
    result = fill_all_enabled_stations()
    print(json.dumps(result, indent=2))
```


==========================================================================================
## FILE: observation_engine.py
==========================================================================================

**MISSING FILE:** `observation_engine.py`
