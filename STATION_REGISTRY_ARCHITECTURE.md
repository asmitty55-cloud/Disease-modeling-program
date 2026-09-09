# Station Registry Architecture

## Purpose

This document describes the current station architecture, the target configurable station registry, and the migration path required to support future weather-provider and model-registry configuration without code changes.

This is a design document only. It does not implement new runtime registry logic.

---

## 1. Current station architecture

### 1.1 stations.json

The current source-of-truth station registry is a flat JSON file at the project root: `stations.json`.

What it currently contains:
- station identity: `id`, `name`, `province`, `lat`, `lon`, `elevation_m`
- provider metadata: `climate_id`, `station_id`, `wmo_id`, `tc_id`
- operational metadata: `role`, `enabled`, `update_enabled`, `models_supported`, `potential_models_supported`, `radius_km`, `status`, `validation_*`, `notes`
- weather adaptation state: whether the station is enabled, validated, and usable for Delia/blight execution

This file is loaded by `weather_engine.py` and by the backend when resolving targets and candidate stations.

Important behavior today:
- station records are treated as static configuration
- the registry is implicitly coupled to Environment Canada (ECCC) station identifiers
- model support is encoded as an array on each station record
- data-quality and validation flags are stored as fields in the same record rather than a separate validation model

### 1.2 station_manager.py

`station_manager.py` is the current station validation and scoring layer.

Responsibilities:
- ensure the station directory exists
- validate local CSVs for each station
- test downloadable year data
- score station quality based on usable temp/RH records
- determine whether a station supports Delia and/or blight
- rank station candidates and assign role / radius

Key logic today:
- `validate_local_csv(station)` confirms a local station CSV and determines whether it has enough usable weather data
- `validate_downloads(station, years_to_test)` exercises the current provider download pipeline for a station
- `determine_model_support(...)` decides whether the model set should include Delia, blight, or neither
- `role` and `radius_km` are derived from current score thresholds such as primary, supplementary, and candidate

This is effectively the current registry quality layer, but it is still embedded in a procedural workflow instead of a reusable registry abstraction.

### 1.3 weather_engine.py

`weather_engine.py` is the concrete weather-provider execution layer for the station data flow.

Responsibilities:
- load the station list from `stations.json`
- resolve location-specific paths for station weather output
- locate raw/local CSVs via `station_csv_candidates(...)` and `find_station_csv(...)`
- parse raw weather files into normalized hourly records
- fetch data from Environment Canada endpoints
- apply fallback logic and gap-fill handling
- produce per-station hourly weather payloads and status metadata

Important architecture facts:
- weather data is not fetched generically by provider abstraction; it is tied to ECCC CSV conventions and URL formats
- station identity is used to derive directories and file names: `WEATHER_DIR / station_id / weather.json`
- station metadata (`climate_id`, `station_id`, and special-case IDs) is used directly to drive fetch logic
- the engine treats the station as the active weather source, while the site-to-station selection happens outside it

The station is therefore more than a descriptor; it is a runtime configuration object for a weather source and validation state.

### 1.4 backend.py

`backend.py` orchestrates the chosen station/site target and the downstream model execution pipeline.

Responsibilities:
- load stations and production sites
- resolve a target by ID as either a production site or a weather station
- call station selection logic
- load or update current weather for the chosen station
- run Delia or blight models for the selected weather data
- apply forecast and field observation layers

Key station-related behavior:
- `resolve_target(...)` resolves either a site or a station
- `station_selection_for_target(...)` calls the site-level station-selection logic when the target is a production site
- `load_or_update_current_weather(...)` ensures the station weather payload is available before model execution

Current architectural pattern:
- registry data is read at runtime
- model support and operational decisions are derived from station metadata plus validation scores
- the backend assumes a single weather source model with a station-driven fallback sequence

---

## 2. Target station schema

The target architecture should be a provider-aware, declarative registry that separates static station metadata from runtime-derived validation and operational state.

### 2.1 Design goal

A user should be able to configure:
- weather providers
- stations
- models
without changing code.

This means the registry should define data contracts, not hardcoded logic paths.

### 2.2 Target schema

A future station registry should look conceptually like this:

```json
{
  "id": "cormack_rcs",
  "name": "Cormack RCS",
  "province": "NL",
  "country": "CA",
  "enabled": true,
  "role": "supplementary",
  "provider": {
    "type": "environment_canada",
    "station_key": "8401295",
    "climate_id": "8401295",
    "source_ids": {
      "station_id": "",
      "wmo_id": "71367",
      "tc_id": "ACM"
    },
    "base_url": "https://dd.weather.gc.ca/today/climate/observations/hourly/csv",
    "fetch_mode": "hourly_csv",
    "fallback_chain": [
      "datamart",
      "climate_archive",
      "local_cache"
    ]
  },
  "location": {
    "lat": 49.321953,
    "lon": -57.393336,
    "elevation_m": 165.8,
    "region": "western_nl"
  },
  "models": {
    "supported": ["delia", "blight"],
    "eligible": ["delia", "blight"],
    "preferred": ["delia", "blight"]
  },
  "selection": {
    "radius_km": 35,
    "priority": 2,
    "auto_select": true,
    "candidate_for_sites": true
  },
  "weather": {
    "local_csv_path": "data/weather/cormack_rcs/raw.csv",
    "cache_path": "data/weather/cormack_rcs/weather.json",
    "status": "validated_local_csv",
    "last_validation_at": "2026-06-26T14:36:39",
    "coverage_start": "2026-01-01",
    "coverage_end": "2026-12-31",
    "gapfill": {
      "max_gap_hours": 3,
      "allow_backfill": true
    }
  },
  "validation": {
    "score": 60,
    "usable_temp_records": 720,
    "usable_rh_records": 720,
    "usable_temp_and_rh_records": 720,
    "supports_delia": true,
    "supports_blight": true,
    "notes": []
  },
  "metadata": {
    "operator": "ECCC - MSC",
    "notes": "Station has enough usable weather data for: blight, delia"
  }
}
```

### 2.3 Separation of concerns

The target registry should separate:
- static station identity and provider configuration
- operational station state (enabled, selected, status)
- quality validation output
- model eligibility derived from current data quality
- site/target assignment rules

This avoids mixing long-lived configuration with transient validation artifacts.

---

## 3. Environment Canada assumptions

The current implementation assumes Environment Canada is the weather provider and is specifically built around the ECCC data model.

Key assumptions:
- stations are identified using ECCC climate IDs and optional station/WMO/transport codes
- hourly weather is fetched from ECCC CSV endpoints
- raw data follows a specific CSV schema and naming conventions
- row parsing is tolerant to multiple header variants and encoding issues
- fallback behavior is expected when DataMart fails or returns 404s
- current fetch logic is tightly coupled to the hourly climate observations service

These assumptions are visible in:
- `weather_engine.py` URL builders and CSV parsing
- `station_csv_candidates(...)`
- `load_eccc_csv(...)`
- `station_manager.py` validation logic for temperature and RH usability

The registry design should keep these assumptions explicit rather than hidden in code paths. That future-proofs the system for alternate providers without rewriting the model pipeline.

Important design implication:
- provider adapters should implement a consistent interface for fetch, parse, validate, and fallback, while the station registry remains provider-agnostic

---

## 4. Newfoundland-specific assumptions

The current production configuration is Newfoundland-focused and assumes a region-specific station network and data context.

Current context:
- province is set to `NL`
- all enabled stations are Newfoundland stations
- station geometry is localized around the island and coastal weather network
- the weather-engine logic is optimized for ECCC station IDs used in Atlantic Canada
- site selection and candidate radius logic are tuned to a provincial geography and local climate station spacing

Specific assumptions visible in the dataset:
- station IDs are localized to Newfoundland and Labrador climate records
- candidate radius values and role definitions reflect nearby weather support for field sites
- model support and validation thresholds are treated as station viability checks rather than site-agnostic defaults

Migration implication:
- the registry must allow region-specific defaults without hardcoding Newfoundland as a special case in the model logic
- station metadata should be declarative, and region policies should be applied through rules or defaults rather than custom code branches

---

## 5. Migration plan

### Phase 1: Stabilize registry contract

Document the current station record shape and convert it into a formal schema contract without changing behavior.

Tasks:
- identify existing required fields and optional fields
- define provider metadata contract separately from validation metadata
- separate canonical station data from derived quality state

Output:
- a registry schema document and validation rules
- no runtime behavior change

### Phase 2: Introduce provider abstraction

Create a provider-based model behind the station registry.

Tasks:
- define a common provider interface for weather fetch, parse, validation, and fallback
- map the current ECCC implementation into a provider adapter
- keep the station object generic while the adapter implements ECCC-specific behavior

Output:
- weather provider configuration is externalized
- station data can point to different provider implementations without code changes

### Phase 3: Split registry from validation state

Move runtime validation results out of the static registry entry.

Tasks:
- keep canonical station metadata in one registry
- store validation outputs in separate records or derived snapshots
- preserve model eligibility as a derived property

Output:
- station configuration remains stable
- validation state can be refreshed without mutating the base station definition

### Phase 4: Add rule-driven model eligibility

Convert hardcoded model support logic into registry rules and thresholds.

Tasks:
- define model eligibility rules in config instead of procedural code
- allow threshold tuning by region or provider
- permit station role and candidate selection to be derived from registry-defined policy

Output:
- model support is configured through registry inputs and policy defaults

### Phase 5: Add multi-provider support

Broaden the station registry beyond Environment Canada.

Tasks:
- add alternate provider adapters
- allow multiple providers per station or multiple weather-source priorities per station
- maintain local fallback and cache logic per provider

Output:
- users can configure weather providers without code modifications

---

## 6. Files affected

The current design is spread across several files and should be treated as the migration surface.

### Core station and registry files
- `stations.json` — current station registry data source
- `station_manager.py` — validation, scoring, role assignment, and model support decisions

### Weather-provider execution files
- `weather_engine.py` — provider-specific fetch, parse, validation, and cache generation
- `config/endpoints.py` — environment-specific provider endpoint definitions
- `config/runtime.py` — runtime behavior and retry/fallback defaults
- `config/settings.py` — current legacy settings that still include station defaults and thresholds

### Orchestration and downstream execution files
- `backend.py` — resolves targets, selects stations, and runs model workflows
- `network_gapfill.py` — donor selection and weather-data completion logic
- `seasonal_weather.py` — seasonal weather coverage checks and cache completeness
- `forecast_engine.py` — forecast selection by station and output context

### Model configuration files
- `config/model_defaults.py` — current model default constants
- `delia_model.py` — Delia configuration dependence
- `blight_model.py` — blight thresholds and daily risk logic

### Supporting infrastructure
- `config/paths.py` — root directory and file paths
- `utils/json_utils.py` — JSON loading/saving helpers
- `utils/path_utils.py` — filesystem resolution helpers

---

## Migration principle

The registry migration should preserve the current behavior while separating configuration from implementation.

The important rule is:
- do not move the data model into a new abstraction until the current station behavior is encoded and tested
- do not change formulas or provider logic during the registry refactor
- treat provider adapters and registry configuration as separate concerns

This makes the eventual move to future configurable weather providers and model registries a safe, incremental architecture change instead of a large rewrite.

---

## Summary

The current system already behaves like a station registry, but it is embedded in procedural code and static JSON. The target design is a provider-aware, declarative station registry with explicit provider metadata, validation state, selection rules, and model eligibility. That design supports future weather-provider and model-registry work without requiring code changes for routine configuration updates.
