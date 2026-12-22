"""Build the printable slide packs for the open-notes final exam.

Exam rules (instructors' emails): only printed notes from this course and your own
annotations on them; on Ed they said the sample-question slides with your written
solutions are also allowed.

Reads the lecture decks straight from files/sessions.zip and the sample-questions
deck from files/final-exam-sample-questions/, and places slides four per landscape
Letter page, grouped by topic (each topic on a new page).

Packs (pass their names as arguments; with no arguments the default ones are built):
    lectures        ML-lecture-slides-4-per-page.pdf       lecture slides only   (default)
    sample          ML-sample-questions-4-per-page.pdf     the sample deck alone (default)
    guide-lectures  ML-notes-to-copy-by-hand-lectures.pdf  hand-copy guide for "lectures" (default)
    mixed           ML-final-exam-slides-4-per-page.pdf    lectures, with the sample version
                                                           where a slide repeats
    guide-mixed     ML-notes-to-copy-by-hand.pdf           hand-copy guide for "mixed"
    raw             ML-lecture-slides-raw.pdf              "lectures", one slide per page as in class
    raw-sections    ML-lecture-slides-raw-by-topic.pdf     "raw" with a divider page before each topic
    annotated       ML-lecture-slides-annotated.pdf        "lectures" with a study note beside
                                                           each slide (notes in slide_notes.py)
    mine-4          ML-annotated-slides-4-per-page.pdf     my iPad-annotated copy of raw-sections
    mine-3          ML-annotated-slides-3-per-page.pdf     (ML-lecture-slides-raw-by-topic-annotated.pdf),
                                                           dividers removed, 4 or 3 slides per page

The guides hold pages of my own (index, calculation aids, what to correct on each
slide plus quiz answers, and the curves the slides leave blank). They are meant to
be copied by hand onto the slides, not taken printed to the exam.

Usage (from this folder):
    python build_print_pack.py [pack ...]
All outputs are gitignored (course material).
"""

import io
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import pymupdf

from slide_notes import NOTES, PLOTS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SESSIONS_ZIP = ROOT / "files" / "sessions.zip"
SAMPLE_PDF = ROOT / "files" / "final-exam-sample-questions" / "CIV E 779 - Final Exam - Sample Questions.pdf"

FONT = "C:/Windows/Fonts/arial.ttf"
FONT_BOLD = "C:/Windows/Fonts/arialbd.ttf"

# ---------------------------------------------------------------------------
# Selection: (section title, [(deck, slide number), ...])
# Deck "L<n>" is Lecture n; "SQ" is the Final Exam Sample Questions deck.
# ---------------------------------------------------------------------------
def lec(deck, pages):
    return [(deck, p) for p in pages]


def sq(*pages):
    return [("SQ", p) for p in pages]


# Sample-questions slides replace the identical lecture slides. Exception: the
# sample versions of AND/OR/NOT (SQ 17-19) carry typos, so L7 20-22 are kept.
# SQ 1 (title), SQ 40 (repeats SQ 38) and SQ 42-46 (repeat SQ 37-41) are left out.
SECTIONS_MIXED = [
    ("1. Linear algebra (for PCA and the normal equation)",
     lec("L2", [10, 22, 23, 36])),
    ("2. Linear regression and gradient descent",
     lec("L3", [11, 14, 16, 23, 27, 33, 44, 46, 49, 52, 53, 66, 67, 69, 70]) + sq(2, 3)),
    ("3. Logistic regression, one-vs-all and softmax",
     lec("L4", [5, 6, 7, 8, 9]) + sq(4) + lec("L4", [12, 17]) + sq(5) + lec("L4", [19, 23, 28])
     + sq(7) + lec("L4", [31])),
    ("4. Regularization",
     lec("L4", [35, 36, 38]) + sq(6) + lec("L4", [40, 42, 43, 44, 45])),
    ("5. Model evaluation, metrics and bias/variance",
     lec("L5", [12, 16, 17, 19, 21, 25, 26, 27, 32]) + sq(8, 9, 10)
     + lec("L5", [36, 38, 41, 42, 43, 44])),
    ("6. Support vector machines and kernels",
     lec("L6", [5, 6, 8, 10, 12, 15]) + sq(11) + lec("L6", [18, 20, 22, 24]) + sq(12, 13)
     + lec("L6", [34, 36, 37]) + sq(14) + lec("L6", [39, 41, 42]) + sq(15) + lec("L6", [47])),
    ("7. Neural networks: forward pass and backpropagation",
     lec("L7", [13, 15]) + sq(16) + lec("L7", [20, 21, 22, 25, 26, 31, 41, 42, 45, 49, 51])
     + sq(20, 21, 22, 23) + lec("L7", [62, 65, 66, 69])),
    ("8. Deep learning and CNNs",
     lec("L8", [8]) + sq(24, 25) + lec("L8", [16, 17, 23, 25, 30, 31, 34]) + sq(26)
     + lec("L8", [36]) + sq(27, 28) + lec("L8", [40, 41, 43, 44])),
    ("9. Clustering: k-means",
     sq(29, 30) + lec("L9", [23, 24]) + sq(31) + lec("L9", [28, 30, 31, 34]) + sq(32)
     + lec("L9", [36, 37, 44])),
    ("10. Principal component analysis",
     sq(33, 34) + lec("L10", [14, 16, 17, 18, 23, 24]) + sq(35) + lec("L10", [28, 29, 30])
     + sq(36) + lec("L10", [35, 36])),
    ("11. Reinforcement learning and Q-learning",
     lec("L11", [9, 14, 15, 17, 21, 22, 23, 24]) + sq(37, 38, 39, 41) + lec("L11", [32, 33])),
    ("12. LLMs and agentic AI",
     lec("L12", [10, 13, 71])),
]


# Lecture slide that each sample-question slide repeats (SQ 2 and 3 have none).
SQ_TO_LECTURE = {
    4: ("L4", 10), 5: ("L4", 18), 6: ("L4", 39), 7: ("L4", 30),
    8: ("L5", 33), 9: ("L5", 34), 10: ("L5", 35),
    11: ("L6", 16), 12: ("L6", 25), 13: ("L6", 30), 14: ("L6", 38), 15: ("L6", 46),
    16: ("L7", 17), 20: ("L7", 54), 21: ("L7", 56), 22: ("L7", 58), 23: ("L7", 59),
    24: ("L8", 9), 25: ("L8", 10), 26: ("L8", 35), 27: ("L8", 37), 28: ("L8", 38),
    29: ("L9", 5), 30: ("L9", 20), 31: ("L9", 25), 32: ("L9", 35),
    33: ("L10", 6), 34: ("L10", 10), 35: ("L10", 26), 36: ("L10", 31),
    37: ("L11", 25), 38: ("L11", 26), 39: ("L11", 27), 41: ("L11", 29),
}


def lecture_only(sections):
    """Same selection and order, with each sample slide swapped for its lecture original."""
    result = []
    for title, items in sections:
        new_items = []
        for deck, slide in items:
            if deck != "SQ":
                new_items.append((deck, slide))
            elif slide in SQ_TO_LECTURE:
                new_items.append(SQ_TO_LECTURE[slide])
        result.append((title, new_items))
    return result


SECTIONS_LECTURES = lecture_only(SECTIONS_MIXED)
SECTIONS_SAMPLE = [("CIV E 779 Final Exam - Sample Questions", sq(*range(1, 47)))]

def load_decks():
    """Return {"L<n>": pymupdf.Document, "SQ": pymupdf.Document}."""
    decks = {}
    with zipfile.ZipFile(SESSIONS_ZIP) as z:
        for info in z.infolist():
            name = info.filename
            if "diapositivas" not in name or not name.lower().endswith(".pdf"):
                continue
            match = re.search(r"Lecture (\d+)", name)
            key = "L" + match.group(1)
            if key in decks:
                continue  # the same deck appears in two session folders
            decks[key] = pymupdf.open(stream=z.read(info), filetype="pdf")
    decks["SQ"] = pymupdf.open(SAMPLE_PDF)
    return decks


def deck_label(deck, slide):
    if deck == "SQ":
        return f"Sample Questions · slide {slide}"
    return f"Lecture {deck[1:]} · slide {slide}"


# ---------------------------------------------------------------------------
# Supplement pages (matplotlib, Letter size)
# ---------------------------------------------------------------------------
BLUE = "#1f4e9c"
RED = "#b3261e"
GREY = "#555555"


def write_lines(fig, lines, x, y_top, size=8.6, gap=1.55):
    """Write lines top-down. A line starting with '#' is a bold blue heading."""
    y = y_top
    step = size * gap / (11 * 72)  # figure fraction per line
    tall_marks = (r"\frac", r"\sum", r"\max", r"\min", r"\exp")
    for line in lines:
        if line == "":
            y -= step * 0.5
            continue
        if line.startswith("#"):
            y -= step * 0.35
            fig.text(x, y, line[1:].strip(), fontsize=size + 1.6, fontweight="bold", color=BLUE,
                     va="top")
            y -= step
        elif any(mark in line for mark in tall_marks):
            # lines with fractions or big operators need about twice the height
            y -= step * 0.45
            fig.text(x, y, line, fontsize=size, va="top", color="black")
            y -= step * 1.85
        else:
            fig.text(x, y, line, fontsize=size, va="top", color="black")
            y -= step
    return y


def page_title(fig, title, subtitle=None):
    fig.text(0.06, 0.965, title, fontsize=14, fontweight="bold", va="top")
    if subtitle:
        fig.text(0.06, 0.94, subtitle, fontsize=8.5, color=GREY, va="top", linespacing=1.4)


def aids_page(pdf):
    fig = plt.figure(figsize=(8.5, 11))
    page_title(fig, "Ayudas de cálculo",
               "Para copiar a mano. Fórmulas que el examen usa y que en las diapositivas están dispersas o solo\n"
               "se dijeron en clase. Notación de los profesores (Andrew Ng).")
    left = [
        "#Regresión lineal",
        r"$h_\theta(x)=\theta^Tx$,  con $x_0=1$;   $J=\frac{1}{2m}\sum_i(h_\theta(x^{(i)})-y^{(i)})^2$",
        r"Ecuación normal: $\theta=(X^TX)^{-1}X^Ty$  (X con columna de unos)",
        r"Un solo rasgo: $\theta_1=\frac{\sum(x-\bar{x})(y-\bar{y})}{\sum(x-\bar{x})^2}$,  $\theta_0=\bar{y}-\theta_1\bar{x}$",
        "Inversa 2×2: [[a, b], [c, d]]⁻¹ = 1/(ad − bc) · [[d, −b], [−c, a]]",
        r"GD: $\theta_j:=\theta_j-\alpha\frac{1}{m}\sum_i(h_\theta(x^{(i)})-y^{(i)})x_j^{(i)}$  (todos a la vez)",
        r"Regularizado: $\theta_j:=\theta_j(1-\alpha\frac{\lambda}{m})-\alpha\frac{1}{m}\sum_i(h_\theta(x^{(i)})-y^{(i)})x_j^{(i)}$",
        r"     ($\theta_0$ no se regulariza)",
        "J de la regresión lineal es convexa: un solo mínimo (sin óptimos locales).",
        "",
        "#Logística y softmax",
        r"$g(z)=\frac{1}{1+e^{-z}}$;  $g(0)=0.5$,  $g(\pm4.6)\approx0.99/0.01$,  $g(\pm10)\approx1/0$",
        r"Frontera: $\theta^Tx=0$;  predice $y=1$ si $\theta^Tx\geq0$",
        r"Costo: $-\ln h$ si $y=1$;  $-\ln(1-h)$ si $y=0$   (log natural)",
        r"$J=-\frac{1}{m}\sum_i[y\ln h+(1-y)\ln(1-h)]$",
        r"Softmax: $P(y=j\,|\,x)=\frac{e^{\theta_j^Tx}}{\sum_{k=1}^{K}e^{\theta_k^Tx}}$   (suman 1)",
        "",
        "One-vs-all: K clasificadores independientes; elegir el de mayor h.",
        "",
        "#Evaluación, sesgo y varianza",
        "Precision = TP/(TP+FP)   Recall = TP/(TP+FN)",
        "Accuracy = (TP+TN)/total   F1 = 2·P·R/(P+R)",
        "Sesgo ≈ error de train − error objetivo",
        "Varianza ≈ error de dev − error de train",
        "Alto sesgo: más datos NO ayuda",
        "     → modelo más complejo, más rasgos, λ↓",
        "Alta varianza: más datos SÍ ayuda",
        "     → λ↑, menos rasgos, modelo más simple",
        "Elegir d, λ, C, σ² con el error de validación (dev), nunca con el de test.",
        "",
        "#SVM",
        r"$C=1/\lambda$;  margen $=2/\Vert\theta\Vert$",
        r"Restricción: $p^{(i)}\Vert\theta\Vert\geq1$ ($y=1$),  $\leq-1$ ($y=-1$)  →  $\Vert\theta\Vert=1/p$",
        r"Margen duro con 2 vectores de soporte: $\theta\parallel(x_+-x_-)$,",
        r"     $\theta^Tx_++\theta_0=1$,   $\theta^Tx_-+\theta_0=-1$",
        r"Gaussiano: $f=\exp\left(-\frac{\Vert x-l\Vert^2}{2\sigma^2}\right)$;  $f\approx1$ cerca de $l$, $\approx0$ lejos",
        "C grande o σ² pequeño → bajo sesgo, alta varianza (y al revés)",
        "Distancia punto–recta: |a·x₀ + b·y₀ + c| / √(a² + b²)",
        "n grande frente a m → logística o SVM lineal;",
        "     n pequeño y m intermedio → SVM con kernel gaussiano",
    ]
    right = [
        "#Redes neuronales",
        r"$a^{(1)}=x$,  $z^{(l+1)}=\Theta^{(l)}a^{(l)}$,  $a^{(l+1)}=g(z^{(l+1)})$;  agregar $a_0=1$",
        r"$\Theta^{(l)}$ es $s_{l+1}\times(s_l+1)$;  parámetros $=\sum_l s_{l+1}(s_l+1)$",
        r"$g'(z)=a(1-a)$",
        r"Ejemplo de clase, $J=\frac{1}{2}\sum_k(a_k-y_k)^2$:",
        r"     $\delta^{out}=(a-y)\,a(1-a)$;   $\partial J/\partial w=\delta\cdot a_{prev}$",
        r"     $\delta^{hid}_j=(\sum_k\delta_k w_{kj})\,a_j(1-a_j)$;   $w:=w-\alpha\,\partial J/\partial w$",
        "Compuertas (sesgo, x₁, x₂): AND (−30, 20, 20); OR (−10, 20, 20);",
        "     NOT (10, −20); NAND y NOR: los mismos pesos con el signo cambiado",
        "Inicializar en cero → unidades ocultas idénticas (simetría): usar aleatorio.",
        "Gradient checking: [J(θ+ε) − J(θ−ε)] / 2ε; apagarlo antes de entrenar.",
        "",
        "#CNN",
        "Salida = ⌊(N + P_inicio + P_fin − K) / S⌋ + 1",
        "     'valid': P = 0;   'same' con S = 1: P = (K − 1)/2",
        "Parámetros de una capa = (K·K·C_in + 1)·C_out",
        "Correlación: el kernel tal cual.  Convolución: kernel girado 180°.",
        "La CNN hace correlación (para la red da igual).",
        "Multicanal: sumar los C_in productos + sesgo → 1 número por filtro",
        "Pooling: sin parámetros, por canal; 2×2, S = 2 → alto y ancho a la mitad",
        "Gradiente que desaparece/explota: ReLU, batch norm, ResNet",
        "",
        "#k-means",
        r"$c^{(i)}=\arg\min_k\Vert x^{(i)}-\mu_k\Vert^2$;   $\mu_k$ = media de los puntos del cluster k",
        r"$J=\frac{1}{m}\sum_i\Vert x^{(i)}-\mu_{c^{(i)}}\Vert^2$:  nunca sube entre iteraciones",
        "Iniciar con K ejemplos distintos al azar (K < m);",
        "     repetir muchas veces y quedarse con el menor J",
        "J óptimo baja al aumentar K; si J(K grande) > J(K chico): óptimo local",
        "",
        "#PCA (2×2 a mano)",
        r"1) centrar (restar la media);  2) $C=\frac{1}{m-1}X^TX$",
        r"3) $\lambda=\frac{tr\pm\sqrt{tr^2-4\,det}}{2}$",
        "     vector propio de [[a, b], [b, d]]: (b, λ − a), normalizado",
        r"4) $U_{reduce}$ = vectores de los k mayores λ;  5) $Z=XU_{reduce}$",
        r"6) $X_{approx}=ZU_{reduce}^T$",
        r"Varianza retenida $=\sum_{i=1}^{k}S_{ii}\,/\sum_{i=1}^{n}S_{ii}$",
        "",
        "     (k = n → 100 % y reconstrucción exacta)",
        "PCA minimiza el error de proyección (ortogonal), no el MSE vertical.",
        "",
        "#RL y Q-learning",
        r"Retorno: $G_t=R_t+\gamma R_{t+1}+\gamma^2R_{t+2}+\ldots$,  $0\leq\gamma\leq1$",
        r"$Q(s,a)\leftarrow Q(s,a)+\alpha\,[R+\gamma\max_{a'}Q(s',a')-Q(s,a)]$",
        r"Con $\alpha=1$:  $Q(s,a)=R+\gamma\max_{a'}Q(s',a')$",
        "ε-greedy: P(acción greedy) = 1 − ε + ε/|A|;  ε alto = explorar",
        "Off-policy: actúa con ε-greedy y actualiza con el máximo.",
        "α: cuánto pesa lo nuevo frente a lo viejo; γ: cuánto vale el futuro.",
    ]
    write_lines(fig, left, 0.05, 0.895, size=7.4, gap=1.5)
    write_lines(fig, right, 0.525, 0.895, size=7.4, gap=1.5)
    pdf.savefig(fig)
    plt.close(fig)


def format_refs(lines, mode):
    """Turn {L7 56|21} into 'L7 diap. 56 (Sample 21)' (lectures) or 'Sample diap. 21' (mixed)."""
    def one(match):
        deck, lec_slide, sq_slide = match.group(1), match.group(2), match.group(3)
        if mode == "mixed":
            return f"Sample diap. {sq_slide}"
        return f"{deck} diap. {lec_slide} (Sample {sq_slide})"
    return [re.sub(r"\{(L\d+) ([\d–]+)\|([\d–]+)\}", one, line) for line in lines]


def corrections_page(pdf, mode):
    fig = plt.figure(figsize=(8.5, 11))
    page_title(fig, "Qué corregir en cada diapositiva y respuestas de los quizzes",
               "Verificado en Python. Para escribir a mano sobre la diapositiva indicada. "
               "Sample = Sample Questions.")
    corrections = [
        "#Correcciones",
        "L3 diap. 70: el segundo coeficiente es θ₂:  y = θ₀ + θ₁x + θ₂x²  y  y = θ₀ + θ₁x + θ₂√x",
        "L4 diap. 38: λΣθ_j² va FUERA de la suma sobre i; en la logística, Σ va de j = 1 a n",
        "L5 diap. 12: el segundo término del error de test es (1 − y)·log(1 − h)",
        "L5 diap. 25: relative squared error = Σ(y − ŷ)² / Σ(y − ȳ)²",
        "L5 diap. 36 y 38, L7 diap. 42: Σθ_j² va de j = 1 a n (θ₀ no se regulariza)",
        "L6 diap. 5: distancia = |a·x₀ + b·y₀ + c| / √(a² + b²)   (sin c² en la raíz)",
        "L6 diap. 36: f = exp(−‖x − l‖² / (2σ²))   (falta el 2 en las líneas de abajo)",
        "L6 diap. 41: con landmarks = ejemplos, Σθ_j² va de j = 1 a m",
        "Sample diap. 13: lo escrito a mano θ₀ = −11/3 es −11/5, y 'θ₃' es θ₂",
        "{L7 56|21}: z_h1 = 0.15·0.05 + 0.20·0.10 + 0.35 = 0.3775 (no 0.3375); a_h1 = 0.5933 está bien",
        "{L8 9|24}, correlación:  [122 137 152; 148 133 118; 122 137 152]",
        "     (en Sample 24, el 138 escrito a mano es 137)",
        "{L8 10|25}, convolución:  [118 133 148; 152 137 122; 118 133 148]",
        "Sample diap. 26: 'Output width' en la segunda fórmula debe ser 'Input width'",
        "Sample diap. 33, opción C: 'of k examples' debe decir 'of m examples'",
        "L10 diap. 17: el orden es [U, S] = eig(C), y eig da los λ de menor a mayor (svd, de mayor a menor)",
        "{L10 26|35}: S₂₂ = 0.0605 (no 0.0604)",
        "L10 diap. 30: el denominador es Σ de i = 1 a n de S_ii",
        "L11 diap. 21: con ε-greedy, P(acción greedy) = 1 − ε + ε/|A|",
        "L11 diap. 22: Q-learning usa max_a Q(S', a) (diap. 23), no la acción que se tomará después",
        "{L11 26–29|38–41}: 500/400/320/256 suponen que F NO es terminal (lazo F→F, recompensa 100).",
        "     Si F es terminal: 100/80/64/51.2.  Desde C empatan C→D→B→F y C→D→E→F.",
        "",
        "#Respuestas de los quizzes",
        "Sample diap. 2 (óptimos locales en regresión lineal): False. J es convexa: un solo mínimo.",
        "Sample diap. 3: m = −467.2 + 0.740·v   (v̄ = 2423.75, m̄ = 1326.25, Sxx = 42587.5, Sxy = 31512.5)",
        "{L4 10|4}: A  (θᵀx = 6 − x₁ ≥ 0 → y = 1 si x₁ ≤ 6)",
        "{L4 18|5}: ∞;  0;  −ln 0.8 = 0.223",
        "{L4 30|7}: P = 0.346, 0.023, 0.631 → clase 3",
        "{L4 39|6}: c  (λ enorme → θ₁…θₙ ≈ 0, h ≈ θ₀: no ajusta ni el training set)",
        "{L5 33|8}: alto sesgo (train 15 % vs objetivo 5 %; dev − train = 1 %). Más datos no ayuda.",
        "{L5 34|9}: alta varianza (dev − train = 10 %). Más datos sí ayuda.",
        "{L5 35|10}: alto sesgo y alta varianza.",
        "{L6 16|11}: c (C = 1/λ)      {L6 25|12}: B (p = 2 → ‖θ‖ = 1/2)",
        "{L6 46|15}: B (validación cruzada)",
        "{L6 30|13}: θ₀ = −11/5, θ₁ = 2/5, θ₂ = 4/5  →  frontera x₁ + 2x₂ = 5.5",
        "{L6 38|14}: P y Q → y = 1 (0.4 > 0);  R → y = 0 (−0.5 < 0)",
        "{L7 17|16}: 0.426, 0.599, 0.525 → h = g(0.9274) = 0.717",
        "L8 diap. 36: 2×2  (⌊(5 − 3)/2⌋ + 1 = 2;  ⌊(6 − 3)/2⌋ + 1 = 2)",
        "{L8 37–38|27–28}: 308 − 498 + 164 + 1 = −25",
        "L8 diap. 40: max [3 9; 10 5];  promedio [1.75 6; 5.25 2.75]",
        "{L9 5|29}: A, B, C      {L9 20|30}: A, B, D",
        "{L9 25|31}: D      L9 diap. 31: C      {L9 35|32}: C",
        "{L10 6|33}: C      {L10 10|34}: B, D      {L10 31|36}: A, B, C",
        "{L10 26|35}: λ = (8 ± √(64 − 1.92))/2 = 7.9395 y 0.0605;  u₁ = (0.838, 0.545);  99.2 % retenido",
        "{L11 26–27|38–39} (α = 1, γ = 0.8): Q(B,F) = 100 + 0.8·0 = 100;  Q(D,B) = 0 + 0.8·100 = 80",
    ]
    corrections = format_refs(corrections, mode)
    write_lines(fig, corrections, 0.05, 0.915, size=7.7, gap=1.58)
    pdf.savefig(fig)
    plt.close(fig)


def curves_page(pdf):
    fig, axes = plt.subplots(3, 3, figsize=(8.5, 11))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.88, bottom=0.08, hspace=0.55, wspace=0.35)
    page_title(fig, "Curvas que las diapositivas dejan en blanco",
               "Dibujos propios e ilustrativos (las formas, no los números).\n"
               "En L3 diap. 27, L5 diap. 39–42, L6 diap. 9–10 y L9 diap. 34 los ejes vienen vacíos.")
    m = np.linspace(1, 50, 200)

    ax = axes[0, 0]
    ax.plot(m, 0.30 - 0.12 * np.exp(-m / 8), color=BLUE, label=r"$J_{train}$")
    ax.plot(m, 0.32 + 0.6 * np.exp(-m / 6), color=RED, label=r"$J_{cv}$")
    ax.axhline(0.10, ls="--", color=GREY, lw=0.8)
    ax.text(30, 0.12, "objetivo", fontsize=7, color=GREY)
    ax.set_title("Curva de aprendizaje: alto sesgo", fontsize=8.5)
    ax.set_xlabel("m (tamaño del training set)", fontsize=7.5)
    ax.set_ylabel("error", fontsize=7.5)
    ax.text(18, 0.55, "se juntan arriba:\nmás datos no ayuda", fontsize=6.8)

    ax = axes[0, 1]
    ax.plot(m, 0.02 + 0.10 * (1 - np.exp(-m / 15)), color=BLUE, label=r"$J_{train}$")
    ax.plot(m, 0.25 + 0.6 * np.exp(-m / 12), color=RED, label=r"$J_{cv}$")
    ax.axhline(0.10, ls="--", color=GREY, lw=0.8)
    ax.set_title("Curva de aprendizaje: alta varianza", fontsize=8.5)
    ax.set_xlabel("m (tamaño del training set)", fontsize=7.5)
    ax.text(18, 0.55, "brecha grande que se\ncierra: más datos ayuda", fontsize=6.8)

    d = np.linspace(1, 10, 200)
    ax = axes[0, 2]
    ax.plot(d, 0.9 * np.exp(-d / 2.2) + 0.03, color=BLUE)
    ax.plot(d, 0.9 * np.exp(-d / 2.2) + 0.03 + 0.012 * (d - 1) ** 2, color=RED)
    ax.set_title("Error vs grado del polinomio d", fontsize=8.5)
    ax.set_xlabel("d", fontsize=7.5)
    ax.text(1.2, 0.05, "alto sesgo", fontsize=6.8)
    ax.text(6.3, 0.85, "alta varianza", fontsize=6.8)

    lam = np.linspace(0, 10, 200)
    ax = axes[1, 0]
    ax.plot(lam, 0.03 + 0.07 * lam, color=BLUE)
    ax.plot(lam, 0.35 - 0.10 * lam + 0.012 * lam ** 2 + 0.07 * lam * 0.6, color=RED)
    ax.set_title(r"Error vs $\lambda$", fontsize=8.5)
    ax.set_xlabel(r"$\lambda$", fontsize=7.5)
    ax.set_ylabel("error", fontsize=7.5)
    ax.text(0.2, 0.62, "alta\nvarianza", fontsize=6.8)
    ax.text(7.5, 0.20, "alto\nsesgo", fontsize=6.8)

    it = np.arange(0, 40)
    ax = axes[1, 1]
    ax.plot(it, 10 * np.exp(-it / 5) + 1, color=BLUE, label=r"$\alpha$ adecuado")
    ax.plot(it, 10 * np.exp(-it / 40) + 1, color=GREY, label=r"$\alpha$ muy pequeño")
    ax.plot(it, 4 + 0.25 * it + 1.5 * np.sin(it), color=RED, label=r"$\alpha$ muy grande")
    ax.set_title(r"$J(\theta)$ vs iteraciones de GD", fontsize=8.5)
    ax.set_xlabel("iteraciones", fontsize=7.5)
    ax.legend(fontsize=6.3, loc="upper right")

    k = np.arange(1, 9)
    ax = axes[1, 2]
    ax.plot(k, [10, 5.5, 2.2, 1.9, 1.7, 1.55, 1.45, 1.4], "o-", color=BLUE, ms=3)
    ax.annotate("codo", xy=(3, 2.2), xytext=(4.5, 5), fontsize=7, arrowprops=dict(arrowstyle="->"))
    ax.set_title("Método del codo (k-means)", fontsize=8.5)
    ax.set_xlabel("K (número de clusters)", fontsize=7.5)
    ax.set_ylabel("J", fontsize=7.5)

    h = np.linspace(0.005, 0.995, 200)
    ax = axes[2, 0]
    ax.plot(h, -np.log(h), color=BLUE, label=r"$y=1$: $-\ln h$")
    ax.plot(h, -np.log(1 - h), color=RED, label=r"$y=0$: $-\ln(1-h)$")
    ax.set_ylim(0, 5)
    ax.set_title("Costo logístico", fontsize=8.5)
    ax.set_xlabel(r"$h_\theta(x)$", fontsize=7.5)
    ax.legend(fontsize=6.3)

    z = np.linspace(-3, 3, 200)
    ax = axes[2, 1]
    ax.plot(z, np.maximum(0, 1 - z), color=BLUE, label=r"$y=1$: cost$_1$, 0 si $z\geq1$")
    ax.plot(z, np.maximum(0, 1 + z), color=RED, label=r"$y=-1$: cost$_0$, 0 si $z\leq-1$")
    ax.set_title(r"Hinge loss del SVM ($z=\theta^Tx$)", fontsize=8.5)
    ax.set_xlabel("z", fontsize=7.5)
    ax.legend(fontsize=6.0, loc="upper center")

    r = np.linspace(0, 4, 200)
    ax = axes[2, 2]
    for s2, c in [(0.5, RED), (1, BLUE), (3, GREY)]:
        ax.plot(r, np.exp(-r ** 2 / (2 * s2)), color=c, label=rf"$\sigma^2={s2}$")
    ax.set_title("Kernel gaussiano vs distancia", fontsize=8.5)
    ax.set_xlabel(r"$\Vert x-l\Vert$", fontsize=7.5)
    ax.set_ylabel("f", fontsize=7.5)
    ax.legend(fontsize=6.3)
    ax.text(1.7, 0.75, "σ² chico: cae rápido\n(menos sesgo, más varianza)", fontsize=6.0)

    for ax in axes.flat:
        ax.tick_params(labelsize=6.5)
        ax.set_yticks([]) if ax not in (axes[1, 1],) else None
    for ax in (axes[0, 0],):
        ax.legend(fontsize=6.3, loc="upper right")
    pdf.savefig(fig)
    plt.close(fig)


def build_supplement(mode, sections):
    buf = io.BytesIO()
    with PdfPages(buf) as pdf:
        index_page(pdf, mode, sections)
        aids_page(pdf)
        corrections_page(pdf, mode)
        curves_page(pdf)
    return pymupdf.open(stream=buf.getvalue(), filetype="pdf")


def index_page(pdf, mode, sections):
    fig = plt.figure(figsize=(8.5, 11))
    page_title(fig, "Guía para anotar a mano las diapositivas",
               "Los profesores solo permiten apuntes del curso y anotaciones propias sobre ellos. Esta guía NO se lleva\n"
               "impresa: copia a mano lo que te sirva sobre las diapositivas o en tu cuaderno (el cuaderno lo revisan antes).")
    lines = [
        "#Índice del paquete impreso (para escribirlo a mano en la primera página)",
    ]
    for title, first, n in section_pages(sections):
        lines.append(f"{title}   →   p. {first}   ({n} diap.)")
    lines += [
        "",
        "#Qué tiene esta guía",
        "Página 2: fórmulas de cálculo que en las diapositivas están dispersas o solo se dijeron en clase.",
        "Página 3: qué corregir en cada diapositiva y la respuesta de cada quiz del paquete.",
        "Página 4: las curvas que en las diapositivas vienen con los ejes en blanco (para dibujarlas encima).",
        "",
        "#Qué sí se puede llevar (correos de los profesores)",
        "Diapositivas del curso impresas (todas o una selección) con tus anotaciones.",
        "Las preguntas de ejemplo (Sample Questions) con tus soluciones escritas (respuesta en Ed).",
        "     En esta versión van en un archivo aparte; si te quedan dudas, confírmalo antes."
        if mode == "lectures" else "",
        "Un cuaderno con notas a mano, que revisan antes del examen.",
        "Calculadora programable o no programable. Ningún dispositivo electrónico más.",
        "",
        "#Examen",
        "Martes 22 de diciembre de 2026, 5:30 PM, NRE 1-001, 2.5 h.",
    ]
    write_lines(fig, lines, 0.06, 0.89, size=9.5, gap=1.7)
    pdf.savefig(fig)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Composition: 4 slides per landscape Letter page, room between rows for notes
# ---------------------------------------------------------------------------
PAGE_W, PAGE_H = 792, 612  # Letter, landscape
MARGIN = 24
GAP_X = 16
CELL_W = (PAGE_W - 2 * MARGIN - GAP_X) / 2
CELL_H = CELL_W * 540 / 960
COL_LEFTS = [MARGIN, MARGIN + CELL_W + GAP_X]
PER_PAGE = 4


def add_fonts(page):
    page.insert_font(fontname="ar", fontfile=FONT)
    page.insert_font(fontname="arb", fontfile=FONT_BOLD)


# The sample deck is 4:3, so its pack uses taller cells (still two rows).
SAMPLE_CELL_H = (PAGE_H - 50 - 30 - 22) / 2


def slide_page(out, decks, section, items, number, cell_h=CELL_H):
    page = out.new_page(width=PAGE_W, height=PAGE_H)
    add_fonts(page)
    page.insert_text((MARGIN, 26), section, fontname="arb", fontsize=10, color=(0.12, 0.3, 0.61))
    page.draw_line((MARGIN, 31), (PAGE_W - MARGIN, 31), color=(0.12, 0.3, 0.61), width=0.6)
    for slot, (deck, slide) in enumerate(items):
        top = 50 + (slot // 2) * (cell_h + (58 if cell_h == CELL_H else 22))
        left = COL_LEFTS[slot % 2]
        src = decks[deck]
        r = src[slide - 1].rect
        # fit the slide inside the cell keeping its aspect ratio
        scale = min(CELL_W / r.width, cell_h / r.height)
        w, h = r.width * scale, r.height * scale
        x0 = left + (CELL_W - w) / 2
        box = pymupdf.Rect(x0, top, x0 + w, top + h)
        page.show_pdf_page(box, src, slide - 1)
        page.draw_rect(box, color=(0.6, 0.6, 0.6), width=0.5)
        page.insert_text((x0, top - 4), deck_label(deck, slide), fontname="ar", fontsize=7.5,
                         color=(0.35, 0.35, 0.35))
    page.insert_text((PAGE_W / 2 - 6, PAGE_H - 14), str(number), fontname="ar", fontsize=8,
                     color=(0.35, 0.35, 0.35))


def section_pages(sections):
    """First page of each section in a slide pack."""
    rows = []
    page = 1
    for title, items in sections:
        rows.append((title, page, len(items)))
        page += -(-len(items) // PER_PAGE)
    return rows


def build_slides(decks, sections, path, title, cell_h=CELL_H):
    out = pymupdf.open()
    toc = []
    for section, items in sections:
        toc.append([1, section, len(out) + 1])
        for k in range(0, len(items), PER_PAGE):
            slide_page(out, decks, section, items[k:k + PER_PAGE], len(out) + 1, cell_h)
    out.set_toc(toc)
    out.set_metadata({"title": title, "author": "Amilcar Diaz"})
    out.save(path, garbage=3, deflate=True)
    n_slides = sum(len(items) for _, items in sections)
    print(f"{path.name}: {len(out)} pages, {n_slides} slides")


def build_plain_slides(decks, sections, path, title):
    """Slides only (no titles, labels or page numbers), 4 per letter landscape page (2 x 2)."""
    items = [item for _, section_items in sections for item in section_items]
    pw, ph = 792, 612
    m, gap = 18, 12
    cell_w = (pw - 2 * m - gap) / 2
    cell_h = (ph - 2 * m - gap) / 2
    out = pymupdf.open()
    for k in range(0, len(items), PER_PAGE):
        page = out.new_page(width=pw, height=ph)
        for slot, (deck, slide) in enumerate(items[k:k + PER_PAGE]):
            src = decks[deck]
            r = src[slide - 1].rect
            left = m + (slot % 2) * (cell_w + gap)
            top = m + (slot // 2) * (cell_h + gap)
            # fit the slide inside the cell keeping its aspect ratio
            scale = min(cell_w / r.width, cell_h / r.height)
            w, h = r.width * scale, r.height * scale
            box = pymupdf.Rect(left + (cell_w - w) / 2, top + (cell_h - h) / 2,
                               left + (cell_w + w) / 2, top + (cell_h + h) / 2)
            page.show_pdf_page(box, src, slide - 1)
            page.draw_rect(box, color=(0.6, 0.6, 0.6), width=0.5)
    out.set_metadata({"title": title, "author": "Amilcar Diaz"})
    out.save(path, garbage=3, deflate=True)
    print(f"{path.name}: {len(out)} pages, {len(items)} slides")


def build_guide(mode, sections, path):
    notes = build_supplement(mode, sections)
    notes.set_metadata({"title": "CIV E 779 - Notes to copy by hand onto the slides", "author": "Amilcar Diaz"})
    notes.save(path, garbage=3, deflate=True)
    print(f"{path.name}: {len(notes)} pages")


# ---------------------------------------------------------------------------
# Annotated pack: 3 slides per portrait page, each with its study note beside it
# ---------------------------------------------------------------------------
A_PAGE_W, A_PAGE_H = 612, 792  # Letter, portrait
A_MARGIN = 24
A_TOP = 44
A_ROW_H = (A_PAGE_H - A_TOP - 24) / 3
A_SLIDE_W = 336
A_SLIDE_H = A_SLIDE_W * 540 / 960
A_NOTE_X0 = A_MARGIN + A_SLIDE_W + 12
A_NOTE_X1 = A_PAGE_W - A_MARGIN
A_PER_PAGE = 3


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def note_html(lines):
    """Note lines -> HTML (first line bold; '!' correction in red; '=' answer in green)."""
    parts = [f'<p style="margin:0 0 4px 0"><b>{escape(lines[0])}</b></p>']
    for line in lines[1:]:
        if line.startswith("!"):
            parts.append('<p style="margin:0 0 3px 0;color:#b3261e"><b>Corrección:</b> '
                         f'{escape(line[1:].strip())}</p>')
        elif line.startswith("="):
            parts.append(f'<p style="margin:0 0 3px 0;color:#1e7b34"><b>{escape(line[1:].strip())}</b></p>')
        else:
            parts.append(f'<p style="margin:0 0 3px 0">• {escape(line)}</p>')
    return ('<div style="font-family:sans-serif;font-size:7.8pt;line-height:1.25;color:#1a1a1a">'
            + "".join(parts) + "</div>")


def mini_plot(name):
    """Small drawing for a slide whose axes are blank. Returns PNG bytes."""
    fig, ax = plt.subplots(figsize=(3.0, 1.35), dpi=200)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.95, bottom=0.22)
    if name in ("high_bias", "high_variance"):
        m = np.linspace(1, 50, 200)
        if name == "high_bias":
            ax.plot(m, 0.30 - 0.12 * np.exp(-m / 8), color=BLUE, label="J_train")
            ax.plot(m, 0.32 + 0.6 * np.exp(-m / 6), color=RED, label="J_cv")
        else:
            ax.plot(m, 0.02 + 0.10 * (1 - np.exp(-m / 15)), color=BLUE, label="J_train")
            ax.plot(m, 0.25 + 0.6 * np.exp(-m / 12), color=RED, label="J_cv")
        ax.axhline(0.10, ls="--", color=GREY, lw=0.8, label="objetivo")
        ax.set_xlabel("m (tamaño del training set)", fontsize=6)
        ax.legend(fontsize=5.5, loc="upper right")
    elif name == "hinge":
        z = np.linspace(-3, 3, 200)
        ax.plot(z, np.maximum(0, 1 - z), color=BLUE, label="y = 1: cost₁")
        ax.plot(z, np.maximum(0, 1 + z), color=RED, label="y = −1: cost₀")
        ax.set_xlabel("z = θᵀx", fontsize=6)
        ax.legend(fontsize=5.5, loc="upper center")
    elif name == "elbow":
        k = np.arange(1, 9)
        ax.plot(k, [10, 5.5, 2.2, 1.9, 1.7, 1.55, 1.45, 1.4], "o-", color=BLUE, ms=2.5)
        ax.annotate("codo", xy=(3, 2.2), xytext=(4.5, 6), fontsize=6, arrowprops=dict(arrowstyle="->"))
        ax.set_xlabel("K (número de clusters)", fontsize=6)
        ax.set_ylabel("J", fontsize=6)
    ax.set_yticks([])
    ax.tick_params(labelsize=5.5)
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    return buf.getvalue()


def annotated_page(out, decks, section, items, number):
    page = out.new_page(width=A_PAGE_W, height=A_PAGE_H)
    add_fonts(page)
    page.insert_text((A_MARGIN, 26), section, fontname="arb", fontsize=10, color=(0.12, 0.3, 0.61))
    page.draw_line((A_MARGIN, 31), (A_PAGE_W - A_MARGIN, 31), color=(0.12, 0.3, 0.61), width=0.6)
    for slot, (deck, slide) in enumerate(items):
        row_top = A_TOP + slot * A_ROW_H
        if slot > 0:
            page.draw_line((A_MARGIN, row_top - 4), (A_PAGE_W - A_MARGIN, row_top - 4),
                           color=(0.85, 0.85, 0.85), width=0.5)
        top = row_top + 12
        box = pymupdf.Rect(A_MARGIN, top, A_MARGIN + A_SLIDE_W, top + A_SLIDE_H)
        page.show_pdf_page(box, decks[deck], slide - 1)
        page.draw_rect(box, color=(0.6, 0.6, 0.6), width=0.5)
        page.insert_text((A_MARGIN, top - 4), deck_label(deck, slide), fontname="ar", fontsize=7.5,
                         color=(0.35, 0.35, 0.35))
        plot = PLOTS.get((deck, slide))
        note_bottom = top + (120 if plot else A_ROW_H - 22)
        note_rect = pymupdf.Rect(A_NOTE_X0, top, A_NOTE_X1, note_bottom)
        spare, scale = page.insert_htmlbox(note_rect, note_html(NOTES[(deck, slide)]))
        if scale < 0.85:
            print(f"  note for {deck} slide {slide} shrunk to {scale:.2f}")
        if plot:
            plot_rect = pymupdf.Rect(A_NOTE_X0, note_bottom + 4, A_NOTE_X1, top + A_ROW_H - 22)
            page.insert_image(plot_rect, stream=mini_plot(plot), keep_proportion=True)
    page.insert_text((A_PAGE_W / 2 - 6, A_PAGE_H - 12), str(number), fontname="ar", fontsize=8,
                     color=(0.35, 0.35, 0.35))


def build_annotated(decks, sections, path):
    missing = [key for _, items in sections for key in items if key not in NOTES]
    assert not missing, f"slides without a note: {missing}"
    out = pymupdf.open()
    toc = []
    for section, items in sections:
        toc.append([1, section, len(out) + 1])
        for k in range(0, len(items), A_PER_PAGE):
            annotated_page(out, decks, section, items[k:k + A_PER_PAGE], len(out) + 1)
    out.set_toc(toc)
    out.set_metadata({"title": "CIV E 779 - Lecture slides with study notes", "author": "Amilcar Diaz"})
    out.save(path, garbage=3, deflate=True)
    n_slides = sum(len(items) for _, items in sections)
    print(f"{path.name}: {len(out)} pages, {n_slides} slides")


def build_raw(decks, sections, path):
    """One slide per page, exactly as in the course PDFs (for annotating on the iPad).

    The page order is the order of `sections`, so an annotated copy of this file can be
    mapped back to (deck, slide) by page index.
    """
    out = pymupdf.open()
    toc = []
    for section, items in sections:
        toc.append([1, section, len(out) + 1])
        for deck, slide in items:
            out.insert_pdf(decks[deck], from_page=slide - 1, to_page=slide - 1)
    out.set_toc(toc)
    out.set_metadata({"title": "CIV E 779 - Selected lecture slides", "author": "Amilcar Diaz"})
    out.save(path, garbage=3, deflate=True)
    print(f"{path.name}: {len(out)} pages")


def build_raw_sections(decks, sections, path):
    """Like build_raw, with a divider page (same size as the slides) before each topic.

    Page order: for each section, one divider page and then its slides in order.
    """
    out = pymupdf.open()
    toc = []
    for section, items in sections:
        toc.append([1, section, len(out) + 1])
        page = out.new_page(width=960, height=540)
        add_fonts(page)
        lectures = sorted({deck for deck, _ in items}, key=lambda d: int(d[1:]))
        source = ", ".join("Lecture " + d[1:] for d in lectures)
        page.draw_rect(pymupdf.Rect(0, 0, 960, 540), color=None, fill=(0.95, 0.96, 0.98))
        page.draw_rect(pymupdf.Rect(60, 200, 66, 330), color=None, fill=(0.12, 0.3, 0.61))
        page.insert_textbox(pymupdf.Rect(90, 200, 900, 300), section, fontname="arb", fontsize=34,
                            color=(0.12, 0.3, 0.61))
        page.insert_text((92, 320), f"{source} · {len(items)} diapositivas", fontname="ar", fontsize=18,
                         color=(0.35, 0.35, 0.35))
        for deck, slide in items:
            out.insert_pdf(decks[deck], from_page=slide - 1, to_page=slide - 1)
            toc.append([2, deck_label(deck, slide), len(out)])
    out.set_toc(toc)
    out.set_pagemode("UseOutlines")  # open the bookmarks panel when the file is opened
    out.set_metadata({"title": "CIV E 779 - Selected lecture slides by topic", "author": "Amilcar Diaz"})
    out.save(path, garbage=3, deflate=True)
    print(f"{path.name}: {len(out)} pages")


ANNOTATED_SRC = HERE / "ML-lecture-slides-raw-by-topic-annotated.pdf"


def annotated_items(sections):
    """Map the pages of my annotated copy of the raw-by-topic file to (section, deck, slide, page).

    That file keeps the raw-by-topic order: one divider page per section, then its slides.
    The divider pages are skipped.
    """
    rows = []
    page = 0
    for section, items in sections:
        page += 1  # divider page
        for deck, slide in items:
            rows.append((section, deck, slide, page))
            page += 1
    return rows


def build_annotated_grid(sections, path, per_page):
    """My annotated slides only (no titles, labels or page numbers), packed one after
    another: 4 per page (letter landscape, 2 x 2) or 3 per page (letter portrait)."""
    src = pymupdf.open(ANNOTATED_SRC)
    rows = annotated_items(sections)
    assert len(src) == rows[-1][3] + 1, "annotated file does not match the selection"
    pw, ph = (792, 612) if per_page == 4 else (612, 792)
    m, gap = 18, 12
    out = pymupdf.open()
    for k in range(0, len(rows), per_page):
        page = out.new_page(width=pw, height=ph)
        for slot, (_, deck, slide, i) in enumerate(rows[k:k + per_page]):
            r = src[i].rect
            if per_page == 4:
                cell_w = (pw - 2 * m - gap) / 2
                cell_h = (ph - 2 * m - gap) / 2
                left = m + (slot % 2) * (cell_w + gap)
                top = m + (slot // 2) * (cell_h + gap)
            else:
                cell_w = pw - 2 * m
                cell_h = (ph - 2 * m - 2 * gap) / 3
                left = m
                top = m + slot * (cell_h + gap)
            scale = min(cell_w / r.width, cell_h / r.height)
            w, h = r.width * scale, r.height * scale
            box = pymupdf.Rect(left + (cell_w - w) / 2, top + (cell_h - h) / 2,
                               left + (cell_w + w) / 2, top + (cell_h + h) / 2)
            page.show_pdf_page(box, src, i)
            page.draw_rect(box, color=(0.6, 0.6, 0.6), width=0.5)
    out.set_metadata({"title": "CIV E 779 - Annotated lecture slides", "author": "Amilcar Diaz"})
    out.save(path, garbage=3, deflate=True)
    print(f"{path.name}: {len(out)} pages, {len(rows)} slides")

PACKS = {
    "lectures": lambda d: build_slides(d, SECTIONS_LECTURES, HERE / "ML-lecture-slides-4-per-page.pdf",
                                       "CIV E 779 - Lecture slides for the open-notes final exam"),
    "sample": lambda d: build_plain_slides(d, SECTIONS_SAMPLE, HERE / "ML-sample-questions-4-per-page.pdf",
                                           "CIV E 779 - Final exam sample questions"),
    "guide-lectures": lambda d: build_guide("lectures", SECTIONS_LECTURES,
                                            HERE / "ML-notes-to-copy-by-hand-lectures.pdf"),
    "mixed": lambda d: build_slides(d, SECTIONS_MIXED, HERE / "ML-final-exam-slides-4-per-page.pdf",
                                    "CIV E 779 - Slides for the open-notes final exam"),
    "guide-mixed": lambda d: build_guide("mixed", SECTIONS_MIXED, HERE / "ML-notes-to-copy-by-hand.pdf"),
    "raw": lambda d: build_raw(d, SECTIONS_LECTURES, HERE / "ML-lecture-slides-raw.pdf"),
    "raw-sections": lambda d: build_raw_sections(d, SECTIONS_LECTURES,
                                                 HERE / "ML-lecture-slides-raw-by-topic.pdf"),
    "annotated": lambda d: build_annotated(d, SECTIONS_LECTURES, HERE / "ML-lecture-slides-annotated.pdf"),
    "mine-4": lambda d: build_annotated_grid(SECTIONS_LECTURES, HERE / "ML-annotated-slides-4-per-page.pdf", 4),
    "mine-3": lambda d: build_annotated_grid(SECTIONS_LECTURES, HERE / "ML-annotated-slides-3-per-page.pdf", 3),
}
DEFAULT_PACKS = ["lectures", "sample", "guide-lectures"]


def main():
    names = sys.argv[1:] or DEFAULT_PACKS
    decks = load_decks()
    for name in names:
        PACKS[name](decks)


if __name__ == "__main__":
    main()
