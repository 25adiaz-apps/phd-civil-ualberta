// Interactive widgets for the ML course (pure SVG + range sliders, touch friendly).
import { rng, fmt } from './numerics.js';
import { typesetText } from './render.js';

// ---------------------------------------------------------------- helpers
const NS = 'http://www.w3.org/2000/svg';

function el(tag, attrs = {}, html) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'class') e.className = v; else e.setAttribute(k, v);
  }
  if (html !== undefined) e.innerHTML = html;
  return e;
}

function svg(tag, attrs = {}) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  return e;
}

// Minimal TeX -> SVG tspans for plot labels ($...$ inside the label): Greek, sub/superscripts, hats, \text
const TEX_SYM = {
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', varepsilon: 'ε', zeta: 'ζ', eta: 'η', theta: 'θ',
  kappa: 'κ', lambda: 'λ', mu: 'μ', nu: 'ν', xi: 'ξ', pi: 'π', rho: 'ρ', sigma: 'σ', tau: 'τ', phi: 'ϕ', varphi: 'φ',
  chi: 'χ', psi: 'ψ', omega: 'ω', Gamma: 'Γ', Delta: 'Δ', Theta: 'Θ', Lambda: 'Λ', Sigma: 'Σ', Phi: 'Φ', Psi: 'Ψ', Omega: 'Ω',
  le: '≤', leq: '≤', ge: '≥', geq: '≥', neq: '≠', approx: '≈', times: '×', cdot: '·', infty: '∞', in: '∈', mid: '|',
  to: '→', rightarrow: '→', leftrightarrow: '↔', propto: '∝', sim: '~', '|': '‖', ln: 'ln', exp: 'exp', log: 'log', max: 'max', min: 'min'
};
const UPRIGHT_FN = new Set(['ln', 'exp', 'log', 'max', 'min']);
function texTokens(src) {
  // returns [{t: text, italic, shift: 0|-1|1}]
  const out = [];
  let i = 0;
  function group() {
    // read one argument: {...} or a single token
    if (src[i] === '{') {
      let depth = 0, j = i;
      for (; j < src.length; j++) { if (src[j] === '{') depth++; else if (src[j] === '}' && --depth === 0) break; }
      const inner = src.slice(i + 1, j); i = j + 1; return inner;
    }
    if (src[i] === '\\') { const m = /^\\([A-Za-z]+|.)/.exec(src.slice(i)); i += m[0].length; return m[0]; }
    return src[i++];
  }
  function emit(str, shift) {
    for (const tk of texTokens(str)) out.push(Object.assign(tk, { shift: tk.shift || shift }));
  }
  while (i < src.length) {
    const c = src[i];
    if (c === '_' || c === '^') { i++; emit(group(), c === '_' ? 1 : -1); continue; }
    if (c === '{' || c === '}') { i++; continue; }
    if (c === ' ') { i++; continue; }
    if (c === '\\') {
      const m = /^\\([A-Za-z]+|.)/.exec(src.slice(i)); i += m[0].length;
      const name = m[1];
      if (name === 'text' || name === 'mathrm') { out.push({ t: group(), italic: false }); continue; }
      if (name === 'hat' || name === 'bar' || name === 'tilde') {
        const arg = texTokens(group());
        const mark = name === 'hat' ? '̂' : name === 'bar' ? '̄' : '̃';
        if (arg.length) arg[arg.length - 1].t += mark;
        out.push(...arg); continue;
      }
      if (name === ',' || name === ';' || name === ' ' || name === '!') { if (name !== '!') out.push({ t: ' ', italic: false }); continue; }
      const sym = TEX_SYM[name];
      out.push({ t: sym !== undefined ? sym : name, italic: !UPRIGHT_FN.has(name) && /^[a-z]+$/.test(name) && name.length > 1 ? true : false });
      continue;
    }
    if (c === '-') { out.push({ t: '−', italic: false }); i++; continue; }
    out.push({ t: c, italic: /[A-Za-z]/.test(c) }); i++;
  }
  return out;
}
function setSvgText(t, str) {
  t.textContent = '';
  if (!String(str).includes('$')) { t.textContent = str; return; }
  let shift = 0;
  String(str).split(/(\$[^$]+?\$)/g).forEach(part => {
    const math = /^\$[^$]+\$$/.test(part);
    const toks = math ? texTokens(part.slice(1, -1)) : [{ t: part, italic: false }];
    for (const tk of toks) {
      if (!tk.t) continue;
      const s = svg('tspan');
      const want = tk.shift || 0;
      if (want !== shift) { s.setAttribute('dy', `${(want - shift) * 0.35}em`); shift = want; }
      if (want) s.setAttribute('font-size', '75%');
      if (tk.italic) s.setAttribute('font-style', 'italic');
      s.textContent = tk.t;
      t.appendChild(s);
    }
  });
  if (shift) { const s = svg('tspan'); s.setAttribute('dy', `${-shift * 0.35}em`); s.textContent = '​'; t.appendChild(s); }
}

function niceTicks(min, max, count = 5) {
  const span = max - min;
  if (span <= 0) return [min];
  const step0 = span / count;
  const mag = Math.pow(10, Math.floor(Math.log10(step0)));
  const err = step0 / mag;
  const step = (err >= 7.5 ? 10 : err >= 3.5 ? 5 : err >= 1.5 ? 2 : 1) * mag;
  const ticks = [];
  for (let v = Math.ceil(min / step) * step; v <= max + step * 1e-9; v += step) ticks.push(+v.toPrecision(12));
  return ticks;
}

class Plot {
  constructor(host, o) {
    this.o = Object.assign({ w: 560, h: 300, ml: 52, mr: 14, mt: 14, mb: 40, logy: false, logx: false, square: false }, o);
    const { w, h } = this.o;
    this.svg = svg('svg', { viewBox: `0 0 ${w} ${h}`, class: 'plot', preserveAspectRatio: 'xMidYMid meet' });
    host.appendChild(this.svg);
    this.g = svg('g');
    this.svg.appendChild(this.g);
  }
  set(o) { Object.assign(this.o, o); }
  tx(v) { return this.o.logx ? Math.log10(Math.max(v, 1e-300)) : v; }
  ty(v) { return this.o.logy ? Math.log10(Math.max(v, 1e-300)) : v; }
  sx(x) {
    const { w, ml, mr, xmin, xmax } = this.o;
    const a = this.tx(xmin), b = this.tx(xmax);
    return ml + (this.tx(x) - a) / (b - a) * (w - ml - mr);
  }
  sy(y) {
    const { h, mt, mb, ymin, ymax } = this.o;
    const a = this.ty(ymin), b = this.ty(ymax);
    return h - mb - (this.ty(y) - a) / (b - a) * (h - mt - mb);
  }
  clear() { this.g.innerHTML = ''; }
  axes(xlabel = '', ylabel = '', opts = {}) {
    const { w, h, ml, mr, mt, mb, xmin, xmax, ymin, ymax, logx, logy } = this.o;
    const ax = svg('g', { class: 'axes' });
    ax.appendChild(svg('rect', { x: ml, y: mt, width: w - ml - mr, height: h - mt - mb, class: 'frame' }));
    const xt = opts.hideX ? [] : (logx ? decadeTicks(xmin, xmax) : niceTicks(xmin, xmax, 6));
    const yt = logy ? decadeTicks(ymin, ymax) : niceTicks(ymin, ymax, 5);
    for (const t of xt) {
      const X = this.sx(t);
      ax.appendChild(svg('line', { x1: X, x2: X, y1: mt, y2: h - mb, class: 'grid' }));
      const tt = svg('text', { x: X, y: h - mb + 15, class: 'tick', 'text-anchor': 'middle' });
      setSvgText(tt, logx ? fmt(t, 1) : shortNum(t));
      ax.appendChild(tt);
    }
    for (const t of yt) {
      const Y = this.sy(t);
      ax.appendChild(svg('line', { x1: ml, x2: w - mr, y1: Y, y2: Y, class: 'grid' }));
      const tt = svg('text', { x: ml - 5, y: Y + 4, class: 'tick', 'text-anchor': 'end' });
      setSvgText(tt, logy ? fmt(t, 1) : shortNum(t));
      ax.appendChild(tt);
    }
    if (xlabel) {
      const t = svg('text', { x: (ml + w - mr) / 2, y: h - 6, class: 'axlabel', 'text-anchor': 'middle' });
      setSvgText(t, xlabel); ax.appendChild(t);
    }
    if (ylabel) {
      const t = svg('text', { x: 12, y: (mt + h - mb) / 2, class: 'axlabel', 'text-anchor': 'middle', transform: `rotate(-90 12 ${(mt + h - mb) / 2})` });
      setSvgText(t, ylabel); ax.appendChild(t);
    }
    this.g.appendChild(ax);
  }
  path(pts, cls, extra = {}) {
    const d = pts.filter(p => isFinite(p[0]) && isFinite(p[1]))
      .map((p, i) => `${i ? 'L' : 'M'}${this.sx(p[0]).toFixed(2)},${this.sy(p[1]).toFixed(2)}`).join('');
    const e = svg('path', Object.assign({ d, class: cls, fill: 'none' }, extra));
    this.g.appendChild(e);
    return e;
  }
  area(pts, cls, base = 0) {
    if (!pts.length) return;
    const d = `M${this.sx(pts[0][0])},${this.sy(base)}` +
      pts.map(p => `L${this.sx(p[0]).toFixed(2)},${this.sy(p[1]).toFixed(2)}`).join('') +
      `L${this.sx(pts[pts.length - 1][0])},${this.sy(base)}Z`;
    this.g.appendChild(svg('path', { d, class: cls }));
  }
  poly(pts, cls) {
    const d = pts.map((p, i) => `${i ? 'L' : 'M'}${this.sx(p[0]).toFixed(2)},${this.sy(p[1]).toFixed(2)}`).join('') + 'Z';
    this.g.appendChild(svg('path', { d, class: cls }));
  }
  line(x1, y1, x2, y2, cls) {
    this.g.appendChild(svg('line', { x1: this.sx(x1), y1: this.sy(y1), x2: this.sx(x2), y2: this.sy(y2), class: cls }));
  }
  dot(x, y, r, cls) {
    this.g.appendChild(svg('circle', { cx: this.sx(x), cy: this.sy(y), r, class: cls }));
  }
  circle(x, y, R, cls) {
    // radius in data units of x
    const r = Math.abs(this.sx(x + R) - this.sx(x));
    this.g.appendChild(svg('circle', { cx: this.sx(x), cy: this.sy(y), r, class: cls }));
  }
  text(x, y, str, cls = 'lbl', anchor = 'start') {
    const t = svg('text', { x: this.sx(x), y: this.sy(y), class: cls, 'text-anchor': anchor });
    setSvgText(t, str);
    this.g.appendChild(t);
  }
  arrow(x1, y1, x2, y2, cls) {
    const X1 = this.sx(x1), Y1 = this.sy(y1), X2 = this.sx(x2), Y2 = this.sy(y2);
    this.g.appendChild(svg('line', { x1: X1, y1: Y1, x2: X2, y2: Y2, class: cls }));
    const ang = Math.atan2(Y2 - Y1, X2 - X1);
    const L = 9;
    const p1 = [X2 - L * Math.cos(ang - 0.4), Y2 - L * Math.sin(ang - 0.4)];
    const p2 = [X2 - L * Math.cos(ang + 0.4), Y2 - L * Math.sin(ang + 0.4)];
    this.g.appendChild(svg('path', { d: `M${X2},${Y2}L${p1[0]},${p1[1]}L${p2[0]},${p2[1]}Z`, class: cls + ' head' }));
  }
  rectData(x, y, w, h, cls) {
    const X = this.sx(x), Y = this.sy(y + h);
    this.g.appendChild(svg('rect', { x: X, y: Y, width: Math.abs(this.sx(x + w) - X), height: Math.abs(this.sy(y) - Y), class: cls }));
  }
}

function decadeTicks(min, max) {
  const out = [];
  for (let e = Math.ceil(Math.log10(min)); e <= Math.floor(Math.log10(max)); e++) out.push(Math.pow(10, e));
  return out;
}

function shortNum(v) {
  if (Math.abs(v) >= 1e4 || (Math.abs(v) < 1e-2 && v !== 0)) {
    const [m, e] = v.toExponential(0).split('e');
    return `$${m}\\times10^{${+e}}$`;
  }
  return String(+v.toPrecision(4));
}

function slider(label, min, max, step, value, onInput, format = v => v) {
  const wrap = el('label', { class: 'w-slider' });
  const top = el('span', { class: 'w-slider-top' });
  const name = el('span', { class: 'w-slider-name' }, label);
  const val = el('span', { class: 'w-slider-val' }, format(value));
  top.append(name, val);
  const input = el('input', { type: 'range', min, max, step, value });
  input.addEventListener('input', () => { val.innerHTML = format(+input.value); onInput(+input.value); });
  wrap.append(top, input);
  wrap.set = (v) => { input.value = v; val.innerHTML = format(+v); };
  return wrap;
}

function button(text, onClick, cls = 'btn btn-small') {
  const b = el('button', { class: cls }, text);
  b.addEventListener('click', onClick);
  return b;
}

function seg(options, value, onChange) {
  const wrap = el('div', { class: 'w-seg' });
  options.forEach(([val, text]) => {
    const b = el('button', { class: 'w-seg-btn' + (val === value ? ' on' : '') }, text);
    b.addEventListener('click', () => {
      wrap.querySelectorAll('.w-seg-btn').forEach(x => x.classList.remove('on'));
      b.classList.add('on');
      onChange(val);
    });
    wrap.appendChild(b);
  });
  return wrap;
}

function frame(host, title, subtitle) {
  host.classList.add('widget');
  host.innerHTML = '';
  const head = el('div', { class: 'w-head' }, `<span class="w-badge">Interactivo</span><span class="w-title">${title}</span>`);
  host.appendChild(head);
  if (subtitle) host.appendChild(el('div', { class: 'w-sub' }, subtitle));
  const controls = el('div', { class: 'w-controls' });
  const out = el('div', { class: 'w-out' });
  const plotHost = el('div', { class: 'w-plot' });
  host.append(controls, plotHost, out);
  return { controls, out, plotHost };
}

function stat(label, value, cls = '') {
  return `<div class="w-stat ${cls}"><span>${label}</span><b>${value}</b></div>`;
}

function linspace(a, b, n) {
  const out = [];
  for (let i = 0; i < n; i++) out.push(a + (b - a) * i / (n - 1));
  return out;
}

// ---------------------------------------------------------------- registry
const REGISTRY = {
  'gd-alpha': gdAlpha,
  'sigmoid': sigmoidWidget,
  'boundary': boundaryWidget,
  'biasvar': biasVar,
  'kernel': kernelWidget,
  'nn-forward': nnForward,
  'conv': convWidget,
  'kmeans': kmeansWidget,
  'pca': pcaWidget,
  'qlearn': qlearnWidget,
  'remedy-tree': remedyTree
};

export function mountWidget(host, name, params) {
  const fn = REGISTRY[name];
  if (!fn) {
    host.innerHTML = `<div class="w-missing">Widget no disponible: ${name}</div>`;
    return;
  }
  try {
    fn(host, params || {});
    typesetText(host);
    new MutationObserver(() => typesetText(host)).observe(host, { childList: true, subtree: true });
  } catch (e) {
    console.error(e);
    host.innerHTML = `<div class="w-missing">Error en el widget ${name}: ${e.message}</div>`;
  }
}

const sig = (z) => 1 / (1 + Math.exp(-z));
const f3 = (x) => (+x).toFixed(3);
const f4 = (x) => (+x).toFixed(4);

// ---------------------------------------------------------------- gradient descent and α
function gdAlpha(host, prm) {
  const xs = [1, 2, 3, 4, 5], ys = [1, 2, 3, 4, 5];
  let alpha = prm.alpha || 0.05;
  const { controls, out, plotHost } = frame(host, 'Descenso de gradiente: efecto de α',
    'Regresión lineal con los datos del curso $(1,1), \\dots, (5,5)$, inicio $\\theta = (0, 0)$, 30 iteraciones. Con estos datos GD diverge si $\\alpha \\gtrsim 0.17$.');
  const p1 = new Plot(plotHost, { w: 560, h: 240, logy: true });
  controls.append(slider('$\\alpha$', 0.002, 0.2, 0.002, alpha, v => { alpha = v; draw(); }, v => v.toFixed(3)));
  function run() {
    let t0 = 0, t1 = 0;
    const J = [];
    for (let k = 0; k <= 30; k++) {
      const e = xs.map((x, i) => t0 + t1 * x - ys[i]);
      J.push(e.reduce((a, v) => a + v * v, 0) / 10);
      const g0 = e.reduce((a, v) => a + v, 0) / 5, g1 = e.reduce((a, v, i) => a + v * xs[i], 0) / 5;
      t0 -= alpha * g0; t1 -= alpha * g1;
    }
    return { J, t0, t1 };
  }
  function draw() {
    const { J, t0, t1 } = run();
    const ymax = Math.max(...J.filter(isFinite), 10), ymin = Math.max(Math.min(...J.filter(isFinite)), 1e-6);
    p1.set({ xmin: 0, xmax: 30, ymin: Math.min(ymin, 1e-3), ymax: Math.min(Math.max(ymax, 6), 1e8) });
    p1.clear();
    p1.axes('iteración', '$J(\\theta)$ (escala log)');
    p1.path(J.map((v, i) => [i, Math.min(Math.max(v, 1e-6), 1e8)]), 's1 thick');
    const diverge = !isFinite(J[30]) || J[30] > J[0];
    const slow = !diverge && J[30] > 0.05;
    out.innerHTML = `<div class="w-stats">${stat('$J$ inicial', f3(J[0]))}${stat('$J$ tras 30 it.', isFinite(J[30]) ? (J[30] > 1e5 ? J[30].toExponential(2) : f4(J[30])) : '∞', diverge ? 'bad' : slow ? '' : 'good')}${stat('$\\theta$ final', isFinite(t1) && Math.abs(t1) < 1e5 ? `(${f3(t0)}, ${f3(t1)})` : 'diverge')}${stat('Diagnóstico', diverge ? 'α demasiado grande: diverge' : slow ? 'α pequeño: converge lento' : 'Converge', diverge ? 'bad' : slow ? '' : 'good')}</div>
      <p class="w-note">El óptimo es $\\theta = (0, 1)$. Si $J$ sube con las iteraciones, baja $\\alpha$. Con $\\alpha$ fijo igual converge, porque el gradiente se achica cerca del mínimo.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- sigmoid and logistic cost
function sigmoidWidget(host) {
  let z = 1.5;
  const { controls, out, plotHost } = frame(host, 'Sigmoide y costo logístico', 'Mueve $z = \\theta^Tx$ y mira $h = g(z)$ y el costo de un ejemplo con $y = 1$ o $y = 0$.');
  const p = new Plot(plotHost, { w: 560, h: 230, xmin: -10, xmax: 10, ymin: 0, ymax: 1 });
  controls.append(slider('$z = \\theta^Tx$', -10, 10, 0.1, z, v => { z = v; draw(); }, v => v.toFixed(1)));
  function draw() {
    const h = sig(z);
    p.clear(); p.axes('$z$', '$g(z)$');
    p.path(linspace(-10, 10, 200).map(t => [t, sig(t)]), 's1 thick');
    p.line(-10, 0.5, 10, 0.5, 'guide');
    p.line(z, 0, z, h, 'guide c2');
    p.dot(z, h, 5, 'pt-star');
    out.innerHTML = `<div class="w-stats">${stat('$h = g(z)$', f4(h))}${stat('Predice', z >= 0 ? '$y = 1$' : '$y = 0$')}${stat('Costo si $y = 1$: $-\\ln h$', f4(-Math.log(h)))}${stat('Costo si $y = 0$: $-\\ln(1-h)$', f4(-Math.log(1 - h)))}</div>
      <p class="w-note">$g(0) = 0.5$; $g(\\pm 4.6) \\approx 0.99/0.01$; $g(\\pm 10) \\approx 1/0$. Una predicción segura y equivocada cuesta muchísimo. El log es natural: con $\\log_{10}$ el costo de $y = 1$ sería ${f4(-Math.log10(h))}.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- logistic decision boundary
function boundaryWidget(host, prm) {
  let t = [prm.t0 ?? -6, prm.t1 ?? 1, prm.t2 ?? 1];
  const { controls, out, plotHost } = frame(host, 'Frontera de decisión de la logística', 'La frontera es $\\theta_0 + \\theta_1 x_1 + \\theta_2 x_2 = 0$. La zona sombreada es donde el modelo predice $y = 1$ ($\\theta^Tx \\ge 0$).');
  const p = new Plot(plotHost, { w: 420, h: 360, xmin: 0, xmax: 8, ymin: 0, ymax: 8 });
  controls.append(
    slider('$\\theta_0$', -10, 10, 1, t[0], v => { t[0] = v; draw(); }),
    slider('$\\theta_1$', -3, 3, 0.5, t[1], v => { t[1] = v; draw(); }),
    slider('$\\theta_2$', -3, 3, 0.5, t[2], v => { t[2] = v; draw(); }));
  function draw() {
    p.clear(); p.axes('$x_1$', '$x_2$');
    const n = 32, d = 8 / n;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
      const x1 = (i + 0.5) * d, x2 = (j + 0.5) * d;
      if (t[0] + t[1] * x1 + t[2] * x2 >= 0) p.rectData(i * d, j * d, d, d, 'fail-cell');
    }
    if (Math.abs(t[2]) > 1e-9) p.path(linspace(0, 8, 2).map(x1 => [x1, -(t[0] + t[1] * x1) / t[2]]), 'lsf');
    else if (Math.abs(t[1]) > 1e-9) p.line(-t[0] / t[1], 0, -t[0] / t[1], 8, 'lsf');
    const o = t[0];
    out.innerHTML = `<div class="w-stats">${stat('Frontera', `$${t[0]} + ${t[1]}x_1 + ${t[2]}x_2 = 0$`)}${stat('En el origen', `$\\theta^Tx = ${o}$ → $y = ${o >= 0 ? 1 : 0}$`)}</div>
      <p class="w-note">Para saber qué lado es $y = 1$, evalúa un punto (el origen es el más fácil). Con $\\theta_2 = 0$ la frontera es vertical, como en el quiz del deck ($\\theta = [6, -1, 0]$: $y = 1$ si $x_1 \\le 6$).</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- bias / variance diagnoser
function biasVar(host, prm) {
  let v = { target: prm.target ?? 5, train: prm.train ?? 15, dev: prm.dev ?? 16 };
  const { controls, out, plotHost } = frame(host, 'Diagnosticador de sesgo y varianza', 'Escribe los errores (%) como en el ejemplo del clasificador de tipos de puente.');
  const inputs = {};
  [['target', 'Error objetivo'], ['train', 'Error de train'], ['dev', 'Error de dev']].forEach(([k, lab]) => {
    const w = el('label', { class: 'w-inline' }, `${lab} `);
    const i = el('input', { type: 'text', value: v[k], class: 'w-input', inputmode: 'decimal' });
    i.addEventListener('input', () => { const n = parseFloat(i.value); if (isFinite(n)) { v[k] = n; draw(); } });
    w.appendChild(i); controls.appendChild(w); inputs[k] = i;
  });
  const p = new Plot(plotHost, { w: 560, h: 230, xmin: 1, xmax: 50 });
  function draw() {
    const bias = v.train - v.target, variance = v.dev - v.train;
    const hiB = bias > 3, hiV = variance > 3;
    const dx = hiB && hiV ? 'Alto sesgo y alta varianza' : hiB ? 'Alto sesgo (subajuste)' : hiV ? 'Alta varianza (sobreajuste)' : 'Cerca del objetivo';
    const rem = [];
    if (hiB) rem.push('Sesgo: modelo más complejo (más capas/unidades, polinomios), más rasgos, λ↓, otra arquitectura.');
    if (hiV) rem.push('Varianza: más datos, λ↑, menos rasgos, early stopping, modelo más pequeño.');
    const ymax = Math.max(v.dev, v.train, v.target) * 1.6 + 2;
    p.set({ ymin: 0, ymax });
    p.clear(); p.axes('$m$ (tamaño del training set)', 'error (%)');
    const m = linspace(1, 50, 120);
    p.path(m.map(x => [x, v.train - (v.train - 0.3 * v.train) * Math.exp(-x / 8)]), 's1 thick');
    p.path(m.map(x => [x, v.dev + (ymax - v.dev) * 0.9 * Math.exp(-x / 9)]), 's2 thick');
    p.line(1, v.target, 50, v.target, 'guide');
    p.text(36, v.target + ymax * 0.03, 'objetivo', 'lbl small');
    p.text(36, v.train - ymax * 0.07, '$J_{train}$', 'lbl small');
    p.text(36, v.dev + ymax * 0.05, '$J_{cv}$', 'lbl small');
    out.innerHTML = `<div class="w-stats">${stat('Sesgo = train − objetivo', bias.toFixed(1) + ' pts', hiB ? 'bad' : 'good')}${stat('Varianza = dev − train', variance.toFixed(1) + ' pts', hiV ? 'bad' : 'good')}${stat('Diagnóstico', dx)}${stat('¿Más datos ayuda mucho?', hiV ? 'Sí' : 'No')}</div>
      ${rem.length ? `<p class="w-note">${rem.join('<br>')}</p>` : ''}<p class="w-note">Curva dibujada de forma ilustrativa con tus números como valores finales. (Umbral de 3 puntos solo para el ejemplo.)</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Gaussian kernel and landmarks
function kernelWidget(host) {
  let s2 = 1;
  const L = [[1.5, 3.5], [4, 3.8], [2.5, 1]];
  const th = [-0.5, 1, 1, 0];
  const { controls, out, plotHost } = frame(host, 'Kernel gaussiano y landmarks', 'Como el ejemplo del curso: predice $y = 1$ si $-0.5 + f_1 + f_2 + 0\\cdot f_3 \\ge 0$. Mira cómo cambia la región con $\\sigma^2$.');
  const wrap = el('div', { class: 'w-two' });
  plotHost.appendChild(wrap);
  const pA = new Plot(wrap, { w: 360, h: 300, xmin: 0, xmax: 6, ymin: 0, ymax: 5 });
  const pB = new Plot(wrap, { w: 360, h: 300, xmin: 0, xmax: 4, ymin: 0, ymax: 1 });
  controls.append(slider('$\\sigma^2$', 0.1, 4, 0.1, s2, v => { s2 = v; draw(); }, v => v.toFixed(1)));
  function draw() {
    pA.clear(); pA.axes('$x_1$', '$x_2$');
    const n = 30;
    let on = 0;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
      const x = [(i + 0.5) * 6 / n, (j + 0.5) * 5 / n];
      const f = L.map(l => Math.exp(-((x[0] - l[0]) ** 2 + (x[1] - l[1]) ** 2) / (2 * s2)));
      if (th[0] + th[1] * f[0] + th[2] * f[1] + th[3] * f[2] >= 0) { pA.rectData(i * 6 / n, j * 5 / n, 6 / n, 5 / n, 'fail-cell'); on++; }
    }
    L.forEach((l, k) => { pA.dot(l[0], l[1], 5, k < 2 ? 'pt1' : 'pt0'); pA.text(l[0] + 0.12, l[1] + 0.12, `$l^{(${k + 1})}$`, 'lbl small'); });
    pB.clear(); pB.axes('distancia $\\|x - l\\|$', '$f$');
    pB.path(linspace(0, 4, 120).map(d => [d, Math.exp(-d * d / (2 * s2))]), 's1 thick');
    const d1 = Math.sqrt(-2 * s2 * Math.log(0.5));
    pB.line(d1, 0, d1, 0.5, 'guide c2');
    out.innerHTML = `<div class="w-stats">${stat('Región $y = 1$', Math.round(100 * on / (n * n)) + ' % del plano')}${stat('$f = 0.5$ a distancia', d1.toFixed(2))}</div>
      <p class="w-note">$\\sigma^2$ pequeño: $f$ cae rápido, islas pequeñas alrededor de $l^{(1)}$ y $l^{(2)}$ (bajo sesgo, alta varianza). $\\sigma^2$ grande: región suave y amplia (alto sesgo, baja varianza). $l^{(3)}$ tiene $\\theta_3 = 0$: no influye.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- neuron / logic gates
function nnForward(host, prm) {
  const presets = {
    and: { name: 'AND', w: [-30, 20, 20] }, or: { name: 'OR', w: [-10, 20, 20] }, not: { name: 'NOT x₁', w: [10, -20, 0] },
    nand: { name: 'NAND', w: [30, -20, -20] }, nor: { name: 'NOR', w: [10, -20, -20] }, xnor: { name: 'XNOR (2 capas)', w: null }
  };
  let key = presets[prm.preset] ? prm.preset : 'and';
  let w = (presets[key].w || [-30, 20, 20]).slice();
  const { controls, out, plotHost } = frame(host, 'Neurona sigmoide y compuertas lógicas', 'Edita los pesos (sesgo, $w_1$, $w_2$) y mira la tabla de verdad. XNOR necesita una capa oculta.');
  plotHost.remove();
  const segEl = seg(Object.entries(presets).map(([k, p]) => [k, p.name]), key, (k) => { key = k; if (presets[k].w) { w = presets[k].w.slice(); sl.forEach((s, i) => s.set(w[i])); } draw(); });
  const sl = ['sesgo $b$', '$w_1$', '$w_2$'].map((lab, i) => slider(lab, -30, 30, 5, w[i], v => { w[i] = v; key = 'custom'; draw(); }));
  controls.append(segEl, ...sl);
  function draw() {
    const rows = [[0, 0], [0, 1], [1, 0], [1, 1]];
    let html;
    if (key === 'xnor') {
      html = `<table class="gl-table"><tr><th>$x_1$</th><th>$x_2$</th><th>$a_1 = $ AND $= g(-30 + 20x_1 + 20x_2)$</th><th>$a_2 = $ NOR $= g(10 - 20x_1 - 20x_2)$</th><th>$h = $ OR$(a_1, a_2) = g(-10 + 20a_1 + 20a_2)$</th></tr>${rows.map(([a, b]) => {
        const a1 = sig(-30 + 20 * a + 20 * b), a2 = sig(10 - 20 * a - 20 * b), h = sig(-10 + 20 * a1 + 20 * a2);
        return `<tr><td>${a}</td><td>${b}</td><td>${f3(a1)}</td><td>${f3(a2)}</td><td><b>${f3(h)}</b> → ${Math.round(h)}</td></tr>`;
      }).join('')}</table><p class="w-note">Una sola neurona no puede: XOR/XNOR no son linealmente separables.</p>`;
    } else {
      html = `<table class="gl-table"><tr><th>$x_1$</th><th>$x_2$</th><th>$z = ${w[0]} + ${w[1]}x_1 + ${w[2]}x_2$</th><th>$h = g(z)$</th><th>salida</th></tr>${rows.map(([a, b]) => {
        const z = w[0] + w[1] * a + w[2] * b, h = sig(z);
        return `<tr><td>${a}</td><td>${b}</td><td>${z}</td><td>${f4(h)}</td><td><b>${h >= 0.5 ? 1 : 0}</b></td></tr>`;
      }).join('')}</table><p class="w-note">Con $|z| \\ge 4.6$ la salida ya está a menos de 0.01 de 0 o de 1. El sesgo decide cuántas entradas en 1 hacen falta: −30 → las dos (AND); −10 → una (OR).</p>`;
    }
    out.innerHTML = html;
  }
  draw();
}

// ---------------------------------------------------------------- sliding window: correlation vs convolution
function convWidget(host) {
  const img = [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5]];
  const mask = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
  let mode = 'corr', pad = 0, stride = 1, sel = [0, 0];
  const { controls, out, plotHost } = frame(host, 'Ventana deslizante: correlación vs convolución', 'Imagen 5×5 y máscara 3×3 del curso. Toca una celda de la salida para ver la cuenta.');
  plotHost.remove();
  controls.append(
    seg([['corr', 'Correlación (lo que hace la CNN)'], ['conv', 'Convolución (máscara girada)']], mode, v => { mode = v; draw(); }),
    seg([[0, 'Padding 0 (valid)'], [1, 'Padding 1 (same)']], pad, v => { pad = v; sel = [0, 0]; draw(); }),
    seg([[1, 'Stride 1'], [2, 'Stride 2']], stride, v => { stride = v; sel = [0, 0]; draw(); }));
  function draw() {
    const P = img.length + 2 * pad;
    const padded = Array.from({ length: P }, (_, i) => Array.from({ length: P }, (_, j) => {
      const r = i - pad, c = j - pad;
      return r >= 0 && r < 5 && c >= 0 && c < 5 ? img[r][c] : 0;
    }));
    const k = mode === 'corr' ? mask : mask.map(r => r.slice().reverse()).reverse();
    const O = Math.floor((5 + 2 * pad - 3) / stride) + 1;
    const res = Array.from({ length: O }, (_, i) => Array.from({ length: O }, (_, j) => {
      let s = 0;
      for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) s += k[a][b] * padded[i * stride + a][j * stride + b];
      return s;
    }));
    if (sel[0] >= O || sel[1] >= O) sel = [0, 0];
    const r0 = sel[0] * stride, c0 = sel[1] * stride;
    const terms = [];
    for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) terms.push(`${k[a][b]}·${padded[r0 + a][c0 + b]}`);
    const grid = (M, hl, cls) => `<table class="conv-grid ${cls}">${M.map((row, i) => `<tr>${row.map((v, j) => `<td class="${hl(i, j) ? 'hl' : ''}" data-i="${i}" data-j="${j}">${v}</td>`).join('')}</tr>`).join('')}</table>`;
    out.innerHTML = `<div class="conv-row">
      <div><div class="lbl-small">Imagen${pad ? ' con padding' : ''}</div>${grid(padded, (i, j) => i >= r0 && i < r0 + 3 && j >= c0 && j < c0 + 3, '')}</div>
      <div><div class="lbl-small">Máscara ${mode === 'conv' ? 'girada 180°' : 'tal cual'}</div>${grid(k, () => false, '')}</div>
      <div><div class="lbl-small">Salida ${O}×${O}</div>${grid(res, (i, j) => i === sel[0] && j === sel[1], 'out')}</div></div>
      <p class="w-note">Celda (${sel[0] + 1}, ${sel[1] + 1}) = ${terms.join(' + ')} = <b>${res[sel[0]][sel[1]]}</b></p>
      <p class="w-note">Tamaño: $\\lfloor (5 + 2\\cdot${pad} - 3)/${stride} \\rfloor + 1 = ${O}$. Sin padding: correlación [122 137 152; 148 133 118; 122 137 152], convolución [118 133 148; 152 137 122; 118 133 148].</p>`;
    out.querySelectorAll('.conv-grid.out td').forEach(td => td.addEventListener('click', () => { sel = [+td.dataset.i, +td.dataset.j]; draw(); }));
  }
  draw();
}

// ---------------------------------------------------------------- k-means step by step
function kmeansWidget(host) {
  const pts = [[1, 1], [1.5, 2], [2, 1.2], [1.2, 1.6], [5, 5], [5.5, 4.5], [6, 5.2], [5.2, 6], [1.5, 5], [2, 5.5], [1, 6], [2.4, 4.6]];
  let K = 3, seedN = 1, mu, c, J = [], phase;
  const { controls, out, plotHost } = frame(host, 'k-means paso a paso', 'Alterna asignar (cada punto al centroide más cercano) y mover (cada centroide a la media de sus puntos). Mira que $J$ nunca sube.');
  const p = new Plot(plotHost, { w: 420, h: 360, xmin: 0, xmax: 7, ymin: 0, ymax: 7 });
  const d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2;
  function init() {
    const r = rng(seedN * 977 + K);
    const idx = [];
    while (idx.length < K) { const i = Math.floor(r() * pts.length); if (!idx.includes(i)) idx.push(i); }
    mu = idx.map(i => pts[i].slice()); c = pts.map(() => -1); J = []; phase = 'assign';
  }
  const cost = () => pts.reduce((a, q, i) => a + (c[i] >= 0 ? d2(q, mu[c[i]]) : 0), 0) / pts.length;
  const stepBtn = button('Asignar', () => {
    if (phase === 'assign') { c = pts.map(q => { let best = 0; mu.forEach((m, k) => { if (d2(q, m) < d2(q, mu[best])) best = k; }); return best; }); J.push(cost()); phase = 'move'; }
    else { mu = mu.map((m, k) => { const g = pts.filter((_, i) => c[i] === k); return g.length ? [g.reduce((a, q) => a + q[0], 0) / g.length, g.reduce((a, q) => a + q[1], 0) / g.length] : m; }); J.push(cost()); phase = 'assign'; }
    draw();
  }, 'btn btn-small btn-primary');
  controls.append(seg([[2, 'K = 2'], [3, 'K = 3'], [4, 'K = 4']], K, v => { K = v; init(); draw(); }), stepBtn,
    button('Otra inicialización', () => { seedN++; init(); draw(); }, 'btn btn-small btn-ghost'));
  const cls = ['c1', 'c2', 'c3', 'pt0'];
  function draw() {
    p.clear(); p.axes('$x_1$', '$x_2$');
    pts.forEach((q, i) => p.dot(q[0], q[1], 5, c[i] >= 0 ? cls[c[i]] : 'pt-cmc'));
    mu.forEach((m, k) => { p.dot(m[0], m[1], 9, 'pt-star'); p.text(m[0] + 0.15, m[1] + 0.15, `$\\mu_${k + 1}$`, 'lbl small'); });
    stepBtn.textContent = phase === 'assign' ? 'Asignar' : 'Mover centroides';
    out.innerHTML = `<div class="w-stats">${stat('Paso siguiente', phase === 'assign' ? 'asignar $c^{(i)}$' : 'mover $\\mu_k$')}${stat('Historial de $J$', J.length ? J.map(f3).join(' → ') : '—')}</div>
      <p class="w-note">Cada paso minimiza $J$ sobre un grupo de variables ($c$ con $\\mu$ fijo, luego $\\mu$ con $c$ fijo), por eso $J$ nunca sube. Con otra inicialización puedes caer en un óptimo local: se corre varias veces y se elige el menor $J$.</p>`;
  }
  init(); draw();
}

// ---------------------------------------------------------------- PCA projection
function pcaWidget(host) {
  const X = [[-1, -1], [-2, -1], [-3, -2], [1, 1], [2, 1], [3, 2]];
  let ang = 60;
  const { controls, out, plotHost } = frame(host, 'PCA: la dirección que minimiza el error de proyección', 'Los 6 puntos del ejemplo del curso (media 0). Gira la dirección $u$ y compara el error de proyección con el de PCA.');
  const p = new Plot(plotHost, { w: 420, h: 360, xmin: -4, xmax: 4, ymin: -3.4, ymax: 3.4 });
  controls.append(slider('ángulo de $u$ (°)', 0, 180, 1, ang, v => { ang = v; draw(); }), button('Ir a la dirección de PCA', () => { ang = Math.round(Math.atan2(u1[1], u1[0]) * 180 / Math.PI); sl.set(ang); draw(); }, 'btn btn-small'));
  const sl = controls.querySelector('.w-slider');
  const m = X.length;
  const C = [[0, 0], [0, 0]];
  X.forEach(q => { C[0][0] += q[0] * q[0]; C[0][1] += q[0] * q[1]; C[1][1] += q[1] * q[1]; });
  C[0][0] /= m - 1; C[0][1] /= m - 1; C[1][1] /= m - 1; C[1][0] = C[0][1];
  const tr = C[0][0] + C[1][1], det = C[0][0] * C[1][1] - C[0][1] ** 2;
  const l1 = tr / 2 + Math.sqrt(tr * tr / 4 - det), l2 = tr - l1;
  let u1 = [C[0][1], l1 - C[0][0]]; const nn = Math.hypot(u1[0], u1[1]); u1 = u1.map(v => v / nn);
  function draw() {
    const u = [Math.cos(ang * Math.PI / 180), Math.sin(ang * Math.PI / 180)];
    p.clear(); p.axes('$x_1$', '$x_2$');
    p.line(-4 * u1[0], -4 * u1[1], 4 * u1[0], 4 * u1[1], 'guide');
    p.line(-4.5 * u[0], -4.5 * u[1], 4.5 * u[0], 4.5 * u[1], 'lsf');
    let err = 0;
    X.forEach(q => {
      const z = q[0] * u[0] + q[1] * u[1];
      const xa = [z * u[0], z * u[1]];
      err += (q[0] - xa[0]) ** 2 + (q[1] - xa[1]) ** 2;
      p.line(q[0], q[1], xa[0], xa[1], 'guide c2');
      p.dot(xa[0], xa[1], 3, 'pt-iter');
      p.dot(q[0], q[1], 5, 'pt1');
    });
    err /= m;
    const tot = X.reduce((a, q) => a + q[0] ** 2 + q[1] ** 2, 0) / m;
    out.innerHTML = `<div class="w-stats">${stat('$C = X^TX/(m-1)$', `[[${f3(C[0][0])}, ${f3(C[0][1])}], [${f3(C[0][1])}, ${f3(C[1][1])}]]`)}${stat('$\\lambda_1,\\ \\lambda_2$', `${f4(l1)}, ${f4(l2)}`)}${stat('$u_1$', `(${f3(u1[0])}, ${f3(u1[1])})`)}${stat('Varianza retenida ($k=1$)', (100 * l1 / tr).toFixed(1) + ' %')}${stat('Error de proyección medio con tu $u$', f4(err), Math.abs(ang - Math.atan2(u1[1], u1[0]) * 180 / Math.PI) < 1.5 ? 'good' : '')}${stat('Fracción perdida', (100 * err / tot).toFixed(2) + ' %')}</div>
      <p class="w-note">El mínimo del error está en la dirección del vector propio del mayor $\\lambda$ (línea punteada). PCA mide distancias perpendiculares a la recta, no verticales como la regresión. $z = u_1^Tx$: por ejemplo $(3, 2) \\to ${f3(3 * u1[0] + 2 * u1[1])}$.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Q-learning on the rooms graph
function qlearnWidget(host) {
  const S = ['A', 'B', 'C', 'D', 'E', 'F'];
  const R = { A: { E: 0 }, B: { D: 0, F: 100 }, C: { D: 0 }, D: { B: 0, C: 0, E: 0 }, E: { A: 0, D: 0, F: 100 }, F: { B: 0, E: 0, F: 100 } };
  let alpha = 1, gamma = 0.8, terminal = false, Q, last = null, state = null, rand = rng(7), eps = 0;
  const { controls, out, plotHost } = frame(host, 'Q-learning en el grafo de habitaciones', 'El agente se mueve al azar entre habitaciones conectadas (exploración total) y actualiza $Q(s,a) \\leftarrow Q + \\alpha[R + \\gamma \\max_{a\'} Q(s\',a\') - Q]$. Entrar a F da 100.');
  plotHost.remove();
  const reset = () => { Q = {}; S.forEach(s => { Q[s] = {}; Object.keys(R[s]).forEach(a => { Q[s][a] = 0; }); }); last = null; state = null; eps = 0; };
  controls.append(
    slider('$\\alpha$', 0.1, 1, 0.1, alpha, v => { alpha = v; }, v => v.toFixed(1)),
    slider('$\\gamma$', 0, 0.95, 0.05, gamma, v => { gamma = v; reset(); draw(); }, v => v.toFixed(2)),
    seg([[false, 'F con lazo (como el curso)'], [true, 'F terminal']], terminal, v => { terminal = v; reset(); draw(); }),
    button('Un paso', () => { step(); draw(); }, 'btn btn-small btn-primary'),
    button('Un episodio', () => { episode(); draw(); }, 'btn btn-small'),
    button('100 episodios', () => { for (let i = 0; i < 100; i++) episode(); draw(); }, 'btn btn-small'),
    button('Reiniciar', () => { reset(); draw(); }, 'btn btn-small btn-ghost'));
  function step() {
    if (!state) state = S[Math.floor(rand() * 5)];
    const acts = Object.keys(R[state]);
    const a = acts[Math.floor(rand() * acts.length)];
    const nextMax = terminal && a === 'F' ? 0 : Math.max(...Object.values(Q[a]));
    const old = Q[state][a];
    Q[state][a] = old + alpha * (R[state][a] + gamma * nextMax - old);
    last = { s: state, a, old, r: R[state][a], nextMax, val: Q[state][a] };
    state = a === 'F' ? null : a;
    if (a === 'F') eps++;
  }
  function episode() { let k = 0; do { step(); k++; } while (state && k < 60); }
  function draw() {
    const best = (s) => { const e = Object.entries(Q[s]); const m = Math.max(...e.map(x => x[1])); return e.filter(x => x[1] === m && m > 0).map(x => x[0]); };
    const maxAll = Math.max(...S.flatMap(s => Object.values(Q[s])), 1e-9);
    out.innerHTML = `<table class="gl-table q-table"><tr><th>estado \\ acción</th>${S.map(a => `<th>${a}</th>`).join('')}</tr>${S.map(s => `<tr><th>${s}</th>${S.map(a => {
      if (!(a in R[s])) return '<td class="muted">−</td>';
      const hl = last && last.s === s && last.a === a ? ' class="hl"' : '';
      return `<td${hl}>${(+Q[s][a].toFixed(1))}</td>`;
    }).join('')}</tr>`).join('')}</table>
    ${last ? `<p class="w-note">Última: $Q(${last.s}, ${last.a}) = ${+last.old.toFixed(2)} + ${alpha}\\,[${last.r} + ${gamma}\\cdot${+last.nextMax.toFixed(2)} - ${+last.old.toFixed(2)}] = ${+last.val.toFixed(2)}$</p>` : '<p class="w-note">Pulsa "Un paso" para ver la primera actualización.</p>'}
    <div class="w-stats">${stat('Episodios completados', eps)}${stat('Mejor acción desde C', best('C').join(' / ') || '—')}${stat('Desde D', best('D').join(' / ') || '—')}${stat('Normalizado (÷ máx × 100)', `Q(B,F) = ${(100 * Q.B.F / maxAll).toFixed(0)}`)}</div>
    <p class="w-note">Con α = 1 y γ = 0.8, la tabla converge a 500/400/320/256 si F tiene el lazo F→F con recompensa 100 (lo que muestran las diapositivas); con F terminal, a 100/80/64/51.2. Desde C empatan C→D→B→F y C→D→E→F.</p>`;
  }
  reset(); draw();
}

// ---------------------------------------------------------------- decision trees
function tree(host, title, sub, nodes, start) {
  const { controls, out, plotHost } = frame(host, title, sub);
  controls.remove(); plotHost.remove();
  const path = [start];
  function draw() {
    const id = path[path.length - 1];
    const node = nodes[id];
    const crumbs = path.slice(0, -1).map((pid, i) => {
      const n = nodes[pid];
      const chosen = n.options.find(o => o[1] === path[i + 1]);
      return `<div class="tree-crumb">${n.q} → <b>${chosen ? chosen[0] : ''}</b></div>`;
    }).join('');
    const body = node.result ? `<div class="tree-result">${node.result}</div>`
      : `<div class="tree-q">${node.q}</div><div class="tree-opts">${node.options.map((o, i) => `<button class="tree-opt" data-i="${i}">${o[0]}</button>`).join('')}</div>`;
    out.innerHTML = crumbs + body + (path.length > 1 ? `<button class="btn btn-small btn-ghost tree-back">← Atrás</button> <button class="btn btn-small btn-ghost tree-reset">Reiniciar</button>` : '');
    out.querySelectorAll('.tree-opt').forEach(b => b.addEventListener('click', () => { path.push(node.options[+b.dataset.i][1]); draw(); }));
    const back = out.querySelector('.tree-back');
    if (back) back.addEventListener('click', () => { path.pop(); draw(); });
    const rs = out.querySelector('.tree-reset');
    if (rs) rs.addEventListener('click', () => { path.length = 1; draw(); });
  }
  draw();
}

function remedyTree(host) {
  const nodes = {
    start: { q: '¿Cómo está el error de train comparado con el error objetivo?', options: [['Muy por encima del objetivo', 'bias'], ['Cerca del objetivo', 'trainok']] },
    bias: { q: '¿Y la brecha dev − train?', options: [['Pequeña', 'hb'], ['También grande', 'both']] },
    trainok: { q: '¿Y la brecha dev − train?', options: [['Grande', 'hv'], ['Pequeña', 'ok']] },
    hb: { result: '<b>Alto sesgo (subajuste).</b> Más datos <b>no</b> ayuda (la curva de aprendizaje ya se aplanó arriba). Prueba: modelo más complejo (más capas o unidades, polinomios de mayor grado), más rasgos, bajar λ, otra arquitectura. <a href="#/estudio/M4/remedies">Ver M4</a>' },
    both: { result: '<b>Alto sesgo y alta varianza.</b> Ataca primero el sesgo (modelo más grande) y luego la varianza (más datos, más λ). <a href="#/estudio/M4/bias-variance">Ver M4</a>' },
    hv: { result: '<b>Alta varianza (sobreajuste).</b> Más datos <b>sí</b> ayuda. También: subir λ, menos rasgos, early stopping, modelo más pequeño. PCA no es la forma correcta de corregir el sobreajuste. <a href="#/estudio/M4/remedies">Ver M4</a>' },
    ok: { result: '<b>Cerca del objetivo.</b> Revisa el error de test (con un test que no usaste para decidir) y la métrica elegida. <a href="#/estudio/M4/train-dev-test">Ver M4</a>' }
  };
  tree(host, '¿Qué hago con mi modelo?', 'Responde según los errores de train y dev (validación).', nodes, 'start');
}
