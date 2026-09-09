import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin

from config.endpoints import citypage_forecast_url
from config.paths import FORECAST_DIR, FORECAST_LOCATIONS_FILE


PROVINCE = "NL"
BASE_URL = citypage_forecast_url(PROVINCE)
OUTPUT_DIR = FORECAST_DIR
OUTPUT_FILE = os.path.join(OUTPUT_DIR, f"forecast_site_candidates_{PROVINCE}.json")
FORECAST_LOCATIONS_FILE = FORECAST_LOCATIONS_FILE


BAD_NAME_VALUES = {
    "xmlCreation",
    "forecastIssue",
    "currentConditions",
    "forecastGroup",
    "regionalNormals",
    "riseSet",
    "yesterdayConditions",
    "warnings",
    "dateTime",
    "textSummary",
    "en",
    "fr",
    "NL",
    "Canada",
    "Newfoundland and Labrador"
}


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return

        for name, value in attrs:
            if name.lower() == "href" and value:
                self.links.append(value)


def fetch_text(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Ag-DSS-Forecast-Discovery/1.0"}
    )

    with urllib.request.urlopen(request, timeout=45) as response:
        return response.read().decode("utf-8", errors="replace")


def list_links(url):
    html = fetch_text(url)
    parser = LinkParser()
    parser.feed(html)
    return parser.links


def strip_namespace(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]

    return tag


def site_code_from_filename(filename):
    match = re.search(r"_MSC_CitypageWeather_(s\d+)_en\.xml$", filename)

    if match:
        return match.group(1)

    return None


def looks_like_place_name(value):
    if value is None:
        return False

    value = str(value).strip()

    if not value:
        return False

    if value in BAD_NAME_VALUES:
        return False

    if len(value) < 2 or len(value) > 80:
        return False

    if value.startswith("http"):
        return False

    if re.fullmatch(r"\d+", value):
        return False

    if re.search(r"^\d{4}-\d{2}-\d{2}", value):
        return False

    return True


def possible_names_from_xml_text(xml_text):
    names = []

    patterns = [
        r"<siteData[^>]*\bname=\"([^\"]+)\"",
        r"<siteData[^>]*\bnameEn=\"([^\"]+)\"",
        r"<location[^>]*\bname=\"([^\"]+)\"",
        r"<location[^>]*\bnameEn=\"([^\"]+)\"",
        r"<station[^>]*\bname=\"([^\"]+)\"",
        r"<region[^>]*\bname=\"([^\"]+)\""
    ]

    for pattern in patterns:
        for match in re.findall(pattern, xml_text, flags=re.IGNORECASE):
            if looks_like_place_name(match) and match not in names:
                names.append(match.strip())

    return names


def possible_names_from_xml_tree(root):
    names = []

    for elem in root.iter():
        tag = strip_namespace(elem.tag).lower()

        if tag in ["sitedata", "location", "station", "region", "name", "sitename", "locationname", "city"]:
            for attr_name, attr_value in elem.attrib.items():
                if attr_name.lower() in ["name", "nameen", "sitename", "locationname", "city"]:
                    if looks_like_place_name(attr_value) and attr_value not in names:
                        names.append(attr_value.strip())

            if elem.text and looks_like_place_name(elem.text):
                text = elem.text.strip()

                if text not in names:
                    names.append(text)

    return names


def parse_citypage_xml(xml_text, url, site_code):
    names = possible_names_from_xml_text(xml_text)

    try:
        root = ET.fromstring(xml_text)
        tree_names = possible_names_from_xml_tree(root)

        for name in tree_names:
            if name not in names:
                names.append(name)

    except Exception:
        pass

    name = names[0] if names else ""

    return {
        "site_code": site_code,
        "name": name,
        "possible_names": names[:10],
        "url": url
    }


def normalize_text(value):
    return re.sub(r"[^a-z0-9]+", " ", str(value).lower()).strip()


def score_match(target, candidate):
    target_norm = normalize_text(target)
    candidate_norm = normalize_text(candidate)

    if not target_norm or not candidate_norm:
        return 0

    if target_norm == candidate_norm:
        return 100

    if target_norm in candidate_norm or candidate_norm in target_norm:
        return 80

    target_words = set(target_norm.split())
    candidate_words = set(candidate_norm.split())

    if not target_words or not candidate_words:
        return 0

    overlap = target_words.intersection(candidate_words)

    return int(100 * len(overlap) / max(len(target_words), len(candidate_words)))


def load_forecast_locations():
    if not os.path.exists(FORECAST_LOCATIONS_FILE):
        return {}

    with open(FORECAST_LOCATIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def discover_candidates():
    print("Reading ECCC citypage forecast directory:")
    print(BASE_URL)
    print("")

    hour_links = list_links(BASE_URL)

    hour_dirs = []

    for link in hour_links:
        clean = link.strip("/")

        if re.fullmatch(r"\d{2}", clean):
            hour_dirs.append(clean)

    hour_dirs = sorted(set(hour_dirs))

    print("Hour folders found:", ", ".join(hour_dirs) if hour_dirs else "none")
    print("")

    candidates_by_code = {}

    for hour in hour_dirs:
        hour_url = urljoin(BASE_URL, hour + "/")

        print(f"Scanning {hour_url}")

        try:
            file_links = list_links(hour_url)
        except Exception as exc:
            print(f"  Could not read hour folder {hour}: {exc}")
            continue

        xml_files = []

        for link in file_links:
            if link.endswith("_en.xml") and "_MSC_CitypageWeather_" in link:
                xml_files.append(link)

        print(f"  English XML files found: {len(xml_files)}")

        for xml_file in xml_files:
            site_code = site_code_from_filename(xml_file)

            if not site_code:
                continue

            if site_code in candidates_by_code:
                continue

            xml_url = urljoin(hour_url, xml_file)

            try:
                xml_text = fetch_text(xml_url)

                candidate = parse_citypage_xml(
                    xml_text=xml_text,
                    url=xml_url,
                    site_code=site_code
                )

                candidates_by_code[site_code] = candidate

                display_name = candidate.get("name") or "name not detected"

                print(f"  {site_code}: {display_name}")

            except Exception as exc:
                print(f"  Could not parse {xml_file}: {exc}")

    candidates = list(candidates_by_code.values())
    candidates.sort(key=lambda item: item.get("name", ""))

    return candidates


def build_match_report(candidates, forecast_locations):
    report = {}

    for station_id, info in forecast_locations.items():
        target = info.get("forecast_location_name", "")

        matches = []

        for candidate in candidates:
            score = score_match(target, candidate.get("name", ""))

            if score > 0:
                matches.append({
                    "score": score,
                    "site_code": candidate.get("site_code"),
                    "name": candidate.get("name"),
                    "possible_names": candidate.get("possible_names", []),
                    "url": candidate.get("url")
                })

        matches.sort(key=lambda item: item["score"], reverse=True)

        report[station_id] = {
            "target": target,
            "matches": matches[:10]
        }

    return report


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    forecast_locations = load_forecast_locations()

    candidates = discover_candidates()
    match_report = build_match_report(candidates, forecast_locations)

    payload = {
        "province": PROVINCE,
        "base_url": BASE_URL,
        "candidate_count": len(candidates),
        "candidates": candidates,
        "match_report": match_report
    }

    save_json(OUTPUT_FILE, payload)

    print("")
    print("Forecast location discovery complete.")
    print(f"Candidates found: {len(candidates)}")
    print(f"Wrote: {OUTPUT_FILE}")

    if not forecast_locations:
        print("")
        print("No forecast_locations.json entries found to match.")
        return

    print("")
    print("Best matches from forecast_locations.json:")
    print("------------------------------------------")

    for station_id, item in match_report.items():
        print("")
        print(f"{station_id}: target={item.get('target')}")

        matches = item.get("matches", [])

        if not matches:
            print("  No matches found.")
            continue

        for match in matches[:5]:
            print(
                f"  score={match['score']:>3} | "
                f"{match['site_code']} | "
                f"{match['name']}"
            )


if __name__ == "__main__":
    main()