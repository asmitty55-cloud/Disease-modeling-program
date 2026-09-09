"""Runtime operational defaults.

This module centralizes runtime behavior and retry/cache heuristics without
changing the underlying model logic or threshold definitions.
"""

# HTTP and network runtime defaults
REQUEST_TIMEOUT_SECONDS = 60
CITYPAGE_FORECAST_TIMEOUT_SECONDS = 45
HRDPS_REQUEST_TIMEOUT_SECONDS = 35
HTTP_RETRY_ATTEMPTS = 3
HTTP_RETRY_BACKOFF_SECONDS = 0.5
REQUEST_SLEEP_SECONDS = 0.02

# Seasonal / cache policy defaults
SEASON_START_MONTH = 3
SEASON_START_DAY = 1

# Gapfill and donor-selection defaults
MAX_GAP_FILL_HOURS = 3
DEFAULT_MAX_DISTANCE_KM = 250
DEFAULT_MAX_DONORS = 3
BIAS_LOOKBACK_HOURS = 168
IDW_POWER = 2
TEMPORAL_LOOKBACK_DAYS = 7

# Forecast runtime defaults
DEFAULT_FORECAST_HOURS = 48
DEFAULT_WORKERS = 8

# Request jitter tuning
HTTP_RETRY_JITTER_RATIO = 0.2
