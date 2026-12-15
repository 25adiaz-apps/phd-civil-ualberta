# Formato del contenido de la app

Especificación para escribir el contenido de estudio (`app/content/modules/MXX.md`), el banco rápido (`app/content/bank.json`) y los sets de ejercicios (`data/sets/*.json` + `data/solutions/*.json`).

## 1. Reglas generales

- **Idioma:** todo en español. La notación y los nombres de métodos son los del profesor (PLAN.md §8): P[·], ∪ ∩, g(**X**), P_f / P_failure, Z = R − S, β, β_HL, u\*, x\*, α̂, ḡ(u), HL-RF, P̂_failure, K, N, δ (c.o.v.), LN(λ, ζ²), θ (factor de seguridad central).
- La primera vez que aparece un término técnico va con su nombre en inglés entre paréntesis: "función de estado límite (limit-state function)".
- **Corto y escaneable:**
  - párrafos de 3 líneas como máximo;
  - viñetas;
  - el texto de una tarjeta de concepto no pasa de ~150 palabras.
- **Sin derivaciones largas.** Si una derivación ayuda, va en un bloque `details` titulado "Derivación (no memorizar)". Lo importante es el concepto y cómo usarlo.
- **Nunca copiar las erratas** de las diapositivas (PLAN.md §9). Verificar en Python todos los números que se escriban.
- **Citas del profesor:** solo las que estén en `source-analysis/*.md`, con la sesión y el minuto (p. ej. "S07 ≈2:06"). Se pueden recortar, pero no inventar.
- **Matemáticas:** `$...$` en línea y `$$...$$` en bloque (KaTeX). No usar `\tag`, ni macros raras, ni `\begin{align}`; usar `\begin{aligned}` dentro de `$$`.
- **Enlaces internos:** `[texto](#/estudio/M6/design-point)`, con módulo y ancla.

## 2. Módulos de estudio (`app/content/modules/MXX.md`)

Encabezado obligatorio, delimitado con `+++`. No usar `---`: GitHub Pages (Jekyll) procesaría el archivo y no lo serviría tal cual.

```
+++
id: M4
title: Fundamentos de confiabilidad
short: Confiabilidad básica
priority: 3
sessions: S07, S08
+++
```

`priority` va de 1 a 3: 3 = muy probable en el final.

El cuerpo es markdown normal (`##` para secciones; un ancla opcional con `{#ancla}` al final del título) más los **bloques** siguientes. Cada bloque abre con una línea `::: tipo [título] [{#ancla}]` y cierra con una línea `:::`. Los bloques **no se anidan**.

| Bloque | Uso |
|---|---|
| `::: idea` | "En 30 segundos": la idea central del módulo. Uno por módulo, al inicio. |
| `::: concept Título {#ancla}` | Tarjeta de concepto. Dentro, subtítulos `####` con estos nombres exactos (en este orden; los que no apliquen se omiten): `#### Qué es`, `#### Para qué sirve`, `#### Cuándo aplica`, `#### Cuándo NO aplica`, `#### Trampa`, `#### Lo que dijo el profesor`. |
| `::: formula Título` | Fórmula para USAR. Incluir el significado de los símbolos y cuándo es válida. |
| `::: trap Título` | Trampa o concepto erróneo típico. |
| `::: prof` | Cita del profesor. Última línea: `— S07 ≈2:06`. |
| `::: tip Título` | Consejo de examen. |
| `::: details Título` | Contenido plegado: derivación (no memorizar), ejemplo largo, detalle extra. |
| `::: errata` | "Ojo con la diapositiva": la errata y el valor correcto. |
| `::: check` | Pregunta de "predice y verifica" (ver abajo). |
| `::: widget nombre` | Widget interactivo. Una línea opcional con parámetros JSON (ver §2.1). |

Formato de `check`:

```
::: check
Enunciado de la pregunta (markdown + LaTeX).
- [ ] opción incorrecta
- [x] opción correcta
- [ ] opción incorrecta
>>> Explicación que se muestra al responder.
:::
```

Sin opciones (pregunta abierta con respuesta revelable):

```
::: check
¿Qué pasa con β si ...?
>>> Respuesta.
:::
```

### 2.1 Widgets disponibles

Usar solo estos nombres. Los parámetros son opcionales.

| Nombre | Qué muestra | Parámetros |
|---|---|---|
| `beta-pf` | Deslizador β ↔ P_f con tabla de referencia | — |
| `rs-explorer` | f_R y f_S (normal o lognormal): área de traslape vs P_f real, β Cornell vs exacto | `{"dist":"normal","muR":300,"sigR":30,"muS":200,"sigS":40}` |
| `lognormal` | Conversor μ, δ ↔ λ, ζ; mediana < media; PDF | `{"mu":450,"delta":0.06}` |
| `uspace` | Espacio U 2D: estado límite, u\*, β, α̂, iteraciones HL-RF paso a paso | `{"example":"linear"}` o `{"example":"quadratic"}` |
| `mc-live` | Monte Carlo en vivo: P̂_f vs N, c.o.v. vs N, repeticiones con semillas distintas | `{"beta":3}` |
| `bayes-discrete` | Prior × verosimilitud → posterior (moneda o datos), lote vs recursivo, prior cero | `{"example":"coin"}` |
| `normal-conj` | Conjugado normal–normal: prior, datos, posterior y predictiva | — |
| `target-beta` | β anual ↔ β a T años | — |
| `safety-factor` | θ vs β₀ para normal y lognormal; cota β₀ ≤ 1/δ_R | — |
| `maxmin` | F_max = F_Xⁿ y F_min = 1 − (1 − F_X)ⁿ | — |
| `truncnormal` | Normal truncada en 0 vs normal | — |
| `sorm-curv` | FORM vs SORM (Breitung) según la curvatura κ | — |
| `is-demo` | Importance sampling alrededor del punto de diseño vs CMC | — |
| `method-tree` | Árbol "¿qué método uso?" | — |
| `transform-tree` | Árbol "¿qué transformación (Caso I–IV)?" | — |

### 2.2 Estructura recomendada de un módulo

1. `::: idea`
2. Secciones `##` en orden lógico; en cada una, tarjetas `concept` + `formula` + `trap`/`prof`/`tip` según corresponda.
3. 1–3 widgets donde más ayuden.
4. 3–5 bloques `check` repartidos, no todos al final.
5. Sección final `## Conexiones`, con enlaces a otros módulos.

## 3. Catálogo de conceptos

`app/content/concepts.json` contiene `{ "id": { "module": "M4", "name": "..." } }`. Todo ejercicio (banco o set) usa estos IDs en `concepts`.

## 4. Ejercicios

### 4.1 Tipos de parte

| `type` | Campos | Corrección |
|---|---|---|
| `mc` | `choices: [{id, text}]` | Automática: `answer: "b"` |
| `multi` | `choices` | Automática: `answer: ["a","c"]` |
| `tf` | — | Automática: `answer: true/false` (más la justificación, si `requireJustification`) |
| `numeric` | `unit` (opcional) | Automática: `answer: número`, `tolerance: {"rel":0.02}` o `{"abs":0.001}`. El usuario puede escribir `2/3`, `3.2e-5` o `1-0.9^5` |
| `fill` | — | Claude (`modelAnswer`). Llenar el espacio con una expresión o palabra |
| `short` | — | Claude (`modelAnswer`); la app pide autoevaluación |
| `order` | `choices` (pasos desordenados) | Automática: `answer: ["c","a","b"]` |

Un ítem tiene un solo `type` **o** `type: "multipart"` con `subparts: [ {id, type, prompt, choices?, unit?, points} ]`.

### 4.2 Banco rápido (`app/content/bank.json`)

Arreglo de ítems de una sola parte, con la solución incluida:

```json
{
  "id": "b-M4-001", "module": "M4", "concepts": ["pf-not-overlap"],
  "archetype": "A2", "difficulty": 2, "type": "mc",
  "prompt": "...", "choices": [{"id":"a","text":"..."}],
  "answer": "b", "tolerance": null, "unit": null,
  "modelAnswer": null,
  "explanation": "Por qué (markdown).",
  "trap": "La trampa, si la hay (o null).",
  "source": "S07 ≈2:06 / Parcial Q1.4 / HW3 P1"
}
```

### 4.3 Sets (`data/sets/set-XXX.json`) y soluciones (`data/solutions/set-XXX.json`)

```json
{
  "id": "set-001", "title": "...", "created": "2026-12-15",
  "purpose": "diagnostic|reinforcement|mock|practice",
  "mode": "exam|practice", "timeLimitMin": 60,
  "instructions": "markdown",
  "parts": [{"id":"A","title":"Parte I – Conceptual"}],
  "items": [{
    "id": "s001-q01", "part": "A", "module": "M4", "concepts": ["..."],
    "archetype": "A2", "difficulty": 2, "points": 5, "estMin": 3,
    "source": "...", "type": "mc", "prompt": "...", "choices": [],
    "unit": null, "requireJustification": true, "workspace": true
  }]
}
```

Soluciones, con clave `itemId` o `itemId.subId` para multipart:

```json
{ "s001-q01": { "answer": "b", "tolerance": null,
  "modelAnswer": "markdown", "explanation": "markdown", "trap": "markdown|null",
  "profQuote": "texto — S07 ≈2:06 | null", "studyLink": "#/estudio/M4/pf-not-overlap" } }
```

Arquetipos (A1–A12): PLAN.md §4.3.
