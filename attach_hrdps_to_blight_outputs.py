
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
