# Formato del contenido de la app (Machine Learning)

Especificación para escribir el contenido de estudio (`app/content/modules/MXX.md`), el banco rápido (`app/content/bank.json`), las trampas, la nomenclatura y los sets de ejercicios (`data/sets/*.json` + `data/solutions/*.json`).

## 1. Reglas generales

- **Idioma:**
  - Estudio, explicaciones y retroalimentación: en español, con el término en inglés entre paréntesis la primera vez ("frontera de decisión (decision boundary)").
  - **Enunciados de los ejercicios (sets y banco): en inglés**, como el examen. Las explicaciones de la solución van en español.
- **Notación de los profesores (Andrew Ng), PLAN.md §8:**
  - m ejemplos, n variables, x⁽ⁱ⁾, y⁽ⁱ⁾, x₀ = 1;
  - h_θ(x) = θᵀx, J(θ) = (1/2m)Σ(h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾)², α, λ (sin θ₀);
  - g(z) = 1/(1 + e⁻ᶻ), log natural;
  - Θ⁽ʲ⁾ de tamaño s_{j+1} × (s_j + 1), a⁽ʲ⁾, z⁽ʲ⁾, δ⁽ʲ⁾;
  - C, cost₁/cost₀, l⁽ⁱ⁾, f_i, σ²;
  - c⁽ⁱ⁾, μ_k, U_reduce, z⁽ⁱ⁾, S_ii;
  - Q(s, a), γ, α, ε.
- **Corto y escaneable:**
  - párrafos de 3 líneas como máximo;
  - viñetas;
  - el texto de una tarjeta de concepto no pasa de ~150 palabras.
- **Sin derivaciones largas.** La derivación del gradiente de la logística, los cálculos de GMM y SVD están fuera del examen; como mucho van en un bloque `details` "(no entra en el examen)".
- **Nunca copiar las erratas** de las diapositivas (PLAN.md §9 y Apéndice A de cada informe). Verificar en Python todos los números que se escriban (`C:\Apps\phd-civil-ualberta\.venv\Scripts\python.exe`).
- **Citas de los profesores:** solo las que están en `source-analysis/*.md`, con la sesión y el minuto (p. ej. "S08 ≈1:25"). Se pueden recortar, pero no inventar. Los profesores son Mei y Gao.
- **Matemáticas:**
  - `$...$` en línea y `$$...$$` en bloque (KaTeX);
  - no usar `\tag`, ni macros raras, ni `\begin{align}`; usar `\begin{aligned}` dentro de `$$`;
  - para matrices, `\begin{bmatrix} ... \end{bmatrix}`.
- **Enlaces internos:** `[texto](#/estudio/M5/gaussian-kernel)`, con módulo y ancla.

## 2. Módulos de estudio (`app/content/modules/MXX.md`)

Encabezado obligatorio, delimitado con `+++`. No usar `---`: GitHub Pages (Jekyll) procesaría el archivo.

```
+++
id: M5
title: SVM y kernels
short: SVM
priority: 3
sessions: S06
+++
```

El cuerpo es markdown (`##` para secciones, con ancla opcional `{#ancla}` al final del título) más los **bloques** siguientes. Cada bloque abre con `::: tipo [título] [{#ancla}]` y cierra con una línea `:::`. Los bloques **no se anidan**.

| Bloque | Uso |
|---|---|
| `::: idea` | "En 30 segundos": la idea central del módulo. Uno por módulo, al inicio. |
| `::: concept Título {#ancla}` | Tarjeta de concepto. Dentro, subtítulos `####` con estos nombres exactos (en este orden; los que no apliquen se omiten): `#### Qué es`, `#### Para qué sirve`, `#### Cuándo aplica`, `#### Cuándo NO aplica`, `#### Trampa`, `#### Lo que dijo el profesor`. El ancla es el ID del concepto en `concepts.json`. |
| `::: formula Título` | Fórmula para USAR, con el significado de los símbolos y cuándo vale. |
| `::: trap Título` | Trampa o concepto erróneo típico. |
| `::: prof` | Cita de los profesores. Última línea: `— S08 ≈1:25`. |
| `::: tip Título` | Consejo de examen. |
| `::: details Título` | Contenido plegado: ejemplo largo, detalle extra. |
| `::: errata` | "Ojo con la diapositiva": la errata y el valor correcto. |
| `::: check` | Pregunta "predice y verifica" (ver abajo). |
| `::: widget nombre` | Widget interactivo; una línea opcional con parámetros JSON (§2.1). |

Formato de `check`:

```
::: check
Enunciado (markdown + LaTeX).
- [ ] opción incorrecta
- [x] opción correcta
>>> Explicación que se muestra al responder.
:::
```

Sin opciones (respuesta revelable): solo el enunciado y `>>> Respuesta.`

### 2.1 Widgets disponibles

| Nombre | Qué muestra | Parámetros |
|---|---|---|
| `gd-alpha` | GD en una regresión lineal pequeña: J vs iteraciones y la recta, con α deslizable (lento, bien, diverge) | `{"alpha":0.05}` |
| `sigmoid` | g(z) y los costos −ln h, −ln(1 − h) con un punto movible | — |
| `boundary` | Frontera θ₀ + θ₁x₁ + θ₂x₂ = 0 con deslizadores; sombrea el lado y = 1 | `{"t0":-3,"t1":1,"t2":1}` |
| `biasvar` | Diagnosticador: error objetivo, train y dev → sesgo, varianza, diagnóstico, remedios y curva de aprendizaje típica | `{"target":5,"train":15,"dev":16}` |
| `kernel` | Kernel gaussiano f vs distancia con σ²; predicción con landmarks (ejemplo del deck) | — |
| `nn-forward` | Neurona o red pequeña: z y a paso a paso; compuertas AND, OR, NOT, XNOR | `{"preset":"and"}` |
| `conv` | Ventana deslizante sobre la imagen 5×5 del curso: correlación o convolución (kernel volteado), padding, stride, tamaño de salida | — |
| `kmeans` | k-means paso a paso (asignar, mover) con J | — |
| `pca` | PCA 2D de los 6 puntos del curso: C, λ, u₁, proyección, z y varianza retenida | — |
| `qlearn` | Q-learning en el grafo de habitaciones A–F: actualización paso a paso con α y γ | — |
| `remedy-tree` | Árbol "¿qué hago?" según el diagnóstico | — |

### 2.2 Estructura recomendada de un módulo

1. `::: idea`.
2. Secciones `##` en orden lógico; en cada una, tarjetas `concept` + `formula` + `trap`/`prof`/`tip` según corresponda.
3. Una sección `## Cálculo a mano paso a paso {#a-mano}` con un ejemplo resuelto **con números distintos a los del deck**, pasos numerados y el resultado verificado.
4. 1–3 widgets donde más ayuden.
5. 3–5 bloques `check` repartidos, no todos al final.
6. Sección final `## Conexiones`, con enlaces a otros módulos.

## 3. Catálogo de conceptos

`app/content/concepts.json` contiene `{ "id": { "module": "M5", "name": "..." } }`. Todo ejercicio usa estos IDs en `concepts`, y las tarjetas de concepto usan el ID como ancla.

## 4. Ejercicios

### 4.1 Tipos de parte

| `type` | Campos | Corrección |
|---|---|---|
| `mc` | `choices: [{id, text}]` | Automática: `answer: "b"` |
| `multi` | `choices` | Automática: `answer: ["a","c"]` |
| `tf` | — | Automática: `answer: true/false` (+ justificación si `requireJustification`) |
| `numeric` | `unit` (opcional) | Automática: `answer: número`, `tolerance: {"rel":0.02}` o `{"abs":0.01}`. Acepta expresiones: `2/3`, `1/(1+exp(-0.4))`, `sig(0.4)`, `ln(0.8)` |
| `fill` | — | Claude (`modelAnswer`) |
| `short` | — | Claude (`modelAnswer`); la app pide autoevaluación |
| `order` | `choices` (pasos desordenados) | Automática: `answer: ["c","a","b"]` |
| `multipart` | `subparts: [{id, type, prompt, choices?, unit?, points}]` | Por subparte |

**Figuras:** un enunciado o una opción puede llevar un SVG en línea (HTML dentro del markdown), con `viewBox` y sin tamaño fijo. Los generadores de Python los construyen (fronteras, curvas, grafos).

**Encontrar el error (O8):** se muestran los pasos numerados de una solución; una parte `mc` pregunta qué paso está mal y otra (`numeric` o `short`) pide el valor correcto.

### 4.2 Campos de cada ítem de un set

```json
{
  "id": "s001-q01", "part": "A", "module": "M7", "concepts": ["conv-output-size"],
  "archetype": "O3", "format": "F4", "representation": "text|table|figure|graph|code|curve",
  "context": "generic|civil", "seed": "deck-26", "operator": "M1", "distance": "d1",
  "difficulty": 2, "points": 2, "estMin": 3,
  "type": "numeric", "prompt": "…(in English)…", "unit": null,
  "requireJustification": false, "workspace": true
}
```

`archetype` es la **operación mental** (O1–O13) y `format` el formato (F1–F8), PLAN.md §11.2.

### 4.3 Soluciones

Con clave `itemId` o `itemId.subId`:

```json
{ "s001-q01": {
  "answer": "b", "tolerance": null,
  "modelAnswer": "markdown|null",
  "explanation": "markdown (en español, con los pasos)",
  "trap": "markdown|null",
  "misconceptions": { "a": "Qué concepto erróneo lleva a elegir a", "c": "…" },
  "profQuote": "texto — S08 ≈1:25 | null",
  "studyLink": "#/estudio/M7/conv-output-size" } }
```

`misconceptions` es obligatorio en `mc`/`multi`: una entrada por opción falsa. La app la muestra si el usuario la elige.

### 4.4 Banco rápido (`app/content/bank.json`)

Arreglo de ítems de una sola parte, con la solución incluida:

```json
{
  "id": "b-M5-001", "module": "M5", "concepts": ["svm-c-lambda"],
  "archetype": "O6", "format": "F1", "difficulty": 2, "type": "mc",
  "prompt": "…(in English)…", "choices": [{"id":"a","text":"…"}],
  "answer": "b", "tolerance": null, "unit": null, "modelAnswer": null,
  "explanation": "Por qué (español).",
  "trap": "La trampa, si la hay (o null).",
  "source": "deck 11 / S06 ≈1:10 / A3 Q4 / nueva"
}
```

### 4.5 Trampas (`app/content/traps.json`)

`[{ "id": "t01", "module": "M1", "wrong": "Idea errónea", "right": "Lo correcto (markdown)", "example": "markdown|null", "quote": "cita — S02 ≈2:01 | null", "source": "deck 2 / S02", "link": "#/estudio/M1/convexity-linreg" }]`

### 4.6 Nomenclatura (`app/content/nomenclature.json`)

`{ "groups": [{ "title": "…", "rows": [{ "concept": "…", "notation": "$...$", "notes": "…" }] }], "clashes": [{ "symbol": "$\\alpha$", "meanings": "…" }] }`
