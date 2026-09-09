import json
import os
import sys

import pytest

import backend


@pytest.fixture
def sample_target():
    return {
        "output_id": "station_a",
        "display_name": "Station A",
        "type": "weather_station",
        "site": None,
        "station": {"id": "station_a", "name": "Station A", "models_supported": ["delia", "blight"]},
        "models_supported": ["delia", "blight"],
    }


def test_single_station_run(monkeypatch, sample_target):
    monkeypatch.setattr(backend, "resolve_target", lambda target_id: sample_target)
    monkeypatch.setattr(
        backend,
        "station_selection_for_target",
        lambda target, model_id: {
            "status": "ok",
            "selected_station_id": "station_a",
            "selected_station_name": "Station A",
            "distance_km": 3,
            "model": model_id,
        },
    )
    monkeypatch.setattr(backend, "run_delia_for_target", lambda **kwargs: {"status": "ok"})
    monkeypatch.setattr(backend, "run_blight_for_target", lambda **kwargs: {"status": "ok"})
    monkeypatch.setattr(
        backend,
        "apply_forecast_and_reannotate",
        lambda **kwargs: {"forecast_station_id": "station_a", "forecast_records": 1, "forecast_outputs": {"delia": {"forecast_status": "available"}}},
    )

    result = backend.run_target_models("station_a", weather_cache={}, allow_download=False)

    assert result["status"] == "ok"
    assert result["target_id"] == "station_a"
    assert result["target_type"] == "weather_station"
    assert result["outputs"]["delia"].endswith("delia.json")


def test_all_stations_run(monkeypatch):
    monkeypatch.setattr(backend, "enabled_weather_station_ids", lambda: ["s1", "s2"])
    monkeypatch.setattr(
        backend,
        "run_target_models",
        lambda target_id, weather_cache=None, allow_download=True: {"status": "ok", "target_id": target_id},
    )

    result = backend.run_backend(all_stations=True, allow_download=False)

    assert result["status"] == "ok"
    assert result["mode"] == "all_enabled_weather_stations"
    assert set(result["results"].keys()) == {"s1", "s2"}


def test_invalid_station_returns_error(monkeypatch):
    monkeypatch.setattr(backend, "resolve_target", lambda target_id: (_ for _ in ()).throw(ValueError("Unknown station/site id: nope")))

    result = backend.run_target_models("nope")

    assert result["status"] == "error"
    assert result["target_id"] == "nope"
    assert "Unknown station/site id" in result["error"]


def test_weather_failure_handling(monkeypatch):
    monkeypatch.setattr(backend, "run_weather_engine", lambda station_id: (_ for _ in ()).throw(RuntimeError("weather unavailable")))

    with pytest.raises(RuntimeError, match="weather unavailable"):
        backend.load_or_update_current_weather("station_x", {})


def test_model_failure_handling(monkeypatch, tmp_path):
    output_path = tmp_path / "delia.json"
    monkeypatch.setattr(
        backend,
        "load_seasonal_weather_for_station",
        lambda **kwargs: {"hourly": [], "data_quality": {"seasonal_weather": {}}},
    )
    monkeypatch.setattr(
        backend,
        "build_gapfilled_temperature_weather_payload",
        lambda **kwargs: {"hourly": [], "data_quality": {"delia_temperature_gapfill": {}}},
    )
    monkeypatch.setattr(
        backend,
        "run_delia_model",
        lambda **kwargs: (_ for _ in ()).throw(RuntimeError("delia model failed")),
    )

    with pytest.raises(RuntimeError, match="delia model failed"):
        backend.run_delia_for_target(
            target={"output_id": "station_b", "display_name": "Station B", "type": "weather_station", "site": None},
            station_selection={"status": "ok", "selected_station_id": "station_b"},
            output_path=str(output_path),
            allow_download=False,
        )


def test_missing_output_handling(monkeypatch, tmp_path):
    output_paths = {
        "delia": str(tmp_path / "delia.json"),
        "blight": str(tmp_path / "blight.json"),
    }
    captured = {"saved": []}

    monkeypatch.setattr(backend, "load_station_forecast", lambda forecast_station_id: [{"datetime": "2026-01-01T00:00:00", "temp_c": 5.0, "date": "2026-01-01"}])
    monkeypatch.setattr(backend, "apply_forecasts_to_station_outputs", lambda **kwargs: {"delia": {"forecast_status": "not_available"}})
    monkeypatch.setattr(backend, "load_json", lambda path, default=None: None)
    monkeypatch.setattr(backend, "save_json", lambda path, data: captured.__setitem__("saved", [path, data]))

    result = backend.apply_forecast_and_reannotate(
        output_id="station_c",
        output_paths=output_paths,
        target={"output_id": "station_c", "display_name": "Station C", "type": "weather_station", "site": None},
        station_selection_by_model={"delia": {"selected_station_id": "station_c"}},
    )

    assert result["forecast_station_id"] == "station_c"
    assert result["forecast_records"] == 1
    assert result["forecast_outputs"]["delia"]["forecast_status"] == "not_available"


def test_ok_status_generation_and_output_path_generation():
    assert backend.station_weather_path("station_z").endswith(
        os.path.normpath("data/weather/station_z/weather.json")
    )
    assert backend.model_path("station_z", "delia.json").endswith(
        os.path.normpath("data/models/station_z/delia.json")
    )

    marker = backend.unavailable_model_output(
        output_id="station_z",
        model_id="delia_radicum",
        common_name="Cabbage root maggot",
        reason="No data",
    )
    assert marker["status"] == "unavailable"
    assert marker["model"] == "delia_radicum"


def test_forecast_metadata_inclusion(monkeypatch, tmp_path):
    payload = {"model": "delia_radicum"}
    saved = {}
    monkeypatch.setattr(backend, "load_station_forecast", lambda station_id: [{"datetime": "2026-01-01T00:00:00", "temp_c": 5.0, "date": "2026-01-01"}])
    monkeypatch.setattr(backend, "apply_forecasts_to_station_outputs", lambda **kwargs: {"delia": {"forecast_status": "available", "forecast_records": 1}})
    monkeypatch.setattr(backend, "load_json", lambda path, default=None: payload)
    monkeypatch.setattr(backend, "annotate_identity", lambda model_output, target, station_selection, model_id: {**model_output, "weather_station_id": station_selection.get("selected_station_id")})
    monkeypatch.setattr(backend, "apply_field_observations", lambda model_output, site_id=None, model=None: {**model_output, "field_observations": []})
    monkeypatch.setattr(backend, "save_json", lambda path, data: saved.setdefault("data", data))

    result = backend.apply_forecast_and_reannotate(
        output_id="station_d",
        output_paths={"delia": str(tmp_path / "delia.json"), "blight": str(tmp_path / "blight.json")},
        target={"output_id": "station_d", "display_name": "Station D", "type": "weather_station", "site": None},
        station_selection_by_model={"delia": {"selected_station_id": "station_d"}},
    )

    assert result["forecast_station_id"] == "station_d"
    assert result["forecast_records"] == 1
    assert saved["data"]["weather_station_id"] == "station_d"


def test_cli_argument_validation(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["backend.py", "--station", "station_x", "--site", "springdale", "--no-download"])

    args = backend.parse_args()

    assert args.station == "station_x"
    assert args.site == "springdale"
    assert args.no_download is True
    assert args.all_stations is False
