# Disease Modeling Platform

## Elevator pitch

This project is a configurable disease-modeling platform for agricultural decision support. It is designed to coordinate weather ingestion, station selection, model execution, forecast integration, and data-quality reporting without locking the system to a single region, dataset, or model implementation.

In practical terms, the platform is a reusable foundation for weather-driven crop and pest risk modeling, with the current codebase demonstrating two operational model flows: Delia and late blight. The system is structured so that new stations, weather providers, and model definitions can be added through registry metadata and configuration rather than by modifying the runtime core.

---

## Key features

- Registry-backed model metadata and execution dispatch
- Station registry with provider assignment and model eligibility metadata
- Weather-provider registry supporting multiple source types
- Historical weather fallback flow with provider handoff
- Forecast integration and post-processing hooks
- Local CSV proof-of-concept provider for non-ECCC sources
- Transparent output metadata and data-quality annotations
- Backend execution for single-station, all-station, and site-based runs
- Extensible architecture intended for adaptation beyond any single jurisdiction

---

## Quick start

### 1. Install dependencies

From the project root:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\activate

python -m pip install --upgrade pip
pip install Flask pytest pytest-cov coverage
```

Or use the project dev requirements file if present:

```bash
pip install -r requirements-dev.txt
```

### 2. Run the test suite

```bash
python -m pytest tests/ -q
```

### 3. Run the backend

Single station:

```bash
python backend.py --station deerlake
```

All enabled stations:

```bash
python backend.py --all-stations
```

Disable downloads and use cached weather where available:

```bash
python backend.py --station deerlake --no-download
```

For a full operator walkthrough, see [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md).

---

## Architecture overview

This project follows a registry-first architecture intended to keep configuration separate from execution logic.

### Core layers

- Model registry: defines which models exist and their output files
- Execution registry: binds model IDs to runtime handlers
- Station registry: defines station identity, location, provider assignment, and supported models
- Weather provider registry: defines external weather data providers and fallback sources
- Provider dispatcher: resolves provider implementation for a station
- Backend orchestrator: resolves targets, loads weather, runs model handlers, and persists results

This keeps the platform configurable while preserving the current application behavior and output naming.

---

## Supported providers

The active provider registry includes the following provider types:

- `env_canada_datamart` – Environment Canada hourly observation source
- `env_canada_climate_archive` – fallback historical weather source
- `env_canada_citypage` – forecast-oriented provider path
- `local_csv` – proof-of-concept custom/local weather source

The production path remains weather-data driven, but the platform is not restricted to a single provider implementation.

---

## Supported models

The current registry-backed model set includes:

- `delia` – Delia radicum / cabbage root maggot seasonal model
- `blight` – potato late blight risk model

Each model has a registry definition and an execution handler, which allows the runtime to discover and execute them without hardcoded model enumeration in the main orchestration logic.

---

## Current limitations

This platform is functional and configurable, but it still has important constraints:

- The active runtime preserves established names and output contracts for compatibility
- Forecast availability remains source- and model-dependent
- The local CSV provider is intentionally a proof-of-concept, not a full plugin framework
- The observability and model orchestration layers are still optimized around the current model set while the registry architecture matures
- Some legacy behavior branches remain where compatibility with existing outputs is required

---

## Roadmap

Planned evolution for the platform includes:

1. Broader registry-driven model discovery and configuration validation
2. Additional provider adapters beyond the Environment Canada and local CSV paths
3. Cleaner separation between provider metadata and provider execution policy
4. Expanded configuration validation and deployment guardrails
5. Broader multi-region and multi-crop model support
6. More formal documentation for configuration authoring and operational deployment

---

## Intended audience

This platform is designed for:

- agricultural model operators
- technical staff configuring stations and weather sources
- developers adapting the platform for additional regions or crops
- domain specialists who need transparent weather-driven risk outputs
- teams building decision-support systems that require explainable weather/model workflows

The project is purposely written as a platform abstraction, not as a single-purpose Newfoundland-only application.

---

## References

- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- [PLATFORM_ARCHITECTURE.md](PLATFORM_ARCHITECTURE.md)
- [MODEL_REGISTRY_ARCHITECTURE.md](MODEL_REGISTRY_ARCHITECTURE.md)
- [MODEL_EXECUTION_ARCHITECTURE.md](MODEL_EXECUTION_ARCHITECTURE.md)
- [STATION_REGISTRY_ARCHITECTURE.md](STATION_REGISTRY_ARCHITECTURE.md)
- [WEATHER_PROVIDER_ARCHITECTURE.md](WEATHER_PROVIDER_ARCHITECTURE.md)

---

## Summary

This repository is a configurable disease-modeling platform with a registry-based design, real weather provider support, forecast hooks, and model execution orchestration. It is ready to serve as a foundation for agricultural disease modeling while continuing to preserve the current application behavior and output contract.





Future Expansion

The framework can support additional modules including:



Swede Midge

Onion Maggot

Flea Beetles

Clubroot

Additional diseases

Additional forecast products

Additional production sites



without redesigning the underlying architecture.

