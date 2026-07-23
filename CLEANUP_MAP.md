# Repository Cleanup Map

## Summary

This cleanup pass reorganized non-runtime helper scripts and archived backup snapshots without changing core runtime modules, model calculations, or JSON schemas.

## New directory structure

- scripts/diagnostics/
- scripts/repairs/
- scripts/review/
- archive/legacy_backups/
- tests/

## File moves

### Diagnostics
- check_model_dates.py -> scripts/diagnostics/check_model_dates.py
- check_all_model_dates.py -> scripts/diagnostics/check_all_model_dates.py
- check_weather_dates.py -> scripts/diagnostics/check_weather_dates.py
- check_weather_data.py -> scripts/diagnostics/check_weather_data.py
- check_station_urls.py -> scripts/diagnostics/check_station_urls.py
- check_seasonal.py -> scripts/diagnostics/check_seasonal.py
- check_weather_detail.py -> scripts/diagnostics/check_weather_detail.py
- inspect_weather_sources.py -> scripts/diagnostics/inspect_weather_sources.py
- inspect_forecast_fields.py -> scripts/diagnostics/inspect_forecast_fields.py

### Repairs
- install_model_overrides.py -> scripts/repairs/install_model_overrides.py
- install_restore_blight_ui.py -> scripts/repairs/install_restore_blight_ui.py
- restore_model_html.py -> scripts/repairs/restore_model_html.py

### Review
- make_review_bundles.py -> scripts/review/make_review_bundles.py

### Tests
- test_load_eccc.py -> tests/test_load_eccc.py

### Archive
- backups/working_before_gapfill_ui_cleanup -> archive/legacy_backups/working_before_gapfill_ui_cleanup
- backups/working_multistation_2026_06_26 -> archive/legacy_backups/working_multistation_2026_06_26
- backups/working_multistation_blight_v2 -> archive/legacy_backups/working_multistation_blight_v2

## Notes

- Core runtime modules such as app.py, backend.py, weather_engine.py, blight_model.py, delia_model.py, forecast_engine.py, forecast_projection.py, network_gapfill.py, observation_engine.py, station_manager.py, seasonal_weather.py, and hrdps_blight_forecast.py were not moved.
- No model computation logic was changed.
- No JSON schema files were modified.
- No runtime imports were changed because the moved files are helper or archival assets and do not participate in the active runtime path.

## Validation

Validation was run with:

python -m compileall .

The command completed successfully.
