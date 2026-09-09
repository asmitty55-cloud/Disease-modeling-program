import json
import os
from collections import defaultdict

from config.model_defaults import (
    DEWPOINT_SPREAD_WET_C,
    MIN_HOURS_FOR_DAY,
    RH_WET_THRESHOLD,
    SMITH_MIN_TEMP_C,
    SMITH_RH_HOURS,
)


MODEL_VERSION = "interim_blight_v2_wetness_decay"

RISK_DECAY_DRY_DAY = 1
RISK_DECAY_VERY_DRY_DAY = 2


def safe_number(value):
    try:
        if value is None:
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def has_weather_text_signal(text):
    weather_text = str(text or "").lower()

    return (
        "rain" in weather_text
        or "drizzle" in weather_text
        or "fog" in weather_text
        or "mist" in weather_text
        or "shower" in weather_text
    )


def is_wet_hour(row):
    temp_c = safe_number(row.get("temp_c"))
    dewpoint_c = safe_number(row.get("dewpoint_c"))
    rh = safe_number(row.get("rh"))
    precip_mm = safe_number(row.get("precip_mm"))

    if rh is not None and rh >= RH_WET_THRESHOLD:
        return True

    if precip_mm is not None and precip_mm > 0:
        return True

    if temp_c is not None and dewpoint_c is not None:
        if (temp_c - dewpoint_c) <= DEWPOINT_SPREAD_WET_C:
            return True

    if has_weather_text_signal(row.get("weather")):
        return True

    return False


def wet_hour_reason(row):
    reasons = []

    temp_c = safe_number(row.get("temp_c"))
    dewpoint_c = safe_number(row.get("dewpoint_c"))
    rh = safe_number(row.get("rh"))
    precip_mm = safe_number(row.get("precip_mm"))

    if rh is not None and rh >= RH_WET_THRESHOLD:
        reasons.append("rh90")

    if precip_mm is not None and precip_mm > 0:
        reasons.append("precip")

    if temp_c is not None and dewpoint_c is not None:
        if (temp_c - dewpoint_c) <= DEWPOINT_SPREAD_WET_C:
            reasons.append("dewpoint_spread")

    if has_weather_text_signal(row.get("weather")):
        reasons.append("weather_text")

    return reasons


def classify_daily_risk(daily_favourability, risk_index, full_smith_period):
    if full_smith_period or risk_index >= 18:
        return "high"

    if daily_favourability >= 4 or risk_index >= 10:
        return "watch"

    if daily_favourability > 0 or risk_index >= 4:
        return "low_watch"

    return "low"


def advisory_for_day(risk_level, full_smith_period, smith_day, wet_hours, precip_hours, risk_change):
    if full_smith_period:
        return "Full Smith Period detected. Extended humid/wet blight-favourable weather occurred; scout fields and review protectant coverage."

    if risk_level == "high":
        return "High blight-favourability index. Scout fields, pay attention to low/wet areas, and review protectant coverage."

    if risk_level == "watch":
        return "Blight-favourable wet/humid conditions occurred. Increase scouting and monitor forecast conditions."

    if risk_level == "low_watch":
        if smith_day:
            return "One Smith day occurred but a full Smith Period was not detected. Continue monitoring closely."

        if wet_hours >= 10:
            return "Extended wet/humid period occurred. Blight risk remains low-watch; continue monitoring."

        if precip_hours > 0:
            return "Some precipitation-associated wetness occurred. Continue monitoring."

        if risk_change < 0:
            return "Conditions were less favourable and the risk index declined, but continue routine monitoring."

        return "Some wetness/favourability present. Continue monitoring."

    return "No major blight-favourable weather signal detected for this day."


def daily_favourability_score(
    wet_hours,
    rh90_hours,
    precip_hours,
    dewpoint_wet_hours,
    tavg,
    wet_tavg,
    smith_day,
    full_smith_period
):
    score = 0

    if wet_hours >= 16:
        score += 3
    elif wet_hours >= 10:
        score += 2
    elif wet_hours >= 6:
        score += 1

    if wet_hours >= 6:
        if wet_tavg is not None and 10 <= wet_tavg <= 24:
            score += 2
        elif wet_tavg is not None and 7 <= wet_tavg < 10:
            score += 1
        elif wet_tavg is not None and 24 < wet_tavg <= 28:
            score += 1

    if rh90_hours >= 11 and tavg >= 10:
        score += 1

    if precip_hours >= 3:
        score += 1

    if dewpoint_wet_hours >= 10:
        score += 1

    if full_smith_period:
        score += 4
    elif smith_day:
        score += 2

    return score


def build_blight_model(station_id, weather=None, output_path=None):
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
    risk_index = 0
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

        wet_rows = [r for r in rows if is_wet_hour(r)]
        wet_temps = [
            safe_number(r.get("temp_c"))
            for r in wet_rows
            if safe_number(r.get("temp_c")) is not None
        ]

        wet_tavg = None

        if wet_temps:
            wet_tavg = sum(wet_temps) / len(wet_temps)

        rh90_hours = sum(
            1
            for r in rows
            if safe_number(r.get("rh")) is not None
            and safe_number(r.get("rh")) >= RH_WET_THRESHOLD
        )

        precip_hours = sum(
            1
            for r in rows
            if safe_number(r.get("precip_mm")) is not None
            and safe_number(r.get("precip_mm")) > 0
        )

        precip_total_mm = sum(
            safe_number(r.get("precip_mm")) or 0
            for r in rows
        )

        dewpoint_wet_hours = 0

        for r in rows:
            temp_c = safe_number(r.get("temp_c"))
            dewpoint_c = safe_number(r.get("dewpoint_c"))

            if temp_c is not None and dewpoint_c is not None:
                if (temp_c - dewpoint_c) <= DEWPOINT_SPREAD_WET_C:
                    dewpoint_wet_hours += 1

        weather_text_wet_hours = sum(
            1
            for r in rows
            if has_weather_text_signal(r.get("weather"))
        )

        wet_hours = len(wet_rows)

        smith_day = (
            len(rows) >= MIN_HOURS_FOR_DAY
            and tmin >= SMITH_MIN_TEMP_C
            and rh90_hours >= SMITH_RH_HOURS
        )

        full_smith_period = smith_day and previous_smith_day
        previous_smith_day = smith_day

        favourability = daily_favourability_score(
            wet_hours=wet_hours,
            rh90_hours=rh90_hours,
            precip_hours=precip_hours,
            dewpoint_wet_hours=dewpoint_wet_hours,
            tavg=tavg,
            wet_tavg=wet_tavg,
            smith_day=smith_day,
            full_smith_period=full_smith_period
        )

        previous_risk_index = risk_index

        if favourability > 0:
            risk_index += favourability
        else:
            if wet_hours <= 2 and rh90_hours <= 2 and precip_hours == 0:
                risk_index = max(risk_index - RISK_DECAY_VERY_DRY_DAY, 0)
            else:
                risk_index = max(risk_index - RISK_DECAY_DRY_DAY, 0)

        risk_change = risk_index - previous_risk_index

        risk_level = classify_daily_risk(
            daily_favourability=favourability,
            risk_index=risk_index,
            full_smith_period=full_smith_period
        )

        advisory = advisory_for_day(
            risk_level=risk_level,
            full_smith_period=full_smith_period,
            smith_day=smith_day,
            wet_hours=wet_hours,
            precip_hours=precip_hours,
            risk_change=risk_change
        )

        wetness_methods = defaultdict(int)

        for r in rows:
            for reason in wet_hour_reason(r):
                wetness_methods[reason] += 1

        timeline.append({
            "date": day,
            "type": "observed",

            "risk": round(risk_index, 2),
            "daily_favourability": favourability,
            "risk_level": risk_level,
            "event": full_smith_period,
            "smith_day": smith_day,
            "full_smith_period": full_smith_period,
            "tmin_c": round(tmin, 2),
            "tavg_c": round(tavg, 2),
            "rh90_hours": rh90_hours,
            "rain_or_fog_hours": weather_text_wet_hours,
            "wet_hours_proxy": wet_hours,
            "advisory": advisory,

            "risk_index": round(risk_index, 2),
            "risk_change": round(risk_change, 2),
            "wet_tavg_c": round(wet_tavg, 2) if wet_tavg is not None else None,
            "precip_hours": precip_hours,
            "precip_total_mm": round(precip_total_mm, 2),
            "dewpoint_wet_hours": dewpoint_wet_hours,
            "weather_text_wet_hours": weather_text_wet_hours,
            "wetness_methods": dict(wetness_methods),
            "valid_hour_count": len(rows)
        })

    latest = timeline[-1] if timeline else None

    result = {
        "model": "blight",
        "model_version": MODEL_VERSION,
        "common_name": "Potato late blight",
        "station_id": station_id,
        "method": "Smith Period plus RH/precipitation/dewpoint wetness proxy with risk decay",
        "status": latest.get("risk_level") if latest else "unavailable",
        "risk": latest.get("risk_level") if latest else "unavailable",
        "current_risk_index": latest.get("risk_index") if latest else None,
        "advisory": latest.get("advisory") if latest else "No valid weather data available for blight model.",
        "data_quality": {
            "status": "warning" if skipped else "ok",
            "skipped_weather_rows": skipped,
            "notes": [
                "This is an interim potato late blight model pending local validation.",
                "Wetness is estimated from RH, precipitation, dewpoint spread, and weather text where available.",
                "Risk index may decline after dry/unfavourable days; it is not a fungicide recommendation by itself.",
                "Use field scouting, crop susceptibility, local disease presence, and label guidance before management action."
            ]
        },
        "thresholds": {
            "rh_wet_threshold_percent": RH_WET_THRESHOLD,
            "dewpoint_spread_wet_c": DEWPOINT_SPREAD_WET_C,
            "smith_min_temp_c": SMITH_MIN_TEMP_C,
            "smith_rh_hours": SMITH_RH_HOURS,
            "min_hours_for_day": MIN_HOURS_FOR_DAY
        },
        "timeline": timeline
    }

    output_dir = os.path.dirname(output_path)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return result