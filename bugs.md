# Bugs and Risk Areas

## High-priority issues

### 1. Implicit runtime assumptions
- The application relies heavily on the current working directory and relative paths.
- This makes execution brittle in production, CI, and container environments.

### 2. Fragile external data handling
- Weather and forecast downloads can fail without consistent fallback or retry behavior.
- CSV parsing depends on multiple possible header formats and encodings, which can cause silent data loss or partial ingestion.

### 3. Limited operational observability
- The pipeline has no unified structured logging or health-monitoring layer.
- Failures during weather ingestion or model build are hard to diagnose from runtime logs alone.

### 4. Weak automated coverage
- The repository has only a minimal smoke test for seasonal fallback behavior.
- Core parsing and model logic are not covered by robust regression tests.

## Medium-priority issues

### 5. Duplicated logic across modules
- JSON loading, path resolution, and station normalization appear in several modules.
- This increases maintenance cost and creates inconsistency risk.

### 6. Incomplete production configuration management
- Configuration is spread across JSON files, hardcoded defaults, and module-level constants.
- This makes environment-specific changes harder to manage safely.

### 7. Debug behavior left active
- Flask is configured with debug-style behavior in app.py.
- That is not appropriate for a production deployment without additional safeguards.

## Suggested remediation order
1. Fix path and configuration handling first.
2. Add robust error handling and retries for network-based data sources.
3. Introduce logging and health checks.
4. Expand tests for parsing and modeling behavior.
5. Refactor duplicated utilities into a shared layer.
