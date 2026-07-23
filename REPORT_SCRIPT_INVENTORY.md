# Script Inventory Report

## Summary

- Total Python files: 50
- Core: 13
- Utility: 34
- Deprecated: 16
- Unknown: 1

## Inventory

### app.py
- Purpose: Flask web app entrypoint serving the UI and API.
- Imported by: None
- Imports: network_gapfill
- CLI entrypoint?: No
- Flask route dependency?: Yes
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### backend.py
- Purpose: Backend orchestration pipeline for weather ingestion, model generation, and forecast enrichment.
- Imported by: None
- Imports: delia_model, weather_engine, blight_model, forecast_engine, forecast_projection, seasonal_weather, network_gapfill, observation_engine
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### weather_engine.py
- Purpose: Weather ingestion, validation, and status generation for stations.
- Imported by: backend.py, station_manager.py
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### delia_model.py
- Purpose: Delia/cabbage root maggot degree-day model implementation.
- Imported by: backend.py
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: Yes
- Candidate status: Core

### blight_model.py
- Purpose: Potato late blight favourability and risk modeling.
- Imported by: backend.py
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: Yes
- Candidate status: Core

### network_gapfill.py
- Purpose: Weather station selection and temperature gapfill diagnostics.
- Imported by: app.py, backend.py
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### forecast_engine.py
- Purpose: Forecast weather normalization and loading.
- Imported by: backend.py
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: Yes
- Candidate status: Core

### forecast_projection.py
- Purpose: Forecast projection and outlook attachment to model outputs.
- Imported by: backend.py
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: Yes
- Candidate status: Core

### observation_engine.py
- Purpose: Field observation loading and Delia override logic.
- Imported by: backend.py
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: Yes
- Candidate status: Core

### seasonal_weather.py
- Purpose: Seasonal weather fallback and ECCC data acquisition.
- Imported by: backend.py
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: Yes
- Candidate status: Core

### station_manager.py
- Purpose: Station validation, scoring, and update eligibility management.
- Imported by: None
- Imports: weather_engine
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### hrdps_blight_forecast.py
- Purpose: HRDPS-based blight forecast generation.
- Imported by: None
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### attach_hrdps_to_blight_outputs.py
- Purpose: Attaches HRDPS forecast context into blight JSON outputs.
- Imported by: None
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### discover_forecast_locations.py
- Purpose: Discovers forecast location matches for stations.
- Imported by: None
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### eccc_citypage_forecast.py
- Purpose: Forecast retrieval from ECCC citypage-style sources.
- Imported by: None
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### install_restore_blight_ui.py
- Purpose: Restores or installs blight UI-related output artifacts.
- Imported by: None
- Imports: None
- CLI entrypoint?: Yes
- Flask route dependency?: No
- Scheduled/manual operation?: Manual/CLI operation
- Referenced from docs?: Yes
- Candidate status: Core

### install_model_overrides.py
- Purpose: Installs model override assets or UI tweaks.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: No
- Candidate status: Utility

### inspect_weather_sources.py
- Purpose: Inspects available weather sources for debugging.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Candidate status: Utility

### inspect_forecast_fields.py
- Purpose: Inspects forecast field names for debugging.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Candidate status: Utility

### restore_model_html.py
- Purpose: Restores the model HTML UI artifact.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: No
- Candidate status: Utility

### modelengine.py
- Purpose: Model execution or rendering support module.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: No
- Candidate status: Utility

### make_review_bundles.py
- Purpose: Builds review bundles for handoff/debugging.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: No
- Candidate status: Utility

### check_model_dates.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Referenced from docs?: No
- Candidate status: Utility

### check_all_model_dates.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Referenced from docs?: No
- Candidate status: Utility

### check_weather_dates.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Referenced from docs?: No
- Candidate status: Utility

### check_weather_data.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Referenced from docs?: No
- Candidate status: Utility

### check_station_urls.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Referenced from docs?: No
- Candidate status: Utility

### check_seasonal.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Referenced from docs?: No
- Candidate status: Utility

### check_weather_detail.py
- Purpose: Diagnostic utility for checking data or model output consistency.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Manual diagnostic
- Candidate status: Utility

### blank.py
- Purpose: Placeholder/empty script with no active purpose.
- Imported by: None
- Imports: None
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: No direct manual operation
- Referenced from docs?: No
- Candidate status: Unknown

### tests/test_seasonal_fallback.py
- Purpose: Regression smoke test for seasonal-weather fallback behavior.
- Imported by: None
- Imports: seasonal_weather
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Automated test
- Referenced from docs?: No
- Candidate status: Utility

### test_load_eccc.py
- Purpose: Quick ECCC loader smoke test.
- Imported by: None
- Imports: weather_engine
- CLI entrypoint?: No
- Flask route dependency?: No
- Scheduled/manual operation?: Automated test
- Referenced from docs?: No
- Candidate status: Utility

## Dependency graph

```mermaid
graph TD
    app_py["app.py"]
    backend_py["backend.py"]
    weather_engine_py["weather_engine.py"]
    delia_model_py["delia_model.py"]
    blight_model_py["blight_model.py"]
    network_gapfill_py["network_gapfill.py"]
    forecast_engine_py["forecast_engine.py"]
    forecast_projection_py["forecast_projection.py"]
    observation_engine_py["observation_engine.py"]
    seasonal_weather_py["seasonal_weather.py"]
    station_manager_py["station_manager.py"]
    hrdps_blight_forecast_py["hrdps_blight_forecast.py"]
    attach_hrdps_to_blight_outputs_py["attach_hrdps_to_blight_outputs.py"]
    discover_forecast_locations_py["discover_forecast_locations.py"]
    eccc_citypage_forecast_py["eccc_citypage_forecast.py"]
    install_restore_blight_ui_py["install_restore_blight_ui.py"]
    install_model_overrides_py["install_model_overrides.py"]
    app_py --> network_gapfill_py
    backend_py --> delia_model_py
    backend_py --> weather_engine_py
    backend_py --> blight_model_py
    backend_py --> forecast_engine_py
    backend_py --> forecast_projection_py
    backend_py --> seasonal_weather_py
    backend_py --> network_gapfill_py
    backend_py --> observation_engine_py
    station_manager_py --> weather_engine_py
    tests_test_seasonal_fallback_py --> seasonal_weather_py
    test_load_eccc_py --> weather_engine_py

``` 

## Findings

### Orphaned files
- inspect_weather_sources.py
- inspect_forecast_fields.py
- restore_model_html.py
- modelengine.py
- make_review_bundles.py
- check_model_dates.py
- check_all_model_dates.py
- check_weather_dates.py
- check_weather_data.py
- check_station_urls.py
- check_seasonal.py
- check_weather_detail.py
- blank.py
- install_model_overrides.py
- tests/test_seasonal_fallback.py
- test_load_eccc.py

### Duplicate functionality
- Backup copies of active workflow modules exist under backups/ (app.py, backend.py, weather_engine.py, delia_model.py, blight_model.py).
- Forecast attachment logic appears in attach_hrdps_to_blight_outputs.py and install_restore_blight_ui.py.
- Weather and station processing logic is spread across app.py, backend.py, weather_engine.py, network_gapfill.py, seasonal_weather.py, and station_manager.py.

### Unused or weakly connected modules
- blank.py
- modelengine.py
- make_review_bundles.py
- inspect_weather_sources.py
- inspect_forecast_fields.py
- restore_model_html.py
- test_load_eccc.py

### Duplicate JSON helpers
- app.py
- backend.py
- weather_engine.py
- delia_model.py
- network_gapfill.py
- seasonal_weather.py
- observation_engine.py
- station_manager.py
- forecast_engine.py

### Duplicate path helpers
- app.py
- backend.py
- weather_engine.py
- network_gapfill.py
- seasonal_weather.py
- station_manager.py
- forecast_engine.py
- observation_engine.py
- delia_model.py

### Duplicate station lookup logic
- app.py
- backend.py
- network_gapfill.py
- seasonal_weather.py
- station_manager.py
