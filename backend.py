import os
import json
from datetime import datetime, timedelta
from collections import defaultdict

from modelengine import run_delia_model

# ---------------------------
# PATHS
# ---------------------------

DATA_DIR = "data"
WEATHER_DIR = os.path.join(DATA_DIR, "weather")
MODEL_DIR = os.path.join(DATA_DIR, "models")

os.makedirs(WEATHER_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

# ---------------------------
# TEMP WEATHER GENERATION
# (replace later with real source)
# ---------------------------

def generate_hourly_weather():
    start = datetime(datetime.today().year, 4, 1)
    end = datetime.today() + timedelta(days=5)

    data = []
    current = start

    while current <= end:
        day = current.timetuple().tm_yday
        hour = current.hour

        temp = 8 + (day / 200) * 14

        # realistic humidity pattern (important for blight)
        if 18 <= hour or hour <= 8:
            rh = 92
        else:
            rh = 70

        data.append({
            "datetime": current.strftime("%Y-%m-%d %H:%M"),
            "date": current.strftime("%Y-%m-%d"),
            "temp": temp,
            "rh": rh
        })

        current += timedelta(hours=1)

    return data


def save_weather(data):
    path = os.path.join(WEATHER_DIR, "weather.json")
    with open(path, "w") as f:
        json.dump(data, f)

# ---------------------------
# BLIGHT MODEL (UNCHANGED LOGIC)
# ---------------------------

def build_blight_model():

    path = os.path.join(WEATHER_DIR, "weather.json")
    if not os.path.exists(path):
        return

    with open(path) as f:
        weather = json.load(f)

    timeline = []
    risk = 0

    daily = defaultdict(list)
    for row in weather:
        daily[row["date"]].append(row)

    dates = sorted(daily.keys())

    for i in range(len(dates) - 1):
        day1 = daily[dates[i]]
        day2 = daily[dates[i + 1]]

        def check_day(day):
            hours_rh = sum(1 for h in day if h.get("rh", 0) >= 90)
            min_temp = min(h.get("temp", 0) for h in day)
            return min_temp >= 10 and hours_rh >= 11

        if check_day(day1) and check_day(day2):
            risk += 1
            event = True
        else:
            event = False

        timeline.append({
            "date": dates[i],
            "risk": risk,
            "event": event
        })

    out_path = os.path.join(MODEL_DIR, "blight.json")
    with open(out_path, "w") as f:
        json.dump({"timeline": timeline}, f)

# ---------------------------
# MAIN PIPELINE
# ---------------------------

def run_backend():

    print("Generating weather...")
    weather = generate_hourly_weather()

    print("Saving weather...")
    save_weather(weather)

    print("Running Delia model...")
    run_delia_model()

    print("Running Blight model...")
    build_blight_model()

    print("✅ Backend complete")


if __name__ == "__main__":
    run_backend()