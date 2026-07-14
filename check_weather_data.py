import json
import os

print("Checking available weather data:")
files = [
    'data/seasonal_weather/deerlake/seasonal_delia.json',
    'data/weather/deerlake/weather.json'
]

for f in files:
    print(f"\n{f}:")
    if os.path.exists(f):
        try:
            d = json.load(open(f, encoding='utf-8'))
            hourly = d.get('hourly', [])
            if hourly:
                print(f"  {len(hourly)} records")
                print(f"  first: {hourly[0].get('datetime')}")
                print(f"  last: {hourly[-1].get('datetime')}")
            else:
                print("  exists but no hourly data")
        except Exception as e:
            print(f"  error reading: {e}")
    else:
        print("  missing")
