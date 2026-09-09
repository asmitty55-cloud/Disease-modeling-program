# Deployment Guide

This guide explains how to install, configure, and run the NL Agricultural Decision Support Platform in a local environment without developer assistance. It is written for a technically competent operator who needs to get the system working from a clean checkout.

---

## 1. Platform overview

The platform combines weather observations, forecast context, disease-model logic, station metadata, and data-quality reporting into a single backend-driven workflow.

The active design is registry-based:

- Model metadata is defined in the model registry.
- Model execution handlers are defined in the execution registry.
- Station records are defined in the station registry.
- Weather-provider metadata is defined in the weather-provider registry.
- A dispatcher resolves provider logic for each station.

This means the platform is meant to be configured through metadata files and registry entries rather than by editing model-specific code paths for each new station or provider.

### Current runtime model registry

The active model registry currently includes:

- `blight` -> `blight.json`
- `delia` -> `delia.json`

These are the persistent output names used by the application and should remain consistent when running the backend.

### Current weather-provider stack

The active provider registry includes:

- `env_canada_datamart`
- `env_canada_climate_archive`
- `env_canada_citypage`
- `local_csv`

The normal historical observation flow is:

1. DataMart request
2. Climate Archive fallback
3. local cache or previously-written weather artifacts if available

The local CSV provider is a proof-of-concept non-ECCC source and is designed for testing alternate weather inputs without changing the core model logic.

---

## 2. Installation steps

### Requirements

- Python 3.10 or newer recommended
- Git
- Access to the project directory
- Network connectivity for Environment Canada weather downloads
- Optional: virtual environment tooling such as `venv` or `conda`

### Recommended setup

From the project root:

```bash
python -m venv .venv
. .venv/bin/activate   # Linux/macOS
# or
.venv\Scripts\activate # Windows PowerShell
```

Then install project dependencies:

```bash
pip install --upgrade pip
pip install Flask requests pytest pytest-cov coverage
```

If the repo provides a dev requirements file, it may also be used:

```bash
pip install -r requirements-dev.txt
```

If the project is already set up in your environment, you can skip this step and just verify the interpreter is the same one used for tests and execution.

### Working directory

Run all commands from the repository root, for example:

```bash
cd "C:\path\to\Disease modeling program"
```

The platform expects the repo root to contain things such as:

- `backend.py`
- `app.py`
- `stations.json`
- `production_sites.json`
- `data/`
- `config/`
- `tests/`

---

## 3. Running tests

Use pytest from the project root:

```bash
python -m pytest tests/ -q
```

To generate coverage data:

```bash
python -m pytest tests/ --cov=. --cov-report=term-missing
```

The project’s current test baseline is expected to pass before deployment or handoff. A green run is the minimum validation step before using the backend operationally.

---

## 4. First backend run

The main backend entry point is `backend.py`.

### Single station run

```bash
python backend.py --station deerlake
```

### All enabled stations

```bash
python backend.py --all-stations
```

### All enabled production sites

```bash
python backend.py --all-sites
```

### Disable downloads and use cached weather where available

```bash
python backend.py --station deerlake --no-download
```

### Example output behavior

The backend will:

- resolve the target station or site
- identify the appropriate weather source
- load or generate weather records
- run eligible model handlers
- write JSON outputs under `data/models/<target_id>/`
- apply forecast projection metadata if forecasting is available

The application preserves the established file naming contract, including:

- `delia.json`
- `blight.json`

---

## 5. Station configuration

Station configuration lives in `stations.json`.

Each station entry should include the fields expected by the station registry, including at minimum:

- `id`
- `name`
- `province`
- `enabled`
- `provider_id`
- `models_supported`
- optional location metadata such as `lat`, `lon`, `elevation_m`

Example pattern:

```json
{
  "id": "deerlake",
  "name": "Deer Lake A",
  "province": "NL",
  "enabled": true,
  "provider_id": "env_canada_datamart",
  "models_supported": ["delia", "blight"],
  "lat": 49.2,
  "lon": -57.4,
  "update_enabled": true
}
```

### Important notes

- Station IDs are used as the target IDs in the backend.
- `enabled` and `update_enabled` control whether a station participates in operational runs.
- `provider_id` determines which weather-provider registry definition the station resolves to.
- `models_supported` determines whether a model is eligible for that station.

The station registry is the authoritative source for station identity and metadata. Do not hardcode station-specific logic in the core runtime.

---

## 6. Weather provider configuration

Weather provider definitions are defined in the registry layer and are intended to be configuration-driven, not hardcoded in runtime logic.

The current provider entries are registered in `weather_provider_registry.py`.

### Provider types

#### `env_canada_datamart`

Used for hourly ECCC observation downloads.

Typical behavior:

- fetches hourly climate observations
- supports historical raw weather records
- is the preferred observation source for standard station processing

#### `env_canada_climate_archive`

Used as a fallback historical observation source.

Typical behavior:

- used when DataMart returns a missing or failed result
- supports hourly archive retrieval for historical coverage

#### `env_canada_citypage`

Used for forecast or city-page style data.

Typical behavior:

- supports forecast retrieval patterns
- not the primary hourly observation source

#### `local_csv`

Proof-of-concept provider for custom or non-ECCC sources.

Typical behavior:

- reads a local CSV file
- maps a weather station to a file path
- provides historical records without requiring an external API

### Provider metadata pattern

Each provider definition may include metadata such as:

- `country`
- `region`
- `source`
- `fetch_format`

Station provider metadata may also include custom values such as a `file_path` for local CSV usage.

---

## 7. Local CSV example

The local CSV provider is intended for demonstration and custom-data integration without changing the main disease-model execution path.

Example station metadata:

```json
{
  "id": "custom_station",
  "name": "Custom Station",
  "province": "NL",
  "enabled": true,
  "provider_id": "local_csv",
  "models_supported": ["delia", "blight"],
  "provider_metadata": {
    "file_path": "C:/data/custom_weather/custom_station.csv"
  }
}
```

The CSV should contain hourly rows with fields similar to:

```csv
timestamp,temperature,humidity,precipitation,wind_speed,wind_direction
2026-01-01T00:00:00,0.2,84,0.0,12.5,150
2026-01-01T01:00:00,-0.4,86,0.1,11.0,160
```

The provider reads the file and returns a normalized record set. This is useful when testing a non-ECCC source without rewriting the model logic.

---

## 8. Model configuration

Model configuration is registry-driven.

Active model definitions live in `model_registry.py` and are registered as model entries.

Current entries:

- `blight` – Potato late blight
- `delia` – Cabbage root maggot / Delia radicum

Each registry entry contains:

- model id
- human-readable name
- output file name
- enabled status
- description

The output file contract is currently fixed and must remain stable to preserve existing runtime outputs and downstream expectations.

### Model execution wiring

Execution handlers are registered in `model_execution_registry.py`.

This is the boundary between the registry and the actual model runner functions. It allows the runtime to call the proper model-specific code without needing an explicit hardcoded model switch in the main orchestration paths.

---

## 9. Architecture references

The project includes several architecture references that explain the intended platform direction and the registry structure:

- [PLATFORM_ARCHITECTURE.md](PLATFORM_ARCHITECTURE.md)
- [MODEL_REGISTRY_ARCHITECTURE.md](MODEL_REGISTRY_ARCHITECTURE.md)
- [MODEL_EXECUTION_ARCHITECTURE.md](MODEL_EXECUTION_ARCHITECTURE.md)
- [STATION_REGISTRY_ARCHITECTURE.md](STATION_REGISTRY_ARCHITECTURE.md)
- [WEATHER_PROVIDER_ARCHITECTURE.md](WEATHER_PROVIDER_ARCHITECTURE.md)

These documents describe the intended runtime contract and the platform’s registry-first design.

---

## 10. Troubleshooting

### Test failures

If tests fail, first verify the environment is using the intended Python interpreter:

```bash
python --version
python -m pytest tests/ -q
```

If the environment is inconsistent, recreate the virtual environment and reinstall dependencies.

### Station not found

Check that:

- the station ID exists in `stations.json`
- the station is marked `enabled`
- the target ID matches the registry value exactly

### Weather download fails

This system is designed to use Environment Canada sources, and some requests may fail transiently or return partial data.

Typical checks:

- confirm network access
- confirm the station has a valid `provider_id`
- retry using a cached data set if needed
- confirm the fallback provider chain is active

### Output files missing

Verify the model is enabled and the station supports that model.

Check:

- `MODEL_REGISTRY` entries
- `stations.json` `models_supported`
- `backend.py` execution flow for selected target IDs

### Local CSV provider validation fails

Check that:

- the station `provider_id` is `local_csv`
- `provider_metadata.file_path` is set and points to an existing file
- the CSV header names match the expected fields

---

## 11. Current limitations

The current platform is functional for the present runtime but it still has clear operational limitations.

### 1. Registry-driven architecture is partial but functional

The platform uses registries for metadata and execution, but some operational logic still includes explicit behavior branches for Delia and Blight to preserve compatibility with existing workflow and output contracts.

### 2. Local CSV provider is proof-of-concept only

The local CSV provider is intended for experimentation and controlled integration. It does not represent a full multi-source plugin framework.

### 3. Weather source behavior is still ECCC-centric

The main operational path and fallback logic are still heavily aligned with Environment Canada services and their data access patterns.

### 4. Output contract is intentionally preserved

The platform preserves current output filenames and response structures. This is important for stability, but it also means new model or provider types must be introduced carefully so they do not break downstream consumers.

### 5. Forecast support remains model- and source-dependent

Forecast availability depends on source configuration, station metadata, and model capability. Forecasts are not universal across all stations or all model types.

---

## Recommended operational checklist

Before a production or handoff run, validate these items:

1. Python environment and dependencies are installed.
2. `stations.json` contains the intended stations and correct `provider_id` values.
3. `production_sites.json` reflects the intended production targets.
4. `pytest` runs cleanly.
5. A single target run succeeds.
6. An all-stations run succeeds without unexpected missing outputs.
7. Output JSON files are written in the expected directories.

If all of the above pass, the platform is in a good state for operational use on the current codebase.

---

## Summary

This platform is designed to run as a registry-backed agricultural decision-support system with a stable weather-model output contract. The operational focus is to keep current behavior working while making station, model, and provider metadata more maintainable and easier to extend.

For routine operation, use the backend CLI, validate the test suite, and confirm that the station registry and provider metadata match the intended environment before executing broad production runs.
