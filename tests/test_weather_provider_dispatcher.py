import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from weather_provider_dispatcher import (
    EnvironmentCanadaProviderDispatcher,
    WeatherProviderProtocol,
)


def test_dispatcher_protocol_and_environment_canada_provider_registration():
    assert issubclass(EnvironmentCanadaProviderDispatcher, object)
    assert WeatherProviderProtocol is not None

    provider = EnvironmentCanadaProviderDispatcher.resolve("env_canada_datamart")
    assert provider is not None
    assert provider.provider_id == "env_canada_datamart"

    archive_provider = EnvironmentCanadaProviderDispatcher.resolve("env_canada_climate_archive")
    assert archive_provider is not None
    assert archive_provider.provider_id == "env_canada_climate_archive"

    citypage_provider = EnvironmentCanadaProviderDispatcher.resolve("env_canada_citypage")
    assert citypage_provider is not None
    assert citypage_provider.provider_id == "env_canada_citypage"
