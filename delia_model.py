import json

# ---------------------------
# LOAD SETTINGS
# ---------------------------

with open("model_settings.json") as f:
    settings = json.load(f)["delia_radicum"]

BASE = settings["base_temp"]
THRESHOLDS = settings["thresholds"]


# ---------------------------
# GDD CALCULATION
# ---------------------------

def calculate_gdd(weather):
    gdd = 0
    timeline = []

    for i, h in enumerate(weather):

        temp = h["temp"]

        # simple GDD formula
        if temp > BASE:
            gdd += (temp - BASE)

        # determine stage
        stage = get_stage(gdd)

        timeline.append({
            "hour": i,
            "temp": temp,
            "gdd": round(gdd, 2),
            "stage": stage
        })

    return timeline


# ---------------------------
# STAGE CLASSIFICATION
# ---------------------------

def get_stage(gdd):

    if gdd < THRESHOLDS["emergence_start"]:
        return "pre-emergence"

    elif gdd < THRESHOLDS["peak"]:
        return "emergence"

    elif gdd < THRESHOLDS["generation_complete"]:
        return "peak activity"

    else:
        return "generation complete"