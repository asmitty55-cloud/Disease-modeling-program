# Full Pipeline Runbook

This runbook follows the full system flow you described:

Weather Data
↓
Validation
↓
Temperature Gapfill
↓
Model Processing
↓
Forecast Integration
↓
API Output
↓
Web Application

## 1. Prerequisites

Open a terminal in the project root:

```bash
cd "c:\Users\AndrewNsmith\Documents\Disease modeling program"
```

Verify Python:

```bash
python --version
```

## 2. Stage 1 — Weather Data

The first stage is collecting weather observations for a station.

### Example: run weather processing for one station

```bash
python weather_engine.py
```

Or explicitly:

```bash
python backend.py --station deerlake
```

### What happens here
- The program loads station configuration from `stations.json`
- It checks for local/remote weather data sources
- It prepares hourly weather records for the selected station

### Typical station examples

```bash
python backend.py --station deerlake
python backend.py --station badger_aut
python backend.py --station cormack_rcs
```

## 3. Stage 2 — Validation

After weather records are loaded, the system validates them for usable quality.

### What validation covers
- missing temperature values
- missing relative humidity values
- incomplete hourly coverage
- long gaps in essential data
- whether the weather data is strong enough for model use

### Where this is handled
- `weather_engine.py`
- `network_gapfill.py`

### Example

```bash
python backend.py --station deerlake
```

The output status and quality notes are written to:

- `data/weather/<station_id>/status.json`
- `data/weather/<station_id>/weather.json`

## 4. Stage 3 — Temperature Gapfill

If temperature values are missing or weak, the program gapfills them using nearby eligible stations and temporal methods.

### What gapfill does
- fills missing temperature rows
- marks backfilled values clearly
- preserves transparency so the user can see where data was filled

### Key module
- `network_gapfill.py`

### Example

```bash
python backend.py --station deerlake
```

This step is automatically part of the backend run.

## 5. Stage 4 — Model Processing

Once weather data is ready, the models are generated.

### Supported model types
- `delia` for cabbage root maggot / Delia radicum
- `blight` for potato late blight

### Example: run one station

```bash
python backend.py --station deerlake
```

### Example: run one production site

```bash
python backend.py --site springdale
```

### Output files

The program writes model results to:

- `data/models/deerlake/delia.json`
- `data/models/deerlake/blight.json`
- `data/models/springdale/delia.json`
- `data/models/springdale/blight.json`

## 6. Stage 5 — Forecast Integration

After the observed-model outputs are built, forecast data is attached where available.

### What forecast integration does
- loads forecast records for the selected station
- overlays forecasted weather onto model outputs
- produces forecast outlooks and risk timelines

### Key modules
- `forecast_engine.py`
- `forecast_projection.py`

### Example

```bash
python backend.py --station deerlake
```

Forecast outputs are incorporated automatically during the backend run.

## 7. Stage 6 — API Output

The pipeline can expose processed results through API endpoints.

### Start the Flask app

```bash
python app.py
```

### Useful endpoints

- `/api/status`
- `/api/model`
- `/api/weather`
- `/health`

### Example

```text
http://127.0.0.1:5000/api/status
```

This returns status and model availability for the selected target.

## 8. Stage 7 — Web Application

The final layer is the web UI that presents the project outputs.

### Start the app

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

### Main pages
- `/` — main page
- `/model` — model view
- `/status` — status view

## 9. Full-run examples

### Example A — one station

```bash
python backend.py --station deerlake
```

### Example B — one production site

```bash
python backend.py --site springdale
```

### Example C — all enabled stations

```bash
python backend.py --all-stations
```

### Example D — all enabled sites

```bash
python backend.py --all-sites
```

### Example E — run without downloading new weather data

```bash
python backend.py --station deerlake --no-download
```

## 10. End-to-end summary

The full workflow is:

1. Run weather collection and validation
2. Gapfill temperature data where needed
3. Build Delia and/or blight model outputs
4. Merge forecast data into the outputs
5. Expose data through the API
6. View the outputs in the web app

## 11. Quick reference

| Task | Command |
| --- | --- |
| Weather processing for one station | `python backend.py --station deerlake` |
| Weather processing for one site | `python backend.py --site springdale` |
| All enabled stations | `python backend.py --all-stations` |
| All enabled sites | `python backend.py --all-sites` |
| Start API/web app | `python app.py` |
| Skip downloads | add `--no-download` |
