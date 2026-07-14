#!/usr/bin/env python3
import json
import os

stations = ['deerlake', 'badger_aut', 'cormack_rcs', 'terra_nova_nat_park_cs', 'winterland_branch_hill', 'springdale']
print('Model date check:')
for station in stations:
    path = f'data/models/{station}/delia.json'
    if not os.path.exists(path):
        print(f'{station}: missing')
        continue

    with open(path) as f:
        data = json.load(f)

    timeline = data.get('timeline', [])
    if timeline:
        print(f'{station}: {timeline[-1].get("date")}')
    else:
        print(f'{station}: no timeline')
