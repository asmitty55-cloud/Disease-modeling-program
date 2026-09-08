import os
import json
from datetime import datetime

import pytest

import forecast_projection as fp


def test_as_float_and_grouping():
    assert fp.as_float(None) is None
    assert fp.as_float("3.5") == 3.5
    assert fp.as_float("bad") is None

    records = [
        {"date": "2026-09-10", "value": 1},
        {"date": "2026-09-11", "value": 2},
        {"date": "2026-09-10", "value": 3}
    ]
    grouped = fp.group_by_day(records)
    assert len(grouped) == 2
    assert len(grouped["2026-09-10"]) == 2


def test_build_delia_forecast_projects_threshold():
    model_output = {"current_cumulative_dd": 190}
    # two hourly records for same day with temps that push over 200
    forecast_records = [
        {"date": "2026-09-10", "datetime": "2026-09-10T00:00", "temp_c": "19"},
        {"date": "2026-09-10", "datetime": "2026-09-10T01:00", "temp_c": "20"}
    ]

    result = fp.build_delia_forecast(model_output, forecast_records, crop="cabbage")

    assert result["status"] == "available"
    assert result["model"] == "delia"
    assert result["forecast_type"] == "temperature_dd_projection"
    assert result["next_threshold"]["name"] == "first_generation_monitoring"
    assert result["projected_next_threshold_date"] == "2026-09-10"
    assert result["projected_dd_added"] > 0
    assert result["timeline"]


def test_apply_forecast_to_model_file_creates_forecast(tmp_path):
    path = tmp_path / "delia.json"
    data = {"model": "delia_radicum", "current_cumulative_dd": 0}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)

    forecast_records = [
        {"date": "2026-09-10", "datetime": "2026-09-10T00:00", "temp_c": "10"}
    ]

    updated = fp.apply_forecast_to_model_file(str(path), forecast_records, crop="cabbage")
    assert updated is not None
    assert "forecast" in updated
    assert updated["forecast"]["model"] == "delia"
