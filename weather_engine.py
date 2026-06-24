import os
import json
import requests
import csv
from io import StringIO
from datetime import datetime, timedelta

DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")

os.makedirs(WEATHER_DIR, exist_ok=True)

# ---------------------------
# CONFIG (KNOWN WORKING)
# ---------------------------

STATION_ID = 50212  # ✅ Deer Lake A climate station (WORKING ID)
YEAR = datetime.today().year
MONTH = datetime.today().month

FORECAST_STATION = "s0000280"
PROVINCE = "NL"


# ---------------------------
# FETCH OBSERVED (RELIABLE)
# ---------------------------

def fetch_observed():

    import os
    import csv

    file_path = os.path.join("data", "weather", "deer_lake.csv")

    if not os.path.exists(file_path):
        print("⚠ deer_lake.csv not found")
        return []

    print("✅ Loading Deer Lake CSV data")

    results = []

    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            try:
                dt = row["Date/Time (LST)"]

                temp = float(row["Temp (°C)"]) if row["Temp (°C)"] else None
                rh = float(row["Rel Hum (%)"]) if row["Rel Hum (%)"] else None
                rain = float(row["Precip. Amount (mm)"]) if row["Precip. Amount (mm)"] else 0

                results.append({
                    "datetime": dt,
                    "date": dt.split(" ")[0],
                    "temp": temp,
                    "rh": rh,
                    "rain": rain,
                    "type": "observed"
                })

            except:
                continue

    return results
# ---------------------------
# FETCH FORECAST (SAFE)
# ---------------------------

def fetch_forecast():

    url = f"https://dd.weather.gc.ca/citypage_weather/json/{PROVINCE}/{FORECAST_STATION}_e.json"

    try:
        res = requests.get(url, timeout=10)

        if res.status_code != 200:
            return []

        data = res.json()
        hourly = data.get("hourlyForecast", [])

        results = []

        for h in hourly:
            try:
                dt = h["dateTime"]

                results.append({
                    "datetime": dt.replace("T", " ").replace("Z", ""),
                    "date": dt.split("T")[0],
                    "temp": float(h["temperature"]["value"]),
                    "rh": float(h["relativeHumidity"]["value"]),
                    "rain": 0,
                    "type": "forecast"
                })

            except:
                continue

        return results

    except:
        return []


# ---------------------------
# MERGE
# ---------------------------

def merge_data(observed, forecast):

    if not observed:
        return forecast

    merged = observed.copy()

    last_obs = observed[-1]["datetime"]

    for f in forecast:
        if f["datetime"] > last_obs:
            merged.append(f)

    return merged


# ---------------------------
# GAP FILL
# ---------------------------

def fill_gaps(data):

    if not data:
        return data

    filled = data.copy()
    gap_start = None

    for i in range(len(filled)):

        if filled[i]["temp"] is None:

            if gap_start is None:
                gap_start = i

        elif gap_start is not None:

            gap_length = i - gap_start

            before = filled[gap_start - 1] if gap_start > 0 else None
            after = filled[i]

            for j in range(gap_start, i):

                ratio = (j - gap_start + 1) / (gap_length + 1)

                if before:
                    filled[j]["temp"] = before["temp"] + (after["temp"] - before["temp"]) * ratio
                    filled[j]["rh"] = before["rh"] + (after["rh"] - before["rh"]) * ratio
                else:
                    filled[j]["temp"] = after["temp"]
                    filled[j]["rh"] = after["rh"]

                filled[j]["rain"] = None
                filled[j]["filled"] = True

            gap_start = None

    return filled


# ---------------------------
# SAVE
# ---------------------------

def save_weather(data):

    path = os.path.join(WEATHER_DIR, "weather.json")

    with open(path, "w") as f:
        json.dump(data, f)


# ---------------------------
# FALLBACK (FINAL SAFETY)
# ---------------------------

def fallback():

    print("⚠ Using fallback data")

    start = datetime(datetime.today().year, 4, 1)
    end = datetime.today()

    data = []
    current = start

    while current <= end:
        temp = 8
        rh = 80

        data.append({
            "datetime": current.strftime("%Y-%m-%d %H:%M"),
            "date": current.strftime("%Y-%m-%d"),
            "temp": temp,
            "rh": rh,
            "rain": 0,
            "type": "observed"
        })

        current += timedelta(hours=1)

    return data


# ---------------------------
# RUN
# ---------------------------

def run_weather_engine():

    print("Fetching observed data...")
    observed = fetch_observed()

    print(f"Observed hours: {len(observed)}")

    print("Fetching forecast...")
    forecast = fetch_forecast()
    print(f"Forecast hours: {len(forecast)}")

    data = merge_data(observed, forecast)

    if not data:
        data = fallback()

    print("Filling gaps...")
    clean = fill_gaps(data)

    print("Saving weather...")
    save_weather(clean)

    print("✅ Weather engine complete")


# ---------------------------
# ENTRY
# ---------------------------

if __name__ == "__main__":
    run_weather_engine()