# build_docs.py - builds the calculator .tns and the two reading PDFs
#   ML-calculator-functions.pdf  (function directory and how to use it)
#   ML-traps-by-topic.pdf        (traps grouped by topic)
# usage: python build_docs.py [path/to/luna.exe]
import contextlib
import html
import importlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
APP = HERE.parent / "app" / "content"
NL = chr(10)
TRAPS_ENTRY = ' ("Trampas", "traps", [\n  ("General", "t0", []),\n  ("Regresion", "t1", []),\n  ("Logistica", "t2", []),\n  ("Regularizacion", "t3", []),\n  ("Sesgo/varianza", "t4", []),\n  ("SVM", "t5", []),\n  ("Redes neuron.", "t6", []),\n  ("CNN", "t7", []),\n  ("k-means", "t8", []),\n  ("PCA", "t9", []),\n  ("Q-learning", "t10", []),\n ]),\n'
MENU_N = {'reg': 1, 'logi': 2, 'diag': 3, 'svm': 4, 'nn': 5, 'cnn': 6, 'km': 7, 'pca': 8, 'rl': 9, 'la': 10}
ORDER = ["ml", "reg", "logi", "diag", "svm", "nn", "cnn", "km", "pca", "rl", "la"]

sys.path.insert(0, str(SRC))


def run_example(mod, code, max_lines=14):
    # run one call with CPython and capture what the calculator would print
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        m = importlib.import_module(mod)
    env = dict(vars(m))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, env)
    lines = buf.getvalue().rstrip().split("\n")
    if len(lines) > max_lines:
        lines = lines[:max_lines - 1] + ["... (" + str(len(lines) - max_lines + 1) + " more lines)"]
    return "\n".join(lines)


# ---------------------------------------------------------------- content
# each function: (signature, what it does, inputs/outputs notes, example call)
TOPICS = [
    {
        "mod": "reg", "title": "1. Regresión lineal, descenso de gradiente y regularización",
        "problems": [
            ("Ecuación normal con una variable (Sample 3: visitantes vs gasto)", "neq1"),
            ("Ecuación normal con varias variables o con λ", "neq"),
            ("Una o varias iteraciones de descenso de gradiente (con o sin λ)", "gd"),
            ("Valor del costo J (con o sin penalización λ)", "cost"),
            ("Dirección del paso: θ := θ − α dJ/dθ", "step"),
            ("Métricas de regresión (MSE, RMSE, MAE, R²)", "metr"),
            ("Escalado de variables (media y rango o desviación)", "scale"),
        ],
        "funcs": [
            ("pred(th, x)", "Predicción h = θᵀx. θ lleva θ₀ primero; x va sin el 1 (la función lo agrega).", "pred([-467.2, 0.74], 2400)"),
            ("neq1(x, y)", "Ecuación normal con una variable por sumas centradas (sin números gigantes): medias, Sxx, Sxy, θ₁ = Sxy/Sxx, θ₀ = ȳ − θ₁x̄ y R².", "neq1([2450,2480,2540,2420,2350,2290,2400,2460], [1370,1350,1400,1330,1270,1210,1330,1350])"),
            ("neq(X, y, lam=0)", "θ = (XᵀX + λL)⁻¹Xᵀy. Agrega la columna de unos, muestra XᵀX, Xᵀy, el determinante (2×2) y la inversa. Con lam suma λ en la diagonal excepto en θ₀. Avisa si XᵀX es singular.", "neq([[1,2],[2,0],[3,1],[4,3]], [3,2,4,7])"),
            ("cost(th, X, y, lam=0)", "J = (1/2m)Σ(h − y)² + (λ/2m)Σⱼ≥₁θⱼ². Muestra h, error y cuadrado de cada ejemplo.", "cost([1,1], [1,2,3], [2,2,5], lam=3)"),
            ("gd(th, X, y, a, lam=0, it=1)", "Descenso de gradiente por lotes con actualización simultánea. Muestra h − y, el gradiente de cada θⱼ y el nuevo valor. Con lam: θⱼ(1 − αλ/m) − α·grad para j ≥ 1. it = número de iteraciones.", "gd([0,0], [1,2,3], [1,2,3], 0.1)"),
            ("step(t, g, a)", "Un paso t − α·g con la derivada g dada, y dice si t sube o baja (quiz de la pendiente positiva/negativa).", "step(2, 0.5, 0.1)"),
            ("metr(y, yh)", "SSE, MSE, RMSE, MAE, SST y R² a partir de valores reales y predichos.", "metr([3,5,7], [2.5,5,8])"),
            ("scale(x)", "Escalado de una variable: (x − media)/rango y (x − media)/desviación (1/m).", "scale([100, 200, 300, 400])"),
        ],
    },
    {
        "mod": "logi", "title": "2. Regresión logística, uno contra todos y softmax",
        "problems": [
            ("Elegir la frontera de decisión y el lado de y = 1 (Sample 4)", "bound / bcirc"),
            ("h y clase predicha para un punto", "lpred"),
            ("Costo de un ejemplo: y = 1 con h = 0, 0.8… (Sample 5)", "lcost"),
            ("Costo total J y una iteración de GD logístico", "lcostJ / lgd"),
            ("Probabilidades softmax y clase (Sample 7)", "smaxp / smax"),
            ("Uno contra todos: predicción y entrenamiento (reetiquetar)", "ova / relab / ovatrain"),
            ("Entrenar softmax: costo y un paso de gradiente", "smcost / smgd"),
            ("Inversa de la sigmoide, odds y log-odds", "logit / odds"),
        ],
        "funcs": [
            ("lpred(th, x, t=0.5)", "z = θᵀx, h = g(z) y la clase con umbral t.", "lpred([-3,1,1], [1,1.5])"),
            ("bound(th)", "Frontera θᵀx = 0 con 1 o 2 variables: recta (vertical, horizontal u oblicua), cortes con los ejes y de qué lado queda y = 1.", "bound([6,-1,0])"),
            ("bcirc(t0, a, b)", "Frontera θ₀ + a·x₁² + b·x₂² = 0: radio (círculo) o semiejes (elipse) y si y = 1 queda adentro o afuera.", "bcirc(-1, 1, 1)"),
            ("lcost(h, y)", "Costo de un ejemplo: −ln h si y = 1; −ln(1 − h) si y = 0 (logaritmo natural; da inf con log 0).", "lcost(0.8, 1)"),
            ("lcostJ(th, X, y, lam=0)", "Costo de entropía cruzada de todo el conjunto, con penalización opcional.", "lcostJ([0,1], [1,-1], [1,0])"),
            ("lgd(th, X, y, a, lam=0, it=1)", "Iteración de GD logístico: misma forma que la lineal con h = g(θᵀx).", "lgd([0,0], [1,2,3], [0,0,1], 0.5)"),
            ("smaxp(TH, x)", "Softmax con una fila de parámetros por clase (cada fila con θ₀): z_k, e^z, suma, probabilidades y clase.", "smaxp([[1,2,3],[-1,1,2],[3,0,1]], [0.3,0.4])"),
            ("smax(z)", "Softmax directo a partir de los puntajes z.", "smax([1,1,1,1])"),
            ("ova(TH, x)", "Uno contra todos: K sigmoides, clase con mayor h; muestra que las h no suman 1.", "ova([[1,2,3],[-1,1,2],[3,0,1]], [0.3,0.4])"),
            ("relab(y, k)", "Etiquetas para entrenar el clasificador k de uno contra todos: 1 si y = k, 0 si no.", "relab([1,2,3,2,1], 2)"),
            ("ovatrain(TH, X, y, a, it=1)", "Entrena uno contra todos: para cada clase reetiqueta y ejecuta GD logístico (clases 1..K).", "ovatrain([[0,0],[0,0]], [1,2,3], [1,2,2], 1)"),
            ("smcost(TH, X, y)", "Costo de entropía cruzada de softmax: J = −(1/m)Σ ln P(y⁽ⁱ⁾).", "smcost([[0,1],[0,-1]], [1,2], [1,2])"),
            ("smgd(TH, X, y, a, it=1)", "Un paso de GD de softmax: θ_k := θ_k − (α/m)Σ(P_k − 1{y = k})x.", "smgd([[0,0],[0,0]], [1,2], [1,2], 1)"),
            ("logit(p) / odds(p)", "z tal que g(z) = p; odds = p/(1 − p) y log-odds = θᵀx.", "logit(0.7)"),
        ],
    },
    {
        "mod": "diag", "title": "3. Sesgo/varianza, selección de modelos y métricas",
        "problems": [
            ("Clasificador de tipo de puente: objetivo, train y dev (Samples 8–10)", "bv"),
            ("Precisión, recall, F1 y exactitud desde la matriz de confusión", "conf / conf2"),
            ("Despejar P, R o F1 conociendo los otros dos", "f1"),
            ("Tamaños de k-fold y de la división train/val/test", "kfold / split"),
        ],
        "funcs": [
            ("bv(target, train, dev)", "Sesgo evitable = train − objetivo; varianza = dev − train. Diagnóstico (sesgo, varianza, ambos), si más datos ayudan y los remedios.", "bv(5, 15, 16)"),
            ("conf(tp, fp, fn, tn=0)", "Exactitud, precisión, recall, F1, especificidad y FPR con cada fórmula.", "conf(8, 2, 4, 6)"),
            ("conf2(y, yh, pos=1)", "Arma TP, FP, FN y TN desde las etiquetas reales y predichas y llama a conf.", "conf2([1,1,0,0,1], [1,0,0,1,1])"),
            ("f1(P=None, R=None, F=None, b=1)", "F_β = (1 + β²)PR/(β²P + R). Da dos de los tres y despeja el que falta.", "f1(P=0.8, F=0.7273)"),
            ("kfold(m, k) / split(m, tr, va, te)", "Tamaño de cada pliegue y de la división en entrenamiento, validación y prueba.", "kfold(100, 5)"),
        ],
    },
    {
        "mod": "svm", "title": "4. SVM y kernels",
        "problems": [
            ("Equivalencia C ↔ λ (Sample 11)", "cl"),
            ("‖θ‖ a partir de la proyección del punto más cercano (Sample 12)", "pnorm / proj"),
            ("SVM a mano con pocos puntos (Sample 13)", "svm"),
            ("Predicción con landmarks y kernel gaussiano (Sample 14)", "land / landf / kg"),
            ("Despejar distancia o σ² del kernel", "kinv"),
            ("Ancho del margen y costos cost₁/cost₀", "width / hinge"),
        ],
        "funcs": [
            ("cl(lam=None, C=None)", "C = 1/λ (das uno y obtienes el otro) y qué pasa con el margen, el sesgo y la varianza.", "cl(lam=0.1)"),
            ("kg(x, l, s2=None, sd=None)", "Kernel gaussiano f = exp(−‖x − l‖²/(2σ²)) con la distancia paso a paso. s2 = σ² (o sd = σ).", "kg([1,2], [0,0], 2)"),
            ("kinv(f, d2=None, s2=None)", "Kernel al revés: con f y σ² da la distancia; con f y la distancia² da σ².", "kinv(0.5, s2=1)"),
            ("land(th, x, L, s2)", "Calcula f₁, f₂, … para cada landmark y la decisión θ₀ + Σθᵢfᵢ ≥ 0.", "land([-0.5,1,1,0], [1,1], [[1,1.2],[3,3],[5,1]], 0.5)"),
            ("landf(th, F)", "Igual, cuando el enunciado ya da los valores de f (p. ej. 0.9, 0, 0).", "landf([-0.5,1,1,0], [0.9,0,0])"),
            ("svm(X, y)", "SVM de margen duro a mano (2 variables): encuentra los vectores de soporte, θ con θᵀx = ±1 en ellos, la frontera, ‖w‖, el ancho y la verificación de todos los puntos. y en {1,0} o {1,−1}.", "svm([[1,1],[2,0],[2,3]], [0,0,1])"),
            ("pnorm(p)", "‖θ‖·p = 1 ⇒ ‖θ‖ = 1/p, margen a cada lado y ancho total.", "pnorm(2)"),
            ("proj(x, w)", "Proyección con signo p = x·w/‖w‖ y el producto ‖w‖p.", "proj([2,0], [0.5,0])"),
            ("width(w)", "Ancho del margen 2/‖w‖ (y medio margen 1/‖w‖).", "width([0.4,0.8])"),
            ("lin(th, x)", "Decisión de una SVM lineal θᵀx y clase.", "lin([-2.2,0.4,0.8], [3,3])"),
            ("hinge(z)", "cost₁ = max(0, 1 − z) y cost₀ = max(0, 1 + z) para z = θᵀx.", "hinge(0.5)"),
        ],
    },
    {
        "mod": "nn", "title": "5. Redes neuronales",
        "problems": [
            ("Forward propagation (Sample 16)", "fwd"),
            ("Qué compuerta calcula una neurona; pesos de AND/OR/NOT; XOR/XNOR (Samples 17–19)", "gate / gatew / xnor / xor"),
            ("Backpropagation completo: J, deltas, gradientes y pesos nuevos (Samples 20–23)", "bp"),
            ("Número de parámetros y tamaño de cada Θ", "npar"),
            ("Derivada de la activación y una actualización de peso", "dg / upd"),
            ("Atención (transformer, M11)", "att"),
        ],
        "funcs": [
            ("fwd(x, [Th1, Th2, ...], a='s')", "Forward con la convención del curso: cada Θ tiene una fila por neurona de la capa siguiente y la PRIMERA columna es el peso del sesgo (s_{l+1} × (s_l + 1)). Muestra cada z como suma de productos y cada a. a: activación por capa ('s' sigmoide, 'r' ReLU, 't' tanh, 'l' lineal, 'm' softmax), p. ej. 'rs'.", "fwd([1,2,3], [[[0.5,0.1,0,-0.3],[0.8,0.2,-0.3,0],[0,0.4,0.6,-0.5]], [0.4,0.2,0.3,0.5]])"),
            ("gate([b, w1, w2])", "Tabla de verdad de una neurona sigmoide y el nombre de la compuerta (AND, OR, NAND, NOR, NOT…; avisa si es XOR/XNOR, imposible con una neurona).", "gate([-10,20,20])"),
            ("gatew()", "Pesos estándar de AND, OR, NAND, NOR, NOT y cómo se arman XOR y XNOR con una capa oculta.", "gatew()"),
            ("xnor(x1, x2) / xor(x1, x2)", "Red de dos capas que calcula XNOR (OR de AND y NOR) o XOR (AND de OR y NAND).", "xnor(1,1)"),
            ("bp(x, t, W1, b1, W2, b2, a=0.5, loss='se', out='s')", "Backprop con una capa oculta (ejemplo de mattmazur). W: filas = neuronas, columnas = entradas, sin sesgo; b puede ser un número (compartido) o una lista. Muestra forward, J, δ de salida, ∂J/∂W2, δ ocultos (con los W2 viejos), ∂J/∂W1, gradientes de sesgo y pesos nuevos. loss='ce' usa entropía cruzada (δ = a − t); out='l' salida lineal.", "bp([0.05,0.1], [0.01,0.99], [[0.15,0.2],[0.25,0.3]], 0.35, [[0.4,0.45],[0.5,0.55]], 0.6, 0.5)"),
            ("npar([s1, s2, ..., sL])", "Tamaño de cada Θ⁽ˡ⁾ (s_{l+1} × (s_l + 1)) y total de parámetros.", "npar([3,5,4,1])"),
            ("dg(z, a='s')", "Derivada de la activación en z (sigmoide: g(1 − g)).", "dg(0.5)"),
            ("att(q, K, V)", "Atención para una consulta: puntajes q·k/√d, softmax y salida Σwᵢvᵢ.", "att([1,1], [[1,0],[0,2]], [[1,0],[0,1]])"),
        ],
    },
    {
        "mod": "cnn", "title": "6. CNN",
        "problems": [
            ("Correlación cruzada de una imagen con una máscara (Sample 24)", "xcorr"),
            ("Convolución verdadera (máscara volteada 180°) (Sample 25)", "conv / flip"),
            ("Tamaño de salida y despejar padding, kernel, stride o entrada (Sample 26)", "osz"),
            ("Capa con 3 canales y sesgo, solo una posición (Samples 27–28)", "mconv"),
            ("Parámetros de una capa conv o densa", "cpar / fcpar"),
            ("Max/average pooling", "pool"),
            ("Encadenar capas: tamaños y parámetros de toda la red", "net"),
        ],
        "funcs": [
            ("xcorr(I, K, p=0, s=1, b=0, at=None, v=1)", "Correlación cruzada (lo que hace una CNN) con padding p, stride s y sesgo b. Muestra la suma de productos de cada posición y la matriz resultado. at=(fila, col) muestra solo esa posición; v=0 oculta los productos.", "xcorr([[1,2,3,4,5],[5,4,3,2,1],[1,2,3,4,5],[5,4,3,2,1],[1,2,3,4,5]], [[1,2,3],[4,5,6],[7,8,9]], at=(1,2))"),
            ("conv(I, K, ...)", "Convolución verdadera: voltea el kernel 180°, lo muestra y aplica xcorr.", "conv([[1,2,3,4,5],[5,4,3,2,1],[1,2,3,4,5],[5,4,3,2,1],[1,2,3,4,5]], [[1,2,3],[4,5,6],[7,8,9]], at=(1,1))"),
            ("mconv([R,G,B], [KR,KG,KB], b=0, p=0, s=1, at=None)", "Varios canales de entrada y un filtro: suma las correlaciones de cada canal y agrega UN sesgo. Con at solo calcula y muestra esa posición.", "mconv([[[156,155],[153,154]],[[167,166],[164,165]],[[163,162],[160,161]]], [[[-1,-1,1],[0,1,-1],[0,1,1]],[[1,0,0],[1,-1,-1],[1,0,-1]],[[0,1,1],[0,1,0],[1,-1,1]]], b=1, p=1, at=(1,1))"),
            ("osz(n, k, p=0, s=1, o=None)", "o = ⌊(n + 2p − k)/s⌋ + 1. Pon None en el dato desconocido (n, k, p, s u o) y lo despeja; con stride > 1 indica el rango que permite el piso.", "osz(32, 5, None, 1, 32)"),
            ("cpar(k, cin, cout, bias=1)", "Parámetros de una capa conv: (k·k·cin + 1)·cout.", "cpar(3, 3, 2)"),
            ("fcpar(nin, nout)", "Parámetros de una capa densa: (nin + 1)·nout.", "fcpar(400, 120)"),
            ("pool(I, fs=2, s=2, t='max')", "Max o average pooling con la ventana de cada posición (sin parámetros; los canales no cambian).", "pool([[1,3,2,1],[4,6,5,0],[7,2,9,8],[1,1,3,4]])"),
            ("net(h, w, c, capas)", "Encadena capas ['c', k, filtros, s, p] (p puede ser 'same'), ['p', f, s] y ['f', unidades]; da el tamaño tras cada capa y los parámetros.", "net(32, 32, 3, [['c',5,6,1,0], ['p',2,2], ['c',5,16,1,0], ['p',2,2], ['f',120]])"),
        ],
    },
    {
        "mod": "km", "title": "7. k-means",
        "problems": [
            ("Paso de asignación c⁽ⁱ⁾ (Sample 30)", "assign"),
            ("Paso de actualización de centroides", "move"),
            ("Costo J (distorsión)", "kcost"),
            ("Ejecutar k-means completo hasta converger", "km"),
            ("Método del codo", "elbow"),
        ],
        "funcs": [
            ("assign(X, M)", "Distancia² de cada punto a cada centroide y el índice del más cercano (1, 2, …).", "assign([[1,1],[5,4],[2,1]], [[1,1],[5,5]])"),
            ("move(X, c, K)", "Nuevos centroides: media de los puntos de cada grupo (avisa si un grupo queda vacío).", "move([[1,1],[5,4],[2,1]], [1,2,1])"),
            ("kcost(X, c, M)", "J = (1/m)Σ‖x⁽ⁱ⁾ − μ_c⁽ⁱ⁾‖².", "kcost([1,2,3,8], [1,1,1,2], [2,8])"),
            ("km(X, M, it=10)", "k-means completo desde los centroides iniciales: asignación, actualización y J en cada iteración, hasta que no cambie.", "km([1,2,3,8,9,10], [[1],[2]])"),
            ("elbow([J1, J2, ...])", "Caída de J entre K consecutivos para ubicar el codo.", "elbow([20, 8, 5, 4.5])"),
        ],
    },
    {
        "mod": "pca", "title": "8. PCA",
        "problems": [
            ("PCA a mano con 6 puntos (Sample 35)", "pca"),
            ("Valores y vectores propios de una matriz 2×2 por el polinomio característico", "eig2 (en la)"),
            ("Proyectar y reconstruir un punto", "proj / rec"),
            ("Varianza retenida y k mínimo para 99% (Sample 36)", "ret"),
        ],
        "funcs": [
            ("pca(X, k=1, m1=0, sc=0)", "PCA completo: media, centrado (y escalado si sc=1), covarianza, valores y vectores propios, U_reduce, Z, X_approx y varianza retenida. m1=1 divide por m − 1 como la diapositiva (los vectores propios no cambian).", "pca([[-1,-1],[-2,-1],[-3,-2],[1,1],[2,1],[3,2]], 1, 1)"),
            ("center(X) / cov(Xc, m1=0)", "Media y datos centrados; matriz de covarianza XᵀX/m (o /(m − 1)).", "cov([[1,2],[-1,-2],[2,1],[-2,-1]])"),
            ("eig2(S) / eig(S)", "Valores y vectores propios. eig2: 2×2 con el polinomio λ² − tr·λ + det = 0. eig: simétrica n×n, ordenados de mayor a menor.", "eig2([[5.6,3.6],[3.6,2.4]])"),
            ("proj(x, U) / rec(z, U)", "z = U_reduceᵀx y x_approx = U_reduce·z.", "proj([3,2], [[0.83849,0.54491]])"),
            ("ret([S11, S22, ...], k=None, tgt=0.99)", "Varianza retenida para cada k y el k mínimo que alcanza el objetivo.", "ret([6, 1, 0.5, 0.1])"),
        ],
    },
    {
        "mod": "rl", "title": "9. Aprendizaje por refuerzo y Q-learning",
        "problems": [
            ("Una actualización Q(B,F), Q(D,B)… y despejar R, γ o max Q (Samples 38–39)", "qu"),
            ("Episodio con varias actualizaciones en orden", "ep"),
            ("Tabla Q convergida, normalizada y camino óptimo (Sample 41)", "qtab / norm100 / path"),
            ("Retorno con descuento y recompensa infinita r/(1 − γ)", "ret / geo"),
            ("Probabilidades de ε-greedy", "egr"),
        ],
        "funcs": [
            ("qu(q=0, r, g=0.8, mx=0, a=1, qn=None)", "Q := Q + α(R + γ·max Q(s′,·) − Q). Pon None en r, g o mx y da qn (el Q nuevo) para despejar.", "qu(0, 0, 0.8, 100)"),
            ("ep(R, 'DBF', Q=None, S='ABCDEF', g=0.8, a=1)", "Recorre las habitaciones en orden y actualiza Q en cada paso, mostrando el max sobre las acciones del estado siguiente.", "R=[[-1,-1,-1,-1,0,-1],[-1,-1,-1,0,-1,100],[-1,-1,-1,0,-1,-1],[-1,0,0,-1,0,-1],[0,-1,-1,0,-1,100],[-1,0,-1,-1,0,100]]\nQ=ep(R,'BF')\nQ=ep(R,'DB',Q)"),
            ("qtab(R, S='ABCDEF', g=0.8, a=1)", "Itera Q(s,a) = R(s,a) + γ·max Q(s′,·) hasta converger. R es una matriz cuadrada: R[s][s′] = recompensa de ir de s a s′ y −1 = no hay puerta.", "R=[[-1,-1,-1,-1,0,-1],[-1,-1,-1,0,-1,100],[-1,-1,-1,0,-1,-1],[-1,0,0,-1,0,-1],[0,-1,-1,0,-1,100],[-1,0,-1,-1,0,100]]\nQ=qtab(R)"),
            ("norm100(Q, S) / path(Q, 'C', 'F', S)", "Tabla normalizada (máximo = 100) y camino codicioso desde una habitación, marcando empates.", "R=[[-1,-1,-1,-1,0,-1],[-1,-1,-1,0,-1,100],[-1,-1,-1,0,-1,-1],[-1,0,0,-1,0,-1],[0,-1,-1,0,-1,100],[-1,0,-1,-1,0,100]]\nQ=qtab(R,show=0)\nN=norm100(Q)\npath(Q,'C','F')"),
            ("ret([r1, r2, ...], g) / geo(r, g)", "G = r₁ + γr₂ + γ²r₃ + … y la serie infinita r/(1 − γ) (p. ej. Q(F,F) = 500).", "ret([0,0,100], 0.9)"),
            ("egr(eps, na)", "Probabilidad de explotar/explorar y de elegir cada acción con ε-greedy.", "egr(0.2, 4)"),
        ],
    },
    {
        "mod": "la", "title": "10. Álgebra lineal y utilidades (módulo la)",
        "problems": [
            ("Inversa, determinante, producto de matrices", "inv / det / mm / mv / T"),
            ("Valores y vectores propios", "eig2 / eig"),
            ("Resolver cualquier ecuación de una incógnita", "bis"),
        ],
        "funcs": [
            ("inv(A, v=0) / det(A) / solve(A, b)", "Inversa (Gauss-Jordan; v=1 muestra la fórmula 2×2), determinante y solución de Ax = b.", "inv([[8,19390],[19390,47039100]], 1)"),
            ("mm(A, B) / mv(A, x) / T(A) / dot(a, b) / norm(a)", "Producto de matrices, matriz por vector, transpuesta, producto punto y norma.", "pm(mm([[1,2],[3,4]], [[0,1],[1,0]]))"),
            ("bis(lambda t: ..., a, b)", "Raíz de una función entre a y b (bisección). Sirve para despejar lo que no tenga función propia, p. ej. el z con g(z) = 0.7.", "print(f(bis(lambda t: sig(t) - 0.7, -10, 10)))"),
            ("f(x) / pm(A)", "Formato de números (5 cifras) y de matrices fila por fila.", "pm([[1/3, 2],[3, 4.5]])"),
        ],
    },
]


def esc(s):
    return html.escape(s)


def build_functions_html():
    parts = []
    parts.append("<h1>Librería de Machine Learning para la TI-Nspire CX II CAS</h1>")
    parts.append("<p class='sub'>CIV E 779, examen final. Archivo <b>mlexam.tns</b>: 10 módulos de Python con funciones que muestran los pasos además del resultado.</p>")
    parts.append("""
<h2>Instalación</h2>
<ol>
<li>La calculadora necesita el SO 5.2 o posterior (el que trae Python). Se ve en <b>Inicio → 5 Ajustes → 4 Estado</b>.</li>
<li>Conecta la calculadora al computador con el cable USB.</li>
<li>Abre <b>TI-Nspire CX II Connect</b> en Chrome o Edge (nspireconnect.ti.com) y elige <b>Connect</b>. También sirve el programa TI-Nspire CX Student Software o Computer Link.</li>
<li>Elige <b>File Explorer</b> → <b>Send to calculator</b> y selecciona <b>mlexam.tns</b>. Déjalo en <i>My Documents</i>, no en una subcarpeta.</li>
<li>En la calculadora: <b>Inicio → 2 Mis documentos → mlexam</b>.</li>
<li><b>Prueba rápida:</b> ctrl + R → 6 (CNN) → 4 (Tamaño salida) → n = 5, k = 3, p = 1, enter, enter. Debe terminar en <code>= 5</code>.</li>
</ol>
<p><b>Respaldo.</b> Si al elegir un tema aparece un error de importación (ImportError), usa los archivos del zip de respaldo (<code>ml_reg.tns</code>, <code>ml_cnn.tns</code>, …). Cada uno trae un solo tema con el mismo menú y todo adentro: ábrelo y pulsa ctrl + R.</p>
<h2>Cómo se usa (menú)</h2>
<ol>
<li>Abre <b>mlexam</b> y pulsa <b>ctrl + R</b>. Aparece el menú de temas: 1 Regresión, 2 Logística/softmax, 3 Sesgo/métricas, 4 SVM, 5 Redes neuronales, 6 CNN, 7 k-means, 8 PCA, 9 Q-learning y 10 Matrices.</li>
<li>Escribe el número del tema y enter. Aparece la lista de problemas del tema.</li>
<li>Escribe el número del problema. La calculadora pide cada dato con una pista del formato. Lo que está entre <b>[ ]</b> es el valor por defecto: enter lo acepta.</li>
<li>Muestra el procedimiento y la respuesta (<b>ans</b>). Enter vuelve al menú del tema; <b>0</b> termina para que puedas subir con las flechas y releer todo. Para volver a empezar: ctrl + R.</li>
<li><b>Trampas</b>: están en otro archivo, <b>trampas.tns</b>. Ábrelo, ctrl + R, eliges el tema y las ves una por una (enter = siguiente, 0 = fin).</li>
</ol>
<p><b>Al escribir datos:</b> <code>x</code> = dato desconocido (en los problemas que despejan, p. ej. el padding en Tamaño de salida); <code>ans</code> = último resultado (p. ej. la tabla Q para el Camino óptimo); <code>&lt;</code> = cancelar; se pueden escribir operaciones como <code>1/3</code> o <code>exp(1)</code>. Los textos (activación, estados ABCDEF, recorrido DBF) se escriben sin comillas.</p>
<p>Las fichas de abajo muestran el nombre interno de cada función y sus datos <b>en el orden en que el menú los pide</b>, con un ejemplo de salida.</p>
<h2>Convenciones de entrada</h2>
<ul>
<li><b>En el menú no hacen falta corchetes.</b> Listas: <code>1,2,3</code>. Matrices: la calculadora pide <i>fila 1</i>, <i>fila 2</i>, … (cada fila con comas) y terminas con enter en una fila vacía. En las fichas de abajo las listas aparecen con corchetes porque es la forma interna.</li>
<li><b>θ lleva θ₀ primero</b> y <b>x va sin el 1</b>: la función agrega x₀ = 1 sola. Si x ya trae el 1 (mismo largo que θ), lo respeta.</li>
<li>Datos de entrenamiento: <code>X=[[x1,x2],[x1,x2],...]</code>; con una variable basta <code>[x,x,...]</code>.</li>
<li>Clases de softmax y de uno contra todos: <b>1..K</b>. En SVM, y puede ser {1, 0} o {1, −1}.</li>
<li><b>Dato desconocido = x</b> en el menú: Tamaño de salida, Actualizar Q, Despejar P,R,F, Kernel al revés y C = 1/λ calculan el dato que pongas como x.</li>
<li>Las posiciones de salida (filas, columnas, grupos, clases) se cuentan desde 1, como en clase.</li>
<li>Logaritmo natural en todo (como el curso). Para lo que no tenga función propia: <code>bis(lambda t: ..., a, b)</code> o nSolve de la calculadora.</li>
</ul>
<p class='note'>Los ejemplos de abajo son salidas reales de las funciones. Las listas largas aparecen recortadas con “…”.</p>
""")
    # summary table
    parts.append("<h2>Índice por tema y tipo de problema</h2>")
    for tp in TOPICS:
        parts.append("<h3>" + esc(tp["title"]) + " <span class='mod'>menú " + str(MENU_N[tp["mod"]]) + "</span></h3><table class='idx'>")
        for prob, fn in tp["problems"]:
            parts.append("<tr><td>" + esc(prob) + "</td><td><code>" + esc(fn) + "</code></td></tr>")
        parts.append("</table>")
    # details
    for tp in TOPICS:
        parts.append("<div class='topic'><h2>" + esc(tp["title"]) + " <span class='mod'>menú " + str(MENU_N[tp["mod"]]) + "</span></h2>")
        for sig_, desc, ex in tp["funcs"]:
            out = run_example(tp["mod"], ex)
            parts.append("<div class='fn'><div class='sig'>" + esc(sig_) + "</div><div class='desc'>" + esc(desc) + "</div>")
            parts.append("<pre class='ex'><span class='call'>&gt; " + esc(ex) + "</span>\n" + esc(out) + "</pre></div>")
        parts.append("</div>")
    return page("Funciones ML para TI-Nspire", "\n".join(parts))


def page(title, body):
    return """<!doctype html><html lang="es"><head><meta charset="utf-8"><title>""" + title + """</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<style>
@page { size: A4; margin: 14mm 13mm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10pt; color: #1c1c1c; line-height: 1.35; }
h1 { font-size: 17pt; margin: 0 0 4px; color: #123c69; }
h2 { font-size: 13pt; color: #123c69; border-bottom: 1.5px solid #123c69; padding-bottom: 2px; margin: 16px 0 6px; }
h3 { font-size: 10.5pt; margin: 10px 0 3px; color: #2b2b2b; }
.sub { color: #555; margin: 0 0 8px; }
.mod { font-weight: normal; font-size: 8.5pt; color: #777; margin-left: 6px; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f1f3f6; padding: 0 3px; border-radius: 3px; }
table.idx { border-collapse: collapse; width: 100%; font-size: 9pt; }
table.idx td { border-bottom: 1px solid #e3e3e3; padding: 2px 4px; vertical-align: top; }
table.idx td:last-child { width: 36%; }
.topic { break-before: page; }
.fn { break-inside: avoid; margin: 0 0 9px; }
.sig { font-family: Consolas, monospace; font-weight: bold; font-size: 10pt; color: #8a1c1c; }
.desc { margin: 1px 0 3px; }
pre.ex { background: #f6f7f9; border-left: 3px solid #9fb3c8; padding: 4px 7px; margin: 0; font-size: 8pt; white-space: pre-wrap; word-break: break-all; }
.call { color: #123c69; font-weight: bold; }
.note { font-size: 9pt; color: #555; }
ol, ul { margin: 3px 0 6px 18px; padding: 0; }
li { margin: 1px 0; }
.trap { break-inside: avoid; margin: 0 0 6px; padding: 3px 0 4px; border-bottom: 1px solid #ececec; }
.wrong { color: #8a1c1c; }
.wrong b.lbl { color: #8a1c1c; }
.right b.lbl { color: #1d6b2f; }
.src { color: #888; font-size: 8pt; }
.cols { columns: 2; column-gap: 16px; }
</style></head><body>""" + body + """
<script>
document.addEventListener("DOMContentLoaded", function () {
  if (window.renderMathInElement) renderMathInElement(document.body, {delimiters: [{left: "$$", right: "$$", display: true}, {left: "$", right: "$", display: false}], throwOnError: false});
  document.body.setAttribute("data-ready", "1");
});
</script></body></html>"""


def md_inline(s):
    # escape and convert **bold**; keep $...$ for KaTeX
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s


TOPIC_NAMES = {
    "M0": "Conceptos generales", "M1": "Regresión lineal y descenso de gradiente",
    "M2": "Regresión logística y multiclase", "M3": "Sobreajuste y regularización",
    "M4": "Selección de modelos, sesgo/varianza y métricas", "M5": "SVM y kernels",
    "M6": "Redes neuronales", "M7": "CNN", "M8": "k-means", "M9": "PCA",
    "M10": "Aprendizaje por refuerzo y Q-learning", "M11": "LLMs y agentes",
}

# patterns the instructors use to build false options (PLAN 4.3)
PATTERNS = [
    ("Espejo o signo cambiado", "el lado equivocado de la frontera, C = −λ, k > n."),
    ("Palabras absolutas", "“can't hurt”, “only”, “always”, “impossible”: casi siempre falsas."),
    ("Concepto importado de otro algoritmo", "“learning rate” en k-means; “reduce channels” en pooling."),
    ("Conjunto equivocado", "elegir hiperparámetros con train o test en vez de validación."),
    ("Conclusión que se pasa", "“the correct number of clusters is k = 3”."),
    ("Verdad a medias", "PCA “minimiza el error vertical”; kernel como “suma de diferencias”."),
    ("Valor imposible", "varianza retenida > 1; probabilidad > 1."),
    ("Números vecinos por ±1 o factor 2", "1/4, 1/2, 1, 2; 6×6, 5×5, 4×4: revisa el padding y el piso."),
    ("Relación monótona invertida", "C grande → margen ancho (falso); ε baja → más exploración (falso)."),
    ("Roles cambiados", "regresión lineal para clasificar; la política asigna recompensas."),
]


def build_traps_html():
    traps = json.loads((APP / "traps.json").read_text(encoding="utf-8"))
    parts = ["<h1>Trampas por tema</h1>",
             "<p class='sub'>CIV E 779, examen final. En cada trampa: lo que parece cierto (✗) y lo correcto (✓).</p>",
             "<h2>Cómo arman las opciones falsas</h2><ul>"]
    for name, ex in PATTERNS:
        parts.append("<li><b>" + esc(name) + ":</b> " + esc(ex) + "</li>")
    parts.append("</ul>")
    order = ["M0", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11"]
    for mod in order:
        items = [t for t in traps if t.get("module") == mod]
        if not items:
            continue
        parts.append("<h2>" + esc(TOPIC_NAMES[mod]) + "</h2>")
        for t in items:
            parts.append("<div class='trap'><div class='wrong'><b class='lbl'>✗</b> " + md_inline(t["wrong"]) + "</div>"
                         "<div class='right'><b class='lbl'>✓</b> " + md_inline(t["right"]) + "</div></div>")
    return page("Trampas por tema", "\n".join(parts))


def to_pdf(html_text, out_pdf):
    from playwright.sync_api import sync_playwright
    tmp = out_pdf.with_suffix(".html")
    tmp.write_text(html_text, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(tmp.as_uri())
        pg.wait_for_selector("body[data-ready='1']", timeout=30000)
        pg.wait_for_timeout(500)
        pg.pdf(path=str(out_pdf), format="A4", print_background=True,
               margin={"top": "14mm", "bottom": "14mm", "left": "13mm", "right": "13mm"})
        b.close()
    tmp.unlink()


def ascii_text(s):
    # traps text (markdown + LaTeX + accents) to plain ASCII for the calculator
    import unicodedata
    s = s.replace("**", "")

    def math(m):
        t = m.group(1)
        rep = [("\\frac{", "("), ("\\theta", "th"), ("\\alpha", "alfa"), ("\\lambda", "lam"),
               ("\\sigma", "sigma"), ("\\varepsilon", "eps"), ("\\epsilon", "eps"), ("\\gamma", "gamma"),
               ("\\mu", "mu"), ("\\Leftrightarrow", "<=>"), ("\\ge", ">="), ("\\le", "<="), ("\\to", "->"),
               ("\\approx", "~"), ("\\dots", "..."), ("\\|", "||"), ("\\lfloor", "floor("), ("\\rfloor", ")"),
               ("\\mathrm{diag}", "diag"), ("\\mathbb{R}", "R"), ("\\infty", "inf"), ("\\in", " in "), ("\\cdot", "*"),
               ("\\times", "x"), ("\\neq", "!="), ("\\sum", "sum"), ("\\max", "max"),
               ("\\min", "min"), ("\\log", "log"), ("\\exp", "exp"), ("\\sqrt", "sqrt"), ("^T", "'"),
               ("\\,", " "), ("\\quad", " ")]
        for a, b in rep:
            t = t.replace(a, b)
        t = t.replace("^{(i)}", "(i)").replace("^{(1)}", "(1)").replace("^{(m)}", "(m)")
        t = re.sub(r"\\([a-zA-Z]+)", r"\1", t)
        t = t.replace("{", "").replace("}", "")
        return t
    s = re.sub(r"\$([^$]+)\$", math, s)
    for a, b in [("γ", "gamma"), ("ε", "eps"), ("…", "..."), ("→", "->"), ("−", "-"), ("≈", "~"),
                 ("°", " deg"), ("“", '"'), ("”", '"'), ("’", "'"), ("≥", ">="), ("≤", "<="), ("×", "x"),
                 ("θ", "th"), ("λ", "lam"), ("α", "alfa"), ("σ", "sigma"), ("μ", "mu"), ("—", "-"), ("–", "-")]:
        s = s.replace(a, b)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if ord(c) < 128)
    return s


def gen_traps():
    # src/traps.py: the trap list for the calculator menu
    traps = json.loads((APP / "traps.json").read_text(encoding="utf-8"))
    order = ["M0", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"]
    lines = ["# traps.py - traps by topic (generated by build_docs.py)", "", "TT = ["]
    for mod in order:
        items = [t for t in traps if t.get("module") == mod]
        lines.append(" (" + repr(ascii_text(TOPIC_NAMES[mod])) + ", [")
        for t in items:
            lines.append("  (" + repr(ascii_text(t["wrong"])) + ",")
            lines.append("   " + repr(ascii_text(t["right"])) + "),")
        lines.append(" ]),")
    lines.append("]")
    lines.append("")
    lines.append(SHOW_CODE)
    for i in range(len(order)):
        lines.append("def t" + str(i) + "():")
        lines.append("    _show(" + str(i) + ")")
        lines.append("")
        lines.append("")
    (SRC / "traps.py").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


SHOW_CODE = """
def _show(i):
    # show the traps of topic i one by one
    name, items = TT[i]
    print("== Trampas: " + name)
    for k in range(len(items)):
        w, r = items[k]
        print(str(k + 1) + "/" + str(len(items)) + " TRAMPA (falso):")
        print(w)
        print("CORRECTO:")
        print(r)
        s = input("Enter=sigue  0=fin: ").strip()
        if s == "0":
            return
    print("fin del tema")

"""


def build_tns(luna):
    files = [m + ".py" for m in ORDER]
    subprocess.run([luna] + files + [str(HERE / "mlexam.tns")], cwd=SRC, check=True)
    # traps: separate document trampas.tns with its own number menu
    tdir = HERE / "standalone" / "src"
    tdir.mkdir(parents=True, exist_ok=True)
    menu = (SRC / "ml.py").read_text(encoding="utf-8")
    start = menu.index("ans = None")
    code = menu[start:menu.rindex("run()")]
    head = "R = \"?\"" + NL + "MENU = [" + NL + TRAPS_ENTRY + "]" + NL + NL
    body = (SRC / "traps.py").read_text(encoding="utf-8")
    tail = "def _fn(mod, name):" + NL + "    return globals()[name]" + NL + NL + NL + "run(MENU[0])" + NL
    (tdir / "trampas.py").write_text(body + NL + NL + head + code + tail, encoding="utf-8")
    subprocess.run([luna, "trampas.py", str(HERE / "trampas.tns")], cwd=tdir, check=True)
    # backup: one standalone document per topic, with la.py pasted inside
    out = HERE / "standalone"
    tmp = out / "src"
    tmp.mkdir(parents=True, exist_ok=True)
    la = (SRC / "la.py").read_text(encoding="utf-8")
    la = la[:la.index("def ayuda():")]
    for m in ORDER:
        if m in ("ml", "la"):
            continue
        body = (SRC / (m + ".py")).read_text(encoding="utf-8")
        body = body.replace("from la import *" + NL, "")
        menu = (SRC / "ml.py").read_text(encoding="utf-8")
        menu = menu.replace("from la import f, pm" + NL, "")
        menu = menu[:menu.rindex("run()")]
        menu = menu + ("def _fn(mod, name):" + NL + "    return globals()[name]" + NL + NL + NL
                       + "run([t for t in MENU if t[1] == " + repr(m) + "][0])" + NL)
        (tmp / (m + ".py")).write_text(la + NL + body + NL + NL + menu, encoding="utf-8")
        subprocess.run([luna, m + ".py", str(out / ("ml_" + m + ".tns"))], cwd=tmp, check=True)


if __name__ == "__main__":
    gen_traps()
    if len(sys.argv) > 1:
        build_tns(sys.argv[1])
    to_pdf(build_functions_html(), HERE / "ML-calculator-functions.pdf")
    to_pdf(build_traps_html(), HERE / "ML-traps-by-topic.pdf")
    print("done")
