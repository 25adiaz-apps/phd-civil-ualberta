// Calculation gym: hand-calculation drills with fresh random numbers, instant grading and worked steps.
// Each drill generator receives a seeded random function and returns
//   { prompt, fields: [{key, label, answer, tol?} | {key, label, choices:[...], answer}], steps }.
import { mdToHtml, mdInline, escapeHtml, enhance } from './render.js';
import { parseNumber, numericMatch, rng, sigmoid } from './numerics.js';
import { getLocal, setLocal } from './store.js';
import * as gh from './github.js';

// ------------------------------------------------------------------ helpers
const r4 = (x) => +(+x).toFixed(4);
const r3 = (x) => +(+x).toFixed(3);
const sgn = (x) => (x < 0 ? `- ${Math.abs(x)}` : `+ ${x}`);
const par = (x) => (x < 0 ? `(${x})` : `${x}`);
const mat = (rows) => `\\begin{bmatrix} ${rows.map(r => r.join(' & ')).join(' \\\\ ')} \\end{bmatrix}`;
const vec = (v) => `\\begin{bmatrix} ${v.join(' \\\\ ')} \\end{bmatrix}`;
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);

function tools(rand) {
  const ri = (a, b) => a + Math.floor(rand() * (b - a + 1));
  const pick = (arr) => arr[Math.floor(rand() * arr.length)];
  const r1 = (a, b) => ri(Math.round(a * 10), Math.round(b * 10)) / 10;
  const nz = (a, b) => { let v = 0; while (v === 0) v = ri(a, b); return v; };
  const shuffle = (arr) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  return { ri, pick, r1, nz, shuffle };
}

// ------------------------------------------------------------------ drills
export const DRILLS = [
  { id: 'normal-eq', module: 'M1', title: 'Ecuación normal (1 rasgo)', gen: drillNormalEq },
  { id: 'gd-step', module: 'M1', title: 'Un paso de descenso de gradiente', gen: drillGdStep },
  { id: 'logistic', module: 'M2', title: 'Logística: θᵀx, h y costo', gen: drillLogistic },
  { id: 'softmax', module: 'M2', title: 'Softmax', gen: drillSoftmax },
  { id: 'metrics', module: 'M4', title: 'Precision, recall y F1', gen: drillMetrics },
  { id: 'biasvar', module: 'M4', title: 'Diagnóstico sesgo/varianza', gen: drillBiasVar },
  { id: 'kernel', module: 'M5', title: 'Kernel gaussiano y landmarks', gen: drillKernel },
  { id: 'svm-hard', module: 'M5', title: 'SVM de margen duro con 2 vectores de soporte', gen: drillSvmHard },
  { id: 'forward', module: 'M6', title: 'Forward pass 2-2-1', gen: drillForward },
  { id: 'backprop', module: 'M6', title: 'Backprop: δ de salida y actualización', gen: drillBackprop },
  { id: 'gates', module: 'M6', title: 'Compuertas lógicas con una neurona', gen: drillGates },
  { id: 'corr-conv', module: 'M7', title: 'Correlación vs convolución', gen: drillCorrConv },
  { id: 'out-size', module: 'M7', title: 'Tamaño de salida y parámetros', gen: drillOutSize },
  { id: 'multichannel', module: 'M7', title: 'Convolución de 3 canales con sesgo', gen: drillMultichannel },
  { id: 'pooling', module: 'M7', title: 'Max y average pooling', gen: drillPooling },
  { id: 'kmeans', module: 'M8', title: 'Una iteración de k-means', gen: drillKmeans },
  { id: 'pca', module: 'M9', title: 'PCA 2×2 a mano', gen: drillPca },
  { id: 'qlearn', module: 'M10', title: 'Q-learning, retorno y ε-greedy', gen: drillQlearn }
];

function drillNormalEq(rand) {
  const { ri, pick, shuffle } = tools(rand);
  const xs = shuffle([0, 1, 2, 3, 4, 5, 6, 7, 8]).slice(0, 5).sort((a, b) => a - b);
  const b1 = pick([0.5, 1, 1.5, 2, 3, -1, -2]);
  const b0 = ri(-3, 6);
  const ys = xs.map(x => Math.round(b0 + b1 * x + ri(-1, 1)));
  const m = xs.length;
  const xb = xs.reduce((a, b) => a + b, 0) / m, yb = ys.reduce((a, b) => a + b, 0) / m;
  const sxx = xs.reduce((a, x) => a + (x - xb) ** 2, 0);
  const sxy = xs.reduce((a, x, i) => a + (x - xb) * (ys[i] - yb), 0);
  const t1 = sxy / sxx, t0 = yb - t1 * xb;
  return {
    prompt: `Fit $h_\\theta(x) = \\theta_0 + \\theta_1 x$ to the data below with the **normal equation** (equivalently, least squares).\n\n| $x$ | ${xs.join(' | ')} |\n|---|${xs.map(() => '---').join('|')}|\n| $y$ | ${ys.join(' | ')} |`,
    fields: [
      { key: 't0', label: '$\\theta_0$', answer: t0, tol: { abs: 0.01 } },
      { key: 't1', label: '$\\theta_1$', answer: t1, tol: { abs: 0.005 } }
    ],
    steps: `1. Medias: $\\bar x = ${r4(xb)}$, $\\bar y = ${r4(yb)}$.\n2. $S_{xx} = \\sum (x-\\bar x)^2 = ${r4(sxx)}$; $S_{xy} = \\sum (x-\\bar x)(y-\\bar y) = ${r4(sxy)}$.\n3. $\\theta_1 = S_{xy}/S_{xx} = ${r4(t1)}$.\n4. $\\theta_0 = \\bar y - \\theta_1 \\bar x = ${r4(t0)}$.\n\nEs lo mismo que $\\theta = (X^TX)^{-1}X^Ty$ con la columna de unos en $X$. Sin la columna de unos el modelo pasaría por el origen.`
  };
}

function drillGdStep(rand) {
  const { ri, pick } = tools(rand);
  const xs = [1, 2, 3].map(() => ri(0, 4));
  const ys = xs.map(x => x * pick([1, 2]) + ri(-1, 2));
  const t0 = pick([0, 0, 1, -1]), t1 = pick([0, 0.5, 1]);
  const alpha = pick([0.1, 0.05, 0.2, 0.01]);
  const m = 3;
  const h = xs.map(x => t0 + t1 * x);
  const e = h.map((v, i) => v - ys[i]);
  const J = e.reduce((a, v) => a + v * v, 0) / (2 * m);
  const g0 = e.reduce((a, v) => a + v, 0) / m;
  const g1 = e.reduce((a, v, i) => a + v * xs[i], 0) / m;
  const n0 = t0 - alpha * g0, n1 = t1 - alpha * g1;
  return {
    prompt: `Linear regression $h_\\theta(x) = \\theta_0 + \\theta_1 x$ with $J(\\theta) = \\frac{1}{2m}\\sum (h_\\theta(x^{(i)}) - y^{(i)})^2$.\n\nData: ${xs.map((x, i) => `$(${x}, ${ys[i]})$`).join(', ')}. Start at $\\theta_0 = ${t0}$, $\\theta_1 = ${t1}$, learning rate $\\alpha = ${alpha}$.\n\nCompute $J$ at the start and the parameters after **one** (simultaneous) gradient-descent step.`,
    fields: [
      { key: 'J', label: '$J(\\theta)$ inicial', answer: J, tol: { abs: 0.01 } },
      { key: 'n0', label: '$\\theta_0$ nuevo', answer: n0, tol: { abs: 0.0015 } },
      { key: 'n1', label: '$\\theta_1$ nuevo', answer: n1, tol: { abs: 0.0015 } }
    ],
    steps: `1. Predicciones $h = ${h.map(r4).join(', ')}$; errores $h - y = ${e.map(r4).join(', ')}$.\n2. $J = \\frac{1}{2\\cdot 3}(${e.map(v => r4(v) + '^2').join(' + ')}) = ${r4(J)}$.\n3. $\\partial J/\\partial\\theta_0 = \\frac{1}{3}\\sum (h-y) = ${r4(g0)}$; $\\partial J/\\partial\\theta_1 = \\frac{1}{3}\\sum (h-y)x = ${r4(g1)}$.\n4. Simultáneo: $\\theta_0 = ${t0} - ${alpha}\\cdot${par(r4(g0))} = ${r4(n0)}$; $\\theta_1 = ${t1} - ${alpha}\\cdot${par(r4(g1))} = ${r4(n1)}$.\n\nTrampa: calcular $\\theta_1$ con el $\\theta_0$ ya actualizado.`
  };
}

function drillLogistic(rand) {
  const { ri, pick } = tools(rand);
  const th = [ri(-8, 4), ri(-3, 3), ri(-3, 3)];
  const x = [1, ri(0, 4), ri(0, 4)];
  const z = dot(th, x);
  const h = sigmoid(z);
  const y = pick([0, 1]);
  const cost = y === 1 ? -Math.log(h) : -Math.log(1 - h);
  return {
    prompt: `Logistic regression with $\\theta = ${vec(th)}$ and the example $x = ${vec(x)}$ (with $x_0 = 1$), true label $y = ${y}$.\n\nCompute $\\theta^Tx$, $h_\\theta(x)$, the predicted class (threshold 0.5) and the cost of this example.`,
    fields: [
      { key: 'z', label: '$\\theta^Tx$', answer: z, tol: { abs: 0.001 } },
      { key: 'h', label: '$h_\\theta(x)$', answer: h, tol: { abs: 0.002 } },
      { key: 'cls', label: 'Clase predicha', choices: ['0', '1'], answer: z >= 0 ? '1' : '0' },
      { key: 'cost', label: 'Costo (log natural)', answer: cost, tol: { rel: 0.02, abs: 0.002 } }
    ],
    steps: `1. $\\theta^Tx = ${th[0]}\\cdot 1 ${sgn(th[1])}\\cdot ${x[1]} ${sgn(th[2])}\\cdot ${x[2]} = ${z}$.\n2. $h = g(${z}) = 1/(1+e^{${-z}}) = ${r4(h)}$.\n3. Clase: $\\theta^Tx ${z >= 0 ? '\\ge' : '<'} 0 \\Rightarrow y = ${z >= 0 ? 1 : 0}$.\n4. Costo con $y = ${y}$: $${y === 1 ? '-\\ln h' : '-\\ln(1-h)'} = ${r4(cost)}$.\n\nTrampa: usar $\\log_{10}$ (daría ${r4(cost / Math.LN10)}).`
  };
}

function drillSoftmax(rand) {
  const { ri, r1 } = tools(rand);
  const x = [1, r1(0, 1), r1(0, 1)];
  const T = [0, 1, 2].map(() => [ri(-2, 3), ri(-2, 3), ri(-2, 3)]);
  const z = T.map(t => dot(t, x));
  const ex = z.map(Math.exp);
  const tot = ex.reduce((a, b) => a + b, 0);
  const P = ex.map(v => v / tot);
  const j = ri(0, 2);
  const best = P.indexOf(Math.max(...P));
  return {
    prompt: `Softmax classifier with three classes. Input $x_1 = ${x[1]}$, $x_2 = ${x[2]}$ (use $x_0 = 1$) and parameters\n$\\theta_1 = [${T[0].join(', ')}]$, $\\theta_2 = [${T[1].join(', ')}]$, $\\theta_3 = [${T[2].join(', ')}]$.\n\nCompute $P(y = ${j + 1} \\mid x)$ and the predicted class.`,
    fields: [
      { key: 'p', label: `$P(y=${j + 1}\\mid x)$`, answer: P[j], tol: { abs: 0.003 } },
      { key: 'cls', label: 'Clase predicha', choices: ['1', '2', '3'], answer: String(best + 1) }
    ],
    steps: `1. $z_k = \\theta_k^Tx$: ${z.map((v, k) => `$z_${k + 1} = ${r4(v)}$`).join(', ')}.\n2. $e^{z}$: ${ex.map(v => r4(v)).join(', ')}; suma $= ${r4(tot)}$.\n3. $P = e^{z_k}/\\sum e^{z}$: ${P.map((v, k) => `$P_${k + 1} = ${r4(v)}$`).join(', ')} (suman 1).\n4. Clase predicha: la de mayor $z$, la ${best + 1}.`
  };
}

function drillMetrics(rand) {
  const { ri } = tools(rand);
  const TP = ri(10, 60), FP = ri(2, 30), FN = ri(2, 30), TN = ri(20, 120);
  const P = TP / (TP + FP), R = TP / (TP + FN), F1 = 2 * P * R / (P + R), A = (TP + TN) / (TP + FP + FN + TN);
  return {
    prompt: `A crack detector is evaluated on ${TP + FP + FN + TN} images: TP = ${TP}, FP = ${FP}, FN = ${FN}, TN = ${TN}.\n\nCompute precision, recall, F1 and accuracy.`,
    fields: [
      { key: 'P', label: 'Precision', answer: P, tol: { abs: 0.003 } },
      { key: 'R', label: 'Recall', answer: R, tol: { abs: 0.003 } },
      { key: 'F1', label: 'F1', answer: F1, tol: { abs: 0.003 } },
      { key: 'A', label: 'Accuracy', answer: A, tol: { abs: 0.003 } }
    ],
    steps: `1. Precision $= TP/(TP+FP) = ${TP}/${TP + FP} = ${r4(P)}$.\n2. Recall $= TP/(TP+FN) = ${TP}/${TP + FN} = ${r4(R)}$.\n3. $F_1 = 2PR/(P+R) = ${r4(F1)}$.\n4. Accuracy $= (TP+TN)/\\text{total} = ${TP + TN}/${TP + FP + FN + TN} = ${r4(A)}$.\n\nTrampa: confundir recall con $TP/(TP+FP)$.`
  };
}

function drillBiasVar(rand) {
  const { pick } = tools(rand);
  const target = pick([1, 2, 3, 5]);
  const kind = pick(['bias', 'variance', 'both', 'ok']);
  let train, dev;
  if (kind === 'bias') { train = target + pick([7, 9, 10, 12]); dev = train + pick([1, 2]); }
  else if (kind === 'variance') { train = target + pick([0, 1]); dev = train + pick([8, 10, 12]); }
  else if (kind === 'both') { train = target + pick([8, 10]); dev = train + pick([10, 15]); }
  else { train = target + pick([0, 1]); dev = train + pick([0, 1]); }
  const bias = train - target, variance = dev - train;
  const labels = { bias: 'Alto sesgo', variance: 'Alta varianza', both: 'Alto sesgo y alta varianza', ok: 'Ninguno: cerca del objetivo' };
  return {
    prompt: `You are building a bridge-type classifier. The target error is ${target}%. The training error is ${train}% and the dev error is ${dev}%.\n\nWhat kind of problem is this? Would adding more training data help significantly?`,
    fields: [
      { key: 'b', label: 'Sesgo (puntos %)', answer: bias, tol: { abs: 0.01 } },
      { key: 'v', label: 'Varianza (puntos %)', answer: variance, tol: { abs: 0.01 } },
      { key: 'd', label: 'Diagnóstico', choices: Object.values(labels), answer: labels[kind] },
      { key: 'm', label: '¿Más datos ayuda mucho?', choices: ['Sí', 'No'], answer: kind === 'variance' || kind === 'both' ? 'Sí' : 'No' }
    ],
    steps: `1. Sesgo ≈ error de train − objetivo $= ${train} - ${target} = ${bias}$ puntos.\n2. Varianza ≈ error de dev − error de train $= ${dev} - ${train} = ${variance}$ puntos.\n3. ${labels[kind]}. ${kind === 'bias' ? 'Más datos no ayuda: modelo más complejo, más rasgos, λ↓.' : kind === 'variance' ? 'Más datos sí ayuda; también λ↑ o menos rasgos.' : kind === 'both' ? 'Hay que atacar los dos: primero el sesgo (modelo más grande) y luego la varianza (más datos, regularización).' : 'Ya estás cerca del objetivo.'}\n\nTrampa: juzgar el sesgo sin compararlo con el error objetivo.`
  };
}

function drillKernel(rand) {
  const { ri, pick } = tools(rand);
  const x = [ri(0, 4), ri(0, 4)];
  const l = [ri(0, 4), ri(0, 4)];
  const s2 = pick([0.5, 1, 2, 4]);
  const d2 = (x[0] - l[0]) ** 2 + (x[1] - l[1]) ** 2;
  const f = Math.exp(-d2 / (2 * s2));
  // prediction with two landmarks
  const t = [pick([-0.5, -1, -0.3]), pick([1, 0.8, 0.6]), pick([1, 0.5, -1])];
  const l2 = [ri(0, 4), ri(0, 4)];
  const f2 = Math.exp(-(((x[0] - l2[0]) ** 2 + (x[1] - l2[1]) ** 2)) / (2 * s2));
  const score = t[0] + t[1] * f + t[2] * f2;
  return {
    prompt: `Gaussian kernel $f = \\exp\\left(-\\frac{\\lVert x - l\\rVert^2}{2\\sigma^2}\\right)$ with $\\sigma^2 = ${s2}$.\n\nPoint $x = (${x.join(', ')})$, landmarks $l^{(1)} = (${l.join(', ')})$ and $l^{(2)} = (${l2.join(', ')})$.\n\n(a) Compute $f_1$ = similarity to $l^{(1)}$.\n(b) The SVM predicts $y = 1$ if $\\theta_0 + \\theta_1 f_1 + \\theta_2 f_2 \\ge 0$ with $\\theta = (${t.join(', ')})$. What does it predict?`,
    fields: [
      { key: 'f', label: '$f_1$', answer: f, tol: { abs: 0.002 } },
      { key: 'y', label: 'Predicción', choices: ['y = 1', 'y = 0'], answer: score >= 0 ? 'y = 1' : 'y = 0' }
    ],
    steps: `1. $\\lVert x - l^{(1)}\\rVert^2 = ${d2}$; $f_1 = e^{-${d2}/${2 * s2}} = ${r4(f)}$.\n2. $\\lVert x - l^{(2)}\\rVert^2 = ${(x[0] - l2[0]) ** 2 + (x[1] - l2[1]) ** 2}$; $f_2 = ${r4(f2)}$.\n3. $\\theta_0 + \\theta_1 f_1 + \\theta_2 f_2 = ${t[0]} + ${t[1]}\\cdot${r4(f)} ${sgn(t[2])}\\cdot${r4(f2)} = ${r4(score)}$ → ${score >= 0 ? '$y = 1$' : '$y = 0$'}.\n\nTrampa: olvidar el 2 de $2\\sigma^2$ (daría ${r4(Math.exp(-d2 / s2))}).`
  };
}

function drillSvmHard(rand) {
  const { ri } = tools(rand);
  let xp, xm;
  do { xp = [ri(0, 4), ri(0, 4)]; xm = [ri(0, 4), ri(0, 4)]; } while (xp[0] === xm[0] && xp[1] === xm[1]);
  const w = [xp[0] - xm[0], xp[1] - xm[1]];
  const n2 = w[0] ** 2 + w[1] ** 2;
  const c = 2 / n2;
  const th = [c * w[0], c * w[1]];
  const t0 = 1 - dot(th, xp);
  const margin = Math.sqrt(n2);
  return {
    prompt: `A hard-margin linear SVM has exactly two support vectors: $x_+ = (${xp.join(', ')})$ with $y = +1$ and $x_- = (${xm.join(', ')})$ with $y = -1$.\n\nFind $\\theta_0, \\theta_1, \\theta_2$ (with $\\theta^Tx_+ + \\theta_0 = 1$ and $\\theta^Tx_- + \\theta_0 = -1$) and the margin width $2/\\lVert\\theta\\rVert$.`,
    fields: [
      { key: 't1', label: '$\\theta_1$', answer: th[0], tol: { abs: 0.002 } },
      { key: 't2', label: '$\\theta_2$', answer: th[1], tol: { abs: 0.002 } },
      { key: 't0', label: '$\\theta_0$', answer: t0, tol: { abs: 0.002 } },
      { key: 'mg', label: 'Margen $2/\\lVert\\theta\\rVert$', answer: margin, tol: { abs: 0.003 } }
    ],
    steps: `1. $\\theta$ es paralelo a $x_+ - x_- = (${w.join(', ')})$: $\\theta = c\\,(${w.join(', ')})$.\n2. Restando las dos restricciones: $c\\,\\lVert x_+ - x_-\\rVert^2 = 2 \\Rightarrow c = 2/${n2} = ${r4(c)}$ → $\\theta = (${r4(th[0])}, ${r4(th[1])})$.\n3. $\\theta_0 = 1 - \\theta^Tx_+ = ${r4(t0)}$.\n4. Margen $= 2/\\lVert\\theta\\rVert = \\lVert x_+ - x_-\\rVert = ${r4(margin)}$ (la frontera pasa por el punto medio).`
  };
}

function drillForward(rand) {
  const { r1, pick } = tools(rand);
  const x = [1, pick([0, 1, 2]), pick([0, 1, 2, 3])];
  const T1 = [[r1(-1, 1), r1(-1, 1), r1(-1, 1)], [r1(-1, 1), r1(-1, 1), r1(-1, 1)]];
  const T2 = [r1(-1, 1), r1(-1, 1), r1(-1, 1)];
  const z2 = T1.map(r => dot(r, x));
  const a2 = z2.map(sigmoid);
  const z3 = dot(T2, [1, ...a2]);
  const h = sigmoid(z3);
  return {
    prompt: `A network with 2 inputs, 2 hidden sigmoid units and 1 sigmoid output. Input $x = (${x[1]}, ${x[2]})$ (add $x_0 = 1$),\n$$\\Theta^{(1)} = ${mat(T1)}, \\qquad \\Theta^{(2)} = ${mat([T2])}.$$\nCompute $a_1^{(2)}$, $a_2^{(2)}$ and $h_\\Theta(x)$.`,
    fields: [
      { key: 'a1', label: '$a_1^{(2)}$', answer: a2[0], tol: { abs: 0.002 } },
      { key: 'a2', label: '$a_2^{(2)}$', answer: a2[1], tol: { abs: 0.002 } },
      { key: 'h', label: '$h_\\Theta(x)$', answer: h, tol: { abs: 0.002 } }
    ],
    steps: `1. $z^{(2)} = \\Theta^{(1)} [1, ${x[1]}, ${x[2]}]^T = (${z2.map(r4).join(', ')})$.\n2. $a^{(2)} = g(z^{(2)}) = (${a2.map(r4).join(', ')})$.\n3. $z^{(3)} = ${T2[0]} ${sgn(T2[1])}\\cdot${r4(a2[0])} ${sgn(T2[2])}\\cdot${r4(a2[1])} = ${r4(z3)}$ (el primer peso multiplica al sesgo $a_0^{(2)} = 1$).\n4. $h = g(${r4(z3)}) = ${r4(h)}$.`
  };
}

function drillBackprop(rand) {
  const { r1, pick } = tools(rand);
  const ah = [r1(0.4, 0.8), r1(0.4, 0.8)];
  const w = [r1(0.1, 0.9), r1(0.1, 0.9)];
  const b = r1(0.1, 0.8);
  const y = pick([0.01, 0.99, 0, 1]);
  const alpha = pick([0.5, 0.1, 1]);
  const z = b + w[0] * ah[0] + w[1] * ah[1];
  const a = sigmoid(z);
  const delta = (a - y) * a * (1 - a);
  const g = delta * ah[0];
  const wn = w[0] - alpha * g;
  return {
    prompt: `One sigmoid output neuron receives the hidden activations $a_{h1} = ${ah[0]}$, $a_{h2} = ${ah[1]}$ through weights $w_1 = ${w[0]}$, $w_2 = ${w[1]}$ and bias $b = ${b}$. Target $y = ${y}$; error $J = \\frac{1}{2}(a - y)^2$; learning rate $\\alpha = ${alpha}$.\n\nCompute the output $a$, the output delta $\\delta = (a - y)\\,a(1-a)$, $\\partial J/\\partial w_1$ and the updated $w_1$.`,
    fields: [
      { key: 'a', label: 'Salida $a$', answer: a, tol: { abs: 0.002 } },
      { key: 'd', label: '$\\delta$', answer: delta, tol: { abs: 0.0008 } },
      { key: 'g', label: '$\\partial J/\\partial w_1$', answer: g, tol: { abs: 0.0008 } },
      { key: 'w', label: '$w_1$ nuevo', answer: wn, tol: { abs: 0.0015 } }
    ],
    steps: `1. $z = ${b} + ${w[0]}\\cdot${ah[0]} + ${w[1]}\\cdot${ah[1]} = ${r4(z)}$; $a = g(z) = ${r4(a)}$.\n2. $\\delta = (a - y)\\,a(1-a) = (${r4(a)} - ${y})\\cdot${r4(a)}\\cdot${r4(1 - a)} = ${r4(delta)}$.\n3. $\\partial J/\\partial w_1 = \\delta\\, a_{h1} = ${r4(delta)}\\cdot${ah[0]} = ${r4(g)}$.\n4. $w_1 = ${w[0]} - ${alpha}\\cdot${par(r4(g))} = ${r4(wn)}$.\n\nTrampa: olvidar el factor $a(1-a)$ de la derivada de la sigmoide.`
  };
}

function drillGates(rand) {
  const { pick } = tools(rand);
  const lib = [
    ['AND', [-30, 20, 20]], ['OR', [-10, 20, 20]], ['NAND', [30, -20, -20]], ['NOR', [10, -20, -20]],
    ['x₁ AND (NOT x₂)', [-10, 20, -20]], ['(NOT x₁) AND x₂', [-10, -20, 20]]
  ];
  const [name, w0] = pick(lib);
  const k = pick([1, 1, 0.5]);
  const w = w0.map(v => v * k);
  const inputs = [[0, 0], [0, 1], [1, 0], [1, 1]];
  const zs = inputs.map(([a, b]) => w[0] + w[1] * a + w[2] * b);
  return {
    prompt: `A single sigmoid neuron computes $h = g(${w[0]} ${sgn(w[1])}x_1 ${sgn(w[2])}x_2)$ with $x_1, x_2 \\in \\{0, 1\\}$.\n\nWhich logical function does it implement? Also give $z$ for $x_1 = 1$, $x_2 = 1$.`,
    fields: [
      { key: 'z', label: '$z$ en (1, 1)', answer: zs[3], tol: { abs: 0.01 } },
      { key: 'f', label: 'Función', choices: lib.map(l => l[0]), answer: name }
    ],
    steps: `Tabla: ${inputs.map((p, i) => `$(${p.join(',')}) \\to z = ${zs[i]} \\to h \\approx ${zs[i] > 0 ? 1 : 0}$`).join('; ')}.\n\nCon $|z| \\ge 4.6$ la sigmoide ya da más de 0.99 o menos de 0.01. Esa tabla es la de ${name}.`
  };
}

function drillCorrConv(rand) {
  const { ri } = tools(rand);
  const I = [0, 1, 2, 3].map(() => [0, 1, 2, 3].map(() => ri(0, 5)));
  const K = [0, 1, 2].map(() => [0, 1, 2].map(() => ri(-1, 2)));
  const r = ri(0, 1), c = ri(0, 1);
  let corr = 0, conv = 0;
  const Kf = K.map(row => row.slice().reverse()).reverse();
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { corr += K[i][j] * I[r + i][c + j]; conv += Kf[i][j] * I[r + i][c + j]; }
  return {
    prompt: `Image $f$ (4×4) and mask $w$ (3×3), no padding, stride 1 (the output is 2×2):\n$$f = ${mat(I)}, \\qquad w = ${mat(K)}$$\nCompute the output at row ${r + 1}, column ${c + 1} for **cross-correlation** $w \\otimes f$ and for **convolution** $w * f$.`,
    fields: [
      { key: 'corr', label: 'Correlación', answer: corr, tol: { abs: 0.01 } },
      { key: 'conv', label: 'Convolución', answer: conv, tol: { abs: 0.01 } }
    ],
    steps: `1. Ventana de la imagen: $${mat([0, 1, 2].map(i => I[r + i].slice(c, c + 3)))}$.\n2. Correlación: máscara tal cual, producto elemento a elemento y suma $= ${corr}$.\n3. Convolución: máscara girada 180°, $${mat(Kf)}$, y luego lo mismo $= ${conv}$.\n\nUna CNN hace correlación. Si la máscara es simétrica, los dos resultados coinciden.`
  };
}

function drillOutSize(rand) {
  const { pick, ri } = tools(rand);
  const variant = pick(['forward', 'inverse', 'params']);
  if (variant === 'forward') {
    const N = pick([5, 6, 7, 28, 32, 64, 224]), K = pick([3, 5, 7]), P = pick([0, 0, 1, 2]), S = pick([1, 2]);
    const out = Math.floor((N + 2 * P - K) / S) + 1;
    return {
      prompt: `A ${N}×${N} input goes through a convolution with a ${K}×${K} kernel, padding ${P} on each side and stride ${S}. What is the output height?`,
      fields: [{ key: 'o', label: 'Alto de salida', answer: out, tol: { abs: 0.01 } }],
      steps: `$\\lfloor (N + 2P - K)/S \\rfloor + 1 = \\lfloor (${N} + ${2 * P} - ${K})/${S} \\rfloor + 1 = \\lfloor ${r4((N + 2 * P - K) / S)} \\rfloor + 1 = ${out}$.\n\nTrampa: olvidar el $\\lfloor\\,\\rfloor$ o sumar el padding de un solo lado.`
    };
  }
  if (variant === 'inverse') {
    const K = pick([3, 5, 7]), P = (K - 1) / 2 + pick([0, -1, 1]) * (K > 3 ? 1 : 0), N = pick([28, 32, 64]);
    const out = N + 2 * P - K + 1;
    return {
      prompt: `A ${N}×${N} input and a ${K}×${K} kernel with stride 1 produce a ${out}×${out} output. How much zero padding was added on each side?`,
      fields: [{ key: 'p', label: 'Padding por lado', answer: P, tol: { abs: 0.01 } }],
      steps: `Con stride 1: $out = N + 2P - K + 1 \\Rightarrow P = (out - N + K - 1)/2 = (${out} - ${N} + ${K} - 1)/2 = ${P}$.${out === N ? ' Es padding "same".' : ''}`
    };
  }
  const K = pick([3, 5]), C = pick([1, 3, 16, 32]), F = pick([6, 8, 16, 64]);
  const params = (K * K * C + 1) * F;
  return {
    prompt: `A convolutional layer has ${F} filters of size ${K}×${K}, its input has ${C} channel${C > 1 ? 's' : ''}, and each filter has one bias. How many trainable parameters does the layer have?`,
    fields: [{ key: 'n', label: 'Parámetros', answer: params, tol: { abs: 0.01 } }],
    steps: `Cada filtro tiene $K\\cdot K\\cdot C_{in} = ${K * K * C}$ pesos + 1 sesgo; total $= (${K}\\cdot${K}\\cdot${C} + 1)\\cdot${F} = ${params}$.\n\nTrampas: olvidar los canales de entrada (${(K * K + 1) * F}) o el sesgo (${K * K * C * F}).`
  };
}

function drillMultichannel(rand) {
  const { ri } = tools(rand);
  const patches = [0, 1, 2].map(() => [0, 1, 2].map(() => [0, 1, 2].map(() => ri(0, 3))));
  const kernels = [0, 1, 2].map(() => [0, 1, 2].map(() => [0, 1, 2].map(() => ri(-1, 1))));
  const bias = ri(-2, 2);
  const sums = patches.map((p, c) => { let s = 0; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) s += p[i][j] * kernels[c][i][j]; return s; });
  const total = sums[0] + sums[1] + sums[2] + bias;
  const names = ['R', 'G', 'B'];
  return {
    prompt: `One filter of a conv layer with 3 input channels and 1 output channel. The 3×3 input windows and the kernels are:\n\n${names.map((n, c) => `${n}: window $${mat(patches[c])}$, kernel $${mat(kernels[c])}$`).join('\n\n')}\n\nThe bias is ${bias}. Compute the output value at this position.`,
    fields: [
      { key: 'r', label: 'Suma del canal R', answer: sums[0], tol: { abs: 0.01 } },
      { key: 'o', label: 'Salida', answer: total, tol: { abs: 0.01 } }
    ],
    steps: `1. Por canal (producto elemento a elemento y suma): R = ${sums[0]}, G = ${sums[1]}, B = ${sums[2]}.\n2. Se suman los tres canales y **un** sesgo: $${sums[0]} ${sgn(sums[1])} ${sgn(sums[2])} ${sgn(bias)} = ${total}$.\n\nTrampa: sumar un sesgo por canal (daría ${total + 2 * bias}).`
  };
}

function drillPooling(rand) {
  const { ri } = tools(rand);
  const A = [0, 1, 2, 3].map(() => [0, 1, 2, 3].map(() => ri(0, 9)));
  const block = (r, c) => [A[r][c], A[r][c + 1], A[r + 1][c], A[r + 1][c + 1]];
  const tr = block(0, 2), bl = block(2, 0);
  const mx = Math.max(...tr), av = bl.reduce((a, b) => a + b, 0) / 4;
  return {
    prompt: `Apply 2×2 pooling with stride 2 to\n$$${mat(A)}$$\nGive the **max-pooling** output in the top-right cell and the **average-pooling** output in the bottom-left cell.`,
    fields: [
      { key: 'mx', label: 'Max (arriba a la derecha)', answer: mx, tol: { abs: 0.01 } },
      { key: 'av', label: 'Promedio (abajo a la izquierda)', answer: av, tol: { abs: 0.01 } }
    ],
    steps: `1. Bloque de arriba a la derecha: ${tr.join(', ')} → max = ${mx}.\n2. Bloque de abajo a la izquierda: ${bl.join(', ')} → promedio = ${bl.reduce((a, b) => a + b, 0)}/4 = ${av}.\n\nEl pooling no tiene parámetros y actúa en cada canal por separado.`
  };
}

function drillKmeans(rand) {
  const { ri, shuffle } = tools(rand);
  let pts;
  do { pts = [0, 1, 2, 3, 4, 5].map(() => [ri(0, 8), ri(0, 8)]); } while (new Set(pts.map(p => p.join())).size < 6);
  const idx = shuffle([0, 1, 2, 3, 4, 5]).slice(0, 2);
  const mu = idx.map(i => pts[i].slice());
  const d2 = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2;
  const c = pts.map(p => (d2(p, mu[0]) <= d2(p, mu[1]) ? 0 : 1));
  const mean = (k) => { const g = pts.filter((_, i) => c[i] === k); return [g.reduce((a, p) => a + p[0], 0) / g.length, g.reduce((a, p) => a + p[1], 0) / g.length]; };
  const nm = [mean(0), mean(1)];
  const J = pts.reduce((a, p, i) => a + d2(p, nm[c[i]]), 0) / pts.length;
  const q = ri(0, 5);
  return {
    prompt: `k-means with K = 2 on the points ${pts.map((p, i) => `$x^{(${i + 1})} = (${p.join(', ')})$`).join(', ')}.\n\nInitial centroids: $\\mu_1 = (${mu[0].join(', ')})$, $\\mu_2 = (${mu[1].join(', ')})$ (ties go to cluster 1).\n\nDo one iteration (assign, then move). Give $c^{(${q + 1})}$, the new $\\mu_1$, and the distortion $J$ with the new centroids.`,
    fields: [
      { key: 'c', label: `$c^{(${q + 1})}$`, choices: ['1', '2'], answer: String(c[q] + 1) },
      { key: 'mx', label: '$\\mu_1$ nuevo (coordenada 1)', answer: nm[0][0], tol: { abs: 0.01 } },
      { key: 'my', label: '$\\mu_1$ nuevo (coordenada 2)', answer: nm[0][1], tol: { abs: 0.01 } },
      { key: 'J', label: '$J$', answer: J, tol: { abs: 0.01 } }
    ],
    steps: `1. Asignar cada punto al centroide más cercano (distancia al cuadrado): $c = (${c.map(v => v + 1).join(', ')})$.\n2. Mover: $\\mu_1$ = media del grupo 1 $= (${r4(nm[0][0])}, ${r4(nm[0][1])})$; $\\mu_2 = (${r4(nm[1][0])}, ${r4(nm[1][1])})$.\n3. $J = \\frac{1}{m}\\sum \\lVert x^{(i)} - \\mu_{c^{(i)}}\\rVert^2 = ${r4(J)}$.\n\nJ nunca sube entre iteraciones.`
  };
}

function drillPca(rand) {
  const { ri } = tools(rand);
  let p1, p2, C11, C12, C22;
  do {
    p1 = [ri(1, 4), ri(0, 3)]; p2 = [ri(-3, 3), ri(-3, 3)];
    const pts = [p1, p2, p1.map(v => -v), p2.map(v => -v)];
    C11 = pts.reduce((a, p) => a + p[0] * p[0], 0) / 3;
    C12 = pts.reduce((a, p) => a + p[0] * p[1], 0) / 3;
    C22 = pts.reduce((a, p) => a + p[1] * p[1], 0) / 3;
  } while (Math.abs(C12) < 0.3);
  const pts = [p1, p2, p1.map(v => -v), p2.map(v => -v)];
  const tr = C11 + C22, det = C11 * C22 - C12 * C12;
  const disc = Math.sqrt(tr * tr / 4 - det);
  const l1 = tr / 2 + disc, l2 = tr / 2 - disc;
  let u = [C12, l1 - C11];
  const nu = Math.hypot(u[0], u[1]);
  u = u.map(v => v / nu);
  if (u[0] < 0) u = u.map(v => -v);
  const z = dot(u, p1);
  return {
    prompt: `PCA on the four 2-D points ${pts.map(p => `$(${p.join(', ')})$`).join(', ')} (their mean is already zero), with $C = \\frac{1}{m-1}X^TX$.\n\nCompute $C_{12}$, the largest eigenvalue $\\lambda_1$, the fraction of variance retained with $k = 1$, and the projection $z$ of $(${p1.join(', ')})$ on the first principal direction (take $u_1$ with a positive first component).`,
    fields: [
      { key: 'c12', label: '$C_{12}$', answer: C12, tol: { abs: 0.005 } },
      { key: 'l1', label: '$\\lambda_1$', answer: l1, tol: { abs: 0.005 } },
      { key: 'vr', label: 'Varianza retenida (0 a 1)', answer: l1 / tr, tol: { abs: 0.003 } },
      { key: 'z', label: '$z$', answer: z, tol: { abs: 0.005 } }
    ],
    steps: `1. $C = \\frac{1}{3}X^TX = ${mat([[r4(C11), r4(C12)], [r4(C12), r4(C22)]])}$.\n2. $\\lambda = \\frac{tr \\pm \\sqrt{tr^2 - 4\\det}}{2}$ con $tr = ${r4(tr)}$, $\\det = ${r4(det)}$: $\\lambda_1 = ${r4(l1)}$, $\\lambda_2 = ${r4(l2)}$.\n3. Retenida $= \\lambda_1/(\\lambda_1 + \\lambda_2) = ${r4(l1 / tr)}$.\n4. $u_1 \\propto (C_{12}, \\lambda_1 - C_{11})$ → $u_1 = (${r4(u[0])}, ${r4(u[1])})$; $z = u_1^Tx = ${r4(z)}$.\n\nTrampa: usar el vector propio del λ más pequeño.`
  };
}

function drillQlearn(rand) {
  const { pick, ri } = tools(rand);
  const variant = pick(['update', 'return', 'inverse', 'egreedy']);
  if (variant === 'update') {
    const Q = pick([0, 10, 20, 40]), R = pick([0, 0, 100, -10]), mx = pick([0, 50, 80, 100]);
    const a = pick([1, 0.5, 0.1]), g = pick([0.8, 0.9, 0.5]);
    const nq = Q + a * (R + g * mx - Q);
    return {
      prompt: `Q-learning update with $\\alpha = ${a}$, $\\gamma = ${g}$. Currently $Q(s, a) = ${Q}$. Taking $a$ in $s$ gives reward $R = ${R}$ and leads to $s'$, where $\\max_{a'} Q(s', a') = ${mx}$. What is the new $Q(s, a)$?`,
      fields: [{ key: 'q', label: '$Q(s,a)$ nuevo', answer: nq, tol: { abs: 0.01 } }],
      steps: `$Q \\leftarrow Q + \\alpha\\,[R + \\gamma \\max Q(s',\\cdot) - Q] = ${Q} + ${a}\\,[${R} + ${g}\\cdot${mx} - ${Q}] = ${r4(nq)}$.${a === 1 ? ' Con α = 1 queda $R + \\gamma \\max Q$.' : ''}`
    };
  }
  if (variant === 'return') {
    const rs = [0, 1, 2, 3].map(() => pick([0, 0, 1, 2, 5, 10]));
    const g = pick([0.5, 0.8, 0.9]);
    const G = rs.reduce((a, r, k) => a + r * g ** k, 0);
    return {
      prompt: `An episode gives the rewards $R_t = ${rs[0]}$, $R_{t+1} = ${rs[1]}$, $R_{t+2} = ${rs[2]}$, $R_{t+3} = ${rs[3]}$ and then ends. With $\\gamma = ${g}$, what is the discounted return $G_t$?`,
      fields: [{ key: 'G', label: '$G_t$', answer: G, tol: { abs: 0.01 } }],
      steps: `$G_t = R_t + \\gamma R_{t+1} + \\gamma^2 R_{t+2} + \\gamma^3 R_{t+3} = ${rs.map((r, k) => `${r}\\cdot${g}^${k}`).join(' + ')} = ${r4(G)}$.`
    };
  }
  if (variant === 'inverse') {
    const g = pick([0.5, 0.6, 0.7, 0.8, 0.9]);
    const top = pick([100, 50, 200]);
    const val = g * top;
    return {
      prompt: `In the rooms example (α = 1, reward 0 for moving between ordinary rooms), after an update $Q(D, B) = ${val}$, and at that moment $\\max_{a} Q(B, a) = ${top}$. What discount factor $\\gamma$ was used?`,
      fields: [{ key: 'g', label: '$\\gamma$', answer: g, tol: { abs: 0.001 } }],
      steps: `Con α = 1: $Q(D,B) = R(D,B) + \\gamma \\max_a Q(B,a) = 0 + \\gamma\\cdot${top}$, así que $\\gamma = ${val}/${top} = ${g}$.`
    };
  }
  const eps = pick([0.1, 0.2, 0.3]), A = ri(3, 5);
  const pg = 1 - eps + eps / A, po = eps / A;
  return {
    prompt: `An agent uses ε-greedy with ε = ${eps} in a state with ${A} actions (the random choice is uniform over all actions). What is the probability of taking the greedy action, and of taking one particular non-greedy action?`,
    fields: [
      { key: 'pg', label: 'P(acción greedy)', answer: pg, tol: { abs: 0.001 } },
      { key: 'po', label: 'P(una acción no greedy concreta)', answer: po, tol: { abs: 0.001 } }
    ],
    steps: `1. Con prob. $1-\\varepsilon$ elige la greedy; con prob. $\\varepsilon$ elige al azar entre ${A} acciones (incluida la greedy).\n2. $P(\\text{greedy}) = 1 - ${eps} + ${eps}/${A} = ${r4(pg)}$.\n3. $P(\\text{otra concreta}) = ${eps}/${A} = ${r4(po)}$.`
  };
}

// ------------------------------------------------------------------ stats + sync
function stats() { return getLocal('gym-stats', {}); }

function record(drill, seed, results, timeSec) {
  const st = stats();
  const s = st[drill.id] || { n: 0, ok: 0, fields: 0, fieldsOk: 0, time: 0, streak: 0 };
  const allOk = results.every(r => r.ok);
  s.n += 1; s.ok += allOk ? 1 : 0;
  s.fields += results.length; s.fieldsOk += results.filter(r => r.ok).length;
  s.time += timeSec; s.streak = allOk ? s.streak + 1 : 0;
  s.last = new Date().toISOString();
  st[drill.id] = s;
  setLocal('gym-stats', st);
  const log = getLocal('gym-log', []);
  log.push({ drill: drill.id, module: drill.module, seed, at: s.last, timeSec, results });
  setLocal('gym-log', log.slice(-800));
  setLocal('gym-dirty', true);
}

export async function syncGym() {
  if (!getLocal('gym-dirty', false) || !gh.hasToken() || !navigator.onLine) return false;
  await gh.putJson('answers/gym-log.json', { updated: new Date().toISOString(), stats: stats(), log: getLocal('gym-log', []) }, 'Gym practice log');
  setLocal('gym-dirty', false);
  return true;
}

// ------------------------------------------------------------------ pages
export async function renderGym(view, drillId, { toast }) {
  if (!drillId) return renderGymIndex(view, toast);
  const drill = drillId === 'mix' ? null : DRILLS.find(d => d.id === drillId);
  if (drillId !== 'mix' && !drill) { view.innerHTML = '<div class="card">Ejercicio no encontrado. <a href="#/gimnasio">Volver</a></div>'; return; }
  renderDrill(view, drill, toast);
}

function pct(a, b) { return b ? Math.round(100 * a / b) + '%' : '—'; }

function renderGymIndex(view, toast) {
  const st = stats();
  view.innerHTML = `
    <div class="card"><h1>Gimnasio de cálculo</h1>
      <p>Cálculos a mano como los del examen de ejemplo, con números nuevos cada vez. Resuelve en papel con tu calculadora, escribe el resultado y compara con la solución paso a paso. Aquí se repite el procedimiento a propósito: es para ganar velocidad y precisión.</p>
      <div class="row-btns"><a class="btn btn-primary" href="#/gimnasio/mix">🎲 Mezcla (prioriza lo que más fallas)</a><button class="btn btn-ghost" id="gsync">☁️ Subir registro</button></div>
    </div>
    <div class="module-grid">${DRILLS.map(d => {
      const s = st[d.id];
      return `<a class="module-card" href="#/gimnasio/${d.id}"><span class="mc-id">${d.module}</span><b>${escapeHtml(d.title)}</b>
        <span class="mc-foot">${s ? `<span class="muted small">${s.n} intentos · ${pct(s.ok, s.n)} completos · ${Math.round(s.time / s.n)} s</span>` : '<span class="muted small">Sin intentos</span>'}</span></a>`;
    }).join('')}</div>`;
  view.querySelector('#gsync').addEventListener('click', async () => {
    if (!gh.hasToken()) { toast('Configura el token en Ajustes.'); return; }
    try { setLocal('gym-dirty', true); await syncGym(); toast('✅ Registro del gimnasio subido.'); }
    catch (e) { toast(navigator.onLine ? 'No se pudo subir: ' + e.message : 'Sin conexión: se sube solo al volver internet.'); }
  });
}

// Weighted pick for the mix: unseen drills and drills with low accuracy come up more often
function pickMix() {
  const st = stats();
  const w = DRILLS.map(d => {
    const s = st[d.id];
    if (!s) return 3;
    const acc = s.fields ? s.fieldsOk / s.fields : 0;
    return 0.5 + 3 * (1 - acc) + (s.streak >= 3 ? 0 : 0.5);
  });
  const tot = w.reduce((a, b) => a + b, 0);
  let r = Math.random() * tot;
  for (let i = 0; i < DRILLS.length; i++) { r -= w[i]; if (r <= 0) return DRILLS[i]; }
  return DRILLS[DRILLS.length - 1];
}

function renderDrill(view, fixedDrill, toast) {
  const drill = fixedDrill || pickMix();
  const seed = Math.floor(Math.random() * 1e9);
  const q = drill.gen(rng(seed));
  const state = {};
  const t0 = Date.now();
  view.innerHTML = `
    <div class="card item-card">
      <div class="item-head"><span class="tag">${drill.module}</span><b>${escapeHtml(drill.title)}</b>${fixedDrill ? '' : '<span class="tag tag-soft">mezcla</span>'}<span class="muted small" id="gt"></span></div>
      <div class="item-prompt">${mdToHtml(q.prompt)}</div>
      <div class="gym-fields">${q.fields.map(f => `
        <div class="gym-field" data-k="${f.key}"><label class="lbl-small">${mdInline(f.label)}</label>
          ${f.choices ? `<div class="ans">${f.choices.map(c => `<button class="choice" data-v="${escapeHtml(c)}"><span class="choice-text">${mdInline(c)}</span></button>`).join('')}</div>`
            : `<div class="num-wrap"><input type="text" class="num-input" autocomplete="off" spellcheck="false" placeholder="número o expresión"><span class="num-preview"></span></div>`}
          <div class="gym-res"></div>
        </div>`).join('')}</div>
      <div class="row-btns"><button class="btn btn-primary" id="gchk">Comprobar</button><button class="btn btn-ghost" id="gnext">Otro →</button><a class="btn btn-ghost" href="#/gimnasio">Volver</a></div>
      <div id="gfb"></div>
    </div>`;
  enhance(view);
  view.querySelectorAll('.gym-field').forEach(fe => {
    const key = fe.dataset.k;
    const input = fe.querySelector('input');
    if (input) {
      const prev = fe.querySelector('.num-preview');
      input.addEventListener('input', () => {
        state[key] = input.value;
        const v = parseNumber(input.value);
        prev.textContent = input.value && isFinite(v) && String(v) !== input.value.trim() ? `= ${+v.toPrecision(6)}` : '';
      });
    }
    fe.querySelectorAll('.choice').forEach(b => b.addEventListener('click', () => {
      fe.querySelectorAll('.choice').forEach(x => x.classList.remove('on'));
      b.classList.add('on');
      state[key] = b.dataset.v;
    }));
  });
  const timer = setInterval(() => {
    const el = view.querySelector('#gt');
    if (!el) { clearInterval(timer); return; }
    const s = Math.round((Date.now() - t0) / 1000);
    el.textContent = `⏱ ${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
  }, 1000);
  view.querySelector('#gnext').addEventListener('click', () => { clearInterval(timer); renderDrill(view, fixedDrill, toast); window.scrollTo(0, 0); });
  view.querySelector('#gchk').addEventListener('click', () => {
    clearInterval(timer);
    const timeSec = Math.round((Date.now() - t0) / 1000);
    const results = q.fields.map(f => {
      const resp = state[f.key];
      let ok;
      if (f.choices) ok = resp === f.answer;
      else {
        const v = parseNumber(resp);
        const tol = f.tol || { rel: 0.01 };
        ok = numericMatch(v, f.answer, tol.abs !== undefined ? { abs: tol.abs } : tol) || (tol.rel !== undefined && numericMatch(v, f.answer, { rel: tol.rel }));
      }
      return { key: f.key, ok, resp: resp ?? null, answer: f.answer };
    });
    results.forEach((r, i) => {
      const f = q.fields[i];
      const fe = view.querySelector(`.gym-field[data-k="${f.key}"]`);
      fe.querySelector('.gym-res').innerHTML = r.ok ? '<span class="ok-text">✅ Correcto</span>'
        : `<span class="bad-text">❌ Respuesta: <b>${f.choices ? escapeHtml(f.answer) : r3(f.answer)}</b></span>`;
      fe.querySelectorAll('input, button').forEach(x => { x.disabled = true; });
    });
    record(drill, seed, results, timeSec);
    const all = results.every(r => r.ok);
    const fb = view.querySelector('#gfb');
    fb.innerHTML = `<div class="fb ${all ? 'fb-ok' : 'fb-bad'}"><div class="fb-verdict">${all ? '✅ Todo correcto' : `${results.filter(r => r.ok).length} de ${results.length} correctos`} · ${timeSec} s</div>
      <div class="fb-expl"><b>Solución paso a paso</b>${mdToHtml(q.steps)}</div></div>`;
    enhance(fb);
    view.querySelector('#gchk').disabled = true;
    syncGym().catch(() => {});
  });
}
