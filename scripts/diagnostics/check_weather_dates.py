#!/usr/bin/env python3
import json
import os

# Check weather data for deerlake
weather_file = "data/weather/deerlake/weather.json"
if os.path.exists(weather_file):
    with open(weather_file) as f:
        records = json.load(f)
    print(f"Deerlake weather: {len(records)} records")
    if records:
        print(f"  First: {records[0].get('datetime', records[0])}")
        print(f"  Last: {records[-1].get('datetime', records[-1])}")
else:
    print(f"Weather file not found: {weather_file}")
