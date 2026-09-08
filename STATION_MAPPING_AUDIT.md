# Station Mapping Audit

Date: 2026-07-23

Scope: audited the configured station definitions and the generated ECCC hourly URL for each requested station. No code or configuration was modified.

## Audit basis

- Station definitions were read from [stations.json](stations.json).
- URL generation follows the same pattern used in [weather_engine.py](weather_engine.py): `https://dd.weather.gc.ca/today/climate/observations/hourly/csv/{province}/{filename}`.
- Cache status was taken from the station status files under [data/weather](data/weather).

## Station-by-station results

| Station | Configured climate ID | Generated ECCC URL | HTTP result | Last successful download date in cache | Mapping appears obsolete? |
|---|---:|---|---|---|---|
| badger_aut | 8400301 | https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8400301_2026_P1H.csv | 200 OK (text/csv) | 2026-07-22T23:30 | No |
| cormack_rcs | 8401295 | https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8401295_2026_P1H.csv | 404 Not Found | 2026-06-25T23:30 | Yes |
| deerlake | 8401502 | https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8401502_2026_P1H.csv | 200 OK (text/csv) | 2026-07-22T23:30 | No |
| terra_nova_nat_park_cs | 8403851 | https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8403851_2026_P1H.csv | 404 Not Found | 2026-06-25T23:30 | Yes |
| winterland_branch_hill | 8404242 | https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8404242_2026_P1H.csv | 404 Not Found | 2026-06-25T23:30 | Yes |

## Invalid climate station mappings identified

These mappings should be treated as invalid or obsolete because the configured climate ID no longer resolves to a live ECCC hourly CSV endpoint:

1. cormack_rcs
   - climate ID: 8401295
   - generated URL: https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8401295_2026_P1H.csv
   - HTTP result: 404 Not Found
   - last successful cached data: 2026-06-25T23:30

2. terra_nova_nat_park_cs
   - climate ID: 8403851
   - generated URL: https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8403851_2026_P1H.csv
   - HTTP result: 404 Not Found
   - last successful cached data: 2026-06-25T23:30

3. winterland_branch_hill
   - climate ID: 8404242
   - generated URL: https://dd.weather.gc.ca/today/climate/observations/hourly/csv/NL/climate_hourly_NL_8404242_2026_P1H.csv
   - HTTP result: 404 Not Found
   - last successful cached data: 2026-06-25T23:30

## Conclusion

The active, currently valid mappings in this audit are badger_aut and deerlake. The other three station mappings appear obsolete because their ECCC climate station IDs return 404 for the generated URL even though older cached data still exists.