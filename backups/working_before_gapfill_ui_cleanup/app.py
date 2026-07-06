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
