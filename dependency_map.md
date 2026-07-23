# Dependency Map

## High-level runtime flow

1. The entrypoint in app.py serves the web UI and API.
2. backend.py orchestrates the full pipeline for a target station or production site.
3. weather_engine.py loads weather observations, validates them, and writes weather.json/status.json payloads.
4. network_gapfill.py performs station selection and temperature gapfilling.
5. delia_model.py and blight_model.py build model outputs from weather data.
6. forecast_engine.py and forecast_projection.py enrich model outputs with forecast guidance.
7. observation_engine.py appends field observations and overrides for Delia.
8. Outputs are written under data/models/<target_id>/ and data/weather/<station_id>/.

## Module dependencies

### Entrypoints
- app.py
  - Depends on: network_gapfill.py
  - Serves: UI/API endpoints and target resolution helpers

- backend.py
  - Depends on: weather_engine.py, delia_model.py, blight_model.py, forecast_engine.py, forecast_projection.py, seasonal_weather.py, network_gapfill.py, observation_engine.py
  - Responsible for orchestration and output generation

### Weather ingestion and quality
- weather_engine.py
  - Depends on: stations.json and external ECCC-style weather sources
  - Produces: data/weather/<station_id>/weather.json and status.json

- network_gapfill.py
  - Depends on: stations.json and existing weather payloads
  - Produces: gapfilled weather data and station-to-site resolution logic

- seasonal_weather.py
  - Depends on: external weather data and station metadata
  - Provides fallback weather when current data is stale or incomplete

### Modeling
- delia_model.py
  - Depends on: weather records and delia_config.json
  - Produces: Delia degree-day outputs

- blight_model.py
  - Depends on: weather records and internal wetness/risk logic
  - Produces: blight daily risk outputs

### Forecasting
- forecast_engine.py
  - Depends on: data/forecast/<station_id>/ files
  - Normalizes forecast weather into the same hourly schema

- forecast_projection.py
  - Depends on: model outputs and forecast records
  - Attaches forecast outlook and timeline enrichment

### Observation overlay
- observation_engine.py
  - Depends on: field_observations.json
  - Adds threshold references and confirmed observation overrides

### Support utilities
- station_manager.py
  - Depends on: weather_engine.py and station metadata
  - Evaluates station suitability and download quality

## Data dependencies

### Primary input files
- stations.json
- production_sites.json
- model_metadata.json
- field_observations.json
- delia_config.json
- data/weather/**
- data/forecast/**
- data/models/**

### Output directories
- data/weather/<station_id>/weather.json
- data/weather/<station_id>/status.json
- data/models/<target_id>/delia.json
- data/models/<target_id>/blight.json

## Production-readiness notes

- The codebase is modular, but several modules duplicate path and JSON handling logic.
- Many data dependencies are implicit and rely on the current working directory.
- Runtime behavior depends heavily on local filesystem state and external weather services.
- The current structure would benefit from a shared service layer and explicit configuration management.
