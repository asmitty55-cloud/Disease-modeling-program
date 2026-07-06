# config_bundle.md

Generated: 2026-07-06T14:19:37

This bundle was created for code review / continuation in chat.

Project root:

```text
C:\Users\AndrewNsmith\Documents\Disease modeling program
```



==========================================================================================
## FILE: stations.json
==========================================================================================

```json
[
  {
    "id": "gander",
    "name": "Gander Intl A",
    "province": "NL",
    "climate_id": "8401703",
    "station_id": "50088",
    "wmo_id": "71803",
    "tc_id": "YQX",
    "lat": 48.936944,
    "lon": -54.568056,
    "elevation_m": 151.2,
    "role": "candidate",
    "enabled": true,
    "update_enabled": false,
    "models_supported": [],
    "potential_models_supported": [],
    "radius_km": 30,
    "status": "downloaded_but_not_usable",
    "operator": "NAV Canada",
    "notes": "Station does not currently meet model weather requirements.; Current-year validation: downloaded_but_unparseable; parsed=0; temp=0; temp_rh=0",
    "validation_score": 25,
    "validation_status": "downloaded_but_unparseable",
    "validation_last_run": "2026-06-26T14:36:42"
  },
  {
    "id": "stjohns_area",
    "name": "St. John's Area",
    "province": "NL",
    "climate_id": "",
    "station_id": "",
    "wmo_id": "",
    "tc_id": "",
    "lat": 47.56,
    "lon": -52.72,
    "elevation_m": null,
    "role": "candidate",
    "enabled": true,
    "update_enabled": false,
    "models_supported": [],
    "potential_models_supported": [],
    "radius_km": 30,
    "status": "missing_climate_id",
    "operator": "",
    "notes": "Station does not currently meet model weather requirements.",
    "validation_score": 15,
    "validation_status": "not_validated",
    "validation_last_run": "2026-06-26T14:36:42"
  },
  {
    "id": "badger_aut",
    "name": "Badger (AUT)",
    "province": "NL",
    "climate_id": "8400301",
    "station_id": "",
    "wmo_id": "71400",
    "tc_id": "WDI",
    "lat": 48.966667,
    "lon": -56.066667,
    "elevation_m": 102.7,
    "role": "supplementary",
    "enabled": true,
    "update_enabled": true,
    "models_supported": [
      "blight",
      "delia"
    ],
    "potential_models_supported": [],
    "radius_km": 35,
    "status": "validated_current_or_local_weather",
    "operator": "ECCC - MSC",
    "notes": "Station has enough usable weather data for: blight, delia; Current-year validation: downloaded_but_unparseable; parsed=0; temp=0; temp_rh=0; Local CSV validation: downloaded_and_usable; parsed=720",
    "validation_score": 60,
    "validation_status": "validated_local_csv",
    "validation_last_run": "2026-06-26T14:36:40"
  },
  {
    "id": "cormack_rcs",
    "name": "Cormack RCS",
    "province": "NL",
    "climate_id": "8401295",
    "station_id": "",
    "wmo_id": "71367",
    "tc_id": "ACM",
    "lat": 49.321953,
    "lon": -57.393336,
    "elevation_m": 165.8,
    "role": "supplementary",
    "enabled": true,
    "update_enabled": true,
    "models_supported": [
      "blight",
      "delia"
    ],
    "potential_models_supported": [],
    "radius_km": 35,
    "status": "validated_current_or_local_weather",
    "operator": "ECCC - MSC",
    "notes": "Station has enough usable weather data for: blight, delia; Current-year validation: file_missing; parsed=0; temp=0; temp_rh=0; Local CSV validation: downloaded_and_usable; parsed=720",
    "validation_score": 60,
    "validation_status": "validated_local_csv",
    "validation_last_run": "2026-06-26T14:36:39"
  },
  {
    "id": "deerlake",
    "name": "Deer Lake A",
    "province": "NL",
    "climate_id": "8401502",
    "station_id": "",
    "wmo_id": "",
    "tc_id": "",
    "lat": 49.21,
    "lon": -57.39,
    "elevation_m": null,
    "role": "supplementary",
    "enabled": true,
    "update_enabled": true,
    "models_supported": [
      "blight",
      "delia"
    ],
    "potential_models_supported": [],
    "radius_km": 35,
    "status": "validated_current_or_local_weather",
    "operator": "ECCC - MSC",
    "notes": "Station has enough usable weather data for: blight, delia; Current-year validation: downloaded_but_unparseable; parsed=0; temp=0; temp_rh=0; Local CSV validation: downloaded_and_usable; parsed=720",
    "validation_score": 60,
    "validation_status": "validated_local_csv",
    "validation_last_run": "2026-06-26T14:36:39"
  },
  {
    "id": "terra_nova_nat_park_cs",
    "name": "Terra Nova Nat Park CS",
    "province": "NL",
    "climate_id": "8403851",
    "station_id": "",
    "wmo_id": "71589",
    "tc_id": "XTP",
    "lat": 48.556944,
    "lon": -53.974444,
    "elevation_m": 106.7,
    "role": "supplementary",
    "enabled": true,
    "update_enabled": true,
    "models_supported": [
      "blight",
      "delia"
    ],
    "potential_models_supported": [],
    "radius_km": 35,
    "status": "validated_current_or_local_weather",
    "operator": "ECCC - MSC",
    "notes": "Station has enough usable weather data for: blight, delia; Current-year validation: file_missing; parsed=0; temp=0; temp_rh=0; Local CSV validation: downloaded_and_usable; parsed=720",
    "validation_score": 60,
    "validation_status": "validated_local_csv",
    "validation_last_run": "2026-06-26T14:36:41"
  },
  {
    "id": "winterland_branch_hill",
    "name": "Winterland Branch Hill",
    "province": "NL",
    "climate_id": "8404242",
    "station_id": "",
    "wmo_id": "73080",
    "tc_id": "ABH",
    "lat": 47.136111,
    "lon": -55.328056,
    "elevation_m": 29.3,
    "role": "supplementary",
    "enabled": true,
    "update_enabled": true,
    "models_supported": [
      "blight",
      "delia"
    ],
    "potential_models_supported": [],
    "radius_km": 35,
    "status": "validated_current_or_local_weather",
    "operator": "ECCC - MSC",
    "notes": "Station has enough usable weather data for: blight, delia; Current-year validation: file_missing; parsed=0; temp=0; temp_rh=0; Local CSV validation: downloaded_and_usable; parsed=720",
    "validation_score": 60,
    "validation_status": "validated_local_csv",
    "validation_last_run": "2026-06-26T14:36:41"
  }
]
```


==========================================================================================
## FILE: forecast_locations.json
==========================================================================================

```json
{
  "deerlake": {
    "forecast_source": "eccc_citypage",
    "forecast_location_name": "Deer Lake",
    "forecast_site_code": "s0000507",
    "enabled": true
  },
  "cormack_rcs": {
    "forecast_source": "eccc_citypage",
    "forecast_location_name": "Deer Lake",
    "forecast_site_code": "s0000507",
    "enabled": true
  },
  "badger_aut": {
    "forecast_source": "eccc_citypage",
    "forecast_location_name": "Grand Falls-Windsor",
    "forecast_site_code": "s0000118",
    "enabled": true
  },
  "winterland_branch_hill": {
    "forecast_source": "eccc_citypage",
    "forecast_location_name": "Marystown",
    "forecast_site_code": "s0000474",
    "enabled": true
  },
  "terra_nova_nat_park_cs": {
    "forecast_source": "eccc_citypage",
    "forecast_location_name": "Clarenville",
    "forecast_site_code": "s0000466",
    "enabled": true
  }
}
```


==========================================================================================
## FILE: production_sites.json
==========================================================================================

```json
[
  {
    "id": "springdale",
    "name": "Springdale",
    "type": "production_site",
    "province": "NL",
    "lat": 49.499,
    "lon": -56.064,
    "enabled": true,
    "models_supported": [
      "delia",
      "blight"
    ],
    "weather_station_selection": {
      "method": "nearest_eligible",
      "max_distance_km": 175,
      "require_enabled": true,
      "require_update_enabled": true,
      "require_model_supported": true
    },
    "forecast_station_selection": {
      "method": "use_selected_weather_station"
    },
    "notes": "Production site of concern. Weather station is selected automatically from the nearest eligible station with usable model support. Temperature gaps are backfilled from nearby eligible stations and flagged. RH, dew point, and precipitation are not fabricated."
  }
]
```


==========================================================================================
## FILE: field_observations.json
==========================================================================================

```json
{
  "observations": [
    {
      "id": "springdale_delia_confirmed_2026_06_29",
      "model": "delia",
      "date": "2026-06-29",
      "location": "Springdale",
      "site_id": "springdale",
      "station_proxy": "badger_aut",
      "observation_type": "larva_root_damage",
      "species": "Delia radicum",
      "common_name": "Cabbage root maggot",
      "confirmed": true,
      "severity": "confirmed_larval_feeding",
      "plant_stage": "transplant",
      "transplants_recently_introduced": true,
      "transplant_origin_risk": "suspected_unconfirmed",
      "notes": "Plant pulled June 29; damaged plug roots/chewed stem observed; cabbage root maggot larva seen in chewed stem/root zone before retreating. Delia radicum adults were also observed on traps in Springdale the prior week.",
      "interpretation": "Confirmed active infestation/root damage. Degree-day model should be interpreted as timing support, not absence/presence confirmation."
    }
  ]
}
```


==========================================================================================
## FILE: model_metadata.json
==========================================================================================

```json
{
  "delia": {
    "id": "delia",
    "name": "Cabbage Root Maggot",
    "scientific_name": "Delia radicum",
    "type": "pest",
    "status": "active",
    "implemented": true,
    "model_file": "delia_model.py",
    "default_crop": "cabbage",
    "host_crops": ["cabbage", "rutabaga"],
    "summary": "Degree-day model for cabbage root maggot monitoring in cole crops and rutabaga.",
    "source_note": "Uses Newfoundland and Labrador root maggot degree-day thresholds: base 4.4 C, egg monitoring around 200-220 DD, first-generation peak about 220 DD, and rutabaga second-generation monitoring around 780-800 DD.",
    "limitations": [
      "Official advisory uses daily min/max degree-day accumulation.",
      "Hourly degree-days are shown for comparison only unless thresholds are locally revalidated.",
      "Treatment decisions should be based on field observations, egg monitoring, crop stage, and label guidance."
    ]
  },
  "blight": {
    "id": "blight",
    "name": "Potato Late Blight",
    "scientific_name": "Phytophthora infestans",
    "type": "disease",
    "status": "interim",
    "implemented": true,
    "model_file": "blight_model.py",
    "default_crop": "potato",
    "host_crops": ["potato"],
    "summary": "Interim weather-based potato late blight advisory using Smith Period and wetness proxy logic.",
    "source_note": "Uses a conservative Smith Period-style check and wetness proxy from relative humidity and weather text.",
    "limitations": [
      "This is an interim model pending full late blight DSS implementation.",
      "Rainfall amount may be unavailable or incomplete in ECCC hourly CSV files.",
      "Relative humidity and weather text are currently used as wetness proxies.",
      "Future improvements should include severity units, wetness duration modelling, forecast support, and advisory calibration."
    ]
  },
  "beetle": {
    "id": "beetle",
    "name": "Colorado Potato Beetle",
    "scientific_name": "Leptinotarsa decemlineata",
    "type": "pest",
    "status": "planned",
    "implemented": false,
    "model_file": null,
    "default_crop": "potato",
    "host_crops": ["potato"],
    "summary": "Future model placeholder for Colorado potato beetle.",
    "source_note": "Not currently implemented.",
    "limitations": [
      "Model not currently available."
    ]
  },
  "rust_fly": {
    "id": "rust_fly",
    "name": "Carrot Rust Fly",
    "scientific_name": "Psila rosae",
    "type": "pest",
    "status": "planned",
    "implemented": false,
    "model_file": null,
    "default_crop": "carrot",
    "host_crops": ["carrot", "parsnip"],
    "summary": "Future model placeholder for carrot rust fly.",
    "source_note": "Not currently implemented.",
    "limitations": [
      "Model not currently available."
    ]
  }
}
```


==========================================================================================
## FILE: crops.json
==========================================================================================

```json
[
  {
    "id": "potato",
    "name": "Potato",
    "models": [
      {
        "id": "blight",
        "name": "Late Blight",
        "type": "disease",
        "implemented": true,
        "description": "Weather-based potato late blight advisory using Smith Period and wetness proxy logic."
      },
      {
        "id": "beetle",
        "name": "Colorado Potato Beetle",
        "type": "pest",
        "implemented": false,
        "description": "Future model placeholder. Not currently implemented."
      }
    ]
  },
  {
    "id": "cabbage",
    "name": "Cabbage",
    "models": [
      {
        "id": "delia",
        "name": "Cabbage Root Maggot",
        "scientific_name": "Delia radicum",
        "type": "pest",
        "implemented": true,
        "description": "Degree-day model for cabbage root maggot monitoring."
      }
    ]
  },
  {
    "id": "rutabaga",
    "name": "Rutabaga",
    "models": [
      {
        "id": "delia",
        "name": "Cabbage Root Maggot",
        "scientific_name": "Delia radicum",
        "type": "pest",
        "implemented": true,
        "description": "Degree-day model including rutabaga second-generation monitoring window."
      }
    ]
  },
  {
    "id": "carrot",
    "name": "Carrot",
    "models": [
      {
        "id": "rust_fly",
        "name": "Carrot Rust Fly",
        "type": "pest",
        "implemented": false,
        "description": "Future model placeholder. Not currently implemented."
      }
    ]
  },
  {
    "id": "parsnip",
    "name": "Parsnip",
    "models": [
      {
        "id": "rust_fly",
        "name": "Carrot Rust Fly",
        "type": "pest",
        "implemented": false,
        "description": "Future model placeholder. Not currently implemented."
      }
    ]
  },
  {
    "id": "beet",
    "name": "Beet",
    "models": []
  }
]
```
