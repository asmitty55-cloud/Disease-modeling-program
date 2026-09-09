# Weather Provider Architecture

## Purpose

This document describes the current weather-provider architecture, the assumptions baked into the existing Environment Canada implementation, and the target provider registry design needed to support user-supplied weather sources from other countries or regions with no application code changes.

This is a design document only. It does not implement provider registry logic.

---

## 1. Current weather-provider architecture

### 1.1 Current implementation shape

The current weather system is built around a single primary provider: Environment Canada (ECCC), with a fallback path to the ECCC Climate Archive and local cached data.

The architecture is effectively:

1. station metadata identifies a source station
2. weather_engine resolves the station and fetches raw weather records
3. raw data is parsed into normalized hourly weather records
4. validation checks determine whether the data is usable for model execution
5. backend selects the station/weather data needed for Delia and blight outputs

The current code path is concentrated in:
- `weather_engine.py`
- `config/endpoints.py`
- `config/runtime.py`
- `station_manager.py`
- `backend.py`

### 1.2 Provider behavior today

The current implementation assumes that the weather source is ECCC and that each station has a Climate ID or equivalent identifier that maps directly to ECCC hourly observation files.

The runtime flow includes:
- URL generation for DataMart hourly CSV downloads
- fallback URL generation for Climate Archive HTML access
- raw CSV parsing into normalized station records
- validation for usable temperature and RH rows
- local-file fallback behavior through cached weather output

The key design fact is that provider logic and station logic are not separated cleanly today. The station record carries provider-specific identifiers, and the runtime fetch functions are coded directly around ECCC conventions.

### 1.3 Current provider fallback chain

The current code path shows an implicit built-in provider chain:

- primary: DataMart hourly CSV
- secondary: Climate Archive hourly HTML
- tertiary: local cached weather files / previously downloaded raw data

This logic appears in the weather-engine flow and is validated by the project’s backend and reliability work. The fallback path is not a generic provider abstraction; it is an ECCC-specific workflow implemented directly in the engine.

---

## 2. Environment Canada assumptions

The ECCC assumptions are embedded across the codebase and should be treated as explicit provider constraints rather than hidden implementation details.

### 2.1 Station and fetch assumptions

The current system assumes:
- weather stations are ECCC climate stations
- station records include ECCC-style identifiers such as `climate_id`, `station_id`, `wmo_id`, and `tc_id`
- hourly datasets are available through a DataMart-style CSV endpoint
- archive retrieval relies on `climate.weather.gc.ca` query patterns
- fetched records are hourly and compatible with the existing parse schema

This is visible in:
- `config/endpoints.py` where DataMart and Climate Archive bases are hardcoded
- `config/runtime.py` where runtime defaults such as retry count and timeouts are tuned for ECCC transport behavior
- `weather_engine.py` where the parser expects specific column names and time formats

### 2.2 Data assumptions

The parser and validation pipeline also assume that the weather records include:
- `datetime`
- temperature
- dew point or equivalent humidity data
- relative humidity
- optional precipitation and weather text

The validation logic counts usable rows based on `temp_c` and `rh` being present in the same hourly observations. This means the provider contract is not just a fetch API; it is a normalized hourly weather feed with required fields for the model pipeline.

### 2.3 Provider-specific behavior and fallback

The ECCC-specific fallback logic includes:
- retrying download requests
- handling 404 or HTTP failures
- switching from DataMart to Climate Archive when a direct DataMart URL fails
- parsing fallback HTML pages and normalizing values into the same model-ready record format

This is valid as a provider-specific implementation, but it should be treated as an adapter layer rather than as core domain logic.

---

## 3. Target provider interface

The target architecture should not depend on ECCC as a hardcoded source. Instead, the weather system should depend on a generic weather-provider interface.

### 3.1 Goal

A user in another country should be able to provide:
- a provider type
- a station registry for that provider
- supporting fetch and validation rules
without altering core application logic.

### 3.2 Interface concept

A weather provider should implement the following responsibilities:

- `identify_station(station_record)`
  - resolve the provider-specific station identifier for the configured location

- `fetch_station_data(station_record, year=None, month=None, day=None)`
  - retrieve raw weather data for a given station and time window

- `parse_raw_data(raw_payload, station_record)`
  - convert provider-native output into normalized hourly weather records

- `validate_records(records)`
  - return counts, quality flags, and a provider-specific validation status

- `fallback_chain(station_record, year=None, month=None, day=None)`
  - define ordered fallback behavior for missing or unusable source data

- `normalize_record(record)`
  - ensure downstream model consumers see the same schema regardless of provider

### 3.3 Normalized record contract

Downstream model logic should consume a standardized hourly weather shape, for example:

```json
{
  "datetime": "2026-06-01T12:00:00",
  "date": "2026-06-01",
  "hour": 12,
  "temp_c": 16.2,
  "dewpoint_c": 10.4,
  "rh": 71,
  "precip_mm": 0.2,
  "wind_kmh": 18,
  "weather": "Partly cloudy",
  "source": "provider_name",
  "provider": "environment_canada",
  "quality": "observed",
  "filled": false,
  "quality_flags": []
}
```

This keeps the model and backend logic provider-neutral.

---

## 4. Provider registry design

### 4.1 Design principle

The provider registry should be declarative and external to the application code. The application should select a provider by config, not by hardcoded branches.

### 4.2 Registry structure

Conceptually:

```json
{
  "providers": {
    "environment_canada": {
      "type": "environment_canada",
      "enabled": true,
      "module": "providers.environment_canada",
      "base_url": "https://dd.weather.gc.ca/today/climate/observations/hourly/csv",
      "fallbacks": [
        "climate_archive",
        "local_cache"
      ],
      "schema": {
        "temp_field": "TEMP",
        "rh_field": "REL_HUM",
        "datetime_field": "Date/Time (LST)"
      }
    },
    "custom_csv_provider": {
      "type": "custom_csv_provider",
      "enabled": false,
      "module": "providers.custom_csv",
      "base_url": null,
      "fallbacks": [
        "local_file"
      ]
    }
  }
}
```

### 4.3 Provider registry responsibilities

The registry should define:
- provider identity and type
- module/class path or adapter entry point
- endpoint configuration
- request timeout and retry behavior
- normalized record mapping rules
- fallback ordering
- custom validation rules if needed

This lets the application configure providers by environment without code edits.

### 4.4 Station-to-provider binding

Each station should reference its provider in a stable way, rather than embedding ECCC-only assumptions directly in the station record.

Example concept:

```json
{
  "id": "cormack_rcs",
  "provider_id": "environment_canada",
  "provider_station_key": "8401295",
  "location": {
    "lat": 49.321953,
    "lon": -57.393336
  }
}
```

This means provider selection is explicit and user-configurable.

---

## 5. Migration roadmap

### Phase 1: Separate provider code from core weather flow

Document the current ECCC-specific implementation and identify all provider-coupled functions.

Tasks:
- isolate fetch URL generation into provider adapter boundaries
- isolate raw CSV parsing rules
- isolate validation rules as provider-specific output

No behavior change; design only.

### Phase 2: Introduce normalized weather contract

Standardize the hourly record format consumed by the rest of the app.

Tasks:
- define a shared normalized weather-schema contract
- map all current ECCC fields into that schema
- keep the rest of the model pipeline working against normalized records only

### Phase 3: Add provider registry config

Externalize provider configuration from code.

Tasks:
- add a provider registry file or config map
- let station definitions reference a provider by ID
- allow provider-specific settings to be configured by environment

### Phase 4: Add adapter layer for ECCC and alternate providers

Implement provider adapters behind a common interface.

Tasks:
- maintain ECCC adapter for current behavior
- add custom provider adapter pattern for future sources
- keep local cache as a common fallback adapter or provider option

### Phase 5: Support user-defined providers without code changes

Allow users in other countries to define a custom provider and station list in config files.

Tasks:
- support custom endpoint config
- document required fields and provider-specific normalization rules
- ensure model pipeline remains provider-neutral

---

## 6. Files affected

This design spans the current weather-provider implementation and the station/config surfaces that depend on it.

### Current provider implementation
- `weather_engine.py` — fetch, parse, fallback, validation, and normalization logic
- `config/endpoints.py` — ECCC-specific endpoint configuration
- `config/runtime.py` — runtime behavior and retry defaults
- `config/settings.py` — old legacy settings that still embed station/provider defaults

### Station and orchestration integration
- `stations.json` — station registry; currently assumes ECCC identifiers
- `station_manager.py` — validation and quality scoring tied to provider-specific data usability
- `backend.py` — loads station/weather data for model execution

### Model and downstream consumption
- `delia_model.py` — expects normalized hourly weather data
- `blight_model.py` — expects weather rows with expected temperature, humidity, and date fields
- `network_gapfill.py` — operates on the normalized weather record shape

### Supporting config
- `config/paths.py` — storage paths for raw and generated weather files
- `config/model_defaults.py` — model defaults, not provider-specific, but part of the downstream contract

---

## Migration principle

The provider refactor should keep the model pipeline stable while moving the weather source decisions to configuration and adapters.

The discipline is:
- keep the normalized weather contract stable
- isolate provider-specific fetch/parse rules behind adapters
- make station definitions provider-agnostic by ID reference
- treat fallback behavior as a provider concern, not a core application concern

This preserves current behavior while enabling future support for weather sources outside Environment Canada without touching core application code.

---

## Summary

The current architecture is working, but it is tightly coupled to Environment Canada at the provider and station metadata level. The target design is a provider registry with a common interface, explicit provider configuration, and a normalized weather record contract. That design allows users in other countries to supply their own weather providers and station definitions without modifying the application’s core logic.
