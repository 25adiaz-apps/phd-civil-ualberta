// Service worker: network-first for app files (always fresh when online), cache fallback offline.
// On install it downloads the whole app (pages, content, libraries, fonts) so every section works offline.
const CACHE = 'srx-v4';
const CDN = ['cdn.jsdelivr.net'];

const APP_FILES = [
  './', 'index.html', 'manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-512.png',
  'css/app.css',
  'js/main.js', 'js/config.js', 'js/numerics.js', 'js/store.js', 'js/github.js', 'js/render.js',
  'js/widgets.js', 'js/canvas.js', 'js/exercises.js', 'js/pages.js',
  'content/bank.json', 'content/cheatsheet.md', 'content/concepts.json', 'content/examday.md',
  'content/nomenclature.json', 'content/traps.json',
  ...Array.from({ length: 13 }, (_, i) => `content/modules/M${String(i).padStart(2, '0')}.md`)
];

const KATEX = 'https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/';
const KATEX_FONTS = [
  'AMS-Regular', 'Caligraphic-Bold', 'Caligraphic-Regular', 'Fraktur-Bold', 'Fraktur-Regular',
  'Main-Bold', 'Main-BoldItalic', 'Main-Italic', 'Main-Regular', 'Math-BoldItalic', 'Math-Italic',
  'SansSerif-Bold', 'SansSerif-Italic', 'SansSerif-Regular', 'Script-Regular',
  'Size1-Regular', 'Size2-Regular', 'Size3-Regular', 'Size4-Regular', 'Typewriter-Regular'
];
const CDN_FILES = [
  KATEX + 'katex.min.css', KATEX + 'katex.min.js',
  'https://cdn.jsdelivr.net/npm/markdown-it@14.1.0/dist/markdown-it.min.js',
  ...KATEX_FONTS.map(f => `${KATEX}fonts/KaTeX_${f}.woff2`)
];

async function precache() {
  const c = await caches.open(CACHE);
  // one failing file must not block the rest
  await Promise.allSettled([
    ...APP_FILES.map(u => fetch(new Request(u, { cache: 'reload' })).then(r => r.ok && c.put(u, r))),
    ...CDN_FILES.map(u => c.match(u).then(hit => hit || fetch(u, { mode: 'cors' }).then(r => r.ok && c.put(u, r))))
  ]);
}

self.addEventListener('install', (e) => { self.skipWaiting(); e.waitUntil(precache()); });
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  if (url.hostname === 'api.github.com') return; // never cache private data
  const isCdn = CDN.includes(url.hostname);
  if (isCdn) {
    // cache-first for pinned CDN libraries
    e.respondWith(caches.open(CACHE).then(async (c) => {
      const hit = await c.match(e.request, { ignoreVary: true });
      if (hit) return hit;
      const res = await fetch(e.request);
      if (res.ok) c.put(e.request, res.clone());
      return res;
    }));
    return;
  }
  if (url.origin !== self.location.origin) return;
  // network-first for the app itself
  // 'no-cache' revalidates with the server every time, so new versions appear right after publishing
  e.respondWith(fetch(e.request, { cache: 'no-cache' }).then((res) => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return res;
  }).catch(() => caches.match(e.request, { ignoreSearch: true, ignoreVary: true })));
});
