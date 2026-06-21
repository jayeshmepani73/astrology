const state = {
  charts: [],
  filteredCharts: [],
  activeKey: "",
  filter: "all",
  offsetMinutes: 0,
  search: "",
  baseBirth: null,
  calculatedDatetime: "",
};

const els = {
  status: document.querySelector("#status"),
  birthMeta: document.querySelector("#birthMeta"),
  chartSelect: document.querySelector("#chartSelect"),
  chartTitle: document.querySelector("#chartTitle"),
  chartSubTitle: document.querySelector("#chartSubTitle"),
  chartGrid: document.querySelector("#chartGrid"),
  chartCount: document.querySelector("#chartCount"),
  chartSummary: document.querySelector("#chartSummary"),
  positionsTable: document.querySelector("#positionsTable"),
  offsetLabel: document.querySelector("#offsetLabel"),
  adjustedTimeLabel: document.querySelector("#adjustedTimeLabel"),
  bodySearch: document.querySelector("#bodySearch"),
};

function setStatus(text, ready = false) {
  els.status.textContent = text;
  els.status.classList.toggle("ready", ready);
}

function formatDms(value) {
  if (Array.isArray(value)) {
    const [d, m, s] = value;
    return `${d}° ${m}' ${Number(s).toFixed(2)}"`;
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

function parseCalculatedDatetime() {
  if (!state.calculatedDatetime) return null;
  const normalized = state.calculatedDatetime.replace("T", " ");
  const match = normalized.match(/^(\d{4})-(\d{2})-(\d{2})\s+(\d{2}):(\d{2})(?::(\d{2}))?/);
  if (!match) return null;
  const [, year, month, day, hour, minute, second = "0"] = match;
  return new Date(
    Number(year),
    Number(month) - 1,
    Number(day),
    Number(hour),
    Number(minute),
    Number(second)
  );
}

function formatAdjustedTime() {
  const dt = parseCalculatedDatetime();
  if (!dt) return "--";
  const time = dt.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
  if (!state.baseBirth) return time;
  const sameDate =
    dt.getFullYear() === Number(state.baseBirth.year) &&
    dt.getMonth() + 1 === Number(state.baseBirth.month) &&
    dt.getDate() === Number(state.baseBirth.day);
  if (sameDate) return time;
  return `${time}, ${dt.toLocaleDateString([], { year: "numeric", month: "short", day: "numeric" })}`;
}

function birthLabel() {
  if (!state.baseBirth) return "Birth data unavailable";
  const b = state.baseBirth;
  const place = b.place ? ` · ${b.place}` : "";
  const tz = b.timezone ? ` · ${b.timezone}` : "";
  return `${state.calculatedDatetime.replace("T", " ")}${tz}${place}`;
}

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

function chartLabel(chart) {
  const title = chart.data?.chart || chart.key;
  return chart.type === "divisional" ? `${chart.key} · ${title}` : title;
}

function renderSelector() {
  els.chartSelect.innerHTML = "";
  for (const chart of state.filteredCharts) {
    const option = document.createElement("option");
    option.value = chart.key;
    option.textContent = chartLabel(chart);
    option.selected = chart.key === state.activeKey;
    els.chartSelect.append(option);
  }
  els.chartCount.textContent = `${state.filteredCharts.length} charts`;
}

function activeChart() {
  return state.charts.find((chart) => chart.key === state.activeKey);
}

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

function matchesSearch(pos) {
  if (!state.search) return false;
  return String(pos.planet || "").toLowerCase().includes(state.search);
}

function renderActiveChart() {
  const chart = activeChart();
  els.offsetLabel.textContent = formatOffset(state.offsetMinutes);
  els.birthMeta.textContent = birthLabel();

  if (!chart) {
    els.chartTitle.textContent = "No chart";
    els.chartSubTitle.textContent = "";
    els.chartGrid.innerHTML = "";
    els.positionsTable.innerHTML = "";
    return;
  }

  const data = chart.data;
  els.adjustedTimeLabel.textContent = formatAdjustedTime();
  els.chartTitle.textContent = data.chart || chart.key;
  els.chartSubTitle.textContent = `${data.system || "Chart"} · ${data.ayanamsa || "Ayanamsa"} · ${data.source || ""}`;

  renderGrid(data);
  renderTable(flattenPositions(chart));
  renderSummary(chart);
}

function renderGrid(data) {
  els.chartGrid.innerHTML = "";
  const houses = data.houses || [];
  for (const house of houses) {
    const card = document.createElement("article");
    card.className = "house-card";

    const head = document.createElement("div");
    head.className = "house-head";
    head.innerHTML = `<span class="house-num">H${house.house}</span><span class="rashi">${house.rashi || house.cusp_sign || ""}</span>`;
    card.append(head);

    const list = document.createElement("div");
    list.className = "planet-list";
    const positions = house.planetary_positions || [];
    if (!positions.length) {
      const empty = document.createElement("div");
      empty.className = "empty";
      empty.textContent = "No bodies";
      list.append(empty);
    }

    for (const pos of positions) {
      const item = document.createElement("div");
      item.className = `planet${matchesSearch(pos) ? " match" : ""}`;
      item.innerHTML = `
        <div class="planet-name">
          <span>${pos.planet || ""}</span>
          <span>${formatDms(pos.degree || pos.longitude)}</span>
        </div>
        <div class="planet-meta">
          ${pos.nakshatra || ""}${pos.pada ? ` · Pada ${pos.pada}` : ""}${pos.nakshalord ? ` · ${pos.nakshalord}` : ""}
        </div>
      `;
      list.append(item);
    }

    card.append(list);
    els.chartGrid.append(card);
  }
}

function renderTable(rows) {
  els.positionsTable.innerHTML = "";
  for (const pos of rows) {
    const tr = document.createElement("tr");
    tr.className = matchesSearch(pos) ? "match-row" : "";
    tr.innerHTML = `
      <td>${pos.planet || ""}</td>
      <td>${pos.house || ""}</td>
      <td>${pos.rashi || ""}</td>
      <td>${formatDms(pos.longitude)}</td>
      <td>${formatDms(pos.degree)}</td>
      <td>${pos.nakshatra || ""}</td>
      <td>${pos.pada || ""}</td>
      <td>${pos.nakshalord || ""}</td>
    `;
    els.positionsTable.append(tr);
  }
}

function renderSummary(chart) {
  const rows = flattenPositions(chart);
  const occupied = new Set(rows.map((row) => row.house)).size;
  const asc = rows.find((row) => row.planet === "Asc");
  const moon = rows.find((row) => row.planet === "Moon");
  els.chartSummary.innerHTML = `
    <div><strong>${rows.length}</strong> bodies shown</div>
    <div><strong>${occupied}</strong> houses occupied</div>
    <div>Asc: ${asc ? `${asc.rashi}, ${asc.nakshatra} P${asc.pada}` : "n/a"}</div>
    <div>Moon: ${moon ? `${moon.rashi}, ${moon.nakshatra} P${moon.pada}` : "n/a"}</div>
  `;
}

async function loadCharts(offsetMinutes = 0) {
  setStatus("Loading");
  const url = offsetMinutes === 0 ? "/api/charts" : `/api/recalculate?offset_minutes=${offsetMinutes}`;
  const response = await fetch(url);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const payload = await response.json();
  state.charts = payload.charts || [];
  state.baseBirth = payload.base_birth || null;
  state.calculatedDatetime = payload.calculated_datetime || "";
  state.offsetMinutes = payload.offset_minutes || 0;
  if (!state.activeKey && state.charts.length) state.activeKey = "D1";
  applyFilter();
  setStatus("Ready", true);
}

document.querySelectorAll("[data-filter]").forEach((button) => {
  button.addEventListener("click", () => {
    document.querySelectorAll("[data-filter]").forEach((item) => item.classList.remove("active"));
    button.classList.add("active");
    state.filter = button.dataset.filter;
    applyFilter();
  });
});

document.querySelectorAll("[data-step]").forEach((button) => {
  button.addEventListener("click", async () => {
    const step = Number(button.dataset.step);
    try {
      await loadCharts(state.offsetMinutes + step);
    } catch (error) {
      setStatus("Error");
      console.error(error);
      alert(`Unable to recalculate charts: ${error.message}`);
    }
  });
});

document.querySelector("#resetTime").addEventListener("click", async () => {
  await loadCharts(0);
});

els.chartSelect.addEventListener("change", () => {
  state.activeKey = els.chartSelect.value;
  renderActiveChart();
});

els.bodySearch.addEventListener("input", () => {
  state.search = els.bodySearch.value.trim().toLowerCase();
  renderActiveChart();
});

loadCharts().catch((error) => {
  setStatus("Error");
  console.error(error);
  els.birthMeta.textContent = error.message;
});
