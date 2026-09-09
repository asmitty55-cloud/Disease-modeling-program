from __future__ import annotations

import csv
import os
from typing import Any, Dict


class LocalCSVProvider:
    provider_id = "local_csv"

    @staticmethod
    def supports_historical() -> bool:
        return True

    @staticmethod
    def supports_forecast() -> bool:
        return False

    @staticmethod
    def validate_station(station: Dict[str, Any]) -> Dict[str, Any]:
        metadata = station.get("provider_metadata") or {}
        file_path = metadata.get("file_path")
        valid = bool(station.get("id")) and bool(file_path)
        return {
            "provider_id": "local_csv",
            "station_id": station.get("id"),
            "valid": valid,
            "status": "valid" if valid else "invalid",
            "file_path": file_path,
        }

    @staticmethod
    def fetch_hourly(station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        metadata = station.get("provider_metadata") or {}
        file_path = metadata.get("file_path")
        if not file_path or not os.path.exists(file_path):
            return {
                "status": "invalid_station",
                "provider_id": "local_csv",
                "station_id": station.get("id"),
                "reason": "Missing local CSV file path.",
            }

        records = []
        with open(file_path, newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            for raw in reader:
                record = {
                    "timestamp": raw.get("timestamp"),
                    "temperature": float(raw.get("temperature", "")) if raw.get("temperature") not in (None, "") else None,
                    "humidity": float(raw.get("humidity", "")) if raw.get("humidity") not in (None, "") else None,
                    "precipitation": float(raw.get("precipitation", "")) if raw.get("precipitation") not in (None, "") else None,
                    "wind_speed": float(raw.get("wind_speed", "")) if raw.get("wind_speed") not in (None, "") else None,
                    "wind_direction": float(raw.get("wind_direction", "")) if raw.get("wind_direction") not in (None, "") else None,
                    "source": "local_csv",
                    "provider_id": "local_csv",
                }
                records.append(record)

        return {
            "status": "ok",
            "provider_id": "local_csv",
            "station_id": station.get("id"),
            "year": year,
            "records": records,
        }

    @staticmethod
    def fetch_forecast(station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        return {
            "status": "not_supported",
            "provider_id": "local_csv",
            "station_id": station.get("id"),
            "reason": "Local CSV provider supports historical observations only.",
        }
