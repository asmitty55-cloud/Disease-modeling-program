#!/usr/bin/env python3
import json

with open('data/weather/deerlake/weather.json') as f:
    w = json.load(f)

h = w.get('hourly', [])
print(f"Deerlake weather records: {len(h)}")
if h:
    print(f"First: {h[0].get('datetime')}")
    print(f"Last: {h[-1].get('datetime')}")

# Check data_quality
dq = w.get('data_quality', {})
for source, info in dq.items():
    print(f"\n{source}:")
    print(f"  Records: {info.get('total_records', 0)}")
    print(f"  Date range: {info.get('date_range', {})}")
