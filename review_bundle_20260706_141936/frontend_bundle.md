# frontend_bundle.md

Generated: 2026-07-06T14:19:37

This bundle was created for code review / continuation in chat.

Project root:

```text
C:\Users\AndrewNsmith\Documents\Disease modeling program
```



==========================================================================================
## FILE: index.html
==========================================================================================

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Disease Modeling Program</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body {
      font-family: Arial, Helvetica, sans-serif;
      margin: 0;
      background: #f5f7f9;
      color: #1f2933;
    }
    header {
      background: #204e2a;
      color: white;
      padding: 24px;
    }
    main {
      max-width: 980px;
      margin: 0 auto;
      padding: 24px;
    }
    .card {
      background: white;
      border-radius: 10px;
      padding: 22px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.08);
      margin-bottom: 18px;
    }
    label {
      display: block;
      font-weight: bold;
      margin-top: 14px;
      margin-bottom: 6px;
    }
    select, button {
      font-size: 16px;
      padding: 10px;
      border-radius: 6px;
      border: 1px solid #ccd5df;
      width: 100%;
      box-sizing: border-box;
    }
    button {
      margin-top: 20px;
      background: #2f7d32;
      color: white;
      border: none;
      cursor: pointer;
      font-weight: bold;
    }
    button:hover {
      background: #256728;
    }
    .note {
      background: #eef7ee;
      border-left: 4px solid #2f7d32;
      padding: 12px;
      margin-top: 16px;
      border-radius: 6px;
    }
    .muted {
      color: #617080;
      font-size: 14px;
    }
    nav a {
      color: white;
      margin-right: 16px;
      text-decoration: none;
      font-weight: bold;
    }
    nav a:hover {
      text-decoration: underline;
    }
  </style>
</head>
<body>
<header>
  <h1>Disease Modeling Program</h1>
  <nav>
    /Model selection</a>
    /statusStatus</a>
  </nav>
</header>

<main>
  <div class="card">
    <h2>Select Station/Site → Model</h2>
    <p class="muted">
      Crop selection has been removed. Choose a production site or weather station, then choose the model.
    </p>

    <label for="siteSelect">Station/Site</label>
    <select id="siteSelect"></select>

    <label for="modelSelect">Model</label>
    <select id="modelSelect">
      <option value="delia">Cabbage root maggot / Delia radicum</option>
      <option value="blight">Potato late blight</option>
    </select>

    <button id="openModel">Open model</button>

    <div id="siteNote" class="note" style="display:none;"></div>
  </div>

  <div class="card">
    <h3>Design notes</h3>
    <ul>
      <li>Springdale is included as a production site.</li>
      <li>Badger (AUT) is used as the weather proxy for Springdale.</li>
      <li>Delia temperature gapfill is Delia-only and flagged at each filled hourly record.</li>
      <li>Late blight does not use network gapfill to fabricate RH, dew point, or precipitation.</li>
    </ul>
  </div>
</main>

<script>
let sites = [];

async function loadSites() {
  const response = await fetch('/api/sites');
  const data = await response.json();
  sites = data.sites || [];

  const siteSelect = document.getElementById('siteSelect');
  siteSelect.innerHTML = '';

  for (const site of sites) {
    const option = document.createElement('option');
    option.value = site.id;
    option.textContent = site.label || site.name || site.id;
    siteSelect.appendChild(option);
  }

  const springdaleOption = [...siteSelect.options].find(o => o.value === 'springdale');
  if (springdaleOption) {
    siteSelect.value = 'springdale';
  }

  updateSiteNote();
}

function updateSiteNote() {
  const selected = document.getElementById('siteSelect').value;
  const site = sites.find(s => s.id === selected);
  const note = document.getElementById('siteNote');

  if (!site) {
    note.style.display = 'none';
    return;
  }

  let html = '';
  if (site.type === 'production_site') {
    html += `<strong>Production site:</strong> ${site.name}<br>`;
    html += `<strong>Weather proxy:</strong> ${site.weather_station_id || 'not configured'}<br>`;
  } else {
    html += `<strong>Weather station:</strong> ${site.name}<br>`;
  }

  if (site.notes) {
    html += `<span>${site.notes}</span>`;
  }

  note.innerHTML = html;
  note.style.display = 'block';

  const modelSelect = document.getElementById('modelSelect');
  for (const option of modelSelect.options) {
    option.disabled = !(site.models_supported || []).includes(option.value);
  }

  if (modelSelect.selectedOptions[0] && modelSelect.selectedOptions[0].disabled) {
    const firstAllowed = [...modelSelect.options].find(o => !o.disabled);
    if (firstAllowed) {
      modelSelect.value = firstAllowed.value;
    }
  }
}

document.getElementById('siteSelect').addEventListener('change', updateSiteNote);

document.getElementById('openModel').addEventListener('click', () => {
  const site = document.getElementById('siteSelect').value;
  const model = document.getElementById('modelSelect').value;
  window.location.href = `/model?site=${encodeURIComponent(site)}&model=${encodeURIComponent(model)}`;
});

loadSites().catch(err => {
  document.getElementById('siteSelect').innerHTML = '<option>Error loading sites</option>';
  console.error(err);
});
</script>
</body>
</html>
```


==========================================================================================
## FILE: model.html
==========================================================================================

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Disease Model Output</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">


  


<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/hammerjs@2.0.8/hammer.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-zoom@2.2.0/dist/chartjs-plugin-zoom.min.js"></script>

<script>
window.onerror = function(message, source, line, column, error) {
  const box = document.getElementById('errorCard') || document.body;
  const errorHtml = '<div class="card warning"><h3>Page JavaScript error</h3><p>' +
    String(message) + '</p><p>Line: ' + String(line) + ', Column: ' + String(column) +
    '</p></div>';

  if (box === document.body) {
    document.body.insertAdjacentHTML('afterbegin', errorHtml);
  } else {
    box.style.display = 'block';
    box.innerHTML = errorHtml;
  }
};
</script>
<style>
    body {
      font-family: Arial, Helvetica, sans-serif;
      margin: 0;
      background: #f5f7f9;
      color: #1f2933;
    }

    header {
      background: #204e2a;
      color: #fff;
      padding: 20px 24px;
    }

    nav a {
      color: #fff;
      margin-right: 16px;
      text-decoration: none;
      font-weight: bold;
    }

    main {
      max-width: 1280px;
      margin: 0 auto;
      padding: 24px;
    }

    .card {
      background: #fff;
      border-radius: 10px;
      padding: 20px;
      box-shadow: 0 2px 12px rgba(0,0,0,.08);
      margin-bottom: 18px;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit,minmax(210px,1fr));
      gap: 14px;
    }

    .metric {
      background: #f0f4f8;
      border-radius: 8px;
      padding: 14px;
    }

    .metric .label {
      color: #617080;
      font-size: 13px;
    }

    .metric .value {
      font-size: 22px;
      font-weight: bold;
      margin-top: 4px;
    }

    .risk-confirmed {
      background: #fff0e6;
      border-left: 5px solid #d35400;
      padding: 14px;
      border-radius: 8px;
    }

    .warning {
      background: #fff8e1;
      border-left: 5px solid #f2a900;
      padding: 14px;
      border-radius: 8px;
    }

    .info {
      background: #eef7ff;
      border-left: 5px solid #2b6cb0;
      padding: 14px;
      border-radius: 8px;
    }

    .ok {
      background: #eef7ee;
      border-left: 5px solid #2f7d32;
      padding: 14px;
      border-radius: 8px;
    }

    .bad {
      background: #ffecec;
      border-left: 5px solid #c53030;
      padding: 14px;
      border-radius: 8px;
    }

    table {
      border-collapse: collapse;
      width: 100%;
      font-size: 14px;
    }

    th, td {
      border-bottom: 1px solid #d9e2ec;
      padding: 8px;
      text-align: left;
      vertical-align: top;
    }

    th {
      background: #f0f4f8;
    }

    select, button, input {
      font-size: 15px;
      padding: 9px;
      border-radius: 6px;
      border: 1px solid #ccd5df;
      background: white;
    }

    button {
      background: #2f7d32;
      color: #fff;
      border: none;
      font-weight: bold;
      cursor: pointer;
    }

    button.secondary {
      background: #425466;
    }

    .controls {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 14px;
      align-items: end;
    }

    .controls label {
      display: block;
      font-weight: bold;
      font-size: 13px;
      margin-bottom: 4px;
    }

    .muted {
      color: #617080;
      font-size: 14px;
    }

    .chart-wrap {
      height: 350px;
      position: relative;
      margin-top: 12px;
    }

    .chart-wrap.small {
      height: 285px;
    }

    .legend {
      display: flex;
      flex-wrap: wrap;
      gap: 18px;
      align-items: center;
      margin-top: 10px;
      font-size: 14px;
    }

    .legend-item {
      display: flex;
      gap: 6px;
      align-items: center;
    }

    .swatch {
      width: 18px;
      height: 10px;
      display: inline-block;
      border-radius: 10px;
    }

    .swatch-spring {
      background: #2f7d32;
    }

    .swatch-generation {
      background: #2b6cb0;
    }

    .swatch-backfilled {
      background: #d35400;
    }

    .swatch-observation {
      background: #c53030;
    }

    .swatch-observed {
      background: #425466;
    }

    .swatch-forecast {
      background: #805ad5;
    }

    .swatch-low {
      background: #2f7d32;
    }

    .swatch-watch {
      background: #f2a900;
    }

    .swatch-high {
      background: #c53030;
    }

    .pill {
      display: inline-block;
      border-radius: 20px;
      padding: 4px 9px;
      font-size: 12px;
      font-weight: bold;
      margin: 2px;
    }

    .pill-green {
      background: #e2f4e2;
      color: #256728;
    }

    .pill-blue {
      background: #e3f0ff;
      color: #2b6cb0;
    }

    .pill-orange {
      background: #ffe8d6;
      color: #b34700;
    }

    .pill-red {
      background: #ffe2e2;
      color: #a12727;
    }

    .pill-yellow {
      background: #fff3bf;
      color: #8a6100;
    }

    .pill-grey {
      background: #edf2f7;
      color: #4a5568;
    }

    .pill-purple {
      background: #eee5ff;
      color: #6b46c1;
    }

    pre {
      white-space: pre-wrap;
      background: #0f172a;
      color: #e2e8f0;
      padding: 14px;
      border-radius: 8px;
      overflow-x: auto;
      max-height: 520px;
    }
  </style>
</head>

<body>
<header>
  <h1>Model Output</h1>
  <nav>
    /Model selection</a>
    /statusStatus</a>
  </nav>
</header>

<main>
  <div class="card">
    <div class="controls">
      <div>
        <label for="siteSelect">Station/Site</label>
        <select id="siteSelect"></select>
      </div>

      <div>
        <label for="modelSelect">Model</label>
        <select id="modelSelect">
          <option value="delia">Cabbage root maggot / Delia radicum</option>
          <option value="blight">Potato late blight</option>
        </select>
      </div>

      <div id="deliaViewControl">
        <label for="deliaViewSelect">Delia graph view</label>
        <select id="deliaViewSelect">
          <option value="both">Compare both tracks</option>
          <option value="spring">Spring emergence — base 4°C</option>
          <option value="generation">Generation timing — base 43°F / 6.1°C</option>
        </select>
      </div>

      <div>
        <label for="dateRangeSelect">Date range</label>
        <select id="dateRangeSelect">
          <option value="all">All available</option>
          <option value="45">Last 45 days</option>
          <option value="30">Last 30 days</option>
          <option value="14">Last 14 days</option>
          <option value="7">Last 7 days</option>
        </select>
      </div>

      <div>
        <button id="reloadButton">Load</button>
      </div>

      <div>
        <button id="resetZoomButton" class="secondary">Reset zoom</button>
      </div>

      <div>
        <button id="exportPngButton" class="secondary">Export PNG</button>
      </div>
    </div>

    <div id="subtitle" class="muted"></div>
  </div>

  <div id="errorCard" class="card warning" style="display:none"></div>
  <div id="overrideCard" class="card risk-confirmed" style="display:none"></div>

  <div class="card">
    <h2 id="modelTitle">Model</h2>

    <div class="grid">
      <div class="metric">
        <div class="label">Status</div>
        <div id="statusMetric" class="value">—</div>
      </div>

      <div class="metric">
        <div class="label">Risk / threat level</div>
        <div id="riskMetric" class="value">—</div>
      </div>

      <div class="metric">
        <div class="label">Spring DD base 4°C</div>
        <div id="springDdMetric" class="value">—</div>
      </div>

      <div class="metric">
        <div class="label">Generation DD base 43°F / 6.1°C</div>
        <div id="generationDdMetric" class="value">—</div>
      </div>

      <div class="metric">
        <div class="label">Weather source</div>
        <div id="weatherMetric" class="value">—</div>
      </div>
    </div>

    <p id="advisoryText"></p>
  </div>

  <div id="modelWarningCard" class="card warning" style="display:none"></div>

  <div class="card">
    <h3>Graph</h3>

    <div id="graphNotes" class="info" style="display:none"></div>

    <div id="springChartSection">
      <h4>Spring emergence track — DD base 4°C</h4>
      <div class="chart-wrap">
        <canvas id="springChart"></canvas>
      </div>
    </div>

    <div id="generationChartSection">
      <h4>Generation timing track — DD base 43°F / 6.1°C</h4>
      <div class="chart-wrap">
        <canvas id="generationChart"></canvas>
      </div>
    </div>

    <div id="blightThreatSection" style="display:none">
      <h4>Late blight threat — observed and HRDPS forecast</h4>
      <div id="blightThreatSummary"></div>

      <h4>Observed recent daily threat</h4>
      <div class="chart-wrap small">
        <canvas id="blightObservedChart"></canvas>
      </div>

      <h4>Forecast threat — HRDPS moisture/temperature projection</h4>
      <div class="chart-wrap small">
        <canvas id="blightForecastChart"></canvas>
      </div>
    </div>

    <div class="legend">
      <div class="legend-item">
        <span class="swatch swatch-spring"></span>
        Delia spring DD
      </div>

      <div class="legend-item">
        <span class="swatch swatch-generation"></span>
        Delia generation DD
      </div>

      <div class="legend-item">
        <span class="swatch swatch-backfilled"></span>
        Backfilled/estimated temperature
      </div>

      <div class="legend-item">
        <span class="swatch swatch-observation"></span>
        Confirmed field observation
      </div>

      <div class="legend-item">
        <span class="swatch swatch-observed"></span>
        Observed blight
      </div>

      <div class="legend-item">
        <span class="swatch swatch-forecast"></span>
        HRDPS forecast
      </div>

      <div class="legend-item">
        <span class="swatch swatch-low"></span>
        Low
      </div>

      <div class="legend-item">
        <span class="swatch swatch-watch"></span>
        Watch
      </div>

      <div class="legend-item">
        <span class="swatch swatch-high"></span>
        High
      </div>
    </div>

    <p id="chartNote" class="muted"></p>
  </div>

  <div class="card">
    <h3>Data quality and interpretation</h3>
    <div id="qualityBox"></div>
  </div>

  <div class="card">
    <h3>Timeline</h3>
    <div id="timelineTable"></div>
  </div>

  <div class="card">
    <h3>Raw JSON</h3>
    <pre id="rawJson"></pre>
  </div>
</main>

<script>
const params = new URLSearchParams(window.location.search);

let currentSite = params.get('site') || params.get('station') || 'springdale';
let currentModel = params.get('model') || 'delia';
let sites = [];
let currentData = null;

let springChart = null;
let generationChart = null;
let blightObservedChart = null;
let blightForecastChart = null;
let syncInProgress = false;

const COLORS = {
  spring: '#2f7d32',
  generation: '#2b6cb0',
  backfilled: '#d35400',
  observation: '#c53030',
  grid: '#d9e2ec',
  observed: '#425466',
  forecast: '#805ad5',
  low: '#2f7d32',
  watch: '#f2a900',
  high: '#c53030',
  missing: '#718096'
};

function fmt(value, decimals = 1) {
  if (value === null || value === undefined || value === '') return '—';
  if (typeof value === 'number') {
    return Math.round(value * Math.pow(10, decimals)) / Math.pow(10, decimals);
  }
  return value;
}

function pill(text, type) {
  return `<span class="pill pill-${type}">${text}</span>`;
}

function destroyCharts() {
  [springChart, generationChart, blightObservedChart, blightForecastChart].forEach(chart => {
    if (chart) chart.destroy();
  });

  springChart = null;
  generationChart = null;
  blightObservedChart = null;
  blightForecastChart = null;
}

function filteredTimeline(timeline) {
  const range = document.getElementById('dateRangeSelect').value;

  if (range === 'all') return timeline;

  const days = Number(range);
  return timeline.slice(Math.max(0, timeline.length - days));
}

function observationDates(data) {
  return (data.field_observations || [])
    .filter(obs => obs.confirmed === true && obs.date)
    .map(obs => ({
      date: obs.date,
      label: obs.observation_type || 'confirmed observation'
    }));
}

function indexByDate(timeline) {
  const map = {};
  timeline.forEach((row, index) => {
    map[row.date] = index;
  });
  return map;
}

const thresholdPlugin = {
  id: 'thresholdPlugin',

  afterDatasetsDraw(chart, args, options) {
    const thresholds = options.thresholds || [];
    const observations = options.observations || [];
    const timeline = options.timeline || [];
    const dateToIndex = indexByDate(timeline);

    const ctx = chart.ctx;
    const chartArea = chart.chartArea;
    const yScale = chart.scales.y;
    const xScale = chart.scales.x;

    ctx.save();

    thresholds.forEach(threshold => {
      const y = yScale.getPixelForValue(threshold.dd);

      if (y < chartArea.top || y > chartArea.bottom) return;

      ctx.setLineDash([6, 5]);
      ctx.strokeStyle = threshold.color || COLORS.spring;
      ctx.lineWidth = 1.5;

      ctx.beginPath();
      ctx.moveTo(chartArea.left, y);
      ctx.lineTo(chartArea.right, y);
      ctx.stroke();

      ctx.setLineDash([]);
      ctx.fillStyle = threshold.color || COLORS.spring;
      ctx.font = '12px Arial';
      ctx.fillText(
        `${threshold.dd} DD ${threshold.short_label || threshold.label || ''}`,
        chartArea.left + 8,
        y - 5
      );
    });

    observations.forEach(obs => {
      if (!(obs.date in dateToIndex)) return;

      const x = xScale.getPixelForValue(dateToIndex[obs.date]);

      if (x < chartArea.left || x > chartArea.right) return;

      ctx.setLineDash([4, 4]);
      ctx.strokeStyle = COLORS.observation;
      ctx.lineWidth = 2;

      ctx.beginPath();
      ctx.moveTo(x, chartArea.top);
      ctx.lineTo(x, chartArea.bottom);
      ctx.stroke();

      ctx.setLineDash([]);
      ctx.fillStyle = COLORS.observation;
      ctx.font = '12px Arial';
      ctx.fillText('Confirmed observation', x + 6, chartArea.top + 14);
    });

    ctx.restore();
  }
};


if (window.Chart) {
  Chart.register(thresholdPlugin);
} else {
  console.warn('Chart.js did not load. Data panels may still load, but charts will not render.');
}


function syncCharts(sourceChart) {
  if (syncInProgress) return;

  syncInProgress = true;

  const min = sourceChart.scales.x.min;
  const max = sourceChart.scales.x.max;

  [springChart, generationChart, blightObservedChart, blightForecastChart].forEach(chart => {
    if (!chart || chart === sourceChart) return;

    chart.options.scales.x.min = min;
    chart.options.scales.x.max = max;
    chart.update('none');
  });

  syncInProgress = false;
}

function baseOptions(title, timeline, thresholds = [], observations = []) {
  return {
    responsive: true,
    maintainAspectRatio: false,
    parsing: false,
    interaction: {
      mode: 'nearest',
      intersect: false
    },
    plugins: {
      legend: {
        display: true
      },
      tooltip: {
        callbacks: {
          title(items) {
            const row = timeline[items[0].parsed.x];
            return row ? row.date : '';
          },
          label(item) {
            const row = timeline[item.parsed.x] || {};
            const parts = [`${item.dataset.label}: ${fmt(item.parsed.y, 2)}`];

            if (row.rh90_hours !== undefined) {
              parts.push(`RH ≥90% hours: ${row.rh90_hours}`);
            }

            if (row.favourable_hours !== undefined) {
              parts.push(`Favourable hours: ${row.favourable_hours}`);
            }

            if (row.precip_total_mm !== undefined) {
              parts.push(`Precip mm: ${row.precip_total_mm}`);
            }

            if (row.backfilled_temperature_count) {
              parts.push(`Backfilled temp hours: ${row.backfilled_temperature_count}`);
            }

            return parts;
          }
        }
      },
      zoom: {
        pan: {
          enabled: true,
          mode: 'x',
          onPanComplete({chart}) {
            syncCharts(chart);
          }
        },
        zoom: {
          wheel: {
            enabled: true
          },
          pinch: {
            enabled: true
          },
          mode: 'x',
          onZoomComplete({chart}) {
            syncCharts(chart);
          }
        },
        limits: {
          x: {
            min: 0,
            max: Math.max(0, timeline.length - 1)
          }
        }
      },
      thresholdPlugin: {
        thresholds,
        observations,
        timeline
      }
    },
    scales: {
      x: {
        type: 'linear',
        min: 0,
        max: Math.max(0, timeline.length - 1),
        ticks: {
          callback(value) {
            const row = timeline[Math.round(value)];
            return row ? row.date.slice(5) : '';
          }
        },
        grid: {
          color: COLORS.grid
        }
      },
      y: {
        beginAtZero: true,
        title: {
          display: true,
          text: title
        },
        grid: {
          color: COLORS.grid
        }
      }
    }
  };
}

function pointColors(timeline, baseColor) {
  return timeline.map(row => {
    if (row.has_backfilled_temperature || Number(row.backfilled_temperature_count || 0) > 0) {
      return COLORS.backfilled;
    }
    return baseColor;
  });
}


function renderDelia(data) {
  if (!window.Chart) {
    document.getElementById('chartNote').textContent =
      'Chart.js did not load. Check CDN access or host Chart.js locally.';
    return;
  }

  const view = document.getElementById('deliaViewSelect').value;
  const timeline = filteredTimeline(data.timeline || []);
  const observations = observationDates(data);

  document.getElementById('springChartSection').style.display =
    view === 'both' || view === 'spring' ? 'block' : 'none';

  document.getElementById('generationChartSection').style.display =
    view === 'both' || view === 'generation' ? 'block' : 'none';

  document.getElementById('blightThreatSection').style.display = 'none';

  const springThresholds = (data.threshold_reference_lines || []).map(threshold => ({
    ...threshold,
    color: COLORS.spring
  }));

  const generationThresholds = (data.generation_threshold_reference_lines || []).map(threshold => ({
    ...threshold,
    color: COLORS.generation
  }));

  if (view === 'both' || view === 'spring') {
    springChart = new Chart(document.getElementById('springChart'), {
      type: 'line',
      data: {
        datasets: [
          {
            label: 'Spring emergence DD base 4°C',
            data: timeline.map((row, index) => ({
              x: index,
              y: Number(row.cumulative_dd_base4c ?? row.cumulative_dd ?? 0)
            })),
            borderColor: COLORS.spring,
            backgroundColor: COLORS.spring,
            pointBackgroundColor: pointColors(timeline, COLORS.spring),
            pointRadius: timeline.map(row => row.has_backfilled_temperature ? 5 : 3),
            borderWidth: 3,
            tension: 0.15
          }
        ]
      },
      options: baseOptions(
        'Cumulative DD base 4°C',
        timeline,
        springThresholds,
        observations
      )
    });
  }

  if (view === 'both' || view === 'generation') {
    generationChart = new Chart(document.getElementById('generationChart'), {
      type: 'line',
      data: {
        datasets: [
          {
            label: 'Generation timing DD base 43°F / 6.1°C',
            data: timeline.map((row, index) => ({
              x: index,
              y: Number(row.cumulative_dd_base43f ?? 0)
            })),
            borderColor: COLORS.generation,
            backgroundColor: COLORS.generation,
            pointBackgroundColor: pointColors(timeline, COLORS.generation),
            pointRadius: timeline.map(row => row.has_backfilled_temperature ? 5 : 3),
            borderWidth: 3,
            tension: 0.15
          }
        ]
      },
      options: baseOptions(
        'Cumulative DD base 43°F / 6.1°C',
        timeline,
        generationThresholds,
        observations
      )
    });
  }

  document.getElementById('chartNote').textContent =
    'Use mouse wheel or pinch to zoom. Drag to pan. Orange points indicate days containing backfilled or estimated temperature.';
}

function blightScore(row) {
  if (!row) return 0;

  const numericScore = Number(row.risk_score ?? row.risk_index ?? row.daily_favourability ?? 0);
  const rh90 = Number(row.rh90_hours ?? 0);
  const wet = Number(row.wet_hours_proxy ?? 0);
  const favourable = Number(row.favourable_hours ?? 0);
  const smithLike = String(
    row.full_smith_period ??
    row.two_day_smith_like_period ??
    row.smith_period_day ??
    ''
  ).toLowerCase() === 'true';

  const level = String(row.risk_level || row.risk || '').toLowerCase();

  if (
    smithLike ||
    level.includes('high') ||
    numericScore >= 8 ||
    favourable >= 11 ||
    rh90 >= 11 ||
    wet >= 10
  ) {
    return 3;
  }

  if (
    level.includes('watch') ||
    level.includes('moderate') ||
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

function blightLabel(score) {
  if (score >= 3) return 'High favourable';
  if (score === 2) return 'Watch';
  if (score === 1) return 'Low activity';
  return 'Low';
}

function blightColor(score) {
  if (score >= 3) return COLORS.high;
  if (score === 2) return COLORS.watch;
  if (score === 1) return COLORS.low;
  return COLORS.missing;
}

function blightBarOptions(title, timeline) {
  const options = baseOptions(title, timeline, [], []);

  options.scales.y.suggestedMax = 3;
  options.scales.y.ticks = {
    stepSize: 1,
    callback(value) {
      return ['Low', 'Low+', 'Watch', 'High'][value] || value;
    }
  };

  return options;
}


function renderBlight(data) {
  if (!window.Chart) {
    document.getElementById('chartNote').textContent =
      'Chart.js did not load. Check CDN access or host Chart.js locally.';
    return;
  }

  document.getElementById('springChartSection').style.display = 'none';
  document.getElementById('generationChartSection').style.display = 'none';
  document.getElementById('blightThreatSection').style.display = 'block';

  const observedTimeline = filteredTimeline(data.timeline || []);
  const forecastTimeline =
    data.forecast && Array.isArray(data.forecast.timeline)
      ? data.forecast.timeline
      : [];

  const latestObserved = observedTimeline[observedTimeline.length - 1] || {};
  const observedScore = blightScore(latestObserved);
  const maxForecastScore = Math.max(0, ...forecastTimeline.map(blightScore));

  document.getElementById('blightThreatSummary').innerHTML = `
    <div class="${maxForecastScore >= 3 ? 'bad' : maxForecastScore === 2 ? 'warning' : 'ok'}">
      <strong>Observed latest:</strong> ${blightLabel(observedScore)}<br>
      <strong>HRDPS forecast:</strong> ${blightLabel(maxForecastScore)}
      (${fmt(data.forecast?.record_count)} hourly records)<br>
      <strong>Forecast dates high:</strong>
      ${(data.forecast?.high_risk_dates || []).join(', ') || '—'}<br>
      <strong>Interpretation:</strong>
      blight is shown as daily weather favourability, not a continuously increasing cumulative index.
    </div>
  `;

  blightObservedChart = new Chart(document.getElementById('blightObservedChart'), {
    type: 'bar',
    data: {
      datasets: [
        {
          label: 'Observed daily threat',
          data: observedTimeline.map((row, index) => ({
            x: index,
            y: blightScore(row)
          })),
          backgroundColor: observedTimeline.map(row => blightColor(blightScore(row))),
          borderColor: observedTimeline.map(row => blightColor(blightScore(row))),
          borderWidth: 1
        }
      ]
    },
    options: blightBarOptions('Observed threat level', observedTimeline)
  });

  blightForecastChart = new Chart(document.getElementById('blightForecastChart'), {
    type: 'bar',
    data: {
      datasets: [
        {
          label: 'HRDPS forecast threat',
          data: forecastTimeline.map((row, index) => ({
            x: index,
            y: blightScore(row)
          })),
          backgroundColor: forecastTimeline.map(row => blightColor(blightScore(row))),
          borderColor: forecastTimeline.map(row => blightColor(blightScore(row))),
          borderWidth: 1
        }
      ]
    },
    options: blightBarOptions('Forecast threat level', forecastTimeline)
  });

  document.getElementById('chartNote').textContent =
    'Blight threat is displayed as recent observed and forecast weather favourability. It is not cumulative degree-day development.';
}

async function loadSites() {
  const response = await fetch('/api/sites');
  const data = await response.json();

  sites = data.sites || [];

  const siteSelect = document.getElementById('siteSelect');
  siteSelect.innerHTML = '';

  for (const site of sites) {
    const option = document.createElement('option');
    option.value = site.id;
    option.textContent = site.label || site.name || site.id;
    siteSelect.appendChild(option);
  }

  if (sites.find(site => site.id === currentSite)) {
    siteSelect.value = currentSite;
  } else if (sites.length) {
    currentSite = sites[0].id;
    siteSelect.value = currentSite;
  }

  document.getElementById('modelSelect').value = currentModel;
  updateModelOptions();
}

function updateModelOptions() {
  const site = sites.find(site => site.id === document.getElementById('siteSelect').value);
  const modelSelect = document.getElementById('modelSelect');

  for (const option of modelSelect.options) {
    option.disabled = site && !(site.models_supported || []).includes(option.value);
  }

  if (modelSelect.selectedOptions[0] && modelSelect.selectedOptions[0].disabled) {
    const firstAllowed = [...modelSelect.options].find(option => !option.disabled);
    if (firstAllowed) modelSelect.value = firstAllowed.value;
  }

  document.getElementById('deliaViewControl').style.display =
    modelSelect.value === 'delia' ? 'block' : 'none';
}

async function loadModel() {
  currentSite = document.getElementById('siteSelect').value;
  currentModel = document.getElementById('modelSelect').value;

  const response = await fetch(
    `/api/model?site=${encodeURIComponent(currentSite)}&model=${encodeURIComponent(currentModel)}`
  );

  const data = await response.json();

  if (!response.ok) {
    showError(data);
    return;
  }

  currentData = data;

  window.history.replaceState(
    {},
    '',
    `/model?site=${encodeURIComponent(currentSite)}&model=${encodeURIComponent(currentModel)}`
  );

  renderModel(data);
}

function showError(data) {
  document.getElementById('errorCard').style.display = 'block';
  document.getElementById('errorCard').innerHTML = `
    <h3>Error</h3>
    <p>${data.error || 'Unknown error'}</p>
  `;
  document.getElementById('rawJson').textContent = JSON.stringify(data, null, 2);
}

function renderModel(data) {
  document.getElementById('errorCard').style.display = 'none';

  destroyCharts();

  const target = data._request?.resolved_target || {};
  const title = data.common_name || data.model || currentModel;

  document.getElementById('modelTitle').textContent = title;

  const station =
    data.weather_station_name ||
    target.weather_station_name ||
    data.weather_station_id ||
    '—';

  const distance =
    data.weather_station_distance_km ??
    target.weather_station_distance_km;

  const sourceText =
    distance === undefined || distance === null
      ? station
      : `${station} (${distance} km)`;

  document.getElementById('subtitle').textContent =
    `${target.name || data.site_or_station_name || currentSite} | Weather source: ${sourceText}`;

  document.getElementById('statusMetric').textContent = fmt(data.status);
  document.getElementById('weatherMetric').textContent = sourceText;
  document.getElementById('advisoryText').textContent = data.advisory || '';

  if (currentModel === 'delia') {
    document.getElementById('riskMetric').textContent = fmt(data.risk);
    document.getElementById('springDdMetric').textContent =
      `${fmt(data.current_cumulative_dd_base4c ?? data.current_cumulative_dd)} DD`;
    document.getElementById('generationDdMetric').textContent =
      `${fmt(data.current_cumulative_dd_base43f)} DD`;

    renderDeliaWarnings(data);
    renderDelia(data);
  } else {
    const forecast = data.forecast || {};
    const maxForecastScore = forecast.timeline
      ? Math.max(0, ...forecast.timeline.map(blightScore))
      : 0;

    const latestObservedScore = blightScore((data.timeline || []).slice(-1)[0]);

    document.getElementById('riskMetric').textContent =
      blightLabel(maxForecastScore || latestObservedScore);

    document.getElementById('springDdMetric').textContent = '—';
    document.getElementById('generationDdMetric').textContent = '—';

    renderBlightWarnings(data);
    renderBlight(data);
  }

  renderOverride(data);
  renderTimeline(data);
  renderQuality(data);

  document.getElementById('rawJson').textContent = JSON.stringify(data, null, 2);
}

function renderDeliaWarnings(data) {
  const warnings = [];

  if (data.seasonal_weather_coverage_complete !== true) {
    warnings.push('Seasonal weather coverage is incomplete.');
  }

  if (data.data_quality?.backfilled_temperature_records > 0) {
    warnings.push(`${data.data_quality.backfilled_temperature_records} hourly temperature values were backfilled or estimated.`);
  }

  warnings.push('Generation timing uses DD base 43°F / 6.1°C. This is not 43°C.');

  document.getElementById('modelWarningCard').style.display = 'block';
  document.getElementById('modelWarningCard').innerHTML = `
    <h3>Delia interpretation warnings</h3>
    <ul>${warnings.map(warning => `<li>${warning}</li>`).join('')}</ul>
  `;

  document.getElementById('graphNotes').style.display = 'block';
  document.getElementById('graphNotes').innerHTML = `
    <strong>Delia tracks:</strong>
    <ul>
      <li>${pill('Spring emergence', 'green')} DD base 4°C.</li>
      <li>${pill('Generation timing', 'blue')} DD base 43°F / 6.1°C.</li>
    </ul>
  `;
}

function renderBlightWarnings(data) {
  document.getElementById('modelWarningCard').style.display = 'block';
  document.getElementById('modelWarningCard').innerHTML = `
    <h3>Late blight interpretation warnings</h3>
    <ul>
      <li>Late blight is displayed as recent and forecast weather favourability, not as an ever-increasing cumulative curve.</li>
      <li>Forecast threat is not disease confirmation; use with crop stage, scouting, local inoculum context, and management history.</li>
      <li>HRDPS forecast is a prototype layer and should be locally validated before advisory deployment.</li>
    </ul>
  `;

  document.getElementById('graphNotes').style.display = 'block';
  document.getElementById('graphNotes').innerHTML = `
    <strong>Blight systems displayed:</strong>
    <ul>
      <li>${pill('Observed bars', 'grey')} recent observed station/model output.</li>
      <li>${pill('Forecast bars', 'purple')} HRDPS forecast temperature/RH/dew point/precipitation/wind favourability.</li>
      <li>${pill('Hutton-style', 'yellow')} days with warm, humid conditions are highlighted through risk score.</li>
    </ul>
  `;
}

function renderOverride(data) {
  const card = document.getElementById('overrideCard');
  const override = data.field_observation_override;

  if (!override || !override.active) {
    card.style.display = 'none';
    return;
  }

  card.style.display = 'block';
  card.innerHTML = `
    <h3>Confirmed field observation override</h3>
    <p><strong>${override.summary || 'Confirmed field observation.'}</strong></p>
    <p><strong>Date:</strong> ${override.date || '—'}</p>
    <ul>${(override.warnings || []).map(warning => `<li>${warning}</li>`).join('')}</ul>
  `;
}

function renderTimeline(data) {
  const timeline = data.timeline || [];

  if (!timeline.length) {
    document.getElementById('timelineTable').innerHTML = '<p>No timeline data available.</p>';
    return;
  }

  const columns = currentModel === 'delia'
    ? [
        ['date', 'Date'],
        ['daily_dd_base4c', 'Daily DD base 4°C'],
        ['cumulative_dd_base4c', 'Cum. DD base 4°C'],
        ['daily_dd_base43f', 'Daily DD base 43°F / 6.1°C'],
        ['cumulative_dd_base43f', 'Cum. DD base 43°F / 6.1°C'],
        ['stage', 'Spring stage'],
        ['generation_stage', 'Generation stage'],
        ['backfilled_temperature_count', 'Backfilled/estimated temp hours']
      ]
    : [
        ['date', 'Date'],
        ['risk_level', 'Risk level'],
        ['risk_index', 'Risk index'],
        ['rh90_hours', 'RH ≥90% hours'],
        ['favourable_hours', 'Favourable hours'],
        ['wet_hours_proxy', 'Wet hours'],
        ['precip_total_mm', 'Precip mm'],
        ['backfilled_temperature_count', 'Backfilled temp hours']
      ];

  const rows = timeline.slice(-40);

  document.getElementById('timelineTable').innerHTML = `
    <table>
      <thead>
        <tr>${columns.map(column => `<th>${column[1]}</th>`).join('')}</tr>
      </thead>
      <tbody>
        ${rows.map(row => `
          <tr>
            ${columns.map(column => `<td>${fmt(row[column[0]], 2)}</td>`).join('')}
          </tr>
        `).join('')}
      </tbody>
    </table>
    <p class="muted">Showing latest ${rows.length} of ${timeline.length} observed records.</p>
  `;
}

function renderQuality(data) {
  const quality = data.data_quality || {};
  const notes = quality.notes || [];
  const gapfill = quality.temperature_gapfill || {};
  const forecast = data.forecast || {};

  let html = `<p><strong>Data-quality status:</strong> ${quality.status || '—'}</p>`;

  if (currentModel === 'blight' && forecast.source) {
    html += `
      <div class="${forecast.forecast_threat_level === 'high_favourable_period_possible' ? 'bad' : forecast.forecast_threat_level === 'watch_conditions_possible' ? 'warning' : 'ok'}">
        <strong>HRDPS blight forecast</strong><br>
        Source: ${fmt(forecast.source)}<br>
        Records: ${fmt(forecast.record_count)}<br>
        Threat: ${fmt(forecast.forecast_threat_level)}<br>
        High-risk dates: ${(forecast.high_risk_dates || []).join(', ') || '—'}<br>
        Forecast generated: ${fmt(forecast.generated_at)}<br>
        Reference time: ${fmt(forecast.reference_time)}
      </div>
    `;
  }

  if (gapfill && Object.keys(gapfill).length) {
    const tally = gapfill.method_tally || {};

    html += `
      <div class="warning" style="margin-top:12px">
        <strong>Temperature-only gapfill</strong><br>
        Filled temp hours: ${fmt(gapfill.filled_temp_hours)}<br>
        Remaining missing temp: ${fmt(gapfill.remaining_missing_temp_after_backfill)}<br>
        Exact-hour spatial IDW: ${fmt(tally.exact_hour_spatial_idw || 0)}<br>
        Target same-hour recent mean: ${fmt(tally.target_same_hour_recent_mean || 0)}<br>
        <span class="muted">
          Only temperature is filled. RH, dew point, precipitation, weather text, and wetness inputs are not fabricated.
        </span>
      </div>
    `;
  }

  const selection = data.weather_station_selection || {};
  const candidates = selection.candidate_stations || [];

  if (candidates.length) {
    html += `
      <h4>Automatic weather station selection</h4>
      <table>
        <thead>
          <tr>
            <th>Station</th>
            <th>Distance km</th>
            <th>Eligible</th>
            <th>Reasons</th>
          </tr>
        </thead>
        <tbody>
          ${candidates.slice(0, 8).map(candidate => `
            <tr>
              <td>${candidate.name || candidate.station_id}</td>
              <td>${fmt(candidate.distance_km)}</td>
              <td>${candidate.eligible ? 'yes' : 'no'}</td>
              <td>${(candidate.reasons || []).join(', ') || '—'}</td>
            </tr>
          `).join('')}
        </tbody>
      </table>
    `;
  }

  if (notes.length) {
    html += `<h4>Notes</h4><ul>${notes.map(note => `<li>${note}</li>`).join('')}</ul>`;
  }

  document.getElementById('qualityBox').innerHTML = html;
}

document.getElementById('siteSelect').addEventListener('change', updateModelOptions);
document.getElementById('modelSelect').addEventListener('change', updateModelOptions);
document.getElementById('reloadButton').addEventListener('click', loadModel);

document.getElementById('deliaViewSelect').addEventListener('change', () => {
  if (currentData) renderModel(currentData);
});

document.getElementById('dateRangeSelect').addEventListener('change', () => {
  if (currentData) renderModel(currentData);
});

document.getElementById('resetZoomButton').addEventListener('click', () => {
  [springChart, generationChart, blightObservedChart, blightForecastChart].forEach(chart => {
    if (chart) chart.resetZoom();
  });
});

document.getElementById('exportPngButton').addEventListener('click', () => {
  const chart = springChart || generationChart || blightObservedChart || blightForecastChart;

  if (!chart) return;

  const link = document.createElement('a');
  link.download = `${currentSite}_${currentModel}_chart.png`;
  link.href = chart.toBase64Image();
  link.click();
});





// Defensive replacement for loadSites.
// Handles data.sites, data.stations, data.targets, or raw arrays.
loadSites = async function() {
  try {
    const response = await fetch('/api/sites');
    const data = await response.json();

    let incoming = [];

    if (Array.isArray(data)) {
      incoming = data;
    } else if (Array.isArray(data.sites)) {
      incoming = data.sites;
    } else if (Array.isArray(data.targets)) {
      incoming = data.targets;
    } else if (Array.isArray(data.stations)) {
      incoming = data.stations;
    } else if (Array.isArray(data.items)) {
      incoming = data.items;
    }

    sites = incoming.map(item => ({
      ...item,
      id: item.id || item.station_id || item.site_id,
      label: item.label || item.name || item.id || item.station_id || item.site_id,
      models_supported: item.models_supported || item.models || ['delia', 'blight']
    })).filter(item => item.id);

    const siteSelect = document.getElementById('siteSelect');
    siteSelect.innerHTML = '';

    for (const site of sites) {
      const option = document.createElement('option');
      option.value = site.id;
      option.textContent = site.label || site.name || site.id;
      siteSelect.appendChild(option);
    }

    if (sites.find(site => site.id === currentSite)) {
      siteSelect.value = currentSite;
    } else if (sites.length) {
      currentSite = sites[0].id;
      siteSelect.value = currentSite;
    }

    document.getElementById('modelSelect').value = currentModel;
    updateModelOptions();

    if (!sites.length) {
      throw new Error('/api/sites returned no usable sites/stations.');
    }

  } catch (error) {
    document.getElementById('errorCard').style.display = 'block';
    document.getElementById('errorCard').innerHTML =
      '<h3>Site list failed to load</h3><p>' + String(error) + '</p>';
    throw error;
  }
};

loadSites()
  .then(loadModel)
  .catch(error => showError({error: String(error)}));
</script>
<script src="/static/model_overrides.js?v=3"></script>
</body>
</html>
```


==========================================================================================
## FILE: status.html
==========================================================================================

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Status - Disease Modeling Program</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">

  <style>
    body {
      font-family: Arial, Helvetica, sans-serif;
      margin: 0;
      background: #f5f7f9;
      color: #1f2933;
    }

    header {
      background: #204e2a;
      color: white;
      padding: 20px 24px;
    }

    nav a {
      color: white;
      margin-right: 16px;
      text-decoration: none;
      font-weight: bold;
    }

    nav a:hover {
      text-decoration: underline;
    }

    main {
      max-width: 1280px;
      margin: 0 auto;
      padding: 24px;
    }

    .card {
      background: white;
      border-radius: 10px;
      padding: 20px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.08);
      margin-bottom: 18px;
    }

    .summary {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
      gap: 12px;
    }

    .metric {
      background: #f0f4f8;
      border-radius: 8px;
      padding: 14px;
      border-left: 5px solid #718096;
    }

    .metric.ok {
      border-left-color: #2f7d32;
      background: #eef7ee;
    }

    .metric.warning {
      border-left-color: #f2a900;
      background: #fff8e1;
    }

    .metric.bad {
      border-left-color: #c53030;
      background: #ffecec;
    }

    .metric.info {
      border-left-color: #2b6cb0;
      background: #eef7ff;
    }

    .metric .label {
      color: #617080;
      font-size: 13px;
      font-weight: bold;
    }

    .metric .value {
      font-size: 24px;
      font-weight: bold;
      margin-top: 4px;
    }

    .metric .sub {
      font-size: 13px;
      color: #617080;
      margin-top: 4px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 14px;
    }

    th, td {
      border-bottom: 1px solid #d9e2ec;
      padding: 8px;
      text-align: left;
      vertical-align: top;
    }

    th {
      background: #f0f4f8;
      position: sticky;
      top: 0;
      z-index: 1;
    }

    code {
      background: #eef2f7;
      padding: 2px 5px;
      border-radius: 4px;
      font-size: 12px;
    }

    .status-ok {
      color: #2f7d32;
      font-weight: bold;
    }

    .status-warning {
      color: #b7791f;
      font-weight: bold;
    }

    .status-bad {
      color: #c53030;
      font-weight: bold;
    }

    .pill {
      display: inline-block;
      border-radius: 20px;
      padding: 4px 9px;
      font-size: 12px;
      font-weight: bold;
      margin: 2px 2px 2px 0;
      white-space: nowrap;
    }

    .pill-green {
      background: #e2f4e2;
      color: #256728;
    }

    .pill-yellow {
      background: #fff3bf;
      color: #8a6100;
    }

    .pill-red {
      background: #ffe2e2;
      color: #a12727;
    }

    .pill-blue {
      background: #e3f0ff;
      color: #2b6cb0;
    }

    .pill-grey {
      background: #edf2f7;
      color: #4a5568;
    }

    .pill-orange {
      background: #ffe8d6;
      color: #b34700;
    }

    .controls {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: end;
      margin-bottom: 14px;
    }

    .controls label {
      display: block;
      font-weight: bold;
      font-size: 13px;
      margin-bottom: 4px;
    }

    select, button, input {
      font-size: 15px;
      padding: 9px;
      border-radius: 6px;
      border: 1px solid #ccd5df;
      background: white;
    }

    button {
      background: #2f7d32;
      color: white;
      border: none;
      font-weight: bold;
      cursor: pointer;
    }

    button.secondary {
      background: #425466;
    }

    .muted {
      color: #617080;
      font-size: 14px;
    }

    .warning-box {
      background: #fff8e1;
      border-left: 5px solid #f2a900;
      padding: 14px;
      border-radius: 8px;
      margin-top: 12px;
    }

    .ok-box {
      background: #eef7ee;
      border-left: 5px solid #2f7d32;
      padding: 14px;
      border-radius: 8px;
      margin-top: 12px;
    }

    .bad-box {
      background: #ffecec;
      border-left: 5px solid #c53030;
      padding: 14px;
      border-radius: 8px;
      margin-top: 12px;
    }

    .info-box {
      background: #eef7ff;
      border-left: 5px solid #2b6cb0;
      padding: 14px;
      border-radius: 8px;
      margin-top: 12px;
    }

    .small {
      font-size: 12px;
    }

    .nowrap {
      white-space: nowrap;
    }

    .table-wrap {
      overflow-x: auto;
      max-height: 720px;
    }
  </style>
</head>

<body>
<header>
  <h1>Disease Modeling Program Status</h1>
  <nav>
    /Model selection</a>
    /model?site=springdale&model=deliaSpringdale Delia</a>
    /statusStatus</a>
  </nav>
</header>

<main>
  <div class="card">
    <h2>Operational summary</h2>
    <p class="muted">
      This dashboard is intended for operational readiness review. It checks station/site status,
      model outputs, seasonal Delia coverage, forecast availability, and data-quality warnings.
    </p>

    <div id="summary" class="summary">
      <div class="metric info">
        <div class="label">Loading</div>
        <div class="value">...</div>
      </div>
    </div>

    <div id="readinessBox"></div>
  </div>

  <div class="card">
    <h2>Controls</h2>

    <div class="controls">
      <div>
        <label for="modelFilter">Model focus</label>
        <select id="modelFilter">
          <option value="delia">Delia / cabbage root maggot</option>
          <option value="blight">Potato late blight</option>
        </select>
      </div>

      <div>
        <label for="statusFilter">Status filter</label>
        <select id="statusFilter">
          <option value="all">All</option>
          <option value="problem">Warnings and failures</option>
          <option value="ok">OK only</option>
        </select>
      </div>

      <div>
        <label for="searchBox">Search</label>
        <input id="searchBox" placeholder="site or station">
      </div>

      <div>
        <button id="reloadButton">Reload status</button>
      </div>

      <div>
        <button id="exportJsonButton" class="secondary">Export JSON</button>
      </div>
    </div>

    <p class="muted">
      Delia readiness emphasizes March 1 seasonal weather coverage and temperature gapfill.
      Blight readiness emphasizes observed moisture inputs; Citypage forecast cannot currently provide a full blight forecast.
    </p>
  </div>

  <div class="card">
    <h2>Stations and production sites</h2>
    <div id="statusTable" class="table-wrap">Loading...</div>
  </div>

  <div class="card">
    <h2>Management / OCIO readiness checklist</h2>
    <div id="deploymentChecklist"></div>
  </div>

  <div class="card">
    <h2>Blight presentation note</h2>
    <div class="info-box">
      <p>
        Potato late blight should not be displayed as an ever-increasing cumulative curve like Delia degree-days.
        A better operational display is a recent threat-level panel using daily risk, RH/wetness duration,
        Smith-period style conditions, and input-data completeness.
      </p>
      <p>
        Humidex is not a direct late blight input. It communicates human heat discomfort from temperature and humidity,
        while late blight risk depends on crop-canopy wetness, humid hours, temperature, rainfall, and disease biology.
      </p>
      <p>
        Recommended next blight UI: daily risk bars, 48-hour favourable-period window, moisture-input completeness,
        and a clear "forecast limited" label unless RH/dew point/precipitation forecast data are available.
      </p>
    </div>
  </div>
</main>

<script>
let rawStatus = null;
let enrichedRows = [];

function formatValue(value) {
  if (value === null || value === undefined || value === '') return '—';
  if (typeof value === 'number') return Math.round(value * 10) / 10;
  return value;
}

function statusClass(status) {
  if (!status) return 'status-warning';
  if (['ok', 'available', 'true'].includes(String(status).toLowerCase())) return 'status-ok';
  if (['warning', 'missing_model_output', 'incomplete', 'partial'].includes(String(status).toLowerCase())) return 'status-warning';
  return 'status-bad';
}

function pill(text, type) {
  return `<span class="pill pill-${type}">${text}</span>`;
}

function classifyOverall(row) {
  if (!row) return 'bad';

  const status = row.overall_status;

  if (status === 'ok') return 'ok';
  if (status === 'warning' || status === 'missing_model_output') return 'warning';
  return 'bad';
}

function linkToModel(row, modelId) {
  return `/model?site=${encodeURIComponent(row.id)}&model=${encodeURIComponent(modelId)}`;
}

function modelOutputExists(row, modelId) {
  return row.models && row.models[modelId] && row.models[modelId].exists;
}

async function fetchJson(url) {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`${url} returned ${response.status}`);
  }
  return response.json();
}

async function enrichWithModelDetails(row, modelId) {
  const enriched = {
    ...row,
    selected_model: modelId,
    model_detail_status: 'not_checked',
    model_detail: null,
    model_error: null
  };

  if (!modelOutputExists(row, modelId)) {
    enriched.model_detail_status = 'missing';
    return enriched;
  }

  try {
    const data = await fetchJson(`/api/model?site=${encodeURIComponent(row.id)}&model=${encodeURIComponent(modelId)}`);
    enriched.model_detail = data;
    enriched.model_detail_status = 'ok';
  } catch (err) {
    enriched.model_error = String(err);
    enriched.model_detail_status = 'error';
  }

  return enriched;
}

async function loadStatus() {
  document.getElementById('statusTable').innerHTML = 'Loading...';

  const modelId = document.getElementById('modelFilter').value;

  rawStatus = await fetchJson(`/api/status?model=${encodeURIComponent(modelId)}`);

  const rows = rawStatus.sites || rawStatus.stations || [];

  const enriched = [];
  for (const row of rows) {
    enriched.push(await enrichWithModelDetails(row, modelId));
  }

  enrichedRows = enriched;

  renderSummary();
  renderReadinessBox();
  renderTable();
  renderChecklist();
}

function renderSummary() {
  const rows = enrichedRows;
  const modelId = document.getElementById('modelFilter').value;

  const total = rows.length;
  const ok = rows.filter(r => classifyOverall(r) === 'ok').length;
  const warning = rows.filter(r => classifyOverall(r) === 'warning').length;
  const bad = rows.filter(r => classifyOverall(r) === 'bad').length;

  let deliaSeasonalComplete = 0;
  let deliaSeasonalIncomplete = 0;
  let confirmedObservationSites = 0;
  let totalBackfilledTemp = 0;
  let blightForecastUnavailable = 0;

  for (const row of rows) {
    const detail = row.model_detail;

    if (!detail) continue;

    if (modelId === 'delia') {
      if (detail.seasonal_weather_coverage_complete === true) {
        deliaSeasonalComplete += 1;
      } else {
        deliaSeasonalIncomplete += 1;
      }

      if (detail.field_observation_override && detail.field_observation_override.active) {
        confirmedObservationSites += 1;
      }

      totalBackfilledTemp += Number(detail.data_quality?.backfilled_temperature_records || 0);
    }

    if (modelId === 'blight') {
      const forecastStatus = detail.forecast?.forecast_type || detail.forecast?.status;
      if (String(forecastStatus).includes('not_available')) {
        blightForecastUnavailable += 1;
      }
    }
  }

  let html = '';

  html += `
    <div class="metric info">
      <div class="label">Sites/stations checked</div>
      <div class="value">${total}</div>
      <div class="sub">Focus: ${modelId}</div>
    </div>
  `;

  html += `
    <div class="metric ok">
      <div class="label">OK</div>
      <div class="value">${ok}</div>
      <div class="sub">Weather/model outputs present</div>
    </div>
  `;

  html += `
    <div class="metric warning">
      <div class="label">Warnings</div>
      <div class="value">${warning}</div>
      <div class="sub">Needs review</div>
    </div>
  `;

  html += `
    <div class="metric bad">
      <div class="label">Failures/missing</div>
      <div class="value">${bad}</div>
      <div class="sub">Needs action</div>
    </div>
  `;

  if (modelId === 'delia') {
    html += `
      <div class="metric ${deliaSeasonalIncomplete ? 'warning' : 'ok'}">
        <div class="label">Delia seasonal coverage</div>
        <div class="value">${deliaSeasonalComplete}/${deliaSeasonalComplete + deliaSeasonalIncomplete}</div>
        <div class="sub">March 1 complete</div>
      </div>
    `;

    html += `
      <div class="metric warning">
        <div class="label">Backfilled/estimated temp hours</div>
        <div class="value">${totalBackfilledTemp}</div>
        <div class="sub">All checked Delia outputs</div>
      </div>
    `;

    html += `
      <div class="metric info">
        <div class="label">Confirmed field observations</div>
        <div class="value">${confirmedObservationSites}</div>
        <div class="sub">Overrides model absence/presence interpretation</div>
      </div>
    `;
  }

  if (modelId === 'blight') {
    html += `
      <div class="metric warning">
        <div class="label">Forecast-limited blight outputs</div>
        <div class="value">${blightForecastUnavailable}</div>
        <div class="sub">Citypage lacks full moisture inputs</div>
      </div>
    `;
  }

  document.getElementById('summary').innerHTML = html;
}

function renderReadinessBox() {
  const modelId = document.getElementById('modelFilter').value;
  const rows = enrichedRows;

  let blockers = [];
  let warnings = [];

  for (const row of rows) {
    if (classifyOverall(row) === 'bad') {
      blockers.push(`${row.name || row.id}: overall status ${row.overall_status}`);
    }

    if (row.model_detail_status !== 'ok') {
      warnings.push(`${row.name || row.id}: ${modelId} model detail ${row.model_detail_status}`);
    }

    const detail = row.model_detail;

    if (modelId === 'delia' && detail) {
      if (detail.seasonal_weather_coverage_complete !== true) {
        warnings.push(`${row.name || row.id}: Delia seasonal weather is not complete from March 1`);
      }

      const gapfillTally = detail.data_quality?.temperature_gapfill_method_tally || {};
      if (gapfillTally.target_same_hour_recent_mean) {
        warnings.push(`${row.name || row.id}: ${gapfillTally.target_same_hour_recent_mean} temp hours used same-hour recent mean estimation`);
      }
    }

    if (modelId === 'blight' && detail) {
      const forecastType = detail.forecast?.forecast_type || detail.forecast?.status || '';
      if (String(forecastType).includes('not_available')) {
        warnings.push(`${row.name || row.id}: blight forecast unavailable from Citypage source`);
      }
    }
  }

  let html = '';

  if (blockers.length === 0 && warnings.length === 0) {
    html = `
      <div class="ok-box">
        <strong>Readiness state:</strong> No major operational warnings detected for the selected model focus.
      </div>
    `;
  } else if (blockers.length === 0) {
    html = `
      <div class="warning-box">
        <strong>Readiness state:</strong> Review recommended before management/OCIO demonstration.
        <ul>${warnings.slice(0, 12).map(w => `<li>${w}</li>`).join('')}</ul>
        ${warnings.length > 12 ? `<p class="muted">Showing 12 of ${warnings.length} warnings.</p>` : ''}
      </div>
    `;
  } else {
    html = `
      <div class="bad-box">
        <strong>Readiness state:</strong> Blockers detected.
        <h4>Blockers</h4>
        <ul>${blockers.slice(0, 12).map(w => `<li>${w}</li>`).join('')}</ul>
        <h4>Warnings</h4>
        <ul>${warnings.slice(0, 12).map(w => `<li>${w}</li>`).join('')}</ul>
      </div>
    `;
  }

  document.getElementById('readinessBox').innerHTML = html;
}

function modelPills(row) {
  const models = row.models || {};
  const parts = [];

  for (const modelId of ['delia', 'blight']) {
    const exists = models[modelId]?.exists;
    parts.push(pill(`${modelId}: ${exists ? 'ok' : 'missing'}`, exists ? 'green' : 'red'));
  }

  return parts.join('');
}

function deliaDetailHtml(detail) {
  if (!detail) return '—';

  const quality = detail.data_quality || {};
  const seasonalComplete = detail.seasonal_weather_coverage_complete === true;
  const gapfillTally = quality.temperature_gapfill_method_tally || {};
  const override = detail.field_observation_override;

  let html = '';

  html += seasonalComplete
    ? pill('March 1 seasonal coverage', 'green')
    : pill('Incomplete seasonal coverage', 'yellow');

  if (override && override.active) {
    html += pill('Confirmed field observation', 'red');
  }

  if (quality.backfilled_temperature_records > 0) {
    html += pill(`${quality.backfilled_temperature_records} temp filled/estimated`, 'orange');
  }

  if (gapfillTally.target_same_hour_recent_mean) {
    html += pill(`${gapfillTally.target_same_hour_recent_mean} temporal estimates`, 'orange');
  }

  html += `
    <div class="small">
      Spring DD base 4°C: <strong>${formatValue(detail.current_cumulative_dd_base4c)}</strong><br>
      Generation DD base 43°F / 6.1°C: <strong>${formatValue(detail.current_cumulative_dd_base43f)}</strong><br>
      Spring stage: ${formatValue(detail.spring_emergence_status?.stage || detail.status)}<br>
      Generation stage: ${formatValue(detail.generation_status?.generation_stage)}<br>
      First weather used: ${formatValue(detail.first_weather_date_used)}<br>
      Latest weather: ${formatValue(detail.latest_weather_date)}
    </div>
  `;

  return html;
}

function blightThreatLabel(detail) {
  if (!detail) return pill('No detail', 'grey');

  const risk = String(detail.risk || detail.status || '').toLowerCase();
  const forecastType = detail.forecast?.forecast_type || detail.forecast?.status || '';

  let html = '';

  if (risk.includes('high')) {
    html += pill('High observed risk', 'red');
  } else if (risk.includes('moderate') || risk.includes('watch') || risk.includes('warning')) {
    html += pill('Watch / moderate', 'yellow');
  } else if (risk.includes('low')) {
    html += pill('Low observed risk', 'green');
  } else {
    html += pill(formatValue(detail.risk || detail.status), 'grey');
  }

  if (String(forecastType).includes('not_available')) {
    html += pill('Forecast moisture inputs unavailable', 'yellow');
  }

  return html;
}

function blightDetailHtml(detail) {
  if (!detail) return '—';

  const quality = detail.data_quality || {};
  const gapfill = quality.temperature_gapfill || {};

  let html = blightThreatLabel(detail);

  html += `
    <div class="small">
      Current risk/index: <strong>${formatValue(detail.current_risk_index || detail.risk)}</strong><br>
      Forecast: ${formatValue(detail.forecast?.forecast_type || detail.forecast?.status)}<br>
      Temp filled/estimated: ${formatValue(gapfill.filled_temp_hours || quality.backfilled_temperature_records || 0)}<br>
      Note: RH/dew point/precipitation are not fabricated.
    </div>
  `;

  return html;
}

function rowMatchesFilters(row) {
  const statusFilter = document.getElementById('statusFilter').value;
  const search = document.getElementById('searchBox').value.trim().toLowerCase();

  if (search) {
    const haystack = `${row.id} ${row.name} ${row.type} ${row.weather_station_id} ${row.weather_station_name}`.toLowerCase();
    if (!haystack.includes(search)) return false;
  }

  const classification = classifyOverall(row);

  if (statusFilter === 'ok' && classification !== 'ok') return false;
  if (statusFilter === 'problem' && classification === 'ok') return false;

  return true;
}

function renderTable() {
  const modelId = document.getElementById('modelFilter').value;
  const rows = enrichedRows.filter(rowMatchesFilters);

  if (!rows.length) {
    document.getElementById('statusTable').innerHTML = '<p>No rows match the current filters.</p>';
    return;
  }

  const html = `
    <table>
      <thead>
        <tr>
          <th>Station/Site</th>
          <th>Type</th>
          <th>Weather source</th>
          <th>Overall</th>
          <th>Weather</th>
          <th>Models</th>
          <th>${modelId === 'delia' ? 'Delia readiness' : 'Blight threat view'}</th>
          <th>Data range</th>
          <th>Command</th>
        </tr>
      </thead>
      <tbody>
        ${rows.map(row => {
          const weather = row.weather || {};
          const detail = row.model_detail;

          return `
            <tr>
              <td>
                <strong>${row.name || row.id}</strong><br>
                <code>${row.id}</code><br>
                ${linkToModel(row, modelId)}Open ${modelId}</a>
              </td>
              <td>${formatValue(row.type)}</td>
              <td>
                ${formatValue(row.weather_station_name || row.weather_station_id)}<br>
                <code>${formatValue(row.weather_station_id)}</code><br>
                ${row.weather_station_distance_km !== undefined ? `${formatValue(row.weather_station_distance_km)} km` : ''}
              </td>
              <td class="${statusClass(row.overall_status)}">${formatValue(row.overall_status)}</td>
              <td>
                <span class="${statusClass(weather.status)}">${formatValue(weather.status)}</span><br>
                Records: ${formatValue(weather.record_count)}<br>
                Missing temp: ${formatValue(weather.missing_temp_rows)}<br>
                Missing RH: ${formatValue(weather.missing_rh_rows)}
              </td>
              <td>${modelPills(row)}</td>
              <td>${modelId === 'delia' ? deliaDetailHtml(detail) : blightDetailHtml(detail)}</td>
              <td>
                ${formatValue(weather.data_range_start)}<br>
                ${formatValue(weather.data_range_end)}
              </td>
              <td><code>${row.example_command || ''}</code></td>
            </tr>
          `;
        }).join('')}
      </tbody>
    </table>
  `;

  document.getElementById('statusTable').innerHTML = html;
}

function renderChecklist() {
  const modelId = document.getElementById('modelFilter').value;

  const checklist = [
    {
      item: 'Daily scheduled update exists',
      status: 'needed',
      note: 'Run forecast downloader, backend all stations, backend all sites, and save logs.'
    },
    {
      item: 'Flask debug mode removed for deployment',
      status: 'needed',
      note: 'Use Waitress or approved WSGI hosting for Windows/internal deployment.'
    },
    {
      item: 'Chart/JS assets hosted locally',
      status: 'needed',
      note: 'Avoid CDN dependency before OCIO review.'
    },
    {
      item: 'Model documentation page',
      status: 'needed',
      note: 'Document Delia thresholds, March 1 start, generation model, blight assumptions, and limitations.'
    },
    {
      item: 'Observation audit workflow',
      status: 'needed',
      note: 'Field observations should have observer, date, site, evidence, and edit history.'
    },
    {
      item: 'Status dashboard',
      status: 'in_progress',
      note: 'This page now summarizes model health and data quality.'
    },
    {
      item: 'Delia seasonal coverage',
      status: modelId === 'delia' ? 'in_progress' : 'not_applicable',
      note: 'Confirm March 1 coverage is true for active production sites.'
    },
    {
      item: 'Blight forecast data source',
      status: 'needed',
      note: 'Citypage is insufficient for full blight forecast because moisture inputs are missing.'
    }
  ];

  const html = `
    <table>
      <thead>
        <tr>
          <th>Readiness item</th>
          <th>Status</th>
          <th>Note</th>
        </tr>
      </thead>
      <tbody>
        ${checklist.map(row => {
          let p = 'grey';
          if (row.status === 'done') p = 'green';
          if (row.status === 'in_progress') p = 'yellow';
          if (row.status === 'needed') p = 'red';

          return `
            <tr>
              <td>${row.item}</td>
              <td>${pill(row.status, p)}</td>
              <td>${row.note}</td>
            </tr>
          `;
        }).join('')}
      </tbody>
    </table>
  `;

  document.getElementById('deploymentChecklist').innerHTML = html;
}

document.getElementById('reloadButton').addEventListener('click', () => {
  loadStatus().catch(err => {
    document.getElementById('statusTable').innerHTML = `<p>Error loading status: ${err}</p>`;
  });
});

document.getElementById('modelFilter').addEventListener('change', () => {
  loadStatus().catch(err => {
    document.getElementById('statusTable').innerHTML = `<p>Error loading status: ${err}</p>`;
  });
});

document.getElementById('statusFilter').addEventListener('change', renderTable);
document.getElementById('searchBox').addEventListener('input', renderTable);

document.getElementById('exportJsonButton').addEventListener('click', () => {
  const blob = new Blob([JSON.stringify(enrichedRows, null, 2)], {type: 'application/json'});
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `disease_model_status_${document.getElementById('modelFilter').value}.json`;
  link.click();
  URL.revokeObjectURL(url);
});

loadStatus().catch(err => {
  document.getElementById('statusTable').innerHTML = `<p>Error loading status: ${err}</p>`;
});
</script>
</body>
</html>
```


==========================================================================================
## FILE: crop.html
==========================================================================================

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Ag DSS - Select Pest or Crop</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            background: #f4f7f2;
            color: #1f2d1f;
        }

        header {
            background: #1f5e2f;
            color: white;
            padding: 20px;
        }

        header h1 {
            margin: 0;
            font-size: 28px;
        }

        header p {
            margin: 8px 0 0 0;
            opacity: 0.95;
        }

        .container {
            max-width: 1050px;
            margin: 24px auto;
            padding: 0 18px;
        }

        .top-actions {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            flex-wrap: wrap;
            margin-bottom: 18px;
        }

        button {
            cursor: pointer;
        }

        .nav-btn {
            border: 1px solid #b9c8b2;
            background: white;
            padding: 10px 14px;
            border-radius: 8px;
        }

        .nav-btn:hover {
            background: #eef8ea;
        }

        .panel {
            background: white;
            border: 1px solid #d7dfd3;
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 18px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        }

        .panel h2 {
            margin-top: 0;
            color: #1f5e2f;
        }

        .mode-buttons {
            display: flex;
            gap: 10px;
            margin-bottom: 18px;
            flex-wrap: wrap;
        }

        .mode-buttons button {
            flex: 1;
            min-width: 180px;
            padding: 13px;
            border: 1px solid #1f5e2f;
            border-radius: 8px;
            background: white;
            color: #1f5e2f;
            font-size: 15px;
        }

        .mode-buttons button.active {
            background: #1f5e2f;
            color: white;
        }

        .filter-row {
            display: flex;
            gap: 10px;
            align-items: center;
            flex-wrap: wrap;
            margin-bottom: 14px;
        }

        select {
            padding: 9px;
            border: 1px solid #b9c8b2;
            border-radius: 8px;
            background: white;
            min-width: 220px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(245px, 1fr));
            gap: 12px;
        }

        .card {
            border: 1px solid #cfd8c8;
            border-radius: 10px;
            padding: 14px;
            background: #ffffff;
        }

        .card.disabled {
            background: #f2f2f2;
            color: #777777;
        }

        .card h3 {
            margin-top: 0;
            margin-bottom: 8px;
            color: #254b2a;
        }

        .card.disabled h3 {
            color: #777777;
        }

        .card p {
            font-size: 14px;
            line-height: 1.35;
            color: #425442;
        }

        .card.disabled p {
            color: #777777;
        }

        .card button {
            width: 100%;
            margin-top: 10px;
            padding: 11px;
            border: none;
            border-radius: 8px;
            background: #1f5e2f;
            color: white;
            font-size: 14px;
        }

        .card button:hover {
            background: #174824;
        }

        .card button.disabled-btn {
            background: #999999;
            cursor: not-allowed;
        }

        .host-list {
            margin-top: 12px;
            border-top: 1px solid #e0e7dc;
            padding-top: 12px;
            display: none;
        }

        .host-btn {
            margin-top: 8px;
        }

        .muted {
            color: #6a756a;
            font-size: 14px;
        }

        .badge {
            display: inline-block;
            font-size: 12px;
            padding: 3px 7px;
            border-radius: 999px;
            background: #eaf4e6;
            color: #1f5e2f;
            margin-left: 5px;
        }

        .badge-interim {
            background: #fff0c2;
            color: #7a5100;
        }

        .badge-coming {
            background: #eeeeee;
            color: #555555;
        }

        .warning {
            background: #fff8e1;
            border: 1px solid #e6d28a;
            padding: 12px;
            border-radius: 8px;
            font-size: 14px;
        }

        .error {
            background: #ffebee;
            border: 1px solid #ef9a9a;
            padding: 12px;
            border-radius: 8px;
            color: #8a1c1c;
        }

        .limitations {
            margin-top: 10px;
            padding: 10px;
            background: #f8fbf6;
            border: 1px solid #d7dfd3;
            border-radius: 8px;
            font-size: 13px;
            color: #4b594b;
        }

        .limitations ul {
            margin: 6px 0 0 18px;
            padding: 0;
        }
    </style>
</head>

<body>
<header>
    <h1>Select Pest, Disease, or Crop</h1>
    <p id="stationText">Station: not selected</p>
</header>

<div class="container">
    <div class="top-actions">
        <button class="nav-btn" onclick="goHome()">Return to Station Map</button>
        <button class="nav-btn" onclick="goStatus()">Station Status Dashboard</button>
        <button class="nav-btn" onclick="clearSelections()">Clear Selection</button>
    </div>

    <div class="panel">
        <h2>Choose Workflow</h2>

        <div class="mode-buttons">
            <button id="pestModeBtn" onclick="setMode('pest')">Choose Pest or Disease</button>
            <button id="cropModeBtn" onclick="setMode('crop')">Filter by Crop</button>
        </div>

        <div class="warning" id="stationWarning" style="display:none;">
            No station was selected. Deer Lake will be used by default.
        </div>
    </div>

    <div class="panel" id="contentPanel">
        <h2 id="contentTitle">Loading...</h2>
        <p class="muted" id="contentHelp"></p>

        <div id="cropFilterBox" class="filter-row" style="display:none;">
            <label for="cropFilter"><strong>Crop filter:</strong></label>
            <select id="cropFilter" onchange="renderPestMode()"></select>
        </div>

        <div id="content" class="grid"></div>
    </div>
</div>

<script>
let crops = [];
let metadata = {};
let pestMap = {};
let mode = "pest";

const params = new URLSearchParams(window.location.search);
const urlMode = params.get("mode");

if (urlMode === "crop" || urlMode === "pest") {
    mode = urlMode;
} else {
    mode = localStorage.getItem("selectionMode") || "pest";
}

const station = localStorage.getItem("station") || "deerlake";
const stationName = localStorage.getItem("stationName") || "Deer Lake A";

document.getElementById("stationText").innerText = "Station: " + stationName;

if (!localStorage.getItem("station")) {
    document.getElementById("stationWarning").style.display = "block";
}

function goHome() {
    window.location.href = "/";
}

function goStatus() {
    window.location.href = "/status";
}

function clearSelections() {
    localStorage.removeItem("crop");
    localStorage.removeItem("model");
    localStorage.removeItem("selectionMode");
    window.location.href = "/crop";
}

function setMode(newMode) {
    mode = newMode;
    localStorage.setItem("selectionMode", mode);
    render();
}

function updateModeButtons() {
    document.getElementById("pestModeBtn").classList.toggle("active", mode === "pest");
    document.getElementById("cropModeBtn").classList.toggle("active", mode === "crop");
}

function modelMeta(modelId) {
    return metadata[modelId] || {};
}

function isImplemented(modelId, fallbackModel) {
    const meta = modelMeta(modelId);

    if (meta.implemented === true) {
        return true;
    }

    if (fallbackModel && fallbackModel.implemented === true) {
        return true;
    }

    return false;
}

function modelBadge(modelId, fallbackModel) {
    const meta = modelMeta(modelId);
    const typeText = meta.type || fallbackModel.type || "model";
    const status = meta.status || fallbackModel.status || "";

    if (!isImplemented(modelId, fallbackModel)) {
        return `<span class="badge badge-coming">${typeText} - coming soon</span>`;
    }

    if (status === "interim") {
        return `<span class="badge badge-interim">${typeText} - interim</span>`;
    }

    return `<span class="badge">${typeText}</span>`;
}

function loadConfig() {
    Promise.all([
        fetch("/crops.json").then(response => response.json()),
        fetch("/model_metadata.json").then(response => response.json())
    ])
        .then(results => {
            crops = results[0];
            metadata = results[1];
            buildPestMap();
            buildCropFilter();
            render();
        })
        .catch(error => {
            document.getElementById("contentTitle").innerText = "Could not load configuration";
            document.getElementById("contentHelp").innerText = String(error);
            document.getElementById("content").innerHTML =
                "<div class='error'>The crop/model configuration files could not be loaded.</div>";
        });
}

function buildPestMap() {
    pestMap = {};

    crops.forEach(crop => {
        if (!crop.models) {
            return;
        }

        crop.models.forEach(model => {
            const meta = modelMeta(model.id);

            if (!pestMap[model.id]) {
                pestMap[model.id] = {
                    id: model.id,
                    name: meta.name || model.name,
                    scientific_name: meta.scientific_name || model.scientific_name || "",
                    type: meta.type || model.type || "model",
                    status: meta.status || model.status || "",
                    implemented: isImplemented(model.id, model),
                    description: meta.summary || model.description || "",
                    source_note: meta.source_note || "",
                    limitations: meta.limitations || [],
                    hosts: []
                };
            }

            if (isImplemented(model.id, model)) {
                pestMap[model.id].implemented = true;
            }

            pestMap[model.id].hosts.push({
                crop_id: crop.id,
                crop_name: crop.name,
                model_name: meta.name || model.name,
                description: meta.summary || model.description || "",
                implemented: isImplemented(model.id, model)
            });
        });
    });
}

function buildCropFilter() {
    const select = document.getElementById("cropFilter");
    select.innerHTML = "";

    const allOption = document.createElement("option");
    allOption.value = "";
    allOption.textContent = "All crops";
    select.appendChild(allOption);

    crops.forEach(crop => {
        const option = document.createElement("option");
        option.value = crop.id;
        option.textContent = crop.name;
        select.appendChild(option);
    });
}

function render() {
    updateModeButtons();

    if (mode === "crop") {
        document.getElementById("cropFilterBox").style.display = "flex";
        renderPestMode();
    } else {
        document.getElementById("cropFilterBox").style.display = "none";
        renderPestMode();
    }
}

function limitationsHtml(pest) {
    if (!pest.limitations || pest.limitations.length === 0) {
        return "";
    }

    return `
        <div class="limitations">
            <strong>Notes / limitations:</strong>
            <ul>
                ${pest.limitations.map(item => `<li>${item}</li>`).join("")}
            </ul>
        </div>
    `;
}

function renderPestMode() {
    const cropFilter = mode === "crop"
        ? document.getElementById("cropFilter").value
        : "";

    document.getElementById("contentTitle").innerText =
        mode === "crop" ? "Pests and Diseases for Crop" : "Select Pest or Disease";

    document.getElementById("contentHelp").innerText =
        mode === "crop"
            ? "Crop choice filters the pest/disease list. The model still belongs to the pest or disease."
            : "Choose a pest or disease first. If the model applies to multiple crops, choose the crop/host next.";

    const content = document.getElementById("content");
    content.innerHTML = "";

    Object.keys(pestMap).forEach(pestId => {
        const pest = pestMap[pestId];

        let hosts = pest.hosts;

        if (cropFilter) {
            hosts = hosts.filter(h => h.crop_id === cropFilter);
        }

        if (hosts.length === 0) {
            return;
        }

        const card = document.createElement("div");
        card.className = pest.implemented ? "card" : "card disabled";

        const hostNames = hosts.map(h => h.crop_name).join(", ");
        const badge = modelBadge(pest.id, pest);

        if (pest.implemented) {
            card.innerHTML = `
                <h3>${pest.name} ${badge}</h3>
                <p>${pest.description || ""}</p>
                <p class="muted">Relevant crop/host: ${hostNames}</p>
                ${pest.source_note ? `<p class="muted"><strong>Source note:</strong> ${pest.source_note}</p>` : ""}
                <button onclick="showHosts('${pest.id}')">Choose Crop / Open Model</button>
                <div class="host-list" id="hosts-${pest.id}"></div>
                ${limitationsHtml(pest)}
            `;
        } else {
            card.innerHTML = `
                <h3>${pest.name} ${badge}</h3>
                <p>${pest.description || "This model is planned but not currently implemented."}</p>
                <p class="muted">Relevant crop/host: ${hostNames}</p>
                <button class="disabled-btn" disabled>Coming Soon</button>
                ${limitationsHtml(pest)}
            `;
        }

        content.appendChild(card);
    });
}

function showHosts(pestId) {
    const pest = pestMap[pestId];

    if (!pest) {
        return;
    }

    const target = document.getElementById("hosts-" + pestId);
    target.innerHTML = "";

    pest.hosts
        .filter(h => h.implemented)
        .forEach(host => {
            const btn = document.createElement("button");
            btn.className = "host-btn";
            btn.textContent = host.crop_name + " - Open Model";
            btn.onclick = function() {
                openModel(host.crop_id, pest.id);
            };
            target.appendChild(btn);
        });

    target.style.display = "block";
}

function openModel(cropId, modelId) {
    localStorage.setItem("crop", cropId);
    localStorage.setItem("model", modelId);

    const url =
        "/model?station=" + encodeURIComponent(station) +
        "&crop=" + encodeURIComponent(cropId) +
        "&model=" + encodeURIComponent(modelId);

    window.location.href = url;
}

loadConfig();
</script>
</body>
</html>
```


==========================================================================================
## FILE: templates/index.html
==========================================================================================

**MISSING FILE:** `templates/index.html`


==========================================================================================
## FILE: templates/model.html
==========================================================================================

**MISSING FILE:** `templates/model.html`


==========================================================================================
## FILE: templates/status.html
==========================================================================================

**MISSING FILE:** `templates/status.html`


==========================================================================================
## FILE: templates/crop.html
==========================================================================================

**MISSING FILE:** `templates/crop.html`


==========================================================================================
## FILE: static/model_overrides.js
==========================================================================================

```javascript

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
```


==========================================================================================
## FILE: static/style.css
==========================================================================================

**MISSING FILE:** `static/style.css`


==========================================================================================
## FILE: static/app.js
==========================================================================================

**MISSING FILE:** `static/app.js`
