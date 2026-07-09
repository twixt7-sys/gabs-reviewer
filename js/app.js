/**
 * NCM 212 Fluids & Electrolytes Reviewer
 * Multi-view SPA: home · sections · flashcards · quiz · reference
 */
const DATA = "./data";
const STORE_KEY = "ncm212-fe-progress-v1";
const THEME_KEY = "ncm212-fe-theme";

const state = {
  nav: null,
  quizzes: null,
  sectionCache: {},
  view: "home",
  sectionId: null,
  progress: loadProgress(),
};

const $ = (sel, el = document) => el.querySelector(sel);
const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

function loadProgress() {
  try {
    return JSON.parse(localStorage.getItem(STORE_KEY)) || { visited: {}, quizBest: {} };
  } catch {
    return { visited: {}, quizBest: {} };
  }
}
function saveProgress() {
  localStorage.setItem(STORE_KEY, JSON.stringify(state.progress));
  updateProgressUI();
}

function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  localStorage.setItem(THEME_KEY, theme);
}
applyTheme(localStorage.getItem(THEME_KEY) || "light");

async function fetchJSON(path) {
  const res = await fetch(path);
  if (!res.ok) throw new Error(`Failed to load ${path}`);
  return res.json();
}

async function getSection(id) {
  if (state.sectionCache[id]) return state.sectionCache[id];
  const meta = state.nav.sections.find((s) => s.id === id);
  if (!meta) throw new Error("Unknown section");
  const data = await fetchJSON(`${DATA}/${meta.file}`);
  state.sectionCache[id] = data;
  return data;
}

function escapeHTML(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function markVisited(id) {
  state.progress.visited[id] = true;
  saveProgress();
}

function updateProgressUI() {
  const total = state.nav?.sections?.length || 13;
  const done = Object.keys(state.progress.visited).length;
  const pct = Math.round((done / total) * 100);
  const label = $("#progress-label");
  const fill = $("#progress-fill");
  if (label) label.textContent = `${done} / ${total}`;
  if (fill) fill.style.width = `${pct}%`;
}

function setCrumb(text) {
  $("#crumb").textContent = text;
}

function closeSidebar() {
  $("#sidebar").classList.remove("open");
  $("#btn-menu").setAttribute("aria-expanded", "false");
  const bd = $("#backdrop");
  bd.hidden = true;
}

function openSidebar() {
  $("#sidebar").classList.add("open");
  $("#btn-menu").setAttribute("aria-expanded", "true");
  $("#backdrop").hidden = false;
}

function buildNav() {
  const nav = $("#sidebar-nav");
  const sections = state.nav.sections
    .map((s, i) => {
      const n = String(i + 1).padStart(2, "0");
      return `<a class="nav-link" href="#/section/${s.id}" data-id="${s.id}">
        <span class="nav-index">${n}</span>
        <span class="nav-text"><strong>${escapeHTML(s.title)}</strong><span>PDF pp. ${escapeHTML(s.pages)}</span></span>
      </a>`;
    })
    .join("");

  nav.innerHTML = `
    <p class="nav-group-label">Start</p>
    <a class="nav-link" href="#/home" data-id="home">
      <span class="nav-index">⌂</span>
      <span class="nav-text"><strong>Home hub</strong><span>Overview & tools</span></span>
    </a>
    <a class="nav-link" href="#/reference" data-id="reference">
      <span class="nav-index">Σ</span>
      <span class="nav-text"><strong>Quick reference</strong><span>Normals & formulas</span></span>
    </a>
    <a class="nav-link" href="#/flashcards" data-id="flashcards">
      <span class="nav-index">✦</span>
      <span class="nav-text"><strong>Flashcards</strong><span>All sections</span></span>
    </a>
    <a class="nav-link" href="#/quiz" data-id="quiz">
      <span class="nav-index">?</span>
      <span class="nav-text"><strong>Quiz center</strong><span>Section & general</span></span>
    </a>
    <p class="nav-group-label">Lecture sections</p>
    ${sections}
  `;
}

function setActiveNav(id) {
  $$(".nav-link").forEach((a) => {
    a.classList.toggle("active", a.dataset.id === id);
  });
}

/* ─── Visualizations ───────────────────────────────────────── */
function vizBilayer() {
  const makeRow = (flip) =>
    Array.from({ length: 12 }, () =>
      `<div class="phospholipid ${flip ? "flip" : ""}"><div class="head"></div><div class="tail"></div></div>`
    ).join("");
  return `<div class="viz">
    <div class="bilayer">
      <p class="bilayer-label">Extracellular · hydrophilic heads</p>
      <div class="bilayer-row">${makeRow(false)}</div>
      <div class="bilayer-row">${makeRow(true)}</div>
      <p class="bilayer-label">Intracellular · hydrophilic heads</p>
    </div>
    <p class="viz-caption">Phospholipid bilayer — hydrophobic tails face inward; proteins & cell coat not shown.</p>
  </div>`;
}

function vizIO() {
  const intake = [
    ["Oral H₂O", 1000, 1300],
    ["Water in food", 1300, 1300],
    ["Oxidation", 200, 1300],
  ];
  const output = [
    ["Urine", 1500, 1500],
    ["Perspiration", 500, 1500],
    ["Respiration", 300, 1500],
    ["Feces", 200, 1500],
  ];
  const bar = ([label, val, max]) =>
    `<div class="io-item"><span><b>${label}</b><em>${val} mL</em></span><div class="bar"><i style="width:${(val / max) * 100}%"></i></div></div>`;
  return `<div class="viz"><div class="io-bars">
    <div class="io-col"><h4>Intake ~2500 mL</h4>${intake.map(bar).join("")}</div>
    <div class="io-col"><h4>Output ~2500 mL</h4>${output.map(bar).join("")}</div>
  </div><p class="viz-caption">Balance rule: intake ≈ output. Estimate 30 mL/kg IBW.</p></div>`;
}

function vizCompartments() {
  return `<div class="viz"><div class="compartments">
    <div class="comp-icf"><strong>ICF · 40%</strong><span>2/3 of body water · K⁺, Mg⁺⁺, phosphates, proteins</span></div>
    <div class="comp-ecf">
      <strong>ECF · 20%</strong>
      <div class="sub">Interstitial 15% — between cells / lymph</div>
      <div class="sub">Intravascular 5% — plasma</div>
      <div class="sub">Transcellular ~1% — CSF, synovial, etc.</div>
    </div>
  </div><p class="viz-caption">Total body water ≈ 60% of adult body weight.</p></div>`;
}

function vizNakPump() {
  return `<div class="viz"><div class="pump-steps">
    <div class="pump-step"><b>1</b>Bind 3 Na⁺ + ATP</div>
    <div class="pump-step"><b>2</b>ATP split · shape change · Na⁺ out</div>
    <div class="pump-step"><b>3</b>2 K⁺ bind outside</div>
    <div class="pump-step"><b>4</b>Phosphate release · K⁺ in</div>
  </div><p class="viz-caption">Primary active transport — 3 Na⁺ out / 2 K⁺ in per ATP.</p></div>`;
}

function vizRAAS() {
  const nodes = ["↓ BP / FVD", "Renin (JG cells)", "Angiotensinogen → Ang I", "ACE (lungs) → Ang II", "Vasoconstriction + Aldosterone", "↑ BP · ↓ UO · thirst"];
  return `<div class="viz"><div class="raas-flow">
    ${nodes.map((n, i) => `${i ? '<span class="raas-arrow">→</span>' : ""}<span class="raas-node">${n}</span>`).join("")}
  </div><p class="viz-caption">RAAS maintains intravascular volume and blood pressure.</p></div>`;
}

function vizTonicity() {
  return `<div class="viz"><div class="tonicity">
    <div class="tonic-card hypo"><h4>Hypotonic</h4><div class="cell-demo"></div><p>Cell swells · fewer solutes outside</p></div>
    <div class="tonic-card iso"><h4>Isotonic</h4><div class="cell-demo"></div><p>No net shift · same as plasma</p></div>
    <div class="tonic-card hyper"><h4>Hypertonic</h4><div class="cell-demo"></div><p>Cell shrinks · more solutes outside</p></div>
  </div><p class="viz-caption">Match IV tonicity to the type of fluid volume deficit.</p></div>`;
}

function vizGauges() {
  const g = [
    ["g14", "14 · Orange", "240 mL/min"],
    ["g16", "16 · Gray", "180 mL/min"],
    ["g18", "18 · Green", "90 mL/min"],
    ["g20", "20 · Pink", "60 mL/min"],
    ["g22", "22 · Blue", "36 mL/min"],
    ["g24", "24 · Yellow", "20 mL/min"],
    ["g26", "26 · Purple", "13 mL/min"],
  ];
  return `<div class="viz"><div class="gauge-row">
    ${g.map(([c, t, f]) => `<div class="gauge ${c}">${t}<span>${f}</span></div>`).join("")}
  </div><p class="viz-caption">Adult BT often G-18 or G-20. Smaller gauges for neonate/pedia/elderly.</p></div>`;
}

function vizRule9() {
  return `<div class="viz"><div class="rule9">
    <div class="body-sil" aria-hidden="true">
      <svg viewBox="0 0 100 220" fill="none">
        <ellipse cx="50" cy="22" rx="16" ry="18" fill="#1a5c5e"/>
        <rect x="34" y="40" width="32" height="55" rx="8" fill="#0f3d3e"/>
        <rect x="8" y="42" width="24" height="50" rx="8" fill="#c45c26"/>
        <rect x="68" y="42" width="24" height="50" rx="8" fill="#c45c26"/>
        <rect x="34" y="95" width="15" height="70" rx="7" fill="#1a5c5e"/>
        <rect x="51" y="95" width="15" height="70" rx="7" fill="#1a5c5e"/>
        <text x="50" y="28" text-anchor="middle" fill="#fff" font-size="8">9%</text>
        <text x="50" y="72" text-anchor="middle" fill="#fff" font-size="8">18%</text>
        <text x="20" y="70" text-anchor="middle" fill="#fff" font-size="7">9%</text>
        <text x="80" y="70" text-anchor="middle" fill="#fff" font-size="7">9%</text>
        <text x="41" y="135" text-anchor="middle" fill="#fff" font-size="7">18%</text>
        <text x="59" y="135" text-anchor="middle" fill="#fff" font-size="7">18%</text>
      </svg>
    </div>
    <ul class="rule9-list">
      <li>Head <b>9%</b></li>
      <li>Each arm <b>9%</b></li>
      <li>Anterior trunk <b>18%</b></li>
      <li>Posterior trunk <b>18%</b></li>
      <li>Each leg <b>18%</b></li>
      <li>Perineum <b>1%</b></li>
    </ul>
  </div><p class="viz-caption">Adult Rule of Nines for TBSA. Pediatric proportions differ.</p></div>`;
}

function vizABG() {
  return `<div class="viz"><div class="abg-map">
    <div class="abg-cell acid"><h4>Respiratory Acidosis</h4><p>↓ pH · ↑ CO₂ · HCO₃ normal/↑</p></div>
    <div class="abg-cell alk"><h4>Respiratory Alkalosis</h4><p>↑ pH · ↓ CO₂ · HCO₃ normal/↓</p></div>
    <div class="abg-cell acid"><h4>Metabolic Acidosis</h4><p>↓ pH · ↓ HCO₃ · CO₂ normal/↓</p></div>
    <div class="abg-cell alk"><h4>Metabolic Alkalosis</h4><p>↑ pH · ↑ HCO₃ · CO₂ normal/↑</p></div>
  </div><p class="viz-caption">Normals: pH 7.35–7.45 · PaCO₂ 35–45 · HCO₃ 22–26</p></div>`;
}

function vizECG(focus = "all") {
  const all = [
    ["Hypo K", "ST↓ · flat/inv T · U wave"],
    ["Hyper K", "Peaked T · wide QRS · flat P"],
    ["Hypo Ca", "Prolonged ST / QT"],
    ["Hyper Ca", "Short ST · wide T"],
    ["Hypo Mg", "Tall T · ST↓"],
    ["Hyper Mg", "↑ PR · wide QRS"],
  ];
  const map = {
    potassium: all.slice(0, 2),
    calcium: all.slice(2, 4),
    all,
  };
  const items = map[focus] || all;
  return `<div class="viz"><div class="ecg-grid">
    ${items.map(([t, d]) => `<div class="ecg-card"><strong>${t}</strong>${d}</div>`).join("")}
  </div><p class="viz-caption">Memorize paired ECG patterns for exams and bedside recognition.</p></div>`;
}

const VIZ = {
  "viz-bilayer": vizBilayer,
  "viz-io": vizIO,
  "viz-compartments": vizCompartments,
  "viz-nak-pump": vizNakPump,
  "viz-raas": vizRAAS,
  "viz-tonicity": vizTonicity,
  "viz-gauges": vizGauges,
  "viz-rule9": vizRule9,
  "viz-abg": vizABG,
  "viz-ecg": (block) => vizECG(block.focus || "all"),
};

/* ─── Block renderers ──────────────────────────────────────── */
function renderBlock(block) {
  const title = block.title ? `<h3>${escapeHTML(block.title)}</h3>` : "";
  switch (block.type) {
    case "concept":
      return `<section class="block">${title}<p>${escapeHTML(block.body)}</p></section>`;
    case "cards":
      return `<section class="block">${title}<div class="card-grid">
        ${(block.items || [])
          .map(
            (it) => `<article class="card"><p class="term">${escapeHTML(it.term)}</p><p class="def">${escapeHTML(it.def)}</p></article>`
          )
          .join("")}
      </div></section>`;
    case "split":
      return `<section class="block">${title}<div class="split">
        ${(block.columns || [])
          .map(
            (c) => `<div class="split-col"><h4>${escapeHTML(c.heading)}</h4><ul>${(c.points || [])
              .map((p) => `<li>${escapeHTML(p)}</li>`)
              .join("")}</ul></div>`
          )
          .join("")}
      </div></section>`;
    case "list":
      return `<section class="block">${title}<ul class="list-plain">${(block.items || [])
        .map((i) => `<li>${escapeHTML(i)}</li>`)
        .join("")}</ul></section>`;
    case "numbered":
      return `<section class="block">${title}<ol class="list-numbered">${(block.items || [])
        .map((i) => `<li>${escapeHTML(i)}</li>`)
        .join("")}</ol></section>`;
    case "table":
      return `<section class="block">${title}<div class="table-wrap"><table class="data">
        <thead><tr>${(block.headers || []).map((h) => `<th>${escapeHTML(h)}</th>`).join("")}</tr></thead>
        <tbody>${(block.rows || [])
          .map((r) => `<tr>${r.map((c) => `<td>${escapeHTML(c)}</td>`).join("")}</tr>`)
          .join("")}</tbody>
      </table></div>${block.note ? `<p class="table-note">${escapeHTML(block.note)}</p>` : ""}</section>`;
    case "callout":
      return `<section class="block"><div class="callout ${escapeHTML(block.tone || "note")}"><strong>${escapeHTML(
        block.title
      )}</strong><span>${escapeHTML(block.body)}</span></div></section>`;
    case "electrolyte-grid":
      return `<section class="block">${title}<div class="electrolyte-grid">
        ${(block.items || [])
          .map(
            (it) => `<article class="electrolyte-card">
            <h4>${escapeHTML(it.name)}</h4>
            <div class="meta-row"><span class="chip">ECF ${escapeHTML(it.ecf)}</span><span class="chip">ICF ${escapeHTML(
              it.icf
            )}</span></div>
            <p class="label">Functions</p>
            <ul class="list-plain">${(it.functions || []).map((f) => `<li>${escapeHTML(f)}</li>`).join("")}</ul>
            <p class="label" style="margin-top:.5rem">Sources</p>
            <p class="def">${(it.sources || []).map(escapeHTML).join(" · ")}</p>
          </article>`
          )
          .join("")}
      </div></section>`;
    case "complication-grid":
      return `<section class="block">${title}<div class="complication-grid">
        ${(block.items || [])
          .map(
            (it) => `<article class="comp-card">
            <h4>${escapeHTML(it.name)}</h4>
            <p class="label">Signs</p>
            <p class="sx">${(it.sx || []).map(escapeHTML).join(" · ")}</p>
            <p class="label">Management</p>
            <p class="mgmt">${(it.mgmt || []).map(escapeHTML).join(" · ")}</p>
          </article>`
          )
          .join("")}
      </div></section>`;
    default:
      if (VIZ[block.type]) {
        return `<section class="block">${title}${VIZ[block.type](block)}</section>`;
      }
      return "";
  }
}

/* ─── Views ────────────────────────────────────────────────── */
function renderHome() {
  setCrumb("Home · NCM 212 Fluids & Electrolytes");
  setActiveNav("home");
  const cards = state.nav.sections
    .map(
      (s, i) => `<a class="hub-card" href="#/section/${s.id}">
      <p class="num">Section ${String(i + 1).padStart(2, "0")} · pp. ${escapeHTML(s.pages)}</p>
      <h3>${escapeHTML(s.title)}</h3>
      <p>Open full notes, cards, and section quiz.</p>
    </a>`
    )
    .join("");

  $("#main").innerHTML = `
    <section class="hero">
      <h2>${escapeHTML(state.nav.course)}</h2>
      <p>${escapeHTML(state.nav.subtitle)}. Complete lecture coverage with structured pages, flashcards, quizzes, and learning visuals.</p>
      <div class="hero-actions">
        <a class="btn" href="#/section/foundations">Start foundations</a>
        <a class="btn secondary" href="#/quiz">Open quiz center</a>
        <a class="btn secondary" href="#/reference">Quick reference</a>
      </div>
    </section>
    <div class="tool-row">
      <a class="btn secondary" href="#/flashcards">Flashcards</a>
      <a class="btn secondary" href="#/quiz/general">General quiz (80 Q)</a>
      <a class="btn secondary" href="#/section/acid-base">ABG practice</a>
      <a class="btn secondary" href="#/section/burns">Parkland formula</a>
    </div>
    <div class="section-head"><p class="eyebrow">Curriculum map</p><h2>All lecture sections</h2>
      <p>Built from the full NCM 212 F&amp;E PDF (55 pages) — foundations through renal disorders.</p>
    </div>
    <div class="hub-grid">${cards}</div>
  `;
}

function renderReference() {
  setCrumb("Quick reference");
  setActiveNav("reference");
  $("#main").innerHTML = `
    <div class="section-head">
      <p class="eyebrow">Cheat sheet</p>
      <h2>Normals, formulas &amp; must-knows</h2>
      <p>Keep this open while drilling quizzes.</p>
    </div>
    <section class="block"><h3>Serum normals</h3>
      <div class="table-wrap"><table class="data">
        <thead><tr><th>Component</th><th>Range</th></tr></thead>
        <tbody>
          <tr><td>Na⁺</td><td>135–145 mEq/L</td></tr>
          <tr><td>K⁺</td><td>3.5–5.0 mEq/L</td></tr>
          <tr><td>Cl⁻</td><td>98–106 mEq/L</td></tr>
          <tr><td>HCO₃⁻</td><td>22–26 mEq/L</td></tr>
          <tr><td>Ca⁺ (serum table)</td><td>8.5–10.0 / lecture 4.5–5.5 mEq/L</td></tr>
          <tr><td>Mg⁺</td><td>1.3–2.1 mEq/L (1.5–2.5 lecture)</td></tr>
          <tr><td>PO₄</td><td>~1.2–3.0 mEq/L / 2.5–4.5 mg/dL</td></tr>
          <tr><td>Osmolality</td><td>275–295 mOsm/kg</td></tr>
          <tr><td>pH / PaCO₂</td><td>7.35–7.45 / 35–45 mmHg</td></tr>
          <tr><td>CVP</td><td>~2–6 or 8–12 mmHg</td></tr>
        </tbody>
      </table></div>
    </section>
    <section class="block"><h3>Formulas</h3>
      <div class="card-grid">
        <article class="card"><p class="term">Fluid need</p><p class="def">30 mL/kg IBW</p></article>
        <article class="card"><p class="term">Osmolality estimate</p><p class="def">≈ 2 × serum Na⁺</p></article>
        <article class="card"><p class="term">Parkland</p><p class="def">4 mL × %TBSA × kg · ½ in 8h · ½ in 16h</p></article>
        <article class="card"><p class="term">Modified Brooke</p><p class="def">2 mL × kg × %TBSA</p></article>
        <article class="card"><p class="term">Na correction max</p><p class="def">≤ 12 mEq/L in 24 hours</p></article>
        <article class="card"><p class="term">Na/K pump</p><p class="def">3 Na⁺ out · 2 K⁺ in / ATP</p></article>
      </div>
    </section>
    <section class="block"><h3>IV gauge colors</h3>${vizGauges()}</section>
    <section class="block"><h3>Tonicity at a glance</h3>${vizTonicity()}</section>
    <section class="block"><h3>ABG map</h3>${vizABG()}</section>
    <section class="block"><h3>ECG electrolyte map</h3>${vizECG("all")}</section>
  `;
}

async function renderSection(id) {
  const data = await getSection(id);
  const meta = state.nav.sections.find((s) => s.id === id);
  markVisited(id);
  setCrumb(`${meta.title} · pp. ${meta.pages}`);
  setActiveNav(id);

  const objectives = (data.objectives || [])
    .map((o) => `<li>${escapeHTML(o)}</li>`)
    .join("");
  const blocks = (data.blocks || []).map(renderBlock).join("");

  $("#main").innerHTML = `
    <div class="section-head">
      <p class="eyebrow">Section · PDF ${escapeHTML(meta.pages)}</p>
      <h2>${escapeHTML(data.title)}</h2>
      <p>${escapeHTML(data.subtitle || "")}</p>
    </div>
    <div class="section-tools">
      <a class="btn secondary" href="#/quiz/${id}">Section quiz</a>
      <a class="btn secondary" href="#/flashcards/${id}">Section cards</a>
      <a class="btn secondary" href="#/reference">Normals</a>
    </div>
    <ul class="objectives">${objectives}</ul>
    ${blocks}
    <section class="block">
      <h3>Continue</h3>
      <div class="tool-row">
        <a class="btn" href="#/quiz/${id}">Quiz this section</a>
        <a class="btn secondary" href="#/flashcards/${id}">Drill flashcards</a>
        ${nextSectionLink(id)}
      </div>
    </section>
  `;
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function nextSectionLink(id) {
  const idx = state.nav.sections.findIndex((s) => s.id === id);
  const next = state.nav.sections[idx + 1];
  if (!next) return `<a class="btn secondary" href="#/quiz">Go to quiz center</a>`;
  return `<a class="btn secondary" href="#/section/${next.id}">Next: ${escapeHTML(next.title)}</a>`;
}

/* Flashcards */
async function collectCards(sectionId) {
  if (sectionId && sectionId !== "all") {
    const data = await getSection(sectionId);
    return (data.flashcards || []).map((c) => ({ ...c, section: sectionId }));
  }
  const all = [];
  for (const s of state.nav.sections) {
    const data = await getSection(s.id);
    (data.flashcards || []).forEach((c) => all.push({ ...c, section: s.id }));
  }
  return all;
}

async function renderFlashcards(sectionId = "all") {
  setActiveNav("flashcards");
  setCrumb(sectionId === "all" ? "Flashcards · All sections" : `Flashcards · ${sectionId}`);
  const cards = await collectCards(sectionId);
  let i = 0;
  let flipped = false;

  const options = [`<option value="all"${sectionId === "all" ? " selected" : ""}>All sections</option>`]
    .concat(
      state.nav.sections.map(
        (s) => `<option value="${s.id}"${s.id === sectionId ? " selected" : ""}>${escapeHTML(s.title)}</option>`
      )
    )
    .join("");

  const paint = () => {
    const c = cards[i];
    if (!c) {
      $("#flash-stage").innerHTML = `<p>No cards in this set.</p>`;
      return;
    }
    $("#flash-stage").innerHTML = `
      <div class="flash-card ${flipped ? "flipped" : ""}" id="flash-card" role="button" tabindex="0">
        <span class="side-label">${flipped ? "Answer" : "Prompt"} · ${i + 1}/${cards.length}</span>
        <p class="flash-q">${escapeHTML(flipped ? c.a : c.q)}</p>
      </div>
      <div class="flash-controls">
        <button type="button" class="btn secondary" id="flash-prev">Previous</button>
        <button type="button" class="btn secondary" id="flash-flip">Flip</button>
        <button type="button" class="btn" id="flash-next">Next</button>
      </div>`;
    const cardEl = $("#flash-card");
    const flip = () => {
      flipped = !flipped;
      paint();
    };
    cardEl.addEventListener("click", flip);
    cardEl.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        flip();
      }
    });
    $("#flash-flip").onclick = flip;
    $("#flash-prev").onclick = () => {
      i = (i - 1 + cards.length) % cards.length;
      flipped = false;
      paint();
    };
    $("#flash-next").onclick = () => {
      i = (i + 1) % cards.length;
      flipped = false;
      paint();
    };
  };

  $("#main").innerHTML = `
    <div class="section-head">
      <p class="eyebrow">Active recall</p>
      <h2>Flashcards</h2>
      <p>${cards.length} cards · tap card to flip</p>
    </div>
    <section class="block">
      <label for="flash-section" style="font-weight:600;color:var(--brand)">Deck</label>
      <select id="flash-section" style="width:100%;margin:.4rem 0 1rem;padding:.55rem;border-radius:10px;border:1px solid var(--line);background:var(--surface-2)">${options}</select>
      <div class="flash-wrap" id="flash-stage"></div>
    </section>`;
  $("#flash-section").onchange = (e) => {
    location.hash = `#/flashcards/${e.target.value}`;
  };
  paint();
}

/* Quiz */
function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function renderQuizHub() {
  setActiveNav("quiz");
  setCrumb("Quiz center");
  const sectionOpts = state.nav.sections
    .map((s) => `<option value="${s.id}">${escapeHTML(s.title)} (${(state.quizzes.bySection[s.id] || []).length} Q)</option>`)
    .join("");

  $("#main").innerHTML = `
    <div class="section-head">
      <p class="eyebrow">Assessment</p>
      <h2>Quiz center</h2>
      <p>Section drills and a full general bank (${state.quizzes.general.length} questions).</p>
    </div>
    <div class="quiz-setup">
      <label for="quiz-mode">Mode</label>
      <select id="quiz-mode">
        <option value="section">By section</option>
        <option value="general">General (mixed)</option>
        <option value="rapid">Rapid 10 (random)</option>
      </select>
      <label for="quiz-section">Section</label>
      <select id="quiz-section">${sectionOpts}</select>
      <div class="quiz-actions">
        <button type="button" class="btn" id="quiz-start">Start quiz</button>
        <a class="btn secondary" href="#/quiz/general">Jump to general</a>
      </div>
    </div>`;

  const mode = $("#quiz-mode");
  const sec = $("#quiz-section");
  const sync = () => {
    sec.disabled = mode.value !== "section";
  };
  mode.onchange = sync;
  sync();
  $("#quiz-start").onclick = () => {
    if (mode.value === "general") location.hash = "#/quiz/general";
    else if (mode.value === "rapid") location.hash = "#/quiz/rapid";
    else location.hash = `#/quiz/${sec.value}`;
  };
}

function startQuiz(pool, title) {
  const questions = shuffle(pool).map((q) => ({ ...q }));
  let index = 0;
  let score = 0;
  let locked = false;

  const showResult = () => {
    const pct = Math.round((score / questions.length) * 100);
    const key = title;
    const prev = state.progress.quizBest[key] || 0;
    if (pct > prev) {
      state.progress.quizBest[key] = pct;
      saveProgress();
    }
    $("#main").innerHTML = `
      <div class="section-head"><p class="eyebrow">Results</p><h2>${escapeHTML(title)}</h2></div>
      <div class="quiz-result">
        <div class="score-ring" style="--p:${pct}%"><strong>${pct}%</strong></div>
        <p style="text-align:center;color:var(--ink-soft)">${score} / ${questions.length} correct · Best: ${
      state.progress.quizBest[key] || pct
    }%</p>
        <div class="quiz-actions" style="justify-content:center">
          <button type="button" class="btn" id="quiz-retry">Retry</button>
          <a class="btn secondary" href="#/quiz">Quiz hub</a>
          <a class="btn secondary" href="#/home">Home</a>
        </div>
      </div>`;
    $("#quiz-retry").onclick = () => startQuiz(pool, title);
  };

  const paint = () => {
    if (index >= questions.length) return showResult();
    locked = false;
    const q = questions[index];
    setCrumb(`${title} · Q${index + 1}`);
    $("#main").innerHTML = `
      <div class="quiz-panel">
        <div class="quiz-progress"><span>Question ${index + 1} of ${questions.length}</span><span>Score ${score}</span></div>
        <div class="progress-track" style="max-width:none;margin-bottom:1rem"><div class="progress-fill" style="width:${
          (index / questions.length) * 100
        }%"></div></div>
        <h3 class="quiz-q">${escapeHTML(q.q)}</h3>
        <div class="choices" id="choices">
          ${q.choices
            .map(
              (c, i) =>
                `<button type="button" class="choice" data-i="${i}"><strong>${String.fromCharCode(65 + i)}.</strong> ${escapeHTML(
                  c
                )}</button>`
            )
            .join("")}
        </div>
        <div id="explain" hidden class="explain"></div>
        <div class="quiz-actions">
          <button type="button" class="btn" id="quiz-next" disabled>Next</button>
          <a class="btn secondary" href="#/quiz">Exit</a>
        </div>
      </div>`;

    $$(".choice").forEach((btn) => {
      btn.onclick = () => {
        if (locked) return;
        locked = true;
        const chosen = Number(btn.dataset.i);
        $$(".choice").forEach((b) => {
          const i = Number(b.dataset.i);
          if (i === q.answer) b.classList.add("correct");
          if (i === chosen && chosen !== q.answer) b.classList.add("wrong");
          if (i === chosen) b.classList.add("selected");
        });
        if (chosen === q.answer) score += 1;
        const ex = $("#explain");
        ex.hidden = false;
        ex.textContent = q.explain || (chosen === q.answer ? "Correct." : `Answer: ${q.choices[q.answer]}`);
        $("#quiz-next").disabled = false;
      };
    });
    $("#quiz-next").onclick = () => {
      index += 1;
      paint();
    };
  };

  paint();
}

function renderQuiz(routeId) {
  setActiveNav("quiz");
  if (!routeId) return renderQuizHub();
  if (routeId === "general") {
    return startQuiz(state.quizzes.general, "General quiz");
  }
  if (routeId === "rapid") {
    return startQuiz(shuffle(state.quizzes.general).slice(0, 10), "Rapid 10");
  }
  const pool = state.quizzes.bySection[routeId];
  if (!pool) {
    $("#main").innerHTML = `<p>No quiz for this section.</p><a href="#/quiz">Back</a>`;
    return;
  }
  const title = state.nav.sections.find((s) => s.id === routeId)?.title || routeId;
  startQuiz(pool, `${title} quiz`);
}

/* Router */
async function route() {
  closeSidebar();
  const hash = location.hash.replace(/^#\/?/, "") || "home";
  const [view, param] = hash.split("/");
  state.view = view;
  try {
    if (view === "home") renderHome();
    else if (view === "reference") renderReference();
    else if (view === "section" && param) await renderSection(param);
    else if (view === "flashcards") await renderFlashcards(param || "all");
    else if (view === "quiz") renderQuiz(param);
    else renderHome();
  } catch (err) {
    console.error(err);
    $("#main").innerHTML = `<section class="block"><h3>Could not load</h3><p>${escapeHTML(
      err.message
    )}</p><p class="table-note">If you opened the HTML file directly, serve the folder with a local server so JSON can load (e.g. <code>npx serve</code>).</p><a class="btn" href="#/home">Home</a></section>`;
  }
}

async function init() {
  state.nav = await fetchJSON(`${DATA}/nav.json`);
  state.quizzes = await fetchJSON(`${DATA}/quizzes.json`);
  buildNav();
  updateProgressUI();

  $("#btn-menu").onclick = () => {
    const open = !$("#sidebar").classList.contains("open");
    if (open) openSidebar();
    else closeSidebar();
  };
  $("#backdrop").onclick = closeSidebar;
  $("#btn-theme").onclick = () => {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(next);
  };
  $("#btn-progress-reset").onclick = () => {
    if (confirm("Reset visited sections and quiz best scores?")) {
      state.progress = { visited: {}, quizBest: {} };
      saveProgress();
    }
  };

  window.addEventListener("hashchange", route);
  await route();
}

init();
