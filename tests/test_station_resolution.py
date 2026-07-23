import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import backend
from backend import resolve_target, station_selection_for_target

FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


def test_resolve_target_for_valid_station(monkeypatch):
    with open(os.path.join(FIXTURE_DIR, "stations.json"), "r", encoding="utf-8") as handle:
        stations = json.load(handle)
    monkeypatch.setattr(backend, "load_weather_stations", lambda: stations)
    monkeypatch.setattr(backend, "load_production_sites", lambda: [])

    target = resolve_target("fixture_station")

    assert target["type"] == "weather_station"
    assert target["output_id"] == "fixture_station"


def test_resolve_target_for_valid_site(monkeypatch):
    with open(os.path.join(FIXTURE_DIR, "production_sites.json"), "r", encoding="utf-8") as handle:
        sites = json.load(handle)
    monkeypatch.setattr(backend, "load_production_sites", lambda: sites)
    monkeypatch.setattr(backend, "load_weather_stations", lambda: [])

    target = resolve_target("springdale")

    assert target["type"] == "production_site"
    assert target["output_id"] == "springdale"


def test_station_selection_for_disabled_station(monkeypatch):
    with open(os.path.join(FIXTURE_DIR, "stations.json"), "r", encoding="utf-8") as handle:
        stations = json.load(handle)
    monkeypatch.setattr(backend, "load_weather_stations", lambda: stations)
    monkeypatch.setattr(backend, "load_production_sites", lambda: [])

    target = resolve_target("disabled_station")
    selection = station_selection_for_target(target, "delia")

    assert selection["status"] == "ok"
    assert selection["selected_station_id"] == "disabled_station"


def test_invalid_target_id_raises(monkeypatch):
    monkeypatch.setattr(backend, "load_weather_stations", lambda: [])
    monkeypatch.setattr(backend, "load_production_sites", lambda: [])

    try:
        resolve_target("not_a_real_target")
    except ValueError as exc:
        assert "Unknown station/site id" in str(exc)
    else:
        raise AssertionError("Expected ValueError for invalid target")
