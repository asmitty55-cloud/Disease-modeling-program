import argparse
import json
import os

from delia_model import run_delia_model
from weather_engine import run_weather_engine, load_stations
from blight_model import build_blight_model
from forecast_engine import load_station_forecast
from forecast_projection import apply_forecasts_to_station_outputs
from seasonal_weather import load_seasonal_weather_for_station
from model_registry import MODEL_REGISTRY
from model_execution_registry import MODEL_EXECUTION_REGISTRY
from station_registry import STATION_REGISTRY
from network_gapfill import (
    build_gapfilled_temperature_weather_payload,
    date_gapfill_counts,
    resolve_weather_station_for_site
)
from observation_engine import apply_field_observations
from config.paths import MODEL_DIR_STR, PRODUCTION_SITES_FILE, WEATHER_DIR_STR
from utils.json_utils import load_json, save_json, normalize_list
from utils.logging_utils import get_logger
from utils.path_utils import ensure_directory, resolve_path

DATA_DIR = "data"
WEATHER_DIR = WEATHER_DIR_STR
MODEL_DIR = MODEL_DIR_STR
logger = get_logger("backend")

ensure_directory(WEATHER_DIR)
ensure_directory(MODEL_DIR)


def log(message):
    logger.info(message)


def load_weather_stations():
    return STATION_REGISTRY.list_station_dicts()


def load_production_sites():
    return normalize_list(load_json(PRODUCTION_SITES_FILE, default=[]))


def station_by_id(station_id):
    station = STATION_REGISTRY.get(station_id)
    if station:
        return station.to_dict()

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
    return resolve_path(WEATHER_DIR, station_id, "weather.json")


def model_dir(output_id):
    return resolve_path(MODEL_DIR, output_id)


def model_path(output_id, file_name):
    return resolve_path(model_dir(output_id), file_name)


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

    for station in STATION_REGISTRY.list_station_dicts():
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
            "models_supported": site.get("models_supported", list(MODEL_REGISTRY.list_models().keys()))
        }

    station = station_by_id(target_id)

    if station:
        return {
            "output_id": station.get("id"),
            "display_name": station.get("name", station.get("id")),
            "type": "weather_station",
            "site": None,
            "station": station,
            "models_supported": station.get("models_supported", list(MODEL_REGISTRY.list_models().keys()))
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

    logger.info("Starting Delia run for %s", output_id)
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
    logger.info("Completed Delia run for %s", output_id)

    return result


def run_blight_for_target(target, station_selection, output_path, weather_cache):
    output_id = target["output_id"]
    weather_station_id = station_selection.get("selected_station_id")

    logger.info("Starting blight run for %s", output_id)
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
    logger.info("Completed blight run for %s", output_id)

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

    for model_id, definition in MODEL_REGISTRY.list_models().items():
        station_selection = station_selection_by_model.get(model_id)
        if station_selection is None:
            continue

        path = model_path(output_id, definition.output_file)
        data = load_json(path, default=None)

        if not data:
            continue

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

    logger.info("Starting target model run for %s", target_id)

    try:
        target = resolve_target(target_id)
    except ValueError as exc:
        logger.warning("Target resolution failed for %s: %s", target_id, exc)
        return {
            "status": "error",
            "target_id": target_id,
            "error": str(exc)
        }

    output_id = target["output_id"]

    log("")
    log(f"=== Running target: {output_id} ({target['type']}) ===")

    os.makedirs(model_dir(output_id), exist_ok=True)

    registered_model_ids = list(MODEL_REGISTRY.list_models().keys())
    output_paths = {
        "weather": None,
    }
    for model_id in registered_model_ids:
        definition = MODEL_REGISTRY.get(model_id)
        if definition is not None:
            output_paths[model_id] = model_path(output_id, definition.output_file)

    station_selection_by_model = {}
    supported_models = target.get("models_supported", list(registered_model_ids))

    for model_id in registered_model_ids:
        if model_id not in supported_models:
            definition = MODEL_REGISTRY.get(model_id)
            common_name = definition.name if definition else model_id
            write_unavailable_output(
                path=output_paths.get(model_id, model_path(output_id, MODEL_REGISTRY.get(model_id).output_file if MODEL_REGISTRY.get(model_id) else f"{model_id}.json")),
                output_id=output_id,
                model_id=model_id,
                common_name=common_name,
                reason=f"{common_name} model is not configured for this station/site."
            )
            continue

        execution_def = MODEL_EXECUTION_REGISTRY.get(model_id)
        if execution_def is None:
            definition = MODEL_REGISTRY.get(model_id)
            common_name = definition.name if definition else model_id
            write_unavailable_output(
                path=output_paths.get(model_id, model_path(output_id, definition.output_file if definition else f"{model_id}.json")),
                output_id=output_id,
                model_id=model_id,
                common_name=common_name,
                reason=f"Execution registry does not contain a handler for {model_id}."
            )
            continue

        selection = station_selection_for_target(target, model_id)
        station_selection_by_model[model_id] = selection

        log(
            f" {model_id.title()} weather source: "
            f"{selection.get('selected_station_id')} "
            f"({selection.get('distance_km')} km)"
        )

        if model_id == "delia":
            run_delia_for_target(
                target=target,
                station_selection=selection,
                output_path=output_paths[model_id],
                allow_download=allow_download
            )
        elif model_id == "blight":
            run_blight_for_target(
                target=target,
                station_selection=selection,
                output_path=output_paths[model_id],
                weather_cache=weather_cache
            )

    forecast_result = apply_forecast_and_reannotate(
        output_id=output_id,
        output_paths=output_paths,
        target=target,
        station_selection_by_model=station_selection_by_model
    )

    log(f"=== Finished target: {output_id} ===")
    logger.info("Completed target model run for %s", output_id)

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
    logger.info("Starting backend run with station=%s site=%s all_stations=%s all_sites=%s allow_download=%s", station_id, site_id, all_stations, all_sites, allow_download)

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

    try:
        result = run_backend(
            station_id=args.station,
            site_id=args.site,
            all_stations=args.all_stations,
            all_sites=args.all_sites,
            allow_download=not args.no_download
        )

        print("")
        print(json.dumps(result, indent=2))
    except Exception as exc:
        logger.exception("Backend execution failed: %s", exc)
        raise