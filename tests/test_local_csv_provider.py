import csv

from weather_provider_dispatcher import EnvironmentCanadaProviderDispatcher


def test_local_csv_provider_dispatch_and_normalization(tmp_path):
    csv_path = tmp_path / "sample_weather.csv"
    rows = [
        {
            "timestamp": "2026-01-01T00:00:00",
            "temperature": "5.5",
            "humidity": "70",
            "precipitation": "0.1",
            "wind_speed": "12",
            "wind_direction": "180",
        },
        {
            "timestamp": "2026-01-01T01:00:00",
            "temperature": "5.2",
            "humidity": "72",
            "precipitation": "0.0",
            "wind_speed": "10",
            "wind_direction": "190",
        },
    ]

    with csv_path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "timestamp",
                "temperature",
                "humidity",
                "precipitation",
                "wind_speed",
                "wind_direction",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    station = {
        "id": "sample_local_csv",
        "name": "Sample Local CSV",
        "province": "NL",
        "provider_id": "local_csv",
        "station_identifier": "sample_local_csv",
        "provider_metadata": {"file_path": str(csv_path)},
    }

    provider = EnvironmentCanadaProviderDispatcher.resolve("local_csv")
    assert provider is not None
    assert provider.provider_id == "local_csv"
    assert provider.supports_historical() is True
    assert provider.supports_forecast() is False

    dispatched = EnvironmentCanadaProviderDispatcher.resolve_for_station(station)
    assert dispatched is not None
    assert dispatched.provider_id == "local_csv"

    result = dispatched.fetch_hourly(station, 2026)
    assert result["status"] == "ok"
    assert len(result["records"]) == 2
    assert result["records"][0]["provider_id"] == "local_csv"
    assert result["records"][0]["temperature"] == 5.5
    assert result["records"][0]["humidity"] == 70
    assert result["records"][0]["timestamp"] == "2026-01-01T00:00:00"
