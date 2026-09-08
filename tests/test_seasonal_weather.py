import json
from datetime import datetime, timedelta, date
import os

import pytest

import seasonal_weather as sw
from urllib.error import HTTPError


def hours_between(start_dt, end_dt):
    cur = start_dt
    while cur <= end_dt:
        yield cur
        cur = cur + timedelta(hours=1)


def make_csv_for_range(start_date, end_date, station_id):
    # Use headers that parse_hourly_csv recognizes
    header = "Date/Time (LST),Temp (C),RELATIVE_HUMIDITY\n"
    rows = []
    start_dt = datetime.combine(start_date, datetime.min.time())
    end_dt = datetime.combine(end_date, datetime.min.time())
    for dt in hours_between(start_dt, end_dt + timedelta(hours=23)):
        rows.append(f"{dt.strftime('%Y-%m-%d %H:%M')},0.0,50")
    return header + "\n".join(rows)


@pytest.fixture(autouse=True)
def isolate_dirs(tmp_path, monkeypatch):
    # Redirect weather and seasonal dirs to temp path
    monkeypatch.setattr(sw, "WEATHER_DIR", str(tmp_path / "weather"))
    monkeypatch.setattr(sw, "SEASONAL_DIR", str(tmp_path / "seasonal"))
    yield


@pytest.fixture
def station():
    return {"id": "test_station", "name": "Test Station", "province": "NL", "climate_id": "8400000"}


def write_current_weather(monkeypatch, station_id, hourly_records):
    path = sw.current_weather_path(station_id)
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    payload = {"station_id": station_id, "hourly": hourly_records}
    sw.save_json(path, payload)
    return path


def generate_hourly_records(start_date, end_date, station_id):
    records = []
    start_dt = datetime.combine(start_date, datetime.min.time())
    end_dt = datetime.combine(end_date, datetime.min.time()) + timedelta(hours=23)
    for dt in hours_between(start_dt, end_dt):
        records.append({
            "datetime": dt.strftime("%Y-%m-%dT%H:%M:%S"),
            "temp_c": 0.0,
            "station_id": station_id
        })
    return records


def test_datamart_404_triggers_fallback(monkeypatch, station):
    # Arrange: station present, current weather exists, datamart returns 404
    monkeypatch.setattr(sw, "station_by_id", lambda sid, stations_file=None: station if sid == station["id"] else None)

    today = datetime.now().date()
    start = date(today.year, sw.SEASON_START_MONTH, sw.SEASON_START_DAY)
    # current payload spans season start -> today
    current_records = generate_hourly_records(start, today, station["id"])
    write_current_weather(monkeypatch, station["id"], current_records)

    def raise_404(url, timeout=60):
        raise HTTPError(url, 404, "Not Found", hdrs=None, fp=None)

    monkeypatch.setattr(sw, "download_text", raise_404)

    # Act
    payload = sw.load_seasonal_weather_for_station(station["id"], year=today.year, allow_download=True)

    # Assert
    data = payload["data_quality"]["seasonal_weather"]
    assert data["download_status"] == "failed"
    assert payload["hourly"] == current_records
    assert data["merged_records"] == len(current_records)


def test_cached_complete_no_download(monkeypatch, station):
    # Arrange: create a cached seasonal file that is complete from March 1
    monkeypatch.setattr(sw, "station_by_id", lambda sid, stations_file=None: station if sid == station["id"] else None)
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    today = datetime.now().date()
    # build hourly records covering March1..today
    records = generate_hourly_records(start, today, station["id"])
    cached_payload = {
        "station_id": station["id"],
        "hourly": records,
        "data_quality": {"seasonal_weather": {}}
    }
    # save cached seasonal
    path = sw.seasonal_weather_path(station["id"], year)
    sw.save_json(path, cached_payload)

    # Prevent any download from being attempted
    def fail_if_called(url, timeout=60):
        raise AssertionError("download_text should not be called for a complete cache")

    monkeypatch.setattr(sw, "download_text", fail_if_called)

    # Act
    payload = sw.load_seasonal_weather_for_station(station["id"], year=year, allow_download=True)

    # Assert
    # The cached payload should be returned unchanged and contain our records
    assert payload["hourly"] == records


def test_stale_cache_triggers_download(monkeypatch, station):
    # Arrange: create cached seasonal that is incomplete (starts after March 1)
    monkeypatch.setattr(sw, "station_by_id", lambda sid, stations_file=None: station if sid == station["id"] else None)
    year = datetime.now().year
    start = sw.season_start_for_year(year) + timedelta(days=30)
    today = datetime.now().date()
    records = generate_hourly_records(start, today, station["id"])
    cached_payload = {"station_id": station["id"], "hourly": records, "data_quality": {"seasonal_weather": {}}}
    sw.save_json(sw.seasonal_weather_path(station["id"], year), cached_payload)

    download_called = {"v": False}

    def fake_download(url, timeout=60):
        download_called["v"] = True
        # return a minimal CSV including a March 1 record to simulate success
        start_date = sw.season_start_for_year(year)
        csv = make_csv_for_range(start_date, today, station["id"])
        return csv

    monkeypatch.setattr(sw, "download_text", fake_download)

    # Act
    payload = sw.load_seasonal_weather_for_station(station["id"], year=year, allow_download=True, force_download_if_incomplete=True)

    # Assert
    assert download_called["v"] is True
    assert payload["data_quality"]["seasonal_weather"]["download_status"] == "ok"


def test_empty_station_dir_rebuilds(monkeypatch, station, tmp_path):
    # Arrange: ensure no existing weather/seasonal files
    monkeypatch.setattr(sw, "station_by_id", lambda sid, stations_file=None: station if sid == station["id"] else None)
    year = datetime.now().year
    today = datetime.now().date()

    def fake_download(url, timeout=60):
        # Return a full CSV from season start -> today
        start_date = sw.season_start_for_year(year)
        return make_csv_for_range(start_date, today, station["id"])

    monkeypatch.setattr(sw, "download_text", fake_download)

    # Act
    payload = sw.load_seasonal_weather_for_station(station["id"], year=year, allow_download=True)

    # Assert: seasonal file was created and is complete
    path = sw.seasonal_weather_path(station["id"], year)
    assert os.path.exists(path)
    data = payload["data_quality"]["seasonal_weather"]
    assert data["coverage_complete_from_march_1"] is True
    assert data["seasonal_records_downloaded"] > 0
