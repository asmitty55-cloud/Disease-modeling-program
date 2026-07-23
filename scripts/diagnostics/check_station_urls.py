#!/usr/bin/env python3
import urllib.request

stations = [
    ('cormack_rcs', '8401295', 'NL'),
    ('terra_nova_nat_park_cs', '8403851', 'NL'),
    ('winterland_branch_hill', '8404242', 'NL'),
    ('badger_aut', '8400301', 'NL'),
    ('deerlake', '8401502', 'NL')
]

for sid, climate, province in stations:
    url = f'https://dd.weather.gc.ca/today/climate/observations/hourly/csv/{province}/climate_hourly_{province}_{climate}_2026_P1H.csv'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Disease-modeling-program/1.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            print(sid, 'status', r.status, 'len', r.headers.get('Content-Length'))
    except Exception as e:
        print(sid, 'ERROR', e)
