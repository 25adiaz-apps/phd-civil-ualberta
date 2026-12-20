+++
id: EX
title: Día del examen
short: Examen
priority: 3
sessions: S01, S09, correos
+++

::: idea
**Martes 22 de diciembre de 2026, 5:30 PM, NRE 1-001, 2.5 h.** Examen objetivo (selección simple, "check all that apply", V/F y cálculos cortos), parecido al deck de ejemplo pero sin repetir sus preguntas. Llevas tus diapositivas anotadas, tu cuaderno y la calculadora.
- Lee el tipo de pregunta antes que las opciones.
- En los cálculos escribe la fórmula y cada paso.
- No te quedes más de 5 minutos en un cálculo.
:::

## Logística {#logistica}

| Aspecto | Dato |
|---|---|
| Fecha y hora | Martes 22-dic-2026, 5:30 PM (hasta las 8:00 PM) |
| Lugar | NRE 1-001 |
| Duración | 2.5 h (150 min) |
| Peso | 30% de la nota (no hubo parcial) |
| Tipo | "Objective": selección simple y múltiple; **avisarán** cuándo hay varias correctas |
| Material | Apuntes del curso impresos (todos o una selección) **con tus anotaciones**; un cuaderno a mano, que **revisan antes** del examen |
| Calculadora | Cualquiera, programable o no |
| Prohibido | Cualquier otro impreso y cualquier dispositivo electrónico |

- Según los correos también se permiten las preguntas de ejemplo con tus soluciones escritas. Como no estás seguro, llévalas en un archivo **aparte** del paquete de diapositivas: si no las aceptan, las dejas sin afectar lo demás.

::: prof
"For final exam, we also have like single choice and multiple choice, and we will notify you, so you will notice." … "Something similar, but it won't be the same question we had on the slides."
— Gao, S09 ≈32:09–33:00
:::

## Qué llevar {#llevar}

- [ ] Paquete impreso de diapositivas del curso, con tus anotaciones y las erratas corregidas a mano
- [ ] Preguntas de ejemplo con tus soluciones, en un archivo aparte (si se confirma que se permiten)
- [ ] Cuaderno escrito a mano (lo revisan al entrar)
- [ ] Calculadora probada (ln, $e^x$, memoria) con pilas nuevas, y pilas de repuesto
- [ ] Dos lápices, bolígrafos, borrador y una regla (para fronteras y curvas)
- [ ] ONEcard o identificación con foto
- [ ] Botella de agua
- [ ] Teléfono apagado y guardado en la mochila

::: errata
Antes de salir, confirma que en tus diapositivas están corregidas las erratas que más confunden:
- Deck 21 / L7 p.56: $z_{h1} = 0.3775$ (no 0.3375).
- Deck 24: la segunda correlación es **137** (no 138).
- Deck 13: $\theta_0 = -11/5$ (no $-11/3$) y "$\theta_3$" es $\theta_2$.
- Deck 18 y 19: en OR el sesgo es $-10$; en NOT, $g(-10) \approx 0$.
- Deck 26: "Output width" debe decir **Input** width.
- Deck 33: "k examples" debe decir **m** examples.
- Deck 38-41: la tabla de "inicialización" ya viene actualizada (la real es toda ceros); el camino óptimo desde C empata: C→D→B→F y C→D→E→F.
- L6 p.35: al kernel gaussiano le falta el 2 ($2\sigma^2$).
:::

## Plan de tiempo para 2.5 h {#tiempo}

| Minutos | Qué haces |
|---|---|
| 0–5 | Hojear todo el examen. Marcar en cada pregunta: **una / varias**, **NOT / FALSE**, y los cálculos largos |
| 5–45 | Primera pasada: conceptuales y V/F (1–2 min cada una) |
| 45–115 | Cálculos a mano, ≤ 5 min cada uno. Si te trabas, deja los pasos escritos y sigue |
| 115–135 | Volver a lo que saltaste |
| 135–150 | Revisión final (lista de abajo) |

::: tip Si el examen es más corto o más largo
Reparte el tiempo por puntos: minutos por pregunta ≈ 150 × (puntos de la pregunta / puntos totales). Guarda siempre 10–15 min para revisar.
:::

## Estrategia {#estrategia}

0. Lleva el paquete impreso con las correcciones y fórmulas ya copiadas a mano sobre las diapositivas.
1. Lee si la pregunta es de **una** o de **varias** respuestas ("check all that apply"). Subraya **NOT / FALSE**.
2. En los cálculos escribe primero la fórmula y luego cada paso intermedio: las cadenas (forward → backward → actualización; $Q(B,F) \to Q(D,B)$) dan crédito parcial.
3. Agrega $x_0 = 1$ antes de cualquier $\theta^Tx$. Log = natural. Sigmoide en $\pm10$ ≈ 1 o 0.
4. CNN: decide si es **correlación** (sin voltear) o **convolución** (volteando 180°). Fórmula de salida con ⌊ ⌋.
5. Sesgo / varianza: compara primero con el **error objetivo** (sesgo ≈ train − objetivo; varianza ≈ dev − train).
6. Desconfía de las opciones con "always", "only", "never", "can't hurt".
7. No pases más de 5 minutos en un cálculo; vuelve al final.

::: tip V/F con "why"
Responde con una sola razón concreta y, si puedes, un número: "False: $J$ es convexo (cuadrático), un solo mínimo global."
:::

## Los 10 distractores de los profesores {#distractores}

Cuando una opción encaja en uno de estos tipos, revísala dos veces.

| # | Tipo | Ejemplo real |
|---|---|---|
| 1 | Espejo o signo cambiado | La frontera con $y = 1$ del lado equivocado; $C = -\lambda$; $k > n$ |
| 2 | Palabras absolutas | "can't hurt", "only", "always", "perfect separation" |
| 3 | Concepto de otro algoritmo | "Learning rate too large" en k-means; pooling que "reduce canales" |
| 4 | Conjunto equivocado | Elegir $C$ o $\sigma^2$ con train o con test, no con validación |
| 5 | Conclusión que se pasa | "The correct number of clusters is $k = 3$" |
| 6 | Verdad a medias | PCA "minimiza el MSE"; el kernel gaussiano como "suma de diferencias al cuadrado" |
| 7 | Valor imposible | Varianza retenida > 1; probabilidad > 1 |
| 8 | Números vecinos | 1/4, 1/2, 1, 2; $6\times6$, $5\times5$, $4\times4$; $C = 2/\lambda$ |
| 9 | Relación monótona invertida | $C$ grande → margen ancho; ε menor → más exploración |
| 10 | Roles cambiados | Lineal para clasificar; "la política asigna recompensas a los estados" |

## Calculadora {#calculadora}

::: formula Logaritmo y exponencial
- Usa **ln** (logaritmo natural), nunca **log** (base 10): $-\ln 0.8 = 0.2231$, mientras que $-\log_{10} 0.8 = 0.0969$ es incorrecto.
- $e^x$: por ejemplo $e^{2.8} = 16.445$, $e^{3.4} = 29.964$ (softmax del deck).
:::

::: formula Sigmoide
$$g(z) = \frac{1}{1 + e^{-z}}$$
Teclea `1 ÷ (1 + e^(−z))` con paréntesis. Comprueba con $g(0) = 0.5$ y $g(0.4) = 0.5987$. $g(10) = 0.99995 \approx 1$ y $g(-10) = 0.0000454 \approx 0$.
Si tu calculadora es programable, guarda la sigmoide como función antes del examen.
:::

::: formula Atajos 2×2
- Inversa: $\begin{bmatrix}a & b\\ c & d\end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix}d & -b\\ -c & a\end{bmatrix}$.
- Valores propios: $\lambda = \dfrac{\mathrm{tr}}{2} \pm \sqrt{\Big(\dfrac{\mathrm{tr}}{2}\Big)^2 - \det}$. Ejemplo del deck: $4 \pm \sqrt{16 - 0.48}$ → 7.9395 y 0.0605.
- Varianza retenida con $k = 1$: $\lambda_1 / \mathrm{tr}$.
:::

::: formula Tamaño de salida
$$\left\lfloor\frac{n + p_{arriba} + p_{abajo} - k}{s}\right\rfloor + 1$$
La calculadora da 1.5 para $(6 - 3)/2$: **tú** aplicas el piso (1) y sumas 1 → 2.
:::

- Guarda **4 cifras significativas** en los pasos intermedios (backprop: 0.5933, 0.7514…) y redondea solo al final.
- Usa la memoria (M+, ANS, variables A, B…) para encadenar forward → backward sin volver a teclear.
- Comprobaciones rápidas: softmax suma 1; probabilidades en [0, 1]; varianza retenida ≤ 1; $J$ de k-means no sube; $\alpha = 1$ en Q-learning reemplaza el valor viejo.

## La última hora {#ultima-hora}

- [ ] Repasar las [trampas](#/trampas) marcadas como dudosas
- [ ] Hacer 10 preguntas del [banco rápido](#/banco) sin mirar las soluciones
- [ ] Repasar las fórmulas con números: sigmoide, softmax, salida de una conv, $\|\theta\| = 1/p$, $f = e^{-\|x - l\|^2/2\sigma^2}$, actualización de Q
- [ ] Revisar la [nomenclatura](#/glosario) y los choques de símbolos ($\alpha$, $\lambda$, $\sigma$, $C$, $S$)
- [ ] Comprobar que la calculadora está en modo normal y que ln y $e^x$ funcionan
- [ ] Ordenar el paquete impreso por temas y tener a mano las páginas de CNN, SVM, PCA y Q-learning
- [ ] Llegar a NRE 1-001 con 15 minutos de margen

## Revisión de los últimos 15 minutos {#revision}

- [ ] Todas las preguntas tienen respuesta (en selección no se deja nada en blanco)
- [ ] En las de "check all that apply" marqué todas las correctas, no solo una
- [ ] En las NOT / FALSE elegí la opción falsa
- [ ] Revisé $x_0 = 1$, el piso ⌊ ⌋, ln y el lado de la frontera
- [ ] Los cálculos muestran la fórmula y los pasos intermedios
