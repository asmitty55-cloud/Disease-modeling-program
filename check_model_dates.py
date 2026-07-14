import json
import os

stations = ['deerlake','badger_aut','cormack_rcs','terra_nova_nat_park_cs','winterland_branch_hill','springdale']
print('Model date ranges:')
for s in stations:
    path = f'data/models/{s}/delia.json'
    if os.path.exists(path):
        data = json.load(open(path, encoding='utf-8'))
        timeline = data.get('timeline', [])
        if timeline:
            print(f'{s}: {timeline[-1].get("date")}')
        else:
            print(f'{s}: no timeline')
    else:
        print(f'{s}: file not found')
