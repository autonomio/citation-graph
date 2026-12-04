const $ = (selector) => document.querySelector(selector);
const number = new Intl.NumberFormat("en");
const compact = new Intl.NumberFormat("en", { notation: "compact", maximumFractionDigits: 2 });
const api = "/api/v1";
const search = $("#search");
const trace = $("#trace");
const rankForm = $("#ranking-form");
let selected = null;
let view = "tiers";
let searchRequest = 0;
let traceRequest = 0;
let rankingRequest = 0;

function element(tag, text, className) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (className) node.className = className;
  return node;
}

async function json(url) {
  const response = await fetch(url);
  const payload = await response.json();
  if (!response.ok) {
    throw new Error(typeof payload.detail === "string" ? payload.detail : "Check the query parameters.");
  }
  return payload;
}

function formURL(path, form) {
  const params = new URLSearchParams();
  for (const [key, value] of new FormData(form)) if (value) params.set(key, value);
  return `${path}?${params}`;
}

function paperURL(paper) {
  return `https://api.semanticscholar.org/CorpusID:${paper.paper_id}`;
}

function row(paper) {
  const button = element("button", "", "row");
  button.type = "button";
  button.dataset.paper = paper.paper_id;
  button.setAttribute("aria-pressed", String(selected?.paper_id === paper.paper_id));
  button.append(
    element("span", paper.title || "Title unavailable", "row-title"),
    element("span", paper.citation_count === null ? "—" : number.format(paper.citation_count), "row-count"),
    element("span", [paper.year || "Year unavailable", ...(paper.fields || []).slice(0, 2)].join(" · "), "row-meta"),
  );
  button.addEventListener("click", () => selectPaper(paper));
  return button;
}

function selectPaper(paper) {
  selected = paper;
  for (const button of $("#results").querySelectorAll("[data-paper]")) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.paper) === paper.paper_id));
  }
  $("#paper-title").textContent = paper.title || "Title unavailable";
  const citations = paper.citation_count === null ? "Citation count unavailable" :
    `${number.format(paper.citation_count)} upstream citations`;
  $("#paper-meta").textContent = `${paper.year || "Year unavailable"} · ${citations} · CorpusID ${paper.paper_id}`;
  $("#record-link").href = paperURL(paper);
  $("#record-link").hidden = false;
  $("#paper-tools").hidden = false;
  runTrace();
}

async function runSearch() {
  const request = ++searchRequest;
  const url = formURL(`${api}/papers`, search);
  $("#results-status").textContent = "Searching…";
  $("#results").setAttribute("aria-busy", "true");
  $("#search-api").href = url;
  try {
    const papers = await json(url);
    if (request !== searchRequest) return;
    $("#results").replaceChildren(...papers.map(row));
    $("#results-status").textContent = papers.length ? `${papers.length} shown · Upstream citations` : "No matching papers";
    if (papers.length) {
      selectPaper(papers[0]);
    } else {
      ++traceRequest;
      selected = null;
      $("#paper-tools").hidden = true;
      $("#record-link").hidden = true;
      $("#paper-title").textContent = "Select a paper to trace its citations.";
      $("#paper-meta").textContent = "";
    }
  } catch (error) {
    if (request === searchRequest) $("#results-status").textContent = error.message;
  } finally {
    if (request === searchRequest) $("#results").removeAttribute("aria-busy");
  }
}

async function runTrace() {
  if (!selected) return;
  const request = ++traceRequest;
  const params = new URLSearchParams({ direction: trace.elements.direction.value });
  if (view === "tiers") {
    params.set("depth", trace.elements.depth.value);
    params.set("chronological", trace.elements.chronological.checked);
    if (trace.elements.before.value) params.set("before", trace.elements.before.value);
  }
  const route = view === "tiers" ? "tiers" : "citations";
  const url = `${api}/papers/${selected.paper_id}/${route}?${params}`;
  $("#tier-chart").replaceChildren();
  $("#neighbors").replaceChildren();
  $("#trace-api").hidden = true;
  $("#trace-status").textContent = view === "tiers" ? "Counting distinct papers…" : "Loading direct links…";
  try {
    const result = await json(url);
    if (request !== traceRequest) return;
    $("#trace-api").href = url;
    $("#trace-api").hidden = false;
    if (view === "tiers") {
      const highest = Math.max(1, ...result.tiers.map((tier) => tier.papers));
      $("#trace-status").textContent = "Distinct papers at each shortest distance";
      $("#tier-chart").replaceChildren(...result.tiers.map((tier) => {
        const item = element("li", "", "bar-row");
        const track = element("span", "", "bar-track");
        track.setAttribute("aria-hidden", "true");
        const bar = element("span", "", "bar");
        bar.style.width = `${100 * tier.papers / highest}%`;
        track.append(bar);
        item.append(element("span", `Tier ${tier.depth}`), track, element("span", number.format(tier.papers), "bar-value"));
        return item;
      }));
    } else {
      $("#trace-status").textContent = result.length ? `${result.length} retained links shown` : "No retained links";
      $("#neighbors").replaceChildren(...result.map(row));
    }
  } catch (error) {
    if (request === traceRequest) $("#trace-status").textContent = error.message;
  }
}

function switchView(next) {
  view = next;
  for (const [id, active] of [["#tab-tiers", view === "tiers"], ["#tab-edges", view === "edges"]]) {
    $(id).classList.toggle("selected", active);
    $(id).setAttribute("aria-pressed", String(active));
  }
  for (const option of document.querySelectorAll(".tier-option")) option.hidden = view !== "tiers";
  $("#tier-chart").hidden = view !== "tiers";
  $("#neighbors").hidden = view !== "edges";
  runTrace();
}

async function runRanking() {
  const request = ++rankingRequest;
  const topic = rankForm.elements.topic.value;
  const depth = rankForm.elements.depth.value;
  $("#ranking-status").textContent = "Loading ranking…";
  try {
    const result = await json(`${api}/rankings/${topic}?depth=${depth}`);
    if (request !== rankingRequest) return;
    $("#ranking-status").textContent = "Score shown as a multiple of the field-year peer benchmark.";
    $("#ranking-results").replaceChildren(...result.papers.map((paper, index) => {
      const item = element("li", "");
      const open = element("button", paper.title, "link");
      open.type = "button";
      open.addEventListener("click", async () => {
        try {
          selectPaper(await json(`${api}/papers/${paper.paper_id}`));
          $("#explore").scrollIntoView();
          $("#tab-tiers").focus({ preventScroll: true });
        } catch (error) {
          $("#ranking-status").textContent = error.message;
        }
      });
      item.append(
        element("span", String(index + 1), "muted"), open,
        element("span", String(paper.year), "muted rank-year"),
        element("span", `${paper.peer_ratio.toFixed(2)}×`, "rank-score"),
      );
      return item;
    }));
  } catch (error) {
    if (request === rankingRequest) $("#ranking-status").textContent = error.message;
  }
}

search.addEventListener("submit", (event) => {
  event.preventDefault();
  runSearch();
});
trace.addEventListener("submit", (event) => {
  event.preventDefault();
  runTrace();
});
rankForm.addEventListener("change", runRanking);
$("#tab-tiers").addEventListener("click", () => switchView("tiers"));
$("#tab-edges").addEventListener("click", () => switchView("edges"));
for (const example of document.querySelectorAll("[data-example]")) {
  example.addEventListener("click", () => {
    search.reset();
    $("#query").value = example.dataset.example;
    runSearch();
  });
}

function theme(value) {
  document.documentElement.dataset.theme = value;
  $("#theme").textContent = value === "dark" ? "Light" : "Dark";
}
theme(localStorage.getItem("citation-graph-theme") === "light" ? "light" : "dark");
$("#theme").addEventListener("click", () => {
  const value = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  theme(value);
  localStorage.setItem("citation-graph-theme", value);
});
$("#copy-mcp").addEventListener("click", async () => {
  const endpoint = new URL("/mcp/", location.origin).href;
  try {
    await navigator.clipboard.writeText(endpoint);
    $("#copy-status").textContent = `Copied ${endpoint}`;
  } catch {
    $("#copy-status").textContent = endpoint;
  }
});
json(`${api}/dataset`).then((summary) => {
  $("#papers-count").textContent = compact.format(summary.kept_papers);
  $("#edges-count").textContent = compact.format(summary.kept_edges);
  $("#release-date").textContent = new Intl.DateTimeFormat("en-GB", {
    dateStyle: "medium", timeZone: "UTC",
  }).format(new Date(summary.release_id));
}).catch(() => {});
runSearch();
runRanking();
