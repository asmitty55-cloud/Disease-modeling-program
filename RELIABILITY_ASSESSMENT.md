# Reliability Assessment

Scope: analysis only of the current implementation in the requested modules:
- weather_engine.py
- seasonal_weather.py
- hrdps_blight_forecast.py
- eccc_citypage_forecast.py

No code was modified, refactored, or extended.

## 1. Outbound HTTP / network requests

| Module | Request path | Purpose |
| --- | --- | --- |
| weather_engine.py | ECCC datamart hourly CSV URL built from station province/climate ID and year | Downloads raw weather CSV files |
| seasonal_weather.py | ECCC datamart hourly CSV URL built from station province/climate ID and year | Downloads seasonal weather CSV for fallback/coverage |
| hrdps_blight_forecast.py | GeoMet WMS GetCapabilities endpoint | Discovers available HRDPS layers |
| hrdps_blight_forecast.py | GeoMet WMS GetFeatureInfo endpoint per forecast hour and per layer set | Pulls forecast values for temperature, RH, dew point, precipitation, wind |
| eccc_citypage_forecast.py | Citypage forecast directory listing pages | Finds available forecast XML files |
| eccc_citypage_forecast.py | Citypage XML forecast file URL | Downloads hourly forecast XML |

## 2. Weather download paths

### weather_engine.py
- Builds a datamart URL from station metadata and year.
- Downloads to a station-specific raw directory.
- Validates the resulting CSV and returns a structured status payload.

### seasonal_weather.py
- Builds a datamart URL from station metadata and year.
- Downloads seasonal weather CSV into the seasonal cache path.
- Uses current-weather payloads as a fallback if seasonal download fails or is incomplete.

## 3. Forecast download paths

### hrdps_blight_forecast.py
- Uses a GeoMet WMS endpoint for capabilities discovery.
- Uses a GeoMet WMS GetFeatureInfo endpoint for per-hour forecast values.
- Uses a threaded worker model for multiple forecast hours.

### eccc_citypage_forecast.py
- Downloads a directory listing page to discover forecast XML files.
- Downloads the selected XML forecast file for a station/site code.
- Writes raw XML, JSON, and CSV outputs locally.

## 4. Existing timeout handling

| Module | Current behavior |
| --- | --- |
| weather_engine.py | Uses urllib with a timeout via REQUEST_TIMEOUT_SECONDS (configured from settings). |
| seasonal_weather.py | Uses urlopen with an explicit timeout parameter passed from download_text(). |
| hrdps_blight_forecast.py | Uses urllib with a fixed 35-second timeout in http_get_text(). |
| eccc_citypage_forecast.py | Uses urllib with a fixed 60-second timeout in fetch_text(). |

Assessment:
- Timeouts are present, but they are not consistently configurable or surfaced as a first-class failure mode.
- The timeout value is hard-coded in some modules and implied in others.
- There is no per-request backoff or timeout-specific recovery strategy.

## 5. Existing retry handling

| Module | Current behavior |
| --- | --- |
| weather_engine.py | No explicit retry loop. Network failures fall into a broad exception handler and return a failed status. |
| seasonal_weather.py | No explicit retry loop. Download errors are caught and recorded as failed, then the function proceeds to fallback data paths. |
| hrdps_blight_forecast.py | No explicit retry loop. Individual request failures are caught in the per-hour fallback flow, but there is no bounded retry policy. |
| eccc_citypage_forecast.py | No explicit retry loop. Some directory-scan failures are skipped, but file download failures are not retried. |

Assessment:
- Retry handling is effectively absent.
- The code relies on single-shot requests and then degrades to partial or fallback results.

## 6. Existing fallback handling

| Module | Current behavior |
| --- | --- |
| weather_engine.py | Falls back to validation status reporting; no alternate remote source or cached download fallback is implemented. |
| seasonal_weather.py | Uses existing current-weather JSON as fallback data when seasonal download fails or is incomplete. |
| hrdps_blight_forecast.py | Falls back from multi-layer GetFeatureInfo to single-layer GetFeatureInfo per variable when the multi-request path fails or returns missing values. |
| eccc_citypage_forecast.py | Falls back to the latest matching XML file if one is found; skips failed hour directories and continues scanning. |

Assessment:
- Fallbacks exist, but they are uneven and mostly local/partial rather than robust multi-source recovery.
- Weather ingestion does not currently have a remote alternate-source fallback path.

## 7. Unhandled exception paths

| Module | Current behavior |
| --- | --- |
| weather_engine.py | Broad exception handling exists around download and validation, but some paths still surface failures as generic status values rather than actionable diagnostics. |
| seasonal_weather.py | Download exceptions are caught and recorded, but unexpected failures remain partially masked by broad exception handling. |
| hrdps_blight_forecast.py | Capability fetch errors and per-hour request failures are partially handled, but top-level failures can still bubble out of get_capabilities_xml() and the outer forecast builder path. |
| eccc_citypage_forecast.py | Per-station execution is protected by a higher-level wrapper in run_all_forecasts(), but direct calls to download_station_forecast() can still fail without local recovery. |

Assessment:
- The code already contains some defensive error handling, but many failure paths are still broad, implicit, or only partially recovered.
- Root cause visibility is limited because exceptions are often collapsed into status strings or generic quality flags.

## 8. Reliability issues and recommendations

| Severity | Module | Issue | Recommendation | Estimated complexity |
| --- | --- | --- | --- | --- |
| High | weather_engine.py | Weather downloads have no retry policy, so transient network failures can immediately produce a failed status and stop downstream processing. | Add bounded retry with exponential backoff and jitter for transient HTTP/network failures, while preserving the existing validation status model. | Medium |
| High | weather_engine.py | The module has no alternate-source or cached-file recovery path when a download fails. | Introduce a fallback strategy that uses the previous successful local file or a known alternate URL when the primary datamart request fails. | Medium |
| High | seasonal_weather.py | Seasonal weather downloads fail fast and rely on current-weather fallback, but the download path has no retry or timeout-specific recovery behavior. | Add retry handling around the download function and preserve clear status metadata for failed vs. fallback cases. | Medium |
| Medium | seasonal_weather.py | Fallback selection is based on a hard-coded list of candidate stations and may not reflect the current station network state. | Keep the existing fallback behavior but make the candidate list configurable and document the fallback precedence. | Low |
| High | hrdps_blight_forecast.py | The WMS capability fetch and feature-info requests have no retry policy, making transient service failures likely to break forecast generation. | Add bounded retries for capability and feature-info requests with explicit handling for timeout, HTTP error, and connection errors. | Medium |
| Medium | hrdps_blight_forecast.py | The code uses a broad exception path for per-hour forecast requests and can still produce incomplete records without clear operational context. | Keep the existing single-layer fallback behavior, but add structured diagnostics for retry attempts, per-hour failures, and partial record degradation. | Medium |
| Medium | hrdps_blight_forecast.py | The threaded request pattern can amplify failures during service instability because many requests are issued in parallel. | Add a conservative concurrency cap and a retry budget per request to reduce burst failures and improve stability. | Medium |
| Medium | eccc_citypage_forecast.py | Forecast XML discovery and download paths rely on single attempts and do not retry transient failures. | Add retries for directory listing and XML download requests, especially around transient HTTP errors and timeouts. | Medium |
| Medium | eccc_citypage_forecast.py | A failed XML fetch can cause the whole station run to fail unless wrapped at a higher level. | Preserve the existing high-level wrapper, but add local recovery around fetch/parse failures so each station returns a clear status rather than crashing unexpectedly. | Low |
| Medium | weather_engine.py / seasonal_weather.py / hrdps_blight_forecast.py / eccc_citypage_forecast.py | Exception handling is broad in several places, which can mask the true root cause of a failure. | Replace broad exception handling with targeted exception classes or targeted exception branches while preserving current user-facing status values. | Low-Medium |

## 9. Overall assessment

The current implementation already includes several useful reliability mechanisms:
- explicit timeout parameters,
- local fallback paths for some seasonal/forecast scenarios,
- validation/status reporting after weather downloads,
- partial recovery when some forecast variables are missing.

The main gaps are not a lack of error handling altogether, but a lack of consistent, operationally robust handling for transient network failures. The highest-risk improvement areas are retry logic, more explicit fallback recovery for weather downloads, and better structured diagnostics for forecast retrieval failures.
