import json
import os
import math
import random


def run_delia_model():

    with open("Model_settings.json") as f:
        settings = json.load(f)["delia_radicum"]

    BASE = settings["base_temp"]

    # ---------------------------
    # TEMP WEATHER (daily style)
    # ---------------------------

    weather = []

    for i in range(120):
        weather.append({
            "tmin": random.uniform(5, 10),
            "tmax": random.uniform(12, 20),
            "type": "observed"
        })

    for i in range(120):
        weather.append({
            "tmin": random.uniform(8, 12),
            "tmax": random.uniform(15, 22),
            "type": "forecast"
        })

    # ---------------------------
    # GDD + Gaussian activity
    # ---------------------------

    timeline = []
    gdd_total = 0
    max_val = 0

    for i, day in enumerate(weather):

        gdd = max(0, ((day["tmin"] + day["tmax"]) / 2) - BASE)
        gdd_total += gdd

        activity = (
            math.exp(-((gdd_total - 250) ** 2) / (2 * 45 ** 2)) +
            0.8 * math.exp(-((gdd_total - 825) ** 2) / (2 * 80 ** 2)) +
            0.9 * math.exp(-((gdd_total - 955) ** 2) / (2 * 65 ** 2))
        )

        max_val = max(max_val, activity)

        timeline.append({
            "date": f"day_{i}",
            "type": day["type"],
            "raw": activity
        })

    # normalize to 0–100
    for t in timeline:
        t["activity"] = round((t["raw"] / max_val) * 100, 1) if max_val else 0
        del t["raw"]

    # ---------------------------
    # SAVE OUTPUT
    # ---------------------------

    out_path = os.path.join("data", "models", "delia.json")

    with open(out_path, "w") as f:
        json.dump({"timeline": timeline}, f)

    print("✅ Delia model saved:", out_path)
