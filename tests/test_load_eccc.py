from weather_engine import load_eccc_csv

path = 'data/weather/deerlake/raw/climate_hourly_NL_8401502_2026_P1H.csv'
try:
    records = load_eccc_csv(path)
    print(f"Successfully loaded {len(records)} records")
    if records:
        print(f"First record: {records[0]}")
        print(f"Last record: {records[-1]}")
    else:
        print("No records found. Checking raw CSV...")
        with open(path, encoding='latin-1') as f:
            import csv
            reader = csv.DictReader(f)
            first_row = next(reader, None)
            print(f"Column names: {list(first_row.keys()) if first_row else 'none'}")
            print(f"First row keys: {first_row}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
