# Plan: aplicación web de estudio para el examen final de Structural Reliability

CIV E 779 Structural Reliability, Fall 2026, Prof. Yong Li (University of Alberta).

Este archivo es la **fuente de verdad** del proyecto. Guarda el contexto, las decisiones y el avance. En cada sesión nueva se lee primero §0 (estado) y §14 (registro). Al terminar cada tarea se actualizan los dos.

---

## 0. Estado actual y próximo paso

**Fecha del examen final: viernes 18 de diciembre de 2026** (lo dijo el profesor en S10 y lo repitió en S13). Hoy es 15-dic: quedan 3 días. Por eso el desarrollo va en un **sprint de examen** (§12) y lo demás queda para después.

| Fase | Contenido | Estado |
|---|---|---|
| F0 | Análisis de todo el material y este plan | ✅ hecho (15-dic) |
| F1 | MVP: esqueleto de la app, motor de ejercicios, guardado en GitHub, Set 001 (diagnóstico) | ✅ hecho (15-dic) |
| F2 | Sección de estudio: 13 módulos, 15 widgets, trampas, nomenclatura, banco rápido, **guía de la hoja resumen**, página del día del examen | ✅ hecho (15-dic) |
| F3 | Ciclo 1: diagnóstico del Set 001 → Set 002 de refuerzo | ⏳ espera las respuestas del usuario |
| F4 | Simulacro final (`sim-001`, ya publicado) + ciclo 2 → Set 003 de confirmación | 🟡 simulacro listo; falta el ciclo 2 |
| F5 | (Después del examen, opcional) pulido | ⏳ |

**App publicada:** https://25adiaz-apps.github.io/phd-civil-ualberta/structural-reliability/final-exam-preparation/app/

**Decisiones tomadas (15-dic):** ver §13.

**Próximos pasos:**
- Usuario:
  1. Pegar el token en Ajustes (PC y iPad).
  2. Resolver el **Set 001** en modo examen.
  3. Usar Estudio, Trampas y Banco rápido.
  4. Escribir la hoja resumen.
- Claude, cuando el usuario avise:
  1. `git -C data pull`.
  2. `python tools/analyze.py set-001` y `python tools/analyze.py bank`.
  3. Leer las respuestas abiertas y las imágenes.
  4. Escribir `data/diagnostics/diag-001.md` y actualizar `data/progress/mastery.json`.
  5. Generar el Set 002 con `data/generators/set_002.py`, siguiendo el modelo de `set_001.py`.
  6. Validar con `python tools/verify_set.py set-002` y hacer push (§11.5).

### Cómo está construido (para sesiones futuras)
- **App** (`app/`): HTML + JS en módulos, sin compilación. Archivos:
  - `js/main.js`: enrutador;
  - `js/pages.js`: páginas;
  - `js/exercises.js`: motor de sets, corrección y subida;
  - `js/widgets.js`: 15 widgets en SVG;
  - `js/render.js`: markdown + KaTeX + bloques `:::`;
  - `js/github.js`: API de contenidos;
  - `js/canvas.js`: lienzo;
  - `js/numerics.js`: Φ, Φ⁻¹, lognormal, parser de expresiones;
  - `sw.js`: PWA, red primero.
- **Contenido** (`app/content/`): `modules/M00–M12.md` (formato en `tools/content-format.md`, encabezado con `+++` y no `---`, por Jekyll), `concepts.json` (143 conceptos), `bank.json` (169 preguntas), `traps.json` (41), `nomenclature.json`, `cheatsheet.md`, `examday.md`.
- **Datos privados** (`data/` = repo `structural-reliability-exam-data`): `sets/`, `solutions/`, `answers/<set>/<intento>/answers.json` + `img/`, `answers/bank-log.json`, `diagnostics/`, `progress/mastery.json`, `generators/`. Los generadores calculan y verifican las claves numéricas en Python.
- **Herramientas** (`tools/`): `verify_set.py` valida un set antes de publicarlo; `analyze.py` resume las respuestas para el diagnóstico.
- **Prueba automática:** servir `app/` con `python -m http.server` y recorrer las rutas con Playwright (en el `.venv`), inyectando el token de `gh auth token` en `localStorage['srx:token']`. Si una prueba sube respuestas al repo privado, hay que borrarlas después.

---

## 1. Objetivo

Una aplicación web que corre desde GitHub Pages, en PC y en iPad, con dos secciones:

1. **Estudio:** todos los conceptos del curso, ordenados por tema, con la nomenclatura del profesor. Cada concepto dice qué es, cuándo se aplica, cuándo no y qué trampa suele poner el profesor. Es interactiva (tarjetas, widgets, preguntas de "predice y verifica"), no texto denso. Las derivaciones van al mínimo: lo importante es entender el concepto y saber usarlo.
2. **Ejercicios con ciclo adaptativo:**
   - Claude genera sets de ejercicios desde VS Code.
   - El usuario los resuelve en la app.
   - Las respuestas se guardan en GitHub.
   - Claude las analiza, hace el diagnóstico y genera el set siguiente para atacar las debilidades.

   Los ejercicios cubren preguntas rápidas de concepto, cálculos cortos, problemas encadenados como los del parcial y análisis de casos ("tengo esto y quiero aquello: ¿qué datos necesito y qué método uso?").

---

## 2. Fuentes analizadas

| Fuente | Ubicación | Notas |
|---|---|---|
| 12 sesiones (diapositivas + transcripciones Otter.ai + notas de terceros) | `files/classes-sessions/sessions.zip` | Para extraerlo hay que corregir la codificación de los nombres (ver §2.1). Las carpetas del zip llevan los temas del sílabo, que **no** coinciden con lo que se dio en cada clase. S01 y S11 no tienen transcripción. |
| Tareas 1–4 | `files/homeworks/` | Leídas completas. |
| Parcial (27-oct, con la corrección del profesor) | `files/mid-term-exam/midterm-exam.pdf` | PDF escaneado; leído como imagen. |
| **Informes de análisis por sesión** | `source-analysis/sessions-XX-YY.md` | Seis informes (≈430 KB en total). Traen los temas reales con páginas de diapositivas, la nomenclatura, citas textuales con minuto, los ejemplos de clase verificados numéricamente, conceptos clave, fórmulas, ≈115 preguntas tipo examen con respuesta y las erratas de las diapositivas. **Son la base para escribir el contenido y los ejercicios.** |

Mazos de diapositivas (únicos): 01 Introduction (79 p.), 02a/02b/02c Fundamentals of Probability (85/34/70), 03 Random Vector (100), 04 Structural Reliability Basics (73), 05a Component Reliability Part 1 (65), 05b Part 2 (45), 06 Stochastic Sampling (105), 07 Statistical Inference (58), 08 AI + Reliability (10, invitado), 09 Applications and Projects (57).

Las notas de terceros (`estudio/` dentro del zip) tienen errores: dicen "open book" en S06, inventan énfasis del profesor en S11 y dan una función de estado límite equivocada. **No usarlas como fuente.**

### 2.1 Cómo re-extraer el material (para sesiones futuras)

```bash
python -I -c "
import zipfile,sys,os
z=zipfile.ZipFile(sys.argv[1]); out=sys.argv[2]
for i in z.infolist():
    n=i.filename
    try: n=n.encode('cp437').decode('utf-8')
    except Exception: pass
    p=os.path.join(out,n)
    if n.endswith('/'): os.makedirs(p,exist_ok=True); continue
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(z.read(i))
" files/classes-sessions/sessions.zip <carpeta_destino>
```

### 2.2 Sesiones reales (lo que se dio en cada fecha)

| Sesión | Fecha | Temas reales | Diapositivas |
|---|---|---|---|
| S01 | sep | Introducción, el problema general de confiabilidad (sin transcripción) | 01 |
| S02 | sep | Eventos, conjuntos, axiomas, inclusión–exclusión, De Morgan, probabilidad condicional | 01 p.73–79, 02a p.1–48 |
| S03 | sep | Teorema de probabilidad total, Bayes, independencia, VA discretas (Bernoulli, Binomial, Poisson) | 02a p.48–85 |
| S04 | sep | VA continuas, modelos de distribución, TLC, momentos, normal, percentiles | 02b, 02c p.1–45 |
| S05 | 29-sep | Ejemplo de peligro sísmico, distribuciones condicionales, funciones de una VA, lognormal, momentos de primer y segundo orden | 02c p.37–70, 03 p.1–23 |
| S06 | 06-oct | Vectores aleatorios, conjunta/marginal/condicional, covarianza, ρ, no correlación ≠ independencia, normal multivariada, Jacobiano | 03 p.20–68 |
| S07 | 13-oct | Funciones de vectores (m<n), funciones lineales y no lineales, primer orden; **inicio de confiabilidad**: g(X), componente vs sistema, P_f ≠ área de traslape, Cornell β | 03 p.65–100, 04 p.1–28 |
| S08 | 20-oct | Formulación ln(R/S), β exacto lognormal, efecto de colas, factores de seguridad (central, nominal, partidos, Lind α=0.75), FOSM, MVFOSM | 04 p.28–73, 05a p.1–17 |
| — | **27-oct** | **Parcial** (2 h) | — |
| S09 | 03-nov | **Revisión del parcial**; falta de invariancia de MVFOSM, Hasofer–Lind, punto de diseño, espacio U, idea de HL-RF | 05a p.17–65 |
| S10 | 17-nov | HL-RF con ejemplos, observaciones sobre HL, propiedades del espacio normal estándar, FORM, Casos I–II de transformación; **anuncio del final**; proyecto (incertidumbre de modelo) | 05a p.48–65, 05b p.1–23 |
| S11 | ~24-nov | (sin transcripción) Rosenblatt, Nataf, normal equivalente, importancia y sensibilidades, SORM; generación de números aleatorios, transformada inversa, aceptación–rechazo, Box–Muller, vectores | 05b p.24–45, 06 p.1–35 |
| S12 | 01-dic | Monte Carlo crudo a fondo (estimador, c.o.v., N requerido), reducción de varianza (variables comunes/antitéticas, de control, LHS), importance sampling, subset simulation, tabla comparativa de métodos | 06 p.36–105 |
| S13 | 08-dic | Inferencia estadística (ajuste, Q-Q, MoM, MLE), Bayes (discreto, recursivo, conjugado), IA + confiabilidad (PINNs), normas y confiabilidad objetivo (ISO 2394, JCSS, CSA S408), calibración de normas | 07, 08, 09 |

---

## 3. Lo que se sabe del examen final

Las citas textuales completas, con su minuto, están en `source-analysis/sessions-12-13.md` §0.

| Aspecto | Lo que dijo el profesor | Fuente |
|---|---|---|
| Fecha | **18-dic-2026, 1:00–2:00 pm**, en el salón de clase de NREF (correo del profesor del 17-dic). El departamento no dejó moverlo a la última clase. | Correo 17-dic; S10 2:01–2:04 |
| Duración | "**less than one hour**". Después vienen ≈2 h de presentaciones de proyectos el mismo día. | S10 2:04:18 |
| Tipo | "**more like a quiz**", "much, much less intense" que el parcial. Su intención: "carry some basic concepts with you". | S10 2:04:18 |
| Estilo | Correo del 17-dic (prevalece): "the final exam (which I think is light) is **focusing on concepts or takeaway messages** from this course. **It is different from the midterm exam**." Antes, en S09, había dicho "similar to this one" [el parcial]. | Correo 17-dic; S09 ≈44–46 min |
| Contenido | "a little bit more related to **structural reliability and stochastic simulations**"; "**not going to ask you to do the stochastic simulations by hand**… but **the concepts, the thinking** will be reflected" | S09 ≈44–46 min |
| Peso | "**only 10%**"; posible "**weight shifting**" a favor del final para quien no le fue bien en el parcial. | S09 ≈44–46 min |
| Pregunta anunciada | Para el **mismo nivel de confiabilidad**, ¿qué β objetivo es mayor, el anual o el de 50 años? También: el β de ULS es mayor que el de SLS. | S13 ≈1:52 |
| Hoja resumen | **Permitida** (confirmado por el usuario): una hoja propia de 1–2 páginas, escrita por uno mismo, sin pegar imágenes de las diapositivas. **No es a libro abierto.** "The exam should not be based on memory." | S06 07:31; usuario |
| Origen de preguntas | "almost every year, one or two exam questions are coming from the students" (preguntas hechas en clase). | S02 ≈59:41 |
| Calificación | "Credit will be given only if your logic is clearly stated." Basta con dejar Φ(−4) o una fracción: "I don't need to see the actual number". Tolera errores de integración si el razonamiento es correcto. | Portada del parcial; S09 12:51, 24:58 |
| Notación | Resta puntos por escribir E1+E2 o E1×E2 en lugar de ∪ y ∩, aunque el concepto esté bien. | S02 ≈45:06 |

**Lo más probable (actualizado con el correo del 17-dic):** un quiz ligero de conceptos y mensajes clave, distinto al parcial. Antes se esperaba algo parecido a la Parte I del parcial (preguntas conceptuales cortas para llenar el espacio, de selección o de respuesta corta) y quizás 1–2 cálculos cortos que se hacen a mano. El peso cae en la segunda mitad del curso.

---

## 4. Análisis del estilo de evaluación del profesor

### 4.1 Estructura del parcial (27-oct, 120 min, 3 problemas)

| Parte | Pregunta | Puntos | Qué evaluaba (según el profesor en S09) |
|---|---|---|---|
| I (30) | Q1.1(a) P(A∣B) con P(A∪B) dada | 5 | Inclusión–exclusión + condicional |
| | Q1.1(b) Viga en sismo: P(F∪S)=0.55, P(F∪S̄)=0.8 → P(F) | 5 | Formular eventos; "either…or" = unión; el condicionamiento implícito ("subjected to an earthquake") aplica a todo |
| | Q1.2(a) "La función de estado límite es una VA X" con PDF normal escrita → P_f | 5 | Reconocer N(16, 4²); P_f = P[g ≤ 0] = Φ(−4) |
| | Q1.2(b) Distancia de seguimiento, exponencial, P[X>d] = 0.674% → d | 5 | "What are we testing? Only CDF." El contexto es decorativo |
| | Q1.3 Y = max(X₁, X₂) iid → F_Y(y) | 5 | Derivar desde la definición de CDF: F_Y = [F_X]² (valor extremo; "last year… nobody got it") |
| | Q1.4 R y S con la misma distribución, θ = 1 → P[R ≤ S] | 5 | Concepto erróneo del área de traslape → **0.5** ("emphasized in the last slide") |
| II | Q2 PDF conjunta c(x+y) en un cuadrado: c, independencia, P[X+Y>10] | 25 | Vectores aleatorios; **para (3) quería la integral doble directa sobre la región**: "None of you choose the simple way" |
| | Q3 Tubería P_R = 2tF_y/D con lognormales; momentos **exactos**, distribución, θ, P_f con la g dada, Cornell vs exacto, θ = 1, MVFOSM | 45 | Cierre del lognormal bajo productos: tomar logaritmos. "Exact" = sin aproximación de primer orden. "Don't use a different limit state function". La última parte (MVFOSM) era de primer orden |

### 4.2 Patrones en tareas y ejemplos de clase

- Cada problema combina **cálculo + "compare" + "discuss/interpret"**: comparar Cornell con exacto, comparar FORM con exacto, explicar por qué interesa la cola inferior, cómo afecta la dependencia positiva, qué variables aportan más varianza.
- Los contextos de ingeniería son siempre los mismos: tubería (presión interna, esfuerzo circunferencial), viga y voladizo, barra de acero, puentes en sismo, inspección y corrosión, pilotes. El parcial Q3 es la combinación de HW3 P2 y HW2 P2.
- Las tareas se califican por esfuerzo y deben ir **a mano**; las preguntas de examen salen de ahí y de las discusiones de clase.
- Escribe preguntas nuevas cada año, enfocadas en lo que más les costó a los estudiantes **ese año**. No recomienda usar exámenes de años anteriores.

### 4.3 Arquetipos de pregunta (las "capciosas")

Cada ejercicio de la app lleva uno de estos arquetipos como etiqueta. El diagnóstico mide el desempeño por arquetipo y por concepto.

| ID | Arquetipo | Ejemplo real | Cómo atacarlo | Trampa |
|---|---|---|---|---|
| A1 | **Contexto decorativo, concepto simple** | Q1.2(b): tráfico → solo la CDF exponencial | Quitar el contexto: ¿qué distribución u operación hay debajo? | Pensar de más |
| A2 | **Concepto erróneo dicho en clase** | Q1.4 traslape; Cornell "wrong in most cases"; no correlación ≠ independencia; mismo β ≠ misma confiabilidad | Repasar la lista de §6 | Responder con la intuición popular |
| A3 | **Reconocer la distribución en una fórmula** | Q1.2(a) PDF normal escrita; PDF lognormal escrita | Leer μ, σ (o λ, ζ) de la fórmula | Escribir Φ((x−16)/4) en lugar de Φ(−4) |
| A4 | **Álgebra de eventos con lenguaje preciso** | Q1.1(b) | Definir eventos con símbolos; "either/or" = ∪; el condicionamiento implícito aplica a todo | Tratar una frase como condicional y otra no ("no solution") |
| A5 | **Derivación corta desde la definición** | Q1.3 max; demostrar que Φ⁻¹(F_X(X)) ~ N(0,1); PDF de la normal truncada; muestreador por transformada inversa | Partir de F_Y(y) = P[Y ≤ y] y traducir el evento | Dejarlo en blanco por no recordar una fórmula |
| A6 | **Elegir el camino simple** | Q2(3): integral doble directa en vez del Jacobiano | P_f = contenido de probabilidad en el dominio de falla: dibujar la región e integrar | Derivar la distribución de Z cuando no hace falta |
| A7 | **Palabra clave que cambia el método** | "exact" → sin primer orden; "jointly normal" dado o no → FORM posible o no; "s.i."; "lognormal" + producto → logaritmos | Subrayar las palabras clave antes de empezar | Usar el método por costumbre |
| A8 | **Problema encadenado** | Q3 (45 pts): cada parte usa la anterior | Hacer primero las partes independientes; no cambiar la g dada | Quedarse sin tiempo en el problema de más peso |
| A9 | **Comparar métodos / cuándo aplica** | MVFOSM vs HL (invariancia); FORM vs SORM vs MCS; IS vs CMC | Tabla de §7 (M9) y árboles de decisión | Recordar el método, no sus supuestos |
| A10 | **Interpretación numérica rápida** | β ↔ P_f; N para un c.o.v. objetivo; c.o.v. con K fallas; Bayes discreto | Valores de referencia en la hoja resumen | Confundir error absoluto con relativo |
| A11 | **Pregunta anunciada** | β objetivo anual vs 50 años; ULS vs SLS | Ver M12 | — |
| A12 | **Pregunta que hicieron los estudiantes** | Lista en `sessions-12-13.md` §0.4 (¿más muestras siempre es más exacto?, ¿solo muestrear en el dominio de falla?, ¿cómo se valida?, Q-Q plot, PINNs, MLE e independencia…) | Saber las respuestas del profesor | — |

---

## 5. Diagnóstico inicial: el parcial del usuario

El detalle es privado y está en el repo de datos: `data/diagnostics/diag-000-midterm.md` (pregunta por pregunta, con las respuestas de referencia de Q3 verificadas en Python).

**Debilidades que el Set 001 vuelve a evaluar (con otro disfraz):**
1. Derivaciones cortas desde la definición: máximo y mínimo de n VA, transformada inversa (A5).
2. Conceptos erróneos dichos en clase: traslape, exactitud de Cornell, ρ = 0 (A2).
3. Elegir el camino simple: integral directa sobre la región de falla (A6).
4. Productos de lognormales cuando aparece la palabra "exact" (A7).
5. Ritmo en problemas encadenados: repartir el tiempo según los puntos (A8).

---

## 6. Catálogo de trampas y conceptos erróneos (el profesor los repite)

Cada uno tiene ficha en la página "Trampas" de la app y al menos un ejercicio.

1. **P_f no es el área de traslape** de f_R y f_S. Con R y S idénticas, P_f = 0.5 (S07, parcial).
2. **Cornell β = μ_Z/σ_Z es "wrong in most cases"**. Φ(−β) es exacto solo si Z es normal: R, S conjuntamente normales con Z = R − S, o R, S lognormales con Z = ln(R/S) (S07–S08).
3. **No correlación no implica independencia**, salvo para conjuntamente normales. ρ mide solo dependencia lineal (S06).
4. **Marginalmente normal no implica conjuntamente normal** (S07).
5. **E[g(X)] ≠ g(E[X])** salvo si g es lineal. El cuadrado medio no es el cuadrado de la media (S04–S05).
6. **Indicar siempre el soporte de Y** al derivar f_Y: "you are going to lose points" (S05, S07).
7. **Falla no significa falla física**: es no cumplir la función deseada (S07).
8. **Componente vs sistema depende del número de funciones de estado límite**, no de si el objeto es una viga o un edificio (S07).
9. **La g no es única**. Al escribirla distinto, MVFOSM da β distintos (falta de invariancia); HL da el mismo (S08–S09).
10. **El punto de diseño es el punto más cercano al origen en el espacio U**, no en X. En X, el vector desde μ hasta x* no es perpendicular a la superficie (S09).
11. **Con solo μ_X y C_X no se puede hacer FORM**: solo se obtiene β_HL, y Φ(−β_HL) es "ad hoc, not true". "Don't waste your time" (S10).
12. **Mismo β no implica misma confiabilidad** (falta de comparabilidad: curvatura; S10). Equivalente: θ constante no da β constante si cambian los c.o.v. (S08).
13. **El error de FORM tiene "two things"**: no linealidad de g en X y no normalidad de X (S10).
14. **"Which SORM?"**: SORM es una familia (Breitung, Hohenbichler–Rackwitz, Tvedt) (S10).
15. **u\* y α̂ dependen del orden de las variables**; x\*, β_HL y γ no (S10). Rosenblatt también depende del orden (S11).
16. **P̂_f es una variable aleatoria; P_f es determinística** (S12, más de 4 veces).
17. **Más muestras no da un resultado monótonamente mejor**; lo que baja es la varianza (S12).
18. **Error absoluto pequeño no implica error relativo pequeño** cuando P_f es pequeña (S12).
19. **El Monte Carlo crudo no requiere transformar al espacio normal estándar**: "don't bother" (S12).
20. **Importance sampling sin pesos** (muestrear solo en el dominio de falla) da P_f ≈ 1, "very biased, very wrong" (S12).
21. **El β objetivo depende del periodo de referencia**: anual mayor que 50 años para el mismo nivel. ULS mayor que SLS. Usar β de ULS para SLS es "absolutely wrong" (S13).
22. **"Effect of factored loads, not factored load effects"** cuando el análisis es no lineal (S13).
23. **Un diseño conservador no es un buen diseño**: importa la consistencia de la confiabilidad (S13).
24. **Calibración (problema inverso: β₀ → factores) vs evaluación (problema directo: factores → β)**. "Even in literature, some people confuse these two" (S08, S13).
25. **β₀ ≤ 1/δ_R**: la incertidumbre de la resistencia limita la confiabilidad alcanzable con cualquier θ (S08).
26. **Prior cero = irreversible**: "we cannot learn what we have ruled out" (S13).
27. **En estructuras existentes se actualiza f'c y f_y** con ensayos; no se usan las distribuciones de diseño (S13).
28. **Confundir P[A∣B] con P[B∣A]** (falacia del fiscal) y olvidar la tasa base (prior) (S02–S03).
29. **Independencia vs mutuamente excluyentes**: son "completely different"; dos eventos m.e. con probabilidad no nula son dependientes (S03).
30. **Normal para variables positivas**: justificar que P(X<0) es despreciable o usar normal truncada o lognormal ("can be a very good exam question", S04).
31. **Valor característico al 5%: μ − 1.645σ**, "not 1, not 2" (S04).
32. **Lognormal: revisar si el dato es de X o de ln X**. λ ≠ ln μ (S05).

---

## 7. Mapa de estudio (módulos en orden lógico)

Prioridad para el final: ★★★ muy probable · ★★ probable · ★ contexto. El orden es lógico para estudiar de cero. En el sprint (§12) se construye primero lo de mayor prioridad.

Para cada módulo, la app muestra:
- "En 30 segundos" (la idea central).
- Tarjetas de concepto, cada una con **Qué es · Cuándo aplica · Cuándo NO · Trampa · Lo que dijo el profesor** (cita con sesión y minuto).
- "Fórmulas para USAR", con el significado de cada símbolo al tocarlo y la marca "no memorizar la derivación" cuando aplica.
- Uno o dos widgets.
- 2–4 preguntas de "predice y verifica".
- Enlace a los ejercicios del módulo.

**M0. El mapa del curso** ★★★
- El problema central: P_f = P[g(**X**) ≤ 0] = ∫_{g(x)≤0} f_**X**(x) dx.
- Las tres familias de métodos: integración directa, métodos analíticos aproximados (FOSM/FORM/SORM) y muestreo estocástico.
- Qué información pide cada una.
- Widget: **árbol "¿qué método uso?"**.

**M1. Eventos y probabilidad** ★★
- Contenido:
  - S, eventos, ∪ ∩ Ē (nunca + ni ×; con paréntesis).
  - m.e., c.e., partición.
  - De Morgan e inclusión–exclusión (el profesor dijo "remember").
  - P[B∣A], regla de la cadena (es la base de subset simulation).
  - TPT ("divide and conquer"), Bayes y tasa base.
  - s.i. vs m.e.; independencia de 3 eventos.
- Trampas 28 y 29.

**M2. Variables aleatorias y distribuciones** ★★
- Contenido:
  - PMF, PDF, CDF y CCDF G_X; P[X=x] = 0 no significa imposible.
  - Momentos E, Var, δ, γ, κ.
  - Modelos: Bernoulli, Binomial, Poisson, Geométrica, Uniforme, Exponencial, Normal, Lognormal, Gumbel, Weibull, y cuál usar en cada caso.
  - Reconocer la normal y la lognormal escritas.
  - Percentiles (1.645) y normal truncada.
- Trampas 5, 30, 31 y 32.
- Widgets: **conversor lognormal** (μ, δ ↔ λ, ζ; mediana < media) y normal truncada.

**M3. Funciones de variables aleatorias y vectores aleatorios** ★★
- Contenido:
  - f_Y con |1/g'| y su soporte; funciones no monótonas.
  - **Máximo y mínimo de n VA iid**: F_max = F_Xⁿ, F_min = 1 − (1 − F_X)ⁿ.
  - Conjunta, marginal y condicional; independencia; Cov, ρ; C = D R D.
  - Normal bivariada (5 parámetros) y normal condicional.
  - Jacobiano (m = n y m < n con variables auxiliares).
  - Funciones lineales: momentos exactos μ_Y = Aμ + b, C_Y = A C Aᵀ, **sin olvidar el término de correlación**.
  - Primer orden: μ ≈ g(μ), σ² ≈ ∇g C ∇gᵀ; segundo orden para la media.
  - Producto de lognormales → lognormal (tomar logaritmos).
- Trampas 3, 4, 5 y 6.
- Widget: max/min de n VA.

**M4. Fundamentos de confiabilidad** ★★★
- Contenido:
  - Falla y estado límite (ULS, SLS); g(X) no es única; componente vs sistema.
  - P_f como integral sobre el dominio de falla; R–S por integración directa = TPT (∫F_R(s) f_S(s) ds).
  - **No es el área de traslape** (cotas A₁A₂ < P_f < A₁ + A₂ − A₁A₂).
  - Z = R − S, U estandarizada, Cornell β y cuándo es exacto.
  - Formulación ln(R/S) para lognormales.
  - β ↔ P_f (tabla) y **efecto de colas** (mismos momentos, distinta P_f).
  - Reportar el error en β y en P_f (3% vs 50%).
  - Variables que cambian en el tiempo → máximo en el periodo de referencia.
- Trampas 1, 2, 7, 8 y 9.
- Widgets: **β ↔ P_f** y **explorador R–S** (traslape vs P_f real; normal vs lognormal).

**M5. Factores de seguridad y formatos de diseño** ★★
- Contenido:
  - θ central: fórmula normal y lognormal θ = e^{β₀√(δ_R²+δ_S²)}.
  - β(θ) = (θ − 1)/√(θ²δ_R² + δ_S²); cota β₀ ≤ 1/δ_R.
  - θ_n nominal (< θ); R_n = μ(1 − kδ), S_n = μ(1 + kδ).
  - Factores partidos φ̄_R = 1 − β₀αδ_R, γ̄_S = 1 + β₀αδ_S con **Lind α = 0.75** (aproximación; ≠ α̂).
  - Factores de carga partidos (α²); versiones lognormales.
  - Por qué se parten los factores (modularidad entre normas de material; varias cargas).
  - Calibración vs evaluación.
- Trampas 12, 24 y 25.
- Widget: θ vs β para varios δ, normal vs lognormal.

**M6. FOSM, MVFOSM y Hasofer–Lind** ★★★
- Contenido:
  - Información incompleta X ~ (μ_X, C_X).
  - FOSM linealizando en x₀ arbitrario; **MVFOSM** en la media ("remember this name"; todos obtienen el mismo número).
  - Falta de invariancia (Ditlevsen 1973) y de comparatividad.
  - Correcciones que llevan a **HL**: linealizar en un punto de la superficie, el más cercano al origen.
  - Espacio U estandarizado U = L⁻¹D⁻¹(X − μ); **punto de diseño** u\*, x\*.
  - β_HL = ‖u\*‖ = b₀/‖b‖; α̂ = −∇ḡ/‖∇ḡ‖; u\* = βα̂.
  - Regla de actualización **HL-RF**: u⁽ⁱ⁺¹⁾ = [α̂·u⁽ⁱ⁾ + ḡ/‖∇ḡ‖]α̂, con dos criterios de convergencia.
  - La primera iteración desde la media da β_MVFOSM. Converge en un paso si g es lineal y no siempre converge en general.
  - P_f "ad hoc".
  - Para g lineal: HL = Cornell = MVFOSM.
  - Falta de completitud y de comparabilidad (figuras A/B/C); dependencia del orden.
- Trampas 9, 10, 11, 12 y 15.
- Widget: **espacio U 2D** (estado límite lineal o curvo, u\*, β, α̂, iteraciones HL-RF paso a paso).

**M7. FORM y SORM** ★★★
- Contenido:
  - FORM requiere la **distribución completa**.
  - ¿Por qué el espacio normal estándar? Cinco propiedades: semiespacio → FORM, paraboloide → SORM, polígono → sistema en serie, esfera → χ².
  - **Casos de transformación** (tabla de decisión):

    | Caso | Información disponible | Transformación | ¿Exacta? |
    |---|---|---|---|
    | I | Conjuntamente normal | Lineal, igual que FOSM | Sí |
    | II | Independientes | U_i = Φ⁻¹(F_Xi(X_i)) | Sí; demostrar que es N(0,1) |
    | III | Conjunta completa | Rosenblatt | Sí; depende del orden |
    | IV | Marginales + ρ | Nataf | No: aproximada, ρ₀ ≠ ρ |

  - Normal equivalente (a′, b′ = μ′, σ′, Rackwitz–Fiessler).
  - Con X no normal, u\*_FORM ≠ u\*_HL; el Jacobiano se recalcula en cada iteración.
  - Fuentes de error y cuándo FORM es exacto.
  - Importancia α̂ (Σα̂² = 1; signo + demanda, − capacidad).
  - Sensibilidades ∂β/∂θ, ∂P_f/∂θ = −φ(β)∂β/∂θ.
  - SORM: curvaturas κ_i, Breitung P ≈ Φ(−β)Π(1 + βκ_i)^(−1/2); κ > 0 (dominio de falla convexo) ⇒ P_SORM < P_FORM; "which SORM?".
  - Procedimiento JCSS en 5 pasos.
  - Sistema en serie (viga a flexión + cortante).
- Trampas 11, 13, 14 y 15.
- Widgets: **árbol de casos de transformación** y comparabilidad FORM/SORM según curvatura.

**M8. Simulación estocástica: generar muestras** ★★
- Contenido:
  - Pseudoaleatorios: LCG, semilla, periodo, repetibilidad ("ALWAYS use rand()").
  - **Transformada inversa** X = F⁻¹(U) (exponencial, Weibull con exponente 1/β).
  - Aceptación–rechazo (eficiencia 1/M) y Box–Muller (idea).
  - Normal multivariada X = LZ + μ (Cholesky de C).
  - Vectores dependientes por condicionales (gemelo de Rosenblatt).
- Trampas: erratas del Weibull y del LCG.

**M9. Monte Carlo para confiabilidad** ★★★
- Contenido:
  - Indicador I(x); P_f = E[I(X)]; P̂_failure = K/N.
  - K ~ Binomial; estimador insesgado y consistente.
  - **δ[P̂_f] = √((1−P_f)/(N P_f)) ≈ 1/√(N P_f) ∝ 1/√N**, independiente de la dimensión.
  - **N ≈ (1−P_f)/(P_f δ²) ≈ 100/P_f para δ = 0.1**.
  - IC 95%; reportar siempre el c.o.v. y la convergencia (como un estudio de malla de EF).
  - El costo está en evaluar g (EF), no en generar números.
  - MCS como "verdad" respecto al modelo.
  - **Tabla comparativa** FOSM / FORM / SORM / CMC:

    | | FOSM | FORM | SORM | CMC |
    |---|---|---|---|---|
    | Información | 2º momento | Distribución completa | Distribución completa | Distribución completa |
    | g | Gradiente | Gradiente | Gradiente + Hessiano | Solo evaluaciones |
    | Transformación | Lineal | Isoprobabilística | Isoprobabilística | Ninguna |
    | Resultado | β (sin P_f) | β, P_f | P_f | P_f |
    | Sensibilidad | Sí | Sí | Sí | No |
    | Precisión | Baja | Depende | Mejor | Depende de N |
    | Costo | Mínimo | Bajo | Medio | Alto |
    | Robustez | Robusto | Puede no converger | Puede no converger | "Super robust" |

- Trampas 16, 17, 18 y 19.
- Widget: **Monte Carlo en vivo** (P̂_f vs N, c.o.v. vs N en log-log, "12 estudiantes con semillas distintas").

**M10. Reducción de varianza y métodos avanzados** ★★
- Contenido:
  - Variables comunes (para diferencias) y antitéticas (para sumas). Ojo: la diapositiva p.60 lo dice al revés.
  - Variable de control: Var = (1 − ρ²)Var; bifidelidad.
  - Estratificado (idea); LHS ("a little better").
  - **Importance sampling**: pesos φ/h, h centrada en el punto de diseño de FORM, h^opt impráctico, h ≠ 0 en todo el dominio de falla, mezcla defensiva.
  - **Subset simulation**: producto de probabilidades condicionales, p_s = 0.1, niveles ≈ log₁₀(1/P_f), MCMC.
  - CE-IS, NAIS, DS, LS y OPS: solo saber que existen.
- Trampa 20.
- Widget: IS vs CMC alrededor del punto de diseño.

**M11. Inferencia estadística y Bayes** ★★
- Contenido:
  - Probabilidad (modelo → datos) vs estadística (datos → modelo).
  - Ajuste: histograma, **Q-Q plot**, KS/AD (idea), AIC/BIC (menor es mejor).
  - Incertidumbre de modelo y de parámetros.
  - MoM; **MLE** (supone datos i.i.d.; se usa el logaritmo por comodidad).
  - Bayes discreto por lote = recursivo (el orden no importa).
  - **Prior cero irreversible**.
  - **Conjugado normal–normal**: μ″ ponderado por varianzas, σ″² = 1/(1/σ′² + n/σ²), predictiva σ̃² = σ² + σ″².
  - Estructuras existentes; actualización bayesiana de modelos de EF.
- Trampas 26 y 27.
- Widgets: **Bayes discreto** (barras prior × verosimilitud → posterior) y conjugado normal.

**M12. Riesgo, normas y confiabilidad objetivo** ★★★ (incluye la pregunta anunciada)
- Contenido:
  - Riesgo = Σ P_i C_i ≠ confiabilidad.
  - ISO 2394: decisiones informadas por riesgo / basadas en confiabilidad / semi-probabilísticas, y cuándo usar cada una.
  - LQI, ALARP (idea).
  - **β objetivo: anual (ULS 4.7) > 50 años (3.8)** para el mismo nivel, con P_f,T ≈ 1 − (1 − P_f,1)^T.
  - ULS > SLS (consecuencias).
  - Tabla JCSS: más consecuencia → más β; mayor costo relativo de la seguridad → menos β.
  - CSA S408 se basa en FOSM ("be careful").
  - Formato φR_n ≥ Σγ_i S_i; "effect of factored loads".
  - Atributos: simplicidad, **consistencia**, optimalidad, adaptabilidad.
  - Calibración (min Σw(β − β₀)²) vs evaluación (k × m × n análisis).
  - **Incertidumbre de modelo** θ = R_test/R_model (sesgo; no cambiar un modelo de norma sin recalibrar).
  - IA: clasificador o sustituto; crítica del profesor (error no cuantificado con P_f pequeña); PINNs (entrenadas con la ecuación gobernante + condiciones de borde, sin datos; dan gradientes para FORM).
  - PBEE: IM → EDP → DM → DV (TPT).
- Trampas 21, 22, 23 y 24.
- Widget: **β anual ↔ β a T años**.

---

## 8. Nomenclatura del profesor (usar siempre)

Tabla completa por sesión en `source-analysis/*` §2. Resumen global:

| Concepto | Notación del profesor | Notas |
|---|---|---|
| Probabilidad | **P[·]** con corchetes; P[B∣A] | |
| Complemento, unión, intersección | Ē (también F^c), ∪, ∩ (abreviatura E₁E₂) | **Nunca + ni ×** |
| Abreviaturas | s.i., m.e., c.e., m.e.c.e., TPT | |
| Variable aleatoria | X (mayúscula), valor x; vector **X** en negrita | |
| PMF / PDF / CDF / CCDF | p_X(x) / f_X(x) / F_X(x) / G_X(x) = 1 − F_X(x) | Conjunta f_XY(x, y), f_**X**(**x**) |
| Momentos | E[·], Var[·], μ_X, σ_X, δ_X (c.o.v.), γ_X, κ_X | |
| Dependencia | Cov[X,Y], ρ_XY, **C**_X = **D**_X **R**_X **D**_X, Cholesky **L**_X | |
| Distribuciones | N(μ, σ²) (2º parámetro = varianza), **LN(λ, ζ²)** con λ = μ_lnX, ζ = σ_lnX, B(n,p), Po(λ) | Φ, φ, Φ⁻¹ |
| Jacobiano | **J**_y,x, **J**_x,y | |
| Estado límite | **g(X)**, "limit-state function / performance function"; falla g ≤ 0; Ω_failure; superficie g = 0 | |
| Probabilidad de falla | **P_failure** (diapositivas) / **P_f** | Confiabilidad = 1 − P_f |
| Resistencia, carga | **R**, **S** | |
| Margen de seguridad | **Z = R − S** (Z, no M); Z = ln(R/S) "safety factor formulation" | U = (Z − μ_Z)/σ_Z estandarizada (no necesariamente normal) |
| Índice de confiabilidad | **β**; β_Cornell = μ_Z/σ_Z; β_MVFOSM; β_HL; β_FORM; β_SORM; β₀ objetivo | P_f = Φ(−β), β = −Φ⁻¹(P_f) |
| Factores de seguridad | **θ** central (también k, r = μ_R/μ_S); θ_n nominal; R_n, S_n; φ̄_R, γ̄_S (sobre medias); φ_R, γ_S (sobre nominales); **α = 0.75** de Lind | |
| Espacio estándar | U; **ḡ(u)** ("g bar"); **u\***, **x\*** punto de diseño; **α̂** vector unitario hacia la falla; b₀, **b**; a₀, **a**; ε₁, ε₂ | No le gusta llamarlo "MPP" en el contexto de segundo momento |
| Transformaciones | Case I–IV; Rosenblatt; NATAF con **R**₀, **L**₀, Z; normal equivalente a′, b′ (μ′, **D**′) | |
| SORM | κ_i curvaturas principales; Breitung; Hohenbichler–Rackwitz; Tvedt | |
| Monte Carlo | **I(x)** indicador; **P̂_failure** = K/N; **K** contador de fallas; **N**; **δ[P̂_f]**; Ψ_n; S²_P(N); h(u) densidad de IS; p_s (subset) | |
| Bayes | prior / likelihood / posterior; Θ, θ; f′ prior, **f″ posterior** (doble prima), predictiva con tilde; L(θ) | |
| Normas | Risk = Σ P_i C_i; β_target; ULS/SLS; ISO 2394; JCSS; CSA S408; φR_n ≥ Σγ_i S_i | |
| Error de modelo | θ = R_test/R_model ("bias factor") | |

**Choques de notación** (señalarlos en la app):

| Símbolo | Significados |
|---|---|
| θ | factor de seguridad central / error de modelo / parámetro bayesiano |
| α | Lind 0.75 / α̂ / parámetro de Gumbel |
| β | índice de confiabilidad / tasa de la exponencial (ejemplo M₁ + M₂) / forma de Weibull |
| R | resistencia / riesgo / matriz de correlación **R**_X |
| Ω | dominio / estimador mejorado Ω_n |
| ρ | correlación / razón de costos de JCSS |
| λ | parámetro lognormal / tasa de Poisson |
| δ | c.o.v. / umbral δ_k de subset simulation |

---

## 9. Erratas de las diapositivas (la app nunca las copia)

Detalle en `source-analysis/*`. Las más importantes:
- **03 p.63:** NATAF con f_Xi dentro de Φ⁻¹; debe ser la CDF F_Xi.
- **04 p.16:** el límite superior ∫₀ˢ debe ser ∫₀^∞.
- **04 p.23:** U ≤ −σ_Z/μ_Z debe ser U ≤ −μ_Z/σ_Z.
- **04 p.43:** μ_I = 8×10⁻⁵ debe ser 8×10⁻⁴.
- **05a p.12/p.65:** a Cornell y MVFOSM les falta la √ del denominador.
- **05a p.23–25:** MVFOSM de la barra de acero con unidades mezcladas (N/kN). Los valores correctos son β₁ = 2.43 y β₂ = 2.92 (la diapositiva dice 2.63 y 3.57); HL = 2.506 para las dos.
- **05b p.38:** β_SORM = Φ⁻¹(1 − P_SORM).
- **06 p.21:** Weibull con exponente 1/β.
- **06 p.12:** LCG con floor((ax + c)/m).
- **06 p.44:** E[K] = N·P_f.
- **06 p.52:** el eje dice E[X³]; es E[X⁴] = 3.
- **06 p.60:** las antitéticas son para sumas.
- **07 p.25:** 0.5094 debe ser 0.5904.
- **07 p.31:** f_y1 debe ser f_y2.
- **02b/02c:** a la PDF normal le falta el signo menos; las etiquetas sesgado/insesgado de la varianza muestral están invertidas; asimetría y curtosis deben dividirse por σ³ y σ⁴; (2k−1)!! es el doble factorial.
- **02c p.63–67, ejemplo de la tubería:** la tabla de P_f usa D en metros.
- **Transcripción S07:** "β = 1 ↔ 50%" es incorrecto; β = 0 ↔ 50%.

---

## 10. Diseño de la aplicación

### 10.1 Hosting y arquitectura

- **GitHub Pages ya está activo** en el repo `25adiaz-apps/phd-civil-ualberta` (rama main, raíz, build legacy con Jekyll). La app queda en:
  `https://25adiaz-apps.github.io/phd-civil-ualberta/structural-reliability/final-exam-preparation/app/`
  No hay que configurar nada. Jekyll ignora los archivos que empiezan con `_`, así que no se usan.
- **Sitio estático sin compilación**: HTML + CSS + JavaScript en módulos ES. Se edita directamente desde VS Code y no hace falta instalar nada.
- Librerías por CDN con versión fija:
  - **KaTeX** para las fórmulas.
  - **markdown-it** para el contenido escrito en Markdown.
  - **JSXGraph** para los widgets: deslizadores, puntos arrastrables y funciones, con soporte táctil en iPad. Alternativa: SVG propio si pesa demasiado; se decide en F1.
  - Funciones numéricas propias en `numerics.js`: Φ, Φ⁻¹ (Acklam), lognormal, generador con semilla (mulberry32), HL-RF 2D, Monte Carlo.
- **PWA**: un manifest y un service worker permiten "Agregar a pantalla de inicio" en el iPad y usar la app sin conexión. Las respuestas se guardan localmente y se sincronizan al volver la conexión.
- **iPad y PC:**
  - Diseño adaptable; objetivos táctiles de al menos 44 px.
  - Nada que dependa del "hover": los tooltips se abren con un toque.
  - Teclado numérico (`inputmode="decimal"`).
  - Tema claro y oscuro.
  - Cada ejercicio admite tres formas de registrar el procedimiento, a elección del usuario:
    - **lienzo** para Apple Pencil o mouse (pointer events con presión), que se guarda como PNG;
    - **foto del papel** (`<input type="file" accept="image/*" capture>`), reducida antes de subirla;
    - **texto** (respuesta + justificación corta).
- Página de **herramientas**: calculadora Φ / Φ⁻¹, tabla β ↔ P_f y conversor lognormal. Sirven para estudiar; en el examen se usa la hoja resumen.

### 10.2 Secciones de la app

1. **Inicio (panel):**
   - Días que faltan para el examen.
   - Dominio por módulo, según `mastery.json`, que actualiza Claude.
   - Set pendiente y último diagnóstico.
   - Botón de sincronizar.
2. **Estudio:** módulos M0–M12 (§7) con tarjetas, widgets y preguntas de "predice y verifica". Cada módulo indica su prioridad (★) y su estado de dominio.
3. **Trampas del profesor:** el catálogo de §6 como fichas con ejemplo y ejercicio rápido. Es el repaso de la última noche.
4. **Ejercicios:** lista de sets (diagnóstico, refuerzo, simulacro) con su estado. Dos modos:
   - **Práctica:** corrección después de cada ítem.
   - **Examen:** cronometrado; la corrección llega al final.
5. **Banco rápido:** preguntas cortas aleatorias de un banco fijo, con repetición espaciada local. No necesita a Claude. Semilla: las ≈115 preguntas tipo examen de los informes.
6. **Simulacro final:** quiz cronometrado de 45–50 min con el formato del final (§3).
7. **Mi hoja resumen:** guía de qué poner en las 1–2 páginas escritas a mano, con lista de verificación. La hoja la escribe el usuario, como exige el profesor.
8. **Nomenclatura y glosario:** tabla de §8, con buscador.
9. **Ajustes:** token de GitHub, exportar o importar respuestas, tema.

### 10.3 Idioma (decidido)

- **Todo en español**: estudio, enunciados de ejercicios y retroalimentación.
- La **notación y los nombres de los métodos son los del profesor**: g(X), P_f, β, FORM, MVFOSM, HL-RF, P̂_failure, etc.
- La primera vez que aparece un término técnico va con su nombre en inglés, que es el que verá en el examen: "función de estado límite (limit-state function)", "punto de diseño (design point)".
- Las palabras clave de los enunciados del profesor se muestran también en inglés, porque el examen viene en inglés: *exact, jointly normal, statistically independent, either… or*.

---

## 11. Sistema de ejercicios adaptativo

### 11.1 Ciclo

```
Claude (VS Code)                     Usuario (app, PC/iPad)
1. genera sets/set-00N.json   ──push──►  2. resuelve (respuesta + confianza + tiempo
   + solutions/set-00N.json                 + procedimiento en el lienzo)
                                          3. "Enviar" → commit vía API de GitHub
4. git pull; tools/analyze.py  ◄─pull──     answers/set-00N/attempt-K.json (+ PNG)
5. lee respuestas abiertas e imágenes
6. escribe diagnostics/diag-00N.md
   y actualiza progress/mastery.json
7. genera set-00N+1 (refuerzo dirigido)  ──push──► 8. la app muestra el diagnóstico y el set nuevo
```

### 11.2 Tipos de ítem

| Tipo | Uso | Corrección |
|---|---|---|
| `mc` / `multi` | Concepto, selección de método | Automática |
| `tf` + justificación | Trampas (A2) | Automática (V/F) + Claude revisa la justificación |
| `fill` | Llenar el espacio, como la Parte I del parcial | Automática si es número o expresión simple; si no, Claude |
| `numeric` | Cálculo corto (tolerancia relativa) | Automática |
| `short` / `open` | Explicar, comparar, interpretar | Claude (la app muestra la respuesta modelo y pide autoevaluación ✔/~/✘) |
| `method` | Análisis de caso: datos que faltan + método aplicable (casillas) + justificación | Mixta |
| `order` | Ordenar pasos (p. ej. HL-RF, MCS) | Automática |
| `derive` | Derivación corta (A5), escrita en el lienzo | Claude (lee la imagen) |
| `multipart` | Problema encadenado (A8) con partes de varios tipos | Por parte |

En cada ítem se registra:
- **la respuesta**;
- **la confianza** (1 adivinando · 2 dudoso · 3 seguro);
- **el tiempo**;
- si se pidió una pista;
- el lienzo.

**Confianza alta con respuesta incorrecta = concepto erróneo**, que tiene la máxima prioridad de refuerzo.

### 11.3 Esquemas de datos

`sets/set-001.json`
```json
{
  "id": "set-001", "title": "Diagnóstico inicial", "created": "2026-12-15",
  "purpose": "diagnostic", "mode": "exam", "timeLimitMin": 60,
  "parts": [{"id": "A", "title": "Parte I – Conceptual"}, {"id": "B", "title": "Parte II – Problemas cortos"}],
  "items": [{
    "id": "s001-q01", "part": "A", "type": "fill",
    "module": "M4", "concepts": ["pf-not-overlap"], "archetype": "A2",
    "difficulty": 2, "points": 5, "estMin": 3,
    "source": "isomorphic to Midterm Q1.4; stated in S07 ≈2:06",
    "prompt": "Markdown + LaTeX (español)",
    "answerFormat": {"kind": "number", "unit": null},
    "requireJustification": true, "workspace": true
  }]
}
```

`solutions/set-001.json`: solo se carga después de enviar.
```json
{ "s001-q01": { "answer": 0.5, "tolerance": {"rel": 0.01},
  "modelAnswer_es": "…", "explanation_es": "…", "trap_es": "…",
  "profQuote": "S07 ≈2:06 …", "studyLink": "M4#overlap" } }
```

`answers/set-001/attempt-1.json`: lo escribe la app.
```json
{ "setId": "set-001", "attempt": 1, "device": "iPad", "startedAt": "…", "submittedAt": "…",
  "items": { "s001-q01": { "response": "0.5", "justification": "…", "confidence": 3,
    "timeSec": 95, "hint": false, "auto": {"correct": true, "score": 5},
    "self": null, "canvas": "img/s001-q01-canvas.png", "photo": "img/s001-q01-photo.jpg" } } }
```

`progress/mastery.json`: lo escribe Claude.
```json
{ "updated": "…", "concepts": { "pf-not-overlap": { "status": "weak|learning|solid|unseen",
  "evidence": ["set-001/q01 ✘ conf 3"], "nextReview": "set-002" } },
  "archetypes": { "A5": "weak" }, "modules": { "M4": 0.6 } }
```

`content/concepts.json`: catálogo de ≈80 conceptos con ID, módulo y nombre. Une el estudio, los ejercicios y el dominio.

### 11.4 Reglas para generar ejercicios "al estilo del profesor"

1. Cada ítem tiene **un concepto central** y un arquetipo (§4.3). El contexto de ingeniería es de la casa: tubería, viga, barra de acero, puente en sismo, pilotes, corrosión.
2. Al menos el 30% de cada set son **trampas del catálogo de §6**, con otro disfraz.
3. Los números se pueden hacer a mano. Se aceptan respuestas como Φ(−β) o fracciones, igual que en el examen.
4. Se incluyen partes de "**compare / discuss / justify**" y casos "**¿qué datos te faltan / qué método aplica?**".
5. **Variantes isomorfas** para volver a evaluar un error: mismo concepto con otro contexto y otros números. También **variantes inversas**: dada la respuesta, encontrar el parámetro.
6. Mezcla típica de un set:
   - ≈40% conceptual corto (mc, tf, fill);
   - ≈30% cálculo corto;
   - ≈20% análisis de caso o elección de método;
   - ≈10% derivación corta.

   Cada ítem trae su tiempo estimado; un set dura 30–60 min.
7. Composición de los sets de refuerzo:
   - ≈60% a conceptos débiles;
   - ≈25% de repaso espaciado de lo ya dominado;
   - ≈15% de conceptos no evaluados.
8. **Todas las claves numéricas se verifican en Python** (`tools/verify_set.py`, con scipy) antes de publicar.
9. Nunca se usan valores de las erratas de §9.
10. Notación estricta de §8: P[·], ∪ ∩, Z = R − S, β, g ≤ 0.

### 11.5 Protocolo del diagnóstico (Claude)

1. `git pull` del repositorio de datos.
2. `python tools/analyze.py set-00N` genera tablas de:
   - acierto por concepto, arquetipo y módulo;
   - calibración (confianza vs acierto);
   - tiempo vs tiempo estimado.
3. Leer las respuestas abiertas, las justificaciones y los PNG del lienzo para evaluar el razonamiento, no solo el número.
4. Escribir `diagnostics/diag-00N.md` en español:
   - resumen;
   - fortalezas;
   - debilidades con evidencia;
   - conceptos erróneos detectados;
   - qué estudiar (enlaces a módulos de la app);
   - qué evaluará el set siguiente.
5. Actualizar `progress/mastery.json`.
6. Generar, verificar y publicar el set siguiente; registrar el ciclo en §14.

### 11.6 Guardado de respuestas (decidido)

- **Repo privado de datos:** `25adiaz-apps/structural-reliability-exam-data`, creado el 15-dic.
  - Localmente está clonado en `final-exam-preparation/data/`, que va en el `.gitignore` del repo público.
  - Ahí viven sets, soluciones, respuestas, diagnósticos y `mastery.json`.
  - El parcial con la nota (`diagnostics/diag-000-midterm.md`) también está ahí y no en el repo público.
- **La app pública lee y escribe ese repo con la API de GitHub** (Contents API) usando un **token fine-grained**. El token se guarda en el `localStorage` de cada dispositivo (se pega una vez en Ajustes) y nunca en el código ni en el chat. Para crearlo:
  1. GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate new token.
  2. Resource owner: `25adiaz-apps`. Expiration: custom, 31-dic-2026.
  3. Repository access: **Only select repositories** → `structural-reliability-exam-data`.
  4. Permissions → Repository permissions → **Contents: Read and write** (Metadata: read se agrega solo).
  5. Copiar el token y pegarlo en Ajustes de la app, en el PC y en el iPad.
- Los datos se leen siempre por API, sin pasar por Pages: lo que Claude publica aparece al instante.
- **Respaldo sin conexión o sin token:** autoguardado local y botón "Exportar JSON". En el iPad, el archivo se comparte por AirDrop o Archivos.
- Riesgo asumido: quien tenga acceso físico al dispositivo podría leer el token. Su alcance es solo el repo de datos y vence a fin de mes.

### 11.7 Estructura de carpetas

```
final-exam-preparation/
├─ PLAN.md                  ← este archivo
├─ files/                   ← material original (ignorado por git; ver §13)
├─ source-analysis/         ← informes de análisis por sesión (base de conocimiento)
├─ app/                     ← sitio web (GitHub Pages)
│  ├─ index.html, manifest.webmanifest, sw.js
│  ├─ css/app.css
│  ├─ js/ main.js, router.js, store.js, github.js, exercises.js, render.js,
│  │      numerics.js, canvas.js, widgets/*.js
│  └─ content/ modules/M00…M12.md, concepts.json, nomenclature.json,
│             traps.json, bank.json, cheatsheet.json
├─ data/                    ← clon del repo privado structural-reliability-exam-data (ignorado por git)
│  ├─ sets/ solutions/ answers/ diagnostics/ progress/mastery.json
└─ tools/ analyze.py, verify_set.py
```

---

## 12. Plan de desarrollo: sprint de examen (15–17 dic)

**Prioridad: que el usuario pueda estudiar y practicar cuanto antes.** El contenido se construye por prioridad (★★★ primero), no por orden de módulos.

### F1: MVP (15-dic)
- [x] Esqueleto de la app:
  - [x] navegación por hash;
  - [x] diseño adaptable para iPad/PC;
  - [x] tema claro y oscuro;
  - [x] KaTeX y markdown;
  - [x] PWA.
- [x] Motor de ejercicios:
  - [x] tipos mc, multi, tf, fill, numeric, short/open, method, multipart;
  - [x] confianza y tiempo;
  - [x] lienzo para el lápiz;
  - [x] modos práctica y examen;
  - [x] carga de la solución después de enviar.
- [x] Guardado: autoguardado local, sincronización con GitHub (token) y exportar/importar JSON.
- [x] `content/concepts.json` (catálogo de conceptos).
- [x] **Set 001, diagnóstico** (≈22 ítems, ≈60 min, dos partes como el parcial), verificado con Python. Contenido:
  - (A) β ↔ P_f;
  - traslape disfrazado (lognormales idénticas);
  - mínimo de 3 VA iid;
  - Cornell exacto: V/F;
  - MVFOSM vs HL (invariancia);
  - "solo μ y C: ¿FORM?";
  - selección del caso de transformación;
  - fuentes de error de FORM;
  - signo de κ;
  - interpretar α̂;
  - P̂_f aleatorio;
  - error absoluto vs relativo;
  - pesos de IS;
  - β objetivo anual vs 50 años y ULS vs SLS;
  - calibración vs evaluación;
  - "effect of factored loads";
  - (B) integral directa sobre la región de falla;
  - producto de lognormales "exact";
  - N y c.o.v. de MCS;
  - niveles de subset simulation;
  - Bayes discreto con 2 observaciones;
  - demostrar que Φ⁻¹(F_X(X)) ~ N(0,1);
  - caso abierto: puente existente con β < objetivo (¿qué datos pedirías? ¿qué método?).
- [x] `tools/analyze.py`, `tools/verify_set.py`.
- [x] Publicar y probar en PC y iPad.

### F2: estudio prioritario (15–16 dic)
- [x] Módulos en este orden:
  1. M4
  2. M6
  3. M7
  4. M9
  5. M12
  6. M5
  7. M10
  8. M11
  9. M0
  10. M1–M3
  11. M8
- [x] Widgets clave:
  - [x] β ↔ P_f;
  - [x] explorador R–S;
  - [x] conversor lognormal;
  - [x] espacio U con HL-RF;
  - [x] Monte Carlo en vivo;
  - [x] Bayes discreto;
  - [x] β anual ↔ T años;
  - [x] árboles "¿qué método?" y "¿qué transformación?".
- [x] Página de trampas (§6) y nomenclatura (§8).
- [x] Banco rápido con las preguntas de los informes.
- [x] **Guía de la hoja resumen** con lista de verificación. Como está permitida, es un entregable central: tiene que estar el 16-dic para que el usuario la escriba a mano con tiempo. Contenido:
  - tabla β–P_f;
  - λ, ζ;
  - Cornell normal y lognormal;
  - θ y factores partidos;
  - MVFOSM y HL-RF;
  - tabla de casos de transformación;
  - Breitung;
  - fórmulas de MCS (δ, N);
  - IS;
  - Bayes conjugado;
  - β objetivo;
  - checklist de trampas.

### F3: ciclo 1 (16-dic)
- [ ] Diagnóstico del Set 001 → `diag-001.md` + `mastery.json`.
- [ ] Set 002 de refuerzo dirigido.

### F4: simulacro y cierre (17-dic)
- [ ] Simulacro final cronometrado (45–50 min, formato del final) en modo examen.
- [ ] Ciclo 2 → Set 003 corto de confirmación sobre lo que siga débil.
- [ ] Repaso de trampas y estrategia de examen (§12.1).

### F5: después del examen (opcional)
- [ ] Widgets restantes: comparabilidad SORM, IS, θ vs β, máximo de n VA, normal truncada, conjugado normal.
- [ ] Contenido completo de todos los módulos y pulido.

### 12.1 Estrategia para el día del examen (se muestra en la app)
1. Leer todo el quiz primero y repartir el tiempo según los puntos. No dejar para el final el problema de más peso.
2. Empezar cada respuesta con la definición: P_f = P[g ≤ 0], F_Y(y) = P[Y ≤ y]. La lógica da puntos.
3. Dejar los resultados como Φ(−β) o fracciones si se acaba el tiempo.
4. Subrayar las palabras clave: *exact, jointly normal, s.i., lognormal, either/or, annual / 50-year, given only mean and covariance*.
5. No cambiar la g que da el problema. Indicar el soporte. Usar ∪ ∩ y P[·].
6. Buscar el camino más simple: la integral directa sobre la región de falla.
7. Si solo hay μ y C: β_HL y P_f ad hoc, **no FORM**.

---

## 13. Decisiones

| # | Tema | Decisión (15-dic) |
|---|---|---|
| 1 | Privacidad y guardado | App en el repo público (Pages). Sets, respuestas y diagnósticos en el repo **privado** `structural-reliability-exam-data`, con token fine-grained (§11.6). |
| 2 | Idioma | **Todo en español**, con la notación y los nombres de métodos del profesor (§10.3). |
| 3 | Hoja resumen | **Permitida** en el final: la guía es un entregable central (F2). |
| 4 | Procedimiento | **Las tres opciones**: lienzo, foto del papel y texto (§10.1). |
| 6 | Diseño visual (15-dic, definitivo) | Fondo blanco (oscuro: #0f1115). **Pocos colores**: grises + **un solo acento azul** (#1f6feb / oscuro #58a6ff) para botones, enlaces, ideas clave, consejos y preguntas; **rojo solo** para trampas, erratas y errores; **verde solo** para aciertos. Secciones: **título grande + línea** (sin bandas de color). Conceptos teóricos: tarjeta blanca con borde. Demás cajas: fondo suave (gris, azul o rojo) + etiqueta de texto con su emoji. Letra igual. Todo está en `app/css/app.css`; no agregar colores nuevos. |
| 5 | Archivos originales (`files/`) | No se suben: van en el `.gitignore` de la carpeta. sessions.zip pesa 51 MB y el parcial tiene nombre y nota. |

Pendientes: ninguna.

---

## 14. Registro de avances

| Fecha | Qué se hizo |
|---|---|
| 2026-12-15 | Extracción y análisis del material: 12 sesiones (6 agentes en paralelo, informes en `source-analysis/`), 4 tareas y el parcial (corrección incluida). Se confirmó la fecha del final (18-dic). Se escribió este plan. |
| 2026-12-15 | Se tomaron las decisiones de §13. Se creó el repo privado `structural-reliability-exam-data`, clonado en `data/`. El diagnóstico del parcial se movió a `data/diagnostics/diag-000-midterm.md`. `files/` y `data/` quedaron en el `.gitignore`. |
| 2026-12-15 | **F1 + F2**: app completa publicada en Pages. Contenido: 13 módulos de estudio (escritos por agentes a partir de `source-analysis`, con números verificados en Python), 15 widgets, 41 trampas, nomenclatura, banco de 169 preguntas, guía de la hoja resumen y página del día del examen. Sets: **Set 001** (diagnóstico, 22 ítems, 100 pts, 70 min) y **sim-001** (simulacro, 14 ítems, 50 min). `mastery.json` inicial desde el parcial. Prueba automática con Playwright: todas las rutas sin errores; flujo completo de entrega y subida verificado (el intento de prueba se borró del repo). |
| 2026-12-17 | Diseño definitivo (§13 #6) y correcciones de maquetación (títulos de sección, listas con casillas). **Modo sin conexión completo**: el service worker (`srx-v3`) descarga toda la app al instalarse (archivos, contenido, librerías y fuentes KaTeX); las claves de respuesta se descargan con conexión, así que los sets se corrigen sin internet (si faltara la clave, se corrige en la siguiente sincronización); intentos, autoevaluaciones y registro del banco se suben solos al volver la conexión; el menú muestra el estado y cuántas cosas faltan por subir. Verificado en Pages con Playwright (13 módulos y todas las páginas sin conexión; entrega sin conexión y subida automática al reconectar; el intento de prueba se borró). Los diagnósticos sí necesitan internet. |
| 2026-12-18 | Correo del profesor (17-dic): final 1:00–2:00 pm en NREF, "focusing on concepts or takeaway messages… different from the midterm". App actualizada (hora, lugar, enfoque). **Set 002 "Mensajes clave del curso"** (33 preguntas rápidas, ~37 min, modo práctica; generador `data/generators/set_002.py`): A confiabilidad estructural (13), B simulación (10), C normas, β objetivo con la pregunta anunciada y Bayes (8), D fundamentos (2). Citas del profesor verificadas en `source-analysis/`. |
| 2026-12-18 | **Set 003 "Confiabilidad y simulación con un paso de probabilidad"** (15 preguntas, ~25 min, modo práctica; `data/generators/set_003.py`), a pedido del usuario: preguntas de confiabilidad o simulación cuyo dato sale de un paso corto de probabilidad (leer una PDF, λ y ζ, 1.645, unión, TPT, Bayes, binomial, E[X²], covarianza). |
| 2026-12-18 | **Toda la notación como fórmula (KaTeX)**, a pedido del usuario: se envolvieron en `$...$` los símbolos y ecuaciones que estaban en texto plano en módulos, hoja resumen, día del examen, trampas, nomenclatura, conceptos, banco (generadores `data/generators/bank/build_*.py`) y sets 001–003 y sim-001 (generadores). Validación con KaTeX: 6676 fórmulas, 0 errores. JS: `typesetText` (render.js) dibuja `$...$` en widgets y herramientas tras cada redibujo; `setSvgText` (widgets.js) dibuja subíndices, griegas y exponentes en las etiquetas de las gráficas; títulos de sets con `texHtml`; `fmt` devuelve notación científica en TeX. Quedan en texto: marcas de tiempo (S07 ≈1:35), unidades (mm², m⁴), siglas y flechas entre palabras. Service worker `srx-v4`. |
