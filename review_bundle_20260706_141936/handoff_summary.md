# Disease Modeling Program - Handoff Summary

Generated: 2026-07-06T14:19:38

## Current project focus

This project is a local disease/pest modeling and visualization tool for Newfoundland and Labrador agricultural monitoring.

Current active model areas:

1. Cabbage root maggot / Delia radicum
   - Spring emergence timing using DD base 4C.
   - Generation timing using DD base 43F / 6.1C.
   - Seasonal accumulation from March 1.
   - Field observations are treated as separate evidence, not automatic proof of local population emergence.

2. Potato late blight
   - Observed recent weather-based favourability.
   - HRDPS forecast-based weather favourability.
   - Forecast fields include temperature, RH, dew point, precipitation accumulation/increment, and wind speed.
   - Forecast is weather favourability only, not disease confirmation.

## Important files

### HRDPS blight forecast

```text
hrdps_blight_forecast.py
```

Purpose:

- Queries MSC GeoMet / HRDPS WMS point forecast values.
- Extracts temperature, RH, dew point, accumulated precipitation, and wind speed.
- Converts accumulated precipitation into hourly precipitation increments.
- Generates data/forecast_blight/<target>/hrdps_blight_forecast.json.

Example run:

```bat
python hrdps_blight_forecast.py --site springdale --hours 48 --workers 8
```

### Attach HRDPS forecast to blight model output

```text
attach_hrdps_to_blight_outputs.py
```

Purpose:

- Reads data/forecast_blight/<target>/hrdps_blight_forecast.json.
- Attaches HRDPS forecast into data/models/<target>/blight.json.

Example run:

```bat
python attach_hrdps_to_blight_outputs.py --site springdale
```

### UI override

```text
static/model_overrides.js
```

Purpose:

- Intended to override selected frontend render functions without repeatedly editing the large model.html.
- Planned/active visual upgrades include blight calendar matrix, Delia generation DD43 threshold scaling, and future Delia emergence curve.

## Typical run sequence

### Springdale only

```bat
python backend.py --site springdale
python hrdps_blight_forecast.py --site springdale --hours 48 --workers 8
python attach_hrdps_to_blight_outputs.py --site springdale
python app.py
```

Open:

```text
http://127.0.0.1:5000/model?site=springdale&model=blight
```

### All enabled targets

```bat
python backend.py --all-sites
python hrdps_blight_forecast.py --all --hours 48 --workers 8
python attach_hrdps_to_blight_outputs.py --all
python app.py
```

## Known recent fixes

- HRDPS layer discovery works.
- HRDPS value_0 parsing fixed.
- HRDPS forecast time interval expansion fixed.
- HRDPS precipitation layer may be missing from multi-query; single-layer fallback fills it.
- HRDPS precipitation is treated as accumulated precipitation and converted to hourly increments.
- HRDPS forecast successfully attached into Springdale blight output.
- Direct station Delia 6.1C generation model issue was reported as fixed.
- model.html was restored after a corrupted JavaScript override block.

## Known caution areas

1. Do not overwrite hrdps_blight_forecast.py with UI installer code.

Keep these separate:

```text
hrdps_blight_forecast.py
attach_hrdps_to_blight_outputs.py
install_restore_blight_ui.py
static/model_overrides.js
model.html
```

2. Do not use &amp; in browser URLs. Use a real ampersand character.

Use:

```text
http://127.0.0.1:5000/model?site=springdale&model=blight
```

Not:

```text
http://127.0.0.1:5000/model?site=springdale&amp;model=blight
```

3. Field observation interpretation

Springdale field observation confirms crop damage/larva, but should not automatically be interpreted as proof of local Delia emergence. Weather-based model timing and field evidence should remain separate layers.

## Recommended next development tasks

1. Blight calendar matrix
   - Observed Hutton-style
   - Observed Smith-style
   - Observed favourable hours
   - Observed wetness/rain proxy
   - Forecast Hutton-style, HRDPS
   - Forecast Smith-style, HRDPS
   - Forecast favourable hours, HRDPS
   - Forecast wetness/rain proxy, HRDPS

2. Delia generation graph thresholds
   - Add relevant DD43 threshold lines to the generation graph without flattening the early-season scale.

3. Delia emergence curve
   - Add estimated cumulative emergence percent.
   - Add daily emergence intensity / bell curve.

4. Management-grade late blight DSS fields
   - crop stage
   - cultivar susceptibility
   - last spray date
   - rainfall since spray
   - protection interval
   - local inoculum / confirmed outbreak context

## Bundle contents

```text
code_bundle.md
config_bundle.md
frontend_bundle.md
model_outputs_bundle.md
files_manifest.csv
directory_tree.txt
handoff_summary.md
```
