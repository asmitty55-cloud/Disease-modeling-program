import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from weather_engine import load_eccc_csv, validate_raw_csv

FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


def test_valid_csv_parses_records():
    path = os.path.join(FIXTURE_DIR, "weather_valid.csv")
    records = load_eccc_csv(path)

    assert len(records) == 2
    assert records[0]["temp_c"] == 2.1
    assert records[0]["rh"] == 80.0


def test_missing_columns_yield_records_with_missing_values():
    path = os.path.join(FIXTURE_DIR, "weather_missing_columns.csv")
    records = load_eccc_csv(path)

    assert len(records) == 1
    assert records[0]["temp_c"] is None
    assert records[0]["rh"] is None


def test_alternate_headers_are_supported():
    path = os.path.join(FIXTURE_DIR, "weather_alternate_headers.csv")
    records = load_eccc_csv(path)

    assert len(records) == 2
    assert records[0]["temp_c"] == -3.1
    assert records[0]["rh"] == 91.0


def test_empty_input_yields_no_records_and_validation_status():
    path = os.path.join(FIXTURE_DIR, "weather_empty.csv")
    validation = validate_raw_csv(path)

    assert validation["parsed_records"] == 0
    assert validation["validation_status"] == "downloaded_but_no_usable_records"
