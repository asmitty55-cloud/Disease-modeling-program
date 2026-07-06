import csv
import os


STATIONS = [
    "deerlake",
    "cormack_rcs",
    "badger_aut",
    "winterland_branch_hill",
    "terra_nova_nat_park_cs"
]


def nonblank_count(rows, field):
    count = 0

    for row in rows:
        value = row.get(field)

        if value not in (None, "", "NA", "N/A"):
            count += 1

    return count


def inspect_station(station_id):
    path = os.path.join("data", "forecast", station_id, "forecast.csv")

    print("")
    print("=" * 70)
    print(station_id)
    print(path)

    if not os.path.exists(path):
        print("Missing forecast.csv")
        return

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print("records:", len(rows))

    if not rows:
        return

    fields = reader.fieldnames or []

    print("fields:", fields)

    for field in fields:
        print(f"{field}: {nonblank_count(rows, field)} nonblank")

    print("")
    print("first 3 rows:")

    for row in rows[:3]:
        print(row)


def main():
    for station_id in STATIONS:
        inspect_station(station_id)


if __name__ == "__main__":
    main()