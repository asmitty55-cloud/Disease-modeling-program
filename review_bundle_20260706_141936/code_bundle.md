# code_bundle.md

Generated: 2026-07-06T14:19:36

This bundle was created for code review / continuation in chat.

Project root:

```text
C:\Users\AndrewNsmith\Documents\Disease modeling program
```



==========================================================================================
## FILE: app.py
==========================================================================================

```python
from flask import Flask, jsonify, request, send_from_directory
import json
import os

from network_gapfill import resolve_weather_station_for_site

app = Flask(__name__)

BASE_DIR = os.path.abspath(".")
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(DATA_DIR, "models")
WEATHER_DIR = os.path.join(DATA_DIR, "weather")

STATIONS_FILE = os.path.join(BASE_DIR, "stations.json")
PRODUCTION_SITES_FILE = os.path.join(BASE_DIR, "production_sites.json")
MODEL_METADATA_FILE = os.path.join(BASE_DIR, "model_metadata.json")
FIELD_OBSERVATIONS_FILE = os.path.join(BASE_DIR, "field_observations.json")

ALLOWED_MODELS = {
    "delia": "delia.json",
    "blight": "blight.json"
}

MODEL_LABELS = {
    "delia": "Cabbage root maggot / Delia radicum",
    "blight": "Potato late blight"
}


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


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


def load_stations():
    return normalize_list(load_json(STATIONS_FILE, default=[]))


def load_production_sites():
    return normalize_list(load_json(PRODUCTION_SITES_FILE, default=[]))


def get_station(station_id):
    for station in load_stations():
        if station.get("id") == station_id:
            return station
    return None


def get_site(site_id):
    for site in load_production_sites():
        if site.get("id") == site_id:
            return site
    return None


def model_id_from_request(default="delia"):
    model_id = request.args.get("model", default).lower()
    if model_id not in ALLOWED_MODELS:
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
            "models_supported": site.get("models_supported", ["delia", "blight"]),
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
            "models_supported": station.get("models_supported", ["delia", "blight"]),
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
            "models_supported": site.get("models_supported", ["delia", "blight"]),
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
            "models_supported": station.get("models_supported", ["delia", "blight"]),
            "notes": station.get("notes", "")
        })

    output = [item for item in output if item.get("id")]
    output.sort(key=lambda item: (0 if item["type"] == "production_site" else 1, item["name"]))

    return output


def model_path(target_id, model_id):
    file_name = ALLOWED_MODELS.get(model_id)
    if not file_name:
        return None
    return os.path.join(MODEL_DIR, target_id, file_name)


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
    for model_id, file_name in ALLOWED_MODELS.items():
        path = os.path.join(MODEL_DIR, target["id"], file_name)
        model_files[model_id] = {
            "path": path,
            "exists": os.path.exists(path)
        }

    supported_models = target.get("models_supported", [])
    supported_model_status = {
        model_id: model_files.get(model_id, {})
        for model_id in supported_models
        if model_id in ALLOWED_MODELS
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
    return jsonify({
        "sites": all_selectable_sites(),
        "models": [
            {
                "id": "delia",
                "name": MODEL_LABELS["delia"]
            },
            {
                "id": "blight",
                "name": MODEL_LABELS["blight"]
            }
        ]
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

    if model_id not in ALLOWED_MODELS:
        return jsonify({
            "error": "Unknown or unavailable model",
            "requested_model": model_id,
            "allowed_models": sorted(ALLOWED_MODELS.keys())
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

from delia_model import run_delia_model
from weather_engine import run_weather_engine, load_stations
from blight_model import build_blight_model
from forecast_engine import load_station_forecast
from forecast_projection import apply_forecasts_to_station_outputs
from seasonal_weather import load_seasonal_weather_for_station
from network_gapfill import (
    build_gapfilled_temperature_weather_payload,
    date_gapfill_counts,
    resolve_weather_station_for_site
)
from observation_engine import apply_field_observations

DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
MODEL_DIR = os.path.join(DATA_DIR, "models")
PRODUCTION_SITES_FILE = "production_sites.json"

os.makedirs(WEATHER_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)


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


def load_weather_stations():
    return normalize_list(load_stations())


def load_production_sites():
    return normalize_list(load_json(PRODUCTION_SITES_FILE, default=[]))


def station_by_id(station_id):
    for station in load_weather_stations():
        if station.get("id") == station_id:
            return station
    return None


def production_site_by_id(site_id):
    for site in load_production_sites():
        if site.get("id") == site_id:
            return site
    return None


def station_weather_path(station_id):
    return os.path.join(WEATHER_DIR, station_id, "weather.json")


def model_dir(output_id):
    return os.path.join(MODEL_DIR, output_id)


def model_path(output_id, file_name):
    return os.path.join(model_dir(output_id), file_name)


def unavailable_model_output(output_id, model_id, common_name, reason):
    return {
        "model": model_id,
        "common_name": common_name,
        "site_or_station_id": output_id,
        "status": "unavailable",
        "risk": "unavailable",
        "advisory": "Model output is unavailable because usable weather data could not be loaded.",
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


def write_unavailable_output(path, output_id, model_id, common_name, reason):
    payload = unavailable_model_output(
        output_id=output_id,
        model_id=model_id,
        common_name=common_name,
        reason=reason
    )
    save_json(path, payload)
    return payload


def enabled_weather_station_ids():
    ids = []

    for station in load_weather_stations():
        if station.get("update_enabled") is True:
            station_id = station.get("id")
            if station_id:
                ids.append(station_id)

    return ids


def enabled_production_site_ids():
    ids = []

    for site in load_production_sites():
        if site.get("enabled") is True:
            site_id = site.get("id")
            if site_id:
                ids.append(site_id)

    return ids


def resolve_target(target_id):
    site = production_site_by_id(target_id)

    if site:
        return {
            "output_id": site.get("id"),
            "display_name": site.get("name", site.get("id")),
            "type": "production_site",
            "site": site,
            "station": None,
            "models_supported": site.get("models_supported", ["delia", "blight"])
        }

    station = station_by_id(target_id)

    if station:
        return {
            "output_id": station.get("id"),
            "display_name": station.get("name", station.get("id")),
            "type": "weather_station",
            "site": None,
            "station": station,
            "models_supported": station.get("models_supported", ["delia", "blight"])
        }

    raise ValueError(f"Unknown station/site id: {target_id}")


def station_selection_for_target(target, model_id):
    if target["type"] == "production_site":
        return resolve_weather_station_for_site(
            site=target["site"],
            model_id=model_id,
            stations_file="stations.json"
        )

    station = target["station"]

    return {
        "status": "ok",
        "method": "direct_weather_station",
        "model": model_id,
        "selected_station_id": station.get("id"),
        "selected_station_name": station.get("name", station.get("id")),
        "distance_km": 0,
        "candidate_stations": [
            {
                "station_id": station.get("id"),
                "name": station.get("name", station.get("id")),
                "distance_km": 0,
                "eligible": True,
                "reasons": []
            }
        ]
    }


def load_or_update_current_weather(station_id, weather_cache):
    if station_id in weather_cache:
        log(f"  Reusing current weather cache for {station_id}")
        return weather_cache[station_id]

    log(f"  Loading/updating current weather for {station_id}...")
    payload = run_weather_engine(station_id=station_id)
    weather_cache[station_id] = payload
    log(f"  Current weather ready for {station_id}: {len(payload.get('hourly', []))} hourly records")
    return payload


def annotate_gapfill_counts(model_output, weather_records):
    counts = date_gapfill_counts(weather_records)

    timeline = model_output.get("timeline", [])

    if isinstance(timeline, list):
        total_backfilled_days = 0

        for row in timeline:
            date = row.get("date")
            count = counts.get(date, 0)

            row["backfilled_temperature_count"] = count
            row["has_backfilled_temperature"] = count > 0

            if count > 0:
                total_backfilled_days += 1

        model_output.setdefault("data_quality", {})
        model_output["data_quality"]["days_with_backfilled_temperature"] = total_backfilled_days

    return model_output


def annotate_identity(model_output, target, station_selection, model_id):
    model_output["site_or_station_id"] = target["output_id"]
    model_output["site_or_station_name"] = target["display_name"]
    model_output["site_or_station_type"] = target["type"]
    model_output["weather_station_id"] = station_selection.get("selected_station_id")
    model_output["weather_station_name"] = station_selection.get("selected_station_name")
    model_output["weather_station_distance_km"] = station_selection.get("distance_km")
    model_output["weather_station_selection"] = station_selection
    model_output["selected_model"] = model_id

    if target.get("site"):
        model_output["production_site"] = target["site"]

    return model_output


def run_delia_for_target(target, station_selection, output_path, allow_download=True):
    output_id = target["output_id"]
    weather_station_id = station_selection.get("selected_station_id")

    log(f" Running Delia for {output_id}...")

    if station_selection.get("status") != "ok" or not weather_station_id:
        return write_unavailable_output(
            path=output_path,
            output_id=output_id,
            model_id="delia_radicum",
            common_name="Cabbage root maggot",
            reason="No eligible weather station could be resolved for Delia."
        )

    log(f"  Loading seasonal Delia weather for {weather_station_id} from March 1...")
    weather_payload = load_seasonal_weather_for_station(
        station_id=weather_station_id,
        stations_file="stations.json",
        allow_download=allow_download
    )
    log(
        f"  Seasonal Delia weather ready for {weather_station_id}: "
        f"{len(weather_payload.get('hourly', []))} hourly records"
    )

    seasonal_quality = weather_payload.get("data_quality", {}).get("seasonal_weather", {})
    log(
        f"  Seasonal coverage for {weather_station_id}: "
        f"first={seasonal_quality.get('first_record_date')}, "
        f"last={seasonal_quality.get('last_record_date')}, "
        f"march1_complete={seasonal_quality.get('coverage_complete_from_march_1')}"
    )

    log(f"  Applying temperature-only gapfill for Delia using {weather_station_id}...")
    gapfilled_payload = build_gapfilled_temperature_weather_payload(
        target_station_id=weather_station_id,
        weather_payload=weather_payload,
        stations_file="stations.json",
        model_id="delia",
        write_report=True
    )

    weather_records = gapfilled_payload.get("hourly", [])

    result = run_delia_model(
        weather=weather_records,
        crop="cabbage",
        output_path=output_path
    )

    result = annotate_identity(
        model_output=result,
        target=target,
        station_selection=station_selection,
        model_id="delia"
    )

    result = annotate_gapfill_counts(result, weather_records)

    result.setdefault("data_quality", {})
    result["data_quality"]["seasonal_weather"] = seasonal_quality
    result["data_quality"]["temperature_gapfill"] = gapfilled_payload.get("data_quality", {}).get("delia_temperature_gapfill")
    result["data_quality"]["temperature_gapfill_note"] = (
        "Missing temp_c values are backfilled as standard using tiered temperature-only gapfill. "
        "Backfilled or estimated temperature hours are flagged and graphed separately."
    )

    result = apply_field_observations(
        result,
        site_id=output_id,
        model="delia"
    )

    save_json(output_path, result)
    log(f"  Wrote Delia output: {output_path}")

    return result


def run_blight_for_target(target, station_selection, output_path, weather_cache):
    output_id = target["output_id"]
    weather_station_id = station_selection.get("selected_station_id")

    log(f" Running blight for {output_id}...")

    if station_selection.get("status") != "ok" or not weather_station_id:
        return write_unavailable_output(
            path=output_path,
            output_id=output_id,
            model_id="blight",
            common_name="Potato late blight",
            reason="No eligible weather station could be resolved for late blight."
        )

    weather_payload = load_or_update_current_weather(
        station_id=weather_station_id,
        weather_cache=weather_cache
    )

    log(f"  Applying temperature-only gapfill for blight using {weather_station_id}...")
    gapfilled_payload = build_gapfilled_temperature_weather_payload(
        target_station_id=weather_station_id,
        weather_payload=weather_payload,
        stations_file="stations.json",
        model_id="blight",
        write_report=True
    )

    weather_records = gapfilled_payload.get("hourly", [])

    result = build_blight_model(
        station_id=output_id,
        weather=weather_records,
        output_path=output_path
    )

    result = annotate_identity(
        model_output=result,
        target=target,
        station_selection=station_selection,
        model_id="blight"
    )

    result = annotate_gapfill_counts(result, weather_records)

    result.setdefault("data_quality", {})
    result["data_quality"]["temperature_gapfill"] = gapfilled_payload.get("data_quality", {}).get("blight_temperature_gapfill")

    notes = result["data_quality"].get("notes", [])
    if not isinstance(notes, list):
        notes = []

    notes.append("Temperature-only network/temporal gapfill was applied where temp_c was missing.")
    notes.append("RH, dew point, precipitation amount, weather text, and wetness inputs were not backfilled or fabricated.")
    notes.append("If RH or other moisture inputs are missing, late blight risk may remain incomplete for those hours/days.")

    result["data_quality"]["notes"] = notes

    save_json(output_path, result)
    log(f"  Wrote blight output: {output_path}")

    return result


def apply_forecast_and_reannotate(output_id, output_paths, target, station_selection_by_model):
    forecast_station_id = None

    if "delia" in station_selection_by_model:
        forecast_station_id = station_selection_by_model["delia"].get("selected_station_id")

    if not forecast_station_id and "blight" in station_selection_by_model:
        forecast_station_id = station_selection_by_model["blight"].get("selected_station_id")

    log(f" Applying forecast projection for {output_id}; forecast station: {forecast_station_id}")

    forecast_records = load_station_forecast(forecast_station_id) if forecast_station_id else []

    forecast_outputs = apply_forecasts_to_station_outputs(
        station_id=output_id,
        forecast_records=forecast_records,
        output_paths=output_paths
    )

    for model_id, file_name in [("delia", "delia.json"), ("blight", "blight.json")]:
        path = model_path(output_id, file_name)
        data = load_json(path, default=None)

        if not data:
            continue

        station_selection = station_selection_by_model.get(model_id)

        if station_selection:
            data = annotate_identity(
                model_output=data,
                target=target,
                station_selection=station_selection,
                model_id=model_id
            )

        if model_id == "delia":
            data = apply_field_observations(
                data,
                site_id=output_id,
                model="delia"
            )

        save_json(path, data)

    return {
        "forecast_station_id": forecast_station_id,
        "forecast_records": len(forecast_records),
        "forecast_outputs": forecast_outputs
    }


def run_target_models(target_id, weather_cache=None, allow_download=True):
    if weather_cache is None:
        weather_cache = {}

    try:
        target = resolve_target(target_id)
    except ValueError as exc:
        return {
            "status": "error",
            "target_id": target_id,
            "error": str(exc)
        }

    output_id = target["output_id"]

    log("")
    log(f"=== Running target: {output_id} ({target['type']}) ===")

    os.makedirs(model_dir(output_id), exist_ok=True)

    output_paths = {
        "weather": None,
        "delia": model_path(output_id, "delia.json"),
        "blight": model_path(output_id, "blight.json")
    }

    station_selection_by_model = {}
    supported_models = target.get("models_supported", [])

    if "delia" in supported_models:
        selection = station_selection_for_target(target, "delia")
        station_selection_by_model["delia"] = selection

        log(
            f" Delia weather source: "
            f"{selection.get('selected_station_id')} "
            f"({selection.get('distance_km')} km)"
        )

        run_delia_for_target(
            target=target,
            station_selection=selection,
            output_path=output_paths["delia"],
            allow_download=allow_download
        )
    else:
        write_unavailable_output(
            path=output_paths["delia"],
            output_id=output_id,
            model_id="delia_radicum",
            common_name="Cabbage root maggot",
            reason="Delia model is not configured for this station/site."
        )

    if "blight" in supported_models:
        selection = station_selection_for_target(target, "blight")
        station_selection_by_model["blight"] = selection

        log(
            f" Blight weather source: "
            f"{selection.get('selected_station_id')} "
            f"({selection.get('distance_km')} km)"
        )

        run_blight_for_target(
            target=target,
            station_selection=selection,
            output_path=output_paths["blight"],
            weather_cache=weather_cache
        )
    else:
        write_unavailable_output(
            path=output_paths["blight"],
            output_id=output_id,
            model_id="blight",
            common_name="Potato late blight",
            reason="Late blight model is not configured for this station/site."
        )

    forecast_result = apply_forecast_and_reannotate(
        output_id=output_id,
        output_paths=output_paths,
        target=target,
        station_selection_by_model=station_selection_by_model
    )

    log(f"=== Finished target: {output_id} ===")

    return {
        "status": "ok",
        "target_id": output_id,
        "target_name": target["display_name"],
        "target_type": target["type"],
        "station_selection_by_model": station_selection_by_model,
        "forecast": forecast_result,
        "outputs": output_paths
    }


def run_backend(station_id="deerlake", site_id=None, all_stations=False, all_sites=False, allow_download=True):
    weather_cache = {}

    if all_stations:
        results = {}
        ids = enabled_weather_station_ids()

        log(f"Running all enabled weather stations: {', '.join(ids)}")
        log(f"Seasonal Delia downloads enabled: {allow_download}")

        for sid in ids:
            results[sid] = run_target_models(
                target_id=sid,
                weather_cache=weather_cache,
                allow_download=allow_download
            )

        return {
            "status": "ok",
            "mode": "all_enabled_weather_stations",
            "results": results
        }

    if all_sites:
        results = {}
        ids = enabled_production_site_ids()

        log(f"Running all enabled production sites: {', '.join(ids)}")
        log(f"Seasonal Delia downloads enabled: {allow_download}")

        for sid in ids:
            results[sid] = run_target_models(
                target_id=sid,
                weather_cache=weather_cache,
                allow_download=allow_download
            )

        return {
            "status": "ok",
            "mode": "all_enabled_production_sites",
            "results": results
        }

    if site_id:
        return run_target_models(
            target_id=site_id,
            weather_cache=weather_cache,
            allow_download=allow_download
        )

    return run_target_models(
        target_id=station_id,
        weather_cache=weather_cache,
        allow_download=allow_download
    )


def parse_args():
    parser = argparse.ArgumentParser(description="Run Disease Modeling Program backend models.")

    parser.add_argument(
        "--station",
        default="deerlake",
        help="Weather station ID from stations.json. Default: deerlake"
    )

    parser.add_argument(
        "--site",
        default=None,
        help="Production site ID from production_sites.json, e.g. springdale."
    )

    parser.add_argument(
        "--all-stations",
        action="store_true",
        help="Run all weather stations where update_enabled is true in stations.json."
    )

    parser.add_argument(
        "--all-sites",
        action="store_true",
        help="Run all enabled production sites in production_sites.json."
    )

    parser.add_argument(
        "--no-download",
        action="store_true",
        help="Use existing seasonal/current weather cache where available. Do not attempt seasonal Delia downloads."
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    result = run_backend(
        station_id=args.station,
        site_id=args.site,
        all_stations=args.all_stations,
        all_sites=args.all_sites,
        allow_download=not args.no_download
    )

    print("")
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
```


==========================================================================================
## FILE: observation_engine.py
==========================================================================================

```python
import json
import os
from datetime import datetime

FIELD_OBSERVATIONS_FILE = "field_observations.json"

DELIA_EMERGENCE_THRESHOLDS = [
    {
        "dd": 161,
        "label": "First emergence / ~1%",
        "short_label": "~1%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 204,
        "label": "~25% adult emergence",
        "short_label": "25%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 251,
        "label": "~50% / peak spring flight",
        "short_label": "50% / peak",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 304,
        "label": "~75% adult emergence",
        "short_label": "75%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 387,
        "label": "~95% adult emergence",
        "short_label": "95%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    }
]


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_date(value):
    if not value:
        return None
    if isinstance(value, datetime):
        return value.date()
    value = str(value).strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def load_field_observations(path=FIELD_OBSERVATIONS_FILE):
    payload = load_json(path, default={"observations": []})
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        observations = payload.get("observations", [])
        if isinstance(observations, list):
            return observations
    return []


def observations_for(site_id=None, model=None, path=FIELD_OBSERVATIONS_FILE):
    observations = load_field_observations(path)
    output = []
    for obs in observations:
        if site_id and obs.get("site_id") != site_id:
            continue
        if model and obs.get("model") != model:
            continue
        output.append(obs)

    output.sort(key=lambda item: item.get("date", ""))
    return output


def latest_confirmed_observation(site_id=None, model=None, path=FIELD_OBSERVATIONS_FILE):
    candidates = [
        obs for obs in observations_for(site_id=site_id, model=model, path=path)
        if obs.get("confirmed") is True
    ]
    if not candidates:
        return None

    candidates.sort(
        key=lambda item: parse_date(item.get("date")) or datetime.min.date()
    )
    return candidates[-1]


def add_delia_threshold_references(model_output):
    model_output["threshold_reference_lines"] = DELIA_EMERGENCE_THRESHOLDS
    model_output["threshold_reference_note"] = (
        "Reference lines show approximate Delia radicum/cabbage root maggot adult emergence thresholds "
        "in degree-days. They are displayed for timing interpretation and should be used with field scouting."
    )
    return model_output


def apply_field_observations(model_output, site_id=None, model=None, path=FIELD_OBSERVATIONS_FILE):
    if model is None:
        raw_model = model_output.get("model", "")
        if raw_model == "delia_radicum":
            model = "delia"
        else:
            model = raw_model

    if model == "delia":
        add_delia_threshold_references(model_output)

    relevant = observations_for(site_id=site_id, model=model, path=path)
    model_output["field_observations"] = relevant

    confirmed = latest_confirmed_observation(site_id=site_id, model=model, path=path)
    if not confirmed:
        return model_output

    if model == "delia" and confirmed.get("observation_type") == "larva_root_damage":
        current_dd = model_output.get("current_cumulative_dd")
        first_threshold = DELIA_EMERGENCE_THRESHOLDS[0]["dd"]

        warnings = [
            "Confirmed active Delia infestation/root damage has been recorded for this production site.",
            "The degree-day model should be interpreted as timing support, not as absence/presence confirmation.",
            "Management interpretation should prioritize the confirmed field finding, crop stage, transplant history, scouting, and label guidance."
        ]

        if isinstance(current_dd, (int, float)) and current_dd < first_threshold:
            warnings.append(
                "Corrected degree-days are below the first-emergence reference threshold; investigate transplant-origin or protected-source infestation strongly."
            )

        model_output["field_observation_override"] = {
            "active": True,
            "model": "delia",
            "site_id": site_id,
            "date": confirmed.get("date"),
            "observation_type": confirmed.get("observation_type"),
            "severity": confirmed.get("severity"),
            "confirmed": True,
            "station_proxy": confirmed.get("station_proxy"),
            "summary": "Confirmed active Delia infestation/root damage in Springdale.",
            "warnings": warnings,
            "observation": confirmed
        }

        model_output["risk"] = "confirmed_active_infestation"
        model_output["status"] = "confirmed_active_infestation"
        model_output["advisory"] = (
            "Confirmed active cabbage root maggot larval feeding/root damage has been observed at this site. "
            "Use degree-days as timing support only; do not interpret a low or pre-threshold model value as absence of infestation. "
            "Scout affected plantings and consider transplant-source risk, crop stage, and label-compliant management options."
        )

    return model_output
```


==========================================================================================
## FILE: hrdps_blight_forecast.py
==========================================================================================

```python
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
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

DATA_DIR = "data"
FORECAST_BLIGHT_DIR = os.path.join(DATA_DIR, "forecast_blight")

PRODUCTION_SITES_FILE = "production_sites.json"
STATIONS_FILE = "stations.json"

GEOMET_WMS_BASE = "https://geo.weather.gc.ca/geomet"
WMS_VERSION = "1.3.0"

DEFAULT_FORECAST_HOURS = 48
DEFAULT_WORKERS = 8
REQUEST_TIMEOUT_SECONDS = 35
REQUEST_SLEEP_SECONDS = 0.02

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

    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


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
```


==========================================================================================
## FILE: attach_hrdps_to_blight_outputs.py
==========================================================================================

```python

import argparse
import json
import os
from datetime import datetime, UTC

MODEL_DIR = os.path.join("data", "models")
FORECAST_BLIGHT_DIR = os.path.join("data", "forecast_blight")

PRODUCTION_SITES_FILE = "production_sites.json"
STATIONS_FILE = "stations.json"


def utc_now_iso():
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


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


def load_targets():
    targets = []

    for site in normalize_list(load_json(PRODUCTION_SITES_FILE, default=[])):
        if site.get("enabled") is True and "blight" in site.get("models_supported", []):
            targets.append({
                "id": site.get("id"),
                "type": "production_site",
                "name": site.get("name", site.get("id"))
            })

    for station in normalize_list(load_json(STATIONS_FILE, default=[])):
        if station.get("update_enabled") is True and "blight" in station.get("models_supported", []):
            targets.append({
                "id": station.get("id"),
                "type": "weather_station",
                "name": station.get("name", station.get("id"))
            })

    seen = set()
    unique = []

    for target in targets:
        target_id = target.get("id")

        if not target_id or target_id in seen:
            continue

        seen.add(target_id)
        unique.append(target)

    return unique


def model_blight_path(target_id):
    return os.path.join(MODEL_DIR, target_id, "blight.json")


def forecast_path(target_id):
    return os.path.join(
        FORECAST_BLIGHT_DIR,
        target_id,
        "hrdps_blight_forecast.json"
    )


def classify_forecast_threat(hrdps):
    highest = 0
    high_dates = []
    watch_dates = []

    for row in hrdps.get("timeline", []) or []:
        score = int(row.get("risk_score") or 0)
        highest = max(highest, score)

        if score >= 3:
            high_dates.append(row.get("date"))
        elif score == 2:
            watch_dates.append(row.get("date"))

    if highest >= 3:
        level = "high_favourable_period_possible"
    elif highest == 2:
        level = "watch_conditions_possible"
    elif highest == 1:
        level = "low_some_favourable_hours"
    else:
        level = "low_not_favourable"

    return {
        "highest_risk_score": highest,
        "forecast_threat_level": level,
        "high_risk_dates": [date for date in high_dates if date],
        "watch_dates": [date for date in watch_dates if date]
    }


def build_forecast_section(hrdps):
    threat = classify_forecast_threat(hrdps)

    timeline = hrdps.get("timeline", []) or []
    records = hrdps.get("records", []) or []

    start = records[0].get("datetime") if records else None
    end = records[-1].get("datetime") if records else None

    if threat["forecast_threat_level"] == "high_favourable_period_possible":
        outlook_text = (
            "HRDPS forecast indicates high late-blight-favourable weather is possible "
            "in the forecast window. Review RH/wetness duration, temperature, crop status, "
            "and scouting context."
        )
    elif threat["forecast_threat_level"] == "watch_conditions_possible":
        outlook_text = (
            "HRDPS forecast indicates watch-level late-blight-favourable weather is possible "
            "in the forecast window."
        )
    else:
        outlook_text = (
            "HRDPS forecast does not currently indicate a strong late-blight-favourable "
            "period in the forecast window."
        )

    return {
        "status": hrdps.get("status", "available"),
        "source": hrdps.get("source", "eccc_hrdps_geomet_wms"),
        "forecast_type": hrdps.get(
            "forecast_type",
            "hrdps_moisture_temperature_blight_projection"
        ),
        "generated_at": hrdps.get("generated_at"),
        "reference_time": hrdps.get("reference_time"),
        "record_count": hrdps.get("forecast_hour_records", len(records)),
        "start": start,
        "end": end,
        "outlook": outlook_text,
        "outlook_code": hrdps.get("outlook"),
        "highest_risk_score": threat["highest_risk_score"],
        "forecast_threat_level": threat["forecast_threat_level"],
        "high_risk_dates": threat["high_risk_dates"],
        "watch_dates": threat["watch_dates"],
        "timeline": timeline,
        "hourly_records": records,
        "data_quality": hrdps.get("data_quality", {}),
        "limitations": hrdps.get("limitations", [])
    }


def attach_hrdps_to_blight(target_id, build_missing=False, hours=48, workers=8):
    blight_path = model_blight_path(target_id)
    hrdps_path = forecast_path(target_id)

    if build_missing and not os.path.exists(hrdps_path):
        print(f"HRDPS forecast missing for {target_id}; building now...", flush=True)
        from hrdps_blight_forecast import run_for_target
        run_for_target(target_id, max_hours=hours, workers=workers)

    blight = load_json(blight_path, default=None)

    if not blight:
        return {
            "target_id": target_id,
            "status": "skipped",
            "reason": f"Missing blight model output: {blight_path}"
        }

    hrdps = load_json(hrdps_path, default=None)

    if not hrdps:
        return {
            "target_id": target_id,
            "status": "skipped",
            "reason": f"Missing HRDPS forecast: {hrdps_path}"
        }

    old_forecast = blight.get("forecast")

    if old_forecast and old_forecast.get("source") != "eccc_hrdps_geomet_wms":
        blight["previous_non_hrdps_forecast"] = old_forecast

    forecast_section = build_forecast_section(hrdps)
    blight["forecast"] = forecast_section

    blight["forecast_source_preference"] = {
        "preferred_blight_forecast_source": "eccc_hrdps_geomet_wms",
        "reason": (
            "Late blight forecast requires moisture-relevant forecast inputs such as "
            "RH/dew point/precipitation/wetness proxy plus temperature."
        ),
        "attached_at": utc_now_iso()
    }

    data_quality = blight.get("data_quality", {})

    if not isinstance(data_quality, dict):
        data_quality = {}

    data_quality["hrdps_blight_forecast"] = {
        "status": forecast_section.get("status"),
        "source": forecast_section.get("source"),
        "forecast_type": forecast_section.get("forecast_type"),
        "record_count": forecast_section.get("record_count"),
        "generated_at": forecast_section.get("generated_at"),
        "reference_time": forecast_section.get("reference_time"),
        "forecast_threat_level": forecast_section.get("forecast_threat_level"),
        "highest_risk_score": forecast_section.get("highest_risk_score"),
        "data_quality": forecast_section.get("data_quality", {})
    }

    notes = data_quality.get("notes", [])

    if not isinstance(notes, list):
        notes = []

    notes.append(
        "HRDPS blight forecast attached. Forecast threat is weather-favourability guidance, not disease confirmation."
    )
    notes.append(
        "HRDPS RH/dew point/precipitation/temperature/wind fields are used for late blight forecast context."
    )

    data_quality["notes"] = notes
    blight["data_quality"] = data_quality

    save_json(blight_path, blight)

    return {
        "target_id": target_id,
        "status": "ok",
        "blight_path": blight_path,
        "hrdps_path": hrdps_path,
        "forecast_threat_level": forecast_section.get("forecast_threat_level"),
        "record_count": forecast_section.get("record_count")
    }


def parse_args():
    parser = argparse.ArgumentParser(
        description="Attach HRDPS blight forecast output into data/models/<target>/blight.json."
    )

    parser.add_argument("--target", default=None)
    parser.add_argument("--site", default=None)
    parser.add_argument("--station", default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--build-missing", action="store_true")
    parser.add_argument("--hours", type=int, default=48)
    parser.add_argument("--workers", type=int, default=8)

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    if args.all:
        results = []

        for target in load_targets():
            results.append(
                attach_hrdps_to_blight(
                    target["id"],
                    build_missing=args.build_missing,
                    hours=args.hours,
                    workers=args.workers
                )
            )

        print(json.dumps({
            "status": "ok",
            "mode": "all",
            "results": results
        }, indent=2))

    else:
        target_id = args.target or args.site or args.station or "springdale"

        result = attach_hrdps_to_blight(
            target_id,
            build_missing=args.build_missing,
            hours=args.hours,
            workers=args.workers
        )

        print(json.dumps(result, indent=2))
```


==========================================================================================
## FILE: make_review_bundles.py
==========================================================================================

```python
import csv
import hashlib
import os
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(".").resolve()
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_DIR = PROJECT_ROOT / f"review_bundle_{TIMESTAMP}"

MAX_FILE_CHARS = 1_500_000
MAX_TREE_DEPTH = 5


BUNDLES = {
    "code_bundle.md": [
        "app.py",
        "backend.py",
        "weather_engine.py",
        "delia_model.py",
        "blight_model.py",
        "forecast_engine.py",
        "forecast_projection.py",
        "eccc_citypage_forecast.py",
        "discover_forecast_locations.py",
        "network_gapfill.py",
        "observation_engine.py",
        "hrdps_blight_forecast.py",
        "attach_hrdps_to_blight_outputs.py",
        "make_review_bundles.py",
        "make_review_bundle.py",
        "install_restore_blight_ui.py",
        "install_model_overrides.py",
        "restore_model_html.py",
        "repair_model_js.py",
        "deep_clean_model_html.py",
        "fix_model_html.py",
        "replace_corrupt_override.py",
        "fix_unexpected_star.py"
    ],

    "config_bundle.md": [
        "stations.json",
        "forecast_locations.json",
        "production_sites.json",
        "field_observations.json",
        "model_metadata.json",
        "crops.json"
    ],

    "frontend_bundle.md": [
        "index.html",
        "model.html",
        "status.html",
        "crop.html",
        "templates/index.html",
        "templates/model.html",
        "templates/status.html",
        "templates/crop.html",
        "static/model_overrides.js",
        "static/style.css",
        "static/app.js"
    ],

    "model_outputs_bundle.md": [
        "data/models/springdale/delia.json",
        "data/models/springdale/blight.json",
        "data/forecast_blight/springdale/hrdps_blight_forecast.json",

        "data/models/deerlake/delia.json",
        "data/models/deerlake/blight.json",
        "data/forecast_blight/deerlake/hrdps_blight_forecast.json",

        "data/models/cormack_rcs/delia.json",
        "data/models/cormack_rcs/blight.json",
        "data/forecast_blight/cormack_rcs/hrdps_blight_forecast.json",

        "data/models/badger_aut/delia.json",
        "data/models/badger_aut/blight.json",
        "data/forecast_blight/badger_aut/hrdps_blight_forecast.json"
    ]
}


EXT_TO_LANGUAGE = {
    ".py": "python",
    ".json": "json",
    ".html": "html",
    ".css": "css",
    ".js": "javascript",
    ".md": "markdown",
    ".txt": "text",
    ".csv": "csv",
    ".log": "text"
}


IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".venv",
    "venv",
    "env",
    "node_modules",
    ".mypy_cache",
    ".ruff_cache"
}


IGNORE_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".sqlite",
    ".db",
    ".zip",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".ico",
    ".pdf",
    ".docx",
    ".xlsx",
    ".pptx"
}


def language_for_file(path):
    _, ext = os.path.splitext(str(path))
    return EXT_TO_LANGUAGE.get(ext.lower(), "text")


def read_file(path):
    full_path = PROJECT_ROOT / path

    with open(full_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    if len(content) > MAX_FILE_CHARS:
        content = (
            content[:MAX_FILE_CHARS]
            + "\n\n"
            + f"... [TRUNCATED BY make_review_bundles.py after {MAX_FILE_CHARS:,} characters] ...\n"
        )

    return content


def sha256_file(path):
    full_path = PROJECT_ROOT / path

    if not full_path.exists() or not full_path.is_file():
        return ""

    h = hashlib.sha256()

    with open(full_path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)

    return h.hexdigest()


def write_bundle(bundle_name, files):
    output_path = OUTPUT_DIR / bundle_name

    with open(output_path, "w", encoding="utf-8") as out:
        out.write(f"# {bundle_name}\n\n")
        out.write(f"Generated: {datetime.now().isoformat(timespec='seconds')}\n\n")
        out.write("This bundle was created for code review / continuation in chat.\n\n")
        out.write("Project root:\n\n")
        out.write("```text\n")
        out.write(str(PROJECT_ROOT))
        out.write("\n```\n\n")

        for path in files:
            out.write("\n\n")
            out.write("=" * 90 + "\n")
            out.write(f"## FILE: {path}\n")
            out.write("=" * 90 + "\n\n")

            full_path = PROJECT_ROOT / path

            if not full_path.exists():
                out.write(f"**MISSING FILE:** `{path}`\n")
                continue

            if full_path.is_dir():
                out.write(f"**DIRECTORY, NOT FILE:** `{path}`\n")
                continue

            language = language_for_file(path)
            content = read_file(path)

            out.write(f"```{language}\n")
            out.write(content)

            if not content.endswith("\n"):
                out.write("\n")

            out.write("```\n")


def collect_all_bundle_files():
    seen = []

    for files in BUNDLES.values():
        for path in files:
            if path not in seen:
                seen.append(path)

    return seen


def write_manifest():
    manifest_path = OUTPUT_DIR / "files_manifest.csv"
    rows = []

    for path in collect_all_bundle_files():
        full_path = PROJECT_ROOT / path
        exists = full_path.exists()
        is_file = full_path.is_file() if exists else False

        rows.append({
            "path": path,
            "exists": exists,
            "is_file": is_file,
            "size_bytes": full_path.stat().st_size if exists and is_file else "",
            "modified": datetime.fromtimestamp(full_path.stat().st_mtime).isoformat(timespec="seconds") if exists else "",
            "sha256": sha256_file(path) if exists and is_file else ""
        })

    with open(manifest_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "path",
                "exists",
                "is_file",
                "size_bytes",
                "modified",
                "sha256"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)


def should_skip_tree_path(path):
    parts = set(path.parts)

    if parts & IGNORE_DIRS:
        return True

    if path.suffix.lower() in IGNORE_SUFFIXES:
        return True

    if path.name.startswith("review_bundle_"):
        return True

    return False


def walk_tree(base, max_depth=MAX_TREE_DEPTH):
    lines = []

    def walk(path, prefix="", depth=0):
        if depth > max_depth:
            return

        try:
            entries = sorted(path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        except Exception:
            return

        filtered = []

        for entry in entries:
            try:
                rel = entry.relative_to(PROJECT_ROOT)
            except Exception:
                continue

            if not should_skip_tree_path(rel):
                filtered.append(entry)

        for index, entry in enumerate(filtered):
            connector = "└── " if index == len(filtered) - 1 else "├── "
            display = entry.name + ("/" if entry.is_dir() else "")
            lines.append(prefix + connector + display)

            if entry.is_dir():
                extension = "    " if index == len(filtered) - 1 else "│   "
                walk(entry, prefix + extension, depth + 1)

    lines.append(PROJECT_ROOT.name + "/")
    walk(base)

    return "\n".join(lines)


def write_directory_tree():
    tree_path = OUTPUT_DIR / "directory_tree.txt"

    with open(tree_path, "w", encoding="utf-8") as f:
        f.write(walk_tree(PROJECT_ROOT))
        f.write("\n")


def write_handoff_summary():
    summary_path = OUTPUT_DIR / "handoff_summary.md"

    lines = [
        "# Disease Modeling Program - Handoff Summary",
        "",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        "",
        "## Current project focus",
        "",
        "This project is a local disease/pest modeling and visualization tool for Newfoundland and Labrador agricultural monitoring.",
        "",
        "Current active model areas:",
        "",
        "1. Cabbage root maggot / Delia radicum",
        "   - Spring emergence timing using DD base 4C.",
        "   - Generation timing using DD base 43F / 6.1C.",
        "   - Seasonal accumulation from March 1.",
        "   - Field observations are treated as separate evidence, not automatic proof of local population emergence.",
        "",
        "2. Potato late blight",
        "   - Observed recent weather-based favourability.",
        "   - HRDPS forecast-based weather favourability.",
        "   - Forecast fields include temperature, RH, dew point, precipitation accumulation/increment, and wind speed.",
        "   - Forecast is weather favourability only, not disease confirmation.",
        "",
        "## Important files",
        "",
        "### HRDPS blight forecast",
        "",
        "```text",
        "hrdps_blight_forecast.py",
        "```",
        "",
        "Purpose:",
        "",
        "- Queries MSC GeoMet / HRDPS WMS point forecast values.",
        "- Extracts temperature, RH, dew point, accumulated precipitation, and wind speed.",
        "- Converts accumulated precipitation into hourly precipitation increments.",
        "- Generates data/forecast_blight/<target>/hrdps_blight_forecast.json.",
        "",
        "Example run:",
        "",
        "```bat",
        "python hrdps_blight_forecast.py --site springdale --hours 48 --workers 8",
        "```",
        "",
        "### Attach HRDPS forecast to blight model output",
        "",
        "```text",
        "attach_hrdps_to_blight_outputs.py",
        "```",
        "",
        "Purpose:",
        "",
        "- Reads data/forecast_blight/<target>/hrdps_blight_forecast.json.",
        "- Attaches HRDPS forecast into data/models/<target>/blight.json.",
        "",
        "Example run:",
        "",
        "```bat",
        "python attach_hrdps_to_blight_outputs.py --site springdale",
        "```",
        "",
        "### UI override",
        "",
        "```text",
        "static/model_overrides.js",
        "```",
        "",
        "Purpose:",
        "",
        "- Intended to override selected frontend render functions without repeatedly editing the large model.html.",
        "- Planned/active visual upgrades include blight calendar matrix, Delia generation DD43 threshold scaling, and future Delia emergence curve.",
        "",
        "## Typical run sequence",
        "",
        "### Springdale only",
        "",
        "```bat",
        "python backend.py --site springdale",
        "python hrdps_blight_forecast.py --site springdale --hours 48 --workers 8",
        "python attach_hrdps_to_blight_outputs.py --site springdale",
        "python app.py",
        "```",
        "",
        "Open:",
        "",
        "```text",
        "http://127.0.0.1:5000/model?site=springdale&model=blight",
        "```",
        "",
        "### All enabled targets",
        "",
        "```bat",
        "python backend.py --all-sites",
        "python hrdps_blight_forecast.py --all --hours 48 --workers 8",
        "python attach_hrdps_to_blight_outputs.py --all",
        "python app.py",
        "```",
        "",
        "## Known recent fixes",
        "",
        "- HRDPS layer discovery works.",
        "- HRDPS value_0 parsing fixed.",
        "- HRDPS forecast time interval expansion fixed.",
        "- HRDPS precipitation layer may be missing from multi-query; single-layer fallback fills it.",
        "- HRDPS precipitation is treated as accumulated precipitation and converted to hourly increments.",
        "- HRDPS forecast successfully attached into Springdale blight output.",
        "- Direct station Delia 6.1C generation model issue was reported as fixed.",
        "- model.html was restored after a corrupted JavaScript override block.",
        "",
        "## Known caution areas",
        "",
        "1. Do not overwrite hrdps_blight_forecast.py with UI installer code.",
        "",
        "Keep these separate:",
        "",
        "```text",
        "hrdps_blight_forecast.py",
        "attach_hrdps_to_blight_outputs.py",
        "install_restore_blight_ui.py",
        "static/model_overrides.js",
        "model.html",
        "```",
        "",
        "2. Do not use &amp; in browser URLs. Use a real ampersand character.",
        "",
        "Use:",
        "",
        "```text",
        "http://127.0.0.1:5000/model?site=springdale&model=blight",
        "```",
        "",
        "Not:",
        "",
        "```text",
        "http://127.0.0.1:5000/model?site=springdale&amp;model=blight",
        "```",
        "",
        "3. Field observation interpretation",
        "",
        "Springdale field observation confirms crop damage/larva, but should not automatically be interpreted as proof of local Delia emergence. Weather-based model timing and field evidence should remain separate layers.",
        "",
        "## Recommended next development tasks",
        "",
        "1. Blight calendar matrix",
        "   - Observed Hutton-style",
        "   - Observed Smith-style",
        "   - Observed favourable hours",
        "   - Observed wetness/rain proxy",
        "   - Forecast Hutton-style, HRDPS",
        "   - Forecast Smith-style, HRDPS",
        "   - Forecast favourable hours, HRDPS",
        "   - Forecast wetness/rain proxy, HRDPS",
        "",
        "2. Delia generation graph thresholds",
        "   - Add relevant DD43 threshold lines to the generation graph without flattening the early-season scale.",
        "",
        "3. Delia emergence curve",
        "   - Add estimated cumulative emergence percent.",
        "   - Add daily emergence intensity / bell curve.",
        "",
        "4. Management-grade late blight DSS fields",
        "   - crop stage",
        "   - cultivar susceptibility",
        "   - last spray date",
        "   - rainfall since spray",
        "   - protection interval",
        "   - local inoculum / confirmed outbreak context",
        "",
        "## Bundle contents",
        "",
        "```text",
        "code_bundle.md",
        "config_bundle.md",
        "frontend_bundle.md",
        "model_outputs_bundle.md",
        "files_manifest.csv",
        "directory_tree.txt",
        "handoff_summary.md",
        "```",
        ""
    ]

    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    for bundle_name, files in BUNDLES.items():
        write_bundle(bundle_name, files)
        print(f"Wrote {OUTPUT_DIR / bundle_name}")

    write_manifest()
    print(f"Wrote {OUTPUT_DIR / 'files_manifest.csv'}")

    write_directory_tree()
    print(f"Wrote {OUTPUT_DIR / 'directory_tree.txt'}")

    write_handoff_summary()
    print(f"Wrote {OUTPUT_DIR / 'handoff_summary.md'}")

    print("")
    print("Review bundle complete:")
    print(OUTPUT_DIR)


if __name__ == "__main__":
    main()
```


==========================================================================================
## FILE: make_review_bundle.py
==========================================================================================

**MISSING FILE:** `make_review_bundle.py`


==========================================================================================
## FILE: install_restore_blight_ui.py
==========================================================================================

```python
from pathlib import Path
import re

PROJECT = Path(".")
STATIC_DIR = PROJECT / "static"
STATIC_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------------------------
# 1. Restore attach_hrdps_to_blight_outputs.py
# ---------------------------------------------------------------------

attach_code = r'''
import argparse
import json
import os
from datetime import datetime, UTC

MODEL_DIR = os.path.join("data", "models")
FORECAST_BLIGHT_DIR = os.path.join("data", "forecast_blight")

PRODUCTION_SITES_FILE = "production_sites.json"
STATIONS_FILE = "stations.json"


def utc_now_iso():
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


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


def load_targets():
    targets = []

    for site in normalize_list(load_json(PRODUCTION_SITES_FILE, default=[])):
        if site.get("enabled") is True and "blight" in site.get("models_supported", []):
            targets.append({
                "id": site.get("id"),
                "type": "production_site",
                "name": site.get("name", site.get("id"))
            })

    for station in normalize_list(load_json(STATIONS_FILE, default=[])):
        if station.get("update_enabled") is True and "blight" in station.get("models_supported", []):
            targets.append({
                "id": station.get("id"),
                "type": "weather_station",
                "name": station.get("name", station.get("id"))
            })

    seen = set()
    unique = []

    for target in targets:
        target_id = target.get("id")

        if not target_id or target_id in seen:
            continue

        seen.add(target_id)
        unique.append(target)

    return unique


def model_blight_path(target_id):
    return os.path.join(MODEL_DIR, target_id, "blight.json")


def forecast_path(target_id):
    return os.path.join(
        FORECAST_BLIGHT_DIR,
        target_id,
        "hrdps_blight_forecast.json"
    )


def classify_forecast_threat(hrdps):
    highest = 0
    high_dates = []
    watch_dates = []

    for row in hrdps.get("timeline", []) or []:
        score = int(row.get("risk_score") or 0)
        highest = max(highest, score)

        if score >= 3:
            high_dates.append(row.get("date"))
        elif score == 2:
            watch_dates.append(row.get("date"))

    if highest >= 3:
        level = "high_favourable_period_possible"
    elif highest == 2:
        level = "watch_conditions_possible"
    elif highest == 1:
        level = "low_some_favourable_hours"
    else:
        level = "low_not_favourable"

    return {
        "highest_risk_score": highest,
        "forecast_threat_level": level,
        "high_risk_dates": [date for date in high_dates if date],
        "watch_dates": [date for date in watch_dates if date]
    }


def build_forecast_section(hrdps):
    threat = classify_forecast_threat(hrdps)

    timeline = hrdps.get("timeline", []) or []
    records = hrdps.get("records", []) or []

    start = records[0].get("datetime") if records else None
    end = records[-1].get("datetime") if records else None

    if threat["forecast_threat_level"] == "high_favourable_period_possible":
        outlook_text = (
            "HRDPS forecast indicates high late-blight-favourable weather is possible "
            "in the forecast window. Review RH/wetness duration, temperature, crop status, "
            "and scouting context."
        )
    elif threat["forecast_threat_level"] == "watch_conditions_possible":
        outlook_text = (
            "HRDPS forecast indicates watch-level late-blight-favourable weather is possible "
            "in the forecast window."
        )
    else:
        outlook_text = (
            "HRDPS forecast does not currently indicate a strong late-blight-favourable "
            "period in the forecast window."
        )

    return {
        "status": hrdps.get("status", "available"),
        "source": hrdps.get("source", "eccc_hrdps_geomet_wms"),
        "forecast_type": hrdps.get(
            "forecast_type",
            "hrdps_moisture_temperature_blight_projection"
        ),
        "generated_at": hrdps.get("generated_at"),
        "reference_time": hrdps.get("reference_time"),
        "record_count": hrdps.get("forecast_hour_records", len(records)),
        "start": start,
        "end": end,
        "outlook": outlook_text,
        "outlook_code": hrdps.get("outlook"),
        "highest_risk_score": threat["highest_risk_score"],
        "forecast_threat_level": threat["forecast_threat_level"],
        "high_risk_dates": threat["high_risk_dates"],
        "watch_dates": threat["watch_dates"],
        "timeline": timeline,
        "hourly_records": records,
        "data_quality": hrdps.get("data_quality", {}),
        "limitations": hrdps.get("limitations", [])
    }


def attach_hrdps_to_blight(target_id, build_missing=False, hours=48, workers=8):
    blight_path = model_blight_path(target_id)
    hrdps_path = forecast_path(target_id)

    if build_missing and not os.path.exists(hrdps_path):
        print(f"HRDPS forecast missing for {target_id}; building now...", flush=True)
        from hrdps_blight_forecast import run_for_target
        run_for_target(target_id, max_hours=hours, workers=workers)

    blight = load_json(blight_path, default=None)

    if not blight:
        return {
            "target_id": target_id,
            "status": "skipped",
            "reason": f"Missing blight model output: {blight_path}"
        }

    hrdps = load_json(hrdps_path, default=None)

    if not hrdps:
        return {
            "target_id": target_id,
            "status": "skipped",
            "reason": f"Missing HRDPS forecast: {hrdps_path}"
        }

    old_forecast = blight.get("forecast")

    if old_forecast and old_forecast.get("source") != "eccc_hrdps_geomet_wms":
        blight["previous_non_hrdps_forecast"] = old_forecast

    forecast_section = build_forecast_section(hrdps)
    blight["forecast"] = forecast_section

    blight["forecast_source_preference"] = {
        "preferred_blight_forecast_source": "eccc_hrdps_geomet_wms",
        "reason": (
            "Late blight forecast requires moisture-relevant forecast inputs such as "
            "RH/dew point/precipitation/wetness proxy plus temperature."
        ),
        "attached_at": utc_now_iso()
    }

    data_quality = blight.get("data_quality", {})

    if not isinstance(data_quality, dict):
        data_quality = {}

    data_quality["hrdps_blight_forecast"] = {
        "status": forecast_section.get("status"),
        "source": forecast_section.get("source"),
        "forecast_type": forecast_section.get("forecast_type"),
        "record_count": forecast_section.get("record_count"),
        "generated_at": forecast_section.get("generated_at"),
        "reference_time": forecast_section.get("reference_time"),
        "forecast_threat_level": forecast_section.get("forecast_threat_level"),
        "highest_risk_score": forecast_section.get("highest_risk_score"),
        "data_quality": forecast_section.get("data_quality", {})
    }

    notes = data_quality.get("notes", [])

    if not isinstance(notes, list):
        notes = []

    notes.append(
        "HRDPS blight forecast attached. Forecast threat is weather-favourability guidance, not disease confirmation."
    )
    notes.append(
        "HRDPS RH/dew point/precipitation/temperature/wind fields are used for late blight forecast context."
    )

    data_quality["notes"] = notes
    blight["data_quality"] = data_quality

    save_json(blight_path, blight)

    return {
        "target_id": target_id,
        "status": "ok",
        "blight_path": blight_path,
        "hrdps_path": hrdps_path,
        "forecast_threat_level": forecast_section.get("forecast_threat_level"),
        "record_count": forecast_section.get("record_count")
    }


def parse_args():
    parser = argparse.ArgumentParser(
        description="Attach HRDPS blight forecast output into data/models/<target>/blight.json."
    )

    parser.add_argument("--target", default=None)
    parser.add_argument("--site", default=None)
    parser.add_argument("--station", default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--build-missing", action="store_true")
    parser.add_argument("--hours", type=int, default=48)
    parser.add_argument("--workers", type=int, default=8)

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    if args.all:
        results = []

        for target in load_targets():
            results.append(
                attach_hrdps_to_blight(
                    target["id"],
                    build_missing=args.build_missing,
                    hours=args.hours,
                    workers=args.workers
                )
            )

        print(json.dumps({
            "status": "ok",
            "mode": "all",
            "results": results
        }, indent=2))

    else:
        target_id = args.target or args.site or args.station or "springdale"

        result = attach_hrdps_to_blight(
            target_id,
            build_missing=args.build_missing,
            hours=args.hours,
            workers=args.workers
        )

        print(json.dumps(result, indent=2))
'''

Path("attach_hrdps_to_blight_outputs.py").write_text(attach_code, encoding="utf-8")
print("Restored attach_hrdps_to_blight_outputs.py")


# ---------------------------------------------------------------------
# 2. Install UI override JS
# ---------------------------------------------------------------------

override_js = r'''
(function () {
  function injectStyle() {
    if (document.getElementById("model-override-style")) return;

    var style = document.createElement("style");
    style.id = "model-override-style";
    style.textContent = `
      .calendar-wrap {
        overflow-x: auto;
        margin-top: 12px;
      }

      .blight-calendar {
        border-collapse: collapse;
        min-width: 900px;
        width: 100%;
        font-size: 13px;
      }

      .blight-calendar th,
      .blight-calendar td {
        border: 1px solid #d9e2ec;
        padding: 6px;
        text-align: center;
        vertical-align: middle;
      }

      .blight-calendar th {
        background: #f0f4f8;
      }

      .calendar-row-label {
        text-align: left !important;
        font-weight: bold;
        min-width: 225px;
        background: #f8fafc;
      }

      .calendar-low {
        background: #e2f4e2;
        color: #205522;
      }

      .calendar-lowplus {
        background: #dbeafe;
        color: #1e40af;
      }

      .calendar-watch {
        background: #fff3bf;
        color: #7c5700;
      }

      .calendar-high {
        background: #ffe2e2;
        color: #9b1c1c;
        font-weight: bold;
      }

      .calendar-missing {
        background: #edf2f7;
        color: #617080;
      }

      .calendar-source-observed {
        border-left: 5px solid #425466;
      }

      .calendar-source-forecast {
        border-left: 5px solid #805ad5;
      }

      .calendar-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin: 10px 0 6px 0;
        font-size: 13px;
      }

      .calendar-legend span {
        display: inline-block;
        padding: 4px 8px;
        border-radius: 12px;
        font-weight: bold;
      }

      .calendar-note {
        color: #617080;
        font-size: 13px;
        margin-top: 8px;
      }
    `;

    document.head.appendChild(style);
  }

  function selectVisibleThresholds(thresholds, currentMax) {
    var sorted = (thresholds || []).slice().sort(function (a, b) {
      return Number(a.dd) - Number(b.dd);
    });

    var visible = [];

    for (var i = 0; i < sorted.length; i++) {
      var dd = Number(sorted[i].dd);
      if (!Number.isFinite(dd)) continue;

      if (dd <= currentMax * 1.15) {
        visible.push(sorted[i]);
      }
    }

    var next = null;

    for (var j = 0; j < sorted.length; j++) {
      if (Number(sorted[j].dd) > currentMax * 1.15) {
        next = sorted[j];
        break;
      }
    }

    if (next && !visible.some(function (item) {
      return Number(item.dd) === Number(next.dd);
    })) {
      visible.push(next);
    }

    return visible;
  }

  function maxYForSeriesAndThresholds(series, thresholds) {
    var maxValue = 1;

    for (var i = 0; i < series.length; i++) {
      var y = Number(series[i].y);
      if (Number.isFinite(y)) maxValue = Math.max(maxValue, y);
    }

    for (var j = 0; j < (thresholds || []).length; j++) {
      var dd = Number(thresholds[j].dd);
      if (Number.isFinite(dd)) maxValue = Math.max(maxValue, dd);
    }

    return Math.ceil(maxValue * 1.1);
  }

  function dateLabel(dateText) {
    if (!dateText) return "—";
    return String(dateText).slice(5);
  }

  function byDateMap(timeline) {
    var map = {};

    for (var i = 0; i < (timeline || []).length; i++) {
      var row = timeline[i];
      if (row.date) map[row.date] = row;
    }

    return map;
  }

  function uniqueDates(observedTimeline, forecastTimeline) {
    var dates = [];

    function addDate(row) {
      if (row && row.date && dates.indexOf(row.date) === -1) {
        dates.push(row.date);
      }
    }

    (observedTimeline || []).forEach(addDate);
    (forecastTimeline || []).forEach(addDate);

    return dates.sort();
  }

  function scoreLabel(score) {
    if (score === null || score === undefined) return "No data";
    if (score >= 3) return "High";
    if (score === 2) return "Watch";
    if (score === 1) return "Low+";
    return "Low";
  }

  function calendarCellClass(score) {
    if (score === null || score === undefined) return "calendar-missing";
    if (score >= 3) return "calendar-high";
    if (score === 2) return "calendar-watch";
    if (score === 1) return "calendar-lowplus";
    return "calendar-low";
  }

  function basicBlightScore(row) {
    if (!row) return 0;

    var numericScore = Number(row.risk_score ?? row.risk_index ?? row.daily_favourability ?? 0);
    var rh90 = Number(row.rh90_hours ?? 0);
    var wet = Number(row.wet_hours_proxy ?? 0);
    var favourable = Number(row.favourable_hours ?? 0);
    var level = String(row.risk_level || row.risk || "").toLowerCase();

    var smithLike = String(
      row.full_smith_period ??
      row.two_day_smith_like_period ??
      row.smith_period_day ??
      ""
    ).toLowerCase() === "true";

    if (
      smithLike ||
      level.indexOf("high") >= 0 ||
      numericScore >= 8 ||
      favourable >= 11 ||
      rh90 >= 11 ||
      wet >= 10
    ) {
      return 3;
    }

    if (
      level.indexOf("watch") >= 0 ||
      level.indexOf("moderate") >= 0 ||
      numericScore >= 4 ||
      favourable >= 6 ||
      rh90 >= 6 ||
      wet >= 6
    ) {
      return 2;
    }

    if (numericScore > 0 || favourable > 0 || rh90 > 0 || wet > 0) {
      return 1;
    }

    return 0;
  }

  function huttonStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var tmin = Number(row.tmin_c ?? row.temperature_min_c);
    var rh90 = Number(row.rh90_hours);

    if (!Number.isFinite(tmin) || !Number.isFinite(rh90)) {
      return { score: null, label: "Insufficient" };
    }

    if (tmin >= 10 && rh90 >= 6) return { score: 3, label: "Meets" };
    if (tmin >= 9 && rh90 >= 5) return { score: 2, label: "Near miss" };

    return { score: 0, label: "Low" };
  }

  function smithStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var tmin = Number(row.tmin_c ?? row.temperature_min_c);
    var rh90 = Number(row.rh90_hours);

    if (!Number.isFinite(tmin) || !Number.isFinite(rh90)) {
      return { score: null, label: "Insufficient" };
    }

    if (tmin >= 10 && rh90 >= 11) return { score: 3, label: "Meets" };
    if (tmin >= 9 && rh90 >= 8) return { score: 2, label: "Near miss" };

    return { score: 0, label: "Low" };
  }

  function favourableStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var score = basicBlightScore(row);

    if (score >= 3) return { score: 3, label: "High" };
    if (score === 2) return { score: 2, label: "Watch" };
    if (score === 1) return { score: 1, label: "Low+" };

    return { score: 0, label: "Low" };
  }

  function wetnessStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var wet = Number(row.wet_hours_proxy ?? 0);
    var precip = Number(row.precip_total_mm ?? 0);

    if (!Number.isFinite(wet) && !Number.isFinite(precip)) {
      return { score: null, label: "Insufficient" };
    }

    if (wet >= 10 || precip >= 5) return { score: 3, label: "Wet" };
    if (wet >= 6 || precip >= 1) return { score: 2, label: "Moist" };
    if (wet > 0 || precip > 0) return { score: 1, label: "Trace" };

    return { score: 0, label: "Dry" };
  }

  function calendarCellTitle(systemName, row, status) {
    if (!row) return systemName + ": no data";

    return [
      systemName,
      "status=" + status.label,
      "risk_score=" + (row.risk_score ?? "—"),
      "RH90h=" + (row.rh90_hours ?? "—"),
      "fav_h=" + (row.favourable_hours ?? "—"),
      "wet_h=" + (row.wet_hours_proxy ?? "—"),
      "precip=" + (row.precip_total_mm ?? "—") + " mm",
      "tmin=" + (row.tmin_c ?? row.temperature_min_c ?? "—")
    ].join(" | ");
  }

  function renderBlightCalendar(data) {
    var observedTimeline = typeof filteredTimeline === "function"
      ? filteredTimeline(data.timeline || [])
      : (data.timeline || []);

    var forecastTimeline =
      data.forecast && Array.isArray(data.forecast.timeline)
        ? data.forecast.timeline
        : [];

    var dates = uniqueDates(observedTimeline, forecastTimeline);
    var observedByDate = byDateMap(observedTimeline);
    var forecastByDate = byDateMap(forecastTimeline);

    var systems = [
      { label: "Observed Hutton-style", source: "observed", map: observedByDate, getStatus: huttonStatus },
      { label: "Observed Smith-style", source: "observed", map: observedByDate, getStatus: smithStatus },
      { label: "Observed favourable hours", source: "observed", map: observedByDate, getStatus: favourableStatus },
      { label: "Observed wetness/rain proxy", source: "observed", map: observedByDate, getStatus: wetnessStatus },
      { label: "Forecast Hutton-style, HRDPS", source: "forecast", map: forecastByDate, getStatus: huttonStatus },
      { label: "Forecast Smith-style, HRDPS", source: "forecast", map: forecastByDate, getStatus: smithStatus },
      { label: "Forecast favourable hours, HRDPS", source: "forecast", map: forecastByDate, getStatus: favourableStatus },
      { label: "Forecast wetness/rain proxy, HRDPS", source: "forecast", map: forecastByDate, getStatus: wetnessStatus }
    ];

    var legend = ''
      + '<div class="calendar-legend">'
      + '<span class="calendar-low">Low</span>'
      + '<span class="calendar-lowplus">Low+</span>'
      + '<span class="calendar-watch">Watch / near miss</span>'
      + '<span class="calendar-high">High / meets</span>'
      + '<span class="calendar-missing">Insufficient data</span>'
      + '</div>';

    var header = '<tr><th>System</th>' +
      dates.map(function (date) {
        return '<th>' + dateLabel(date) + '</th>';
      }).join("") +
      '</tr>';

    var body = systems.map(function (system) {
      var cells = dates.map(function (date) {
        var row = system.map[date];
        var status = system.getStatus(row);
        var cls = calendarCellClass(status.score);
        var title = calendarCellTitle(system.label, row, status);

        return '<td class="' + cls + '" title="' + title + '">' + status.label + '</td>';
      }).join("");

      var sourceClass = system.source === "forecast"
        ? "calendar-source-forecast"
        : "calendar-source-observed";

      return '<tr><td class="calendar-row-label ' + sourceClass + '">' +
        system.label +
        '</td>' +
        cells +
        '</tr>';
    }).join("");

    return legend +
      '<div class="calendar-wrap"><table class="blight-calendar"><thead>' +
      header +
      '</thead><tbody>' +
      body +
      '</tbody></table></div>' +
      '<p class="calendar-note">Hover over any calendar cell for RH90 hours, favourable hours, wetness/rain proxy, precipitation, and minimum temperature.</p>';
  }

  function overrideRenderBlight(data) {
    injectStyle();

    document.getElementById("springChartSection").style.display = "none";
    document.getElementById("generationChartSection").style.display = "none";
    document.getElementById("blightThreatSection").style.display = "block";

    var observedTimeline = typeof filteredTimeline === "function"
      ? filteredTimeline(data.timeline || [])
      : (data.timeline || []);

    var forecastTimeline =
      data.forecast && Array.isArray(data.forecast.timeline)
        ? data.forecast.timeline
        : [];

    var latestObserved = observedTimeline[observedTimeline.length - 1] || {};
    var observedScore = basicBlightScore(latestObserved);
    var forecastScores = forecastTimeline.map(basicBlightScore);
    var maxForecastScore = Math.max.apply(null, [0].concat(forecastScores));

    var boxClass = maxForecastScore >= 3
      ? "bad"
      : maxForecastScore === 2
        ? "warning"
        : "ok";

    document.getElementById("blightThreatSection").innerHTML =
      '<h4>Late blight threat calendar — observed and HRDPS forecast</h4>' +
      '<div id="blightThreatSummary">' +
        '<div class="' + boxClass + '">' +
          '<strong>Observed latest:</strong> ' + scoreLabel(observedScore) + '<br>' +
          '<strong>HRDPS forecast:</strong> ' + scoreLabel(maxForecastScore) +
          ' (' + fmt(data.forecast && data.forecast.record_count) + ' hourly records)<br>' +
          '<strong>Forecast dates high:</strong> ' +
          (((data.forecast && data.forecast.high_risk_dates) || []).join(", ") || "—") + '<br>' +
          '<strong>Interpretation:</strong> blight is shown as daily weather favourability, not a continuously increasing cumulative index.' +
        '</div>' +
      '</div>' +
      renderBlightCalendar(data);

    document.getElementById("chartNote").textContent =
      "Blight is shown as a calendar-style matrix of observed and HRDPS forecast weather-favourability systems.";
  }

  function overrideRenderDelia(data) {
    if (!window.Chart) {
      document.getElementById("chartNote").textContent =
        "Chart.js did not load. Check CDN access or host Chart.js locally.";
      return;
    }

    var view = document.getElementById("deliaViewSelect").value;
    var timeline = filteredTimeline(data.timeline || []);
    var observations = observationDates(data);

    document.getElementById("springChartSection").style.display =
      view === "both" || view === "spring" ? "block" : "none";

    document.getElementById("generationChartSection").style.display =
      view === "both" || view === "generation" ? "block" : "none";

    document.getElementById("blightThreatSection").style.display = "none";

    var springSeries = timeline.map(function (row, index) {
      return {
        x: index,
        y: Number(row.cumulative_dd_base4c ?? row.cumulative_dd ?? 0)
      };
    });

    var generationSeries = timeline.map(function (row, index) {
      return {
        x: index,
        y: Number(row.cumulative_dd_base43f ?? 0)
      };
    });

    var springCurrentMax = Math.max.apply(null, [0].concat(springSeries.map(function (point) {
      return Number(point.y) || 0;
    })));

    var generationCurrentMax = Math.max.apply(null, [0].concat(generationSeries.map(function (point) {
      return Number(point.y) || 0;
    })));

    var springThresholds = selectVisibleThresholds(
      (data.threshold_reference_lines || []).map(function (threshold) {
        var copy = Object.assign({}, threshold);
        copy.color = COLORS.spring;
        return copy;
      }),
      springCurrentMax
    );

    var generationThresholds = selectVisibleThresholds(
      (data.generation_threshold_reference_lines || []).map(function (threshold) {
        var copy = Object.assign({}, threshold);
        copy.color = COLORS.generation;
        return copy;
      }),
      generationCurrentMax
    );

    if (view === "both" || view === "spring") {
      var springOptions = baseOptions(
        "Cumulative DD base 4°C",
        timeline,
        springThresholds,
        observations
      );

      springOptions.scales.y.suggestedMax = maxYForSeriesAndThresholds(
        springSeries,
        springThresholds
      );

      springChart = new Chart(document.getElementById("springChart"), {
        type: "line",
        data: {
          datasets: [
            {
              label: "Spring emergence DD base 4°C",
              data: springSeries,
              borderColor: COLORS.spring,
              backgroundColor: COLORS.spring,
              pointBackgroundColor: pointColors(timeline, COLORS.spring),
              pointRadius: timeline.map(function (row) {
                return row.has_backfilled_temperature ? 5 : 3;
              }),
              borderWidth: 3,
              tension: 0.15
            }
          ]
        },
        options: springOptions
      });
    }

    if (view === "both" || view === "generation") {
      var generationOptions = baseOptions(
        "Cumulative DD base 43°F / 6.1°C",
        timeline,
        generationThresholds,
        observations
      );

      generationOptions.scales.y.suggestedMax = maxYForSeriesAndThresholds(
        generationSeries,
        generationThresholds
      );

      generationChart = new Chart(document.getElementById("generationChart"), {
        type: "line",
        data: {
          datasets: [
            {
              label: "Generation timing DD base 43°F / 6.1°C",
              data: generationSeries,
              borderColor: COLORS.generation,
              backgroundColor: COLORS.generation,
              pointBackgroundColor: pointColors(timeline, COLORS.generation),
              pointRadius: timeline.map(function (row) {
                return row.has_backfilled_temperature ? 5 : 3;
              }),
              borderWidth: 3,
              tension: 0.15
            }
          ]
        },
        options: generationOptions
      });
    }

    var allGenerationThresholds = (data.generation_threshold_reference_lines || [])
      .map(function (threshold) {
        return (threshold.short_label || threshold.label) + ": " + threshold.dd + " DD43";
      })
      .join("; ");

    document.getElementById("chartNote").textContent =
      "Use mouse wheel or pinch to zoom. Drag to pan. Generation chart shows the next relevant DD43 threshold so the early-season graph remains readable. Generation thresholds: " +
      (allGenerationThresholds || "not available") +
      ".";
  }

  function install() {
    if (typeof renderBlight === "function") {
      renderBlight = overrideRenderBlight;
    }

    if (typeof renderDelia === "function") {
      renderDelia = overrideRenderDelia;
    }

    injectStyle();

    if (typeof currentData !== "undefined" && currentData) {
      renderModel(currentData);
    } else if (typeof loadModel === "function") {
      setTimeout(function () {
        loadModel();
      }, 150);
    }
  }

  install();
})();
'''

Path("static/model_overrides.js").write_text(override_js, encoding="utf-8")
print("Installed static/model_overrides.js")


# ---------------------------------------------------------------------
# 3. Add override script tag to model.html, and templates/model.html if present
# ---------------------------------------------------------------------

lt = chr(60)
gt = chr(62)
tag = f'{lt}script src="/static/model_overrides.js?v=3"{gt}{lt}/script{gt}\n'

targets = [Path("model.html")]

template_model = Path("templates") / "model.html"
if template_model.exists():
    targets.append(template_model)

for html_path in targets:
    s = html_path.read_text(encoding="utf-8")

    # Remove old override script tags.
    s = re.sub(
        r'\s*<script[^>]*model_overrides\.js[^>]*></script>\s*',
        "\n",
        s
    )

    if "</body>" not in s:
        raise SystemExit(f"Could not find </body> in {html_path}")

    s = s.replace("</body>", tag + "</body>", 1)

    html_path.write_text(s, encoding="utf-8")
    print(f"Updated {html_path}")

print("Done.")
```


==========================================================================================
## FILE: install_model_overrides.py
==========================================================================================

```python
from pathlib import Path
import re

STATIC_DIR = Path("static")
STATIC_DIR.mkdir(exist_ok=True)

override_js = r'''
(function () {
  function injectStyle() {
    if (document.getElementById("model-override-style")) return;

    var style = document.createElement("style");
    style.id = "model-override-style";
    style.textContent = `
      .calendar-wrap {
        overflow-x: auto;
        margin-top: 12px;
      }

      .blight-calendar {
        border-collapse: collapse;
        min-width: 900px;
        width: 100%;
        font-size: 13px;
      }

      .blight-calendar th,
      .blight-calendar td {
        border: 1px solid #d9e2ec;
        padding: 6px;
        text-align: center;
        vertical-align: middle;
      }

      .blight-calendar th {
        background: #f0f4f8;
      }

      .calendar-row-label {
        text-align: left !important;
        font-weight: bold;
        min-width: 225px;
        background: #f8fafc;
      }

      .calendar-low {
        background: #e2f4e2;
        color: #205522;
      }

      .calendar-lowplus {
        background: #dbeafe;
        color: #1e40af;
      }

      .calendar-watch {
        background: #fff3bf;
        color: #7c5700;
      }

      .calendar-high {
        background: #ffe2e2;
        color: #9b1c1c;
        font-weight: bold;
      }

      .calendar-missing {
        background: #edf2f7;
        color: #617080;
      }

      .calendar-source-observed {
        border-left: 5px solid #425466;
      }

      .calendar-source-forecast {
        border-left: 5px solid #805ad5;
      }

      .calendar-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin: 10px 0 6px 0;
        font-size: 13px;
      }

      .calendar-legend span {
        display: inline-block;
        padding: 4px 8px;
        border-radius: 12px;
        font-weight: bold;
      }

      .calendar-note {
        color: #617080;
        font-size: 13px;
        margin-top: 8px;
      }
    `;

    document.head.appendChild(style);
  }

  function selectVisibleThresholds(thresholds, currentMax) {
    var sorted = (thresholds || []).slice().sort(function (a, b) {
      return Number(a.dd) - Number(b.dd);
    });

    var visible = [];

    for (var i = 0; i < sorted.length; i++) {
      var dd = Number(sorted[i].dd);
      if (!Number.isFinite(dd)) continue;

      if (dd <= currentMax * 1.15) {
        visible.push(sorted[i]);
      }
    }

    var next = null;

    for (var j = 0; j < sorted.length; j++) {
      if (Number(sorted[j].dd) > currentMax * 1.15) {
        next = sorted[j];
        break;
      }
    }

    if (next && !visible.some(function (item) {
      return Number(item.dd) === Number(next.dd);
    })) {
      visible.push(next);
    }

    return visible;
  }

  function maxYForSeriesAndThresholds(series, thresholds) {
    var maxValue = 1;

    for (var i = 0; i < series.length; i++) {
      var y = Number(series[i].y);
      if (Number.isFinite(y)) maxValue = Math.max(maxValue, y);
    }

    for (var j = 0; j < (thresholds || []).length; j++) {
      var dd = Number(thresholds[j].dd);
      if (Number.isFinite(dd)) maxValue = Math.max(maxValue, dd);
    }

    return Math.ceil(maxValue * 1.1);
  }

  function dateLabel(dateText) {
    if (!dateText) return "—";
    return String(dateText).slice(5);
  }

  function byDateMap(timeline) {
    var map = {};

    for (var i = 0; i < (timeline || []).length; i++) {
      var row = timeline[i];
      if (row.date) map[row.date] = row;
    }

    return map;
  }

  function uniqueDates(observedTimeline, forecastTimeline) {
    var dates = [];

    function addDate(row) {
      if (row && row.date && dates.indexOf(row.date) === -1) {
        dates.push(row.date);
      }
    }

    (observedTimeline || []).forEach(addDate);
    (forecastTimeline || []).forEach(addDate);

    return dates.sort();
  }

  function scoreLabel(score) {
    if (score === null || score === undefined) return "No data";
    if (score >= 3) return "High";
    if (score === 2) return "Watch";
    if (score === 1) return "Low+";
    return "Low";
  }

  function calendarCellClass(score) {
    if (score === null || score === undefined) return "calendar-missing";
    if (score >= 3) return "calendar-high";
    if (score === 2) return "calendar-watch";
    if (score === 1) return "calendar-lowplus";
    return "calendar-low";
  }

  function basicBlightScore(row) {
    if (!row) return 0;

    var numericScore = Number(row.risk_score ?? row.risk_index ?? row.daily_favourability ?? 0);
    var rh90 = Number(row.rh90_hours ?? 0);
    var wet = Number(row.wet_hours_proxy ?? 0);
    var favourable = Number(row.favourable_hours ?? 0);
    var level = String(row.risk_level || row.risk || "").toLowerCase();

    var smithLike = String(
      row.full_smith_period ??
      row.two_day_smith_like_period ??
      row.smith_period_day ??
      ""
    ).toLowerCase() === "true";

    if (
      smithLike ||
      level.indexOf("high") >= 0 ||
      numericScore >= 8 ||
      favourable >= 11 ||
      rh90 >= 11 ||
      wet >= 10
    ) {
      return 3;
    }

    if (
      level.indexOf("watch") >= 0 ||
      level.indexOf("moderate") >= 0 ||
      numericScore >= 4 ||
      favourable >= 6 ||
      rh90 >= 6 ||
      wet >= 6
    ) {
      return 2;
    }

    if (numericScore > 0 || favourable > 0 || rh90 > 0 || wet > 0) {
      return 1;
    }

    return 0;
  }

  function huttonStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var tmin = Number(row.tmin_c ?? row.temperature_min_c);
    var rh90 = Number(row.rh90_hours);

    if (!Number.isFinite(tmin) || !Number.isFinite(rh90)) {
      return { score: null, label: "Insufficient" };
    }

    if (tmin >= 10 && rh90 >= 6) return { score: 3, label: "Meets" };
    if (tmin >= 9 && rh90 >= 5) return { score: 2, label: "Near miss" };

    return { score: 0, label: "Low" };
  }

  function smithStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var tmin = Number(row.tmin_c ?? row.temperature_min_c);
    var rh90 = Number(row.rh90_hours);

    if (!Number.isFinite(tmin) || !Number.isFinite(rh90)) {
      return { score: null, label: "Insufficient" };
    }

    if (tmin >= 10 && rh90 >= 11) return { score: 3, label: "Meets" };
    if (tmin >= 9 && rh90 >= 8) return { score: 2, label: "Near miss" };

    return { score: 0, label: "Low" };
  }

  function favourableStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var score = basicBlightScore(row);

    if (score >= 3) return { score: 3, label: "High" };
    if (score === 2) return { score: 2, label: "Watch" };
    if (score === 1) return { score: 1, label: "Low+" };

    return { score: 0, label: "Low" };
  }

  function wetnessStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var wet = Number(row.wet_hours_proxy ?? 0);
    var precip = Number(row.precip_total_mm ?? 0);

    if (!Number.isFinite(wet) && !Number.isFinite(precip)) {
      return { score: null, label: "Insufficient" };
    }

    if (wet >= 10 || precip >= 5) return { score: 3, label: "Wet" };
    if (wet >= 6 || precip >= 1) return { score: 2, label: "Moist" };
    if (wet > 0 || precip > 0) return { score: 1, label: "Trace" };

    return { score: 0, label: "Dry" };
  }

  function calendarCellTitle(systemName, row, status) {
    if (!row) return systemName + ": no data";

    return [
      systemName,
      "status=" + status.label,
      "risk_score=" + (row.risk_score ?? "—"),
      "RH90h=" + (row.rh90_hours ?? "—"),
      "fav_h=" + (row.favourable_hours ?? "—"),
      "wet_h=" + (row.wet_hours_proxy ?? "—"),
      "precip=" + (row.precip_total_mm ?? "—") + " mm",
      "tmin=" + (row.tmin_c ?? row.temperature_min_c ?? "—")
    ].join(" | ");
  }

  function renderBlightCalendar(data) {
    var observedTimeline = typeof filteredTimeline === "function"
      ? filteredTimeline(data.timeline || [])
      : (data.timeline || []);

    var forecastTimeline =
      data.forecast && Array.isArray(data.forecast.timeline)
        ? data.forecast.timeline
        : [];

    var dates = uniqueDates(observedTimeline, forecastTimeline);
    var observedByDate = byDateMap(observedTimeline);
    var forecastByDate = byDateMap(forecastTimeline);

    var systems = [
      { label: "Observed Hutton-style", source: "observed", map: observedByDate, getStatus: huttonStatus },
      { label: "Observed Smith-style", source: "observed", map: observedByDate, getStatus: smithStatus },
      { label: "Observed favourable hours", source: "observed", map: observedByDate, getStatus: favourableStatus },
      { label: "Observed wetness/rain proxy", source: "observed", map: observedByDate, getStatus: wetnessStatus },
      { label: "Forecast Hutton-style, HRDPS", source: "forecast", map: forecastByDate, getStatus: huttonStatus },
      { label: "Forecast Smith-style, HRDPS", source: "forecast", map: forecastByDate, getStatus: smithStatus },
      { label: "Forecast favourable hours, HRDPS", source: "forecast", map: forecastByDate, getStatus: favourableStatus },
      { label: "Forecast wetness/rain proxy, HRDPS", source: "forecast", map: forecastByDate, getStatus: wetnessStatus }
    ];

    var legend = ''
      + '<div class="calendar-legend">'
      + '<span class="calendar-low">Low</span>'
      + '<span class="calendar-lowplus">Low+</span>'
      + '<span class="calendar-watch">Watch / near miss</span>'
      + '<span class="calendar-high">High / meets</span>'
      + '<span class="calendar-missing">Insufficient data</span>'
      + '</div>';

    var header = '<tr><th>System</th>' +
      dates.map(function (date) {
        return '<th>' + dateLabel(date) + '</th>';
      }).join("") +
      '</tr>';

    var body = systems.map(function (system) {
      var cells = dates.map(function (date) {
        var row = system.map[date];
        var status = system.getStatus(row);
        var cls = calendarCellClass(status.score);
        var title = calendarCellTitle(system.label, row, status);

        return '<td class="' + cls + '" title="' + title + '">' + status.label + '</td>';
      }).join("");

      var sourceClass = system.source === "forecast"
        ? "calendar-source-forecast"
        : "calendar-source-observed";

      return '<tr><td class="calendar-row-label ' + sourceClass + '">' +
        system.label +
        '</td>' +
        cells +
        '</tr>';
    }).join("");

    return legend +
      '<div class="calendar-wrap"><table class="blight-calendar"><thead>' +
      header +
      '</thead><tbody>' +
      body +
      '</tbody></table></div>' +
      '<p class="calendar-note">Hover over any calendar cell for RH90 hours, favourable hours, wetness/rain proxy, precipitation, and minimum temperature.</p>';
  }

  function overrideRenderBlight(data) {
    injectStyle();

    document.getElementById("springChartSection").style.display = "none";
    document.getElementById("generationChartSection").style.display = "none";
    document.getElementById("blightThreatSection").style.display = "block";

    var observedTimeline = typeof filteredTimeline === "function"
      ? filteredTimeline(data.timeline || [])
      : (data.timeline || []);

    var forecastTimeline =
      data.forecast && Array.isArray(data.forecast.timeline)
        ? data.forecast.timeline
        : [];

    var latestObserved = observedTimeline[observedTimeline.length - 1] || {};
    var observedScore = basicBlightScore(latestObserved);
    var forecastScores = forecastTimeline.map(basicBlightScore);
    var maxForecastScore = Math.max.apply(null, [0].concat(forecastScores));

    var boxClass = maxForecastScore >= 3
      ? "bad"
      : maxForecastScore === 2
        ? "warning"
        : "ok";

    document.getElementById("blightThreatSection").innerHTML =
      '<h4>Late blight threat calendar — observed and HRDPS forecast</h4>' +
      '<div id="blightThreatSummary">' +
        '<div class="' + boxClass + '">' +
          '<strong>Observed latest:</strong> ' + scoreLabel(observedScore) + '<br>' +
          '<strong>HRDPS forecast:</strong> ' + scoreLabel(maxForecastScore) +
          ' (' + fmt(data.forecast && data.forecast.record_count) + ' hourly records)<br>' +
          '<strong>Forecast dates high:</strong> ' +
          (((data.forecast && data.forecast.high_risk_dates) || []).join(", ") || "—") + '<br>' +
          '<strong>Interpretation:</strong> blight is shown as daily weather favourability, not a continuously increasing cumulative index.' +
        '</div>' +
      '</div>' +
      renderBlightCalendar(data);

    document.getElementById("chartNote").textContent =
      "Blight is shown as a calendar-style matrix of observed and HRDPS forecast weather-favourability systems.";
  }

  function overrideRenderDelia(data) {
    if (!window.Chart) {
      document.getElementById("chartNote").textContent =
        "Chart.js did not load. Check CDN access or host Chart.js locally.";
      return;
    }

    var view = document.getElementById("deliaViewSelect").value;
    var timeline = filteredTimeline(data.timeline || []);
    var observations = observationDates(data);

    document.getElementById("springChartSection").style.display =
      view === "both" || view === "spring" ? "block" : "none";

    document.getElementById("generationChartSection").style.display =
      view === "both" || view === "generation" ? "block" : "none";

    document.getElementById("blightThreatSection").style.display = "none";

    var springSeries = timeline.map(function (row, index) {
      return {
        x: index,
        y: Number(row.cumulative_dd_base4c ?? row.cumulative_dd ?? 0)
      };
    });

    var generationSeries = timeline.map(function (row, index) {
      return {
        x: index,
        y: Number(row.cumulative_dd_base43f ?? 0)
      };
    });

    var springCurrentMax = Math.max.apply(null, [0].concat(springSeries.map(function (point) {
      return Number(point.y) || 0;
    })));

    var generationCurrentMax = Math.max.apply(null, [0].concat(generationSeries.map(function (point) {
      return Number(point.y) || 0;
    })));

    var springThresholds = selectVisibleThresholds(
      (data.threshold_reference_lines || []).map(function (threshold) {
        var copy = Object.assign({}, threshold);
        copy.color = COLORS.spring;
        return copy;
      }),
      springCurrentMax
    );

    var generationThresholds = selectVisibleThresholds(
      (data.generation_threshold_reference_lines || []).map(function (threshold) {
        var copy = Object.assign({}, threshold);
        copy.color = COLORS.generation;
        return copy;
      }),
      generationCurrentMax
    );

    if (view === "both" || view === "spring") {
      var springOptions = baseOptions(
        "Cumulative DD base 4°C",
        timeline,
        springThresholds,
        observations
      );

      springOptions.scales.y.suggestedMax = maxYForSeriesAndThresholds(
        springSeries,
        springThresholds
      );

      springChart = new Chart(document.getElementById("springChart"), {
        type: "line",
        data: {
          datasets: [
            {
              label: "Spring emergence DD base 4°C",
              data: springSeries,
              borderColor: COLORS.spring,
              backgroundColor: COLORS.spring,
              pointBackgroundColor: pointColors(timeline, COLORS.spring),
              pointRadius: timeline.map(function (row) {
                return row.has_backfilled_temperature ? 5 : 3;
              }),
              borderWidth: 3,
              tension: 0.15
            }
          ]
        },
        options: springOptions
      });
    }

    if (view === "both" || view === "generation") {
      var generationOptions = baseOptions(
        "Cumulative DD base 43°F / 6.1°C",
        timeline,
        generationThresholds,
        observations
      );

      generationOptions.scales.y.suggestedMax = maxYForSeriesAndThresholds(
        generationSeries,
        generationThresholds
      );

      generationChart = new Chart(document.getElementById("generationChart"), {
        type: "line",
        data: {
          datasets: [
            {
              label: "Generation timing DD base 43°F / 6.1°C",
              data: generationSeries,
              borderColor: COLORS.generation,
              backgroundColor: COLORS.generation,
              pointBackgroundColor: pointColors(timeline, COLORS.generation),
              pointRadius: timeline.map(function (row) {
                return row.has_backfilled_temperature ? 5 : 3;
              }),
              borderWidth: 3,
              tension: 0.15
            }
          ]
        },
        options: generationOptions
      });
    }

    var allGenerationThresholds = (data.generation_threshold_reference_lines || [])
      .map(function (threshold) {
        return (threshold.short_label || threshold.label) + ": " + threshold.dd + " DD43";
      })
      .join("; ");

    document.getElementById("chartNote").textContent =
      "Use mouse wheel or pinch to zoom. Drag to pan. Generation chart shows the next relevant DD43 threshold so the early-season graph remains readable. Generation thresholds: " +
      (allGenerationThresholds || "not available") +
      ".";
  }

  window.installModelOverrides = function () {
    if (typeof renderBlight === "function") {
      renderBlight = overrideRenderBlight;
    }

    if (typeof renderDelia === "function") {
      renderDelia = overrideRenderDelia;
    }

    injectStyle();

    if (typeof loadModel === "function") {
      setTimeout(function () {
        loadModel();
      }, 150);
    }
  };

  window.installModelOverrides();
})();
'''

STATIC_DIR.joinpath("model_overrides.js").write_text(override_js, encoding="utf-8")

for html_path in [Path("model.html"), Path("templates") / "model.html"]:
    if not html_path.exists():
        continue

    s = html_path.read_text(encoding="utf-8")

    # Remove old duplicate override script tags if present.
    s = re.sub(
        r'\s*/static/model_overrides\.js\?v=\d+script>\s*',
        "\n",
        s
    )
    s = re.sub(
        r'\s*/static/model_overrides\.jsscript>\s*',
        "\n",
        s
    )

    # Add the override file just before </body>.
    tag = '/static/model_overrides.js?v=1script>\n'

    if "</body>" not in s:
        raise SystemExit(f"Could not find </body> in {html_path}")

    s = s.replace("</body>", tag + "</body>", 1)

    html_path.write_text(s, encoding="utf-8")
    print(f"Updated {html_path}")

print("Installed static/model_overrides.js")
```


==========================================================================================
## FILE: restore_model_html.py
==========================================================================================

```python
from pathlib import Path
import html
import re

path = Path("model.html")

if not path.exists():
    raise SystemExit("model.html not found.")

s = path.read_text(encoding="utf-8")

# Decode pasted HTML entities repeatedly.
previous = None
while previous != s:
    previous = s
    s = html.unescape(s)

begin = "/* === BEGIN local override: Delia threshold scaling + blight calendar matrix === */"
end = "/* === END local override === */"
marker = "loadSites()\n  .then(loadModel)"

# Remove corrupted local override block.
if begin in s:
    b = s.index(begin)

    if end in s[b:]:
        e = s.index(end, b) + len(end)
    elif marker in s[b:]:
        e = s.index(marker, b)
    else:
        e = len(s)

    s = s[:b] + "\n" + s[e:]

# Remove any visibly corrupted JavaScript fragments, just in case.
bad_patterns = [
    r"function selectVisibleThreshold\*.*?\n",
    r".*const\*sorted.*?\n",
    r".*f\*r \(const threshold.*?\n",
    r".*conti\*ue.*?\n",
]

for pattern in bad_patterns:
    s = re.sub(pattern, "", s)

# Ensure URL strings use a real ampersand.
s = s.replace("&amp;model=", "&model=")
s = s.replace("&amp;", "&")

# Fix navigation header.
clean_header = """<header>
  <h1>Model Output</h1>
  <nav>
    /Model selection</a>
    /statusStatus</a>
  </nav>
</header>"""

s = re.sub(
    r"<header>.*?</header>",
    clean_header,
    s,
    count=1,
    flags=re.S
)

# Ensure Chart.js script tags are present once.
s = re.sub(r".*cdn\.jsdelivr\.net/npm/chart\.js.*\n?", "", s)
s = re.sub(r".*cdn\.jsdelivr\.net/npm/hammerjs.*\n?", "", s)
s = re.sub(r".*cdn\.jsdelivr\.net/npm/chartjs-plugin-zoom.*\n?", "", s)

script_tags = """<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/hammerjs@2.0.8/hammer.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-zoom@2.2.0/dist/chartjs-plugin-zoom.min.js"></script>
"""

s = re.sub(
    r'(<meta name="viewport" content="width=device-width, initial-scale=1">\s*)',
    r'\1\n' + script_tags + "\n",
    s,
    count=1
)

path.write_text(s, encoding="utf-8")

templates_path = Path("templates") / "model.html"
if templates_path.parent.exists():
    templates_path.write_text(s, encoding="utf-8")
    print("Also wrote templates/model.html")

print("Restored model.html by removing corrupted override block.")
print("BEGIN override still present:", begin in s)
print("Unexpected star fragment present:", "selectVisibleThreshold*" in s)
print("api/sites present:", "/api/sites" in s)
print("api/model present:", "/api/model" in s)
print("Chart.js present:", "chart.umd.min.js" in s)
```


==========================================================================================
## FILE: repair_model_js.py
==========================================================================================

**MISSING FILE:** `repair_model_js.py`


==========================================================================================
## FILE: deep_clean_model_html.py
==========================================================================================

**MISSING FILE:** `deep_clean_model_html.py`


==========================================================================================
## FILE: fix_model_html.py
==========================================================================================

**MISSING FILE:** `fix_model_html.py`


==========================================================================================
## FILE: replace_corrupt_override.py
==========================================================================================

**MISSING FILE:** `replace_corrupt_override.py`


==========================================================================================
## FILE: fix_unexpected_star.py
==========================================================================================

**MISSING FILE:** `fix_unexpected_star.py`
