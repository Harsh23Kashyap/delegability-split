import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";
import { readPrefs, writePrefs } from "./prefs";

type Survey = "personal" | "expert";
interface Pair { ours: string; paper: string }
interface Factor { key: string; name: string; claim: string; personal: Pair; expert: Pair }
interface Claim { id: string; text: string; display_values: string[]; label: string; evidence: string[] }
type Data = Omit<StudyData, "claims"> & { factors: Factor[]; claims: Claim[]; verdict: string };
interface Prefs { factor: string; survey: Survey | "both"; compare: string }

const PREFS_KEY = "delegability-bench";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const fig = (s: string) => `<span class="num">${esc(s)}</span>`;

function render(data: Data): void {
  const claims = new Map(data.claims.map((c) => [c.id, c]));
  const v = (id: string, i: number) => fig(claims.get(id)!.display_values[i]);
  const raw = (id: string, i: number) => claims.get(id)!.display_values[i];
  const factors = data.factors;
  const ma = factors[0];
  const prefs = readPrefs<Prefs>(PREFS_KEY, { factor: ma.key, survey: "both", compare: "" });
  if (!factors.some((f) => f.key === prefs.factor)) prefs.factor = ma.key;
  if (!["personal", "expert", "both"].includes(prefs.survey)) prefs.survey = "both";
  if (!factors.some((f) => f.key === prefs.compare) || prefs.compare === prefs.factor) prefs.compare = "";

  app.innerHTML = `
  <section class="lead" aria-labelledby="q">
    <div class="lead-text">
      <h1 id="q">Among people rating the same task, does machine ability still track how much they would hand to AI?</h1>
      <p class="paper-line">The paper asked survey respondents how far they would delegate a task to AI and found that two trust components, the machine's ability and its alignment with the person's values, tracked the answer most closely, while social skills and creativity correlated negatively with it.</p>
      <h2 class="setting">Within-task split on the ${v("C1", 0)}-task cohort</h2>
      <p class="finding">Within each task, machine ability still correlates ${v("C1", 3)} with the delegation level and social skills ${v("C1", 4)}, over ${v("C1", 1)} personal and ${v("C1", 2)} expert responses. The gap D is ${v("C2", 0)}, with a ${v("C2", 1)} interval of ${v("C2", 2)} to ${v("C2", 3)} from ${v("C2", 4)} task resamples. Its lower bound clears the preset ${v("C2", 5)} target.</p>
      <p class="control">Control: shuffling the label among responses to the same task ${v("C3", 0)} times never reached the observed D, a permutation p of ${v("C3", 1)}.</p>
      <p><a class="action" href="#bench">Compare a factor with the paper</a></p>
    </div>
    <aside class="saved" aria-labelledby="saved-h">
      <h2 id="saved-h">Saved case: machine ability, personal survey</h2>
      <dl class="pair-list">
        <dt><span class="mark ring" aria-hidden="true"></span><span>Paper, all ${v("C12", 0)} tasks</span></dt><dd>${fig(ma.personal.paper)}</dd>
        <dt><span class="mark dot" aria-hidden="true"></span><span>Ours, ${v("C1", 0)}-task cohort</span></dt><dd>${fig(ma.personal.ours)}</dd>
      </dl>
      <p class="note">Pearson correlation of the factor with the delegation level, one point per response (claim C8).</p>
    </aside>
  </section>

  <section id="bench" class="bench" aria-labelledby="bench-h">
    <h2 id="bench-h">Factor bench: Table 2 values on the ${v("C1", 0)}-task cohort against the paper's ${v("C12", 0)} tasks</h2>
    <p class="sub">Pick a framework factor and a survey. A ring marks the paper's value, a filled dot ours. Add a second factor to compare.</p>
    <form class="controls" id="controls">
      <fieldset>
        <legend>Factor</legend>
        <div class="chips">${factors.map((f) => `<label class="chip" data-factor="${f.key}"><input type="radio" name="factor" value="${f.key}"${f.key === prefs.factor ? " checked" : ""}><span>${esc(f.name)}</span></label>`).join("")}</div>
      </fieldset>
      <fieldset>
        <legend>Survey</legend>
        <div class="chips">${(["both", "personal", "expert"] as const).map((s) => `<label class="chip" data-survey="${s}"><input type="radio" name="survey" value="${s}"${s === prefs.survey ? " checked" : ""}><span>${s === "both" ? "Both surveys" : s[0].toUpperCase() + s.slice(1)}</span></label>`).join("")}</div>
      </fieldset>
      <div class="compare-field">
        <label for="compare">Compare with</label>
        <select id="compare"><option value="">None</option>${factors.map((f) => `<option value="${f.key}">${esc(f.name)}</option>`).join("")}</select>
      </div>
    </form>
    <p id="readout" class="readout" aria-live="polite"></p>
    <div class="scroll-region" role="region" aria-label="Correlation chart" tabindex="0"><svg id="chart" role="img" aria-labelledby="chart-title"></svg></div>
    <div class="scroll-region" role="region" aria-label="Values in the chart, as a table" tabindex="0"><table class="values">
      <caption>Values in the chart</caption>
      <thead><tr><th scope="col">Factor</th><th scope="col">Survey</th><th scope="col">Paper, all tasks</th><th scope="col">Ours, cohort</th><th scope="col">Claim</th></tr></thead>
      <tbody id="rows"></tbody>
    </table></div>
    <div class="bench-actions">
      <div class="play" id="playbox">
        <button type="button" id="play">Step through the factors</button>
        <button type="button" id="pause">Pause</button>
        <button type="button" id="reset">Reset</button>
        <span id="playstate" class="playstate">paused</span>
      </div>
      <button type="button" id="export" class="primary">Export this comparison</button>
    </div>
    <h3 class="evidence-h">Evidence for the selected factor</h3>
    <div id="evidence" class="evidence"></div>
  </section>

  <section class="more" aria-label="Details">
    <details id="paper"><summary>The paper: what it set out to do and how</summary>
      <p>Lubars and Tan proposed four factors behind the choice to delegate a task to AI: motivation, difficulty, risk and trust. Each factor has components, for example social skills and creativity under difficulty, and machine ability, process and value alignment under trust.</p>
      <p>They surveyed Mechanical Turk workers on ${v("C12", 0)} tasks. Each person rated one task on every component and chose a delegation level from human only to AI only. A personal survey asked about doing the task oneself, an expert survey about an expert doing it. Table 2 reports the Pearson correlation of each component with the level, Machine ability and value alignment have the largest positive values in both surveys, and social skills and creativity are negative in both.</p>
    </details>
    <details id="extension"><summary>Our extension: within-task split on the ${v("C1", 0)}-task cohort</summary>
      <p>Table 2 pools all responses, so a factor can correlate with delegation only because some tasks score high on both. We split each correlation into a within-task part, people rating the same task, and a between-task part, task means. The preset endpoint D is the within-task r of machine ability minus the absolute within-task r of social skills.</p>
      <p>${esc(claims.get("C2")!.text)}</p>
      <p>${esc(claims.get("C4")!.text)} ${esc(claims.get("C5")!.text)}</p>
    </details>
    <details id="repro"><summary>Reproduction: Table 2 on the ${v("C1", 0)}-task cohort against the paper's ${v("C12", 0)} tasks</summary>
      <p>${esc(claims.get("C8")!.text)}</p>
      <p>${esc(claims.get("C9")!.text)}</p>
      <p>The cohort holds ${v("C1", 0)} of the paper's ${v("C12", 0)} tasks, so these are close but not identical settings. ${esc(claims.get("C11")!.text)}</p>
    </details>
    <details id="alpha"><summary>Agreement on the label: Krippendorff alpha on the ${v("C1", 0)}-task cohort</summary>
      <p>${esc(claims.get("C10")!.text)} The paper's values come from all tasks, so this is a difference in task set and possibly in alpha level, not a test of the paper.</p>
    </details>
    <details id="checks"><summary>Checks on the result: validation and clean rerun</summary>
      <p>${esc(claims.get("C6")!.text)}</p>
      <p>${esc(claims.get("C7")!.text)} The rerun used the same environment, so it shows determinism, not independence from it.</p>
    </details>
    <details id="limits"><summary>Methods and limits</summary>
      <p>Correlations are Pearson r on individual responses, with the paper's label coding. The interval is a bootstrap over tasks. The control shuffles the label within each task, which keeps every task mean.</p>
      <p>Each respondent rated one task, so within-task variation mixes a person's general trust in AI with that person's reading of the task. The result covers the released survey data from US Mechanical Turk workers and the ${v("C1", 0)}-task cohort only. ${esc(claims.get("C12")!.text)}</p>
    </details>
    <details id="claims"><summary>Evidence: every claim on this page with its label</summary>
      <ol class="claim-list">${data.claims.map((c) => `<li><span class="cid">${c.id}</span> ${esc(c.text)} <span class="label">${esc(c.label)}</span></li>`).join("")}</ol>
    </details>
    <details id="sources"><summary>Sources and licences</summary>
      <ul>
        <li>Paper: <a href="https://arxiv.org/abs/1902.03245">arXiv 1902.03245</a>, version 2, arXiv non-exclusive distribution licence.</li>
        <li>Survey data: <a href="https://github.com/delegability/data">github.com/delegability/data</a>. The repository has no licence file, so the raw responses are not copied here; this page carries only derived statistics.</li>
        <li>Design review method: unslop by Damir Sokolovsky, CC BY 4.0.</li>
      </ul>
    </details>
  </section>`;

  const chart = app.querySelector<SVGSVGElement>("#chart")!;
  const rowsBody = app.querySelector<HTMLElement>("#rows")!;
  const readout = app.querySelector<HTMLElement>("#readout")!;
  const evidence = app.querySelector<HTMLElement>("#evidence")!;
  const compare = app.querySelector<HTMLSelectElement>("#compare")!;
  const playstate = app.querySelector<HTMLElement>("#playstate")!;
  compare.value = prefs.compare;

  const byKey = (k: string) => factors.find((f) => f.key === k)!;
  const surveys = (): Survey[] => (prefs.survey === "both" ? ["personal", "expert"] : [prefs.survey]);
  const selected = (): Factor[] => [byKey(prefs.factor), ...(prefs.compare ? [byKey(prefs.compare)] : [])];

  function draw(): void {
    const rows = selected().flatMap((f, fi) => surveys().map((s) => ({ f, s, fi })));
    const box = chart.parentElement!.clientWidth;
    const W = Math.round(Math.min(704, Math.max(280, box || 640)));
    const narrow = W < 520;
    const left = narrow ? 16 : 168, right = narrow ? 24 : 40, rowH = narrow ? 68 : 44, top = narrow ? 8 : 16;
    const H = top + rows.length * rowH + 36;
    const lo = -0.5, hi = 0.7;
    const x = (r: number) => left + ((r - lo) / (hi - lo)) * (W - left - right);
    const ticks = [-0.4, 0, 0.4];
    const tickText = (t: number) => String(t);
    const parts: string[] = [`<title id="chart-title">Correlation with the delegation level: paper ring and our dot for ${esc(selected().map((f) => f.name).join(" and "))}</title>`];
    for (const t of ticks) parts.push(`<line class="${t === 0 ? "zero" : "grid"}" x1="${x(t)}" x2="${x(t)}" y1="${top - 8}" y2="${H - 28}"/><text class="tick" x="${x(t)}" y="${H - 10}" text-anchor="middle">${tickText(t)}</text>`);
    rows.forEach(({ f, s, fi }, i) => {
      const y = top + i * rowH + (narrow ? 40 : rowH / 2);
      const labelX = 0, labelY = narrow ? y - 24 : y + 5, valY = narrow ? y + 22 : y - 12;
      const p = parseFloat(f[s].paper), o = parseFloat(f[s].ours);
      const cls = fi === 0 ? "main" : "second";
      parts.push(`<g data-row="${f.key}-${s}" class="${cls}"><text class="rowlabel" x="${labelX}" y="${labelY}">${esc(f.name)}, ${s}</text>` +
        `<line class="link" x1="${x(p)}" x2="${x(o)}" y1="${y}" y2="${y}"/>` +
        `<circle class="ring" cx="${x(p)}" cy="${y}" r="7"/><circle class="dot" cx="${x(o)}" cy="${y}" r="6"/>` +
        `<text class="val" x="${x(o)}" y="${valY}" text-anchor="middle">${esc(f[s].ours)}</text></g>`);
    });
    chart.setAttribute("viewBox", `0 0 ${W} ${H}`);
    chart.innerHTML = parts.join("");
    rowsBody.innerHTML = rows.map(({ f, s }) => `<tr><td>${esc(f.name)}</td><td>${s}</td><td>${fig(f[s].paper)}</td><td>${fig(f[s].ours)}</td><td>${f.claim}</td></tr>`).join("");
    const first = byKey(prefs.factor);
    readout.innerHTML = surveys().map((s) => `${esc(first.name)}, ${s} survey: ours ${fig(first[s].ours)} on the ${v("C1", 0)}-task cohort, paper ${fig(first[s].paper)} on all ${v("C12", 0)} tasks.`).join(" ");
    const cids = [...new Set(selected().map((f) => f.claim))];
    evidence.innerHTML = cids.map((id) => {
      const c = claims.get(id)!;
      return `<p><span class="cid">${c.id}</span> ${esc(c.text)}</p><p class="label-line">Label: ${esc(c.label)}. Source: ${c.evidence.map((e) => `<code>${esc(e)}</code>`).join(", ")}</p>`;
    }).join("");
    app.querySelectorAll<HTMLOptionElement>("#compare option").forEach((o) => { o.disabled = o.value === prefs.factor; });
  }

  function save(): void { writePrefs(PREFS_KEY, prefs); draw(); }

  let lastWidth = chart.parentElement!.clientWidth;
  new ResizeObserver(() => {
    const w = chart.parentElement!.clientWidth;
    if (w !== lastWidth) { lastWidth = w; draw(); }
  }).observe(chart.parentElement!);

  app.querySelector("#controls")!.addEventListener("change", (e) => {
    const t = e.target as HTMLInputElement | HTMLSelectElement;
    if (t.name === "factor") { prefs.factor = t.value; if (prefs.compare === t.value) { prefs.compare = ""; compare.value = ""; } }
    else if (t.name === "survey") prefs.survey = t.value as Prefs["survey"];
    else if (t.id === "compare") prefs.compare = t.value;
    save();
  });

  const playback = new Playback(factors.length, 1600, (i) => {
    prefs.factor = factors[i].key;
    if (prefs.compare === prefs.factor) { prefs.compare = ""; compare.value = ""; }
    app.querySelector<HTMLInputElement>(`input[name=factor][value=${factors[i].key}]`)!.checked = true;
    save();
  }, (s) => { playstate.textContent = s; });
  const playbox = app.querySelector<HTMLElement>("#playbox")!;
  const syncMotion = () => { playbox.hidden = reducedMotion.matches; };
  syncMotion();
  reducedMotion.addEventListener("change", syncMotion);
  app.querySelector("#play")!.addEventListener("click", () => playback.play());
  app.querySelector("#pause")!.addEventListener("click", () => playback.pause());
  app.querySelector("#reset")!.addEventListener("click", () => playback.reset());

  app.querySelector("#export")!.addEventListener("click", () => {
    const fs = selected();
    const payload = {
      kind: "factor-comparison", survey: prefs.survey,
      factors: fs.map((f) => ({ key: f.key, name: f.name, claim: f.claim, ...Object.fromEntries(surveys().map((s) => [s, f[s]])) })),
      settings: { ours: `${raw("C1", 0)}-task cohort`, paper: `all ${raw("C12", 0)} tasks` },
    };
    downloadJson("delegability-factor-comparison.json", payload, data as unknown as StudyData, [...new Set(fs.map((f) => f.claim))]);
  });

  draw();
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  status.hidden = false;
  errorBox.hidden = true;
  try {
    const data = (await loadData()) as unknown as Data;
    if (!Array.isArray(data.factors) || data.factors.length === 0) throw new Error("unexpected data shape");
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
