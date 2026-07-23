import csv
import hashlib
import os
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(".").resolve()
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_DIR = PROJECT_ROOT / f"review_bundle_{TIMESTAMP}"

MAX_FILE_CHARS = 1_500_000
MAX_TREE_DEPTH = 5


BUNDLES = {
    "code_bundle.md": [
        "app.py",
        "backend.py",
        "weather_engine.py",
        "delia_model.py",
        "blight_model.py",
        "forecast_engine.py",
        "forecast_projection.py",
        "eccc_citypage_forecast.py",
        "discover_forecast_locations.py",
        "network_gapfill.py",
        "observation_engine.py",
        "hrdps_blight_forecast.py",
        "attach_hrdps_to_blight_outputs.py",
        "make_review_bundles.py",
        "make_review_bundle.py",
        "install_restore_blight_ui.py",
        "install_model_overrides.py",
        "restore_model_html.py",
        "repair_model_js.py",
        "deep_clean_model_html.py",
        "fix_model_html.py",
        "replace_corrupt_override.py",
        "fix_unexpected_star.py"
    ],

    "config_bundle.md": [
        "stations.json",
        "forecast_locations.json",
        "production_sites.json",
        "field_observations.json",
        "model_metadata.json",
        "crops.json"
    ],

    "frontend_bundle.md": [
        "index.html",
        "model.html",
        "status.html",
        "crop.html",
        "templates/index.html",
        "templates/model.html",
        "templates/status.html",
        "templates/crop.html",
        "static/model_overrides.js",
        "static/style.css",
        "static/app.js"
    ],

    "model_outputs_bundle.md": [
        "data/models/springdale/delia.json",
        "data/models/springdale/blight.json",
        "data/forecast_blight/springdale/hrdps_blight_forecast.json",

        "data/models/deerlake/delia.json",
        "data/models/deerlake/blight.json",
        "data/forecast_blight/deerlake/hrdps_blight_forecast.json",

        "data/models/cormack_rcs/delia.json",
        "data/models/cormack_rcs/blight.json",
        "data/forecast_blight/cormack_rcs/hrdps_blight_forecast.json",

        "data/models/badger_aut/delia.json",
        "data/models/badger_aut/blight.json",
        "data/forecast_blight/badger_aut/hrdps_blight_forecast.json"
    ]
}


EXT_TO_LANGUAGE = {
    ".py": "python",
    ".json": "json",
    ".html": "html",
    ".css": "css",
    ".js": "javascript",
    ".md": "markdown",
    ".txt": "text",
    ".csv": "csv",
    ".log": "text"
}


IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".venv",
    "venv",
    "env",
    "node_modules",
    ".mypy_cache",
    ".ruff_cache"
}


IGNORE_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".sqlite",
    ".db",
    ".zip",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".ico",
    ".pdf",
    ".docx",
    ".xlsx",
    ".pptx"
}


def language_for_file(path):
    _, ext = os.path.splitext(str(path))
    return EXT_TO_LANGUAGE.get(ext.lower(), "text")


def read_file(path):
    full_path = PROJECT_ROOT / path

    with open(full_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    if len(content) > MAX_FILE_CHARS:
        content = (
            content[:MAX_FILE_CHARS]
            + "\n\n"
            + f"... [TRUNCATED BY make_review_bundles.py after {MAX_FILE_CHARS:,} characters] ...\n"
        )

    return content


def sha256_file(path):
    full_path = PROJECT_ROOT / path

    if not full_path.exists() or not full_path.is_file():
        return ""

    h = hashlib.sha256()

    with open(full_path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)

    return h.hexdigest()


def write_bundle(bundle_name, files):
    output_path = OUTPUT_DIR / bundle_name

    with open(output_path, "w", encoding="utf-8") as out:
        out.write(f"# {bundle_name}\n\n")
        out.write(f"Generated: {datetime.now().isoformat(timespec='seconds')}\n\n")
        out.write("This bundle was created for code review / continuation in chat.\n\n")
        out.write("Project root:\n\n")
        out.write("```text\n")
        out.write(str(PROJECT_ROOT))
        out.write("\n```\n\n")

        for path in files:
            out.write("\n\n")
            out.write("=" * 90 + "\n")
            out.write(f"## FILE: {path}\n")
            out.write("=" * 90 + "\n\n")

            full_path = PROJECT_ROOT / path

            if not full_path.exists():
                out.write(f"**MISSING FILE:** `{path}`\n")
                continue

            if full_path.is_dir():
                out.write(f"**DIRECTORY, NOT FILE:** `{path}`\n")
                continue

            language = language_for_file(path)
            content = read_file(path)

            out.write(f"```{language}\n")
            out.write(content)

            if not content.endswith("\n"):
                out.write("\n")

            out.write("```\n")


def collect_all_bundle_files():
    seen = []

    for files in BUNDLES.values():
        for path in files:
            if path not in seen:
                seen.append(path)

    return seen


def write_manifest():
    manifest_path = OUTPUT_DIR / "files_manifest.csv"
    rows = []

    for path in collect_all_bundle_files():
        full_path = PROJECT_ROOT / path
        exists = full_path.exists()
        is_file = full_path.is_file() if exists else False

        rows.append({
            "path": path,
            "exists": exists,
            "is_file": is_file,
            "size_bytes": full_path.stat().st_size if exists and is_file else "",
            "modified": datetime.fromtimestamp(full_path.stat().st_mtime).isoformat(timespec="seconds") if exists else "",
            "sha256": sha256_file(path) if exists and is_file else ""
        })

    with open(manifest_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "path",
                "exists",
                "is_file",
                "size_bytes",
                "modified",
                "sha256"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)


def should_skip_tree_path(path):
    parts = set(path.parts)

    if parts & IGNORE_DIRS:
        return True

    if path.suffix.lower() in IGNORE_SUFFIXES:
        return True

    if path.name.startswith("review_bundle_"):
        return True

    return False


def walk_tree(base, max_depth=MAX_TREE_DEPTH):
    lines = []

    def walk(path, prefix="", depth=0):
        if depth > max_depth:
            return

        try:
            entries = sorted(path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        except Exception:
            return

        filtered = []

        for entry in entries:
            try:
                rel = entry.relative_to(PROJECT_ROOT)
            except Exception:
                continue

            if not should_skip_tree_path(rel):
                filtered.append(entry)

        for index, entry in enumerate(filtered):
            connector = "└── " if index == len(filtered) - 1 else "├── "
            display = entry.name + ("/" if entry.is_dir() else "")
            lines.append(prefix + connector + display)

            if entry.is_dir():
                extension = "    " if index == len(filtered) - 1 else "│   "
                walk(entry, prefix + extension, depth + 1)

    lines.append(PROJECT_ROOT.name + "/")
    walk(base)

    return "\n".join(lines)


def write_directory_tree():
    tree_path = OUTPUT_DIR / "directory_tree.txt"

    with open(tree_path, "w", encoding="utf-8") as f:
        f.write(walk_tree(PROJECT_ROOT))
        f.write("\n")


def write_handoff_summary():
    summary_path = OUTPUT_DIR / "handoff_summary.md"

    lines = [
        "# Disease Modeling Program - Handoff Summary",
        "",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        "",
        "## Current project focus",
        "",
        "This project is a local disease/pest modeling and visualization tool for Newfoundland and Labrador agricultural monitoring.",
        "",
        "Current active model areas:",
        "",
        "1. Cabbage root maggot / Delia radicum",
        "   - Spring emergence timing using DD base 4C.",
        "   - Generation timing using DD base 43F / 6.1C.",
        "   - Seasonal accumulation from March 1.",
        "   - Field observations are treated as separate evidence, not automatic proof of local population emergence.",
        "",
        "2. Potato late blight",
        "   - Observed recent weather-based favourability.",
        "   - HRDPS forecast-based weather favourability.",
        "   - Forecast fields include temperature, RH, dew point, precipitation accumulation/increment, and wind speed.",
        "   - Forecast is weather favourability only, not disease confirmation.",
        "",
        "## Important files",
        "",
        "### HRDPS blight forecast",
        "",
        "```text",
        "hrdps_blight_forecast.py",
        "```",
        "",
        "Purpose:",
        "",
        "- Queries MSC GeoMet / HRDPS WMS point forecast values.",
        "- Extracts temperature, RH, dew point, accumulated precipitation, and wind speed.",
        "- Converts accumulated precipitation into hourly precipitation increments.",
        "- Generates data/forecast_blight/<target>/hrdps_blight_forecast.json.",
        "",
        "Example run:",
        "",
        "```bat",
        "python hrdps_blight_forecast.py --site springdale --hours 48 --workers 8",
        "```",
        "",
        "### Attach HRDPS forecast to blight model output",
        "",
        "```text",
        "attach_hrdps_to_blight_outputs.py",
        "```",
        "",
        "Purpose:",
        "",
        "- Reads data/forecast_blight/<target>/hrdps_blight_forecast.json.",
        "- Attaches HRDPS forecast into data/models/<target>/blight.json.",
        "",
        "Example run:",
        "",
        "```bat",
        "python attach_hrdps_to_blight_outputs.py --site springdale",
        "```",
        "",
        "### UI override",
        "",
        "```text",
        "static/model_overrides.js",
        "```",
        "",
        "Purpose:",
        "",
        "- Intended to override selected frontend render functions without repeatedly editing the large model.html.",
        "- Planned/active visual upgrades include blight calendar matrix, Delia generation DD43 threshold scaling, and future Delia emergence curve.",
        "",
        "## Typical run sequence",
        "",
        "### Springdale only",
        "",
        "```bat",
        "python backend.py --site springdale",
        "python hrdps_blight_forecast.py --site springdale --hours 48 --workers 8",
        "python attach_hrdps_to_blight_outputs.py --site springdale",
        "python app.py",
        "```",
        "",
        "Open:",
        "",
        "```text",
        "http://127.0.0.1:5000/model?site=springdale&model=blight",
        "```",
        "",
        "### All enabled targets",
        "",
        "```bat",
        "python backend.py --all-sites",
        "python hrdps_blight_forecast.py --all --hours 48 --workers 8",
        "python attach_hrdps_to_blight_outputs.py --all",
        "python app.py",
        "```",
        "",
        "## Known recent fixes",
        "",
        "- HRDPS layer discovery works.",
        "- HRDPS value_0 parsing fixed.",
        "- HRDPS forecast time interval expansion fixed.",
        "- HRDPS precipitation layer may be missing from multi-query; single-layer fallback fills it.",
        "- HRDPS precipitation is treated as accumulated precipitation and converted to hourly increments.",
        "- HRDPS forecast successfully attached into Springdale blight output.",
        "- Direct station Delia 6.1C generation model issue was reported as fixed.",
        "- model.html was restored after a corrupted JavaScript override block.",
        "",
        "## Known caution areas",
        "",
        "1. Do not overwrite hrdps_blight_forecast.py with UI installer code.",
        "",
        "Keep these separate:",
        "",
        "```text",
        "hrdps_blight_forecast.py",
        "attach_hrdps_to_blight_outputs.py",
        "install_restore_blight_ui.py",
        "static/model_overrides.js",
        "model.html",
        "```",
        "",
        "2. Do not use &amp; in browser URLs. Use a real ampersand character.",
        "",
        "Use:",
        "",
        "```text",
        "http://127.0.0.1:5000/model?site=springdale&model=blight",
        "```",
        "",
        "Not:",
        "",
        "```text",
        "http://127.0.0.1:5000/model?site=springdale&amp;model=blight",
        "```",
        "",
        "3. Field observation interpretation",
        "",
        "Springdale field observation confirms crop damage/larva, but should not automatically be interpreted as proof of local Delia emergence. Weather-based model timing and field evidence should remain separate layers.",
        "",
        "## Recommended next development tasks",
        "",
        "1. Blight calendar matrix",
        "   - Observed Hutton-style",
        "   - Observed Smith-style",
        "   - Observed favourable hours",
        "   - Observed wetness/rain proxy",
        "   - Forecast Hutton-style, HRDPS",
        "   - Forecast Smith-style, HRDPS",
        "   - Forecast favourable hours, HRDPS",
        "   - Forecast wetness/rain proxy, HRDPS",
        "",
        "2. Delia generation graph thresholds",
        "   - Add relevant DD43 threshold lines to the generation graph without flattening the early-season scale.",
        "",
        "3. Delia emergence curve",
        "   - Add estimated cumulative emergence percent.",
        "   - Add daily emergence intensity / bell curve.",
        "",
        "4. Management-grade late blight DSS fields",
        "   - crop stage",
        "   - cultivar susceptibility",
        "   - last spray date",
        "   - rainfall since spray",
        "   - protection interval",
        "   - local inoculum / confirmed outbreak context",
        "",
        "## Bundle contents",
        "",
        "```text",
        "code_bundle.md",
        "config_bundle.md",
        "frontend_bundle.md",
        "model_outputs_bundle.md",
        "files_manifest.csv",
        "directory_tree.txt",
        "handoff_summary.md",
        "```",
        ""
    ]

    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    for bundle_name, files in BUNDLES.items():
        write_bundle(bundle_name, files)
        print(f"Wrote {OUTPUT_DIR / bundle_name}")

    write_manifest()
    print(f"Wrote {OUTPUT_DIR / 'files_manifest.csv'}")

    write_directory_tree()
    print(f"Wrote {OUTPUT_DIR / 'directory_tree.txt'}")

    write_handoff_summary()
    print(f"Wrote {OUTPUT_DIR / 'handoff_summary.md'}")

    print("")
    print("Review bundle complete:")
    print(OUTPUT_DIR)


if __name__ == "__main__":
    main()