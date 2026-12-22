# Plan: aplicación web de estudio para el examen final de Machine Learning for Engineers

CIV E 779 Machine Learning for Engineers, Fall 2026, Dr. Qipei (Gavin) Mei y Yuezhen Gao (University of Alberta).

Este archivo es la **fuente de verdad** del proyecto. Guarda el contexto, las decisiones y el avance. En cada sesión nueva se lee primero §0 (estado) y §15 (registro). Al terminar cada tarea se actualizan los dos.

Modelo: la app de Structural Reliability ([`../../structural-reliability/final-exam-preparation/PLAN.md`](../../structural-reliability/final-exam-preparation/PLAN.md)). Se reutiliza su código y su ciclo adaptativo. Lo nuevo de este plan es el **sistema para generar ejercicios variados** (§11), porque aquí el examen es objetivo (selección y cálculo corto) y el riesgo es practicar siempre lo mismo con otros números.

---

## 0. Estado actual y próximo paso

**Examen final (confirmado por correo): martes 22 de diciembre de 2026, 5:30 PM, NRE 1-001, 2.5 h. Apuntes del curso abiertos; calculadora programable o no.** Quedan ≈3 días. Por eso el desarrollo va en un **sprint de examen** (§13).

| Fase | Contenido | Estado |
|---|---|---|
| F0 | Análisis de todo el material (7 informes) y este plan | ✅ hecho (19-dic) |
| P | **Paquete impreso** para el examen con apuntes abiertos (§10.5) | ✅ hecho (19-dic) |
| F1 | MVP: app copiada y adaptada de la de Reliability, repo privado, **Set 001 (diagnóstico)**, gimnasio de cálculo | ✅ hecho (19–20 dic) |
| F2 | Estudio: 12 módulos, 11 widgets, trampas, banco rápido, nomenclatura, día del examen | ✅ hecho (20 dic) |
| F3 | Ciclo 1: diagnóstico del Set 001 → Set 002 dirigido | ⏳ espera que el usuario resuelva el Set 001 |
| F4 | Simulacro (`sim-001`) + ciclo 2 → Set 003 de confirmación | ⏳ |

**Próximo paso:** el usuario agrega `machine-learning-exam-data` a su token fine-grained (Contents: Read and write), lo pega en Ajustes y resuelve el **Set 001** en modo examen. Después: `git -C data pull`, `python tools/analyze.py set-001`, diagnóstico `diag-001.md` y Set 002.

**App publicada:** https://25adiaz-apps.github.io/phd-civil-ualberta/machine-learning/final-exam-preparation/app/

### Pendientes del usuario: temas que no encontró en la app (21-dic)

1. [ ] **Cómo se entrena** la regresión logística uno contra todos y cómo se entrena softmax. Hoy M2 §7 solo dice qué son y cómo predicen. Falta:
   - **Uno contra todos:** reetiquetar y = 1 si la clase es i y 0 si no; entrenar cada uno de los K clasificadores con el costo y el GD de la logística binaria; predecir con el mayor h.
   - **Softmax:** costo de entropía cruzada multiclase, gradiente (P_k − 1{y = k})·x, actualización simultánea de todos los θ_k.
   - Un ejemplo a mano de cada uno.

---

## 1. Objetivo

La misma app que en Reliability (GitHub Pages, PC e iPad, PWA sin conexión), con dos secciones:

1. **Estudio:** los conceptos del curso por tema, con la notación de los profesores (Andrew Ng). Cada concepto dice qué es, cuándo se aplica, cuándo no y qué trampa suelen poner. Interactiva (tarjetas, widgets, "predice y verifica").
2. **Ejercicios con ciclo adaptativo:** Claude genera sets desde VS Code → el usuario los resuelve en la app → las respuestas se guardan en GitHub → Claude diagnostica y genera el set siguiente contra las debilidades.

Novedades respecto a Reliability:
- **Gimnasio de cálculo** (§10.3): ejercicios mecánicos con números generados en la app (convolución, salida de capa, forward pass, softmax, Q-learning, PCA 2×2…), para ganar velocidad sin depender de Claude.
- **Generador de variedad** (§11): los sets de Claude no repiten la plantilla de lo ya visto; cambian la operación mental, el formato, la representación y el contexto.

---

## 2. Fuentes analizadas

| Fuente | Ubicación | Notas |
|---|---|---|
| 11 sesiones (diapositivas + transcripciones Otter.ai + notas automáticas) | `files/sessions.zip` | Las carpetas llevan los temas del **sílabo**, que no coinciden con lo que se dio (§2.2). S11 no tiene transcripción. |
| Tareas 1–6 | `files/assigments/` | Leídas completas, con los quizzes de 10 preguntas de A2–A6. |
| **Final Exam – Sample Questions** (46 diapositivas) | `files/final-exam-sample-questions/` | Leído como imagen, con las respuestas en rojo y las anotaciones a mano. Es la mejor señal del examen. |
| Trabajos entregados del usuario (A3–A6) | `../assignment-3…6/` | Solo lectura, para el diagnóstico inicial (§5). A1 y A2 no están en el repo. |
| **Informes de análisis** | `source-analysis/` | Siete informes (≈530 KB): temas reales con páginas, notación, citas con minuto, quizzes de clase con la explicación del profesor, ejemplos verificados en Python, conceptos y trampas, fórmulas, preguntas de estudiantes, **≈230 ideas de preguntas nuevas** y erratas. **Son la base del contenido y de los ejercicios.** |

Informes:
- `sessions-01-02.md`, `sessions-03-04.md`, `sessions-05-06.md`, `sessions-07-08.md`, `sessions-09-10.md`, `session-11.md`: uno por bloque de sesiones.
- `assignments-and-samples.md`: el examen de ejemplo diapositiva por diapositiva, las preguntas conceptuales y los 50 ítems de quiz de las tareas con respuesta, el análisis de estilo (§4 del informe) y la matriz tema × formato (§5 del informe).

Las notas de `estudio/` dentro del zip son automáticas y tienen errores (cada informe los lista en su Apéndice B). **No usarlas como fuente.**

### 2.1 Cómo re-extraer el material

El mismo script de Reliability (§2.1 de su plan), cambiando la ruta: `files/sessions.zip`. Hay que corregir la codificación de los nombres (cp437 → utf-8). Extraer siempre en el scratchpad, no en el repo.

### 2.2 Sesiones reales (lo que se dio en cada fecha)

| Sesión | Fecha | Quién | Temas reales | Diapositivas |
|---|---|---|---|---|
| S01 | 04-sep | Mei | Logística del curso; IA vs ML vs DL; supervisado, no supervisado y por refuerzo; aplicaciones en ingeniería civil; Python, NumPy, Matplotlib | L1 |
| S02 | 11-sep | Mei | Repaso de álgebra lineal (rango, inversa, determinante, definida positiva); regresión lineal, función de costo, mínimos cuadrados, **ecuación normal**, **descenso de gradiente** (ejemplo a mano), tasa de aprendizaje, convergencia, batch/estocástico/mini-batch, pérdida vs métrica | L2, L3 p.1–53 |
| S03 | 18-sep | Mei → Gao | Regresión multivariable, ecuación normal vs GD, **escalado de variables**, variables polinómicas; **regresión logística**: sigmoide, frontera de decisión, por qué no MSE, entropía cruzada. 4 presentaciones de estudiantes | L3 p.54–72, L4 p.1–18 |
| S04 | 25-sep | Gao | GD para logística, optimizadores avanzados, **uno contra todos vs softmax**, sobreajuste, **regularización**, proceso de ML en 5 pasos, división train/test. 4 presentaciones | L4 p.19–45, L5 p.1–13 |
| S05 | 02-oct | Gao | Train/dev/test, hold-out vs k-fold vs LOOCV, métrica vs costo, precisión/recall/F1, error objetivo, **sesgo/varianza** (clasificador de tipo de puente), elección de grado d y de λ, **curvas de aprendizaje**, remedios | L5 p.11–44 |
| S06 | 09-oct | Gao | **SVM**: costo hinge, C = 1/λ, margen grande, proyecciones ‖θ‖·p, SVM a mano con 3 puntos, margen duro vs blando, **kernel gaussiano** y landmarks, efecto de C y σ², elección por validación cruzada, SVM vs logística vs NN | L6 |
| S07 | 16-oct | Mei | **Redes neuronales**: neurona, arquitectura y dimensiones de Θ, **forward pass a mano**, compuertas lógicas (AND, OR, NOT, XNOR), multiclase, función de costo, **backpropagation** (ejemplo de mattmazur), gradient checking, inicialización aleatoria | L7 |
| S08 | 23-oct | Mei | **Deep learning y CNN**: correlación cruzada vs convolución, filtros clásicos, padding, stride, **tamaño de salida**, convolución de 3 canales con sesgo, pooling, VGG16, explosión de parámetros FC vs CNN, gradiente que se desvanece, ejemplo PyTorch MNIST | L8 |
| S09 | 30-oct | Gao | No supervisado; **k-means** (notación c⁽ⁱ⁾, μ_k, costo J, inicialización, elección de K); GMM/EM (sin cálculos); inicio de PCA. **Aviso del formato del examen** (§3) | L9, L10 p.1–10 |
| S10 | 06-nov | Gao | **PCA** completo (algoritmo en 6 pasos, ejemplo a mano con 6 puntos, varianza retenida, reconstrucción, mal uso); introducción a **RL** (agente, entorno, estado, acción, recompensa) | L10 p.10–36, L11 p.1–11 |
| S11 | 20-nov | (¿Gao?) | (sin transcripción) RL: retorno con descuento, política, Bellman, ε-greedy, **Q-learning** (ejemplo de las habitaciones A–F), Deep Q Network; **LLMs y agentes** (transformers, atención, RLHF, flujos agénticos, MCP, ingeniería de contexto) | L11 p.11–33, L12 |

No se dieron (aunque estén en el sílabo o en las notas automáticas): análisis de errores, clases desbalanceadas a fondo, métricas satisfacientes vs optimizantes, dropout, aumento de datos, early stopping, campo receptivo, cálculos de GMM. Quedan como contexto (★), no como prioridad.

---

## 3. Lo que se sabe del examen final

| Aspecto | Lo que se sabe | Fuente |
|---|---|---|
| Peso | **30%** de la nota. No hubo parcial. | S01 |
| Fecha | **Martes 22-dic, 5:30 PM, NRE 1-001, 2.5 h** | Correo de los profesores |
| Tipo | "**objective**": "single choice and multiple choice, and we will notify you" (se indicará cuándo hay varias respuestas correctas) | S09 ≈32:09–33:00 |
| Parecido | "**something similar, but it won't be the same question we had on the slides**" | S09 ≈32:48 |
| Ejemplos oficiales | Deck de 46 diapositivas: ≈55% **cálculo a mano**, ≈36% selección (V/F con "why", simple, "check all that apply", elegir figura), ≈9% diagnóstico sesgo/varianza | `assignments-and-samples.md` §0 |
| Temas del deck | Supervisado clásico 35% · NN/DL 32.5% · No supervisado 20% · RL 12.5% · **LLMs 0%** · métricas 0% · GD solo 0% | idem §0.1 |
| Fuera de examen (dicho) | Derivación del gradiente de la logística ("we won't include it in the final"); cálculos de GMM ("we won't have kind of calculation for this part"); diapositivas de SVD ("not mandatory"); representación de imágenes ("not a computer vision class") | S04; S09 ≈1:47; S10a ≈26:51; S08 |
| RL | Nivel introductorio ("some basic things") | S10b |
| Calculadora | **Programable o no programable** | Correo de los profesores |
| Material permitido | **Solo apuntes del curso impresos (todos o una selección) con anotaciones propias**; las preguntas de ejemplo con soluciones escritas; un cuaderno a mano (lo revisan antes). Ningún otro impreso ni dispositivo electrónico. | Correos de los profesores (Ed) |
| Clases | La última fue S11 (20-nov), sin transcripción porque el usuario no asistió. No hubo más información del examen. | Usuario, 19-dic |

**Lo más probable:** un examen como el deck de ejemplo: las mismas **plantillas de cálculo** con números o contextos nuevos, más preguntas conceptuales al estilo de los quizzes de Andrew Ng (Coursera), varias del tipo "check all that apply". El orden de prioridad sale del deck: SVM, CNN, Q-learning, forward/backprop, k-means y PCA pesan más que LLMs y métricas.

---

## 4. Análisis del estilo de evaluación de los profesores

Detalle completo en `assignments-and-samples.md` §4–5.

### 4.1 De dónde salen las preguntas

- **Conceptuales:** casi literales de los **quizzes de Andrew Ng** (Coursera *Machine Learning*): diapositivas 6, 11, 12, 15, 29–34 y 36 del deck. Frases típicas: "Suppose you…", "Which of the following statements are true? Check all that apply", "What can you conclude?", "In a typical setting…", "(This is not useful in practice but is a good thought exercise.)".
- **Numéricas:** ejemplos de tutoriales públicos (mattmazur para backprop, UNR para convolución, Stanford IR book para SVM, el tutorial de las habitaciones para Q-learning, un ítem de estadística A-level para la ecuación normal).
- **Quizzes de las tareas:** otro registro, más genérico ("Which of the following best describes…", "Which statement is NOT true"), con algunos ítems ambiguos.
- **Diagnóstico con contexto civil:** "bridge type classifier" (sesgo/varianza), resistencia del concreto (A4), precios de casas (A2, A3).

Consecuencia: el pool de Ng tiene más preguntas que las vistas. Los sets de la app incluyen preguntas **del mismo tipo que las de Ng no vistas en clase**, redactadas de nuevo.

### 4.2 Recursos que repiten

| Recurso | Ejemplos reales |
|---|---|
| Ítems "NOT / FALSE" | A3 Q5–Q6, A6 Q1, Q5 |
| "Check all that apply" | Deck 29, 30, 34, 36; A2 Q5 |
| **Caso extremo** (experimento mental) | λ = 10¹⁰; k = n; pesos en cero; C muy grande; α demasiado grande; log 0 |
| **Diagnóstico por síntomas** | Errores train/dev vs objetivo; forma de J vs iteraciones; J mayor con k = 5 que con k = 3; "más datos no ayuda" |
| **Figura** | Elegir la frontera de decisión; proyecciones sobre θ; landmarks; curva de costo; grafo de estados |
| Equivalencia algebraica | C ↔ λ |
| **Leer notación** | (x⁽⁵⁾, y⁽⁵⁾); c⁽ⁱ⁾; z⁽ⁱ⁾ ∈ ℝᵏ con m ejemplos |
| **Cálculo encadenado** | Forward → backward → actualización de w; Q(B,F) → Q(D,B) |

### 4.3 Tipos de distractor (para construir opciones falsas creíbles)

1. Espejo o signo cambiado (lado equivocado de la frontera; C = −λ; k > n).
2. Palabras absolutas ("can't hurt", "only", "always", "impossible", "perfect separation").
3. Concepto importado de otro algoritmo ("learning rate too large" en k-means; "reduce channels" en pooling).
4. Conjunto equivocado (elegir con train o con test, en vez de validación).
5. Conclusión que se pasa ("the correct number of clusters is k = 3").
6. Verdad a medias (PCA "minimiza el MSE"; el kernel gaussiano como "suma de diferencias al cuadrado").
7. Valor imposible (varianza retenida > 1; probabilidad > 1).
8. Valores numéricos vecinos por errores de ±1 o de factor 2 (1/4, 1/2, 1, 2; 6×6, 5×5, 4×4).
9. Relación monótona invertida (C grande → margen ancho; ε baja → más exploración).
10. Roles cambiados (lineal para clasificar; la política asigna recompensas a estados).

Cada opción falsa de los sets de la app lleva **el concepto erróneo que representa**. Así una respuesta incorrecta dice qué falló, no solo que falló.

### 4.4 Lo que el deck deja vacío (y es plausible)

La matriz tema × formato (`assignments-and-samples.md` §5) muestra huecos claros:
- "Check all that apply" fuera de no supervisado (SVM, NN, CNN, RL, regularización).
- V/F + "why" (solo hay uno).
- Cálculos de: una iteración de GD, una iteración de k-means, costo regularizado, métricas (R², precisión/recall/F1), Q-learning con α < 1 o retorno con descuento, pooling, número de parámetros, valor del kernel gaussiano.
- Figuras de: curvas de aprendizaje, J vs iteraciones para distintos α, SVM con distinto C, codo de k-means, dirección de PCA.
- Diagnóstico de curvas de entrenamiento de NN y de recompensa en RL.
- Casos extremos en CNN (stride > kernel, conv 1×1), RL (γ = 0, ε = 0 o 1), k-means (K = m), softmax (todos los z iguales → 1/K).
- LLMs: fila vacía; solo preguntas conceptuales.

---

## 5. Diagnóstico inicial: las tareas del usuario

El detalle es privado: `data/diagnostics/diag-000-assignments.md`.

- **Quizzes A3–A6: 40/40.** No hay debilidad de memoria en selección de modelos, SVM, NN/CNN, k-means/PCA ni RL.
- **Debilidades en las respuestas escritas:**
  1. Sesgo/varianza sin comparar con el **error objetivo** (el deck exige: sesgo = error de entrenamiento vs objetivo; varianza = brecha dev − train).
  2. Justificación de la métrica elegida (RMSE) y lectura de resultados train/CV/test.
  3. Definiciones imprecisas de α y γ en Q-learning; análisis de hiperparámetros solo cualitativo.
- **Sin evidencia sobre cálculo a mano**, que es ≈55% del formato: todas las tareas se resolvieron con código. **Es el mayor riesgo y lo primero que mide el Set 001.**

---

## 6. Catálogo de trampas (lo que los profesores repiten o lo que el formato castiga)

Cada una tiene ficha en la página "Trampas" de la app y al menos un ejercicio. Fuente: §6 de cada informe.

**Regresión y optimización**
1. El costo cuadrático de la regresión lineal es **convexo**: no hay mínimos locales (deck 2; S02 ≈2:01).
2. Actualizar θ₀ y θ₁ **simultáneamente**.
3. α grande → oscila o diverge; α pequeño → lento. Si J sube con las iteraciones, bajar α.
4. Ecuación normal: sin α ni iteraciones, pero cara si n es grande y no sirve si XᵀX es singular. **No olvidar la columna de unos** (x₀ = 1).
5. El escalado de variables acelera GD; no hace falta con la ecuación normal.
6. **El costo no es la métrica** (S02, S05).

**Logística y multiclase**
7. MSE con la sigmoide da un costo **no convexo**; por eso se usa entropía cruzada. log = **logaritmo natural**.
8. h_θ(x) ≥ 0.5 ⇔ θᵀx ≥ 0: la frontera es θᵀx = 0, y hay que ver **de qué lado** queda y = 1.
9. Uno contra todos: K clasificadores y las salidas **no suman 1**; softmax sí suma 1.

**Regularización**
10. λ enorme → **subajusta incluso el entrenamiento** (θ_j → 0, queda h ≈ θ₀) (deck 6).
11. **θ₀ no se regulariza** (la suma empieza en j = 1), pero sí se actualiza.
12. PCA no es el remedio para el sobreajuste: lo es la regularización (S10).

**Sesgo/varianza y selección de modelos**
13. Elegir hiperparámetros con **validación**, nunca con test ni con train (deck 15).
14. Sesgo alto: más datos **no ayuda**; varianza alta: más datos sí ayuda.
15. Siempre juzgar contra el **error objetivo** (bridge classifier: 15/16 → sesgo; 6/16 → varianza; 15/30 → ambos).
16. Remedios: sesgo → más variables, polinomios, menos λ, modelo más grande; varianza → más datos, menos variables, más λ.

**SVM**
17. **C = 1/λ**: C grande ≈ λ pequeño → margen estrecho, sensible a atípicos (varianza); C pequeño → más sesgo.
18. σ² grande → kernel suave, más sesgo; σ² pequeño → más varianza.
19. θ es **perpendicular** a la frontera; ‖θ‖ = 1/p con el vector de soporte (deck 12).
20. Kernel gaussiano: **escalar las variables**. "SVM no requiere escalado" es falso (A3 Q6).
21. Quitar un vector de soporte puede mover la frontera; quitar otro punto no.

**Redes neuronales y CNN**
22. Sin activación no lineal, varias capas equivalen a una lineal.
23. **Inicializar todo en cero** → simetría: todas las neuronas aprenden lo mismo.
24. Gradient checking solo para **verificar** backprop, y apagarlo después (es lento).
25. XOR/XNOR no se resuelven con una neurona: hace falta capa oculta.
26. "**A CNN actually does cross-correlation**": la convolución voltea el kernel; la correlación no (S08).
27. Tamaño de salida: ⌊(n + p_arriba + p_abajo − k)/s⌋ + 1; 'same' conserva el tamaño; 'valid' no agrega relleno.
28. Varios canales de entrada: se **suman** los canales y se agrega **un** sesgo por filtro.
29. Max pooling reduce el alto y el ancho, **no** los canales, y no tiene parámetros.

**No supervisado**
30. En k-means el costo J **nunca sube** entre iteraciones; si sube, hay un error de código (deck 31).
31. J con K mayor no puede ser mucho peor salvo **mínimo local**: reiniciar varias veces (deck 32).
32. k-means asume grupos más o menos esféricos; K depende del uso final.
33. PCA ≠ regresión lineal: error ortogonal vs error vertical; PCA no usa etiquetas.
34. PCA: **normalizar la media y escalar** antes; ajustar **solo con train** y aplicar el mismo mapeo a val y test.
35. z⁽ⁱ⁾ ∈ ℝᵏ: siguen siendo **m** ejemplos, con k ≤ n (deck 33). Con k = n se recupera x exactamente y la varianza retenida es 100% (deck 36).
36. Ordenar los valores propios de mayor a menor.

**Refuerzo**
37. La recompensa se **maximiza** (retorno acumulado); no es un error que se minimiza.
38. ε-greedy: con probabilidad ε explora; al bajar ε, **explota** más.
39. Q-learning es **model-free** y off-policy; max_a Q(s′, a) es el mejor valor del **estado siguiente**.
40. γ cerca de 0 → miope; γ → 1 sin estado terminal → valores que crecen sin límite.

**Formato del examen**
41. Leer si dice "check all that apply" o una sola respuesta; subrayar **NOT**.
42. Mostrar los pasos del cálculo: las cadenas (forward → backward, Q(B,F) → Q(D,B)) dan crédito parcial.

---

## 7. Mapa de estudio (módulos)

Prioridad para el final: ★★★ muy probable (está en el deck) · ★★ probable · ★ contexto. Cada módulo tiene, como en Reliability: "En 30 segundos", tarjetas (**Qué es · Cuándo aplica · Cuándo NO · Trampa · Lo que dijo el profesor**), "Fórmulas para USAR", "**Cálculo a mano paso a paso**" (nuevo), widgets, "predice y verifica" y enlace a los ejercicios.

**M0. Mapa del curso y estrategia** ★★★
- Tipos de aprendizaje; qué algoritmo resuelve qué problema; árbol "¿qué método uso?" (n, m, lineal o no, etiquetas o no).
- Formato del examen y estrategia (§13.1).

**M1. Regresión lineal y descenso de gradiente** ★★★
- Hipótesis, J(θ), ecuación normal, GD (simultáneo, α, convergencia), batch/SGD/mini-batch, escalado, polinomios, pérdida vs métrica (R², RMSE, MAE).
- Repaso mínimo de álgebra lineal (inversa 2×2, rango, definida positiva).
- Widgets: GD en 1D/2D con α ajustable; ecuación normal 2×2.

**M2. Regresión logística y multiclase** ★★★
- Sigmoide, frontera lineal y no lineal, entropía cruzada (valores en h = 0, 1, 0.8), GD, uno contra todos, softmax.
- Widgets: frontera de decisión con θ ajustable; costo vs h.

**M3. Sobreajuste y regularización** ★★★
- Sub/sobreajuste, J regularizado (lineal y logística), efecto de λ, θ₀ sin regularizar.
- Widget: ajuste polinómico con grado y λ.

**M4. Selección de modelos, sesgo/varianza y métricas** ★★★
- Train/dev/test, validación cruzada (hold-out, k-fold, LOOCV), elección de d y λ, **curvas de aprendizaje**, error objetivo, diagnóstico y remedios, precisión/recall/F1, métrica única.
- Widgets: **diagnosticador sesgo/varianza** (errores → diagnóstico); curvas de aprendizaje.

**M5. SVM y kernels** ★★★
- Costo hinge, C = 1/λ, margen grande, proyecciones, SVM a mano con 2–3 puntos, margen duro/blando, kernel gaussiano y landmarks, efecto de C y σ², SVM vs logística vs NN.
- Widgets: **margen y C**; kernel gaussiano con σ².

**M6. Redes neuronales** ★★★
- Neurona, dimensiones de Θ⁽ʲ⁾ (s_{j+1} × (s_j + 1)), **forward pass**, compuertas lógicas, multiclase, costo, **backprop** (δ de salida y oculta, ∂J/∂w, actualización), gradient checking, inicialización, conteo de parámetros, activaciones.
- Widgets: **calculadora de forward/backward paso a paso**; compuertas lógicas.

**M7. Deep learning y CNN** ★★★
- Correlación vs convolución, padding, stride, **tamaño de salida**, multicanal con sesgo, pooling, parámetros de una capa conv, por qué CNN y no FC, gradiente que se desvanece, VGG16.
- Widgets: **ventana deslizante** (correlación/convolución con el kernel volteado); calculadora de tamaño de salida.

**M8. Clustering** ★★★
- k-means (asignar → mover), notación c⁽ⁱ⁾ y μ_k, J monótono, inicialización y reinicios, elección de K (codo, propósito), limitaciones; GMM/EM solo la idea.
- Widget: **k-means paso a paso**.

**M9. PCA** ★★★
- Motivación, preprocesamiento, covarianza, vectores y valores propios, U_reduce, z = U_reduceᵀx, reconstrucción, elección de k (99%), k = n, mal uso.
- Widgets: **proyección 2D**; varianza retenida.

**M10. Aprendizaje por refuerzo y Q-learning** ★★★
- Agente, entorno, estado, acción, recompensa, política, retorno con descuento, Bellman, model-free, ε-greedy, **actualización de Q** (α = 1 y α < 1), ejemplo de las habitaciones, Q-table convergida y camino óptimo (empate C→D→B→F y C→D→E→F), DQN.
- Widget: **Q-learning en el grafo de habitaciones**, paso a paso.

**M11. LLMs y agentes** ★
- Transformer y atención (idea), entrenamiento por predicción de la siguiente palabra, aprendizaje en contexto, RLHF, flujos agénticos, evaluación, MCP, ingeniería de contexto, aplicaciones civiles.
- Solo conceptual (no está en el deck ni en las tareas).

Presentaciones de estudiantes (árboles de decisión y random forest, aprendizaje semisupervisado, IA explicable, zero/few-shot, transformers, ética, seguridad): **fuera del plan** (confirmado por el usuario, §14).

---

## 8. Nomenclatura de los profesores (usar siempre)

Notación de Andrew Ng. Detalle por sesión en §2 de cada informe.

| Concepto | Notación |
|---|---|
| Datos | m ejemplos, n variables; x⁽ⁱ⁾, y⁽ⁱ⁾ el i-ésimo ejemplo; x_j⁽ⁱ⁾; x₀ = 1 (unidad de sesgo); X de m × (n+1) |
| Hipótesis y costo | h_θ(x) = θᵀx; J(θ) = (1/2m) Σ (h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾)²; α tasa de aprendizaje |
| Ecuación normal | θ = (XᵀX)⁻¹Xᵀy |
| Logística | g(z) = 1/(1 + e⁻ᶻ); h_θ(x) = g(θᵀx); costo −y log h − (1 − y) log(1 − h); **log natural** |
| Regularización | λ; término (λ/2m) Σ_{j=1}^{n} θ_j² (sin θ₀) |
| Softmax | P(y = j ∣ x; θ) = e^{θ_jᵀx} / Σ_k e^{θ_kᵀx} |
| Errores | J_train, J_cv, J_test; error objetivo; d grado del polinomio |
| SVM | cost₁, cost₀; C; ‖θ‖; p⁽ⁱ⁾ proyección; f_i = exp(−‖x − l⁽ⁱ⁾‖² / 2σ²); l⁽ⁱ⁾ landmarks |
| Redes | a_i⁽ʲ⁾ activación; Θ⁽ʲ⁾ pesos de la capa j a la j+1; z⁽ʲ⁾; s_j unidades; L capas; δ⁽ʲ⁾ error; en el ejemplo de mattmazur, w1…w8, b1, b2 |
| CNN | imagen f, máscara w; S[f] = w ⊗ f (correlación), w ∗ f (convolución); padding, stride, kernel |
| k-means | K grupos; c⁽ⁱ⁾ índice del grupo de x⁽ⁱ⁾; μ_k centroide; μ_{c⁽ⁱ⁾}; J(c, μ) distorsión |
| PCA | Σ (o C) covarianza; U, S de la descomposición; U_reduce (n × k); z⁽ⁱ⁾ ∈ ℝᵏ; x_approx; S_ii |
| RL | s, a, r; S_t, A_t, R_t; Q(s, a); γ descuento; α aprendizaje; ε exploración; R matriz de recompensas |

**Choques de notación** (señalarlos en la app):

| Símbolo | Significados |
|---|---|
| α | tasa de aprendizaje (GD) / tasa de aprendizaje de Q-learning / en sklearn, la penalización L2 |
| λ | regularización / (no confundir con 1/C) |
| σ | sigmoide (algunas diapositivas) / ancho del kernel gaussiano / desviación estándar en el escalado |
| C | parámetro de SVM / matriz de covarianza en PCA |
| S | matriz diagonal de PCA / imagen resultante S[f] / estado S_t |
| δ | error de backprop / (en otros cursos, c.o.v.) |
| n | número de variables / tamaño de la imagen en la fórmula de salida |

---

## 9. Erratas (la app nunca las copia)

Lista completa en el Apéndice A de cada informe (≈190 en total). Las que pueden confundir en el examen:
- **Deck 21 y L7 p.56:** z_h1 = 0.3375 debe ser **0.3775** (el valor siguiente, 0.5933, está bien).
- **Deck 24:** el segundo valor de la correlación es **137**, no 138. Resultado completo: correlación [122 137 152; 148 133 118; 122 137 152]; convolución [118 133 148; 152 137 122; 118 133 148].
- **Deck 13:** θ₀ = **−11/5** (a mano dice −11/3) y "θ₃" es θ₂.
- **Deck 18 y 19:** en OR, el −30 de la fórmula es −10; en NOT, g(−10) ≈ **0**.
- **Deck 26:** "Output width" debe ser "Input width".
- **Deck 33:** "k examples" debe ser "m examples".
- **Deck 38 y 40:** la tabla de "inicialización" ya trae valores actualizados. Camino óptimo desde C: empate C→D→B→F y C→D→E→F. Los valores 500/400 salen porque F no es terminal (tiene un lazo con recompensa 100).
- **L3 p.45 y p.47:** números equivocados en la segunda iteración de GD a mano.
- **L3 p.63:** la tabla de la ecuación normal tiene más parámetros que ejemplos (XᵀX singular).
- **L4 p.15–16:** costo logístico con 1/(2m) en lugar de 1/m. **L5 p.12:** falta el "1 −" en el error de test logístico.
- **L6 p.35:** al kernel gaussiano le falta el 2 (2σ²).
- **L10 p.17:** `[S,U] = eig(C)` invierte el orden de salida. **L10 p.26:** 0.0604 debe ser 0.0605.
- **Frases dichas en clase que están mal:** "C y λ no están relacionados" (sí: C = 1/λ); recall leído como TP/(TP+FP); "C grande ignora la penalización" (al revés); "k-means encuentra el óptimo global"; "con k = n, Z = X" (lo que es igual es la reconstrucción); recompensa presentada como un error que se minimiza.

---

## 10. Diseño de la aplicación

### 10.1 Hosting y arquitectura (igual que Reliability)

- **Se copia el código de Reliability** (`structural-reliability/final-exam-preparation/app/`): enrutador, motor de ejercicios, render markdown + KaTeX, lienzo, sincronización con GitHub, PWA sin conexión. Se cambian contenido, widgets, nombres de claves de `localStorage` (prefijo `mlx:`) y el repo de datos.
- URL: `https://25adiaz-apps.github.io/phd-civil-ualberta/machine-learning/final-exam-preparation/app/` (Pages ya está activo en el repo).
- **Repo privado de datos:** `25adiaz-apps/machine-learning-exam-data`, clonado en `data/` (ignorado por git). Hace falta un token fine-grained con acceso a ese repo (§14).
- Diseño visual: el mismo de Reliability (§13 #6 de su plan): blanco, grises, un solo acento azul, rojo solo para trampas y errores, verde solo para aciertos.

### 10.2 Secciones

1. **Inicio:** días al examen, dominio por módulo, set pendiente, último diagnóstico.
2. **Estudio:** M0–M11 (§7).
3. **Trampas:** el catálogo de §6.
4. **Ejercicios:** sets de Claude (diagnóstico, refuerzo, simulacro), en modo práctica o examen.
5. **Gimnasio de cálculo** (nuevo, §10.3).
6. **Banco rápido:** preguntas cortas con repetición espaciada local. Semilla: ≈230 ideas de los informes + 50 ítems de quiz de las tareas + quizzes de clase.
7. **Simulacro final** con el formato y la duración del examen (2.5 h), usando el paquete impreso.
8. **Paquete impreso** (§10.5): índice y dónde está cada fórmula, para encontrarla rápido en el examen.
9. **Nomenclatura** (§8) y **Ajustes**.

### 10.3 Gimnasio de cálculo (nuevo)

El deck es ≈55% cálculo a mano y no hay evidencia de que el usuario lo practique. El gimnasio genera ejercicios con números "amables" (como los del deck) **en la app, con semilla**, y corrige al instante con el procedimiento:

| Drill | Qué se practica |
|---|---|
| Ecuación normal 2 parámetros | Pendiente e intercepto con fórmulas centradas o inversa 2×2 |
| Un paso de GD | Gradiente y actualización simultánea con α dado |
| Logística | θᵀx, h, clase, costo con log natural |
| Softmax | Probabilidades y clase predicha |
| Forward pass | Red 2-2-1 o 3-3-1 con sigmoide (y ReLU) |
| Backprop | δ de salida, ∂J/∂w, actualización; δ oculta |
| Compuertas | Pesos para AND/OR/NOT/NAND/NOR; tabla de verdad |
| Correlación / convolución | Una ventana 3×3, con y sin volteo |
| Tamaño de salida y parámetros | Fórmula con padding y stride; (k·k·C_in + 1)·C_out |
| Multicanal + sesgo | Suma de 3 canales + sesgo |
| Pooling | Max y promedio |
| Kernel gaussiano | f = exp(−‖x − l‖²/2σ²) y predicción con landmarks |
| SVM | ‖θ‖ = 1/p; frontera a partir de 2 vectores de soporte |
| Sesgo/varianza | Errores train/dev/objetivo → diagnóstico y remedio |
| k-means | Una iteración: asignar y mover centroides |
| PCA 2×2 | Covarianza, valores propios, vector propio, z, varianza retenida |
| Q-learning | Una actualización (α = 1 y α < 1); retorno con descuento; probabilidades de ε-greedy |

Sirve solo para la **fluidez mecánica**. La variedad la ponen los sets de Claude (§11).

### 10.4 Idioma

Confirmado: **enunciados de los ejercicios en inglés**, como en el examen, porque el examen castiga la lectura imprecisa ("NOT", "check all that apply", "in a typical setting"). **Explicaciones, estudio y retroalimentación en español**, con el término en inglés la primera vez.

### 10.5 Paquete impreso para el examen (apuntes abiertos)

Reglas (correos): solo diapositivas del curso con anotaciones propias, las preguntas de ejemplo con soluciones escritas y un cuaderno a mano. **Por eso el paquete solo lleva diapositivas del curso**; lo mío va en una guía aparte para copiar a mano.

Versión vigente (el usuario no está seguro de poder llevar las preguntas de ejemplo): `python build_print_pack.py` genera
- `print/ML-lecture-slides-4-per-page.pdf`: **solo diapositivas de clase**, 47 páginas, 167 diapositivas (la misma selección, con la diapositiva de clase original donde antes iba la de Sample Questions; Sample 2 y 3 no tienen original y quedan solo en el archivo aparte).
- `print/ML-sample-questions-4-per-page.pdf`: el deck de ejemplo completo (46 diapositivas, 12 páginas), aparte, solo con las diapositivas (sin títulos, etiquetas ni números de página).
- `print/ML-notes-to-copy-by-hand-lectures.pdf`: la guía para copiar a mano, con referencias a la clase y a Sample Questions.
- `print/ML-lecture-slides-annotated.pdf` (`python build_print_pack.py annotated`): las mismas 167 diapositivas de clase, 3 por página vertical (59 páginas), cada una con una **nota de estudio al lado** (idea central, cómo se usa, trampas, correcciones en rojo, respuestas en verde) y 4 dibujos donde la diapositiva deja los ejes vacíos. Las notas están en `print/slide_notes.py`. Pedido del usuario: notas que ayuden a entender cada diapositiva; se le advirtió que las reglas hablan de anotaciones propias.
- `print/ML-lecture-slides-raw.pdf` (`python build_print_pack.py raw`): las 167 diapositivas de clase, una por página y sin nada agregado, como los PDF del curso. **El usuario las anota en el iPad mientras estudia**; cuando avise, se toma su PDF anotado y se arma la versión de 4 por página. El orden de páginas es el de `SECTIONS_LECTURES`, así que la página k del PDF anotado corresponde a la k-ésima diapositiva de esa lista.
- `print/ML-lecture-slides-raw-by-topic.pdf` (`python build_print_pack.py raw-sections`): lo mismo, con una página separadora (mismo tamaño) antes de cada tema; 179 páginas. **Es el que el usuario anota.** Orden: por cada sección de `SECTIONS_LECTURES`, una separadora y luego sus diapositivas.
Las versiones anteriores se conservan y se regeneran con `python build_print_pack.py mixed guide-mixed`.

`print/build_print_pack.py` lee los mazos de `files/sessions.zip` y el deck de ejemplo, y genera (no se suben a git, contienen material del curso):
- `print/ML-final-exam-slides-4-per-page.pdf`: **48 páginas carta apaisadas, 4 diapositivas por página**, 169 diapositivas en 12 temas, cada tema en página nueva, con espacio entre filas para anotar. Donde una diapositiva de clase se repite en el deck de ejemplo se usa la del deck, para escribir encima la solución (excepto AND/OR/NOT, que en el deck tienen erratas). Del deck quedan fuera la portada, la 40 y la 42–46 (repetidas).
- `print/ML-notes-to-copy-by-hand.pdf`: 4 páginas **para copiar a mano, no para llevar impresas**: índice del paquete, ayudas de cálculo, qué corregir en cada diapositiva + respuestas de los quizzes, y curvas que las diapositivas dejan en blanco.
- `print/ML-final-exam-slides.pdf`: versión anterior (2 por página, con mis páginas impresas al inicio). Se conserva a pedido del usuario, pero sus páginas 1–4 no cumplen las reglas del examen.
- Selección: lista `SECTIONS` del script. Fuera: portadas, historia, aplicaciones, Python, derivación del gradiente logístico, GMM (salvo la comparación con k-means), SVD; de LLMs solo 3 de resumen.

---

## 11. Sistema de ejercicios: variedad al estilo de los profesores

### 11.1 Ciclo

Igual que en Reliability (§11.1 de su plan): Claude genera `sets/set-00N.json` + `solutions/` → el usuario resuelve (respuesta, confianza, tiempo, lienzo) → la app sube `answers/` → Claude corre `tools/analyze.py`, lee el razonamiento, escribe `diagnostics/diag-00N.md`, actualiza `progress/mastery.json` y `progress/coverage.json`, y genera el set siguiente.

### 11.2 Las cuatro dimensiones de cada ítem

Un ítem no se define solo por el tema. Se define por **cuatro ejes**, y la variedad sale de moverse por ellos:

**Eje T: tema** (los 12 módulos de §7, con subtemas en `content/concepts.json`).

**Eje O: operación mental** (lo que hay que hacer con la cabeza):

| ID | Operación | Ejemplo |
|---|---|---|
| O1 | Recordar o definir | ¿Qué representa Q(s, a)? |
| O2 | Aplicar hacia adelante | Forward pass con pesos dados |
| O3 | **Problema inverso** | Dado el tamaño de salida, ¿qué padding se usó? Si Q(B,F) = 100 y tras una actualización Q(D,B) = 90, ¿cuánto vale γ? |
| O4 | **Leer una representación** | Una figura, una tabla, una curva o un fragmento de código → conclusión |
| O5 | **Diagnosticar** | Curvas o números de entrenamiento → problema y remedio |
| O6 | **Predecir el efecto de un cambio** | Si σ² se duplica, ¿qué pasa con la frontera y con el sesgo? |
| O7 | Comparar o elegir método | n = 10 000 variables y m = 500 ejemplos: ¿logística o SVM gaussiano? |
| O8 | **Encontrar el error** en una solución | Una solución con un error típico plantado (por ejemplo, el 0.3375 de la errata) |
| O9 | **Caso extremo** | γ = 0; stride mayor que el kernel; K = m; todos los z iguales en softmax |
| O10 | Ordenar o completar pasos | Pasos de k-means, de PCA o de backprop desordenados o con un hueco |
| O11 | **Contar dimensiones** | Tamaño de Θ⁽²⁾, número de parámetros, tamaño de la Q-table |
| O12 | **Conectar dos temas** | Una neurona sigmoide = regresión logística; PCA antes de SVM; softmax al final de una CNN |
| O13 | Transferir a un caso de ingeniería civil | Grietas en imágenes, estado de puentes, sensores de SHM, semáforos con RL |

**Eje F: formato** (el del examen):
F1 selección simple · F2 "check all that apply" · F3 V/F + por qué · F4 numérico a mano · F5 elegir la figura · F6 diagnóstico con justificación corta · F7 ítem "NOT/FALSE" · F8 completar o emparejar.

**Eje R: representación y contexto**: números en texto, tabla, figura (SVG), grafo, fragmento de código Python/sklearn, curva; contexto genérico o civil.

### 11.3 Operadores de mutación (cómo nace un ítem nuevo de uno visto)

Cada ítem visto (deck, quizzes de clase, quizzes de tareas) tiene un ID de semilla. Para crear uno nuevo, Claude aplica **al menos un operador que cambie la operación o la representación, no solo los números**:

| Operador | Qué cambia | Ejemplo a partir de una semilla |
|---|---|---|
| M1 Invertir | La incógnita pasa a ser un dato | Deck 26 (tamaño de salida) → "la salida es 14×14 con kernel 5 y stride 1: ¿qué padding?" |
| M2 Cambiar representación | Números ↔ figura ↔ código | Deck 8–10 (porcentajes) → curvas de aprendizaje dibujadas; elegir cuál es sesgo |
| M3 Llevar al extremo | Un parámetro a 0, ∞ o al límite | Deck 41 (Q-learning con γ = 0.8) → "con γ = 0, ¿qué valor tiene Q(D,B)?" |
| M4 Perturbar y predecir | Cambiar una cosa y preguntar la dirección | Deck 14 (landmarks) → "si σ² baja mucho, ¿cuántos puntos predice 1?" |
| M5 Plantar un error | Mostrar una solución con un error típico | Deck 22 (backprop) con la derivada de la sigmoide olvidada |
| M6 Encadenar temas | Unir dos módulos | Deck 7 (softmax) → probabilidades a la salida de la CNN del deck 28 |
| M7 Pasar a enunciados | Convertir el concepto en 4–6 afirmaciones con distractores de §4.3 | Deck 15 → "check all that apply" sobre qué conjunto usar para cada decisión |
| M8 Contexto civil | Mismo cálculo, problema de ingeniería | Deck 30 (c⁽ⁱ⁾) → agrupar modos de vibración de un puente |
| M9 Desarmar el algoritmo | Ordenar pasos o completar el que falta | Deck 35 (PCA a mano) → pasos desordenados con uno incorrecto |
| M10 Contar | Preguntar por dimensiones o parámetros | Deck 16 (forward) → tamaño de Θ⁽¹⁾ si la capa oculta tiene 5 unidades |

**Distancia a la semilla** (cada ítem la declara):
- **d0 isomorfo:** misma plantilla y operación, otros números. Máximo **20%** de un set, y solo para las plantillas de cálculo del deck (son las más probables en el examen).
- **d1 variante:** mismo concepto con otra operación o representación (M1–M5, M9, M10).
- **d2 nuevo:** concepto o combinación sin precedente en el material (M6–M8, o un hueco de la matriz de §4.4).

### 11.4 Reglas de composición de cada set

1. Cada ítem lleva: tema, operación, formato, representación, semilla, operador, distancia, conceptos y, en cada opción falsa, **el concepto erróneo** que representa.
2. Cada set cubre **al menos 6 operaciones y 5 formatos distintos**, y nunca pone dos ítems seguidos con la misma operación y el mismo formato.
3. **Pesos por tema** según el deck (SVM, CNN, Q-learning, NN, k-means, PCA ≈ 10–13% cada uno; regresión, logística, regularización, sesgo/varianza, softmax ≈ 5–8%; LLMs ≈ 3–5%), ajustados por el diagnóstico.
4. **Mezcla por formato**, parecida al deck: ≈45% numérico a mano (F4), ≈40% selección (F1, F2, F3, F5, F7), ≈15% diagnóstico y justificación (F6).
5. **Cobertura:** `progress/coverage.json` cuenta los ítems por celda tema × operación × formato. El generador prioriza las celdas vacías o débiles y evita repetir una celda ya dominada.
6. Números **amables**, como en el deck: cálculos de menos de 5 minutos con calculadora (sigmoide en ±10, γ = 0.5/0.8/0.9, enteros pequeños, 2×2).
7. Los distractores se construyen con los 10 tipos de §4.3; los numéricos salen de **errores reales** (olvidar x₀ = 1, no voltear el kernel, olvidar el ⌊⌋, usar log₁₀, sumar 1/m o 1/(m−1)).
8. **Todas las claves se verifican en Python** (`tools/verify_set.py`) antes de publicar.
9. Nunca se usan valores de las erratas de §9 como si fueran correctos (solo como error plantado en O8, avisado en la solución).
10. Sets de refuerzo: ≈60% conceptos débiles (con **otra operación** que la que falló, no el mismo ítem con otros números), ≈25% repaso espaciado, ≈15% celdas nuevas.

### 11.5 Ejemplo: una misma semilla, cinco ítems distintos

Semilla: deck 26–28 (tamaño de salida y convolución de 3 canales).

| Ítem | Operación · formato | Enunciado (resumen) |
|---|---|---|
| a | O3 · F4 | La salida de una capa es 16×16 a partir de 32×32 con kernel 3: ¿qué stride y qué padding la producen? |
| b | O11 · F1 | Una capa conv con 3 canales de entrada, 8 filtros 5×5 y sesgo: ¿cuántos parámetros tiene? (opciones con los errores típicos: sin sesgo, sin canales) |
| c | O9 · F3 | V/F + por qué: "Una conv 1×1 no puede cambiar el número de canales". |
| d | O8 · F6 | Solución mostrada de la convolución de 3 canales donde se sumó un sesgo por canal: encontrar el error. |
| e | O12 · F2 | "Check all that apply" sobre max pooling: reduce el alto y el ancho; reduce los canales; no tiene parámetros; da invariancia a pequeñas traslaciones. |

### 11.6 Tipos de ítem del motor

Los de Reliability (`mc`, `multi`, `tf`, `fill`, `numeric`, `short`, `method`, `order`, `derive`, `multipart`) y dos nuevos:
- `figure`: la pregunta o las opciones son figuras SVG generadas (fronteras, curvas, grafos).
- `spot`: solución mostrada línea por línea; el usuario marca la línea con el error y escribe la corrección.

Se registra respuesta, **confianza** (1–3), tiempo, pistas y lienzo. **Confianza alta con respuesta incorrecta = concepto erróneo**: máxima prioridad.

### 11.7 Diagnóstico (Claude)

Como en Reliability (§11.5 de su plan), con dos tablas nuevas en `analyze.py`: acierto por **operación** y por **formato**. Así se distingue "no sé el concepto" de "sé el concepto pero fallo cuando la pregunta es inversa o con figura".

---

## 12. Estructura de carpetas

```
final-exam-preparation/
├─ PLAN.md                  ← este archivo
├─ files/                   ← material original (ignorado por git)
├─ source-analysis/         ← 7 informes de análisis (base de conocimiento)
├─ app/                     ← sitio web (copiado de Reliability y adaptado)
│  ├─ index.html, manifest.webmanifest, sw.js, css/, js/
│  └─ content/ modules/M00…M11.md, concepts.json, nomenclature.json,
│             traps.json, bank.json, cheatsheet.md, examday.md
├─ data/                    ← clon del repo privado machine-learning-exam-data (ignorado)
│  ├─ sets/ solutions/ answers/ diagnostics/ generators/
│  └─ progress/ mastery.json, coverage.json
└─ tools/ analyze.py, verify_set.py, content-format.md
```

`data/diagnostics/diag-000-assignments.md` ya existe localmente (diagnóstico de las tareas); pasa al repo privado al crearlo.

---

## 13. Plan de desarrollo: sprint de examen (19–21 dic)

**Prioridad: que el usuario practique cálculo a mano y formatos variados cuanto antes.**

### F1: MVP (19–20 dic)
- [x] Copiar y adaptar la app de Reliability (prefijo `mlx:`, títulos, repo de datos, service worker nuevo).
- [x] Crear el repo privado `machine-learning-exam-data` y clonarlo en `data/`.
- [x] Figuras SVG dentro de enunciados y opciones (tipo `figure` resuelto como `mc` con SVG); "encontrar el error" como multipart (paso con error + valor correcto); `misconceptions` por opción falsa (la app muestra el concepto erróneo); `coverage.json`; tablas por operación, formato y gimnasio en `analyze.py`; `verify_set.py` controla operaciones, formatos, isomorfos y consecutivos.
- [x] **Set 001, diagnóstico** (≈24 ítems, ≈60 min, modo examen), con todos los temas ★★★, al menos 8 operaciones y todos los formatos; la mitad numérica a mano.
- [x] **Gimnasio de cálculo** con los drills de mayor peso: convolución/tamaño de salida, forward/backprop, Q-learning, PCA 2×2, kernel gaussiano y SVM, k-means, softmax/logística, sesgo/varianza.

### F2: estudio (20 dic)
- [x] Módulos por prioridad: M7, M6, M10, M5, M9, M8, M4, M2, M3, M1, M0, M11.
- [x] Widgets: `gd-alpha`, `sigmoid`, `boundary`, `biasvar`, `kernel`, `nn-forward`, `conv`, `kmeans`, `pca`, `qlearn`, `remedy-tree`.
- [x] Trampas (§6), nomenclatura (§8), banco rápido.
- [x] Página del día del examen (la guía del paquete impreso quedó como PDF aparte, §10.5).

### F3: ciclo 1 (20–21 dic)
- [ ] Diagnóstico del Set 001 → `diag-001.md` + `mastery.json` + `coverage.json`.
- [ ] Set 002 dirigido.

### F4: simulacro y cierre (21 dic)
- [ ] Simulacro `sim-001` con la duración real del examen, en modo examen, con proporciones del deck.
- [ ] Ciclo 2 → Set 003 corto de confirmación.

### 13.1 Estrategia para el día del examen (se muestra en la app)
0. Llevar el paquete impreso (§10.5) con las correcciones y fórmulas ya copiadas a mano sobre las diapositivas.
1. Leer si la pregunta es de una o de varias respuestas ("check all that apply"); subrayar NOT/FALSE.
2. En los cálculos, escribir la fórmula primero y cada paso intermedio: las cadenas dan crédito parcial.
3. Agregar x₀ = 1 antes de cualquier θᵀx; log natural; sigmoide en ±10 ≈ 0 o 1.
4. CNN: decidir si es correlación (sin voltear) o convolución (volteando); fórmula de salida con ⌊⌋.
5. Sesgo/varianza: comparar con el error objetivo primero.
6. Opciones con "always", "only", "never", "can't hurt": desconfiar.
7. No pasar más de 5 minutos en un cálculo; volver al final.

---

## 14. Decisiones (respondidas por el usuario el 19-dic)

| # | Pregunta | Respuesta |
|---|---|---|
| 1 | Fecha, lugar y duración | Martes 22-dic, aula 1-001, 2.5 h |
| 2 | Calculadora | Programable o no (correo) |
| 3 | Hoja resumen | Apuntes abiertos → paquete impreso de diapositivas (§10.5) |
| 4 | Idioma de los enunciados | Inglés; explicaciones en español |
| 5 | Repo privado + token | Sí, mismo esquema que Reliability (`machine-learning-exam-data`) |
| 6 | Clases o correos después del 20-nov | No: S11 fue la última y no tiene transcripción |
| 7 | Temas de presentaciones de estudiantes | No se incluyen |

---

## 15. Registro de avances

| Fecha | Qué se hizo |
|---|---|
| 2026-12-19 | Revisión del plan y la app de Reliability. Lectura completa del deck de ejemplo (46 diapositivas) y de las tareas 1–6. Extracción del zip (fechas y temas reales: las carpetas no coinciden con el contenido). Análisis profundo con 7 agentes en paralelo: 6 informes por bloque de sesiones y 1 del deck y las tareas, con todos los cálculos verificados en Python (`source-analysis/`). Diagnóstico privado de las tareas A3–A6 en `data/diagnostics/diag-000-assignments.md`. Se escribió este plan. |
| 2026-12-19 | Respuestas del usuario a §14 (examen confirmado, apuntes abiertos). **Paquete impreso** (§10.5): revisión visual de las ≈690 diapositivas, selección de 169, PDF de 91 páginas con índice, ayudas de cálculo, correcciones, respuestas de quizzes y curvas. Con los correos de los profesores (solo apuntes del curso anotados): versión nueva de 4 por página (48 páginas) solo con diapositivas, usando las del deck de ejemplo donde se repiten, y guía aparte para copiar a mano. |
| 2026-12-19/20 | **App completa (F1 + F2).** Copia adaptada de Reliability (prefijo `mlx:`, repo privado `machine-learning-exam-data` creado y clonado en `data/`). Motor con `misconceptions` por opción, figuras SVG y tags de operación/formato. **Gimnasio de cálculo** (`app/js/gym.js`): 18 tipos de ejercicio con números aleatorios, verificados con 300 semillas cada uno y contra numpy. 11 widgets. Contenido escrito con 5 agentes en paralelo y verificado en Python: 12 módulos, banco de 153 ítems (13 operaciones, 8 formatos), 42 trampas, nomenclatura, día del examen. **Set 001** (diagnóstico, 24 ítems, 60 min, 13 operaciones, 8 formatos, 2 isomorfos) y **sim-001** (simulacro de 2.5 h, 30 ítems por tema) con generadores que calculan y verifican cada clave. Prueba con Playwright: todas las páginas sin errores de JS ni de KaTeX. |
