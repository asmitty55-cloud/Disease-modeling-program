def normalize_station_id(station_id):
    if station_id is None:
        return ""
    return str(station_id).strip().lower()


def normalize_station_record(station):
    if station is None:
        return None

    normalized = dict(station)
    station_id = normalized.get("id")
    if station_id is None:
        return normalized

    normalized["id"] = normalize_station_id(station_id)
    return normalized


def normalize_station_list(payload):
    from utils.json_utils import normalize_list

    stations = normalize_list(payload)
    return [normalize_station_record(station) for station in stations]
