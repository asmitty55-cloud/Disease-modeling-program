import argparse
import os
from datetime import datetime

from config.model_defaults import (
    DEFAULT_CANDIDATE_RADIUS_KM,
    DEFAULT_PRIMARY_RADIUS_KM,
    DEFAULT_SUPPLEMENTARY_RADIUS_KM,
    MIN_CURRENT_TEMP_RH_RECORDS_BLIGHT,
    MIN_CURRENT_TEMP_RECORDS_DELIA,
    PRIMARY_SCORE,
    SUPPLEMENTARY_SCORE,
)
from config.paths import STATION_DIR_STR, STATIONS_FILE
from utils.json_utils import load_json, save_json
from utils.logging_utils import get_logger
from utils.path_utils import ensure_directory, resolve_path

from weather_engine import (
    load_stations,
    download_station_year,
    validate_raw_csv,
    find_station_csv,
    station_raw_dir,
    station_csv_candidates
)


STATION_DIR = STATION_DIR_STR
logger = get_logger("station_manager")

VALIDATION_FILE = os.path.join(STATION_DIR, "station_validation.json")
SCORES_FILE = os.path.join(STATION_DIR, "station_scores.json")
PROPOSED_FILE = os.path.join(STATION_DIR, "stations_proposed.json")


def ensure_dirs():
    ensure_directory(STATION_DIR)


def current_year():
    return datetime.now().year


def safe_value(value, fallback=""):
    if value is None:
        return fallback

    value = str(value).strip()

    if value == "":
        return fallback

    return value


def validation_supports_delia(validation):
    if not validation:
        return False

    return validation.get("usable_temp_records", 0) >= MIN_CURRENT_TEMP_RECORDS_DELIA


def validation_supports_blight(validation):
    if not validation:
        return False

    return validation.get("usable_temp_and_rh_records", 0) >= MIN_CURRENT_TEMP_RH_RECORDS_BLIGHT


def summarized_download_result(download_result):
    validation = download_result.get("validation", {}) or {}

    return {
        "download_status": download_result.get("status"),
        "year": download_result.get("year"),
        "url": download_result.get("url"),
        "path": download_result.get("path"),
        "error": download_result.get("error"),
        "validation_status": validation.get("validation_status"),
        "file_exists": validation.get("file_exists"),
        "file_size_bytes": validation.get("file_size_bytes"),
        "parsed_records": validation.get("parsed_records", 0),
        "usable_temp_records": validation.get("usable_temp_records", 0),
        "usable_rh_records": validation.get("usable_rh_records", 0),
        "usable_temp_and_rh_records": validation.get("usable_temp_and_rh_records", 0),
        "usable_weather_text_records": validation.get("usable_weather_text_records", 0),
        "usable_precip_records": validation.get("usable_precip_records", 0),
        "first_datetime": validation.get("first_datetime"),
        "last_datetime": validation.get("last_datetime"),
        "validation_notes": validation.get("validation_notes", [])
    }


def validate_local_csv(station):
    local_csv = find_station_csv(station)

    if not local_csv:
        return {
            "local_csv_found": False,
            "path": None,
            "validation_status": "missing",
            "parsed_records": 0,
            "usable_temp_records": 0,
            "usable_rh_records": 0,
            "usable_temp_and_rh_records": 0,
            "supports_delia": False,
            "supports_blight": False,
            "notes": ["No local CSV found."]
        }

    validation = validate_raw_csv(local_csv)

    supports_delia = validation_supports_delia(validation)
    supports_blight = validation_supports_blight(validation)

    return {
        "local_csv_found": True,
        "path": local_csv,
        "validation_status": validation.get("validation_status"),
        "file_size_bytes": validation.get("file_size_bytes"),
        "parsed_records": validation.get("parsed_records", 0),
        "usable_temp_records": validation.get("usable_temp_records", 0),
        "usable_rh_records": validation.get("usable_rh_records", 0),
        "usable_temp_and_rh_records": validation.get("usable_temp_and_rh_records", 0),
        "usable_weather_text_records": validation.get("usable_weather_text_records", 0),
        "usable_precip_records": validation.get("usable_precip_records", 0),
        "first_datetime": validation.get("first_datetime"),
        "last_datetime": validation.get("last_datetime"),
        "supports_delia": supports_delia,
        "supports_blight": supports_blight,
        "notes": validation.get("validation_notes", [])
    }


def validate_downloads(station, years_to_test):
    station_id = station.get("id", "unknown")
    logger.info("Validating downloads for station=%s years=%s", station_id, years_to_test)

    if not station.get("climate_id"):
        return [{
            "download_status": "no_climate_id",
            "year": None,
            "url": None,
            "path": None,
            "error": None,
            "validation_status": "no_climate_id",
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
            "validation_notes": ["Station has no climate_id, so automatic ECCC download cannot be tested."]
        }]

    results = []

    for year in years_to_test:
        result = download_station_year(station, year)
        results.append(summarized_download_result(result))

    logger.info("Completed download validation for station=%s results=%s", station_id, len(results))
    return results


def best_current_download(download_results, year):
    current = [
        item for item in download_results
        if item.get("year") == year
    ]

    if not current:
        return None

    # If there are multiple, pick the one with most combined temp/RH records.
    current.sort(
        key=lambda item: (
            item.get("usable_temp_and_rh_records", 0),
            item.get("usable_temp_records", 0),
            item.get("parsed_records", 0)
        ),
        reverse=True
    )

    return current[0]


def best_any_download(download_results):
    valid = [
        item for item in download_results
        if item.get("year") is not None
    ]

    if not valid:
        return None

    valid.sort(
        key=lambda item: (
            item.get("usable_temp_and_rh_records", 0),
            item.get("usable_temp_records", 0),
            item.get("parsed_records", 0)
        ),
        reverse=True
    )

    return valid[0]


def determine_model_support(current_download, local_validation):
    models = []
    potential_models = []

    current_supports_delia = validation_supports_delia(current_download)
    current_supports_blight = validation_supports_blight(current_download)

    local_supports_delia = local_validation.get("supports_delia", False)
    local_supports_blight = local_validation.get("supports_blight", False)

    if current_supports_delia or local_supports_delia:
        models.append("delia")

    if current_supports_blight or local_supports_blight:
        models.append("blight")

    # Potential support means the station produced at least some parseable current data,
    # but not enough to enable production use.
    if current_download:
        if current_download.get("usable_temp_records", 0) > 0:
            potential_models.append("delia")

        if current_download.get("usable_temp_and_rh_records", 0) > 0:
            potential_models.append("blight")

    return sorted(set(models)), sorted(set(potential_models))


def score_station(station, current_download, any_download, local_validation):
    score = 0
    reasons = []

    if station.get("lat") is not None and station.get("lon") is not None:
        score += 10
        reasons.append("+10 coordinates available")

    if station.get("climate_id"):
        score += 10
        reasons.append("+10 climate ID available")

    if station.get("province") or station.get("prov"):
        score += 5
        reasons.append("+5 province code available")
    else:
        # NL is defaulted in weather_engine, but explicit is still better.
        reasons.append("+0 province missing, weather engine defaults to NL")

    if current_download:
        parsed = current_download.get("parsed_records", 0)
        temp = current_download.get("usable_temp_records", 0)
        temp_rh = current_download.get("usable_temp_and_rh_records", 0)

        if parsed > 0:
            score += 10
            reasons.append("+10 current-year file has parseable rows")

        if temp >= MIN_CURRENT_TEMP_RECORDS_DELIA:
            score += 20
            reasons.append("+20 current-year temperature supports Delia/root maggot")

        if temp_rh >= MIN_CURRENT_TEMP_RH_RECORDS_BLIGHT:
            score += 25
            reasons.append("+25 current-year temperature/RH supports blight")

        if current_download.get("validation_status") == "downloaded_and_usable":
            score += 10
            reasons.append("+10 current-year download validated as usable")

    if local_validation.get("local_csv_found"):
        score += 10
        reasons.append("+10 local CSV found")

    if local_validation.get("supports_delia"):
        score += 10
        reasons.append("+10 local CSV supports Delia/root maggot")

    if local_validation.get("supports_blight"):
        score += 15
        reasons.append("+15 local CSV supports blight")

    if any_download and not current_download:
        if any_download.get("usable_temp_records", 0) > 0:
            score += 5
            reasons.append("+5 historical/downloaded file has some usable temperature")

    return score, reasons


def classify_station(score, supported_models):
    if score >= PRIMARY_SCORE and supported_models:
        return "primary", DEFAULT_PRIMARY_RADIUS_KM

    if score >= SUPPLEMENTARY_SCORE and supported_models:
        return "supplementary", DEFAULT_SUPPLEMENTARY_RADIUS_KM

    return "candidate", DEFAULT_CANDIDATE_RADIUS_KM


def determine_update_enabled(station, supported_models, auto_enable_valid, disable_invalid):
    current_value = station.get("update_enabled", False)

    if auto_enable_valid and supported_models:
        return True

    if disable_invalid and not supported_models:
        return False

    return current_value


def validation_status_text(current_download, local_validation, supported_models):
    if supported_models:
        if current_download and current_download.get("usable_temp_records", 0) > 0:
            return "validated_current_weather"

        if local_validation.get("local_csv_found"):
            return "validated_local_csv"

    if current_download:
        return current_download.get("validation_status", "not_validated")

    if local_validation.get("local_csv_found"):
        return local_validation.get("validation_status", "local_csv_checked")

    return "not_validated"


def validate_station(station, years_to_test, auto_enable_valid=False, disable_invalid=False):
    station_id = station.get("id", "")
    logger.info("Starting station validation for %s", station_id)

    download_results = validate_downloads(station, years_to_test)
    local_validation = validate_local_csv(station)

    year = current_year()
    current_download = best_current_download(download_results, year)
    any_download = best_any_download(download_results)

    supported_models, potential_models = determine_model_support(
        current_download=current_download,
        local_validation=local_validation
    )

    score, reasons = score_station(
        station=station,
        current_download=current_download,
        any_download=any_download,
        local_validation=local_validation
    )

    recommended_role, recommended_radius = classify_station(score, supported_models)

    proposed = dict(station)

    proposed["validation_score"] = score
    proposed["validation_status"] = validation_status_text(current_download, local_validation, supported_models)
    proposed["validation_last_run"] = datetime.now().isoformat(timespec="seconds")
    proposed["models_supported"] = supported_models
    proposed["potential_models_supported"] = potential_models
    proposed["role"] = recommended_role
    proposed["radius_km"] = recommended_radius
    proposed["update_enabled"] = determine_update_enabled(
        station=station,
        supported_models=supported_models,
        auto_enable_valid=auto_enable_valid,
        disable_invalid=disable_invalid
    )

    if not proposed.get("province"):
        proposed["province"] = "NL"

    if supported_models:
        proposed["status"] = "validated_current_or_local_weather"
    elif potential_models:
        proposed["status"] = "partial_weather_not_enabled"
    elif station.get("climate_id"):
        proposed["status"] = "downloaded_but_not_usable"
    else:
        proposed["status"] = "missing_climate_id"

    notes = []

    if supported_models:
        notes.append("Station has enough usable weather data for: " + ", ".join(supported_models))
    else:
        notes.append("Station does not currently meet model weather requirements.")

    if current_download:
        notes.append(
            "Current-year validation: "
            + str(current_download.get("validation_status"))
            + "; parsed="
            + str(current_download.get("parsed_records", 0))
            + "; temp="
            + str(current_download.get("usable_temp_records", 0))
            + "; temp_rh="
            + str(current_download.get("usable_temp_and_rh_records", 0))
        )

    if local_validation.get("local_csv_found"):
        notes.append(
            "Local CSV validation: "
            + str(local_validation.get("validation_status"))
            + "; parsed="
            + str(local_validation.get("parsed_records", 0))
        )

    proposed["notes"] = "; ".join(notes)

    validation_record = {
        "station_id": station_id,
        "name": station.get("name", station_id),
        "climate_id": station.get("climate_id", ""),
        "province": proposed.get("province", "NL"),
        "score": score,
        "recommended_role": recommended_role,
        "recommended_radius_km": recommended_radius,
        "supported_models": supported_models,
        "potential_models_supported": potential_models,
        "proposed_update_enabled": proposed["update_enabled"],
        "current_update_enabled": station.get("update_enabled", False),
        "validation_status": proposed["validation_status"],
        "status": proposed["status"],
        "download_results": download_results,
        "local_validation": local_validation,
        "score_reasons": reasons,
        "csv_candidates": station_csv_candidates(station),
        "raw_dir": station_raw_dir(station_id)
    }

    score_record = {
        "station_id": station_id,
        "name": station.get("name", station_id),
        "climate_id": station.get("climate_id", ""),
        "score": score,
        "recommended_role": recommended_role,
        "status": proposed["status"],
        "models_supported": supported_models,
        "potential_models_supported": potential_models,
        "current_year_validation": current_download.get("validation_status") if current_download else None,
        "current_year_parsed_records": current_download.get("parsed_records", 0) if current_download else 0,
        "current_year_temp_records": current_download.get("usable_temp_records", 0) if current_download else 0,
        "current_year_temp_rh_records": current_download.get("usable_temp_and_rh_records", 0) if current_download else 0,
        "local_csv_found": local_validation.get("local_csv_found", False),
        "local_csv_parsed_records": local_validation.get("parsed_records", 0),
        "update_enabled_before": station.get("update_enabled", False),
        "update_enabled_proposed": proposed["update_enabled"],
        "score_reasons": reasons
    }

    logger.info("Completed station validation for %s status=%s score=%s", station_id, proposed.get("status"), score)
    return validation_record, score_record, proposed


def sort_score_records(records):
    return sorted(
        records,
        key=lambda item: (
            -int(item.get("score", 0)),
            item.get("name", "")
        )
    )


def sort_station_records(records):
    return sorted(
        records,
        key=lambda item: (
            item.get("role", "candidate"),
            item.get("name", "")
        )
    )


def print_summary(score_records):
    print("")
    print("Station validation summary")
    print("--------------------------")
    print(f"Stations checked: {len(score_records)}")

    valid = [
        item for item in score_records
        if item.get("models_supported")
    ]

    partial = [
        item for item in score_records
        if not item.get("models_supported")
        and item.get("potential_models_supported")
    ]

    invalid = [
        item for item in score_records
        if not item.get("models_supported")
        and not item.get("potential_models_supported")
    ]

    print(f"Valid for at least one model: {len(valid)}")
    print(f"Partial / potential only: {len(partial)}")
    print(f"Not currently usable: {len(invalid)}")
    print("")

    print("Top validated stations:")
    for item in sort_score_records(score_records)[:15]:
        supported = ",".join(item.get("models_supported", [])) or "none"
        potential = ",".join(item.get("potential_models_supported", [])) or "none"

        print(
            f"  {item.get('score'):>3} | "
            f"{item.get('recommended_role'):<13} | "
            f"{item.get('name')} | "
            f"models={supported} | "
            f"potential={potential} | "
            f"current={item.get('current_year_validation')}"
        )

    print("")


def run_station_validation(
    write_stations=False,
    auto_enable_valid=False,
    disable_invalid=False,
    previous_year=False
):
    ensure_dirs()
    logger.info("Starting station validation batch")

    stations = load_stations()

    if not stations:
        raise RuntimeError("No stations found in stations.json")

    years_to_test = [current_year()]

    if previous_year:
        years_to_test.append(current_year() - 1)

    validation_records = []
    score_records = []
    proposed_stations = []

    for station in stations:
        print(f"Validating station: {station.get('name', station.get('id', 'unknown'))}")

        validation_record, score_record, proposed = validate_station(
            station=station,
            years_to_test=years_to_test,
            auto_enable_valid=auto_enable_valid,
            disable_invalid=disable_invalid
        )

        validation_records.append(validation_record)
        score_records.append(score_record)
        proposed_stations.append(proposed)

    score_records = sort_score_records(score_records)
    proposed_stations = sort_station_records(proposed_stations)

    save_json(VALIDATION_FILE, validation_records)
    save_json(SCORES_FILE, score_records)
    save_json(PROPOSED_FILE, proposed_stations)

    if write_stations:
        save_json(STATIONS_FILE, proposed_stations)

    print_summary(score_records)

    print(f"Wrote: {VALIDATION_FILE}")
    print(f"Wrote: {SCORES_FILE}")
    print(f"Wrote: {PROPOSED_FILE}")

    if write_stations:
        print(f"Updated: {STATIONS_FILE}")
    else:
        print("Did not overwrite stations.json.")
        print("Review stations_proposed.json first.")
        print("To overwrite stations.json, rerun with --write-stations.")

    logger.info("Completed station validation batch stations_checked=%s", len(stations))

    return {
        "stations_checked": len(stations),
        "validation_file": VALIDATION_FILE,
        "scores_file": SCORES_FILE,
        "proposed_file": PROPOSED_FILE,
        "stations_written": write_stations
    }


def parse_args():
    parser = argparse.ArgumentParser(
        description="Validate approved/candidate stations by testing real ECCC downloads and local CSV data."
    )

    parser.add_argument(
        "--write-stations",
        action="store_true",
        help="Overwrite stations.json with stations_proposed.json results."
    )

    parser.add_argument(
        "--auto-enable-valid",
        action="store_true",
        help="Set update_enabled=true for stations that validate for at least one model."
    )

    parser.add_argument(
        "--disable-invalid",
        action="store_true",
        help="Set update_enabled=false for stations that do not validate for any model."
    )

    parser.add_argument(
        "--previous-year",
        action="store_true",
        help="Also test the previous year. Useful for stations with current-year gaps."
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    result = run_station_validation(
        write_stations=args.write_stations,
        auto_enable_valid=args.auto_enable_valid,
        disable_invalid=args.disable_invalid,
        previous_year=args.previous_year
    )

    print("")
    print(json.dumps(result, indent=2))