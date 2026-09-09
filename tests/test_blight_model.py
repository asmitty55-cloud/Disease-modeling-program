import json
from datetime import date, datetime, timedelta

import blight_model as bm


def build_hourly_rows(day, *, temp_c=15.0, rh=95.0, dewpoint_c=14.0, precip_mm=0.0, weather="", hours=24):
    base = datetime.combine(day, datetime.min.time())
    rows = []
    for hour_index in range(hours):
        row_dt = base + timedelta(hours=hour_index)
        rows.append(
            {
                "date": day.isoformat(),
                "datetime": row_dt.isoformat(),
                "temp_c": temp_c,
                "rh": rh,
                "dewpoint_c": dewpoint_c,
                "precip_mm": precip_mm,
                "weather": weather,
            }
        )
    return rows


def test_build_blight_model_empty_weather_returns_unavailable(tmp_path):
    output_path = tmp_path / "empty_blight.json"

    result = bm.build_blight_model("station_empty", weather=[], output_path=str(output_path))

    assert result["station_id"] == "station_empty"
    assert result["status"] == "unavailable"
    assert result["risk"] == "unavailable"
    assert result["timeline"] == []
    assert result["advisory"] == "No valid weather data available for blight model."
    assert output_path.exists()


def test_build_blight_model_minimal_valid_dataset_creates_watch_status(tmp_path):
    weather = build_hourly_rows(date(2026, 7, 10), hours=18)
    output_path = tmp_path / "minimal_blight.json"

    result = bm.build_blight_model("station_min", weather=weather, output_path=str(output_path))

    assert result["status"] == "watch"
    assert result["current_risk_index"] >= 5
    assert result["timeline"][0]["risk_level"] == "watch"
    assert result["timeline"][0]["smith_day"] is True
    assert output_path.exists()


def test_build_blight_model_threshold_trigger_full_smith_period(tmp_path):
    day1 = build_hourly_rows(date(2026, 7, 11), hours=18)
    day2 = build_hourly_rows(date(2026, 7, 12), hours=18)

    result = bm.build_blight_model("station_threshold", weather=day1 + day2, output_path=str(tmp_path / "threshold.json"))

    latest = result["timeline"][-1]
    assert latest["full_smith_period"] is True
    assert latest["risk_level"] == "high"
    assert result["status"] == "high"


def test_build_blight_model_handles_missing_temperature_values(tmp_path):
    rows = []
    base_day = date(2026, 7, 13)
    for hour_index in range(18):
        temp = 15.0 if hour_index % 2 == 0 else None
        rows.append(
            {
                "date": base_day.isoformat(),
                "datetime": (datetime.combine(base_day, datetime.min.time()) + timedelta(hours=hour_index)).isoformat(),
                "temp_c": temp,
                "rh": 95.0,
                "dewpoint_c": 14.0,
                "precip_mm": 0.0,
                "weather": "fog",
            }
        )

    result = bm.build_blight_model("station_missing_temp", weather=rows, output_path=str(tmp_path / "missing_temp.json"))

    assert result["timeline"][0]["valid_hour_count"] == 9
    assert result["timeline"][0]["risk_level"] in {"watch", "low_watch"}
    assert result["status"] in {"watch", "low_watch"}


def test_build_blight_model_handles_missing_humidity_values(tmp_path):
    rows = []
    base_day = date(2026, 7, 14)
    for hour_index in range(18):
        rh = 95.0 if hour_index % 2 == 0 else None
        rows.append(
            {
                "date": base_day.isoformat(),
                "datetime": (datetime.combine(base_day, datetime.min.time()) + timedelta(hours=hour_index)).isoformat(),
                "temp_c": 15.0,
                "rh": rh,
                "dewpoint_c": 14.0,
                "precip_mm": 0.0,
                "weather": "",
            }
        )

    result = bm.build_blight_model("station_missing_rh", weather=rows, output_path=str(tmp_path / "missing_rh.json"))

    assert result["timeline"][0]["rh90_hours"] == 9
    assert result["timeline"][0]["valid_hour_count"] == 9
    assert result["status"] in {"watch", "low_watch", "low"}


def test_build_blight_model_handles_forecast_extended_inputs(tmp_path):
    weather = build_hourly_rows(date(2026, 7, 15), hours=12) + build_hourly_rows(date(2026, 7, 16), hours=12)

    result = bm.build_blight_model("station_forecast", weather=weather, output_path=str(tmp_path / "forecast_ext.json"))

    assert len(result["timeline"]) == 2
    assert result["timeline"][0]["date"] == "2026-07-15"
    assert result["timeline"][1]["date"] == "2026-07-16"
    assert result["status"] in {"watch", "high", "low_watch"}


def test_build_blight_model_generates_metadata_and_saves_json(tmp_path):
    weather = build_hourly_rows(date(2026, 7, 17), hours=18)
    output_path = tmp_path / "meta_blight.json"

    result = bm.build_blight_model("station_meta", weather=weather, output_path=str(output_path))

    assert result["model"] == "blight"
    assert result["model_version"] == bm.MODEL_VERSION
    assert result["common_name"] == "Potato late blight"
    assert result["thresholds"]["rh_wet_threshold_percent"] == bm.RH_WET_THRESHOLD
    assert "timeline" in result

    with open(output_path, "r", encoding="utf-8") as handle:
        persisted = json.load(handle)
    assert persisted["station_id"] == "station_meta"
    assert persisted["timeline"][0]["risk_level"] == result["timeline"][0]["risk_level"]


def test_build_blight_model_known_output_regression_fixture(tmp_path):
    weather = build_hourly_rows(date(2026, 7, 18), hours=18, temp_c=15.0, rh=95.0, dewpoint_c=14.0, precip_mm=0.0, weather="fog")

    result = bm.build_blight_model("station_regression", weather=weather, output_path=str(tmp_path / "regression.json"))

    assert result["status"] == "watch"
    assert result["current_risk_index"] == 9.0
    assert result["timeline"][0]["tavg_c"] == 15.0
    assert result["timeline"][0]["rh90_hours"] == 18
    assert result["timeline"][0]["wetness_methods"]["rh90"] == 18
    assert result["thresholds"]["smith_rh_hours"] == bm.SMITH_RH_HOURS
