"""Model-default constants kept separate from runtime and path config.

This module contains the current default model configuration values and
station-quality defaults. The values are intentionally not changed; only the
location of the configuration has been centralized.
"""

# Blight model defaults
RH_WET_THRESHOLD = 90
DEWPOINT_SPREAD_WET_C = 1.0
SMITH_MIN_TEMP_C = 10
SMITH_RH_HOURS = 11
MIN_HOURS_FOR_DAY = 18

# Delia model defaults
DEFAULT_CONFIG = {
    "season_start": {
        "month": 3,
        "day": 1,
        "label": "March 1"
    },
    "spring_emergence_base4c": {
        "base_temp_c": 4.0,
        "thresholds": [
            {"dd": 161, "label": "First emergence / ~1%", "short_label": "~1%"},
            {"dd": 204, "label": "~25% adult emergence", "short_label": "25%"},
            {"dd": 251, "label": "~50% / peak spring flight", "short_label": "50% / peak"},
            {"dd": 304, "label": "~75% adult emergence", "short_label": "75%"},
            {"dd": 387, "label": "~95% adult emergence", "short_label": "95%"}
        ]
    },
    "generation_model_base43f": {
        "base_temp_f": 43.0,
        "base_temp_c": 6.111,
        "thresholds": [
            {"dd": 300, "generation": 1, "label": "1st generation adults", "short_label": "Gen 1 adults"},
            {"dd": 1476, "generation": 2, "label": "2nd generation peak / egg laying", "short_label": "Gen 2 peak"},
            {"dd": 2652, "generation": 3, "label": "3rd generation peak / egg laying", "short_label": "Gen 3 peak"}
        ]
    }
}

# Station-quality / gapfill defaults used in station and donor selection
PRIMARY_SCORE = 80
SUPPLEMENTARY_SCORE = 55
DEFAULT_PRIMARY_RADIUS_KM = 50
DEFAULT_SUPPLEMENTARY_RADIUS_KM = 35
DEFAULT_CANDIDATE_RADIUS_KM = 30
MIN_CURRENT_TEMP_RECORDS_DELIA = 24
MIN_CURRENT_TEMP_RH_RECORDS_BLIGHT = 24
