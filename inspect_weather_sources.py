#!/usr/bin/env python3
import json
import os

stations = ['deerlake', 'badger_aut', 'cormack_rcs', 'terra_nova_nat_park_cs', 'winterland_branch_hill', 'springdale']
for sid in stations:
    path = f'data/weather/{sid}/weather.json'
    print('\n==' + sid + '==')
    if not os.path.exists(path):
        print('missing weather.json')
        continue
    with open(path, encoding='utf-8') as f:
        payload = json.load(f)
    hourly = payload.get('hourly', [])
    print('records', len(hourly))
    if hourly:
        print('first', hourly[0].get('datetime'))
        print('last', hourly[-1].get('datetime'))
    station = payload.get('station', {})
    print('notes', station.get('notes'))
    raw_dir = f'data/weather/{sid}/raw'
    if os.path.exists(raw_dir):
        files = sorted(os.listdir(raw_dir))
        print('raw files', files[:10])
        for name in files[:5]:
            p = os.path.join(raw_dir, name)
            if os.path.isfile(p) and p.lower().endswith('.csv'):
                print(' ', name, 'size', os.path.getsize(p))
