// App shell: router, navigation, theme, toasts, service worker.
import { CONFIG } from './config.js';
import { getLocal, setLocal } from './store.js';
import * as gh from './github.js';
import { renderSetRunner, renderResults, syncPending, pendingCount, prefetchForOffline } from './exercises.js';
import {
  renderHome, renderExercises, renderDiagnostics, renderDiagnostic, renderStudyIndex, renderStudyModule,
  renderTraps, renderBank, renderRichPage, renderGlossary, renderTools, renderSettings
} from './pages.js';
import { renderGym, syncGym } from './gym.js';

const view = document.getElementById('view');
const nav = document.getElementById('nav');

const NAV = [
  ['#/', '🏠', 'Inicio'],
  ['#/ejercicios', '📝', 'Ejercicios'],
  ['#/gimnasio', '🏋️', 'Gimnasio de cálculo'],
  ['#/banco', '⚡', 'Banco rápido'],
  ['#/estudio', '📚', 'Estudio'],
  ['#/trampas', '⚠️', 'Trampas'],
  ['#/examen', '🎯', 'Día del examen'],
  ['#/glosario', '🔤', 'Nomenclatura'],
  ['#/herramientas', '🧮', 'Herramientas'],
  ['#/ajustes', '⚙️', 'Ajustes']
];

function buildNav() {
  const online = navigator.onLine;
  const pending = pendingCount() + (getLocal('bank-dirty', false) ? 1 : 0) + (getLocal('gym-dirty', false) ? 1 : 0);
  let status = !gh.hasToken() ? 'Sin token' : online ? 'Conectado a GitHub' : 'Sin conexión: todo se guarda aquí';
  if (pending) status += ` · ${pending} por subir`;
  nav.innerHTML = NAV.map(([h, i, t]) => `<a href="${h}" class="nav-link" data-h="${h}"><span class="nav-ico">${i}</span><span>${t}</span></a>`).join('') +
    `<div class="nav-foot"><span class="dot ${gh.hasToken() && online ? 'on' : 'off'}"></span>${status}</div>`;
}

// Upload whatever was saved offline: submitted attempts, self-assessments and the bank log
let syncing = false;
async function syncAll() {
  if (syncing || !gh.hasToken() || !navigator.onLine) return;
  syncing = true;
  try {
    const n = await syncPending(null);
    let bank = false;
    if (getLocal('bank-dirty', false)) {
      await gh.putJson('answers/bank-log.json', { updated: new Date().toISOString(), boxes: getLocal('bank-boxes', {}), log: getLocal('bank-log', []) }, 'Bank practice log');
      setLocal('bank-dirty', false);
      bank = true;
    }
    const gym = await syncGym();
    if (n || bank || gym) toast(`✅ Sincronizado al volver la conexión${n ? `: ${n} intento(s)` : ''}${bank ? (n ? ' y' : ':') + ' registro del banco' : ''}${gym ? ' y gimnasio' : ''}.`);
    buildNav();
    await prefetchForOffline();
  } catch (e) { console.warn('sync', e); }
  syncing = false;
  buildNav();
}

export function toast(msg) {
  const t = document.createElement('div');
  t.className = 'toast';
  t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(() => t.classList.add('show'), 10);
  setTimeout(() => { t.classList.remove('show'); setTimeout(() => t.remove(), 400); }, 3200);
}

function navigate(h) {
  if (location.hash === h) route(); else location.hash = h;
}

export function applyTheme() {
  const t = getLocal('theme', 'auto');
  document.documentElement.dataset.theme = t === 'auto' ? '' : t;
  if (t === 'auto') document.documentElement.removeAttribute('data-theme');
}

async function route() {
  const hash = location.hash || '#/';
  const [pathPart, query] = hash.slice(1).split('?');
  const parts = pathPart.split('/').filter(Boolean);
  document.body.classList.remove('nav-open');
  nav.querySelectorAll('.nav-link').forEach(a => {
    const h = a.dataset.h;
    a.classList.toggle('active', h === '#/' ? parts.length === 0 : hash.startsWith(h));
  });
  const ctx = { navigate, toast, applyTheme };
  view.classList.add('loading');
  try {
    const [p0, p1, p2] = parts;
    if (!p0) await renderHome(view);
    else if (p0 === 'estudio' && !p1) await renderStudyIndex(view);
    else if (p0 === 'estudio') await renderStudyModule(view, p1, p2);
    else if (p0 === 'trampas') await renderTraps(view);
    else if (p0 === 'ejercicios') await renderExercises(view, ctx);
    else if (p0 === 'set') await renderSetRunner(view, p1, ctx);
    else if (p0 === 'resultado') await renderResults(view, p1, ctx);
    else if (p0 === 'banco') await renderBank(view, query, ctx);
    else if (p0 === 'gimnasio') await renderGym(view, p1, ctx);
    else if (p0 === 'examen') await renderRichPage(view, 'examday.md', { checklistKey: 'examday-check' });
    else if (p0 === 'glosario') await renderGlossary(view);
    else if (p0 === 'herramientas') renderTools(view);
    else if (p0 === 'ajustes') { renderSettings(view, ctx); }
    else if (p0 === 'diagnosticos') await renderDiagnostics(view);
    else if (p0 === 'diagnostico') await renderDiagnostic(view, p1);
    else view.innerHTML = '<div class="card"><h1>No encontrado</h1><a href="#/">Ir al inicio</a></div>';
  } catch (e) {
    console.error(e);
    view.innerHTML = `<div class="card"><h1>Algo salió mal</h1><p>${e.message}</p><p class="muted">${navigator.onLine ? '' : 'Sin conexión: los diagnósticos necesitan internet; el resto de la app funciona igual.'}</p></div>`;
  }
  view.classList.remove('loading');
  buildNav();
  if (!(parts[0] === 'estudio' && parts[2])) window.scrollTo(0, 0);
}

document.getElementById('menu').addEventListener('click', () => document.body.classList.toggle('nav-open'));
document.getElementById('scrim').addEventListener('click', () => document.body.classList.remove('nav-open'));
window.addEventListener('hashchange', route);
window.addEventListener('online', () => { buildNav(); toast('Conexión recuperada: sincronizando…'); syncAll(); });
window.addEventListener('offline', () => { buildNav(); toast('Sin conexión: puedes seguir; todo se guarda en este dispositivo.'); });
applyTheme();
buildNav();
route();
syncAll();

if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => r.update()).catch(e => console.warn('SW', e));
  // reload once when a new service worker takes control, so the newest files are used
  let reloaded = false;
  navigator.serviceWorker.addEventListener('controllerchange', () => { if (!reloaded) { reloaded = true; location.reload(); } });
}
document.title = CONFIG.appName;
