# frontend_bundle.md

Generated: 2026-07-03T09:41:36

This bundle was created for code review / continuation in chat.



==========================================================================================
## FILE: index.html
==========================================================================================

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Ag DSS - Station Map</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">

    <style>
        .leaflet-container {
            overflow: hidden;
            position: relative;
            outline-style: none;
            background: #ddd;
        }

        .leaflet-pane,
        .leaflet-tile,
        .leaflet-marker-icon,
        .leaflet-marker-shadow,
        .leaflet-tile-container,
        .leaflet-pane > svg,
        .leaflet-pane > canvas,
        .leaflet-zoom-box,
        .leaflet-image-layer,
        .leaflet-layer {
            position: absolute;
            left: 0;
            top: 0;
        }

        .leaflet-container img {
            max-width: none !important;
            max-height: none !important;
        }

        .leaflet-tile {
            user-select: none;
            -webkit-user-drag: none;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f4f7f2;
            color: #1f2d1f;
        }

        header {
            background: #1f5e2f;
            color: white;
            padding: 20px;
            text-align: center;
        }

        header h1 {
            margin: 0;
            font-size: 30px;
        }

        header p {
            margin: 8px 0 0 0;
            opacity: 0.95;
        }

        .header-actions {
            margin-top: 14px;
            display: flex;
            justify-content: center;
            gap: 10px;
            flex-wrap: wrap;
        }

        .header-actions button {
            border: 1px solid rgba(255,255,255,0.5);
            background: white;
            color: #1f5e2f;
            padding: 10px 14px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
        }

        .header-actions button:hover {
            background: #eef8ea;
        }

        .container {
            max-width: 1250px;
            margin: 22px auto;
            padding: 0 16px;
        }

        .layout {
            display: grid;
            grid-template-columns: minmax(0, 1.5fr) minmax(320px, 0.9fr);
            gap: 18px;
            align-items: start;
        }

        .panel {
            background: white;
            border: 1px solid #d7dfd3;
            border-radius: 12px;
            padding: 16px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.06);
            min-width: 0;
        }

        .panel h2 {
            margin-top: 0;
            color: #1f5e2f;
        }

        #map {
            height: 680px;
            width: 100%;
            border-radius: 12px;
            border: 1px solid #bdd4e4;
            background: #dcecff;
        }

        .map-fallback {
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            box-sizing: border-box;
            text-align: center;
            color: #8a1c1c;
            background: #ffebee;
            border-radius: 12px;
        }

        .legend {
            display: flex;
            gap: 14px;
            flex-wrap: wrap;
            margin-top: 12px;
            font-size: 14px;
        }

        .legend-item {
            display: flex;
            align-items: center;
            gap: 7px;
        }

        .legend-dot {
            width: 15px;
            height: 15px;
            border-radius: 50%;
            border: 2px solid white;
            box-shadow: 0 1px 4px rgba(0,0,0,0.3);
        }

        .primary-dot {
            background: #16803a;
        }

        .supplementary-dot {
            background: #f0a500;
        }

        .candidate-dot {
            background: #777777;
        }

        .station-list {
            max-height: 575px;
            overflow-y: auto;
            padding-right: 4px;
        }

        .station-list button {
            width: 100%;
            text-align: left;
            padding: 12px;
            margin: 7px 0;
            border: 1px solid #cfd8c8;
            border-radius: 8px;
            background: white;
            cursor: pointer;
        }

        .station-list button:hover {
            background: #eef8ea;
            border-color: #1f5e2f;
        }

        .badge {
            display: inline-block;
            padding: 3px 8px;
            margin-left: 6px;
            border-radius: 999px;
            font-size: 12px;
        }

        .badge-primary {
            background: #dff3e3;
            color: #0c6227;
        }

        .badge-supplementary {
            background: #fff0c2;
            color: #7a5100;
        }

        .badge-candidate {
            background: #eeeeee;
            color: #555555;
        }

        .selected-box {
            display: none;
            margin-top: 16px;
            padding: 14px;
            border-radius: 10px;
            border: 1px solid #cfd8c8;
            background: #f8fbf6;
        }

        .selected-box h3 {
            margin-top: 0;
        }

        .choice-buttons {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }

        .choice-buttons button {
            flex: 1;
            min-width: 150px;
            padding: 12px;
            border: none;
            border-radius: 8px;
            background: #1f5e2f;
            color: white;
            font-size: 15px;
            cursor: pointer;
        }

        .choice-buttons button:hover {
            background: #174824;
        }

        .notice {
            margin-top: 14px;
            padding: 12px;
            background: #fff8e1;
            border: 1px solid #e6d28a;
            border-radius: 8px;
            font-size: 14px;
            line-height: 1.4;
        }

        .small {
            font-size: 13px;
            color: #5d695d;
            line-height: 1.35;
        }

        .error {
            padding: 12px;
            background: #ffebee;
            border: 1px solid #ef9a9a;
            border-radius: 8px;
            color: #8a1c1c;
        }

        code {
            background: #eef3ea;
            padding: 2px 4px;
            border-radius: 4px;
        }

        @media (max-width: 950px) {
            .layout {
                grid-template-columns: 1fr;
            }

            #map {
                height: 560px;
            }
        }
    </style>
</head>

<body>
<header>
    <h1>Newfoundland Agriculture DSS</h1>
    <p>Select a weather station to begin pest or disease advisory modelling.</p>

    <div class="header-actions">
        <button onclick="goStatus()">Station Status Dashboard</button>
    </div>
</header>

<div class="container">
    <div class="layout">
        <div class="panel">
            <h2>Weather Station Map</h2>
            <div id="map"></div>

            <div class="legend">
                <div class="legend-item">
                    <span class="legend-dot primary-dot"></span>
                    Primary DSS station
                </div>
                <div class="legend-item">
                    <span class="legend-dot supplementary-dot"></span>
                    Supplementary station
                </div>
                <div class="legend-item">
                    <span class="legend-dot candidate-dot"></span>
                    Candidate / needs validation
                </div>
            </div>

            <div class="notice">
                Station circles show approximate weather-representation areas for DSS use.
                They are not confirmed biological spread zones.
            </div>
        </div>

        <div class="panel">
            <h2>Stations</h2>
            <p class="small">
                Choose a station from the map or list. Green stations are preferred DSS drivers.
                Orange stations are acceptable supplementary stations. Grey stations need validation.
            </p>

            <div id="stationList" class="station-list">
                Loading stations...
            </div>

            <div id="selectedBox" class="selected-box">
                <h3 id="selectedName">Selected Station</h3>
                <p id="selectedDetails" class="small"></p>

                <div class="choice-buttons">
                    <button onclick="goByCrop()">Filter by Crop</button>
                    <button onclick="goByPest()">Choose Pest or Disease</button>
                </div>
            </div>

            <div class="notice">
                Use the <strong>Station Status Dashboard</strong> to check weather downloads, data quality, and model output availability.
            </div>
        </div>
    </div>
</div>

<script>
let stations = [];
let selectedStation = null;
let map = null;
let markerLayer = null;
let radiusLayer = null;

function loadScript(url) {
    return new Promise(function(resolve, reject) {
        const script = document.createElement("script");
        script.src = url;
        script.onload = resolve;
        script.onerror = reject;
        document.head.appendChild(script);
    });
}

function loadLeaflet() {
    if (typeof L !== "undefined") {
        return Promise.resolve();
    }

    return loadScript("https://unpkg.com/leaflet@1.9.4/dist/leaflet.js")
        .catch(function() {
            return loadScript("https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js");
        });
}

function goStatus() {
    window.location.href = "/status";
}

function cleanText(value, fallback) {
    if (value === undefined || value === null || value === "") {
        return fallback;
    }

    return String(value);
}

function normalizeCoordinate(value) {
    if (value === undefined || value === null || value === "") {
        return null;
    }

    let n = Number(value);

    if (isNaN(n)) {
        return null;
    }

    if (Math.abs(n) > 1000) {
        n = n / 10000000;
    }

    return n;
}

function normalizeStation(raw) {
    let lon = null;
    let lat = null;

    if (raw.geometry && raw.geometry.coordinates && raw.geometry.coordinates.length >= 2) {
        lon = normalizeCoordinate(raw.geometry.coordinates[0]);
        lat = normalizeCoordinate(raw.geometry.coordinates[1]);
    } else if (raw.properties && raw.properties.LATITUDE && raw.properties.LONGITUDE) {
        lat = normalizeCoordinate(raw.properties.LATITUDE);
        lon = normalizeCoordinate(raw.properties.LONGITUDE);
    } else {
        lat = normalizeCoordinate(raw.lat || raw.latitude || raw.LATITUDE);
        lon = normalizeCoordinate(raw.lon || raw.lng || raw.longitude || raw.LONGITUDE);
    }

    const props = raw.properties || {};

    const name =
        raw.name ||
        raw.station_name ||
        raw.STATION_NAME ||
        props.STATION_NAME ||
        "Unnamed station";

    const climateId =
        raw.climate_id ||
        raw.CLIMATE_IDENTIFIER ||
        props.CLIMATE_IDENTIFIER ||
        raw.id ||
        "";

    const stationId =
        raw.station_id ||
        raw.STN_ID ||
        props.STN_ID ||
        "";

    let role =
        raw.role ||
        raw.recommended_role ||
        props.role ||
        "candidate";

    role = String(role).toLowerCase();

    if (role !== "primary" && role !== "supplementary" && role !== "candidate") {
        role = "candidate";
    }

    let modelsSupported = raw.models_supported || raw.models || [];

    if (!Array.isArray(modelsSupported)) {
        modelsSupported = [];
    }

    const radiusKm = Number(raw.radius_km || raw.radius || 30);

    return {
        id: cleanText(raw.id || raw.station_id || stationId || climateId || name, name)
            .toLowerCase()
            .replaceAll(" ", "_")
            .replaceAll("'", "")
            .replaceAll(".", ""),
        name: name,
        climate_id: climateId,
        station_id: stationId,
        lat: lat,
        lon: lon,
        role: role,
        enabled: raw.enabled !== false,
        update_enabled: raw.update_enabled === true,
        models_supported: modelsSupported,
        radius_km: radiusKm,
        status: raw.status || raw.validation_status || props.HAS_HOURLY_DATA || "unknown",
        notes: raw.notes || ""
    };
}

function roleColor(role) {
    if (role === "primary") {
        return "#16803a";
    }

    if (role === "supplementary") {
        return "#f0a500";
    }

    return "#777777";
}

function roleBadgeClass(role) {
    if (role === "primary") {
        return "badge-primary";
    }

    if (role === "supplementary") {
        return "badge-supplementary";
    }

    return "badge-candidate";
}

function initMap() {
    if (typeof L === "undefined") {
        document.getElementById("map").innerHTML =
            "<div class='map-fallback'>Leaflet could not load from available CDN sources. The station list still works. For organizational hosting, Leaflet should be packaged locally.</div>";
        return;
    }

    map = L.map("map", {
        preferCanvas: true
    }).setView([49.0, -56.2], 7);

    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
        maxZoom: 13,
        attribution: "&copy; OpenStreetMap contributors"
    }).addTo(map);

    radiusLayer = L.layerGroup().addTo(map);
    markerLayer = L.layerGroup().addTo(map);

    setTimeout(function() {
        map.invalidateSize();
    }, 250);
}

function loadStations() {
    fetch("/stations.json")
        .then(function(response) {
            return response.json();
        })
        .then(function(data) {
            stations = data
                .map(normalizeStation)
                .filter(function(s) {
                    return s.enabled !== false;
                })
                .filter(function(s) {
                    return s.lat !== null && s.lon !== null;
                });

            renderStationList();

            if (map) {
                renderStations();

                if (stations.length > 0) {
                    const bounds = stations.map(function(s) {
                        return [s.lat, s.lon];
                    });

                    map.fitBounds(bounds, {
                        padding: [35, 35],
                        maxZoom: 8
                    });

                    setTimeout(function() {
                        map.invalidateSize();
                    }, 250);
                }
            }
        })
        .catch(function(error) {
            document.getElementById("stationList").innerHTML =
                "<div class='error'>Could not load stations.json: " + error + "</div>";
        });
}

function renderStations() {
    if (!map || !markerLayer || !radiusLayer) {
        return;
    }

    markerLayer.clearLayers();
    radiusLayer.clearLayers();

    stations.forEach(function(station) {
        const color = roleColor(station.role);
        const radiusMeters = Number(station.radius_km || 0) * 1000;

        if (radiusMeters > 0) {
            L.circle([station.lat, station.lon], {
                radius: radiusMeters,
                color: color,
                weight: 1,
                opacity: 0.45,
                fillColor: color,
                fillOpacity: 0.08
            }).addTo(radiusLayer);
        }

        const marker = L.circleMarker([station.lat, station.lon], {
            radius: 8,
            color: "#ffffff",
            weight: 2,
            fillColor: color,
            fillOpacity: 1
        }).addTo(markerLayer);

        marker.bindPopup(popupHtml(station));
        marker.on("click", function() {
            selectStation(station.id);
        });
    });
}

function popupHtml(station) {
    const models = station.models_supported.length
        ? station.models_supported.join(", ")
        : "none listed";

    return `
        <strong>${station.name}</strong><br>
        Role: ${station.role}<br>
        Climate ID: ${station.climate_id || "not set"}<br>
        Status: ${station.status || "unknown"}<br>
        Models: ${models}<br><br>
        <button onclick="selectStation('${station.id}')">Select station</button>
    `;
}

function renderStationList() {
    const list = document.getElementById("stationList");
    list.innerHTML = "";

    if (!stations.length) {
        list.innerHTML = "<div class='error'>No usable stations found in stations.json.</div>";
        return;
    }

    stations.forEach(function(station) {
        const btn = document.createElement("button");

        const badgeClass = roleBadgeClass(station.role);
        const models = station.models_supported.length
            ? station.models_supported.join(", ")
            : "none listed";

        btn.innerHTML = `
            <strong>${station.name}</strong>
            <span class="badge ${badgeClass}">${station.role}</span>
            <br>
            <span class="small">
                Status: ${station.status || "unknown"}<br>
                Climate ID: ${station.climate_id || "not set"}<br>
                Models: ${models}
            </span>
        `;

        btn.onclick = function() {
            selectStation(station.id);
        };

        list.appendChild(btn);
    });
}

function selectStation(stationId) {
    const station = stations.find(function(s) {
        return s.id === stationId;
    });

    if (!station) {
        return;
    }

    selectedStation = station;

    localStorage.setItem("station", station.id);
    localStorage.setItem("stationName", station.name);
    localStorage.setItem("stationRole", station.role);

    document.getElementById("selectedName").innerText = station.name;

    const models = station.models_supported.length
        ? station.models_supported.join(", ")
        : "none listed";

    document.getElementById("selectedDetails").innerHTML = `
        <strong>Role:</strong> ${station.role}<br>
        <strong>Climate ID:</strong> ${station.climate_id || "not set"}<br>
        <strong>Status:</strong> ${station.status || "unknown"}<br>
        <strong>Supported models:</strong> ${models}<br>
        <strong>Approximate radius:</strong> ${station.radius_km || 0} km<br>
        ${station.notes || ""}
    `;

    document.getElementById("selectedBox").style.display = "block";

    if (map) {
        map.setView([station.lat, station.lon], 8);

        setTimeout(function() {
            map.invalidateSize();
        }, 100);
    }
}

function goByCrop() {
    if (!selectedStation) {
        alert("Please select a station first.");
        return;
    }

    localStorage.setItem("selectionMode", "crop");
    window.location.href = "/crop?mode=crop";
}

function goByPest() {
    if (!selectedStation) {
        alert("Please select a station first.");
        return;
    }

    localStorage.setItem("selectionMode", "pest");
    window.location.href = "/crop?mode=pest";
}

loadLeaflet()
    .then(function() {
        initMap();
        loadStations();
    })
    .catch(function() {
        initMap();
        loadStations();
    });
</script>
</body>
</html>
```


==========================================================================================
## FILE: model.html
==========================================================================================

```html
﻿<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Ag DSS - Model Output</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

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
            max-width: 1100px;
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

        .summary-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 12px;
            margin-top: 12px;
        }

        .summary-card {
            border: 1px solid #d7dfd3;
            border-radius: 10px;
            padding: 14px;
            background: #fbfdf9;
        }

        .summary-card h3 {
            margin: 0 0 8px 0;
            font-size: 14px;
            color: #526052;
        }

        .summary-card div {
            font-size: 22px;
            font-weight: bold;
            color: #1f5e2f;
        }

        .advisory {
            padding: 16px;
            border-radius: 10px;
            margin-top: 12px;
            line-height: 1.45;
        }

        .risk-low {
            background: #e8f5e9;
            border: 1px solid #a5d6a7;
        }

        .risk-watch,
        .risk-low_watch,
        .risk-moderate,
        .risk-declining {
            background: #fff8e1;
            border: 1px solid #e6d28a;
        }

        .risk-high {
            background: #ffebee;
            border: 1px solid #ef9a9a;
        }

        .risk-unavailable,
        .risk-error {
            background: #eeeeee;
            border: 1px solid #cccccc;
        }

        .warning {
            background: #fff8e1;
            border: 1px solid #e6d28a;
            padding: 12px;
            border-radius: 8px;
            margin-top: 12px;
            font-size: 14px;
            line-height: 1.45;
        }

        .chart-wrap {
            height: 440px;
            position: relative;
        }

        canvas {
            width: 100%;
            height: 100%;
        }

        .muted {
            color: #6a756a;
            font-size: 14px;
        }

        .table-wrap {
            overflow-x: auto;
        }

        table {
            border-collapse: collapse;
            width: 100%;
            font-size: 14px;
        }

        th,
        td {
            border-bottom: 1px solid #e2e8df;
            padding: 8px;
            text-align: left;
            white-space: nowrap;
        }

        th {
            background: #eef8ea;
            color: #1f5e2f;
            position: sticky;
            top: 0;
            z-index: 1;
        }

        code {
            background: #eef3ea;
            padding: 2px 4px;
            border-radius: 4px;
        }
    </style>
</head>

<body>
<header>
    <h1 id="pageTitle">Model Output</h1>
    <p id="contextLine">Loading...</p>
</header>

<div class="container">
    <div class="top-actions">
        <button class="nav-btn" onclick="goHome()">Return to Station Map</button>
        <button class="nav-btn" onclick="goCrop()">Return to Pest/Crop Selection</button>
        <button class="nav-btn" onclick="goStatus()">Station Status Dashboard</button>
    </div>

    <div class="panel">
        <h2>Advisory</h2>
        <div id="advisoryBox" class="advisory risk-unavailable">
            Loading model advisory...
        </div>

        <div class="summary-grid" id="summaryGrid"></div>

        <div id="qualityBox"></div>
    </div>

    <div class="panel" id="forecastPanel" style="display:none;">
        <h2>Forecast Outlook</h2>
        <p class="muted">
            Forecast is based on ECCC Citypage forecast data assigned to the selected station.
            Delia forecast uses temperature-based degree-day projection. Blight forecast is not currently enabled from this source.
        </p>
        <div id="forecastSummary" class="advisory risk-unavailable"></div>
        <div class="summary-grid" id="forecastGrid"></div>
        <div class="table-wrap" id="forecastTableWrap"></div>
    </div>

    <div class="panel">
        <h2>Graph</h2>
        <p class="muted" id="chartHelp">Loading chart...</p>
        <div class="chart-wrap">
            <canvas id="chart"></canvas>
        </div>
    </div>

    <div class="panel">
        <h2>Daily Details</h2>
        <p class="muted">
            Table is sorted with the most recent day first.
        </p>
        <div class="table-wrap" id="tableWrap"></div>
    </div>
</div>

<script>
const params = new URLSearchParams(window.location.search);

const station = params.get("station") || localStorage.getItem("station") || "deerlake";
const stationName = localStorage.getItem("stationName") || station;
const crop = params.get("crop") || localStorage.getItem("crop") || "";
const model = params.get("model") || localStorage.getItem("model") || "delia";

let chart = null;

function goHome() {
    window.location.href = "/";
}

function goCrop() {
    window.location.href = "/crop";
}

function goStatus() {
    window.location.href = "/status";
}

function titleForModel(modelId) {
    if (modelId === "blight") {
        return "Potato Late Blight";
    }

    if (modelId === "delia") {
        return "Cabbage Root Maggot";
    }

    if (modelId === "rust_fly") {
        return "Carrot Rust Fly";
    }

    if (modelId === "beetle") {
        return "Colorado Potato Beetle";
    }

    return modelId;
}

function setHeader() {
    document.getElementById("pageTitle").innerText = titleForModel(model);

    let text = "Station: " + stationName;

    if (crop) {
        text += " | Crop/Host: " + crop;
    }

    text += " | Model: " + model;

    document.getElementById("contextLine").innerText = text;
}

function safeValue(value) {
    if (value === undefined || value === null || value === "") {
        return "N/A";
    }

    return value;
}

function fetchModel() {
    const url =
        "/api/model?station=" + encodeURIComponent(station) +
        "&crop=" + encodeURIComponent(crop) +
        "&model=" + encodeURIComponent(model);

    fetch(url)
        .then(response => {
            return response.json().then(data => {
                if (!response.ok) {
                    data.http_status = response.status;
                    throw data;
                }

                return data;
            });
        })
        .then(data => {
            if (data.error) {
                renderError(data, url);
                return;
            }

            renderModel(data);
        })
        .catch(error => {
            renderError(error, url);
        });
}

function riskClass(risk) {
    if (!risk) {
        return "risk-unavailable";
    }

    return "risk-" + String(risk).toLowerCase();
}

function renderError(data, url) {
    const box = document.getElementById("advisoryBox");
    box.className = "advisory risk-error";

    let message = "Could not load model output.";

    if (data && data.error) {
        message = data.error;
    }

    box.innerHTML = `
        <strong>Error:</strong> ${message}<br>
        <strong>URL:</strong> <code>${url}</code><br>
        <span class="muted">
            If this URL returns JSON when opened directly, then the issue is in the frontend page.
            If this URL returns an error, run <code>python backend.py --all-stations</code>.
        </span>
    `;

    document.getElementById("summaryGrid").innerHTML = "";
    document.getElementById("qualityBox").innerHTML = "";
    document.getElementById("forecastPanel").style.display = "none";
    document.getElementById("chartHelp").innerText = "No chart available because the model output could not be loaded.";
    document.getElementById("tableWrap").innerHTML = "";
}

function renderModel(data) {
    renderAdvisory(data);
    renderSummary(data);
    renderQuality(data);
    renderForecast(data);
    renderChart(data);
    renderTable(data);
}

function renderAdvisory(data) {
    const risk = data.risk || data.status || "unavailable";

    const box = document.getElementById("advisoryBox");
    box.className = "advisory " + riskClass(risk);

    const advisory = data.advisory || "No advisory available.";

    box.innerHTML = `
        <strong>Status:</strong> ${risk}<br>
        <strong>Advisory:</strong> ${advisory}
    `;
}

function addSummaryCard(label, value) {
    return `
        <div class="summary-card">
            <h3>${label}</h3>
            <div>${safeValue(value)}</div>
        </div>
    `;
}

function renderSummary(data) {
    const grid = document.getElementById("summaryGrid");
    let html = "";

    if (data.model === "delia_radicum" || model === "delia") {
        html += addSummaryCard("Current DD", data.current_cumulative_dd);
        html += addSummaryCard("Hourly DD Experimental", data.current_cumulative_hourly_dd_experimental);
        html += addSummaryCard("DD Remaining", data.dd_remaining);
        html += addSummaryCard("Next Threshold", data.next_threshold_dd);
        html += addSummaryCard("Base Temp", safeValue(data.base_temp_c) + " Â°C");
    } else if (model === "blight") {
        const latest = data.timeline && data.timeline.length > 0
            ? data.timeline[data.timeline.length - 1]
            : null;

        html += addSummaryCard("Current Risk Index", data.current_risk_index || (latest ? latest.risk : "N/A"));
        html += addSummaryCard("Risk Level", data.status || "N/A");
        html += addSummaryCard("Smith Period", latest && latest.full_smith_period ? "Yes" : "No");
        html += addSummaryCard("Method", "Smith + Wetness");
    } else {
        html += addSummaryCard("Status", data.status || "Unavailable");
    }

    grid.innerHTML = html;
}

function renderQuality(data) {
    const qualityBox = document.getElementById("qualityBox");
    const q = data.data_quality;

    if (!q) {
        qualityBox.innerHTML = "";
        return;
    }

    let notes = "";

    if (q.notes && q.notes.length > 0) {
        notes = "<ul>" + q.notes.map(n => "<li>" + n + "</li>").join("") + "</ul>";
    }

    qualityBox.innerHTML = `
        <div class="warning">
            <strong>Model data quality:</strong> ${q.status || "unknown"}
            ${notes}
        </div>
    `;
}

function renderForecast(data) {
    const panel = document.getElementById("forecastPanel");
    const summary = document.getElementById("forecastSummary");
    const grid = document.getElementById("forecastGrid");
    const tableWrap = document.getElementById("forecastTableWrap");

    const forecast = data.forecast;

    if (!forecast) {
        panel.style.display = "none";
        return;
    }

    panel.style.display = "block";

    const status = forecast.status || "not_available";
    const outlook = forecast.outlook || "No forecast outlook available.";
    const forecastType = forecast.forecast_type || "unknown";

    summary.className = "advisory " + riskClass(status === "available" ? "low_watch" : "unavailable");

    summary.innerHTML = `
        <strong>Forecast status:</strong> ${status}<br>
        <strong>Forecast type:</strong> ${forecastType}<br>
        <strong>Forecast records:</strong> ${safeValue(forecast.record_count)}<br>
        <strong>Forecast window:</strong> ${safeValue(forecast.start)} to ${safeValue(forecast.end)}<br>
        <strong>Outlook:</strong> ${outlook}
    `;

    let gridHtml = "";

    if (forecast.model === "delia" || forecastType === "temperature_dd_projection") {
        gridHtml += addSummaryCard("Projected DD Added", forecast.projected_dd_added);
        gridHtml += addSummaryCard("Projected DD End", forecast.projected_cumulative_dd_end);

        if (forecast.next_threshold) {
            gridHtml += addSummaryCard("Next Forecast Threshold", forecast.next_threshold.dd + " DD");
            gridHtml += addSummaryCard("Threshold Date", forecast.projected_next_threshold_date || "Not in forecast window");
        } else {
            gridHtml += addSummaryCard("Next Forecast Threshold", "None pending");
            gridHtml += addSummaryCard("Threshold Date", "N/A");
        }
    }

    grid.innerHTML = gridHtml;

    if (!forecast.timeline || forecast.timeline.length === 0) {
        tableWrap.innerHTML = "<p class='muted'>No forecast timeline available.</p>";
        return;
    }

    let html = "<table>";

    if (forecast.model === "delia" || forecastType === "temperature_dd_projection") {
        html += `
            <tr>
                <th>Date</th>
                <th>Forecast Daily DD</th>
                <th>Forecast Hourly DD Experimental</th>
                <th>Projected Cumulative DD</th>
                <th>Tmin</th>
                <th>Tmax</th>
                <th>Valid Hours</th>
            </tr>
        `;

        forecast.timeline.forEach(d => {
            html += `
                <tr>
                    <td>${safeValue(d.date)}</td>
                    <td>${safeValue(d.forecast_daily_dd)}</td>
                    <td>${safeValue(d.forecast_hourly_dd_experimental)}</td>
                    <td>${safeValue(d.projected_cumulative_dd)}</td>
                    <td>${safeValue(d.tmin_c)}</td>
                    <td>${safeValue(d.tmax_c)}</td>
                    <td>${safeValue(d.valid_hour_count)}</td>
                </tr>
            `;
        });
    }

    html += "</table>";

    tableWrap.innerHTML = html;
}

function renderChart(data) {
    if (!data.timeline || data.timeline.length === 0) {
        document.getElementById("chartHelp").innerText = "No timeline data available.";
        return;
    }

    if (typeof Chart === "undefined") {
        document.getElementById("chartHelp").innerHTML =
            "Chart.js did not load. Advisory and table are still available. Check whether <code>cdn.jsdelivr.net</code> is blocked.";
        return;
    }

    if (chart) {
        chart.destroy();
    }

    const ctx = document.getElementById("chart").getContext("2d");

    if (data.model === "delia_radicum" || model === "delia") {
        renderDeliaChart(ctx, data);
    } else if (model === "blight") {
        renderBlightChart(ctx, data);
    } else {
        document.getElementById("chartHelp").innerText = "No chart implemented for this model yet.";
    }
}

function renderDeliaChart(ctx, data) {
    document.getElementById("chartHelp").innerText =
        "Official advisory uses cumulative DD. Hourly DD is shown for comparison only unless thresholds are later revalidated. Forecast DD is shown as a dashed line after the observed period.";

    let labels = data.timeline.map(d => d.date);

    const observedByDate = {};

    data.timeline.forEach(d => {
        observedByDate[d.date] = {
            cumulative_dd: d.cumulative_dd,
            cumulative_hourly_dd_experimental: d.cumulative_hourly_dd_experimental,
            activity: d.activity
        };
    });

    const forecastByDate = {};

    if (data.forecast && data.forecast.timeline && data.forecast.timeline.length > 0) {
        data.forecast.timeline.forEach(d => {
            forecastByDate[d.date] = d.projected_cumulative_dd;

            if (!labels.includes(d.date)) {
                labels.push(d.date);
            }
        });
    }

    labels = labels.sort();

    const cumulativeDD = labels.map(date => {
        return observedByDate[date] ? observedByDate[date].cumulative_dd : null;
    });

    const hourlyDD = labels.map(date => {
        return observedByDate[date] ? observedByDate[date].cumulative_hourly_dd_experimental : null;
    });

    const activity = labels.map(date => {
        return observedByDate[date] ? observedByDate[date].activity : null;
    });

    const forecastDD = labels.map(date => {
        return forecastByDate[date] !== undefined ? forecastByDate[date] : null;
    });

    const datasets = [
        {
            label: "Cumulative DD",
            data: cumulativeDD,
            borderColor: "green",
            yAxisID: "y",
            tension: 0.25,
            spanGaps: false
        },
        {
            label: "Cumulative Hourly DD Experimental",
            data: hourlyDD,
            borderColor: "gray",
            borderDash: [5, 5],
            yAxisID: "y",
            tension: 0.25,
            spanGaps: false
        },
        {
            label: "Activity Index",
            data: activity,
            borderColor: "gold",
            yAxisID: "y1",
            tension: 0.25,
            spanGaps: false
        }
    ];

    if (data.forecast && data.forecast.timeline && data.forecast.timeline.length > 0) {
        datasets.push({
            label: "Forecast Projected Cumulative DD",
            data: forecastDD,
            borderColor: "blue",
            borderDash: [8, 5],
            yAxisID: "y",
            tension: 0.25,
            spanGaps: true
        });
    }

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: "index",
                intersect: false
            },
            scales: {
                y: {
                    position: "left",
                    title: {
                        display: true,
                        text: "Cumulative DD"
                    }
                },
                y1: {
                    position: "right",
                    min: 0,
                    max: 100,
                    grid: {
                        drawOnChartArea: false
                    },
                    title: {
                        display: true,
                        text: "Activity Index"
                    }
                }
            }
        }
    });
}

function renderBlightChart(ctx, data) {
    document.getElementById("chartHelp").innerText =
        "Blight graph shows observed cumulative risk index and daily wetness proxy. Forecast blight projection is not enabled from Citypage data.";

    const labels = data.timeline.map(d => d.date);
    const cumulativeRisk = data.timeline.map(d => d.risk_index || d.risk);
    const wetHours = data.timeline.map(d => d.wet_hours_proxy);
    const rh90Hours = data.timeline.map(d => d.rh90_hours);

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [
                {
                    label: "Observed Risk Index",
                    data: cumulativeRisk,
                    borderColor: "red",
                    tension: 0.25
                },
                {
                    label: "Wet Hours Proxy",
                    data: wetHours,
                    borderColor: "blue",
                    tension: 0.25
                },
                {
                    label: "RH >= 90% Hours",
                    data: rh90Hours,
                    borderColor: "purple",
                    borderDash: [5, 5],
                    tension: 0.25
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

function renderTable(data) {
    const wrap = document.getElementById("tableWrap");

    if (!data.timeline || data.timeline.length === 0) {
        wrap.innerHTML = "<p class='muted'>No table data available.</p>";
        return;
    }

    const reversedTimeline = [...data.timeline].reverse();

    let html = "<table>";

    if (data.model === "delia_radicum" || model === "delia") {
        html += `
            <tr>
                <th>Date</th>
                <th>Daily DD</th>
                <th>Cumulative DD</th>
                <th>Hourly DD Experimental</th>
                <th>Cumulative Hourly DD Experimental</th>
                <th>Activity</th>
                <th>Risk</th>
                <th>Stage</th>
                <th>Quality</th>
            </tr>
        `;

        reversedTimeline.forEach(d => {
            html += `
                <tr>
                    <td>${safeValue(d.date)}</td>
                    <td>${safeValue(d.daily_dd)}</td>
                    <td>${safeValue(d.cumulative_dd)}</td>
                    <td>${safeValue(d.hourly_dd_experimental)}</td>
                    <td>${safeValue(d.cumulative_hourly_dd_experimental)}</td>
                    <td>${safeValue(d.activity)}</td>
                    <td>${safeValue(d.risk)}</td>
                    <td>${safeValue(d.stage)}</td>
                    <td>${safeValue(d.data_quality)}</td>
                </tr>
            `;
        });
    } else if (model === "blight") {
        html += `
            <tr>
                <th>Date</th>
                <th>Risk Level</th>
                <th>Risk Index</th>
                <th>Daily Favourability</th>
                <th>Smith Day</th>
                <th>Full Smith Period</th>
                <th>Wet Hours</th>
                <th>RH >= 90% Hours</th>
                <th>Precip Hours</th>
                <th>Precip Total</th>
                <th>Tmin</th>
                <th>Tavg</th>
            </tr>
        `;

        reversedTimeline.forEach(d => {
            html += `
                <tr>
                    <td>${safeValue(d.date)}</td>
                    <td>${safeValue(d.risk_level)}</td>
                    <td>${safeValue(d.risk_index || d.risk)}</td>
                    <td>${safeValue(d.daily_favourability)}</td>
                    <td>${d.smith_day ? "Yes" : "No"}</td>
                    <td>${d.full_smith_period ? "Yes" : "No"}</td>
                    <td>${safeValue(d.wet_hours_proxy)}</td>
                    <td>${safeValue(d.rh90_hours)}</td>
                    <td>${safeValue(d.precip_hours)}</td>
                    <td>${safeValue(d.precip_total_mm)}</td>
                    <td>${safeValue(d.tmin_c)}</td>
                    <td>${safeValue(d.tavg_c)}</td>
                </tr>
            `;
        });
    }

    html += "</table>";

    wrap.innerHTML = html;
}

setHeader();
fetchModel();
</script>
</body>
</html>
```


==========================================================================================
## FILE: status.html
==========================================================================================

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Ag DSS - Model Output</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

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
            max-width: 1100px;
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

        .summary-grid,
        .coverage-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 12px;
            margin-top: 12px;
        }

        .summary-card,
        .coverage-card {
            border: 1px solid #d7dfd3;
            border-radius: 10px;
            padding: 14px;
            background: #fbfdf9;
        }

        .summary-card h3,
        .coverage-card h3 {
            margin: 0 0 8px 0;
            font-size: 14px;
            color: #526052;
        }

        .summary-card div {
            font-size: 22px;
            font-weight: bold;
            color: #1f5e2f;
        }

        .coverage-card div {
            font-size: 15px;
            font-weight: bold;
            color: #1f5e2f;
            overflow-wrap: anywhere;
        }

        .advisory {
            padding: 16px;
            border-radius: 10px;
            margin-top: 12px;
            line-height: 1.45;
        }

        .risk-low {
            background: #e8f5e9;
            border: 1px solid #a5d6a7;
        }

        .risk-watch,
        .risk-low_watch,
        .risk-moderate,
        .risk-declining {
            background: #fff8e1;
            border: 1px solid #e6d28a;
        }

        .risk-high {
            background: #ffebee;
            border: 1px solid #ef9a9a;
        }

        .risk-unavailable,
        .risk-error {
            background: #eeeeee;
            border: 1px solid #cccccc;
        }

        .warning {
            background: #fff8e1;
            border: 1px solid #e6d28a;
            padding: 12px;
            border-radius: 8px;
            margin-top: 12px;
            font-size: 14px;
            line-height: 1.45;
        }

        .error {
            background: #ffebee;
            border: 1px solid #ef9a9a;
            padding: 12px;
            border-radius: 8px;
            margin-top: 12px;
            color: #8a1c1c;
            line-height: 1.45;
        }

        .chart-wrap {
            height: 440px;
            position: relative;
        }

        canvas {
            width: 100%;
            height: 100%;
        }

        .muted {
            color: #6a756a;
            font-size: 14px;
        }

        .table-wrap {
            overflow-x: auto;
        }

        table {
            border-collapse: collapse;
            width: 100%;
            font-size: 14px;
        }

        th,
        td {
            border-bottom: 1px solid #e2e8df;
            padding: 8px;
            text-align: left;
            white-space: nowrap;
        }

        th {
            background: #eef8ea;
            color: #1f5e2f;
            position: sticky;
            top: 0;
            z-index: 1;
        }

        code {
            background: #eef3ea;
            padding: 2px 4px;
            border-radius: 4px;
        }
    </style>
</head>

<body>
<header>
    <h1 id="pageTitle">Model Output</h1>
    <p id="contextLine">Loading...</p>
</header>

<div class="container">
    <div class="top-actions">
        <button class="nav-btn" onclick="goHome()">Return to Station Map</button>
        <button class="nav-btn" onclick="goCrop()">Return to Pest/Crop Selection</button>
        <button class="nav-btn" onclick="goStatus()">Station Status Dashboard</button>
    </div>

    <div class="panel">
        <h2>Advisory</h2>
        <div id="advisoryBox" class="advisory risk-unavailable">
            Loading model advisory...
        </div>

        <div class="summary-grid" id="summaryGrid"></div>

        <div id="qualityBox"></div>
    </div>

    <div class="panel">
        <h2>Data Coverage</h2>
        <p class="muted">
            Weather data coverage and model data quality for the selected station/output.
        </p>
        <div class="coverage-grid" id="coverageGrid">
            Loading data coverage...
        </div>
        <div id="coverageNotes"></div>
    </div>

    <div class="panel">
        <h2>Graph</h2>
        <p class="muted" id="chartHelp">Loading chart...</p>
        <div class="chart-wrap">
            <canvas id="chart"></canvas>
        </div>
    </div>

    <div class="panel">
        <h2>Daily Details</h2>
        <p class="muted">
            Table is sorted with the most recent day first.
        </p>
        <div class="table-wrap" id="tableWrap"></div>
    </div>
</div>

<script>
const params = new URLSearchParams(window.location.search);

const station = params.get("station") || localStorage.getItem("station") || "deerlake";
const stationName = localStorage.getItem("stationName") || station;
const crop = params.get("crop") || localStorage.getItem("crop") || "";
const model = params.get("model") || localStorage.getItem("model") || "delia";

let chart = null;
let modelData = null;
let weatherData = null;

function goHome() {
    window.location.href = "/";
}

function goCrop() {
    window.location.href = "/crop";
}

function goStatus() {
    window.location.href = "/status";
}

function titleForModel(modelId) {
    if (modelId === "blight") {
        return "Potato Late Blight";
    }

    if (modelId === "delia") {
        return "Cabbage Root Maggot";
    }

    if (modelId === "rust_fly") {
        return "Carrot Rust Fly";
    }

    if (modelId === "beetle") {
        return "Colorado Potato Beetle";
    }

    return modelId;
}

function setHeader() {
    document.getElementById("pageTitle").innerText = titleForModel(model);

    let text = "Station: " + stationName;

    if (crop) {
        text += " | Crop/Host: " + crop;
    }

    text += " | Model: " + model;

    document.getElementById("contextLine").innerText = text;
}

function safeValue(value) {
    if (value === undefined || value === null || value === "") {
        return "N/A";
    }

    return value;
}

function firstDateFromWeather(weather) {
    const hourly = weather && weather.hourly ? weather.hourly : [];

    if (!hourly.length) {
        return "N/A";
    }

    return hourly[0].datetime || hourly[0].date || "N/A";
}

function lastDateFromWeather(weather) {
    const hourly = weather && weather.hourly ? weather.hourly : [];

    if (!hourly.length) {
        return "N/A";
    }

    const last = hourly[hourly.length - 1];

    return last.datetime || last.date || "N/A";
}

function fetchAll() {
    const modelUrl =
        "/api/model?station=" + encodeURIComponent(station) +
        "&crop=" + encodeURIComponent(crop) +
        "&model=" + encodeURIComponent(model);

    const weatherUrl =
        "/api/weather?station=" + encodeURIComponent(station);

    Promise.all([
        fetch(modelUrl).then(response => {
            return response.json().then(data => {
                if (!response.ok) {
                    data.http_status = response.status;
                    data.request_url = modelUrl;
                    throw data;
                }

                return data;
            });
        }),
        fetch(weatherUrl).then(response => {
            return response.json().then(data => {
                if (!response.ok) {
                    return {
                        error: data.error || "Weather data unavailable",
                        request_url: weatherUrl
                    };
                }

                return data;
            });
        })
    ])
        .then(results => {
            modelData = results[0];
            weatherData = results[1];

            if (modelData.error) {
                renderError(modelData, modelUrl);
                return;
            }

            renderModel(modelData);
            renderCoverage(modelData, weatherData);
        })
        .catch(error => {
            renderError(error, modelUrl);
        });
}

function riskClass(risk) {
    if (!risk) {
        return "risk-unavailable";
    }

    return "risk-" + String(risk).toLowerCase();
}

function renderError(data, url) {
    const box = document.getElementById("advisoryBox");
    box.className = "advisory risk-error";

    let message = "Could not load model output.";

    if (data && data.error) {
        message = data.error;
    }

    box.innerHTML = `
        <strong>Error:</strong> ${message}<br>
        <strong>URL:</strong> <code>${url}</code><br>
        <span class="muted">If this URL returns JSON when opened directly, then the issue is in the frontend page. If this URL returns an error, run <code>python backend.py</code>.</span>
    `;

    document.getElementById("summaryGrid").innerHTML = "";
    document.getElementById("qualityBox").innerHTML = "";
    document.getElementById("coverageGrid").innerHTML = "";
    document.getElementById("coverageNotes").innerHTML = "";
    document.getElementById("chartHelp").innerText = "No chart available because the model output could not be loaded.";
    document.getElementById("tableWrap").innerHTML = "";
}

function renderModel(data) {
    renderAdvisory(data);
    renderSummary(data);
    renderQuality(data);
    renderChart(data);
    renderTable(data);
}

function renderAdvisory(data) {
    const risk = data.risk || data.status || "unavailable";

    const box = document.getElementById("advisoryBox");
    box.className = "advisory " + riskClass(risk);

    const advisory = data.advisory || "No advisory available.";

    box.innerHTML = `
        <strong>Status:</strong> ${risk}<br>
        <strong>Advisory:</strong> ${advisory}
    `;
}

function addSummaryCard(label, value) {
    return `
        <div class="summary-card">
            <h3>${label}</h3>
            <div>${safeValue(value)}</div>
        </div>
    `;
}

function addCoverageCard(label, value) {
    return `
        <div class="coverage-card">
            <h3>${label}</h3>
            <div>${safeValue(value)}</div>
        </div>
    `;
}

function renderSummary(data) {
    const grid = document.getElementById("summaryGrid");
    let html = "";

    if (data.model === "delia_radicum" || model === "delia") {
        html += addSummaryCard("Current DD", data.current_cumulative_dd);
        html += addSummaryCard("Hourly DD Experimental", data.current_cumulative_hourly_dd_experimental);
        html += addSummaryCard("DD Remaining", data.dd_remaining);
        html += addSummaryCard("Next Threshold", data.next_threshold_dd);
        html += addSummaryCard("Base Temp", safeValue(data.base_temp_c) + " °C");
    } else if (model === "blight") {
        const latest = data.timeline && data.timeline.length > 0
            ? data.timeline[data.timeline.length - 1]
            : null;

        html += addSummaryCard("Current Risk", latest ? latest.risk : "N/A");
        html += addSummaryCard("Risk Level", data.status || "N/A");
        html += addSummaryCard("Smith Period", latest && latest.full_smith_period ? "Yes" : "No");
        html += addSummaryCard("Method", "Smith + Wetness");
    } else {
        html += addSummaryCard("Status", data.status || "Unavailable");
    }

    grid.innerHTML = html;
}

function renderQuality(data) {
    const qualityBox = document.getElementById("qualityBox");
    const q = data.data_quality;

    if (!q) {
        qualityBox.innerHTML = "";
        return;
    }

    let notes = "";

    if (q.notes && q.notes.length > 0) {
        notes = "<ul>" + q.notes.map(n => "<li>" + n + "</li>").join("") + "</ul>";
    }

    qualityBox.innerHTML = `
        <div class="warning">
            <strong>Model data quality:</strong> ${q.status || "unknown"}
            ${notes}
        </div>
    `;
}

function renderCoverage(modelData, weatherData) {
    const grid = document.getElementById("coverageGrid");
    const notesBox = document.getElementById("coverageNotes");

    const weatherQuality = weatherData && weatherData.data_quality
        ? weatherData.data_quality
        : {};

    const stationObj = weatherData && weatherData.station
        ? weatherData.station
        : {};

    let html = "";

    html += addCoverageCard("Station", stationObj.name || stationName);
    html += addCoverageCard("Station ID", station);
    html += addCoverageCard("Weather Status", weatherQuality.status || "unknown");
    html += addCoverageCard("Weather Records", weatherQuality.record_count || (weatherData.hourly ? weatherData.hourly.length : "N/A"));
    html += addCoverageCard("Data Range Start", firstDateFromWeather(weatherData));
    html += addCoverageCard("Data Range End", lastDateFromWeather(weatherData));
    html += addCoverageCard("Latest Valid Temp", weatherQuality.latest_valid_temperature_datetime || "N/A");
    html += addCoverageCard("Missing Temp Rows", weatherQuality.missing_temp_rows);
    html += addCoverageCard("Missing RH Rows", weatherQuality.missing_rh_rows);
    html += addCoverageCard("Gap Fill Hours", weatherQuality.filled_hours);
    html += addCoverageCard("Model Status", modelData.status || modelData.risk || "N/A");
    html += addCoverageCard("Model Type", modelData.model || model);

    grid.innerHTML = html;

    let notes = [];

    if (weatherQuality.notes && weatherQuality.notes.length) {
        notes = notes.concat(weatherQuality.notes);
    }

    if (modelData.data_quality && modelData.data_quality.notes && modelData.data_quality.notes.length) {
        notes = notes.concat(modelData.data_quality.notes);
    }

    if (notes.length) {
        notesBox.innerHTML = `
            <div class="warning">
                <strong>Coverage / quality notes:</strong>
                <ul>
                    ${notes.map(n => "<li>" + n + "</li>").join("")}
                </ul>
            </div>
        `;
    } else {
        notesBox.innerHTML = "";
    }
}

function renderChart(data) {
    if (!data.timeline || data.timeline.length === 0) {
        document.getElementById("chartHelp").innerText = "No timeline data available.";
        return;
    }

    if (typeof Chart === "undefined") {
        document.getElementById("chartHelp").innerHTML =
            "Chart.js did not load. Advisory and table are still available. Check whether <code>cdn.jsdelivr.net</code> is blocked.";
        return;
    }

    if (chart) {
        chart.destroy();
    }

    const ctx = document.getElementById("chart").getContext("2d");

    if (data.model === "delia_radicum" || model === "delia") {
        renderDeliaChart(ctx, data);
    } else if (model === "blight") {
        renderBlightChart(ctx, data);
    } else {
        document.getElementById("chartHelp").innerText = "No chart implemented for this model yet.";
    }
}

function renderDeliaChart(ctx, data) {
    document.getElementById("chartHelp").innerText =
        "Official advisory uses cumulative DD. Hourly DD is shown for comparison only unless thresholds are later revalidated.";

    const labels = data.timeline.map(d => d.date);
    const cumulativeDD = data.timeline.map(d => d.cumulative_dd);
    const activity = data.timeline.map(d => d.activity);
    const hourlyDD = data.timeline.map(d => d.cumulative_hourly_dd_experimental);

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [
                {
                    label: "Cumulative DD",
                    data: cumulativeDD,
                    borderColor: "green",
                    yAxisID: "y",
                    tension: 0.25
                },
                {
                    label: "Cumulative Hourly DD Experimental",
                    data: hourlyDD,
                    borderColor: "gray",
                    borderDash: [5, 5],
                    yAxisID: "y",
                    tension: 0.25
                },
                {
                    label: "Activity Index",
                    data: activity,
                    borderColor: "gold",
                    yAxisID: "y1",
                    tension: 0.25
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: "index",
                intersect: false
            },
            scales: {
                y: {
                    position: "left",
                    title: {
                        display: true,
                        text: "Cumulative DD"
                    }
                },
                y1: {
                    position: "right",
                    min: 0,
                    max: 100,
                    grid: {
                        drawOnChartArea: false
                    },
                    title: {
                        display: true,
                        text: "Activity Index"
                    }
                }
            }
        }
    });
}

function renderBlightChart(ctx, data) {
    document.getElementById("chartHelp").innerText =
        "Blight graph shows cumulative favourability and daily wetness proxy.";

    const labels = data.timeline.map(d => d.date);
    const cumulativeRisk = data.timeline.map(d => d.risk);
    const wetHours = data.timeline.map(d => d.wet_hours_proxy);
    const rh90Hours = data.timeline.map(d => d.rh90_hours);

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [
                {
                    label: "Cumulative Risk",
                    data: cumulativeRisk,
                    borderColor: "red",
                    tension: 0.25
                },
                {
                    label: "Wet Hours Proxy",
                    data: wetHours,
                    borderColor: "blue",
                    tension: 0.25
                },
                {
                    label: "RH >= 90% Hours",
                    data: rh90Hours,
                    borderColor: "purple",
                    borderDash: [5, 5],
                    tension: 0.25
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

function renderTable(data) {
    const wrap = document.getElementById("tableWrap");

    if (!data.timeline || data.timeline.length === 0) {
        wrap.innerHTML = "<p class='muted'>No table data available.</p>";
        return;
    }

    const reversedTimeline = [...data.timeline].reverse();

    let html = "<table>";

    if (data.model === "delia_radicum" || model === "delia") {
        html += `
            <tr>
                <th>Date</th>
                <th>Daily DD</th>
                <th>Cumulative DD</th>
                <th>Hourly DD Experimental</th>
                <th>Cumulative Hourly DD Experimental</th>
                <th>Activity</th>
                <th>Risk</th>
                <th>Stage</th>
                <th>Quality</th>
            </tr>
        `;

        reversedTimeline.forEach(d => {
            html += `
                <tr>
                    <td>${safeValue(d.date)}</td>
                    <td>${safeValue(d.daily_dd)}</td>
                    <td>${safeValue(d.cumulative_dd)}</td>
                    <td>${safeValue(d.hourly_dd_experimental)}</td>
                    <td>${safeValue(d.cumulative_hourly_dd_experimental)}</td>
                    <td>${safeValue(d.activity)}</td>
                    <td>${safeValue(d.risk)}</td>
                    <td>${safeValue(d.stage)}</td>
                    <td>${safeValue(d.data_quality)}</td>
                </tr>
            `;
        });
    } else if (model === "blight") {
        html += `
            <tr>
                <th>Date</th>
                <th>Risk Level</th>
                <th>Cumulative Risk</th>
                <th>Daily Favourability</th>
                <th>Smith Day</th>
                <th>Full Smith Period</th>
                <th>Wet Hours</th>
                <th>RH >= 90% Hours</th>
                <th>Tmin</th>
                <th>Tavg</th>
            </tr>
        `;

        reversedTimeline.forEach(d => {
            html += `
                <tr>
                    <td>${safeValue(d.date)}</td>
                    <td>${safeValue(d.risk_level)}</td>
                    <td>${safeValue(d.risk)}</td>
                    <td>${safeValue(d.daily_favourability)}</td>
                    <td>${d.smith_day ? "Yes" : "No"}</td>
                    <td>${d.full_smith_period ? "Yes" : "No"}</td>
                    <td>${safeValue(d.wet_hours_proxy)}</td>
                    <td>${safeValue(d.rh90_hours)}</td>
                    <td>${safeValue(d.tmin_c)}</td>
                    <td>${safeValue(d.tavg_c)}</td>
                </tr>
            `;
        });
    } else {
        html += `
            <tr>
                <th>Date</th>
                <th>Value</th>
            </tr>
        `;
    }

    html += "</table>";

    wrap.innerHTML = html;
}

setHeader();
fetchAll();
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
