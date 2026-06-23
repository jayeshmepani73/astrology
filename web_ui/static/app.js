// State Management
const state = {
    charts: [],
    filteredCharts: [],
    activeKey: "",
    filter: "all",
    offsetMinutes: 0,
    search: "",
    baseBirth: null,
    calculatedDatetime: "",
    name: "",
    ayanamsa: "",
    calendarType: "",
    activeTab: "north-indian",
    isDirty: false, // track unsaved form modifications
};

// DOM Selectors
const els = {
    status: document.getElementById("status"),
    birthMeta: document.getElementById("birthMeta"),
    chartSelect: document.getElementById("chartSelect"),
    chartTitle: document.getElementById("chartTitle"),
    chartSubTitle: document.getElementById("chartSubTitle"),
    chartGrid: document.getElementById("chartGrid"),
    chartCount: document.getElementById("chartCount"),
    chartSummary: document.getElementById("chartSummary"),
    positionsTable: document.getElementById("positionsTable"),
    offsetLabel: document.getElementById("offsetLabel"),
    adjustedTimeLabel: document.getElementById("adjustedTimeLabel"),
    bodySearch: document.getElementById("bodySearch"),
    currentProfileName: document.getElementById("currentProfileName"),
    syncStatusBadge: document.getElementById("syncStatusBadge"),

    // Form fields
    form: document.getElementById("configForm"),
    inputName: document.getElementById("inputName"),
    inputDate: document.getElementById("inputDate"),
    inputTime: document.getElementById("inputTime"),
    inputLatitude: document.getElementById("inputLatitude"),
    inputLongitude: document.getElementById("inputLongitude"),
    inputAltitude: document.getElementById("inputAltitude"),
    inputPlace: document.getElementById("inputPlace"),
    inputTimezone: document.getElementById("inputTimezone"),
    inputAyanamsa: document.getElementById("inputAyanamsa"),
    inputCalendarType: document.getElementById("inputCalendarType"),

    // Actions
    btnRecalculate: document.getElementById("btnRecalculate"),
    btnSaveConfig: document.getElementById("btnSaveConfig"),
    resetTimeBtn: document.getElementById("resetTime"),

    // Tab panels & buttons
    tabButtons: document.querySelectorAll(".tab-btn"),
    tabPanels: document.querySelectorAll(".tab-panel"),

    // SVG Containers
    northIndianContainer: document.getElementById("northIndianChartContainer"),
    tooltip: document.getElementById("chartTooltip"),

    // Yogas
    yogasGrid: document.getElementById("yogasGrid"),
    yogaSearch: document.getElementById("yogaSearch"),
    yogaSystemFilter: document.getElementById("yogaSystemFilter")
};

// Setup Event Listeners
function initEvents() {
    // Tab Switcher
    els.tabButtons.forEach(button => {
        button.addEventListener("click", () => {
            els.tabButtons.forEach(btn => {
                btn.classList.remove("active");
                btn.setAttribute("aria-selected", "false");
            });
            button.classList.add("active");
            button.setAttribute("aria-selected", "true");

            const targetTab = button.dataset.tab;
            state.activeTab = targetTab;

            els.tabPanels.forEach(panel => {
                panel.classList.remove("active");
            });
            document.getElementById(`panel${capitalizeTab(targetTab)}`).classList.add("active");

            renderActiveChart();
        });
    });

    // Recalculate button click
    els.btnRecalculate.addEventListener("click", () => {
        if (validateForm()) {
            state.offsetMinutes = 0; // reset offset when doing full recalculate
            loadRecalculatedCharts();
        }
    });

    // Save config button click
    els.btnSaveConfig.addEventListener("click", saveConfigToBackend);

    // Time shifts
    document.querySelectorAll("[data-step]").forEach((button) => {
        button.addEventListener("click", () => {
            const step = Number(button.dataset.step);
            adjustTimeOffset(step);
        });
    });

    // Reset offset time
    els.resetTimeBtn.addEventListener("click", () => {
        if (state.offsetMinutes !== 0) {
            state.offsetMinutes = 0;
            loadRecalculatedCharts();
        }
    });

    // Chart selector change
    els.chartSelect.addEventListener("change", () => {
        state.activeKey = els.chartSelect.value;
        renderActiveChart();
    });

    // Filter divisional / special
    document.querySelectorAll("[data-filter]").forEach((button) => {
        button.addEventListener("click", () => {
            document.querySelectorAll("[data-filter]").forEach((item) => item.classList.remove("active"));
            button.classList.add("active");
            state.filter = button.dataset.filter;
            applyFilter();
        });
    });

    // Body Search input
    els.bodySearch.addEventListener("input", () => {
        state.search = els.bodySearch.value.trim().toLowerCase();
        renderActiveChart();
    });

    // Form dirty checks
    const formInputs = [
        els.inputName, els.inputDate, els.inputTime, els.inputLatitude,
        els.inputLongitude, els.inputAltitude, els.inputPlace, els.inputTimezone,
        els.inputAyanamsa, els.inputCalendarType
    ];
    formInputs.forEach(input => {
        input.addEventListener("input", markFormDirty);
        input.addEventListener("change", markFormDirty);
    });

    // Yoga Search & System Filters
    els.yogaSearch.addEventListener("input", renderYogas);
    els.yogaSystemFilter.addEventListener("change", renderYogas);
}

// Helper: Capitalize tab name for panel ID mapping
function capitalizeTab(name) {
    return name.split('-').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join('');
}

// Set Status Text
function setStatus(text, ready = false) {
    els.status.textContent = text;
    els.status.className = "status";
    if (ready) els.status.classList.add("ready");
}

// Mark config form as dirty (unsaved changes)
function markFormDirty() {
    state.isDirty = true;
    els.syncStatusBadge.textContent = "Unsaved Changes";
    els.syncStatusBadge.className = "sync-status dirty";
}

// Mark config form as clean (synced)
function markFormClean() {
    state.isDirty = false;
    els.syncStatusBadge.textContent = "Synced with config.py";
    els.syncStatusBadge.className = "sync-status";
}

// Formatting Helpers
function formatDms(value) {
    if (Array.isArray(value)) {
        const [d, m, s] = value;
        return `${d}° ${m}' ${Number(s).toFixed(1)}"`;
    }
    return value ?? "";
}

function formatOffset(minutes) {
    if (minutes === 0) return "0m";
    const sign = minutes > 0 ? "+" : "-";
    const abs = Math.abs(minutes);
    const h = Math.floor(abs / 60);
    const m = abs % 60;
    if (h && m) return `${sign}${h}h ${m}m`;
    if (h) return `${sign}${h}h`;
    return `${sign}${m}m`;
}

function rashiNameToNumber(name) {
    const map = {
        'aries': 1, 'taurus': 2, 'gemini': 3, 'cancer': 4, 'leo': 5, 'virgo': 6,
        'libra': 7, 'scorpio': 8, 'sagittarius': 9, 'capricorn': 10, 'aquarius': 11, 'pisces': 12
    };
    return map[String(name).trim().toLowerCase()] || 1;
}

function getDignitySymbol(planet, rashi) {
    if (!rashi || !planet) return "";
    const rNum = typeof rashi === 'string' ? rashiNameToNumber(rashi) : rashi;
    const name = planet.trim().toLowerCase();
    
    const rules = {
        'sun': [1, 7],
        'moon': [2, 8],
        'mars': [10, 4],
        'mercury': [6, 12],
        'jupiter': [4, 10],
        'venus': [12, 6],
        'saturn': [7, 1],
        'rahu': [2, 8],
        'ketu': [8, 2]
    };
    
    if (rules[name]) {
        if (rules[name][0] === rNum) return "↑";
        if (rules[name][1] === rNum) return "↓";
    }
    return "";
}

function getPlanetAbbreviation(name) {
    const abbreviations = {
        "Ascendant": "As",
        "Asc": "As",
        "Sun": "Su",
        "Moon": "Mo",
        "Mars": "Ma",
        "Mercury": "Me",
        "Jupiter": "Ju",
        "Venus": "Ve",
        "Saturn": "Sa",
        "Rahu": "Ra",
        "Ketu": "Ke",
        "Bhava Lagna": "BL",
        "Hora Lagna": "HL",
        "Ghati Lagna": "GL",
        "Sree Lagna": "SL",
        "Varnada Lagna": "VL",
        "Pranapada Lagna": "PPL",
        "Pranapada": "PP",
        "Indu Lagna": "IL",
        "Vighati Lagna": "VGL",
        "Gulika": "Gk",
        "Mandi": "Md",
        "Dhuma": "Dh",
        "Vyatipata": "Vy",
        "Parivesha": "Pa",
        "Indrachapa": "In",
        "Upaketu": "Up",
        "Kaala": "Ka",
        "Mrityu": "Mr",
        "Artha Prahara": "AP",
        "Yama Ghantaka": "YG"
    };
    return abbreviations[name] || name;
}

const RASHI_SHORT_NAMES = [
    "", "Ar", "Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Cp", "Aq", "Pi"
];

function formatAdjustedTime() {
    if (!state.calculatedDatetime) return "--:--:--";
    const dt = new Date(state.calculatedDatetime);
    if (isNaN(dt.getTime())) return state.calculatedDatetime.replace("T", " ");
    return dt.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ", " +
        dt.toLocaleDateString([], { month: 'short', day: 'numeric', year: 'numeric' });
}

function birthLabel() {
    if (!state.baseBirth) return "Birth data unavailable";
    const b = state.baseBirth;
    const place = b.place ? ` · ${b.place}` : "";
    const tz = b.timezone ? ` · ${b.timezone}` : "";
    const latLon = ` · Lat: ${Number(b.latitude).toFixed(4)}°N, Lon: ${Number(b.longitude).toFixed(4)}°E`;
    return `${state.calculatedDatetime.replace("T", " ")}${tz}${place}${latLon}`;
}

// Validate configuration form inputs
function validateForm() {
    return els.form.reportValidity();
}

// Assemble Birth Info dict from form fields
function getFormBirthData() {
    const dateStr = els.inputDate.value;
    const timeStr = els.inputTime.value;
    const parts = dateStr.split("-");
    const timeParts = timeStr.split(":");

    return {
        year: Number(parts[0]),
        month: Number(parts[1]),
        day: Number(parts[2]),
        hour: Number(timeParts[0]),
        minute: Number(timeParts[1]),
        second: timeParts[2] ? Number(timeParts[2]) : 0,
        timezone: els.inputTimezone.value.trim(),
        latitude: Number(els.inputLatitude.value),
        longitude: Number(els.inputLongitude.value),
        altitude: Number(els.inputAltitude.value),
        place: els.inputPlace.value.trim()
    };
}

// Initial config load on startup
async function loadBaseConfig() {
    setStatus("Connecting");
    try {
        const response = await fetch("/api/config");
        if (!response.ok) throw new Error("Backend response error");
        const payload = await response.json();

        state.name = payload.name;
        state.ayanamsa = payload.ayanamsa;
        state.calendarType = payload.calendar_type;
        state.baseBirth = payload.birth;

        // Set UI Profile indicators
        els.currentProfileName.textContent = state.name;

        // Populate form
        els.inputName.value = state.name;
        els.inputAyanamsa.value = state.ayanamsa;
        els.inputCalendarType.value = state.calendarType;

        const b = payload.birth;
        els.inputDate.value = `${b.year}-${String(b.month).padStart(2, '0')}-${String(b.day).padStart(2, '0')}`;
        els.inputTime.value = `${String(b.hour).padStart(2, '0')}:${String(b.minute).padStart(2, '0')}:${String(b.second || 0).padStart(2, '0')}`;
        els.inputLatitude.value = b.latitude;
        els.inputLongitude.value = b.longitude;
        els.inputAltitude.value = b.altitude || 110;
        els.inputPlace.value = b.place || "";
        els.inputTimezone.value = b.timezone;

        markFormClean();

        // Once config is loaded, fetch charts
        await fetchCharts();
    } catch (error) {
        console.error("Failed to load base config:", error);
        setStatus("Error", false);
        els.birthMeta.textContent = "Error: Could not connect to API server.";
    }
}

// Save config form to config.py
async function saveConfigToBackend() {
    if (!validateForm()) return;

    setStatus("Saving Config");
    try {
        const birth = getFormBirthData();
        const payload = {
            birth: birth,
            name: els.inputName.value.trim(),
            ayanamsa: els.inputAyanamsa.value,
            calendar_type: els.inputCalendarType.value
        };

        const response = await fetch("/api/config", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(payload),
        });

        if (!response.ok) throw new Error("Save error");

        state.name = payload.name;
        state.ayanamsa = payload.ayanamsa;
        state.calendarType = payload.calendar_type;
        state.baseBirth = birth;
        els.currentProfileName.textContent = state.name;

        markFormClean();

        // Reload charts to align with saved base birth
        await fetchCharts();
    } catch (error) {
        console.error("Save config failed:", error);
        setStatus("Error");
        alert("Unable to save settings to config.py: " + error.message);
    }
}

// Fetch charts from backend (base birth with 0 offset)
async function fetchCharts() {
    setStatus("Loading Charts");
    try {
        const response = await fetch("/api/charts");
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const payload = await response.json();

        state.charts = payload.charts || [];
        state.baseBirth = payload.base_birth || null;
        state.calculatedDatetime = payload.calculated_datetime || "";
        state.offsetMinutes = payload.offset_minutes || 0;

        if (!state.activeKey && state.charts.length) {
            state.activeKey = "D1";
        }

        applyFilter();
        setStatus("Ready", true);
    } catch (error) {
        console.error("Failed to load charts:", error);
        setStatus("Error");
    }
}

// Load recalculated charts using form inputs and current time offset
async function loadRecalculatedCharts() {
    setStatus("Recalculating");
    try {
        const birth = getFormBirthData();
        const payload = {
            birth: birth,
            ayanamsa: els.inputAyanamsa.value,
            offset_minutes: state.offsetMinutes
        };

        const response = await fetch("/api/recalculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();

        state.charts = data.charts || [];
        state.calculatedDatetime = data.calculated_datetime || "";
        state.offsetMinutes = data.offset_minutes || 0;

        applyFilter();
        setStatus("Ready", true);
    } catch (error) {
        console.error("Recalculation failed:", error);
        setStatus("Error");
        alert("Unable to recalculate: " + error.message);
    }
}

// Increment/decrement birth time offset
function adjustTimeOffset(minutes) {
    state.offsetMinutes += minutes;
    loadRecalculatedCharts();
}

// Apply Divisional/Special filters
function applyFilter() {
    state.filteredCharts = state.charts.filter((chart) => {
        return state.filter === "all" || chart.type === state.filter;
    });

    if (!state.filteredCharts.some((chart) => chart.key === state.activeKey)) {
        state.activeKey = state.filteredCharts[0]?.key || "";
    }

    renderSelector();
    renderActiveChart();
}

// Render chart select options
function renderSelector() {
    const btn = els.chartSelect.querySelector("button");
    els.chartSelect.innerHTML = "";
    if (btn) {
        els.chartSelect.append(btn);
    }
    for (const chart of state.filteredCharts) {
        const option = document.createElement("option");
        option.value = chart.key;
        const title = chart.data?.chart || chart.key;
        option.textContent = chart.type === "divisional" ? `${title}` : title;
        option.selected = chart.key === state.activeKey;
        els.chartSelect.append(option);
    }
    els.chartCount.textContent = `${state.filteredCharts.length} charts loaded`;
}

// Get active chart object
function activeChart() {
    return state.charts.find((chart) => chart.key === state.activeKey);
}

// Flatten planetary positions from houses list
function flattenPositions(chart) {
    const rows = [];
    for (const house of chart?.data?.houses || []) {
        for (const pos of house.planetary_positions || []) {
            rows.push({
                ...pos,
                house: house.house,
                rashi: house.rashi || house.cusp_sign || "",
            });
        }
    }
    return rows;
}

// Matches search query
function matchesSearch(pos) {
    if (!state.search) return false;
    return String(pos.planet || "").toLowerCase().includes(state.search);
}

// Render Active Chart in all visualizations
function renderActiveChart() {
    const chart = activeChart();
    els.offsetLabel.textContent = formatOffset(state.offsetMinutes);
    els.birthMeta.textContent = birthLabel();

    if (!chart) {
        els.chartTitle.textContent = "No chart";
        els.chartSubTitle.textContent = "";
        els.chartGrid.innerHTML = "";
        els.positionsTable.innerHTML = "";
        els.northIndianContainer.innerHTML = "<p class='empty'>No data available</p>";
        els.yogasGrid.innerHTML = "<p class='empty'>No yogas available</p>";
        return;
    }

    const data = chart.data;
    els.adjustedTimeLabel.textContent = formatAdjustedTime();
    els.chartTitle.textContent = data.chart || chart.key;
    els.chartSubTitle.textContent = `${data.system || "Parashari"} · Ayanamsa: ${data.ayanamsa || "True Lahiri"} · Source: ${data.source || ""}`;

    // Render sub views based on tabs
    if (state.activeTab === "north-indian") {
        renderNorthIndianSVG(data);
    } else if (state.activeTab === "cards-grid") {
        renderGrid(data);
    } else if (state.activeTab === "positions-table") {
        renderTable(flattenPositions(chart));
    } else if (state.activeTab === "yogas-list") {
        renderYogas();
    }

    renderSummary(chart);
}

// -----------------------------------------------------------------------------
// North Indian SVG Chart Renderer (Diamond Style)
// -----------------------------------------------------------------------------
function renderNorthIndianSVG(data) {
    els.northIndianContainer.innerHTML = "";

    const width = 500;
    const height = 500;

    // Find Ascendant Rashi number to offset house rashis
    const houses = data.houses || [];
    const ascHouse = houses.find(h => h.house === 1);
    const ascRashiNum = ascHouse ? rashiNameToNumber(ascHouse.rashi) : 1;

    let svgContent = `<svg viewBox="0 0 ${width} ${height}" xmlns="http://www.w3.org/2000/svg">
    <!-- Chart Background -->
    <rect class="bg-rect" x="10" y="10" width="480" height="480" />
    <rect x="10" y="10" width="480" height="480" fill="none" stroke="#d4af37" stroke-width="2" />`;

    // Coordinate definitions for the 12 houses (clockwise vertices)
    // cx, cy = centroid for planets text block
    // rx, ry = inward corner for Rashi sign number
    // hx, hy = outer base for House label (e.g. H1)
    const housesMeta = [
        { house: 1,  pts: "250,10 130,130 250,250 370,130",   cx: 250, cy: 125, rx: 250, ry: 228, hx: 250, hy: 25  },
        { house: 2,  pts: "10,10 130,130 250,10",            cx: 130, cy: 60,  rx: 130, ry: 110, hx: 130, hy: 25  },
        { house: 3,  pts: "10,10 130,130 10,250",            cx: 60,  cy: 130, rx: 110, ry: 130, hx: 25,  hy: 130 },
        { house: 4,  pts: "10,250 130,130 250,250 130,370",   cx: 125, cy: 250, rx: 228, ry: 250, hx: 25,  hy: 250 },
        { house: 5,  pts: "10,490 130,370 10,250",            cx: 60,  cy: 370, rx: 110, ry: 370, hx: 25,  hy: 370 },
        { house: 6,  pts: "10,490 130,370 250,490",           cx: 130, cy: 440, rx: 130, ry: 390, hx: 130, hy: 475 },
        { house: 7,  pts: "250,490 130,370 250,250 370,370",  cx: 250, cy: 375, rx: 250, ry: 272, hx: 250, hy: 475 },
        { house: 8,  pts: "490,490 370,370 250,490",          cx: 370, cy: 440, rx: 370, ry: 390, hx: 370, hy: 475 },
        { house: 9,  pts: "490,490 370,370 490,250",          cx: 440, cy: 370, rx: 390, ry: 370, hx: 475, hy: 370 },
        { house: 10, pts: "490,250 370,130 250,250 370,370",  cx: 375, cy: 250, rx: 272, ry: 250, hx: 475, hy: 250 },
        { house: 11, pts: "490,10 370,130 490,250",           cx: 440, cy: 130, rx: 390, ry: 130, hx: 475, hy: 130 },
        { house: 12, pts: "490,10 370,130 250,10",            cx: 370, cy: 60,  rx: 370, ry: 110, hx: 370, hy: 25  }
    ];

    // Render compartments
    housesMeta.forEach(meta => {
        const hData = houses.find(h => h.house === meta.house) || {};
        const rNum = ((ascRashiNum - 1 + (meta.house - 1)) % 12) + 1;
        const planets = hData.planetary_positions || [];

        // Escape quote strings
        const tooltipText = encodeURIComponent(JSON.stringify({
            house: meta.house,
            rashi: hData.rashi || "Unknown",
            planets: planets.map(p => ({
                name: p.planet,
                deg: formatDms(p.degree || p.longitude),
                nak: p.nakshatra || "",
                pada: p.pada || "",
                lord: p.nakshalord || ""
            }))
        }));

        svgContent += `
      <!-- House ${meta.house} Compartment -->
      <polygon class="inner-compartment" points="${meta.pts}" 
               data-tooltip="${tooltipText}" 
               onmouseover="showSvgTooltip(event)" 
               onmouseout="hideSvgTooltip()"/>`;
    });

    // Render Grid Lines
    svgContent += `
    <line class="grid-line" x1="10" y1="10" x2="490" y2="490" />
    <line class="grid-line" x1="490" y1="10" x2="10" y2="490" />
    <line class="grid-line" x1="250" y1="10" x2="490" y2="250" />
    <line class="grid-line" x1="490" y1="250" x2="250" y2="490" />
    <line class="grid-line" x1="250" y1="490" x2="10" y2="250" />
    <line class="grid-line" x1="10" y1="250" x2="250" y2="10" />`;

    // Render Labels & Planets (to overlay lines)
    housesMeta.forEach(meta => {
        const hData = houses.find(h => h.house === meta.house) || {};
        const rNum = ((ascRashiNum - 1 + (meta.house - 1)) % 12) + 1;
        const planets = hData.planetary_positions || [];

        // Draw Rashi Number (Gold, positioned at inward-pointing corner)
        svgContent += `<text class="rashi-number" x="${meta.rx}" y="${meta.ry}">${rNum}</text>`;
        // Draw House Label (Small, e.g. H1, positioned at outer base)
        svgContent += `<text class="house-label" x="${meta.hx}" y="${meta.hy}">H${meta.house}</text>`;

        // Draw Planets text block
        if (planets.length > 0) {
            const isSearchActive = state.search !== "";

            const abbreviatedLabels = planets.map(p => {
                const abbr = getPlanetAbbreviation(p.planet);
                const dignity = getDignitySymbol(p.planet, hData.rashi || "");
                return {
                    text: abbr + dignity + (p.is_retrograde ? "℞" : "") + (p.is_combust ? "☼" : ""),
                    isAsc: p.planet === "Asc",
                    isRetro: p.is_retrograde,
                    isComb: p.is_combust,
                    original: p.planet
                };
            });

            // Group into rows of max 2 planets
            const rows = [];
            for (let i = 0; i < abbreviatedLabels.length; i += 2) {
                rows.push(abbreviatedLabels.slice(i, i + 2));
            }

            let planetRows = "";
            const rowHeight = 14;
            const numRows = rows.length;

            // Calculate startY to vertically center the stack exactly at the centroid cy
            const startY = meta.cy - ((numRows - 1) * rowHeight) / 2;

            rows.forEach((row, rowIdx) => {
                const labelText = row.map(r => r.text).join("\u00A0\u00A0\u00A0\u00A0\u00A0");
                const isMatched = isSearchActive && row.some(r => String(r.original).toLowerCase().includes(state.search));
                const fontStyle = isMatched ? 'font-weight="800" text-decoration="underline" fill="#fff" stroke="#d4af37" stroke-width="0.3"' : '';

                let pClass = "planet-text";
                if (row.some(r => r.isAsc)) pClass += " ascendant";
                else if (row.some(r => r.isRetro)) pClass += " retrograde";
                else if (row.some(r => r.isComb)) pClass += " combust";

                planetRows += `<tspan x="${meta.cx}" dy="${rowIdx === 0 ? 0 : rowHeight}" class="${pClass}" ${fontStyle}>${labelText}</tspan>`;
            });

            svgContent += `<text x="${meta.cx}" y="${startY}" text-anchor="middle" dominant-baseline="central">${planetRows}</text>`;
        }
    });

    svgContent += `</svg>`;
    els.northIndianContainer.innerHTML = svgContent;
}


// -----------------------------------------------------------------------------
// Interactive Tooltip for SVGs
// -----------------------------------------------------------------------------
window.showSvgTooltip = function (evt) {
    const tooltipRaw = evt.target.getAttribute("data-tooltip");
    if (!tooltipRaw) return;

    const data = JSON.parse(decodeURIComponent(tooltipRaw));
    let html = `<strong>House ${data.house} · ${data.rashi} Rashi</strong><br>`;

    if (data.planets.length === 0) {
        html += "<span style='color:#646b93; font-style:italic;'>No planetary bodies</span>";
    } else {
        data.planets.forEach(p => {
            html += `<div style='margin-top: 4px;'>`;
            html += `<span style='color:#d4af37; font-weight:600;'>${p.name}</span>: `;
            html += `${p.deg} in ${p.nak} P${p.pada} (Lord: ${p.lord})`;
            html += `</div>`;
        });
    }

    els.tooltip.innerHTML = html;
    els.tooltip.style.opacity = "1";

    // Set position
    const x = evt.pageX + 15;
    const y = evt.pageY + 15;
    els.tooltip.style.left = `${x}px`;
    els.tooltip.style.top = `${y}px`;

    evt.target.classList.add("active-select");
};

window.hideSvgTooltip = function () {
    els.tooltip.style.opacity = "0";
    document.querySelectorAll(".inner-compartment").forEach(el => {
        el.classList.remove("active-select");
    });
};

// -----------------------------------------------------------------------------
// Cards Grid View Renderer
// -----------------------------------------------------------------------------
function renderGrid(data) {
    els.chartGrid.innerHTML = "";
    const houses = data.houses || [];

    for (const house of houses) {
        const card = document.createElement("article");
        card.className = "house-card";

        const head = document.createElement("div");
        head.className = "house-head";
        head.innerHTML = `
      <span class="house-num">House ${house.house}</span>
      <span class="rashi">${house.rashi || house.cusp_sign || ""}</span>
    `;
        card.append(head);

        const list = document.createElement("div");
        list.className = "planet-list";
        const positions = house.planetary_positions || [];

        if (!positions.length) {
            const empty = document.createElement("div");
            empty.className = "empty";
            empty.textContent = "No planetary bodies";
            list.append(empty);
        }

        for (const pos of positions) {
            const item = document.createElement("div");
            const isMatched = matchesSearch(pos);
            item.className = `planet${isMatched ? " match" : ""}`;

            const dignity = getDignitySymbol(pos.planet, house.rashi || house.cusp_sign || "");
            const rxBadge = pos.is_retrograde ? `<span class="badge rx" title="Retrograde">℞</span>` : "";
            const combustBadge = pos.is_combust ? `<span class="badge combust" title="Combust">☼</span>` : "";
            const dignityBadge = dignity ? `<span class="badge" title="Dignity" style="color: #ccc; border: 1px solid #555;">${dignity}</span>` : "";
            const degreeStr = formatDms(pos.degree || pos.longitude);

            item.innerHTML = `
        <div class="planet-name">
          <span>${pos.planet || ""}</span>
          <span>${degreeStr}</span>
        </div>
        <div class="planet-meta">
          ${pos.nakshatra || ""}${pos.pada ? ` · Pada ${pos.pada}` : ""}${pos.nakshalord ? ` · ${pos.nakshalord}` : ""}
        </div>
        <div class="planet-badges">
          ${dignityBadge}${rxBadge}${combustBadge}
        </div>
      `;
            list.append(item);
        }

        card.append(list);
        els.chartGrid.append(card);
    }
}

// -----------------------------------------------------------------------------
// Planetary Positions Table Renderer
// -----------------------------------------------------------------------------
function renderTable(rows) {
    els.positionsTable.innerHTML = "";
    for (const pos of rows) {
        const tr = document.createElement("tr");
        const isMatched = matchesSearch(pos);
        tr.className = isMatched ? "match-row" : "";

        const dignity = getDignitySymbol(pos.planet, pos.rashi);
        const planetLabel = pos.planet + dignity +
            (pos.is_retrograde ? " <span style='color:#3498db;' title='Retrograde'>℞</span>" : "") +
            (pos.is_combust ? " <span style='color:#f39c12;' title='Combust'>☼</span>" : "");

        tr.innerHTML = `
      <td><strong>${planetLabel}</strong></td>
      <td>House ${pos.house || ""}</td>
      <td>${pos.rashi || ""}</td>
      <td>${formatDms(pos.longitude)}</td>
      <td>${formatDms(pos.degree)}</td>
      <td>${pos.nakshatra || ""}</td>
      <td>Pada ${pos.pada || ""}</td>
      <td>${pos.nakshalord || ""}</td>
    `;
        els.positionsTable.append(tr);
    }
}

// -----------------------------------------------------------------------------
// Yogas Renderer (New Feature)
// -----------------------------------------------------------------------------
function renderYogas() {
    els.yogasGrid.innerHTML = "";
    const chart = activeChart();
    if (!chart || !chart.data || !chart.data.yogas || !chart.data.yogas.length) {
        els.yogasGrid.innerHTML = "<p class='empty'>No active Yogas found for this chart configuration.</p>";
        return;
    }

    const searchQuery = els.yogaSearch.value.trim().toLowerCase();
    const selectedSystem = els.yogaSystemFilter.value;
    const yogas = chart.data.yogas;

    let matchesCount = 0;

    yogas.forEach(yoga => {
        // Apply filters
        const matchesSearch = searchQuery === "" ||
            String(yoga.name).toLowerCase().includes(searchQuery) ||
            String(yoga.rule).toLowerCase().includes(searchQuery) ||
            String(yoga.description).toLowerCase().includes(searchQuery);

        const matchesSystem = selectedSystem === "all" ||
            String(yoga.system).toLowerCase() === selectedSystem.toLowerCase() ||
            (selectedSystem === "Other" && !["Parashari", "Jaimini", "Nadi"].includes(yoga.system));

        if (!matchesSearch || !matchesSystem) return;

        matchesCount++;
        const card = document.createElement("div");
        card.className = "yoga-card";

        // Cancellation details
        let cancellationsHtml = "";
        if (yoga.cancellation_rules && yoga.cancellation_rules.length > 0) {
            cancellationsHtml = `<div class="yoga-cancellations">
        <strong>⚠️ Cancellation Warning:</strong> ${yoga.cancellation_rules.join(" ")}
      </div>`;
        }

        card.innerHTML = `
      <div class="yoga-title">
        <h4>${yoga.name}</h4>
        <span class="system-tag">${yoga.system || "General"}</span>
      </div>
      <div class="yoga-rule">Rule: ${yoga.rule || "No specific rule formula listed."}</div>
      <p class="yoga-description">${yoga.description || ""}</p>
      ${cancellationsHtml}
    `;
        els.yogasGrid.append(card);
    });

    if (matchesCount === 0) {
        els.yogasGrid.innerHTML = "<p class='empty'>No Yogas match the search filters.</p>";
    }
}

// Render Summary Box
function renderSummary(chart) {
    const rows = flattenPositions(chart);
    const occupied = new Set(rows.map((row) => row.house)).size;
    const asc = rows.find((row) => row.planet === "Asc");
    const moon = rows.find((row) => row.planet === "Moon");

    els.chartSummary.innerHTML = `
    <div><span>Total Planets:</span> <strong>${rows.length}</strong></div>
    <div><span>Occupied Houses:</span> <strong>${occupied} / 12</strong></div>
    <div><span>Lagna (Asc):</span> <strong>${asc ? `${asc.rashi} (${formatDms(asc.degree)})` : "N/A"}</strong></div>
    <div><span>Moon (Chandra):</span> <strong>${moon ? `${moon.rashi} (${formatDms(moon.degree)})` : "N/A"}</strong></div>
  `;
}

// Main startup
function init() {
    initEvents();
    loadBaseConfig();
}

document.addEventListener("DOMContentLoaded", init);
