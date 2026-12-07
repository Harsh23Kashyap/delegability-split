(function(){const t=document.createElement("link").relList;if(t&&t.supports&&t.supports("modulepreload"))return;for(const r of document.querySelectorAll('link[rel="modulepreload"]'))h(r);new MutationObserver(r=>{for(const l of r)if(l.type==="childList")for(const a of l.addedNodes)a.tagName==="LINK"&&a.rel==="modulepreload"&&h(a)}).observe(document,{childList:!0,subtree:!0});function s(r){const l={};return r.integrity&&(l.integrity=r.integrity),r.referrerPolicy&&(l.referrerPolicy=r.referrerPolicy),r.crossOrigin==="use-credentials"?l.credentials="include":r.crossOrigin==="anonymous"?l.credentials="omit":l.credentials="same-origin",l}function h(r){if(r.ep)return;r.ep=!0;const l=s(r);fetch(r.href,l)}})();async function oe(){const i=await fetch(new URL("data.json",document.baseURI),{cache:"no-store"});if(!i.ok)throw new Error(`HTTP ${i.status}`);const t=await i.json();if(t.schema!==1||!Array.isArray(t.claims))throw new Error("unexpected data shape");return t}function re(i,t,s,h){const r={schema:1,package_version:s.package_version,data_sha256:s.data_sha256,claim_ids:h,exported_at:new Date().toISOString(),...t},l=new Blob([JSON.stringify(r,null,1)],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(l),a.download=i,a.click(),URL.revokeObjectURL(a.href)}const O=window.matchMedia("(prefers-reduced-motion: reduce)");class ie{constructor(t,s,h,r){this.steps=t,this.intervalMs=s,this.onStep=h,this.onState=r,document.addEventListener("visibilitychange",()=>{document.hidden&&this.pause()})}steps;intervalMs;onStep;onState;timer;step=0;play(){if(O.matches){this.jump(this.steps-1);return}this.timer===void 0&&(this.onState("playing"),this.timer=window.setInterval(()=>{if(this.step>=this.steps-1){this.stop("done");return}this.jump(this.step+1)},this.intervalMs))}pause(){this.timer!==void 0&&this.stop("paused")}reset(){this.stop("paused"),this.jump(0)}jump(t){this.step=Math.max(0,Math.min(t,this.steps-1)),this.onStep(this.step)}stop(t){window.clearInterval(this.timer),this.timer=void 0,this.onState(t)}}function ne(i,t){try{const s=localStorage.getItem(i);if(!s)return t;const h=JSON.parse(s);return typeof h=="object"&&h!==null?{...t,...h}:t}catch{return t}}function le(i,t){try{localStorage.setItem(i,JSON.stringify(t))}catch{}}const U="delegability-bench",f=document.querySelector("#status"),W=document.querySelector("#error"),d=document.querySelector("#app"),n=i=>i.replace(/[&<>"]/g,t=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[t]),b=i=>`<span class="num">${n(i)}</span>`;function ce(i){const t=new Map(i.claims.map(e=>[e.id,e])),s=(e,c)=>b(t.get(e).display_values[c]),h=(e,c)=>t.get(e).display_values[c],r=i.factors,l=r[0],a=ne(U,{factor:l.key,survey:"both",compare:""});r.some(e=>e.key===a.factor)||(a.factor=l.key),["personal","expert","both"].includes(a.survey)||(a.survey="both"),(!r.some(e=>e.key===a.compare)||a.compare===a.factor)&&(a.compare=""),d.innerHTML=`
  <section class="lead" aria-labelledby="q">
    <div class="lead-text">
      <h1 id="q">Among people rating the same task, does machine ability still track how much they would hand to AI?</h1>
      <p class="paper-line">The paper asked survey respondents how far they would delegate a task to AI and found that two trust components, the machine's ability and its alignment with the person's values, tracked the answer most closely, while social skills and creativity correlated negatively with it.</p>
      <h2 class="setting">Within-task split on the ${s("C1",0)}-task cohort</h2>
      <p class="finding">Within each task, machine ability still correlates ${s("C1",3)} with the delegation level and social skills ${s("C1",4)}, over ${s("C1",1)} personal and ${s("C1",2)} expert responses. The gap D is ${s("C2",0)}, with a ${s("C2",1)} interval of ${s("C2",2)} to ${s("C2",3)} from ${s("C2",4)} task resamples. Its lower bound clears the preset ${s("C2",5)} target.</p>
      <p class="control">Control: shuffling the label among responses to the same task ${s("C3",0)} times never reached the observed D, a permutation p of ${s("C3",1)}.</p>
      <p><a class="action" href="#bench">Compare a factor with the paper</a></p>
    </div>
    <aside class="saved" aria-labelledby="saved-h">
      <h2 id="saved-h">Saved case: machine ability, personal survey</h2>
      <dl class="pair-list">
        <dt><span class="mark ring" aria-hidden="true"></span><span>Paper, all ${s("C12",0)} tasks</span></dt><dd>${b(l.personal.paper)}</dd>
        <dt><span class="mark dot" aria-hidden="true"></span><span>Ours, ${s("C1",0)}-task cohort</span></dt><dd>${b(l.personal.ours)}</dd>
      </dl>
      <p class="note">Pearson correlation of the factor with the delegation level, one point per response (claim C8).</p>
    </aside>
  </section>

  <section id="bench" class="bench" aria-labelledby="bench-h">
    <h2 id="bench-h">Factor bench: Table 2 values on the ${s("C1",0)}-task cohort against the paper's ${s("C12",0)} tasks</h2>
    <p class="sub">Pick a framework factor and a survey. A ring marks the paper's value, a filled dot ours. Add a second factor to compare.</p>
    <form class="controls" id="controls">
      <fieldset>
        <legend>Factor</legend>
        <div class="chips">${r.map(e=>`<label class="chip" data-factor="${e.key}"><input type="radio" name="factor" value="${e.key}"${e.key===a.factor?" checked":""}><span>${n(e.name)}</span></label>`).join("")}</div>
      </fieldset>
      <fieldset>
        <legend>Survey</legend>
        <div class="chips">${["both","personal","expert"].map(e=>`<label class="chip" data-survey="${e}"><input type="radio" name="survey" value="${e}"${e===a.survey?" checked":""}><span>${e==="both"?"Both surveys":e[0].toUpperCase()+e.slice(1)}</span></label>`).join("")}</div>
      </fieldset>
      <div class="compare-field">
        <label for="compare">Compare with</label>
        <select id="compare"><option value="">None</option>${r.map(e=>`<option value="${e.key}">${n(e.name)}</option>`).join("")}</select>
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
      <p>They surveyed Mechanical Turk workers on ${s("C12",0)} tasks. Each person rated one task on every component and chose a delegation level from human only to AI only. A personal survey asked about doing the task oneself, an expert survey about an expert doing it. Table 2 reports the Pearson correlation of each component with the level, Machine ability and value alignment have the largest positive values in both surveys, and social skills and creativity are negative in both.</p>
    </details>
    <details id="extension"><summary>Our extension: within-task split on the ${s("C1",0)}-task cohort</summary>
      <p>Table 2 pools all responses, so a factor can correlate with delegation only because some tasks score high on both. We split each correlation into a within-task part, people rating the same task, and a between-task part, task means. The preset endpoint D is the within-task r of machine ability minus the absolute within-task r of social skills.</p>
      <p>${n(t.get("C2").text)}</p>
      <p>${n(t.get("C4").text)} ${n(t.get("C5").text)}</p>
    </details>
    <details id="repro"><summary>Reproduction: Table 2 on the ${s("C1",0)}-task cohort against the paper's ${s("C12",0)} tasks</summary>
      <p>${n(t.get("C8").text)}</p>
      <p>${n(t.get("C9").text)}</p>
      <p>The cohort holds ${s("C1",0)} of the paper's ${s("C12",0)} tasks, so these are close but not identical settings. ${n(t.get("C11").text)}</p>
    </details>
    <details id="alpha"><summary>Agreement on the label: Krippendorff alpha on the ${s("C1",0)}-task cohort</summary>
      <p>${n(t.get("C10").text)} The paper's values come from all tasks, so this is a difference in task set and possibly in alpha level, not a test of the paper.</p>
    </details>
    <details id="checks"><summary>Checks on the result: validation and clean rerun</summary>
      <p>${n(t.get("C6").text)}</p>
      <p>${n(t.get("C7").text)} The rerun used the same environment, so it shows determinism, not independence from it.</p>
    </details>
    <details id="limits"><summary>Methods and limits</summary>
      <p>Correlations are Pearson r on individual responses, with the paper's label coding. The interval is a bootstrap over tasks. The control shuffles the label within each task, which keeps every task mean.</p>
      <p>Each respondent rated one task, so within-task variation mixes a person's general trust in AI with that person's reading of the task. The result covers the released survey data from US Mechanical Turk workers and the ${s("C1",0)}-task cohort only. ${n(t.get("C12").text)}</p>
    </details>
    <details id="claims"><summary>Evidence: every claim on this page with its label</summary>
      <ol class="claim-list">${i.claims.map(e=>`<li><span class="cid">${e.id}</span> ${n(e.text)} <span class="label">${n(e.label)}</span></li>`).join("")}</ol>
    </details>
    <details id="sources"><summary>Sources and licences</summary>
      <ul>
        <li>Paper: <a href="https://arxiv.org/abs/1902.03245">arXiv 1902.03245</a>, version 2, arXiv non-exclusive distribution licence.</li>
        <li>Survey data: <a href="https://github.com/delegability/data">github.com/delegability/data</a>. The repository has no licence file, so the raw responses are not copied here; this page carries only derived statistics.</li>
        <li>Design review method: unslop by Damir Sokolovsky, CC BY 4.0.</li>
      </ul>
    </details>
  </section>`;const g=d.querySelector("#chart"),N=d.querySelector("#rows"),B=d.querySelector("#readout"),J=d.querySelector("#evidence"),w=d.querySelector("#compare"),K=d.querySelector("#playstate");w.value=a.compare;const x=e=>r.find(c=>c.key===e),C=()=>a.survey==="both"?["personal","expert"]:[a.survey],k=()=>[x(a.factor),...a.compare?[x(a.compare)]:[]];function S(){const e=k().flatMap((o,p)=>C().map($=>({f:o,s:$,fi:p}))),c=g.parentElement.clientWidth,u=Math.round(Math.min(704,Math.max(280,c||640))),m=u<520,_=m?16:168,X=m?24:40,T=m?68:44,L=m?8:16,M=L+e.length*T+36,D=-.5,z=.7,y=o=>_+(o-D)/(z-D)*(u-_-X),V=[-.4,0,.4],G=o=>String(o),j=[`<title id="chart-title">Correlation with the delegation level: paper ring and our dot for ${n(k().map(o=>o.name).join(" and "))}</title>`];for(const o of V)j.push(`<line class="${o===0?"zero":"grid"}" x1="${y(o)}" x2="${y(o)}" y1="${L-8}" y2="${M-28}"/><text class="tick" x="${y(o)}" y="${M-10}" text-anchor="middle">${G(o)}</text>`);e.forEach(({f:o,s:p,fi:$},Z)=>{const v=L+Z*T+(m?40:T/2),ee=0,te=m?v-24:v+5,ae=m?v+22:v-12,H=parseFloat(o[p].paper),A=parseFloat(o[p].ours),se=$===0?"main":"second";j.push(`<g data-row="${o.key}-${p}" class="${se}"><text class="rowlabel" x="${ee}" y="${te}">${n(o.name)}, ${p}</text><line class="link" x1="${y(H)}" x2="${y(A)}" y1="${v}" y2="${v}"/><circle class="ring" cx="${y(H)}" cy="${v}" r="7"/><circle class="dot" cx="${y(A)}" cy="${v}" r="6"/><text class="val" x="${y(A)}" y="${ae}" text-anchor="middle">${n(o[p].ours)}</text></g>`)}),g.setAttribute("viewBox",`0 0 ${u} ${M}`),g.innerHTML=j.join(""),N.innerHTML=e.map(({f:o,s:p})=>`<tr><td>${n(o.name)}</td><td>${p}</td><td>${b(o[p].paper)}</td><td>${b(o[p].ours)}</td><td>${o.claim}</td></tr>`).join("");const q=x(a.factor);B.innerHTML=C().map(o=>`${n(q.name)}, ${o} survey: ours ${b(q[o].ours)} on the ${s("C1",0)}-task cohort, paper ${b(q[o].paper)} on all ${s("C12",0)} tasks.`).join(" ");const Q=[...new Set(k().map(o=>o.claim))];J.innerHTML=Q.map(o=>{const p=t.get(o);return`<p><span class="cid">${p.id}</span> ${n(p.text)}</p><p class="label-line">Label: ${n(p.label)}. Source: ${p.evidence.map($=>`<code>${n($)}</code>`).join(", ")}</p>`}).join(""),d.querySelectorAll("#compare option").forEach(o=>{o.disabled=o.value===a.factor})}function P(){le(U,a),S()}let I=g.parentElement.clientWidth;new ResizeObserver(()=>{const e=g.parentElement.clientWidth;e!==I&&(I=e,S())}).observe(g.parentElement),d.querySelector("#controls").addEventListener("change",e=>{const c=e.target;c.name==="factor"?(a.factor=c.value,a.compare===c.value&&(a.compare="",w.value="")):c.name==="survey"?a.survey=c.value:c.id==="compare"&&(a.compare=c.value),P()});const E=new ie(r.length,1600,e=>{a.factor=r[e].key,a.compare===a.factor&&(a.compare="",w.value=""),d.querySelector(`input[name=factor][value=${r[e].key}]`).checked=!0,P()},e=>{K.textContent=e}),Y=d.querySelector("#playbox"),R=()=>{Y.hidden=O.matches};R(),O.addEventListener("change",R),d.querySelector("#play").addEventListener("click",()=>E.play()),d.querySelector("#pause").addEventListener("click",()=>E.pause()),d.querySelector("#reset").addEventListener("click",()=>E.reset()),d.querySelector("#export").addEventListener("click",()=>{const e=k(),c={kind:"factor-comparison",survey:a.survey,factors:e.map(u=>({key:u.key,name:u.name,claim:u.claim,...Object.fromEntries(C().map(m=>[m,u[m]]))})),settings:{ours:`${h("C1",0)}-task cohort`,paper:`all ${h("C12",0)} tasks`}};re("delegability-factor-comparison.json",c,i,[...new Set(e.map(u=>u.claim))])}),S()}async function F(){f.setAttribute("aria-busy","true"),f.textContent="Loading saved results",f.hidden=!1,W.hidden=!0;try{const i=await oe();if(!Array.isArray(i.factors)||i.factors.length===0)throw new Error("unexpected data shape");ce(i),d.hidden=!1,d.setAttribute("data-ready",""),f.setAttribute("aria-busy","false"),f.textContent="Saved results loaded",f.hidden=!0}catch{f.setAttribute("aria-busy","false"),f.textContent="",W.hidden=!1}}document.querySelector("#retry").addEventListener("click",()=>{F()});F();
