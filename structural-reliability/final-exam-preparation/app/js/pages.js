// Pages: home, study index/module, traps, bank, exercises list, diagnostics, cheat sheet, glossary, tools, settings.
import { CONFIG, MODULES, ARCHETYPES } from './config.js';
import { renderModule, renderRich, mdToHtml, mdInline, escapeHtml, enhance, groupSections } from './render.js';
import { getLocal, setLocal, listLocalKeys } from './store.js';
import * as gh from './github.js';
import { mountWidget } from './widgets.js';
import { Phi, PhiInv, phi, parseNumber, fmt } from './numerics.js';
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
        <div class="eyebrow">CIV E 779 · Prof. Yong Li</div>
        <h1>Examen final de Structural Reliability</h1>
        <p class="hero-sub">Viernes 18 de diciembre · &lt; 1 hora · tipo quiz · estilo del parcial · más peso en confiabilidad estructural y simulación.</p>
      </div>
      <div class="countdown"><b>${days > 0 ? days : '🎯'}</b><span>${days > 1 ? 'días' : days === 1 ? 'día' : 'hoy'}</span></div>
    </div>
    <div class="grid-3">
      <a class="tile" href="#/ejercicios"><span class="tile-ico">📝</span><b>Ejercicios</b><span>Sets de diagnóstico y refuerzo</span></a>
      <a class="tile" href="#/trampas"><span class="tile-ico">⚠️</span><b>Trampas del profesor</b><span>Lo que repite y evalúa</span></a>
      <a class="tile" href="#/banco"><span class="tile-ico">⚡</span><b>Banco rápido</b><span>Preguntas sueltas, sin conexión</span></a>
      <a class="tile" href="#/estudio"><span class="tile-ico">📚</span><b>Estudio</b><span>13 módulos interactivos</span></a>
      <a class="tile" href="#/hoja"><span class="tile-ico">🗒️</span><b>Mi hoja resumen</b><span>Guía para tus 1–2 páginas</span></a>
      <a class="tile" href="#/examen"><span class="tile-ico">🎯</span><b>Día del examen</b><span>Estrategia y simulacro</span></a>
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
    return `<a class="set-row" href="${href}"><span class="set-purpose">${purposeLabel(s.purpose)}</span><b>${escapeHtml(s.title)}</b><span class="muted small">${s.items.length} preguntas · ${pts} pts${s.timeLimitMin ? ' · ' + s.timeLimitMin + ' min' : ''}</span>${status}</a>`;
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
    <p>Módulos en orden lógico. Las estrellas indican la probabilidad de que el tema salga en el final (★★★ = muy probable). Si tienes poco tiempo, empieza por los ★★★: M4 → M6 → M7 → M9 → M12.</p></div>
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
  view.innerHTML = `<div class="card"><h1>Trampas del profesor</h1>
    <p>Lo que repitió en clase y suele evaluar. Lee la idea errónea, piensa la correcta y luego despliega. Ideal para la última noche.</p>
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
      try { await gh.putJson('answers/bank-log.json', { updated: new Date().toISOString(), boxes, log }, 'Bank practice log'); toast('✅ Registro del banco subido.'); }
      catch (e) { toast('No se pudo subir: ' + e.message); }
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
      li.prepend(cb);
    });
  }
}

export async function renderGlossary(view) {
  const data = await fetchContent('nomenclature.json', true);
  view.innerHTML = `<div class="card"><h1>Nomenclatura del profesor</h1>
    <p class="muted">Usa siempre esta notación en el examen (resta puntos por escribir E₁ + E₂ en vez de ∪).</p>
    <input type="search" class="search" id="q" placeholder="Buscar símbolo o concepto…"></div>
    <div id="gl"></div>`;
  const host = view.querySelector('#gl');
  function draw(q) {
    const ql = (q || '').toLowerCase();
    host.innerHTML = data.groups.map(g => {
      const rows = g.rows.filter(r => !ql || (r.concept + ' ' + r.notation + ' ' + (r.notes || '')).toLowerCase().includes(ql));
      if (!rows.length) return '';
      return `<div class="card"><h2>${escapeHtml(g.title)}</h2><table class="gl-table"><tr><th>Concepto</th><th>Notación del profesor</th><th>Notas</th></tr>${rows.map(r => `<tr><td>${mdInline(r.concept)}</td><td class="gl-not">${mdInline(r.notation)}</td><td>${mdInline(r.notes || '')}</td></tr>`).join('')}</table></div>`;
    }).join('') + (data.clashes ? `<div class="card"><h2>⚠️ Choques de notación</h2><table class="gl-table">${data.clashes.map(c => `<tr><td class="gl-not">${mdInline(c.symbol)}</td><td>${mdInline(c.meanings)}</td></tr>`).join('')}</table></div>` : '');
  }
  draw('');
  view.querySelector('#q').addEventListener('input', (e) => draw(e.target.value));
}

// ------------------------------------------------------------------ TOOLS
export function renderTools(view) {
  view.innerHTML = `<div class="card"><h1>Herramientas</h1><p class="muted">Calculadoras para estudiar. En el examen usarás tu hoja resumen y tu calculadora.</p></div>
    <div class="card"><h2>Calculadora Φ</h2>
      <div class="calc-row"><label>x = <input type="text" id="cx" value="-3.5" inputmode="decimal"></label><span id="cxo"></span></div>
      <div class="calc-row"><label>p = <input type="text" id="cp" value="1e-4" inputmode="decimal"></label><span id="cpo"></span></div>
      <div class="calc-row"><label>Expresión: <input type="text" id="ce" value="1-(1-Phi(-4.7))^50" class="wide"></label><span id="ceo"></span></div>
      <p class="muted small">Funciones: Phi(), PhiInv(), sqrt(), ln(), exp(), ^. Ejemplo: PhiInv(1e-3) = −3.09.</p>
    </div>
    <div id="w1"></div><div id="w2"></div><div id="w3"></div>`;
  const cx = view.querySelector('#cx'), cp = view.querySelector('#cp'), ce = view.querySelector('#ce');
  const upd = () => {
    const x = parseNumber(cx.value);
    view.querySelector('#cxo').innerHTML = isFinite(x) ? `Φ(x) = <b>${fmt(Phi(x), 4)}</b> · φ(x) = ${fmt(phi(x), 4)} · 1−Φ(x) = ${fmt(Phi(-x), 4)}` : '';
    const p = parseNumber(cp.value);
    view.querySelector('#cpo').innerHTML = p > 0 && p < 1 ? `Φ⁻¹(p) = <b>${PhiInv(p).toFixed(4)}</b> → β = −Φ⁻¹(P_f) = <b>${(-PhiInv(p)).toFixed(4)}</b>` : '';
    const e = parseNumber(ce.value);
    view.querySelector('#ceo').innerHTML = isFinite(e) ? `= <b>${+e.toPrecision(6)}</b>` : '<span class="muted">expresión inválida</span>';
  };
  [cx, cp, ce].forEach(i => i.addEventListener('input', upd));
  upd();
  mountWidget(view.querySelector('#w1'), 'beta-pf', {});
  mountWidget(view.querySelector('#w2'), 'lognormal', {});
  mountWidget(view.querySelector('#w3'), 'target-beta', {});
}

// ------------------------------------------------------------------ SETTINGS
export function renderSettings(view, { toast, applyTheme }) {
  const theme = getLocal('theme', 'auto');
  view.innerHTML = `
    <div class="card"><h1>Ajustes</h1>
      <h2>Token de GitHub</h2>
      <p>Pega aquí el token fine-grained del repo privado <code>${CONFIG.dataOwner}/${CONFIG.dataRepo}</code> (permiso Contents: Read and write). Se guarda solo en este dispositivo. Hazlo una vez en el PC y otra en el iPad.</p>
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
    downloadJson(data, `respaldo-sr-${new Date().toISOString().slice(0, 10)}.json`);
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

// ------------------------------------------------------------------ STYLE PREVIEW (#/estilos)
const PREVIEW_MD = String.raw`
::: idea
**Falla** = no cumplir la función deseada. $P_f = P[g(\mathbf{X}) \le 0]$. **No** es el área de traslape.
:::

## 1. P_f como integral sobre el dominio de falla

::: concept P_f = probabilidad en el dominio de falla
#### Qué es
La definición que **siempre** funciona: $P_f = \int_{g(\mathbf{x}) \le 0} f_{\mathbf{X}}(\mathbf{x})\,d\mathbf{x}$.
#### Para qué sirve
Es "el camino simple": dibujar la región $g \le 0$ e integrar la conjunta.
#### Cuándo aplica
Siempre; es la definición.
#### Trampa
Derivar la distribución de $Z$ con el Jacobiano cuando basta integrar.
#### Lo que dijo el profesor
"None of you choose the simple way."
:::

::: formula Índice de Cornell
$$\beta = \frac{\mu_R - \mu_S}{\sqrt{\sigma_R^2 + \sigma_S^2}}, \qquad P_f = \Phi(-\beta)$$
Exacto solo si $Z$ es normal.
:::

::: trap P_f no es el traslape
Si $R$ y $S$ son idénticas, el traslape vale 1, pero $P_f = 0.5$.
:::

## 2. Monte Carlo

::: prof
"This is a very important perspective we need to have when we use Monte Carlo simulation."
— S12
:::

::: tip Para el examen
Deja el resultado como $\Phi(-\beta)$ si te falta tiempo.
:::

::: check
¿$\hat P_{failure}$ es una variable aleatoria?
- [x] Sí: depende de las muestras.
- [ ] No: $P_f$ es fijo, entonces $\hat P_f$ también.
>>> $\hat P_f = K/N$ es un estadístico; $P_f$ es determinística.
:::

::: errata
La diapositiva 06 p.44 escribe $E[K] = P_f$; lo correcto es $N P_f$.
:::

::: details Derivación (no memorizar)
$Var[\hat P_f] = P_f(1-P_f)/N$.
:::
`;

export function renderStylePreview(view) {
  const st = Object.assign({ structure: 'B', accent: 'azul', mode: 'light' }, getLocal('style-preview', {}));
  view.innerHTML = `
    <div class="card"><h1>Vista previa de estilos</h1>
      <p>Mismo contenido, distintas opciones. Todas usan <b>pocos colores</b>: grises neutros, <b>un solo color de acento</b> (enlaces, botones, ideas clave y preguntas), <b>rojo</b> solo para trampas y errores, y <b>verde</b> solo para respuestas correctas. Los conceptos teóricos van en tarjeta blanca.</p>
      <div class="pv-controls">
        <span class="lbl-small">Secciones</span><div class="w-seg" id="s-structure"></div>
        <span class="lbl-small">Acento</span><div class="w-seg" id="s-accent"></div>
        <span class="lbl-small">Modo</span><div class="w-seg" id="s-mode"></div>
      </div>
      <p class="muted small" id="s-desc"></p>
    </div>
    <div class="pv prose" id="pv"></div>`;
  const opts = {
    structure: [['A', 'A · Títulos'], ['B', 'B · Tarjeta gris'], ['C', 'C · Tarjeta con acento']],
    accent: [['azul', 'Azul'], ['indigo', 'Índigo'], ['petroleo', 'Petróleo'], ['grafito', 'Grafito']],
    mode: [['light', 'Claro'], ['dark', 'Oscuro']]
  };
  const desc = {
    A: 'A: cada sección empieza con un título grande y una línea; sin cajas alrededor. Lo más limpio.',
    B: 'B: cada sección es una tarjeta con borde y una franja gris con el título. Límites muy claros, sin color.',
    C: 'C: como B, pero la franja del título lleva un tinte del color de acento.'
  };
  const pv = view.querySelector('#pv');
  function apply() {
    pv.dataset.structure = st.structure;
    pv.dataset.accent = st.accent;
    pv.dataset.mode = st.mode;
    view.querySelector('#s-desc').textContent = desc[st.structure];
    setLocal('style-preview', st);
  }
  for (const k of Object.keys(opts)) {
    const host = view.querySelector(`#s-${k}`);
    opts[k].forEach(([v, t]) => {
      const b = document.createElement('button');
      b.className = 'w-seg-btn' + (st[k] === v ? ' on' : '');
      b.textContent = t;
      b.addEventListener('click', () => {
        st[k] = v;
        host.querySelectorAll('.w-seg-btn').forEach(x => x.classList.remove('on'));
        b.classList.add('on');
        apply();
      });
      host.appendChild(b);
    });
  }
  const { html } = renderModule(PREVIEW_MD);
  pv.innerHTML = `<div class="pv-eyebrow">M4 · ★★★</div><div class="pv-title">Fundamentos de confiabilidad</div>
    <div class="pv-btns"><button class="pv-btn">Siguiente →</button><button class="pv-btn ghost">← M3</button></div>
    <div id="pvbody">${html}</div>
    <div class="pv-fb ok"><b>✓ Correcto.</b> Por simetría, P[R &lt; S] = 0.5.</div>
    <div class="pv-fb bad"><b>✗ Incorrecto.</b> El traslape no es P_f.</div>`;
  const body = pv.querySelector('#pvbody');
  enhance(body);
  groupSections(body);
  apply();
}
