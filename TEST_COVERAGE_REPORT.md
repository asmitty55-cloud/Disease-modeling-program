# Test Coverage Report

## Tests added
- tests/test_weather_parsing.py
  - Valid CSV parsing
  - Missing-column parsing behavior
  - Alternate-header parsing support
  - Empty-input validation handling
- tests/test_gapfill.py
  - Simple gap-fill behavior with donor weather available
  - No-fill behavior when no eligible donor station is available
- tests/test_station_resolution.py
  - Valid station target resolution
  - Valid site target resolution
  - Disabled-station selection behavior
  - Invalid target error handling
- tests/test_backend_smoke.py
  - Backend smoke run against fixture-backed data
  - Output generation verification for Delia and blight results

## Fixtures added
- tests/fixtures/weather_valid.csv
- tests/fixtures/weather_missing_columns.csv
- tests/fixtures/weather_alternate_headers.csv
- tests/fixtures/weather_empty.csv
- tests/fixtures/stations.json
- tests/fixtures/production_sites.json

## Remaining uncovered modules
- Forecast projection and forecast normalization paths
- Observation-engine overlay logic
- Seasonal-weather fallback and download retry scenarios
- Full end-to-end model output validation for diverse weather conditions

## Recommendations for Phase 2 coverage
- Add fixture-driven tests for forecast_engine.py and forecast_projection.py.
- Add tests for observation_engine.py to cover field-override and observation merge behavior.
- Add negative-path tests for seasonal_weather.py, including stale or incomplete data handling.
- Add integration tests that exercise backend output schemas across multiple target types and model combinations.
