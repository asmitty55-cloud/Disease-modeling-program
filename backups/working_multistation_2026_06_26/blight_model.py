import json
import os
from collections import defaultdict


def safe_number(value):
    try:
        if value is None:
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def build_blight_model(station_id, weather=None, output_path=None):
    """
    Interim potato late blight model.

    Current logic:
      - Smith-day proxy:
          daily Tmin >= 10 C
          and at least 11 hours with RH >= 90%
      - Full Smith Period:
          two consecutive Smith days
      - Wetness/favourability proxy:
          RH >= 90% hours or rain/fog/drizzle weather text
      - Cumulative favourability score

    This is intentionally conservative and should later be upgraded into a more
    complete blight DSS model with severity units, wetness modelling, forecast
    support, and advisory calibration.
    """

    if weather is None:
        weather = []

    if output_path is None:
        output_path = os.path.join("data", "models", station_id, "blight.json")

    by_day = defaultdict(list)
    skipped = 0

    for row in weather:
        date = row.get("date")

        temp_c = safe_number(row.get("temp_c"))
        rh = safe_number(row.get("rh"))

        if not date or temp_c is None or rh is None:
            skipped += 1
            continue

        by_day[date].append(row)

    timeline = []
    cumulative_favourability = 0
    previous_smith_day = False

    for day in sorted(by_day.keys()):
        rows = by_day[day]

        temps = [
            safe_number(r.get("temp_c"))
            for r in rows
            if safe_number(r.get("temp_c")) is not None
        ]

        rhs = [
            safe_number(r.get("rh"))
            for r in rows
            if safe_number(r.get("rh")) is not None
        ]

        if not temps or not rhs:
            continue

        tmin = min(temps)
        tavg = sum(temps) / len(temps)

        rh90_hours = sum(
            1
            for r in rows
            if safe_number(r.get("rh")) is not None
            and safe_number(r.get("rh")) >= 90
        )

        rain_or_fog_hours = 0

        for r in rows:
            weather_text = str(r.get("weather") or "").lower()

            if (
                "rain" in weather_text
                or "drizzle" in weather_text
                or "fog" in weather_text
            ):
                rain_or_fog_hours += 1

        wet_hours = max(rh90_hours, rain_or_fog_hours)

        smith_day = (
            len(rows) >= 18
            and tmin >= 10
            and rh90_hours >= 11
        )

        full_smith_period = smith_day and previous_smith_day
        previous_smith_day = smith_day

        favourability = 0

        if wet_hours >= 10 and tavg >= 10:
            favourability += 2
        elif wet_hours >= 6 and tavg >= 8:
            favourability += 1

        if full_smith_period:
            favourability += 4
        elif smith_day:
            favourability += 2

        cumulative_favourability += favourability

        if full_smith_period:
            risk = "high"
            advisory = "Full Smith Period detected. Blight-favourable conditions occurred; scout fields and review protectant coverage."
        elif favourability >= 3:
            risk = "watch"
            advisory = "Wet/humid conditions were favourable, but a full Smith Period was not detected."
        elif favourability > 0:
            risk = "low_watch"
            advisory = "Some wetness/favourability present. Continue monitoring."
        else:
            risk = "low"
            advisory = "No major blight-favourable weather signal detected for this day."

        timeline.append({
            "date": day,
            "type": "observed",
            "risk": cumulative_favourability,
            "daily_favourability": favourability,
            "risk_level": risk,
            "event": full_smith_period,
            "smith_day": smith_day,
            "full_smith_period": full_smith_period,
            "tmin_c": round(tmin, 2),
            "tavg_c": round(tavg, 2),
            "rh90_hours": rh90_hours,
            "rain_or_fog_hours": rain_or_fog_hours,
            "wet_hours_proxy": wet_hours,
            "advisory": advisory
        })

    latest = timeline[-1] if timeline else None

    result = {
        "model": "blight",
        "common_name": "Potato late blight",
        "station_id": station_id,
        "method": "Smith Period plus wetness proxy",
        "status": latest.get("risk_level") if latest else "unavailable",
        "risk": latest.get("risk_level") if latest else "unavailable",
        "advisory": latest.get("advisory") if latest else "No valid weather data available for blight model.",
        "data_quality": {
            "status": "warning" if skipped else "ok",
            "skipped_weather_rows": skipped,
            "notes": [
                "Rainfall amount may be unavailable in ECCC hourly CSV; weather text and RH are used as wetness proxies.",
                "This is an interim model pending full blight DSS implementation."
            ]
        },
        "timeline": timeline
    }

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return result