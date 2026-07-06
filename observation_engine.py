import json
import os
from datetime import datetime

FIELD_OBSERVATIONS_FILE = "field_observations.json"

DELIA_EMERGENCE_THRESHOLDS = [
    {
        "dd": 161,
        "label": "First emergence / ~1%",
        "short_label": "~1%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 204,
        "label": "~25% adult emergence",
        "short_label": "25%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 251,
        "label": "~50% / peak spring flight",
        "short_label": "50% / peak",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 304,
        "label": "~75% adult emergence",
        "short_label": "75%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    },
    {
        "dd": 387,
        "label": "~95% adult emergence",
        "short_label": "95%",
        "source_note": "Approximate Delia radicum/cabbage root maggot emergence threshold."
    }
]


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_date(value):
    if not value:
        return None
    if isinstance(value, datetime):
        return value.date()
    value = str(value).strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def load_field_observations(path=FIELD_OBSERVATIONS_FILE):
    payload = load_json(path, default={"observations": []})
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        observations = payload.get("observations", [])
        if isinstance(observations, list):
            return observations
    return []


def observations_for(site_id=None, model=None, path=FIELD_OBSERVATIONS_FILE):
    observations = load_field_observations(path)
    output = []
    for obs in observations:
        if site_id and obs.get("site_id") != site_id:
            continue
        if model and obs.get("model") != model:
            continue
        output.append(obs)

    output.sort(key=lambda item: item.get("date", ""))
    return output


def latest_confirmed_observation(site_id=None, model=None, path=FIELD_OBSERVATIONS_FILE):
    candidates = [
        obs for obs in observations_for(site_id=site_id, model=model, path=path)
        if obs.get("confirmed") is True
    ]
    if not candidates:
        return None

    candidates.sort(
        key=lambda item: parse_date(item.get("date")) or datetime.min.date()
    )
    return candidates[-1]


def add_delia_threshold_references(model_output):
    model_output["threshold_reference_lines"] = DELIA_EMERGENCE_THRESHOLDS
    model_output["threshold_reference_note"] = (
        "Reference lines show approximate Delia radicum/cabbage root maggot adult emergence thresholds "
        "in degree-days. They are displayed for timing interpretation and should be used with field scouting."
    )
    return model_output


def apply_field_observations(model_output, site_id=None, model=None, path=FIELD_OBSERVATIONS_FILE):
    if model is None:
        raw_model = model_output.get("model", "")
        if raw_model == "delia_radicum":
            model = "delia"
        else:
            model = raw_model

    if model == "delia":
        add_delia_threshold_references(model_output)

    relevant = observations_for(site_id=site_id, model=model, path=path)
    model_output["field_observations"] = relevant

    confirmed = latest_confirmed_observation(site_id=site_id, model=model, path=path)
    if not confirmed:
        return model_output

    if model == "delia" and confirmed.get("observation_type") == "larva_root_damage":
        current_dd = model_output.get("current_cumulative_dd")
        first_threshold = DELIA_EMERGENCE_THRESHOLDS[0]["dd"]

        warnings = [
            "Confirmed active Delia infestation/root damage has been recorded for this production site.",
            "The degree-day model should be interpreted as timing support, not as absence/presence confirmation.",
            "Management interpretation should prioritize the confirmed field finding, crop stage, transplant history, scouting, and label guidance."
        ]

        if isinstance(current_dd, (int, float)) and current_dd < first_threshold:
            warnings.append(
                "Corrected degree-days are below the first-emergence reference threshold; investigate transplant-origin or protected-source infestation strongly."
            )

        model_output["field_observation_override"] = {
            "active": True,
            "model": "delia",
            "site_id": site_id,
            "date": confirmed.get("date"),
            "observation_type": confirmed.get("observation_type"),
            "severity": confirmed.get("severity"),
            "confirmed": True,
            "station_proxy": confirmed.get("station_proxy"),
            "summary": "Confirmed active Delia infestation/root damage in Springdale.",
            "warnings": warnings,
            "observation": confirmed
        }

        model_output["risk"] = "confirmed_active_infestation"
        model_output["status"] = "confirmed_active_infestation"
        model_output["advisory"] = (
            "Confirmed active cabbage root maggot larval feeding/root damage has been observed at this site. "
            "Use degree-days as timing support only; do not interpret a low or pre-threshold model value as absence of infestation. "
            "Scout affected plantings and consider transplant-source risk, crop stage, and label-compliant management options."
        )

    return model_output