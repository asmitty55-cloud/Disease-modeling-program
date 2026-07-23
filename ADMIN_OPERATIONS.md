# Admin Operations Guide

This document lists the operations currently performed by running the repository’s Python scripts manually.

## 1. Start the web application

### Script
- python app.py

### What it does
- Starts the Flask web app.
- Exposes the UI and API routes.
- Serves the health endpoint at /health.
- Runs with debug mode enabled.

### Operational effect
- Makes the application available locally for browsing and API access.

---

## 2. Run the backend pipeline for one station

### Script
- python backend.py --station <station_id>

### What it does
- Resolves the target station or site.
- Loads or updates current weather for the selected station.
- Runs weather validation and optional gapfilling.
- Builds Delia and/or blight model outputs.
- Applies forecast integration where available.
- Writes output files into data/models/<target_id>/ and data/weather/<station_id>/.

### Operational effect
- Produces fresh model outputs for one station.

---

## 3. Run the backend pipeline for one production site

### Script
- python backend.py --site <site_id>

### What it does
- Resolves the production site.
- Uses station selection logic to choose the best weather station for the site.
- Runs the same weather/model/forecast pipeline as for a station target.
- Writes outputs for the site-specific model directory.

### Operational effect
- Produces model outputs for a production site using the selected weather station.

---

## 4. Run the backend for all enabled stations

### Script
- python backend.py --all-stations

### What it does
- Reads enabled weather stations from stations.json.
- Iterates through each station.
- Runs the full backend workflow for each enabled station.

### Operational effect
- Refreshes all enabled station outputs in one batch.

---

## 5. Run the backend for all enabled sites

### Script
- python backend.py --all-sites

### What it does
- Reads enabled production sites from production_sites.json.
- Iterates through each site.
- Runs the full backend workflow for each enabled site.

### Operational effect
- Refreshes all enabled site outputs in one batch.

---

## 6. Run the backend without downloading new weather data

### Script
- python backend.py --station <station_id> --no-download

### What it does
- Uses existing cached weather and seasonal data where available.
- Skips new seasonal Delia download attempts.
- Still runs model generation and forecast attachment when data is present.

### Operational effect
- Refreshes outputs using local cached data only.

---

## 7. Run weather processing for a station

### Script
- python weather_engine.py

### What it does
- Uses the default station, deerlake, unless modified in code.
- Loads station metadata.
- Downloads or loads weather data.
- Validates raw weather files.
- Builds a filled weather payload.
- Writes weather.json and status.json for the station.

### Operational effect
- Refreshes or creates the station’s weather dataset.

---

## 8. Run weather validation and station scoring

### Script
- python station_manager.py

### What it does
- Validates stations using real ECCC downloads and local CSV data.
- Produces validation, scoring, and proposed station outputs.
- Writes:
  - data/stations/station_validation.json
  - data/stations/station_scores.json
  - data/stations/stations_proposed.json
- Optionally overwrites stations.json when --write-stations is supplied.

### Operational effect
- Evaluates whether stations are suitable for operational use and updates station recommendations.

---

## 9. Run station validation with write-back options

### Script
- python station_manager.py --write-stations

### What it does
- Performs the same validation and scoring workflow as above.
- Writes the proposed station list back to stations.json.

### Operational effect
- Updates the active station catalog for the application.

---

## 10. Run station validation with automatic enable/disable flags

### Script
- python station_manager.py --auto-enable-valid --disable-invalid

### What it does
- Validates stations.
- Enables stations that support at least one model.
- Disables stations that do not validate for any model.

### Operational effect
- Maintains station enablement state based on validation outcomes.

---

## 11. Run temperature gapfill utilities

### Script
- python network_gapfill.py

### What it does
- Exposes the nearest-station resolver and tiered temperature gapfill logic.
- Provides diagnostic and backfill support for temperature-only gaps.

### Operational effect
- Supports weather-quality improvement and gapfill diagnostics.

---

## 12. Build HRDPS-based blight forecast for one target

### Script
- python hrdps_blight_forecast.py --target <target_id>

### What it does
- Builds HRDPS-based late blight forecast context for a target.
- Loads forecast data for the target station or site.
- Produces forecast outputs for blight modelling.

### Operational effect
- Adds blight forecast context for a single target.

---

## 13. Build HRDPS-based blight forecast for all enabled targets

### Script
- python hrdps_blight_forecast.py --all

### What it does
- Finds enabled production sites and blight-capable weather stations.
- Runs the forecast workflow for each target.

### Operational effect
- Refreshes HRDPS forecast context for the full enabled set.

---

## 14. Attach HRDPS output into existing blight model outputs

### Script
- python attach_hrdps_to_blight_outputs.py --target <target_id>

### What it does
- Reads or builds blight output data.
- Attaches HRDPS forecast fields into data/models/<target>/blight.json.
- Writes forecast threat level, record counts, and quality notes.

### Operational effect
- Updates existing blight model outputs with forecast context.

---

## 15. Attach HRDPS output for all targets

### Script
- python attach_hrdps_to_blight_outputs.py --all

### What it does
- Iterates over available targets.
- Attaches HRDPS forecast data to each target’s blight output.

### Operational effect
- Bulk-updates blight forecasts across targets.

---

## 16. Discover forecast location matches

### Script
- python discover_forecast_locations.py

### What it does
- Discovers candidate forecast locations based on station metadata.
- Builds and writes a match report to forecast_locations.json or a generated discovery payload.

### Operational effect
- Helps map weather stations to forecast locations for downstream forecast processing.

---

## 17. Restore or install blight UI data

### Script
- python install_restore_blight_ui.py

### What it does
- Rebuilds or restores the blight UI-related outputs for selected targets.
- Attaches forecast context and writes updated blight JSON outputs.

### Operational effect
- Repairs or refreshes the blight UI output artifacts.

---

## 18. Run the seasonal fallback smoke test

### Script
- python tests/test_seasonal_fallback.py

### What it does
- Loads seasonal weather for a station.
- Verifies that fallback weather data is present and sufficiently long.
- Prints the count of hourly records and the first/last timestamps.

### Operational effect
- Confirms the fallback weather pipeline produces usable data.

---

## 19. Manual operational patterns

The repository is primarily operated by manually running the following patterns:

1. Weather refresh
   - python weather_engine.py
   - or python backend.py --station <station_id>

2. Model refresh
   - python backend.py --site <site_id>
   - or python backend.py --all-sites

3. Forecast refresh
   - python hrdps_blight_forecast.py --all
   - or python attach_hrdps_to_blight_outputs.py --all

4. Station maintenance
   - python station_manager.py

5. Service startup
   - python app.py

---

## 20. Files affected by these operations

Typical outputs and artifacts created or updated include:

- data/weather/<station_id>/weather.json
- data/weather/<station_id>/status.json
- data/models/<target_id>/delia.json
- data/models/<target_id>/blight.json
- data/stations/station_validation.json
- data/stations/station_scores.json
- data/stations/stations_proposed.json
- forecast_locations.json
- stations.json
