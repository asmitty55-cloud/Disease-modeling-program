# Weather Provider Contract

## Purpose

This document defines the required runtime contract for any future weather provider that will integrate with the platform. It is a design document only and does not change runtime behavior, add code paths, or introduce new providers.

The goal is to ensure that all weather providers expose the same operational responsibilities, produce the same normalized data contract, and fail in a predictable way when a provider is unavailable, invalid, incomplete, or unsupported.

---

## 1. Provider Interface

All weather providers must implement the same provider-facing interface, even if the underlying transport and parsing rules differ.

### 1.1 Required methods

A provider must expose the following methods:

```python
class WeatherProviderContract:
    provider_id: str

    def fetch_hourly(self, station, year: int, **kwargs):
        """Return hourly historical observation records for a station and year."""
        ...

    def fetch_forecast(self, station, **kwargs):
        """Return forecast records for a station or region."""
        ...

    def validate_station(self, station) -> dict:
        """Verify that the station metadata is sufficient for this provider."""
        ...

    def supports_forecast(self) -> bool:
        """Return whether the provider supports forecast retrieval."""
        ...

    def supports_historical(self) -> bool:
        """Return whether the provider supports historical observation retrieval."""
        ...
```

### 1.2 Contract expectations

Each provider is expected to:
- accept a station definition that includes provider-specific metadata
- return normalized data in the canonical schema defined below
- raise provider-specific exceptions defined in this document when the request cannot be fulfilled
- declare basic capabilities explicitly instead of relying on hidden assumptions
- not leak provider-native record shapes into downstream model logic

### 1.3 Provider responsibilities

A provider is responsible for:
- translating provider-native data into normalized records
- validating station metadata before network requests are attempted
- reporting unsupported operations cleanly
- preserving provider provenance in every returned record
- handling partial or incomplete responses without silently dropping required fields

---

## 2. Station Requirements

Every station used by any provider must include the metadata needed to resolve the correct provider and to execute a valid request.

### 2.1 Required station metadata

A provider-compatible station record must include the following keys:

```json
{
  "provider_id": "environment_canada",
  "station_identifier": "8401295",
  "provider_metadata": {
    "climate_id": "8401295",
    "name": "Cormack RCS",
    "province": "NL",
    "timezone": "America/St_John\'s"
  }
}
```

### 2.2 Field definitions

- `provider_id`: stable identifier for the provider registry entry
- `station_identifier`: provider-specific station key used to fetch data
- `provider_metadata`: provider-specific configuration or lookup metadata, such as station ID, region, API key hints, endpoint keys, or internal mapping data

### 2.3 Station validation rule

Before hourly or forecast data is fetched, the provider must validate that:
- `provider_id` is known and registered
- `station_identifier` is non-empty and usable for the provider
- `provider_metadata` contains whatever keys the provider requires to make valid requests
- the station is compatible with the provider’s supported service type and region

If any required metadata is missing, the provider must raise `InvalidStation` instead of performing a network request.

---

## 3. Normalized Weather Schema

The normalized hourly weather schema is the canonical contract consumed by the model layer and orchestration logic.

### 3.1 Canonical record format

```json
{
  "timestamp": "2026-06-01T12:00:00",
  "temperature": 16.2,
  "humidity": 71,
  "precipitation": 0.2,
  "wind_speed": 18.0,
  "wind_direction": 220,
  "source": "observed",
  "provider_id": "environment_canada"
}
```

### 3.2 Field definitions

- `timestamp`: ISO 8601 timestamp for the observation, in UTC or local-time form as long as the platform uses a consistent, documented convention. The contract should prefer UTC at the platform boundary, but provider adapters may convert local times before normalization.
- `temperature`: air temperature in degrees Celsius
- `humidity`: relative humidity as a percentage, integer or float, in the range 0–100
- `precipitation`: precipitation amount in millimeters for the observation interval
- `wind_speed`: wind speed in kilometers per hour
- `wind_direction`: wind direction in degrees from 0–360, where 0 is north and 90 is east
- `source`: source classification; typically `observed`, `estimated`, `gapfilled`, or `fallback`
- `provider_id`: provider registry identifier used for traceability and operational logging

### 3.3 Units

The normalized contract must use the following units:

- temperature: degrees Celsius
- humidity: percent relative humidity
- precipitation: millimeters
- wind_speed: kilometers per hour
- wind_direction: degrees
- timestamp: ISO 8601 string consistent with the runtime timezone policy

### 3.4 Missing-value handling

Providers must not emit partially populated canonical records silently.

The provider contract requires:
- missing numeric values to be represented consistently as `None` or a documented null value
- records with required fields absent to be rejected or flagged as incomplete
- provider-specific quality flags to be preserved in provider metadata if available
- gapfilled records to be clearly marked in `source` or in nearby runtime metadata

For model consumption, the contract should treat invalid or missing required fields as `IncompleteData`, not as silently valid records.

### 3.5 Timestamp expectations

The timestamp must:
- be timezone-aware or explicitly normalized to the platform convention
- represent a single observation interval or point in time
- be comparable across providers after normalization
- be stable enough for sorting, filtering, and windowing by the model layer

If a provider returns local timestamps, the adapter should normalize them to the platform convention before passing records to the core runtime.

---

## 4. Forecast Schema

Forecast output must also be normalized before entering the model and orchestration flow.

### 4.1 Canonical forecast format

```json
{
  "timestamp": "2026-06-01T13:00:00",
  "forecast_hour": 1,
  "temperature": 17.1,
  "humidity": 68,
  "precipitation_probability": 35,
  "source": "forecast",
  "provider_id": "environment_canada"
}
```

### 4.2 Field definitions

- `timestamp`: effective forecast time or the valid observation time for the forecast step
- `forecast_hour`: integer offset from the forecast issuance time, starting at 0 or 1 depending on the model convention; the platform must choose one consistent convention and document it
- `temperature`: forecast temperature in degrees Celsius
- `humidity`: forecast relative humidity percentage
- `precipitation_probability`: probability of precipitation in percent, integer 0–100
- `source`: forecast source label, typically `forecast`
- `provider_id`: stable provider identifier

### 4.3 Forecast contract rules

A provider advertising forecast support must:
- return forecast steps in a stable hourly or interval order
- keep `forecast_hour` consistent across all records from that provider
- include a provider trace for every returned dataset
- reject unsupported forecast operations with `UnsupportedOperation` rather than returning a malformed payload

---

## 5. Error Contract

All providers must use a common exception model so that the orchestration layer can handle failures consistently.

### 5.1 Common exceptions

```python
class ProviderError(Exception):
    """Base class for provider contract errors."""

class ProviderUnavailable(ProviderError):
    """The provider cannot be reached or is temporarily failing."""

class InvalidStation(ProviderError):
    """Station metadata is incomplete, invalid, or incompatible with this provider."""

class AuthenticationError(ProviderError):
    """Provider authentication or authorization failed."""

class IncompleteData(ProviderError):
    """The provider responded but did not return enough valid data for the request."""

class UnsupportedOperation(ProviderError):
    """The provider does not support the requested operation or data type."""
```

### 5.2 Error semantics

- `ProviderUnavailable`: network failure, HTTP outage, upstream service issue, or timeouts
- `InvalidStation`: missing or malformed station metadata, or a station not valid for that provider
- `AuthenticationError`: expired or invalid API credentials, token failures, or unauthorized requests
- `IncompleteData`: valid response that is missing required observations, values, or forecast steps
- `UnsupportedOperation`: request for a capability the provider explicitly does not provide

### 5.3 Runtime handling

The orchestration layer should interpret these exceptions consistently:
- log the provider and station context
- preserve the failure in output metadata
- decide whether to retry, fall back to another provider, or stop execution
- never emit a malformed or silently partial weather record to the model layer

---

## 6. Capability Matrix

Each provider must declare its capabilities explicitly so that the runtime can determine which operations are supported.

| Capability | Meaning | Required contract |
|---|---|---|
| `supports_historical` | Provider can return historical hourly observations | Boolean |
| `supports_forecast` | Provider can return forecast data | Boolean |
| `supports_gapfill` | Provider can fill missing periods or provide a gapfill strategy | Boolean |
| `supports_realtime` | Provider can return near-real-time current observations | Boolean |

### 6.1 Capability contract

The provider must expose capability values as explicit booleans, for example:

```python
{
  "supports_historical": True,
  "supports_forecast": False,
  "supports_gapfill": False,
  "supports_realtime": False,
}
```

### 6.2 Capability rules

- A provider claiming support for a capability must return data in the relevant normalized schema.
- A provider should not claim support to silence downstream validation logic; capability claims are part of the runtime contract.
- Missing capability support must be handled as a clean `UnsupportedOperation`, not as an empty list or silent fallback.

---

## 7. Future Provider Examples

The following examples are conceptual design references. They show how alternate providers would comply with the same contract without changing the platform contract itself.

### 7.1 NOAA

NOAA is a strong example of a historical and forecast provider with different source patterns.

Compliance approach:
- use a provider id such as `noaa`
- define `station_identifier` as a NOAA station identifier or grid cell identifier
- map ingest records into the normalized weather schema
- use `supports_historical = True`, `supports_forecast = True`, `supports_gapfill = True`, `supports_realtime = False` if the chosen endpoint does not provide realtime access
- raise `UnsupportedOperation` when the requested feature is absent

### 7.2 Met Éireann

Met Éireann is a national weather provider with a different API model, often region- and station-based.

Compliance approach:
- store the station code or regional API key in `provider_metadata`
- normalize merged or hourly observation records to the same canonical weather schema
- declare forecast support only when the requested forecast endpoint is available
- standardize timezone conversion before emitting timestamps

### 7.3 DWD

DWD is another national provider with weather observation and forecast endpoints that may differ in naming and data shape.

Compliance approach:
- parse provider-native JSON or XML into the common schema
- treat missing values per the canonical `IncompleteData` contract
- maintain identical `provider_id` and `source` semantics across historical and forecast outputs
- ensure `forecast_hour` is consistent with the platform’s chosen hourly offset policy

### 7.4 Local CSV

A local CSV provider is useful for offline, tested, or archival use cases.

Compliance approach:
- `station_identifier` can reference a local file path or dataset key
- `provider_metadata` can include file name, delimiter, time format, and column names
- historical data is normalized from CSV rows into the same hourly weather contract
- forecast support may be `False` unless a forecast table is also provided

### 7.5 Custom API

A custom API provider may be internal or project-specific.

Compliance approach:
- declare a stable `provider_id`
- map all response shapes to the same normalized contract
- expose provider-specific metadata through `provider_metadata`
- use clear exception handling for missing keys, invalid credentials, and malformed payloads
- keep all downstream integration contract-bound; do not expose provider-native objects to the model layer

---

## 8. Migration Plan

### 8.1 Current Environment Canada assumptions

The current runtime includes several assumptions that are valid for the current ECCC implementation but must be treated as provider-specific constraints, not platform-wide truths.

Current assumptions include:
- the system is built around Environment Canada station metadata and climate identifiers
- DataMart and Climate Archive paths are treated as primary and fallback sources
- station identifiers and provider-specific lookup keys are embedded in station configuration
- validation and parsing logic are aligned with ECCC data conventions
- weather and forecast fetching are specialized to the ECCC workflow

These assumptions may remain valid for the present runtime, but they must be isolated behind the provider contract boundary during any future abstraction work.

### 8.2 Future abstraction points

The key future abstraction points are:

1. Station resolution
   - station routing by `provider_id`
   - provider-specific station lookup and validation

2. Data retrieval
   - `fetch_hourly()` and `fetch_forecast()` as bounded provider entry points

3. Record normalization
   - provider-native parsing into the canonical weather schema

4. Validation
   - station validation and data completeness checks behind provider-specific adapters

5. Capability selection
   - using `supports_historical`, `supports_forecast`, `supports_gapfill`, and `supports_realtime`

6. Error handling
   - common provider exception contract for all adapters

### 8.3 Files affected when alternate providers are added

When a new provider is introduced, the likely touch points are:

- `station_registry.py` or equivalent station registry definitions
- `weather_provider_registry.py` or equivalent registry metadata
- `weather_provider_dispatcher.py` or equivalent runtime selection logic
- `config/endpoints.py` or equivalent provider endpoint configuration
- `weather_engine.py` or equivalent normalization and validation orchestration
- `backend.py` or orchestration layer for provider selection and fallback ordering
- `tests/` for provider contract and station validation coverage

These files may evolve, but the platform and model layers should continue to depend on the normalized schema and the provider contract rather than provider-native formats.

### 8.4 Migration principle

The migration should preserve the current runtime behavior while gradually replacing hardcoded assumptions with contract-driven provider adapters.

This means:
- no provider logic should leak into the disease-model layer
- no model logic should depend on ECCC-specific record shape
- no station should be used without a declared provider association
- no provider should silently return invalid or partial data

---

## 9. Summary

The provider contract is the boundary that keeps the platform portable and future-proof.

It defines:
- the required provider interface
- station metadata expectations
- normalized weather and forecast schemas
- common exceptions for failure handling
- explicit capability declarations
- a migration path away from current ECCC-only assumptions

This contract is intentionally design-only and should be implemented incrementally without changing current runtime behavior.
