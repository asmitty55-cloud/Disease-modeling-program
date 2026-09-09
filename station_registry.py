from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

from utils.json_utils import load_json


@dataclass(frozen=True)
class StationDefinition:
    id: str
    name: str
    province: str
    climate_id: str = ""
    station_id: str = ""
    wmo_id: str = ""
    tc_id: str = ""
    lat: Optional[float] = None
    lon: Optional[float] = None
    elevation_m: Optional[float] = None
    role: str = "candidate"
    enabled: bool = True
    update_enabled: bool = False
    provider_id: str = "env_canada_datamart"
    station_identifier: str = ""
    provider_metadata: Dict[str, object] = None
    models_supported: List[str] = None
    potential_models_supported: List[str] = None
    radius_km: Optional[float] = None
    status: str = ""
    operator: str = ""
    notes: str = ""
    validation_score: Optional[int] = None
    validation_status: str = ""
    validation_last_run: Optional[str] = None
    raw: Dict = None

    def __post_init__(self):
        if not self.provider_id:
            object.__setattr__(self, "provider_id", "env_canada_datamart")
        if self.models_supported is None:
            object.__setattr__(self, "models_supported", [])
        if self.potential_models_supported is None:
            object.__setattr__(self, "potential_models_supported", [])
        if self.raw is None:
            object.__setattr__(self, "raw", {})

    def to_dict(self):
        payload = dict(self.raw)
        payload.setdefault("id", self.id)
        payload.setdefault("name", self.name)
        payload.setdefault("province", self.province)
        payload.setdefault("climate_id", self.climate_id)
        payload.setdefault("station_id", self.station_id)
        payload.setdefault("wmo_id", self.wmo_id)
        payload.setdefault("tc_id", self.tc_id)
        payload.setdefault("lat", self.lat)
        payload.setdefault("lon", self.lon)
        payload.setdefault("elevation_m", self.elevation_m)
        payload.setdefault("role", self.role)
        payload.setdefault("enabled", self.enabled)
        payload.setdefault("update_enabled", self.update_enabled)
        payload.setdefault("provider_id", self.provider_id)
        payload.setdefault("station_identifier", self.station_identifier or self.id)
        payload.setdefault("provider_metadata", dict(self.provider_metadata or {}))
        payload.setdefault("models_supported", list(self.models_supported))
        payload.setdefault("potential_models_supported", list(self.potential_models_supported))
        payload.setdefault("radius_km", self.radius_km)
        payload.setdefault("status", self.status)
        payload.setdefault("operator", self.operator)
        payload.setdefault("notes", self.notes)
        payload.setdefault("validation_score", self.validation_score)
        payload.setdefault("validation_status", self.validation_status)
        payload.setdefault("validation_last_run", self.validation_last_run)
        return payload


class StationRegistry:
    def __init__(self, stations: Optional[Iterable[dict]] = None):
        self._stations: Dict[str, StationDefinition] = {}
        if stations:
            for station in stations:
                definition = StationDefinition(**self._station_fields(station))
                self._stations[definition.id] = definition

    @staticmethod
    def _station_fields(station: dict):
        data = dict(station or {})
        return {
            "id": data.get("id", ""),
            "name": data.get("name", data.get("id", "")),
            "province": data.get("province", ""),
            "climate_id": data.get("climate_id", ""),
            "station_id": data.get("station_id", ""),
            "wmo_id": data.get("wmo_id", ""),
            "tc_id": data.get("tc_id", ""),
            "lat": data.get("lat"),
            "lon": data.get("lon"),
            "elevation_m": data.get("elevation_m"),
            "role": data.get("role", "candidate"),
            "enabled": bool(data.get("enabled", True)),
            "update_enabled": bool(data.get("update_enabled", False)),
            "provider_id": data.get("provider_id") or "env_canada_datamart",
            "station_identifier": data.get("station_identifier") or data.get("id", ""),
            "provider_metadata": dict(data.get("provider_metadata") or {}),
            "models_supported": list(data.get("models_supported") or []),
            "potential_models_supported": list(data.get("potential_models_supported") or []),
            "radius_km": data.get("radius_km"),
            "status": data.get("status", ""),
            "operator": data.get("operator", ""),
            "notes": data.get("notes", ""),
            "validation_score": data.get("validation_score"),
            "validation_status": data.get("validation_status", ""),
            "validation_last_run": data.get("validation_last_run"),
            "raw": data,
        }

    @classmethod
    def load_from_json(cls, path: str):
        payload = load_json(path, default=[])
        if payload is None:
            payload = []
        return cls(stations=payload)

    def get(self, station_id: str) -> Optional[StationDefinition]:
        return self._stations.get(station_id)

    def get_provider_for_station(self, station_id: str):
        from weather_provider_registry import WEATHER_PROVIDER_REGISTRY

        station = self.get(station_id)
        if station is None:
            return None

        provider_id = station.provider_id or "env_canada_datamart"
        return WEATHER_PROVIDER_REGISTRY.get(provider_id) or WEATHER_PROVIDER_REGISTRY.get("env_canada_datamart")

    def list_stations(self) -> Dict[str, StationDefinition]:
        return dict(self._stations)

    def list_station_dicts(self):
        return [definition.to_dict() for definition in self._stations.values()]


STATION_REGISTRY = StationRegistry.load_from_json("stations.json")


def load_from_json(path: str):
    return StationRegistry.load_from_json(path)


def get(station_id: str):
    return STATION_REGISTRY.get(station_id)


def get_provider_for_station(station_id: str):
    return STATION_REGISTRY.get_provider_for_station(station_id)


def list_stations():
    return STATION_REGISTRY.list_stations()


__all__ = [
    "StationDefinition",
    "StationRegistry",
    "STATION_REGISTRY",
    "load_from_json",
    "get",
    "get_provider_for_station",
    "list_stations",
]
