// Content rendering: markdown + KaTeX math + custom ::: blocks (concept, formula, trap, check, widget...).
import { mountWidget } from './widgets.js';

let md = null;
function getMd() {
  if (!md) {
    md = window.markdownit({ html: true, linkify: false, typographer: false, breaks: false });
  }
  return md;
}

const BLOCK_LABELS = {
  idea: 'En 30 segundos',
  formula: 'Fórmula',
  trap: 'Trampa',
  prof: 'Lo que dijo el profesor',
  tip: 'Consejo de examen',
  errata: 'Ojo con la diapositiva',
  check: 'Predice y verifica',
  details: 'Detalle'
};

const BLOCK_ICONS = {
  idea: '💡', formula: 'ƒ', trap: '⚠️', prof: '🎓', tip: '🎯', errata: '🩹', check: '❓', details: '▸'
};

// ---------- math protection ----------
function protectMath(src) {
  const store = [];
  let out = src.replace(/\$\$([\s\S]+?)\$\$/g, (m, tex) => {
    store.push({ tex, display: true });
    return `\n\nMATHPH${store.length - 1}X\n\n`;
  });
  out = out.replace(/(^|[^\\$])\$([^\$\n]+?)\$/g, (m, pre, tex) => {
    store.push({ tex, display: false });
    return `${pre}MATHPH${store.length - 1}X`;
  });
  return { text: out, store };
}

function restoreMath(html, store) {
  // display math that ended up alone in a paragraph
  html = html.replace(/<p>\s*MATHPH(\d+)X\s*<\/p>/g, (m, i) => katexHtml(store[+i].tex, true));
  html = html.replace(/MATHPH(\d+)X/g, (m, i) => katexHtml(store[+i].tex, store[+i].display));
  return html;
}

function katexHtml(tex, display) {
  try {
    return window.katex.renderToString(tex, { displayMode: display, throwOnError: false, strict: 'ignore' });
  } catch (e) {
    return `<code>${escapeHtml(tex)}</code>`;
  }
}

export function escapeHtml(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// Render a markdown fragment (with math) to HTML
export function mdToHtml(src) {
  if (src === null || src === undefined) return '';
  const { text, store } = protectMath(String(src));
  const html = getMd().render(text);
  return restoreMath(html, store);
}

// Inline rendering (no wrapping <p>)
export function mdInline(src) {
  if (src === null || src === undefined) return '';
  const { text, store } = protectMath(String(src));
  const html = getMd().renderInline(text);
  return restoreMath(html, store);
}

// Plain-text label (no markdown) with $...$ math -> HTML
export function texHtml(src) {
  if (src === null || src === undefined) return '';
  return String(src).split(/(\$[^$\n]+?\$)/g)
    .map(p => /^\$[^$\n]+\$$/.test(p) ? katexHtml(p.slice(1, -1), false) : escapeHtml(p)).join('');
}

// Render $...$ / $$...$$ found in the text nodes of an already-built DOM subtree (widgets, labels)
const SKIP_TAGS = new Set(['SCRIPT', 'STYLE', 'TEXTAREA', 'INPUT', 'CODE', 'PRE', 'OPTION']);
export function typesetText(root) {
  if (!root || !window.katex) return;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode(n) {
      if (!n.nodeValue.includes('$')) return NodeFilter.FILTER_REJECT;
      for (let p = n.parentNode; p && p !== root.parentNode; p = p.parentNode) {
        if (p.nodeType === 1 && (SKIP_TAGS.has(p.tagName) || p.classList.contains('katex') || p.namespaceURI === 'http://www.w3.org/2000/svg')) return NodeFilter.FILTER_REJECT;
      }
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const n of nodes) {
    const parts = n.nodeValue.split(/(\$\$[^$]+?\$\$|\$[^$\n]+?\$)/g);
    if (parts.length < 2) continue;
    const span = document.createElement('span');
    span.innerHTML = parts.map(p => {
      if (/^\$\$[^$]+\$\$$/.test(p)) return katexHtml(p.slice(2, -2), true);
      if (/^\$[^$\n]+\$$/.test(p)) return katexHtml(p.slice(1, -1), false);
      return escapeHtml(p);
    }).join('');
    n.replaceWith(...span.childNodes);
  }
}

// ---------- front matter ----------
function parseFrontMatter(src) {
  const meta = {};
  // Header delimited by +++ (Jekyll would process files starting with ---); --- still accepted
  const m = /^(?:---|\+\+\+)\s*\r?\n([\s\S]*?)\r?\n(?:---|\+\+\+)\s*\r?\n?/.exec(src);
  if (!m) return { meta, body: src };
  m[1].split('\n').forEach(line => {
    const k = /^([\w-]+)\s*:\s*(.*)$/.exec(line.trim());
    if (k) meta[k[1]] = k[2].trim();
  });
  return { meta, body: src.slice(m[0].length) };
}

// ---------- block parsing ----------
function splitBlocks(body) {
  const lines = body.replace(/\r\n/g, '\n').split('\n');
  const parts = [];
  let buf = [];
  let cur = null;
  for (const line of lines) {
    if (!cur) {
      const open = /^:::\s*([\w-]+)\s*(.*)$/.exec(line);
      if (open && open[1] !== '') {
        if (buf.length) { parts.push({ type: 'md', text: buf.join('\n') }); buf = []; }
        cur = { type: open[1], args: open[2] || '', lines: [] };
        continue;
      }
      buf.push(line);
    } else {
      if (/^:::\s*$/.test(line)) {
        parts.push(cur);
        cur = null;
        continue;
      }
      cur.lines.push(line);
    }
  }
  if (cur) parts.push(cur);
  if (buf.length) parts.push({ type: 'md', text: buf.join('\n') });
  return parts;
}

function extractAnchor(title) {
  const m = /\s*\{#([\w-]+)\}\s*$/.exec(title || '');
  if (!m) return { title: (title || '').trim(), anchor: null };
  return { title: title.slice(0, m.index).trim(), anchor: m[1] };
}

let checkCounter = 0;

function renderBlock(b) {
  const inner = b.lines.join('\n');
  const { title, anchor } = extractAnchor(b.args);
  const idAttr = anchor ? ` id="${anchor}"` : '';
  switch (b.type) {
    case 'concept':
      return `<section class="blk concept"${idAttr}><h3 class="concept-title">${mdInline(title)}</h3><div class="concept-body">${mdToHtml(inner)}</div></section>`;
    case 'check':
      return renderCheck(inner, idAttr);
    case 'widget': {
      const name = (b.args || '').trim().split(/\s+/)[0];
      const params = inner.trim() || '{}';
      return `<div class="widget-host" data-widget="${escapeHtml(name)}" data-params='${escapeHtml(params)}'${idAttr}></div>`;
    }
    case 'details':
      return `<details class="blk details"${idAttr}><summary>${mdInline(title || 'Ver más')}</summary><div class="blk-body">${mdToHtml(inner)}</div></details>`;
    case 'idea': case 'formula': case 'trap': case 'prof': case 'tip': case 'errata': {
      const head = `<div class="blk-head"><span class="blk-icon">${BLOCK_ICONS[b.type]}</span><span class="blk-type">${BLOCK_LABELS[b.type]}</span>${title ? `<span class="blk-title">${mdInline(title)}</span>` : ''}</div>`;
      return `<div class="blk ${b.type}"${idAttr}>${head}<div class="blk-body">${mdToHtml(inner)}</div></div>`;
    }
    default:
      return `<div class="blk"${idAttr}><div class="blk-body">${mdToHtml(inner)}</div></div>`;
  }
}

function renderCheck(inner, idAttr) {
  const lines = inner.split('\n');
  const q = [];
  const opts = [];
  let expl = [];
  let inExpl = false;
  for (const line of lines) {
    if (inExpl) { expl.push(line); continue; }
    const o = /^\s*-\s*\[( |x|X)\]\s*(.*)$/.exec(line);
    if (o) { opts.push({ correct: o[1].toLowerCase() === 'x', text: o[2] }); continue; }
    const e = /^\s*>>>\s?(.*)$/.exec(line);
    if (e) { inExpl = true; expl.push(e[1]); continue; }
    q.push(line);
  }
  const cid = `chk${++checkCounter}`;
  let body = `<div class="check-q">${mdToHtml(q.join('\n'))}</div>`;
  if (opts.length) {
    body += `<div class="check-opts">` + opts.map((o, i) =>
      `<button class="check-opt" data-correct="${o.correct ? 1 : 0}" data-i="${i}">${mdInline(o.text)}</button>`).join('') + `</div>`;
  } else {
    body += `<button class="btn btn-ghost check-reveal">Ver respuesta</button>`;
  }
  body += `<div class="check-expl" hidden>${mdToHtml(expl.join('\n'))}</div>`;
  return `<div class="blk check" data-cid="${cid}"${idAttr}><div class="blk-head"><span class="blk-icon">❓</span><span class="blk-type">Pregunta rápida</span><span class="blk-title">Predice y verifica</span></div><div class="blk-body">${body}</div></div>`;
}

// Render a full module file -> {meta, html}
export function renderModule(src) {
  const { meta, body } = parseFrontMatter(src);
  const parts = splitBlocks(body);
  let html = parts.map(p => p.type === 'md' ? mdToHtml(p.text) : renderBlock(p)).join('\n');
  // heading anchors: "## Title {#id}"
  html = html.replace(/<(h[1-4])>([\s\S]*?)\s*\{#([\w-]+)\}\s*<\/\1>/g, (m, tag, text, id) => `<${tag} id="${id}">${text}</${tag}>`);
  return { meta, html };
}

// Render arbitrary markdown with blocks (used for pages like cheat sheet / strategy)
export function renderRich(src) {
  return renderModule(src).html;
}

// Wrap each "##" section (heading + everything until the next h2) in a delimited container
export function groupSections(root) {
  if (root.dataset.grouped) return;
  root.dataset.grouped = '1';
  const nodes = Array.from(root.childNodes);
  const frag = document.createDocumentFragment();
  const intro = document.createElement('div');
  intro.className = 'mod-intro';
  let body = null;
  for (const n of nodes) {
    if (n.nodeType === 1 && n.tagName === 'H2') {
      const sec = document.createElement('section');
      sec.className = 'mod-section';
      if (n.id) { sec.id = n.id; n.removeAttribute('id'); }
      const head = document.createElement('div');
      head.className = 'mod-sec-head';
      // "1. Title" -> numbered badge + title; the title text is always ONE span (flex item)
      const m = /^\s*(\d+)\.\s*/.exec(n.textContent);
      const inner = n.innerHTML.replace(/^\s*\d+\.\s*/, '');
      n.innerHTML = (m ? `<span class="sec-num">${m[1]}</span>` : '') + `<span class="sec-text">${m ? inner : n.innerHTML}</span>`;
      head.appendChild(n);
      body = document.createElement('div');
      body.className = 'mod-sec-body';
      sec.append(head, body);
      frag.appendChild(sec);
    } else if (body) {
      body.appendChild(n);
    } else {
      intro.appendChild(n);
    }
  }
  root.innerHTML = '';
  if (intro.childNodes.length) root.appendChild(intro);
  root.appendChild(frag);
}

// ---------- DOM enhancement after insertion ----------
const CONCEPT_SECTIONS = {
  'qué es': { key: 'que', open: true, label: 'Qué es' },
  'para qué sirve': { key: 'para', open: true, label: 'Para qué sirve' },
  'cuándo aplica': { key: 'aplica', open: false, label: '✅ Cuándo aplica' },
  'cuándo no aplica': { key: 'noaplica', open: false, label: '⛔ Cuándo NO' },
  'trampa': { key: 'trampa', open: false, label: '⚠️ Trampa' },
  'lo que dijo el profesor': { key: 'prof', open: false, label: '🎓 Profesor' }
};

function enhanceConcept(sec) {
  const body = sec.querySelector('.concept-body');
  if (!body || body.dataset.done) return;
  body.dataset.done = '1';
  const children = Array.from(body.childNodes);
  const groups = [];
  let cur = { head: null, nodes: [] };
  for (const node of children) {
    if (node.nodeType === 1 && node.tagName === 'H4') {
      groups.push(cur);
      cur = { head: node.textContent.trim(), nodes: [] };
    } else {
      cur.nodes.push(node);
    }
  }
  groups.push(cur);
  body.innerHTML = '';
  const openArea = document.createElement('div');
  openArea.className = 'concept-open';
  const chips = document.createElement('div');
  chips.className = 'concept-chips';
  const panels = document.createElement('div');
  panels.className = 'concept-panels';
  for (const g of groups) {
    if (!g.head) {
      g.nodes.forEach(n => openArea.appendChild(n));
      continue;
    }
    const info = CONCEPT_SECTIONS[g.head.toLowerCase()] || { key: g.head, open: false, label: g.head };
    if (info.open) {
      const h = document.createElement('div');
      h.className = 'concept-sub';
      h.textContent = info.label;
      openArea.appendChild(h);
      g.nodes.forEach(n => openArea.appendChild(n));
    } else {
      const chip = document.createElement('button');
      chip.className = `chip chip-${info.key}`;
      chip.textContent = info.label;
      const panel = document.createElement('div');
      panel.className = `concept-panel panel-${info.key}`;
      panel.hidden = true;
      g.nodes.forEach(n => panel.appendChild(n));
      chip.addEventListener('click', () => {
        const willOpen = panel.hidden;
        panel.hidden = !willOpen;
        chip.classList.toggle('active', willOpen);
      });
      chips.appendChild(chip);
      panels.appendChild(panel);
    }
  }
  body.appendChild(openArea);
  if (chips.childNodes.length) {
    body.appendChild(chips);
    body.appendChild(panels);
  }
}

function enhanceCheck(el) {
  if (el.dataset.done) return;
  el.dataset.done = '1';
  const expl = el.querySelector('.check-expl');
  el.querySelectorAll('.check-opt').forEach(btn => {
    btn.addEventListener('click', () => {
      if (el.dataset.answered) return;
      el.dataset.answered = '1';
      const ok = btn.dataset.correct === '1';
      btn.classList.add(ok ? 'right' : 'wrong');
      el.querySelectorAll('.check-opt').forEach(b => { if (b.dataset.correct === '1') b.classList.add('right'); b.disabled = true; });
      if (expl) expl.hidden = false;
      el.classList.add(ok ? 'is-right' : 'is-wrong');
    });
  });
  const reveal = el.querySelector('.check-reveal');
  if (reveal) reveal.addEventListener('click', () => { if (expl) expl.hidden = false; reveal.remove(); });
}

export function enhance(root) {
  root.querySelectorAll('section.concept').forEach(enhanceConcept);
  root.querySelectorAll('.blk.check').forEach(enhanceCheck);
  root.querySelectorAll('.widget-host').forEach(el => {
    if (el.dataset.mounted) return;
    el.dataset.mounted = '1';
    let params = {};
    try { params = JSON.parse(el.dataset.params || '{}'); } catch (e) { params = {}; }
    mountWidget(el, el.dataset.widget, params);
  });
  root.querySelectorAll('a[href^="http"]').forEach(a => { a.target = '_blank'; a.rel = 'noopener'; });
}
