# Production Readiness Master TODO

## Goal
Make the disease-modeling platform production-ready by tightening reliability, observability, packaging, testing, configuration management, and deployment practices.

## 1. Critical priorities

### Reliability and data quality
- [ ] Add a single, explicit configuration layer for paths, endpoints, and model defaults.
- [ ] Standardize error handling for weather downloads, CSV parsing, and model execution failures.
- [ ] Add structured logging and operation metrics for each pipeline stage.
- [ ] Introduce retry policies and timeout handling for external weather/forecast downloads.
- [ ] Add validation checks for missing or malformed station metadata and model outputs.

### Testing and validation
- [ ] Expand automated tests beyond the current seasonal fallback smoke test.
- [ ] Add unit tests for weather parsing, gapfilling, model scoring, and forecast normalization.
- [ ] Add regression tests for known data-quality edge cases and empty-input behavior.
- [ ] Add integration tests for a full backend run against sample fixtures.

### Packaging and deployment
- [ ] Create a formal dependency manifest and install instructions.
- [ ] Add a production-grade entrypoint for running the app and backend in a container or service.
- [ ] Separate development and production settings.
- [ ] Add health checks and runtime readiness endpoints.

## 2. Architecture and code health

### Refactoring
- [ ] Consolidate duplicated JSON loading, path handling, and station normalization logic.
- [ ] Reduce module coupling between weather, model, forecast, and UI layers.
- [ ] Introduce a shared service layer for data ingestion, model execution, and output persistence.
- [ ] Replace ad-hoc globals and implicit cwd assumptions with explicit base-path resolution.

### Security and operational safety
- [ ] Review network access and external data-source trust boundaries.
- [ ] Remove or gate debug behavior in production runs.
- [ ] Restrict file writes and output directories to known, audited locations.
- [ ] Add safe defaults for missing configuration values.

## 3. UI and user experience
- [ ] Add clear loading, error, and empty-state handling in the web UI.
- [ ] Surface data-quality warnings and station selection rationale in the UI more consistently.
- [ ] Add support for versioned model outputs and human-readable run metadata.

## 4. Data and model governance
- [ ] Document model assumptions and evidence sources for each model.
- [ ] Add versioning for station definitions, model metadata, and output schemas.
- [ ] Create a reproducibility checklist for model runs and data snapshots.

## 5. Suggested execution order
1. Stabilize configuration and error handling.
2. Add tests and fixtures for core modules.
3. Refactor shared utilities and path management.
4. Add deployment and operational tooling.
5. Harden UI and documentation.

## 6. Immediate next actions
- [ ] Create a dependency manifest.
- [ ] Add a basic test suite entrypoint.
- [ ] Document the runtime environment and expected data directories.
- [ ] Review the current debug Flask configuration.
- [ ] Add a production deployment README section.

## Post-recovery updates (completed)
- [x] Introduced bounded retry/backoff behavior for key download paths (tests verify retry logic). 
- [x] Implemented Delia stale-cache recovery procedure and validated station rebuilds.
- [x] Added Climate Archive fallback path and validation for monthly assembly.
- [x] Removed stale local artifacts for affected stations and re-ran backend recovery steps.
- [x] Added CI workflow and expanded automated tests under `tests/`.

## New immediate next actions
- [ ] Create representative fixtures for Climate Archive HTML variations and add parsing tests.
- [ ] Add internal cache completeness checks (hourly-gap detection inside cached ranges).
- [ ] Integrate coverage reporting into CI (pytest-cov) and publish badges.
- [ ] Map remaining high-risk functions to concrete tests and schedule implementation.
