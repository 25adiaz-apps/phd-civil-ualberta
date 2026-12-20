// Pages: home, study index/module, traps, bank, exercises list, diagnostics, cheat sheet, glossary, tools, settings.
import { CONFIG, MODULES, ARCHETYPES } from './config.js';
import { renderModule, renderRich, mdToHtml, mdInline, escapeHtml, texHtml, typesetText, enhance, groupSections } from './render.js';
import { getLocal, setLocal, listLocalKeys } from './store.js';
import * as gh from './github.js';
import { mountWidget } from './widgets.js';
import { parseNumber } from './numerics.js';
import {
  loadSetsList, getAttempt, purposeLabel, renderPartInput, gradePart, formatKey, downloadJson, syncPending
} from './exercises.js';

const contentCache = {};
async function fetchContent(path, json = false) {
  if (contentCache[path]) return contentCache[path];
  const res = await fetch(`content/${path}`, { cache: 'no-cache' });
  if (!res.ok) throw new Error(`No se pudo cargar ${path}`);
  const data = json ? await res.json() : await res.text();
  contentCache[path] = data;
  return data;
}

function stars(n) { return '★'.repeat(n) + '☆'.repeat(3 - n); }

async function loadMastery() {
  if (!gh.hasToken()) return getLocal('cache:mastery', null);
  try {
    const m = await gh.readJson('progress/mastery.json');
    if (m) setLocal('cache:mastery', m);
    return m;
  } catch (e) { return getLocal('cache:mastery', null); }
}

function moduleScore(mastery, modId) {
  if (!mastery || !mastery.modules) return null;
  const v = mastery.modules[modId];
  return typeof v === 'number' ? v : null;
}

function scoreBar(v) {
  if (v === null || v === undefined) return '<span class="mbar empty" title="Sin evaluar"><i style="width:0"></i></span>';
  const cls = v >= 0.8 ? 'hi' : v >= 0.5 ? 'mid' : 'lo';
  return `<span class="mbar ${cls}" title="${Math.round(v * 100)}%"><i style="width:${Math.round(v * 100)}%"></i></span>`;
}

// ------------------------------------------------------------------ HOME
export async function renderHome(view) {
  const now = new Date();
  const exam = new Date(CONFIG.examDate);
  const day0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const day1 = new Date(exam.getFullYear(), exam.getMonth(), exam.getDate());
  const days = Math.round((day1 - day0) / 86400000);
  const studied = getLocal('studied', {});
  view.innerHTML = `
    <div class="hero">
      <div>
        <div class="eyebrow">CIV E 779 · Dr. Qipei Mei y Yuezhen Gao</div>
        <h1>Examen final de Machine Learning for Engineers</h1>
        <p class="hero-sub">Martes 22 de diciembre · 5:30 pm · NRE 1-001 · 2.5 h · apuntes del curso abiertos · selección simple y múltiple, V/F y cálculo a mano (≈55 %).</p>
      </div>
      <div class="countdown"><b>${days > 0 ? days : '🎯'}</b><span>${days > 1 ? 'días' : days === 1 ? 'día' : 'hoy'}</span></div>
    </div>
    <div class="grid-3">
      <a class="tile" href="#/ejercicios"><span class="tile-ico">📝</span><b>Ejercicios</b><span>Sets de diagnóstico, refuerzo y simulacro</span></a>
      <a class="tile" href="#/gimnasio"><span class="tile-ico">🏋️</span><b>Gimnasio de cálculo</b><span>Cálculos a mano con números nuevos cada vez</span></a>
      <a class="tile" href="#/banco"><span class="tile-ico">⚡</span><b>Banco rápido</b><span>Preguntas sueltas, sin conexión</span></a>
      <a class="tile" href="#/estudio"><span class="tile-ico">📚</span><b>Estudio</b><span>12 módulos interactivos</span></a>
      <a class="tile" href="#/trampas"><span class="tile-ico">⚠️</span><b>Trampas</b><span>Lo que los profesores evalúan</span></a>
      <a class="tile" href="#/examen"><span class="tile-ico">🎯</span><b>Día del examen</b><span>Estrategia, tiempo y lista</span></a>
    </div>
    <div class="card" id="home-sets"><h2>Tus sets</h2><p class="muted">Cargando…</p></div>
    <div class="card" id="home-mastery"><h2>Dominio por módulo</h2><p class="muted">Cargando…</p></div>
    <div class="card" id="home-diag"></div>`;
  const setsEl = view.querySelector('#home-sets');
  const mastEl = view.querySelector('#home-mastery');
  const diagEl = view.querySelector('#home-diag');
  if (!gh.hasToken()) {
    setsEl.innerHTML = `<h2>Tus sets</h2><p>Para ver los sets de ejercicios y guardar tus respuestas, pega tu token de GitHub en <a href="#/ajustes">Ajustes</a>.</p>`;
  } else {
    const sets = await loadSetsList();
    setsEl.innerHTML = `<h2>Tus sets</h2>` + (sets.length ? setsTable(sets) : '<p class="muted">Aún no hay sets.</p>');
  }
  const mastery = await loadMastery();
  if (!mastEl.isConnected) return;
  mastEl.innerHTML = `<h2>Dominio por módulo</h2>
    <p class="muted small">${mastery ? `Actualizado por Claude: ${escapeHtml(mastery.updated || '')}` : 'Se llena con cada diagnóstico.'}</p>
    <div class="mastery-list">${MODULES.map(m => `<a class="mastery-row" href="#/estudio/${m.id}"><span class="m-id">${m.id}</span><span class="m-title">${m.title}</span><span class="m-stars">${stars(m.priority)}</span>${scoreBar(moduleScore(mastery, m.id))}<span class="m-check">${studied[m.id] ? '✓' : ''}</span></a>`).join('')}</div>`;
  if (gh.hasToken()) {
    try {
      const files = (await gh.listDir('diagnostics')).filter(f => f.name.endsWith('.md')).sort((a, b) => b.name.localeCompare(a.name));
      if (!diagEl.isConnected) return;
      if (files.length) {
        diagEl.innerHTML = `<h2>Último diagnóstico</h2><a class="btn" href="#/diagnostico/${encodeURIComponent(files[0].name)}">📋 ${escapeHtml(files[0].name.replace('.md', ''))}</a> <a class="btn btn-ghost" href="#/diagnosticos">Ver todos</a>`;
      } else diagEl.remove();
    } catch (e) { diagEl.remove(); }
  } else diagEl.remove();
}

function setsTable(sets) {
  return `<div class="set-list">${sets.map(s => {
    const att = getAttempt(s.id);
    let status = '<span class="pill">Nuevo</span>';
    if (att && att.submittedAt) status = att.uploaded ? '<span class="pill ok">Entregado ✓</span>' : '<span class="pill warn">Entregado (sin subir)</span>';
    else if (att) status = '<span class="pill mid">En curso</span>';
    const href = att && att.submittedAt ? `#/resultado/${s.id}` : `#/set/${s.id}`;
    const pts = s.items.reduce((a, it) => a + (it.points || 0), 0);
    return `<a class="set-row" href="${href}"><span class="set-purpose">${purposeLabel(s.purpose)}</span><b>${texHtml(s.title)}</b><span class="muted small">${s.items.length} preguntas · ${pts} pts${s.timeLimitMin ? ' · ' + s.timeLimitMin + ' min' : ''}</span>${status}</a>`;
  }).join('')}</div>`;
}

// ------------------------------------------------------------------ EXERCISES LIST
export async function renderExercises(view, { toast }) {
  view.innerHTML = `<div class="card"><h1>Ejercicios</h1><p>Claude genera los sets desde VS Code según tu diagnóstico. Resuélvelos aquí; al entregar, tus respuestas se suben al repo privado y Claude prepara el siguiente set.</p>
    <div class="row-btns"><button class="btn" id="sync">🔄 Sincronizar</button><a class="btn btn-ghost" href="#/diagnosticos">📋 Diagnósticos</a><a class="btn btn-ghost" href="#/banco">⚡ Banco rápido</a></div></div>
    <div class="card" id="setlist"><p class="muted">Cargando…</p></div>`;
  const host = view.querySelector('#setlist');
  async function load(force) {
    if (!gh.hasToken()) {
      host.innerHTML = `<p>Configura tu token en <a href="#/ajustes">Ajustes</a> para cargar los sets del repo privado.</p>`;
      return;
    }
    const sets = await loadSetsList(force);
    host.innerHTML = sets.length ? setsTable(sets) : '<p class="muted">Aún no hay sets publicados.</p>';
  }
  view.querySelector('#sync').addEventListener('click', async () => {
    const n = await syncPending(toast);
    toast(n ? `Subí ${n} intento(s) pendiente(s).` : 'Todo sincronizado.');
    await load(true);
  });
  await load(false);
}

// ------------------------------------------------------------------ DIAGNOSTICS
export async function renderDiagnostics(view) {
  view.innerHTML = `<div class="card"><h1>Diagnósticos</h1><p class="muted">Los escribe Claude después de analizar tus respuestas.</p><div id="dl">Cargando…</div></div>`;
  if (!gh.hasToken()) { view.querySelector('#dl').innerHTML = 'Configura el token en <a href="#/ajustes">Ajustes</a>.'; return; }
  const files = (await gh.listDir('diagnostics')).filter(f => f.name.endsWith('.md')).sort((a, b) => b.name.localeCompare(a.name));
  view.querySelector('#dl').innerHTML = files.length
    ? `<div class="set-list">${files.map(f => `<a class="set-row" href="#/diagnostico/${encodeURIComponent(f.name)}"><b>📋 ${escapeHtml(f.name.replace('.md', ''))}</b></a>`).join('')}</div>`
    : '<p class="muted">Todavía no hay diagnósticos.</p>';
}

export async function renderDiagnostic(view, name) {
  view.innerHTML = `<div class="card prose" id="dg">Cargando…</div>`;
  const txt = await gh.readText(`diagnostics/${decodeURIComponent(name)}`);
  const host = view.querySelector('#dg');
  host.innerHTML = txt ? renderRich(txt) : 'No encontrado.';
  enhance(host);
}

// ------------------------------------------------------------------ STUDY
export async function renderStudyIndex(view) {
  const mastery = await loadMastery();
  const studied = getLocal('studied', {});
  view.innerHTML = `
    <div class="card"><h1>Estudio</h1>
    <p>Módulos en el orden del curso. Las estrellas indican la probabilidad de que el tema salga en el final (★★★ = está en las preguntas de ejemplo). Si tienes poco tiempo, empieza por lo que más pesa en el examen de ejemplo: M5 (SVM) → M7 (CNN) → M6 (redes) → M10 (Q-learning) → M8 (k-means) → M9 (PCA).</p></div>
    <div class="module-grid">${MODULES.map(m => `
      <a class="module-card p${m.priority}" href="#/estudio/${m.id}">
        <span class="mc-id">${m.id}</span>
        <b>${m.title}</b>
        <span class="mc-stars">${stars(m.priority)}</span>
        <span class="mc-foot">${scoreBar(moduleScore(mastery, m.id))}${studied[m.id] ? '<span class="pill ok">Estudiado</span>' : ''}</span>
      </a>`).join('')}</div>`;
}

export async function renderStudyModule(view, modId, anchor) {
  const m = MODULES.find(x => x.id === modId);
  if (!m) { view.innerHTML = '<div class="card">Módulo no encontrado.</div>'; return; }
  view.innerHTML = '<div class="card">Cargando…</div>';
  let src;
  try { src = await fetchContent(`modules/${m.file}.md`); } catch (e) {
    view.innerHTML = `<div class="card"><h1>${m.title}</h1><p class="muted">Este módulo todavía no está disponible.</p></div>`;
    return;
  }
  const { meta, html } = renderModule(src);
  const idx = MODULES.indexOf(m);
  const prev = MODULES[idx - 1], next = MODULES[idx + 1];
  const studied = getLocal('studied', {});
  view.innerHTML = `
    <div class="module-head">
      <div class="eyebrow">${m.id} · ${stars(m.priority)} ${meta.sessions ? '· ' + escapeHtml(meta.sessions) : ''}</div>
      <h1>${escapeHtml(meta.title || m.title)}</h1>
      <div class="toc" id="toc"></div>
    </div>
    <article class="prose module-body" id="mbody">${html}</article>
    <div class="module-foot">
      <label class="check-studied"><input type="checkbox" id="studied" ${studied[m.id] ? 'checked' : ''}> Marcar como estudiado</label>
      <div class="row-btns">
        ${prev ? `<a class="btn btn-ghost" href="#/estudio/${prev.id}">← ${prev.id}</a>` : ''}
        <a class="btn btn-ghost" href="#/banco?m=${m.id}">⚡ Practicar ${m.id}</a>
        ${next ? `<a class="btn" href="#/estudio/${next.id}">${next.id} →</a>` : ''}
      </div>
    </div>`;
  const body = view.querySelector('#mbody');
  enhance(body);
  // table of contents from h2 + concept cards
  const toc = view.querySelector('#toc');
  const heads = body.querySelectorAll('h2');
  heads.forEach((h, i) => { if (!h.id) h.id = `sec-${i}`; });
  toc.innerHTML = Array.from(heads).map(h => `<a href="#/estudio/${m.id}/${h.id}" class="toc-link">${h.innerHTML}</a>`).join('');
  groupSections(body);
  view.querySelector('#studied').addEventListener('change', (e) => {
    const s = getLocal('studied', {});
    s[m.id] = e.target.checked;
    setLocal('studied', s);
  });
  if (anchor) {
    const target = document.getElementById(anchor);
    if (target) {
      setTimeout(() => {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        target.classList.add('flash');
        setTimeout(() => target.classList.remove('flash'), 2000);
      }, 120);
    }
  }
}

// ------------------------------------------------------------------ TRAPS
export async function renderTraps(view) {
  const traps = await fetchContent('traps.json', true);
  const seen = getLocal('traps-seen', {});
  view.innerHTML = `<div class="card"><h1>Trampas</h1>
    <p>Lo que los profesores repitieron en clase y lo que castiga el formato del examen. Lee la idea errónea, piensa la correcta y luego despliega. Ideal para la última noche.</p>
    <div class="row-btns"><button class="btn btn-ghost btn-small" id="openall">Desplegar todas</button><span class="muted small">${Object.keys(seen).length} / ${traps.length} repasadas</span></div></div>
    <div class="trap-list">${traps.map((t, i) => `
      <details class="trap-card ${seen[t.id] ? 'seen' : ''}" data-id="${t.id}">
        <summary><span class="trap-n">${i + 1}</span><span class="trap-wrong">${mdInline(t.wrong)}</span><span class="tag">${t.module}</span></summary>
        <div class="trap-body">
          <div class="trap-right"><b>Lo correcto:</b> ${mdToHtml(t.right)}</div>
          ${t.example ? `<div class="trap-ex"><b>Ejemplo:</b> ${mdToHtml(t.example)}</div>` : ''}
          ${t.quote ? `<div class="fb-prof">🎓 ${mdInline(t.quote)}</div>` : ''}
          <div class="trap-foot"><span class="muted small">${escapeHtml(t.source || '')}</span>${t.link ? `<a href="${t.link}">📖 Repasar</a>` : ''}</div>
        </div>
      </details>`).join('')}</div>`;
  enhance(view);
  view.querySelectorAll('.trap-card').forEach(d => d.addEventListener('toggle', () => {
    if (d.open) { const s = getLocal('traps-seen', {}); s[d.dataset.id] = true; setLocal('traps-seen', s); d.classList.add('seen'); }
  }));
  view.querySelector('#openall').addEventListener('click', () => view.querySelectorAll('.trap-card').forEach(d => { d.open = true; }));
}

// ------------------------------------------------------------------ BANK (quick practice, Leitner)
export async function renderBank(view, query, { toast }) {
  let bank;
  try { bank = await fetchContent('bank.json', true); } catch (e) {
    view.innerHTML = '<div class="card">El banco todavía no está disponible.</div>'; return;
  }
  const params = new URLSearchParams(query || '');
  let filter = params.get('m') || 'all';
  const boxes = getLocal('bank-boxes', {});
  const log = getLocal('bank-log', []);
  view.innerHTML = `
    <div class="card"><h1>Banco rápido</h1>
      <p class="muted">Preguntas sueltas con corrección inmediata. Las que fallas vuelven más seguido (repetición espaciada). Funciona sin conexión.</p>
      <div class="chips" id="mods"></div>
      <div class="bank-stats" id="bstats"></div>
    </div>
    <div id="bq"></div>`;
  const mods = view.querySelector('#mods');
  const chip = (id, label) => `<button class="chip ${filter === id ? 'active' : ''}" data-m="${id}">${label}</button>`;
  mods.innerHTML = chip('all', 'Todos') + chip('star3', '★★★ prioritarios') + MODULES.map(m => chip(m.id, m.id)).join('') + chip('weak', '🔁 Falladas');
  mods.querySelectorAll('.chip').forEach(b => b.addEventListener('click', () => { filter = b.dataset.m; mods.querySelectorAll('.chip').forEach(x => x.classList.remove('active')); b.classList.add('active'); next(); }));

  function pool() {
    return bank.filter(q => {
      if (filter === 'all') return true;
      if (filter === 'star3') { const m = MODULES.find(x => x.id === q.module); return m && m.priority === 3; }
      if (filter === 'weak') return boxes[q.id] && boxes[q.id].wrong > 0 && boxes[q.id].box < 2;
      return q.module === filter;
    });
  }

  function drawStats() {
    const answered = log.length;
    const right = log.filter(l => l.correct === true).length;
    const p = pool();
    const mastered = p.filter(q => boxes[q.id] && boxes[q.id].box >= 2).length;
    view.querySelector('#bstats').innerHTML = `<span>Respondidas: <b>${answered}</b></span><span>Aciertos: <b>${answered ? Math.round(100 * right / answered) : 0}%</b></span><span>En este filtro: <b>${mastered}/${p.length}</b> dominadas</span>
      <button class="btn btn-ghost btn-small" id="banksync">☁️ Subir registro</button>`;
    view.querySelector('#banksync').addEventListener('click', async () => {
      if (!gh.hasToken()) { toast('Configura el token en Ajustes.'); return; }
      try { await gh.putJson('answers/bank-log.json', { updated: new Date().toISOString(), boxes, log }, 'Bank practice log'); setLocal('bank-dirty', false); toast('✅ Registro del banco subido.'); }
      catch (e) { toast(navigator.onLine ? 'No se pudo subir: ' + e.message : 'Sin conexión: se sube solo al volver internet.'); }
    });
  }

  function pick() {
    const p = pool();
    if (!p.length) return null;
    const now = Date.now();
    // weight: unseen 3, box0 4, box1 2, box2+ 0.5; avoid the last 3 asked
    const recent = log.slice(-3).map(l => l.id);
    const weights = p.map(q => {
      const b = boxes[q.id];
      if (recent.includes(q.id) && p.length > 4) return 0;
      if (!b) return 3;
      return b.box === 0 ? 4 : b.box === 1 ? 2 : 0.5;
    });
    const tot = weights.reduce((a, b) => a + b, 0);
    let r = Math.random() * tot;
    for (let i = 0; i < p.length; i++) { r -= weights[i]; if (r <= 0) return p[i]; }
    return p[p.length - 1];
  }

  function next() {
    drawStats();
    const q = pick();
    const host = view.querySelector('#bq');
    if (!q) { host.innerHTML = '<div class="card">No hay preguntas en este filtro.</div>'; return; }
    const part = Object.assign({ key: q.id }, q);
    const state = {};
    const mod = MODULES.find(m => m.id === q.module);
    host.innerHTML = `<div class="card item-card">
      <div class="item-head"><span class="tag">${q.module}</span><span class="muted small" title="dificultad">${'●'.repeat(q.difficulty || 1)}</span></div>
      <div class="item-prompt">${mdToHtml(q.prompt)}</div>
      <div id="ans"></div>
      <div class="conf" id="conf"><span class="lbl-small">Confianza:</span></div>
      <div class="row-btns"><button class="btn btn-primary" id="chk">Comprobar</button><button class="btn btn-ghost" id="skip">Saltar</button></div>
      <div id="fb"></div></div>`;
    renderPartInput(host.querySelector('#ans'), part, state, () => {});
    let conf = null;
    const confHost = host.querySelector('#conf');
    [[1, '😬'], [2, '🤔'], [3, '😎']].forEach(([v, t]) => {
      const b = document.createElement('button');
      b.className = 'conf-btn';
      b.textContent = t;
      b.addEventListener('click', () => { conf = v; confHost.querySelectorAll('.conf-btn').forEach(x => x.classList.remove('on')); b.classList.add('on'); });
      confHost.appendChild(b);
    });
    enhance(host);
    host.querySelector('#skip').addEventListener('click', next);
    host.querySelector('#chk').addEventListener('click', () => {
      const sol = { answer: q.answer, tolerance: q.tolerance };
      const r = q.type === 'short' ? null : gradePart(part, state[q.id], sol);
      const fb = host.querySelector('#fb');
      const showSelf = r === null;
      fb.innerHTML = `<div class="fb ${r === true ? 'fb-ok' : r === false ? 'fb-bad' : 'fb-pending'}">
        <div class="fb-verdict">${r === true ? '✅ Correcto' : r === false ? '❌ Incorrecto' : '📝 Compara con la respuesta modelo'}</div>
        ${formatKey(part, sol) ? `<div class="fb-key"><span>Respuesta:</span> ${formatKey(part, sol)}</div>` : ''}
        ${q.modelAnswer ? `<div class="fb-model"><span>Respuesta modelo</span>${mdToHtml(q.modelAnswer)}</div>` : ''}
        ${q.explanation ? `<div class="fb-expl">${mdToHtml(q.explanation)}</div>` : ''}
        ${q.trap ? `<div class="fb-trap">⚠️ ${mdInline(q.trap)}</div>` : ''}
        ${q.archetype ? `<div class="muted small">Tipo de pregunta: ${q.archetype} · ${escapeHtml(ARCHETYPES[q.archetype] || '')}</div>` : ''}
        ${q.source ? `<div class="muted small">Fuente: ${escapeHtml(q.source)}</div>` : ''}
        ${mod ? `<a class="fb-link" href="#/estudio/${mod.id}${q.concepts && q.concepts[0] ? '/' + q.concepts[0] : ''}">📖 Repasar en ${mod.id}</a>` : ''}
        ${showSelf ? `<div class="self"><span class="lbl-small">¿La tenías?</span><button class="conf-btn" data-s="1">✔ Sí</button><button class="conf-btn" data-s="0">✘ No</button></div>` : ''}
      </div><div class="row-btns"><button class="btn" id="nx">Siguiente →</button></div>`;
      enhance(fb);
      host.querySelector('#chk').disabled = true;
      host.querySelectorAll('#ans button, #ans input, #ans textarea').forEach(x => { x.disabled = true; });
      const record = (correct) => {
        const b = boxes[q.id] || { box: 0, right: 0, wrong: 0 };
        if (correct) { b.box = Math.min(3, b.box + 1); b.right++; } else { b.box = 0; b.wrong++; }
        b.last = new Date().toISOString();
        boxes[q.id] = b;
        log.push({ id: q.id, module: q.module, concepts: q.concepts, archetype: q.archetype, correct, confidence: conf, resp: state[q.id] ?? null, at: b.last });
        setLocal('bank-boxes', boxes);
        setLocal('bank-log', log);
        setLocal('bank-dirty', true);
        drawStats();
      };
      if (!showSelf) record(r);
      else fb.querySelectorAll('.self .conf-btn').forEach(b => b.addEventListener('click', () => { record(b.dataset.s === '1'); fb.querySelectorAll('.self .conf-btn').forEach(x => x.disabled = true); b.classList.add('on'); }));
      host.querySelector('#nx').addEventListener('click', next);
    });
  }
  next();
}

// ------------------------------------------------------------------ CHEAT SHEET / EXAM DAY / GLOSSARY
export async function renderRichPage(view, file, { checklistKey } = {}) {
  const src = await fetchContent(file);
  view.innerHTML = `<article class="card prose" id="rp">${renderRich(src)}</article>`;
  const host = view.querySelector('#rp');
  enhance(host);
  groupSections(host);
  if (checklistKey) {
    // turn list items with [ ] into persistent checkboxes
    const state = getLocal(checklistKey, {});
    host.querySelectorAll('li').forEach((li, i) => {
      const m = /^\s*\[( |x)\]\s*/.exec(li.firstChild && li.firstChild.textContent || '');
      if (!m) return;
      li.firstChild.textContent = li.firstChild.textContent.replace(/^\s*\[( |x)\]\s*/, '');
      const cb = document.createElement('input');
      cb.type = 'checkbox';
      cb.className = 'li-check';
      cb.checked = !!state[i];
      cb.addEventListener('change', () => { const s = getLocal(checklistKey, {}); s[i] = cb.checked; setLocal(checklistKey, s); });
      li.classList.add('checkable');
      // keep the text as ONE flex item next to the checkbox (otherwise each bold word/formula becomes a column)
      const text = document.createElement('span');
      text.className = 'li-text';
      while (li.firstChild) text.appendChild(li.firstChild);
      li.append(cb, text);
    });
  }
}

export async function renderGlossary(view) {
  const data = await fetchContent('nomenclature.json', true);
  view.innerHTML = `<div class="card"><h1>Nomenclatura de los profesores</h1>
    <p class="muted">La notación de Andrew Ng que usan Mei y Gao. Sirve para leer rápido los enunciados.</p>
    <input type="search" class="search" id="q" placeholder="Buscar símbolo o concepto…"></div>
    <div id="gl"></div>`;
  typesetText(view.querySelector('.card'));
  const host = view.querySelector('#gl');
  // searchable text = source (TeX) + rendered glyphs, so "β" and "beta" both match
  const tmp = document.createElement('div');
  const searchText = r => {
    tmp.innerHTML = mdInline(r.concept + ' ' + r.notation + ' ' + (r.notes || ''));
    return (r.concept + ' ' + r.notation + ' ' + (r.notes || '') + ' ' + tmp.textContent).toLowerCase();
  };
  function draw(q) {
    const ql = (q || '').toLowerCase();
    host.innerHTML = data.groups.map(g => {
      const rows = g.rows.filter(r => !ql || searchText(r).includes(ql));
      if (!rows.length) return '';
      return `<div class="card"><h2>${texHtml(g.title)}</h2><table class="gl-table"><tr><th>Concepto</th><th>Notación del profesor</th><th>Notas</th></tr>${rows.map(r => `<tr><td>${mdInline(r.concept)}</td><td class="gl-not">${mdInline(r.notation)}</td><td>${mdInline(r.notes || '')}</td></tr>`).join('')}</table></div>`;
    }).join('') + (data.clashes ? `<div class="card"><h2>⚠️ Choques de notación</h2><table class="gl-table">${data.clashes.map(c => `<tr><td class="gl-not">${mdInline(c.symbol)}</td><td>${mdInline(c.meanings)}</td></tr>`).join('')}</table></div>` : '');
  }
  draw('');
  view.querySelector('#q').addEventListener('input', (e) => draw(e.target.value));
}

// ------------------------------------------------------------------ TOOLS
export function renderTools(view) {
  view.innerHTML = `<div class="card"><h1>Herramientas</h1><p class="muted">Calculadoras para estudiar y comprobar. En el examen usarás tu calculadora.</p></div>
    <div class="card" id="calc"><h2>Calculadora de expresiones</h2>
      <div class="calc-row"><label>Expresión: <input type="text" id="ce" value="1/(1+exp(-0.9274))" class="wide"></label><span id="ceo"></span></div>
      <p class="muted small">Funciones: <code>sig()</code> (sigmoide), <code>exp()</code>, <code>ln()</code> (log natural), <code>log10()</code>, <code>sqrt()</code>, <code>tanh()</code>, <code>relu()</code>, <code>floor()</code>, <code>^</code>.</p>
    </div>
    <div class="card" id="smx"><h2>Softmax</h2>
      <div class="calc-row"><label>z₁, …, z_K = <input type="text" id="sz" value="2.8, 0.1, 3.4" class="wide"></label></div>
      <div id="szo"></div>
    </div>
    <div class="card" id="osz"><h2>Tamaño de salida de una capa conv</h2>
      <div class="calc-row"><label>N <input type="text" id="oN" value="32" size="4"></label><label>K <input type="text" id="oK" value="5" size="3"></label><label>P por lado <input type="text" id="oP" value="0" size="3"></label><label>S <input type="text" id="oS" value="1" size="3"></label><label>C_in <input type="text" id="oC" value="3" size="3"></label><label>filtros <input type="text" id="oF" value="6" size="3"></label></div>
      <div id="oo"></div>
    </div>
    <div id="w1"></div>`;
  const ce = view.querySelector('#ce');
  const sz = view.querySelector('#sz');
  const ids = ['oN', 'oK', 'oP', 'oS', 'oC', 'oF'];
  const upd = () => {
    const e = parseNumber(ce.value);
    view.querySelector('#ceo').innerHTML = isFinite(e) ? `= <b>${+e.toPrecision(6)}</b>` : '<span class="muted">expresión inválida</span>';
    const z = sz.value.split(/[,;\s]+/).filter(t => t !== '').map(parseNumber).filter(v => isFinite(v));
    if (z.length) {
      const ex = z.map(v => Math.exp(v));
      const tot = ex.reduce((a, b) => a + b, 0);
      view.querySelector('#szo').innerHTML = `<table class="gl-table"><tr><th>clase</th><th>z</th><th>e^z</th><th>P</th></tr>${z.map((v, i) => `<tr><td>${i + 1}</td><td>${v}</td><td>${+ex[i].toPrecision(5)}</td><td><b>${(ex[i] / tot).toFixed(4)}</b></td></tr>`).join('')}</table><p class="muted small">Suma de e^z = ${+tot.toPrecision(6)}. Si sumas la misma constante a todos los z, las probabilidades no cambian.</p>`;
    }
    const [N, K, P, S, C, F] = ids.map(i => parseNumber(view.querySelector('#' + i).value));
    if ([N, K, P, S].every(v => isFinite(v)) && S > 0) {
      const out = Math.floor((N + 2 * P - K) / S) + 1;
      const params = isFinite(C) && isFinite(F) ? (K * K * C + 1) * F : null;
      view.querySelector('#oo').innerHTML = `Salida = ⌊(${N} + 2·${P} − ${K}) / ${S}⌋ + 1 = <b>${out}</b> → ${out}×${out}${isFinite(F) ? '×' + F : ''}` +
        (params !== null ? `<br>Parámetros = (${K}·${K}·${C} + 1)·${F} = <b>${params}</b>` : '') +
        `<br><span class="muted small">"same" con S = 1 necesita P = (K − 1)/2 = ${(K - 1) / 2} por lado.</span>`;
    }
  };
  [ce, sz, ...ids.map(i => view.querySelector('#' + i))].forEach(i => i.addEventListener('input', upd));
  upd();
  mountWidget(view.querySelector('#w1'), 'sigmoid', {});
}

// ------------------------------------------------------------------ SETTINGS
export function renderSettings(view, { toast, applyTheme }) {
  const theme = getLocal('theme', 'auto');
  view.innerHTML = `
    <div class="card"><h1>Ajustes</h1>
      <h2>Token de GitHub</h2>
      <p>Pega aquí el token fine-grained con acceso al repo privado <code>${CONFIG.dataOwner}/${CONFIG.dataRepo}</code> (permiso Contents: Read and write). Puede ser el mismo de la app de Reliability si le agregas este repo. Se guarda solo en este dispositivo: hazlo una vez en el PC y otra en el iPad.</p>
      <div class="token-row"><input type="password" id="tok" placeholder="github_pat_…" autocomplete="off" value="${gh.hasToken() ? '••••••••••••' : ''}"><button class="btn" id="save">Guardar</button><button class="btn btn-ghost" id="test">Probar conexión</button></div>
      <p id="tokmsg" class="muted"></p>
      ${gh.hasToken() ? '<button class="btn btn-ghost btn-small" id="forget">Borrar token de este dispositivo</button>' : ''}
    </div>
    <div class="card"><h2>Apariencia</h2>
      <div class="w-seg" id="theme">${[['auto', 'Automático'], ['light', 'Claro'], ['dark', 'Oscuro']].map(([v, t]) => `<button class="w-seg-btn ${theme === v ? 'on' : ''}" data-v="${v}">${t}</button>`).join('')}</div>
    </div>
    <div class="card"><h2>Datos locales</h2>
      <p class="muted">Respaldo de todo lo guardado en este dispositivo (respuestas en curso, banco, marcas de estudio).</p>
      <div class="row-btns"><button class="btn btn-ghost" id="exp">⬇️ Exportar respaldo</button><button class="btn btn-ghost" id="upd">🔄 Buscar actualización de la app</button></div>
      <p class="muted small">Versión ${CONFIG.version}</p>
    </div>`;
  const msg = view.querySelector('#tokmsg');
  view.querySelector('#save').addEventListener('click', async () => {
    const v = view.querySelector('#tok').value.trim();
    if (!v || v.startsWith('•')) { msg.textContent = 'Pega el token completo.'; return; }
    gh.setToken(v);
    msg.textContent = 'Guardado. Probando…';
    const r = await gh.testConnection();
    msg.textContent = r.message;
    msg.className = r.ok ? 'ok-text' : 'bad-text';
    view.querySelector('#tok').value = '••••••••••••';
  });
  view.querySelector('#test').addEventListener('click', async () => {
    msg.textContent = 'Probando…';
    const r = await gh.testConnection();
    msg.textContent = r.message;
    msg.className = r.ok ? 'ok-text' : 'bad-text';
  });
  const forget = view.querySelector('#forget');
  if (forget) forget.addEventListener('click', () => { gh.setToken(''); toast('Token borrado de este dispositivo.'); renderSettings(view, { toast, applyTheme }); });
  view.querySelectorAll('#theme .w-seg-btn').forEach(b => b.addEventListener('click', () => {
    setLocal('theme', b.dataset.v);
    view.querySelectorAll('#theme .w-seg-btn').forEach(x => x.classList.remove('on'));
    b.classList.add('on');
    applyTheme();
  }));
  view.querySelector('#exp').addEventListener('click', () => {
    const data = {};
    listLocalKeys('').forEach(k => { if (k !== 'token') data[k] = getLocal(k); });
    downloadJson(data, `respaldo-ml-${new Date().toISOString().slice(0, 10)}.json`);
  });
  view.querySelector('#upd').addEventListener('click', async () => {
    if ('serviceWorker' in navigator) {
      const regs = await navigator.serviceWorker.getRegistrations();
      for (const r of regs) await r.update();
    }
    if ('caches' in window) { const keys = await caches.keys(); await Promise.all(keys.map(k => caches.delete(k))); }
    toast('Actualizando…');
    setTimeout(() => location.reload(), 600);
  });
}
