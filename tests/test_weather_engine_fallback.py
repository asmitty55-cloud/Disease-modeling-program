import os
import io
from datetime import datetime, date
import urllib.request
from urllib.error import HTTPError, URLError

import pytest

import weather_engine as we


class FakeResponse:
    def __init__(self, data: bytes):
        self._data = data

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def make_archive_html_with_one_day(station_name="S", year=2026, month=1, day=1):
    # minimal table with header and 24 rows matching parse_climate_archive_hourly_html expectations
    header = (
        "<table>"
        "<tr><th>Time</th><th>Temp</th><th>Dew</th><th>RH</th><th>Precip</th><th></th><th>Wind</th><th></th><th></th><th></th><th></th><th>Weather</th></tr>"
    )
    rows = []
    for hour in range(0, 24):
        time_text = f"{hour:02d}:00"
        # create 12+ columns with data in positions expected by parser
        cells = [time_text, "0.0", "0.0", "50", "0.0", "", "5.0", "", "", "", "", "Clear"]
        row_html = "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
        rows.append(row_html)

    return header + "".join(rows) + "</table>"


@pytest.fixture(autouse=True)
def isolate_dirs(tmp_path, monkeypatch):
    monkeypatch.setattr(we, "WEATHER_DIR", str(tmp_path / "weather"))
    yield


def test_datamart_404_triggers_archive_fallback(monkeypatch):
    station = {"id": "s1", "province": "NL", "climate_id": "8400000", "name": "S1"}

    # Make download_url_to_file raise HTTPError 404
    def raise_404(url, output_path):
        raise HTTPError(url, 404, "Not Found", hdrs=None, fp=None)

    called = {"fallback": False}

    def fake_archive(station_arg, year, output_path):
        called["fallback"] = True
        return {"status": "download_failed", "path": output_path}

    monkeypatch.setattr(we, "download_url_to_file", raise_404)
    monkeypatch.setattr(we, "download_climate_archive_hourly", fake_archive)

    res = we.download_station_year(station, datetime.now().year)

    assert called["fallback"] is True
    assert res.get("path") is not None


def test_climate_archive_csv_written_successfully(monkeypatch):
    station = {"id": "s2", "province": "NL", "climate_id": "8400001", "name": "S2"}

    html = make_archive_html_with_one_day()

    def fake_urlopen(request, timeout=10):
        return FakeResponse(html.encode("utf-8"))

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)

    out_path = os.path.join(we.station_raw_dir(station["id"]), "climate_hourly_NL_8400001_2026_P1H.csv")
    res = we.download_climate_archive_hourly(station, 2026, out_path)

    assert os.path.exists(out_path)
    assert res.get("merged_record_count", 0) >= 24
    assert res.get("validation", {}).get("validation_status") in ("downloaded_and_usable", "downloaded_with_temp_only", "downloaded_but_no_combined_temp_rh")


def test_climate_archive_failure_returns_download_failed(monkeypatch):
    station = {"id": "s3", "province": "NL", "climate_id": "8400002", "name": "S3"}

    def raise_err(request, timeout=10):
        raise URLError("network")

    monkeypatch.setattr(urllib.request, "urlopen", raise_err)

    out_path = os.path.join(we.station_raw_dir(station["id"]), "climate_hourly_NL_8400002_2026_P1H.csv")
    res = we.download_climate_archive_hourly(station, 2026, out_path)

    assert res.get("status") == "download_failed"


def test_retry_on_http_500(monkeypatch):
    urlopen_calls = {"n": 0}

    def fake_urlopen(request, timeout=10):
        urlopen_calls["n"] += 1
        if urlopen_calls["n"] < 3:
            raise HTTPError(request.full_url if hasattr(request, 'full_url') else str(request), 500, "Server Error", hdrs=None, fp=None)
        return FakeResponse(b"OK")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(we.time, "sleep", lambda s: None)

    out = os.path.join(we.station_raw_dir("s4"), "f.csv")
    res = we.download_url_to_file("http://example.com/f", out)

    assert os.path.exists(out)
    assert urlopen_calls["n"] >= 3


def test_retry_on_timeout(monkeypatch):
    urlopen_calls = {"n": 0}

    def fake_urlopen(request, timeout=10):
        urlopen_calls["n"] += 1
        if urlopen_calls["n"] < 2:
            raise URLError("timed out")
        return FakeResponse(b"OK")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(we.time, "sleep", lambda s: None)

    out = os.path.join(we.station_raw_dir("s5"), "f.csv")
    res = we.download_url_to_file("http://example.com/f", out)

    assert os.path.exists(out)
    assert urlopen_calls["n"] >= 2


def test_no_retry_on_http_404(monkeypatch):
    def fake_urlopen(request, timeout=10):
        raise HTTPError(request.full_url if hasattr(request, 'full_url') else str(request), 404, "Not Found", hdrs=None, fp=None)

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)

    out = os.path.join(we.station_raw_dir("s6"), "f.csv")
    with pytest.raises(HTTPError):
        we.download_url_to_file("http://example.com/f", out)


def test_raw_downloads_metadata_and_weather_json_created(monkeypatch):
    # Simulate download_station_year writing a CSV and returning ok
    station = {"id": "s7", "province": "NL", "climate_id": "8400007", "name": "S7"}

    def fake_download_station_year(st, year):
        path = os.path.join(we.station_raw_dir(st["id"]), f"climate_hourly_{st.get('province')}_{st.get('climate_id')}_{year}_P1H.csv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("Date/Time (LST),Temp (°C),Rel Hum (%)\n2026-01-01 00:00,0.0,50\n")
        return {"status": "ok", "year": year, "path": path}

    monkeypatch.setattr(we, "download_station_year", fake_download_station_year)
    # monkeypatch get_station to return our station when run_weather_engine calls it
    monkeypatch.setattr(we, "get_station", lambda sid: station)
    monkeypatch.setattr(we.time, "sleep", lambda s: None)

    payload = we.run_weather_engine(station_id=station["id"], allow_download=True)

    # Check raw_downloads metadata in status file
    status_path = we.station_status_path(station["id"])
    assert os.path.exists(status_path)
    status = we.load_json(status_path, default={})
    assert "raw_downloads" in status

    # Check weather.json created
    weather_path = we.station_weather_json_path(station["id"])
    assert os.path.exists(weather_path)
