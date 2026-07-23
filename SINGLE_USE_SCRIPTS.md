# Single-Use / One-Off Script Inventory

This report identifies scripts that appear to have been written as one-time fixes, migrations, repair tools, debugging utilities, temporary backfills, or ad hoc data conversions.

## Candidate files

### 1. install_model_overrides.py
- Purpose: Installs a JavaScript override bundle into the static UI and model HTML to alter rendering behaviour.
- Evidence it is no longer needed:
  - The script writes a static override file and patches HTML directly, which is a one-off deployment action rather than a reusable runtime component.
  - The repository already contains the generated artifact under static, and the current workflow appears to rely on the checked-in output rather than re-running the installer.
  - The script name itself indicates an installation action rather than a general-purpose service.
- Risk if removed:
  - Low to medium. If the override file and HTML patch are still needed for the current UI, removal could leave the repository without a repeatable way to reproduce that change.
- Safe archive recommendation:
  - Archive to a legacy-tools folder or archive bundle with a note that it was used to install a UI override once and is not part of the runtime pipeline.

### 2. install_restore_blight_ui.py
- Purpose: Restores or installs the blight UI output and related override assets, including the override script and model HTML patching.
- Evidence it is no longer needed:
  - The file is explicitly written as a restoration/install script, not as an ongoing production component.
  - It contains large embedded replacement blocks and manual file writes for UI artifacts.
  - The current runtime appears to depend on the resulting files, but the installer itself is procedural and one-shot.
- Risk if removed:
  - Medium. Removing it could make the UI repair path non-reproducible if the same patch needs to be re-applied later.
- Safe archive recommendation:
  - Archive as a legacy repair utility and preserve the generated output artifacts in the main app tree.

### 3. restore_model_html.py
- Purpose: Repairs model.html by removing a corrupted local override block and rewriting the file.
- Evidence it is no longer needed:
  - The script is narrowly scoped to repairing a specific HTML file after an override corruption event.
  - The filename and contents clearly describe a recovery/repair operation rather than a general-purpose feature.
  - It writes directly to a specific artifact and is not part of the ongoing processing pipeline.
- Risk if removed:
  - Medium. Without it, future recovery from similar HTML corruption would require manual editing.
- Safe archive recommendation:
  - Archive with the note that it was used to repair a specific model.html corruption incident.

### 4. make_review_bundles.py
- Purpose: Creates review bundles and handoff archives for code review or continuation in chat.
- Evidence it is no longer needed:
  - The script is clearly a packaging/debugging helper for review workflows.
  - It generates a timestamped bundle directory and is not used by the production runtime.
  - It references other temporary repair scripts such as repair_model_js.py and fix_model_html.py, which are not present in the active tree.
- Risk if removed:
  - Low. It is a documentation and review aid rather than a runtime dependency.
- Safe archive recommendation:
  - Archive to a tooling or review-helpers area; it can be retained for historical handoff workflows.

### 5. inspect_weather_sources.py
- Purpose: Inspect available weather data sources for debugging.
- Evidence it is no longer needed:
  - It is a debugging/inspection script with no role in the normal pipeline.
  - The file name indicates investigation rather than operational functionality.
- Risk if removed:
  - Low. It is only useful for ad hoc debugging and not part of the live workflow.
- Safe archive recommendation:
  - Archive with other diagnostics and mark it as a debugging utility.

### 6. inspect_forecast_fields.py
- Purpose: Inspects forecast field names for debugging and data mapping.
- Evidence it is no longer needed:
  - It is a diagnostic utility for understanding forecast schema structure.
  - It is not tied to the runtime model execution path.
- Risk if removed:
  - Low. It may be useful for future schema changes but is not required for current operations.
- Safe archive recommendation:
  - Archive with diagnostic utilities or keep in a debug-tools folder.

### 7. check_model_dates.py
- Purpose: Checks model output dates for consistency.
- Evidence it is no longer needed:
  - It is a one-off validation helper for a specific data consistency issue.
  - It appears to be a diagnostic script rather than part of the model pipeline.
- Risk if removed:
  - Low. It is operationally useful only for a narrow check.
- Safe archive recommendation:
  - Archive to a diagnostics archive folder.

### 8. check_all_model_dates.py
- Purpose: Checks all model output dates.
- Evidence it is no longer needed:
  - Similar to check_model_dates.py, it is a narrow diagnostic script rather than a reusable service.
- Risk if removed:
  - Low. It can be recreated if needed.
- Safe archive recommendation:
  - Archive with other ad hoc diagnostics.

### 9. check_weather_dates.py
- Purpose: Checks weather data dates for a station or dataset.
- Evidence it is no longer needed:
  - It is a narrow operational check script rather than a production component.
- Risk if removed:
  - Low. It is useful for manual debugging but not required for the live workflow.
- Safe archive recommendation:
  - Archive with other manual validation scripts.

### 10. check_weather_data.py
- Purpose: Checks available weather data sources or contents.
- Evidence it is no longer needed:
  - It is another ad hoc inspection script.
- Risk if removed:
  - Low. It may assist in troubleshooting but is not part of the core workflow.
- Safe archive recommendation:
  - Archive to a debug/diagnostic toolbox folder.

### 11. check_station_urls.py
- Purpose: Checks station URL or endpoint correctness.
- Evidence it is no longer needed:
  - It looks like an environment-specific network or source validation helper.
  - It does not appear to be invoked by the main app or backend.
- Risk if removed:
  - Low to medium. It may be useful for troubleshooting station data source issues.
- Safe archive recommendation:
  - Archive as a legacy data-source diagnostic tool.

### 12. check_seasonal.py
- Purpose: Checks seasonal weather data handling.
- Evidence it is no longer needed:
  - It is a narrow debugging/validation script with no clear role in the runtime pipeline.
- Risk if removed:
  - Low. It is only useful for investigation and troubleshooting.
- Safe archive recommendation:
  - Archive as a seasonal-data diagnostic helper.

### 13. check_weather_detail.py
- Purpose: Checks detailed weather quality or record-level diagnostics.
- Evidence it is no longer needed:
  - It appears to be a manual debugging utility for inspecting weather detail.
- Risk if removed:
  - Low. It may be useful in future data-quality investigations.
- Safe archive recommendation:
  - Archive with the other manual weather diagnostics.

### 14. blank.py
- Purpose: Placeholder or empty script.
- Evidence it is no longer needed:
  - The file contains no meaningful logic.
- Risk if removed:
  - Very low. Removal would not affect runtime behavior.
- Safe archive recommendation:
  - Archive or delete outright; it is not part of any workflow.

### 15. test_load_eccc.py
- Purpose: Quick smoke test for ECCC data loading.
- Evidence it is no longer needed:
  - It is a test utility and not part of the main runtime.
  - The repository already includes a more direct test under tests/test_seasonal_fallback.py.
- Risk if removed:
  - Low. It is a lightweight validation helper.
- Safe archive recommendation:
  - Archive to a test-helpers folder or keep under tests/.

### 16. tests/test_seasonal_fallback.py
- Purpose: Regression smoke test for seasonal fallback behavior.
- Evidence it is no longer needed:
  - It is a test asset rather than a production script.
  - It is not part of the live application flow.
- Risk if removed:
  - Low to medium. Removing it would reduce regression coverage.
- Safe archive recommendation:
  - Keep under tests/; no archive needed unless the project is simplifying its test layout.

### 17. backups/ working-tree copies
- Purpose: Historical snapshots of earlier versions of the app and models.
- Evidence they are no longer needed:
  - These files are present under backups/ and are clearly historical snapshots rather than active sources.
  - The repository already has the active workflow in the root-level modules.
- Risk if removed:
  - Medium. They may be useful for rollback or historical comparison.
- Safe archive recommendation:
  - Keep in backups/ or move to a true archive location such as archive/legacy_backups/ and retain as read-only history.

## Summary of likely archive candidates

Highest-confidence candidates for archiving:
- install_model_overrides.py
- install_restore_blight_ui.py
- restore_model_html.py
- make_review_bundles.py
- inspect_weather_sources.py
- inspect_forecast_fields.py
- check_*.py diagnostic utilities
- blank.py
- test_load_eccc.py

Lower-confidence candidates:
- backups/ historical snapshots
- tests/test_seasonal_fallback.py
