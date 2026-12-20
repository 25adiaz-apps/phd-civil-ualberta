// Exercise engine: part rendering, grading, set runner (practice/exam), results and upload.
import { mdToHtml, mdInline, escapeHtml, texHtml, enhance } from './render.js';
import { parseNumber, numericMatch } from './numerics.js';
import { getLocal, setLocal, putImage, getImage, deviceLabel } from './store.js';
import * as gh from './github.js';
import { createPad, photoToDataUrl } from './canvas.js';
import { ARCHETYPES, FORMATS, MODULES } from './config.js';

// ------------------------------------------------------------------ data access
const memo = { sets: null, solutions: {} };

export async function loadSetsList(force = false) {
  if (memo.sets && !force) return memo.sets;
  if (!gh.hasToken()) {
    memo.sets = getLocal('cache:sets', []);
    return memo.sets;
  }
  try {
    const files = await gh.listDir('sets');
    const jsons = files.filter(f => f.name.endsWith('.json') && f.name !== 'index.json');
    const sets = [];
    for (const f of jsons) {
      const s = await gh.readJson(`sets/${f.name}`);
      if (s) sets.push(s);
    }
    sets.sort((a, b) => (a.created || '').localeCompare(b.created || '') || a.id.localeCompare(b.id));
    memo.sets = sets;
    setLocal('cache:sets', sets);
    return sets;
  } catch (e) {
    console.warn(e);
    memo.sets = getLocal('cache:sets', []);
    return memo.sets;
  }
}

export async function getSet(id) {
  const sets = await loadSetsList();
  return sets.find(s => s.id === id) || null;
}

export async function loadSolutions(setId) {
  if (memo.solutions[setId]) return memo.solutions[setId];
  const cached = getLocal(`cache:sol:${setId}`, null);
  if (gh.hasToken()) {
    try {
      const sol = await gh.readJson(`solutions/${setId}.json`);
      if (sol) {
        memo.solutions[setId] = sol;
        setLocal(`cache:sol:${setId}`, sol);
        return sol;
      }
    } catch (e) { console.warn(e); }
  }
  if (cached) { memo.solutions[setId] = cached; return cached; }
  return null;
}

// ------------------------------------------------------------------ parts & grading
export function itemParts(item) {
  if (item.type === 'multipart') {
    return (item.subparts || []).map(sp => Object.assign({ key: `${item.id}.${sp.id}` }, sp));
  }
  return [Object.assign({ key: item.id, id: null }, item)];
}

function partPoints(item, part) {
  if (part.points !== undefined && part.points !== null) return part.points;
  const parts = itemParts(item);
  return (item.points || 1) / parts.length;
}

export function isAutoGradable(part, sol) {
  if (!sol) return false;
  if (['mc', 'multi', 'tf', 'order'].includes(part.type)) return sol.answer !== undefined && sol.answer !== null;
  if (part.type === 'numeric') return typeof sol.answer === 'number';
  if (part.type === 'fill') return typeof sol.answer === 'number';
  return false;
}

export function gradePart(part, resp, sol) {
  if (!isAutoGradable(part, sol)) return null;
  if (resp === undefined || resp === null || resp === '' || (Array.isArray(resp) && !resp.length)) return false;
  switch (part.type) {
    case 'mc': return resp === sol.answer;
    case 'multi': {
      const a = [...resp].sort().join('|'), b = [...sol.answer].sort().join('|');
      return a === b;
    }
    case 'tf': return resp === sol.answer;
    case 'order': return JSON.stringify(resp) === JSON.stringify(sol.answer);
    case 'numeric': case 'fill':
      return numericMatch(parseNumber(resp), sol.answer, sol.tolerance);
    default: return null;
  }
}

export function formatResponse(part, resp) {
  if (resp === undefined || resp === null || resp === '') return '<i>sin respuesta</i>';
  if (part.type === 'mc') {
    const c = (part.choices || []).find(c => c.id === resp);
    return c ? `<b>${escapeHtml(resp)})</b> ${mdInline(c.text)}` : escapeHtml(resp);
  }
  if (part.type === 'multi') {
    return resp.map(r => { const c = (part.choices || []).find(c => c.id === r); return c ? `<b>${r})</b> ${mdInline(c.text)}` : r; }).join('<br>');
  }
  if (part.type === 'tf') return resp === true ? 'Verdadero' : 'Falso';
  if (part.type === 'order') {
    return resp.map(r => { const c = (part.choices || []).find(c => c.id === r); return c ? mdInline(c.text) : r; }).join(' → ');
  }
  if (part.type === 'numeric' || part.type === 'fill') {
    const v = parseNumber(resp);
    return escapeHtml(resp) + (isFinite(v) && String(v) !== String(resp).trim() ? ` <span class="muted">(= ${+v.toPrecision(6)})</span>` : '');
  }
  return mdToHtml(escapeHtml(resp));
}

export function formatKey(part, sol) {
  if (!sol) return '';
  if (sol.answer === undefined || sol.answer === null) return '';
  const fake = Object.assign({}, part);
  if (part.type === 'numeric' || part.type === 'fill') {
    if (typeof sol.answer === 'number') return `${+sol.answer.toPrecision(6)}${part.unit ? ' ' + escapeHtml(part.unit) : ''}`;
    return mdInline(String(sol.answer));
  }
  return formatResponse(fake, sol.answer);
}

// Render the answer widget for one part. state = object holding responses; onChange called after edits.
export function renderPartInput(container, part, state, onChange, { locked = false } = {}) {
  const key = part.key;
  const val = state[key];
  const box = document.createElement('div');
  box.className = 'ans';
  const set = (v) => { state[key] = v; onChange(); };
  switch (part.type) {
    case 'mc': case 'multi': {
      const multi = part.type === 'multi';
      (part.choices || []).forEach(c => {
        const b = document.createElement('button');
        b.className = 'choice';
        const selected = multi ? (val || []).includes(c.id) : val === c.id;
        if (selected) b.classList.add('on');
        b.innerHTML = `<span class="choice-id">${escapeHtml(c.id)}</span><span class="choice-text">${mdInline(c.text)}</span>`;
        b.disabled = locked;
        b.addEventListener('click', () => {
          if (multi) {
            const cur = new Set(state[key] || []);
            cur.has(c.id) ? cur.delete(c.id) : cur.add(c.id);
            set([...cur].sort());
            b.classList.toggle('on');
          } else {
            box.querySelectorAll('.choice').forEach(x => x.classList.remove('on'));
            b.classList.add('on');
            set(c.id);
          }
        });
        box.appendChild(b);
      });
      if (multi) {
        const h = document.createElement('div');
        h.className = 'hint';
        h.textContent = 'Check all that apply: puede haber varias correctas.';
        box.appendChild(h);
      }
      break;
    }
    case 'tf': {
      [[true, 'Verdadero'], [false, 'Falso']].forEach(([v, t]) => {
        const b = document.createElement('button');
        b.className = 'choice tf' + (val === v ? ' on' : '');
        b.textContent = t;
        b.disabled = locked;
        b.addEventListener('click', () => {
          box.querySelectorAll('.choice').forEach(x => x.classList.remove('on'));
          b.classList.add('on');
          set(v);
        });
        box.appendChild(b);
      });
      break;
    }
    case 'numeric': case 'fill': {
      const wrap = document.createElement('div');
      wrap.className = 'num-wrap';
      const input = document.createElement('input');
      input.type = 'text';
      input.className = 'num-input';
      input.placeholder = part.type === 'numeric' ? 'Número o expresión: 2/3, 0.8*100, sig(0.4), -ln(0.8), exp(2.8)' : 'Tu respuesta';
      input.autocomplete = 'off';
      input.spellcheck = false;
      if (part.type === 'numeric') input.setAttribute('inputmode', 'text');
      input.value = val || '';
      input.disabled = locked;
      const preview = document.createElement('span');
      preview.className = 'num-preview';
      const upd = () => {
        const v = parseNumber(input.value);
        preview.textContent = input.value && isFinite(v) && String(v) !== input.value.trim() ? `= ${+v.toPrecision(6)}` : '';
      };
      input.addEventListener('input', () => { state[key] = input.value; upd(); onChange(); });
      upd();
      wrap.appendChild(input);
      if (part.unit) {
        const u = document.createElement('span');
        u.className = 'unit';
        u.textContent = part.unit;
        wrap.appendChild(u);
      }
      wrap.appendChild(preview);
      box.appendChild(wrap);
      break;
    }
    case 'order': {
      let order = Array.isArray(val) && val.length ? val.slice() : (part.choices || []).map(c => c.id);
      if (!val) state[key] = order.slice();
      const list = document.createElement('ol');
      list.className = 'order-list';
      const draw = () => {
        list.innerHTML = '';
        order.forEach((id, i) => {
          const c = (part.choices || []).find(c => c.id === id);
          const li = document.createElement('li');
          li.innerHTML = `<span class="order-text">${c ? mdInline(c.text) : id}</span>`;
          const up = document.createElement('button'); up.className = 'btn btn-icon'; up.textContent = '▲'; up.disabled = locked || i === 0;
          const dn = document.createElement('button'); dn.className = 'btn btn-icon'; dn.textContent = '▼'; dn.disabled = locked || i === order.length - 1;
          up.addEventListener('click', () => { [order[i - 1], order[i]] = [order[i], order[i - 1]]; set(order.slice()); draw(); });
          dn.addEventListener('click', () => { [order[i + 1], order[i]] = [order[i], order[i + 1]]; set(order.slice()); draw(); });
          li.append(up, dn);
          list.appendChild(li);
        });
      };
      draw();
      box.appendChild(list);
      break;
    }
    default: { // short, open, derive
      const ta = document.createElement('textarea');
      ta.className = 'text-input';
      ta.rows = part.type === 'short' ? 4 : 6;
      ta.placeholder = 'Escribe tu respuesta (puedes usar $...$ para fórmulas).';
      ta.value = val || '';
      ta.disabled = locked;
      ta.addEventListener('input', () => { state[key] = ta.value; onChange(); });
      box.appendChild(ta);
    }
  }
  container.appendChild(box);
}

// ------------------------------------------------------------------ attempt state
function newAttemptId() {
  const d = new Date();
  const p = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}-${deviceLabel()}`;
}

export function getAttempt(setId) {
  return getLocal(`att:${setId}`, null);
}

function saveAttempt(att) {
  setLocal(`att:${att.setId}`, att);
}

export function startAttempt(set, mode) {
  const att = {
    setId: set.id,
    attemptId: newAttemptId(),
    mode,
    device: deviceLabel(),
    startedAt: new Date().toISOString(),
    submittedAt: null,
    index: 0,
    elapsedSec: 0,
    responses: {},
    items: {},
    checked: {},
    uploaded: false,
    uploadError: null
  };
  saveAttempt(att);
  return att;
}

export function discardAttempt(setId) {
  setLocal(`att:${setId}`, null);
}

function itemMeta(att, itemId) {
  if (!att.items[itemId]) att.items[itemId] = { justification: '', confidence: null, timeSec: 0, canvas: false, photo: false, self: null };
  return att.items[itemId];
}

function imgKey(att, itemId, kind) {
  return `img:${att.setId}:${att.attemptId}:${itemId}:${kind}`;
}

// ------------------------------------------------------------------ set runner
export async function renderSetRunner(view, setId, { navigate, toast }) {
  const set = await getSet(setId);
  if (!set) {
    view.innerHTML = `<div class="card"><h2>Set no encontrado</h2><p>No pude cargar <code>${escapeHtml(setId)}</code>. Revisa el token en <a href="#/ajustes">Ajustes</a> y sincroniza.</p></div>`;
    return;
  }
  let att = getAttempt(setId);
  if (att && att.submittedAt) { navigate(`#/resultado/${setId}`); return; }
  if (!att) {
    renderSetIntro(view, set, (mode) => { startAttempt(set, mode); renderSetRunner(view, setId, { navigate, toast }); });
    return;
  }
  const items = set.items;
  let pad = null;
  let shownAt = Date.now();
  let timerHandle = null;
  const solutionsPromise = att.mode === 'practice' ? loadSolutions(setId) : null;

  view.innerHTML = `
    <div class="runner">
      <div class="runner-top">
        <div class="runner-title"><b>${texHtml(set.title)}</b><span class="muted"> · ${att.mode === 'exam' ? 'modo examen' : 'modo práctica'}</span></div>
        <div class="runner-timer" id="timer"></div>
      </div>
      <div class="nav-grid" id="navgrid"></div>
      <div id="itemhost"></div>
      <div class="runner-bottom">
        <button class="btn btn-ghost" id="prev">← Anterior</button>
        <button class="btn" id="next">Siguiente →</button>
      </div>
      <div class="runner-submit">
        <button class="btn btn-primary" id="submit">Entregar el set</button>
        <button class="btn btn-ghost btn-small" id="abandon">Descartar intento</button>
      </div>
    </div>`;
  const itemHost = view.querySelector('#itemhost');
  const navGrid = view.querySelector('#navgrid');
  const timerEl = view.querySelector('#timer');

  function answeredItem(item) {
    return itemParts(item).some(p => {
      const v = att.responses[p.key];
      return v !== undefined && v !== null && v !== '' && !(Array.isArray(v) && !v.length);
    }) || itemMeta(att, item.id).canvas || itemMeta(att, item.id).photo;
  }

  function drawNav() {
    navGrid.innerHTML = '';
    let lastPart = null;
    items.forEach((it, i) => {
      if (it.part && it.part !== lastPart && set.parts) {
        const pt = set.parts.find(p => p.id === it.part);
        const lab = document.createElement('span');
        lab.className = 'nav-part';
        lab.innerHTML = texHtml(pt ? pt.title.split('–')[0].trim() : it.part);
        navGrid.appendChild(lab);
        lastPart = it.part;
      }
      const b = document.createElement('button');
      b.className = 'nav-cell' + (i === att.index ? ' cur' : '') + (answeredItem(it) ? ' done' : '');
      if (att.checked[it.id] !== undefined) b.classList.add(att.checked[it.id] ? 'ok' : 'bad');
      b.textContent = i + 1;
      b.addEventListener('click', () => go(i));
      navGrid.appendChild(b);
    });
  }

  function tick() {
    const now = Date.now();
    const total = att.elapsedSec + (now - shownAt) / 1000;
    const fmtT = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
    if (att.mode === 'exam' && set.timeLimitMin) {
      const left = set.timeLimitMin * 60 - total;
      timerEl.textContent = left >= 0 ? `⏱ ${fmtT(left)} restantes` : `⏱ +${fmtT(-left)} (tiempo excedido)`;
      timerEl.classList.toggle('late', left < 0);
      timerEl.classList.toggle('warn', left >= 0 && left < 300);
    } else {
      timerEl.textContent = `⏱ ${fmtT(total)}`;
    }
  }

  async function flushCurrent() {
    const it = items[att.index];
    const dt = (Date.now() - shownAt) / 1000;
    const meta = itemMeta(att, it.id);
    meta.timeSec = Math.round((meta.timeSec || 0) + dt);
    att.elapsedSec += dt;
    shownAt = Date.now();
    if (pad && !pad.isEmpty()) {
      await putImage(imgKey(att, it.id, 'canvas'), pad.toDataUrl());
      meta.canvas = true;
    }
    saveAttempt(att);
  }

  async function go(i) {
    if (i < 0 || i >= items.length) return;
    await flushCurrent();
    att.index = i;
    saveAttempt(att);
    drawItem();
  }

  async function drawItem() {
    if (pad) { pad.destroy(); pad = null; }
    const it = items[att.index];
    const meta = itemMeta(att, it.id);
    const parts = itemParts(it);
    const locked = att.mode === 'practice' && att.checked[it.id] !== undefined;
    itemHost.innerHTML = '';
    const card = document.createElement('div');
    card.className = 'card item-card';
    const mod = MODULES.find(m => m.id === it.module);
    card.innerHTML = `
      <div class="item-head">
        <span class="item-num">Pregunta ${att.index + 1} de ${items.length}</span>
        <span class="item-pts">${it.points ? it.points + ' pts' : ''}${it.estMin ? ' · ~' + it.estMin + ' min' : ''}</span>
        ${att.mode === 'practice' && mod ? `<span class="tag">${mod.id}</span>` : ''}
      </div>
      <div class="item-prompt">${mdToHtml(it.prompt)}</div>`;
    const ansHost = document.createElement('div');
    ansHost.className = 'item-answers';
    parts.forEach((p, idx) => {
      const wrap = document.createElement('div');
      wrap.className = 'part';
      if (it.type === 'multipart') {
        wrap.innerHTML = `<div class="part-head"><b>(${escapeHtml(p.id)})</b> ${p.points ? `<span class="muted">${p.points} pts</span>` : ''}</div><div class="part-prompt">${mdToHtml(p.prompt)}</div>`;
      }
      renderPartInput(wrap, p, att.responses, () => { saveAttempt(att); drawNav(); }, { locked });
      ansHost.appendChild(wrap);
    });
    card.appendChild(ansHost);

    // justification
    if (it.requireJustification) {
      const j = document.createElement('div');
      j.className = 'justif';
      j.innerHTML = `<label class="lbl-small">Justificación breve: ¿por qué? (en el examen dan puntos por la lógica)</label>`;
      const ta = document.createElement('textarea');
      ta.className = 'text-input';
      ta.rows = 3;
      ta.value = meta.justification || '';
      ta.disabled = locked;
      ta.addEventListener('input', () => { meta.justification = ta.value; saveAttempt(att); });
      j.appendChild(ta);
      card.appendChild(j);
    }

    // confidence
    const conf = document.createElement('div');
    conf.className = 'conf';
    conf.innerHTML = `<span class="lbl-small">¿Qué tan seguro estás?</span>`;
    [[1, '😬 Adivinando'], [2, '🤔 Dudoso'], [3, '😎 Seguro']].forEach(([v, t]) => {
      const b = document.createElement('button');
      b.className = 'conf-btn' + (meta.confidence === v ? ' on' : '');
      b.textContent = t;
      b.addEventListener('click', () => {
        meta.confidence = v;
        saveAttempt(att);
        conf.querySelectorAll('.conf-btn').forEach(x => x.classList.remove('on'));
        b.classList.add('on');
      });
      conf.appendChild(b);
    });
    card.appendChild(conf);

    // procedure: canvas + photo
    const proc = document.createElement('details');
    proc.className = 'proc';
    proc.open = !!it.workspace || meta.canvas || meta.photo;
    proc.innerHTML = `<summary>✍️ Procedimiento a mano (lienzo o foto)</summary>`;
    const tabs = document.createElement('div');
    tabs.className = 'proc-tabs';
    const padHost = document.createElement('div');
    const photoHost = document.createElement('div');
    photoHost.className = 'photo-host';
    proc.append(tabs, padHost, photoHost);
    card.appendChild(proc);

    const canvasData = meta.canvas ? await getImage(imgKey(att, it.id, 'canvas')) : null;
    pad = createPad(padHost, { initialDataUrl: canvasData, onChange: () => { meta.canvas = true; drawNav(); } });

    const photoData = meta.photo ? await getImage(imgKey(att, it.id, 'photo')) : null;
    const drawPhoto = (data) => {
      photoHost.innerHTML = '';
      const label = document.createElement('label');
      label.className = 'btn btn-ghost btn-small';
      label.innerHTML = `📷 ${data ? 'Cambiar foto' : 'Subir foto del papel'}<input type="file" accept="image/*" capture="environment" hidden>`;
      const input = label.querySelector('input');
      input.addEventListener('change', async () => {
        if (!input.files || !input.files[0]) return;
        const url = await photoToDataUrl(input.files[0]);
        await putImage(imgKey(att, it.id, 'photo'), url);
        meta.photo = true;
        saveAttempt(att);
        drawPhoto(url);
        drawNav();
      });
      photoHost.appendChild(label);
      if (data) {
        const img = document.createElement('img');
        img.src = data;
        img.className = 'photo-preview';
        photoHost.appendChild(img);
      }
    };
    drawPhoto(photoData);

    // practice mode: check button + feedback
    if (att.mode === 'practice') {
      const fb = document.createElement('div');
      fb.className = 'feedback';
      if (locked) {
        const sol = await solutionsPromise;
        renderFeedback(fb, it, att, sol);
      } else {
        const btn = document.createElement('button');
        btn.className = 'btn btn-primary';
        btn.textContent = 'Comprobar';
        btn.addEventListener('click', async () => {
          await flushCurrent();
          const sol = await solutionsPromise;
          if (!sol) { toast('No pude cargar las soluciones (¿token?).'); return; }
          const res = parts.map(p => gradePart(p, att.responses[p.key], sol[p.key]));
          const auto = res.filter(r => r !== null);
          att.checked[it.id] = auto.length ? auto.every(Boolean) : null;
          saveAttempt(att);
          drawItem();
          drawNav();
        });
        fb.appendChild(btn);
      }
      card.appendChild(fb);
    }

    itemHost.appendChild(card);
    enhance(card);
    view.querySelector('#prev').disabled = att.index === 0;
    view.querySelector('#next').disabled = att.index === items.length - 1;
    drawNav();
    shownAt = Date.now();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  view.querySelector('#prev').addEventListener('click', () => go(att.index - 1));
  view.querySelector('#next').addEventListener('click', () => go(att.index + 1));
  view.querySelector('#abandon').addEventListener('click', () => {
    if (!confirm('¿Descartar este intento? Se borran las respuestas locales de este set.')) return;
    discardAttempt(setId);
    navigate('#/ejercicios');
  });
  view.querySelector('#submit').addEventListener('click', async () => {
    await flushCurrent();
    const unanswered = items.filter(it => !answeredItem(it)).length;
    const msg = unanswered ? `Hay ${unanswered} pregunta(s) sin responder. ¿Entregar de todos modos?` : '¿Entregar el set? Después verás las soluciones.';
    if (!confirm(msg)) return;
    att.submittedAt = new Date().toISOString();
    saveAttempt(att);
    clearInterval(timerHandle);
    await gradeAndUpload(set, att, toast);
    navigate(`#/resultado/${setId}`);
  });

  timerHandle = setInterval(() => { if (!document.body.contains(timerEl)) { clearInterval(timerHandle); return; } tick(); }, 1000);
  tick();
  drawItem();
}

function renderSetIntro(view, set, onStart) {
  const totalPts = set.items.reduce((a, it) => a + (it.points || 0), 0);
  const est = set.items.reduce((a, it) => a + (it.estMin || 0), 0);
  view.innerHTML = `
    <div class="card">
      <div class="eyebrow">${purposeLabel(set.purpose)}</div>
      <h1>${texHtml(set.title)}</h1>
      <div class="meta-row">${set.items.length} preguntas · ${totalPts} pts${set.timeLimitMin ? ` · límite ${set.timeLimitMin} min` : ''}${est ? ` · ~${est} min estimados` : ''}</div>
      <div class="intro-text">${mdToHtml(set.instructions || '')}</div>
      <div class="mode-pick">
        <button class="mode-card ${set.mode === 'exam' ? 'rec' : ''}" data-mode="exam">
          <b>⏱ Modo examen</b><span>Cronometrado. Ves las soluciones al final, como en el examen real.${set.mode === 'exam' ? ' <em>(recomendado para este set)</em>' : ''}</span>
        </button>
        <button class="mode-card ${set.mode === 'practice' ? 'rec' : ''}" data-mode="practice">
          <b>🧩 Modo práctica</b><span>Compruebas cada pregunta al momento y ves la explicación.${set.mode === 'practice' ? ' <em>(recomendado para este set)</em>' : ''}</span>
        </button>
      </div>
      <p class="muted small">Tus respuestas se guardan solas en este dispositivo. Al entregar, se suben al repo privado para que Claude haga el diagnóstico.</p>
    </div>`;
  enhance(view);
  view.querySelectorAll('.mode-card').forEach(b => b.addEventListener('click', () => onStart(b.dataset.mode)));
}

export function purposeLabel(p) {
  return ({ diagnostic: 'Diagnóstico', reinforcement: 'Refuerzo', mock: 'Simulacro', practice: 'Práctica' })[p] || 'Set';
}

// Wrong options the user chose, with the misconception each one represents
export function misconceptionHtml(part, resp, s) {
  if (!s || !s.misconceptions || resp === undefined || resp === null) return '';
  const chosen = part.type === 'multi' ? (resp || []) : part.type === 'mc' ? [resp] : [];
  const key = Array.isArray(s.answer) ? s.answer : [s.answer];
  const rows = chosen.filter(id => !key.includes(id) && s.misconceptions[id])
    .map(id => `<li><b>${escapeHtml(id)})</b> ${mdInline(s.misconceptions[id])}</li>`);
  if (part.type === 'multi') {
    key.filter(id => !chosen.includes(id)).forEach(id => rows.push(`<li><b>${escapeHtml(id)})</b> era correcta y no la marcaste.</li>`));
  }
  return rows.length ? `<div class="fb-trap"><b>Por qué tu opción engaña:</b><ul>${rows.join('')}</ul></div>` : '';
}

function renderFeedback(host, item, att, sol) {
  host.innerHTML = '';
  if (!sol) { host.innerHTML = '<p class="muted">Soluciones no disponibles.</p>'; return; }
  itemParts(item).forEach(p => {
    const s = sol[p.key] || {};
    const r = gradePart(p, att.responses[p.key], s);
    const div = document.createElement('div');
    div.className = 'fb ' + (r === true ? 'fb-ok' : r === false ? 'fb-bad' : 'fb-pending');
    div.innerHTML = `
      ${item.type === 'multipart' ? `<div class="fb-part">(${escapeHtml(p.id)})</div>` : ''}
      <div class="fb-verdict">${r === true ? '✅ Correcto' : r === false ? '❌ Incorrecto' : '📝 Respuesta abierta: compárala con la respuesta modelo'}</div>
      ${formatKey(p, s) ? `<div class="fb-key"><span>Respuesta:</span> ${formatKey(p, s)}</div>` : ''}
      ${s.modelAnswer ? `<div class="fb-model"><span>Respuesta modelo</span>${mdToHtml(s.modelAnswer)}</div>` : ''}
      ${r === false ? misconceptionHtml(p, att.responses[p.key], s) : ''}
      ${s.explanation ? `<div class="fb-expl">${mdToHtml(s.explanation)}</div>` : ''}
      ${s.trap ? `<div class="fb-trap">⚠️ ${mdInline(s.trap)}</div>` : ''}
      ${s.profQuote ? `<div class="fb-prof">🎓 ${mdInline(s.profQuote)}</div>` : ''}
      ${s.studyLink ? `<a class="fb-link" href="${escapeHtml(s.studyLink)}">📖 Repasar este concepto</a>` : ''}`;
    host.appendChild(div);
  });
  enhance(host);
}

// ------------------------------------------------------------------ grading + upload
async function gradeAndUpload(set, att, toast) {
  const sol = await loadSolutions(set.id);
  gradeAttempt(set, att, sol);
  saveAttempt(att);
  await uploadAttempt(set, att, toast);
}

// Auto-grade every part; without the key (offline, never downloaded) grading waits for the next sync
function gradeAttempt(set, att, sol) {
  att.needsGrade = !sol;
  att.results = {};
  let autoPts = 0, autoMax = 0, pendingMax = 0;
  for (const it of set.items) {
    for (const p of itemParts(it)) {
      const s = sol ? sol[p.key] : null;
      const r = gradePart(p, att.responses[p.key], s);
      const pts = partPoints(it, p);
      att.results[p.key] = { correct: r, points: r === true ? pts : 0, max: pts };
      if (r === null) pendingMax += pts; else { autoMax += pts; if (r) autoPts += pts; }
    }
  }
  att.score = { autoPts, autoMax, pendingMax };
}

export function buildAnswerJson(set, att) {
  const items = {};
  for (const it of set.items) {
    const meta = att.items[it.id] || {};
    const parts = {};
    for (const p of itemParts(it)) {
      parts[p.key] = { response: att.responses[p.key] ?? null, auto: att.results ? att.results[p.key] : null };
    }
    items[it.id] = {
      module: it.module, concepts: it.concepts, archetype: it.archetype, format: it.format || null,
      representation: it.representation || null, distance: it.distance || null,
      parts,
      justification: meta.justification || '',
      confidence: meta.confidence ?? null,
      timeSec: meta.timeSec || 0,
      estMin: it.estMin || null,
      self: meta.self || null,
      canvas: meta.canvas ? `img/${it.id}-canvas.png` : null,
      photo: meta.photo ? `img/${it.id}-photo.jpg` : null
    };
  }
  return {
    setId: set.id, attemptId: att.attemptId, mode: att.mode, device: att.device,
    startedAt: att.startedAt, submittedAt: att.submittedAt,
    totalTimeSec: Math.round(att.elapsedSec), timeLimitMin: set.timeLimitMin || null,
    score: att.score || null,
    items
  };
}

export async function uploadAttempt(set, att, toast) {
  if (!gh.hasToken()) {
    att.uploaded = false;
    att.uploadError = 'Sin token: configura el token en Ajustes y pulsa "Subir de nuevo".';
    saveAttempt(att);
    if (toast) toast('Guardado en este dispositivo. Falta configurar el token para subirlo.');
    return false;
  }
  if (!navigator.onLine) {
    att.uploaded = false;
    att.uploadError = 'Sin conexión: se sube solo cuando vuelva internet.';
    saveAttempt(att);
    if (toast) toast('Sin conexión: guardado en este dispositivo; se sube solo al volver internet.');
    return false;
  }
  try {
    const base = `answers/${set.id}/${att.attemptId}`;
    if (att.needsGrade) {
      const sol = await loadSolutions(set.id);
      if (sol) { gradeAttempt(set, att, sol); saveAttempt(att); }
    }
    if (toast) toast('Subiendo respuestas…');
    for (const it of set.items) {
      const meta = att.items[it.id] || {};
      if (meta.canvas && !meta.canvasUploaded) {
        const data = await getImage(imgKey(att, it.id, 'canvas'));
        if (data) { await gh.putDataUrl(`${base}/img/${it.id}-canvas.png`, data, `Answer ${set.id} ${it.id} canvas`); meta.canvasUploaded = true; }
      }
      if (meta.photo && !meta.photoUploaded) {
        const data = await getImage(imgKey(att, it.id, 'photo'));
        if (data) { await gh.putDataUrl(`${base}/img/${it.id}-photo.jpg`, data, `Answer ${set.id} ${it.id} photo`); meta.photoUploaded = true; }
      }
      saveAttempt(att);
    }
    await gh.putJson(`${base}/answers.json`, buildAnswerJson(set, att), `Answers ${set.id} (${att.attemptId})`);
    att.uploaded = true;
    att.uploadError = null;
    saveAttempt(att);
    if (toast) toast('✅ Respuestas subidas al repo privado.');
    return true;
  } catch (e) {
    att.uploaded = false;
    att.uploadError = e.message;
    saveAttempt(att);
    if (toast) toast('⚠️ No se pudo subir: ' + e.message);
    return false;
  }
}

// ------------------------------------------------------------------ results page
export async function renderResults(view, setId, { navigate, toast }) {
  const set = await getSet(setId);
  const att = getAttempt(setId);
  if (!set || !att || !att.submittedAt) {
    view.innerHTML = `<div class="card"><p>No hay resultados para este set.</p><a class="btn" href="#/ejercicios">Volver</a></div>`;
    return;
  }
  const sol = await loadSolutions(setId);
  const sc = att.score || { autoPts: 0, autoMax: 0, pendingMax: 0 };
  const totalTime = Math.round(att.elapsedSec / 60);
  view.innerHTML = `
    <div class="card">
      <div class="eyebrow">Resultados · ${purposeLabel(set.purpose)}</div>
      <h1>${texHtml(set.title)}</h1>
      <div class="w-stats">
        <div class="w-stat good"><span>Autocorregido</span><b>${fmtPts(sc.autoPts)} / ${fmtPts(sc.autoMax)} pts</b></div>
        <div class="w-stat"><span>Pendiente (lo corrige Claude)</span><b>${fmtPts(sc.pendingMax)} pts</b></div>
        <div class="w-stat"><span>Tiempo</span><b>${totalTime} min${set.timeLimitMin ? ' / ' + set.timeLimitMin : ''}</b></div>
        <div class="w-stat ${att.uploaded ? 'good' : 'bad'}"><span>Subida al repo</span><b>${att.uploaded ? '✅ Subido' : '⏳ Pendiente'}</b></div>
      </div>
      ${att.uploaded ? '' : `<p class="warn-box">${escapeHtml(att.uploadError || 'No subido todavía.')} <button class="btn btn-small" id="retry">Subir de nuevo</button></p>`}
      ${att.needsGrade ? '<p class="warn-box">Entregaste sin conexión y este dispositivo aún no tenía la clave de respuestas: la corrección automática se hace sola al volver internet.</p>' : ''}
      <p class="muted small">En las respuestas abiertas, marca tu autoevaluación (✔ / ~ / ✘): también la uso en el diagnóstico.</p>
      <div class="row-btns"><button class="btn btn-ghost btn-small" id="export">⬇️ Exportar JSON</button><button class="btn btn-ghost btn-small" id="redo">↺ Hacer otro intento</button></div>
    </div>
    <div id="reslist"></div>`;
  const list = view.querySelector('#reslist');
  set.items.forEach((it, i) => {
    const card = document.createElement('div');
    card.className = 'card res-card';
    const meta = att.items[it.id] || {};
    const parts = itemParts(it);
    const rs = parts.map(p => att.results ? att.results[p.key] : null);
    const allOk = rs.every(r => r && r.correct === true);
    const anyBad = rs.some(r => r && r.correct === false);
    const status = allOk ? 'ok' : anyBad ? 'bad' : 'pending';
    card.classList.add('res-' + status);
    const confTxt = { 1: '😬 adivinando', 2: '🤔 dudoso', 3: '😎 seguro' }[meta.confidence] || 'sin confianza';
    card.innerHTML = `
      <div class="item-head"><span class="item-num">${i + 1}. ${status === 'ok' ? '✅' : status === 'bad' ? '❌' : '📝'}</span>
      <span class="muted small">${it.points || ''} pts · ${confTxt} · ${Math.round((meta.timeSec || 0) / 60 * 10) / 10} min${it.estMin ? ' (est. ' + it.estMin + ')' : ''}</span>
      <span class="tag">${escapeHtml(it.module || '')}</span>${it.archetype ? `<span class="tag tag-soft" title="${escapeHtml(ARCHETYPES[it.archetype] || '')}">${escapeHtml(ARCHETYPES[it.archetype] || it.archetype)}</span>` : ''}${it.format ? `<span class="tag tag-soft">${escapeHtml(FORMATS[it.format] || it.format)}</span>` : ''}</div>
      <details class="res-prompt"><summary>Ver enunciado</summary>${mdToHtml(it.prompt)}</details>`;
    parts.forEach(p => {
      const s = sol ? sol[p.key] || {} : {};
      const r = att.results ? att.results[p.key] : null;
      const div = document.createElement('div');
      div.className = 'res-part';
      div.innerHTML = `
        ${it.type === 'multipart' ? `<div class="part-head"><b>(${escapeHtml(p.id)})</b> ${mdInline(firstLine(p.prompt))}</div>` : ''}
        <div class="res-row"><span class="res-lbl">Tu respuesta</span><div>${formatResponse(p, att.responses[p.key])}</div></div>
        ${formatKey(p, s) ? `<div class="res-row"><span class="res-lbl">Respuesta</span><div>${formatKey(p, s)}</div></div>` : ''}
        ${s.modelAnswer ? `<div class="fb-model"><span>Respuesta modelo</span>${mdToHtml(s.modelAnswer)}</div>` : ''}
        ${r && r.correct === false ? misconceptionHtml(p, att.responses[p.key], s) : ''}
        ${s.explanation ? `<div class="fb-expl">${mdToHtml(s.explanation)}</div>` : ''}
        ${s.trap ? `<div class="fb-trap">⚠️ ${mdInline(s.trap)}</div>` : ''}
        ${s.profQuote ? `<div class="fb-prof">🎓 ${mdInline(s.profQuote)}</div>` : ''}
        ${s.studyLink ? `<a class="fb-link" href="${escapeHtml(s.studyLink)}">📖 Repasar este concepto</a>` : ''}`;
      if (r && r.correct === null) {
        const selfBox = document.createElement('div');
        selfBox.className = 'self';
        selfBox.innerHTML = '<span class="lbl-small">Autoevaluación:</span>';
        const cur = (meta.self || {})[p.key];
        [['ok', '✔ Bien'], ['partial', '~ Parcial'], ['bad', '✘ Mal']].forEach(([v, t]) => {
          const b = document.createElement('button');
          b.className = 'conf-btn' + (cur === v ? ' on' : '');
          b.textContent = t;
          b.addEventListener('click', async () => {
            att.items[it.id] = att.items[it.id] || {};
            att.items[it.id].self = Object.assign({}, att.items[it.id].self || {}, { [p.key]: v });
            saveAttempt(att);
            selfBox.querySelectorAll('.conf-btn').forEach(x => x.classList.remove('on'));
            b.classList.add('on');
            scheduleReupload();
          });
          selfBox.appendChild(b);
        });
        div.appendChild(selfBox);
      }
      card.appendChild(div);
    });
    if (meta.justification) {
      const j = document.createElement('div');
      j.className = 'res-row';
      j.innerHTML = `<span class="res-lbl">Tu justificación</span><div>${mdToHtml(escapeHtml(meta.justification))}</div>`;
      card.appendChild(j);
    }
    list.appendChild(card);
  });
  enhance(view);

  let reTimer = null;
  function scheduleReupload() {
    clearTimeout(reTimer);
    reTimer = setTimeout(async () => {
      if (!gh.hasToken()) return;
      try {
        await gh.putJson(`answers/${set.id}/${att.attemptId}/answers.json`, buildAnswerJson(set, att), `Self-assessment ${set.id}`);
        toast('Autoevaluación guardada.');
      } catch (e) {
        // keep it pending so the next sync uploads it
        att.uploaded = false;
        att.uploadError = 'Autoevaluación sin subir: se sube sola al volver internet.';
        saveAttempt(att);
        toast('Sin conexión: la autoevaluación queda guardada y se sube sola después.');
      }
    }, 1500);
  }
  const retry = view.querySelector('#retry');
  if (retry) retry.addEventListener('click', async () => { await uploadAttempt(set, att, toast); renderResults(view, setId, { navigate, toast }); });
  view.querySelector('#export').addEventListener('click', async () => {
    const data = buildAnswerJson(set, att);
    data.images = {};
    for (const it of set.items) {
      const meta = att.items[it.id] || {};
      if (meta.canvas) data.images[`${it.id}-canvas.png`] = await getImage(imgKey(att, it.id, 'canvas'));
      if (meta.photo) data.images[`${it.id}-photo.jpg`] = await getImage(imgKey(att, it.id, 'photo'));
    }
    downloadJson(data, `${set.id}-${att.attemptId}.json`);
  });
  view.querySelector('#redo').addEventListener('click', () => {
    if (!confirm('¿Empezar un intento nuevo? El intento actual ya está guardado en el repo (si se subió).')) return;
    discardAttempt(setId);
    navigate(`#/set/${setId}`);
  });
}

function firstLine(s) { return String(s || '').split('\n')[0].slice(0, 160); }
function fmtPts(x) { return Math.round(x * 10) / 10; }

export function downloadJson(obj, name) {
  const blob = new Blob([JSON.stringify(obj, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a);
  a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}

// Upload all pending attempts (called by "Sincronizar" and automatically when the connection returns)
export async function syncPending(toast) {
  const sets = await loadSetsList(true);
  let n = 0;
  for (const s of sets) {
    const att = getAttempt(s.id);
    if (att && att.submittedAt && !att.uploaded) {
      const ok = await uploadAttempt(s, att, null);
      if (ok) n++;
    }
  }
  return n;
}

// Number of submitted attempts not yet in the repo
export function pendingCount() {
  return getLocal('cache:sets', []).filter(s => {
    const att = getAttempt(s.id);
    return att && att.submittedAt && !att.uploaded;
  }).length;
}

// Download sets and answer keys while online, so sets can be solved and graded offline
export async function prefetchForOffline() {
  if (!gh.hasToken() || !navigator.onLine) return;
  const sets = await loadSetsList(true);
  for (const s of sets) {
    try {
      const sol = await gh.readJson(`solutions/${s.id}.json`);
      if (sol) { memo.solutions[s.id] = sol; setLocal(`cache:sol:${s.id}`, sol); }
    } catch (e) { console.warn(e); }
  }
}
