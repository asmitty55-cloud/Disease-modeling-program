import json
from datetime import datetime

import pytest

import observation_engine as oe


def test_parse_date_various_formats():
    assert oe.parse_date("2026-09-08") == datetime(2026, 9, 8).date()
    assert oe.parse_date("2026/09/08") == datetime(2026, 9, 8).date()
    assert oe.parse_date("2026-09-08T15:30:00") == datetime(2026, 9, 8).date()
    assert oe.parse_date(None) is None
    assert oe.parse_date("not-a-date") is None


def test_load_field_observations_list_and_dict(tmp_path):
    p_list = tmp_path / "obs_list.json"
    p_list.write_text(json.dumps([{"site_id": "s1"}]), encoding="utf-8")
    assert oe.load_field_observations(str(p_list)) == [{"site_id": "s1"}]

    p_dict = tmp_path / "obs_dict.json"
    p_dict.write_text(json.dumps({"observations": [{"site_id": "s2"}]}), encoding="utf-8")
    assert oe.load_field_observations(str(p_dict)) == [{"site_id": "s2"}]


def test_observations_filtering_and_latest(tmp_path):
    obs = [
        {"site_id": "A", "model": "delia", "date": "2026-04-01", "confirmed": True},
        {"site_id": "A", "model": "delia", "date": "2026-05-01", "confirmed": True},
        {"site_id": "B", "model": "delia", "date": "2026-06-01", "confirmed": True}
    ]
    p = tmp_path / "obs.json"
    p.write_text(json.dumps({"observations": obs}), encoding="utf-8")

    filtered = oe.observations_for(site_id="A", model="delia", path=str(p))
    assert len(filtered) == 2

    latest = oe.latest_confirmed_observation(site_id="A", model="delia", path=str(p))
    assert latest["date"] == "2026-05-01"


def test_apply_field_observations_adds_override_and_warnings(tmp_path):
    obs = [
        {"site_id": "S1", "model": "delia", "date": "2026-05-01", "confirmed": True, "observation_type": "larva_root_damage", "severity": "high", "station_proxy": "proxy1"}
    ]
    p = tmp_path / "obs2.json"
    p.write_text(json.dumps({"observations": obs}), encoding="utf-8")

    model_output = {"model": "delia_radicum", "current_cumulative_dd": 100}

    updated = oe.apply_field_observations(model_output, site_id="S1", model=None, path=str(p))

    assert "field_observation_override" in updated
    fo = updated["field_observation_override"]
    assert fo["active"] is True
    assert updated["risk"] == "confirmed_active_infestation"
    assert "Corrected degree-days" in " ".join(fo["warnings"]) or any("Corrected degree-days" in w for w in fo["warnings"]) 
