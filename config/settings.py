import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
WEATHER_DIR = DATA_DIR / "weather"
MODEL_DIR = DATA_DIR / "models"
STATION_DIR = DATA_DIR / "stations"
REPORT_DIR = DATA_DIR / "gapfill_reports"

BASE_DIR = str(PROJECT_ROOT)
DATA_DIR_STR = str(DATA_DIR)
WEATHER_DIR_STR = str(WEATHER_DIR)
MODEL_DIR_STR = str(MODEL_DIR)
STATION_DIR_STR = str(STATION_DIR)
REPORT_DIR_STR = str(REPORT_DIR)

STATIONS_FILE = str(PROJECT_ROOT / "stations.json")
PRODUCTION_SITES_FILE = str(PROJECT_ROOT / "production_sites.json")
MODEL_METADATA_FILE = str(PROJECT_ROOT / "model_metadata.json")
FIELD_OBSERVATIONS_FILE = str(PROJECT_ROOT / "field_observations.json")

DEFAULT_STATION = "deerlake"
MAX_GAP_FILL_HOURS = 3
REQUEST_TIMEOUT_SECONDS = 60
DATAMART_HOURLY_BASE = "https://dd.weather.gc.ca/today/climate/observations/hourly/csv"

MIN_CURRENT_TEMP_RECORDS_DELIA = 24
MIN_CURRENT_TEMP_RH_RECORDS_BLIGHT = 24
PRIMARY_SCORE = 80
SUPPLEMENTARY_SCORE = 55
DEFAULT_PRIMARY_RADIUS_KM = 50
DEFAULT_SUPPLEMENTARY_RADIUS_KM = 35
DEFAULT_CANDIDATE_RADIUS_KM = 30

ALLOWED_MODELS = {
    "delia": "delia.json",
    "blight": "blight.json"
}

MODEL_LABELS = {
    "delia": "Cabbage root maggot / Delia radicum",
    "blight": "Potato late blight"
}
