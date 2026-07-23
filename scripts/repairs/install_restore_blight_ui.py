from pathlib import Path
import re

PROJECT = Path(".")
STATIC_DIR = PROJECT / "static"
STATIC_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------------------------
# 1. Restore attach_hrdps_to_blight_outputs.py
# ---------------------------------------------------------------------

attach_code = r'''
import argparse
import json
import os
from datetime import datetime, UTC

MODEL_DIR = os.path.join("data", "models")
FORECAST_BLIGHT_DIR = os.path.join("data", "forecast_blight")

PRODUCTION_SITES_FILE = "production_sites.json"
STATIONS_FILE = "stations.json"


def utc_now_iso():
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_json(path, default=None):
    if not os.path.exists(path):
        return default

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    folder = os.path.dirname(path)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def normalize_list(payload):
    if isinstance(payload, list):
        return payload

    if isinstance(payload, dict):
        output = []

        for item_id, value in payload.items():
            if isinstance(value, dict):
                item = dict(value)
                item.setdefault("id", item_id)
                output.append(item)

        return output

    return []


def load_targets():
    targets = []

    for site in normalize_list(load_json(PRODUCTION_SITES_FILE, default=[])):
        if site.get("enabled") is True and "blight" in site.get("models_supported", []):
            targets.append({
                "id": site.get("id"),
                "type": "production_site",
                "name": site.get("name", site.get("id"))
            })

    for station in normalize_list(load_json(STATIONS_FILE, default=[])):
        if station.get("update_enabled") is True and "blight" in station.get("models_supported", []):
            targets.append({
                "id": station.get("id"),
                "type": "weather_station",
                "name": station.get("name", station.get("id"))
            })

    seen = set()
    unique = []

    for target in targets:
        target_id = target.get("id")

        if not target_id or target_id in seen:
            continue

        seen.add(target_id)
        unique.append(target)

    return unique


def model_blight_path(target_id):
    return os.path.join(MODEL_DIR, target_id, "blight.json")


def forecast_path(target_id):
    return os.path.join(
        FORECAST_BLIGHT_DIR,
        target_id,
        "hrdps_blight_forecast.json"
    )


def classify_forecast_threat(hrdps):
    highest = 0
    high_dates = []
    watch_dates = []

    for row in hrdps.get("timeline", []) or []:
        score = int(row.get("risk_score") or 0)
        highest = max(highest, score)

        if score >= 3:
            high_dates.append(row.get("date"))
        elif score == 2:
            watch_dates.append(row.get("date"))

    if highest >= 3:
        level = "high_favourable_period_possible"
    elif highest == 2:
        level = "watch_conditions_possible"
    elif highest == 1:
        level = "low_some_favourable_hours"
    else:
        level = "low_not_favourable"

    return {
        "highest_risk_score": highest,
        "forecast_threat_level": level,
        "high_risk_dates": [date for date in high_dates if date],
        "watch_dates": [date for date in watch_dates if date]
    }


def build_forecast_section(hrdps):
    threat = classify_forecast_threat(hrdps)

    timeline = hrdps.get("timeline", []) or []
    records = hrdps.get("records", []) or []

    start = records[0].get("datetime") if records else None
    end = records[-1].get("datetime") if records else None

    if threat["forecast_threat_level"] == "high_favourable_period_possible":
        outlook_text = (
            "HRDPS forecast indicates high late-blight-favourable weather is possible "
            "in the forecast window. Review RH/wetness duration, temperature, crop status, "
            "and scouting context."
        )
    elif threat["forecast_threat_level"] == "watch_conditions_possible":
        outlook_text = (
            "HRDPS forecast indicates watch-level late-blight-favourable weather is possible "
            "in the forecast window."
        )
    else:
        outlook_text = (
            "HRDPS forecast does not currently indicate a strong late-blight-favourable "
            "period in the forecast window."
        )

    return {
        "status": hrdps.get("status", "available"),
        "source": hrdps.get("source", "eccc_hrdps_geomet_wms"),
        "forecast_type": hrdps.get(
            "forecast_type",
            "hrdps_moisture_temperature_blight_projection"
        ),
        "generated_at": hrdps.get("generated_at"),
        "reference_time": hrdps.get("reference_time"),
        "record_count": hrdps.get("forecast_hour_records", len(records)),
        "start": start,
        "end": end,
        "outlook": outlook_text,
        "outlook_code": hrdps.get("outlook"),
        "highest_risk_score": threat["highest_risk_score"],
        "forecast_threat_level": threat["forecast_threat_level"],
        "high_risk_dates": threat["high_risk_dates"],
        "watch_dates": threat["watch_dates"],
        "timeline": timeline,
        "hourly_records": records,
        "data_quality": hrdps.get("data_quality", {}),
        "limitations": hrdps.get("limitations", [])
    }


def attach_hrdps_to_blight(target_id, build_missing=False, hours=48, workers=8):
    blight_path = model_blight_path(target_id)
    hrdps_path = forecast_path(target_id)

    if build_missing and not os.path.exists(hrdps_path):
        print(f"HRDPS forecast missing for {target_id}; building now...", flush=True)
        from hrdps_blight_forecast import run_for_target
        run_for_target(target_id, max_hours=hours, workers=workers)

    blight = load_json(blight_path, default=None)

    if not blight:
        return {
            "target_id": target_id,
            "status": "skipped",
            "reason": f"Missing blight model output: {blight_path}"
        }

    hrdps = load_json(hrdps_path, default=None)

    if not hrdps:
        return {
            "target_id": target_id,
            "status": "skipped",
            "reason": f"Missing HRDPS forecast: {hrdps_path}"
        }

    old_forecast = blight.get("forecast")

    if old_forecast and old_forecast.get("source") != "eccc_hrdps_geomet_wms":
        blight["previous_non_hrdps_forecast"] = old_forecast

    forecast_section = build_forecast_section(hrdps)
    blight["forecast"] = forecast_section

    blight["forecast_source_preference"] = {
        "preferred_blight_forecast_source": "eccc_hrdps_geomet_wms",
        "reason": (
            "Late blight forecast requires moisture-relevant forecast inputs such as "
            "RH/dew point/precipitation/wetness proxy plus temperature."
        ),
        "attached_at": utc_now_iso()
    }

    data_quality = blight.get("data_quality", {})

    if not isinstance(data_quality, dict):
        data_quality = {}

    data_quality["hrdps_blight_forecast"] = {
        "status": forecast_section.get("status"),
        "source": forecast_section.get("source"),
        "forecast_type": forecast_section.get("forecast_type"),
        "record_count": forecast_section.get("record_count"),
        "generated_at": forecast_section.get("generated_at"),
        "reference_time": forecast_section.get("reference_time"),
        "forecast_threat_level": forecast_section.get("forecast_threat_level"),
        "highest_risk_score": forecast_section.get("highest_risk_score"),
        "data_quality": forecast_section.get("data_quality", {})
    }

    notes = data_quality.get("notes", [])

    if not isinstance(notes, list):
        notes = []

    notes.append(
        "HRDPS blight forecast attached. Forecast threat is weather-favourability guidance, not disease confirmation."
    )
    notes.append(
        "HRDPS RH/dew point/precipitation/temperature/wind fields are used for late blight forecast context."
    )

    data_quality["notes"] = notes
    blight["data_quality"] = data_quality

    save_json(blight_path, blight)

    return {
        "target_id": target_id,
        "status": "ok",
        "blight_path": blight_path,
        "hrdps_path": hrdps_path,
        "forecast_threat_level": forecast_section.get("forecast_threat_level"),
        "record_count": forecast_section.get("record_count")
    }


def parse_args():
    parser = argparse.ArgumentParser(
        description="Attach HRDPS blight forecast output into data/models/<target>/blight.json."
    )

    parser.add_argument("--target", default=None)
    parser.add_argument("--site", default=None)
    parser.add_argument("--station", default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--build-missing", action="store_true")
    parser.add_argument("--hours", type=int, default=48)
    parser.add_argument("--workers", type=int, default=8)

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    if args.all:
        results = []

        for target in load_targets():
            results.append(
                attach_hrdps_to_blight(
                    target["id"],
                    build_missing=args.build_missing,
                    hours=args.hours,
                    workers=args.workers
                )
            )

        print(json.dumps({
            "status": "ok",
            "mode": "all",
            "results": results
        }, indent=2))

    else:
        target_id = args.target or args.site or args.station or "springdale"

        result = attach_hrdps_to_blight(
            target_id,
            build_missing=args.build_missing,
            hours=args.hours,
            workers=args.workers
        )

        print(json.dumps(result, indent=2))
'''

Path("attach_hrdps_to_blight_outputs.py").write_text(attach_code, encoding="utf-8")
print("Restored attach_hrdps_to_blight_outputs.py")


# ---------------------------------------------------------------------
# 2. Install UI override JS
# ---------------------------------------------------------------------

override_js = r'''
(function () {
  function injectStyle() {
    if (document.getElementById("model-override-style")) return;

    var style = document.createElement("style");
    style.id = "model-override-style";
    style.textContent = `
      .calendar-wrap {
        overflow-x: auto;
        margin-top: 12px;
      }

      .blight-calendar {
        border-collapse: collapse;
        min-width: 900px;
        width: 100%;
        font-size: 13px;
      }

      .blight-calendar th,
      .blight-calendar td {
        border: 1px solid #d9e2ec;
        padding: 6px;
        text-align: center;
        vertical-align: middle;
      }

      .blight-calendar th {
        background: #f0f4f8;
      }

      .calendar-row-label {
        text-align: left !important;
        font-weight: bold;
        min-width: 225px;
        background: #f8fafc;
      }

      .calendar-low {
        background: #e2f4e2;
        color: #205522;
      }

      .calendar-lowplus {
        background: #dbeafe;
        color: #1e40af;
      }

      .calendar-watch {
        background: #fff3bf;
        color: #7c5700;
      }

      .calendar-high {
        background: #ffe2e2;
        color: #9b1c1c;
        font-weight: bold;
      }

      .calendar-missing {
        background: #edf2f7;
        color: #617080;
      }

      .calendar-source-observed {
        border-left: 5px solid #425466;
      }

      .calendar-source-forecast {
        border-left: 5px solid #805ad5;
      }

      .calendar-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin: 10px 0 6px 0;
        font-size: 13px;
      }

      .calendar-legend span {
        display: inline-block;
        padding: 4px 8px;
        border-radius: 12px;
        font-weight: bold;
      }

      .calendar-note {
        color: #617080;
        font-size: 13px;
        margin-top: 8px;
      }
    `;

    document.head.appendChild(style);
  }

  function selectVisibleThresholds(thresholds, currentMax) {
    var sorted = (thresholds || []).slice().sort(function (a, b) {
      return Number(a.dd) - Number(b.dd);
    });

    var visible = [];

    for (var i = 0; i < sorted.length; i++) {
      var dd = Number(sorted[i].dd);
      if (!Number.isFinite(dd)) continue;

      if (dd <= currentMax * 1.15) {
        visible.push(sorted[i]);
      }
    }

    var next = null;

    for (var j = 0; j < sorted.length; j++) {
      if (Number(sorted[j].dd) > currentMax * 1.15) {
        next = sorted[j];
        break;
      }
    }

    if (next && !visible.some(function (item) {
      return Number(item.dd) === Number(next.dd);
    })) {
      visible.push(next);
    }

    return visible;
  }

  function maxYForSeriesAndThresholds(series, thresholds) {
    var maxValue = 1;

    for (var i = 0; i < series.length; i++) {
      var y = Number(series[i].y);
      if (Number.isFinite(y)) maxValue = Math.max(maxValue, y);
    }

    for (var j = 0; j < (thresholds || []).length; j++) {
      var dd = Number(thresholds[j].dd);
      if (Number.isFinite(dd)) maxValue = Math.max(maxValue, dd);
    }

    return Math.ceil(maxValue * 1.1);
  }

  function dateLabel(dateText) {
    if (!dateText) return "—";
    return String(dateText).slice(5);
  }

  function byDateMap(timeline) {
    var map = {};

    for (var i = 0; i < (timeline || []).length; i++) {
      var row = timeline[i];
      if (row.date) map[row.date] = row;
    }

    return map;
  }

  function uniqueDates(observedTimeline, forecastTimeline) {
    var dates = [];

    function addDate(row) {
      if (row && row.date && dates.indexOf(row.date) === -1) {
        dates.push(row.date);
      }
    }

    (observedTimeline || []).forEach(addDate);
    (forecastTimeline || []).forEach(addDate);

    return dates.sort();
  }

  function scoreLabel(score) {
    if (score === null || score === undefined) return "No data";
    if (score >= 3) return "High";
    if (score === 2) return "Watch";
    if (score === 1) return "Low+";
    return "Low";
  }

  function calendarCellClass(score) {
    if (score === null || score === undefined) return "calendar-missing";
    if (score >= 3) return "calendar-high";
    if (score === 2) return "calendar-watch";
    if (score === 1) return "calendar-lowplus";
    return "calendar-low";
  }

  function basicBlightScore(row) {
    if (!row) return 0;

    var numericScore = Number(row.risk_score ?? row.risk_index ?? row.daily_favourability ?? 0);
    var rh90 = Number(row.rh90_hours ?? 0);
    var wet = Number(row.wet_hours_proxy ?? 0);
    var favourable = Number(row.favourable_hours ?? 0);
    var level = String(row.risk_level || row.risk || "").toLowerCase();

    var smithLike = String(
      row.full_smith_period ??
      row.two_day_smith_like_period ??
      row.smith_period_day ??
      ""
    ).toLowerCase() === "true";

    if (
      smithLike ||
      level.indexOf("high") >= 0 ||
      numericScore >= 8 ||
      favourable >= 11 ||
      rh90 >= 11 ||
      wet >= 10
    ) {
      return 3;
    }

    if (
      level.indexOf("watch") >= 0 ||
      level.indexOf("moderate") >= 0 ||
      numericScore >= 4 ||
      favourable >= 6 ||
      rh90 >= 6 ||
      wet >= 6
    ) {
      return 2;
    }

    if (numericScore > 0 || favourable > 0 || rh90 > 0 || wet > 0) {
      return 1;
    }

    return 0;
  }

  function huttonStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var tmin = Number(row.tmin_c ?? row.temperature_min_c);
    var rh90 = Number(row.rh90_hours);

    if (!Number.isFinite(tmin) || !Number.isFinite(rh90)) {
      return { score: null, label: "Insufficient" };
    }

    if (tmin >= 10 && rh90 >= 6) return { score: 3, label: "Meets" };
    if (tmin >= 9 && rh90 >= 5) return { score: 2, label: "Near miss" };

    return { score: 0, label: "Low" };
  }

  function smithStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var tmin = Number(row.tmin_c ?? row.temperature_min_c);
    var rh90 = Number(row.rh90_hours);

    if (!Number.isFinite(tmin) || !Number.isFinite(rh90)) {
      return { score: null, label: "Insufficient" };
    }

    if (tmin >= 10 && rh90 >= 11) return { score: 3, label: "Meets" };
    if (tmin >= 9 && rh90 >= 8) return { score: 2, label: "Near miss" };

    return { score: 0, label: "Low" };
  }

  function favourableStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var score = basicBlightScore(row);

    if (score >= 3) return { score: 3, label: "High" };
    if (score === 2) return { score: 2, label: "Watch" };
    if (score === 1) return { score: 1, label: "Low+" };

    return { score: 0, label: "Low" };
  }

  function wetnessStatus(row) {
    if (!row) return { score: null, label: "No data" };

    var wet = Number(row.wet_hours_proxy ?? 0);
    var precip = Number(row.precip_total_mm ?? 0);

    if (!Number.isFinite(wet) && !Number.isFinite(precip)) {
      return { score: null, label: "Insufficient" };
    }

    if (wet >= 10 || precip >= 5) return { score: 3, label: "Wet" };
    if (wet >= 6 || precip >= 1) return { score: 2, label: "Moist" };
    if (wet > 0 || precip > 0) return { score: 1, label: "Trace" };

    return { score: 0, label: "Dry" };
  }

  function calendarCellTitle(systemName, row, status) {
    if (!row) return systemName + ": no data";

    return [
      systemName,
      "status=" + status.label,
      "risk_score=" + (row.risk_score ?? "—"),
      "RH90h=" + (row.rh90_hours ?? "—"),
      "fav_h=" + (row.favourable_hours ?? "—"),
      "wet_h=" + (row.wet_hours_proxy ?? "—"),
      "precip=" + (row.precip_total_mm ?? "—") + " mm",
      "tmin=" + (row.tmin_c ?? row.temperature_min_c ?? "—")
    ].join(" | ");
  }

  function renderBlightCalendar(data) {
    var observedTimeline = typeof filteredTimeline === "function"
      ? filteredTimeline(data.timeline || [])
      : (data.timeline || []);

    var forecastTimeline =
      data.forecast && Array.isArray(data.forecast.timeline)
        ? data.forecast.timeline
        : [];

    var dates = uniqueDates(observedTimeline, forecastTimeline);
    var observedByDate = byDateMap(observedTimeline);
    var forecastByDate = byDateMap(forecastTimeline);

    var systems = [
      { label: "Observed Hutton-style", source: "observed", map: observedByDate, getStatus: huttonStatus },
      { label: "Observed Smith-style", source: "observed", map: observedByDate, getStatus: smithStatus },
      { label: "Observed favourable hours", source: "observed", map: observedByDate, getStatus: favourableStatus },
      { label: "Observed wetness/rain proxy", source: "observed", map: observedByDate, getStatus: wetnessStatus },
      { label: "Forecast Hutton-style, HRDPS", source: "forecast", map: forecastByDate, getStatus: huttonStatus },
      { label: "Forecast Smith-style, HRDPS", source: "forecast", map: forecastByDate, getStatus: smithStatus },
      { label: "Forecast favourable hours, HRDPS", source: "forecast", map: forecastByDate, getStatus: favourableStatus },
      { label: "Forecast wetness/rain proxy, HRDPS", source: "forecast", map: forecastByDate, getStatus: wetnessStatus }
    ];

    var legend = ''
      + '<div class="calendar-legend">'
      + '<span class="calendar-low">Low</span>'
      + '<span class="calendar-lowplus">Low+</span>'
      + '<span class="calendar-watch">Watch / near miss</span>'
      + '<span class="calendar-high">High / meets</span>'
      + '<span class="calendar-missing">Insufficient data</span>'
      + '</div>';

    var header = '<tr><th>System</th>' +
      dates.map(function (date) {
        return '<th>' + dateLabel(date) + '</th>';
      }).join("") +
      '</tr>';

    var body = systems.map(function (system) {
      var cells = dates.map(function (date) {
        var row = system.map[date];
        var status = system.getStatus(row);
        var cls = calendarCellClass(status.score);
        var title = calendarCellTitle(system.label, row, status);

        return '<td class="' + cls + '" title="' + title + '">' + status.label + '</td>';
      }).join("");

      var sourceClass = system.source === "forecast"
        ? "calendar-source-forecast"
        : "calendar-source-observed";

      return '<tr><td class="calendar-row-label ' + sourceClass + '">' +
        system.label +
        '</td>' +
        cells +
        '</tr>';
    }).join("");

    return legend +
      '<div class="calendar-wrap"><table class="blight-calendar"><thead>' +
      header +
      '</thead><tbody>' +
      body +
      '</tbody></table></div>' +
      '<p class="calendar-note">Hover over any calendar cell for RH90 hours, favourable hours, wetness/rain proxy, precipitation, and minimum temperature.</p>';
  }

  function overrideRenderBlight(data) {
    injectStyle();

    document.getElementById("springChartSection").style.display = "none";
    document.getElementById("generationChartSection").style.display = "none";
    document.getElementById("blightThreatSection").style.display = "block";

    var observedTimeline = typeof filteredTimeline === "function"
      ? filteredTimeline(data.timeline || [])
      : (data.timeline || []);

    var forecastTimeline =
      data.forecast && Array.isArray(data.forecast.timeline)
        ? data.forecast.timeline
        : [];

    var latestObserved = observedTimeline[observedTimeline.length - 1] || {};
    var observedScore = basicBlightScore(latestObserved);
    var forecastScores = forecastTimeline.map(basicBlightScore);
    var maxForecastScore = Math.max.apply(null, [0].concat(forecastScores));

    var boxClass = maxForecastScore >= 3
      ? "bad"
      : maxForecastScore === 2
        ? "warning"
        : "ok";

    document.getElementById("blightThreatSection").innerHTML =
      '<h4>Late blight threat calendar — observed and HRDPS forecast</h4>' +
      '<div id="blightThreatSummary">' +
        '<div class="' + boxClass + '">' +
          '<strong>Observed latest:</strong> ' + scoreLabel(observedScore) + '<br>' +
          '<strong>HRDPS forecast:</strong> ' + scoreLabel(maxForecastScore) +
          ' (' + fmt(data.forecast && data.forecast.record_count) + ' hourly records)<br>' +
          '<strong>Forecast dates high:</strong> ' +
          (((data.forecast && data.forecast.high_risk_dates) || []).join(", ") || "—") + '<br>' +
          '<strong>Interpretation:</strong> blight is shown as daily weather favourability, not a continuously increasing cumulative index.' +
        '</div>' +
      '</div>' +
      renderBlightCalendar(data);

    document.getElementById("chartNote").textContent =
      "Blight is shown as a calendar-style matrix of observed and HRDPS forecast weather-favourability systems.";
  }

  function overrideRenderDelia(data) {
    if (!window.Chart) {
      document.getElementById("chartNote").textContent =
        "Chart.js did not load. Check CDN access or host Chart.js locally.";
      return;
    }

    var view = document.getElementById("deliaViewSelect").value;
    var timeline = filteredTimeline(data.timeline || []);
    var observations = observationDates(data);

    document.getElementById("springChartSection").style.display =
      view === "both" || view === "spring" ? "block" : "none";

    document.getElementById("generationChartSection").style.display =
      view === "both" || view === "generation" ? "block" : "none";

    document.getElementById("blightThreatSection").style.display = "none";

    var springSeries = timeline.map(function (row, index) {
      return {
        x: index,
        y: Number(row.cumulative_dd_base4c ?? row.cumulative_dd ?? 0)
      };
    });

    var generationSeries = timeline.map(function (row, index) {
      return {
        x: index,
        y: Number(row.cumulative_dd_base43f ?? 0)
      };
    });

    var springCurrentMax = Math.max.apply(null, [0].concat(springSeries.map(function (point) {
      return Number(point.y) || 0;
    })));

    var generationCurrentMax = Math.max.apply(null, [0].concat(generationSeries.map(function (point) {
      return Number(point.y) || 0;
    })));

    var springThresholds = selectVisibleThresholds(
      (data.threshold_reference_lines || []).map(function (threshold) {
        var copy = Object.assign({}, threshold);
        copy.color = COLORS.spring;
        return copy;
      }),
      springCurrentMax
    );

    var generationThresholds = selectVisibleThresholds(
      (data.generation_threshold_reference_lines || []).map(function (threshold) {
        var copy = Object.assign({}, threshold);
        copy.color = COLORS.generation;
        return copy;
      }),
      generationCurrentMax
    );

    if (view === "both" || view === "spring") {
      var springOptions = baseOptions(
        "Cumulative DD base 4°C",
        timeline,
        springThresholds,
        observations
      );

      springOptions.scales.y.suggestedMax = maxYForSeriesAndThresholds(
        springSeries,
        springThresholds
      );

      springChart = new Chart(document.getElementById("springChart"), {
        type: "line",
        data: {
          datasets: [
            {
              label: "Spring emergence DD base 4°C",
              data: springSeries,
              borderColor: COLORS.spring,
              backgroundColor: COLORS.spring,
              pointBackgroundColor: pointColors(timeline, COLORS.spring),
              pointRadius: timeline.map(function (row) {
                return row.has_backfilled_temperature ? 5 : 3;
              }),
              borderWidth: 3,
              tension: 0.15
            }
          ]
        },
        options: springOptions
      });
    }

    if (view === "both" || view === "generation") {
      var generationOptions = baseOptions(
        "Cumulative DD base 43°F / 6.1°C",
        timeline,
        generationThresholds,
        observations
      );

      generationOptions.scales.y.suggestedMax = maxYForSeriesAndThresholds(
        generationSeries,
        generationThresholds
      );

      generationChart = new Chart(document.getElementById("generationChart"), {
        type: "line",
        data: {
          datasets: [
            {
              label: "Generation timing DD base 43°F / 6.1°C",
              data: generationSeries,
              borderColor: COLORS.generation,
              backgroundColor: COLORS.generation,
              pointBackgroundColor: pointColors(timeline, COLORS.generation),
              pointRadius: timeline.map(function (row) {
                return row.has_backfilled_temperature ? 5 : 3;
              }),
              borderWidth: 3,
              tension: 0.15
            }
          ]
        },
        options: generationOptions
      });
    }

    var allGenerationThresholds = (data.generation_threshold_reference_lines || [])
      .map(function (threshold) {
        return (threshold.short_label || threshold.label) + ": " + threshold.dd + " DD43";
      })
      .join("; ");

    document.getElementById("chartNote").textContent =
      "Use mouse wheel or pinch to zoom. Drag to pan. Generation chart shows the next relevant DD43 threshold so the early-season graph remains readable. Generation thresholds: " +
      (allGenerationThresholds || "not available") +
      ".";
  }

  function install() {
    if (typeof renderBlight === "function") {
      renderBlight = overrideRenderBlight;
    }

    if (typeof renderDelia === "function") {
      renderDelia = overrideRenderDelia;
    }

    injectStyle();

    if (typeof currentData !== "undefined" && currentData) {
      renderModel(currentData);
    } else if (typeof loadModel === "function") {
      setTimeout(function () {
        loadModel();
      }, 150);
    }
  }

  install();
})();
'''

Path("static/model_overrides.js").write_text(override_js, encoding="utf-8")
print("Installed static/model_overrides.js")


# ---------------------------------------------------------------------
# 3. Add override script tag to model.html, and templates/model.html if present
# ---------------------------------------------------------------------

lt = chr(60)
gt = chr(62)
tag = f'{lt}script src="/static/model_overrides.js?v=3"{gt}{lt}/script{gt}\n'

targets = [Path("model.html")]

template_model = Path("templates") / "model.html"
if template_model.exists():
    targets.append(template_model)

for html_path in targets:
    s = html_path.read_text(encoding="utf-8")

    # Remove old override script tags.
    s = re.sub(
        r'\s*<script[^>]*model_overrides\.js[^>]*></script>\s*',
        "\n",
        s
    )

    if "</body>" not in s:
        raise SystemExit(f"Could not find </body> in {html_path}")

    s = s.replace("</body>", tag + "</body>", 1)

    html_path.write_text(s, encoding="utf-8")
    print(f"Updated {html_path}")

print("Done.")