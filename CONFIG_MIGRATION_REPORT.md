# Configuration Migration Report

## Settings added

The following settings were centralized in config/settings.py:

- PROJECT_ROOT
- BASE_DIR / BASE_DIR_STR behavior
- DATA_DIR / DATA_DIR_STR
- WEATHER_DIR / WEATHER_DIR_STR
- MODEL_DIR / MODEL_DIR_STR
- STATION_DIR / STATION_DIR_STR
- REPORT_DIR / REPORT_DIR_STR
- STATIONS_FILE
- PRODUCTION_SITES_FILE
- MODEL_METADATA_FILE
- FIELD_OBSERVATIONS_FILE
- DEFAULT_STATION
- MAX_GAP_FILL_HOURS
- REQUEST_TIMEOUT_SECONDS
- DATAMART_HOURLY_BASE
- MIN_CURRENT_TEMP_RECORDS_DELIA
- MIN_CURRENT_TEMP_RH_RECORDS_BLIGHT
- PRIMARY_SCORE
- SUPPLEMENTARY_SCORE
- DEFAULT_PRIMARY_RADIUS_KM
- DEFAULT_SUPPLEMENTARY_RADIUS_KM
- DEFAULT_CANDIDATE_RADIUS_KM
- ALLOWED_MODELS
- MODEL_LABELS

## Files modified

The following runtime modules were migrated to the centralized settings module:

- app.py
- backend.py
- weather_engine.py
- network_gapfill.py
- station_manager.py

Additional supporting files created:

- config/__init__.py
- config/settings.py

## Remaining modules still using local configuration

These modules still define their own local configuration constants and were not part of the Phase 1 migration scope:

- attach_hrdps_to_blight_outputs.py
- hrdps_blight_forecast.py
- seasonal_weather.py
- scripts/repairs/install_restore_blight_ui.py
- archive/legacy_backups/working_before_gapfill_ui_cleanup/*.py
- archive/legacy_backups/working_multistation_2026_06_26/*.py
- archive/legacy_backups/working_multistation_blight_v2/*.py

## Remaining path-resolution duplication

The following duplication remains in the repository:

- Several non-runtime helper scripts still hardcode relative paths such as data/, weather/, models/, and production_sites.json.
- The archived backup copies still contain their own local path constants and are intentionally left unchanged.
- The active runtime modules now resolve their primary paths through config/settings.py and the shared path helpers, so the remaining duplication is limited to helper/archive files rather than the main execution path.

## Validation

Validation was run with:

python -m compileall .

The command completed successfully.
