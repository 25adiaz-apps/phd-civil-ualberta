// GitHub Contents API client for the private data repository.
import { CONFIG } from './config.js';
import { getLocal, setLocal } from './store.js';

const API = 'https://api.github.com';

export function getToken() {
  return getLocal('token', '') || '';
}

export function setToken(token) {
  setLocal('token', (token || '').trim());
}

export function hasToken() {
  return getToken().length > 10;
}

function repoPath(path) {
  return `${API}/repos/${CONFIG.dataOwner}/${CONFIG.dataRepo}/contents/${path.split('/').map(encodeURIComponent).join('/')}`;
}

function headers(extra = {}) {
  return Object.assign({
    'Authorization': `Bearer ${getToken()}`,
    'X-GitHub-Api-Version': '2022-11-28'
  }, extra);
}

// Read a text file; returns null if it does not exist
export async function readText(path) {
  const res = await fetch(`${repoPath(path)}?ref=${CONFIG.dataBranch}&t=${Date.now()}`, {
    headers: headers({ 'Accept': 'application/vnd.github.raw+json' }),
    cache: 'no-store'
  });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`GitHub ${res.status} al leer ${path}`);
  return await res.text();
}

export async function readJson(path) {
  const txt = await readText(path);
  return txt === null ? null : JSON.parse(txt);
}

// List a directory; returns [] if it does not exist
export async function listDir(path) {
  const res = await fetch(`${repoPath(path)}?ref=${CONFIG.dataBranch}&t=${Date.now()}`, {
    headers: headers({ 'Accept': 'application/vnd.github+json' }),
    cache: 'no-store'
  });
  if (res.status === 404) return [];
  if (!res.ok) throw new Error(`GitHub ${res.status} al listar ${path}`);
  const data = await res.json();
  return Array.isArray(data) ? data : [];
}

async function getSha(path) {
  const res = await fetch(`${repoPath(path)}?ref=${CONFIG.dataBranch}&t=${Date.now()}`, {
    headers: headers({ 'Accept': 'application/vnd.github+json' }),
    cache: 'no-store'
  });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`GitHub ${res.status}`);
  const data = await res.json();
  return data.sha || null;
}

// Create or update a file from base64 content
export async function putBase64(path, base64, message) {
  for (let attempt = 0; attempt < 3; attempt++) {
    const sha = await getSha(path);
    const body = { message, content: base64, branch: CONFIG.dataBranch };
    if (sha) body.sha = sha;
    const res = await fetch(repoPath(path), {
      method: 'PUT',
      headers: headers({ 'Accept': 'application/vnd.github+json', 'Content-Type': 'application/json' }),
      body: JSON.stringify(body)
    });
    if (res.ok) return await res.json();
    // 409/422 usually means the sha changed in between: retry
    if (res.status !== 409 && res.status !== 422) {
      const txt = await res.text();
      throw new Error(`GitHub ${res.status} al guardar ${path}: ${txt.slice(0, 200)}`);
    }
  }
  throw new Error(`No se pudo guardar ${path} (conflicto)`);
}

export function utf8ToBase64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = '';
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {
    bin += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
  }
  return btoa(bin);
}

export async function putJson(path, obj, message) {
  return putBase64(path, utf8ToBase64(JSON.stringify(obj, null, 2)), message);
}

// dataUrl (data:image/png;base64,....) -> stored as binary image file
export async function putDataUrl(path, dataUrl, message) {
  const base64 = dataUrl.split(',')[1];
  return putBase64(path, base64, message);
}

// Quick connection check: returns {ok, message}
export async function testConnection() {
  if (!hasToken()) return { ok: false, message: 'No hay token guardado.' };
  try {
    const res = await fetch(`${API}/repos/${CONFIG.dataOwner}/${CONFIG.dataRepo}`, {
      headers: headers({ 'Accept': 'application/vnd.github+json' }), cache: 'no-store'
    });
    if (res.status === 401) return { ok: false, message: 'Token inválido o vencido (401).' };
    if (res.status === 404) return { ok: false, message: 'El token no tiene acceso al repo de datos (404).' };
    if (!res.ok) return { ok: false, message: `Error ${res.status}.` };
    const data = await res.json();
    const canPush = data.permissions ? data.permissions.push : true;
    return { ok: true, message: canPush ? 'Conectado: lectura y escritura OK.' : 'Conectado, pero sin permiso de escritura (revisa Contents: Read and write).' };
  } catch (e) {
    return { ok: false, message: 'Sin conexión: ' + e.message };
  }
}
