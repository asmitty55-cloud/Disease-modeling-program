from pathlib import Path
import re

STATIC_DIR = Path("static")
STATIC_DIR.mkdir(exist_ok=True)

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

  window.installModelOverrides = function () {
    if (typeof renderBlight === "function") {
      renderBlight = overrideRenderBlight;
    }

    if (typeof renderDelia === "function") {
      renderDelia = overrideRenderDelia;
    }

    injectStyle();

    if (typeof loadModel === "function") {
      setTimeout(function () {
        loadModel();
      }, 150);
    }
  };

  window.installModelOverrides();
})();
'''

STATIC_DIR.joinpath("model_overrides.js").write_text(override_js, encoding="utf-8")

for html_path in [Path("model.html"), Path("templates") / "model.html"]:
    if not html_path.exists():
        continue

    s = html_path.read_text(encoding="utf-8")

    # Remove old duplicate override script tags if present.
    s = re.sub(
        r'\s*/static/model_overrides\.js\?v=\d+script>\s*',
        "\n",
        s
    )
    s = re.sub(
        r'\s*/static/model_overrides\.jsscript>\s*',
        "\n",
        s
    )

    # Add the override file just before </body>.
    tag = '/static/model_overrides.js?v=1script>\n'

    if "</body>" not in s:
        raise SystemExit(f"Could not find </body> in {html_path}")

    s = s.replace("</body>", tag + "</body>", 1)

    html_path.write_text(s, encoding="utf-8")
    print(f"Updated {html_path}")

print("Installed static/model_overrides.js")