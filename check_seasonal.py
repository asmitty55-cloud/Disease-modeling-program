#!/usr/bin/env python3
import json
import os

p = 'data/seasonal_weather/deerlake/seasonal_delia.json'
print(f"File exists: {os.path.exists(p)}")

if os.path.exists(p):
    with open(p) as f:
        w = json.load(f)
    h = w.get('hourly', [])
    print(f"Seasonal Delia records: {len(h)}")
    if h:
        print(f"First: {h[0].get('datetime')}")
        print(f"Last: {h[-1].get('datetime')}")
else:
    print("Seasonal weather file does not exist - needs to be downloaded")
