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

### Recent tests added (post-recovery)
- tests/test_seasonal_weather.py (DataMart 404 → Climate Archive fallback, cache completeness, empty-dir rebuild)
- tests/test_weather_engine_fallback.py (fallback, retries, metadata)
- tests/test_weather_rebuild_integration.py (station rebuild + weather.json validation)
- tests/test_cache_validation.py (cache completeness heuristics)
- tests/test_forecast_engine.py (CSV/JSON forecast loading, normalization, merge preference)
- tests/test_forecast_projection.py (Delia projection logic & model-file application)
- tests/test_observation_engine.py (field observation parsing, filtering, override behavior)

## Fixtures added
- tests/fixtures/weather_valid.csv
- tests/fixtures/weather_missing_columns.csv
- tests/fixtures/weather_alternate_headers.csv
- tests/fixtures/weather_empty.csv
- tests/fixtures/stations.json
- tests/fixtures/production_sites.json

## Current baseline
- Test summary: 45 passed, 0 failed, 0 skipped, 0 warnings

## Remaining uncovered modules / gaps
- `weather_engine.download_climate_archive_hourly` — exercise HTML parsing across archive variants (high risk).
- Internal cache internal-hour gap detection logic — `cache_has_complete_march1_coverage()` does not detect internal holes.
- Porting retry/backoff helper to `hrdps_blight_forecast.py` and `eccc_citypage_forecast.py`.
- End-to-end model output validation across more diverse seasonal/weather conditions (integration tests).

## Recommended next test target (highest value)
1. Add fixture-driven tests for `weather_engine.download_climate_archive_hourly()` using a small set of representative archived HTML pages (real examples or synthetic variants). This directly addresses the root cause seen in recovery and will prevent regression.
2. Add hourly-gap detection tests for cached `weather.json` to ensure stored records have no internal missing hours.

## How to run coverage locally (CI integration)
- Install coverage tooling and run:
```bash
python -m pip install --user pytest-cov
python -m pytest --cov=. --cov-report=term-missing -q
```


## Recommendations for Phase 2 coverage
- Add fixture-driven tests for forecast_engine.py and forecast_projection.py.
- Add tests for observation_engine.py to cover field-override and observation merge behavior.
- Add negative-path tests for seasonal_weather.py, including stale or incomplete data handling.
- Add integration tests that exercise backend output schemas across multiple target types and model combinations.
