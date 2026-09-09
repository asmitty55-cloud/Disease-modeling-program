import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import backend
from model_registry import MODEL_REGISTRY
from station_registry import STATION_REGISTRY
from weather_provider_registry import WEATHER_PROVIDER_REGISTRY


def test_backend_station_lookup_uses_station_registry():
    station = backend.station_by_id("deerlake")
    registry_station = STATION_REGISTRY.get("deerlake")

    assert station is not None
    assert station["id"] == "deerlake"
    assert station["name"] == registry_station.name
    assert station["province"] == registry_station.province


def test_registry_metadata_is_authoritative_for_model_and_provider():
    assert MODEL_REGISTRY.get("delia") is not None
    assert MODEL_REGISTRY.get("blight") is not None
    assert WEATHER_PROVIDER_REGISTRY.get("env_canada_datamart") is not None
    assert WEATHER_PROVIDER_REGISTRY.get("env_canada_climate_archive") is not None
