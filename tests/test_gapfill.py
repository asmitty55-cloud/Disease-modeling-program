import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import network_gapfill
from network_gapfill import build_gapfilled_temperature_records

FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


def write_weather_fixture(path, station_id, values):
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "station": {"id": station_id},
        "hourly": [
            {
                "datetime": dt,
                "temp_c": temp,
                "filled": False,
                "quality_flags": [],
            }
            for dt, temp in values
        ],
    }
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle)


def test_simple_gap_is_filled_using_available_station_data(tmp_path, monkeypatch):
    weather_dir = tmp_path / "weather"
    weather_dir.mkdir()
    monkeypatch.setattr(network_gapfill, "WEATHER_DIR", str(weather_dir))

    write_weather_fixture(
        weather_dir / "donor_station" / "weather.json",
        "donor_station",
        [
            ("2024-01-01T00:00", 1.0),
            ("2024-01-01T01:00", 2.0),
            ("2024-01-01T02:00", 3.0),
        ],
    )

    records = [
        {"datetime": "2024-01-01T00:00", "temp_c": 1.0, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T01:00", "temp_c": None, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T02:00", "temp_c": 3.0, "filled": False, "quality_flags": []},
    ]

    result = build_gapfilled_temperature_records(
        target_station_id="fixture_station",
        records=records,
        stations_file=os.path.join(FIXTURE_DIR, "stations.json"),
        model_id="delia",
        write_report=False,
    )

    filled = [record for record in result["records"] if record.get("filled") is True]
    assert len(filled) == 1
    assert filled[0]["temp_c"] is not None


def test_long_gap_stays_unfilled_when_no_candidate_station_exists(tmp_path, monkeypatch):
    weather_dir = tmp_path / "weather"
    weather_dir.mkdir()
    monkeypatch.setattr(network_gapfill, "WEATHER_DIR", str(weather_dir))

    records = [
        {"datetime": "2024-01-01T00:00", "temp_c": 1.0, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T01:00", "temp_c": None, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T02:00", "temp_c": None, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T03:00", "temp_c": None, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T04:00", "temp_c": 5.0, "filled": False, "quality_flags": []},
    ]

    result = build_gapfilled_temperature_records(
        target_station_id="disabled_station",
        records=records,
        stations_file=os.path.join(FIXTURE_DIR, "stations.json"),
        model_id="delia",
        write_report=False,
    )

    filled = [record for record in result["records"] if record.get("filled") is True]
    assert filled == []


def test_no_candidate_station_leaves_gap_unfilled(tmp_path, monkeypatch):
    weather_dir = tmp_path / "weather"
    weather_dir.mkdir()
    monkeypatch.setattr(network_gapfill, "WEATHER_DIR", str(weather_dir))

    records = [
        {"datetime": "2024-01-01T00:00", "temp_c": 1.0, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T01:00", "temp_c": None, "filled": False, "quality_flags": []},
        {"datetime": "2024-01-01T02:00", "temp_c": 3.0, "filled": False, "quality_flags": []},
    ]

    result = build_gapfilled_temperature_records(
        target_station_id="disabled_station",
        records=records,
        stations_file=os.path.join(FIXTURE_DIR, "stations.json"),
        model_id="delia",
        write_report=False,
    )

    assert result["report"]["status"] == "ok"
    assert result["report"]["filled_temp_hours"] == 0
