# Platform Architecture

## Purpose

This document defines the final target architecture for a portable disease-modeling platform in which users can configure:
- weather providers
- stations
- disease models
without modifying core application code.

This is a design-level architecture document only. It does not implement registry migration or runtime code.

---

## 1. Core platform components

The platform is composed of five layers that work together while keeping responsibilities separated.

### 1.1 User configuration layer

This layer is the external configuration surface for operators and users.

Responsibilities:
- define station registry entries
- define weather provider registry entries
- define model registry entries
- define site or production target definitions
- define runtime policies such as retry counts, fallback ordering, and model eligibility rules

Examples of config surfaces:
- station registry files
- provider registry files
- model registry files
- production site definitions
- environment-specific overrides

### 1.2 Registry layer

This is the core extensibility layer of the platform.

Three registries work together:
- station registry
- weather provider registry
- model registry

Each registry is declarative and drives the runtime without hardcoded application branching.

### 1.3 Runtime orchestration layer

This layer performs execution coordination.

Responsibilities:
- resolve targets
- load relevant registries
- select a weather provider for a station
- retrieve the correct weather data
- determine model eligibility
- dispatch to model runners
- apply shared forecast and observation post-processing

This layer should remain generic and should not contain provider-specific or model-specific logic beyond minimal workflow coordination.

### 1.4 Data processing layer

This layer handles the normalized weather and model output lifecycle.

Responsibilities:
- fetch raw weather data from a provider
- parse and normalize to a common hourly weather schema
- validate data quality
- fill or flag missing values according to provider and model rules
- compute disease-model outputs
- persist JSON results and associated metadata

### 1.5 Presentation and integration layer

This layer exposes the system to users and downstream tooling.

Responsibilities:
- expose station/site status
- expose model status and metadata
- serve model outputs and diagnostics
- allow configuration review and validation
- support external integration and future API access

---

## 2. Registry interactions

The three registries are interdependent and should be coordinated through a shared runtime contract.

### 2.1 Station registry

The station registry describes local or networked weather stations and their relationship to providers and site geography.

It should include:
- station identity and location
- provider selection information
- station capabilities and service scope
- validation and data-quality state
- relationships to model support and target selection

### 2.2 Weather provider registry

The provider registry describes how weather data is assembled and validated for a given station or region.

It should include:
- provider id and type
- adapter or module entry point
- endpoint configuration
- fallback chain
- normalized output mapping rules
- validation policy

### 2.3 Model registry

The model registry describes disease-model capabilities and execution rules.

It should include:
- model id and display metadata
- execution entry point
- required weather contract
- output naming and output schema
- weather window requirements
- risk/advisory metadata and validation hooks

### 2.4 Registry coordination model

During runtime:

1. a target is resolved into a station or site
2. the station registry determines which station is selected
3. the station points to a provider registry entry
4. the provider registry defines how weather data is fetched and normalized
5. the target and station determine model eligibility from the model registry
6. the model registry chooses execution logic and output formatting

The key architecture principle is that the registries collaborate via declarative contracts, not by direct code branching.

---

## 3. Data flow

### 3.1 High-level flow

The data flow is:

1. User or operator configures station, provider, and model registry files
2. Runtime loads the registry entries
3. A target is resolved from either a weather station or production site
4. A provider is selected for the target station or site
5. Weather data is fetched and normalized
6. The normalized weather records are validated and optionally gap-filled
7. Model registry entries determine which models are eligible and how they should run
8. Model outputs are generated and stored
9. Forecast and observation layers are applied to outputs
10. Results are exposed to UI/API consumers

### 3.2 Normalized contract boundary

A critical system boundary is the normalized weather schema.

The provider layer converts raw data into a common hourly weather contract consumed by the model layer. This protects the model and orchestration layers from provider-specific data quirks.

Similarly, the model layer should produce a common output envelope so that the rest of the platform can process model outputs consistently.

### 3.3 Shared operational metadata

Across the data flow, the platform should carry common runtime metadata such as:
- target id
- selected station id
- provider id
- model id
- output file path
- validation status
- selected source and fallback history
- data-quality notes

This ensures downstream components do not need custom knowledge of each provider or model.

---

## 4. Configuration flow

### 4.1 Configuration source of truth

The config flow should be file-driven and environment-aware.

The platform should support:
- base config files for default registry definitions
- region or environment overrides
- optional user-supplied provider templates
- optional station and model definitions for non-default regions

### 4.2 Example configuration relationship

A station record references a provider id and a model support set, while the provider registry and model registry provide the implementation details.

Conceptually:

- station config: where and how a weather source is connected
- provider config: how to fetch and normalize weather data
- model config: how to run and report disease model outputs

The registries are complementary; no single registry should contain all logic for the entire platform.

### 4.3 Runtime configuration validation

Before execution, the platform should validate that:
- the provider exists for the selected station
- the provider adapter is available
- the model exists in the registry
- the station can satisfy the model’s weather requirements
- the generated output schema matches the model contract

This validation should be declarative where possible, so configuration mistakes are surfaced early without custom code branches.

---

## 5. Future registry files

The target platform should eventually be organized around explicit registry files or config modules, for example:

- `stations.json` or a station registry directory
- `providers.json` or a provider registry directory
- `models.json` or a model registry directory
- `sites.json` or production site configuration
- environment-specific overrides

The exact file layout may vary, but the key principle is that the system should treat registries as configuration data instead of embedded logic.

### 5.1 Recommended future shape

A practical future arrangement could be:

- `config/registries/stations.json`
- `config/registries/providers.json`
- `config/registries/models.json`
- `config/registries/sites.json`
- `config/overrides/*.json`

This keeps registry configuration separate from the low-level runtime code and makes platform portability easier.

---

## 6. User workflow

### 6.1 Typical workflow for a new region or country

A user in another country should be able to:

1. define a provider registry entry for their weather source
2. define station entries for their local weather stations or data sources
3. define a site or field target list
4. define or enable the disease models they want to run
5. start the backend with the configured station/site data
6. validate weather and model outputs using the same platform

### 6.2 No core code changes

The design goal is that these user actions do not require edits to:
- backend orchestration logic
- model execution branches
- weather-fetch dispatch code
- most of the platform runtime

Only the configuration files and registry entries should change.

---

## 7. Deployment model

### 7.1 Single platform, multi-config

The platform should be deployable as a single application runtime with different registry files per environment.

This supports:
- local deployment
- staging deployment
- regional deployment
- international deployment with different provider and station registries

### 7.2 Environment-specific runtime

A deployment may vary by:
- region
- country
- active provider set
- enabled models
- site definitions

The core application remains the same; only the registry and config files differ.

### 7.3 Portable platform model

The architecture is portable because the application logic handles:
- weather normalization
- model execution contract
- site/station resolution
- output persistence

while the data and policy are supplied by configuration registries.

---

## 8. Extension points

The target architecture should include explicit extension points for future scaling.

### 8.1 Provider extension

A new provider can be added by creating a provider registry entry and adapter implementing the provider interface.

### 8.2 Station extension

A new station can be added by populating the station registry with provider binding, location, and metadata without changing control flow.

### 8.3 Model extension

A new disease model can be added by defining a model registry entry and implementing the model interface.

### 8.4 Site extension

A new target location or production site can be added by editing site configuration, provided the station-selection and model registry rules still evaluate correctly.

### 8.5 Policy extension

Regional or operational policies may be layered in over the registry models without changing the core application, such as:
- model eligibility cutoffs
- provider fallback policies
- station priority rules
- output retention or validation thresholds

---

## Design summary

The final target platform is a registry-driven application where:
- the station registry defines the source weather contexts
- the weather provider registry defines the data acquisition and normalization rules
- the model registry defines disease-model execution and output semantics
- the backend acts as a generic orchestration layer

This architecture keeps the application portable, configurable, and extensible while preserving the current model behavior during migration.

The platform is therefore designed to support a future in which users can add weather providers, station definitions, and disease models by configuration rather than code.
