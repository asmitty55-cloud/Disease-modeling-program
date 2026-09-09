from datetime import datetime
from urllib.parse import urlencode

from weather_provider_registry import WEATHER_PROVIDER_REGISTRY


def _registry_provider(provider_id):
    provider = WEATHER_PROVIDER_REGISTRY.get(provider_id)
    if not provider:
        return None
    return provider


DATAMART_HOURLY_BASE = (_registry_provider("env_canada_datamart") or type("_Provider", (), {"base_url": "https://dd.weather.gc.ca/today/climate/observations/hourly/csv"})()).base_url
CLIMATE_ARCHIVE_BASE = (_registry_provider("env_canada_climate_archive") or type("_Provider", (), {"base_url": "https://climate.weather.gc.ca/climate_data/hourly_data_e.html?"})()).base_url
CITYPAGE_FORECAST_BASE = (_registry_provider("env_canada_citypage") or type("_Provider", (), {"base_url": "https://dd.weather.gc.ca/today/citypage_weather"})()).base_url
DEFAULT_PROVINCE = "NL"

REQUEST_TIMEOUT_SECONDS = 60
CITYPAGE_FORECAST_TIMEOUT_SECONDS = 45
HTTP_RETRY_ATTEMPTS = 3
HTTP_RETRY_BACKOFF_SECONDS = 0.5


def citypage_forecast_url(province="NL"):
    return f"{CITYPAGE_FORECAST_BASE}/{str(province).upper()}/"


def build_datamart_url(station, year):
    province = station.get("province") or station.get("prov") or "NL"
    climate_id = station.get("climate_id", "")

    if not climate_id:
        return None

    filename = f"climate_hourly_{province}_{climate_id}_{year}_P1H.csv"
    return f"{DATAMART_HOURLY_BASE}/{province}/{filename}"


def build_climate_archive_url(station, year, month=None, day=None):
    province = station.get("province") or station.get("prov") or "NL"
    climate_id = station.get("climate_id", "")
    station_name = station.get("name", "") or station.get("id", "")

    if not climate_id:
        return None

    now = datetime.now()
    target_year = int(year)
    target_month = int(month) if month is not None else now.month
    target_day = int(day) if day is not None else min(now.day, 1)

    if target_month < 1 or target_month > 12:
        target_month = now.month
    if target_day < 1 or target_day > 31:
        target_day = 1

    params = {
        "searchType": "stnName",
        "optLimit": "yearRange",
        "StartYear": "1840",
        "EndYear": str(target_year),
        "Line": "1",
        "searchMethod": "contains",
        "Month": str(target_month),
        "Day": str(target_day),
        "txtStationName": station_name,
        "timeframe": "1",
        "Year": str(target_year),
        "climate_id": climate_id,
        "Prov": province,
    }

    return CLIMATE_ARCHIVE_BASE + urlencode(params)
