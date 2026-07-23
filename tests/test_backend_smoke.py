import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import backend
from backend import run_target_models

FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


@pytest.fixture
def isolated_output_dirs(tmp_path, monkeypatch):
    models_dir = tmp_path / "models"
    weather_dir = tmp_path / "weather"
    models_dir.mkdir(exist_ok=True)
    weather_dir.mkdir(exist_ok=True)

    monkeypatch.setattr(backend, "MODEL_DIR", str(models_dir))
    monkeypatch.setattr(backend, "WEATHER_DIR", str(weather_dir))
    monkeypatch.setattr(backend, "load_weather_stations", lambda: load_fixture_stations())
    monkeypatch.setattr(backend, "load_production_sites", lambda: [])
    monkeypatch.setattr(backend, "load_seasonal_weather_for_station", lambda station_id, stations_file="stations.json", allow_download=True: build_fixture_weather_payload())
    monkeypatch.setattr(backend, "load_or_update_current_weather", lambda station_id, weather_cache=None: build_fixture_weather_payload())

    return tmp_path


def load_fixture_stations():
    with open(os.path.join(FIXTURE_DIR, "stations.json"), "r", encoding="utf-8") as handle:
        return json.load(handle)


def build_fixture_weather_payload():
    return {
        "station": {"id": "fixture_station"},
        "hourly": [
            {"datetime": "2024-01-01T00:00", "temp_c": 1.0, "rh": 80.0, "filled": False, "quality_flags": []},
            {"datetime": "2024-01-01T01:00", "temp_c": 2.0, "rh": 81.0, "filled": False, "quality_flags": []},
        ],
        "data_quality": {"notes": []},
    }


def test_backend_smoke_generates_outputs(isolated_output_dirs):
    result = run_target_models("fixture_station", allow_download=False)

    assert result["status"] == "ok"
    assert os.path.exists(os.path.join(str(isolated_output_dirs / "models"), "fixture_station", "delia.json"))
    assert os.path.exists(os.path.join(str(isolated_output_dirs / "models"), "fixture_station", "blight.json"))
