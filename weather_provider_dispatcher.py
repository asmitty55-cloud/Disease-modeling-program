from __future__ import annotations

import os
from typing import Any, Dict, Optional, Protocol, Type, Union

from station_registry import STATION_REGISTRY
from weather_provider_registry import WEATHER_PROVIDER_REGISTRY


class WeatherProviderProtocol(Protocol):
    provider_id: str

    def fetch_hourly(self, station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        ...

    def fetch_forecast(self, station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        ...

    def validate_station(self, station: Dict[str, Any]) -> Dict[str, Any]:
        ...

    def supports_forecast(self) -> bool:
        ...

    def supports_historical(self) -> bool:
        ...


class EnvironmentCanadaBaseProvider:
    provider_id: str = ""

    def supports_forecast(self) -> bool:
        return False

    def supports_historical(self) -> bool:
        return True

    def validate_station(self, station: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "climate_id": station.get("climate_id") or "",
            "has_climate_id": bool(station.get("climate_id")),
            "valid": bool(station.get("id")),
            "status": "valid" if station.get("id") else "invalid",
        }


class DatamartProvider(EnvironmentCanadaBaseProvider):
    provider_id = "env_canada_datamart"

    def supports_forecast(self) -> bool:
        return False

    def supports_historical(self) -> bool:
        return True

    def fetch_hourly(self, station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        from weather_engine import download_station_year

        return download_station_year(station, year)

    def fetch_forecast(self, station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        return {
            "status": "not_supported",
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "reason": "DataMart is an hourly observation source; forecast execution remains handled elsewhere.",
        }


class ClimateArchiveProvider(EnvironmentCanadaBaseProvider):
    provider_id = "env_canada_climate_archive"

    def supports_forecast(self) -> bool:
        return False

    def supports_historical(self) -> bool:
        return True

    def fetch_hourly(self, station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        from weather_engine import download_climate_archive_hourly, station_raw_dir

        output_path = kwargs.get("output_path")
        if not output_path:
            station_id = station.get("id", "unknown")
            output_path = os.path.join(station_raw_dir(station_id), f"climate_archive_{year}.csv")

        return download_climate_archive_hourly(station, year, output_path)

    def fetch_forecast(self, station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        return {
            "status": "not_supported",
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "reason": "Climate Archive is an hourly observation fallback; forecast execution remains handled elsewhere.",
        }


class CityPageProvider(EnvironmentCanadaBaseProvider):
    provider_id = "env_canada_citypage"

    def supports_forecast(self) -> bool:
        return True

    def supports_historical(self) -> bool:
        return False

    def fetch_hourly(self, station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        return {
            "status": "not_supported",
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "reason": "CityPage is a forecast source and not used for hourly observation downloads.",
        }

    def fetch_forecast(self, station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        from eccc_citypage_forecast import download_station_forecast

        province = kwargs.get("province", "NL")
        info = {
            "station_id": station.get("id"),
            "province": province,
            "name": station.get("name", station.get("id", "")),
        }

        return download_station_forecast(station.get("id"), info, province=province)


class LocalCSVProvider(EnvironmentCanadaBaseProvider):
    provider_id = "local_csv"

    def supports_forecast(self) -> bool:
        return False

    def supports_historical(self) -> bool:
        return True

    def validate_station(self, station: Dict[str, Any]) -> Dict[str, Any]:
        metadata = station.get("provider_metadata") or {}
        file_path = metadata.get("file_path")
        valid = bool(station.get("id")) and bool(file_path)
        return {
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "valid": valid,
            "status": "valid" if valid else "invalid",
            "file_path": file_path,
        }

    def fetch_hourly(self, station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        import csv
        import os

        metadata = station.get("provider_metadata") or {}
        file_path = metadata.get("file_path")
        if not file_path or not os.path.exists(file_path):
            return {
                "status": "invalid_station",
                "provider_id": self.provider_id,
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
                    "provider_id": self.provider_id,
                }
                records.append(record)

        return {
            "status": "ok",
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "year": year,
            "records": records,
        }

    def fetch_forecast(self, station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        return {
            "status": "not_supported",
            "provider_id": self.provider_id,
            "station_id": station.get("id"),
            "reason": "Local CSV provider supports historical observations only.",
        }


class EnvironmentCanadaProviderDispatcher:
    _providers: Dict[str, Type[EnvironmentCanadaBaseProvider]] = {
        "env_canada_datamart": DatamartProvider,
        "env_canada_climate_archive": ClimateArchiveProvider,
        "env_canada_citypage": CityPageProvider,
        "local_csv": LocalCSVProvider,
    }

    @classmethod
    def resolve_for_station(cls, station: Union[str, Dict[str, Any], Any]) -> Optional[EnvironmentCanadaBaseProvider]:
        station_definition = None
        provider_id = None

        if isinstance(station, str):
            station_definition = STATION_REGISTRY.get(station)
            provider_id = station_definition.provider_id if station_definition else None
        elif hasattr(station, "provider_id"):
            station_definition = station
            provider_id = getattr(station, "provider_id", None)
        elif isinstance(station, dict):
            station_definition = station
            provider_id = station.get("provider_id") or "env_canada_datamart"

        if not provider_id:
            provider_id = "env_canada_datamart"

        provider_definition = WEATHER_PROVIDER_REGISTRY.get(provider_id) or WEATHER_PROVIDER_REGISTRY.get("env_canada_datamart")
        if provider_definition is None:
            return None

        return cls.resolve(provider_definition.id)

    @classmethod
    def resolve(cls, provider_id: str) -> Optional[EnvironmentCanadaBaseProvider]:
        provider_type = cls._providers.get(provider_id)
        if provider_type is None:
            registry_definition = WEATHER_PROVIDER_REGISTRY.get(provider_id)
            if registry_definition is None or registry_definition.type != "environment_canada":
                return None
            return cls._providers.get(registry_definition.id, DatamartProvider)()
        return provider_type()

    @classmethod
    def fetch_hourly(cls, provider_id: str, station: Dict[str, Any], year: int, **kwargs: Any) -> Dict[str, Any]:
        provider = cls.resolve(provider_id)
        if provider is None:
            return {
                "status": "unknown_provider",
                "provider_id": provider_id,
                "station_id": station.get("id"),
            }
        return provider.fetch_hourly(station, year, **kwargs)

    @classmethod
    def fetch_forecast(cls, provider_id: str, station: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
        provider = cls.resolve(provider_id)
        if provider is None:
            return {
                "status": "unknown_provider",
                "provider_id": provider_id,
                "station_id": station.get("id"),
            }
        return provider.fetch_forecast(station, **kwargs)

    @classmethod
    def validate_station(cls, provider_id: str, station: Dict[str, Any]) -> Dict[str, Any]:
        provider = cls.resolve(provider_id)
        if provider is None:
            return {
                "status": "unknown_provider",
                "provider_id": provider_id,
                "station_id": station.get("id"),
                "valid": False,
            }
        return provider.validate_station(station)


__all__ = [
    "WeatherProviderProtocol",
    "EnvironmentCanadaBaseProvider",
    "DatamartProvider",
    "ClimateArchiveProvider",
    "CityPageProvider",
    "LocalCSVProvider",
    "EnvironmentCanadaProviderDispatcher",
]
