from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
WEATHER_DIR = DATA_DIR / "weather"
MODEL_DIR = DATA_DIR / "models"
REPORT_DIR = DATA_DIR / "gapfill_reports"
STATION_DIR = DATA_DIR / "stations"
FORECAST_DIR = DATA_DIR / "forecast"
SEASONAL_DIR = DATA_DIR / "seasonal_weather"
FORECAST_BLIGHT_DIR = DATA_DIR / "forecast_blight"

BASE_DIR = str(PROJECT_ROOT)
DATA_DIR_STR = str(DATA_DIR)
WEATHER_DIR_STR = str(WEATHER_DIR)
MODEL_DIR_STR = str(MODEL_DIR)
REPORT_DIR_STR = str(REPORT_DIR)
STATION_DIR_STR = str(STATION_DIR)
FORECAST_DIR_STR = str(FORECAST_DIR)
SEASONAL_DIR_STR = str(SEASONAL_DIR)
FORECAST_BLIGHT_DIR_STR = str(FORECAST_BLIGHT_DIR)

STATIONS_FILE = str(PROJECT_ROOT / "stations.json")
PRODUCTION_SITES_FILE = str(PROJECT_ROOT / "production_sites.json")
FIELD_OBSERVATIONS_FILE = str(PROJECT_ROOT / "field_observations.json")
MODEL_METADATA_FILE = str(PROJECT_ROOT / "model_metadata.json")
FORECAST_LOCATIONS_FILE = str(PROJECT_ROOT / "forecast_locations.json")
