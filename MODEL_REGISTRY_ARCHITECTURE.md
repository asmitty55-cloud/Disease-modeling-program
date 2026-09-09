# Model Registry Architecture

## Purpose

This document describes the current model architecture, the assumptions embedded in the backend orchestration, and the target model-registry design needed to support adding new disease models without modifying orchestration code.

This is a design document only. It does not implement registry logic.

---

## 1. Current model architecture

### 1.1 Current model landscape

The current application supports two disease models:
- Delia radicum (cabbage root maggot)
- potato late blight

These are implemented as concrete model modules and are invoked by backend orchestration rather than by a registry-driven abstraction.

The current model modules include:
- `delia_model.py`
- `blight_model.py`

These modules produce JSON payloads that are saved to model output directories and later read by the app and forecast layers.

### 1.2 Current backend model execution pattern

The backend orchestration in `backend.py` explicitly handles model execution in procedural blocks:
- `run_delia_for_target(...)`
- `run_blight_for_target(...)`
- `run_target_models(...)`

This is a hardcoded model execution pipeline.

The backend assumes:
- a target may support a set of models via `target["models_supported"]`
- the backend checks for model membership using string names such as `"delia"` and `"blight"`
- model execution is performed in direct code blocks rather than by a registry lookup
- output paths are also hardcoded to `delia.json` and `blight.json`

### 1.3 Current model metadata pattern

There are a few places where model metadata is represented as fixed maps:
- `config/settings.py` includes `ALLOWED_MODELS` and `MODEL_LABELS`
- `app.py` uses these maps to resolve model IDs, file names, and UI labels

This means the application currently has a model registry in a loose, static form, but it is not yet a real runtime registry. It is effectively a centralized constant table rather than a flexible registry abstraction.

### 1.4 Model lifecycle assumptions

The current model execution lifecycle is:
1. the target is resolved as a station or site
2. the target claims model support
3. the backend checks model membership and runs the corresponding module
4. the weather data is prepared for that model
5. the model output is annotated with target and weather-station metadata
6. forecast and observation layers are applied

This structure is tightly bound to the known set of models, which makes adding a third model a cross-cutting code change today.

---

## 2. Model assumptions in backend.py

The backend contains several assumptions that are currently encoded directly into orchestration.

### 2.1 Hardcoded model names

The backend checks and branches on literal model names:
- `"delia"`
- `"blight"`

Examples of this pattern:
- `if "delia" in supported_models:`
- `if "blight" in supported_models:`
- `run_delia_for_target(...)`
- `run_blight_for_target(...)`

This is the primary coupling point that blocks new model addition without code changes.

### 2.2 Hardcoded output file names

The backend writes outputs using fixed names:
- `delia.json`
- `blight.json`

This is represented in the model-path logic and the forecast re-annotation step.

### 2.3 Model-specific execution logic

The backend performs model-specific weather preparation before calling the model:
- Delia uses seasonal weather and March 1 coverage logic
- Blight uses current weather and temperature-only gapfill logic
- forecast projection is reattached to the model outputs in a fixed list of two models

This is not model-generic; it is highly model-specific orchestration.

### 2.4 Model metadata is treated as a side table

The metadata is not yet a first-class registry object. It is currently used as a constant map for allowed values and labels, but there is no pluggable model interface that describes:
- model identity
- output file naming
- execution entry point
- required weather window
- required weather variables
- validation rules
- UI labels

---

## 3. Target model registry

The target architecture should treat models as registry records and let the backend work from the registry rather than from a hardcoded set of branches.

### 3.1 Core design goal

A new disease model should be added by configuration and metadata rather than by adding another if/else block to the backend.

### 3.2 Registry concept

The registry should define a model record such as:

```json
{
  "id": "delia",
  "name": "Cabbage root maggot / Delia radicum",
  "version": "1.0",
  "enabled": true,
  "category": "insect_disease",
  "entry_point": "delia_model.run_delia_model",
  "output_file": "delia.json",
  "weather_requirements": {
    "window": "seasonal",
    "min_temperature_records": 24,
    "min_rh_records": 0,
    "required_fields": ["temp_c"]
  },
  "execution": {
    "runner": "backend.run_model_by_registry",
    "requires_station_selection": true,
    "supports_sites": true,
    "supports_stations": true
  },
  "metadata": {
    "common_name": "Cabbage root maggot",
    "scientific_name": "Delia radicum",
    "crop": "cabbage"
  }
}
```

This registry should supply the information the backend needs to:
- decide if the model is allowed
- determine file naming
- select the execution function
- prepare the appropriate weather path
- attach metadata and labels

### 3.3 Registry-driven orchestration

The target backend flow should be conceptually:

1. resolve target
2. load model registry
3. filter models by target support
4. for each enabled model: call registry-provided runner and output path
5. apply shared forecast / observation pipeline[
6. annotate using the registry metadata

This keeps orchestration generic while each model remains a self-contained implementation.

---

## 4. Model metadata schema

The registry should store a model descriptor with both static and runtime fields.

### 4.1 Static metadata

Examples:
- `id`
- `name`
- `version`
- `category`
- `enabled`
- `common_name`
- `scientific_name`
- `crop`
- `description`
- `requires_weather_provider`

### 4.2 Execution metadata

Examples:
- `entry_point`
- `runner`
- `output_file`
- `weather_mode` (`current`, `seasonal`, `site_specific`)
- `supports_sites`
- `supports_stations`
- `requires_station_selection`

### 4.3 Weather contract metadata

Examples:
- `required_fields`
- `minimum_temperature_records`
- `minimum_rh_records`
- `requires_gapfill`
- `allow_missing_values`
- `fallback_mode`

### 4.4 Validation metadata

Examples:
- `validation_status` values
- `quality_checks`
- `risk_levels`
- `advisory_templates`

This allows a model to declare its own requirements without introducing custom backend branches for each new model.

---

## 5. Model interface

The target registry should also define a shared model interface.

### 5.1 Runtime contract

A model implementation should support a consistent call shape, for example:

```python
def run_model(target, station_selection, output_path, weather_payload, **context):
    ...
```

or a registry-driven wrapper such as:

```python
def run_model(model_definition, target, weather_payload, output_path, **context):
    ...
```

The exact signature can vary, but the contract should include:
- target metadata
- resolved station selection
- weather payload or weather records
- output path
- optional model-specific config/context

### 5.2 Required behavior

Each model implementation should be able to:
- accept normalized hourly weather records
- validate the input data relevant to the model
- produce a structured JSON result
- include metadata such as model name, risk, advisory, and timeline
- write output to a standard path defined by the registry

### 5.3 Shared lifecycle hooks

A registry-based model system should provide shared hooks such as:
- preflight validation
- weather preparation
- execution
- post-processing
- forecast re-annotation
- notation of output metadata

This allows a new model to be added with its own logic while still fitting the same orchestration machine.

---

## 6. Migration roadmap

### Phase 1: Document the current hardcoded model system

Document the concrete model list and backend branch points.

Tasks:
- identify all explicit model checks in backend and app layers
- map output file naming and metadata assumptions
- classify each hardcoded model-specific step

### Phase 2: Define a generic model contract

Create a model contract independent of the current Delia/blight modules.

Tasks:
- define the required runtime interface
- define common output fields
- define the normalized weather input contract

### Phase 3: Introduce the model registry

Add declarative metadata for each model.

Tasks:
- define registry shape and file layout
- add default model metadata for Delia and blight
- bind registry entries to execution functions

### Phase 4: Replace backend branching with registry-driven execution

Refactor the backend to read the registry and dispatch by metadata.

Tasks:
- remove literal `if "delia"` / `if "blight"` logic
- centralize path generation and output mapping
- use shared post-processing hooks

### Phase 5: Add new-model onboarding path

Allow external model authors to plug in their own model definitions without changing core code.

Tasks:
- define minimal metadata and interface requirements
- document a model packaging pattern
- allow registry files or plugin modules to add models dynamically

---

## 7. Files affected

The current model architecture spans both domain modules and orchestration/configuration layers.

### Core model modules
- `delia_model.py`
- `blight_model.py`

### Orchestration and execution
- `backend.py`
- `app.py`
- `network_gapfill.py`
- `forecast_engine.py`
- `forecast_projection.py`
- `observation_engine.py`

### Configuration and metadata
- `config/settings.py`
- `config/model_defaults.py`
- `model_metadata.json`

### Supporting registry and runtime surfaces
- `config/paths.py`
- `config/runtime.py`
- `config/endpoints.py`
- `stations.json`
- `production_sites.json`

---

## Migration principle

The model registry should be introduced as a structural improvement without changing model formulas or output semantics.

The rule is:
- preserve current Delia and blight logic
- extract the runtime dispatch into a registry contract
- keep the model implementations independent from backend-specific branching
- make new disease models configurable instead of hardcoded

This keeps the system portable while preserving current behavior and enabling future disease-model additions without touching backend orchestration.

---

## Summary

The current backend is aware of two models and wires them through hardcoded branches and file names. The target architecture is a registry-based model system where model definitions carry execution metadata, output naming, weather requirements, and runtime hooks. That allows the system to support configurable disease models without modifying backend orchestration.
