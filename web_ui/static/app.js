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
    statusLabel: document.getElementById("statusLabel"),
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
    // Accessible tab switcher with roving tabindex and arrow-key navigation.
    els.tabButtons.forEach((button, index) => {
        button.tabIndex = button.classList.contains("active") ? 0 : -1;

        button.addEventListener("click", () => activateChartTab(button));
        button.addEventListener("keydown", event => {
            const keys = ["ArrowLeft", "ArrowRight", "Home", "End"];
            if (!keys.includes(event.key)) return;

            event.preventDefault();
            let nextIndex = index;
            if (event.key === "ArrowLeft") nextIndex = (index - 1 + els.tabButtons.length) % els.tabButtons.length;
            if (event.key === "ArrowRight") nextIndex = (index + 1) % els.tabButtons.length;
            if (event.key === "Home") nextIndex = 0;
            if (event.key === "End") nextIndex = els.tabButtons.length - 1;

            activateChartTab(els.tabButtons[nextIndex], true);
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


function activateChartTab(button, focusTab = false) {
    const targetTab = button.dataset.tab;
    state.activeTab = targetTab;

    els.tabButtons.forEach(tabButton => {
        const isActive = tabButton === button;
        tabButton.classList.toggle("active", isActive);
        tabButton.setAttribute("aria-selected", String(isActive));
        tabButton.tabIndex = isActive ? 0 : -1;
    });

    els.tabPanels.forEach(panel => {
        const isActive = panel.id === `panel${capitalizeTab(targetTab)}`;
        panel.classList.toggle("active", isActive);
        panel.hidden = !isActive;
    });

    if (focusTab) button.focus();
    renderActiveChart();
}

// Helper: Capitalize tab name for panel ID mapping
function capitalizeTab(name) {
    return name.split('-').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join('');
}

// Set application status without replacing the semantic status indicator markup.
function setStatus(text, ready = false) {
    const normalized = String(text || "").trim().toLowerCase();
    const statusState = ready ? "ready" : normalized.includes("error") ? "error" : "busy";

    els.status.dataset.state = statusState;
    els.status.classList.toggle("ready", statusState === "ready");
    els.status.classList.toggle("error", statusState === "error");
    els.status.setAttribute("aria-busy", statusState === "busy" ? "true" : "false");

    if (els.statusLabel) {
        els.statusLabel.textContent = text;
    }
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

function canonicalBodyName(value) {
    return String(value || "").trim().toLowerCase();
}

const COMBUST_SYMBOL = "✹";
const COMBUSTIBLE_BODIES = new Set(["moon", "mars", "mercury", "jupiter", "venus", "saturn"]);
const RETROGRADE_BODIES = new Set(["mars", "mercury", "jupiter", "venus", "saturn", "rahu", "ketu"]);

function isAscendantBody(name) {
    return ["asc", "ascendant"].includes(canonicalBodyName(name));
}

function isCombustBody(position) {
    const name = canonicalBodyName(position?.planet);
    // The Sun is the source of combustion and is never itself marked combust.
    return Boolean(position?.is_combust) && COMBUSTIBLE_BODIES.has(name);
}

function isRetrogradeBody(position) {
    const name = canonicalBodyName(position?.planet);
    return Boolean(position?.is_retrograde) && RETROGRADE_BODIES.has(name);
}

function escapeHtml(value) {
    const entities = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    };
    return String(value ?? "").replace(/[&<>"']/g, character => entities[character]);
}

function getDignityState(planet, rashi) {
    if (typeof planet === "object" && planet !== null) {
        if (planet.is_exalted) {
            return { type: "exalted", symbol: "↑", label: "Exalted" };
        }
        if (planet.is_debilitated) {
            return { type: "debilitated", symbol: "↓", label: "Debilitated" };
        }
        return null;
    }

    if (!rashi || !planet) return null;
    const rNum = typeof rashi === "string" ? rashiNameToNumber(rashi) : Number(rashi);
    const name = canonicalBodyName(planet);

    const rules = {
        sun: [1, 7],
        moon: [2, 8],
        mars: [10, 4],
        mercury: [6, 12],
        jupiter: [4, 10],
        venus: [12, 6],
        saturn: [7, 1],
        rahu: [2, 8],
        ketu: [8, 2]
    };

    if (!rules[name]) return null;
    if (rules[name][0] === rNum) {
        return { type: "exalted", symbol: "↑", label: "Exalted" };
    }
    if (rules[name][1] === rNum) {
        return { type: "debilitated", symbol: "↓", label: "Debilitated" };
    }
    return null;
}

function getDignitySymbol(planet, rashi) {
    return getDignityState(planet, rashi)?.symbol || "";
}

function renderDignityHtml(planet, rashi) {
    const dignity = typeof planet === "object"
        ? getDignityState(planet)
        : getDignityState(planet, rashi);
    if (!dignity) return "";

    const tag = dignity.type === "exalted" ? "sup" : "sub";
    return `<${tag} class="dignity-mark ${dignity.type}" title="${dignity.label}" aria-label="${dignity.label}">${dignity.symbol}</${tag}>`;
}

function renderSvgPlanetToken(position, rashi, isMatched = false) {
    const bodyName = position?.planet || "";
    const classes = ["planet-token"];
    if (isAscendantBody(bodyName)) classes.push("ascendant");
    if (isMatched) classes.push("search-match");

    const dignity = getDignityState(position) || getDignityState(bodyName, rashi);
    const parts = [
        `<tspan class="${classes.join(" ")}">${escapeHtml(getPlanetAbbreviation(bodyName))}</tspan>`
    ];

    if (dignity) {
        parts.push(`<tspan class="dignity-symbol ${dignity.type}" baseline-shift="${dignity.type === "exalted" ? "super" : "sub"}">${dignity.symbol}</tspan>`);
    }
    if (isRetrogradeBody(position)) {
        parts.push('<tspan class="state-marker retrograde">℞</tspan>');
    }
    if (isCombustBody(position)) {
        parts.push(`<tspan class="state-marker combust">${COMBUST_SYMBOL}</tspan>`);
    }

    return parts.join("");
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
        { house: 1, pts: "250,10 130,130 250,250 370,130", cx: 250, cy: 125, rx: 250, ry: 228, hx: 250, hy: 25 },
        { house: 2, pts: "10,10 130,130 250,10", cx: 130, cy: 60, rx: 130, ry: 110, hx: 130, hy: 25 },
        { house: 3, pts: "10,10 130,130 10,250", cx: 60, cy: 130, rx: 110, ry: 130, hx: 25, hy: 130 },
        { house: 4, pts: "10,250 130,130 250,250 130,370", cx: 125, cy: 250, rx: 228, ry: 250, hx: 25, hy: 250 },
        { house: 5, pts: "10,490 130,370 10,250", cx: 60, cy: 370, rx: 110, ry: 370, hx: 25, hy: 370 },
        { house: 6, pts: "10,490 130,370 250,490", cx: 130, cy: 440, rx: 130, ry: 390, hx: 130, hy: 475 },
        { house: 7, pts: "250,490 130,370 250,250 370,370", cx: 250, cy: 375, rx: 250, ry: 272, hx: 250, hy: 475 },
        { house: 8, pts: "490,490 370,370 250,490", cx: 370, cy: 440, rx: 370, ry: 390, hx: 370, hy: 475 },
        { house: 9, pts: "490,490 370,370 490,250", cx: 440, cy: 370, rx: 390, ry: 370, hx: 475, hy: 370 },
        { house: 10, pts: "490,250 370,130 250,250 370,370", cx: 375, cy: 250, rx: 272, ry: 250, hx: 475, hy: 250 },
        { house: 11, pts: "490,10 370,130 490,250", cx: 440, cy: 130, rx: 390, ry: 130, hx: 475, hy: 130 },
        { house: 12, pts: "490,10 370,130 250,10", cx: 370, cy: 60, rx: 370, ry: 110, hx: 370, hy: 25 }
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
                lord: p.nakshalord || "",
                retrograde: isRetrogradeBody(p),
                combust: isCombustBody(p),
                dignity: getDignityState(p)
            }))
        }));

        svgContent += `
      <!-- House ${meta.house} Compartment -->
      <polygon class="inner-compartment" points="${meta.pts}"
               data-tooltip="${tooltipText}"
               tabindex="0"
               role="button"
               aria-label="House ${meta.house}, ${escapeHtml(hData.rashi || "Unknown")} Rashi"/>`;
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

            // Keep every body independently styled. This prevents a row containing
            // the Ascendant from incorrectly turning Rahu or another planet green.
            const rows = [];
            for (let i = 0; i < planets.length; i += 2) {
                rows.push(planets.slice(i, i + 2));
            }

            let planetRows = "";
            const rowHeight = 14;
            const numRows = rows.length;

            // Calculate startY to vertically center the stack exactly at the centroid cy.
            const startY = meta.cy - ((numRows - 1) * rowHeight) / 2;

            rows.forEach((row, rowIdx) => {
                const rowMarkup = row.map(position => {
                    const isMatched = isSearchActive && canonicalBodyName(position.planet).includes(state.search);
                    return renderSvgPlanetToken(position, hData.rashi || "", isMatched);
                }).join('<tspan class="planet-gap">&#160;&#160;&#160;&#160;</tspan>');

                planetRows += `<tspan x="${meta.cx}" dy="${rowIdx === 0 ? 0 : rowHeight}" class="planet-row">${rowMarkup}</tspan>`;
            });

            svgContent += `<text class="planet-text" x="${meta.cx}" y="${startY}" text-anchor="middle" dominant-baseline="central">${planetRows}</text>`;
        }
    });

    svgContent += `</svg>`;
    els.northIndianContainer.innerHTML = svgContent;
    bindNorthIndianChartInteractions();
}


// -----------------------------------------------------------------------------
// Interactive Tooltip for SVGs
// -----------------------------------------------------------------------------
function positionSvgTooltip(clientX, clientY) {
    const offset = 14;
    const viewportPadding = 12;
    const tooltipRect = els.tooltip.getBoundingClientRect();

    let x = clientX + offset;
    let y = clientY + offset;

    if (x + tooltipRect.width > window.innerWidth - viewportPadding) {
        x = Math.max(viewportPadding, clientX - tooltipRect.width - offset);
    }
    if (y + tooltipRect.height > window.innerHeight - viewportPadding) {
        y = Math.max(viewportPadding, clientY - tooltipRect.height - offset);
    }

    els.tooltip.style.setProperty("--tooltip-x", `${x}px`);
    els.tooltip.style.setProperty("--tooltip-y", `${y}px`);
}

function showSvgTooltip(evt) {
    const target = evt.target;
    const tooltipRaw = target?.getAttribute("data-tooltip");
    if (!tooltipRaw) return;

    const data = JSON.parse(decodeURIComponent(tooltipRaw));
    let html = `<strong>House ${escapeHtml(data.house)} · ${escapeHtml(data.rashi)} Rashi</strong>`;

    if (data.planets.length === 0) {
        html += '<span class="tooltip-empty">No planetary bodies</span>';
    } else {
        html += '<div class="tooltip-planets">';
        data.planets.forEach(planet => {
            const dignity = planet.dignity;
            const dignityMarkup = dignity
                ? `<${dignity.type === "exalted" ? "sup" : "sub"} class="dignity-mark ${dignity.type}" title="${dignity.label}">${dignity.symbol}</${dignity.type === "exalted" ? "sup" : "sub"}>`
                : "";
            const retrogradeMarkup = planet.retrograde ? '<span class="tooltip-state retrograde">℞</span>' : "";
            const combustMarkup = planet.combust ? `<span class="tooltip-state combust">${COMBUST_SYMBOL}</span>` : "";

            html += '<div class="tooltip-planet">';
            html += `<span class="tooltip-planet-name">${escapeHtml(planet.name)}${dignityMarkup}${retrogradeMarkup}${combustMarkup}</span>`;
            html += `<span>${escapeHtml(planet.deg)} in ${escapeHtml(planet.nak)} P${escapeHtml(planet.pada)} (Lord: ${escapeHtml(planet.lord)})</span>`;
            html += '</div>';
        });
        html += '</div>';
    }

    els.tooltip.innerHTML = html;
    els.tooltip.classList.add("is-visible");
    els.tooltip.setAttribute("aria-hidden", "false");
    target.classList.add("active-select");
    positionSvgTooltip(evt.clientX, evt.clientY);
}

function moveSvgTooltip(evt) {
    if (els.tooltip.classList.contains("is-visible")) {
        positionSvgTooltip(evt.clientX, evt.clientY);
    }
}

function hideSvgTooltip() {
    els.tooltip.classList.remove("is-visible");
    els.tooltip.setAttribute("aria-hidden", "true");
    els.northIndianContainer.querySelectorAll(".inner-compartment.active-select").forEach(element => {
        element.classList.remove("active-select");
    });
}

function bindNorthIndianChartInteractions() {
    els.northIndianContainer.querySelectorAll(".inner-compartment").forEach(compartment => {
        compartment.addEventListener("pointerenter", showSvgTooltip);
        compartment.addEventListener("pointermove", moveSvgTooltip);
        compartment.addEventListener("pointerleave", hideSvgTooltip);
        compartment.addEventListener("focus", event => {
            const rect = event.target.getBoundingClientRect();
            showSvgTooltip({
                target: event.target,
                clientX: rect.left + rect.width / 2,
                clientY: rect.top + rect.height / 2
            });
        });
        compartment.addEventListener("blur", hideSvgTooltip);
        compartment.addEventListener("keydown", event => {
            if (event.key === "Escape") {
                hideSvgTooltip();
                event.target.blur();
            }
        });
    });
}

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

            const rashi = house.rashi || house.cusp_sign || "";
            const rxBadge = isRetrogradeBody(pos)
                ? '<span class="badge rx" title="Retrograde"><span class="state-glyph">℞</span> Retrograde</span>'
                : "";
            const combustBadge = isCombustBody(pos)
                ? `<span class="badge combust" title="Combust"><span class="state-glyph combust-glyph">${COMBUST_SYMBOL}</span> Combust</span>`
                : "";
            const degreeStr = formatDms(pos.degree || pos.longitude);
            const ascendantClass = isAscendantBody(pos.planet) ? " ascendant" : "";

            item.innerHTML = `
        <div class="planet-name${ascendantClass}">
          <span class="planet-identity">${escapeHtml(pos.planet || "")}${renderDignityHtml(pos, rashi)}</span>
          <span>${escapeHtml(degreeStr)}</span>
        </div>
        <div class="planet-meta">
          ${escapeHtml(pos.nakshatra || "")}${pos.pada ? ` · Pada ${escapeHtml(pos.pada)}` : ""}${pos.nakshalord ? ` · ${escapeHtml(pos.nakshalord)}` : ""}
        </div>
        ${(rxBadge || combustBadge) ? `<div class="planet-badges">${rxBadge}${combustBadge}</div>` : ""}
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

        const retrogradeMarkup = isRetrogradeBody(pos)
            ? '<span class="table-state retrograde" title="Retrograde">℞</span>'
            : "";
        const combustMarkup = isCombustBody(pos)
            ? `<span class="table-state combust" title="Combust">${COMBUST_SYMBOL}</span>`
            : "";
        const ascendantClass = isAscendantBody(pos.planet) ? " ascendant" : "";
        const planetLabel = `${escapeHtml(pos.planet)}${renderDignityHtml(pos, pos.rashi)}${retrogradeMarkup}${combustMarkup}`;

        tr.innerHTML = `
      <td><strong class="table-planet${ascendantClass}">${planetLabel}</strong></td>
      <td>House ${escapeHtml(pos.house || "")}</td>
      <td>${escapeHtml(pos.rashi || "")}</td>
      <td>${escapeHtml(formatDms(pos.longitude))}</td>
      <td>${escapeHtml(formatDms(pos.degree))}</td>
      <td>${escapeHtml(pos.nakshatra || "")}</td>
      <td>Pada ${escapeHtml(pos.pada || "")}</td>
      <td>${escapeHtml(pos.nakshalord || "")}</td>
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
        <strong>Cancellation warning:</strong> ${escapeHtml(yoga.cancellation_rules.join(" "))}
      </div>`;
        }

        card.innerHTML = `
      <div class="yoga-title">
        <h4>${escapeHtml(yoga.name)}</h4>
        <span class="system-tag">${escapeHtml(yoga.system || "General")}</span>
      </div>
      <div class="yoga-rule">Rule: ${escapeHtml(yoga.rule || "No specific rule formula listed.")}</div>
      <p class="yoga-description">${escapeHtml(yoga.description || "")}</p>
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
    <div><span>Bodies &amp; points:</span> <strong>${rows.length}</strong></div>
    <div><span>Occupied houses:</span> <strong>${occupied} / 12</strong></div>
    <div><span>Lagna (Asc):</span> <strong>${asc ? `${escapeHtml(asc.rashi)} (${escapeHtml(formatDms(asc.degree))})` : "N/A"}</strong></div>
    <div><span>Moon (Chandra):</span> <strong>${moon ? `${escapeHtml(moon.rashi)} (${escapeHtml(formatDms(moon.degree))})` : "N/A"}</strong></div>
  `;
}

// Main startup
function init() {
    initEvents();
    loadBaseConfig();
}

document.addEventListener("DOMContentLoaded", init);
