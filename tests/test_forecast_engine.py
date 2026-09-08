import os
import json
from datetime import datetime, timedelta, date

import pytest

import forecast_engine as fe


@pytest.fixture(autouse=True)
def isolate_dirs(tmp_path, monkeypatch):
    monkeypatch.setattr(fe, "FORECAST_DIR", str(tmp_path / "forecast"))
    yield


def write_csv(station_id, rows):
    path = fe.station_forecast_csv_path(station_id)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        # write header from keys
        keys = list(rows[0].keys())
        f.write(",".join(keys) + "\n")
        for r in rows:
            f.write(",".join(str(r.get(k, "")) for k in keys) + "\n")
    return path


def write_json(station_id, payload):
    path = fe.station_forecast_json_path(station_id)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f)
    return path


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%S")


def test_direct_csv_loading_and_normalization():
    station = "s1"
    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    rows = [
        {"datetime": now.strftime("%Y-%m-%d %H:%M"), "temp_c": "5.0", "rh": "60"}
    ]
    write_csv(station, rows)

    records = fe.load_station_forecast(station)

    assert len(records) == 1
    rec = records[0]
    assert rec["station_id"] == station
    assert rec["temp_c"] == 5.0
    assert rec["rh"] == 60.0
    assert rec["type"] == "forecast"


def test_missing_forecast_returns_empty():
    station = "no_such"
    records = fe.load_station_forecast(station)
    assert records == []


def test_json_and_csv_merge_prefers_more_complete():
    station = "s2"
    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    dt_str = now.strftime("%Y-%m-%dT%H:%M:%S")

    # CSV has only temp
    csv_rows = [{"datetime": dt_str, "temp_c": "2.0"}]
    write_csv(station, csv_rows)

    # JSON has temp and rh => should be preferred
    json_payload = {"hourly": [{"datetime": dt_str, "temp_c": 2.0, "rh": 55}]}
    write_json(station, json_payload)

    records = fe.load_station_forecast(station)
    assert len(records) == 1
    rec = records[0]
    assert rec["rh"] == 55


def test_forecast_json_parsing_normalizes_fields():
    station = "s3"
    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    dt = now.strftime("%Y-%m-%dT%H:%M:%S")
    payload = {"hourly": [{"datetime": dt, "temp_c": "7.5", "precip_probability_percent": "20"}]}
    write_json(station, payload)

    records = fe.load_station_forecast(station)
    assert records[0]["temp_c"] == 7.5
    assert records[0]["precip_probability_percent"] == 20.0


def test_no_stale_filtering_observed_as_edge_case():
    station = "s4"
    old_dt = (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%S")
    payload = {"hourly": [{"datetime": old_dt, "temp_c": "0"}]}
    write_json(station, payload)

    records = fe.load_station_forecast(station)
    # The engine currently does not filter stale forecasts; it should return the old record
    assert len(records) == 1
    # normalize seconds to minute precision to match load normalization
    rec_dt = datetime.fromisoformat(records[0]["datetime"]) 
    old_dt_parsed = datetime.fromisoformat(old_dt)
    old_dt_parsed = old_dt_parsed.replace(second=0, microsecond=0)
    assert rec_dt == old_dt_parsed
