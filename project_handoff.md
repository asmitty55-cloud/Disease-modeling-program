# Disease Modeling Program Handoff

Project path:
C:\Users\AndrewNsmith\Documents\Disease modeling program

Current working state:
- Multi-station backend works.
- Enabled stations:
  - deerlake
  - badger_aut
  - cormack_rcs
  - terra_nova_nat_park_cs
  - winterland_branch_hill
- backend.py --all-stations works.
- ECCC Citypage forecast downloader works:
  python eccc_citypage_forecast.py
- Forecast records: 24 per enabled station.
- Delia forecast projection backend works.
- Blight forecast intentionally disabled from Citypage because Citypage lacks RH, dew point, and precip amount.
- Need clean full-file implementation for:
  - simplified UI: Station/Site → Model only
  - production_sites.json
  - field_observations.json
  - network_gapfill.py
  - observation_engine.py
  - backend.py full replacement
  - index.html full replacement
  - model.html full replacement

Important field observation:
- Springdale is the production site.
- Badger (AUT) is the weather proxy for Springdale.
- Delia radicum adults were observed on traps in Springdale last week.
- Monday June 29, 2026: damaged plug roots / chewed stem verified; root maggot larva observed in chewed stem/root zone before retreating.
- Transplants came from greenhouse source with concerns/rumours of prior infested deliveries.
- Treat as confirmed active Delia infestation/root damage.

Scientific features to implement:
- Delia graph reference lines:
  - 161 DD base 4°C = first emergence / ~1%
  - 204 DD = ~25%
  - 251 DD = ~50% / peak spring flight
  - 304 DD = ~75%
  - 387 DD = ~95%
- Add nearby-station temperature backfill for Delia only:
  - use observed target temp when available
  - use bias-corrected IDW from nearby stations for missing temp_c
  - flag every filled hour
  - do not fabricate RH/dewpoint/precip for blight
- Add observation override:
  - confirmed infestation overrides “below threshold” model language