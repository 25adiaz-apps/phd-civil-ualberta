// Numerical helpers: standard normal, lognormal, seeded random numbers, safe expression parser.

// Logistic sigmoid g(z) = 1/(1+e^-z)
export function sigmoid(z) {
  return 1 / (1 + Math.exp(-z));
}

// Standard normal PDF
export function phi(x) {
  return Math.exp(-0.5 * x * x) / Math.sqrt(2 * Math.PI);
}

// Complementary error function (Numerical Recipes erfc, relative error < 1.2e-7)
function erfc(x) {
  const z = Math.abs(x);
  const t = 1 / (1 + 0.5 * z);
  const r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 +
    t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 +
    t * (-0.82215223 + t * 0.17087277)))))))));
  return x >= 0 ? r : 2 - r;
}

// Standard normal CDF, accurate in the far tails (needed for P_f ~ 1e-6)
export function Phi(x) {
  return 0.5 * erfc(-x / Math.SQRT2);
}

// Inverse standard normal CDF (Acklam's algorithm + one Newton refinement step)
export function PhiInv(p) {
  if (p <= 0) return -Infinity;
  if (p >= 1) return Infinity;
  const a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
    1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00];
  const b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
    6.680131188771972e+01, -1.328068155288572e+01];
  const c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
    -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00];
  const d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
    3.754408661907416e+00];
  const pLow = 0.02425;
  let x;
  if (p < pLow) {
    const q = Math.sqrt(-2 * Math.log(p));
    x = (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) /
      ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1);
  } else if (p <= 1 - pLow) {
    const q = p - 0.5;
    const r = q * q;
    x = (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q /
      (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
  } else {
    const q = Math.sqrt(-2 * Math.log(1 - p));
    x = -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) /
      ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1);
  }
  // One Newton step to polish
  const e = Phi(x) - p;
  const u = e * Math.sqrt(2 * Math.PI) * Math.exp(x * x / 2);
  return x - u / (1 + x * u / 2);
}

// Lognormal parameters from mean and c.o.v. (exact relations)
export function lnParams(mu, delta) {
  const zeta2 = Math.log(1 + delta * delta);
  return { lambda: Math.log(mu) - 0.5 * zeta2, zeta: Math.sqrt(zeta2) };
}

// Mean and c.o.v. from lognormal parameters
export function lnMoments(lambda, zeta) {
  const mu = Math.exp(lambda + 0.5 * zeta * zeta);
  const delta = Math.sqrt(Math.exp(zeta * zeta) - 1);
  return { mu, sigma: mu * delta, delta, median: Math.exp(lambda), mode: Math.exp(lambda - zeta * zeta) };
}

export function normalPdf(x, mu, s) { return phi((x - mu) / s) / s; }
export function normalCdf(x, mu, s) { return Phi((x - mu) / s); }
export function lognPdf(x, lambda, zeta) {
  if (x <= 0) return 0;
  return phi((Math.log(x) - lambda) / zeta) / (x * zeta);
}
export function lognCdf(x, lambda, zeta) {
  if (x <= 0) return 0;
  return Phi((Math.log(x) - lambda) / zeta);
}

// Seeded random generator (mulberry32) so that every demo is repeatable
export function rng(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

// Standard normal sample by Box-Muller using a given uniform generator
export function gauss(rand) {
  let u1 = rand();
  while (u1 <= 1e-300) u1 = rand();
  const u2 = rand();
  return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
}

// Simple numerical integration (Simpson) on [a, b] with n even intervals
export function simpson(f, a, b, n = 400) {
  if (n % 2) n += 1;
  const h = (b - a) / n;
  let s = f(a) + f(b);
  for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2);
  return s * h / 3;
}

// Safe arithmetic expression parser for numeric answers.
// Accepts numbers (1.5, 3e-5, 3.2x10^-5 written as 3.2*10^-5), + - * / ^, parentheses,
// constants pi, e, and the functions sqrt, ln, log (natural), log10, exp, abs, sig/g (sigmoid), tanh, relu, floor, ceil.
export function parseNumber(text) {
  if (text === null || text === undefined) return NaN;
  let s = String(text).trim().replace(/,/g, '.').replace(/×/g, '*').replace(/·/g, '*')
    .replace(/−/g, '-').replace(/\s+/g, '');
  s = s.replace(/(\d)x10\^/gi, '$1*10^');
  if (s === '') return NaN;
  let pos = 0;
  const peek = () => s[pos];
  const funcs = {
    sqrt: Math.sqrt, ln: Math.log, log: Math.log, log10: Math.log10, exp: Math.exp, abs: Math.abs,
    phi: Phi, Phi: Phi, phiinv: PhiInv, Phiinv: PhiInv, PhiInv: PhiInv,
    sig: sigmoid, sigmoid: sigmoid, g: sigmoid, tanh: Math.tanh, relu: (v) => Math.max(0, v),
    floor: Math.floor, ceil: Math.ceil
  };
  function parseExpr() {
    let v = parseTerm();
    while (peek() === '+' || peek() === '-') {
      const op = s[pos++];
      const w = parseTerm();
      v = op === '+' ? v + w : v - w;
    }
    return v;
  }
  function parseTerm() {
    let v = parseFactor();
    while (peek() === '*' || peek() === '/') {
      const op = s[pos++];
      const w = parseFactor();
      v = op === '*' ? v * w : v / w;
    }
    return v;
  }
  function parseFactor() {
    let v = parseUnary();
    if (peek() === '^') { pos++; v = Math.pow(v, parseFactor()); }
    return v;
  }
  function parseUnary() {
    if (peek() === '-') { pos++; return -parseUnary(); }
    if (peek() === '+') { pos++; return parseUnary(); }
    return parsePrimary();
  }
  function parsePrimary() {
    if (peek() === '(') {
      pos++;
      const v = parseExpr();
      if (peek() !== ')') throw new Error('paren');
      pos++;
      return v;
    }
    const num = /^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i.exec(s.slice(pos));
    if (num) { pos += num[0].length; return parseFloat(num[0]); }
    const id = /^[a-zA-Z]+/.exec(s.slice(pos));
    if (id) {
      pos += id[0].length;
      const name = id[0];
      if (name === 'pi') return Math.PI;
      if (name === 'e') return Math.E;
      const f = funcs[name];
      if (!f) throw new Error('fn');
      if (peek() !== '(') throw new Error('fn(');
      pos++;
      const v = parseExpr();
      if (peek() !== ')') throw new Error('paren');
      pos++;
      return f(v);
    }
    throw new Error('token');
  }
  try {
    const v = parseExpr();
    if (pos !== s.length) return NaN;
    return v;
  } catch (e) {
    return NaN;
  }
}

// Compare a typed answer against the key with a tolerance {rel} or {abs}
export function numericMatch(value, key, tol) {
  if (!isFinite(value) || key === null || key === undefined) return false;
  const t = tol || { rel: 0.02 };
  if (t.abs !== undefined && t.abs !== null) return Math.abs(value - key) <= t.abs;
  const rel = t.rel !== undefined ? t.rel : 0.02;
  if (key === 0) return Math.abs(value) <= 1e-9;
  return Math.abs(value - key) <= rel * Math.abs(key);
}

// Format numbers compactly (scientific notation for small values)
export function fmt(x, digits = 3) {
  if (x === null || x === undefined || !isFinite(x)) return String(x);
  if (x === 0) return '0';
  const ax = Math.abs(x);
  if (ax < 1e-3 || ax >= 1e5) {
    const e = Math.floor(Math.log10(ax));
    const m = x / Math.pow(10, e);
    // TeX, rendered as math by typesetText (HTML) or setSvgText (plot ticks)
    return `$${m.toFixed(digits - 1)}\\times10^{${e}}$`;
  }
  return Number(x.toPrecision(digits + 1)).toString();
}
