// Interactive widgets (pure SVG + range sliders, touch friendly).
import {
  Phi, PhiInv, phi, lnParams, lnMoments, normalPdf, normalCdf, lognPdf, lognCdf,
  rng, gauss, simpson, fmt
} from './numerics.js';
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
  'beta-pf': betaPf,
  'rs-explorer': rsExplorer,
  'lognormal': lognormalWidget,
  'uspace': uspace,
  'mc-live': mcLive,
  'bayes-discrete': bayesDiscrete,
  'normal-conj': normalConj,
  'target-beta': targetBeta,
  'safety-factor': safetyFactor,
  'maxmin': maxmin,
  'truncnormal': truncNormal,
  'sorm-curv': sormCurv,
  'is-demo': isDemo,
  'method-tree': methodTree,
  'transform-tree': transformTree
};

export function mountWidget(host, name, params) {
  const fn = REGISTRY[name];
  if (!fn) {
    host.innerHTML = `<div class="w-missing">Widget no disponible: ${name}</div>`;
    return;
  }
  try {
    fn(host, params || {});
    // labels, stats and notes use $...$: typeset now and after every redraw
    typesetText(host);
    new MutationObserver(() => typesetText(host)).observe(host, { childList: true, subtree: true });
  } catch (e) {
    console.error(e);
    host.innerHTML = `<div class="w-missing">Error en el widget ${name}: ${e.message}</div>`;
  }
}

// ---------------------------------------------------------------- β ↔ P_f
function betaPf(host) {
  const { controls, out, plotHost } = frame(host, '$\\beta \\leftrightarrow P_f$', '$P_f = \\Phi(-\\beta)$ y $\\beta = -\\Phi^{-1}(P_f)$. Mueve $\\beta$ o escribe una $P_f$.');
  let beta = 3.5;
  const p = new Plot(plotHost, { xmin: -1, xmax: 6, ymin: 1e-9, ymax: 1, logy: true, h: 260 });
  const s = slider('$\\beta$', -1, 6, 0.01, beta, v => { beta = v; draw(); }, v => v.toFixed(2));
  const pfIn = el('input', { type: 'text', inputmode: 'decimal', placeholder: 'p. ej. 1e-4', class: 'w-input' });
  pfIn.addEventListener('change', () => {
    const v = parseFloat(pfIn.value.replace(',', '.'));
    if (v > 0 && v < 1) { beta = -PhiInv(v); s.set(beta.toFixed(2)); draw(); }
  });
  const pfWrap = el('label', { class: 'w-inline' }, '<span>o escribe $P_f$:</span>');
  pfWrap.appendChild(pfIn);
  controls.append(s, pfWrap);
  const table = [[0, 0.5], [1, 0.1587], [2, 0.0228], [2.5, 6.21e-3], [3, 1.35e-3], [3.09, 1e-3], [3.5, 2.33e-4], [3.72, 1e-4], [4, 3.17e-5], [4.26, 1e-5], [4.5, 3.40e-6], [4.75, 1e-6], [5, 2.87e-7]];
  function draw() {
    p.clear();
    p.axes('$\\beta$', '$P_f$ (escala log)');
    const pts = linspace(-1, 6, 200).map(b => [b, Phi(-b)]);
    p.path(pts, 's1 thick');
    const pf = Phi(-beta);
    p.line(beta, 1e-9, beta, pf, 'guide');
    p.dot(beta, Math.max(pf, 1e-9), 5, 'pt1');
    out.innerHTML =
      `<div class="w-stats">${stat('$\\beta$', beta.toFixed(3))}${stat('$P_f = \\Phi(-\\beta)$', fmt(pf, 3))}${stat('Equivale a', pf > 0 ? `1 en ${fmt(1 / pf, 3)}` : '—')}${stat('Confiabilidad $1-P_f$', (1 - pf).toPrecision(8))}</div>` +
      `<details class="w-table"><summary>Tabla de referencia (para la hoja resumen)</summary><table><tr><th>$\\beta$</th><th>$P_f$</th></tr>${table.map(r => `<tr><td>${r[0]}</td><td>${fmt(r[1], 3)}</td></tr>`).join('')}</table>` +
      `<p class="w-note">Típicos: ULS dúctil (flexión) $\\beta \\approx 3.5$; frágil (cortante) $\\beta \\approx 4$; SLS $\\beta \\approx 1.5\\text{–}2.5$. $\\beta = 0 \\leftrightarrow P_f = 0.5$.</p></details>`;
  }
  draw();
}

// ---------------------------------------------------------------- R–S explorer
function rsExplorer(host, prm) {
  const { controls, out, plotHost } = frame(host, 'Explorador $R$–$S$: ¿el área de traslape es $P_f$?',
    'Compara el área donde se traslapan $f_R$ y $f_S$ con la $P_f$ real $= P[R \\le S] = \\int F_R(s)\\, f_S(s)\\, ds$.');
  const st = Object.assign({ dist: 'normal', muR: 300, sigR: 30, muS: 200, sigS: 40 }, prm);
  const p = new Plot(plotHost, { xmin: 0, xmax: 500, ymin: 0, ymax: 0.02, h: 260 });
  const distSeg = seg([['normal', 'Normales'], ['lognormal', 'Lognormales']], st.dist, v => { st.dist = v; draw(); });
  const sMuR = slider('$\\mu_R$', 50, 500, 1, st.muR, v => { st.muR = v; draw(); });
  const sSigR = slider('$\\sigma_R$', 2, 120, 1, st.sigR, v => { st.sigR = v; draw(); });
  const sMuS = slider('$\\mu_S$', 50, 500, 1, st.muS, v => { st.muS = v; draw(); });
  const sSigS = slider('$\\sigma_S$', 2, 120, 1, st.sigS, v => { st.sigS = v; draw(); });
  const same = button('$R$ y $S$ idénticas', () => {
    st.muS = st.muR; st.sigS = st.sigR; sMuS.set(st.muS); sSigS.set(st.sigS); draw();
  });
  controls.append(distSeg, sMuR, sSigR, sMuS, sSigS, same);
  function pdfs() {
    if (st.dist === 'normal') {
      return {
        fR: x => normalPdf(x, st.muR, st.sigR), fS: x => normalPdf(x, st.muS, st.sigS),
        FR: x => normalCdf(x, st.muR, st.sigR)
      };
    }
    const r = lnParams(st.muR, st.sigR / st.muR), s = lnParams(st.muS, st.sigS / st.muS);
    return {
      fR: x => lognPdf(x, r.lambda, r.zeta), fS: x => lognPdf(x, s.lambda, s.zeta),
      FR: x => lognCdf(x, r.lambda, r.zeta), r, s
    };
  }
  function draw() {
    const f = pdfs();
    const lo = Math.max(st.dist === 'normal' ? -1e9 : 1e-6, Math.min(st.muR - 5 * st.sigR, st.muS - 5 * st.sigS));
    const hi = Math.max(st.muR + 5 * st.sigR, st.muS + 5 * st.sigS);
    const xmin = Math.max(st.dist === 'normal' ? lo : 0, st.dist === 'normal' ? lo : 0);
    const xs = linspace(xmin, hi, 400);
    const ymax = Math.max(...xs.map(x => Math.max(f.fR(x), f.fS(x)))) * 1.1;
    p.set({ xmin, xmax: hi, ymin: 0, ymax });
    p.clear();
    p.axes('$r$, $s$', 'densidad');
    p.area(xs.map(x => [x, Math.min(f.fR(x), f.fS(x))]), 'area-overlap');
    p.path(xs.map(x => [x, f.fR(x)]), 's1 thick');
    p.path(xs.map(x => [x, f.fS(x)]), 's2 thick');
    p.text(st.muR, f.fR(st.muR) * 1.02, '$f_R$', 'lbl c1', 'middle');
    p.text(st.muS, f.fS(st.muS) * 1.02, '$f_S$', 'lbl c2', 'middle');
    const overlap = simpson(x => Math.min(f.fR(x), f.fS(x)), xmin, hi, 2000);
    const pf = simpson(x => f.FR(x) * f.fS(x), xmin, hi, 2000);
    const betaC = (st.muR - st.muS) / Math.sqrt(st.sigR ** 2 + st.sigS ** 2);
    let extra = '';
    if (st.dist === 'lognormal') {
      const bln = (f.r.lambda - f.s.lambda) / Math.sqrt(f.r.zeta ** 2 + f.s.zeta ** 2);
      extra = stat('$\\beta$ exacto con $\\ln(R/S)$', bln.toFixed(3)) + stat('$\\Phi(-\\beta)$ exacto', fmt(Phi(-bln), 3));
    }
    out.innerHTML = `<div class="w-stats">` +
      stat('Área de traslape', overlap.toFixed(4), 'bad') +
      stat('$P_f$ real $= P[R \\le S]$', fmt(pf, 3), 'good') +
      stat('$\\beta$ Cornell $= \\mu_Z/\\sigma_Z$', betaC.toFixed(3)) +
      stat('$\\Phi(-\\beta_{\\text{Cornell}})$', fmt(Phi(-betaC), 3) + (st.dist === 'normal' ? ' (exacto)' : ' (nominal)')) +
      extra + `</div>` +
      `<p class="w-note">El área sombreada <b>no</b> es $P_f$. Prueba "$R$ y $S$ idénticas": el traslape vale 1, pero $P_f = 0.5$ por simetría. Con lognormales, Cornell sobre $R - S$ ya no es exacto; con $\\ln(R/S)$ sí.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- lognormal converter
function lognormalWidget(host, prm) {
  const { controls, out, plotHost } = frame(host, 'Conversor lognormal: $\\mu, \\delta \\leftrightarrow \\lambda, \\zeta$',
    '$\\lambda = \\mu_{\\ln X}$ y $\\zeta = \\sigma_{\\ln X}$ son la media y la desviación de $\\ln X$, no de $X$.');
  const st = Object.assign({ mu: 450, delta: 0.06 }, prm);
  const p = new Plot(plotHost, { xmin: 0, xmax: 1, ymin: 0, ymax: 1, h: 240 });
  const sMu = slider('$\\mu_X$', Math.max(0.01, st.mu / 10), st.mu * 3, st.mu / 200, st.mu, v => { st.mu = v; draw(); }, v => (+v).toPrecision(4));
  const sD = slider('$\\delta_X$ (c.o.v.)', 0.01, 1.2, 0.01, st.delta, v => { st.delta = v; draw(); }, v => (+v).toFixed(2));
  controls.append(sMu, sD);
  function draw() {
    const { lambda, zeta } = lnParams(st.mu, st.delta);
    const m = lnMoments(lambda, zeta);
    const hi = Math.exp(lambda + 4 * zeta);
    const xs = linspace(Math.max(1e-9, Math.exp(lambda - 4.5 * zeta)), hi, 300);
    const ys = xs.map(x => lognPdf(x, lambda, zeta));
    p.set({ xmin: 0, xmax: hi, ymin: 0, ymax: Math.max(...ys) * 1.15 });
    p.clear();
    p.axes('$x$', '$f_X(x)$');
    p.path(xs.map((x, i) => [x, ys[i]]), 's1 thick');
    const yTop = Math.max(...ys) * 1.05;
    p.line(m.mode, 0, m.mode, yTop, 'guide c3');
    p.line(m.median, 0, m.median, yTop, 'guide c2');
    p.line(st.mu, 0, st.mu, yTop, 'guide c1');
    p.text(m.mode, yTop, 'moda', 'lbl c3', 'end');
    p.text(m.median, yTop * 0.92, 'mediana', 'lbl c2', 'middle');
    p.text(st.mu, yTop * 0.84, 'media', 'lbl c1', 'start');
    out.innerHTML = `<div class="w-stats">` +
      stat('$\\zeta = \\sqrt{\\ln(1+\\delta^2)}$', zeta.toFixed(5)) +
      stat('$\\lambda = \\ln \\mu - \\zeta^2/2$', lambda.toFixed(5)) +
      stat('Aprox. $\\zeta \\approx \\delta$', st.delta.toFixed(5)) +
      stat('Aprox. $\\lambda \\approx \\ln \\mu$', Math.log(st.mu).toFixed(5)) +
      stat('Mediana $e^{\\lambda}$', (+m.median.toPrecision(5)).toString()) +
      stat('Moda', (+m.mode.toPrecision(5)).toString()) + `</div>` +
      `<p class="w-note">moda < mediana < media. La aproximación $\\zeta \\approx \\delta$ es buena para $\\delta \\lesssim 0.3$. Si un problema dice <b>"exact"</b>, usa las fórmulas exactas.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- U-space / HL-RF
function uspace(host, prm) {
  const example = prm.example === 'quadratic' ? 'quadratic' : 'linear';
  const title = example === 'linear' ? 'Espacio $U$: estado límite lineal' : 'Espacio $U$: $g = \\tfrac{1}{2}X_2^2 - X_1$ (ejemplo de clase)';
  const sub = example === 'linear'
    ? '$\\beta$ = distancia del origen a la recta $\\bar{g}(u) = 0$. $u^* = \\beta \\cdot \\hat{\\alpha}$. HL-RF converge en un paso.'
    : '$\\mu = (100, 20)$, $C = \\left[\\begin{smallmatrix} 400 & 50 \\\\ 50 & 25 \\end{smallmatrix}\\right]$. Pulsa "Iterar" para ver cada paso de HL-RF desde la media.';
  const { controls, out, plotHost } = frame(host, title, sub);
  const p = new Plot(plotHost, { xmin: -4, xmax: 4, ymin: -4, ymax: 4, w: 420, h: 420, ml: 36, mb: 34 });
  const st = { beta: 2.5, ang: 35, rho: 0.5, iters: [] };
  let gbar;
  function setupQuadratic() {
    const r = st.rho;
    const L21 = r, L22 = Math.sqrt(1 - r * r);
    gbar = (u) => {
      const x1 = 100 + 20 * u[0];
      const x2 = 20 + 5 * (L21 * u[0] + L22 * u[1]);
      return 0.5 * x2 * x2 - x1;
    };
  }
  function setupLinear() {
    const a = st.ang * Math.PI / 180;
    gbar = (u) => st.beta - (Math.cos(a) * u[0] + Math.sin(a) * u[1]);
  }
  function grad(u) {
    const h = 1e-5;
    return [(gbar([u[0] + h, u[1]]) - gbar([u[0] - h, u[1]])) / (2 * h), (gbar([u[0], u[1] + h]) - gbar([u[0], u[1] - h])) / (2 * h)];
  }
  function hlrfStep(u) {
    const g = gbar(u), gr = grad(u);
    const n = Math.hypot(gr[0], gr[1]);
    const al = [-gr[0] / n, -gr[1] / n];
    const c = al[0] * u[0] + al[1] * u[1] + g / n;
    return { u, g, al, next: [c * al[0], c * al[1]], dist: c };
  }
  function reset() { st.iters = []; }
  if (example === 'linear') {
    setupLinear();
    controls.append(
      slider('$\\beta$ (distancia)', -1, 3.8, 0.05, st.beta, v => { st.beta = v; setupLinear(); reset(); draw(); }, v => (+v).toFixed(2)),
      slider('Orientación de $\\hat{\\alpha}$ (°)', -180, 180, 1, st.ang, v => { st.ang = v; setupLinear(); reset(); draw(); }, v => v + '°'),
      button('Iterar HL-RF', () => { iterate(); }),
      button('Reiniciar', () => { reset(); draw(); }, 'btn btn-small btn-ghost')
    );
  } else {
    setupQuadratic();
    controls.append(
      slider('$\\rho_{X_1 X_2}$', -0.9, 0.9, 0.05, st.rho, v => { st.rho = v; setupQuadratic(); reset(); draw(); }, v => (+v).toFixed(2)),
      button('Iterar HL-RF', () => { iterate(); }),
      button('Reiniciar', () => { reset(); draw(); }, 'btn btn-small btn-ghost')
    );
  }
  function iterate() {
    const u = st.iters.length ? st.iters[st.iters.length - 1].next : [0, 0];
    if (st.iters.length >= 12) return;
    st.iters.push(hlrfStep(u));
    draw();
  }
  function contour() {
    const N = 80, a = -4, b = 4, h = (b - a) / N;
    const segs = [];
    const val = [];
    for (let i = 0; i <= N; i++) { val[i] = []; for (let j = 0; j <= N; j++) val[i][j] = gbar([a + i * h, a + j * h]); }
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        const c = [[a + i * h, a + j * h, val[i][j]], [a + (i + 1) * h, a + j * h, val[i + 1][j]],
          [a + (i + 1) * h, a + (j + 1) * h, val[i + 1][j + 1]], [a + i * h, a + (j + 1) * h, val[i][j + 1]]];
        const pts = [];
        for (let k = 0; k < 4; k++) {
          const P = c[k], Q = c[(k + 1) % 4];
          if ((P[2] < 0) !== (Q[2] < 0)) {
            const t = P[2] / (P[2] - Q[2]);
            pts.push([P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])]);
          }
        }
        if (pts.length >= 2) segs.push([pts[0], pts[1]]);
        if (pts.length === 4) segs.push([pts[2], pts[3]]);
        if (val[i][j] < 0) p.rectData(a + i * h, a + j * h, h, h, 'fail-cell');
      }
    }
    segs.forEach(s => p.line(s[0][0], s[0][1], s[1][0], s[1][1], 'lsf'));
  }
  function draw() {
    p.clear();
    p.axes('$u_1$', '$u_2$');
    contour();
    p.line(-4, 0, 4, 0, 'axis0'); p.line(0, -4, 0, 4, 'axis0');
    p.dot(0, 0, 4, 'pt0');
    p.text(0.1, 0.15, 'origen (media)', 'lbl small');
    // converged design point by running HL-RF to convergence (for reference)
    let u = [0, 0], last = null;
    for (let k = 0; k < 60; k++) { const s = hlrfStep(u); last = s; u = s.next; }
    const ustar = u, betaHL = Math.hypot(u[0], u[1]) * Math.sign(gbar([0, 0]) || 1);
    p.circle(0, 0, Math.abs(betaHL), 'beta-circle');
    st.iters.forEach((s, i) => {
      p.arrow(s.u[0], s.u[1], s.next[0], s.next[1], 'iter-arrow');
      p.dot(s.next[0], s.next[1], 3.5, 'pt-iter');
      if (i === st.iters.length - 1) p.text(s.next[0] - 0.15, s.next[1] - 0.35, '$u^{(' + (i + 1) + ')}$', 'lbl small c2', 'end');
    });
    p.dot(ustar[0], ustar[1], 5, 'pt-star');
    p.text(ustar[0] + 0.12, ustar[1] + 0.12, '$u^*$', 'lbl c1');
    const al = last.al;
    p.arrow(0, 0, al[0] * 1.2, al[1] * 1.2, 'alpha-arrow');
    p.text(al[0] * 0.6 + 0.25, al[1] * 0.6 + 0.1, '$\\hat{\\alpha}$', 'lbl c3');
    const rows = st.iters.map((s, i) => `<tr><td>${i}</td><td>(${s.u[0].toFixed(3)}, ${s.u[1].toFixed(3)})</td><td>${s.g.toFixed(4)}</td><td>(${s.al[0].toFixed(3)}, ${s.al[1].toFixed(3)})</td><td>${s.dist.toFixed(4)}</td></tr>`).join('');
    let xstar = '';
    if (example === 'quadratic') {
      const r = st.rho, L22 = Math.sqrt(1 - r * r);
      xstar = stat('$x^*$', `(${(100 + 20 * ustar[0]).toFixed(2)}, ${(20 + 5 * (r * ustar[0] + L22 * ustar[1])).toFixed(2)})`);
    }
    out.innerHTML = `<div class="w-stats">` +
      stat('$\\beta_{\\text{HL}} = \\|u^*\\|$', betaHL.toFixed(4)) +
      stat('$u^*$', `(${ustar[0].toFixed(3)}, ${ustar[1].toFixed(3)})`) +
      stat('$\\hat{\\alpha}^*$', `(${al[0].toFixed(3)}, ${al[1].toFixed(3)})`) + xstar +
      stat('$\\Phi(-\\beta)$', fmt(Phi(-betaHL), 3) + (example === 'quadratic' ? ' (ad hoc)' : '')) + `</div>` +
      (rows ? `<table class="w-iter"><tr><th>$i$</th><th>$u^{(i)}$</th><th>$\\bar{g}(u^{(i)})$</th><th>$\\hat{\\alpha}^{(i)}$</th><th>$\\|u^{(i+1)}\\|$</th></tr>${rows}</table>` : '') +
      `<p class="w-note">Actualización: $u^{(i+1)} = \\left[\\hat{\\alpha}^{(i)} \\cdot u^{(i)} + \\bar{g}(u^{(i)})/\\|\\nabla \\bar{g}(u^{(i)})\\|\\right] \\hat{\\alpha}^{(i)}$.` +
      (example === 'quadratic' ? ' La primera distancia (desde la media) es $\\beta_{\\text{MVFOSM}}$. Con solo $\\mu$ y $C$, $\\Phi(-\\beta_{\\text{HL}})$ es una $P_f$ <b>ad hoc</b> ("not true").' : ' Con $g$ lineal, HL = Cornell = MVFOSM y HL-RF converge en una iteración.') + `</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Monte Carlo live
function mcLive(host, prm) {
  const { controls, out, plotHost } = frame(host, 'Monte Carlo en vivo',
    '$g(U) = \\beta - U$ con $U \\sim N(0,1)$: $P_f = \\Phi(-\\beta)$. $\\hat{P}_{\\text{failure}} = K/N$ es una variable aleatoria.');
  const st = { beta: prm.beta || 3, logN: 4, seed: 1, mode: 'history', runs: [] };
  const p = new Plot(plotHost, { xmin: 10, xmax: 1e4, ymin: 0, ymax: 1, logx: true, h: 260 });
  controls.append(
    slider('$\\beta$ ($P_f$ objetivo)', 1, 4, 0.1, st.beta, v => { st.beta = v; }, v => `${(+v).toFixed(1)} → $P_f$ = ${fmt(Phi(-v), 2)}`),
    slider('$N$ (muestras)', 2, 6, 1, st.logN, v => { st.logN = v; }, v => '$10^{' + v + '}$'),
    button('Correr 1 vez', () => { st.seed++; st.mode = 'history'; run(); }),
    button('12 estudiantes (semillas distintas)', () => { st.mode = 'students'; students(); }, 'btn btn-small btn-ghost')
  );
  function simulate(N, seed, record) {
    const r = rng(seed * 7919 + 13);
    let K = 0;
    const hist = [];
    let next = 10;
    for (let n = 1; n <= N; n++) {
      if (gauss(r) > st.beta) K++;
      if (record && n >= next) { hist.push([n, K / n]); next = Math.ceil(next * 1.25); }
    }
    return { K, pf: K / N, hist };
  }
  function summary(K, N) {
    const pf = Phi(-st.beta);
    const ph = K / N;
    const cov = K > 0 ? Math.sqrt((1 - ph) / (N * ph)) : Infinity;
    const half = 1.96 * Math.sqrt(ph * (1 - ph) / N);
    return stat('$K$ (fallas)', K) + stat('$\\hat{P}_f = K/N$', fmt(ph, 3)) + stat('$P_f$ exacta', fmt(pf, 3)) +
      stat('c.o.v. estimado', isFinite(cov) ? cov.toFixed(3) : '$\\infty$ ($K = 0$)') +
      stat('IC 95%', K > 0 ? `[${fmt(Math.max(0, ph - half), 2)}, ${fmt(ph + half, 2)}]` : '—') +
      stat('$N \\approx 100/P_f$ ($\\delta = 0.1$)', fmt(100 / pf, 2));
  }
  function run() {
    const N = Math.pow(10, st.logN);
    const res = simulate(N, st.seed, true);
    const pf = Phi(-st.beta);
    p.set({ xmin: 10, xmax: N, ymin: 0, ymax: Math.max(pf * 3, ...res.hist.map(h => h[1])) * 1.05, logx: true });
    p.clear();
    p.axes('$n$ (muestras, escala log)', '$\\hat{P}_f(n)$');
    p.line(10, pf, N, pf, 'guide c2');
    p.text(12, pf, '$P_f$ exacta', 'lbl small c2');
    p.path(res.hist, 's1 thick');
    out.innerHTML = `<div class="w-stats">${summary(res.K, N)}</div><p class="w-note">La curva sube y baja: <b>más muestras no garantiza</b> un resultado monótonamente mejor; lo que baja es la dispersión (c.o.v. $\\approx 1/\\sqrt{N \\cdot P_f}$). No hace falta transformar al espacio normal estándar para CMC.</p>`;
  }
  function students() {
    const N = Math.pow(10, st.logN);
    const pf = Phi(-st.beta);
    const vals = [];
    for (let s = 1; s <= 12; s++) vals.push(simulate(N, 1000 + s * 31 + st.logN, false).pf);
    const ymax = Math.max(pf * 3, ...vals) * 1.1;
    p.set({ xmin: 0.5, xmax: 12.5, ymin: 0, ymax, logx: false });
    p.clear();
    p.axes('estudiante', '$\\hat{P}_f$');
    p.line(0.5, pf, 12.5, pf, 'guide c2');
    vals.forEach((v, i) => p.dot(i + 1, v, 5, 'pt1'));
    const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
    p.line(0.5, mean, 12.5, mean, 'guide c3');
    const cov = Math.sqrt((1 - pf) / (N * pf));
    out.innerHTML = `<div class="w-stats">${stat('$N$ por estudiante', fmt(N, 1))}${stat('$P_f$ exacta', fmt(pf, 3))}${stat('Promedio de los 12', fmt(mean, 3))}${stat('c.o.v. teórico', cov.toFixed(3))}</div>` +
      `<p class="w-note">"None of you got it correct": cada estudiante obtiene un valor distinto. El estimador es insesgado (el promedio se acerca a $P_f$) y consistente (con $N$ grande, la dispersión baja).</p>`;
  }
  run();
}

// ---------------------------------------------------------------- Bayes discrete
function bayesDiscrete(host, prm) {
  const { controls, out, plotHost } = frame(host, 'Actualización bayesiana discreta',
    '$\\theta = P[\\text{cara}] \\in \\{0.7, 0.5, 0.3\\}$. Agrega observaciones y mira cómo cambia la posterior.');
  const thetas = prm.thetas || [0.7, 0.5, 0.3];
  const st = { prior: (prm.prior || thetas.map(() => 1 / thetas.length)).slice(), obs: [] };
  const zeroBtn = button('Prior cero en $\\theta = 0.7$', () => { st.prior = [0, 0.5, 0.5]; st.obs = []; draw(); }, 'btn btn-small btn-ghost');
  controls.append(
    button('+ Cara (H)', () => { st.obs.push('H'); draw(); }),
    button('+ Sello (T)', () => { st.obs.push('T'); draw(); }),
    button('Ejemplo de clase: H H T H', () => { st.prior = thetas.map(() => 1 / thetas.length); st.obs = ['H', 'H', 'T', 'H']; draw(); }, 'btn btn-small btn-ghost'),
    zeroBtn,
    button('Reiniciar', () => { st.prior = thetas.map(() => 1 / thetas.length); st.obs = []; draw(); }, 'btn btn-small btn-ghost')
  );
  const p = new Plot(plotHost, { xmin: 0, xmax: thetas.length * 4, ymin: 0, ymax: 1, h: 230 });
  function posterior(obs) {
    let post = st.prior.slice();
    const steps = [post.slice()];
    for (const o of obs) {
      const lik = thetas.map(t => (o === 'H' ? t : 1 - t));
      const un = post.map((q, i) => q * lik[i]);
      const c = un.reduce((a, b) => a + b, 0);
      post = c > 0 ? un.map(v => v / c) : un;
      steps.push(post.slice());
    }
    return steps;
  }
  function draw() {
    const steps = posterior(st.obs);
    const post = steps[steps.length - 1];
    const batchLik = thetas.map(t => st.obs.reduce((a, o) => a * (o === 'H' ? t : 1 - t), 1));
    p.clear();
    p.axes('', 'probabilidad', { hideX: true });
    thetas.forEach((t, i) => {
      const x0 = i * 4 + 0.5;
      p.rectData(x0, 0, 1.2, st.prior[i], 'bar-prior');
      p.rectData(x0 + 1.4, 0, 1.2, post[i], 'bar-post');
      p.text(x0 + 1.3, -0.08, '$\\theta$ = ' + t, 'lbl', 'middle');
      p.text(x0 + 0.6, st.prior[i] + 0.02, st.prior[i].toFixed(3), 'lbl small', 'middle');
      p.text(x0 + 2.0, post[i] + 0.02, post[i].toFixed(3), 'lbl small c2', 'middle');
    });
    const rows = steps.map((s, k) => `<tr><td>${k === 0 ? 'prior' : st.obs[k - 1]}</td>${s.map(v => `<td>${v.toFixed(4)}</td>`).join('')}</tr>`).join('');
    out.innerHTML = `<p class="w-note"><span class="legend prior"></span> prior &nbsp; <span class="legend post"></span> posterior · Observaciones: <b>${st.obs.join(' ') || '—'}</b></p>` +
      `<table class="w-iter"><tr><th>paso</th>${thetas.map(t => '<th>$\\theta = ' + t + '$</th>').join('')}</tr>${rows}</table>` +
      `<p class="w-note">Recursivo (paso a paso) = por lote (verosimilitud $\\prod$ de todas las observaciones): el orden no importa. Verosimilitud por lote: ${batchLik.map(v => v.toExponential(3)).join(', ')}. Con un prior cero, la posterior sigue en cero: "we cannot learn what we have ruled out".</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Normal–Normal conjugate
function normalConj(host) {
  const { controls, out, plotHost } = frame(host, 'Conjugado normal–normal ($\\sigma$ conocida)',
    'Ejemplo de la mampostería: prior $\\mu \\sim N(18, 5^2)$, $\\sigma = 4$ MPa, ensayo $x = 20$ MPa.');
  const st = { m0: 18, s0: 5, sigma: 4, n: 1, xbar: 20 };
  controls.append(
    slider("$\\mu'$ (media del prior)", 5, 35, 0.5, st.m0, v => { st.m0 = v; draw(); }),
    slider("$\\sigma'$ (desv. del prior)", 0.5, 20, 0.5, st.s0, v => { st.s0 = v; draw(); }),
    slider('$\\sigma$ (de los datos, conocida)', 0.5, 10, 0.5, st.sigma, v => { st.sigma = v; draw(); }),
    slider('$n$ (ensayos)', 1, 20, 1, st.n, v => { st.n = v; draw(); }),
    slider('$\\bar{x}$ (media muestral)', 5, 35, 0.1, st.xbar, v => { st.xbar = v; draw(); })
  );
  const p = new Plot(plotHost, { xmin: 0, xmax: 40, ymin: 0, ymax: 0.3, h: 240 });
  function draw() {
    const v0 = st.s0 ** 2, vd = st.sigma ** 2 / st.n;
    const m2 = (st.xbar * v0 + st.m0 * vd) / (v0 + vd);
    const v2 = v0 * vd / (v0 + vd);
    const s2 = Math.sqrt(v2);
    const spred = Math.sqrt(st.sigma ** 2 + v2);
    const xs = linspace(0, 40, 300);
    const ys1 = xs.map(x => normalPdf(x, st.m0, st.s0));
    const ys2 = xs.map(x => normalPdf(x, m2, s2));
    const ys3 = xs.map(x => normalPdf(x, m2, spred));
    p.set({ ymax: Math.max(...ys1, ...ys2) * 1.1 });
    p.clear();
    p.axes('$\\mu$ (MPa)', 'densidad');
    p.path(xs.map((x, i) => [x, ys1[i]]), 's3 thick');
    p.path(xs.map((x, i) => [x, ys2[i]]), 's1 thick');
    p.path(xs.map((x, i) => [x, ys3[i]]), 's2 dashed');
    p.line(st.xbar, 0, st.xbar, Math.max(...ys2) * 1.05, 'guide');
    out.innerHTML = `<div class="w-stats">${stat("$\\mu''$ (posterior)", m2.toFixed(3))}${stat("$\\sigma''$ (posterior)", s2.toFixed(3))}${stat("$\\tilde{\\sigma}$ predictiva $= \\sqrt{\\sigma^2 + (\\sigma'')^2}$", spred.toFixed(3))}</div>` +
      `<p class="w-note"><span class="legend s3"></span> prior · <span class="legend s1"></span> posterior · <span class="legend s2"></span> predictiva. $\\mu'' = (\\bar{x} \\cdot (\\sigma')^2 + \\mu' \\cdot \\sigma^2/n)/((\\sigma')^2 + \\sigma^2/n)$: cada fuente pesa según la varianza de la <b>otra</b>. Con más datos, mandan los datos.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Target β vs reference period
function targetBeta(host) {
  const { controls, out } = frame(host, '$\\beta$ objetivo y periodo de referencia',
    'Mismo nivel de confiabilidad, distinto periodo: $P_{f,T} \\approx 1 - (1 - P_{f,1})^T$ (años independientes).');
  const st = { b1: 4.7, T: 50 };
  controls.append(
    slider('$\\beta$ anual (1 año)', 1, 6, 0.05, st.b1, v => { st.b1 = v; draw(); }, v => (+v).toFixed(2)),
    slider('$T$ (años)', 1, 100, 1, st.T, v => { st.T = v; draw(); })
  );
  function draw() {
    const p1 = Phi(-st.b1);
    const pT = 1 - Math.pow(1 - p1, st.T);
    const bT = -PhiInv(pT);
    out.innerHTML = `<div class="w-stats">${stat('$P_f$ anual', fmt(p1, 3))}${stat('$P_f$ en ' + st.T + ' años', fmt(pT, 3))}${stat('$\\beta$ para ' + st.T + ' años', bT.toFixed(2), 'good')}</div>` +
      `<table class="w-iter"><tr><th>ISO 2394 (RC2)</th><th>1 año</th><th>50 años</th></tr><tr><td>ULS</td><td>4.7</td><td>3.8</td></tr><tr><td>SLS irreversible</td><td>2.9</td><td>1.5</td></tr></table>` +
      `<p class="w-note"><b>Pregunta anunciada:</b> para el mismo nivel de confiabilidad, el $\\beta$ <b>anual es mayor</b> que el de 50 años (en 50 años hay más oportunidades de fallar). Y el $\\beta$ de ULS es mayor que el de SLS (consecuencias). Usar $\\beta$ de ULS para SLS es "absolutely wrong".</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Safety factors
function safetyFactor(host) {
  const { controls, out, plotHost } = frame(host, 'Factor de seguridad central $\\theta$ vs $\\beta_0$',
    '$R$, $S$ independientes. Normal: $\\theta$ exacto; lognormal: $\\theta = e^{\\beta_0 \\sqrt{\\delta_R^2 + \\delta_S^2}}$. Lind: $\\alpha = 0.75$.');
  const st = { b0: 3, dR: 0.1, dS: 0.2 };
  controls.append(
    slider('$\\beta_0$ objetivo', 0.5, 6, 0.05, st.b0, v => { st.b0 = v; draw(); }, v => (+v).toFixed(2)),
    slider('$\\delta_R$', 0.02, 0.4, 0.01, st.dR, v => { st.dR = v; draw(); }, v => (+v).toFixed(2)),
    slider('$\\delta_S$', 0.02, 0.5, 0.01, st.dS, v => { st.dS = v; draw(); }, v => (+v).toFixed(2))
  );
  const p = new Plot(plotHost, { xmin: 0, xmax: 6, ymin: 1, ymax: 5, h: 240 });
  const thetaN = (b) => {
    const a = 1 - b * b * st.dR * st.dR;
    if (a <= 0) return NaN;
    return (1 + Math.sqrt(1 - (1 - b * b * st.dS * st.dS) * a)) / a;
  };
  const thetaL = (b) => Math.exp(b * Math.sqrt(st.dR ** 2 + st.dS ** 2));
  function draw() {
    const bs = linspace(0, 6, 300);
    p.clear();
    p.axes('$\\beta_0$', '$\\theta$ = $\\mu_R/\\mu_S$');
    p.path(bs.map(b => [b, thetaN(b)]).filter(q => q[1] < 5), 's1 thick');
    p.path(bs.map(b => [b, thetaL(b)]).filter(q => q[1] < 5), 's2 thick');
    const lim = 1 / st.dR;
    if (lim < 6) p.line(lim, 1, lim, 5, 'guide c2');
    p.line(st.b0, 1, st.b0, 5, 'guide');
    const tn = thetaN(st.b0), tl = thetaL(st.b0);
    const a = 0.75;
    const phiN = 1 - st.b0 * a * st.dR, gamN = 1 + st.b0 * a * st.dS;
    const phiL = Math.exp(-st.b0 * a * st.dR), gamL = Math.exp(st.b0 * a * st.dS);
    out.innerHTML = `<div class="w-stats">` +
      stat('$\\theta$ normal', isFinite(tn) ? tn.toFixed(3) : 'imposible ($\\beta_0 > 1/\\delta_R$)', isFinite(tn) ? '' : 'bad') +
      stat('$\\theta$ lognormal', tl.toFixed(3)) +
      stat('Cota $\\beta_0 \\le 1/\\delta_R$', lim.toFixed(2)) +
      stat('Normal: $\\bar{\\varphi}_R$, $\\bar{\\gamma}_S$', `${phiN.toFixed(3)}, ${gamN.toFixed(3)}`) +
      stat('Lognormal: $\\bar{\\varphi}_R$, $\\bar{\\gamma}_S$', `${phiL.toFixed(3)}, ${gamL.toFixed(3)}`) + `</div>` +
      `<p class="w-note"><span class="legend s1"></span> normal · <span class="legend s2"></span> lognormal. $\\theta$ depende solo de los c.o.v. y de $\\beta_0$ (no de las medias). Un $\\theta$ constante <b>no</b> garantiza un $\\beta$ constante si cambian los c.o.v. Ejemplo de clase: $\\beta_0 = 3$, $\\delta_R = 0.1$, $\\delta_S = 0.2 \\Rightarrow \\theta = 1.809$.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- max / min of n iid
function maxmin(host) {
  const { controls, out, plotHost } = frame(host, 'Máximo y mínimo de $n$ variables iid',
    '$Y = \\max(X_1, \\ldots, X_n)$: $F_Y(y) = P[\\text{todas} \\le y] = [F_X(y)]^n$. $W = \\min$: $F_W(w) = 1 - [1 - F_X(w)]^n$.');
  const st = { n: 2 };
  controls.append(slider('$n$', 1, 50, 1, st.n, v => { st.n = v; draw(); }));
  const p = new Plot(plotHost, { xmin: -4, xmax: 4, ymin: 0, ymax: 1, h: 240 });
  function draw() {
    const xs = linspace(-4, 4, 300);
    p.clear();
    p.axes('$x$ ($X \\sim N(0,1)$)', 'CDF');
    p.path(xs.map(x => [x, Phi(x)]), 's3 thick');
    p.path(xs.map(x => [x, Math.pow(Phi(x), st.n)]), 's1 thick');
    p.path(xs.map(x => [x, 1 - Math.pow(1 - Phi(x), st.n)]), 's2 thick');
    out.innerHTML = `<p class="w-note"><span class="legend s3"></span> $F_X$ · <span class="legend s1"></span> $F_{\\max} = F_X^n$ · <span class="legend s2"></span> $F_{\\min}$. Parcial Q1.3: con $n = 2$, $F_Y(y) = [F_X(y)]^2$ (desde la definición de CDF + independencia). $P[\\max \\le 1]$ = ${Math.pow(Phi(1), st.n).toFixed(4)}.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- truncated normal
function truncNormal(host) {
  const { controls, out, plotHost } = frame(host, 'Normal truncada en 0',
    '$f(x \\mid X > 0) = f_X(x)/[1 - \\Phi(-\\mu/\\sigma)]$ para $x > 0$. Es solo la definición de PDF condicional.');
  const st = { mu: 8, s: 3 };
  controls.append(
    slider('$\\mu$', 0.5, 20, 0.5, st.mu, v => { st.mu = v; draw(); }),
    slider('$\\sigma$', 0.5, 12, 0.5, st.s, v => { st.s = v; draw(); })
  );
  const p = new Plot(plotHost, { xmin: -10, xmax: 30, ymin: 0, ymax: 0.2, h: 230 });
  function draw() {
    const c = 1 - Phi(-st.mu / st.s);
    const xs = linspace(st.mu - 4.5 * st.s, st.mu + 4.5 * st.s, 300);
    const ymax = normalPdf(st.mu, st.mu, st.s) / c * 1.15;
    p.set({ xmin: xs[0], xmax: xs[xs.length - 1], ymax });
    p.clear();
    p.axes('$x$', 'densidad');
    p.area(xs.filter(x => x < 0).map(x => [x, normalPdf(x, st.mu, st.s)]), 'area-overlap');
    p.path(xs.map(x => [x, normalPdf(x, st.mu, st.s)]), 's3 thick');
    p.path(xs.filter(x => x >= 0).map(x => [x, normalPdf(x, st.mu, st.s) / c]), 's1 thick');
    out.innerHTML = `<div class="w-stats">${stat('$P[X \\lt 0] = \\Phi(-\\mu/\\sigma) = \\Phi(-1/\\delta)$', fmt(1 - c, 3))}${stat('$\\delta = \\sigma/\\mu$', (st.s / st.mu).toFixed(3))}</div><p class="w-note">Si $P[X \\lt 0]$ es despreciable ($\\delta$ pequeño), la normal se justifica. Si no: normal truncada o lognormal. "This can be a very good exam question".</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- FORM vs SORM curvature
function sormCurv(host) {
  const { controls, out, plotHost } = frame(host, 'FORM vs SORM: el papel de la curvatura',
    'Mismo punto de diseño y mismo $\\beta$; cambia la curvatura $\\kappa$ de la superficie en $u^*$.');
  const st = { beta: 2, k: 0.2 };
  controls.append(
    slider('$\\beta$', 0.5, 3.5, 0.05, st.beta, v => { st.beta = v; draw(); }, v => (+v).toFixed(2)),
    slider('$\\kappa$ (curvatura)', -0.4, 0.8, 0.01, st.k, v => { st.k = v; draw(); }, v => (+v).toFixed(2))
  );
  const p = new Plot(plotHost, { xmin: -4, xmax: 4, ymin: -1.5, ymax: 5, w: 460, h: 340 });
  function draw() {
    const xs = linspace(-4, 4, 200);
    p.clear();
    p.axes('$u_1$', '$u_2$');
    p.poly([[-4, 5], ...xs.map(x => [x, Math.min(5, st.beta + 0.5 * st.k * x * x)]), [4, 5]], 'fail-area');
    p.line(-4, st.beta, 4, st.beta, 'guide c3');
    p.path(xs.map(x => [x, st.beta + 0.5 * st.k * x * x]), 'lsf thick');
    p.dot(0, 0, 4, 'pt0');
    p.dot(0, st.beta, 5, 'pt-star');
    p.circle(0, 0, st.beta, 'beta-circle');
    const form = Phi(-st.beta);
    const exact = simpson(u => phi(u) * Phi(-(st.beta + 0.5 * st.k * u * u)), -8, 8, 1600);
    const breit = 1 + st.beta * st.k > 0 ? form / Math.sqrt(1 + st.beta * st.k) : NaN;
    out.innerHTML = `<div class="w-stats">${stat('FORM $\\Phi(-\\beta)$', fmt(form, 3))}${stat('SORM Breitung', isFinite(breit) ? fmt(breit, 3) : 'no válido ($\\beta\\kappa \\le -1$)')}${stat('Exacto (parábola)', fmt(exact, 3), 'good')}</div>` +
      `<p class="w-note">$\\kappa > 0$: la superficie se curva alejándose del origen; el dominio de falla (sombreado) es más pequeño y $P_{\\text{SORM}} \\lt P_{\\text{FORM}}$. $\\kappa \\lt 0$: al revés. Mismo $\\beta$ no significa misma $P_f$ (falta de comparabilidad). Pregunta típica: "which SORM?" (Breitung, Hohenbichler–Rackwitz, Tvedt).</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- Importance sampling demo
function isDemo(host) {
  const { controls, out, plotHost } = frame(host, 'Importance sampling vs Monte Carlo crudo',
    '$g(u) = \\beta - (u_1 + u_2)/\\sqrt{2}$. IS muestrea alrededor del punto de diseño $u^*$ y corrige con pesos $\\varphi(u)/h(u)$.');
  const st = { beta: 3, logN: 3, seed: 1 };
  controls.append(
    slider('$\\beta$', 1.5, 4.5, 0.1, st.beta, v => { st.beta = v; draw(); }, v => `${(+v).toFixed(1)} ($P_f$ = ${fmt(Phi(-v), 2)})`),
    slider('$N$', 2, 4, 1, st.logN, v => { st.logN = v; draw(); }, v => '$10^{' + v + '}$'),
    button('Nueva semilla', () => { st.seed++; draw(); })
  );
  const p = new Plot(plotHost, { xmin: -4, xmax: 6, ymin: -4, ymax: 6, w: 420, h: 420, ml: 36, mb: 34 });
  function draw() {
    const N = Math.pow(10, st.logN);
    const r = rng(st.seed * 101 + st.logN);
    const a = 1 / Math.SQRT2;
    const us = [st.beta * a, st.beta * a];
    const fail = (u) => st.beta - (u[0] + u[1]) * a <= 0;
    let Kc = 0, sumW = 0, sumW2 = 0;
    const cmcPts = [], isPts = [];
    for (let i = 0; i < N; i++) {
      const u = [gauss(r), gauss(r)];
      if (fail(u)) Kc++;
      if (i < 800) cmcPts.push(u);
      const v = [us[0] + gauss(r), us[1] + gauss(r)];
      const w = fail(v) ? Math.exp(-(v[0] * us[0] + v[1] * us[1]) + 0.5 * (us[0] ** 2 + us[1] ** 2)) : 0;
      sumW += w; sumW2 += w * w;
      if (i < 800) isPts.push([v, fail(v)]);
    }
    const pc = Kc / N;
    const pis = sumW / N;
    const varIs = (sumW2 / N - pis * pis) / N;
    const covIs = pis > 0 ? Math.sqrt(Math.max(varIs, 0)) / pis : Infinity;
    const covC = Kc > 0 ? Math.sqrt((1 - pc) / (N * pc)) : Infinity;
    p.clear();
    p.axes('$u_1$', '$u_2$');
    p.poly([[st.beta * Math.SQRT2 - 10, 10], [10, st.beta * Math.SQRT2 - 10], [10, 10]], 'fail-area');
    cmcPts.forEach(u => p.dot(u[0], u[1], 1.6, 'pt-cmc'));
    isPts.forEach(([u, f]) => p.dot(u[0], u[1], 1.6, f ? 'pt-is-fail' : 'pt-is'));
    p.dot(us[0], us[1], 5, 'pt-star');
    p.text(us[0] + 0.15, us[1] + 0.15, '$u^*$', 'lbl c1');
    const pf = Phi(-st.beta);
    out.innerHTML = `<div class="w-stats">${stat('$P_f$ exacta', fmt(pf, 3))}${stat('CMC: $\\hat{P}_f$', fmt(pc, 3) + ' ($K$ = ' + Kc + ')')}${stat('CMC c.o.v.', isFinite(covC) ? covC.toFixed(3) : '$\\infty$')}${stat('IS: $\\hat{P}_f$', fmt(pis, 3), 'good')}${stat('IS c.o.v.', isFinite(covIs) ? covIs.toFixed(3) : '$\\infty$', 'good')}</div>` +
      `<p class="w-note"><span class="legend s3"></span> muestras CMC (casi ninguna en la falla) · <span class="legend s2"></span> muestras IS alrededor de $u^*$. Sin los pesos $\\varphi/h$, IS daría $P_f \\approx 0.5$ o más: "very biased, very wrong". $h(u)$ debe cubrir todo el dominio de falla.</p>`;
  }
  draw();
}

// ---------------------------------------------------------------- decision trees
function tree(host, title, sub, nodes, start) {
  const { controls, out } = frame(host, title, sub);
  controls.remove();
  const path = [start];
  function draw() {
    const id = path[path.length - 1];
    const node = nodes[id];
    const crumbs = path.slice(0, -1).map((pid, i) => {
      const n = nodes[pid];
      const chosen = n.options.find(o => o[1] === path[i + 1]);
      return `<div class="tree-crumb">${n.q} → <b>${chosen ? chosen[0] : ''}</b></div>`;
    }).join('');
    let body;
    if (node.result) {
      body = `<div class="tree-result">${node.result}</div>`;
    } else {
      body = `<div class="tree-q">${node.q}</div><div class="tree-opts">${node.options.map((o, i) => `<button class="tree-opt" data-i="${i}">${o[0]}</button>`).join('')}</div>`;
    }
    out.innerHTML = crumbs + body + (path.length > 1 ? `<button class="btn btn-small btn-ghost tree-back">← Atrás</button> <button class="btn btn-small btn-ghost tree-reset">Reiniciar</button>` : '');
    out.querySelectorAll('.tree-opt').forEach(b => b.addEventListener('click', () => { path.push(node.options[+b.dataset.i][1]); draw(); }));
    const back = out.querySelector('.tree-back');
    if (back) back.addEventListener('click', () => { path.pop(); draw(); });
    const rs = out.querySelector('.tree-reset');
    if (rs) rs.addEventListener('click', () => { path.length = 1; draw(); });
  }
  draw();
}

function methodTree(host) {
  const nodes = {
    start: { q: '¿Qué información tienes de las variables básicas $X$?', options: [['Solo medias y covarianzas ($\\mu_X$, $C_X$)', 'second'], ['La distribución completa (marginales + dependencia)', 'full']] },
    second: { result: '<b>FOSM</b>: MVFOSM (rápido, pero no invariante: depende de cómo escribas $g$) o <b>Hasofer–Lind</b> (invariante; punto de diseño con HL-RF). Solo obtienes $\\beta$; $\\Phi(-\\beta)$ es una $P_f$ <b>ad hoc</b> ("not true"). <b>No</b> puedes hacer FORM ni Monte Carlo: ambos necesitan distribuciones. <a href="#/estudio/M6">Ver M6</a>' },
    full: { q: '¿Cómo es la función de estado límite $g(X)$?', options: [['Pocas variables (1–2) y región simple', 'direct'], ['Lineal con $X$ normal, o producto de lognormales', 'closed'], ['Explícita y barata de evaluar', 'cheap'], ['Implícita o costosa (modelo de EF)', 'costly']] },
    direct: { result: '<b>Integración directa</b> de la conjunta sobre el dominio de falla: $P_f = \\iint_{g \\le 0} f_X(x)\\, dx$. Es "el camino simple" que el profesor esperaba en el parcial ($P[X+Y>10]$). Dibuja la región antes de integrar. <a href="#/estudio/M3/direct-integration-region">Ver M3</a>' },
    closed: { result: '<b>Solución cerrada exacta</b>: $Z = R - S$ normal ($R$, $S$ conjuntamente normales) o $Z = \\ln(R/S)$ normal (lognormales). Cornell $\\beta = \\mu_Z/\\sigma_Z$ y $P_f = \\Phi(-\\beta)$ <b>exacta</b>. Con la palabra "exact", usa $\\lambda$ y $\\zeta$ exactos (no primer orden). <a href="#/estudio/M4/cornell-exactness">Ver M4</a>' },
    cheap: { q: '¿Qué tan pequeña esperas $P_f$?', options: [['Moderada ($\\approx 10^{-2}$ – $10^{-3}$)', 'cmc'], ['Muy pequeña ($10^{-4}$ o menos)', 'small']] },
    cmc: { result: '<b>Monte Carlo crudo</b> en el espacio original (sin transformar). $N \\approx 100/P_f$ para c.o.v. $\\approx 0.1$. Reporta siempre el c.o.v. y la convergencia. <a href="#/estudio/M9">Ver M9</a>' },
    small: { result: '<b>FORM</b> (rápido, da $u^*$, $\\hat{\\alpha}$ y sensibilidades) y, si la superficie es curva, <b>SORM</b>. Como su error no tiene cota, verifica con <b>importance sampling</b> alrededor de $u^*$, <b>subset simulation</b> o un CMC grande. <a href="#/estudio/M7">Ver M7</a> · <a href="#/estudio/M10">M10</a>' },
    costly: { q: '¿Qué priorizas?', options: [['Rapidez y sensibilidades', 'formcost'], ['Precisión en una $P_f$ pequeña', 'adv']] },
    formcost: { result: '<b>FORM</b> con gradientes por diferencias finitas ($\\approx n+1$ evaluaciones por iteración; converge en pocas iteraciones). Recuerda las dos fuentes de error: no linealidad de $g$ y no normalidad de $X$. Valida si puedes. <a href="#/estudio/M7/form-error-sources">Ver M7</a>' },
    adv: { result: '<b>Importance sampling</b> (centrado en el punto de diseño de FORM) o <b>subset simulation</b> (probabilidades condicionales anidadas, $p_s = 0.1$). Un sustituto de IA (surrogate) acelera, pero el profesor advierte que su error no está cuantificado y pesa mucho cuando $P_f$ es pequeña. <a href="#/estudio/M10">Ver M10</a> · <a href="#/estudio/M12/ai-surrogate-critique">M12</a>' }
  };
  tree(host, '¿Qué método uso?', 'Responde según la información del problema.', nodes, 'start');
}

function transformTree(host) {
  const nodes = {
    start: { q: '¿Tienes las distribuciones de $X$ (no solo $\\mu$ y $C$)?', options: [['Sí', 'jn'], ['No: solo $\\mu_X$ y $C_X$', 'none']] },
    none: { result: '<b>No se puede hacer FORM.</b> Solo Hasofer–Lind con la estandarización $U = L^{-1}D^{-1}(X - \\mu)$ y una $P_f$ <b>ad hoc</b>. "If I don\'t give you this one... you cannot use FORM. Don\'t waste your time." (S10)' },
    jn: { q: '¿$X$ es conjuntamente normal?', options: [['Sí', 'c1'], ['No', 'ind']] },
    c1: { result: '<b>Caso I</b>: transformación lineal $U = (D_X L_X)^{-1}(X - \\mu_X)$, Jacobiano constante. Es la misma de FOSM/HL: mismo $u^*$ y mismo $\\beta$. Ahora $\\Phi(-\\beta)$ sí es la $P_f$ de FORM (exacta solo si $g$ es lineal).' },
    ind: { q: '¿Las $X_i$ son estadísticamente independientes?', options: [['Sí', 'c2'], ['No', 'dep']] },
    c2: { result: '<b>Caso II</b>: $U_i = \\Phi^{-1}(F_{X_i}(X_i))$, $X_i = F_{X_i}^{-1}(\\Phi(U_i))$. Exacta si las CDF son continuas y estrictamente crecientes. El Jacobiano se recalcula en cada iteración. Prueba corta (posible pregunta): $F_U(u) = P[F_X(X) \\le \\Phi(u)] = \\Phi(u)$.' },
    dep: { q: '¿Qué conoces de la dependencia?', options: [['La conjunta completa (condicionales)', 'c3'], ['Solo marginales + matriz de correlación', 'c4']] },
    c3: { result: '<b>Caso III – Rosenblatt</b>: $U_1 = \\Phi^{-1}(F_{X_1}(X_1))$, $U_2 = \\Phi^{-1}(F_{X_2 \\mid X_1}(X_2 \\mid X_1)), \\ldots$ Exacta, pero <b>depende del orden</b> de las variables.' },
    c4: { result: '<b>Caso IV – Nataf</b>: $Z_i = \\Phi^{-1}(F_{X_i}(X_i))$ con correlación $R_0 \\neq R_X$ (Liu & Der Kiureghian 1986), luego $U = L_0^{-1} Z$. Es <b>aproximada</b>: supone una dependencia "gaussiana" (cópula gaussiana).' }
  };
  tree(host, '¿Qué transformación al espacio normal estándar?', 'Casos I–IV (S10–S11).', nodes, 'start');
}
