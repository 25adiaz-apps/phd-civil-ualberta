# Project Phase 3: plan de trabajo con el compañero

Plan acordado el 9 de diciembre de 2026. Complementa a `FORMA_DE_TRABAJO.md`.

## División del trabajo

| Quién | Partes | Dónde trabaja |
|---|---|---|
| Alexander Jordan | Parte A (A1–A6), introducción de la Parte B, B1 y B2 | Google Colab, `Main.ipynb` del Drive |
| Amilcar Diaz (con Claude) | B3, B4, B5, B6 y Parte C (C1–C3) | Local, `ProjectPhase3_Group6/Main.ipynb` |
| Compartido | Encabezado, sección 0 (Setup), nota de IA (cada uno la suya), README, PDF y ZIP | Se unifica al unir las versiones |

En la versión local, A–B2 quedan en blanco (solo los encabezados). Nuestra versión anterior de B1 y B2 está en el historial de git (commit `0257d85`), por si sirve para comparar.

## Lo que adelantamos en modo preliminar

Nuestras partes necesitan datos que se preparan en B1 y B2. Para poder avanzar, dos celdas antes de B3 hacen lo mínimo, sin tablas ni figuras. Llevan las etiquetas `preliminary` y `hide-cell` (no salen en el PDF) y **se borran al unir las versiones**.

| Parte del compañero | Lo que hace la celda preliminar |
|---|---|
| B1 | Carga los 9 sensores, divide los 200 registros sanos (100 *fit*, 50 *calibration*, 50 *test*, semilla 6) con el código de inicio, arma las matrices de 6 características y las estandariza con `StandardScaler` ajustado solo con los registros *fit*. |
| B2 | Fija los valores de $k$ que se prueban (1 a 8) y el $k$ elegido: **$k = 1$ para F y FM (preliminar)**, que es lo que salió de nuestro análisis anterior de codo y silueta. |

### Variables que nuestras partes usan de B1 y B2

Si el compañero usa otros nombres, al unir se adaptan nuestras celdas (o se agrega una celda que haga la equivalencia).

| Variable | Contenido |
|---|---|
| `X_fit`, `X_cal`, `X_test`, `X_d1`, `X_d2` | Matrices de características sin escalar (100, 50, 50, 50 y 50 filas × 6 columnas: f1, f2, f3, MAC1, MAC2, MAC3) |
| `COLS_F`, `COLS_FM` | Columnas de cada detector: `[0, 1, 2]` y `[0, 1, 2, 3, 4, 5]` |
| `subsets` | Diccionario `{'fit', 'calibration', 'test', 'damage1', 'damage2'}` → matriz sin escalar |
| `Z_F`, `Z_FM` | Diccionarios con las mismas claves → matriz estandarizada de cada detector |
| `detectors` | `{'F': Z_F, 'FM': Z_FM}` |
| `K_VALUES` | `[1, 2, ..., 8]` |
| `K_CHOSEN` | `{'F': k, 'FM': k}`, el $k$ elegido en B2 |

`GROUP`, `RANDOM_STATE`, `COLORS`, `show_table` y `show_figure` vienen de la sección 0 (Setup).

## Qué depende de lo que haga el compañero

| Dependencia | Dónde la usamos | Qué revisar al unir |
|---|---|---|
| División, características y escalado (B1) | Todo B3–C3 | Que use `split_healthy(200, seed=6)`, `build_features` y `StandardScaler` ajustado solo con *fit*. Si es así, los números son idénticos a los preliminares. |
| **$k$ elegido (B2)** | B3, B4 y B6 (puntajes, umbral, matrices de confusión, ROC, tabla de desempeño, box plot) | Si elige un $k$ distinto de 1, cambian los resultados de B3, B4 y B6: hay que reejecutar y reescribir esas discusiones. B5 prueba todos los $k$ y no cambia. |
| Ec. 2 (estandarización, B1) | Texto de B3 y B6 | Número de la ecuación en su versión. |
| Table 2 (media y desviación estándar, B1) | Discusiones de B4 y B5 (valores de $1-\mathrm{MAC}_2$ y caídas de las frecuencias) | Que su tabla tenga esos valores y su número. |
| Figure 1 (dispersión $f_1$–$f_2$, B1) y $\rho_{12} = 0.985$ | Discusión de B5 | Que exista la figura y el valor de $\rho$. |
| Figure 3 (clusters con $k = 4$, B2) | Discusión de B5 | Que exista la figura. |
| Tabla de B1 (σ de los MAC sanos) y elección de $k$ de B2 | Parte C (C2 y C1) | Al escribir C. |

**Numeración provisional.** Nuestras tablas empiezan en la Table 4, las figuras en la Figure 4 y las ecuaciones en la Ec. 7, suponiendo que B1 y B2 tienen 3 tablas, 3 figuras y 6 ecuaciones, como en nuestra versión anterior. La Parte A del compañero también puede tener tablas y ecuaciones. Al unir se renumera todo en orden de aparición, incluidas las referencias del texto y los números de `show_table` y `show_figure`.

## Pasos al unir las versiones (cuando lo pidas)

1. Copiar el `Main.ipynb` del Drive a una carpeta temporal, sin sobrescribir el local.
2. Revisar A–B2 del compañero: errores, contradicciones y cumplimiento del enunciado (sensores del grupo, solo datos sanos para ajustar, división 100/50/50, figuras y tablas pedidas).
3. Ejecutar su código y comparar con lo preliminar: división, matrices estandarizadas y $k$ elegido.
4. Armar la versión unida: sus celdas de A–B2 más las nuestras de B3–C3. Quitar las celdas `preliminary`, unificar la sección 0 (imports y funciones auxiliares) y adaptar los nombres de variables.
5. Renumerar tablas, figuras y ecuaciones, y actualizar las referencias.
6. Ejecutar el notebook completo y verificar que nuestras discusiones siguen valiendo con sus resultados; ajustar lo que cambie.
7. Anotar aquí, en "Revisión de la parte del compañero", los errores que encontremos en su parte, para que él los revise.
8. Subir la versión unida al Drive y a GitHub.

## Revisión de la parte del compañero

### B1–B2, traídas al local el 9 de diciembre de 2026

Sus celdas (sección 0, A1, B1 y B2) se copiaron sin cambios al `Main.ipynb` local. Su código de la celda de Colab quedó dentro de `if IN_COLAB:`, para que en local no haga nada y no detenga la ejecución (en Colab funciona igual). Las celdas preliminares siguen, con $k = 1$, hasta que se decida $k$.

- **Iguales a lo nuestro:** división, características y escalado (mismas matrices), $\rho_{12} = 0.985$ y los valores de codo y silueta de B2.
- **$k$ elegido:** $k_F = 2$ y $k_{FM} = 3$, por el codo y sin justificación escrita. El enunciado advierte que una sola nube alargada también da una caída grande en $k = 2$. Su Figure 1 muestra una sola nube alargada ($\rho = 0.985$), y su Figure 3 con $k = 2$ la parte por la mitad. En FM el codo no es claro (66.8 %, 50.0 %, 42.3 %). Falta decidir el $k$ final; si no es 1, cambian B3, B4 y B6.
- **Celda `run_kmeans_anomaly_detection`:** no se llama en ninguna parte y repite B3–B4 con otro umbral (percentil 95, el enunciado pide 99), `n_init=50` y PCA. Le sigue una celda de código vacía.
- **Tables 1 y 2 en la sección 0:** el enunciado no las pide. La Table 2 calcula la desviación estándar de los registros *fit* con `ddof=0` y la Table 3 con `ddof=1`, así que dan valores distintos para lo mismo.
- **Numeración:** su Table 4 (B2) choca con nuestra Table 4 (B3). A1 cita las Eq. 2 y 3, que aún no existen. Nuestro texto de B3 y B6 cita una "Ec. 2" de estandarización que su B1 no tiene.
- **KMeans:** B2 usa `random_state=GROUP` y `n_init=30`; B3–B6, `random_state=0` y `n_init=20`. Dan los mismos resultados, pero conviene usar un solo valor.
- **Pendiente en su parte:** discusiones de B1 y B2 ("Writing...") y A1–A6.
- **Copia de comparación:** `ProjectPhase3_Group6/Main_k_partner.ipynb` repite B3–B6 con su $k$ ($k_F = 2$, $k_{FM} = 3$); sus salidas van a `figures_k_partner/` y `results_k_partner/`. No se entrega: se borra (con sus carpetas) antes de armar el ZIP. Lo mismo para `Main_kF4.ipynb` ($k = 4$ en F, $k = 1$ en FM; salidas en `figures_kF4/` y `results_kF4/`).

### A1–A6, B1 y B2, traídas al local el 11 de diciembre de 2026

Se copiaron sin cambios sus textos de A1–A6, B1 y B2 y su elección $k_F = k_{FM} = 1$; las celdas preliminares se borraron y B3–C3 usan directamente las variables de su B1 y B2 (`X_F_s`, `X_FM_s`, `k_F`, `k_FM`, `k_values`); los resultados no cambian. Nuestras tablas pasaron a 5–11 (su B2 es la Table 4) y nuestras ecuaciones a 8–16 (su A1–A4 usa 1–7); la estandarización de B3 cita su Ec. 4. Se agregó la nota de IA de los dos, adaptada de la Phase 2.

Errores y contradicciones en su parte:

- **Tables 1 y 2 (sección 0):** el enunciado no las pide. La Table 2 da la desviación estándar de los registros *fit* con `ddof=0` (por ejemplo, 0.0429 Hz en $f_1$) y la Table 3 con `ddof=1` (0.0431 Hz), y los MAC salen como 1.0000 ± 0.0000 en lugar de $1-\mathrm{MAC}$.
- **B1, método:** dice que el MAC compara "the mean mode shapes against the healthy fit data mode shapes for each damage scenario"; el enunciado y el código comparan cada registro (sanos y dañados) con la media de las formas modales de los registros *fit*.
- **B1, discusión:** dice que $f_1$ no se mueve con el daño, pero la Table 3 da −1.3 % en damage1 y −5.1 % en damage2 (−1.38 desviaciones estándar sanas, Table 10). Además no menciona $f_3$ ni $\mathrm{MAC}_3$, y el enunciado pregunta por todas las características.
- **B2:** decía que la silueta se calcula "for k values greater than two"; se corrigió a "of two or more".
- **Celda `run_kmeans_anomaly_detection`:** no se usaba y tenía percentil 95; se borró, junto con la celda vacía que le seguía.

## Estado

| Parte | Responsable | Estado |
|---|---|---|
| A1–A6 | Compañero | Hecho |
| B1–B2 | Compañero | Hecho, $k = 1$ |
| B3–B6 | Nosotros | Hecho y traducido al inglés |
| C1–C3 | Nosotros | Hecho y traducido al inglés |
| Nota de IA | Cada uno | Hecha, adaptada de la Phase 2 |
| README, PDF, ZIP | Compartido | Hechos (`ProjectPhase3_Group6.pdf` y `ProjectPhase3_Group6.zip`); las copias de comparación y sus carpetas se borraron |
| Subir al Drive | Nosotros | Pendiente (cuando se pida) |
