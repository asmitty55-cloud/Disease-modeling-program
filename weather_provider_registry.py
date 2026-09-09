from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, Optional


@dataclass(frozen=True)
class WeatherProviderDefinition:
    id: str
    name: str
    type: str
    enabled: bool = True
    description: str = ""
    base_url: str = ""
    fallback_order: tuple[str, ...] = ()
    metadata: Dict[str, object] = None

    def __post_init__(self):
        if self.metadata is None:
            object.__setattr__(self, "metadata", {})

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "enabled": self.enabled,
            "description": self.description,
            "base_url": self.base_url,
            "fallback_order": list(self.fallback_order),
            "metadata": dict(self.metadata),
        }


class WeatherProviderRegistry:
    def __init__(self, providers: Optional[Iterable[dict]] = None):
        self._providers: Dict[str, WeatherProviderDefinition] = {}
        if providers:
            for provider in providers:
                definition = WeatherProviderDefinition(**provider)
                self._providers[definition.id] = definition

    def register(self, provider: WeatherProviderDefinition):
        if not isinstance(provider, WeatherProviderDefinition):
            raise TypeError("provider must be a WeatherProviderDefinition")

        self._providers[provider.id] = provider
        return provider

    def get(self, provider_id: str) -> Optional[WeatherProviderDefinition]:
        return self._providers.get(provider_id)

    def list_providers(self) -> Dict[str, WeatherProviderDefinition]:
        return dict(self._providers)

    def list_provider_dicts(self):
        return [definition.to_dict() for definition in self._providers.values()]


WEATHER_PROVIDER_REGISTRY = WeatherProviderRegistry()

WEATHER_PROVIDER_REGISTRY.register(WeatherProviderDefinition(
    id="env_canada_datamart",
    name="Environment Canada DataMart",
    type="environment_canada",
    description="Hourly ECCC DataMart CSV weather source.",
    base_url="https://dd.weather.gc.ca/today/climate/observations/hourly/csv",
    fallback_order=("datamart", "climate_archive", "local_cache"),
    metadata={
        "country": "CA",
        "region": "NL",
        "source": "eccc",
        "fetch_format": "hourly_csv",
    },
))

WEATHER_PROVIDER_REGISTRY.register(WeatherProviderDefinition(
    id="env_canada_climate_archive",
    name="Environment Canada Climate Archive",
    type="environment_canada",
    description="ECCC Climate Archive fallback weather source.",
    base_url="https://climate.weather.gc.ca/climate_data/hourly_data_e.html?",
    fallback_order=("climate_archive", "local_cache"),
    metadata={
        "country": "CA",
        "region": "NL",
        "source": "eccc",
        "fetch_format": "html",
    },
))

WEATHER_PROVIDER_REGISTRY.register(WeatherProviderDefinition(
    id="env_canada_citypage",
    name="Environment Canada CityPage",
    type="environment_canada",
    description="ECCC CityPage forecast source.",
    base_url="https://dd.weather.gc.ca/today/citypage_weather",
    fallback_order=("citypage", "local_cache"),
    metadata={
        "country": "CA",
        "region": "NL",
        "source": "eccc",
        "fetch_format": "citypage",
    },
))

WEATHER_PROVIDER_REGISTRY.register(WeatherProviderDefinition(
    id="local_csv",
    name="Local CSV Provider",
    type="local_csv",
    description="Proof-of-concept CSV-based weather provider for non-ECCC data sources.",
    base_url="",
    fallback_order=("local_csv",),
    metadata={
        "country": "custom",
        "region": "custom",
        "source": "local_csv",
        "fetch_format": "csv",
    },
))


def register(provider: WeatherProviderDefinition):
    return WEATHER_PROVIDER_REGISTRY.register(provider)


def get(provider_id: str):
    return WEATHER_PROVIDER_REGISTRY.get(provider_id)


def list_providers():
    return WEATHER_PROVIDER_REGISTRY.list_providers()


__all__ = [
    "WeatherProviderDefinition",
    "WeatherProviderRegistry",
    "WEATHER_PROVIDER_REGISTRY",
    "register",
    "get",
    "list_providers",
]
