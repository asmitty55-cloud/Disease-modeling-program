# Model Execution Architecture

## Purpose

This document describes the current model-execution flow, the hardcoded assumptions embedded in the backend, and the target architecture for model execution through a registry-driven contract.

This is a design document only. It does not implement registry logic, add model runners, or change runtime behavior.

---

## 1. Current execution flow

### 1.1 Current runtime structure

The current application executes disease models through backend orchestration rather than through a pluggable model registry.

The current flow is conceptually:

1. a target is resolved from a station or site
2. the target is checked for model support
3. the backend branches on fixed model names
4. a model-specific function is called
5. the model output is written to a model-specific file
6. the result is post-processed by forecast or observation flow

The code paths currently include model-specific logic such as:
- `run_delia_for_target(...)`
- `run_blight_for_target(...)`
- `run_target_models(...)`

These functions are the primary execution entry points in the current orchestration pattern.

### 1.2 Current model lifecycle

The current lifecycle is:

1. target selection
2. weather preparation for a model
3. model execution
4. output persistence
5. output annotation and metadata enrichment
6. downstream reporting and UI access

This lifecycle works for the current two-model system, but it is tightly coupled to those model implementations and their expected data-processing patterns.

---

## 2. Current hardcoded model assumptions

### 2.1 Hardcoded model names

The backend currently assumes a small fixed set of model ids and names, especially:
- `delia`
- `blight`

These strings appear in runtime logic and backend branching rather than as registry-backed capability metadata.

This is the biggest source of coupling: adding a new model requires backend code changes instead of configuration-only changes.

### 2.2 Hardcoded execution blocks

The backend contains procedural, model-specific execution blocks.

Examples of assumptions include:
- specific model functions are invoked directly
- model support is checked through string membership in a target’s supported-model list
- each model has a known output path and file name
- the orchestration layer knows how to prepare weather data for each model in a model-specific way

This means the backend is not just an orchestrator; it is also acting as the model registry and the execution planner.

### 2.3 Hardcoded output naming

The platform currently assumes fixed output file conventions for model results, such as a per-model JSON file name.

This makes future model integration a backend change rather than a registry addition.

### 2.4 Weather-preparation coupling

The current orchestration couples model execution directly to weather-processing behavior.

Examples include:
- Delia uses seasonal and timing-sensitive weather assumptions
- Blight uses a specific weather/temperature logic path
- forecast result handling is performed in a model-specific or model-group-specific way

This creates hidden assumptions that a future model will need to satisfy by editing backend logic rather than by configuration metadata.

### 2.5 UI and registry metadata are partially centralized but not execution-aware

The app and config layers contain model-related lookup data, but this metadata is not yet a runtime execution contract. It is used for validation and display, not for dispatch.

That means the architecture has centralized names and labels but not yet the execution contract needed to add a new model without code branching.

---

## 3. Target model execution registry

### 3.1 Design goal

The goal is to move model execution from a procedural backend decision tree to a registry-driven system where:
- model metadata is declared once
- execution entry points are looked up from the registry
- the backend remains generic
- new models are added through config and registration instead of code branching

### 3.2 Registry concept

A model execution registry should store descriptors like:

```json
{
  "id": "blight",
  "name": "Late Blight",
  "version": "1.0",
  "enabled": true,
  "category": "plant_disease",
  "entry_point": "blight_model.run_blight_model",
  "output_file": "blight.json",
  "weather_mode": "current",
  "supports_sites": true,
  "supports_stations": true,
  "requires_station_selection": true,
  "weather_requirements": {
    "required_fields": ["temperature", "humidity"],
    "minimum_records": 24,
    "requires_gapfill": false
  },
  "metadata": {
    "crop": "potato",
    "label": "Late Blight"
  }
}
```

### 3.3 Execution responsibilities of the registry

The registry should provide information needed by the runtime to:
- identify the model by id
- determine allowed execution targets
- resolve the execution function
- determine output file naming
- determine required weather inputs
- validate model compatibility with the target and station
- attach metadata, labels, and operational notes to outputs

### 3.4 Backend responsibilities under the target design

The backend should become focused on shared orchestration only:
- resolve the target
- look up model registry entries
- filter by target support and enablement
- invoke the model executor via the registry entry
- persist output using registry metadata
- attach common status/metadata info

The backend should not need built-in awareness of each model’s business logic.

---

## 4. Execution metadata schema

The registry should expose a structured metadata contract for execution, not just a list of allowed names.

### 4.1 Required execution fields

A model record should include:
- `id`
- `name`
- `version`
- `enabled`
- `category`
- `entry_point`
- `output_file`
- `weather_mode`
- `supports_sites`
- `supports_stations`
- `requires_station_selection`
- `metadata`

### 4.2 Weather requirement fields

A model should also declare:
- `required_fields`
- `minimum_records`
- `requires_gapfill`
- `allow_missing_values`
- `reference_window`
- `fallback_strategy`

This allows the runtime to validate a model against a station and weather dataset before executing it.

### 4.3 Output metadata fields

The model registry should also define output-related fields such as:
- output file naming pattern
- output schema type
- result version
- output labels
- result classification or severity labels

This ensures the model runner can return results that are consistent and discoverable by the app and UI.

---

## 5. Registry-to-executor mapping

### 5.1 Execution contract

The registry should map a model id to an execution callable. The mapping may be done with:
- a function reference
- a module path and symbol
- a registry loader or factory

Conceptually:

```python
MODEL_REGISTRY["blight"] = {
    "entry_point": "blight_model.run_blight_model",
    "output_file": "blight.json",
    "weather_mode": "current",
}
```

The backend then loads the callable from the entry point and executes it with the target, station, and normalized weather data.

### 5.2 Registry lookup flow

The model execution flow should be:

1. target selects the site or station
2. backend requests model list from registry
3. registry filters candidates by available model ids, target type, and enablement
4. registry returns model descriptors
5. backend resolves each `entry_point`
6. executor returns output payload
7. runtime writes result to the registry-defined output file

### 5.3 Why this matters

This design prevents the backend from needing explicit knowledge of:
- a new model’s file name
- how it obtains weather data
- how it validates inputs
- how its result should be stored

Future model addition becomes metadata-driven.

---

## 6. Migration roadmap

### Phase 1: Document the current hardcoded model flow

The first step is to identify all current backend decisions tied to fixed models.

Current migration work includes documenting:
- the literal model ids in the backend
- the list of model-specific execution functions
- fixed output file naming
- model-specific weather preparation logic

### Phase 2: Define a unified model descriptor

The platform should introduce a canonical model registry schema that contains:
- execution metadata
- output metadata
- weather compatibility metadata
- display metadata

This makes model metadata explicit and reusable across runtime and UI layers.

### Phase 3: Create registry-backed dispatch

The backend should replace direct branching with a registry lookup step and then invoke the model entry point defined in the registry.

This is the core migration point for removing hardcoded execution assumptions.

### Phase 4: Preserve backward compatibility

The existing built-in Delia and Blight execution paths should continue to work while the registry-backed flow is introduced.

This should be done in a non-breaking way so the platform keeps current behavior while new models are added through registry entries.

### Phase 5: Add future models via config

Once the new contract is in place, a future model can be added by configuration and registration alone, without modifying the backend orchestration layer.

---

## 7. Files affected

The migration would affect the following areas:

- `backend.py`
  - model selection and execution orchestration
  - model-specific branching
  - output file naming and result handling

- `model_registry.py`
  - registry definitions and registry accessors
  - model metadata contract

- `app.py`
  - model selection surface and UI metadata

- `config/settings.py`
  - allowed model constants and labels

- `blight_model.py`
  - model implementation and execution contract conformance

- `delia_model.py`
  - model implementation and execution contract conformance

- future model modules
  - each added model would conform to the same registry execution contract

- `tests/`
  - execution registry coverage
  - new-model compatibility validation

---

## Summary

The current backend still encodes model execution assumptions directly into orchestration. The target architecture is to move model execution to a registry-first pattern where each model declares its identity, output path, weather contract, and callable entry point.

This allows future disease models to be added through registration and configuration rather than backend code changes, while preserving the current runtime flow during migration.
