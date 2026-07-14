import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from seasonal_weather import load_seasonal_weather_for_station

payload = load_seasonal_weather_for_station(
    'cormack_rcs',
    allow_download=False,
    force_download_if_incomplete=False
)

hourly = payload.get('hourly', [])
assert hourly, 'seasonal payload should contain hourly records'
assert len(hourly) > 720, 'fallback should supply more than the stale June-only payload'
print('fallback records:', len(hourly))
print('first:', hourly[0].get('datetime'))
print('last:', hourly[-1].get('datetime'))
