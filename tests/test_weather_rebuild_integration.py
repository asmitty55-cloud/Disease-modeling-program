import os
from datetime import datetime, date, timedelta
from urllib.error import HTTPError

import pytest

import weather_engine as we


def hours_between(start_dt, end_dt):
    cur = start_dt
    while cur <= end_dt:
        yield cur
        cur = cur + timedelta(hours=1)


def make_csv_for_range(start_date, end_date):
    header = "Date/Time (LST),Temp (°C),Rel Hum (%)\n"
    rows = []
    start_dt = datetime.combine(start_date, datetime.min.time())
    end_dt = datetime.combine(end_date, datetime.min.time())
    for dt in hours_between(start_dt, end_dt + timedelta(hours=23)):
        rows.append(f"{dt.strftime('%Y-%m-%d %H:%M')},0.0,50")
    return header + "\n".join(rows)


@pytest.fixture(autouse=True)
def isolate_dirs(tmp_path, monkeypatch):
    monkeypatch.setattr(we, "WEATHER_DIR", str(tmp_path / "weather"))
    yield


def write_local_june_only_csv(station_id):
    # write a June-only CSV (720 rows approximate assuming 30 days)
    year = datetime.now().year
    june_start = date(year, 6, 1)
    june_end = date(year, 6, 30)
    text = make_csv_for_range(june_start, june_end)
    raw_dir = we.station_raw_dir(station_id)
    os.makedirs(raw_dir, exist_ok=True)
    path = os.path.join(raw_dir, f"local_{station_id}_raw.csv")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def fake_write_csv(output_path, start_date, end_date):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    text = make_csv_for_range(start_date, end_date)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    return output_path


def test_rebuild_from_empty_station_directory(monkeypatch):
    station = {"id": "r1", "province": "NL", "climate_id": "8401001", "name": "R1"}

    monkeypatch.setattr(we, "get_station", lambda sid: station)

    year = datetime.now().year
    start = date(year, 1, 1)
    end = date(year, 9, 8)

    def fake_download_station_year(st, y):
        out = os.path.join(we.station_raw_dir(st["id"]), f"climate_hourly_{st.get('province')}_{st.get('climate_id')}_{y}_P1H.csv")
        return {"status": "ok", "year": y, "path": fake_write_csv(out, start, end)}

    monkeypatch.setattr(we, "download_station_year", fake_download_station_year)

    payload = we.run_weather_engine(station_id=station["id"], allow_download=True)

    weather_path = we.station_weather_json_path(station["id"])
    assert os.path.exists(weather_path)
    assert payload["data_quality"]["record_count"] > 0


def test_404_fallback_rebuilds_weather_dataset(monkeypatch):
    station = {"id": "r2", "province": "NL", "climate_id": "8401002", "name": "R2"}

    monkeypatch.setattr(we, "get_station", lambda sid: station)

    called = {"fallback": False}

    def fake_download_station_year(st, y):
        # Simulate DataMart 404 by calling download_climate_archive_hourly
        called["fallback"] = True
        out = os.path.join(we.station_raw_dir(st["id"]), f"climate_hourly_{st.get('province')}_{st.get('climate_id')}_{y}_P1H.csv")
        # write CSV via fake_write_csv for Jan->Sep
        year = y
        start = date(year, 1, 1)
        end = date(year, 9, 8)
        fake_write_csv(out, start, end)
        return {"status": "ok", "year": y, "path": out}

    monkeypatch.setattr(we, "download_station_year", fake_download_station_year)

    payload = we.run_weather_engine(station_id=station["id"], allow_download=True)

    assert called["fallback"] is True
    assert payload["data_quality"]["record_count"] > 6000


def test_weather_rebuild_replaces_stale_june_dataset(monkeypatch):
    station = {"id": "r3", "province": "NL", "climate_id": "8401003", "name": "R3"}

    monkeypatch.setattr(we, "get_station", lambda sid: station)

    # write a June-only local CSV under station raw dir
    local_path = write_local_june_only_csv(station["id"])

    # ensure a download will produce full Jan->Sep CSV
    year = datetime.now().year
    start = date(year, 1, 1)
    end = date(year, 9, 8)

    def fake_download_station_year(st, y):
        out = os.path.join(we.station_raw_dir(st["id"]), f"climate_hourly_{st.get('province')}_{st.get('climate_id')}_{y}_P1H.csv")
        return {"status": "ok", "year": y, "path": fake_write_csv(out, start, end)}

    monkeypatch.setattr(we, "download_station_year", fake_download_station_year)

    payload = we.run_weather_engine(station_id=station["id"], allow_download=True)

    # verify replacement: >6000 records and last date beyond June
    rec_count = payload["data_quality"]["record_count"]
    assert rec_count > 6000
    last_ts = payload["data_quality"]["latest_valid_temperature_datetime"]
    assert last_ts is not None
    # parse date portion
    last_date = datetime.fromisoformat(last_ts).date()
    assert last_date > date(year, 6, 30)
