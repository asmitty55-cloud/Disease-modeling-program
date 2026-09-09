from datetime import datetime, date, timedelta
import seasonal_weather as sw


def make_hourly_records(start_date, end_date, station_id="s"):
    records = []
    start_dt = datetime.combine(start_date, datetime.min.time())
    end_dt = datetime.combine(end_date, datetime.min.time()) + timedelta(hours=23)
    cur = start_dt
    while cur <= end_dt:
        records.append({"datetime": cur.strftime("%Y-%m-%dT%H:%M:%S"), "station_id": station_id})
        cur += timedelta(hours=1)
    return records


def test_complete_and_fresh_cache_accepted():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    records = make_hourly_records(start, as_of, "s1")
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is True


def test_missing_hour_rejected():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    records = make_hourly_records(start, as_of, "s_missing_hour")
    records.pop(5)
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is False


def test_missing_day_rejected():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    records = make_hourly_records(start, as_of, "s_missing_day")
    missing_day = date(year, 7, 10)
    records = [
        r for r in records
        if datetime.strptime(r["datetime"], "%Y-%m-%dT%H:%M:%S").date() != missing_day
    ]
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is False


def test_missing_march1_rejected():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    # start after march
    records = make_hourly_records(date(year, 4, 1), as_of, "s2")
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is False


def test_old_last_date_rejected():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    # last date older than freshness cutoff (as_of - 7 days)
    stale_last = as_of - timedelta(days=30)
    records = make_hourly_records(start, stale_last, "s3")
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is False


def test_complete_but_stale_cache_rejected():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    # cover march1 but last date is stale
    records = make_hourly_records(start, as_of - timedelta(days=20), "s4")
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is False


def test_invalid_cache_triggers_rebuild():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    # payload is None
    assert sw.cache_has_complete_march1_coverage(None, start, as_of_date=date(year, 9, 8)) is False


def test_june_only_dataset_fails_completeness():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    june_start = date(year, 6, 1)
    june_end = date(year, 6, 30)
    records = make_hourly_records(june_start, june_end, "s6")
    payload = {"hourly": records}

    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=date(year, 9, 8)) is False


def test_partial_seasonal_dataset_with_unparseable_records_fails():
    year = datetime.now().year
    start = sw.season_start_for_year(year)
    as_of = date(year, 9, 8)
    # create payload with malformed datetime entries
    payload = {"hourly": [{"datetime": "not-a-date"}, {"datetime": None}]}
    assert sw.cache_has_complete_march1_coverage(payload, start, as_of_date=as_of) is False
