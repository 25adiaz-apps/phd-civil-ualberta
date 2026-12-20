"""Study notes for each lecture slide of the printable pack (Spanish).

Each entry is a list of lines:
  - the first line is the key idea (rendered in bold);
  - a line starting with "!" is a correction of the slide (rendered in red);
  - a line starting with "=" is an answer or result (rendered in green);
  - any other line is a bullet.
PLOTS names the slides that get a small drawing (the slide leaves the axes blank).
"""

NOTES = {
    # ---------------- Lecture 2: linear algebra ----------------
    ("L2", 10): [
        "La norma mide el \"tamaño\" de un vector.",
        "ℓ2 = √(Σxᵢ²) (distancia euclidiana): la usan k-means, PCA, el kernel gaussiano y ‖θ‖ en el SVM.",
        "ℓ1 = Σ|xᵢ|;  ℓ∞ = max|xᵢ|.",
        "Ej.: x = [2, 4, 1, 5] → ℓ2 = √46 = 6.78; ℓ1 = 12; ℓ∞ = 5.",
    ],
    ("L2", 22): [
        "Los valores propios salen de det(λI − A) = 0.",
        "Para 2×2 [[a, b], [c, d]]: λ² − (a + d)λ + (ad − bc) = 0.",
        "Es lo que haces a mano en PCA con la matriz de covarianza C.",
        "Vector propio: resolver (λI − A)x = 0. Para simétrica [[a, b], [b, d]] sirve x = (b, λ − a), y luego normalizar.",
    ],
    ("L2", 23): [
        "Atajos para comprobar: Σλ = traza y Πλ = determinante.",
        "En PCA: la suma de los S_ii es la varianza total (= traza de C). Sirve para la varianza retenida.",
        "Ej. del curso: C = [[5.6, 3.6], [3.6, 2.4]] → traza 8, det 0.48 → λ = 7.9395 y 0.0605.",
    ],
    ("L2", 36): [
        "Reglas de gradiente que llevan a la ecuación normal.",
        "∇(bᵀx) = b;  ∇(xᵀAx) = 2Ax (A simétrica).",
        "Aplicadas a J(θ) = (1/2m)‖Xθ − y‖² dan XᵀXθ = Xᵀy.",
        "No piden derivar: sirven para reconocer de dónde sale θ = (XᵀX)⁻¹Xᵀy.",
    ],

    # ---------------- Lecture 3: linear regression ----------------
    ("L3", 11): [
        "J(θ₀, θ₁) mide qué tan lejos están las predicciones de los datos.",
        "J = (1/2m)Σ(h(x⁽ⁱ⁾) − y⁽ⁱ⁾)²: promedio del error al cuadrado; el ½ solo simplifica la derivada.",
        "Entrenar = encontrar los θ que minimizan J. m = número de ejemplos.",
    ],
    ("L3", 14): [
        "Con θ₀ = 0, la solución sale de derivar e igualar a cero: θ₁ = Σxᵢyᵢ / Σxᵢ².",
        "Con intercepto usa la versión centrada: θ₁ = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)², θ₀ = ȳ − θ₁x̄.",
        "Es lo mismo que la ecuación normal con 2 parámetros, pero más fácil con calculadora.",
    ],
    ("L3", 16): [
        "Ecuación normal: la solución exacta en un solo paso.",
        "θ = (XᵀX)⁻¹Xᵀy, con una primera columna de unos en X (x₀ = 1).",
        "X es m×(n+1); θ es (n+1)×1.",
        "Sin la columna de unos, el modelo pasa por el origen (error típico).",
        "Si XᵀX no es invertible (rasgos redundantes o m ≤ n), no hay solución única.",
    ],
    ("L3", 23): [
        "GD actualiza todos los θⱼ a la vez.",
        "Primero calculas todos los gradientes con los θ viejos y después actualizas (temp0, temp1).",
        "Usar el θ₀ ya actualizado para calcular el gradiente de θ₁ es la versión incorrecta.",
        "Pregunta típica: ¿cuál pseudocódigo es correcto?",
    ],
    ("L3", 27): [
        "El valor de α decide si GD converge.",
        "α muy pequeño: J baja, pero muy lento.",
        "α muy grande: J oscila o sube (diverge). Si J sube con las iteraciones, baja α.",
        "Con α fijo igual converge: el paso se achica solo porque el gradiente tiende a 0.",
        "Diagnóstico: graficar J contra el número de iteraciones.",
    ],
    ("L3", 33): [
        "Derivadas de J para la regresión lineal.",
        "∂J/∂θ₀ = (1/m)Σ(h − y);  ∂J/∂θ₁ = (1/m)Σ(h − y)·x.",
        "Un paso a mano: 1) predicciones h; 2) errores e = h − y; 3) Σe y Σe·x; 4) θ := θ − α·(1/m)·Σ.",
    ],
    ("L3", 44): [
        "Ejemplo resuelto con α = 0.01, una iteración (los números están bien).",
        "Datos y = x; inicio θ = (0, 0) → h = 0, errores −1 … −5.",
        "∂J/∂θ₀ = −15/5 = −3;  ∂J/∂θ₁ = −55/5 = −11;  J inicial = 55/10 = 5.5.",
        "= θ₀ = 0 − 0.01·(−3) = 0.03;  θ₁ = 0 − 0.01·(−11) = 0.11.",
        "Es la plantilla exacta de un cálculo de examen.",
    ],
    ("L3", 46): [
        "El mismo ejemplo con α = 0.5: mismo gradiente, paso 50 veces mayor.",
        "= θ₀ = 1.5;  θ₁ = 5.5: se pasa del óptimo (θ₁ = 1).",
        "En la iteración siguiente J sube a 132.75 → α demasiado grande, diverge.",
        "! La diapositiva 47 (no incluida) tiene números mal en la segunda iteración.",
    ],
    ("L3", 49): [
        "Cuántos ejemplos usa cada paso de GD.",
        "Batch: todos (estable, lento con m grande).",
        "Estocástico: uno (rápido y ruidoso; oscila cerca del mínimo).",
        "Mini-batch: un grupo (lo que se usa en deep learning). Los tres minimizan la misma J.",
    ],
    ("L3", 52): [
        "La pérdida decide qué errores se castigan más.",
        "Cuadrática: castiga mucho los errores grandes → sensible a outliers.",
        "Absoluta: crece en línea recta → más robusta a outliers.",
        "Huber: cuadrática cerca de 0 y absoluta lejos. ε-insensitive: 0 dentro de ±ε.",
    ],
    ("L3", 53): [
        "Métricas para evaluar (no para entrenar).",
        "MSE = (1/n)Σ(y − ŷ)²;  MAE = (1/n)Σ|y − ŷ|.",
        "R² = 1 − RSS/TSS: 1 = ajuste perfecto; 0 = igual que predecir la media; puede ser negativo.",
        "Aquí n es el número de muestras (choca con n = número de rasgos).",
    ],
    ("L3", 66): [
        "GD con varios rasgos: la misma fórmula para cada θⱼ.",
        "θⱼ := θⱼ − α(1/m)Σ(h − y)xⱼ⁽ⁱ⁾, con x₀ = 1 (por eso la de θ₀ no lleva x).",
        "Se actualizan todos a la vez, j = 0 … n.",
    ],
    ("L3", 67): [
        "Cuándo usar cada método.",
        "Ecuación normal: sin α y sin iteraciones, pero invertir XᵀX cuesta ~n³.",
        "GD: hay que elegir α e iterar, pero escala bien con datos grandes.",
        "En el curso de Andrew Ng, la ecuación normal se vuelve lenta cuando el número de rasgos n es muy grande (≳ 10⁴).",
    ],
    ("L3", 69): [
        "Escalar los rasgos para que GD converja más rápido.",
        "Min-max: (x − min)/(max − min) → [0, 1].  Estandarizar: (x − μ)/σ → media 0, desviación 1.",
        "Con escalas muy distintas, J es una elipse alargada y GD zigzaguea.",
        "La ecuación normal no necesita escalado.",
    ],
    ("L3", 70): [
        "La regresión \"lineal\" puede ajustar curvas: es lineal en θ, no en x.",
        "Se crean rasgos nuevos x₁ = x, x₂ = x² (o √x) y se usa la misma regresión.",
        "! El segundo coeficiente es θ₂ (la diapositiva repite θ₁).",
        "Con potencias, escalar es todavía más importante.",
    ],

    # ---------------- Lecture 4: logistic regression ----------------
    ("L4", 5): [
        "La logística pasa θᵀx por la sigmoide para obtener un número entre 0 y 1.",
        "g(z) = 1/(1 + e⁻ᶻ);  g(0) = 0.5.",
        "z muy positivo → ≈ 1; muy negativo → ≈ 0.  h(x) = g(θᵀx).",
    ],
    ("L4", 6): [
        "h(x) es la probabilidad de que y = 1.",
        "Ej.: θᵀx = −20 + 17 = −3 → g(−3) = 0.047 → 4.7 % de probabilidad de daño.",
        "P(y = 0) = 1 − h. Agrega siempre x₀ = 1 antes del producto.",
    ],
    ("L4", 7): [
        "La frontera de decisión es donde h = 0.5, es decir, θᵀx = 0.",
        "y = 1 si θᵀx ≥ 0;  y = 0 si θᵀx < 0.",
        "La frontera depende solo de θ.",
    ],
    ("L4", 8): [
        "Con un rasgo, la frontera es un punto.",
        "−10 + x₁ = 0 → x₁ = 10;  y = 1 si x₁ ≥ 10.",
    ],
    ("L4", 9): [
        "Con dos rasgos, la frontera es una recta.",
        "−20 + x₁ + 5x₂ = 0 → x₁ + 5x₂ = 20.",
        "Para saber qué lado es y = 1, prueba un punto: en el origen, −20 < 0 → y = 0.",
    ],
    ("L4", 10): [
        "Quiz de frontera (es la Sample 4).",
        "θᵀx = 6 − x₁ (θ₂ = 0, así que x₂ no influye) → recta vertical x₁ = 6.",
        "y = 1 si 6 − x₁ ≥ 0, o sea x₁ ≤ 6 (lado izquierdo).",
        "= Respuesta: A.",
    ],
    ("L4", 12): [
        "La logística es una regresión lineal de los log-odds.",
        "odds = p/(1 − p);  ln(odds) = θ₀ + θ₁x. Al despejar p sale la sigmoide.",
        "Cada unidad de x multiplica los odds por e^θ₁.",
    ],
    ("L4", 17): [
        "Costo de entropía cruzada (no MSE).",
        "y = 1: −ln h;  y = 0: −ln(1 − h).  Junto: −y ln h − (1 − y) ln(1 − h).",
        "¿Por qué no MSE? Con la sigmoide, el MSE no es convexo (óptimos locales); este costo sí lo es.",
        "log = logaritmo natural.",
    ],
    ("L4", 18): [
        "Valores del costo (es la Sample 5).",
        "= y = 1, h = 0 → ∞;  y = 0, h = 0 → 0;  y = 1, h = 0.8 → −ln 0.8 = 0.223.",
        "Una predicción segura y equivocada cuesta muchísimo.",
        "Usa ln: con log₁₀ daría 0.097 (respuesta trampa).",
    ],
    ("L4", 19): [
        "J es el promedio del costo y se minimiza con GD.",
        "J = −(1/m)Σ[y ln h + (1 − y) ln(1 − h)].",
    ],
    ("L4", 23): [
        "La regla de GD se ve idéntica a la de la regresión lineal…",
        "…pero h cambia: aquí h = g(θᵀx); allá h = θᵀx. No es el mismo algoritmo.",
        "La derivación queda fuera del examen (lo dijeron en clase).",
    ],
    ("L4", 28): [
        "Uno contra todos (one-vs-all) para K clases.",
        "Se entrenan K clasificadores logísticos: \"clase i contra el resto\".",
        "Para predecir se elige la clase con mayor h⁽ⁱ⁾(x). Las K salidas no tienen por qué sumar 1.",
    ],
    ("L4", 30): [
        "Softmax con 3 clases (es la Sample 7).",
        "Con x = [1, 0.3, 0.4]: θⱼᵀx = 2.8, 0.1 y 3.4.",
        "e^2.8 = 16.44;  e^0.1 = 1.105;  e^3.4 = 29.96;  suma = 47.51.",
        "= P = 0.346, 0.023 y 0.631 → clase 3. Las tres suman 1.",
    ],
    ("L4", 31): [
        "One-vs-all frente a softmax.",
        "OvA: K clasificadores independientes, cada uno con sigmoide; no suman 1.",
        "Softmax: un solo modelo y probabilidades que suman 1. Ambos dan valores en [0, 1].",
    ],
    ("L4", 35): [
        "Sobreajuste: el modelo memoriza el training set.",
        "J_train ≈ 0, pero falla con datos nuevos.",
        "Causa típica: muchos rasgos o un modelo complejo con pocos datos.",
    ],
    ("L4", 36): [
        "Remedios del sobreajuste.",
        "Más datos; menos rasgos; regularización (mantiene los rasgos y achica θ); early stopping; modelo más pequeño.",
        "Regularizar conviene cuando hay muchos rasgos que aportan un poco cada uno.",
    ],
    ("L4", 38): [
        "Regularizar = sumar λΣθⱼ² al costo para que los θ sean pequeños.",
        "θ pequeños → modelo más suave → menos sobreajuste. θ₀ no se regulariza (j empieza en 1).",
        "! λΣθⱼ² va fuera de la suma sobre i; en la logística, la suma es de j = 1 a n.",
    ],
    ("L4", 39): [
        "Quiz de λ enorme (es la Sample 6).",
        "Con λ = 10¹⁰, θ₁ … θₙ ≈ 0 → h(x) ≈ θ₀: una recta horizontal.",
        "= Respuesta: c (no ajusta ni el training set: alto sesgo).",
    ],
    ("L4", 40): [
        "Dibujo de λ demasiado grande: una recta plana a la altura del promedio.",
        "Subajuste (alto sesgo).",
    ],
    ("L4", 42): [
        "GD regularizado.",
        "θⱼ := θⱼ(1 − αλ/m) − α(1/m)Σ(h − y)xⱼ.",
        "(1 − αλ/m) < 1 encoge θⱼ en cada paso (\"weight decay\"). θ₀ se actualiza sin ese factor.",
    ],
    ("L4", 43): [
        "Ecuación normal regularizada: θ = (XᵀX + λL)⁻¹Xᵀy.",
        "L es la identidad con un 0 en la esquina (θ₀ no se regulariza).",
        "Con λ > 0, la matriz siempre es invertible.",
    ],
    ("L4", 44): [
        "Logística regularizada: J = −(1/m)Σ[…] + (λ/2m)Σⱼ₌₁ⁿ θⱼ².",
        "Evita fronteras muy retorcidas cuando hay rasgos polinómicos.",
        "El término con λ no se ve en la diapositiva, pero va sumado.",
    ],
    ("L4", 45): [
        "La misma regla que la regresión lineal regularizada, con h = g(θᵀx).",
        "θ₀ sin regularizar.",
    ],

    # ---------------- Lecture 5: evaluation, bias and variance ----------------
    ("L5", 12): [
        "Error de test de la logística.",
        "J_test = −(1/m_test)Σ[y ln h + (1 − y) ln(1 − h)].",
        "! El segundo término es (1 − y)·log(1 − h).",
        "También se puede usar el error de clasificación (fracción mal clasificada).",
    ],
    ("L5", 16): [
        "Tres conjuntos con roles distintos.",
        "Train: se aprende θ.  Dev (validación): se eligen hiperparámetros (d, λ, C, σ², K…) y se comparan modelos.",
        "Test: estimación final; no se decide nada con él.",
        "Si eliges con el test, su error queda optimista.",
    ],
    ("L5", 17): [
        "Las tres J son el mismo error en conjuntos distintos.",
        "Se calculan sin el término de regularización.",
        "Lo típico: J_train ≤ J_cv ≈ J_test.",
    ],
    ("L5", 19): [
        "Parámetro frente a hiperparámetro.",
        "Parámetros: los aprende el algoritmo (θ, pesos, centroides).",
        "Hiperparámetros: los eliges antes de entrenar (α, λ, d, C, σ², K, capas). Se eligen con el conjunto dev.",
    ],
    ("L5", 21): [
        "k-fold: cada dato sirve de validación una vez.",
        "Se divide en k partes; se entrena con k − 1, se valida con la restante y se promedian los k resultados.",
        "Valores comunes: k = 5 o 10. Con k = n es leave-one-out.",
        "Mejor que hold-out con pocos datos, pero cuesta k entrenamientos.",
    ],
    ("L5", 25): [
        "Métricas de regresión.",
        "MSE (unidades al cuadrado); MAPE (en %, falla si y ≈ 0).",
        "! Relative squared error = Σ(y − ŷ)² / Σ(y − ȳ)² (faltan los cuadrados).",
        "Métrica ≠ costo: se entrena con J y se reporta con la métrica.",
    ],
    ("L5", 26): [
        "Matriz de confusión.",
        "Precision = TP/(TP + FP): de los que predije positivos, cuántos lo eran.",
        "Recall = TP/(TP + FN): de los positivos reales, cuántos encontré.",
        "F1 = 2PR/(P + R). Con clases desbalanceadas, la accuracy engaña.",
    ],
    ("L5", 27): [
        "Fijar un error objetivo antes de optimizar (p. ej., el de un humano).",
        "Es la referencia para el sesgo: sesgo ≈ error de train − objetivo.",
        "Con ruido en los datos, el error nunca llega a 0.",
    ],
    ("L5", 32): [
        "Leer sesgo y varianza con J_train y J_cv.",
        "Alto sesgo (subajuste): J_train alto y J_cv ≈ J_train.",
        "Alta varianza (sobreajuste): J_train bajo y J_cv ≫ J_train.",
        "Al subir d, J_train siempre baja; J_cv tiene forma de U.",
    ],
    ("L5", 33): [
        "Ejemplo 1 (es la Sample 8).",
        "Objetivo 5 %, train 15 %, dev 16 %: sesgo = 15 − 5 = 10 %; varianza = 16 − 15 = 1 %.",
        "= Alto sesgo; más datos NO ayuda mucho.",
    ],
    ("L5", 34): [
        "Ejemplo 2 (es la Sample 9).",
        "Train 6 %, dev 16 %: sesgo 1 %, varianza 10 %.",
        "= Alta varianza; más datos SÍ ayuda.",
    ],
    ("L5", 35): [
        "Ejemplo 3 (es la Sample 10).",
        "Train 15 %, dev 30 %: sesgo 10 %, varianza 15 %.",
        "= Alto sesgo y alta varianza a la vez.",
    ],
    ("L5", 36): [
        "λ controla el equilibrio entre sesgo y varianza.",
        "λ grande → θ ≈ 0 → subajuste (alto sesgo).  λ pequeño → sobreajuste (alta varianza).",
        "Un λ intermedio es el \"just right\".",
    ],
    ("L5", 38): [
        "Cómo elegir λ.",
        "Probar λ = 0, 0.01, 0.02, 0.04 … (doblando) hasta 10.",
        "Entrenar con cada λ, medir J_cv (sin regularización) y elegir el menor. Reportar J_test de ese modelo.",
        "Curva: J_train sube con λ; J_cv tiene forma de U.",
    ],
    ("L5", 41): [
        "Curva de aprendizaje con alto sesgo.",
        "J_train sube y J_cv baja; se juntan pronto en un valor alto, lejos del objetivo.",
        "Más datos no ayuda.",
    ],
    ("L5", 42): [
        "Curva de aprendizaje con alta varianza.",
        "J_train bajo y J_cv alto: brecha grande que se va cerrando al aumentar m.",
        "Más datos sí ayuda.",
    ],
    ("L5", 43): [
        "Qué hacer en cada caso.",
        "Alto sesgo: modelo más complejo, más rasgos, λ↓, otra arquitectura.",
        "Alta varianza: más datos, λ↑, early stopping, menos rasgos, modelo más pequeño.",
        "Muchas medidas mejoran uno y empeoran el otro.",
    ],
    ("L5", 44): [
        "Diana: el centro es el valor verdadero.",
        "Sesgo = qué tan lejos está el promedio de los tiros del centro.",
        "Varianza = qué tan dispersos están los tiros.",
    ],

    # ---------------- Lecture 6: SVM ----------------
    ("L6", 5): [
        "El SVM busca la frontera más alejada de los puntos más cercanos.",
        "Distancia de un punto a la frontera: r = y·θᵀx/‖θ‖. Etiquetas y ∈ {−1, +1}.",
        "! Distancia punto–recta = |a·x₀ + b·y₀ + c| / √(a² + b²) (sin c² en la raíz).",
    ],
    ("L6", 6): [
        "Margen máximo = minimizar ½‖θ‖².",
        "Si se exige y·θᵀx ≥ 1, el margen es 2/‖θ‖.",
        "Maximizar 2/‖θ‖ es lo mismo que minimizar ½‖θ‖².",
    ],
    ("L6", 8): [
        "Margen blando: se permite violar el margen pagando una penalización.",
        "C pondera cuánto cuestan los errores.",
        "C grande: casi no tolera errores (margen estrecho, puede sobreajustar). C pequeño: margen ancho, tolera errores.",
    ],
    ("L6", 10): [
        "Hinge loss.",
        "y = 1: costo 0 si θᵀx ≥ 1; si no, crece en línea recta.  y = −1: costo 0 si θᵀx ≤ −1.",
        "Solo aportan los puntos que violan el margen.",
    ],
    ("L6", 12): [
        "SVM y logística regularizada tienen la misma estructura.",
        "Logística: (1/m)Σcosto + (λ/2m)Σθ².  SVM: C·Σcosto + ½Σθ².",
        "C hace el papel de 1/λ. Cambia la pérdida: hinge (cost₁/cost₀) en vez de −log.",
    ],
    ("L6", 15): [
        "La hipótesis del SVM no da una probabilidad.",
        "Predice 1 si θᵀx ≥ 0; si no, 0 (o −1). La logística sí da una probabilidad.",
    ],
    ("L6", 16): [
        "Quiz: ¿cuándo dan el mismo θ? (es la Sample 11).",
        "Multiplicar el costo por una constante no cambia el mínimo.",
        "1) (1/m)A + (λ/2m)B;  2) C·A + ½B. Al multiplicar 1) por m/λ queda (1/λ)A + ½B.",
        "= C = 1/λ (opción c).",
    ],
    ("L6", 18): [
        "El SVM pide más que acertar: θᵀx ≥ 1 (no solo ≥ 0).",
        "Ese \"colchón\" de 1 es lo que crea el margen.",
        "Con C muy grande se comporta como margen duro.",
    ],
    ("L6", 20): [
        "Un solo outlier.",
        "Con C muy grande, la frontera se mueve para clasificarlo bien (sobreajuste).",
        "Con un C razonable, se ignora el outlier y se mantiene el margen ancho.",
    ],
    ("L6", 22): [
        "Proyección de un vector sobre otro.",
        "uᵀv = ‖u‖‖v‖cos θ;  p = uᵀv/‖u‖ (con signo).",
        "Es la base para leer θᵀx⁽ⁱ⁾ = p⁽ⁱ⁾·‖θ‖.",
    ],
    ("L6", 24): [
        "Por qué el SVM da margen grande.",
        "Restricción: p⁽ⁱ⁾‖θ‖ ≥ 1 (y = 1) o ≤ −1 (y = −1).",
        "Si las proyecciones p son pequeñas, ‖θ‖ tendría que ser grande; como se minimiza ‖θ‖, el SVM elige la dirección con proyecciones grandes → margen grande.",
    ],
    ("L6", 25): [
        "Quiz: ‖θ‖ a partir de la proyección (es la Sample 12).",
        "El vector de soporte más cercano está a distancia 2 sobre θ → p = 2.",
        "p‖θ‖ = 1 → ‖θ‖ = 1/2.",
        "= Respuesta: B.",
    ],
    ("L6", 30): [
        "SVM a mano con 3 puntos (es la Sample 13).",
        "Vectores de soporte: P1 (1, 1) y P3 (2, 3). θ es paralelo a P3 − P1 = (1, 2) → θ = (θ₀, a, 2a).",
        "θᵀP3 = 1 y θᵀP1 = −1 → a = 2/5, θ₀ = −11/5.",
        "= Frontera: −11/5 + (2/5)x₁ + (4/5)x₂ = 0, o sea x₁ + 2x₂ = 5.5 (pasa por el punto medio P4 = (1.5, 2)).",
        "! En la Sample 13, lo escrito a mano (θ₀ = −11/3) está mal: es −11/5.",
    ],
    ("L6", 34): [
        "Kernels comunes.",
        "Polinomial (xᵀl + 1)^d;  gaussiano exp(−‖x − l‖²/2σ²);  sigmoide tanh(αxᵀl + c).",
        "Deben cumplir el teorema de Mercer para que el optimizador funcione.",
    ],
    ("L6", 36): [
        "El kernel gaussiano mide similitud.",
        "x cerca de l → f ≈ 1;  x lejos de l → f ≈ 0.",
        "! Fórmula correcta: exp(−‖x − l‖²/(2σ²)); en las líneas de abajo falta el 2.",
    ],
    ("L6", 37): [
        "Efecto de σ².",
        "σ² pequeño (0.5): f cae rápido → frontera irregular: bajo sesgo, alta varianza.",
        "σ² grande (3): f cae suave → frontera suave: alto sesgo, baja varianza.",
    ],
    ("L6", 38): [
        "Predicción con landmarks (es la Sample 14).",
        "θ₀ = −0.5, θ₁ = θ₂ = 0.9, θ₃ = 0.",
        "P cerca de l⁽¹⁾: f ≈ (1, 0, 0) → 0.4 ≥ 0 → y = 1.  Q cerca de l⁽²⁾ → 0.4 → y = 1.",
        "R lejos de l⁽¹⁾ y l⁽²⁾ → −0.5 → y = 0.",
        "= Región y = 1: cerca de l⁽¹⁾ o de l⁽²⁾.",
    ],
    ("L6", 39): [
        "Los landmarks son los propios ejemplos de entrenamiento.",
        "l⁽ⁱ⁾ = x⁽ⁱ⁾ → m landmarks → m rasgos f.",
    ],
    ("L6", 41): [
        "SVM con kernel.",
        "Cada x se convierte en f ∈ ℝ^(m+1) (con f₀ = 1); predice 1 si θᵀf ≥ 0.",
        "Se entrena con C·Σ[y cost₁(θᵀf) + (1 − y) cost₀(θᵀf)] + ½Σθⱼ².",
        "! Con landmarks = ejemplos, la suma de θⱼ² va hasta m.",
    ],
    ("L6", 42): [
        "Hiperparámetros del SVM.",
        "C (= 1/λ) grande: bajo sesgo, alta varianza.  C pequeño: alto sesgo, baja varianza.",
        "σ² grande: alto sesgo, baja varianza.  σ² pequeño: bajo sesgo, alta varianza.",
    ],
    ("L6", 46): [
        "Quiz: elegir kernel, C y σ² (es la Sample 15).",
        "= Con el conjunto de validación cruzada (opción B).",
        "No con el train (sobreajustas) ni con el test (lo contaminas). El margen más grande no garantiza generalizar mejor.",
    ],
    ("L6", 47): [
        "¿Logística, SVM lineal o SVM gaussiano?",
        "n grande frente a m (p. ej., n = 10 000, m = 1000): logística o SVM lineal.",
        "n pequeño y m intermedio (n = 1–1000, m hasta ~10 000): SVM gaussiano.",
        "n pequeño y m enorme: crear más rasgos y usar logística o SVM lineal.",
        "Una red neuronal sirve en todos los casos, pero entrena más lento.",
    ],

    # ---------------- Lecture 7: neural networks ----------------
    ("L7", 13): [
        "Una neurona es una regresión logística.",
        "Suma ponderada θᵀx (con x₀ = 1, el sesgo) y luego la sigmoide.",
        "En las redes, θ se llama pesos.",
    ],
    ("L7", 15): [
        "Notación del forward pass.",
        "a_i⁽ʲ⁾ = activación de la unidad i en la capa j;  a⁽ʲ⁺¹⁾ = g(Θ⁽ʲ⁾a⁽ʲ⁾), agregando a₀ = 1.",
        "Θ⁽ʲ⁾ es s_(j+1) × (s_j + 1): filas = unidades de la capa siguiente; columnas = unidades actuales + sesgo.",
        "Ej.: 3 entradas → 3 ocultas: Θ⁽¹⁾ es 3×4.",
    ],
    ("L7", 17): [
        "Forward pass a mano (es la Sample 16).",
        "Cada fila de Θ⁽¹⁾ por [1, x₁, x₂, x₃]: z = −0.3, 0.4, 0.1 → a = 0.426, 0.599, 0.525.",
        "Salida: 0.4 + 0.2·0.426 + 0.3·0.599 + 0.5·0.525 = 0.9274.",
        "= h = g(0.9274) = 0.717.",
        "El primer número de cada fila multiplica al 1 del sesgo.",
    ],
    ("L7", 20): [
        "AND con una neurona: pesos (−30, 20, 20).",
        "Solo con x₁ = x₂ = 1 se llega a +10 → g ≈ 1.",
        "Regla: g(±4.6) ≈ 0.99/0.01, así que ±10 ya es \"seguro\".",
    ],
    ("L7", 21): [
        "OR: pesos (−10, 20, 20).",
        "Basta con un 1 para llegar a +10.",
        "Cambiar el sesgo cambia la compuerta: −30 = AND, −10 = OR.",
    ],
    ("L7", 22): [
        "NOT: pesos (10, −20).  x = 0 → g(10) ≈ 1;  x = 1 → g(−10) ≈ 0.",
        "(NOT x₁) AND (NOT x₂): p. ej. (10, −20, −20).",
        "NAND: (30, −20, −20).",
    ],
    ("L7", 25): [
        "K clases → K neuronas de salida.",
        "y se codifica one-hot: [1, 0, 0, 0], [0, 1, 0, 0] …  Clasificación binaria: 1 salida.",
        "L = número de capas; s_l = unidades en la capa l (sin contar el sesgo).",
    ],
    ("L7", 26): [
        "Otras funciones de activación.",
        "ReLU = max(0, x): simple y evita el gradiente que desaparece (la más usada).",
        "tanh en (−1, 1); sigmoide en (0, 1), se satura.",
        "Leaky ReLU (aquí con pendiente 0.1), ELU, Maxout.",
    ],
    ("L7", 31): [
        "XOR y XNOR no son linealmente separables.",
        "Una sola neurona (perceptrón) no puede: ninguna recta separa las clases.",
        "Con una capa oculta sí: XNOR = OR(AND(x₁, x₂), (NOT x₁) AND (NOT x₂)).",
    ],
    ("L7", 41): [
        "Costo de la red para clasificación: el de la logística sumado sobre las K salidas.",
        "Regularización: suma de todos los pesos al cuadrado, sin los del sesgo.",
    ],
    ("L7", 42): [
        "Costo de la red para regresión: MSE sumado sobre las salidas + regularización.",
        "! En la regresión lineal, la suma de regularización va de j = 1 a n (la diapositiva dice i hasta m).",
    ],
    ("L7", 45): [
        "Forward pass vectorizado de 4 capas.",
        "z⁽ˡ⁺¹⁾ = Θ⁽ˡ⁾a⁽ˡ⁾;  a⁽ˡ⁺¹⁾ = g(z⁽ˡ⁺¹⁾); agregar a₀ = 1 en cada capa oculta.",
        "La salida es a⁽ᴸ⁾ = h(x).",
    ],
    ("L7", 49): [
        "Regla de la cadena en la última capa.",
        "δ⁽⁴⁾ = (a − y)·a(1 − a)  (con J = ½Σ(a − y)²).",
        "∂J/∂Θ = δ·a_anterior → ΔΘ = −α·δ·a_anterior.",
        "Tres factores: el error, la derivada de la sigmoide y la activación que entra.",
    ],
    ("L7", 51): [
        "El algoritmo de backpropagation.",
        "1) Forward para obtener todas las a.  2) δ de salida.  3) δ hacia atrás: δ⁽ˡ⁾ = (Θ⁽ˡ⁾ᵀδ⁽ˡ⁺¹⁾)·a(1 − a).",
        "4) Gradiente = δ⁽ˡ⁺¹⁾·a⁽ˡ⁾.  5) Actualizar todos los pesos a la vez.",
        "No hay δ para la capa de entrada.",
    ],
    ("L7", 54): [
        "Red del ejemplo de mattmazur (es la Sample 20).",
        "Entradas 0.05 y 0.10; objetivos 0.01 y 0.99.",
        "w1–w4 van a la capa oculta (b1 = 0.35); w5–w8 a la salida (b2 = 0.60).",
        "Sigmoide en todas las neuronas; error ½Σ(objetivo − salida)².",
    ],
    ("L7", 56): [
        "Forward del ejemplo (es la Sample 21).",
        "! z_h1 = 0.15·0.05 + 0.20·0.10 + 0.35 = 0.3775 (no 0.3375); a_h1 = 0.5933 sí está bien.",
        "a_h2 = 0.5969; salidas 0.7514 y 0.7729.",
    ],
    ("L7", 58): [
        "Backprop en la capa de salida (es la Sample 22).",
        "δ_o1 = (0.7514 − 0.01)·0.7514·(1 − 0.7514) = 0.1385.",
        "∂J/∂w5 = δ_o1·a_h1 = 0.1385·0.5933 = 0.0822.",
        "= Con α = 0.5: w5 = 0.40 − 0.5·0.0822 = 0.3589.  J total = 0.2984.",
    ],
    ("L7", 59): [
        "Backprop en la capa oculta (es la Sample 23).",
        "δ_h1 = (δ_o1·w5 + δ_o2·w7)·a_h1(1 − a_h1) = (0.1385·0.40 − 0.0381·0.50)·0.2413 = 0.0088.",
        "∂J/∂w1 = δ_h1·0.05 = 0.00044.",
        "Se usan los pesos w5 y w7 viejos, antes de actualizarlos.",
    ],
    ("L7", 62): [
        "Gradient checking.",
        "Cada derivada se aproxima con [J(θ + ε) − J(θ − ε)]/(2ε), con ε ≈ 10⁻⁴.",
        "Debe dar casi lo mismo que backprop. Es muy lento: se apaga antes de entrenar.",
    ],
    ("L7", 65): [
        "Inicializar todo en cero no sirve.",
        "Todas las unidades ocultas calculan lo mismo y reciben el mismo gradiente → siguen idénticas (simetría).",
    ],
    ("L7", 66): [
        "La inicialización aleatoria rompe la simetría.",
        "Cada peso al azar en [−ε, ε]: así cada unidad aprende un rasgo distinto.",
    ],
    ("L7", 69): [
        "Receta para entrenar una red.",
        "1) Pesos aleatorios.  2) Forward.  3) Costo J.  4) Backprop.  5) Gradient checking y apagarlo.  6) GD u optimizador avanzado.",
        "J de una red no es convexa: puede quedar en un óptimo local.",
    ],

    # ---------------- Lecture 8: CNN ----------------
    ("L8", 8): [
        "Correlación frente a convolución.",
        "Correlación: la máscara se aplica tal cual, Σ w(i, j)·f(m + i, n + j).",
        "Convolución: la máscara girada 180°, f(m − i, n − j).",
        "Si la máscara es simétrica, dan lo mismo.",
    ],
    ("L8", 9): [
        "Correlación a mano (es la Sample 24).",
        "Se pone la máscara sobre cada ventana 3×3, se multiplica elemento a elemento y se suma.",
        "Primera ventana: 1·1 + 2·2 + 3·3 + 5·4 + 4·5 + 3·6 + 1·7 + 2·8 + 3·9 = 122.",
        "= Resultado (sin padding, 3×3): [122 137 152; 148 133 118; 122 137 152].",
        "! En la Sample 24 escribieron 138 a mano: es 137.",
    ],
    ("L8", 10): [
        "Convolución a mano = correlación con la máscara girada 180° (es la Sample 25).",
        "Máscara girada: [9 8 7; 6 5 4; 3 2 1].",
        "= Resultado: [118 133 148; 152 137 122; 118 133 148].",
    ],
    ("L8", 16): [
        "Las CNN hacen correlación, aunque se llame \"convolución\".",
        "Para la red da igual: los pesos se aprenden, y aprender la máscara girada es lo mismo.",
    ],
    ("L8", 17): [
        "Convolución frente a capa totalmente conectada.",
        "Conv: pocos pesos (los 9 de la máscara), compartidos en toda la imagen, y conexiones locales.",
        "FC: cada píxel conectado con cada neurona → muchísimos parámetros.",
    ],
    ("L8", 23): [
        "Gradiente que desaparece o explota.",
        "En backprop se multiplican muchas derivadas: si son < 1, el gradiente se achica exponencialmente y las primeras capas no aprenden; si son > 1, explota.",
        "La sigmoide (derivada ≤ 0.25) favorece que desaparezca.",
    ],
    ("L8", 25): [
        "Soluciones al gradiente que desaparece.",
        "ReLU (derivada 1 para x > 0), batch normalization y redes residuales (ResNet: atajos y = F(x) + x).",
    ],
    ("L8", 30): [
        "Stride = cuántos píxeles salta el filtro.",
        "Imagen 6×6 con filtro 3×3: stride 1 → salida 4×4; stride 2 → 2×2.",
    ],
    ("L8", 31): [
        "Mapa de características con stride 1: 16 valores (4×4).",
        "Los valores altos (3) marcan dónde aparece el patrón del filtro (la diagonal).",
    ],
    ("L8", 34): [
        "Tipos de padding.",
        "Valid: sin padding → la salida se achica.",
        "Same: se agregan ceros para que la salida tenga el mismo tamaño (con stride 1): P = (K − 1)/2 por lado (K = 3 → 1).",
    ],
    ("L8", 35): [
        "Fórmula del tamaño de salida (es la Sample 26).",
        "⌊(N + P_arriba + P_abajo − K)/S⌋ + 1, igual para el ancho. ⌊ ⌋ = redondear hacia abajo.",
        "! En la Sample 26, la fórmula del ancho dice \"Output width\" adentro: debe ser \"Input width\".",
    ],
    ("L8", 36): [
        "Quiz de tamaño de salida.",
        "5×6, filtro 3×3, stride 2, valid: alto ⌊(5 − 3)/2⌋ + 1 = 2; ancho ⌊(6 − 3)/2⌋ + 1 = 2.",
        "= 2×2.",
    ],
    ("L8", 37): [
        "Convolución con 3 canales (es la Sample 27).",
        "Un filtro tiene un kernel por canal (3×3×3).",
        "Se suman los tres resultados más el sesgo → un solo número por posición.",
        "Con \"same\" padding, el borde se rellena con ceros.",
    ],
    ("L8", 38): [
        "Resultado (es la Sample 28).",
        "Canal R: 308; G: −498; B: 164; sesgo: 1.",
        "= 308 − 498 + 164 + 1 = −25.",
        "Parámetros de esa capa: 3·3·3 + 1 = 28.",
    ],
    ("L8", 40): [
        "Pooling 2×2 con stride 2.",
        "= Max: [3 9; 10 5].  Promedio: [1.75 6; 5.25 2.75].",
        "No tiene parámetros que aprender y actúa en cada canal por separado.",
    ],
    ("L8", 41): [
        "Para qué sirve el pooling.",
        "Reduce alto y ancho a la mitad → menos cálculo y menos parámetros después.",
        "Submuestrear no cambia el objeto. El número de canales no cambia.",
    ],
    ("L8", 43): [
        "Flatten: el volumen final se aplana en un vector.",
        "Ese vector entra a capas totalmente conectadas (FC) y luego a softmax.",
    ],
    ("L8", 44): [
        "La CNN completa.",
        "[Conv → ReLU → Pool] repetido → Flatten → FC → softmax.",
        "Las primeras capas detectan bordes; las profundas, partes y objetos.",
    ],

    # ---------------- Lecture 9: k-means ----------------
    ("L9", 5): [
        "Quiz de aprendizaje no supervisado (es la Sample 29).",
        "= A, B y C son verdaderas.",
        "D es falsa: también hay detección de anomalías, PCA, GMM… Desconfía de \"only\".",
    ],
    ("L9", 20): [
        "Quiz de k-means (es la Sample 30). c⁽ⁱ⁾ = índice del centroide asignado a x⁽ⁱ⁾.",
        "= A, B y D.",
        "C es falsa (3 ≠ 5). D: tras converger, x⁽²⁾ está asignado a su centroide más cercano (k = 3).",
        "No se puede saber K; solo que hay al menos 5 clusters.",
    ],
    ("L9", 23): [
        "Costo de k-means (distorsión).",
        "J = (1/m)Σ‖x⁽ⁱ⁾ − μ_c⁽ⁱ⁾‖²: distancia media al cuadrado de cada punto a su centroide.",
        "Se minimiza sobre las asignaciones c y los centroides μ.",
    ],
    ("L9", 24): [
        "k-means minimiza J por bloques.",
        "Paso de asignación: fija μ y elige c (minimiza J sobre c).",
        "Paso de movimiento: fija c y pone μ = media (minimiza J sobre μ).",
        "Por eso J nunca sube entre iteraciones.",
    ],
    ("L9", 25): [
        "Quiz: J sube en algunas iteraciones (es la Sample 31).",
        "= D: hay un error en el código.",
        "k-means no tiene tasa de aprendizaje: la opción A es una trampa tomada de GD.",
    ],
    ("L9", 28): [
        "Inicialización recomendada.",
        "K < m. Se eligen K ejemplos distintos al azar y se ponen los centroides en ellos.",
    ],
    ("L9", 30): [
        "Cómo evitar óptimos locales.",
        "Correr k-means muchas veces (50–1000) con inicios aleatorios distintos y quedarse con el de menor J.",
        "Ayuda sobre todo con K pequeño (2–10).",
    ],
    ("L9", 31): [
        "Quiz de inicialización.",
        "= C: k índices distintos de 1 … m, y μ igual a esos ejemplos.",
        "A pone todos los centroides iguales; B elige índices de 1 … k (no de 1 … m); D (valores pequeños al azar) es la idea de las redes, no de k-means.",
    ],
    ("L9", 34): [
        "Método del codo.",
        "Se grafica J contra K; J baja siempre al aumentar K.",
        "Se elige K donde la curva deja de bajar rápido (el \"codo\"). A veces no hay codo claro.",
    ],
    ("L9", 35): [
        "Quiz: J(K = 5) mayor que J(K = 3) (es la Sample 32).",
        "= C: la corrida con K = 5 quedó en un óptimo local; hay que repetir con varias inicializaciones.",
        "El óptimo global de J no sube con K, pero una sola corrida sí puede quedar mal.",
    ],
    ("L9", 36): [
        "Elegir K según el uso posterior.",
        "Ej.: tallas de camisetas: 3 (S, M, L) o 5 tallas, según el negocio.",
        "Decide la métrica del objetivo final.",
    ],
    ("L9", 37): [
        "Ventajas y limitaciones de k-means.",
        "Simple y rápido.",
        "Supone clusters redondos y de tamaño parecido (solo usa distancias a la media). Sensible a la inicialización y a los outliers.",
    ],
    ("L9", 44): [
        "k-means frente a GMM.",
        "k-means: asignación dura, solo medias, clusters redondos.",
        "GMM: probabilidades (asignación blanda), medias y covarianzas → clusters elípticos.",
        "GMM entra solo como concepto (sin cálculos).",
    ],

    # ---------------- Lecture 10: PCA ----------------
    ("L10", 6): [
        "Quiz: qué devuelve la reducción de dimensión (es la Sample 33).",
        "= C: m ejemplos z⁽ⁱ⁾ ∈ ℝᵏ con k ≤ n.",
        "Se reduce el número de rasgos, no el número de ejemplos.",
        "! En la Sample 33, la opción C dice \"k examples\": debe ser \"m examples\".",
    ],
    ("L10", 10): [
        "Quiz: reducir para visualizar (es la Sample 34).",
        "= B y D: k ≤ n y, para graficar, k = 2 o 3.",
        "Es fácil marcar solo D: B también es verdadera.",
    ],
    ("L10", 14): [
        "PCA no es regresión lineal.",
        "Regresión: minimiza distancias verticales (predice y).",
        "PCA: minimiza distancias perpendiculares a la recta (error de proyección); no hay y y todos los rasgos se tratan igual.",
    ],
    ("L10", 16): [
        "Paso 1: preprocesar.",
        "Restar la media de cada rasgo (centrar). Si las escalas son distintas, también escalar.",
        "Sin centrar, C no es la covarianza y la dirección sale mal.",
    ],
    ("L10", 17): [
        "Pasos 2 y 3: covarianza y vectores propios.",
        "C = XᵀX/(m − 1), de tamaño n×n.",
        "Los vectores propios de C son las direcciones principales; los valores propios (S_ii), la varianza en cada dirección.",
        "! svd(C) los da de mayor a menor; eig los da de menor a mayor y el orden de salida es [U, S].",
    ],
    ("L10", 18): [
        "Pasos 4 a 6.",
        "U_reduce = las primeras k columnas de U (n×k).",
        "Z = X·U_reduce (m×k): los datos comprimidos.",
        "Reconstrucción: X_approx = Z·U_reduceᵀ (m×n).",
    ],
    ("L10", 23): [
        "Reconstrucción.",
        "z = U_reduceᵀx (un número si k = 1); x_approx = U_reduce·z cae sobre la recta.",
        "Se pierde la componente perpendicular.",
    ],
    ("L10", 24): [
        "PCA minimiza el error de proyección promedio: (1/m)Σ‖x⁽ⁱ⁾ − x_approx⁽ⁱ⁾‖².",
        "Equivale a maximizar la varianza de los datos proyectados.",
    ],
    ("L10", 26): [
        "PCA a mano con 6 puntos (es la Sample 35). La media ya es 0.",
        "C = XᵀX/5 = [[5.6, 3.6], [3.6, 2.4]]; traza 8, det 0.48.",
        "λ = (8 ± √61.08)/2 = 7.9395 y 0.0605.",
        "! La diapositiva dice 0.0604; el valor correcto es 0.0605.",
        "u₁ = (3.6, 7.9395 − 5.6) normalizado = (0.838, 0.545); z = 0.838x₁ + 0.545x₂ (p. ej., (3, 2) → 3.61).",
        "= Varianza retenida: 7.9395/8 = 99.2 %.",
    ],
    ("L10", 28): [
        "Elegir k.",
        "El menor k con (error de proyección promedio)/(variación total) ≤ 0.01.",
        "Es decir, que se retenga el 99 % de la varianza (a veces 95 %).",
    ],
    ("L10", 29): [
        "Cálculo práctico con S.",
        "1 − Σᵢ₌₁ᵏS_ii / Σᵢ₌₁ⁿS_ii ≤ 0.01.",
        "No hace falta reconstruir: bastan los valores propios.",
    ],
    ("L10", 30): [
        "Elegir el menor k con Σᵢ₌₁ᵏS_ii / Σᵢ₌₁ⁿS_ii ≥ 0.99.",
        "! El denominador va hasta n (no hasta m).",
    ],
    ("L10", 31): [
        "Quiz: PCA con k = n (es la Sample 36).",
        "= A, B y C.",
        "U_reduce = U (n×n); la reconstrucción es exacta; se retiene el 100 %.",
        "D es falsa: el cociente nunca pasa de 1. Ojo: Z ≠ X (Z está rotado); lo que es igual a X es la reconstrucción.",
    ],
    ("L10", 35): [
        "PCA no es la forma correcta de evitar el sobreajuste.",
        "Descarta información sin mirar y. Para eso se usa la regularización.",
    ],
    ("L10", 36): [
        "No usar PCA desde el principio.",
        "Primero se prueba con los datos originales; PCA solo si hay un motivo (memoria, velocidad o visualización).",
        "El mapeo x → z se ajusta solo con el training set y se aplica igual a dev y test.",
    ],

    # ---------------- Lecture 11: reinforcement learning ----------------
    ("L11", 9): [
        "Vocabulario de RL.",
        "Agente (quien decide), entorno, estado s, acción a, recompensa R.",
        "Episodio: desde el inicio hasta un estado terminal.",
        "MDP (S, A, P, R, γ): el siguiente estado depende solo del estado y la acción actuales. γ ∈ [0, 1] es el factor de descuento.",
    ],
    ("L11", 14): [
        "Retorno, política y valor.",
        "Retorno G_t = R_t + γR_(t+1) + γ²R_(t+2) + …: suma de recompensas descontadas.",
        "Política π: qué acción tomar en cada estado.",
        "Valor = retorno esperado siguiendo π; Q(s, a) = valor de hacer a en s. Se busca la política que maximiza el valor.",
    ],
    ("L11", 15): [
        "Ecuación de Bellman.",
        "Valor de hoy = recompensa inmediata + γ·valor del siguiente estado.",
        "Permite calcular el valor paso a paso, sin esperar al final del episodio.",
    ],
    ("L11", 17): [
        "Dos familias de métodos.",
        "Basados en modelo (planificación): se conoce el MDP (transiciones y recompensas).",
        "Sin modelo (RL propiamente dicho): el agente aprende interactuando. Q-learning es de este tipo.",
    ],
    ("L11", 21): [
        "Exploración frente a explotación: ε-greedy.",
        "Con probabilidad ε, acción al azar (explorar); con 1 − ε, la de mayor Q (explotar).",
        "ε suele bajar con el tiempo.",
        "! P(acción greedy) = 1 − ε + ε/|A|, porque el azar también puede elegirla.",
    ],
    ("L11", 22): [
        "Corregir la estimación con el error.",
        "Error = (R + γQ(s′, a′)) − Q(s, a);  Q := Q + α·error.",
        "! Q-learning usa max_a Q(s′, a) en el objetivo (diapositiva siguiente), no la acción que se tomará después.",
    ],
    ("L11", 23): [
        "Q-learning es off-policy.",
        "Actúa con ε-greedy, pero actualiza con la mejor acción del siguiente estado.",
        "Q(S, A) ← Q(S, A) + α[R + γ·max_a Q(S′, a) − Q(S, A)].",
        "α: cuánto pesa lo nuevo frente a lo viejo;  γ: cuánto vale el futuro.",
    ],
    ("L11", 24): [
        "Resumen del algoritmo.",
        "1) Inicializar la tabla Q (p. ej., en 0).  2) Elegir la acción con ε-greedy.  3) Observar R y el nuevo estado.  4) Actualizar Q.  5) Repetir hasta converger.",
    ],
    ("L11", 25): [
        "Ejemplo de las habitaciones (es la Sample 37).",
        "Estados: habitaciones A–F; acciones: pasar a una habitación conectada.",
        "Recompensa 100 al entrar a F (la meta) y 0 en las demás; \"−\" = no hay puerta.",
    ],
    ("L11", 26): [
        "Primera actualización (es la Sample 38).",
        "α = 1, γ = 0.8 → Q(s, a) = R + 0.8·max Q(s′, ·).",
        "= Q(B, F) = 100 + 0.8·0 = 100.",
    ],
    ("L11", 27): [
        "Segunda actualización (es la Sample 39).",
        "= Q(D, B) = 0 + 0.8·max(Q(B, D), Q(B, F)) = 0.8·100 = 80.",
        "Así el valor de la meta se propaga hacia atrás.",
    ],
    ("L11", 29): [
        "Tabla convergida y normalizada (es la Sample 41).",
        "Normalizar = dividir por el máximo (500) y multiplicar por 100.",
        "Camino óptimo: en cada estado, seguir la acción de mayor Q.",
        "! Desde C empatan C→D→B→F y C→D→E→F.",
        "! 500/400/320/256 suponen que F no es terminal (lazo F→F con 100); si F es terminal: 100/80/64/51.2.",
    ],
    ("L11", 32): [
        "DQN reemplaza la tabla Q por una red neuronal Q(s, a; θ).",
        "Experience replay: se guardan transiciones y se entrena con lotes al azar.",
        "El objetivo R + γ·max Q lo calcula una red objetivo que se copia cada T pasos.",
    ],
    ("L11", 33): [
        "¿Para qué la red objetivo?",
        "Si el objetivo usara la misma red que se entrena, cambiaría en cada paso (perseguir un blanco que se mueve).",
        "Con la red objetivo fija, el entrenamiento es más estable.",
    ],

    # ---------------- Lecture 12: LLMs ----------------
    ("L12", 10): [
        "Cómo se entrena un LLM.",
        "Preentrenamiento: predecir el siguiente token con muchísimo texto.",
        "Post-entrenamiento (SFT, RLHF, RL con respuestas verificables): aporta la mayor parte del comportamiento útil.",
        "Mixture-of-experts: solo una parte del modelo se activa para cada token.",
    ],
    ("L12", 13): [
        "Tecnologías clave de los LLM.",
        "Transformer y self-attention: relaciona directamente cualquier par de posiciones.",
        "In-context learning: aprende la tarea desde el prompt, sin cambiar los pesos.",
        "RLHF: alinear con preferencias humanas. Uso de herramientas (MCP), razonamiento en la inferencia, ingeniería de contexto.",
    ],
    ("L12", 71): [
        "Resumen.",
        "Agente = LLM + herramientas + un ciclo + una evaluación. El ciclo es fácil; evaluar es lo difícil.",
        "MCP estandariza la conexión con herramientas; los skills empaquetan procedimientos; el harness es todo lo que rodea al modelo.",
    ],
}

# Slides whose axes are blank: a small drawing is added under the note.
PLOTS = {
    ("L5", 41): "high_bias",
    ("L5", 42): "high_variance",
    ("L6", 10): "hinge",
    ("L9", 34): "elbow",
}
