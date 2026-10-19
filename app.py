import os

from flask import Flask, jsonify, request, send_from_directory

from config.paths import (
    BASE_DIR,
    DATA_DIR_STR,
    FIELD_OBSERVATIONS_FILE,
    MODEL_DIR_STR,
    PRODUCTION_SITES_FILE,
    STATIONS_FILE,
    WEATHER_DIR_STR,
)
from model_registry import MODEL_REGISTRY
from network_gapfill import resolve_weather_station_for_site
from station_registry import STATION_REGISTRY
from model_execution_registry import MODEL_EXECUTION_REGISTRY
from weather_provider_registry import WEATHER_PROVIDER_REGISTRY
from utils.json_utils import load_json, normalize_list
from utils.path_utils import resolve_path
from utils.station_utils import normalize_station_id

app = Flask(__name__)


@app.after_request
def no_store_response(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


BASE_DIR = BASE_DIR
DATA_DIR = DATA_DIR_STR
MODEL_DIR = MODEL_DIR_STR
WEATHER_DIR = WEATHER_DIR_STR


def load_stations():
    return STATION_REGISTRY.list_station_dicts()


def load_production_sites():
    return normalize_list(load_json(PRODUCTION_SITES_FILE, default=[]))


def get_station(station_id):
    station = STATION_REGISTRY.get(station_id)
    return station.to_dict() if station else None


def get_site(site_id):
    for site in load_production_sites():
        if site.get("id") == site_id:
            return site
    return None


def model_id_from_request(default="delia"):
    model_id = normalize_station_id(request.args.get("model", default))
    allowed = MODEL_REGISTRY.allowed_models()
    if model_id not in allowed:
        return default
    return model_id


def resolve_site_or_station(target_id, model_id="delia"):
    site = get_site(target_id)
    if site:
        selection = resolve_weather_station_for_site(
            site=site,
            model_id=model_id,
            stations_file="stations.json"
        )

        return {
            "id": site.get("id"),
            "name": site.get("name", site.get("id")),
            "type": "production_site",
            "weather_station_id": selection.get("selected_station_id"),
            "weather_station_name": selection.get("selected_station_name"),
            "weather_station_distance_km": selection.get("distance_km"),
            "weather_station_selection": selection,
            "forecast_station_id": selection.get("selected_station_id"),
            "models_supported": site.get("models_supported", list(MODEL_REGISTRY.list_models().keys())),
            "raw": site
        }

    station = get_station(target_id)
    if station:
        return {
            "id": station.get("id"),
            "name": station.get("name", station.get("id")),
            "type": "weather_station",
            "weather_station_id": station.get("id"),
            "weather_station_name": station.get("name", station.get("id")),
            "weather_station_distance_km": 0,
            "weather_station_selection": {
                "status": "ok",
                "method": "direct_weather_station",
                "selected_station_id": station.get("id"),
                "selected_station_name": station.get("name", station.get("id")),
                "distance_km": 0
            },
            "forecast_station_id": station.get("id"),
            "models_supported": station.get("models_supported", list(MODEL_REGISTRY.list_models().keys())),
            "raw": station
        }

    return None


def all_selectable_sites():
    output = []

    for site in load_production_sites():
        if site.get("enabled") is False:
            continue

        output.append({
            "id": site.get("id"),
            "name": site.get("name", site.get("id")),
            "type": "production_site",
            "label": f"{site.get('name', site.get('id'))} — production site",
            "weather_station_id": "auto",
            "forecast_station_id": "auto",
            "models_supported": site.get("models_supported", list(MODEL_REGISTRY.list_models().keys())),
            "notes": site.get("notes", "")
        })

    for station in load_stations():
        if station.get("enabled") is False:
            continue

        station_id = station.get("id")
        output.append({
            "id": station_id,
            "name": station.get("name", station_id),
            "type": "weather_station",
            "label": f"{station.get('name', station_id)} — weather station",
            "weather_station_id": station_id,
            "forecast_station_id": station_id,
            "models_supported": station.get("models_supported", list(MODEL_REGISTRY.list_models().keys())),
            "notes": station.get("notes", "")
        })

    output = [item for item in output if item.get("id")]
    output.sort(key=lambda item: (0 if item["type"] == "production_site" else 1, item["name"]))

    return output


def model_path(target_id, model_id):
    model_def = MODEL_REGISTRY.get(model_id)
    if not model_def or not model_def.enabled:
        return None
    return os.path.join(MODEL_DIR, target_id, model_def.output_file)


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


def summarize_target_status(target):
    station_id = target.get("weather_station_id")
    status_path = station_status_path(station_id) if station_id else ""
    weather_path = station_weather_path(station_id) if station_id else ""

    status_data = load_json(status_path, default=None) if status_path else None
    weather_data = load_json(weather_path, default=None) if weather_path else None

    data_range_start, data_range_end = weather_range(weather_data)

    weather_status = "missing"
    latest_valid_temperature_datetime = None
    record_count = 0
    missing_temp_rows = None
    missing_rh_rows = None
    long_essential_data_gaps = []
    notes = []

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
    for model_id, definition in MODEL_REGISTRY.list_models().items():
        if not definition.enabled:
            continue
        path = os.path.join(MODEL_DIR, target["id"], definition.output_file)
        model_files[model_id] = {
            "path": path,
            "exists": os.path.exists(path)
        }

    supported_models = target.get("models_supported", [])
    supported_model_status = {
        model_id: model_files.get(model_id, {})
        for model_id in supported_models
        if model_id in MODEL_REGISTRY.list_models()
    }

    all_supported_outputs_exist = bool(supported_model_status) and all(
        info.get("exists") for info in supported_model_status.values()
    )

    if weather_status in ("missing", "unavailable"):
        overall_status = "missing_weather"
    elif not all_supported_outputs_exist:
        overall_status = "missing_model_output"
    elif weather_status == "warning":
        overall_status = "warning"
    elif weather_status == "ok" and all_supported_outputs_exist:
        overall_status = "ok"
    else:
        overall_status = "not_active"

    return {
        "id": target["id"],
        "name": target["name"],
        "type": target["type"],
        "weather_station_id": target.get("weather_station_id"),
        "weather_station_name": target.get("weather_station_name"),
        "weather_station_distance_km": target.get("weather_station_distance_km"),
        "weather_station_selection": target.get("weather_station_selection"),
        "forecast_station_id": target.get("forecast_station_id"),
        "models_supported": supported_models,
        "overall_status": overall_status,
        "weather": {
            "status": weather_status,
            "weather_file": weather_path,
            "status_file": status_path,
            "weather_file_exists": os.path.exists(weather_path) if weather_path else False,
            "status_file_exists": os.path.exists(status_path) if status_path else False,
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
        "example_command": (
            f"python backend.py --site {target['id']}"
            if target["type"] == "production_site"
            else f"python backend.py --station {target['id']}"
        )
    }


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/model")
def model_page():
    return send_from_directory(BASE_DIR, "model.html")


@app.route("/status")
def status_page():
    return send_from_directory(BASE_DIR, "status.html")


@app.route("/production_sites.json")
def production_sites_json():
    return jsonify(load_production_sites())


@app.route("/stations.json")
def stations_json():
    return jsonify(load_stations())


@app.route("/field_observations.json")
def field_observations_json():
    return jsonify(load_json(FIELD_OBSERVATIONS_FILE, default={"observations": []}))


@app.route("/model_metadata.json")
def model_metadata_json():
    return jsonify(load_json(MODEL_METADATA_FILE, default={}))


@app.route("/api/sites")
def api_sites():
    models = []
    for model_id, definition in MODEL_REGISTRY.list_models().items():
        if definition.enabled:
            models.append({
                "id": model_id,
                "name": definition.name
            })

    return jsonify({
        "sites": all_selectable_sites(),
        "models": models
    })


@app.route("/api/stations")
def api_stations():
    enabled_only = request.args.get("enabled", "false").lower() == "true"
    stations = load_stations()

    if enabled_only:
        stations = [s for s in stations if s.get("enabled", False)]

    return jsonify({
        "stations": stations
    })


@app.route("/api/status")
def api_status():
    model_id = model_id_from_request(default="delia")
    target_id = request.args.get("site") or request.args.get("station") or ""
    target_id = target_id.lower()

    if target_id:
        target = resolve_site_or_station(target_id, model_id=model_id)

        if not target:
            return jsonify({
                "error": "Unknown station/site",
                "requested": target_id
            }), 404

        return jsonify(summarize_target_status(target))

    targets = all_selectable_sites()
    summaries = []

    for item in targets:
        target = resolve_site_or_station(item["id"], model_id=model_id)
        if target:
            summaries.append(summarize_target_status(target))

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
        counts[status if status in counts else "other"] += 1

    return jsonify({
        "summary": counts,
        "sites": summaries
    })


@app.route("/api/model")
def api_model():
    model_id = request.args.get("model", "delia").lower()
    target_id = request.args.get("site") or request.args.get("station") or "springdale"
    target_id = target_id.lower()

    allowed_models = MODEL_REGISTRY.allowed_models()
    if model_id not in allowed_models:
        return jsonify({
            "error": "Unknown or unavailable model",
            "requested_model": model_id,
            "allowed_models": sorted(allowed_models.keys())
        }), 400

    target = resolve_site_or_station(target_id, model_id=model_id)

    if not target:
        return jsonify({
            "error": "Unknown station/site",
            "requested": target_id
        }), 400

    if model_id not in target.get("models_supported", []):
        return jsonify({
            "error": "Model is not configured for this station/site",
            "requested_model": model_id,
            "site_or_station": target_id,
            "models_supported": target.get("models_supported", [])
        }), 400

    path = model_path(target["id"], model_id)
    data = load_json(path, default=None)

    if data is None:
        example = (
            f"python backend.py --site {target_id}"
            if target["type"] == "production_site"
            else f"python backend.py --station {target_id}"
        )

        return jsonify({
            "error": "Model output not found. Run backend.py for this station/site.",
            "model": model_id,
            "site_or_station": target_id,
            "expected_path": path,
            "example_command": example
        }), 404

    data["_request"] = {
        "site_or_station": target_id,
        "model": model_id,
        "loaded_path": path,
        "resolved_target": target
    }

    return jsonify(data)


@app.route("/api/weather")
def api_weather():
    model_id = model_id_from_request(default="delia")
    target_id = request.args.get("site") or request.args.get("station") or "springdale"

    target = resolve_site_or_station(target_id.lower(), model_id=model_id)

    if not target:
        return jsonify({
            "error": "Unknown station/site",
            "requested": target_id
        }), 400

    station_id = target.get("weather_station_id")
    path = station_weather_path(station_id) if station_id else ""
    data = load_json(path, default=None) if path else None

    if data is None:
        return jsonify({
            "error": "weather.json not found for station/site. Run weather_engine.py or backend.py first.",
            "site_or_station": target_id,
            "weather_station_id": station_id,
            "expected_path": path
        }), 404

    return jsonify(data)


@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })


@app.route("/admin")
def admin_index():
    return send_from_directory(BASE_DIR, "admin_index.html")


@app.route("/admin/models")
def admin_models_page():
    return send_from_directory(BASE_DIR, "admin_models.html")


@app.route("/admin/providers")
def admin_providers_page():
    return send_from_directory(BASE_DIR, "admin_providers.html")


@app.route("/admin/stations")
def admin_stations_page():
    return send_from_directory(BASE_DIR, "admin_stations.html")


@app.route("/admin/executors")
def admin_executors_page():
    return send_from_directory(BASE_DIR, "admin_executors.html")


@app.route("/admin/api/summary")
def admin_api_summary():
    models = MODEL_REGISTRY.list_models()
    executors = MODEL_EXECUTION_REGISTRY.list_executors()
    providers = WEATHER_PROVIDER_REGISTRY.list_providers()
    stations = STATION_REGISTRY.list_station_dicts()

    return jsonify({
        "counts": {
            "models": len(models),
            "executors": len(executors),
            "providers": len(providers),
            "stations": len(stations),
        },
        "models": list(models.keys()),
        "executors": list(executors.keys()),
        "providers": list(providers.keys()),
        "stations": [s.get("id") for s in stations]
    })


@app.route("/admin/api/models")
def admin_api_models():
    """Read-only, registry-backed models listing with simple JSON schema."""
    models = MODEL_REGISTRY.list_models()
    schema = {
        "id": "string",
        "name": "string",
        "output_file": "string",
        "enabled": "boolean",
        "description": "string",
    }

    return jsonify({
        "schema": schema,
        "models": [m.to_dict() for m in models.values()]
    })


@app.route("/admin/api/executors")
def admin_api_executors():
    """Read-only, registry-backed executors listing with simple JSON schema."""
    executors = MODEL_EXECUTION_REGISTRY.list_executors()
    schema = {
        "model_id": "string",
        "output_file": "string",
        "enabled": "boolean",
        "description": "string",
    }

    return jsonify({
        "schema": schema,
        "executors": [e.to_dict() for e in executors.values()]
    })


@app.route("/admin/api/providers")
def admin_api_providers():
    """Read-only, registry-backed weather providers listing with simple JSON schema."""
    providers = WEATHER_PROVIDER_REGISTRY.list_providers()
    # providers is a dict of id -> WeatherProviderDefinition
    schema = {
        "id": "string",
        "name": "string",
        "type": "string",
        "enabled": "boolean",
        "description": "string",
        "base_url": "string",
        "fallback_order": "array",
        "metadata": "object",
    }

    return jsonify({
        "schema": schema,
        "providers": [p.to_dict() for p in providers.values()]
    })


@app.route("/admin/api/stations")
def admin_api_stations():
    """Read-only, registry-backed stations listing with simple JSON schema."""
    stations = STATION_REGISTRY.list_station_dicts()
    schema = {
        "id": "string",
        "name": "string",
        "province": "string",
        "lat": "number|null",
        "lon": "number|null",
        "provider_id": "string",
        "enabled": "boolean",
        "update_enabled": "boolean",
        "models_supported": "array",
    }

    return jsonify({
        "schema": schema,
        "stations": stations
    })


if __name__ == "__main__":
    app.run(debug=True)